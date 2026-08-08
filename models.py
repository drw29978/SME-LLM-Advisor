MODEL_CATALOG = [
    {
        "name": "Llama 3.2",
        "ollama_name": "llama3.2:latest",
        "provider": "Meta",
        "deployment": "Local",
        "cost_score": 5,
        "privacy_score": 5,
        "ease_score": 5,
        "performance_score": 3,
        "hardware_score": 5,
        "reasoning_score": 3,
        "coding_score": 2,
        "document_score": 4,
        "marketing_score": 4,
        "customer_service_score": 4,
        "data_analysis_score": 3,
        "multimodal": False,
        "description": (
            "Lightweight general-purpose local model well suited for "
            "summarization, dialogue, basic document tasks, and small-business use."
        ),
    },

    {
        "name": "Qwen 3.5",
        "ollama_name": "qwen3.5:latest",
        "provider": "Alibaba Cloud",
        "deployment": "Local",
        "cost_score": 5,
        "privacy_score": 5,
        "ease_score": 4,
        "performance_score": 5,
        "hardware_score": 3,
        "reasoning_score": 5,
        "coding_score": 5,
        "document_score": 5,
        "marketing_score": 4,
        "customer_service_score": 4,
        "data_analysis_score": 5,
        "multimodal": True,
        "description": (
            "More capable local model suitable for reasoning, coding, "
            "document analysis, data analysis, and multimodal tasks."
        ),
    },

    {
        "name": "DeepSeek-R1 8B",
        "ollama_name": "deepseek-r1:8b",
        "provider": "DeepSeek",
        "deployment": "Local",
        "cost_score": 5,
        "privacy_score": 5,
        "ease_score": 3,
        "performance_score": 5,
        "hardware_score": 3,
        "reasoning_score": 5,
        "coding_score": 5,
        "document_score": 4,
        "marketing_score": 2,
        "customer_service_score": 3,
        "data_analysis_score": 5,
        "multimodal": False,
        "description": (
            "Reasoning-focused local model suited for complex analysis, "
            "coding, mathematics, and structured problem solving."
        ),
    },

    {
        "name": "Gemma 3 4B",
        "ollama_name": "gemma3:4b",
        "provider": "Google",
        "deployment": "Local",
        "cost_score": 5,
        "privacy_score": 5,
        "ease_score": 4,
        "performance_score": 4,
        "hardware_score": 4,
        "reasoning_score": 4,
        "coding_score": 3,
        "document_score": 4,
        "marketing_score": 4,
        "customer_service_score": 4,
        "data_analysis_score": 4,
        "multimodal": True,
        "description": (
            "Compact multimodal model useful for text, image understanding, "
            "summarization, question answering, and general productivity."
        ),
    },
]