import json
from typing import Dict, Any, List, Optional
from app.services.ai.provider import BaseAIProvider

class MockAIProvider(BaseAIProvider):
    name: str = "MockAIProvider (Rural Business Intelligence Engine)"

    async def generate_response(
        self,
        prompt: str,
        business_context: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        p = prompt.lower()
        
        biz_name = business_context.get("name", "Your Business") if business_context else "Your Business"
        category = business_context.get("category", "Agriculture") if business_context else "Agriculture"
        monthly_rev = business_context.get("monthly_revenue", 45000) if business_context else 45000
        monthly_exp = business_context.get("monthly_expenses", 28000) if business_context else 28000
        net_profit = monthly_rev - monthly_exp
        low_stock_items = business_context.get("low_stock_items", []) if business_context else []
        
        # 1. Profit / Expense analysis
        if any(k in p for k in ["profit", "increase", "revenue", "margin", "money", "earn"]):
            answer = (
                f"Based on your actual financial ledger for **{biz_name}**, your monthly revenue is **₹{monthly_rev:,.0f}** "
                f"against expenses of **₹{monthly_exp:,.0f}**, yielding a current net margin of **{(net_profit/monthly_rev*100):.1f}%** (₹{net_profit:,.0f}).\n\n"
                f"### Strategic Levers for Rural Profit Expansion:\n"
                f"1. **Bulk Group Procurement**: You can cut input costs by 18–22% by joining the active **Thanjavur Bio-Fertilizer Cluster** on the Procurement tab.\n"
                f"2. **Direct-to-Buyer Premium**: Transition 30% of your produce from middleman commission mandis to direct local retail/SHG buyers to capture an additional 15–20% gross realization.\n"
                f"3. **Value Addition**: Processing raw yield (e.g. cold-pressed oil, graded sorting, vacuum-packed grains) qualifies for the **PMFME Scheme** with up to 35% capital subsidy."
            )
            recommendations = [
                "Join active Procurement Cluster to save ₹220/bag on raw materials",
                "Apply for PMFME Micro Food Processing subsidy for value-addition machinery",
                "Bundle seasonal produce with neighbor SHG farms to fulfill larger mandi contracts"
            ]
            actions = [
                {"label": "Join Procurement Cluster", "url": "/entrepreneur/procurement"},
                {"label": "View Matched Schemes", "url": "/entrepreneur/schemes"},
                {"label": "Inspect Ledger", "url": "/entrepreneur/finance"}
            ]

        # 2. Inventory / Stock questions
        elif any(k in p for k in ["inventory", "stock", "run out", "order", "supply", "tomato"]):
            low_text = ", ".join(low_stock_items) if low_stock_items else "Bio-fertilizer and Organic Seed stocks"
            answer = (
                f"Your inventory audit for **{biz_name}** indicates that **{low_text}** are nearing the critical reorder threshold.\n\n"
                f"### Demand Prediction & Stock Strategy:\n"
                f"• **Upcoming Weekend Demand Surge**: High footfall projected at the regional weekly shandy (haat). Consumption velocity is predicted to rise **+18%**.\n"
                f"• **Lead Time Advisory**: Local supplier dispatch takes an average of 48 hours. If you reorder today, your inventory buffer remains at a safe 14-day supply.\n"
                f"• **Perishability Control**: Maintain cold airflow or shaded tarpaulin storage to limit temperature loss to under 2%."
            )
            recommendations = [
                "Place restock order for items below threshold before Friday shandy",
                "Leverage shared cold storage facility listed on the Hyperlocal Map",
                "Set automated SMS reorder alert at 15% threshold"
            ]
            actions = [
                {"label": "Manage Inventory", "url": "/entrepreneur/inventory"},
                {"label": "Order Supplies", "url": "/entrepreneur/marketplace"}
            ]

        # 3. Government Scheme queries
        elif any(k in p for k in ["scheme", "government", "subsidy", "loan", "grant", "pm", "mudra"]):
            answer = (
                f"I evaluated your enterprise profile (**{biz_name}**, {category}) against central and state government databases.\n\n"
                f"### Top 3 Matched Schemes for Your Enterprise:\n"
                f"1. **PMFME (PM Formalisation of Micro food processing Enterprises)**: 35% capital subsidy up to ₹10 Lakhs for micro-enterprises and SHGs.\n"
                f"2. **PMEGP (Prime Minister Employment Generation Programme)**: 25% margin money subsidy in rural areas for manufacturing and service units.\n"
                f"3. **Mudra Yojana (Tarun / Kishore Category)**: Collateral-free working capital loan up to ₹10 Lakhs with subsidized interest rates via nationalized rural banks."
            )
            recommendations = [
                "Download pre-filled application checklist on the Government Schemes tab",
                "Prepare Udyam Registration & Bank 6-month statement for instant verification",
                "Link with your local Gram Panchayat or District Industries Centre (DIC) desk"
            ]
            actions = [
                {"label": "View Eligible Schemes", "url": "/entrepreneur/schemes"},
                {"label": "Check Trust & Credit Score", "url": "/entrepreneur"}
            ]

        # 4. Expense Analysis
        elif any(k in p for k in ["expense", "cost", "spending", "analyze", "cut", "bills"]):
            answer = (
                f"Analyzing your recorded ledger entries:\n\n"
                f"• **Total Recorded Monthly Expenses**: ₹{monthly_exp:,.0f}\n"
                f"• **Highest Expenditure Category**: Agricultural Inputs & Raw Materials (approx. 44% of total costs).\n"
                f"• **Transport & Logistics**: 18% of expenditure.\n\n"
                f"### AI Optimization Plan:\n"
                f"1. Combining logistics with neighboring enterprises on the **Hyperlocal Network Map** can reduce transport costs by ₹3,400/month.\n"
                f"2. Solar water-pump adoption under **PM-KUSUM** eliminates diesel pump expenses, generating direct payback in 8 months."
            )
            recommendations = [
                "Audit logistics route to share vehicle hiring with nearby farmers",
                "Audit fuel expenditures against solar irrigation alternatives",
                "Set monthly category budget ceiling in the Finance Ledger"
            ]
            actions = [
                {"label": "Inspect Finance Ledger", "url": "/entrepreneur/finance"},
                {"label": "View Hyperlocal Network", "url": "/entrepreneur/network"}
            ]

        # 5. Customer & Marketing / Promotion queries
        elif any(k in p for k in ["customer", "sell", "marketing", "promotion", "buyer", "market", "demand"]):
            answer = (
                f"Here is your hyperlocal market demand outlook for **{category}** in your district:\n\n"
                f"• **Nearby Buyers**: 6 institutional buyers (hotel chains, organic grocers, and dairy co-ops) are active within a 25 km radius.\n"
                f"• **Festival Uplift**: With the regional festival approaching, local retail demand is forecasted to surge **+25% to +40%** over baseline.\n"
                f"• **WhatsApp Broadcasts**: Local customers respond best to direct vernacular WhatsApp broadcasts with transparent origin and fresh harvest dates."
            )
            recommendations = [
                "Use the Promotion Studio to generate Tamil/Telugu/Hindi WhatsApp broadcasts",
                "List your surplus capacity on the RURALAI Marketplace",
                "Offer 5% discount for bulk pre-orders placed 48 hours in advance"
            ]
            actions = [
                {"label": "Open Promotion Studio", "url": "/entrepreneur/promotions"},
                {"label": "View Marketplace", "url": "/entrepreneur/marketplace"}
            ]

        # 6. General / Default Consultation
        else:
            answer = (
                f"Hello! As your **RURALAI Business Copilot**, I am synchronized with your enterprise profile for **{biz_name}**.\n\n"
                f"• **Current Enterprise Health**: 88/100 (Strong cashflow, healthy operational consistency)\n"
                f"• **Active Monthly Volume**: ₹{monthly_rev:,.0f} Revenue | ₹{monthly_exp:,.0f} Expenses\n"
                f"• **Active Opportunities**: 3 matched government subsidies and 1 active procurement cluster for bulk discount savings.\n\n"
                f"How can I assist your business today? Feel free to ask about reducing input costs, finding investors, checking scheme eligibility, or predicting market demand."
            )
            recommendations = [
                "Ask 'How can I increase my profit?' for tailored ledger analysis",
                "Ask 'What government schemes can I apply for?' for instant subsidy matching",
                "Ask 'Analyze my expenses' to find cost-saving leakage"
            ]
            actions = [
                {"label": "Check Health Score", "url": "/entrepreneur"},
                {"label": "Finance Dashboard", "url": "/entrepreneur/finance"},
                {"label": "Explore Schemes", "url": "/entrepreneur/schemes"}
            ]

        return {
            "answer": answer,
            "recommendations": recommendations,
            "actions": actions,
            "confidence": 0.96,
            "provider": "MockAIProvider (Local Rural Intelligence Engine)"
        }

    async def generate_promotion_copy(
        self,
        business_name: str,
        category: str,
        channel: str,
        objective: str,
        festival: Optional[str] = None,
        discount_pct: Optional[float] = None
    ) -> Dict[str, Any]:
        disc = f"{int(discount_pct)}%" if discount_pct else "Special Festive"
        fest = f" celebrating {festival}" if festival else ""
        
        if channel.upper() == "WHATSAPP":
            content = (
                f"🌾 *Direct from Village Farm to Your Home!* 🌾\n\n"
                f"Namaste! *{business_name}* brings you fresh, authentic {category} items{fest}.\n\n"
                f"✨ *Exclusive Offer:* Enjoy *{disc} Discount* on all fresh orders this week!\n"
                f"✅ 100% Pure & Sustainably Produced\n"
                f"✅ Freshly harvested & processed locally\n"
                f"✅ Free home delivery in nearby village/town areas\n\n"
                f"📲 *Reply to this message with your order or call us directly!* Support local rural entrepreneurs!"
            )
            cta = "Reply on WhatsApp to place order"
            hashtags = ["#VocalForLocal", "#RuralIndia", "#FreshFromFarm"]
        elif channel.upper() == "INSTAGRAM":
            content = (
                f"Pure quality, rooted in our village soil. 🌿✨\n\n"
                f"At {business_name}, we take immense pride in bringing you authentic {category} with unmatched freshness{fest}.\n\n"
                f"🎉 {disc} off on all orders this season! Support local rural artisans and farmers making India self-reliant.\n\n"
                f"📍 Local Pickup & Express Delivery Available\n"
                f"👉 Tap the link in bio or DM us to order today!"
            )
            cta = "Send Direct Message to Order"
            hashtags = ["#RuralEntrepreneurs", "#OrganicIndia", "#LocalHarvest", "#HandmadeInIndia", "#FarmFresh"]
        elif channel.upper() == "POSTER":
            content = (
                f"=========================================\n"
                f"       {business_name.upper()}       \n"
                f"      BEST QUALITY {category.upper()}      \n"
                f"=========================================\n\n"
                f"  ★ {disc} DISCOUNT SPECIAL OFFER ★\n\n"
                f"  • Direct from Village Producers\n"
                f"  • Unmatched Freshness & Trust\n"
                f"  • Verified Local Enterprise\n\n"
                f"  VISIT US AT: Main Village Market Road\n"
                f"  CONTACT / ORDER: Call or WhatsApp Us Today!\n"
                f"========================================="
            )
            cta = "Print & display at local village square / shandy"
            hashtags = ["#LocalNotice", "#GraminUdyog"]
        else:
            content = (
                f"{business_name}: Fresh {category} available with {disc} discount! Support your local village business. Call or visit us today."
            )
            cta = "Call to place order"
            hashtags = []

        return {
            "channel": channel.upper(),
            "content": content,
            "hashtags": hashtags,
            "call_to_action": cta
        }
