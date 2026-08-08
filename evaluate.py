from recommender import recommend_models


TEST_CASES = [
    {
        "name": "Dental Office",
        "inputs": {
            "use_case": "Document Analysis",
            "budget": "$0",
            "privacy_level": "Highly Sensitive",
            "technical_expertise": "Beginner",
            "hardware_level": "Basic",
            "priority": "Privacy",
        },
    },
    {
        "name": "Law Firm",
        "inputs": {
            "use_case": "Document Analysis",
            "budget": "Under $20/month",
            "privacy_level": "Highly Sensitive",
            "technical_expertise": "Intermediate",
            "hardware_level": "Moderate",
            "priority": "Privacy",
        },
    },
    {
        "name": "Restaurant",
        "inputs": {
            "use_case": "Marketing",
            "budget": "$0",
            "privacy_level": "Low Sensitivity",
            "technical_expertise": "Beginner",
            "hardware_level": "Basic",
            "priority": "Ease of Use",
        },
    },
    {
        "name": "CPA Firm",
        "inputs": {
            "use_case": "Data Analysis",
            "budget": "Under $20/month",
            "privacy_level": "Highly Sensitive",
            "technical_expertise": "Intermediate",
            "hardware_level": "Moderate",
            "priority": "Privacy",
        },
    },
    {
        "name": "Software Startup",
        "inputs": {
            "use_case": "Coding",
            "budget": "$20-$100/month",
            "privacy_level": "Moderately Sensitive",
            "technical_expertise": "Advanced",
            "hardware_level": "High Performance",
            "priority": "Performance",
        },
    },
    {
        "name": "Nonprofit",
        "inputs": {
            "use_case": "General Productivity",
            "budget": "$0",
            "privacy_level": "Moderately Sensitive",
            "technical_expertise": "Beginner",
            "hardware_level": "Basic",
            "priority": "Lowest Cost",
        },
    },
    {
        "name": "Retail Store",
        "inputs": {
            "use_case": "Customer Service",
            "budget": "Under $20/month",
            "privacy_level": "Low Sensitivity",
            "technical_expertise": "Beginner",
            "hardware_level": "Basic",
            "priority": "Ease of Use",
        },
    },
    {
        "name": "Consulting Firm",
        "inputs": {
            "use_case": "Data Analysis",
            "budget": "$20-$100/month",
            "privacy_level": "Moderately Sensitive",
            "technical_expertise": "Intermediate",
            "hardware_level": "Moderate",
            "priority": "Performance",
        },
    },
    {
        "name": "Marketing Agency",
        "inputs": {
            "use_case": "Marketing",
            "budget": "$20-$100/month",
            "privacy_level": "Low Sensitivity",
            "technical_expertise": "Intermediate",
            "hardware_level": "Moderate",
            "priority": "Performance",
        },
    },
    {
        "name": "IT Services Company",
        "inputs": {
            "use_case": "Coding",
            "budget": "Over $100/month",
            "privacy_level": "Moderately Sensitive",
            "technical_expertise": "Advanced",
            "hardware_level": "High Performance",
            "priority": "Performance",
        },
    },
]


def run_evaluation():
    top_scores = []
    margins = []

    print("\nSME-LLM ADVISOR EVALUATION")
    print("=" * 70)

    for case in TEST_CASES:
        results = recommend_models(**case["inputs"])

        first = results[0]
        second = results[1]

        top_scores.append(first["fit_score"])
        margins.append(first["fit_score"] - second["fit_score"])

        print(f"\nBusiness: {case['name']}")
        print(f"Top Recommendation: {first['name']}")
        print(f"Fit Score: {first['fit_score']}%")
        print(f"Second Choice: {second['name']}")
        print(
            f"Recommendation Margin: "
            f"{round(first['fit_score'] - second['fit_score'], 1)} points"
        )

    average_top_score = sum(top_scores) / len(top_scores)
    average_margin = sum(margins) / len(margins)

    print("\n" + "=" * 70)
    print("SUMMARY METRICS")
    print("=" * 70)

    print(f"Test Scenarios: {len(TEST_CASES)}")
    print(f"Successful Recommendations: {len(top_scores)}")
    print("Completion Rate: 100%")
    print(f"Average Top Fit Score: {round(average_top_score, 1)}%")
    print(
        f"Average Top-vs-Second Margin: "
        f"{round(average_margin, 1)} percentage points"
    )


if __name__ == "__main__":
    run_evaluation()