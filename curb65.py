def calculate_curb65(confusion: bool, bun_over_19: bool, resp_rate_30_or_more: bool, low_bp: bool, age_65_or_older: bool) -> dict:
    """
    Calculates the CURB-65 score for Community-Acquired Pneumonia (CAP) severity.
    """
    score = sum([confusion, bun_over_19, resp_rate_30_or_more, low_bp, age_65_or_older])
    
    if score <= 1:
        risk = "Low Risk (0.6% - 2.7% 30-day mortality)"
        recommendation = "Consider outpatient treatment."
    elif score == 2:
        risk = "Moderate Risk (6.8% 30-day mortality)"
        recommendation = "Consider short inpatient stay or closely supervised outpatient treatment."
    else:
        risk = "High Risk (14.0% - 27.8% 30-day mortality)"
        recommendation = "Hospitalize; consider ICU admission if score is 4 or 5."
        
    return {
        "score": score,
        "risk_group": risk,
        "recommendation": recommendation
    }

if __name__ == "__main__":
    patient = calculate_curb65(confusion=False, bun_over_19=True, resp_rate_30_or_more=False, low_bp=False, age_65_or_older=True)
    print(f"CURB-65 Score: {patient['score']} | {patient['recommendation']}")
