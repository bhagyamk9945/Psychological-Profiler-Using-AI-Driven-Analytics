import pickle

# Load vectorizer
with open("utils/text_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Load model
with open("utils/text_model.pkl", "rb") as f:
    model = pickle.load(f)

def predict_text_personality(text):
    X = vectorizer.transform([text])
    # Get probabilities: [p1, p2, p3, p4, p5]
    probs = model.predict_proba(X)[0] 
    classes = model.classes_
    
    # Map classes to OCEAN
    # Classes in dataset: Agreeable, Conscientious, Extrovert, Introvert, Neurotic
    scores = {'Openness': 0.5, 'Conscientiousness': 0.0, 'Extraversion': 0.5, 'Agreeableness': 0.0, 'Neuroticism': 0.0}
    
    for cls, prob in zip(classes, probs):
        if cls == 'Agreeable':
            scores['Agreeableness'] = float(prob)
        elif cls == 'Conscientious':
            scores['Conscientiousness'] = float(prob)
        elif cls == 'Neurotic':
            scores['Neuroticism'] = float(prob)
        elif cls == 'Extrovert':
            scores['Extraversion'] = 0.5 + (float(prob) / 2) # boost vs introvert
        elif cls == 'Introvert':
            scores['Extraversion'] -= (float(prob) / 2) # reduce
            
    # Normalize/Scaling for better UI (Optional, but let's keep it raw 0-1 for now)
    # Ensure all are float standard types for JSON serialization
    scores = {k: round(v, 2) for k, v in scores.items()}
    
    return scores
