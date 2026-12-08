import json
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from datetime import datetime
from zoneinfo import ZoneInfo
from html import escape
from urllib.parse import urlparse

from workflow import research_workflow


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="AgentResearch AI",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --background: #0B1120;
    --surface: #162033;
    --surface-light: #1E293B;
    --border: #263449;
    --primary: #38BDF8;
    --secondary: #818CF8;
    --success: #10B981;
    --warning: #F59E0B;
    --text: #F1F5F9;
    --muted: #94A3B8;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: radial-gradient(
        ellipse at top right,
        #132544 0%,
        #0B1120 45%,
        #0B1120 100%
    );
}

.block-container {
    max-width: 1550px;
    padding: 2.5rem 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}


/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #101827;
    border-right: 1px solid #263449;
}

.brand-logo {
    width: 54px;
    height: 54px;
    border-radius: 15px;
    background: linear-gradient(
        135deg, #2563EB, #0891B2
    );
    color: #FFFFFF;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 28px;
    font-weight: 800;
    box-shadow: 0 6px 25px #2563EB35;
    margin-bottom: 16px;
}

.brand-name {
    color: #F1F5F9;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand-subtitle {
    color: #94A3B8;
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 1.6px;
    margin-top: 7px;
    margin-bottom: 30px;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 7px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 13px 12px;
    border-radius: 10px;
    font-size: 14px;
    transition: background 0.2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #1E293B;
}

.sidebar-heading {
    color: #64748B;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
    margin-bottom: 14px;
}


/* HERO BANNER */

.hero {
    position: relative;
    overflow: hidden;
    border-radius: 26px;
    padding: 45px;
    background: linear-gradient(
        115deg,
        #172554 0%,
        #1D4ED8 55%,
        #0E7490 100%
    );
    border: 1px solid #3B82F650;
    box-shadow: 0 15px 45px #00000025;
    margin-bottom: 26px;
}

.hero::before {
    content: "";
    position: absolute;
    width: 360px;
    height: 360px;
    border: 60px solid #FFFFFF09;
    border-radius: 50%;
    top: -140px;
    right: -90px;
    pointer-events: none;
}

.hero::after {
    content: "";
    position: absolute;
    width: 180px;
    height: 180px;
    border: 1px solid #FFFFFF25;
    border-radius: 50%;
    bottom: -100px;
    right: 160px;
    pointer-events: none;
}

.hero-label {
    display: inline-block;
    padding: 7px 14px;
    background: #FFFFFF15;
    border: 1px solid #FFFFFF25;
    border-radius: 30px;
    color: #E0F2FE;
    font-size: 10px;
    letter-spacing: 1.8px;
    font-weight: 700;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 45px;
    font-weight: 800;
    letter-spacing: -1.8px;
    line-height: 1.2;
    margin: 22px 0 14px;
}

.hero p {
    color: #DBEAFE;
    font-size: 15px;
    max-width: 690px;
    line-height: 1.9;
    margin-bottom: 0;
}


/* TYPOGRAPHY */

h1, h2, h3, h4 {
    color: #F1F5F9;
    letter-spacing: -0.5px;
}

.eyebrow {
    color: #38BDF8;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.page-title {
    color: #F1F5F9;
    font-size: 36px;
    font-weight: 800;
    letter-spacing: -1.3px;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    color: #F1F5F9;
    margin-top: 28px;
    margin-bottom: 6px;
}

.section-description {
    font-size: 14px;
    color: #94A3B8;
    line-height: 1.7;
    margin-bottom: 23px;
}


/* METRIC CARDS */

.metric-card {
    background: linear-gradient(
        145deg, #162033, #111B2D
    );
    border: 1px solid #263449;
    border-radius: 18px;
    padding: 23px;
    min-height: 155px;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, border-color 0.2s;
}

.metric-card:hover {
    transform: translateY(-3px);
    border-color: #38BDF870;
}

.metric-accent {
    height: 3px;
    width: 100%;
    position: absolute;
    top: 0;
    left: 0;
}

.metric-label {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.8px;
}

.metric-value {
    font-size: 39px;
    font-weight: 800;
    letter-spacing: -1.7px;
    margin: 12px 0 5px;
}

.metric-description {
    color: #94A3B8;
    font-size: 12px;
    line-height: 1.5;
}


