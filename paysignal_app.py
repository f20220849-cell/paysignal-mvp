import streamlit as st
import time
import random
from datetime import datetime, timedelta

st.set_page_config(
    page_title="PaySignal: Receivables Intelligence",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── COLOURS ──────────────────────────────────────────────────────
NAVY    = "#080F1E"
NAVY1   = "#0C1629"
NAVY2   = "#111E36"
NAVY3   = "#162544"
SKY     = "#2563EB"
SKY2    = "#3B82F6"
TEAL    = "#0D9488"
TEAL2   = "#14B8A6"
AMBER   = "#D97706"
AMBER2  = "#F59E0B"
CORAL   = "#DC2626"
GREEN   = "#059669"
GREEN2  = "#10B981"
SLATE   = "#94A3B8"
DIM     = "#64748B"
BORDER  = "rgba(255,255,255,0.07)"
TEXT    = "#E2E8F0"
TEXT2   = "#CBD5E1"
WHITE   = "#FFFFFF"

R_COL   = {"Low": GREEN,  "Medium": AMBER,  "High": CORAL}
R_BG    = {"Low": "#0A2018","Medium": "#1C1400","High": "#200808"}
R_ICON  = {"Low": "🟢",   "Medium": "🟡",   "High": "🔴"}

# ── CSS ───────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,500;1,9..144,300&family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap');

html, body, [class*="css"], .stApp {{
    font-family: 'Geist', sans-serif !important;
    background: {NAVY} !important;
    color: {TEXT} !important;
}}
#MainMenu, footer, header, .stDeployButton {{ visibility: hidden !important; }}
section[data-testid="stSidebar"] {{ display: none !important; }}
.block-container {{ padding: 0 !important; max-width: 100% !important; }}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{
    background: {NAVY2} !important;
    border-radius: 12px !important;
    padding: 5px !important;
    gap: 3px !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 8px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    padding: 8px 20px !important;
    color: {DIM} !important;
    font-family: 'Geist', sans-serif !important;
    transition: all 0.15s !important;
}}
.stTabs [aria-selected="true"] {{
    background: {NAVY3} !important;
    color: {TEXT} !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
}}
.stTabs [data-baseweb="tab-panel"] {{ padding-top: 24px !important; background: transparent !important; }}

/* Inputs */
[data-testid="stNumberInput"] input,
[data-testid="stTextInput"] input {{
    background: {NAVY2} !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    color: {TEXT} !important;
    border-radius: 8px !important;
    font-family: 'Geist', sans-serif !important;
    font-size: 14px !important;
}}
[data-testid="stNumberInput"] label,
[data-testid="stTextInput"] label,
.stSelectbox label, .stSlider label {{
    color: {SLATE} !important;
    font-size: 11px !important;
    font-weight: 500 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
}}
[data-baseweb="select"] > div {{
    background: {NAVY2} !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    color: {TEXT} !important;
    border-radius: 8px !important;
}}
[data-baseweb="popover"] li {{
    background: {NAVY2} !important;
    color: {TEXT} !important;
}}
[data-baseweb="popover"] li:hover {{
    background: {NAVY3} !important;
}}

/* Buttons */
div[data-testid="stButton"] > button {{
    font-family: 'Geist', sans-serif !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
    font-size: 13px !important;
    transition: all 0.15s !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    background: {NAVY2} !important;
    color: {TEXT} !important;
}}
div[data-testid="stButton"] > button:hover {{
    border-color: rgba(255,255,255,0.22) !important;
    background: {NAVY3} !important;
}}

/* Metrics */
[data-testid="stMetric"] {{
    background: {NAVY2} !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 12px !important;
    padding: 18px 20px !important;
}}
[data-testid="stMetric"] label {{
    font-size: 10px !important;
    color: {DIM} !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    font-weight: 500 !important;
}}
[data-testid="stMetricValue"] {{
    font-family: 'Fraunces', serif !important;
    font-size: 28px !important;
    color: {WHITE} !important;
}}
[data-testid="stMetricDelta"] {{ font-size: 11px !important; }}

/* Expander */
.streamlit-expanderHeader {{
    background: {NAVY2} !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 10px !important;
    color: {TEXT} !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}}
.streamlit-expanderContent {{
    background: {NAVY2} !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-top: none !important;
    border-radius: 0 0 10px 10px !important;
}}

/* Spinner */
.stSpinner > div {{ border-top-color: {TEAL} !important; }}
hr {{ border-color: rgba(255,255,255,0.07) !important; }}

/* Progress */
[data-testid="stProgress"] > div {{
    background: rgba(255,255,255,0.07) !important;
    border-radius: 4px !important;
    height: 6px !important;
}}
[data-testid="stProgress"] > div > div {{
    border-radius: 4px !important;
    height: 6px !important;
}}

