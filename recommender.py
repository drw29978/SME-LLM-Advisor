from models import MODEL_CATALOG


USE_CASE_FIELD_MAP = {
    "Customer Service": "customer_service_score",
    "Marketing": "marketing_score",
    "Document Analysis": "document_score",
    "Coding": "coding_score",
    "Data Analysis": "data_analysis_score",
    "General Productivity": "performance_score",
}


def get_priority_weights(priority):
    weights = {
        "cost_score": 1,
        "privacy_score": 1,
        "ease_score": 1,
        "performance_score": 1,
        "hardware_score": 1,
    }

    if priority == "Lowest Cost":
        weights["cost_score"] = 3
    elif priority == "Privacy":
        weights["privacy_score"] = 3
    elif priority == "Ease of Use":
        weights["ease_score"] = 3
    elif priority == "Performance":
        weights["performance_score"] = 3
    elif priority == "Low Hardware Requirements":
        weights["hardware_score"] = 3

    return weights


def recommend_models(
    use_case,
    budget,
    privacy_level,
    technical_expertise,
    hardware_level,
    priority,
):
    results = []

    use_case_field = USE_CASE_FIELD_MAP[use_case]
    weights = get_priority_weights(priority)

    for model in MODEL_CATALOG:
        score = 0
        max_score = 0
        reasons = []

        # Use-case suitability
        use_case_score = model[use_case_field]
        score += use_case_score * 3
        max_score += 5 * 3

        if use_case_score >= 4:
            reasons.append(f"Strong fit for {use_case.lower()}")

        # Core criteria
        for field, weight in weights.items():
            score += model[field] * weight
            max_score += 5 * weight

        # Budget adjustment
        if budget == "$0":
            score += model["cost_score"] * 2
            max_score += 10

            if model["cost_score"] >= 4:
                reasons.append("Strong fit for a zero-cost deployment")

        elif budget == "Under $20/month":
            score += model["cost_score"] * 1.5
            max_score += 7.5

        else:
            score += model["cost_score"]
            max_score += 5

        # Privacy adjustment
        if privacy_level == "Highly Sensitive":
            score += model["privacy_score"] * 3
            max_score += 15

            if model["privacy_score"] >= 4:
                reasons.append("Supports strong privacy requirements")

        elif privacy_level == "Moderately Sensitive":
            score += model["privacy_score"] * 2
            max_score += 10

        else:
            score += model["privacy_score"]
            max_score += 5

        # Technical expertise
        if technical_expertise == "Beginner":
            score += model["ease_score"] * 2
            max_score += 10

            if model["ease_score"] >= 4:
                reasons.append("Accessible for users with limited technical expertise")

        elif technical_expertise == "Intermediate":
            score += model["ease_score"] * 1.5
            max_score += 7.5

        else:
            score += model["ease_score"]
            max_score += 5

        # Hardware adjustment
        if hardware_level == "Basic":
            score += model["hardware_score"] * 3
            max_score += 15

            if model["hardware_score"] >= 4:
                reasons.append("Suitable for modest hardware")

        elif hardware_level == "Moderate":
            score += model["hardware_score"] * 2
            max_score += 10

        else:
            score += model["hardware_score"]
            max_score += 5

        # Explicit priority
        priority_reason_map = {
            "Lowest Cost": ("cost_score", "Performs well on cost"),
            "Privacy": ("privacy_score", "Performs well on privacy"),
            "Ease of Use": ("ease_score", "Performs well on ease of use"),
            "Performance": (
                "performance_score",
                "Performs well on overall capability",
            ),
            "Low Hardware Requirements": (
                "hardware_score",
                "Has relatively low hardware requirements",
            ),
        }

        priority_field, priority_reason = priority_reason_map[priority]

        if model[priority_field] >= 4:
            reasons.append(priority_reason)

        fit_score = round((score / max_score) * 100, 1)

        results.append(
            {
                "name": model["name"],
                "provider": model["provider"],
                "deployment": model["deployment"],
                "fit_score": fit_score,
                "description": model["description"],
                "ollama_name": model["ollama_name"],
                "reasons": reasons[:4],
            }
        )

    return sorted(
        results,
        key=lambda x: x["fit_score"],
        reverse=True,
    )