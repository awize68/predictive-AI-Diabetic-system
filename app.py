import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="POC - AI Diabetes Management System KSA",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional design
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid;
    }
    .critical-card { border-left-color: #ef4444; }
    .warning-card { border-left-color: #f59e0b; }
    .attention-card { border-left-color: #eab308; }
    .stable-card { border-left-color: #10b981; }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
    }
    .dataframe {
        width: 100%;
    }
    .dataframe th {
        background-color: #f1f5f9;
        font-weight: bold;
    }
    .patient-row:hover {
        background-color: #f8fafc;
    }
    .alert-badge {
        padding: 0.25rem 0.5rem;
        border-radius: 0.25rem;
        font-weight: bold;
        color: white;
        font-size: 0.75rem;
        display: inline-block;
    }
    .critical { background-color: #ef4444; }
    .warning { background-color: #f59e0b; }
    .attention { background-color: #eab308; }
    .stable { background-color: #10b981; }
</style>
""", unsafe_allow_html=True)

# Generate patient data
@st.cache_data
def generate_patient_data():
    patients = [
        {
            'id': 'P001', 'name': 'Ahmed Al-Saud', 'age': 52, 'gender': 'M',
            'diabetesType': 'Type 2', 'diagnosisDate': '2020-03-15',
            'phone': '+966 50 123 4567', 'lastSync': datetime.now() - timedelta(hours=2),
            'hasApp': True, 'hba1c': 8.2, 'glucose': 185, 'weight': 92,
            'bmi': 31.2, 'bloodPressure': '145/92', 'riskScore': 78,
            'alertLevel': 'critical', 'adherence': 65, 'missedMeasurements': 3,
            'complications': {'retinopathy': 45, 'nephropathy': 38, 'neuropathy': 52, 'cardiovascular': 65}
        },
        {
            'id': 'P002', 'name': 'Fatima Al-Rashid', 'age': 45, 'gender': 'F',
            'diabetesType': 'Type 2', 'diagnosisDate': '2021-07-20',
            'phone': '+966 55 234 5678', 'lastSync': datetime.now() - timedelta(hours=12),
            'hasApp': True, 'hba1c': 7.1, 'glucose': 142, 'weight': 78,
            'bmi': 28.5, 'bloodPressure': '135/85', 'riskScore': 58,
            'alertLevel': 'warning', 'adherence': 78, 'missedMeasurements': 5,
            'complications': {'retinopathy': 22, 'nephropathy': 18, 'neuropathy': 28, 'cardiovascular': 42}
        },
        {
            'id': 'P003', 'name': 'Mohammed Al-Ghamdi', 'age': 38, 'gender': 'M',
            'diabetesType': 'Type 1', 'diagnosisDate': '2015-01-10',
            'phone': '+966 54 345 6789', 'lastSync': datetime.now() - timedelta(hours=4),
            'hasApp': True, 'hba1c': 6.8, 'glucose': 128, 'weight': 75,
            'bmi': 24.3, 'bloodPressure': '125/78', 'riskScore': 35,
            'alertLevel': 'stable', 'adherence': 92, 'missedMeasurements': 1,
            'complications': {'retinopathy': 15, 'nephropathy': 12, 'neuropathy': 18, 'cardiovascular': 25}
        },
        {
            'id': 'P004', 'name': 'Noura Al-Mutairi', 'age': 60, 'gender': 'F',
            'diabetesType': 'Type 2', 'diagnosisDate': '2018-11-05',
            'phone': '+966 56 456 7890', 'lastSync': datetime.now() - timedelta(hours=36),
            'hasApp': False, 'hba1c': 9.5, 'glucose': 245, 'weight': 88,
            'bmi': 33.8, 'bloodPressure': '158/98', 'riskScore': 92,
            'alertLevel': 'critical', 'adherence': 45, 'missedMeasurements': 12,
            'complications': {'retinopathy': 68, 'nephropathy': 55, 'neuropathy': 72, 'cardiovascular': 85}
        },
        {
            'id': 'P005', 'name': 'Khalid Al-Otaibi', 'age': 48, 'gender': 'M',
            'diabetesType': 'Type 2', 'diagnosisDate': '2022-02-14',
            'phone': '+966 53 567 8901', 'lastSync': datetime.now() - timedelta(hours=8),
            'hasApp': True, 'hba1c': 7.5, 'glucose': 158, 'weight': 85,
            'bmi': 29.7, 'bloodPressure': '138/88', 'riskScore': 62,
            'alertLevel': 'attention', 'adherence': 72, 'missedMeasurements': 4,
            'complications': {'retinopathy': 28, 'nephropathy': 24, 'neuropathy': 32, 'cardiovascular': 48}
        }
    ]
    return patients

def generate_history(base_hba1c, days=30):
    history = []
    for i in range(days, -1, -1):
        date = datetime.now() - timedelta(days=i)
        variation = (random.random() - 0.5) * 0.8
        hba1c = max(5, min(12, base_hba1c + variation))
        glucose = max(80, min(300, hba1c * 25 + random.random() * 20))
        history.append({
            'date': date.strftime('%Y-%m-%d'),
            'hba1c': round(hba1c, 1),
            'glucose': round(glucose, 0)
        })
    return pd.DataFrame(history)

# Main header
st.markdown("""
<div class="main-header">
    <h1>🩺 AI Diabetes Early Detection & Monitoring System</h1>
    <h3>Vision 2030 - Kingdom of Saudi Arabia</h3>
    <p>Predictive Monitoring Platform with Automated Care Pathways</p>
</div>
""", unsafe_allow_html=True)

# Load data
patients = generate_patient_data()

# Sidebar - Navigation
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/0/0d/Flag_of_Saudi_Arabia.svg", width=100)
    st.title("🎯 Navigation")
    
    page = st.radio(
        "Select a view",
        ["📊 Global Dashboard", "👥 Patient List", "📈 Analytics & ROI", "⚙️ Configuration"],
        index=1  # Default to Patient List
    )
    
    st.divider()
    
    st.subheader("Filters")
    diabetes_types = st.multiselect(
        "Diabetes Type",
        ["Type 1", "Type 2"],
        default=["Type 1", "Type 2"]
    )
    
    alert_levels = st.multiselect(
        "Alert Level",
        ["critical", "warning", "attention", "stable"],
        default=["critical", "warning", "attention", "stable"]
    )
    
    st.divider()
    
    st.metric("Total Patients", len(patients))
    st.metric("Active App Users", sum(1 for p in patients if p['hasApp']))

# Filter data
filtered_patients = [
    p for p in patients 
    if p['diabetesType'] in diabetes_types and p['alertLevel'] in alert_levels
]

# PAGE 1: Global Dashboard
if page == "📊 Global Dashboard":
    
    # Main KPIs
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        critical_count = sum(1 for p in filtered_patients if p['alertLevel'] == 'critical')
        st.markdown(f"""
        <div class="metric-card critical-card">
            <h2 style="color: #ef4444; margin: 0;">🚨 {critical_count}</h2>
            <p style="margin: 5px 0 0 0; color: #666;">Critical Alerts</p>
            <small style="color: #999;">Immediate action required</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        warning_count = sum(1 for p in filtered_patients if p['alertLevel'] == 'warning')
        st.markdown(f"""
        <div class="metric-card warning-card">
            <h2 style="color: #f59e0b; margin: 0;">🔶 {warning_count}</h2>
            <p style="margin: 5px 0 0 0; color: #666;">High Risk</p>
            <small style="color: #999;">Close monitoring needed</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        attention_count = sum(1 for p in filtered_patients if p['alertLevel'] == 'attention')
        st.markdown(f"""
        <div class="metric-card attention-card">
            <h2 style="color: #eab308; margin: 0;">⚠️ {attention_count}</h2>
            <p style="margin: 5px 0 0 0; color: #666;">Attention</p>
            <small style="color: #999;">Follow-up recommended</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        missed_sync = sum(1 for p in filtered_patients if (datetime.now() - p['lastSync']).total_seconds() > 24*3600 and p['hasApp'])
        st.markdown(f"""
        <div class="metric-card" style="border-left-color: #3b82f6;">
            <h2 style="color: #3b82f6; margin: 0;">📱 {missed_sync}</h2>
            <p style="margin: 5px 0 0 0; color: #666;">Missed Sync</p>
            <small style="color: #999;">Reminder SMS sent</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # Analytical charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Alert Level Distribution")
        alert_data = pd.DataFrame([
            {'Level': 'Critical', 'Count': critical_count, 'Color': '#ef4444'},
            {'Level': 'Risk', 'Count': warning_count, 'Color': '#f59e0b'},
            {'Level': 'Attention', 'Count': attention_count, 'Color': '#eab308'},
            {'Level': 'Stable', 'Count': sum(1 for p in filtered_patients if p['alertLevel'] == 'stable'), 'Color': '#10b981'}
        ])
        fig = px.pie(alert_data, values='Count', names='Level', 
                     color='Level',
                     color_discrete_map={'Critical': '#ef4444', 'Risk': '#f59e0b', 
                                        'Attention': '#eab308', 'Stable': '#10b981'})
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📈 AI Risk Scores")
        risk_data = pd.DataFrame([
            {'Patient': p['name'], 'Score': p['riskScore'], 'Level': p['alertLevel']}
            for p in filtered_patients
        ])
        fig = px.bar(risk_data, x='Patient', y='Score', color='Level',
                     color_discrete_map={'critical': '#ef4444', 'warning': '#f59e0b', 
                                        'attention': '#eab308', 'stable': '#10b981'})
        fig.update_layout(showlegend=True, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # Average HbA1c
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔬 Average HbA1c by Diabetes Type")
        hba1c_avg = pd.DataFrame([
            {'Type': dt, 'Average HbA1c': np.mean([p['hba1c'] for p in filtered_patients if p['diabetesType'] == dt])}
            for dt in diabetes_types
        ])
        fig = go.Figure(data=[
            go.Bar(x=hba1c_avg['Type'], y=hba1c_avg['Average HbA1c'], 
                   marker_color=['#8b5cf6', '#ec4899'])
        ])
        fig.add_hline(y=7, line_dash="dash", line_color="red", 
                      annotation_text="Target: 7%", annotation_position="right")
        fig.update_layout(yaxis_title="HbA1c (%)", xaxis_title="Diabetes Type")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("💊 Treatment Adherence")
        adherence_data = pd.DataFrame([
            {'Patient': p['name'], 'Adherence': p['adherence']}
            for p in filtered_patients
        ])
        fig = go.Figure(data=[
            go.Bar(x=adherence_data['Patient'], y=adherence_data['Adherence'],
                   marker_color=['#10b981' if v > 80 else '#eab308' if v > 60 else '#ef4444' 
                                 for v in adherence_data['Adherence']])
        ])
        fig.add_hline(y=80, line_dash="dash", line_color="green", 
                      annotation_text="Target: 80%", annotation_position="right")
        fig.update_layout(yaxis_title="Adherence (%)", xaxis_title="Patient")
        st.plotly_chart(fig, use_container_width=True)

# PAGE 2: Patient List (Improved)
elif page == "👥 Patient List":
    st.header("👥 Patient Management")
    
    # Create patient dataframe for the table
    patient_df = pd.DataFrame([
        {
            'ID': p['id'],
            'Name': p['name'],
            'Age': p['age'],
            'Gender': p['gender'],
            'Type': p['diabetesType'],
            'HbA1c (%)': p['hba1c'],
            'Glucose (mg/dL)': p['glucose'],
            'Risk Score': p['riskScore'],
            'Alert Level': p['alertLevel'].title(),
            'App User': '✅' if p['hasApp'] else '❌',
            'Last Sync': f"{int((datetime.now() - p['lastSync']).total_seconds() / 3600)}h ago",
            'Adherence (%)': p['adherence']
        }
        for p in filtered_patients
    ])
    
    # Display the patient table
    st.subheader("Patient Overview")
    
    # Add color coding for alert levels
    def color_alert_level(val):
        color = ''
        if val == 'Critical':
            color = 'background-color: #ef4444; color: white;'
        elif val == 'Warning':
            color = 'background-color: #f59e0b; color: white;'
        elif val == 'Attention':
            color = 'background-color: #eab308; color: white;'
        elif val == 'Stable':
            color = 'background-color: #10b981; color: white;'
        return color
    
    # Format the dataframe for display
    styled_df = patient_df.style.applymap(color_alert_level, subset=['Alert Level'])
    
    # Display the dataframe
    st.dataframe(styled_df, use_container_width=True)
    
    st.divider()
    
    # Patient selection for detailed view
    st.subheader("Patient Details")
    
    # Create two columns for patient selection and details
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.write("Select a patient to view details:")
        patient_names = [p['name'] for p in filtered_patients]
        selected_patient_name = st.selectbox("", patient_names, key="patient_selector")
        
        # Add quick stats for selected patient
        if selected_patient_name:
            patient = next(p for p in filtered_patients if p['name'] == selected_patient_name)
            
            st.markdown(f"""
            <div style="background: {'#ef4444' if patient['alertLevel'] == 'critical' else '#f59e0b' if patient['alertLevel'] == 'warning' else '#eab308' if patient['alertLevel'] == 'attention' else '#10b981'}; 
                        color: white; padding: 1rem; border-radius: 10px; text-align: center; margin-top: 1rem;">
                <h4>{patient['alertLevel'].title()}</h4>
                <div style="font-size: 1.5rem; font-weight: bold;">Risk Score: {patient['riskScore']}%</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.metric("HbA1c", f"{patient['hba1c']}%")
            st.metric("Glucose", f"{patient['glucose']} mg/dL")
            st.metric("Adherence", f"{patient['adherence']}%")
    
    with col2:
        if selected_patient_name:
            patient = next(p for p in filtered_patients if p['name'] == selected_patient_name)
            
            # Patient header
            st.markdown(f"""
            ### {patient['name']}
            **ID:** {patient['id']} | **Age:** {patient['age']} | **Gender:** {patient['gender']}  
            **📞 Phone:** {patient['phone']}  
            **Type:** {patient['diabetesType']} | **Diagnosis:** {patient['diagnosisDate']}
            """)
            
            # Create tabs for different sections
            tab1, tab2, tab3, tab4 = st.tabs(["📊 Current Metrics", "🛤️ Care Pathway", "🧠 AI Predictions", "📈 History"])
            
            with tab1:
                # Current metrics
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("HbA1c", f"{patient['hba1c']}%", 
                             delta=f"{patient['hba1c'] - 7:.1f}% vs target",
                             delta_color="inverse")
                    st.metric("Weight", f"{patient['weight']} kg")
                    st.metric("Blood Pressure", patient['bloodPressure'])
                
                with col2:
                    st.metric("Glucose", f"{patient['glucose']} mg/dL")
                    st.metric("BMI", f"{patient['bmi']}")
                    st.metric("Risk Score", f"{patient['riskScore']}%")
                
                with col3:
                    # Sync status
                    hours_since_sync = (datetime.now() - patient['lastSync']).total_seconds() / 3600
                    sync_status = "🔴 Critical" if hours_since_sync > 24 else "🟡 Attention" if hours_since_sync > 12 else "🟢 Good"
                    
                    st.info(f"**Mobile App:** {'✅ Installed' if patient['hasApp'] else '❌ Not installed'}")
                    st.info(f"**Last Sync:** {int(hours_since_sync)}h ago - {sync_status}")
                    st.info(f"**Missed Measurements:** {patient['missedMeasurements']}")
            
            with tab2:
                # Automated care pathway
                st.subheader("🛤️ Automated Care Pathway")
                
                pathways = {
                    'stable': {
                        'title': '✅ STABLE LEVEL',
                        'color': 'green',
                        'actions': [
                            ('🤖 Auto', 'AI coaching via app'),
                            ('🤖 Auto', 'Daily measurement reminders'),
                            ('🤖 Auto', 'Monthly automated follow-up'),
                            ('👨‍⚕️ Manual', 'Quarterly consultation')
                        ]
                    },
                    'attention': {
                        'title': '⚠️ ATTENTION LEVEL',
                        'color': 'yellow',
                        'actions': [
                            ('🤖 Auto', 'Daily intensive AI coaching'),
                            ('🤖 Auto', 'Personalized SMS recommendations'),
                            ('🤖 Auto', 'Alert sent to treating physician'),
                            ('👨‍⚕️ Manual', 'Nurse call within 48h'),
                            ('👨‍⚕️ Manual', 'Medical consultation within 2 weeks')
                        ]
                    },
                    'warning': {
                        'title': '🔶 RISK LEVEL',
                        'color': 'orange',
                        'actions': [
                            ('🤖 Auto', 'Red alert to physician + team'),
                            ('🤖 Auto', 'Multiple urgent SMS'),
                            ('👨‍⚕️ Manual', 'Immediate phone call'),
                            ('👨‍⚕️ Manual', 'Urgent consultation within 24h'),
                            ('👨‍⚕️ Manual', 'Priority treatment adjustment')
                        ]
                    },
                    'critical': {
                        'title': '🚨 CRITICAL LEVEL',
                        'color': 'red',
                        'actions': [
                            ('🤖 Auto', 'IMMEDIATE EMERGENCY ALERT'),
                            ('🤖 Auto', '911 system notification'),
                            ('👨‍⚕️ Manual', 'Immediate call to physician + family'),
                            ('👨‍⚕️ Manual', 'Emergency/hospitalization summons'),
                            ('👨‍⚕️ Manual', '24/7 intensive monitoring activated')
                        ]
                    }
                }
                
                pathway = pathways[patient['alertLevel']]
                
                st.markdown(f"### {pathway['title']}")
                
                for action_type, action_desc in pathway['actions']:
                    st.markdown(f"- **{action_type}:** {action_desc}")
                
                with st.expander("📝 Recent Actions Triggered"):
                    st.text("• SMS sent 2h ago")
                    st.text("• Physician alert sent 3h ago")
                    st.text("• AI coaching activated this morning")
            
            with tab3:
                # AI predictions of complications
                st.subheader("🧠 AI Predictions - Complication Risks")
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    # Radar chart
                    complications = patient['complications']
                    categories = ['Retinopathy', 'Nephropathy', 'Neuropathy', 'Cardiovascular']
                    values = [complications['retinopathy'], complications['nephropathy'], 
                             complications['neuropathy'], complications['cardiovascular']]
                    
                    fig = go.Figure(data=go.Scatterpolar(
                        r=values,
                        theta=categories,
                        fill='toself',
                        line_color='#8b5cf6'
                    ))
                    fig.update_layout(
                        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                        showlegend=False
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    for comp_name, comp_value in complications.items():
                        comp_label = {
                            'retinopathy': 'Retinopathy',
                            'nephropathy': 'Nephropathy',
                            'neuropathy': 'Neuropathy',
                            'cardiovascular': 'Cardiovascular'
                        }[comp_name]
                        
                        st.markdown(f"**{comp_label}:** {comp_value}%")
                        st.progress(comp_value / 100)
                    
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #8b5cf6 0%, #6366f1 100%); 
                                padding: 1rem; border-radius: 10px; color: white; margin-top: 1rem;">
                        <strong>Global AI Risk Score</strong><br>
                        <span style="font-size: 2rem; font-weight: bold;">{patient['riskScore']}%</span>
                    </div>
                    """, unsafe_allow_html=True)
            
            with tab4:
                # History graph
                st.subheader("📈 30-Day Evolution")
                
                history_df = generate_history(patient['hba1c'])
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=history_df['date'], y=history_df['hba1c'], 
                                        mode='lines+markers', name='HbA1c (%)',
                                        line=dict(color='#ef4444', width=3)))
                fig.add_trace(go.Scatter(x=history_df['date'], y=history_df['glucose']/30, 
                                        mode='lines+markers', name='Glucose (x30 mg/dL)',
                                        line=dict(color='#3b82f6', width=3), yaxis='y2'))
                
                fig.update_layout(
                    xaxis_title="Date",
                    yaxis_title="HbA1c (%)",
                    yaxis2=dict(title="Glucose (mg/dL)", overlaying='y', side='right'),
                    hovermode='x unified'
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # AI recommendations
                st.subheader("🎯 Personalized AI Recommendations")
                
                st.success(f"**HbA1c Target:** Reduce by {(patient['hba1c'] - 7):.1f}% to reach 7% target")
                st.info(f"**Physical Activity:** Increase to 150 minutes/week (currently estimated at 60 min/week)")
                st.warning(f"**Diet:** Reduce refined carbohydrates by 30% and increase fiber")
                st.info(f"**Medication:** Consult for dosage adjustment if HbA1c > 8% persists")

# PAGE 3: Analytics & ROI
elif page == "📈 Analytics & ROI":
    st.header("📈 Analytics and Return on Investment")
    
    st.subheader("💰 ROI Calculation - Preventive Intervention Model")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 📊 Costs Avoided by Intervention Level
        
        **Average annual costs in SAR:**
        - 🚨 Diabetes emergency hospitalization: 75,000 SAR
        - 🔶 Major complications (retinopathy, nephropathy): 45,000 SAR
        - ⚠️ Multiple specialist consultations: 18,000 SAR
        - ✅ Standard preventive follow-up: 8,000 SAR
        
        **Patients in our cohort:**
        """)
        
        critical_patients = sum(1 for p in patients if p['alertLevel'] == 'critical')
        warning_patients = sum(1 for p in patients if p['alertLevel'] == 'warning')
        attention_patients = sum(1 for p in patients if p['alertLevel'] == 'attention')
        stable_patients = sum(1 for p in patients if p['alertLevel'] == 'stable')
        
        st.metric("Critical", critical_patients)
        st.metric("High Risk", warning_patients)
        st.metric("Attention", attention_patients)
        st.metric("Stable", stable_patients)
    
    with col2:
        st.markdown("### 💵 Annual ROI Estimation")
        
        # ROI calculations
        cost_without_system = (critical_patients * 75000 + warning_patients * 45000 + 
                              attention_patients * 18000 + stable_patients * 8000)
        
        # With system: 40% reduction in critical crises, 50% reduction in major complications
        prevented_critical = critical_patients * 0.4
        prevented_warning = warning_patients * 0.5
        
        cost_with_system = ((critical_patients - prevented_critical) * 75000 + 
                           (warning_patients - prevented_warning) * 45000 + 
                           attention_patients * 18000 + stable_patients * 8000 +
                           len(patients) * 2000)  # System cost per patient
        
        savings = cost_without_system - cost_with_system
        roi_percentage = (savings / (len(patients) * 2000)) * 100
        
        st.metric("Cost WITHOUT AI System", f"{cost_without_system:,.0f} SAR")
        st.metric("Cost WITH AI System", f"{cost_with_system:,.0f} SAR")
        st.metric("Annual Savings", f"{savings:,.0f} SAR", delta=f"+{savings:,.0f} SAR")
        st.metric("ROI", f"{roi_percentage:.0f}%")
        
        st.success(f"""
        **Crises prevented per year:**
        - {prevented_critical:.1f} emergency hospitalizations
        - {prevented_warning:.1f} major complications
        """)
    
    st.divider()
    
    # ROI graph
    st.subheader("📊 5-Year ROI Projection")
    
    years = list(range(1, 6))
    cumulative_savings = [savings * year * 1.15**(year-1) for year in years]  # 15% improvement/year
    cumulative_cost = [len(patients) * 2000 * year for year in years]
    net_benefit = [cumulative_savings[i] - cumulative_cost[i] for i in range(5)]
    
    fig = go.Figure()
    fig.add_trace(go.Bar(x=years, y=cumulative_savings, name='Cumulative Savings', 
                        marker_color='#10b981'))
    fig.add_trace(go.Bar(x=years, y=cumulative_cost, name='System Costs', 
                        marker_color='#ef4444'))
    fig.add_trace(go.Scatter(x=years, y=net_benefit, name='Net Benefit', 
                            mode='lines+markers', line=dict(color='#8b5cf6', width=3)))
    
    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Amount (SAR)",
        barmode='group',
        hovermode='x unified'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # System performance metrics
    st.subheader("⚡ System Performance Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        detection_rate = 87.5
        st.metric("Early Detection Rate", f"{detection_rate}%", 
                 delta="+12.5% vs standard")
    
    with col2:
        adherence_avg = np.mean([p['adherence'] for p in patients])
        st.metric("Average Adherence", f"{adherence_avg:.1f}%", 
                 delta="+18% vs before system")
    
    with col3:
        alert_response_time = 2.3
        st.metric("Average Response Time", f"{alert_response_time}h", 
                 delta="-4.7h vs standard")
    
    with col4:
        patient_satisfaction = 92
        st.metric("Patient Satisfaction", f"{patient_satisfaction}%", 
                 delta="+25% vs before")
    
    st.divider()
    
    # Clinical impact
    st.subheader("🏥 Projected Clinical Impact")
    
    col1, col2 = st.columns(2)
    
    with col1:
        impact_data = pd.DataFrame({
            'Indicator': ['Average HbA1c', 'Hospitalizations', 'Complications', 'Quality of Life'],
            'Before System': [8.5, 100, 100, 65],
            'With AI System': [7.2, 45, 55, 88]
        })
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='Before System', x=impact_data['Indicator'], 
                            y=impact_data['Before System'], marker_color='#ef4444'))
        fig.add_trace(go.Bar(name='With AI System', x=impact_data['Indicator'], 
                            y=impact_data['With AI System'], marker_color='#10b981'))
        
        fig.update_layout(barmode='group', yaxis_title="Index (Base 100)")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("""
        ### 🎯 Vision 2030 Alignment
        
        ✅ **10% diabetes reduction** - Estimated contribution: 3.2%
        
        ✅ **Preventive care improvement** - Early detection +87%
        
        ✅ **Healthcare digitalization** - 100% patients with digital monitoring
        
        ✅ **Cost reduction** - Savings of {:.1f}M SAR/1000 patients/year
        
        ✅ **Patient satisfaction** - Score of 92% (target: 85%)
        """.format(savings * 1000 / 1000000))
    
    st.divider()
    
    # International comparison
    st.subheader("🌍 International Comparison")
    
    comparison_data = pd.DataFrame({
        'Country': ['Saudi Arabia\n(with POC)', 'UAE', 'Qatar', 'USA', 'UK', 'Israel'],
        'Early Detection (%)': [87.5, 72, 68, 65, 75, 82],
        'Cost/Patient/Year (USD)': [533, 800, 950, 1200, 700, 650],
        'Average HbA1c': [7.2, 7.8, 7.9, 8.1, 7.6, 7.3]
    })
    
    fig = go.Figure()
    fig.add_trace(go.Bar(x=comparison_data['Country'], y=comparison_data['Early Detection (%)'],
                        name='Early Detection (%)', marker_color='#8b5cf6'))
    fig.update_layout(yaxis_title="Early Detection (%)", xaxis_title="Country")
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("""
    **📌 Saudi Arabia's position with this POC:**
    - 🥇 1st in Middle East for early detection
    - 💰 Most competitive cost in the region
    - 📊 Among the best HbA1c averages globally
    """)

# PAGE 4: Configuration
elif page == "⚙️ Configuration":
    st.header("⚙️ System Configuration")
    
    tab1, tab2, tab3, tab4 = st.tabs(["🎯 Alert Thresholds", "📱 Notifications", "🤖 AI Model", "📊 Reports"])
    
    with tab1:
        st.subheader("Alert Threshold Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### HbA1c (%)")
            critical_hba1c = st.slider("Critical (>)", 7.0, 12.0, 8.5, 0.1)
            warning_hba1c = st.slider("Risk (>)", 6.5, 9.0, 7.5, 0.1)
            attention_hba1c = st.slider("Attention (>)", 6.0, 8.0, 7.0, 0.1)
            
            st.markdown("### Glucose (mg/dL)")
            critical_glucose = st.slider("Critical (>)", 150, 300, 200, 5)
            warning_glucose = st.slider("Risk (>)", 130, 250, 160, 5)
        
        with col2:
            st.markdown("### BMI")
            critical_bmi = st.slider("Severe Obesity (>)", 30.0, 40.0, 35.0, 0.5)
            warning_bmi = st.slider("Obesity (>)", 25.0, 35.0, 30.0, 0.5)
            
            st.markdown("### Adherence (%)")
            critical_adherence = st.slider("Critical (<)", 30, 60, 50, 5)
            warning_adherence = st.slider("Low (<)", 50, 80, 70, 5)
        
        if st.button("💾 Save Thresholds", type="primary"):
            st.success("✅ Thresholds updated successfully!")
    
    with tab2:
        st.subheader("Notification Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📱 SMS & Reminders")
            sms_enabled = st.checkbox("Enable automatic SMS", value=True)
            sms_delay = st.number_input("Delay before reminder (hours)", 12, 72, 24, 6)
            sms_frequency = st.selectbox("Max frequency/day", [1, 2, 3, 5], index=1)
            
            st.markdown("### 📧 Email")
            email_enabled = st.checkbox("Enable emails", value=True)
            email_reports = st.checkbox("Weekly reports", value=True)
        
        with col2:
            st.markdown("### 🔔 Medical Alerts")
            alert_critical = st.checkbox("Critical level alerts", value=True)
            alert_warning = st.checkbox("Risk level alerts", value=True)
            alert_attention = st.checkbox("Attention level alerts", value=False)
            
            notification_channels = st.multiselect(
                "Physician notification channels",
                ["SMS", "Email", "Automatic call", "Dashboard", "Mobile app"],
                default=["SMS", "Dashboard"]
            )
        
        if st.button("💾 Save Configuration", type="primary"):
            st.success("✅ Notification configuration saved!")
    
    with tab3:
        st.subheader("AI Model Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🧠 Predictive Model Parameters")
            
            model_version = st.selectbox(
                "Model version",
                ["v2.1 (Production)", "v2.2 (Beta)", "v1.9 (Stable)"],
                index=0
            )
            
            prediction_horizon = st.slider(
                "Prediction horizon (months)",
                1, 24, 6, 1
            )
            
            confidence_threshold = st.slider(
                "Confidence threshold (%)",
                50, 95, 75, 5
            )
            
            st.markdown("### 📊 Features Used")
            features = st.multiselect(
                "Predictive variables",
                ["HbA1c", "Glucose", "BMI", "Age", "Diabetes duration", "Comorbidities", 
                 "Adherence", "Physical activity", "Diet"],
                default=["HbA1c", "Glucose", "BMI", "Adherence"]
            )
        
        with col2:
            st.markdown("### 🎯 Current Model Performance")
            
            st.metric("Precision", "87.3%", delta="+2.1%")
            st.metric("Recall", "84.6%", delta="+3.5%")
            st.metric("F1-Score", "85.9%", delta="+2.8%")
            st.metric("AUC-ROC", "0.91", delta="+0.03")
            
            st.markdown("### 📈 Last Update")
            st.info("Model trained on Nov 15, 2025 with 12,450 patients")
            
            if st.button("🔄 Retrain Model"):
                with st.spinner("Retraining in progress..."):
                    import time
                    time.sleep(2)
                st.success("✅ Model successfully retrained!")
    
    with tab4:
        st.subheader("Report Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📄 Automatic Reports")
            
            daily_report = st.checkbox("Daily report", value=True)
            weekly_report = st.checkbox("Weekly report", value=True)
            monthly_report = st.checkbox("Monthly report", value=True)
            
            report_time = st.time_input("Send time", value=None)
            
            recipients = st.multiselect(
                "Recipients",
                ["Medical team", "Management", "Quality manager", "Researchers"],
                default=["Medical team"]
            )
        
        with col2:
            st.markdown("### 📊 Report Content")
            
            report_content = st.multiselect(
                "Included sections",
                ["Main KPIs", "Critical alerts", "Trends", "AI predictions",
                 "ROI & savings", "Patient satisfaction", "Recommendations"],
                default=["Main KPIs", "Critical alerts", "AI predictions"]
            )
            
            report_format = st.selectbox(
                "Format",
                ["PDF", "Excel", "HTML", "PowerPoint"],
                index=0
            )
        
        st.divider()
        
        st.markdown("### 📥 Generate Immediate Report")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📊 Daily Report", use_container_width=True):
                st.info("Generating daily report...")
        
        with col2:
            if st.button("📈 Weekly Report", use_container_width=True):
                st.info("Generating weekly report...")
        
        with col3:
            if st.button("📑 Custom Report", use_container_width=True):
                st.info("Configuring custom report...")

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem;">
    <p><strong>POC - AI Diabetes Early Detection & Monitoring System</strong></p>
    <p>Developed for Vision 2030 of the Kingdom of Saudi Arabia</p>
    <p>© 2025 - Digital Health Platform | Confidential</p>
</div>
""", unsafe_allow_html=True)