/* Slider */
[data-testid="stSlider"] [data-baseweb="slider"] {{
    padding: 8px 0 !important;
}}
</style>
""", unsafe_allow_html=True)


# ── DATA ENGINE ───────────────────────────────────────────────────
def compute_invoice(inv):
    """Derive all intelligence fields from raw invoice data."""
    days_out   = inv["days_outstanding"]
    pay_terms  = inv["payment_terms"]
    pay_score  = inv["client_pay_score"]
    opened     = inv["opened"]
    amount     = inv["amount"]

    # Risk score: 0-100 (higher = riskier)
    risk_raw = 0
    if days_out > pay_terms:
        risk_raw += 40 + min(30, (days_out - pay_terms) * 3)
    elif days_out > pay_terms * 0.7:
        risk_raw += 20
    if not opened and days_out > 2:
        risk_raw += 25
    if pay_score <= 2:
        risk_raw += 25
    elif pay_score <= 3:
        risk_raw += 10
    if amount > 5000:
        risk_raw += 5

    risk_raw = min(100, risk_raw)

    if risk_raw >= 55:
        risk = "High"
    elif risk_raw >= 25:
        risk = "Medium"
    else:
        risk = "Low"

    # Days until expected payment
    avg_pay_days = {5: 6, 4: 9, 3: 14, 2: 22, 1: 35}.get(pay_score, 14)
    expected_in  = max(0, avg_pay_days - days_out)

    # Follow-up recommendation
    if risk == "High":
        if days_out > pay_terms:
            fu_day   = "Today"
            fu_tone  = "formal"
            fu_label = "Overdue: escalate now"
        else:
            fu_day   = "Tomorrow"
            fu_tone  = "firm"
            fu_label = "Follow up proactively"
    elif risk == "Medium":
        fu_day   = f"Day {days_out + 2}"
        fu_tone  = "casual"
        fu_label = "Check in soon"
    else:
        fu_day   = f"Day {max(pay_terms - 2, days_out + 3)}"
        fu_tone  = "light"
        fu_label = "No action needed yet"

    return {
        **inv,
        "risk":        risk,
        "risk_raw":    risk_raw,
        "expected_in": expected_in,
        "fu_day":      fu_day,
        "fu_tone":     fu_tone,
        "fu_label":    fu_label,
    }


def build_draft(inv):
    """Generate a contextual follow-up draft."""
    client   = inv["client"]
    invoice  = inv["invoice_no"]
    amount   = f"${inv['amount']:,.0f}"
    currency = inv.get("currency", "USD")
    tone     = inv["fu_tone"]
    days_out = inv["days_outstanding"]
    terms    = inv["payment_terms"]

    if tone == "light":
        return (
            f"Hi {client.split()[0]},\n\n"
            f"Hope you're doing well! Just a quick note that Invoice {invoice} "
            f"for {amount} {currency} is due on {inv['due_date']}. "
            f"Let me know if you need anything from my side.\n\n"
            f"Best,\n[Your name]"
        )
    elif tone == "casual":
        return (
            f"Hi {client.split()[0]},\n\n"
            f"Checking in on Invoice {invoice} for {amount} {currency}, "
            f"it's been {days_out} days since I sent it over. "
            f"Happy to answer any questions or resend if it got buried.\n\n"
            f"Thanks,\n[Your name]"
        )
    elif tone == "firm":
        return (
            f"Hi {client.split()[0]},\n\n"
            f"I wanted to follow up on Invoice {invoice} for {amount} {currency}. "
            f"The payment window closes in a couple of days and I want to make sure "
            f"everything is in order on your end. Please let me know if there is "
            f"anything blocking the payment.\n\n"
            f"Regards,\n[Your name]"
        )
    else:  # formal / escalation
        overdue_by = days_out - terms
        return (
            f"Dear {client},\n\n"
            f"I am writing regarding Invoice {invoice} for {amount} {currency}, "
            f"which is now {overdue_by} day{'s' if overdue_by > 1 else ''} overdue "
            f"as of today. Despite previous correspondence, we have not received "
            f"payment. I would appreciate an urgent update on the expected payment "
            f"date. If there is a dispute or issue, please let me know so we can "
            f"resolve it promptly.\n\n"
            f"Sincerely,\n[Your name]"
        )


def cashflow_forecast(invoices, days=30):
    """Build a day-by-day INR forecast from invoice data."""
    fx = {"USD": 84.2, "GBP": 107.4, "EUR": 91.6, "CAD": 62.1, "AUD": 55.8}
    buckets = {}
    for inv in invoices:
        if inv["status"] != "Outstanding":
            continue
        d = inv["expected_in"]
        if 0 <= d <= days:
            inr = inv["amount"] * fx.get(inv.get("currency","USD"), 84.2)
            buckets[d] = buckets.get(d, 0) + inr
    return buckets


# ── SAMPLE DATA ───────────────────────────────────────────────────
TODAY = datetime.today()

def make_date(offset):
    return (TODAY + timedelta(days=offset)).strftime("%d %b %Y")

PROFILES = {
    "Riya: UX Designer (8 to 12 invoices/mo)": [
        {"invoice_no":"INV-2401","client":"Kroll Digital Inc.",   "amount":1800,"currency":"USD","days_outstanding":2, "payment_terms":14,"client_pay_score":4,"opened":True, "open_time":"2:14 PM EST","due_date":make_date(12),"status":"Outstanding","project":"Website Redesign"},
        {"invoice_no":"INV-2398","client":"Brightwave Studios",   "amount":950, "currency":"USD","days_outstanding":7, "payment_terms":14,"client_pay_score":3,"opened":True, "open_time":"11:03 AM EST","due_date":make_date(7),"status":"Outstanding","project":"Brand Identity"},
        {"invoice_no":"INV-2395","client":"Veritas Consulting",   "amount":2400,"currency":"GBP","days_outstanding":9, "payment_terms":7, "client_pay_score":2,"opened":False,"open_time":None,"due_date":make_date(-2),"status":"Outstanding","project":"UX Audit"},
        {"invoice_no":"INV-2390","client":"Nomad Labs",           "amount":600, "currency":"USD","days_outstanding":21,"payment_terms":30,"client_pay_score":5,"opened":True, "open_time":"9:47 AM PST","due_date":make_date(9),"status":"Outstanding","project":"UI Components"},
    ],
    "Sanjeev: Agency Principal (20 to 35 invoices/mo)": [
        {"invoice_no":"INV-0892","client":"Meridian Health Tech",  "amount":8500,"currency":"USD","days_outstanding":3, "payment_terms":30,"client_pay_score":4,"opened":True, "open_time":"3:22 PM EST","due_date":make_date(27),"status":"Outstanding","project":"Product Sprint"},
        {"invoice_no":"INV-0889","client":"Atlas Ventures",        "amount":4200,"currency":"EUR","days_outstanding":12,"payment_terms":14,"client_pay_score":2,"opened":False,"open_time":None,"due_date":make_date(-2),"status":"Outstanding","project":"Campaign Assets"},
        {"invoice_no":"INV-0885","client":"Sunrise SaaS",          "amount":6800,"currency":"USD","days_outstanding":18,"payment_terms":30,"client_pay_score":3,"opened":True, "open_time":"10:05 AM PST","due_date":make_date(12),"status":"Outstanding","project":"Growth Dashboard"},
        {"invoice_no":"INV-0880","client":"Capsule Consumer Goods","amount":3100,"currency":"GBP","days_outstanding":33,"payment_terms":30,"client_pay_score":3,"opened":True, "open_time":"4:11 PM GMT","due_date":make_date(-3),"status":"Outstanding","project":"Brand Refresh"},
        {"invoice_no":"INV-0877","client":"Quantum Dynamics",      "amount":9200,"currency":"USD","days_outstanding":5, "payment_terms":45,"client_pay_score":5,"opened":True, "open_time":"8:30 AM PST","due_date":make_date(40),"status":"Outstanding","project":"Enterprise Integration"},
    ],
    "Prachi: SaaS Founder (5 to 8 large invoices/mo)": [
        {"invoice_no":"INV-SaaS-047","client":"Orion Capital Partners","amount":24000,"currency":"USD","days_outstanding":8, "payment_terms":30,"client_pay_score":4,"opened":True, "open_time":"2:45 PM EST","due_date":make_date(22),"status":"Outstanding","project":"Q1 License"},
        {"invoice_no":"INV-SaaS-046","client":"NexGen Retail Group",   "amount":8500, "currency":"USD","days_outstanding":35,"payment_terms":30,"client_pay_score":2,"opened":True, "open_time":"11:22 AM CST","due_date":make_date(-5),"status":"Outstanding","project":"Enterprise Seat Expansion"},
        {"invoice_no":"INV-SaaS-045","client":"Forte Financial",       "amount":15000,"currency":"GBP","days_outstanding":4, "payment_terms":45,"client_pay_score":5,"opened":False,"open_time":None,"due_date":make_date(41),"status":"Outstanding","project":"Annual Contract"},
        {"invoice_no":"INV-SaaS-044","client":"BlueSky Ventures",      "amount":6000, "currency":"EUR","days_outstanding":12,"payment_terms":14,"client_pay_score":3,"opened":True, "open_time":"9:15 AM CET","due_date":make_date(-2),"status":"Outstanding","project":"Pilot License"},
    ],
}

CLIENT_HISTORY = {
    "Kroll Digital Inc.":    {"avg_days":9,  "on_time_pct":92, "total_paid":"$28,400", "invoices":8},
    "Brightwave Studios":    {"avg_days":16, "on_time_pct":71, "total_paid":"$12,200", "invoices":6},
    "Veritas Consulting":    {"avg_days":24, "on_time_pct":48, "total_paid":"$9,800",  "invoices":4},
    "Nomad Labs":            {"avg_days":6,  "on_time_pct":100,"total_paid":"$7,200",  "invoices":5},
    "Meridian Health Tech":  {"avg_days":11, "on_time_pct":88, "total_paid":"$82,000", "invoices":9},
    "Atlas Ventures":        {"avg_days":22, "on_time_pct":50, "total_paid":"$19,400", "invoices":5},
    "Sunrise SaaS":          {"avg_days":18, "on_time_pct":67, "total_paid":"$34,200", "invoices":7},
    "Capsule Consumer Goods":{"avg_days":29, "on_time_pct":55, "total_paid":"$24,800", "invoices":6},
    "Quantum Dynamics":      {"avg_days":7,  "on_time_pct":100,"total_paid":"$61,000", "invoices":8},
    "Orion Capital Partners":{"avg_days":10, "on_time_pct":90, "total_paid":"$180,000","invoices":12},
    "NexGen Retail Group":   {"avg_days":38, "on_time_pct":33, "total_paid":"$42,000", "invoices":6},
    "Forte Financial":       {"avg_days":8,  "on_time_pct":100,"total_paid":"$95,000", "invoices":10},
    "BlueSky Ventures":      {"avg_days":15, "on_time_pct":72, "total_paid":"$18,000", "invoices":4},
}


# ── SESSION STATE ─────────────────────────────────────────────────
if "profile" not in st.session_state:
    st.session_state.profile = None
if "invoices" not in st.session_state:
    st.session_state.invoices = None
if "dismissed" not in st.session_state:
    st.session_state.dismissed = set()
if "sent_followups" not in st.session_state:
    st.session_state.sent_followups = set()


# ─────────────────────────────────────────────────────────────────
# TOP NAVBAR
# ─────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="background:{NAVY1};border-bottom:1px solid rgba(255,255,255,0.06);
     padding:14px 36px;display:flex;align-items:center;justify-content:space-between;
     flex-wrap:wrap;gap:12px;position:sticky;top:0;z-index:100">
  <div style="display:flex;align-items:center;gap:14px">
    <div style="width:32px;height:32px;background:linear-gradient(135deg,{SKY},{TEAL});
         border-radius:8px;display:flex;align-items:center;justify-content:center;
         font-size:15px">📡</div>
    <div>
      <div style="font-family:'Fraunces',serif;font-size:19px;color:{WHITE};
           letter-spacing:0.01em;line-height:1">PaySignal</div>
      <div style="font-size:10px;color:{DIM};text-transform:uppercase;
           letter-spacing:0.1em">Receivables Intelligence</div>
    </div>
  </div>
  <div style="display:flex;gap:8px;flex-wrap:wrap">
    <span style="font-size:11px;color:{DIM};border:1px solid rgba(255,255,255,0.09);
         padding:3px 11px;border-radius:20px">MVP v1.0</span>
    <span style="font-size:11px;color:{DIM};border:1px solid rgba(255,255,255,0.09);
         padding:3px 11px;border-radius:20px">Portfolio Project by Aditya Bayar</span>
  </div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# LANDING: PROFILE SELECTOR
# ─────────────────────────────────────────────────────────────────
if st.session_state.profile is None:

    st.markdown(f"""
    <div style="padding:60px 36px 32px 36px;text-align:center">
      <div style="font-family:'Fraunces',serif;font-size:42px;color:{WHITE};
           font-weight:400;line-height:1.15;margin-bottom:14px">
        Stop waiting. Start knowing.
      </div>
      <p style="font-size:16px;color:{SLATE};max-width:520px;margin:0 auto 10px auto;
           line-height:1.7">
        PaySignal turns your outstanding invoices into an intelligence dashboard.
        Know when your client opened the invoice, predict payment timing,
        and get AI-drafted follow-ups at exactly the right moment.
      </p>
    </div>
    """, unsafe_allow_html=True)

    # Feature pills
    st.markdown(f"""
    <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap;
         margin-bottom:52px">
      {"".join(f'<span style="font-size:12px;color:{TEAL2};background:rgba(13,148,136,0.1);border:1px solid rgba(13,148,136,0.2);padding:4px 12px;border-radius:20px">{f}</span>'
      for f in ["📬 Read Receipts","⭐ Client Pay Score","🎯 Risk Classification",
                "🤖 AI Follow-up Drafts","💰 Cash Flow Forecast"])}
    </div>
    """, unsafe_allow_html=True)

    # Profile cards
    st.markdown(f"<div style='font-size:11px;font-weight:600;color:{DIM};text-transform:uppercase;letter-spacing:0.09em;text-align:center;margin-bottom:16px'>Choose a demo profile to explore</div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    profile_data = [
        (col1, "Riya: UX Designer (8 to 12 invoices/mo)",
         "Riya Kapoor", "UX Designer, Bengaluru",
         "8 to 12 invoices/month", "$2K to $6K monthly",
         "Loses 3 hours/week to manual follow-up. Sends WhatsApp within 2 hrs of every invoice.",
         SKY, "4 invoices"),
        (col2, "Sanjeev: Agency Principal (20 to 35 invoices/mo)",
         "Sanjeev Mehrotra", "Agency Principal, Hyderabad",
         "20 to 35 invoices/month", "$15K to $40K monthly",
         "30 invoices outstanding at any time. Monday morning follow-up takes 2 hours.",
         TEAL, "5 invoices"),
        (col3, "Prachi: SaaS Founder (5 to 8 large invoices/mo)",
         "Prachi Joshi", "SaaS CEO, Pune",
         "5 to 8 invoices/month", "$50K to $100K monthly",
         "One delayed enterprise invoice affects quarterly runway planning.",
         AMBER, "4 invoices"),
    ]

    for col, key, name, role, vol, rev, desc, accent, badge in profile_data:
        with col:
            st.markdown(f"""
            <div style="background:{NAVY1};border:1px solid rgba(255,255,255,0.07);
                 border-radius:14px;overflow:hidden;border-top:3px solid {accent}">
              <div style="padding:22px 22px 16px 22px">
                <div style="display:flex;align-items:center;gap:10px;margin-bottom:12px">
                  <div style="width:38px;height:38px;background:{accent}22;border-radius:50%;
                       display:flex;align-items:center;justify-content:center;
                       font-family:'Fraunces',serif;font-size:16px;color:{accent}">
                    {name[0]}
                  </div>
                  <div>
                    <div style="font-size:14px;font-weight:600;color:{WHITE}">{name}</div>
                    <div style="font-size:11px;color:{DIM}">{role}</div>
                  </div>
                </div>
                <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px">
                  <span style="font-size:10px;color:{accent};background:{accent}18;
                       padding:2px 8px;border-radius:4px;font-weight:600">{vol}</span>
                  <span style="font-size:10px;color:{DIM};background:rgba(255,255,255,0.05);
                       padding:2px 8px;border-radius:4px">{rev}</span>
                </div>
                <div style="font-size:13px;color:{SLATE};line-height:1.6">{desc}</div>
              </div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
            if st.button(f"Open {name.split()[0]}'s Dashboard", key=f"btn_{key}", use_container_width=True):
                raw = PROFILES[key]
                st.session_state.profile  = key
                st.session_state.invoices = [compute_invoice(i) for i in raw]
                st.rerun()


