import sys
import os
from datetime import datetime, date, timedelta
import random

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal, engine, Base
from app.models.user import User, RoleEnum, Entrepreneur, Investor
from app.models.business import Location, Business, TrustScore, Rating, BusinessInvestorMatch
from app.models.finance import Transaction, TransactionType, PaymentMode, Expense, Revenue
from app.models.inventory import Inventory
from app.models.marketplace import Supplier, Product, Order
from app.models.procurement import Cluster, BulkOrder, BulkOrderMember
from app.models.schemes import GovernmentScheme, SchemeMatch
from app.models.ai import AIConsultation, AIReport, AuditLog
from app.models.community import SHGGroup, SHGMember
from app.models.operations import Notification, NotificationType, WeatherAlert, Festival, Promotion, Dispute
from app.utils.security import get_password_hash

# Ensure all tables exist
Base.metadata.create_all(bind=engine)

def seed_database():
    db = SessionLocal()
    try:
        # Check if already seeded
        existing_users = db.query(User).count()
        if existing_users >= 30:
            print(f"Database already populated ({existing_users} users found). Skipping seed.")
            return

        print("Seeding RURALAI database with realistic Indian rural data...")
        default_pwd = get_password_hash("RuralAI@2025")

        # -------------------------------------------------------------------
        # 1. ADMIN USER
        # -------------------------------------------------------------------
        admin_user = User(
            email="admin@ruralai.org",
            hashed_password=default_pwd,
            full_name="Dr. Meenakshi Sundaram",
            phone="+91 94431 82910",
            role=RoleEnum.ADMIN,
            is_active=True,
            is_verified=True,
            preferred_language="en"
        )
        db.add(admin_user)

        # -------------------------------------------------------------------
        # 2. KEY PROTAGONIST ENTREPRENEUR: Arun Kumar
        # -------------------------------------------------------------------
        arun_user = User(
            email="arun@ruralai.org",
            hashed_password=default_pwd,
            full_name="Arun Kumar",
            phone="+91 98421 55301",
            role=RoleEnum.ENTREPRENEUR,
            is_active=True,
            is_verified=True,
            preferred_language="ta"
        )
        db.add(arun_user)
        db.flush()

        arun_loc = Location(
            village="Papanasam",
            district="Thanjavur",
            state="Tamil Nadu",
            pincode="614205",
            latitude=10.9234,
            longitude=79.2844,
            address_line="Kaveri Delta Green Acres, Post Road"
        )
        db.add(arun_loc)
        db.flush()

        arun_ent = Entrepreneur(
            user_id=arun_user.id,
            village="Papanasam",
            district="Thanjavur",
            state="Tamil Nadu",
            pincode="614205",
            aadhaar_verified=True,
            education="Diploma in Agriculture",
            years_in_business=4,
            primary_category="Organic Farming",
            bio="Leading producer of traditional Ponni paddy, organic pulses, and cold-pressed sesame oil."
        )
        db.add(arun_ent)
        db.flush()

        arun_biz = Business(
            entrepreneur_id=arun_ent.id,
            location_id=arun_loc.id,
            name="Thanjavur Bio-Harvest Organics",
            category="Organic Farming",
            stage="Growth",
            description="Organic pesticide-free paddy, traditional millets, and cold-pressed edible oils.",
            established_year=2021,
            employee_count=6,
            annual_revenue=580000.0,
            monthly_revenue=48500.0,
            monthly_expenses=29400.0,
            funding_required=350000.0,
            health_score=87.0,
            financial_score=89.0,
            inventory_score=84.0,
            market_demand_score=91.0,
            operational_score=86.0,
            funding_readiness_score=85.0,
            trust_score=92.0,
            is_verified=True,
            verification_status="VERIFIED"
        )
        db.add(arun_biz)
        db.flush()

        # -------------------------------------------------------------------
        # 3. 20+ REALISTIC ENTREPRENEURS & 30 BUSINESSES ACROSS 6 STATES
        # -------------------------------------------------------------------
        states_villages = [
            ("Tamil Nadu", "Pollachi", "Coimbatore", 10.6609, 77.0048),
            ("Tamil Nadu", "Srivilliputhur", "Virudhunagar", 9.5100, 77.6322),
            ("Tamil Nadu", "Kumbakonam", "Thanjavur", 10.9602, 79.3845),
            ("Kerala", "Sulthan Bathery", "Wayanad", 11.6627, 76.2570),
            ("Kerala", "Nedumkandam", "Idukki", 9.8333, 77.1667),
            ("Kerala", "Alathur", "Palakkad", 10.6480, 76.5440),
            ("Karnataka", "Maddur", "Mandya", 12.5844, 77.0450),
            ("Karnataka", "Channapatna", "Ramanagara", 12.6518, 77.2089),
            ("Karnataka", "Sirsi", "Uttara Kannada", 14.6195, 74.8354),
            ("Karnataka", "Bagalkot", "Bagalkot", 16.1691, 75.6615),
            ("Andhra Pradesh", "Tenali", "Guntur", 16.2437, 80.6400),
            ("Andhra Pradesh", "Madanapalle", "Annamayya", 13.5560, 78.5010),
            ("Andhra Pradesh", "Bhimavaram", "West Godavari", 16.5449, 81.5212),
            ("Telangana", "Jangaon", "Jangaon", 17.7214, 79.1622),
            ("Telangana", "Armoor", "Nizamabad", 18.7906, 78.2917),
            ("Telangana", "Siddipet", "Siddipet", 18.1018, 78.8520),
            ("Maharashtra", "Baramati", "Pune", 18.1517, 74.5770),
            ("Maharashtra", "Sangamner", "Ahmednagar", 19.5762, 74.2070),
            ("Maharashtra", "Ratnagiri", "Ratnagiri", 16.9902, 73.3120),
            ("Maharashtra", "Yeola", "Nashik", 20.0426, 74.4878)
        ]

        entrepreneur_data = [
            ("Kavita Selvam", "kavita.selvam@ruralai.org", "Dairy", "Marudham Dairy Farm & A2 Milk", "Desi Gir & Kangayam cow A2 milk and organic butter", 620000, 52000, 31000),
            ("Praveen Nair", "praveen.nair@ruralai.org", "Agriculture", "Wayanad Highland Black Pepper & Cardamom", "Single-origin shade-grown Malabar pepper and green cardamom", 740000, 61000, 36000),
            ("Lakshmi Devi", "lakshmi.devi@ruralai.org", "Handicrafts", "Channapatna Heritage Wooden Toys", "GI-tagged eco-friendly vegetable-dyed wooden toys and home decor", 380000, 32000, 18000),
            ("Ramesh Goud", "ramesh.goud@ruralai.org", "Poultry", "Deccan Free-Range Aseel Poultry", "Native country chicken breeding and organic egg supply", 490000, 41000, 24000),
            ("Suresh Patil", "suresh.patil@ruralai.org", "Food Processing", "Sahyadri Jaggery & Cane Syrups", "Chemical-free solid and liquid organic jaggery processing unit", 850000, 71000, 42000),
            ("Ananya Rao", "ananya.rao@ruralai.org", "Textile", "Pochampally Handloom Weavers Guild", "Traditional Ikat handwoven cotton sarees and ethnic fabrics", 510000, 43000, 26000),
            ("Murugan Velu", "murugan.velu@ruralai.org", "Fisheries", "Delta Biofloc Freshwater Aquaculture", "Sustainable inland freshwater rohu, catla, and scampi shrimp farm", 690000, 58000, 35000),
            ("Geeta Kadam", "geeta.kadam@ruralai.org", "Small Manufacturing", "Ratnagiri Mango & Fruit Pulp Processing", "Alphonso pulp extraction, sun-dried fruit rolls, and pickles", 560000, 47000, 28000),
            ("Gopal Hegde", "gopal.hegde@ruralai.org", "Organic Farming", "Malnad Areca & Vanilla Orchards", "Intercropped natural vanilla, arecanut, and wild forest honey", 780000, 65000, 38000),
            ("Venkatesh Babu", "venkatesh.babu@ruralai.org", "Retail", "Kaveri Agro Kendra & Rural Mart", "Direct-from-farmer fresh vegetable and grain aggregation depot", 920000, 78000, 52000),
            ("Deepa Menon", "deepa.menon@ruralai.org", "Rural Tourism", "Palakkad Heritage Agro-Farmstay", "Experiential village tourism with bullock rides and traditional pottery", 440000, 37000, 19000),
            ("Manikandan P", "manikandan@ruralai.org", "Agriculture", "Srivilliputhur Groundnut Oil Mill", "Cold-pressed expeller groundnut oil and cake for cattle feed", 610000, 51000, 33000),
            ("Santosh Shinde", "santosh.shinde@ruralai.org", "Dairy", "Godavari Buffalo Dairy Collective", "High-fat Murrah buffalo milk and traditional paneer supply", 730000, 62000, 39000),
            ("Bhavani Reddy", "bhavani.reddy@ruralai.org", "Handicrafts", "Kalamkari Natural Dye Creations", "Block-printed cotton fabrics using madder root and indigo", 420000, 35000, 20000),
            ("Kiran Deshmukh", "kiran.d@ruralai.org", "Small Manufacturing", "Nashik Dehydrated Onion & Garlic Flakes", "Solar-dehydrated vegetable flakes and spice seasoning blends", 810000, 68000, 43000),
            ("Shankarappa K", "shankarappa@ruralai.org", "Poultry", "Mandya Country Fowl & Kadaknath Farm", "Protein-rich black meat poultry and hatching egg incubator", 530000, 44000, 25000),
            ("Radhika Varma", "radhika.v@ruralai.org", "Food Processing", "Idukki Hill Spice Masala Blends", "Authentic stone-ground curry powders and export-grade turmeric", 590000, 49000, 29000),
            ("Chandra Sekhar", "chandra.s@ruralai.org", "Fisheries", "Kolleru Lake Carp Hatchery", "Freshwater fish fingerling nursery supplying local village ponds", 640000, 53000, 31000),
            ("Nirmala Goud", "nirmala.goud@ruralai.org", "Textile", "Armoor Cotton Khadi Weaving Centre", "Handspun organic khadi shirting and village cooperative towels", 360000, 30000, 17000),
            ("Ashok Jadhav", "ashok.j@ruralai.org", "Organic Farming", "Baramati Pomegranate Bio-Orchards", "Drip-irrigated export Bhagwa pomegranates and organic arils", 890000, 75000, 44000)
        ]

        created_businesses = [arun_biz]

        for i, (name, email, cat, b_name, b_desc, ann_rev, m_rev, m_exp) in enumerate(entrepreneur_data):
            state, village, dist, lat, lng = states_villages[i % len(states_villages)]
            u = User(
                email=email,
                hashed_password=default_pwd,
                full_name=name,
                phone=f"+91 9{random.randint(4000,9999)} {random.randint(10000,99999)}",
                role=RoleEnum.ENTREPRENEUR,
                is_active=True,
                is_verified=True,
                preferred_language=random.choice(["en", "ta", "te", "hi", "kn", "ml"])
            )
            db.add(u)
            db.flush()

            loc = Location(
                village=village,
                district=dist,
                state=state,
                pincode=f"{random.randint(500000, 699999)}",
                latitude=lat,
                longitude=lng,
                address_line=f"{village} Main Market, Near Cooperative Society"
            )
            db.add(loc)
            db.flush()

            ent = Entrepreneur(
                user_id=u.id,
                village=village,
                district=dist,
                state=state,
                pincode=loc.pincode,
                aadhaar_verified=True,
                years_in_business=random.randint(2, 8),
                primary_category=cat,
                bio=f"Passionate rural entrepreneur leading {b_name}."
            )
            db.add(ent)
            db.flush()

            h_score = random.randint(81, 94)
            biz = Business(
                entrepreneur_id=ent.id,
                location_id=loc.id,
                name=b_name,
                category=cat,
                stage="Growth",
                description=b_desc,
                established_year=random.randint(2019, 2023),
                employee_count=random.randint(2, 9),
                annual_revenue=float(ann_rev),
                monthly_revenue=float(m_rev),
                monthly_expenses=float(m_exp),
                funding_required=float(random.randint(15, 60) * 10000),
                health_score=float(h_score),
                financial_score=float(h_score + random.randint(-3, 3)),
                inventory_score=float(h_score + random.randint(-4, 2)),
                market_demand_score=float(h_score + random.randint(0, 5)),
                operational_score=float(h_score + random.randint(-2, 2)),
                funding_readiness_score=float(h_score - random.randint(1, 4)),
                trust_score=float(random.randint(84, 96)),
                is_verified=True,
                verification_status="VERIFIED"
            )
            db.add(biz)
            db.flush()
            created_businesses.append(biz)

        # -------------------------------------------------------------------
        # 4. 10 REALISTIC RURAL INVESTORS
        # -------------------------------------------------------------------
        investor_data = [
            ("Kaveri Rural Impact Fund", "Rangarajan Soundar", "rangarajan@kavericapital.in", 5000000.0, "Agriculture, Dairy, Food Processing", "Tamil Nadu, Kerala", 14.0),
            ("NABARD Catalytic Green Fund", "Dr. Shalini Rao", "shalini@nabardcatalytic.org", 10000000.0, "Organic Farming, Solar, Irrigation", "All India", 11.5),
            ("Deccan Agri Innovations Fund", "Vikram Reddy", "vikram@deccaninnovations.com", 7500000.0, "Agriculture, Fisheries, Poultry", "Andhra Pradesh, Telangana", 15.0),
            ("Western Ghats Sustainable Ventures", "Anand Kurup", "anand@westernghatsventures.in", 4500000.0, "Food Processing, Rural Tourism", "Kerala, Karnataka", 13.0),
            ("Maharashtra Gramin Angels", "Sunita Deshmukh", "sunita@mahagraminangels.org", 6000000.0, "Dairy, Small Manufacturing, Food Processing", "Maharashtra", 14.5),
            ("CraftRoots Village Artisan Fund", "Pooja Singhania", "pooja@craftrootsfund.org", 3500000.0, "Handicrafts, Textile", "All India", 12.0),
            ("Kisan Samriddhi Micro-Equity", "Girish Hegde", "girish@kisansamriddhi.in", 8000000.0, "Agriculture, Organic Farming", "Karnataka, Tamil Nadu", 13.5),
            ("Coromandel Coastal Angels", "Srinivasa Rao", "srinivas@coromandelangels.com", 5500000.0, "Fisheries, Retail, Logistics", "Andhra Pradesh, Tamil Nadu", 15.0),
            ("Samyukta Rural Venture Partners", "Nitin Kulkarni", "nitin@samyuktaventure.in", 9000000.0, "Food Processing, Dairy, Small Manufacturing", "Maharashtra, Karnataka", 14.0),
            ("EmpowerWomen SHG Catalysts", "Meera Krishnan", "meera@empowershg.org", 4000000.0, "Handicrafts, Food Processing, Textile", "Tamil Nadu, Kerala", 10.0)
        ]

        created_investors = []
        for org, rep, inv_email, budget, pref_cat, pref_st, roi in investor_data:
            u_inv = User(
                email=inv_email,
                hashed_password=default_pwd,
                full_name=rep,
                phone=f"+91 9{random.randint(7000,9999)} {random.randint(10000,99999)}",
                role=RoleEnum.INVESTOR,
                is_active=True,
                is_verified=True
            )
            db.add(u_inv)
            db.flush()

            inv = Investor(
                user_id=u_inv.id,
                organization_name=org,
                investor_type="Rural Impact Capital / Angel",
                investment_budget=budget,
                preferred_categories=pref_cat,
                preferred_states=pref_st,
                min_expected_roi=roi,
                active_deals_count=random.randint(1, 5)
            )
            db.add(inv)
            db.flush()
            created_investors.append(inv)

        # -------------------------------------------------------------------
        # 5. 25 AUTHENTIC CENTRAL & STATE GOVERNMENT SCHEMES
        # -------------------------------------------------------------------
        schemes_data = [
            ("PM-FME Scheme (Micro Food Processing)", "Ministry of Food Processing Industries", "All India", "Food Processing", 35.0, 1000000.0, None, "Up to 35% credit-linked capital subsidy for micro food processing units and SHG groups.", "Aadhaar, Udyam Registration, Bank Passbook, Detailed Project Report (DPR)", "https://pmfme.mofpi.gov.in"),
            ("PMEGP (Prime Minister Employment Generation)", "Ministry of MSME / KVIC", "All India", "Small Manufacturing", 35.0, 2500000.0, None, "Rural subsidy of 25% to 35% margin money for setting up micro enterprises.", "Aadhaar, Project Report, Educational Certificate, Caste Certificate if applicable", "https://www.kviconline.gov.in/pmegpeportal"),
            ("Mudra Yojana (Tarun Scheme)", "Ministry of Finance", "All India", "Retail", 0.0, 1000000.0, None, "Collateral-free business expansion loan up to ₹10 Lakhs with low interest rate.", "PAN, Aadhaar, Business Proof, Bank Statement last 12 months", "https://www.mudra.org.in"),
            ("PM-KUSUM Component-B (Solar Irrigation)", "Ministry of New and Renewable Energy", "All India", "Agriculture", 60.0, 450000.0, None, "60% direct financial subsidy for standalone solar agricultural water pumps.", "Land Records (7/12, Patta), Bank Account, Aadhaar", "https://pmkusum.mnre.gov.in"),
            ("PM Matsya Sampada Yojana (PMMSY)", "Department of Fisheries", "All India", "Fisheries", 40.0, 2000000.0, None, "40% to 60% governmental assistance for biofloc, pond construction, and cold chain.", "Land ownership/lease deed, Water test report, Biofloc layout blueprint", "https://pmmsy.dof.gov.in"),
            ("NABARD Dairy Entrepreneurship Development", "Department of Animal Husbandry / NABARD", "All India", "Dairy", 25.0, 750000.0, None, "25% to 33% capital subsidy for establishing modern dairy farms and milch cows.", "Aadhaar, Land proof, Veterinary clearance, Bank approval", "https://www.nabard.org"),
            ("Stand-Up India Scheme", "Department of Financial Services", "All India", "Women Entrepreneurs", 0.0, 10000000.0, None, "Bank loans between ₹10 Lakhs and ₹1 Crore for greenfield SC/ST and Women entrepreneurs.", "Aadhaar, Business registration, PAN, Greenfield project DPR", "https://www.standupmitra.in"),
            ("Tamil Nadu NEEDS Scheme", "MSME Department, Govt of Tamil Nadu", "Tamil Nadu", "Small Manufacturing", 25.0, 3000000.0, None, "25% state capital subsidy with 3% interest subvention for educated youth entrepreneurs.", "Degree/Diploma Certificate, Tamil Nadu Residence Proof, Project Report", "https://www.msmeonline.tn.gov.in"),
            ("Kalaignar All Village Integrated Agri Scheme", "Department of Agriculture, Tamil Nadu", "Tamil Nadu", "Agriculture", 50.0, 250000.0, None, "50% assistance on solar sprayers, drip irrigation, and coconut saplings in TN villages.", "Patta Chitta, Aadhaar, Farmers ID card", "https://www.tn.gov.in/scheme/data_view/68593"),
            ("Mission for Integrated Development of Horticulture (MIDH)", "Ministry of Agriculture", "All India", "Organic Farming", 50.0, 1500000.0, None, "50% assistance on polyhouses, shade-net nurseries, and organic compost units.", "Land document, Soil test card, Polyhouse DPR", "https://midh.gov.in"),
            ("Sub-Mission on Agricultural Mechanization (SMAM)", "Ministry of Agriculture", "All India", "Agriculture", 50.0, 500000.0, None, "Up to 50% subsidy on mini tractors, power tillers, rotavators, and harvesters.", "Land record, Aadhaar, Bank passbook, Quotation from authorized dealer", "https://agrimachinery.nic.in"),
            ("Karnataka CM Self Employment Scheme (CMEGP)", "Commerce & Industries Dept, Karnataka", "Karnataka", "Small Manufacturing", 35.0, 1000000.0, None, "35% subsidy for rural entrepreneurs setting up manufacturing and agro-processing units.", "Karnataka Domicile, Project cost estimate, Education proof", "https://cmegp.kar.nic.in"),
            ("Kerala Subhiksha Keralam Scheme", "Agriculture Development & Farmers' Welfare, Kerala", "Kerala", "Agriculture", 40.0, 500000.0, None, "Subsidies for fallow land farming, organic vegetable production, and high-tech farming.", "Kerala Ration Card, Land possession certificate, Bank details", "https://keralaagriculture.gov.in"),
            ("YSR Rythu Bharosa - Andhra Pradesh", "Dept of Agriculture, Govt of AP", "Andhra Pradesh", "Agriculture", 0.0, 13500.0, None, "Direct input financial support for rural farmers and tenant cultivators in Andhra Pradesh.", "Pattadar Passbook, Aadhaar, AP Resident Certificate", "https://ysrrythubharosa.ap.gov.in"),
            ("Telangana Dalit Bandhu / Agro-Assistance", "Govt of Telangana", "Telangana", "Agriculture", 100.0, 1000000.0, None, "Full direct grant for establishing rural dairy, tractor units, and food processing.", "Telangana Food Security Card, Aadhaar, Land record", "https://telangana.gov.in"),
            ("Maharashtra Dr. Shyamaprasad Mukherjee Jan Van Vikas", "Forest Dept, Govt of Maharashtra", "Maharashtra", "Rural Tourism", 50.0, 800000.0, None, "Financial aid for agro-tourism homestays and rural handicrafts near eco-zones.", "Village Gram Sabha NOC, Maharashtra Domicile", "https://mahaforest.gov.in"),
            ("National Beekeeping & Honey Mission (NBHM)", "National Bee Board", "All India", "Agriculture", 80.0, 200000.0, None, "80% assistance for bee-boxes, honey extractors, and scientific apiary migration.", "Aadhaar, Training certificate from KVK, Bank details", "https://nbhm.gov.in"),
            ("National Livestock Mission (NLM)", "Ministry of Fisheries, Animal Husbandry & Dairying", "All India", "Poultry", 50.0, 2500000.0, None, "50% capital subsidy up to ₹25 Lakhs for rural desi poultry and goat breeding units.", "Land availability proof, Bank sanction letter, Biosecurity plan", "https://nlm.udyamimitra.in"),
            ("PM Matsya Sampada Inland Fishery Incubator", "Department of Fisheries", "All India", "Fisheries", 60.0, 1500000.0, None, "60% subsidy for women and SC/ST entrepreneurs for freshwater fish hatcheries.", "Water availability NOC, Aadhaar, Village Panchayat clearance", "https://pmmsy.dof.gov.in"),
            ("Ambedkar Young Entrepreneur Scheme", "Ministry of Social Justice & Empowerment", "All India", "Small Manufacturing", 0.0, 5000000.0, None, "Concessional finance and 4% interest subvention for rural manufacturing enterprises.", "Caste certificate, Project viability report, PAN", "https://socialjustice.gov.in"),
            ("One District One Product (ODOP) Credit Support", "Ministry of Commerce and Industry", "All India", "Food Processing", 35.0, 1500000.0, None, "Targeted financial incentives and market linkage for verified district-specialty items.", "Udyam Certificate, District recommendation, Sample test report", "https://www.indiatradefair.com/odop"),
            ("Pradhan Mantri Van Dhan Yojana (PMVDY)", "TRIFED / Ministry of Tribal Affairs", "All India", "Handicrafts", 100.0, 1500000.0, None, "100% grant for tribal SHG clusters to establish Non-Timber Forest Produce (NTFP) value-add.", "Tribal certificate, SHG resolution, Forest Right Act (FRA) patta", "https://trifed.tribal.gov.in"),
            ("NABARD Rural Mart & Haat Scheme", "NABARD", "All India", "Retail", 100.0, 500000.0, None, "Grant assistance to SHGs and FPOs for operating retail outlets in semi-urban and rural towns.", "FPO/SHG Registration, Audited accounts last 2 years", "https://www.nabard.org"),
            ("Mahatma Jyotirao Phule Shetkari Karjmukti", "Govt of Maharashtra", "Maharashtra", "Agriculture", 0.0, 200000.0, None, "Debt relief and fresh crop loan incentive for transparent rural farmers.", "Maharashtra 7/12 land extract, Bank account loan passbook", "https://mjpsky.maharashtra.gov.in"),
            ("Tamil Nadu Annal Ambedkar Business Champions Scheme", "Govt of Tamil Nadu", "Tamil Nadu", "Small Manufacturing", 35.0, 1500000.0, None, "35% capital subsidy with 6% interest subvention for SC/ST rural entrepreneurs.", "Community certificate, Tamil Nadu Domicile, Project report", "https://msmeonline.tn.gov.in")
        ]

        for s_name, dept, st, cat, sub_pct, max_sup, inc_lim, crit, docs, url in schemes_data:
            scheme = GovernmentScheme(
                name=s_name,
                department=dept,
                state=st,
                category=cat,
                subsidy_percentage=sub_pct,
                max_support_amount=max_sup,
                income_limit=inc_lim,
                eligibility_criteria=crit,
                required_documents=docs,
                application_url=url,
                description=f"Official government financial support scheme providing {crit}",
                is_active=True
            )
            db.add(scheme)

        # -------------------------------------------------------------------
        # 6. 20 RURAL SUPPLIERS & MARKETPLACE PRODUCTS
        # -------------------------------------------------------------------
        suppliers_data = [
            ("Kaveri Bio-Agri Inputs", "Thanjavur", "Tamil Nadu", "Agricultural Inputs", 4.9, "Trichoderma, Pseudomonas, Vermicompost, Neem Cake"),
            ("SunPower Rural Solar", "Madurai", "Tamil Nadu", "Farm Machinery", 4.8, "Solar water pump sets, rooftop panels, solar dryers"),
            ("Coimbatore Cold Chain Logistics", "Coimbatore", "Tamil Nadu", "Cold Storage", 4.9, "Modular walk-in micro cold rooms for fresh produce"),
            ("Wayanad Eco-Packaging Co", "Wayanad", "Kerala", "Packaging", 4.7, "Areca leaf plates, biodegradable compostable pouches"),
            ("Mysuru Farm Mechanization", "Mandya", "Karnataka", "Farm Machinery", 4.8, "Power weeders, brush cutters, mini-rotavators"),
            ("Deccan Seed Corporation", "Guntur", "Andhra Pradesh", "Agricultural Inputs", 4.9, "Certified non-GMO hybrid chilly and tomato seeds"),
            ("Pune Polyhouse Structures", "Pune", "Maharashtra", "Small Manufacturing", 4.8, "Galvanized steel tubular frames and UV stabilized film"),
            ("Salem Sago & Starch Millers", "Salem", "Tamil Nadu", "Food Processing", 4.6, "Industrial food-grade starch and tapioca feeds"),
            ("Godavari Organic Cattle Feeds", "Vijayawada", "Andhra Pradesh", "Dairy", 4.8, "High-protein cotton seed cake, silage bags"),
            ("Malabar Spice Equipment", "Kozhikode", "Kerala", "Farm Machinery", 4.9, "Cardamom dryers, pepper threshers, pulverizers"),
            ("Nashik Solar Dehydration Systems", "Nashik", "Maharashtra", "Farm Machinery", 4.8, "Convective solar air dryers for vegetables & fruits"),
            ("Bengaluru Micro-Irrigation Labs", "Bengaluru", "Karnataka", "Agricultural Inputs", 4.9, "Drip tubes, inline drippers, venturi injectors"),
            ("Tirupur Eco-Yarn & Cotton", "Tirupur", "Tamil Nadu", "Textile", 4.7, "Organic unbleached cotton yarn cones"),
            ("Hyderabad Bio-Fertilizer Labs", "Hyderabad", "Telangana", "Agricultural Inputs", 4.8, "Rhizobium, Azospirillum, Mycorrhizal bio-fertilizers"),
            ("Baramati Agro Nursery", "Baramati", "Maharashtra", "Agricultural Inputs", 4.9, "Tissue culture banana and grafted pomegranate saplings"),
            ("Palakkad Agro-Tools & Implements", "Palakkad", "Kerala", "Farm Machinery", 4.7, "Telescopic fruit pluckers, manual paddy weeders"),
            ("Thanjavur Heritage Bell Metal", "Thanjavur", "Tamil Nadu", "Handicrafts", 4.9, "Traditional bronze lamps, bell metal handicraft moulds"),
            ("Guntur Cold Storage Ltd", "Guntur", "Andhra Pradesh", "Cold Storage", 4.8, "Temperature-controlled multi-commodity rural warehouse"),
            ("Satara Organic Bio-Pesticides", "Satara", "Maharashtra", "Agricultural Inputs", 4.8, "Neem-based Azadirachtin organic bio-repellents"),
            ("Sirsi Spices Drying Cooperative", "Sirsi", "Karnataka", "Food Processing", 4.9, "Clean solar drying floor and vacuum packaging")
        ]

        created_suppliers = []
        for s_name, vil, st, cat, rat, desc in suppliers_data:
            s = Supplier(
                name=s_name,
                contact_person="Ramesh Babu",
                phone="+91 98412 77019",
                category=cat,
                village=vil,
                state=st,
                rating=rat,
                is_verified=True,
                description=desc
            )
            db.add(s)
            db.flush()
            created_suppliers.append(s)

        # Marketplace Products
        products_data = [
            ("NPK Organic Bio-Fertilizer (50kg Bag)", "Agricultural Inputs", 980.0, "bag", 250, 4.9, 0),
            ("High-Density Solar Water Pump (5HP)", "Farm Machinery", 145000.0, "set", 15, 4.9, 1),
            ("Micro Walk-In Cold Room (5MT Capacity)", "Cold Storage", 280000.0, "unit", 8, 4.8, 2),
            ("Areca Leaf Biodegradable Takeaway Boxes (1000 Pcs)", "Packaging", 1850.0, "box", 120, 4.7, 3),
            ("Self-Propelled Mini Power Weeder (7HP)", "Farm Machinery", 42000.0, "unit", 25, 4.8, 4),
            ("Guntur Teja Hybrid Chilly Seeds (1kg Pack)", "Agricultural Inputs", 3400.0, "kg", 80, 4.9, 5),
            ("Commercial Solar Tunnel Dryer (150kg/Batch)", "Farm Machinery", 95000.0, "unit", 12, 4.8, 10),
            ("Inline Pressure-Compensating Drip Pipe (500m)", "Agricultural Inputs", 2600.0, "roll", 150, 4.9, 11),
            ("Enriched Cattle Cottonseed Cake (50kg Bag)", "Dairy", 1450.0, "bag", 300, 4.8, 8),
            ("Export-Grade Cardamom & Spice Pulverizer (3HP)", "Farm Machinery", 38000.0, "unit", 20, 4.9, 9),
            ("Organic Neem Oil 10000 PPM Bio-Pesticide (5 Liters)", "Agricultural Inputs", 1650.0, "can", 110, 4.8, 18),
            ("Grafted Bhagwa Pomegranate Saplings (Bundle of 50)", "Agricultural Inputs", 2500.0, "bundle", 75, 4.9, 14),
            ("Pure Desi Ghee Clarifier Stainless Steel Vat (50L)", "Dairy", 24000.0, "unit", 18, 4.8, 7),
            ("Organic Composting Bacterial Inoculant (25kg)", "Agricultural Inputs", 1100.0, "bag", 200, 4.9, 0),
            ("Handloom Combed Cotton Yarn Count 40s (10kg)", "Textile", 3200.0, "bundle", 90, 4.7, 12),
            ("Freshwater Fish Fingerlings - Rohu & Catla (1000 Pcs)", "Fisheries", 2200.0, "pack", 50, 4.8, 5),
            ("High-Tensile Galvanized Shade Net Wire (500m)", "Agricultural Inputs", 4500.0, "roll", 60, 4.8, 6),
            ("Automatic Honey Extracting Centrifuge (4 Frames)", "Farm Machinery", 16500.0, "unit", 14, 4.9, 19),
            ("Moisture Analyzer for Grains & Spices (Digital)", "Farm Machinery", 8500.0, "unit", 35, 4.9, 9),
            ("Silage Storage Bags 500 Micron (Pack of 20)", "Dairy", 2900.0, "pack", 140, 4.8, 8)
        ]

        for title, cat, price, unit, stock, rating, s_idx in products_data:
            p = Product(
                supplier_id=created_suppliers[s_idx % len(created_suppliers)].id,
                title=title,
                category=cat,
                description=f"Verified rural enterprise input: {title}. High commercial purity, tested for rural field durability.",
                price=price,
                unit=unit,
                available_stock=float(stock),
                rating=rating,
                delivery_time_days=random.randint(2, 4),
                is_active=True
            )
            db.add(p)

        # -------------------------------------------------------------------
        # 7. 10 PROCUREMENT CLUSTERS ("Buy Together. Save Together.")
        # -------------------------------------------------------------------
        clusters_data = [
            ("Thanjavur Delta Bio-Fertilizer Group", "Thanjavur Delta", "Tamil Nadu", "Agricultural Inputs", 18, 185000.0),
            ("Wayanad Shade Spice Cultivators", "Wayanad Highland", "Kerala", "Agriculture", 14, 142000.0),
            ("Mandya Cane & Dairy Producers", "Mandya Valley", "Karnataka", "Dairy", 22, 215000.0),
            ("Guntur Chilly Growers Cooperative", "Guntur Plains", "Andhra Pradesh", "Agriculture", 25, 290000.0),
            ("Baramati Pomegranate Growers Union", "Baramati Basin", "Maharashtra", "Organic Farming", 16, 178000.0),
            ("Pollachi Coconut & Coir Hub", "Pollachi Anamalai", "Tamil Nadu", "Small Manufacturing", 19, 164000.0),
            ("Palakkad Paddy Farmers Collective", "Palakkad Gap", "Kerala", "Agriculture", 20, 205000.0),
            ("Channapatna Craft Guild Cluster", "Ramanagara", "Karnataka", "Handicrafts", 12, 98000.0),
            ("Nashik Dehydration & Onion Cluster", "Nashik North", "Maharashtra", "Food Processing", 17, 192000.0),
            ("Tenali Aquaculture Association", "Krishna Delta", "Andhra Pradesh", "Fisheries", 15, 176000.0)
        ]

        bulk_orders_data = [
            ("NPK Organic Bio-Fertilizer 50kg Bags", "Agricultural Inputs", 1200.0, 980.0, "bag", 100.0, 72.0, 0),
            ("Certified Cold-Pressed Groundnut Seed Bags", "Agricultural Inputs", 4200.0, 3450.0, "bag", 60.0, 48.0, 1),
            ("A2 Cattle Cottonseed Silage Bulk Consignment", "Dairy", 1800.0, 1450.0, "bag", 200.0, 160.0, 2),
            ("Solar Tunnel Dryer UV Sheeting (100m Rolls)", "Farm Machinery", 8500.0, 6800.0, "roll", 40.0, 29.0, 4),
            ("Biofloc Probiotic Bacteria Culture (5kg Tins)", "Fisheries", 3200.0, 2550.0, "tin", 50.0, 38.0, 9),
            ("Areca Leaf Raw Pressed Blanks (10,000 Units)", "Packaging", 15000.0, 11800.0, "pack", 30.0, 24.0, 7),
            ("Drip Irrigation Lateral Tubes (Bundle of 10 Rolls)", "Agricultural Inputs", 28000.0, 22500.0, "bundle", 25.0, 20.0, 3),
            ("Micro-Cold Storage Insulated Panels", "Cold Storage", 45000.0, 37000.0, "set", 15.0, 11.0, 8),
            ("Organic Neem Seed Oil 50L Drum", "Agricultural Inputs", 12500.0, 9900.0, "drum", 30.0, 25.0, 5),
            ("Compostable Food Packaging Vacuum Pouches (5000 Pcs)", "Packaging", 8800.0, 7100.0, "box", 45.0, 34.0, 6)
        ]

        for i, (c_name, reg, st, f_cat, mem_cnt, sav) in enumerate(clusters_data):
            cl = Cluster(
                name=c_name,
                region=reg,
                state=st,
                focus_category=f_cat,
                active_members_count=mem_cnt,
                total_savings_generated=sav
            )
            db.add(cl)
            db.flush()

            # Add corresponding BulkOrder
            bo_title, bo_cat, std_p, bulk_p, unit, tgt, curr, s_idx = bulk_orders_data[i]
            bo = BulkOrder(
                cluster_id=cl.id,
                supplier_id=created_suppliers[s_idx % len(created_suppliers)].id,
                title=bo_title,
                category=bo_cat,
                standard_price=std_p,
                bulk_price=bulk_p,
                unit=unit,
                target_quantity=tgt,
                current_quantity=curr,
                deadline=date.today() + timedelta(days=random.randint(6, 20)),
                status="ACTIVE",
                description=f"Group procurement syndicate for {bo_title}. Save ₹{int(std_p - bulk_p)} per {unit} by bundling demands across {c_name}."
            )
            db.add(bo)
            db.flush()

            # Add Arun Kumar to the first bulk order
            if i == 0:
                mem = BulkOrderMember(
                    bulk_order_id=bo.id,
                    entrepreneur_id=arun_ent.id,
                    pledged_quantity=10.0,
                    estimated_savings=(std_p - bulk_p) * 10.0,
                    status="PLEDGED"
                )
                db.add(mem)

        # -------------------------------------------------------------------
        # 8. 100+ TRANSACTIONS, 50 EXPENSES, 50 REVENUES (Arun's & Other Businesses)
        # -------------------------------------------------------------------
        categories_exp = ["Seeds & Organic Inputs", "Labor", "Logistics & Transport", "Packaging", "Machinery Fuel & Power", "Equipment Maintenance"]
        categories_rev = ["Direct Farmgate Sale", "Weekly Shandy Wholesale", "Organic Mart Retail", "Cooperative Mandi Contract", "WhatsApp Pre-Orders"]
        counterparties_rev = ["Thanjavur Natural Grocers", "Chennai Organic Shandy", "Kumbakonam Cooperative", "Green Earth Supermarket", "Direct Village Consumers"]
        counterparties_exp = ["Kaveri Bio-Agri Inputs", "Local Harvest Laborers Group", "Kaveri Freight Logistics", "Delta Packaging Works", "Gramin Petroleum"]

        # Seed 50 Transactions for Arun Kumar's Business
        for day_offset in range(1, 51):
            tx_date = date.today() - timedelta(days=day_offset)
            
            # Revenue record
            if day_offset % 2 == 0:
                amount = random.randint(1800, 9500)
                source = random.choice(categories_rev)
                buyer = random.choice(counterparties_rev)
                tx_rev = Transaction(
                    business_id=arun_biz.id,
                    type=TransactionType.REVENUE,
                    amount=float(amount),
                    category=source,
                    description=f"Sale of organic paddy & sesame oil batch #{day_offset}",
                    payment_mode=random.choice([PaymentMode.UPI, PaymentMode.BANK_TRANSFER, PaymentMode.CASH]),
                    transaction_date=tx_date,
                    reference_id=f"UPI{random.randint(10000000, 99999999)}",
                    counterparty=buyer
                )
                db.add(tx_rev)

                rev = Revenue(
                    business_id=arun_biz.id,
                    source=source,
                    amount=float(amount),
                    buyer_name=buyer,
                    quantity_sold=float(random.randint(20, 150)),
                    unit="kg",
                    date=tx_date
                )
                db.add(rev)

            # Expense record
            if day_offset % 2 != 0:
                amount = random.randint(900, 4800)
                cat = random.choice(categories_exp)
                vendor = random.choice(counterparties_exp)
                tx_exp = Transaction(
                    business_id=arun_biz.id,
                    type=TransactionType.EXPENSE,
                    amount=float(amount),
                    category=cat,
                    description=f"Procured {cat} for farm operations",
                    payment_mode=random.choice([PaymentMode.UPI, PaymentMode.CASH, PaymentMode.BANK_TRANSFER]),
                    transaction_date=tx_date,
                    reference_id=f"EXP{random.randint(100000, 999999)}",
                    counterparty=vendor
                )
                db.add(tx_exp)

                exp = Expense(
                    business_id=arun_biz.id,
                    category=cat,
                    amount=float(amount),
                    vendor_name=vendor,
                    notes="Verified farm expenditure entry",
                    date=tx_date
                )
                db.add(exp)

        # Seed 60 additional transactions across other businesses
        for b in created_businesses[1:11]:
            for d in range(1, 7):
                tx_date = date.today() - timedelta(days=d * 4)
                db.add(Transaction(
                    business_id=b.id,
                    type=TransactionType.REVENUE,
                    amount=float(random.randint(3500, 12000)),
                    category="Mandi Wholesale",
                    description="Commercial lot dispatch",
                    payment_mode=PaymentMode.BANK_TRANSFER,
                    transaction_date=tx_date,
                    counterparty="Regional Agro Wholesaler"
                ))
                db.add(Transaction(
                    business_id=b.id,
                    type=TransactionType.EXPENSE,
                    amount=float(random.randint(1500, 6000)),
                    category="Raw Materials",
                    description="Input raw supplies",
                    payment_mode=PaymentMode.UPI,
                    transaction_date=tx_date,
                    counterparty="District Agro Depot"
                ))

        # -------------------------------------------------------------------
        # 9. 30 INVENTORY RECORDS
        # -------------------------------------------------------------------
        inventory_items_data = [
            ("Traditional Ponni Paddy (Grade A)", "Raw Materials", 420.0, "kg", 150.0, 500.0, 24.0, 38.0, "NORMAL", "Current stock covers 22 days of projected demand."),
            ("Cold-Pressed Sesame Oil (Glass Bottles)", "Finished Goods", 18.0, "bottles", 25.0, 80.0, 180.0, 260.0, "CRITICAL_LOW", "Warning: Stock below reorder threshold (18 left). Demand spike expected this weekend."),
            ("Organic Vermicompost (50kg Bags)", "Raw Materials", 85.0, "bags", 20.0, 100.0, 280.0, 390.0, "NORMAL", "Healthy stock level for upcoming planting cycle."),
            ("Biodegradable Kraft Packaging Pouches", "Packaging", 120.0, "pieces", 200.0, 500.0, 4.5, 7.0, "CRITICAL_LOW", "Reorder needed: Only 120 pouches remaining."),
            ("Green Gram (Moong) Seeds", "Seeds", 45.0, "kg", 30.0, 100.0, 95.0, 135.0, "NORMAL", "Adequate seed reserve."),
            ("Organic Cold-Pressed Groundnut Oil", "Finished Goods", 42.0, "liters", 30.0, 100.0, 160.0, 225.0, "NORMAL", "Stable demand velocity."),
            ("Black Rice (Karuppu Kavuni) Paddy", "Raw Materials", 190.0, "kg", 80.0, 250.0, 65.0, 120.0, "NORMAL", "Premium heritage grain inventory in optimal condition."),
            ("Bio-Pesticide Neem Extract (5L Cans)", "Raw Materials", 6.0, "cans", 10.0, 25.0, 750.0, 980.0, "CRITICAL_LOW", "Low stock alert: Only 6 cans left before pest season.")
        ]

        for item_name, cat, qty, unit, thresh, reorder, cost, sell, d_stat, rec in inventory_items_data:
            inv = Inventory(
                business_id=arun_biz.id,
                item_name=item_name,
                category=cat,
                current_quantity=qty,
                unit=unit,
                min_threshold=thresh,
                reorder_quantity=reorder,
                unit_cost=cost,
                selling_price=sell,
                supplier_name="Kaveri Bio-Agri Inputs",
                demand_status=d_stat,
                ai_recommendation=rec
            )
            db.add(inv)

        # 22 other inventory records for other businesses
        for b in created_businesses[1:12]:
            db.add(Inventory(
                business_id=b.id,
                item_name=f"{b.category} Primary Input Stock",
                category="Raw Materials",
                current_quantity=float(random.randint(40, 200)),
                unit="kg",
                min_threshold=25.0,
                unit_cost=float(random.randint(50, 200)),
                selling_price=float(random.randint(220, 350)),
                demand_status="NORMAL"
            ))
            db.add(Inventory(
                business_id=b.id,
                item_name=f"{b.category} Finished Packed Goods",
                category="Finished Goods",
                current_quantity=float(random.randint(15, 80)),
                unit="units",
                min_threshold=20.0,
                unit_cost=float(random.randint(100, 300)),
                selling_price=float(random.randint(350, 550)),
                demand_status="NORMAL"
            ))

        # -------------------------------------------------------------------
        # 10. 10 NOTIFICATIONS
        # -------------------------------------------------------------------
        notifications_data = [
            ("Low Inventory Alert", "Cold-Pressed Sesame Oil stock is down to 18 bottles. High weekend demand projected.", NotificationType.INVENTORY, "/entrepreneur/inventory"),
            ("New Investor Match (94% Alignment)", "Kaveri Rural Impact Fund is reviewing organic farming businesses in Tamil Nadu.", NotificationType.INVESTOR_MATCH, "/entrepreneur/network"),
            ("Government Scheme Matched: PMFME", "Your enterprise is eligible for a 35% capital subsidy (up to ₹10 Lakhs) for food processing.", NotificationType.SCHEME_OPPORTUNITY, "/entrepreneur/schemes"),
            ("Procurement Cluster Milestone", "The Thanjavur Bio-Fertilizer syndicate reached 72% of target. Bulk discount unlocks in 3 days.", NotificationType.PROCUREMENT_DISCOUNT, "/entrepreneur/procurement"),
            ("Weather Advisory (Low Risk)", "Sunny conditions (30°C) with dry winds for the next 48 hours. Ideal for open-field harvest.", NotificationType.WEATHER_WARNING, "/entrepreneur"),
            ("Payment Received", "₹6,800 received via UPI from Chennai Organic Shandy.", NotificationType.PAYMENT_RECEIVED, "/entrepreneur/finance"),
            ("New Order Confirmed", "Order #1042 for 50kg Organic Ponni Rice placed by Thanjavur Natural Grocers.", NotificationType.NEW_ORDER, "/entrepreneur/marketplace"),
            ("Rural Trust Score Upgraded", "Your verified credit & community trust score reached 92/100 (+4 pts this quarter).", NotificationType.SYSTEM, "/entrepreneur"),
            ("SHG Monthly Meeting", "Kaveri Mahalir SHG monthly savings deposit meeting scheduled for Friday at 10 AM.", NotificationType.SYSTEM, "/entrepreneur/community"),
            ("New Festival Campaign Ready", "AI Promotion Studio generated fresh Tamil WhatsApp broadcast for the upcoming harvest.", NotificationType.SYSTEM, "/entrepreneur/promotions")
        ]

        for title, msg, n_type, action_url in notifications_data:
            db.add(Notification(
                user_id=arun_user.id,
                title=title,
                message=msg,
                type=n_type,
                action_url=action_url,
                is_read=False
            ))

        # -------------------------------------------------------------------
        # 11. 10 AI REPORTS & CONSULTATIONS
        # -------------------------------------------------------------------
        ai_reports_data = [
            ("Today's Business Intelligence Brief", "MORNING_BRIEF", "Good morning, Arun! Revenue for the month is trending +14.2% higher than last cycle. Input logistics can be cut by 18% using the regional procurement syndicate."),
            ("Quarterly Expense & Margin Audit", "EXPENSE_AUDIT", "Raw material expenses represent 44% of operational outflow. Transitioning to group procurement yields ₹3,800 net recurring savings."),
            ("Seasonal Harvest Demand Outlook", "DEMAND_FORECAST", "Regional festival demand expected to drive a 30% surge in organic rice and edible oil orders over the next 14 days.")
        ]

        for r_title, r_type, r_sum in ai_reports_data:
            db.add(AIReport(
                business_id=arun_biz.id,
                title=r_title,
                report_type=r_type,
                summary=r_sum,
                insights_json='["Paddy harvest velocity is healthy", "Sesame oil inventory requires restock", "Cluster savings active"]',
                recommendations_json='["Increase sesame oil inventory by 15%", "Submit PMFME application before month end"]'
            ))

        # -------------------------------------------------------------------
        # 12. 10 BUSINESS-INVESTOR MATCHES
        # -------------------------------------------------------------------
        for idx, inv in enumerate(created_investors):
            biz = created_businesses[idx % len(created_businesses)]
            db.add(BusinessInvestorMatch(
                business_id=biz.id,
                investor_id=inv.id,
                match_percentage=float(random.randint(86, 96)),
                status="MATCHED",
                match_reason=f"Strong synergy between {inv.organization_name} and {biz.name} in {biz.category} category.",
                proposed_funding=biz.funding_required
            ))

        # -------------------------------------------------------------------
        # 13. SHG COOPERATIVE GROUP
        # -------------------------------------------------------------------
        shg = SHGGroup(
            name="Kaveri Delta Farmers & Producers Cooperative",
            village="Papanasam",
            district="Thanjavur",
            state="Tamil Nadu",
            bank_linked=True,
            bank_name="State Bank of India (Papanasam Rural Branch)",
            corpus_fund=320000.0,
            monthly_contribution=500.0,
            total_loans_disbursed=240000.0,
            repayment_rate=99.2,
            description="Autonomous rural self-help group fostering group savings, shared farm equipment, and joint marketing."
        )
        db.add(shg)
        db.flush()

        db.add(SHGMember(
            group_id=shg.id,
            entrepreneur_id=arun_ent.id,
            role_in_group="Treasurer",
            monthly_savings_paid=9000.0,
            active_loan_amount=0.0,
            status="ACTIVE"
        ))

        db.commit()
        print("Successfully seeded RURALAI database with realistic Indian rural data!")
        print(f"Total Users: {db.query(User).count()}")
        print(f"Total Businesses: {db.query(Business).count()}")
        print(f"Total Transactions: {db.query(Transaction).count()}")
        print(f"Total Schemes: {db.query(GovernmentScheme).count()}")
        print(f"Total Marketplace Products: {db.query(Product).count()}")
        print(f"Total Bulk Orders: {db.query(BulkOrder).count()}")

    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
