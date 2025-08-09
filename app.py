import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime
import io
import base64

# Set page config
st.set_page_config(
    page_title="FitFusion",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/your-repo/fitfusion',
        'Report a bug': 'https://github.com/your-repo/fitfusion/issues',
        'About': '# FitFusion\nA comprehensive gym member health analytics dashboard.'
    }
)

# Custom CSS
st.markdown("""
<style>
    /* Global dark theme */
    .stApp {
        background-color: #0a0e1a;
        background-image: 
            radial-gradient(circle at 20% 20%, rgba(30, 64, 175, 0.2) 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(59, 130, 246, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 40% 40%, rgba(37, 99, 235, 0.15) 0%, transparent 50%);
        background-attachment: fixed;
    }
    
    /* Dumbbell pattern overlay */
    .stApp::before {
        content: '🏋️ 💪 🏋️ 💪 🏋️ 💪 🏋️ 💪 🏋️ 💪 🏋️ 💪 🏋️ 💪 🏋️ 💪 🏋️ 💪 🏋️ 💪';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        opacity: 0.03;
        z-index: -1;
        font-size: 3rem;
        line-height: 5rem;
        word-wrap: break-word;
        pointer-events: none;
    }
    
    /* Main content styling */
    .main .block-container {
        background-color: rgba(15, 23, 42, 0.9);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 2rem;
        border: 1px solid rgba(59, 130, 246, 0.2);
    }
    
    /* Headers and text */
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
        font-family: 'Arial Black', 'Helvetica Neue', Arial, sans-serif !important;
        font-weight: 900 !important;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8);
        letter-spacing: 1px;
    }
    
    h1 { font-size: 3rem !important; }
    h2 { font-size: 2.5rem !important; }
    h3 { font-size: 2rem !important; }
    h4 { font-size: 1.5rem !important; }
    
    p, div, span, label {
        color: #e0e0e0 !important;
        font-family: 'Arial', 'Helvetica Neue', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: #ffffff;
        margin: 0.5rem 0;
        border: 2px solid #3b82f6;
        box-shadow: 0 8px 16px rgba(59, 130, 246, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '🏋️';
        position: absolute;
        top: -10px;
        right: -10px;
        font-size: 4rem;
        opacity: 0.1;
    }
    
    .metric-card h3 {
        color: #ffffff !important;
        font-size: 1.2rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    .metric-card h1 {
        color: #60a5fa !important;
        font-size: 2.5rem !important;
        font-weight: 900 !important;
        text-shadow: 0 0 10px rgba(96, 165, 250, 0.6);
    }
    
    /* AI Report styling */
    .ai-report {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        padding: 2rem;
        border-radius: 20px;
        color: #ffffff;
        margin: 1rem 0;
        border: 2px solid #3b82f6;
        box-shadow: 0 0 20px rgba(59, 130, 246, 0.4);
        position: relative;
    }
    
    .ai-report::before {
        content: '🤖 💪 🏋️';
        position: absolute;
        top: 10px;
        right: 15px;
        font-size: 2rem;
        opacity: 0.3;
    }
    
    /* BMI Calculator styling */
    .bmi-calculator {
        background: linear-gradient(135deg, #0c1633 0%, #1e3a8a 100%);
        padding: 2rem;
        border-radius: 20px;
        color: #ffffff;
        margin: 1rem 0;
        border: 2px solid #2563eb;
        box-shadow: 0 0 20px rgba(37, 99, 235, 0.4);
        position: relative;
    }
    
    .bmi-calculator::before {
        content: '⚖️ 💪';
        position: absolute;
        top: 10px;
        right: 15px;
        font-size: 2rem;
        opacity: 0.3;
    }
    
    /* Buttons */
    .stButton > button {
        border-radius: 15px;
        border: 2px solid #3b82f6;
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #60a5fa;
        font-weight: 900 !important;
        font-size: 1.2rem !important;
        font-family: 'Arial Black', sans-serif !important;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
        padding: 0.7rem 1.5rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 20px rgba(59, 130, 246, 0.5);
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: #ffffff;
    }
    
    /* Sidebar */
    .css-1d391kg, .css-1oe5cao {
        background-color: #0f172a !important;
        border-right: 2px solid #334155;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        border-radius: 10px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #0f172a;
        border-radius: 10px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #1e293b;
        color: #ffffff;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        border-radius: 8px;
        margin: 0 0.2rem;
        border: 1px solid #334155;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #3b82f6 !important;
        color: #ffffff !important;
        box-shadow: 0 0 15px rgba(59, 130, 246, 0.6);
    }
    
    /* Input fields */
    .stSelectbox > div > div, .stNumberInput > div > div {
        background-color: #1e293b !important;
        color: #ffffff !important;
        border: 2px solid #475569 !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }
    
    /* Slider */
    .stSlider > div > div > div > div {
        background-color: #3b82f6 !important;
    }
    
    /* Dataframe */
    .dataframe {
        background-color: #0f172a !important;
        color: #ffffff !important;
        border: 1px solid #334155 !important;
    }
    
    /* Plotly charts */
    .js-plotly-plot {
        background-color: #0f172a !important;
        border-radius: 15px !important;
        border: 1px solid #334155 !important;
    }
    
    /* Success/Warning messages */
    .stSuccess {
        background-color: rgba(59, 130, 246, 0.1) !important;
        color: #60a5fa !important;
        border: 1px solid #3b82f6 !important;
    }
    
    .stWarning {
        background-color: rgba(251, 191, 36, 0.1) !important;
        color: #fbbf24 !important;
        border: 1px solid #f59e0b !important;
    }
    
    .stError {
        background-color: rgba(239, 68, 68, 0.2) !important;
        color: #f87171 !important;
        border: 1px solid #ef4444 !important;
    }
</style>
""",
            unsafe_allow_html=True)