# ─────────────────────────────────────────────────────────────────
# MAIN DASHBOARD
# ─────────────────────────────────────────────────────────────────
else:
    invoices = st.session_state.invoices
    profile  = st.session_state.profile
    name     = profile.split(": ")[0]

    # ── TOP BAR ──
    outstanding = [i for i in invoices if i["status"] == "Outstanding"]
    high_risk   = [i for i in outstanding if i["risk"] == "High"]
    medium_risk = [i for i in outstanding if i["risk"] == "Medium"]
    low_risk    = [i for i in outstanding if i["risk"] == "Low"]
    total_usd   = sum(i["amount"] for i in outstanding)
    fx          = {"USD":84.2,"GBP":107.4,"EUR":91.6,"CAD":62.1,"AUD":55.8}
    total_inr   = sum(i["amount"] * fx.get(i.get("currency","USD"),84.2) for i in outstanding)

    st.markdown(f"""
    <div style="padding:28px 36px 0 36px">
      <div style="display:flex;align-items:center;justify-content:space-between;
           flex-wrap:wrap;gap:12px;margin-bottom:28px">
        <div>
          <div style="font-family:'Fraunces',serif;font-size:26px;color:{WHITE};
               font-weight:400;margin-bottom:4px">
            Good morning, {name.split(',')[0]}
          </div>
          <div style="font-size:13px;color:{DIM}">
            {TODAY.strftime('%A, %d %B %Y')}
            {"&nbsp;&nbsp;·&nbsp;&nbsp;<span style='color:" + CORAL + ";font-weight:600'>" + str(len(high_risk)) + " invoice" + ("s" if len(high_risk) != 1 else "") + " need" + ("" if len(high_risk) != 1 else "s") + " your attention today</span>" if high_risk else "&nbsp;&nbsp;·&nbsp;&nbsp;<span style='color:" + GREEN + "'>All invoices on track</span>"}
          </div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── STAT ROW ──
    st.markdown("<div style='padding:0 36px'>", unsafe_allow_html=True)
    c1,c2,c3,c4,c5 = st.columns(5)
    with c1:
        st.metric("Outstanding Invoices", len(outstanding))
    with c2:
        st.metric("Total Receivable", f"₹{total_inr/100000:.1f}L", delta="~" + ",".join([f"${total_usd:,.0f}"[::-1][i:i+3] for i in range(0,len(f"${total_usd:,.0f}"),3)])[::-1].strip(","))
    with c3:
        st.metric("High Risk", len(high_risk),
                  delta=f"{len(high_risk)} need action" if high_risk else "None",
                  delta_color="inverse" if high_risk else "normal")
    with c4:
        st.metric("Medium Risk", len(medium_risk),
                  delta="Watch these" if medium_risk else "None",
                  delta_color="off")
    with c5:
        opened_count = sum(1 for i in outstanding if i["opened"])
        st.metric("Clients Viewed Invoice",
                  f"{opened_count}/{len(outstanding)}",
                  delta="Read receipts active")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)
    st.markdown("<div style='padding:0 36px'>", unsafe_allow_html=True)

    # ── TABS ──
    tab1, tab2, tab3, tab4 = st.tabs([
        "📋   Invoice Intelligence",
        "🎯   Daily Digest",
        "💰   Cash Flow Forecast",
        "⭐   Client Profiles",
    ])

    # ────────────────────────────────────────────────────────────
    # TAB 1: INVOICE INTELLIGENCE
    # ────────────────────────────────────────────────────────────
    with tab1:
        st.markdown(f"""
        <div style="font-family:'Fraunces',serif;font-size:20px;color:{WHITE};
             font-weight:400;margin-bottom:6px">Invoice Intelligence</div>
        <div style="font-size:13px;color:{DIM};margin-bottom:24px">
          Every outstanding invoice scored for risk, enriched with client behavior,
          and paired with an AI-drafted follow-up.
        </div>
        """, unsafe_allow_html=True)

        # Sort: High first, then Medium, then Low
        sorted_inv = sorted(outstanding, key=lambda x: {"High":0,"Medium":1,"Low":2}[x["risk"]])

        for inv in sorted_inv:
            r     = inv["risk"]
            rc    = R_COL[r]
            rbg   = R_BG[r]
            score = inv["client_pay_score"]
            stars = "★" * score + "☆" * (5 - score)
            hist  = CLIENT_HISTORY.get(inv["client"], {})
            fu_sent = inv["invoice_no"] in st.session_state.sent_followups

            # Invoice card
            with st.expander(
                f"{R_ICON[r]}  {inv['invoice_no']}  ·  {inv['client']}  ·  "
                f"${inv['amount']:,.0f} {inv['currency']}  ·  "
                f"Day {inv['days_outstanding']}  ·  {r} Risk",
                expanded=(r == "High")
            ):
                left, right = st.columns([3, 2])

                with left:
                    # Invoice details
                    st.markdown(f"""
                    <div style="background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
                         border-radius:10px;padding:16px 18px;margin-bottom:14px">
                      <div style="font-size:11px;font-weight:600;color:{DIM};
                           text-transform:uppercase;letter-spacing:0.08em;margin-bottom:12px">
                        Invoice Details
                      </div>
                      <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">
                        {"".join(f'<div><div style="font-size:11px;color:{DIM}">{k}</div><div style="font-size:14px;color:{TEXT2};font-weight:500;margin-top:2px">{v}</div></div>'
                          for k,v in [
                            ("Invoice No.", inv["invoice_no"]),
                            ("Amount", f"${inv['amount']:,.0f} {inv['currency']}"),
                            ("Project", inv["project"]),
                            ("Due Date", inv["due_date"]),
                            ("Days Outstanding", f"{inv['days_outstanding']} of {inv['payment_terms']} days"),
                            ("Expected Payment", f"~{inv['expected_in']} days" if inv['expected_in'] > 0 else "Overdue"),
                          ])}
                      </div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Read receipt
                    if inv["opened"]:
                        st.markdown(f"""
                        <div style="background:rgba(5,150,105,0.1);border:1px solid rgba(5,150,105,0.2);
                             border-radius:10px;padding:12px 16px;margin-bottom:14px;
                             display:flex;align-items:center;gap:10px">
                          <div style="font-size:16px">✅</div>
                          <div>
                            <div style="font-size:13px;font-weight:600;color:{GREEN2}">Invoice Opened</div>
                            <div style="font-size:12px;color:{SLATE};margin-top:2px">
                              {inv['client']} viewed this invoice at {inv['open_time']}
                            </div>
                          </div>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div style="background:{CORAL}0D;border:1px solid {CORAL}30;
                             border-radius:10px;padding:12px 16px;margin-bottom:14px;
                             display:flex;align-items:center;gap:10px">
                          <div style="font-size:16px">📭</div>
                          <div>
                            <div style="font-size:13px;font-weight:600;color:{CORAL}">Not Yet Opened</div>
                            <div style="font-size:12px;color:{SLATE};margin-top:2px">
                              {inv['client']} has not viewed this invoice yet
                            </div>
                          </div>
                        </div>
                        """, unsafe_allow_html=True)

                with right:
                    # Risk assessment
                    st.markdown(f"""
                    <div style="background:{rbg};border:1px solid {rc}30;
                         border-radius:10px;padding:16px 18px;margin-bottom:14px">
                      <div style="font-size:11px;font-weight:600;color:{DIM};
                           text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px">
                        Risk Assessment
                      </div>
                      <div style="display:flex;align-items:center;gap:10px;margin-bottom:12px">
                        <div style="font-family:'Fraunces',serif;font-size:32px;
                             color:{rc};line-height:1">{r}</div>
                        <div>
                          <div style="font-size:12px;color:{SLATE}">Risk Level</div>
                          <div style="font-size:11px;color:{rc};margin-top:2px;font-weight:600">
                            {inv['fu_label']}
                          </div>
                        </div>
                      </div>
                      <div style="height:5px;background:rgba(255,255,255,0.06);
                           border-radius:3px;overflow:hidden;margin-bottom:10px">
                        <div style="height:100%;width:{inv['risk_raw']}%;background:{rc};border-radius:3px"></div>
                      </div>
                      <div style="font-size:11px;color:{DIM}">Risk Score: {inv['risk_raw']}/100</div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Client pay score
                    st.markdown(f"""
                    <div style="background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
                         border-radius:10px;padding:14px 16px;margin-bottom:14px">
                      <div style="font-size:11px;font-weight:600;color:{DIM};
                           text-transform:uppercase;letter-spacing:0.08em;margin-bottom:8px">
                        Client Pay Score
                      </div>
                      <div style="display:flex;align-items:center;gap:10px">
                        <div style="font-family:'Fraunces',serif;font-size:28px;
                             color:{AMBER2};line-height:1">{score}</div>
                        <div>
                          <div style="font-size:16px;letter-spacing:2px;color:{AMBER}">{stars}</div>
                          <div style="font-size:11px;color:{DIM};margin-top:2px">
                            Avg pay: {hist.get('avg_days', 'N/A')} days ·
                            On-time: {hist.get('on_time_pct', 'N/A')}%
                          </div>
                        </div>
                      </div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Follow-up timing
                    fu_color = CORAL if r == "High" else (AMBER if r == "Medium" else TEAL)
                    st.markdown(f"""
                    <div style="background:{fu_color}0D;border:1px solid {fu_color}25;
                         border-radius:10px;padding:12px 16px">
                      <div style="font-size:11px;font-weight:600;color:{DIM};
                           text-transform:uppercase;letter-spacing:0.08em;margin-bottom:6px">
                        Recommended Follow-up
                      </div>
                      <div style="font-size:14px;color:{fu_color};font-weight:600">
                        {inv['fu_day']}
                      </div>
                      <div style="font-size:12px;color:{SLATE};margin-top:3px">
                        Tone: {inv['fu_tone'].title()}
                      </div>
                    </div>
                    """, unsafe_allow_html=True)

                # AI Follow-up Draft
                st.markdown(f"""
                <div style="margin-top:6px;background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
                     border-radius:10px;padding:16px 18px">
                  <div style="display:flex;align-items:center;gap:8px;margin-bottom:12px">
                    <span style="font-size:14px">🤖</span>
                    <div style="font-size:12px;font-weight:600;color:{TEXT}">
                      AI-Generated Follow-up Draft
                    </div>
                    <span style="font-size:10px;color:{TEAL};background:rgba(13,148,136,0.12);
                         padding:2px 8px;border-radius:4px;font-weight:600;
                         text-transform:uppercase;letter-spacing:0.05em">
                      {inv['fu_tone'].title()} Tone
                    </span>
                  </div>
                  <div style="background:{NAVY3};border-radius:8px;padding:14px 16px;
                       font-size:13px;color:{SLATE};line-height:1.7;white-space:pre-wrap;
                       font-family:'Geist Mono',monospace;border-left:3px solid {fu_color}">
{build_draft(inv)}
                  </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

                btn1, btn2, btn3 = st.columns([2, 2, 3])
                with btn1:
                    if not fu_sent:
                        if st.button("✅ Mark Follow-up Sent", key=f"send_{inv['invoice_no']}"):
                            st.session_state.sent_followups.add(inv["invoice_no"])
                            st.rerun()
                    else:
                        st.markdown(f"""
                        <div style="background:rgba(5,150,105,0.1);border:1px solid rgba(5,150,105,0.2);
                             border-radius:8px;padding:8px 14px;font-size:12px;color:{GREEN2};
                             font-weight:600;text-align:center">
                          ✅ Follow-up Sent
                        </div>
                        """, unsafe_allow_html=True)
                with btn2:
                    if st.button("✓ Mark as Paid", key=f"paid_{inv['invoice_no']}"):
                        for i, x in enumerate(st.session_state.invoices):
                            if x["invoice_no"] == inv["invoice_no"]:
                                st.session_state.invoices[i]["status"] = "Paid"
                                break
                        st.rerun()

    # ────────────────────────────────────────────────────────────
    # TAB 2: DAILY DIGEST
    # ────────────────────────────────────────────────────────────
    with tab2:
        st.markdown(f"""
        <div style="font-family:'Fraunces',serif;font-size:20px;color:{WHITE};
             font-weight:400;margin-bottom:6px">Today's Action Digest</div>
        <div style="font-size:13px;color:{DIM};margin-bottom:24px">
          One recommended action per invoice. Process this entire list in under 3 minutes.
        </div>
        """, unsafe_allow_html=True)

        action_inv = [i for i in outstanding
                      if i["invoice_no"] not in st.session_state.dismissed]

        if not action_inv:
            st.markdown(f"""
            <div style="text-align:center;padding:60px 20px">
              <div style="font-size:40px;margin-bottom:16px">🎉</div>
              <div style="font-family:'Fraunces',serif;font-size:22px;color:{WHITE};
                   margin-bottom:8px">All clear</div>
              <div style="font-size:14px;color:{DIM}">
                No invoices need your attention right now.
              </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Summary
            h = sum(1 for i in action_inv if i["risk"]=="High")
            m = sum(1 for i in action_inv if i["risk"]=="Medium")
            l = sum(1 for i in action_inv if i["risk"]=="Low")

            st.markdown(f"""
            <div style="background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
                 border-radius:12px;padding:16px 20px;margin-bottom:20px;
                 display:flex;align-items:center;gap:24px;flex-wrap:wrap">
              <div style="font-size:13px;color:{SLATE}">
                {len(action_inv)} invoice{'s' if len(action_inv)!=1 else ''} today:
              </div>
              {f'<span style="color:{CORAL};font-weight:600;font-size:13px">🔴 {h} High Risk</span>' if h else ''}
              {f'<span style="color:{AMBER};font-weight:600;font-size:13px">🟡 {m} Medium Risk</span>' if m else ''}
              {f'<span style="color:{GREEN};font-weight:600;font-size:13px">🟢 {l} Low Risk</span>' if l else ''}
            </div>
            """, unsafe_allow_html=True)

            for inv in sorted(action_inv, key=lambda x: {"High":0,"Medium":1,"Low":2}[x["risk"]]):
                r  = inv["risk"]
                rc = R_COL[r]
                fu_sent = inv["invoice_no"] in st.session_state.sent_followups

                st.markdown(f"""
                <div style="background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
                     border-radius:12px;padding:18px 20px;margin-bottom:12px;
                     border-left:3px solid {rc}">
                  <div style="display:flex;align-items:flex-start;justify-content:space-between;
                       gap:16px;flex-wrap:wrap">
                    <div style="flex:1;min-width:200px">
                      <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px">
                        <span style="font-size:13px;color:{rc};font-weight:700;
                             background:{rc}18;padding:2px 8px;border-radius:4px">
                          {r} Risk
                        </span>
                        <span style="font-size:12px;color:{DIM}">{inv['invoice_no']}</span>
                      </div>
                      <div style="font-size:15px;font-weight:600;color:{TEXT};margin-bottom:4px">
                        {inv['client']}
                      </div>
                      <div style="font-size:13px;color:{SLATE}">
                        ${inv['amount']:,.0f} {inv['currency']} · Day {inv['days_outstanding']} outstanding
                        {' · <span style="color:' + GREEN2 + '">Opened ✓</span>' if inv['opened'] else ' · <span style="color:' + CORAL + '">Not opened</span>'}
                      </div>
                    </div>
                    <div style="background:{NAVY3};border-radius:8px;padding:12px 16px;
                         min-width:220px;flex-shrink:0">
                      <div style="font-size:10px;color:{DIM};text-transform:uppercase;
                           letter-spacing:0.07em;margin-bottom:4px">Recommended Action</div>
                      <div style="font-size:13px;color:{TEXT};font-weight:600;margin-bottom:2px">
                        {inv['fu_label']}
                      </div>
                      <div style="font-size:12px;color:{DIM}">
                        {inv['fu_day']} · {inv['fu_tone'].title()} tone
                      </div>
                    </div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

                d1, d2, d3 = st.columns([2, 2, 4])
                with d1:
                    if not fu_sent:
                        if st.button("Send Follow-up", key=f"d_send_{inv['invoice_no']}"):
                            st.session_state.sent_followups.add(inv["invoice_no"])
                            st.rerun()
                    else:
                        st.markdown(f"<div style='font-size:12px;color:{GREEN2};padding:8px 0;font-weight:600'>✅ Sent</div>", unsafe_allow_html=True)
                with d2:
                    if st.button("Dismiss", key=f"d_dismiss_{inv['invoice_no']}"):
                        st.session_state.dismissed.add(inv["invoice_no"])
                        st.rerun()
                st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

    # ────────────────────────────────────────────────────────────
    # TAB 3: CASH FLOW FORECAST
    # ────────────────────────────────────────────────────────────
    with tab3:
        st.markdown(f"""
        <div style="font-family:'Fraunces',serif;font-size:20px;color:{WHITE};
             font-weight:400;margin-bottom:6px">30-Day INR Cash Flow Forecast</div>
        <div style="font-size:13px;color:{DIM};margin-bottom:24px">
          Expected INR inflow from outstanding invoices based on client pay scores
          and historical payment behavior.
        </div>
        """, unsafe_allow_html=True)

        forecast = cashflow_forecast(outstanding)
        total_fc = sum(forecast.values())

        # Summary cards
        fc1, fc2, fc3 = st.columns(3)
        with fc1:
            st.metric("Expected in 30 Days",
                      f"₹{total_fc/100000:.1f}L",
                      delta=f"from {len([i for i in outstanding if i['expected_in'] <= 30])} invoices")
        week1 = sum(v for k,v in forecast.items() if k <= 7)
        with fc2:
            st.metric("Expected This Week",
                      f"₹{week1/100000:.1f}L",
                      delta=f"{len([i for i in outstanding if i['expected_in'] <= 7])} invoices due")
        overdue_inr = sum(i["amount"] * fx.get(i.get("currency","USD"),84.2)
                          for i in outstanding if i["days_outstanding"] > i["payment_terms"])
        with fc3:
            st.metric("Overdue Amount",
                      f"₹{overdue_inr/100000:.1f}L" if overdue_inr > 0 else "₹0",
                      delta=f"{len([i for i in outstanding if i['days_outstanding'] > i['payment_terms']])} overdue",
                      delta_color="inverse" if overdue_inr > 0 else "normal")

        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

        # Forecast timeline
        st.markdown(f"""
        <div style="font-size:12px;font-weight:600;color:{DIM};text-transform:uppercase;
             letter-spacing:0.07em;margin-bottom:14px">Invoice Payment Timeline</div>
        """, unsafe_allow_html=True)

        for inv in sorted(outstanding, key=lambda x: x["expected_in"]):
            exp = inv["expected_in"]
            r   = inv["risk"]
            rc  = R_COL[r]
            inr = inv["amount"] * fx.get(inv.get("currency","USD"),84.2)
            bar_pct = min(100, max(5, int(exp / 30 * 100)))
            overdue = inv["days_outstanding"] > inv["payment_terms"]

            st.markdown(f"""
            <div style="background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
                 border-radius:10px;padding:14px 18px;margin-bottom:8px">
              <div style="display:flex;align-items:center;justify-content:space-between;
                   gap:12px;flex-wrap:wrap;margin-bottom:8px">
                <div>
                  <div style="font-size:13px;font-weight:600;color:{TEXT}">{inv['client']}</div>
                  <div style="font-size:11px;color:{DIM}">{inv['invoice_no']} · ${inv['amount']:,.0f} {inv['currency']}</div>
                </div>
                <div style="text-align:right">
                  <div style="font-family:'Fraunces',serif;font-size:18px;color:{TEAL2}">
                    ₹{inr/100000:.1f}L
                  </div>
                  <div style="font-size:11px;color:{''+CORAL if overdue else DIM}">
                    {'⚠ Overdue' if overdue else f'Expected in {exp} days'}
                  </div>
                </div>
              </div>
              <div style="height:4px;background:rgba(255,255,255,0.05);border-radius:2px;overflow:hidden">
                <div style="height:100%;width:{bar_pct}%;background:{rc};border-radius:2px;opacity:0.7"></div>
              </div>
            </div>
            """, unsafe_allow_html=True)

        # FX reference
        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div style="background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
             border-radius:10px;padding:14px 18px">
          <div style="font-size:11px;font-weight:600;color:{DIM};text-transform:uppercase;
               letter-spacing:0.07em;margin-bottom:10px">Live FX Rates Used (Indicative)</div>
          <div style="display:flex;gap:20px;flex-wrap:wrap">
            {"".join(f'<div><span style="font-size:12px;color:{DIM}">{c}/INR</span><span style="font-family:\'Geist Mono\',monospace;font-size:13px;color:{TEXT2};margin-left:6px">₹{r}</span></div>'
              for c,r in [("USD","84.20"),("GBP","107.40"),("EUR","91.60"),("CAD","62.10"),("AUD","55.80")])}
          </div>
        </div>
        """, unsafe_allow_html=True)

    # ────────────────────────────────────────────────────────────
    # TAB 4: CLIENT PROFILES
    # ────────────────────────────────────────────────────────────
    with tab4:
        st.markdown(f"""
        <div style="font-family:'Fraunces',serif;font-size:20px;color:{WHITE};
             font-weight:400;margin-bottom:6px">Client Pay Profiles</div>
        <div style="font-size:13px;color:{DIM};margin-bottom:24px">
          Payment behavior history for every client you have transacted with.
          Scores update after every payment event.
        </div>
        """, unsafe_allow_html=True)

        clients_shown = list({i["client"] for i in outstanding})

        for client in clients_shown:
            hist  = CLIENT_HISTORY.get(client, {})
            inv_c = next((i for i in outstanding if i["client"]==client), None)
            if not inv_c: continue
            score  = inv_c["client_pay_score"]
            stars  = "★" * score + "☆" * (5-score)
            sc_col = GREEN2 if score >= 4 else (AMBER2 if score >= 3 else CORAL)
            ot_pct = hist.get("on_time_pct", 0)
            avg_d  = hist.get("avg_days", 0)
            pbar   = min(100, ot_pct)
            curr_inv = [i for i in outstanding if i["client"]==client]

            st.markdown(f"""
            <div style="background:{NAVY2};border:1px solid rgba(255,255,255,0.07);
                 border-radius:12px;padding:20px 22px;margin-bottom:14px">
              <div style="display:flex;align-items:flex-start;justify-content:space-between;
                   gap:16px;flex-wrap:wrap;margin-bottom:16px">
                <div style="display:flex;align-items:center;gap:14px">
                  <div style="width:44px;height:44px;background:{sc_col}22;border-radius:50%;
                       display:flex;align-items:center;justify-content:center;
                       font-family:'Fraunces',serif;font-size:20px;color:{sc_col}">
                    {client[0]}
                  </div>
                  <div>
                    <div style="font-size:16px;font-weight:600;color:{WHITE};margin-bottom:3px">
                      {client}
                    </div>
                    <div style="font-size:13px;color:{AMBER};letter-spacing:2px">{stars}</div>
                  </div>
                </div>
                <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px">
                  {"".join(f'<div style="text-align:center"><div style="font-family:\'Fraunces\',serif;font-size:22px;color:{TEXT2}">{v}</div><div style="font-size:10px;color:{DIM};margin-top:2px">{l}</div></div>'
                    for v,l in [
                      (f"{avg_d}d", "Avg Payment"),
                      (f"{ot_pct}%", "On Time"),
                      (hist.get("invoices", "N/A"), "Total Invoices"),
                    ])}
                </div>
              </div>
              <div style="height:5px;background:rgba(255,255,255,0.05);
                   border-radius:3px;overflow:hidden;margin-bottom:6px">
                <div style="height:100%;width:{pbar}%;
                     background:{''+GREEN2 if ot_pct>=75 else (AMBER2 if ot_pct>=50 else CORAL)};
                     border-radius:3px"></div>
              </div>
              <div style="font-size:11px;color:{DIM}">
                On-time payment rate · Total paid: {hist.get("total_paid", "N/A")}
              </div>
              {f'<div style="margin-top:12px;padding-top:12px;border-top:1px solid rgba(255,255,255,0.05);font-size:12px;color:{DIM}">{len(curr_inv)} outstanding invoice{"s" if len(curr_inv)!=1 else ""}: {", ".join(i["invoice_no"] for i in curr_inv)}</div>' if curr_inv else ""}
            </div>
            """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # ── BACK BUTTON ──
    st.markdown("<div style='height:32px'></div>", unsafe_allow_html=True)
    st.markdown("<div style='padding:0 36px 40px 36px'>", unsafe_allow_html=True)
    if st.button("← Switch Profile"):
        st.session_state.profile  = None
        st.session_state.invoices = None
        st.session_state.dismissed = set()
        st.session_state.sent_followups = set()
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    # ── FOOTER ──
    st.markdown(f"""
    <div style="background:{NAVY1};border-top:1px solid rgba(255,255,255,0.06);
         padding:20px 36px;display:flex;align-items:center;justify-content:space-between;
         flex-wrap:wrap;gap:10px">
      <div style="font-family:'Fraunces',serif;font-size:16px;color:{WHITE};font-weight:400">
        PaySignal
      </div>
      <div style="font-size:12px;color:{DIM}">
        Receivables Intelligence for Cross-Border Payments &nbsp;·&nbsp;
        Portfolio Project by Aditya Bayar &nbsp;·&nbsp; April 2026
      </div>
    </div>
    """, unsafe_allow_html=True)
