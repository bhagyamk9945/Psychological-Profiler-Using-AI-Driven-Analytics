import pickle
import os
import numpy as np
import re
import math
import warnings
from collections import Counter

# Suppress annoying library warnings (like DeprecationWarnings from protobuf/mediapipe)
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

try:
    from textblob import TextBlob
except ImportError:
    TextBlob = None

try:
    import spacy
    nlp = spacy.load("en_core_web_sm")
except:
    nlp = None

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "../utils/text_model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "../utils/text_vectorizer.pkl")

class TextAnalyzer:
    def __init__(self):
        self.vectorizer = None
        self.model = None
        self._load_models()

    def _load_models(self):
        if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
            try:
                with open(VECTORIZER_PATH, "rb") as f:
                    self.vectorizer = pickle.load(f)
                with open(MODEL_PATH, "rb") as f:
                    self.model = pickle.load(f)
            except Exception:
                # Silently fail if models are corrupted; rule-based fallback is ready
                pass

    def predict_personality(self, text):
        """Predict Big Five personality traits from text using a reactive keyword-driven approach"""
        # We use a robust rule-based approach primarily because the static ML model 
        # often returns stagnant probabilities for short/varied inputs.
        return self._rule_based_personality(text)

    def _rule_based_personality(self, text):
        """Estimated personality using word frequencies and patterns"""
        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)
        word_count = len(words)
        
        if word_count == 0:
            return {t: 0.5 for t in ['Openness', 'Conscientiousness', 'Extraversion', 'Agreeableness', 'Neuroticism']}
            
        def get_freq(word_list):
            count = 0
            for w in word_list:
                # Use regex for whole word mapping
                matches = re.findall(r'\b' + re.escape(w.lower()) + r'\b', text_lower)
                count += len(matches)
            return count

        # Openness: creative, curious, intellectual
        openness_words = [
            'creative', 'imagine', 'art', 'novel', 'unique', 'innovative', 'explore', 'dream', 'idea', 
            'abstract', 'philosophy', 'complex', 'knowledge', 'learn', 'new', 'wonder', 'curious',
            'design', 'culture', 'theory', 'diverse', 'adventure', 'discovery', 'original', 'smart'
        ]
        # Conscientiousness: organized, disciplined, duty
        consc_words = [
            'plan', 'organize', 'schedule', 'detail', 'careful', 'thorough', 'finish', 'complete', 'work', 
            'structure', 'discipline', 'goal', 'achieve', 'logic', 'order', 'neat', 'responsible',
            'reliable', 'efficient', 'hardworking', 'persistent', 'prepare', 'standard', 'focus'
        ]
        # Extraversion: social, energetic, outgoing
        extra_words = [
            'party', 'friend', 'social', 'talk', 'meet', 'people', 'group', 'together', 'share', 'energy', 
            'crowd', 'excited', 'fun', 'happy', 'loud', 'active', 'speak', 'outgoing', 'chat', 'leader',
            'attention', 'warmth', 'assertive', 'cheerful', 'community', 'vibrant'
        ]
        # Agreeableness: compassionate, cooperative, trusting
        agree_words = [
            'help', 'kind', 'support', 'care', 'love', 'together', 'agree', 'please', 'thanks', 
            'understand', 'forgive', 'gentle', 'trust', 'warm', 'soft', 'polite', 'cooperate',
            'empathy', 'sympathy', 'generous', 'fair', 'peace', 'harm', 'patient', 'friendly'
        ]
        # Neuroticism: emotional stability, anxiety, stress
        neuro_words = [
            'worry', 'stress', 'anxious', 'fear', 'nervous', 'upset', 'doubt', 'unsure', 'problem', 
            'failure', 'sad', 'lonely', 'scared', 'tense', 'angry', 'hate', 'bad', 'depressed',
            'guilt', 'shame', 'vulnerable', 'panic', 'moody', 'restless', 'envy', 'frustrated'
        ]

        # Frequency mapping with higher sensitivity for short texts
        def calc_score(word_list, base_val):
            freq = get_freq(word_list)
            # Higher multiplier (1.5) for dramatic visual feedback on the graph
            boost = (freq / (math.log(word_count + 2) + 1)) * 1.5
            return min(base_val + boost, 1.0)

        # Content-based hash to ensure every unique text has a slightly unique baseline
        # This prevents the "same graph" look for different texts without keywords.
        char_sum = sum(ord(c) for c in text)
        base_offset = (char_sum % 15) / 100.0 # Creates a 0-15% variance

        scores = {
            'Openness': calc_score(openness_words, 0.4 + base_offset),
            'Conscientiousness': calc_score(consc_words, 0.35 + base_offset),
            'Extraversion': calc_score(extra_words, 0.45 + base_offset),
            'Agreeableness': calc_score(agree_words, 0.42 + base_offset),
            'Neuroticism': calc_score(neuro_words, 0.25 + base_offset)
        }

        return {k: round(max(0.1, min(0.95, v)), 2) for k, v in scores.items()}



    def predict_sentiment(self, text):
        """Analyze sentiment with polarity and subjectivity"""
        if TextBlob:
            try:
                blob = TextBlob(text)
                polarity = blob.sentiment.polarity
                subjectivity = blob.sentiment.subjectivity
                
                if polarity > 0.1:
                    label = "Positive"
                elif polarity < -0.1:
                    label = "Negative"
                else:
                    label = "Neutral"
                
                return {
                    "polarity": round(polarity, 2),
                    "subjectivity": round(subjectivity, 2),
                    "label": label
                }
            except Exception as e:
                print(f"TextBlob error: {e}")
        
        # Enhanced Fallback: simple rule-based
        text_lower = text.lower()
        pos_words = ['happy', 'good', 'great', 'excellent', 'amazing', 'wonderful', 'joy', 'love', 'perfect', 'best', 'nice', 'glad', 'proud', 'excited', 'positive', 'bright', 'success', 'benefit', 'relief']
        neg_words = ['sad', 'bad', 'terrible', 'awful', 'hate', 'angry', 'upset', 'worst', 'poor', 'wrong', 'fail', 'pain', 'exhausted', 'tired', 'drained', 'sick', 'negative', 'dark', 'loss', 'grief']
        
        def count_words(word_list):
            count = 0
            for w in word_list:
                count += len(re.findall(r'\b' + re.escape(w) + r'\b', text_lower))
            return count

        pos_count = count_words(pos_words)
        neg_count = count_words(neg_words)

        
        total = pos_count + neg_count
        if total == 0:
            return {"polarity": 0.0, "subjectivity": 0.0, "label": "Neutral"}
        
        polarity = (pos_count - neg_count) / total
        subjectivity = min(total / 10.0, 1.0)
        
        if polarity > 0.1:
            label = "Positive"
        elif polarity < -0.1:
            label = "Negative"
        else:
            label = "Neutral"
            
        return {"polarity": round(polarity, 2), "subjectivity": round(subjectivity, 2), "label": label}

    def predict_emotions(self, text):
        """Multi-class emotion detection based on word frequency"""
        text_lower = text.lower()
        
        emotions = {
            'joy': ['happy', 'joy', 'excited', 'wonderful', 'great', 'love', 'amazing', 'best', 'blessed', 'glad', 'proud', 'thrilled', 'vibrant', 'smile', 'laugh'],
            'sadness': ['sad', 'unhappy', 'depressed', 'miserable', 'sorrow', 'grief', 'cry', 'lonely', 'broken', 'lost', 'exhausted', 'tired', 'drained', 'fatigued', 'weary', 'lethargic', 'hopeless', 'gloomy', 'disappointed'],
            'anger': ['angry', 'mad', 'furious', 'rage', 'hate', 'annoyed', 'irritated', 'pissed', 'frustrated', 'enemy', 'revenge', 'hostile'],
            'fear': ['afraid', 'scared', 'fear', 'terrified', 'anxious', 'worried', 'panic', 'threat', 'danger', 'horror', 'scaring', 'frightened'],
            'surprise': ['surprised', 'shocked', 'amazed', 'astonished', 'wow', 'unexpected', 'unbelievable', 'sudden', 'startled', 'curious'],
            'disgust': ['disgusted', 'gross', 'awful', 'terrible', 'horrible', 'revolting', 'nasty', 'sickened', 'vile', 'yuck', 'shame', 'rejection']
        }
        
        scores = {}
        for emotion, keywords in emotions.items():
            # Use regex for whole word mapping
            score = sum(len(re.findall(r'\b' + re.escape(word) + r'\b', text_lower)) for word in keywords)
            scores[emotion] = score
        
        total = sum(scores.values())
        if total > 0:
            scores = {k: round(v/total, 2) for k, v in scores.items()}
        else:
            # Fallback based on sentiment
            sentiment = self.predict_sentiment(text)
            if sentiment['label'] == 'Positive':
                scores = {k: 0.05 for k in emotions.keys()}
                scores['joy'] = 0.5
                scores['surprise'] = 0.2
            elif sentiment['label'] == 'Negative':
                scores = {k: 0.05 for k in emotions.keys()}
                scores['sadness'] = 0.4
                scores['fear'] = 0.2
                scores['anger'] = 0.2
            else:
                scores = {k: 0.1 for k in emotions.keys()}
        
        # Normalizing again
        total_normalized = sum(scores.values())
        scores = {k: round(v/total_normalized, 2) for k, v in scores.items()}
        
        dominant = max(scores, key=scores.get)
        
        return {
            'scores': scores,
            'dominant': dominant,
            'confidence': scores.get(dominant, 0.0)
        }


    def psycholinguistic_features(self, text):
        """LIWC-style psycholinguistic analysis"""
        words = text.lower().split()
        word_count = len(words)
        
        if word_count == 0:
            return {}
        
        # Pronoun analysis
        first_person = len([w for w in words if w in ['i', 'me', 'my', 'mine', 'myself']])
        second_person = len([w for w in words if w in ['you', 'your', 'yours', 'yourself']])
        third_person = len([w for w in words if w in ['he', 'she', 'they', 'him', 'her', 'them']])
        
        # Cognitive words
        cognitive_words = ['think', 'know', 'consider', 'understand', 'believe', 'realize']
        cognitive_count = sum(1 for w in words if w in cognitive_words)
        
        # Social words
        social_words = ['talk', 'share', 'friend', 'people', 'social', 'together']
        social_count = sum(1 for w in words if w in social_words)
        
        # Analytical thinking (articles, prepositions)
        analytical_words = ['the', 'a', 'an', 'in', 'on', 'at', 'by', 'for']
        analytical_count = sum(1 for w in words if w in analytical_words)
        
        return {
            'first_person_pronouns': round(first_person / word_count, 2),
            'second_person_pronouns': round(second_person / word_count, 2),
            'third_person_pronouns': round(third_person / word_count, 2),
            'cognitive_processing': round(cognitive_count / word_count, 2),
            'social_orientation': round(social_count / word_count, 2),
            'analytical_thinking': round(analytical_count / word_count, 2),
            'word_count': word_count,
            'avg_word_length': round(sum(len(w) for w in words) / word_count, 2) if word_count > 0 else 0
        }

    def detect_stress_patterns(self, text):
        """Detect stress and risk indicators using frequency analysis"""
        text_lower = text.lower()
        words = text_lower.split()
        word_count = max(len(words), 1)
        
        stress_indicators = ['stress', 'pressure', 'overwhelm', 'burden', 'exhausted', 'tired', 'burnt', 'struggle', 'hard', 'difficult', 'cannot', 'help']
        risk_indicators = ['suicide', 'harm', 'hurt', 'die', 'end', 'hopeless', 'kill', 'death', 'quit']
        
        stress_count = sum(text_lower.count(word) for word in stress_indicators)
        risk_count = sum(text_lower.count(word) for word in risk_indicators)
        
        # Exclamation marks and caps (emotional intensity)
        exclamations = text.count('!')
        caps_count = sum(1 for c in text if c.isupper())
        caps_ratio = caps_count / max(len(text), 1)
        
        # Calculate stress score normalized by word count to handle long texts
        stress_intensity = (stress_count * 0.2 + exclamations * 0.1 + caps_ratio) 
        stress_score = min(stress_intensity / (math.log10(word_count + 1) + 1), 1.0)

        
        risk_level = "high" if risk_count > 0 else "moderate" if stress_count > 3 else "low"
        
        return {
            'stress_score': round(stress_score, 2),
            'risk_level': risk_level,
            'stress_indicators_found': stress_count,
            'requires_attention': risk_count > 0
        }

    def analyze(self, text):
        """Complete text analysis"""
        return {
            "personality": self.predict_personality(text),
            "sentiment": self.predict_sentiment(text),
            "emotions": self.predict_emotions(text),
            "psycholinguistic": self.psycholinguistic_features(text),
            "stress_analysis": self.detect_stress_patterns(text)
        }