/* FEATURE CARDS */

.feature-card {
    background: #162033;
    border: 1px solid #263449;
    border-radius: 18px;
    padding: 24px;
    min-height: 225px;
    transition: border-color 0.2s;
}

.feature-card:hover {
    border-color: #38BDF870;
}

.feature-number {
    color: #38BDF8;
    background: #38BDF812;
    border: 1px solid #38BDF825;
    padding: 8px 13px;
    border-radius: 8px;
    display: inline-block;
    font-weight: 700;
    font-size: 12px;
}

.feature-card h3 {
    color: #F1F5F9;
    font-size: 18px;
    font-weight: 700;
    margin-top: 19px;
    margin-bottom: 8px;
}

.feature-card p {
    color: #94A3B8;
    font-size: 13px;
    line-height: 1.8;
}


/* INPUTS */

.stTextArea textarea,
.stTextInput input {
    background: #0F172A;
    color: #F1F5F9;
    border: 1px solid #334155;
    border-radius: 11px;
    font-size: 14px;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: #38BDF8;
    box-shadow: 0 0 0 3px #38BDF812;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #64748B;
}

[data-baseweb="select"] > div {
    background: #0F172A;
    border-color: #334155;
    border-radius: 10px;
}


/* BUTTONS */

.stButton > button,
.stDownloadButton > button {
    min-height: 46px;
    border-radius: 10px;
    font-weight: 650;
    transition: all 0.2s ease;
}

.stButton > button[kind="primary"] {
    color: #FFFFFF;
    background: linear-gradient(
        100deg, #2563EB, #0891B2
    );
    border: 1px solid #38BDF840;
    box-shadow: 0 5px 18px #2563EB25;
}

.stButton > button[kind="primary"]:hover {
    color: #FFFFFF;
    background: linear-gradient(
        100deg, #1D4ED8, #0E7490
    );
    transform: translateY(-1px);
}

.stButton > button[kind="secondary"],
.stDownloadButton > button {
    background: #162033;
    color: #E2E8F0;
    border: 1px solid #334155;
}

.stButton > button[kind="secondary"]:hover,
.stDownloadButton > button:hover {
    border-color: #38BDF8;
    color: #38BDF8;
}


/* CONTAINERS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #162033;
    border-radius: 17px;
    border-color: #263449;
}

[data-testid="stMetric"] {
    background: #111B2D;
    border: 1px solid #263449;
    padding: 17px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}


/* TABS */

.stTabs [data-baseweb="tab-list"] {
    background: #111B2D;
    border: 1px solid #263449;
    border-radius: 12px;
    padding: 9px;
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #94A3B8;
    font-size: 13px;
    font-weight: 600;
    min-height: 42px;
}

.stTabs [aria-selected="true"] {
    color: #38BDF8;
}


/* SOURCE COMPONENTS */

.source-label {
    display: inline-block;
    color: #38BDF8;
    background: #38BDF810;
    border: 1px solid #38BDF825;
    border-radius: 7px;
    padding: 6px 10px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 12px;
}


/* WORKSPACE STATUS */

.workspace-panel {
    background: linear-gradient(
        145deg, #162033, #111B2D
    );
    padding: 17px;
    border: 1px solid #263449;
    border-radius: 13px;
    color: #CBD5E1;
    font-size: 12px;
    line-height: 1.9;
}

.status-dot {
    background: #10B981;
    width: 8px;
    height: 8px;
    display: inline-block;
    border-radius: 50%;
    margin-right: 8px;
}


/* FOOTER */

.footer-text {
    text-align: center;
    color: #64748B;
    padding: 20px;
    font-size: 11px;
    letter-spacing: 0.4px;
}


