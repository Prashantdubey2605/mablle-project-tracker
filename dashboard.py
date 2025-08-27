import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
import plotly.figure_factory as ff
import io

# Page configuration
st.set_page_config(
    page_title="Mablle Project Tracker Pro",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for stunning UI
st.markdown("""
<style>
    .main > div {
        padding-top: 0rem;
        padding-right: 1rem;
        padding-left: 1rem;
        padding-bottom: 1rem;
    }

    /* Metric cards */
    .stMetric {
        background: linear-gradient(135deg, #fbc2eb 0%, #a6c1ee 100%);
        padding: 15px;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.05);
        border: 1px solid rgba(255,255,255,0.18);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        animation: slideInUp 0.5s ease-out;
    }

    .stMetric label {
        color: #333 !important;
        font-weight: 600;
    }

    .stMetric div[data-testid="metric-container"] > div {
        color: #333 !important;
        font-size: 2rem !important;
        font-weight: 700;
    }

    .metric-card {
        background: linear-gradient(135deg, #fbc2eb 0%, #a6c1ee 100%);
        padding: 20px;
        border-radius: 20px;
        margin: 10px 0;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        transform: translateY(0);
        transition: transform 0.3s ease;
    }

    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 60px rgba(0,0,0,0.15);
    }

    /* Header */
    .header-container {
        background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 100%);
        padding: 30px;
        border-radius: 20px;
        margin-bottom: 30px;
        text-align: center;
        box-shadow: 0 10px 40px rgba(0,0,0,0.05);
    }

    .header-title {
        color: white;
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }

    .header-subtitle {
        color: rgba(255,255,255,0.95);
        font-size: 1.2rem;
        margin: 10px 0;
    }

    /* Status cards */
    .status-card {
        padding: 20px;
        border-radius: 15px;
        margin: 10px 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.18);
    }

    .on-track {
        background: linear-gradient(135deg, #c2e9fb 0%, #a1c4fd 100%);
        color: #333;
    }

    .delayed {
        background: linear-gradient(135deg, #fbc2eb 0%, #a6c1ee 100%);
        color: #333;
    }

    .critical {
        background: linear-gradient(135deg, #ffe5ec 0%, #ff5d8f 100%);
        color: #333;
    }

    /* Stage progress bar */
    .stage-progress {
        background: linear-gradient(to right, #fbc2eb, #a6c1ee);
        height: 8px;
        border-radius: 10px;
        overflow: hidden;
        margin: 10px 0;
    }

    .progress-fill {
        background: linear-gradient(to right, #ff9a9e, #fad0c4);
        height: 100%;
        border-radius: 10px;
        transition: width 0.5s ease;
    }

    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Table styling */
    .dataframe {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }

    /* Sidebar styling */
    div[data-testid="stSidebar"] {
        background: linear-gradient(135deg, #fbc2eb 0%, #a6c1ee 100%);
    }

    .stSelectbox > div > div {
        background-color: rgba(255,255,255,0.1);
        border-radius: 10px;
    }

    /* Alerts */
    .alert-box {
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid;
    }

    .alert-critical {
        background-color: #ffe5ec;
        border-color: #ff5d8f;
        color: #c2255c;
    }

    .alert-warning {
        background-color: #fff4e6;
        border-color: #ffa94d;
        color: #e67700;
    }

    .alert-success {
        background-color: #e6fcf5;
        border-color: #38d9a9;
        color: #0ca678;
    }
</style>

""", unsafe_allow_html=True)

# Load and process data
@st.cache_data
def load_data():
    try:
        # Load data from CSV file
        df = pd.read_csv('leads2.csv')
        #st.success("✅ Data loaded successfully from leads2.csv!")
    except FileNotFoundError:
        st.warning("⚠️ leads2.csv file not found! Using comprehensive sample data for demonstration")
        # Enhanced sample data with more realistic projects
        data = {
            'ProjectID': ['PR001', 'PR002', 'PR003', 'PR004', 'PR005', 'PR006', 'PR007', 'PR008', 'PR009', 'PR010', 
                         'PR011', 'PR012', 'PR013', 'PR014', 'PR015', 'PR016', 'PR017', 'PR018', 'PR019', 'PR020'],
            'ClientName': ['Anjali Tan', 'Lim Wei', 'Ravi Kumar', 'Priya Verma', 'Chen Ming', 'Sarah Lee', 
                          'Ahmad Rahman', 'Jessica Wong', 'David Lim', 'Meera Patel', 'Kevin Ng', 'Lisa Chen',
                          'Raj Sharma', 'Amy Teo', 'Michael Tan', 'Siti Nurhaliza', 'John Smith', 'Maya Devi',
                          'Ben Chua', 'Rachel Koh'],
            'PropertyType': ['Condo', 'HDB', 'Landed', 'Condo', 'HDB', 'Landed', 'Condo', 'HDB', 'Landed', 'Condo',
                           'HDB', 'Condo', 'Landed', 'HDB', 'Condo', 'Landed', 'HDB', 'Condo', 'Landed', 'HDB'],
            'StartDate': ['2025-08-01', '2025-07-10', '2025-08-05', '2025-08-07', '2025-07-15', '2025-08-10',
                         '2025-07-20', '2025-08-12', '2025-07-25', '2025-08-15', '2025-07-30', '2025-08-18',
                         '2025-08-02', '2025-07-28', '2025-08-20', '2025-08-03', '2025-07-12', '2025-08-22',
                         '2025-08-08', '2025-08-25'],
            'PlannedEndDate': ['2025-09-15', '2025-08-25', '2025-09-10', '2025-09-20', '2025-08-30', '2025-09-25',
                              '2025-09-05', '2025-09-28', '2025-09-08', '2025-10-01', '2025-09-15', '2025-10-05',
                              '2025-09-18', '2025-09-12', '2025-10-08', '2025-09-20', '2025-08-28', '2025-10-10',
                              '2025-09-25', '2025-10-12'],
            'CurrentStage': [3, 5, 2, 3, 6, 4, 2, 3, 5, 1, 4, 2, 3, 5, 1, 4, 6, 2, 3, 1],
            'StageCompleted': [50, 80, 25, 40, 95, 65, 30, 45, 85, 15, 70, 35, 55, 90, 10, 75, 100, 20, 60, 5],
            'LastUpdated': ['2025-08-26', '2025-08-24', '2025-08-26', '2025-08-25', '2025-08-27', '2025-08-26',
                           '2025-08-23', '2025-08-27', '2025-08-25', '2025-08-27', '2025-08-24', '2025-08-26',
                           '2025-08-27', '2025-08-25', '2025-08-27', '2025-08-24', '2025-08-26', '2025-08-27',
                           '2025-08-25', '2025-08-27'],
            'SiteLocation': ['Jurong East', 'Tampines', 'Orchard', 'Punggol', 'Bishan', 'Marina Bay', 'Woodlands',
                           'Sembawang', 'Toa Payoh', 'Clementi', 'Ang Mo Kio', 'Bedok', 'Hougang', 'Yishun',
                           'Bukit Timah', 'Serangoon', 'Pasir Ris', 'Jurong West', 'Kallang', 'Novena']
        }
        df = pd.DataFrame(data)
    except Exception as e:
        st.error(f"❌ Error loading data: {str(e)}")
        return None
    
    # Ensure column names are clean (remove extra spaces)
    df.columns = df.columns.str.strip()
    
    # Handle potential column name variations
    column_mapping = {
        'StageCompleted (%)': 'StageCompleted',
        'Stage Completed (%)': 'StageCompleted',
        'Stage Completed': 'StageCompleted'
    }
    df.rename(columns=column_mapping, inplace=True)
    
    # Convert dates - handle different date formats
    for date_col in ['StartDate', 'PlannedEndDate', 'LastUpdated']:
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col], errors='coerce', infer_datetime_format=True)
    
    # Clean percentage values if they contain % symbol
    if 'StageCompleted' in df.columns:
        if df['StageCompleted'].dtype == 'object':
            df['StageCompleted'] = df['StageCompleted'].astype(str).str.replace('%', '').astype(float)
    
    # Calculate metrics
    today = datetime.now()
    df['DaysFromStart'] = (today - df['StartDate']).dt.days
    df['DaysToEnd'] = (df['PlannedEndDate'] - today).dt.days
    df['DaysDelayed'] = -df['DaysToEnd']
    df['DaysDelayed'] = df['DaysDelayed'].clip(lower=0)  # Only positive delays
    df['DaysSinceUpdate'] = (today - df['LastUpdated']).dt.days
    
    # Calculate Project Health Score and Status
    def calculate_status(row):
        if row['DaysDelayed'] == 0 and row['DaysSinceUpdate'] <= 2:
            return "On Track", 3  # High score
        elif row['DaysDelayed'] <= 3 and row['DaysSinceUpdate'] <= 3:
            return "Slightly Behind", 2  # Medium score
        elif row['DaysDelayed'] > 7 or row['DaysSinceUpdate'] > 3:
            return "Critical", 1  # Low score
        else:
            return "Delayed", 1  # Low score
    
    df[['Status', 'HealthScore']] = df.apply(lambda row: pd.Series(calculate_status(row)), axis=1)
    
    # Calculate overall progress percentage (across all 6 stages)
    df['OverallProgress'] = ((df['CurrentStage'] - 1) * 100 / 6) + (df['StageCompleted'] / 6)
    df['OverallProgress'] = df['OverallProgress'].clip(0, 100)
    
    return df

