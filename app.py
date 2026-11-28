
import re
import ast
import streamlit as st

from code_analyzer import analyze_code
from ai_explainer import explain_code


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Code Explainer",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# 2. NAVIGATION
# ==========================================

def open_code_analysis():
    st.session_state.menu = "Code Analysis"


if "menu" not in st.session_state:
    st.session_state.menu = "Home"


# ==========================================
# 3. CODE QUALITY SUGGESTIONS
# ==========================================

def get_code_suggestions(source_code):

    suggestions = []
    lines = source_code.splitlines()

    # Check comments
    if not any(line.strip().startswith("#") for line in lines):
        suggestions.append(
            "Add comments to make your code easier to understand."
        )

    # Check long lines
    if any(len(line) > 79 for line in lines):
        suggestions.append(
            "Avoid very long lines. Keep them within 79 characters."
        )

    # Analyze Python structure
    try:
        tree = ast.parse(source_code)

        functions = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef)
            )
        ]

        if not functions:
            suggestions.append(
                "Consider organizing your code using functions."
            )

        for function in functions:
            if ast.get_docstring(function) is None:
                suggestions.append(
                    f"Add a docstring to function '{function.name}'."
                )

    except SyntaxError:
        suggestions.append(
            "Fix syntax errors in your code."
        )

    if not suggestions:
        suggestions.append(
            "Great! No basic code quality issues detected."
        )

    return suggestions


# ==========================================
# 4. PURPLE DASHBOARD DESIGN
# ==========================================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background: #F7F4FF;
}

/* Headings */

h1 {
    color: #6C3BBF;
    font-weight: 800;
}

h2, h3 {
    color: #58309B;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #241344,
        #3B1D68
    );
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(
        90deg,
        #7138C8,
        #A855F7
    );

    color: white !important;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #58309B;
    color: white !important;
    box-shadow: 0 0 15px #A855F7;
}

/* Text Area */

.stTextArea textarea {
    background: white !important;
    color: #241344 !important;
    border: 1px solid #A855F7 !important;
    border-radius: 10px !important;
}

/* File Uploader */

[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #A855F7;
    border-radius: 12px;
    padding: 12px;
}

/* Metric Cards */

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E5D5FF;
    box-shadow: 0 3px 10px #7138C822;
}

/* Expanders */

.streamlit-expanderHeader {
    color: #6C3BBF;
    font-weight: bold;
}

/* Explanation */

.stMarkdown li {
    color: #58309B;
    font-size: 16px;
    line-height: 1.8;
}

/* Alerts */

div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Divider */

hr {
    border-color: #E5D5FF;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🤖 AI Code Explainer")

st.sidebar.write("Navigation")

menu = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "Code Analysis",
        "About Project"
    ],
    key="menu"
)


# ==========================================
# 6. HOME PAGE
# ==========================================

if menu == "Home":

    # HERO SECTION
    # Using st.html() to render HTML directly

    st.html("""<div style="
        width: 100%;
        box-sizing: border-box;
        background: linear-gradient(
            135deg,
            #241344,
            #7138C8,
            #A855F7
        );
        padding: 50px 25px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 8px 25px rgba(113,56,200,0.25);
    ">

        <h1 style="
            color: white !important;
            text-align: center;
            font-size: 38px;
            font-weight: 800;
        ">
            🤖 AI Code Explainer
        </h1>

        <h3 style="
            color: #F0E5FF !important;
            text-align: center;
        ">
            Understand Code. Learn Smarter.
        </h3>

        <p style="
            color: white !important;
            text-align: center;
            font-size: 17px;
            line-height: 1.7;
        ">
            Your intelligent Python code analysis assistant.
            Explore code structure, understand logic and
            improve your coding quality.
        </p>

    </div>""")

    st.divider()

    # START CODE ANALYSIS

    st.subheader("🚀 Start Your Code Analysis")

    st.write(
        "Ready to understand your Python code? "
        "Click the button below to begin."
    )

    st.button(
        "🚀 Start Code Analysis",
        on_click=open_code_analysis,
        use_container_width=True
    )

    st.info(
        "You can also select Code Analysis from the sidebar."
    )


# ==========================================
# 7. CODE ANALYSIS PAGE
# ==========================================

