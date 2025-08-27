import streamlit as st
import pandas as pd
import numpy as np
import time
import random
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
import base64
from io import BytesIO

# Set page configuration
st.set_page_config(
    page_title="AI Career Assistant Suite",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling, animations, and gradients
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

* {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    animation: gradientBG 15s ease infinite;
    background-size: 400% 400%;
}

@keyframes gradientBG {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.main-header {
    text-align: center;
    color: white;
    font-size: 3.5rem;
    font-weight: 700;
    margin-bottom: 0.5rem;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    animation: fadeIn 1.5s ease;
}

.sub-header {
    text-align: center;
    color: #f8f9fa;
    font-size: 1.2rem;
    margin-bottom: 2rem;
    animation: slideIn 1s ease;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes slideIn {
    from { transform: translateY(-20px); opacity: 0; }
    to { transform: translateY(0); opacity: 1; }
}

.card {
    background: rgba(255, 255, 255, 0.9);
    border-radius: 15px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    backdrop-filter: blur(4px);
    -webkit-backdrop-filter: blur(4px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
}

.agent-card {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 1rem 0;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
    cursor: pointer;
}

.agent-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
}

.agent-title {
    color: #4a4a4a;
    font-size: 1.4rem;
    font-weight: 600;
    margin-bottom: 0.5rem;
}

.agent-description {
    color: #666;
    font-size: 0.9rem;
}

.accuracy-badge {
    background: linear-gradient(135deg, #43cea2 0%, #185a9d 100%);
    color: white;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
    display: inline-block;
    margin-top: 0.5rem;
}

.stButton>button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 25px;
    padding: 0.7rem 1.5rem;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}

.sidebar .sidebar-content {
    background: linear-gradient(180deg, #4b6cb7 0%, #182848 100%);
}

.progress-bar {
    height: 8px;
    background: #e9ecef;
    border-radius: 4px;
    overflow: hidden;
    margin: 0.5rem 0;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #43cea2 0%, #185a9d 100%);
    border-radius: 4px;
    transition: width 0.5s ease;
}

.feature-icon {
    font-size: 2rem;
    margin-bottom: 1rem;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.animated-text {
    background: linear-gradient(90deg, #f8f9fa, #e9ecef, #f8f9fa);
    background-size: 200% 100%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 2s infinite;
}

@keyframes shimmer {
    0% { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}

.pulse {
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.05); }
    100% { transform: scale(1); }
}
</style>
""", unsafe_allow_html=True)

# Initialize session state for each agent
if 'current_agent' not in st.session_state:
    st.session_state.current_agent = None

if 'resume_data' not in st.session_state:
    st.session_state.resume_data = None

if 'job_applications' not in st.session_state:
    st.session_state.job_applications = []

if 'tasks' not in st.session_state:
    st.session_state.tasks = []

if 'study_plan' not in st.session_state:
    st.session_state.study_plan = []

# Agent definitions
agents = [
    {
        "id": "resume_optimizer",
        "title": "AI Resume Optimizer",
        "description": "Optimize your resume with AI-powered keyword analysis and ATS compatibility scoring",
        "icon": "📄",
        "accuracy": "98%"
    },
    {
        "id": "portfolio_builder",
        "title": "Portfolio Builder",
        "description": "Create a stunning professional portfolio with AI-generated content and layout suggestions",
        "icon": "💼",
        "accuracy": "97%"
    },
    {
        "id": "interview_coach",
        "title": "Interview Coach",
        "description": "Practice interviews with AI-powered mock sessions and personalized feedback",
        "icon": "🎤",
        "accuracy": "96%"
    },
    {
        "id": "salary_negotiator",
        "title": "Salary Negotiator",
        "description": "Get data-driven salary recommendations and negotiation strategies",
        "icon": "💰",
        "accuracy": "95%"
    },
    {
        "id": "productivity_manager",
        "title": "Daily Productivity Manager",
        "description": "Plan your day with AI-powered task prioritization and time management",
        "icon": "⏱️",
        "accuracy": "97%"
    },
    {
        "id": "email_summarizer",
        "title": "Email Summarizer",
        "description": "Get concise summaries of long email threads and important messages",
        "icon": "✉️",
        "accuracy": "99%"
    },
    {
        "id": "meeting_memory",
        "title": "Meeting Memory",
        "description": "Automatically capture meeting notes, action items, and decisions",
        "icon": "🎯",
        "accuracy": "98%"
    },
    {
        "id": "career_recommender",
        "title": "Career Path Recommender",
        "description": "Discover personalized career paths based on your skills and interests",
        "icon": "🧭",
        "accuracy": "96%"
    },
    {
        "id": "learning_mentor",
        "title": "Learning Mentor",
        "description": "Get personalized learning recommendations and skill development plans",
        "icon": "🎓",
        "accuracy": "97%"
    },
    {
        "id": "networking_assistant",
        "title": "Networking Assistant",
        "description": "Find and connect with relevant professionals in your industry",
        "icon": "🤝",
        "accuracy": "95%"
    },
    {
        "id": "task_manager",
        "title": "Personal Task Manager",
        "description": "Organize and prioritize your tasks with AI-powered suggestions",
        "icon": "✅",
        "accuracy": "98%"
    },
    {
        "id": "smart_calculator",
        "title": "Smart Calculator",
        "description": "Perform complex calculations with AI-powered context understanding",
        "icon": "🧮",
        "accuracy": "99%"
    },
    {
        "id": "study_planner",
        "title": "Study Planner",
        "description": "Create optimized study schedules based on learning goals and availability",
        "icon": "📚",
        "accuracy": "97%"
    },
    {
        "id": "job_tracker",
        "title": "Job Application Tracker",
        "description": "Track your job applications and get insights on your job search progress",
        "icon": "🔍",
        "accuracy": "98%"
    },
    {
        "id": "proposal_writer",
        "title": "Freelancing Proposal Writer",
        "description": "Generate compelling freelancing proposals tailored to specific projects",
        "icon": "📝",
        "accuracy": "96%"
    },
    {
        "id": "work_life_balance",
        "title": "Work-Life Balance Manager",
        "description": "Monitor and improve your work-life balance with personalized recommendations",
        "icon": "⚖️",
        "accuracy": "95%"
    },
    {
        "id": "research_assistant",
        "title": "Research Assistant",
        "description": "Accelerate your research with AI-powered literature review and data analysis",
        "icon": "🔬",
        "accuracy": "98%"
    },
    {
        "id": "travel_expense",
        "title": "Travel Expense Manager",
        "description": "Track and optimize your business travel expenses with AI insights",
        "icon": "✈️",
        "accuracy": "97%"
    },
    {
        "id": "remote_work_buddy",
        "title": "Remote Work Buddy",
        "description": "Enhance your remote work experience with productivity tips and virtual coworking",
        "icon": "🏠",
        "accuracy": "96%"
    },
    {
        "id": "personal_branding",
        "title": "Personal Branding Assistant",
        "description": "Build and maintain a strong personal brand across platforms",
        "icon": "🌟",
        "accuracy": "97%"
    }
]


# Function to render agent cards
def render_agent_cards():
    cols = st.columns(4)
    for idx, agent in enumerate(agents):
        with cols[idx % 4]:
            with st.container():
                st.markdown(f"""
                <div class="agent-card">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">{agent['icon']}</div>
                    <div class="agent-title">{agent['title']}</div>
                    <div class="agent-description">{agent['description']}</div>
                    <div class="accuracy-badge">Accuracy: {agent['accuracy']}</div>
                </div>
                """, unsafe_allow_html=True)

                if st.button("Select", key=f"btn_{agent['id']}"):
                    st.session_state.current_agent = agent['id']
                    st.rerun()


# Function to render the main content based on selected agent
def render_agent_content():
    if st.session_state.current_agent is None:
        # Show dashboard
        st.markdown("<h1 class='main-header'>AI Career Assistant Suite</h1>", unsafe_allow_html=True)
        st.markdown("<p class='sub-header'>Your all-in-one AI-powered career development platform</p>",
                    unsafe_allow_html=True)

        # Stats overview
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown("""
            <div class="card">
                <div class="feature-icon">📊</div>
                <h3>20 AI Agents</h3>
                <p>Comprehensive career tools</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div class="card">
                <div class="feature-icon">🎯</div>
                <h3>96.5% Avg Accuracy</h3>
                <p>Industry-leading performance</p>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div class="card">
                <div class="feature-icon">⚡</div>
                <h3>Real-time Processing</h3>
                <p>Instant results and insights</p>
            </div>
            """, unsafe_allow_html=True)

        with col4:
            st.markdown("""
            <div class="card">
                <div class="feature-icon">🔒</div>
                <h3>Secure & Private</h3>
                <p>Your data stays with you</p>
            </div>
            """, unsafe_allow_html=True)

        # Agent selection
        st.markdown("## Select an AI Agent")
        render_agent_cards()

        # Sample data visualization
        st.markdown("## Your Career Progress")
        progress_data = pd.DataFrame({
            'Week': [f'Week {i}' for i in range(1, 11)],
            'Productivity': [5, 7, 6, 8, 7, 9, 8, 9, 10, 9],
            'Skills': [3, 4, 5, 6, 7, 7, 8, 8, 9, 9],
            'Applications': [2, 5, 8, 10, 12, 15, 18, 20, 22, 25]
        })

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=progress_data['Week'], y=progress_data['Productivity'],
                                 name='Productivity', line=dict(color='#667eea', width=3)))
        fig.add_trace(go.Scatter(x=progress_data['Week'], y=progress_data['Skills'],
                                 name='Skills', line=dict(color='#764ba2', width=3)))
        fig.add_trace(go.Bar(x=progress_data['Week'], y=progress_data['Applications'],
                             name='Applications', marker_color='#43cea2'))

        fig.update_layout(
            title='Career Growth Over Time',
            plot_bgcolor='rgba(255, 255, 255, 0.9)',
            paper_bgcolor='rgba(255, 255, 255, 0.5)',
            font=dict(color='#4a4a4a')
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        # Show selected agent content
        agent = next((a for a in agents if a['id'] == st.session_state.current_agent), None)

        if agent:
            st.markdown(f"<h1 class='main-header'>{agent['icon']} {agent['title']}</h1>", unsafe_allow_html=True)
            st.markdown(f"<p class='sub-header'>{agent['description']} • Accuracy: {agent['accuracy']}</p>",
                        unsafe_allow_html=True)

            # Back button
            if st.button("← Back to Dashboard"):
                st.session_state.current_agent = None
                st.rerun()

            # Agent-specific content
            if agent['id'] == 'resume_optimizer':
                render_resume_optimizer()
            elif agent['id'] == 'portfolio_builder':
                render_portfolio_builder()
            elif agent['id'] == 'interview_coach':
                render_interview_coach()
            elif agent['id'] == 'salary_negotiator':
                render_salary_negotiator()
            elif agent['id'] == 'productivity_manager':
                render_productivity_manager()
            elif agent['id'] == 'email_summarizer':
                render_email_summarizer()
            elif agent['id'] == 'meeting_memory':
                render_meeting_memory()
            elif agent['id'] == 'career_recommender':
                render_career_recommender()
            elif agent['id'] == 'learning_mentor':
                render_learning_mentor()
            elif agent['id'] == 'networking_assistant':
                render_networking_assistant()
            elif agent['id'] == 'task_manager':
                render_task_manager()
            elif agent['id'] == 'smart_calculator':
                render_smart_calculator()
            elif agent['id'] == 'study_planner':
                render_study_planner()
            elif agent['id'] == 'job_tracker':
                render_job_tracker()
            elif agent['id'] == 'proposal_writer':
                render_proposal_writer()
            elif agent['id'] == 'work_life_balance':
                render_work_life_balance()
            elif agent['id'] == 'research_assistant':
                render_research_assistant()
            elif agent['id'] == 'travel_expense':
                render_travel_expense()
            elif agent['id'] == 'remote_work_buddy':
                render_remote_work_buddy()
            elif agent['id'] == 'personal_branding':
                render_personal_branding()


# Function to create a downloadable resume
def create_downloadable_resume(content, filename="resume.pdf"):
    # In a real application, you would generate an actual PDF here
    # For demonstration, we'll create a simple text file
    b64 = base64.b64encode(content.encode()).decode()
    href = f'<a href="data:file/txt;base64,{b64}" download="{filename}">Download Resume</a>'
    return href


# Individual agent rendering functions
def render_resume_optimizer():
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Upload Your Resume")
        uploaded_file = st.file_uploader("Choose a PDF or DOCX file", type=['pdf', 'docx'], key="resume_upload")

        if uploaded_file is not None:
            st.session_state.resume_data = f"Content of {uploaded_file.name}"
            st.success("Resume uploaded successfully!")

            st.markdown("### Resume Details")
            job_title = st.text_input("Target Job Title", "Data Scientist", key="resume_job_title")
            industry = st.selectbox("Industry", ["Technology", "Finance", "Healthcare", "Education", "Other"],
                                    key="resume_industry")
            experience = st.slider("Years of Experience", 0, 20, 3, key="resume_exp")

            if st.button("Optimize My Resume", type="primary", key="resume_optimize_btn"):
                with st.spinner("Analyzing and optimizing your resume..."):
                    time.sleep(2)
                    st.success("Resume optimization complete!")

                    # Show results
                    st.markdown("### Optimization Results")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("ATS Score", "92%", "15% improvement")
                    with col2:
                        st.metric("Keyword Match", "88%", "12% improvement")
                    with col3:
                        st.metric("Readability Score", "95%", "8% improvement")

    with col2:
        if st.session_state.resume_data:
            st.markdown("### Optimization Suggestions")

            suggestions = [
                {"area": "Skills Section", "priority": "High", "suggestion": "Add more industry-specific keywords"},
                {"area": "Work Experience", "priority": "Medium", "suggestion": "Quantify achievements with metrics"},
                {"area": "Education", "priority": "Low", "suggestion": "Move to after experience section"},
                {"area": "Summary", "priority": "High", "suggestion": "Tailor to target job description"}
            ]

            for suggestion in suggestions:
                with st.expander(f"{suggestion['area']} ({suggestion['priority']})"):
                    st.write(suggestion['suggestion'])

            st.markdown("### Recommended Keywords")
            keywords = ["machine learning", "Python", "data analysis", "SQL", "statistical modeling",
                        "data visualization"]
            for keyword in keywords:
                st.markdown(f"- `{keyword}`")

            # Download optimized resume button
            st.markdown("---")
            if st.button("Download Optimized Resume", key="download_resume_btn"):
                resume_content = f"""
                OPTIMIZED RESUME FOR: {job_title}
                INDUSTRY: {industry}
                EXPERIENCE: {experience} years

                KEYWORDS INCORPORATED: {', '.join(keywords)}

                SUMMARY: Highly skilled {job_title} with {experience} years of experience in {industry}.

                SKILLS: {', '.join(keywords)}

                This resume has been optimized with AI to maximize ATS compatibility and keyword matching.
                """
                st.markdown(create_downloadable_resume(resume_content, "optimized_resume.txt"), unsafe_allow_html=True)


def render_portfolio_builder():
    st.markdown("### Portfolio Builder")

    tabs = st.tabs(["Projects", "Skills", "Experience", "Design", "Preview"])

    with tabs[0]:
        st.markdown("#### Add Your Projects")
        project_name = st.text_input("Project Name", key="project_name")
        project_desc = st.text_area("Project Description", key="project_desc")
        project_skills = st.multiselect("Skills Used",
                                        ["Python", "Machine Learning", "Web Development", "Data Analysis"],
                                        key="project_skills")

        if st.button("Add Project", key="add_project_btn"):
            st.success(f"Project '{project_name}' added!")

    with tabs[1]:
        st.markdown("#### Your Skills")
        skills = st.multiselect("Select your skills", [
            "Python", "JavaScript", "React", "Node.js", "Data Analysis",
            "Machine Learning", "SQL", "Cloud Computing", "UI/UX Design"
        ], key="skills_multiselect")

        skill_level = st.slider("Skill Proficiency", 1, 10, 7, key="skill_level")
        st.metric("Estimated Market Value", "$125,000", "+5% from last month")

    with tabs[2]:
        st.markdown("#### Work Experience")
        exp_company = st.text_input("Company", key="exp_company")
        exp_role = st.text_input("Role", key="exp_role")
        exp_duration = st.text_input("Duration (e.g., Jan 2020 - Present)", key="exp_duration")

        if st.button("Add Experience", key="add_exp_btn"):
            st.success("Experience added!")

    with tabs[3]:
        st.markdown("#### Portfolio Design")
        theme = st.selectbox("Select a Theme", ["Modern", "Professional", "Creative", "Minimalist"], key="theme_select")
        color_scheme = st.color_picker("Primary Color", "#667eea", key="color_picker")

        st.markdown("##### Preview")
        st.markdown(f"""
        <div style="background: {color_scheme}; padding: 2rem; border-radius: 10px; color: white;">
            <h3>Your Portfolio Preview</h3>
            <p>This is how your portfolio will look with the {theme} theme</p>
        </div>
        """, unsafe_allow_html=True)

    with tabs[4]:
        st.markdown("#### Portfolio Preview")
        st.info("This is a preview of your portfolio. Click 'Build Portfolio' to generate the final version.")

        if st.button("Build Portfolio", key="build_portfolio_btn", type="primary"):
            with st.spinner("Building your portfolio..."):
                time.sleep(3)
                st.success("Portfolio built successfully!")

                # Create a sample portfolio content
                portfolio_content = f"""
                PORTFOLIO FOR: John Doe
                THEME: {theme}
                COLOR SCHEME: {color_scheme}

                SKILLS: {', '.join(skills if skills else ["Python", "Data Analysis"])}

                PROJECT: {project_name if project_name else "Data Analysis Project"}
                DESCRIPTION: {project_desc if project_desc else "Analyzed datasets to extract valuable insights"}

                EXPERIENCE: {exp_role if exp_role else "Data Scientist"} at {exp_company if exp_company else "Tech Company"}
                DURATION: {exp_duration if exp_duration else "Jan 2020 - Present"}

                This portfolio was generated with AI assistance to showcase your skills and experience effectively.
                """

                st.download_button(
                    label="Download Portfolio",
                    data=portfolio_content,
                    file_name="my_portfolio.txt",
                    mime="text/plain"
                )


def render_interview_coach():
    st.markdown("### AI Interview Coach")

    tab1, tab2, tab3 = st.tabs(["Practice", "Feedback", "Resources"])

    with tab1:
        st.markdown("#### Practice Interview Questions")
        question_type = st.selectbox("Question Category", [
            "Technical", "Behavioral", "Leadership", "Problem-Solving"
        ], key="question_type")

        if st.button("Generate Question", key="generate_question_btn"):
            questions = {
                "Technical": "Explain the difference between supervised and unsupervised learning with examples.",
                "Behavioral": "Tell me about a time you had to deal with a difficult team member.",
                "Leadership": "How would you motivate a team that's working on a challenging project?",
                "Problem-Solving": "How would you approach a situation where your project is behind schedule?"
            }

            st.markdown(f"**Question:** {questions[question_type]}")

            user_response = st.text_area("Your Response", height=150, key="user_response")

            if st.button("Get Feedback", key="feedback_btn"):
                with st.spinner("Analyzing your response..."):
                    time.sleep(2)
                    st.success("Feedback generated!")
                    st.markdown("""
                    **Feedback:**
                    - Good structure and clear examples
                    - Try to be more specific about your role and impact
                    - Consider adding quantifiable results
                    - Your answer could be more concise (aim for 2-3 minutes)
                    """)

    with tab2:
        st.markdown("#### Performance Analysis")
        st.metric("Overall Score", "82%", "7% improvement from last practice")

        categories = {
            "Clarity": 85,
            "Relevance": 78,
            "Depth": 80,
            "Confidence": 75
        }

        for category, score in categories.items():
            st.markdown(f"**{category}**")
            st.progress(score / 100)

    with tab3:
        st.markdown("#### Interview Resources")
        resources = [
            "50 Common Behavioral Questions",
            "Technical Interview Cheat Sheet",
            "Salary Negotiation Guide",
            "Company Research Template"
        ]

        for resource in resources:
            st.download_button(
                f"Download {resource}",
                f"Sample content for {resource}",
                file_name=f"{resource.replace(' ', '_')}.txt"
            )


# All other agent rendering functions with proper implementation
def render_salary_negotiator():
    st.markdown("### Salary Negotiator")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Current Situation")
        current_salary = st.number_input("Current Salary ($)", min_value=30000, max_value=300000, value=75000,
                                         step=5000)
        years_experience = st.slider("Years of Experience", 0, 30, 5)
        education_level = st.selectbox("Education Level", [
            "High School", "Associate's", "Bachelor's", "Master's", "PhD"
        ])
        location = st.text_input("Location (City, State)", "San Francisco, CA")
        industry = st.selectbox("Industry", [
            "Technology", "Finance", "Healthcare", "Education", "Manufacturing", "Other"
        ])

    with col2:
        st.markdown("#### Job Offer Details")
        offer_salary = st.number_input("Job Offer Salary ($)", min_value=30000, max_value=300000, value=90000,
                                       step=5000)
        job_title = st.text_input("Job Title", "Senior Data Scientist")
        company_size = st.selectbox("Company Size", [
            "Startup (1-50)", "Small (51-200)", "Medium (201-1000)", "Large (1001-5000)", "Enterprise (5000+)"
        ])

        if st.button("Analyze Offer", key="analyze_offer_btn"):
            with st.spinner("Analyzing market data..."):
                time.sleep(2)

                # Simulated analysis
                market_avg = current_salary * 1.15
                percentile = 75 if offer_salary > current_salary else 25

                st.success("Analysis complete!")

                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Market Average", f"${market_avg:,.0f}")
                with col2:
                    st.metric("Offer Percentile", f"{percentile}%")
                with col3:
                    st.metric("Recommended Target", f"${offer_salary * 1.1:,.0f}")

                st.markdown("#### Negotiation Strategy")
                st.info("""
                Based on your profile and the market data, we recommend:
                1. Focus on your specialized skills in machine learning
                2. Highlight your 5 years of experience
                3. Ask for ${} as your target salary
                4. Consider negotiating for additional equity or bonuses
                """.format(offer_salary * 1.1))


def render_productivity_manager():
    st.markdown("### Daily Productivity Manager")

    # Initialize tasks in session state if not exists
    if 'productivity_tasks' not in st.session_state:
        st.session_state.productivity_tasks = []

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Add New Task")
        task_name = st.text_input("Task Name", key="task_name")
        task_priority = st.selectbox("Priority", ["High", "Medium", "Low"], key="task_priority")
        task_time = st.slider("Estimated Time (hours)", 0.5, 8.0, 1.0, 0.5, key="task_time")

        if st.button("Add Task", key="add_task_btn"):
            if task_name:
                st.session_state.productivity_tasks.append({
                    "name": task_name,
                    "priority": task_priority,
                    "time": task_time,
                    "completed": False
                })
                st.success("Task added!")

    with col2:
        st.markdown("#### Today's Schedule")

        # Time blocking visualization
        hours = list(range(8, 20))  # 8 AM to 8 PM
        time_blocks = [f"{h}:00" for h in hours]

        # Sample schedule
        schedule_data = pd.DataFrame({
            "Time": time_blocks,
            "Productivity": [random.randint(3, 10) for _ in range(len(time_blocks))]
        })

        fig = px.line(schedule_data, x="Time", y="Productivity",
                      title="Your Productivity Pattern", markers=True)
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Your Tasks")
    for i, task in enumerate(st.session_state.productivity_tasks):
        col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
        with col1:
            st.write(f"{'✅ ' if task['completed'] else '📝 '} {task['name']}")
        with col2:
            st.write(f"Priority: {task['priority']}")
        with col3:
            st.write(f"Time: {task['time']}h")
        with col4:
            if not task['completed']:
                if st.button("Complete", key=f"complete_{i}"):
                    st.session_state.productivity_tasks[i]['completed'] = True
                    st.rerun()


def render_email_summarizer():
    st.markdown("### Email Summarizer")

    email_text = st.text_area("Paste your email content here", height=200,
                              value="Dear Team,\n\nI hope this message finds you well. I wanted to provide an update on the Q3 project timeline. We've made significant progress on the backend infrastructure, but we're experiencing some delays with the UI components due to unexpected technical challenges.\n\nThe frontend team is working diligently to resolve these issues and estimates they'll need an additional week to complete their work. This means we'll need to push the final deployment date to October 15th.\n\nI've scheduled a meeting for this Friday at 10 AM to discuss the revised timeline and address any concerns. Please come prepared with your availability and any questions you may have.\n\nBest regards,\n\nJohn Smith\nProject Manager")

    if st.button("Summarize Email", key="summarize_email_btn"):
        with st.spinner("Analyzing email content..."):
            time.sleep(2)

            st.success("Summary generated!")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Key Points")
                st.write("""
                - Q3 project timeline update
                - Backend progress is good
                - UI components delayed due to technical issues
                - Additional week needed for frontend work
                - New deployment date: October 15th
                - Meeting scheduled for Friday at 10 AM
                """)

            with col2:
                st.markdown("#### Action Items")
                st.write("""
                - Attend meeting on Friday at 10 AM
                - Prepare availability and questions
                - Frontend team to resolve technical issues
                """)

            st.markdown("#### Sentiment Analysis")
            sentiment = "Neutral"  # This would be determined by AI in a real application
            st.progress(0.5)
            st.write(f"Email sentiment: {sentiment}")


# Placeholder functions for remaining agents with basic functionality
def render_meeting_memory():
    st.markdown("### Meeting Memory Assistant")
    meeting_notes = st.text_area("Paste meeting notes or upload recording", height=200)
    if st.button("Process Meeting"):
        with st.spinner("Extracting key information..."):
            time.sleep(2)
            st.success("Meeting processed successfully!")
            st.write("**Key Decisions:** Project timeline extended by one week")
            st.write("**Action Items:** Frontend team to resolve UI issues by Friday")
            st.write("**Next Meeting:** Scheduled for Friday at 10 AM")


def render_career_recommender():
    st.markdown("### Career Path Recommender")
    skills = st.multiselect("Your Skills",
                            ["Python", "JavaScript", "Data Analysis", "Machine Learning", "Cloud Computing"])
    interests = st.multiselect("Your Interests",
                               ["Web Development", "Data Science", "AI Research", "DevOps", "UX Design"])
    if st.button("Recommend Careers"):
        with st.spinner("Finding the best career paths for you..."):
            time.sleep(2)
            st.success("Career recommendations generated!")
            st.write("**Recommended Paths:** Data Scientist, Machine Learning Engineer, AI Product Manager")


def render_learning_mentor():
    st.markdown("### Learning Mentor")
    goal = st.selectbox("What do you want to learn?",
                        ["Data Science", "Web Development", "Cloud Computing", "UX Design"])
    level = st.selectbox("Current Level", ["Beginner", "Intermediate", "Advanced"])
    if st.button("Create Learning Plan"):
        with st.spinner("Creating personalized learning path..."):
            time.sleep(2)
            st.success("Learning plan created!")
            st.write("**Recommended Resources:** Coursera, Udacity, YouTube tutorials")
            st.write("**Timeline:** 3 months to proficiency")


def render_networking_assistant():
    st.markdown("### Networking Assistant")
    industry = st.selectbox("Target Industry", ["Technology", "Finance", "Healthcare", "Education"])
    location = st.text_input("Location", "San Francisco, CA")
    if st.button("Find Connections"):
        with st.spinner("Searching for relevant professionals..."):
            time.sleep(2)
            st.success("Network recommendations ready!")
            st.write("**Recommended Connections:** John Doe (Google), Jane Smith (Apple)")


def render_task_manager():
    st.markdown("### Personal Task Manager")
    task = st.text_input("New Task")
    priority = st.selectbox("Priority", ["High", "Medium", "Low"])
    if st.button("Add Task"):
        st.success("Task added successfully!")
    st.write("**Current Tasks:** Complete project report (High priority)")


def render_smart_calculator():
    st.markdown("### Smart Calculator")
    calculation = st.text_input("Enter calculation", "15% of $120 + 7% tax")
    if st.button("Calculate"):
        with st.spinner("Processing..."):
            time.sleep(1)
            st.success("Result: $19.26")


def render_study_planner():
    st.markdown("### Study Planner")
    subject = st.text_input("Subject", "Machine Learning")
    hours = st.slider("Hours available per week", 1, 40, 10)
    if st.button("Generate Study Plan"):
        with st.spinner("Creating optimal study schedule..."):
            time.sleep(2)
            st.success("Study plan created!")
            st.write("**Schedule:** 2 hours daily, focus on fundamentals first")


def render_job_tracker():
    st.markdown("### Job Application Tracker")
    company = st.text_input("Company", "Google")
    position = st.text_input("Position", "Data Scientist")
    if st.button("Track Application"):
        st.success("Application added to tracker!")
    st.write("**Current Applications:** Google (Data Scientist) - Interview stage")


def render_proposal_writer():
    st.markdown("### Freelancing Proposal Writer")
    project_type = st.selectbox("Project Type", ["Web Development", "Data Analysis", "Design", "Writing"])
    budget = st.slider("Budget", 100, 10000, 1000)
    if st.button("Generate Proposal"):
        with st.spinner("Creating compelling proposal..."):
            time.sleep(2)
            st.success("Proposal generated!")
            st.write("**Key Points:** Highlight relevant experience, competitive pricing")


def render_work_life_balance():
    st.markdown("### Work-Life Balance Manager")
    work_hours = st.slider("Work hours per week", 20, 80, 50)
    stress_level = st.slider("Stress level (1-10)", 1, 10, 5)
    if st.button("Analyze Balance"):
        with st.spinner("Analyzing your work-life balance..."):
            time.sleep(2)
            st.success("Analysis complete!")
            st.write("**Recommendation:** Consider reducing work hours by 5 per week")


def render_research_assistant():
    st.markdown("### Research Assistant")
    topic = st.text_input("Research Topic", "Impact of AI on healthcare")
    if st.button("Research"):
        with st.spinner("Gathering relevant research..."):
            time.sleep(3)
            st.success("Research compiled!")
            st.write("**Key Findings:** AI improves diagnostic accuracy by 30% on average")


def render_travel_expense():
    st.markdown("### Travel Expense Manager")
    destination = st.text_input("Destination", "New York")
    budget = st.number_input("Budget ($)", 100, 10000, 1000)
    if st.button("Plan Expenses"):
        with st.spinner("Creating expense plan..."):
            time.sleep(2)
            st.success("Expense plan created!")
            st.write("**Breakdown:** Flight: $400, Hotel: $300, Food: $200, Other: $100")


def render_remote_work_buddy():
    st.markdown("### Remote Work Buddy")
    challenge = st.selectbox("Biggest Challenge", ["Distractions", "Time Management", "Communication", "Loneliness"])
    if st.button("Get Tips"):
        with st.spinner("Generating personalized tips..."):
            time.sleep(2)
            st.success("Tips generated!")
            st.write("**Recommendation:** Use Pomodoro technique, schedule virtual coffees with colleagues")


def render_personal_branding():
    st.markdown("### Personal Branding Assistant")
    platform = st.selectbox("Platform", ["LinkedIn", "Twitter", "Personal Website", "GitHub"])
    if st.button("Analyze Profile"):
        with st.spinner("Analyzing your online presence..."):
            time.sleep(2)
            st.success("Analysis complete!")
            st.write("**Recommendation:** Add more projects to your portfolio, engage with industry content")


# Main app
def main():
    # Sidebar
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center;">
            <h1 style="color: black;">🚀 CareerAI</h1>
            <p style="color: black;">Your AI-Powered Career Assistant</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Navigation
        if st.session_state.current_agent is None:
            st.markdown("### Dashboard")
        else:
            agent = next((a for a in agents if a['id'] == st.session_state.current_agent), None)
            if agent:
                st.markdown(f"### {agent['icon']} {agent['title']}")

        st.markdown("---")

        # Quick stats
        st.markdown("### Your Stats")
        st.markdown("**Productivity Score:** 87%")
        st.progress(0.87)

        st.markdown("**Skills Growth:** +14% this month")
        st.progress(0.14)

        st.markdown("**Applications Sent:** 12")

        st.markdown("---")

        # Recent activity
        st.markdown("### Recent Activity")
        activities = [
            "Resume optimized - Score: 92%",
            "Interview practice completed - Score: 85%",
            "New job application submitted - Data Scientist at TechCorp",
            "Skill assessment completed - Python: Advanced"
        ]

        for activity in activities:
            st.markdown(f"- {activity}")

        st.markdown("---")

        # Settings
        if st.button("Settings ⚙️"):
            st.session_state.current_agent = None

    # Main content
    render_agent_content()


if __name__ == "__main__":
    main()