# Stage mapping
STAGE_MAPPING = {
    1: "Design Finalization",
    2: "3D Renders/Approvals", 
    3: "Material Procurement",
    4: "Site Preparation",
    5: "Execution (Work in Progress)",
    6: "Finishing & Handover"
}

def get_stage_name(stage_num):
    return STAGE_MAPPING.get(stage_num, f"Stage {stage_num}")

# Header
st.markdown("""
<div class="header-container">
    <h1 class="header-title">🏗️ Mablle Project Tracker Pro</h1>
    <p class="header-subtitle">Real-Time Dashboard for Interior Design Projects</p>
</div>
""", unsafe_allow_html=True)

# Load data
df = load_data()
if df is None:
    st.stop()

# Sidebar filters
st.sidebar.title("🎛️ Dashboard Controls")

# Search functionality
search_query = st.sidebar.text_input("🔍 Search Client Name", placeholder="Enter client name...")

# Filters
property_filter = st.sidebar.multiselect(
    "🏠 Property Type", 
    options=df['PropertyType'].unique(),
    default=df['PropertyType'].unique()
)

status_filter = st.sidebar.multiselect(
    "📊 Project Status",
    options=df['Status'].unique(),
    default=df['Status'].unique()
)

location_filter = st.sidebar.multiselect(
    "📍 Site Location",
    options=sorted(df['SiteLocation'].unique()),
    default=sorted(df['SiteLocation'].unique())
)