elif menu == "Code Analysis":

    st.title("🤖 AI Code Analysis")

    st.write(
        "Upload your Python code or paste it below "
        "to analyze and understand it."
    )

    st.divider()

    # UPLOAD PYTHON FILE

    st.subheader("📂 Upload Your Python File")

    uploaded_file = st.file_uploader(
        "Choose a Python file",
        type=["py"],
        key="python_file"
    )

    # MANUAL CODE INPUT

    st.subheader("⌨️ Or Paste Your Python Code")

    manual_code = st.text_area(
        "Enter your code here:",
        height=250,
        placeholder="Example: print('Hello World')",
        key="manual_code"
    )

    # EXPLAIN BUTTON

    if st.button(
        "🚀 Explain My Code",
        use_container_width=True
    ):

        # SELECT SOURCE CODE

        if uploaded_file is not None:

            try:
                source_code = uploaded_file.getvalue().decode(
                    "utf-8"
                )

            except UnicodeDecodeError:
                st.error(
                    "Unable to read the uploaded file. "
                    "Please use UTF-8 encoding."
                )
                st.stop()

        else:
            source_code = manual_code

        # CHECK EMPTY CODE

        if not source_code.strip():

            st.warning(
                "Please upload or enter Python code."
            )

        else:

            try:

                # ==================================
                # CODE ANALYSIS
                # ==================================

                with st.spinner(
                    "Analyzing your Python code..."
                ):

                    analysis = analyze_code(source_code)

                if not isinstance(analysis, dict):

                    st.error(
                        "Unexpected response from code analyzer."
                    )
                    st.stop()

                if "error" in analysis:

                    st.error(analysis["error"])
                    st.stop()

                # ==================================
                # GET ANALYSIS DATA
                # ==================================

                variables = analysis.get("variables") or []
                functions = analysis.get("functions") or []
                classes = analysis.get("classes") or []
                imports = analysis.get("imports") or []

                loops = analysis.get("loops", 0) or 0
                conditions = analysis.get("conditions", 0) or 0

                # ==================================
                # DASHBOARD METRICS
                # ==================================

                st.subheader(
                    "📊 Code Analysis Dashboard"
                )

                col1, col2, col3, col4, col5, col6, col7 = (
                    st.columns(7)
                )

                with col1:
                    st.metric(
                        "Total Lines",
                        analysis.get(
                            "total_lines",
                            len(source_code.splitlines())
                        )
                    )

                with col2:
                    st.metric(
                        "Variables",
                        len(variables)
                    )

                with col3:
                    st.metric(
                        "Functions",
                        len(functions)
                    )

                with col4:
                    st.metric(
                        "Loops",
                        loops
                    )

                with col5:
                    st.metric(
                        "Conditions",
                        conditions
                    )

                with col6:
                    st.metric(
                        "Classes",
                        len(classes)
                    )

                with col7:
                    st.metric(
                        "Imports",
                        len(imports)
                    )

                st.divider()

                # ==================================
                # DETAILED ANALYSIS
                # ==================================

                st.subheader(
                    "🔍 Detailed Code Analysis"
                )

                with st.expander(
                    "View Detailed Analysis"
                ):

                    st.json(analysis)

                st.divider()

                # ==================================
                # CODE STRUCTURE CHART
                # ==================================

                st.subheader(
                    "📈 Code Structure Visualization"
                )

                chart_data = {
                    "Code Component": [
                        "Variables",
                        "Functions",
                        "Loops",
                        "Conditions",
                        "Classes",
                        "Imports"
                    ],

                    "Count": [
                        len(variables),
                        len(functions),
                        loops,
                        conditions,
                        len(classes),
                        len(imports)
                    ]
                }

                st.bar_chart(
                    chart_data,
                    x="Code Component",
                    y="Count"
                )

                st.divider()

                # ==================================
                # AI CODE EXPLANATION
                # ==================================

                st.subheader(
                    "🤖 Code Explanation"
                )

                with st.spinner(
                    "Generating AI explanation..."
                ):

                    explanation = explain_code(source_code)

                if (
                    isinstance(explanation, str)
                    and explanation.strip()
                ):

                    st.success(
                        "Explanation Generated!"
                    )

                    # SPLIT EXPLANATION

                    parts = re.split(
                        r'(?=Line\s+\d+\s*:)|'
                        r'(?<=[.!?])\s+|\n+',
                        explanation
                    )

                    for part in parts:

                        if part.strip():

                            st.markdown(
                                f"- {part.strip()}"
                            )

                    st.divider()

                    # ==================================
                    # CODE QUALITY SUGGESTIONS
                    # ==================================

                    st.subheader(
                        "💡 Code Quality Suggestions"
                    )

                    suggestions = get_code_suggestions(
                        source_code
                    )

                    for suggestion in suggestions:

                        st.info(suggestion)

                    st.divider()

                    # ==================================
                    # DOWNLOAD EXPLANATION
                    # ==================================

                    st.download_button(
                        label="📥 Download Explanation",
                        data=explanation,
                        file_name="code_explanation.txt",
                        mime="text/plain"
                    )

                else:

                    st.warning(
                        "No explanation generated. "
                        "Please check your AI explainer configuration."
                    )

            except Exception as e:

                st.error(
                    f"An error occurred: {e}"
                )


# ==========================================
# 8. ABOUT PROJECT PAGE
# ==========================================

elif menu == "About Project":

    st.title("📘 About AI Code Explainer")

    st.write(
        "AI Code Explainer is a Python-based application "
        "that analyzes source code and generates "
        "easy-to-understand explanations."
    )

    st.write(
        "It helps users understand Python code through "
        "automated code analysis and visualization."
    )

    st.divider()

    st.subheader("🛠️ Developed Using")

    st.write(
        "Python | Streamlit | AST"
    )

    st.subheader("🎯 Project Objective")

    st.write(
        "To make Python code easier to understand "
        "for beginners through automated analysis "
        "and explanations."
    )

    st.divider()

    st.subheader("✨ Thank You!")

    st.success(
        "Thank you for exploring AI Code Explainer! 🤖"
    )