# Load data
@st.cache_data
def load_data():
    """Load gym member data"""
    # Try multiple possible file paths for deployment
    possible_paths = [
        "data/gym_members_exercise_tracking.csv",
        "gym_members_exercise_tracking.csv",
        "./data/gym_members_exercise_tracking.csv",
        "./gym_members_exercise_tracking.csv"
    ]
    
    for file_path in possible_paths:
        try:
            df = pd.read_csv(file_path, encoding='utf-8')
            st.success(f"Data loaded successfully from {file_path}")
            return df
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(file_path, encoding='latin1')
                st.success(f"Data loaded successfully from {file_path} (latin1 encoding)")
                return df
            except:
                continue
        except FileNotFoundError:
            continue
        except Exception as e:
            st.warning(f"Error reading {file_path}: {str(e)}")
            continue
    
    st.error(
        "Data file not found. Please ensure gym_members_exercise_tracking.csv is in the data folder."
    )
    return pd.DataFrame()


# BMI Calculator Functions
def calculate_bmi(height_cm, weight_kg):
    """Calculate BMI and categorize"""
    height_m = height_cm / 100
    bmi = weight_kg / (height_m**2)

    if bmi < 18.5:
        category = "Underweight"
        color = "#74a9cf"
    elif 18.5 <= bmi < 25:
        category = "Normal"
        color = "#2b8cbe"
    elif 25 <= bmi < 30:
        category = "Overweight"
        color = "#fdae6b"
    else:
        category = "Obese"
        color = "#fd8d3c"

    return bmi, category, color


def get_exercise_recommendation(bmi):
    """Get exercise recommendation based on BMI"""
    if bmi < 18.5:
        return "🏋️ **Strength Training Focus:** Build muscle mass with resistance exercises, weight training, and protein-rich nutrition. Avoid excessive cardio that might lead to further weight loss."
    elif 18.5 <= bmi < 25:
        return "🌟 **Maintain Balance:** Your BMI is in the healthy range! Continue with a mix of cardio (2-3x/week), strength training (2-3x/week), and flexibility exercises like yoga."
    elif 25 <= bmi < 30:
        return "🔥 **Fat-Burning Priority:** Focus on HIIT (High-Intensity Interval Training) and cardio exercises to reduce body fat. Include strength training 2x/week to preserve muscle mass."
    else:
        return "💪 **Low-Impact Start:** Begin with low-impact exercises like walking, swimming, or stationary cycling. Gradually progress to strength training and moderate cardio. Consult a healthcare professional."


