from typing import List, Dict, Any
from sqlalchemy.orm import Session
from app.models.user import Investor
from app.models.business import Business, BusinessInvestorMatch

def calculate_investor_business_match(investor: Investor, business: Business) -> Dict[str, Any]:
    score = 60.0
    reasons = []

    # Category preference alignment
    pref_cats = [c.strip().lower() for c in investor.preferred_categories.split(",")]
    if any(c in business.category.lower() for c in pref_cats):
        score += 20.0
        reasons.append(f"Strong industry match with your priority: {business.category}")

    # State / Geographic preference alignment
    biz_state = business.location.state if business.location else "Tamil Nadu"
    pref_states = [s.strip().lower() for s in investor.preferred_states.split(",")]
    if any(s in biz_state.lower() for s in pref_states):
        score += 10.0
        reasons.append(f"Geographic focus in {biz_state}")

    # Financial / Growth alignment
    if business.health_score >= 80.0:
        score += 5.0
        reasons.append(f"High business operational health score ({int(business.health_score)}/100)")

    if business.trust_score >= 85.0:
        score += 5.0
        reasons.append(f"Verified rural trust score ({int(business.trust_score)}/100)")

    score = min(98.0, max(50.0, score))
    return {
        "match_percentage": round(score, 1),
        "match_reason": " • ".join(reasons) if reasons else "General rural enterprise alignment with fund guidelines"
    }
