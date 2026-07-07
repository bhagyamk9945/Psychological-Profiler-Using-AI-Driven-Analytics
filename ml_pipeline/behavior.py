import pickle
import numpy as np
import os
from typing import List, Dict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "../models/behaviour_model.pkl")

class BehaviorAnalyzer:
    def __init__(self):
        self.model = None
        self._load_model()

    def _load_model(self):
        if os.path.exists(MODEL_PATH):
            try:
                with open(MODEL_PATH, "rb") as f:
                    self.model = pickle.load(f)
            except Exception as e:
                print(f"Warning: Could not load behavior model: {e}")

    def analyze_typing_behavior(self, typing_speed: float, error_rate: float, 
                                dwell_time: float = 0, flight_time: float = 0):
        """
        Analyze typing behavior patterns
        
        Args:
            typing_speed: Words per minute
            error_rate: Percentage of errors/corrections
            dwell_time: Average key press duration (ms)
            flight_time: Average time between key presses (ms)
        """
        # Normalize metrics
        speed_score = min(typing_speed / 100, 1.0)  # 100 WPM = 1.0
        error_score = min(error_rate / 20, 1.0)  # 20% error = 1.0
        
        # Infer psychological traits
        traits = {}
        
        # Confidence: High speed + low errors = confident
        confidence = speed_score * (1 - error_score)
        traits['confidence'] = round(confidence, 2)
        
        # Anxiety: High errors + variable timing
        anxiety = error_score * 0.7
        if dwell_time > 150:  # Long key presses = hesitation
            anxiety += 0.3
        traits['anxiety'] = round(min(anxiety, 1.0), 2)
        
        # Cognitive load: Slow speed + high errors
        cognitive_load = (1 - speed_score) * 0.5 + error_score * 0.5
        traits['cognitive_load'] = round(cognitive_load, 2)
        
        # Focus: Consistent timing + moderate speed
        focus = speed_score * 0.6 + (1 - error_score) * 0.4
        traits['focus'] = round(focus, 2)
        
        # Impulsiveness: Very high speed + high errors
        impulsiveness = 0.0
        if typing_speed > 80 and error_rate > 10:
            impulsiveness = 0.7
        traits['impulsiveness'] = round(impulsiveness, 2)
        
        return {
            'traits': traits,
            'metrics': {
                'typing_speed_wpm': typing_speed,
                'error_rate_percent': error_rate,
                'dwell_time_ms': dwell_time,
                'flight_time_ms': flight_time
            }
        }

    def analyze_mouse_behavior(self, mouse_speed: float, click_accuracy: float = 0.8,
                               idle_time: float = 0, movement_smoothness: float = 0.5):
        """
        Analyze mouse movement patterns
        
        Args:
            mouse_speed: Average pixels per second
            click_accuracy: Accuracy of clicks (0-1)
            idle_time: Percentage of idle time
            movement_smoothness: How smooth movements are (0-1)
        """
        # Normalize
        speed_norm = min(mouse_speed / 1000, 1.0)
        
        traits = {}
        
        # Attentiveness: Low idle + accurate clicks
        attentiveness = (1 - idle_time) * 0.6 + click_accuracy * 0.4
        traits['attentiveness'] = round(attentiveness, 2)
        
        # Impulsiveness: Fast erratic movements
        impulsiveness = speed_norm * (1 - movement_smoothness)
        traits['impulsiveness'] = round(impulsiveness, 2)
        
        # Stress: Fast + inaccurate
        stress = speed_norm * 0.5 + (1 - click_accuracy) * 0.5
        traits['stress'] = round(stress, 2)
        
        # Self-control: Smooth + accurate
        self_control = movement_smoothness * 0.5 + click_accuracy * 0.5
        traits['self_control'] = round(self_control, 2)
        
        return {
            'traits': traits,
            'metrics': {
                'mouse_speed': mouse_speed,
                'click_accuracy': click_accuracy,
                'idle_time_percent': idle_time * 100,
                'movement_smoothness': movement_smoothness
            }
        }

    def analyze_task_behavior(self, reaction_time: float, task_switches: int,
                              completion_rate: float = 1.0, consistency_score: float = 0.8):
        """
        Analyze task completion and switching behavior
        
        Args:
            reaction_time: Average reaction time in ms
            task_switches: Number of task switches
            completion_rate: Percentage of completed tasks
            consistency_score: How consistent performance is
        """
        traits = {}
        
        # Focus: Low task switches + high completion
        focus = (1 - min(task_switches / 20, 1.0)) * 0.5 + completion_rate * 0.5
        traits['focus'] = round(focus, 2)
        
        # Impulsiveness: Many switches + fast reactions
        impulsiveness = min(task_switches / 15, 1.0) * 0.6
        if reaction_time < 300:
            impulsiveness += 0.4
        traits['impulsiveness'] = round(min(impulsiveness, 1.0), 2)
        
        # Decision style: Fast = intuitive, Slow = analytical
        if reaction_time < 500:
            decision_style = "intuitive"
            decision_score = 0.3
        elif reaction_time > 1000:
            decision_style = "analytical"
            decision_score = 0.8
        else:
            decision_style = "balanced"
            decision_score = 0.5
        
        traits['decision_style'] = decision_style
        traits['analytical_score'] = decision_score
        
        # Stability: High consistency + completion
        stability = consistency_score * 0.6 + completion_rate * 0.4
        traits['behavioral_stability'] = round(stability, 2)
        
        return {
            'traits': traits,
            'metrics': {
                'reaction_time_ms': reaction_time,
                'task_switches': task_switches,
                'completion_rate': completion_rate,
                'consistency_score': consistency_score
            }
        }

    def predict_traits(self, features: List[float]):
        """Legacy method for model-based prediction"""
        if not self.model:
            return {"trait_index": -1, "status": "model_missing"}

        try:
            # Pad to expected size
            real_features = list(features)
            padded_features = real_features + [0.0] * (10 - len(real_features))
            
            feature_arr = np.array([padded_features])
            pred = self.model.predict(feature_arr)
            return {"trait_index": int(pred[0]), "status": "success"}
        except Exception as e:
            print(f"Error in model prediction: {e}")
            return {"trait_index": -1, "status": "error", "message": str(e)}

    def comprehensive_analysis(self, typing_speed: float = 50, error_rate: float = 5,
                              mouse_speed: float = 500, reaction_time: float = 600,
                              task_switches: int = 5):
        """
        Comprehensive behavioral analysis combining all metrics
        """
        typing_analysis = self.analyze_typing_behavior(typing_speed, error_rate)
        mouse_analysis = self.analyze_mouse_behavior(mouse_speed)
        task_analysis = self.analyze_task_behavior(reaction_time, task_switches)
        
        # Aggregate traits
        all_traits = {}
        
        # Average overlapping traits
        for key in ['confidence', 'anxiety', 'focus', 'impulsiveness']:
            values = []
            if key in typing_analysis['traits']:
                values.append(typing_analysis['traits'][key])
            if key in mouse_analysis['traits']:
                values.append(mouse_analysis['traits'][key])
            if key in task_analysis['traits']:
                values.append(task_analysis['traits'][key])
            
            if values:
                all_traits[key] = round(sum(values) / len(values), 2)
        
        # Add unique traits
        all_traits['cognitive_load'] = typing_analysis['traits'].get('cognitive_load', 0)
        all_traits['attentiveness'] = mouse_analysis['traits'].get('attentiveness', 0)
        all_traits['self_control'] = mouse_analysis['traits'].get('self_control', 0)
        all_traits['decision_style'] = task_analysis['traits'].get('decision_style', 'balanced')
        all_traits['behavioral_stability'] = task_analysis['traits'].get('behavioral_stability', 0)
        
        return {
            'aggregated_traits': all_traits,
            'typing_analysis': typing_analysis,
            'mouse_analysis': mouse_analysis,
            'task_analysis': task_analysis
        }

    def analyze(self, typing_speed: float, error_rate: float, mouse_speed: float):
        """Simple analysis interface for API"""
        return {
            "behavior_prediction": self.predict_traits([typing_speed, error_rate, mouse_speed]),
            "detailed_analysis": self.comprehensive_analysis(typing_speed, error_rate, mouse_speed)
        }
