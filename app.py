import streamlit as st
import pandas as pd

from recommender import recommend_models
from ollama_client import generate_recommendation_explanation


st.set_page_config(
    page_title="SME-LLM Advisor",
    page_icon="🤖",
    layout="wide",
)


st.title("SME-LLM Advisor")

st.subheader(
    "A Decision-Support Application for Selecting Large Language Models"
)

st.write(
    """
    SME-LLM Advisor helps resource-constrained small businesses compare
    large language models using practical criteria including use case,
    cost, privacy, technical expertise, hardware requirements, and
    organizational priorities.
    """
)

with st.expander("How does the recommendation work?"):
    st.write(
        """
        The application uses a weighted multi-criteria decision model.

        Each candidate LLM is evaluated on a 1–5 scale for:

        - Use-case suitability
        - Cost
        - Privacy
        - Ease of use
        - Performance
        - Hardware requirements

        The user's business characteristics dynamically change the
        importance of these criteria. The resulting score is normalized
        into a percentage fit score.

        The ranking itself is deterministic. A locally running Llama 3.2
        model is used only to explain the results in plain language.
        """
    )


st.divider()

st.header("1. Business Profile")

col1, col2 = st.columns(2)

with col1:
    use_case = st.selectbox(
        "Primary AI use case",
        [
            "Customer Service",
            "Marketing",
            "Document Analysis",
            "Coding",
            "Data Analysis",
            "General Productivity",
        ],
    )

    budget = st.selectbox(
        "Monthly AI budget",
        [
            "$0",
            "Under $20/month",
            "$20-$100/month",
            "Over $100/month",
        ],
    )

    privacy_level = st.selectbox(
        "Data sensitivity",
        [
            "Low Sensitivity",
            "Moderately Sensitive",
            "Highly Sensitive",
        ],
    )

with col2:
    technical_expertise = st.selectbox(
        "Technical expertise",
        [
            "Beginner",
            "Intermediate",
            "Advanced",
        ],
    )

    hardware_level = st.selectbox(
        "Available hardware",
        [
            "Basic",
            "Moderate",
            "High Performance",
        ],
    )

    priority = st.selectbox(
        "Top priority",
        [
            "Lowest Cost",
            "Privacy",
            "Ease of Use",
            "Performance",
            "Low Hardware Requirements",
        ],
    )


st.divider()


if st.button(
    "Analyze Business & Recommend LLMs",
    type="primary",
    use_container_width=True,
):

    business_profile = {
        "use_case": use_case,
        "budget": budget,
        "privacy_level": privacy_level,
        "technical_expertise": technical_expertise,
        "hardware_level": hardware_level,
        "priority": priority,
    }

    recommendations = recommend_models(**business_profile)

    top_three = recommendations[:3]

    st.header("2. Recommended Models")

    result_columns = st.columns(3)

    medals = ["🥇", "🥈", "🥉"]

    for index, model in enumerate(top_three):
        with result_columns[index]:

            st.subheader(
                f"{medals[index]} {model['name']}"
            )

            st.metric(
                "Fit Score",
                f"{model['fit_score']}%",
            )

            st.write(
                f"**Provider:** {model['provider']}"
            )

            st.write(
                f"**Deployment:** {model['deployment']}"
            )

            st.write(model["description"])

            st.write("**Why it fits:**")

            for reason in model["reasons"]:
                st.write(f"✓ {reason}")


    st.divider()

    st.header("3. Full Model Comparison")

    comparison_df = pd.DataFrame(
        [
            {
                "Rank": index + 1,
                "Model": model["name"],
                "Provider": model["provider"],
                "Deployment": model["deployment"],
                "Fit Score (%)": model["fit_score"],
            }
            for index, model in enumerate(recommendations)
        ]
    )

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True,
    )


    st.divider()

    st.header("4. AI-Generated Explanation")

    with st.spinner(
        "Local Llama 3.2 is preparing the explanation..."
    ):
        explanation = generate_recommendation_explanation(
            business_profile,
            recommendations,
        )

    st.info(explanation)


    st.divider()

    st.header("5. Decision Transparency")

    st.write(
        """
        **Ranking method:** Weighted multi-criteria scoring

        **Score range:** 0–100%

        **Ranking behavior:** Deterministic — identical inputs produce
        identical rankings.

        **Generative AI role:** Llama 3.2 does not determine the ranking.
        It translates the quantitative output into a user-friendly
        explanation.
        """
    )

    st.warning(
        """
        Prototype limitation: Candidate-model ratings are expert-defined
        heuristic scores rather than results from a comprehensive
        standardized benchmark suite.
        """
    )