import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

def generate_synthetic_crash_data(n_samples: int = 800, random_state: int = 42) -> pd.DataFrame:
    """
    Generates synthetic crash kinematics data grounded in Advanced Automatic
    Collision Notification (AACN) biomechanical thresholds.
    """
    rng = np.random.default_rng(random_state)

    vehicle_type = rng.choice(["Two-Wheeler", "Four-Wheeler"], size=n_samples, p=[0.55, 0.45])
    impact_angle = rng.choice(["Frontal", "Lateral", "Rollover", "Skid/Slide"], size=n_samples)
    impact_speed = rng.uniform(20, 120, size=n_samples)

    # Delta-V and Peak G-Force correlate with speed, angle, and lack of cabin protection
    delta_v = impact_speed * rng.uniform(0.45, 0.85, size=n_samples)
    peak_g = (delta_v / 6.5) + rng.normal(0, 1.4, size=n_samples)
    peak_g = np.clip(peak_g, 1.5, 28.0)

    risk_labels = []
    for v_type, angle, speed, dv, g in zip(vehicle_type, impact_angle, impact_speed, delta_v, peak_g):
        # Biomechanical risk heuristics (for PoC simulation)
        if g >= 11.0 or (dv >= 55 and angle in ["Frontal", "Lateral"]):
            risk_labels.append("High Torso / Internal Hemorrhage Risk")
        elif (v_type == "Two-Wheeler" and speed >= 45) or angle == "Rollover" or g >= 8.0:
            risk_labels.append("High Cranial / Neuro-Trauma Risk")
        elif g >= 4.0 or speed >= 35:
            risk_labels.append("Moderate Orthopedic / Soft-Tissue Risk")
        else:
            risk_labels.append("Low Biomechanical Trauma Probability")

    df = pd.DataFrame({
        "vehicle_type": vehicle_type,
        "impact_angle": impact_angle,
        "impact_speed_kmh": np.round(impact_speed, 1),
        "delta_v_kmh": np.round(delta_v, 1),
        "peak_g_force": np.round(peak_g, 2),
        "risk_zone": risk_labels,
    })
    return df


class TraumaBiomechanicsPredictor:
    def __init__(self):
        self.df = generate_synthetic_crash_data()
        self.feature_cols = ["impact_speed_kmh", "delta_v_kmh", "peak_g_force", "is_two_wheeler", "angle_code"]
        self.angle_map = {"Frontal": 0, "Lateral": 1, "Rollover": 2, "Skid/Slide": 3}

        X = self._encode_features(self.df)
        y = self.df["risk_zone"]

        self.clf = RandomForestClassifier(n_estimators=120, max_depth=8, random_state=42)
        self.cv_accuracy = float(np.mean(cross_val_score(self.clf, X, y, cv=5)))
        self.clf.fit(X, y)

    def _encode_features(self, df_in: pd.DataFrame) -> pd.DataFrame:
        out = pd.DataFrame()
        out["impact_speed_kmh"] = df_in["impact_speed_kmh"]
        out["delta_v_kmh"] = df_in["delta_v_kmh"]
        out["peak_g_force"] = df_in["peak_g_force"]
        out["is_two_wheeler"] = (df_in["vehicle_type"] == "Two-Wheeler").astype(int)
        out["angle_code"] = df_in["impact_angle"].map(self.angle_map).fillna(0)
        return out

    def predict_trauma_profile(self, vehicle_type: str, impact_angle: str,
                               impact_speed_kmh: float, delta_v_kmh: float, peak_g_force: float) -> dict:
        sample = pd.DataFrame([{
            "vehicle_type": vehicle_type,
            "impact_angle": impact_angle,
            "impact_speed_kmh": impact_speed_kmh,
            "delta_v_kmh": delta_v_kmh,
            "peak_g_force": peak_g_force,
        }])
        X_sample = self._encode_features(sample)
        predicted_zone = self.clf.predict(X_sample)[0]
        probabilities = self.clf.predict_proba(X_sample)[0]
        confidence = float(np.max(probabilities)) * 100

        # Map predicted biomechanical risk to required hospital resources
        resource_map = {
            "High Torso / Internal Hemorrhage Risk": {
                "requires_ot": True,
                "requires_surgeon": True,
                "requires_ct": True,
                "requires_neuro": False,
                "blood_units_needed": 4,
                "triage_level": "CRITICAL (Red — Immediate Surgical & Blood Mobilization)"
            },
            "High Cranial / Neuro-Trauma Risk": {
                "requires_ot": True,
                "requires_surgeon": True,
                "requires_ct": True,
                "requires_neuro": True,
                "blood_units_needed": 2,
                "triage_level": "CRITICAL (Red — Immediate Neuro-CT & Surgical Readiness)"
            },
            "Moderate Orthopedic / Soft-Tissue Risk": {
                "requires_ot": False,
                "requires_surgeon": True,
                "requires_ct": True,
                "requires_neuro": False,
                "blood_units_needed": 1,
                "triage_level": "URGENT (Yellow — Trauma ER Evaluation)"
            },
            "Low Biomechanical Trauma Probability": {
                "requires_ot": False,
                "requires_surgeon": False,
                "requires_ct": False,
                "requires_neuro": False,
                "blood_units_needed": 0,
                "triage_level": "MINOR (Green — Voice Check / Tele-Triage)"
            }
        }

        return {
            "predicted_zone": predicted_zone,
            "probability_pct": round(confidence, 1),
            "model_cv_accuracy_pct": round(self.cv_accuracy * 100, 1),
            "resources": resource_map[predicted_zone]
        }


if __name__ == "__main__":
    predictor = TraumaBiomechanicsPredictor()
    print(f"5-Fold Cross-Validation Accuracy (Synthetic AACN Dataset): {predictor.cv_accuracy * 100:.2f}%")
    test = predictor.predict_trauma_profile("Four-Wheeler", "Frontal", 92.0, 62.0, 14.5)
    print("Sample High-Speed Prediction:", test)