# Show only delayed projects toggle
show_delayed_only = st.sidebar.checkbox("🚨 Show Only Delayed Projects")

# Apply filters
filtered_df = df.copy()

if search_query:
    filtered_df = filtered_df[filtered_df['ClientName'].str.contains(search_query, case=False, na=False)]

filtered_df = filtered_df[
    (filtered_df['PropertyType'].isin(property_filter)) &
    (filtered_df['Status'].isin(status_filter)) &
    (filtered_df['SiteLocation'].isin(location_filter))
]

if show_delayed_only:
    filtered_df = filtered_df[filtered_df['DaysDelayed'] > 0]

# Main dashboard
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("🎯 Total Projects", len(filtered_df))

with col2:
    on_track = len(filtered_df[filtered_df['Status'] == 'On Track'])
    st.metric("✅ On Track", on_track)

with col3:
    slightly_behind = len(filtered_df[filtered_df['Status'] == 'Slightly Behind'])
    st.metric("⚠️ Slightly Behind", slightly_behind)

with col4:
    critical = len(filtered_df[filtered_df['Status'] == 'Critical'])
    st.metric("🚨 Critical", critical)

with col5:
    avg_progress = filtered_df['OverallProgress'].mean()
    st.metric("📈 Avg Progress", f"{avg_progress:.1f}%")