# AI Analysis Functions
def analyze_calorie_burn(avg_calories, avg_duration):
    """Analyze calorie burn efficiency"""
    expected_calories = avg_duration * 8  # 8 cal/min baseline

    if avg_calories > expected_calories * 1.2:
        return "✅ **Excellent calorie burn!** Members are achieving high-intensity workouts with optimal calorie expenditure."
    elif avg_calories < expected_calories * 0.8:
        return "⚠️ **Low calorie burn detected.** Consider increasing workout intensity or duration to optimize fat burning and cardiovascular benefits."
    else:
        return "✅ **Moderate calorie burn.** Members are maintaining a steady, sustainable workout intensity."


def analyze_hydration(avg_water):
    """Analyze hydration levels"""
    recommended_water = 2.5

    if avg_water >= recommended_water:
        return "💧 **Excellent hydration!** Members are meeting or exceeding daily water intake recommendations."
    elif avg_water < recommended_water * 0.7:
        return "🚨 **Dehydration risk!** Water intake is significantly below recommended levels. Increase daily water consumption to improve performance and recovery."
    else:
        return "⚠️ **Moderate hydration.** Consider increasing water intake to reach the recommended 2.5 liters per day for optimal performance."


def generate_ai_health_report(data):
    """Generate comprehensive AI health analysis report"""
    if len(data) == 0:
        return "No data available for analysis."

    # Calculate key metrics
    avg_calories = data['Calories_Burned'].mean()
    avg_duration = data['Session_Duration'].mean()
    avg_bmi = data['BMI'].mean()
    avg_water = data['Water_Intake'].mean()
    avg_age = data['Age'].mean()

    # BMI distribution
    bmi_categories = pd.cut(
        data['BMI'],
        bins=[0, 18.5, 24.9, 29.9, float('inf')],
        labels=['Underweight', 'Normal', 'Overweight', 'Obese'])
    bmi_dist = pd.Series(bmi_categories).value_counts()

    # Popular workout
    popular_workout = data['Workout_Type'].mode()[0] if len(
        data) > 0 else "Unknown"

    # Generate insights
    calorie_insight = analyze_calorie_burn(avg_calories, avg_duration)
    hydration_insight = analyze_hydration(avg_water)

    report = f"""
## 🤖 AI Health Analysis Report
*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

### 📊 Dataset Overview
- **Total Members Analyzed:** {len(data)}
- **Average Age:** {avg_age:.1f} years
- **Gender Distribution:** {dict(data['Gender'].value_counts())}
- **Most Popular Workout:** {popular_workout}

### 🔥 Calorie Burn Analysis
**Average Calories Burned:** {avg_calories:.1f} calories per session

{calorie_insight}

### ⏱️ Training Assessment
**Average Session Duration:** {avg_duration:.1f} minutes

### ⚖️ BMI Distribution Analysis
**Average BMI:** {avg_bmi:.1f}

{dict(bmi_dist)}

### 💧 Hydration Analysis
**Average Water Intake:** {avg_water:.1f} liters per day

{hydration_insight}

### 🎯 Key Recommendations
"""

    # Add recommendations based on data
    overweight_pct = (data['BMI'] > 25).sum() / len(data) * 100
    if overweight_pct > 50:
        report += "🔥 **Priority Focus:** Over 50% of members have BMI > 25. Implement intensive cardio and HIIT programs.\n\n"

    underweight_pct = (data['BMI'] < 18.5).sum() / len(data) * 100
    if underweight_pct > 20:
        report += "💪 **Muscle Building:** Significant portion of members need strength training and nutritional support.\n\n"

    low_hydration_pct = (data['Water_Intake'] < 2.0).sum() / len(data) * 100
    if low_hydration_pct > 30:
        report += "💧 **Hydration Campaign:** Launch awareness program for proper water intake.\n\n"

    if avg_duration < 45:
        report += "⏱️ **Session Duration:** Consider encouraging longer workout sessions for better results.\n\n"

    report += """
### 🏆 Success Metrics
- **Optimal BMI Range (18.5-24.9):** """ + f"{((data['BMI'] >= 18.5) & (data['BMI'] < 25)).sum() / len(data) * 100:.1f}% of members" + """
- **High Calorie Burners (>400 cal/session):** """ + f"{(data['Calories_Burned'] > 400).sum() / len(data) * 100:.1f}% of members" + """
- **Well-Hydrated Members (>2.5L/day):** """ + f"{(data['Water_Intake'] > 2.5).sum() / len(data) * 100:.1f}% of members"

    return report


