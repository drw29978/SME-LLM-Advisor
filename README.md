# SME-LLM Advisor

SME-LLM Advisor is a decision-support application designed to help
resource-constrained small businesses select appropriate large language
models based on practical organizational requirements.

The application evaluates candidate LLMs using factors including:

- Primary AI use case
- Monthly AI budget
- Data sensitivity
- Technical expertise
- Available hardware
- Organizational priority

The system combines a deterministic weighted recommendation engine with
a locally hosted large language model through Ollama.

## Application Architecture

The application consists of four primary components:

1. **Streamlit User Interface**
   - Collects business requirements from the user.

2. **Model Catalog**
   - Stores candidate LLM characteristics and decision criteria.

3. **Weighted Recommendation Engine**
   - Scores candidate models according to the business profile.
   - Produces normalized fit scores and ranked recommendations.

4. **Local LLM Explanation Layer**
   - Uses Llama 3.2 through Ollama.
   - Converts the recommendation results into a plain-language explanation.
   - The LLM does not determine the ranking.

## Candidate Models

The prototype evaluates:

- Llama 3.2
- Qwen 3.5
- DeepSeek-R1 8B
- Gemma 3 4B

The recommendation criteria use expert-defined heuristic scores for this
prototype and should not be interpreted as standardized benchmark results.

## Requirements

The application requires:

- Python 3
- Ollama
- Llama 3.2 installed through Ollama
- Streamlit
- pandas
- requests

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SME-LLM-Advisor