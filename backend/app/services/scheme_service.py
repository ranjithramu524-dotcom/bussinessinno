from typing import List, Dict, Any
from sqlalchemy.orm import Session
from app.models.schemes import GovernmentScheme, SchemeMatch
from app.models.business import Business

def evaluate_and_rank_schemes(db: Session, business: Business) -> List[Dict[str, Any]]:
    all_schemes = db.query(GovernmentScheme).filter(GovernmentScheme.is_active == True).all()
    results = []

    biz_cat = business.category.lower()
    biz_state = business.location.state if business.location else "Tamil Nadu"
    annual_rev = business.annual_revenue or 450000.0

    for s in all_schemes:
        match_score = 50.0
        reasons = []

        # Category match
        if s.category.lower() in biz_cat or biz_cat in s.category.lower():
            match_score += 30.0
            reasons.append(f"Direct sector alignment with {s.category}")
        elif "all" in s.category.lower() or "msme" in s.category.lower():
            match_score += 15.0
            reasons.append("Universal micro-enterprise subsidy eligibility")

        # State match
        if s.state.lower() == "all india" or s.state.lower() in biz_state.lower():
            match_score += 15.0
            reasons.append(f"Geographic eligibility in {biz_state}")
        else:
            match_score -= 20.0

        # Revenue limit match
        if s.income_limit and annual_rev <= s.income_limit:
            match_score += 5.0
            reasons.append(f"Revenue is within ceiling limit of ₹{s.income_limit:,.0f}")

        match_score = min(98.0, max(40.0, match_score))

        potential_benefit = f"Up to {int(s.subsidy_percentage)}% capital grant (max ₹{s.max_support_amount:,.0f})"
        
        results.append({
            "scheme": s,
            "match_score": round(match_score, 1),
            "why_matched": " • ".join(reasons) if reasons else "Eligible under general rural enterprise provisions",
            "potential_benefit": potential_benefit
        })

    # Sort descending by match score
    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results