def generate_individual_report(member_data):
    """Generate personalized report for individual member"""

    # Calculate BMI category
    bmi, bmi_category, bmi_color = calculate_bmi(member_data['Height'],
                                                 member_data['Weight'])

    # Get exercise recommendation
    exercise_rec = get_exercise_recommendation(bmi)

    # Analyze hydration
    hydration_status = "Excellent" if member_data[
        'Water_Intake'] >= 2.5 else "Needs Improvement" if member_data[
            'Water_Intake'] < 2.0 else "Good"

    # Analyze workout intensity
    calories_per_min = member_data['Calories_Burned'] / member_data[
        'Session_Duration']
    intensity = "High" if calories_per_min > 6 else "Moderate" if calories_per_min > 4 else "Low"

    report = f"""
## 👤 Individual Health Report
*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

### 📋 Member Profile
- **Age:** {int(member_data['Age'])} years
- **Gender:** {member_data['Gender']}
- **Height:** {int(member_data['Height'])} cm
- **Weight:** {int(member_data['Weight'])} kg
- **Preferred Workout:** {member_data['Workout_Type']}

### ⚖️ Body Composition Analysis
- **BMI:** {bmi:.1f} ({bmi_category})
- **Fat Percentage:** {member_data['Fat_Percentage']:.1f}%
- **BMI Status:** {"✅ Healthy" if 18.5 <= bmi < 25 else "⚠️ Attention Needed"}

### 🔥 Workout Performance
- **Session Duration:** {int(member_data['Session_Duration'])} minutes
- **Calories Burned:** {int(member_data['Calories_Burned'])} calories
- **Workout Intensity:** {intensity} ({calories_per_min:.1f} cal/min)
- **Workout Frequency:** {int(member_data['Workout_Frequency'])} times per week

### ❤️ Cardiovascular Health
- **Resting Heart Rate:** {int(member_data['Resting_BPM'])} bpm
- **Average Workout Heart Rate:** {int(member_data['Avg_BPM'])} bpm
- **Maximum Heart Rate:** {int(member_data['Max_BPM'])} bpm
- **Heart Rate Reserve:** {int(member_data['Max_BPM'] - member_data['Resting_BPM'])} bpm

### 💧 Hydration Analysis
- **Daily Water Intake:** {member_data['Water_Intake']:.1f} liters
- **Hydration Status:** {hydration_status}
- **Recommendation:** {"Great job! Keep it up." if hydration_status == "Excellent" else "Try to increase water intake to at least 2.5L daily."}

### 🎯 Personalized Recommendations

{exercise_rec}

### 📈 Performance Insights
"""

    # Add specific insights based on member's data
    if member_data['Calories_Burned'] > 500:
        report += "🔥 **Excellent Calorie Burn:** You're achieving high-intensity workouts with optimal energy expenditure.\n\n"
    elif member_data['Calories_Burned'] < 300:
        report += "💡 **Calorie Burn Opportunity:** Consider increasing workout intensity or duration for better results.\n\n"

    if member_data['Session_Duration'] > 90:
        report += "⏱️ **Long Session Warrior:** Great endurance! Make sure to stay hydrated and listen to your body.\n\n"
    elif member_data['Session_Duration'] < 45:
        report += "⏱️ **Quick & Efficient:** Short workouts can be effective! Consider adding 15-30 more minutes when possible.\n\n"

    if member_data['Workout_Frequency'] >= 5:
        report += "🏆 **Consistency Champion:** Excellent workout frequency! Remember to include rest days for recovery.\n\n"
    elif member_data['Workout_Frequency'] <= 2:
        report += "📅 **Frequency Focus:** Try to increase workout frequency to 3-4 times per week for better results.\n\n"

    report += """
### 🎯 Next Steps
1. Continue with your current workout routine and make adjustments based on the recommendations above
2. Monitor your progress weekly and adjust intensity as needed
3. Stay consistent with hydration and nutrition
4. Consider consulting with a fitness professional for personalized training plans
"""

    return report


