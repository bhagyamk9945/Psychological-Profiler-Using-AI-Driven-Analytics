import numpy as np
from typing import Dict, Optional, Any

class MultimodalFusion:
    """
    Advanced multimodal fusion engine combining:
    - Text analysis
    - Audio/Voice analysis
    - Facial/Image analysis
    - Behavioral analysis
    
    Implements late fusion (prediction-level) and provides
    comprehensive psychological profiling.
    """
    
    def __init__(self):
        # Weights for different modalities (can be learned)
        self.modality_weights = {
            'text': 0.35,
            'audio': 0.25,
            'face': 0.25,
            'behavior': 0.15
        }
    
    def fuse_personality(self, text_result=None, behavior_result=None):
        """
        Fuse personality predictions from text and behavior
        """
        personality = {
            'Openness': 0.5,
            'Conscientiousness': 0.5,
            'Extraversion': 0.5,
            'Agreeableness': 0.5,
            'Neuroticism': 0.5
        }
        
        count = 0
        
        if text_result and 'personality' in text_result:
            text_personality = text_result['personality']
            for trait in personality.keys():
                if trait in text_personality:
                    personality[trait] = text_personality[trait] * self.modality_weights['text']
            count += self.modality_weights['text']
        
        # Behavior can modulate personality
        if behavior_result and 'detailed_analysis' in behavior_result:
            behavior_traits = behavior_result['detailed_analysis'].get('aggregated_traits', {})
            
            # Map behavior traits to Big Five
            # High focus + low impulsiveness -> Conscientiousness
            if 'focus' in behavior_traits:
                personality['Conscientiousness'] += behavior_traits['focus'] * self.modality_weights['behavior']
                count += self.modality_weights['behavior'] * 0.2
            
            # High anxiety -> Neuroticism
            if 'anxiety' in behavior_traits:
                personality['Neuroticism'] += behavior_traits['anxiety'] * self.modality_weights['behavior']
                count += self.modality_weights['behavior'] * 0.2
            
            # High confidence + low anxiety -> Extraversion
            if 'confidence' in behavior_traits:
                personality['Extraversion'] += behavior_traits['confidence'] * self.modality_weights['behavior']
                count += self.modality_weights['behavior'] * 0.2
        
        # Normalize
        if count > 0:
            for trait in personality:
                personality[trait] = round(min(personality[trait] / count, 1.0), 2)
        
        return personality
    
    def fuse_emotions(self, text_result=None, audio_result=None, face_result=None):
        """
        Fuse emotion predictions from multiple modalities
        """
        emotion_votes = {}
        total_weight = 0
        
        # Text emotions
        if text_result and 'emotions' in text_result:
            text_emotions = text_result['emotions']
            if 'dominant' in text_emotions:
                emotion = text_emotions['dominant']
                confidence = text_emotions.get('confidence', 0.5)
                emotion_votes[emotion] = emotion_votes.get(emotion, 0) + confidence * self.modality_weights['text']
                total_weight += self.modality_weights['text']
        
        # Audio emotions
        if audio_result and 'emotion' in audio_result:
            audio_emotion = audio_result['emotion']
            if 'label' in audio_emotion:
                emotion = audio_emotion['label']
                confidence = audio_emotion.get('confidence', 0.5)
                emotion_votes[emotion] = emotion_votes.get(emotion, 0) + confidence * self.modality_weights['audio']
                total_weight += self.modality_weights['audio']
        
        # Face emotions
        if face_result and 'emotion' in face_result:
            face_emotion = face_result['emotion']
            if 'label' in face_emotion:
                emotion = face_emotion['label']
                confidence = face_emotion.get('confidence', 0.5)
                emotion_votes[emotion] = emotion_votes.get(emotion, 0) + confidence * self.modality_weights['face']
                total_weight += self.modality_weights['face']
        
        if emotion_votes:
            # Get dominant emotion
            dominant_emotion = max(emotion_votes, key=emotion_votes.get)
            confidence = emotion_votes[dominant_emotion] / total_weight if total_weight > 0 else 0
            
            return {
                'dominant_emotion': dominant_emotion,
                'confidence': round(confidence, 2),
                'all_votes': {k: round(v / total_weight, 2) for k, v in emotion_votes.items()} if total_weight > 0 else {}
            }
        else:
            return {
                'dominant_emotion': 'neutral',
                'confidence': 0.0,
                'all_votes': {}
            }
    
    def calculate_stress_score(self, text_result=None, audio_result=None, 
                               face_result=None, behavior_result=None):
        """
        Calculate overall stress score from all modalities
        """
        stress_indicators = []
        
        # Text stress
        if text_result and 'stress_analysis' in text_result:
            stress_score = text_result['stress_analysis'].get('stress_score', 0)
            stress_indicators.append(stress_score * self.modality_weights['text'])
        
        # Audio stress
        if audio_result and 'stress_anxiety' in audio_result:
            stress_score = audio_result['stress_anxiety'].get('stress_score', 0)
            stress_indicators.append(stress_score * self.modality_weights['audio'])
        
        # Face fatigue (correlates with stress)
        if face_result and 'fatigue_alertness' in face_result:
            fatigue = face_result['fatigue_alertness']
            if fatigue.get('available'):
                fatigue_score = fatigue.get('fatigue_score', 0)
                stress_indicators.append(fatigue_score * self.modality_weights['face'])
        
        # Behavior anxiety
        if behavior_result and 'detailed_analysis' in behavior_result:
            behavior_traits = behavior_result['detailed_analysis'].get('aggregated_traits', {})
            anxiety = behavior_traits.get('anxiety', 0)
            stress_indicators.append(anxiety * self.modality_weights['behavior'])
        
        if stress_indicators:
            overall_stress = sum(stress_indicators) / len(stress_indicators)
        else:
            overall_stress = 0.0
        
        # Classify stress level
        if overall_stress > 0.7:
            level = "high"
        elif overall_stress > 0.4:
            level = "moderate"
        else:
            level = "low"
        
        return {
            'stress_score': round(overall_stress, 2),
            'stress_level': level,
            'contributing_factors': len(stress_indicators)
        }
    
    def calculate_engagement(self, face_result=None, behavior_result=None):
        """
        Calculate engagement and attentiveness
        """
        engagement_scores = []
        
        # Eye contact engagement
        if face_result and 'eye_contact' in face_result:
            eye_contact = face_result['eye_contact']
            if eye_contact.get('available'):
                engagement_scores.append(eye_contact.get('engagement_score', 0))
        
        # Alertness
        if face_result and 'fatigue_alertness' in face_result:
            alertness = face_result['fatigue_alertness']
            if alertness.get('available') and alertness.get('is_alert'):
                engagement_scores.append(0.8)
            elif alertness.get('available'):
                engagement_scores.append(0.3)
        
        # Behavioral attentiveness
        if behavior_result and 'detailed_analysis' in behavior_result:
            behavior_traits = behavior_result['detailed_analysis'].get('aggregated_traits', {})
            attentiveness = behavior_traits.get('attentiveness', 0)
            focus = behavior_traits.get('focus', 0)
            engagement_scores.append((attentiveness + focus) / 2)
        
        if engagement_scores:
            engagement = sum(engagement_scores) / len(engagement_scores)
        else:
            engagement = 0.5
        
        return {
            'engagement_score': round(engagement, 2),
            'engagement_level': 'high' if engagement > 0.7 else 'moderate' if engagement > 0.4 else 'low'
        }
    
    def calculate_social_confidence(self, text_result=None, audio_result=None, 
                                    face_result=None, behavior_result=None):
        """
        Estimate social confidence from multiple cues
        """
        confidence_indicators = []
        
        # Text: use of first-person, assertive language
        if text_result and 'psycholinguistic' in text_result:
            psycho = text_result['psycholinguistic']
            # High first-person can indicate self-focus (moderate confidence)
            # High social orientation indicates social engagement
            social_score = psycho.get('social_orientation', 0)
            confidence_indicators.append(social_score)
        
        # Audio: fluency, speaking rate
        if audio_result and 'speaking_analysis' in audio_result:
            speaking = audio_result['speaking_analysis']
            fluency = speaking.get('fluency_score', 0)
            confidence_indicators.append(fluency)
        
        # Face: direct eye contact
        if face_result and 'eye_contact' in face_result:
            eye_contact = face_result['eye_contact']
            if eye_contact.get('available') and eye_contact.get('direct_gaze'):
                confidence_indicators.append(0.8)
        
        # Behavior: confidence trait
        if behavior_result and 'detailed_analysis' in behavior_result:
            behavior_traits = behavior_result['detailed_analysis'].get('aggregated_traits', {})
            confidence = behavior_traits.get('confidence', 0)
            confidence_indicators.append(confidence)
        
        if confidence_indicators:
            social_confidence = sum(confidence_indicators) / len(confidence_indicators)
        else:
            social_confidence = 0.5
        
        return {
            'social_confidence_score': round(social_confidence, 2),
            'confidence_level': 'high' if social_confidence > 0.7 else 'moderate' if social_confidence > 0.4 else 'low'
        }
    
    def determine_cognitive_style(self, text_result=None, behavior_result=None):
        """
        Determine cognitive processing style (analytical vs intuitive)
        """
        analytical_indicators = []
        
        # Text: analytical thinking score
        if text_result and 'psycholinguistic' in text_result:
            psycho = text_result['psycholinguistic']
            analytical_score = psycho.get('analytical_thinking', 0)
            cognitive_score = psycho.get('cognitive_processing', 0)
            analytical_indicators.append((analytical_score + cognitive_score) / 2)
        
        # Behavior: decision style
        if behavior_result and 'detailed_analysis' in behavior_result:
            task_analysis = behavior_result['detailed_analysis'].get('task_analysis', {})
            if task_analysis:
                traits = task_analysis.get('traits', {})
                decision_style = traits.get('decision_style', 'balanced')
                analytical_score_behavior = traits.get('analytical_score', 0.5)
                analytical_indicators.append(analytical_score_behavior)
        
        if analytical_indicators:
            analytical_score = sum(analytical_indicators) / len(analytical_indicators)
        else:
            analytical_score = 0.5
        
        if analytical_score > 0.6:
            style = "analytical"
        elif analytical_score < 0.4:
            style = "intuitive"
        else:
            style = "balanced"
        
        return {
            'cognitive_style': style,
            'analytical_score': round(analytical_score, 2),
            'intuitive_score': round(1 - analytical_score, 2)
        }
    
    def generate_summary(self, fusion_results: Dict) -> str:
        """
        Generate human-readable psychological profile summary
        """
        parts = []
        
        # Personality
        personality = fusion_results.get('personality', {})
        high_traits = [trait for trait, score in personality.items() if score > 0.6]
        if high_traits:
            trait_str = ", ".join([t.lower() for t in high_traits])
            parts.append(f"You demonstrate high {trait_str}")
        
        # Emotions
        emotions = fusion_results.get('emotions', {})
        dominant = emotions.get('dominant_emotion', 'neutral')
        if dominant != 'neutral':
            parts.append(f"currently experiencing {dominant}")
        
        # Stress
        stress = fusion_results.get('stress', {})
        stress_level = stress.get('stress_level', 'low')
        if stress_level == 'high':
            parts.append("with elevated stress levels")
        elif stress_level == 'low':
            parts.append("with minimal stress")
        
        # Social confidence
        social = fusion_results.get('social_confidence', {})
        conf_level = social.get('confidence_level', 'moderate')
        parts.append(f"{conf_level} social confidence")
        
        # Cognitive style
        cognitive = fusion_results.get('cognitive_style', {})
        style = cognitive.get('cognitive_style', 'balanced')
        parts.append(f"and a {style} cognitive processing style")
        
        if parts:
            summary = ". ".join([p.capitalize() if i == 0 else p for i, p in enumerate(parts)]) + "."
        else:
            summary = "Insufficient data for comprehensive psychological profiling."
        
        return summary
    
    def fuse(self, text_result=None, audio_result=None, face_result=None, behavior_result=None):
        """
        Main fusion method - combines all modality results
        
        Returns comprehensive psychological profile
        """
        fusion_results = {
            'personality': self.fuse_personality(text_result, behavior_result),
            'emotions': self.fuse_emotions(text_result, audio_result, face_result),
            'stress': self.calculate_stress_score(text_result, audio_result, face_result, behavior_result),
            'engagement': self.calculate_engagement(face_result, behavior_result),
            'social_confidence': self.calculate_social_confidence(text_result, audio_result, face_result, behavior_result),
            'cognitive_style': self.determine_cognitive_style(text_result, behavior_result),
        }
        
        # Add behavioral stability if available
        if behavior_result and 'detailed_analysis' in behavior_result:
            behavior_traits = behavior_result['detailed_analysis'].get('aggregated_traits', {})
            fusion_results['behavioral_stability'] = behavior_traits.get('behavioral_stability', 0.5)
        
        # Generate summary
        fusion_results['summary'] = self.generate_summary(fusion_results)
        
        # Add metadata
        fusion_results['modalities_used'] = []
        if text_result:
            fusion_results['modalities_used'].append('text')
        if audio_result:
            fusion_results['modalities_used'].append('audio')
        if face_result:
            fusion_results['modalities_used'].append('face')
        if behavior_result:
            fusion_results['modalities_used'].append('behavior')
        
        return fusion_results
