import joblib
import numpy as np
import json
import os
from flask import Flask, render_template, request
from utils.text_processing import predict_text_personality
from utils.voice_processing import predict_voice_emotion
from utils.image_processing import predict_face_emotion
from utils.behaviour_processing import predict_behaviour_traits
from utils.questionnaire_processing import predict_questionnaire_personality
from utils.database import db, UserProfile

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///profiles.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template("index.html")

# ---------------- TEXT ------------------
@app.route('/text', methods=['POST'])
def text():
    try:
        user_text = request.form.get('user_text', '')
        if not user_text:
            return render_template("error.html", error="No text provided"), 400
        
        result = predict_text_personality(user_text)
        
        new_profile = UserProfile(
            input_type='text',
            input_data=user_text,
            prediction_results=json.dumps(result)
        )
        db.session.add(new_profile)
        db.session.commit()

        return render_template("result.html", result=result)
    except Exception as e:
        return render_template("error.html", error=f"Error processing text: {str(e)}"), 500

@app.route('/voice', methods=['POST'])
def voice():
    try:
        if 'audio' not in request.files:
            return render_template("error.html", error="No audio file uploaded"), 400
        
        audio = request.files['audio']
        if audio.filename == '':
            return render_template("error.html", error="No selected file"), 400

        uploads_dir = os.path.join(app.root_path, "static", "uploads")
        if not os.path.exists(uploads_dir):
            os.makedirs(uploads_dir)

        filepath = os.path.join(uploads_dir, "audio.wav")
        abs_filepath = os.path.abspath(filepath)
        
        # Save file
        audio.save(abs_filepath)
        
        # Verify existence
        if not os.path.exists(abs_filepath):
             # Hard wait just in case of file system lag (rare but possible)
             import time
             time.sleep(0.5)
             if not os.path.exists(abs_filepath):
                 return render_template("error.html", error=f"File save failed at: {abs_filepath}"), 500

        result = predict_voice_emotion(abs_filepath)

        new_profile = UserProfile(
            input_type='voice',
            input_data=filepath,
            prediction_results=json.dumps(result)
        )
        db.session.add(new_profile)
        db.session.commit()

        return render_template("result.html", result=result)
    except Exception as e:
        return render_template("error.html", error=f"Error processing voice: {str(e)}"), 500

@app.route('/image', methods=['POST'])
def image():
    try:
        if 'image' not in request.files:
            return render_template("error.html", error="No image file uploaded"), 400

        image = request.files['image']
        if image.filename == '':
            return render_template("error.html", error="No selected file"), 400

        uploads_dir = os.path.join(app.root_path, "static", "uploads")
        if not os.path.exists(uploads_dir):
            os.makedirs(uploads_dir)

        filepath = os.path.join(uploads_dir, "face.jpg")
        image.save(filepath)

        result = predict_face_emotion(filepath)

        new_profile = UserProfile(
            input_type='image',
            input_data=filepath,
            prediction_results=json.dumps(result)
        )
        db.session.add(new_profile)
        db.session.commit()

        return render_template("result.html", result=result)
    except Exception as e:
        return render_template("error.html", error=f"Error processing image: {str(e)}"), 500

@app.route('/behaviour', methods=['POST'])
def behaviour():
    try:
        def get_float(key):
            val = request.form.get(key, '').strip()
            if not val:
                return 0.0
            try:
                return float(val)
            except ValueError:
                # If conversion fails, return 0.0 or raise a more specific error.
                # Let's raise to show the error message.
                raise ValueError(f"Invalid number for field: {key.replace('_', ' ').title()}")

        typing_speed = get_float('typing_speed')
        error_rate = get_float('error_rate')
        mouse_speed = get_float('mouse_speed')

        # Pad features to match the expected input shape of the model (10 features)
        # We only have 3 real features, so we'll pad the rest with zeros.
        real_features = [typing_speed, error_rate, mouse_speed]
        padded_features = real_features + [0.0] * (10 - len(real_features))
        features = np.array([padded_features])
        
        result = str(predict_behaviour_traits(features))

        new_profile = UserProfile(
            input_type='behaviour',
            input_data=f"Speed: {typing_speed}, Errors: {error_rate}, Mouse: {mouse_speed}",
            prediction_results=json.dumps(result)
        )
        db.session.add(new_profile)
        db.session.commit()

        return render_template("result.html", result=result)
    except ValueError as e:
        return render_template("error.html", error=str(e)), 400
    except Exception as e:
        import traceback
        traceback.print_exc()
        return render_template("error.html", error=f"Error processing behaviour: {str(e)}"), 500

@app.route('/questionnaire', methods=['POST'])
def questionnaire():
    try:
        q = []
        for i in range(1, 11):
            val = request.form.get(f'q{i}')
            if not val:
                 return render_template("error.html", error=f"Missing answer for question {i}"), 400
            q.append(int(val))

        result = str(predict_questionnaire_personality(q))

        new_profile = UserProfile(
            input_type='questionnaire',
            input_data=str(q),
            prediction_results=json.dumps(result)
        )
        db.session.add(new_profile)
        db.session.commit()

        return render_template("result.html", result=result)
    except ValueError:
        return render_template("error.html", error="Invalid questionnaire input"), 400
    except Exception as e:
        return render_template("error.html", error=f"Error processing questionnaire: {str(e)}"), 500

@app.route('/text.html')
def text_page():
    return render_template('text.html')

@app.route('/voice.html')
def voice_page():
    return render_template('voice.html')

@app.route('/image.html')
def image_page():
    return render_template('image.html')

@app.route('/behaviour.html')
def behaviour_page():
    return render_template('behaviour.html')

@app.route('/questionnaire.html')
def questionnaire_page():
    return render_template('questionnaire.html')

@app.route('/database')
def view_database():
    try:
        # Fetch all profiles ordered by latest first
        profiles = UserProfile.query.order_by(UserProfile.timestamp.desc()).all()
        return render_template('database.html', profiles=profiles)
    except Exception as e:
        return render_template("error.html", error=f"Error accessing database: {str(e)}"), 500

if __name__ == '__main__':
    app.run(debug=True)
