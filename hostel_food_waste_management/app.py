import streamlit as st
import pandas as pd
from streamlit_option_menu import option_menu
import plotly.express as px
from utils import save_data, load_data, get_insights, get_all_food_names, get_food_stats, save_student_data, load_student_data, save_feedback_data, load_feedback_data, save_monthly_feedback, load_monthly_feedback_data, load_student_registry
from impact_utils import calculate_financial_loss, calculate_meals_lost, calculate_co2_impact, estimate_waste_weight, get_smart_suggestions
from sms.fast2sms_sender import send_sms, send_sms_from_env
import os
from dotenv import load_dotenv




st.set_page_config(page_title="Hostel Food Waste Manager", layout="wide")

st.title("🍛 Hostel Food Waste Management System")


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Manrope:wght@400;500;600;700&family=Poppins:wght@400;500;600;700&display=swap');

:root {
    --text-main: #f4fbff;
    --text-soft: #d7ecf7;
    --panel-bg: rgba(5, 32, 64, 0.42);
    --panel-border: rgba(255, 255, 255, 0.22);
    --sidebar-bg: #f7fbff;
    --sidebar-text: #000000;
    --sidebar-muted: #1f1f1f;
    --input-bg: #ffffff;
    --input-text: #0b2b3c;
    --input-border: #cbd8e3;
}

/* Double-color ocean waves background */
.stApp {
    background-image:
        radial-gradient(95% 55% at 15% 115%, rgba(255, 255, 255, 0.18) 0 28%, transparent 29%),
        radial-gradient(95% 55% at 35% 125%, rgba(255, 255, 255, 0.12) 0 28%, transparent 29%),
        linear-gradient(145deg, #022c56 0%, #00b4d8 100%);
    background-size: 230% 110px, 230% 150px, cover;
    background-position: -20% 105%, 10% 120%, center;
    background-attachment: fixed;
    animation: oceanWaves 16s linear infinite;
}

html, body, [class*="css"]  {
    font-family: "Manrope", "Segoe UI", sans-serif !important;
    color: var(--text-main);
}

@keyframes oceanWaves {
    0% { background-position: -20% 105%, 10% 120%, center; }
    50% { background-position: 60% 40%, 75% 55%, center; }
    100% { background-position: 140% -25%, 160% -10%, center; }
}

@keyframes pageFadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes riseIn {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes titleFloat {
    0% { transform: translateY(0); }
    50% { transform: translateY(-4px); }
    100% { transform: translateY(0); }
}

@keyframes glowPulse {
    0% { box-shadow: 0 0 0 rgba(0, 180, 216, 0.00); }
    50% { box-shadow: 0 0 24px rgba(0, 180, 216, 0.28); }
    100% { box-shadow: 0 0 0 rgba(0, 180, 216, 0.00); }
}

.auth-shell {
    display: grid;
    grid-template-columns: minmax(300px, 520px) minmax(260px, 1fr);
    gap: 28px;
    align-items: stretch;
    margin: 12px 0 24px;
}

.auth-card {
    background: rgba(7, 33, 61, 0.52);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 18px;
    padding: 28px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 24px 60px rgba(2, 22, 40, 0.28);
    animation: riseIn 0.6s ease both;
}

.auth-card::before {
    content: "";
    position: absolute;
    inset: -40% -60% auto auto;
    width: 220px;
    height: 220px;
    background: radial-gradient(circle, rgba(0, 180, 216, 0.36) 0%, rgba(0, 180, 216, 0) 70%);
    opacity: 0.9;
    animation: shimmerOrb 7s ease-in-out infinite;
}

.auth-title {
    font-family: "Sora", "Segoe UI", sans-serif;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 10px;
}

.auth-subtitle {
    color: var(--text-soft);
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 18px;
}

.auth-pill {
    display: inline-flex;
    gap: 6px;
    align-items: center;
    padding: 6px 12px;
    border-radius: 999px;
    background: rgba(0, 180, 216, 0.18);
    border: 1px solid rgba(0, 180, 216, 0.4);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.4px;
    text-transform: uppercase;
}

.auth-visual {
    background: linear-gradient(150deg, rgba(255, 255, 255, 0.08), rgba(0, 126, 160, 0.16));
    border-radius: 20px;
    padding: 26px;
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.18);
    min-height: 320px;
}

.auth-visual::before,
.auth-visual::after {
    content: "";
    position: absolute;
    width: 240px;
    height: 240px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(255, 255, 255, 0.22) 0%, rgba(0, 180, 216, 0) 70%);
    animation: orbit 10s ease-in-out infinite;
}