# Main Application
def main():
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0;">
    <h1>🏥 GYM FITNESS TRACKING</h1>
        <p style="font-size: 1.5rem; color: #60a5fa;">Transform Your Health Journey with Data-Driven Insights</p>
    </div>
    """,
                unsafe_allow_html=True)

    # Load data
    data = load_data()

    # Sidebar
    with st.sidebar:
        st.markdown("### 🏋️ Navigation")
        page = st.selectbox("Choose Analysis Type", [
            "📊 Dashboard Overview", "⚖️ BMI Calculator", "🤖 AI Health Report",
            "📈 Data Visualizations", "👤 Individual Report"
        ])

        # Filters section
        if len(data) > 0:
            st.markdown("### 🔍 Filters")

            # Exercise type filter
            exercise_types = ['All'] + list(data['Workout_Type'].unique())
            selected_exercise = st.selectbox("Exercise Type",
                                             exercise_types,
                                             key="exercise_filter")

            # Gender filter
            genders = ['All'] + list(data['Gender'].unique())
            selected_gender = st.selectbox("Gender",
                                           genders,
                                           key="gender_filter")

            # Age filter
            min_age = int(data['Age'].min())
            max_age = int(data['Age'].max())
            age_range = st.slider("Age Range",
                                  min_value=min_age,
                                  max_value=max_age,
                                  value=(min_age, max_age),
                                  key="age_filter")

            # Apply filters to data
            filtered_data = data.copy()

            if selected_exercise != 'All':
                filtered_data = filtered_data[filtered_data['Workout_Type'] ==
                                              selected_exercise]

            if selected_gender != 'All':
                filtered_data = filtered_data[filtered_data['Gender'] ==
                                              selected_gender]

            # Apply age filter
            filtered_data = filtered_data[
                (filtered_data['Age'] >= age_range[0])
                & (filtered_data['Age'] <= age_range[1])]

            # Show filtered data info
            if len(filtered_data) != len(data):
                st.markdown(
                    f"**Showing {len(filtered_data)} of {len(data)} members**")
        else:
            filtered_data = data

    if page == "📊 Dashboard Overview":
        if len(filtered_data) > 0:
            # Key Metrics
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.markdown("""
                <div class="metric-card">
                    <h3>Total Members</h3>
                    <h1>{}</h1>
                </div>
                """.format(len(filtered_data)),
                            unsafe_allow_html=True)

            with col2:
                avg_bmi = filtered_data['BMI'].mean()
                st.markdown("""
                <div class="metric-card">
                    <h3>Average BMI</h3>
                    <h1>{:.1f}</h1>
                </div>
                """.format(avg_bmi),
                            unsafe_allow_html=True)

            with col3:
                avg_calories = filtered_data['Calories_Burned'].mean()
                st.markdown("""
                <div class="metric-card">
                    <h3>Avg Calories Burned</h3>
                    <h1>{:.0f}</h1>
                </div>
                """.format(avg_calories),
                            unsafe_allow_html=True)

            with col4:
                avg_duration = filtered_data['Session_Duration'].mean()
                st.markdown("""
                <div class="metric-card">
                    <h3>Avg Session (min)</h3>
                    <h1>{:.0f}</h1>
                </div>
                """.format(avg_duration),
                            unsafe_allow_html=True)

            # Quick visualizations
            st.markdown("## 📈 Quick Insights")

            col1, col2 = st.columns(2)

            with col1:
                # BMI Distribution
                bmi_categories = pd.cut(
                    filtered_data['BMI'],
                    bins=[0, 18.5, 24.9, 29.9,
                          float('inf')],
                    labels=['Underweight', 'Normal', 'Overweight', 'Obese'])
                bmi_dist = pd.Series(bmi_categories).value_counts()

                fig = px.pie(values=bmi_dist.values,
                             names=bmi_dist.index,
                             title="BMI Distribution",
                             color_discrete_sequence=[
                                 '#74a9cf', '#2b8cbe', '#fdae6b', '#fd8d3c'
                             ])
                fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                  paper_bgcolor='rgba(0,0,0,0)',
                                  font_color='white')
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                # Workout Type Distribution
                workout_dist = filtered_data['Workout_Type'].value_counts()
                fig = px.bar(x=workout_dist.index,
                             y=workout_dist.values,
                             title="Popular Workout Types",
                             color_discrete_sequence=['#3b82f6'])
                fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                  paper_bgcolor='rgba(0,0,0,0)',
                                  font_color='white',
                                  xaxis_title="Workout Type",
                                  yaxis_title="Number of Members")
                st.plotly_chart(fig, use_container_width=True)

            # Data Table Section
            st.markdown("## 📋 Filtered Data Table")

            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(
                    f"**Showing {len(filtered_data)} members based on current filters**"
                )

            with col2:
                # Download button
                if st.button("📥 Download Filtered Data", type="primary"):
                    csv_data = filtered_data.to_csv(index=False)
                    b64 = base64.b64encode(csv_data.encode()).decode()
                    href = f'<a href="data:file/csv;base64,{b64}" download="filtered_gym_data_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv">Download CSV File</a>'
                    st.markdown(href, unsafe_allow_html=True)
                    st.success("CSV file ready for download!")

            # Display the data table
            st.dataframe(filtered_data, use_container_width=True, height=400)
        else:
            st.error("No data available. Please check the data file.")

    elif page == "⚖️ BMI Calculator":
        st.markdown("""
        <div class="bmi-calculator">
            <h2>⚖️ Personal BMI Calculator</h2>
            <p>Calculate your Body Mass Index and get personalized exercise recommendations</p>
        </div>
        """,
                    unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            height = st.number_input("Height (cm)",
                                     min_value=100,
                                     max_value=250,
                                     value=170)
            weight = st.number_input("Weight (kg)",
                                     min_value=30,
                                     max_value=200,
                                     value=70)

            if st.button("Calculate BMI", type="primary"):
                bmi, category, color = calculate_bmi(height, weight)
                recommendation = get_exercise_recommendation(bmi)

                st.markdown(f"""
                <div style="background: linear-gradient(135deg, {color}20 0%, {color}40 100%); 
                           padding: 2rem; border-radius: 15px; border: 2px solid {color}; margin: 1rem 0;">
                    <h3>Your BMI Results</h3>
                    <h1 style="color: {color}; font-size: 3rem;">{bmi:.1f}</h1>
                    <h2>Category: {category}</h2>
                </div>
                """,
                            unsafe_allow_html=True)

                st.markdown("### 🏋️ Personalized Exercise Recommendation")
                st.markdown(recommendation)

        with col2:
            # BMI Chart
            bmi_ranges = ['Underweight', 'Normal', 'Overweight', 'Obese']
            bmi_values = [17, 21.75, 27.5, 32.5]
            colors = ['#74a9cf', '#2b8cbe', '#fdae6b', '#fd8d3c']

            fig = go.Figure(
                data=[go.Bar(x=bmi_ranges, y=bmi_values, marker_color=colors)])
            fig.update_layout(title="BMI Categories Reference",
                              plot_bgcolor='rgba(0,0,0,0)',
                              paper_bgcolor='rgba(0,0,0,0)',
                              font_color='white',
                              yaxis_title="BMI Value")
            st.plotly_chart(fig, use_container_width=True)

    elif page == "🤖 AI Health Report":
        if len(filtered_data) > 0:
            st.markdown("""
            <div class="ai-report">
                <h2>🤖 AI-Powered Health Analysis</h2>
                <p>Comprehensive analysis of gym member health data with actionable insights</p>
            </div>
            """,
                        unsafe_allow_html=True)

            # Generate and display AI report
            report = generate_ai_health_report(filtered_data)
            st.markdown(report)

            # Download report option
            if st.button("📥 Download Report", type="primary"):
                report_data = report.encode('utf-8')
                b64 = base64.b64encode(report_data).decode()
                href = f'<a href="data:text/plain;base64,{b64}" download="health_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt">Download Report</a>'
                st.markdown(href, unsafe_allow_html=True)
                st.success("Report ready for download!")
        else:
            st.error("No data available for analysis.")

    elif page == "📈 Data Visualizations":
        if len(filtered_data) > 0:
            st.markdown("## 📈 Advanced Data Visualizations")

            # Tabs for different visualizations
            tab1, tab2, tab3, tab4 = st.tabs([
                "🔥 Calories Analysis", "💧 Hydration Tracking",
                "⏱️ Session Duration", "👥 Demographics"
            ])

            with tab1:
                col1, col2 = st.columns(2)

                with col1:
                    # Calories by Workout Type
                    fig = px.box(filtered_data,
                                 x='Workout_Type',
                                 y='Calories_Burned',
                                 title="Calories Burned by Workout Type",
                                 color='Workout_Type')
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)

                with col2:
                    # Calories vs Session Duration
                    fig = px.scatter(filtered_data,
                                     x='Session_Duration',
                                     y='Calories_Burned',
                                     color='Workout_Type',
                                     size='BMI',
                                     title="Calories vs Session Duration")
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)

            with tab2:
                col1, col2 = st.columns(2)

                with col1:
                    # Water Intake Distribution
                    fig = px.histogram(filtered_data,
                                       x='Water_Intake',
                                       nbins=20,
                                       title="Water Intake Distribution",
                                       color_discrete_sequence=['#3b82f6'])
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)

                with col2:
                    # Water Intake by Gender
                    fig = px.box(filtered_data,
                                 x='Gender',
                                 y='Water_Intake',
                                 title="Water Intake by Gender",
                                 color='Gender')
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)

            with tab3:
                col1, col2 = st.columns(2)

                with col1:
                    # Session Duration by Age Group
                    data['Age_Group'] = pd.cut(
                        data['Age'],
                        bins=[0, 25, 35, 45, 100],
                        labels=['18-25', '26-35', '36-45', '46+'])
                    fig = px.bar(data.groupby('Age_Group')
                                 ['Session_Duration'].mean().reset_index(),
                                 x='Age_Group',
                                 y='Session_Duration',
                                 title="Average Session Duration by Age Group",
                                 color_discrete_sequence=['#3b82f6'])
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)

                with col2:
                    # Session Duration vs BMI
                    fig = px.scatter(filtered_data,
                                     x='BMI',
                                     y='Session_Duration',
                                     color='Gender',
                                     title="Session Duration vs BMI")
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)

            with tab4:
                col1, col2 = st.columns(2)

                with col1:
                    # Age Distribution
                    fig = px.histogram(filtered_data,
                                       x='Age',
                                       nbins=15,
                                       title="Age Distribution",
                                       color_discrete_sequence=['#3b82f6'])
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)

                with col2:
                    # Gender vs BMI
                    fig = px.box(filtered_data,
                                 x='Gender',
                                 y='BMI',
                                 title="BMI Distribution by Gender",
                                 color='Gender')
                    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                                      paper_bgcolor='rgba(0,0,0,0)',
                                      font_color='white')
                    st.plotly_chart(fig, use_container_width=True)
        else:
            st.error("No data available for visualizations.")

    elif page == "👤 Individual Report":
        if len(filtered_data) > 0:
            st.markdown("""
            <div class="ai-report">
                <h2>👤 Individual Member Report</h2>
                <p>Generate personalized health analysis for individual gym members</p>
            </div>
            """,
                        unsafe_allow_html=True)

            # Member selection
            st.markdown("### Select Member")

            # Create member identifier (combining name-like info since we don't have names)
            filtered_data_indexed = filtered_data.reset_index(drop=True)
            member_options = []
            for idx, row in filtered_data_indexed.iterrows():
                member_id = f"Member #{idx+1} - {row['Gender']}, {int(row['Age'])}yrs, {row['Workout_Type']}"
                member_options.append(member_id)

            if len(member_options) > 0:
                selected_member_idx = st.selectbox(
                    "Choose a member for detailed analysis:",
                    range(len(member_options)),
                    format_func=lambda x: member_options[x])

                if st.button("Generate Individual Report", type="primary"):
                    member_data = filtered_data_indexed.iloc[
                        selected_member_idx]
                    individual_report = generate_individual_report(member_data)
                    st.markdown(individual_report)

                    # Show individual metrics in cards
                    col1, col2, col3, col4 = st.columns(4)

                    with col1:
                        st.markdown(f"""
                        <div class="metric-card">
                            <h3>BMI</h3>
                            <h1>{member_data['BMI']:.1f}</h1>
                        </div>
                        """,
                                    unsafe_allow_html=True)

                    with col2:
                        st.markdown(f"""
                        <div class="metric-card">
                            <h3>Calories Burned</h3>
                            <h1>{int(member_data['Calories_Burned'])}</h1>
                        </div>
                        """,
                                    unsafe_allow_html=True)

                    with col3:
                        st.markdown(f"""
                        <div class="metric-card">
                            <h3>Session Duration</h3>
                            <h1>{int(member_data['Session_Duration'])} min</h1>
                        </div>
                        """,
                                    unsafe_allow_html=True)

                    with col4:
                        st.markdown(f"""
                        <div class="metric-card">
                            <h3>Water Intake</h3>
                            <h1>{member_data['Water_Intake']:.1f}L</h1>
                        </div>
                        """,
                                    unsafe_allow_html=True)

                    # Individual charts
                    st.markdown("### 📊 Individual Performance Analysis")

                    col1, col2 = st.columns(2)

                    with col1:
                        # BMI comparison with average
                        avg_bmi = filtered_data['BMI'].mean()
                        fig = go.Figure(data=[
                            go.Bar(name='This Member',
                                   x=['BMI'],
                                   y=[member_data['BMI']]),
                            go.Bar(
                                name='Group Average', x=['BMI'], y=[avg_bmi])
                        ])
                        fig.update_layout(title=f"BMI Comparison",
                                          plot_bgcolor='rgba(0,0,0,0)',
                                          paper_bgcolor='rgba(0,0,0,0)',
                                          font_color='white')
                        st.plotly_chart(fig, use_container_width=True)

                    with col2:
                        # Calories comparison with average
                        avg_calories = filtered_data['Calories_Burned'].mean()
                        fig = go.Figure(data=[
                            go.Bar(name='This Member',
                                   x=['Calories'],
                                   y=[member_data['Calories_Burned']]),
                            go.Bar(name='Group Average',
                                   x=['Calories'],
                                   y=[avg_calories])
                        ])
                        fig.update_layout(title=f"Calorie Burn Comparison",
                                          plot_bgcolor='rgba(0,0,0,0)',
                                          paper_bgcolor='rgba(0,0,0,0)',
                                          font_color='white')
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("No members match the current filter criteria.")
        else:
            st.error("No data available for individual reports.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.info("Please check the console for more details.")
        import traceback
        st.code(traceback.format_exc())
