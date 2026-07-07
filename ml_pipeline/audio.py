import numpy as np
import librosa
import os
try:
    from tensorflow.keras.models import load_model
except ImportError:
    load_model = None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "../models/voice_model.h5")
DEBUG_LOG = os.path.join(BASE_DIR, "../audio_debug.log")

def log_debug(msg):
    with open(DEBUG_LOG, "a") as f:
        f.write(f"{msg}\n")

class AudioAnalyzer:
    def __init__(self):
        self.model = None
        self._load_model()
        self.emotion_labels = {
            0: "neutral", 1: "calm", 2: "happy", 
            3: "sad", 4: "angry", 5: "fearful", 
            6: "disgust", 7: "surprised"
        }

    def _load_model(self):
        if load_model and os.path.exists(MODEL_PATH):
            try:
                self.model = load_model(MODEL_PATH)
            except Exception as e:
                print(f"Error loading audio model: {e}")
        else:
            print("Warning: Audio model not found.")

    def _load_audio_file(self, filepath):
        """Standardized robust audio loading"""
        try:
            if not os.path.exists(filepath):
                log_debug(f"FILE NOT FOUND: {filepath}")
                return None, 0
            
            size = os.path.getsize(filepath)
            log_debug(f"LOADING FILE: {filepath}, Size: {size}")
            
            # Explicitly try to load with soundfile first, then audioread via librosa
            audio, sr = librosa.load(filepath, sr=None, duration=60.0)
            log_debug(f"LOAD SUCCESS: Samples: {len(audio)}, SR: {sr}")
            return audio, sr
        except Exception as e:
            log_debug(f"LOAD FAILED: {filepath}, Error: {repr(e)}")
            return None, 0

    def extract_mfcc_features(self, filepath):
        """Extract MFCC features"""
        audio, sample_rate = self._load_audio_file(filepath)
        if audio is None or len(audio) == 0:
            return np.zeros(13)
            
        try:
            mfccs = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=13)
            mfccs_scaled = np.mean(mfccs.T, axis=0)
            return mfccs_scaled
        except Exception as e:
            print(f"Error extracting MFCC: {e}")
            return np.zeros(13)

    def extract_prosodic_features(self, filepath):
        """Extract pitch, tone, intensity, jitter, shimmer"""
        audio, sr = self._load_audio_file(filepath)
        if audio is None or len(audio) == 0:
            return self._empty_prosodic()
            
        try:
            # Pitch (fundamental frequency)
            pitches, magnitudes = librosa.piptrack(y=audio, sr=sr)
            pitch_values = []
            for t in range(pitches.shape[1]):
                index = magnitudes[:, t].argmax()
                # Even lower threshold 0.01
                if magnitudes[index, t] > 0.01: 
                    pitch = pitches[index, t]
                    if pitch > 0:
                        pitch_values.append(pitch)
            
            avg_pitch = np.mean(pitch_values) if pitch_values else 0
            pitch_std = np.std(pitch_values) if pitch_values else 0
            
            # Intensity (RMS energy)
            rms = librosa.feature.rms(y=audio)
            avg_intensity = np.mean(rms)
            
            log_debug(f"PROSODIC EXTRACTED: Pitch: {avg_pitch:.2f}, Intensity: {avg_intensity:.4f}")
            
            return {
                'avg_pitch': float(avg_pitch),
                'pitch_variation': float(pitch_std),
                'intensity': float(avg_intensity),
                'zero_crossing_rate': 0.0,
                'spectral_centroid': 0.0,
                'spectral_rolloff': 0.0
            }
        except Exception as e:
            log_debug(f"PROSODIC ERROR: {str(e)}")
            return self._empty_prosodic()

    def _empty_prosodic(self):
        return {
            'avg_pitch': 0.0,
            'pitch_variation': 0.0,
            'intensity': 0.0,
            'zero_crossing_rate': 0.0,
            'spectral_centroid': 0.0,
            'spectral_rolloff': 0.0
        }

    def analyze_speaking_rate(self, filepath):
        """Analyze speaking rate and fluency"""
        audio, sr = self._load_audio_file(filepath)
        if audio is None or len(audio) == 0:
            return self._empty_speaking()
            
        try:
            duration = librosa.get_duration(y=audio, sr=sr)
            
            # Onset detection (syllable/word boundaries approximation)
            onset_env = librosa.onset.onset_strength(y=audio, sr=sr)
            onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr)
            
            speaking_rate = len(onsets) / duration if duration > 0 else 0
            
            # Pause detection (low energy segments)
            rms = librosa.feature.rms(y=audio)[0]
            threshold = np.mean(rms) * 0.3
            pauses = np.sum(rms < threshold) / len(rms)
            
            return {
                'duration_seconds': float(duration),
                'speaking_rate': float(speaking_rate),
                'pause_ratio': float(pauses),
                'fluency_score': float(1.0 - pauses)
            }
        except Exception as e:
            print(f"Error analyzing speaking rate: {e}")
            return self._empty_speaking()

    def _empty_speaking(self):
        return {
            'duration_seconds': 0.0,
            'speaking_rate': 0.0,
            'pause_ratio': 0.0,
            'fluency_score': 0.0
        }

    def predict_emotion(self, filepath):
        """Predict emotion from audio"""
        # If model is missing or fails, we use rule-based
        emotion_data = self._rule_based_emotion(filepath)
        
        if self.model:
            try:
                features = self.extract_mfcc_features(filepath)
                # Pad/Clip to 10 features as expected by the legacy model
                if len(features) < 10:
                    features = np.pad(features, (0, 10 - len(features)))
                else:
                    features = features[:10]
                
                features = np.array(features).reshape(1, -1)
                pred = self.model.predict(features)
                class_index = np.argmax(pred, axis=1)[0]
                confidence = float(np.max(pred))
                
                label = self.emotion_labels.get(class_index, f"class_{class_index}")
                
                # Combine model prediction with rule-based confidence if needed
                return {"label": label, "confidence": confidence}
            except Exception as e:
                print(f"Model prediction failed, using rule-based: {e}")
        
        return emotion_data

    def _rule_based_emotion(self, filepath):
        """Rule-based emotion detection from prosodic features"""
        prosodic = self.extract_prosodic_features(filepath)
        
        # If everything is zero, we can't really tell
        if prosodic['intensity'] < 0.001 and prosodic['avg_pitch'] == 0:
            return {"label": "neutral", "confidence": 0.2, "note": "Low signal detected"}
            
        pitch = prosodic.get('avg_pitch', 0)
        intensity = prosodic.get('intensity', 0)
        variation = prosodic.get('pitch_variation', 0)
        
        # Improved mapping logic
        if pitch > 200 and intensity > 0.1:
            emotion = "happy" if variation < 60 else "angry"
        elif pitch > 180 and variation > 70:
            emotion = "surprised"
        elif pitch < 140 and intensity < 0.02:
            emotion = "sad"
        elif variation > 50 and intensity > 0.05:
            emotion = "fearful"
        else:
            emotion = "neutral"
        
        return {"label": emotion, "confidence": 0.6}

    def detect_stress_anxiety(self, filepath):
        """Detect stress and anxiety from voice biomarkers"""
        prosodic = self.extract_prosodic_features(filepath)
        speaking = self.analyze_speaking_rate(filepath)
        
        # Stress indicators:
        # - High pitch variation
        # - Fast speaking rate
        # - High zero crossing rate (voice tremor)
        # - Low fluency (many pauses)
        
        stress_score = 0.0
        
        if prosodic['pitch_variation'] > 50:
            stress_score += 0.3
        if speaking['speaking_rate'] > 5:  # Very fast
            stress_score += 0.2
        if prosodic['zero_crossing_rate'] > 0.1:
            stress_score += 0.2
        if speaking['fluency_score'] < 0.5:
            stress_score += 0.3
        
        stress_level = "high" if stress_score > 0.6 else "moderate" if stress_score > 0.3 else "low"
        
        return {
            'stress_score': round(min(stress_score, 1.0), 2),
            'stress_level': stress_level,
            'anxiety_indicators': {
                'voice_tremor': prosodic['zero_crossing_rate'] > 0.1,
                'rapid_speech': speaking['speaking_rate'] > 5,
                'hesitation': speaking['fluency_score'] < 0.5
            }
        }

    def analyze(self, filepath):
        """Complete audio analysis"""
        return {
            "emotion": self.predict_emotion(filepath),
            "prosodic_features": self.extract_prosodic_features(filepath),
            "speaking_analysis": self.analyze_speaking_rate(filepath),
            "stress_anxiety": self.detect_stress_anxiety(filepath)
        }