.auth-visual::before {
    top: -120px;
    right: -90px;
}

.auth-visual::after {
    bottom: -120px;
    left: -90px;
    animation-delay: 2s;
}

.auth-stat {
    background: rgba(6, 32, 58, 0.6);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 14px;
    padding: 14px 16px;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-weight: 700;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(255, 255, 255, 0.06);
    padding: 6px;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.12);
}

.stTabs [data-baseweb="tab"] {
    color: #d7ecf7 !important;
    font-weight: 700 !important;
    padding: 10px 16px !important;
    border-radius: 10px !important;
    background: transparent !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #0aa6c8, #0b7fab) !important;
    color: #ffffff !important;
    box-shadow: 0 8px 18px rgba(10, 40, 55, 0.25);
}

@keyframes shimmerOrb {
    0% { transform: translate(0, 0) scale(1); }
    50% { transform: translate(-16px, 12px) scale(1.08); }
    100% { transform: translate(0, 0) scale(1); }
}

@keyframes orbit {
    0% { transform: translate(0, 0); opacity: 0.55; }
    50% { transform: translate(18px, -12px); opacity: 0.9; }
    100% { transform: translate(0, 0); opacity: 0.55; }
}

.main .block-container {
    animation: pageFadeIn 0.8s ease;
}

h1 {
    font-family: "Sora", "Segoe UI", sans-serif !important;
    font-weight: 800 !important;
    letter-spacing: 0.4px;
    text-shadow: 0 2px 18px rgba(0, 0, 0, 0.35);
    animation: titleFloat 3.5s ease-in-out infinite;
}

h2, h3 {
    font-family: "Sora", "Segoe UI", sans-serif !important;
    font-weight: 700 !important;
    text-shadow: 0 1px 12px rgba(0, 0, 0, 0.28);
}

[data-testid="stVerticalBlock"] > div {
    animation: riseIn 0.55s ease both;
}

h1, h2, h3, p, label, .stMarkdown, .stText {
    color: var(--text-main) !important;
}

