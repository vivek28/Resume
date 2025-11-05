import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Vivekanandhan S - Resume",
    page_icon="💼",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 20px 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 30px;
    }
    .section-header {
        color: #667eea;
        border-bottom: 3px solid #667eea;
        padding-bottom: 10px;
        margin-top: 30px;
        margin-bottom: 20px;
    }
    .job-title {
        color: #764ba2;
        font-size: 1.2em;
        font-weight: bold;
    }
    .company {
        color: #667eea;
        font-size: 1.1em;
        font-weight: 600;
    }
    .tech-stack {
        background-color: #f0f2f6;
        padding: 5px 10px;
        border-radius: 5px;
        font-size: 0.9em;
        color: #555;
        font-style: italic;
    }
    .skill-badge {
        display: inline-block;
        background-color: #667eea;
        color: white;
        padding: 5px 15px;
        margin: 5px;
        border-radius: 20px;
        font-size: 0.9em;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="main-header">
        <h1>VIVEKANANDHAN S</h1>
        <h3>Business Intelligence & Data Engineer</h3>
        <p>📧 anandhan.vivek91@gmail.com | 📱 +91 9791074202 | 📍 Bangalore, India</p>
    </div>
""", unsafe_allow_html=True)

# Tab navigation
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Summary", "Skills", "Experience", "Education", "Key Achievements"])

# Professional Summary
with tab1:
    st.markdown('<h2 class="section-header">PROFESSIONAL SUMMARY</h2>', unsafe_allow_html=True)
    st.write("""
    Senior Business Intelligence & Data Engineer with 10+ years of experience designing scalable 
    data platforms and driving cross-functional data engineering initiatives for Fortune 500 companies. 
    Proven track record of building automated ETL pipelines, data warehouse solutions, and self-service 
    analytics tools that eliminate 80%+ manual effort while improving customer experience and operational 
    efficiency. Experienced in mentoring data engineers and analysts, providing technical guidance and 
    knowledge transfer to build team capabilities. Expert in architecting end-to-end data solutions using 
    AWS services, PySpark, workflow orchestration tools, and modern BI platforms. Skilled in processing 
    large-scale IoT device data, supporting analytics for machine learning models, and collaborating with 
    cross-functional stakeholders across Engineering, Product, Finance, and Operations.
    """)

# Technical Skills
with tab2:
    st.markdown('<h2 class="section-header">TECHNICAL SKILLS</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Data Engineering & Architecture**")
        skills = ["PySpark", "AWS Glue", "ETL Pipeline Development", "Data Warehouse Architecture", 
                  "Spark SQL", "IoT Data Processing"]
        for skill in skills:
            st.markdown(f'<span class="skill-badge">{skill}</span>', unsafe_allow_html=True)
        
        st.markdown("**Cloud & Data Platforms**")
        skills = ["AWS Redshift", "S3", "Athena", "IAM", "Lambda"]
        for skill in skills:
            st.markdown(f'<span class="skill-badge">{skill}</span>', unsafe_allow_html=True)
        
        st.markdown("**Workflow Orchestration**")
        st.markdown('<span class="skill-badge">Apache Airflow</span>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("**Analytics & Programming**")
        skills = ["SQL", "Python (Pandas)", "R", "SAS"]
        for skill in skills:
            st.markdown(f'<span class="skill-badge">{skill}</span>', unsafe_allow_html=True)
        
        st.markdown("**Visualization & BI**")
        skills = ["Tableau", "R Shiny"]
        for skill in skills:
            st.markdown(f'<span class="skill-badge">{skill}</span>', unsafe_allow_html=True)
        
        st.markdown("**Tools & Productivity**")
        skills = ["MS Excel (Advanced)", "Git"]
        for skill in skills:
            st.markdown(f'<span class="skill-badge">{skill}</span>', unsafe_allow_html=True)

# Professional Experience
with tab3:
    st.markdown('<h2 class="section-header">PROFESSIONAL EXPERIENCE</h2>', unsafe_allow_html=True)
    
    # Amazon
    st.markdown('<p class="job-title">Business Intelligence & Data Engineer</p>', unsafe_allow_html=True)
    st.markdown('<p class="company">Amazon | Bangalore, India | September 2017 - Present</p>', unsafe_allow_html=True)
    
    with st.expander("🔧 Product Analytics & IoT Data Engineering", expanded=True):
        st.markdown("""
        • Architected end-to-end data platform for Battery Life Expectancy reporting for Ring IoT devices 
        (20M+ devices), building scalable ETL workflows using PySpark and Airflow to process ~7TB of data daily, 
        eliminating 2-3% calculation variance and reducing analysis time by 70%
        
        *Tech Stack: PySpark, Apache Airflow, AWS Redshift, R Shiny*
        
        • Designed data architecture integrating 15+ IoT device metrics, implementing unified self-service 
        analytics tool enabling battery engineers to perform complex analyses and deliver timely projections 
        before product launches
        
        • Built automated metrics delivery system using AWS Lambda and Redshift to calculate and publish Alpha 
        trial metrics to Slack channels, enabling real-time visibility for 20+ cross-functional stakeholders
        
        *Tech Stack: AWS Lambda, Redshift, Slack API*
        
        • Mentored 1 Business Intelligence Engineer on ETL development best practices, data pipeline 
        optimization using PySpark and Airflow, and self-service tool design, improving team capability 
        and reducing ad-hoc data requests by 40%
        """)
    
    with st.expander("🤖 AI-Powered Automation & Pipeline Orchestration"):
        st.markdown("""
        • Pioneered adoption of AI agents and Amazon internal MCP (Model Context Protocol) servers to 
        automate data pipeline monitoring and incident management, reducing manual oversight effort by 60% 
        and improving pipeline reliability
        
        *Tech Stack: MCP Servers, AWS Lambda, Slack API, Airflow*
        
        • Engineered automated pipeline monitoring system using MCP servers to track weekly data pipeline 
        completion status and publish real-time updates to Slack channels, enabling proactive issue detection 
        and faster resolution for cross-functional teams
        
        • Developed intelligent ticket management automation leveraging MCP servers to monitor open data 
        pipeline issues, automatically re-trigger failed jobs, and update tickets upon successful completion, 
        reducing mean time to resolution (MTTR) by 40% and eliminating manual intervention for 80% of routine failures
        """)
    
    with st.expander("🔍 Search Marketing & SEO Data Architecture"):
        st.markdown("""
        • Architected and engineered automated experimentation pipelines to identify and de-index 10,000+ 
        Permanently Out-of-Stock ASINs from search engines, designing scalable data workflows that reduced 
        customer friction on unavailable products and improved overall search experience quality by 15%
        
        *Tech Stack: Spark SQL, AWS Redshift, R*
        
        • Developed Keyword Ranking SOP Tool using R Shiny enabling 20+ SEO Marketing Managers to analyze 
        Google Rankings impact post-algorithm updates, reducing deep-dive analysis time from 4 hours to 
        15 minutes per keyword investigation
        
        • Owned and led Non-Financials Weekly Business Review data pipeline generation for Search Marketing 
        Team (Free + Paid Search), collaborating with Program Managers to streamline the review process and 
        introduce 8 new performance metrics that improved strategic decision-making
        
        *Tech Stack: AWS Redshift, Excel*
        
        • Mentored 1 Data Engineer and 1 Business Analyst on SQL optimization, data analysis techniques, 
        and Tableau dashboard development, enabling them to independently handle complex reporting requirements 
        and reducing escalations to the data engineering team by 50%
        """)
    
    with st.expander("🌍 Cross-Border Analytics & Technical SEO Data Infrastructure"):
        st.markdown("""
        • Architected Cross Border Analysis framework and data warehouse enabling SEO Managers across 5+ 
        marketplaces to quantify and address traffic encroachment (visits to other Amazon domains), building 
        scalable ETL pipelines that identified $2M+ in potential revenue recovery opportunities
        
        *Tech Stack: AWS Redshift, Tableau*
        
        • Designed comprehensive Crawl Analysis data infrastructure tracking how Google crawls Amazon URLs 
        based on 15+ technical factors, empowering SEO Managers to optimize sitemap architecture and improve 
        crawl efficiency by 25%
        
        *Tech Stack: AWS Redshift, Tableau*
        """)
    
    with st.expander("🧠 Data Science & Machine Learning Support"):
        st.markdown("""
        • Partnered with Automated Marketing Data Science team to architect data pipelines supporting predictive 
        modeling for Benchmark Conversion Rates, designing ETL processes that prepared and transformed data for 
        ML model training, resulting in 20% improvement in Top 3 SERP rankings
        
        *Tech Stack: AWS Redshift, R*
        """)
    
    with st.expander("💼 Finance & Operations Analytics"):
        st.markdown("""
        • Automated Bad Debt Business Level reporting by migrating Excel-based workflows to Tableau and 
        building ETL pipelines in Redshift, eliminating 8-10 hours of manual work monthly (100+ hours annually)
        
        *Tech Stack: AWS Redshift, Tableau*
        """)
    
    st.markdown("---")
    
    # SCIO Health Analytics
    st.markdown('<p class="job-title">Healthcare Data Analyst</p>', unsafe_allow_html=True)
    st.markdown('<p class="company">SCIO Health Analytics | Chennai, India | September 2016 - September 2017</p>', unsafe_allow_html=True)
    st.markdown("""
    • Led automation of Daily Input File QC process for 10+ healthcare clients, implementing validation 
    scripts and ETL workflows that reduced manual quality control effort by 75% and decreased data errors by 40%
    
    *Tech Stack: SQL, Python, Excel*
    """)
    
    st.markdown("---")
    
    # Maersk
    st.markdown('<p class="job-title">Senior Analyst</p>', unsafe_allow_html=True)
    st.markdown('<p class="company">Maersk Global Service Center | Chennai, India | August 2015 - August 2016</p>', unsafe_allow_html=True)
    st.markdown("""
    • Automated Daily Account Receivables reporting for Finance team, building ETL workflows that reduced 
    report generation time from 3 hours to 15 minutes and enabled timely resource allocation across 15+ regions
    
    *Tech Stack: SQL, Excel, VBA*
    """)
    
    st.markdown("---")
    
    # Mu Sigma
    st.markdown('<p class="job-title">Business Analyst</p>', unsafe_allow_html=True)
    st.markdown('<p class="company">Mu Sigma | Bangalore, India | October 2012 - August 2015</p>', unsafe_allow_html=True)
    st.markdown("""
    • Led policy-driven analytics project for a leading professional networking platform, conducting A/B 
    testing and cohort analysis on 2M+ user base to redesign profile visibility rules, resulting in 18% 
    increase in premium subscription conversions
    
    *Tech Stack: SQL, SAS, Excel*
    
    • Analyzed cannibalization effects of new product launch for leading IT solutions provider, quantifying 
    impact on legacy product sales and identifying 200+ ideal customer profiles for targeted campaigns
    
    *Tech Stack: SAS, SQL, Excel*
    """)

# Education
with tab4:
    st.markdown('<h2 class="section-header">EDUCATION</h2>', unsafe_allow_html=True)
    st.markdown("""
    **Bachelor of Engineering in Electronics & Instrumentation Engineering**  
    Madras Institute of Technology, Anna University  
    Chennai, India | 2008 - 2012
    """)

# Key Achievements
with tab5:
    st.markdown('<h2 class="section-header">KEY ACHIEVEMENTS</h2>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="Data Platform Leadership",
            value="10+ Projects",
            delta="Processing large-scale data"
        )
        st.write("Architected and led data engineering projects with optimized AWS Redshift data warehouse design and ETL pipeline optimization. Mentored 3 data engineers and analysts.")
    
    with col2:
        st.metric(
            label="Cross-Functional Impact",
            value="50+ Stakeholders",
            delta="Across multiple teams"
        )
        st.write("Led data engineering initiatives supporting stakeholders across SEO, Marketing, Finance, and Operations teams with end-to-end data solutions.")
    
    with col3:
        st.metric(
            label="Automation & Efficiency",
            value="500+ Hours",
            delta="Saved annually"
        )
        st.write("Eliminated manual analytical work through pipeline automation, self-service tool development, and modern data platform architecture.")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>Built with Streamlit | Last Updated: November 2025</p>
    </div>
""", unsafe_allow_html=True)