/* RESPONSIVE DESIGN */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 25px;
    }

    .hero h1 {
        font-size: 30px;
    }

    .page-title {
        font-size: 28px;
    }

    .metric-value {
        font-size: 30px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# SESSION STATE
# ==========================================================

defaults = {
    "navigation": "Overview",
    "research_result": None,
    "research_history": [],
    "result_category": None
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================================
# REUSABLE UI COMPONENTS
# ==========================================================

def navigate(page):

    st.session_state.navigation = page


def section(title, description=""):

    st.markdown(
        f'<div class="section-title">'
        f'{escape(title)}</div>',
        unsafe_allow_html=True
    )

    if description:

        st.markdown(
            f'<div class="section-description">'
            f'{escape(description)}</div>',
            unsafe_allow_html=True
        )


def page_header(label, title, description):

    st.markdown(
        f"""
        <div class="eyebrow">{escape(label)}</div>
        <div class="page-title">{escape(title)}</div>
        <div class="section-description">
            {escape(description)}
        </div>
        """,
        unsafe_allow_html=True
    )


def metric_card(label, value, description, color):

    st.markdown(
        f"""
        <div class="metric-card">

            <div class="metric-accent"
                 style="background:{color}">
            </div>

            <div class="metric-label">
                {escape(str(label))}
            </div>

            <div class="metric-value"
                 style="color:{color}">
                {escape(str(value))}
            </div>

            <div class="metric-description">
                {escape(description)}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


def feature_card(number, title, description):

    st.markdown(
        f"""
        <div class="feature-card">

            <div class="feature-number">
                {escape(str(number))}
            </div>

            <h3>{escape(title)}</h3>

            <p>{escape(description)}</p>

        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("""
    <div class="brand-logo">R</div>

    <div class="brand-name">
        AgentResearch
        <span style="color:#38BDF8">AI</span>
    </div>

    <div class="brand-subtitle">
        RESEARCH INTELLIGENCE
    </div>

    <div class="sidebar-heading">
        MAIN WORKSPACE
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(

        "Navigation",

        [
            "Overview",
            "Research Studio",
            "Job Intelligence",
            "Research History",
            "About Platform"
        ],

        key="navigation",

        label_visibility="collapsed"

    )

    st.divider()

    st.markdown("""
    <div class="sidebar-heading">
        RESEARCH ENGINE
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="workspace-panel">

            <span class="status-dot"></span>
            <strong>Multi-Agent Workspace</strong>

            <br><br>

            Architecture: LangGraph<br>

            Research stages: 04<br>

            Completed sessions:
            {len(st.session_state.research_history)}

        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    current_date = datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%d %B %Y")

    st.caption(current_date)

    st.caption(
        "Enterprise Research Platform"
    )

    st.caption("Version 1.0")


# ==========================================================
# RESEARCH WORKFLOW EXECUTION
# ==========================================================

def execute_research(
    topic,
    max_results,
    timelimit,
    category
):

    if not topic.strip():

        st.warning("Enter a research topic.")

        return

    st.session_state.research_result = None
    st.session_state.result_category = None

    node_labels = {

        "planner":
            "Research Planning Agent",

        "researcher":
            "Web Research Agent",

        "analyst":
            "Research Analysis Agent",

        "report_writer":
            "Report Generation Agent"

    }

    initial_state = {

        "topic": topic,

        "max_results": max_results,

        "timelimit": timelimit,

        "status": "Running"

    }

    final_state = dict(initial_state)

    completed_nodes = set()

    progress = st.progress(
        0,
        text="Initializing research engine"
    )

    with st.status(
        "Research workflow in progress",
        expanded=True
    ) as status:

        try:

            st.write(
                "Initializing LangGraph orchestration."
            )

            for event in research_workflow.stream(

                initial_state,

                stream_mode="updates"

            ):

                for node, update in event.items():

                    if isinstance(update, dict):

                        final_state.update(update)

                    if node in node_labels:

                        completed_nodes.add(node)

                        st.write(
                            f"{node_labels[node]} — Completed"
                        )

                        progress.progress(

                            min(
                                len(completed_nodes) / 4,
                                1.0
                            ),

                            text=(
                                f"{len(completed_nodes)} "
                                "of 4 research stages completed"
                            )

                        )

            if not final_state.get("report"):

                raise ValueError(
                    "No research report was generated."
                )

            final_state["status"] = "Completed"

            st.session_state.research_result = final_state

            st.session_state.result_category = category

            st.session_state.research_history.append({

                "topic": topic,

                "category": category,

                "date": datetime.now(
                    ZoneInfo("Asia/Kolkata")
                ).strftime("%d %b %Y, %H:%M"),

                "result": final_state

            })

            progress.progress(
                100,
                text="Research completed"
            )

            status.update(

                label="Research completed successfully",

                state="complete",

                expanded=False

            )

            st.success(
                "Your research intelligence report is ready."
            )

        except Exception as error:

            status.update(

                label="Research execution failed",

                state="error"

            )

            st.error(
                "Unable to complete the research workflow."
            )

            st.caption(
                f"Error category: {type(error).__name__}"
            )

            st.info(
                "Check your Azure OpenAI configuration, "
                "internet connection and web search availability."
            )


# ==========================================================
# DATA PROCESSING
# ==========================================================

def source_dataframe(sources):

    rows = []

    for source in sources:

        rows.append({

            "Source ID":
                source.get("source_id", ""),

            "Title":
                source.get("title", ""),

            "Domain":
                urlparse(
                    source.get("url", "")
                ).netloc,

            "URL":
                source.get("url", ""),

            "Description":
                source.get("description", ""),

            "Search Query":
                source.get("query", ""),

            "Retrieved Date":
                source.get("retrieved_date", "")

        })

    return pd.DataFrame(rows)


# ==========================================================
# ANALYTICS CHART
# ==========================================================

def source_chart(sources):

    domains = [

        urlparse(
            source.get("url", "")
        ).netloc

        for source in sources

    ]

    domains = [

        domain for domain in domains

        if domain

    ]

    counts = pd.Series(

        domains,

        dtype="object"

    ).value_counts().head(10)

    palette = [

        "#38BDF8",

        "#818CF8",

        "#10B981",

        "#2563EB",

        "#F59E0B",

        "#22D3EE",

        "#A78BFA",

        "#34D399",

        "#60A5FA",

        "#FBBF24"

    ]

    fig = go.Figure(

        go.Bar(

            x=counts.values,

            y=counts.index.tolist(),

            orientation="h",

            marker=dict(

                color=palette[:len(counts)],

                line=dict(width=0)

            ),

            text=counts.values,

            textposition="auto",

            hovertemplate=(
                "%{y}<br>"
                "Sources: %{x}<extra></extra>"
            )

        )

    )

    fig.update_layout(

        height=380,

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(

            family="Inter",

            color="#CBD5E1",

            size=12

        ),

        xaxis=dict(

            title="Number of sources",

            gridcolor="#263449",

            dtick=1,

            zeroline=False

        ),

        yaxis=dict(

            autorange="reversed",

            automargin=True

        ),

        margin=dict(

            l=20,

            r=20,

            t=20,

            b=20

        )

    )

    return fig


# ==========================================================
# RESEARCH RESULTS
# ==========================================================

def display_results(result):

    sources = result.get("sources", [])

    queries = result.get("queries", [])

    report = result.get("report", "")

    domains = {

        urlparse(
            source.get("url", "")
        ).netloc

        for source in sources

        if source.get("url")

    }

    section(

        "Research Intelligence Report",

        "Explore generated insights, retrieved evidence "
        "and research performance."

    )

    a, b, c, d = st.columns(4)

    with a:

        metric_card(

            "RESEARCH STAGES",

            "04",

            "Completed workflow stages",

            "#38BDF8"

        )

    with b:

        metric_card(

            "SEARCH QUERIES",

            len(queries),

            "AI-generated searches",

            "#818CF8"

        )

    with c:

        metric_card(

            "RETRIEVED SOURCES",

            len(sources),

            "Collected research evidence",

            "#10B981"

        )

    with d:

        metric_card(

            "UNIQUE DOMAINS",

            len(domains),

            "Source diversity",

            "#F59E0B"

        )

    st.write("")

    with st.container(border=True):

        st.markdown("#### Research Objective")

        st.write(
            result.get("objective", "")
        )

    tabs = st.tabs([

        "Research Report",

        "Source Library",

        "Research Plan",

        "Analytics",

        "Export Reports"

    ])

    # REPORT

    with tabs[0]:

        with st.container(border=True):

            st.markdown(

                report,

                unsafe_allow_html=False

            )

    # SOURCES

    with tabs[1]:

        st.caption(
            "Retrieved search results require independent verification."
        )

        search_filter = st.text_input(

            "Filter research sources",

            placeholder="Search by title or domain..."

        ).strip().lower()

        filtered_sources = [

            source for source in sources

            if (

                not search_filter

                or search_filter in str(
                    source.get("title", "")
                ).lower()

                or search_filter in str(
                    source.get("url", "")
                ).lower()

            )

        ]

        st.caption(

            f"Displaying {len(filtered_sources)} "
            f"of {len(sources)} sources"

        )

        for index, source in enumerate(
            filtered_sources, 1
        ):

            with st.container(border=True):

                source_id = source.get(
                    "source_id",
                    f"S{index}"
                )

                st.markdown(

                    f'<div class="source-label">'
                    f'{escape(str(source_id))}'
                    f'</div>',

                    unsafe_allow_html=True

                )

                st.text(

                    source.get(
                        "title",
                        "Untitled Source"
                    )

                )

                st.write(

                    source.get(
                        "description",
                        ""
                    )

                )

                url = source.get("url", "")

                parsed_url = urlparse(url)

                st.caption(
                    parsed_url.netloc
                )

                if (

                    parsed_url.scheme in (
                        "http", "https"
                    )

                    and parsed_url.netloc

                ):

                    st.link_button(

                        "Open Original Source",

                        url

                    )

                st.caption(

                    f"Retrieved: "
                    f"{source.get('retrieved_date', 'Unknown')}"

                )

        if not filtered_sources:

            st.info("No matching sources found.")

    # RESEARCH PLAN

    with tabs[2]:

        with st.container(border=True):

            st.markdown("### Generated Research Queries")

            for index, query in enumerate(
                queries, 1
            ):

                st.markdown(
                    f"**Query {index:02d}**"
                )

                st.write(query)

                st.divider()

            st.markdown("### Analyst Findings")

            st.write(
                result.get("analysis", "")
            )

    # ANALYTICS

    with tabs[3]:

        with st.container(border=True):

            st.markdown("### Source Distribution")

            st.caption(
                "Distribution of retrieved research "
                "results across websites."
            )

            if sources:

                st.plotly_chart(

                    source_chart(sources),

                    use_container_width=True,

                    config={
                        "displayModeBar": False
                    }

                )

                st.dataframe(

                    source_dataframe(sources),

                    use_container_width=True,

                    hide_index=True,

                    column_config={

                        "URL":
                            st.column_config.LinkColumn(
                                "Source URL"
                            )

                    }

                )

            else:

                st.info("No source data available.")

    # EXPORT

    with tabs[4]:

        with st.container(border=True):

            st.markdown("### Export Intelligence Report")

            st.write(

                "Download your research findings for "
                "documentation and future analysis."

            )

            a, b, c = st.columns(3)

            with a:

                st.download_button(

                    "Markdown Report",

                    data=report,

                    file_name=(
                        "AgentResearch_Report.md"
                    ),

                    mime="text/markdown",

                    use_container_width=True

                )

            with b:

                st.download_button(

                    "JSON Research Data",

                    data=json.dumps(

                        result,

                        indent=4,

                        ensure_ascii=False

                    ),

                    file_name=(
                        "AgentResearch_Data.json"
                    ),

                    mime="application/json",

                    use_container_width=True

                )

            with c:

                st.download_button(

                    "CSV Source Library",

                    data=source_dataframe(
                        sources
                    ).to_csv(
                        index=False
                    ).encode("utf-8-sig"),

                    file_name=(
                        "AgentResearch_Sources.csv"
                    ),

                    mime="text/csv",

                    use_container_width=True

                )

    st.caption(

        "AI-generated findings may contain inaccuracies. "
        "Verify important information using original sources."

    )


# ==========================================================
# OVERVIEW PAGE
# ==========================================================

if page == "Overview":

    st.markdown("""
    <div class="hero">

        <div class="hero-label">
            NEXT-GENERATION RESEARCH INTELLIGENCE
        </div>

        <h1>
            Intelligence beyond search.
        </h1>

        <p>
            Transform complex questions into structured
            intelligence through coordinated AI agents,
            live web research and evidence-based analysis.
            One workspace. Multiple agents. Actionable insights.
        </p>

    </div>
    """, unsafe_allow_html=True)

    a, b = st.columns(2)

    with a:

        st.button(

            "Launch Research Studio",

            type="primary",

            use_container_width=True,

            on_click=navigate,

            args=("Research Studio",)

        )

    with b:

        st.button(

            "Explore Job Intelligence",

            use_container_width=True,

            on_click=navigate,

            args=("Job Intelligence",)

        )

    section(

        "Workspace Intelligence",

        "Monitor your research activity and agent performance."

    )

    history = st.session_state.research_history

    total_sources = sum(

        len(
            item["result"].get("sources", [])
        )

        for item in history

    )

    total_queries = sum(

        len(
            item["result"].get("queries", [])
        )

        for item in history

    )

    a, b, c, d = st.columns(4)

    with a:

        metric_card(

            "RESEARCH SESSIONS",

            len(history),

            "Completed research workflows",

            "#38BDF8"

        )

    with b:

        metric_card(

            "SOURCES RETRIEVED",

            total_sources,

            "Total research evidence",

            "#818CF8"

        )

    with c:

        metric_card(

            "SEARCH QUERIES",

            total_queries,

            "Intelligent search operations",

            "#10B981"

        )

    with d:

        metric_card(

            "AGENT STAGES",

            "04",

            "Specialized intelligence modules",

            "#F59E0B"

        )

    section(

        "Multi-Agent Intelligence",

        "Specialized research agents coordinated through LangGraph."

    )

    agents = [

        (

            "01",

            "Planning Agent",

            "Analyzes your research objective and creates "
            "targeted search strategies."

        ),

        (

            "02",

            "Research Agent",

            "Retrieves relevant information from external "
            "web search services."

        ),

        (

            "03",

            "Analysis Agent",

            "Processes evidence, identifies key findings "
            "and highlights research limitations."

        ),

        (

            "04",

            "Report Agent",

            "Converts research findings into structured "
            "intelligence reports."

        )

    ]

    columns = st.columns(4)

    for column, agent in zip(
        columns, agents
    ):

        with column:

            feature_card(*agent)

    section(

        "Recent Intelligence",

        "Your latest generated research report."

    )

    if st.session_state.research_result:

        display_results(

            st.session_state.research_result

        )

    else:

        with st.container(border=True):

            st.markdown("### Your workspace is ready")

            st.write(

                "Launch your first research workflow "
                "to generate actionable intelligence."

            )

            st.button(

                "Create Research Report",

                type="primary",

                on_click=navigate,

                args=("Research Studio",)

            )


# ==========================================================
# RESEARCH STUDIO
# ==========================================================

elif page == "Research Studio":

    page_header(

        "RESEARCH WORKSPACE",

        "Research Studio",

        "Discover information, analyze evidence and "
        "generate professional research reports."

    )

    with st.container(border=True):

        st.markdown("### Research Configuration")

        topic = st.text_area(

            "Research Topic",

            height=190,

            placeholder=(

                "Enter a topic, business problem or "
                "research question..."

            )

        )

        a, b, c = st.columns(3)

        with a:

            category = st.selectbox(

                "Research Category",

                [

                    "General Research",

                    "Artificial Intelligence",

                    "Technology",

                    "Market Research",

                    "Business Intelligence",

                    "Career Research",

                    "Education"

                ]

            )

        with b:

            depth = st.selectbox(

                "Research Depth",

                [

                    "Quick Research",

                    "Standard Research",

                    "Deep Research"

                ],

                index=1

            )

        with c:

            period = st.selectbox(

                "Search Period",

                [

                    "Any Time",

                    "Today",

                    "Last 7 Days",

                    "Last 30 Days",

                    "Last Year"

                ]

            )

        depths = {

            "Quick Research": 3,

            "Standard Research": 5,

            "Deep Research": 8

        }

        periods = {

            "Any Time": None,

            "Today": "d",

            "Last 7 Days": "w",

            "Last 30 Days": "m",

            "Last Year": "y"

        }

        st.caption(

            "Research depth controls the maximum "
            "number of retrieved results per search query."

        )

        consent = st.checkbox(

            "I consent to processing research queries "
            "using external AI and search services.",

            key="research_consent"

        )

        if st.button(

            "Execute Research Workflow",

            type="primary",

            use_container_width=True

        ):

            if not topic.strip():

                st.warning(
                    "Enter a research topic."
                )

            elif not consent:

                st.warning(
                    "Confirm data processing consent."
                )

            else:

                research_topic = (

                    f"Category: {category}\n"

                    f"Research topic: {topic}\n"

                    f"Requested period: {period}"

                )

                execute_research(

                    topic=research_topic,

                    max_results=depths[depth],

                    timelimit=periods[period],

                    category="research"

                )

    if (

        st.session_state.research_result

        and st.session_state.result_category == "research"

    ):

        display_results(

            st.session_state.research_result

        )


# ==========================================================
# JOB INTELLIGENCE PAGE
# ==========================================================

elif page == "Job Intelligence":

    page_header(

        "CAREER INTELLIGENCE",

        "AI Job Discovery",

        "Discover relevant AI engineering career "
        "opportunities through intelligent web research."

    )

    with st.container(border=True):

        st.markdown("### Opportunity Preferences")

        roles = st.multiselect(

            "Target Job Roles",

            [

                "Agentic AI Engineer",

                "Generative AI Engineer",

                "AI Automation Engineer",

                "RAG Developer",

                "AI Engineer",

                "LLM Engineer",

                "AI Agent Developer",

                "Azure AI Developer",

                "n8n Automation Developer",

                "Prompt Engineer"

            ],

            default=[

                "Agentic AI Engineer",

                "Generative AI Engineer",

                "AI Automation Engineer",

                "RAG Developer"

            ]

        )

        a, b = st.columns(2)

        with a:

            location = st.selectbox(

                "Preferred Location",

                [

                    "All India",

                    "Remote India",

                    "Hyderabad",

                    "Bengaluru",

                    "Chennai",

                    "Pune",

                    "Mumbai",

                    "Delhi NCR"

                ]

            )

            experience = st.selectbox(

                "Experience Level",

                [

                    "Fresher / 0-1 Year",

                    "0-2 Years",

                    "0-3 Years"

                ],

                index=1

            )

        with b:

            work_mode = st.selectbox(

                "Work Mode",

                [

                    "All Work Modes",

                    "Remote",

                    "Hybrid",

                    "On-site"

                ]

            )

            posting_period = st.selectbox(

                "Posting Period",

                [

                    "Today",

                    "Last 7 Days",

                    "Last 30 Days"

                ],

                index=1

            )

        salary = st.text_input(

            "Preferred Annual Salary",

            value="6-10 LPA"

        )

        st.caption(

            "Opportunities with undisclosed salaries "
            "may also appear in the research results."

        )

        st.info(

            "Job discovery retrieves indexed search results. "
            "Confirm eligibility, posting dates and application "
            "status directly on employer websites."

        )

        consent = st.checkbox(

            "I consent to using external services "
            "to process these job search preferences.",

            key="job_consent"

        )

        if st.button(

            "Discover AI Opportunities",

            type="primary",

            use_container_width=True

        ):

            if not roles:

                st.warning(
                    "Select at least one job role."
                )

            elif not consent:

                st.warning(
                    "Confirm data processing consent."
                )

            else:

                today = datetime.now(

                    ZoneInfo("Asia/Kolkata")

                ).strftime("%Y-%m-%d")

                topic = f"""
                Research recent AI engineering job openings.

                Current date: {today}

                Target roles: {', '.join(roles)}

                Location: {location}

                Experience: {experience}

                Work mode: {work_mode}

                Preferred salary: {salary}

                Posting period: {posting_period}

                Search publicly indexed company career pages,
                LinkedIn, Naukri, Indeed, Foundit, Wellfound
                and startup hiring websites.

                Prioritize fresher-friendly job openings.

                For every opportunity include:

                Company name
                Job title
                Experience requirement
                Location
                Work mode
                Salary if available
                Posting date if supported
                Required skills
                Original source link

                Remove duplicate job listings.

                Do not invent vacancies or application links.

                Mark unsupported information as unverified.

                Separate individual job listings from
                general job search result pages.

                Present the findings in a structured table.

                Include recommended application priorities.
                """

                periods = {

                    "Today": "d",

                    "Last 7 Days": "w",

                    "Last 30 Days": "m"

                }

                execute_research(

                    topic=topic,

                    max_results=8,

                    timelimit=periods[posting_period],

                    category="jobs"

                )

    if (

        st.session_state.research_result

        and st.session_state.result_category == "jobs"

    ):

        display_results(

            st.session_state.research_result

        )


# ==========================================================
# RESEARCH HISTORY
# ==========================================================

elif page == "Research History":

    page_header(

        "WORKSPACE ACTIVITY",

        "Research History",

        "Access, review and export previous intelligence reports."

    )

    history = st.session_state.research_history

    if not history:

        with st.container(border=True):

            st.markdown("### No research sessions")

            st.write(

                "Your completed research workflows "
                "will appear here."

            )

            st.button(

                "Start New Research",

                type="primary",

                on_click=navigate,

                args=("Research Studio",)

            )

    else:

        for index, item in enumerate(
            reversed(history)
        ):

            with st.container(border=True):

                a, b = st.columns([4, 1])

                with a:

                    st.markdown(

                        f"**Research Session "
                        f"{len(history) - index:02d}**"

                    )

                    st.write(
                        item["topic"][:180]
                    )

                    st.caption(item["date"])

                with b:

                    st.metric(

                        "Sources",

                        len(

                            item["result"].get(
                                "sources", []
                            )

                        )

                    )

                with st.expander(
                    "View Research Report"
                ):

                    st.markdown(

                        item["result"].get(
                            "report", ""
                        ),

                        unsafe_allow_html=False

                    )

                st.download_button(

                    "Download Report",

                    data=item["result"].get(
                        "report", ""
                    ),

                    file_name=(
                        f"research_{index + 1}.md"
                    ),

                    key=f"history_{index}",

                    mime="text/markdown"

                )

        st.divider()

        if st.button("Clear Research History"):

            st.session_state.research_history = []

            st.session_state.research_result = None

            st.session_state.result_category = None

            st.rerun()

    st.caption(

        "Research history is stored within "
        "the current application session."

    )


# ==========================================================
# ABOUT PLATFORM
# ==========================================================

elif page == "About Platform":

    st.markdown("""
    <div class="hero">

        <div class="hero-label">
            INTELLIGENT SYSTEMS ENGINEERING
        </div>

        <h1>
            Built for intelligent research.
        </h1>

        <p>
            AgentResearch AI combines large language
            models, external search capabilities and
            LangGraph orchestration to deliver structured
            research intelligence through coordinated agents.
        </p>

    </div>
    """, unsafe_allow_html=True)

    section(

        "Technology Architecture",

        "Modern AI engineering technologies powering the platform."

    )

    technologies = [

        (

            "01",

            "Python",

            "Core programming and application development."

        ),

        (

            "02",

            "Azure OpenAI",

            "Large language model integration and research intelligence."

        ),

        (

            "03",

            "LangGraph",

            "Agent orchestration and shared workflow state management."

        ),

        (

            "04",

            "DDGS",

            "Live web search and external information retrieval."

        ),

        (

            "05",

            "Streamlit",

            "Interactive enterprise research dashboard."

        ),

        (

            "06",

            "Pydantic",

            "Structured research planning validation."

        ),

        (

            "07",

            "Pandas",

            "Research source processing and tabular exports."

        ),

        (

            "08",

            "Plotly",

            "Interactive analytics and visual intelligence."

        ),

        (

            "09",

            "Git and GitHub",

            "Version control and portfolio documentation."

        )

    ]

    for start in range(
        0, len(technologies), 3
    ):

        columns = st.columns(3)

        for column, item in zip(

            columns,

            technologies[start:start + 3]

        ):

            with column:

                feature_card(*item)

        st.write("")

    section(

        "System Architecture",

        "Research processing through specialized workflow stages."

    )

    with st.container(border=True):

        st.code("""

User Research Request
          |
          v
LangGraph StateGraph
          |
          v
Research Planning Agent
          |
          v
External Web Search Tool
          |
          v
Research Analysis Agent
          |
          v
Report Generation Agent
          |
          v
Research Intelligence Dashboard
          |
          v
Markdown / JSON / CSV Export

        """, language="text")

    section("Platform Limitations")

    with st.container(border=True):

        st.write(

            "AgentResearch AI currently uses a sequential "
            "multi-agent workflow. Research evidence primarily "
            "consists of search snippets rather than full "
            "webpage analysis. Important findings require "
            "independent verification. Persistent storage, "
            "authentication and self-correcting research agents "
            "are future enhancements."

        )


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown("""
<div class="footer-text">

    AgentResearch AI

    &nbsp; | &nbsp;

    Enterprise Research Intelligence

    &nbsp; | &nbsp;

    Version 1.0

</div>
""", unsafe_allow_html=True)