p, label, .stMarkdown, .stText, .stCaption {
    color: var(--text-soft) !important;
    font-weight: 600 !important;
    text-shadow: 0 1px 8px rgba(0, 0, 0, 0.22);
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid rgba(0, 0, 0, 0.12);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stMarkdown,
[data-testid="stSidebar"] .stText,
[data-testid="stSidebar"] .stCaption {
    color: var(--sidebar-text) !important;
    text-shadow: none;
}

div[data-testid="stMetric"] {
    backdrop-filter: blur(4px);
    background: var(--panel-bg);
    border: 1px solid var(--panel-border);
    border-radius: 12px;
    animation: glowPulse 3.2s ease-in-out infinite;
}

[data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
    color: var(--text-main) !important;
    font-weight: 700 !important;
}

[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea,
[data-baseweb="select"] > div {
    color: var(--input-text) !important;
    background: var(--input-bg) !important;
    border: 1px solid var(--input-border) !important;
    border-radius: 10px !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.15s ease;
}

[data-baseweb="select"] * {
    color: var(--input-text) !important;
}

[data-baseweb="input"] input:focus,
[data-baseweb="textarea"] textarea:focus,
[data-baseweb="select"] > div:focus-within {
    border-color: #0aa6c8 !important;
    box-shadow: 0 0 0 3px rgba(10, 166, 200, 0.22) !important;
    transform: translateY(-1px);
}

.stButton > button {
    color: #ffffff !important;
    font-weight: 700 !important;
    border: 1px solid rgba(255, 255, 255, 0.28) !important;
    background: linear-gradient(135deg, #0096c7, #0077b6) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease, background 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px) scale(1.02);
    box-shadow: 0 8px 18px rgba(0, 0, 0, 0.25);
}

.stButton > button:active {
    transform: translateY(0) scale(0.98);
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
}
</style>
""", unsafe_allow_html=True)

def load_student_registry():
    if os.path.exists("student_registry.csv"):
        df = pd.read_csv("student_registry.csv")
        if "Phone" not in df.columns and "Mobile_Number" in df.columns:
            df = df.rename(columns={"Mobile_Number": "Phone"})
        if "Name" not in df.columns and "Student_Name" in df.columns:
            df = df.rename(columns={"Student_Name": "Name"})
        return df
    return pd.DataFrame(columns=["Name", "Phone", "Year"])

def render_public_monthly_feedback():
    st.markdown("## Monthly Student Feedback")
    st.write("Please share your feedback for this month.")

    registry = load_student_registry()
    phone_param = st.query_params.get("phone") if hasattr(st, "query_params") else None

    with st.form("public_monthly_feedback_form"):
        phone = st.text_input("Mobile Number", value=phone_param or "")
        rating = st.slider("Rating (1 = Poor, 5 = Excellent)", min_value=1, max_value=5, value=4)
        comment = st.text_area("Comments / Suggestions")
        submit = st.form_submit_button("Submit Feedback")

        if submit:
            if not phone or not phone.isdigit() or len(phone) < 10:
                st.error("Please enter a valid mobile number.")
                return
            if not registry.empty and phone not in registry["Phone"].astype(str).tolist():
                st.error("This number is not in the student registry.")
                return
            save_monthly_feedback(pd.Timestamp.now().date(), phone, rating, comment)
            st.success("Thank you! Your feedback has been saved.")
        return




feedback_mode = False
if hasattr(st, "query_params"):
    feedback_mode = st.query_params.get("feedback") == "1"

if feedback_mode:
    render_public_monthly_feedback()
    st.stop()

# Sidebar for Navigation
# Sidebar for Navigation
with st.sidebar:
    selected = option_menu(
        menu_title="Main Menu",  # required
        options=["Welcome", "Daily Update", "Student Log", "Student Feedback", "Dashboard & Insights", "AI Waste Bot", "Monthly SMS", "Instruction Panel"],  # required
        icons=["house", "journal-check", "people-fill", "chat-text-fill", "graph-up-arrow", "robot", "book-half"],  # optional
        menu_icon="cast",  # optional
        default_index=0,
        styles={
            "container": {"padding": "0.5rem", "background-color": "rgba(0,0,0,0)"},
            "menu-title": {"color": "#000000", "font-size": "19px", "font-weight": "800", "font-family": "Sora, Segoe UI, sans-serif", "letter-spacing": "0.2px"},
            "icon": {"color": "#000000", "font-size": "18px"},
            "nav-link": {
                "color": "#000000",
                "font-size": "16px",
                "font-family": "Manrope, Segoe UI, sans-serif",
                "font-weight": "700",
                "text-align": "left",
                "margin": "6px 0",
                "padding": "10px 12px",
                "border-radius": "10px",
                "--hover-color": "rgba(0, 0, 0, 0.08)",
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #0aa6c8, #0b7fab)",
                "color": "#ffffff",
                "font-weight": "800",
                "box-shadow": "0 8px 18px rgba(10, 40, 55, 0.25)",
            },
        },
    )
page = selected

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip:** Consistent tracking helps reduce waste by 20% over time!")

if page == "Welcome":
    st.markdown(f"""
        <div class="auth-shell">
            <div class="auth-card">
                <div class="auth-pill">welcome</div>
                <div class="auth-title">Hello, welcome</div>
                <div class="auth-subtitle">Reduce hostel food waste with smart tracking, AI insights, and student feedback.</div>
                <div style="height:10px"></div>
                <div class="auth-stat">Daily Logs <span>Fast entry</span></div>
                <div class="auth-stat">Live Insights <span>Actionable</span></div>
                <div class="auth-stat">Student Voice <span>Feedback</span></div>
                <div style="height:12px"></div>
                <div class="auth-pill">Start here</div>
                <p>Use the sidebar to add daily waste logs, attendance, and feedback. Then open Dashboard & Insights to see trends.</p>
            </div>
            <div class="auth-visual">
                <h3>Project Highlights</h3>
                <div class="auth-stat">Waste Reduction <span>20%+</span></div>
                <div class="auth-stat">Cost Savings <span>₹</span></div>
                <div class="auth-stat">CO₂ Impact <span>Measured</span></div>
                <div style="height:10px"></div>
                <p>Designed for a college final-year AI demo: clean visuals, clear flow, and data-first storytelling.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

elif page == "Daily Update":
    st.header("📝 Daily Food Log")
    
    st.write("Enter details about food preparation and waste.")
    
    with st.form("food_entry_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            date = st.date_input("Date")
            meal_type = st.selectbox("Meal Type", ["Breakfast", "Lunch", "Dinner", "Snacks"])
            food_item = st.text_input("Main Food Item (e.g., Rice, Dal, Chapati)")
            
            # Smart Suggestions
            if food_item:
                df = load_data()
                suggestion = get_smart_suggestions(df, meal_type=meal_type, food_item=food_item)
                if suggestion:
                    st.info(suggestion['recommendation'])
        
        with col2:
            consumption = st.select_slider("Consumption Level", options=["Low", "Medium", "High"])
            waste_level = st.select_slider("Waste Level", options=["None", "Low", "Medium", "High"])
            wasted_items = st.text_input("Specific Wasted Items (if any)")
        
        notes = st.text_area("Additional Notes (Reasons for waste, student feedback, etc.)")
        
        submitted = st.form_submit_button("Submit Entry")
        
        if submitted:
            if food_item:
                save_data(date, meal_type, food_item, consumption, waste_level, wasted_items, notes)
                st.success("✅ Recorded successfully!")
            else:
                st.error("⚠️ Please enter a food item.")

elif page == "Student Log":
    st.header("👥 Student Attendance Log")
    
    st.write("Track the number of students present for each meal to better estimate food requirements.")
    
    # 1. Input Form
    with st.expander("📝 Log Attendance", expanded=True):
        with st.form("student_log_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                log_date = st.date_input("Date")
                meal_type_log = st.selectbox("Meal Period", ["Breakfast", "Lunch", "Dinner", "Snacks"])
            
            with col2:
                total_students = st.number_input("Total Registered Students", min_value=0, value=100, step=1)
                present_students = st.number_input("Students Present (Count)", min_value=0, value=80, step=1)
            
            submit_log = st.form_submit_button("Save Attendance")
            
            if submit_log:
                if present_students > total_students:
                    st.error("⚠️ 'Present Students' cannot exceed 'Total Registered Students'.")
                else:
                    save_student_data(log_date, meal_type_log, total_students, present_students)
                    st.success(f"✅ Attendance recorded for {meal_type_log} on {log_date}!")

    # 2. View History & Metrics
    st.subheader("📊 Attendance Trends")
    
    student_df = load_student_data()
    
    if not student_df.empty:
        # Convert date column to datetime for sorting
        student_df['Date'] = pd.to_datetime(student_df['Date'])
        student_df = student_df.sort_values(by="Date", ascending=False)
        
        # Metrics
        latest_entry = student_df.iloc[0]
        avg_attendance = (student_df['Present_Students'] / student_df['Total_Students'] * 100).mean()
        
        m1, m2, m3 = st.columns(3)
        m1.metric("Latest Attendance", f"{latest_entry['Present_Students']}/{latest_entry['Total_Students']}")
        m2.metric("Avg. Attendance Rate", f"{avg_attendance:.1f}%")
        m3.metric("Total Logs", len(student_df))
        
        # Display Data
        st.dataframe(student_df, use_container_width=True)
        
        # Simple Chart
        fig_att = px.line(student_df, x='Date', y='Present_Students', color='Meal_Type', 
                          title="Attendance Trends over Time", template='plotly_dark', markers=True)
        st.plotly_chart(fig_att, use_container_width=True)
        
    else:
        st.info("No attendance records found. Start logging above!")

elif page == "Student Feedback":
    st.header("📝 Student Feedback & Preferences")
    st.write("We value your input! Help us improve the menu and reduce waste.")

    # 1. Feedback Form
    with st.expander("💬 Submit Feedback", expanded=True):
        with st.form("feedback_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                fb_date = st.date_input("Date")
                student_year = st.selectbox("Year of Study", ["1st Year", "2nd Year", "3rd Year", "4th Year", "PG"])
                mobile_number = st.text_input("Mobile Number (Optional)")
            
            with col2:
                favorite_food = st.text_input("Favorite Food Item (What do you want more of?)")
                suggestions = st.text_area("Suggestions / How to reduce waste?")
            
            submit_fb = st.form_submit_button("Submit Feedback")
            
            if submit_fb:
                save_feedback_data(fb_date, student_year, mobile_number, favorite_food, suggestions)
                st.success("✅ Thank you! Your feedback has been recorded.")

    # 2. Feedback Analysis
    st.subheader("📊 Voice of Students")
    
    fb_df = load_feedback_data()
    
    if not fb_df.empty:
        # Top Favorites
        st.markdown("##### 🏆 Most Requested Foods")
        if not fb_df['Favorite_Food'].dropna().empty:
            fav_counts = fb_df['Favorite_Food'].value_counts().head(5)
            st.bar_chart(fav_counts)
        else:
            st.info("No favorite foods recorded yet.")

        # Recent Suggestions
        st.markdown("##### 🗣️ Recent Suggestions")
        for idx, row in fb_df.sort_values(by="Date", ascending=False).head(5).iterrows():
            st.info(f"**{row['Student_Year']}**: {row['Suggestions']} _({row['Favorite_Food']})_")

        # Distribution by Year
        st.markdown("##### 👥 Feedback by Year")
        year_dist = fb_df['Student_Year'].value_counts()
        fig_year = px.pie(values=year_dist.values, names=year_dist.index, title="Participation by Year Group", 
                          color_discrete_sequence=px.colors.sequential.Bluered)
        st.plotly_chart(fig_year, use_container_width=True)

    else:
        st.info("No feedback yet. Be the first to share your thoughts!")

elif page == "Monthly SMS":
    st.header("📣 Monthly SMS Sender")
    st.write("Send a feedback survey link to all students via Fast2SMS.")

    with st.form("monthly_sms_form"):
        base_url = st.text_input("Feedback Link Base URL", placeholder="https://example.com/feedback")
        sms_template = st.text_area("SMS Message (use {name} and {link})", value="Hi {name}, please share feedback: {link}")
        send_all = st.form_submit_button("Send SMS to All Students")

    if send_all:
        load_dotenv()
        api_key = os.getenv("FAST2SMS_API")
        if not api_key:
            st.error("API is missing. Please set FAST2SMS_API in your .env file.")
        else:
            # load student registry
            students = load_student_registry()
            if students is None or students.empty:
                st.info("No student registry found. Ensure student_registry.csv exists.")
            else:
                total = len(students)
                progress = st.progress(0)
                success = 0
                failed = 0
                i = 0
                for idx, row in students.iterrows():
                    i += 1
                    name = str(row.get('Name', ''))
                    sid = str(row.get('Student_ID', ''))
                    phone = str(row.get('Mobile_Number', '')).strip()
                    if not phone or phone.lower() in ['nan', '']:
                        failed += 1
                        progress.progress(int(i/total*100))
                        continue

                    # build unique link
                    link = base_url.rstrip('/') + f"?id={sid}"
                    personalized = sms_template.replace('{name}', name).replace('{link}', link)

                    try:
                        # send per-student (personalized)
                        send_sms(api_key, [phone], personalized)
                        success += 1
                    except Exception as e:
                        failed += 1
                    progress.progress(int(i/total*100))

                st.success(f"SMS sending complete — Success: {success}, Failed: {failed}")

    st.markdown("---")
    st.subheader("Monthly SMS Feedback (Collected)")
    monthly_df = load_monthly_feedback_data()
    if not monthly_df.empty:
        monthly_df["Date"] = pd.to_datetime(monthly_df["Date"])
        avg_rating = monthly_df["Rating"].mean()
        c1, c2 = st.columns(2)
        c1.metric("Avg Rating", f"{avg_rating:.2f}/5")
        c2.metric("Total Responses", len(monthly_df))
        st.bar_chart(monthly_df["Rating"].value_counts().sort_index())
        st.dataframe(monthly_df.sort_values(by="Date", ascending=False).head(10), use_container_width=True)
    else:
        st.info("No monthly SMS feedback collected yet.")

    # Monthly SMS feedback stats shown above. Sender UI is implemented earlier for personalized messages.

elif page == "__removed__monthly_sms__":
    st.header("ðŸ“² Monthly SMS Feedback")
    st.write("Send a monthly feedback request to all students.")

    registry = load_student_registry()
    numbers = registry["Phone"].astype(str).tolist() if not registry.empty else []

    base_url = st.text_input("Feedback Link Base URL", placeholder="https://your-app-url")
    message_template = st.text_area(
        "SMS Message",
        value="Hi {name}, please share your feedback for this month: {link}",
        height=120,
    )
    send_btn = st.button("Send SMS to All Students")

    if send_btn:
        if not numbers:
            st.error("No student phone numbers found in student_registry.csv.")
        elif not base_url:
            st.error("Please enter your app's public URL.")
        else:
            sent = 0
            for _, row in registry.iterrows():
                name = row.get("Name", "Student")
                phone = str(row.get("Phone", "")).strip()
                if not phone:
                    continue
                link = f"{base_url}?feedback=1&phone={phone}"
                message = message_template.format(name=name, link=link)
                try:
                    send_sms_from_env([phone], message)
                    sent += 1
                except Exception as e:
                    st.error(f"Failed to send to {phone}: {e}")
            if sent:
                st.success(f"SMS sent to {sent} students.")

elif page == "Dashboard & Insights":
    st.header("📊 Usage & Waste Analytics")
    
    df = load_data()
    
    if not df.empty:
        # Calculate Impact Metrics
        df['Waste_Weight_Kg'] = df.apply(lambda x: estimate_waste_weight(x['Waste_Level'], x['Consumption']), axis=1)
        total_waste_kg = df['Waste_Weight_Kg'].sum()
        total_financial_loss = df.apply(lambda x: calculate_financial_loss(x['Waste_Level'], x['Consumption']), axis=1).sum()
        total_meals_lost = calculate_meals_lost(total_waste_kg)
        total_co2 = calculate_co2_impact(total_waste_kg)
        
        # Display Impact Metrics
        st.subheader("🌍 Impact Tracker")
        c1, c2, c3 = st.columns(3)
        c1.metric("Financial Loss (Est.)", f"₹{total_financial_loss:,.0f}", delta_color="inverse")
        c2.metric("Meals Wasted", f"{total_meals_lost:.1f}", "Meals that could be served", delta_color="inverse")
        c3.metric("CO2 Footprint", f"{total_co2:.1f} kg", "Environmental Impact", delta_color="inverse")
        
        st.markdown("---")
        # Layout metrics
        total_entries = len(df)
        high_waste_count = len(df[df['Waste_Level'] == 'High'])
        
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Records", total_entries)
        m2.metric("High Waste Incidents", high_waste_count)
        
        # Charts row 1
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🗑️ Waste Level Distribution")
            fig_waste = px.pie(df, names='Waste_Level', title='Overall Waste Status', hole=0.4, 
                               color_discrete_sequence=px.colors.sequential.RdBu, template='plotly_white')
            st.plotly_chart(fig_waste, use_container_width=True)
            
        with col2:
            st.subheader("🍽️ Consumption Overview")
            fig_cons = px.pie(df, names='Consumption', title='Consumption Levels', hole=0.4,
                              color_discrete_sequence=px.colors.sequential.Teal, template='plotly_white')
            st.plotly_chart(fig_cons, use_container_width=True)

        # Charts row 2
        st.subheader("📉 High Waste Analysis by Food Item")
        
        # Calculate waste percentage for each food item
        food_groups = df.groupby('Food_Item')
        waste_stats = []
        
        for food, group in food_groups:
            total_count = len(group)
            # Count "High" and "Medium" as significant waste
            waste_count = len(group[group['Waste_Level'].isin(['High', 'Medium'])])
            waste_pct = (waste_count / total_count) * 100
            waste_stats.append({'Food': food, 'Waste %': waste_pct, 'Total Served': total_count})
            
        waste_df = pd.DataFrame(waste_stats).sort_values(by='Waste %', ascending=False)
        
        fig_bar = px.bar(waste_df, x='Food', y='Waste %', text_auto='.1f',
                         title="Percentage of Times Food was Wasted (Medium/High)",
                         color='Waste %', color_continuous_scale='Reds', template='plotly_white')
        st.plotly_chart(fig_bar, use_container_width=True)
            
        st.subheader("📋 Recent Data")
        st.dataframe(df.sort_values(by="Date", ascending=False).head(10))
        
    else:
        st.info("No data available yet. Go to 'Daily Update' to add records.")

elif page == "AI Waste Bot":
    st.header("🤖 Food Waste AI Assistant")
    
    # -------------------------------------------------------------------------
    # Groq API Setup
    # -------------------------------------------------------------------------
    # Check for API key in secrets or environment, otherwise ask user
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    if api_key is None:
        st.info("⚠️ Please enter your Groq API Key in the sidebar to activate the AI assistant.")
        st.stop()
    
    try:
        from groq import Groq
        client = Groq(api_key=api_key)
    except ImportError:
        st.error("❌ The 'groq' library is not installed. Please run: pip install groq")
        st.stop()
    except Exception as e:
        st.error(f"❌ Error initializing Groq client: {e}")
        st.stop()

    st.markdown("""
    I can help you analyze patterns and suggest ways to reduce waste!
    **Example questions:**
    - "Tell me about Dosa waste trends"
    - "What are the most wasted items?"
    - "Compare breakfast and dinner waste"
    """)

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Ask about food waste patterns..."):
        # Display user message in chat message container
        st.chat_message("user").markdown(prompt)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Prepare Data Context
        df = load_data()
        if df.empty:
            data_context = "No data available in the system yet."
        else:
            # 1. Recent Data (Last 30 entries)
            recent_data = df.sort_values('Date', ascending=False).head(30).to_csv(index=False)
            
            # 2. Daily Waste Summary (Last 7 days)
            df['Date'] = pd.to_datetime(df['Date'])
            last_7_days = df[df['Date'] >= (pd.Timestamp.now() - pd.Timedelta(days=7))]
            daily_waste = last_7_days.groupby('Date')['Waste_Level'].value_counts().unstack().fillna(0)
            
            # 3. Tomorrow's Prediction Insights
            tomorrow = pd.Timestamp.now() + pd.Timedelta(days=1)
            tomorrow_day = tomorrow.strftime("%A")
            
            # Filter for historical data on this day of week
            # Note: We need to ensure we can filter by day name. 
            # If 'Date' is string in CSV, we convert it; if already datetime in df (which we did above), good.
            df['Day_Name'] = df['Date'].dt.day_name()
            historical_day_data = df[df['Day_Name'] == tomorrow_day]
            
            # Find best foods (Low Waste + High Consumption)
            good_foods = historical_day_data[
                (historical_day_data['Waste_Level'] == 'None') & 
                (historical_day_data['Consumption'] == 'High')
            ]['Food_Item'].value_counts().head(3).index.tolist()
            
            # Find worst foods (High Waste)
            bad_foods = historical_day_data[
                historical_day_data['Waste_Level'] == 'High'
            ]['Food_Item'].value_counts().head(3).index.tolist()
            
            data_context = f"""
            TODAY'S DATE: {pd.Timestamp.now().strftime('%Y-%m-%d')}
            TOMORROW IS: {tomorrow_day}
            
            --- HISTORICAL INSIGHTS FOR {tomorrow_day}s ---
            Based on past data, these foods perform best on {tomorrow_day}s (High Consumption, Low Waste): {', '.join(good_foods)}
            Avoid these foods on {tomorrow_day}s (High Waste history): {', '.join(bad_foods)}
            
            --- RECENT DATA (Last 30 Records) ---
            {recent_data}
            
            --- DAILY WASTE SUMMARY (Last 7 Days) ---
            {daily_waste.to_string()}
            """

        system_prompt = f"""You are a smart Data Analyst for a Hostel Food Waste Management System. 
        Your goal is to help reducing food waste by analyzing the provided data.
        
        CONTEXT DATA:
        {data_context}
        
        INSTRUCTIONS:
        1. Answer based ONLY on the provided data.
        2. Be concise but helpful. 
        3. If specific numbers are available, quote them.
        4. If asked about "Tomorrow", recommend foods from the "Best Performing" list for that specific day of the week.
        5. If high waste is detected, suggest actionable steps (e.g., "Reduce quantity by 10%", "Check spice levels").
        6. Format your response in clean Markdown.
        """

        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt},
                ],
                model="llama-3.1-8b-instant", # User wanted "llama instant" but Groq model names are specific. Reverting to a known working model or using the exact string if they insist, but "llama instant" is likely not a valid Groq model ID. I will use the standard powerful one.
                temperature=0.5,
                max_tokens=1024,
            )
            response = chat_completion.choices[0].message.content
        except Exception as e:
            # Fallback for model name error if "llama instant" was really intended for another provider, 
            # but for Groq we need valid IDs. 
            response = f"❌ Error contacting AI service: {str(e)}"

        # Display assistant response in chat message container
        with st.chat_message("assistant"):
            st.markdown(response)
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})


elif page == "Instruction Panel":
    st.header("📘 Daily Waste Analysis & Instructions")
    
    df = load_data()
    
    # --- Dynamic Analysis Section ---
    if not df.empty:
        # Convert date
        df['Date'] = pd.to_datetime(df['Date'])
        latest_date = df['Date'].max()
        latest_data = df[df['Date'] == latest_date]
        
        st.subheader(f"📅 Analysis for {latest_date.strftime('%d %B %Y')}")
        
        # 1. Yesterday's Status
        high_waste_items = latest_data[latest_data['Waste_Level'].isin(['High', 'Medium'])]
        
        if not high_waste_items.empty:
            st.error(f"⚠️ **High Waste Detected on {latest_date.strftime('%A')}!**")
            st.write("The following items saw significant wastage:")
            for idx, row in high_waste_items.iterrows():
                st.write(f"- **{row['Food_Item']}** ({row['Meal_Type']}): {row['Waste_Level']} Waste. _Reason: {row['Notes'] if row['Notes'] else 'Not specified'}_")
            
            st.info("💡 **Recommendation:** Review the preparation quantity and taste for these specific items immediately. Consider reducing the portion size by 10-15% for the next serving.")
        else:
            st.success(f"✅ **Great Job!** Minimal waste recorded on {latest_date.strftime('%A')}. Keep up the good work!")

        st.markdown("---")

        # 2. Pattern Recognition
        st.subheader("📊 Strategic Menu Recommendations")
        col1, col2 = st.columns(2)
        
        with col1:
            # Good Foods (High Consumption + Low Waste)
            good_foods = df[(df['Consumption'] == 'High') & (df['Waste_Level'] == 'None')]['Food_Item'].value_counts().head(3)
            st.success("**🏆 Best Performing Foods (Cook These More)**")
            if not good_foods.empty:
                for food, count in good_foods.items():
                    st.write(f"✅ **{food}** (Consistent favorite)")
            else:
                st.write("No consistent favorites identified yet.")
                
        with col2:
            # Bad Foods (High Waste)
            bad_foods = df[df['Waste_Level'] == 'High']['Food_Item'].value_counts().head(3)
            st.error("**🛑 High Risk Foods (Review Recipe/Quantity)**")
            if not bad_foods.empty:
                for food, count in bad_foods.items():
                    st.write(f"⚠️ **{food}** (Often wasted)")
            else:
                st.write("No consistently high-waste items found.")
                
        st.markdown("---")

    else:
        st.info("👋 Welcome! Start logging data in the 'Daily Update' tab to see personalized daily analysis here.")

    # --- Standard Best Practices Section (Collapsible) ---
    with st.expander("📚 Standard Standard Operating Procedures (SOPs) for Waste Reduction", expanded=False):
        # 1. Immediate Actions
        st.markdown("#### 🚀 Immediate Actions (When Waste is High)")
        col1, col2 = st.columns(2)
        with col1:
            st.info("**1. Donate Surplus Food**\n\nIf food is untouched and safe, partner with local shelters or NGOs (e.g., Robin Hood Army) to distribute it immediately.")
        with col2:
            st.success("**2. Repurpose Leftovers**\n\nTransform excess rice into fried rice, or boiled vegetables into cutlets for the next meal's snacks.")

        # 2. Kitchen Strategies
        st.markdown("#### 👨‍🍳 Kitchen & Menu Strategies")
        st.write("""
        - **Track Attendance:** Use the *Student Log* to know exactly how many students are eating.
        - **Batch Cooking:** Cook 80% of the food first, then cook the remaining 20% only if needed.
        - **Standardized Serving:** Use standard ladles to ensure consistent portion sizes.
        - **Identify 'Hated' Items:** Remove or improve items that appear in the "High Risk Foods" list above.
        """)

        # 3. Student Engagement
        st.markdown("#### 🎓 Student Engagement")
        st.write("""
        - **Awareness Campaigns:** Display the "Meals Wasted" metric from the Dashboard on the mess notice board.
        - **Feedback System:** Ask students *why* they wasted food (too spicy, undercooked, etc.) using the 'Notes' section.
        """)
