import joblib
import pandas as pd


class MLPredictor:
    def __init__(self):
        self.education_model = joblib.load("model/education_model.pkl")
        self.home_model = joblib.load("model/home_model.pkl")
        self.personal_model = joblib.load("model/personal_model.pkl")

    def predict(self, loan_type: str, user_profile: dict):
        """
        Predict eligibility probability based on loan type
        """
        df = pd.DataFrame([user_profile])

        if loan_type == "Education":
            prob = self.education_model.predict_proba(df)[0][1]
        elif loan_type == "Home":
            prob = self.home_model.predict_proba(df)[0][1]
        elif loan_type == "Personal":
            prob = self.personal_model.predict_proba(df)[0][1]
        else:
            raise ValueError("Invalid loan type")

        return float(prob)
