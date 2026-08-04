class ThreatScoringEngine:
    @staticmethod
    def calculate_score(risk_factors, live_apis_used=True, missing_api_reasons=None):
        """
        Calculates a deterministic threat score (0-100), verdict (SAFE/SUSPICIOUS/UNSAFE),
        and confidence score (0-100) based on weighted parameters.
        """
        if missing_api_reasons is None:
            missing_api_reasons = []

        total_risk = 0
        
        # Aggregate risk weights
        for factor in risk_factors:
            weight = factor.get('weight', 0)
            triggered = factor.get('triggered', False)
            if triggered:
                total_risk += weight

        # Clamp risk score between 0 and 100
        risk_score = max(0, min(100, total_risk))

        # Determine Verdict
        if risk_score <= 25:
            verdict = "SAFE"
        elif risk_score <= 65:
            verdict = "SUSPICIOUS"
        else:
            verdict = "UNSAFE"

        # Calculate Confidence Score
        if live_apis_used:
            confidence_score = 95
            confidence_explanation = "High Confidence: Analysis performed using live security APIs, SSL inspection, and domain verification."
        else:
            confidence_score = 65
            reason_str = ", ".join(missing_api_reasons) if missing_api_reasons else "API keys not configured."
            confidence_explanation = f"Moderate Confidence (65%): Analysis performed using heuristic static analysis and local rules because live API key is unavailable ({reason_str})."

        return {
            "risk_score": risk_score,
            "verdict": verdict,
            "confidence_score": confidence_score,
            "confidence_explanation": confidence_explanation
        }
