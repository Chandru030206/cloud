def get_recommendation(prediction: int, probability: float) -> str:
    """
    Provides health recommendations based on the prediction results.
    """
    if prediction == 1:
        if probability > 0.8:
            return (
                "High Risk: Please consult a healthcare professional immediately. "
                "Monitor your blood sugar levels closely, maintain a balanced diet, "
                "and incorporate regular physical activity."
            )
        else:
            return (
                "Moderate Risk: It is advisable to schedule a check-up with your doctor. "
                "Focus on reducing sugar intake, increasing fiber, and daily exercise."
            )
    else:
        if probability < 0.2:
            return (
                "Low Risk: Great job! Maintain your healthy lifestyle by eating whole foods, "
                "staying hydrated, and regular cardio exercise."
            )
        else:
            return (
                "Potential Risk: While currently low risk, stay mindful of your lifestyle choices. "
                "Regular screenings and a balanced diet are recommended for long-term health."
            )