# Charts section
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    # Project Progress Summary
    st.subheader("📊 Project Progress by Stage")
    stage_counts = filtered_df['CurrentStage'].value_counts().sort_index()
    stage_labels = [get_stage_name(stage) for stage in stage_counts.index]
    
    fig_pie = px.pie(
        values=stage_counts.values,
        names=stage_labels,
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig_pie.update_traces(textposition='inside', textinfo='percent+label')
    fig_pie.update_layout(showlegend=True, height=400)
    st.plotly_chart(fig_pie, use_container_width=True)

with col2:
    # Project Status Distribution
    st.subheader("🎯 Project Health Status")
    status_counts = filtered_df['Status'].value_counts()
    colors = {'On Track': '#4CAF50', 'Slightly Behind': '#FF9800', 'Delayed': '#FF5722', 'Critical': '#F44336'}
    status_colors = [colors.get(status, '#808080') for status in status_counts.index]
    
    fig_status = px.bar(
        x=status_counts.index,
        y=status_counts.values,
        color=status_counts.index,
        color_discrete_map=colors
    )
    fig_status.update_layout(showlegend=False, height=400, xaxis_title="Status", yaxis_title="Number of Projects")
    st.plotly_chart(fig_status, use_container_width=True)

# Timeline/Gantt Chart
st.subheader("📅 Project Timeline Overview")
timeline_df = filtered_df.copy()
timeline_df['StartDate_str'] = timeline_df['StartDate'].dt.strftime('%Y-%m-%d')
timeline_df['PlannedEndDate_str'] = timeline_df['PlannedEndDate'].dt.strftime('%Y-%m-%d')

fig_gantt = px.timeline(
    timeline_df,
    x_start="StartDate",
    x_end="PlannedEndDate", 
    y="ClientName",
    color="Status",
    color_discrete_map={'On Track': '#4CAF50', 'Slightly Behind': '#FF9800', 'Delayed': '#FF5722', 'Critical': '#F44336'},
    hover_data=['ProjectID', 'PropertyType', 'SiteLocation', 'CurrentStage']
)
fig_gantt.update_yaxes(autorange="reversed")
fig_gantt.update_layout(height=max(400, len(timeline_df) * 25))
st.plotly_chart(fig_gantt, use_container_width=True)

# Location-wise distribution
col1, col2 = st.columns(2)

with col1:
    st.subheader("📍 Projects by Location")
    location_counts = filtered_df['SiteLocation'].value_counts().head(10)
    fig_location = px.bar(
        x=location_counts.values,
        y=location_counts.index,
        orientation='h',
        color=location_counts.values,
        color_continuous_scale='viridis'
    )
    fig_location.update_layout(showlegend=False, height=400, xaxis_title="Number of Projects", yaxis_title="Location")
    st.plotly_chart(fig_location, use_container_width=True)

with col2:
    st.subheader("🏠 Property Type Distribution")
    prop_counts = filtered_df['PropertyType'].value_counts()
    fig_prop = px.pie(
        values=prop_counts.values,
        names=prop_counts.index,
        color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1']
    )
    fig_prop.update_traces(textposition='inside', textinfo='percent+label')
    fig_prop.update_layout(height=400)
    st.plotly_chart(fig_prop, use_container_width=True)

# Delay Alert Section
st.markdown("---")
st.subheader("🚨 Project Alerts & Status")

# Critical alerts
critical_projects = filtered_df[filtered_df['Status'] == 'Critical']
if not critical_projects.empty:
    st.markdown('<div class="alert-box alert-critical"><strong>🚨 Critical Projects Requiring Immediate Attention:</strong></div>', unsafe_allow_html=True)
    for _, project in critical_projects.iterrows():
        st.error(f"**{project['ProjectID']}** - {project['ClientName']} | {project['DaysDelayed']} days delayed | Last update: {project['DaysSinceUpdate']} days ago")

# Delayed projects
delayed_projects = filtered_df[(filtered_df['DaysDelayed'] > 0) & (filtered_df['Status'] != 'Critical')]
if not delayed_projects.empty:
    st.markdown('<div class="alert-box alert-warning"><strong>⚠️ Delayed Projects:</strong></div>', unsafe_allow_html=True)
    for _, project in delayed_projects.iterrows():
        st.warning(f"**{project['ProjectID']}** - {project['ClientName']} | {project['DaysDelayed']} days delayed")

# On track projects
on_track_projects = filtered_df[filtered_df['Status'] == 'On Track']
if not on_track_projects.empty:
    st.markdown('<div class="alert-box alert-success"><strong>✅ Projects On Track:</strong></div>', unsafe_allow_html=True)
    st.success(f"{len(on_track_projects)} projects are running on schedule!")

# Detailed project table
st.markdown("---")
st.subheader("📋 Detailed Project Information")

# Prepare display dataframe
display_df = filtered_df.copy()
display_df['Stage'] = display_df['CurrentStage'].apply(get_stage_name)
display_df['Progress'] = display_df['StageCompleted'].astype(str) + '%'
display_df['Overall Progress'] = display_df['OverallProgress'].round(1).astype(str) + '%'
display_df['Days to Completion'] = display_df['DaysToEnd'].apply(lambda x: f"{x} days" if x >= 0 else f"{abs(x)} days overdue")

# Select columns for display
display_columns = ['ProjectID', 'ClientName', 'PropertyType', 'SiteLocation', 'Stage', 'Progress', 
                  'Overall Progress', 'Status', 'Days to Completion', 'LastUpdated']

# Apply styling
def style_dataframe(df):
    def color_status(val):
        if val == 'Critical':
            return 'background-color: #ffcdd2; color: #d32f2f'
        elif val == 'Delayed':
            return 'background-color: #ffe0b2; color: #f57c00'
        elif val == 'Slightly Behind':
            return 'background-color: #fff3e0; color: #ff9800'
        elif val == 'On Track':
            return 'background-color: #c8e6c9; color: #388e3c'
        return ''
    
    return df.style.applymap(color_status, subset=['Status'])

styled_df = style_dataframe(display_df[display_columns])
st.dataframe(styled_df, use_container_width=True, height=400)

# Export functionality
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    # CSV Export
    csv_buffer = io.StringIO()
    filtered_df.to_csv(csv_buffer, index=False)
    csv_data = csv_buffer.getvalue()
    
    st.download_button(
        label="📥 Export to CSV",
        data=csv_data,
        file_name=f"mablle_project_report_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
        mime="text/csv",
        help="Download current filtered data as CSV file"
    )

with col2:
    # Summary Report
    summary_text = f"""
MABLLE PROJECT SUMMARY REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

OVERVIEW:
- Total Projects: {len(filtered_df)}
- On Track: {len(filtered_df[filtered_df['Status'] == 'On Track'])}
- Slightly Behind: {len(filtered_df[filtered_df['Status'] == 'Slightly Behind'])}
- Critical: {len(filtered_df[filtered_df['Status'] == 'Critical'])}
- Delayed: {len(filtered_df[(filtered_df['DaysDelayed'] > 0) & (filtered_df['Status'] != 'Critical')])}
- Average Progress: {filtered_df['OverallProgress'].mean():.1f}%

STAGE DISTRIBUTION:
{chr(10).join([f"- {get_stage_name(stage)}: {count} projects" for stage, count in filtered_df['CurrentStage'].value_counts().sort_index().items()])}

PROPERTY TYPES:
{chr(10).join([f"- {prop_type}: {count} projects" for prop_type, count in filtered_df['PropertyType'].value_counts().items()])}
    """
    
    st.download_button(
        label="📊 Export Summary",
        data=summary_text,
        file_name=f"mablle_summary_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
        mime="text/plain",
        help="Download project summary report"
    )

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🏗️ <strong>Mablle Project Tracker Pro</strong> | Built with ❤️ by Prashant for efficient project management</p>
        <p><em>Last updated: {}</em></p>
    </div>
    """.format(datetime.now().strftime('%Y-%m-%d %H:%M:%S')),
    unsafe_allow_html=True)
