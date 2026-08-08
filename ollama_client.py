import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
EXPLANATION_MODEL = "llama3.2:latest"


def generate_recommendation_explanation(
    business_profile,
    recommendations,
):
    top_models = recommendations[:3]

    recommendation_text = "\n".join(
        [
            f"{index + 1}. {model['name']} "
            f"({model['fit_score']}% fit)"
            for index, model in enumerate(top_models)
        ]
    )

    prompt = f"""
You are an AI technology advisor helping a small business select
an appropriate large language model.

BUSINESS PROFILE:
Use case: {business_profile['use_case']}
Budget: {business_profile['budget']}
Privacy sensitivity: {business_profile['privacy_level']}
Technical expertise: {business_profile['technical_expertise']}
Hardware: {business_profile['hardware_level']}
Top priority: {business_profile['priority']}

THE DETERMINISTIC RECOMMENDATION ENGINE PRODUCED:
{recommendation_text}

The scoring engine, not you, selected and ranked these models.

Explain the recommendation to a non-technical small-business owner.

Your response should:
1. Explain why the #1 model is a good fit.
2. Explain one important tradeoff.
3. Briefly explain when the #2 or #3 model might be preferable.
4. Mention that local models may improve privacy because business
   data can remain on locally controlled infrastructure.
5. Do not change the rankings.
6. Keep the explanation under 180 words.
"""

    payload = {
        "model": EXPLANATION_MODEL,
        "prompt": prompt,
        "stream": False,
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120,
        )

        response.raise_for_status()

        data = response.json()

        return data.get(
            "response",
            "No explanation was returned by Ollama.",
        ).strip()

    except requests.exceptions.RequestException as error:
        return (
            "The recommendation was generated successfully, "
            "but the local Ollama explanation service could not "
            f"be reached. Error: {error}"
        )