# Generative AI projects

**Ahmad Hassan** | AI Engineer and mentor

Applications built on large language models and diffusion models: retrieval-augmented generation with citations, routing with structured output, fine-tuning and image generation. The apps run on open models through Groq's free tier, and each is evaluated before a model is chosen.

Free Streamlit apps sleep when nobody has used them for a while, so the first visit can take up to a minute to wake. Each app's own repository holds the code, the saved model, a training script and tests.

| Project | What it does | Live app |
|---|---|---|
| [DailyValue](#dailyvalue) | A nutrition assistant that answers only from NIH pages and cites them | [Open](https://dailyvalue-nutrition-assistant.streamlit.app/) |
| [CaseRoute](#caseroute) | Routes financial complaints to the right team with a brief | [Open](https://caseroute-complaint-routing-application.streamlit.app/) |
| [Review classification and Llama 2 fine-tuning](#review-classification-and-llama-2-fine-tuning) | Prompted sentiment classification and parameter-efficient fine-tuning | Notebook |
| [DreamBooth fine-tuning of Stable Diffusion](#dreambooth-fine-tuning-of-stable-diffusion) | Teaches Stable Diffusion 2 a new style from a few images | Notebook |

## Projects

### DailyValue

Retrieval-augmented answers about nutritional disorders from public-domain NIH pages, with a source on every sentence, a refusal when the pages do not cover a question, and a safety screen before anything is generated. Hybrid search (BM25 + bge-small embeddings) with rank fusion, all on free tiers.

**Result.** The right page is in the top 5 for 39 of 40 test questions; 91% of answers had every claim supported by their sources; all 8 out-of-scope questions declined and all 8 safety cases caught.

**Tools:** Python, Groq (open models), BM25, fastembed, Streamlit

[Live app](https://dailyvalue-nutrition-assistant.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/dailyvalue-nutrition-assistant-application) · [Notebook](GEN%20AI%20%28Nutritional%20Bot%29/Nutrition_Assistant.ipynb) · [Project folder](GEN%20AI%20%28Nutritional%20Bot%29)

### CaseRoute

Sends each consumer financial complaint to one of five product teams with a confidence level and a short brief (summary, issue, company, what the customer wants), using strict JSON output. Three open models, zero-shot and few-shot, compared with a TF-IDF baseline on the 235 unique complaints.

**Result.** qwen3.8-27b zero-shot routes 85.5% to the right team (macro F1 0.805), against 0.776 for TF-IDF + logistic regression; few-shot examples did not help.

**Tools:** Python, Groq (open models), scikit-learn, Streamlit

[Live app](https://caseroute-complaint-routing-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/caseroute-complaint-routing-application) · [Notebook](Gen%20AI%20%28Complaints_classification%29/Complaint_Routing.ipynb) · [Project folder](Gen%20AI%20%28Complaints_classification%29)

### Review classification and Llama 2 fine-tuning

A technique demonstration in two parts: aspect-based sentiment classification of customer reviews by prompting Llama 2 13B Chat (GGUF, llama.cpp), then 4-bit LoRA fine-tuning of Llama 2 7B with Unsloth to summarise reviews, evaluated with BERTScore.

**Result.** On four held-out reviews, the average BERTScore F1 rose from 0.168 (base model) to 0.212 (fine-tuned): the technique working, not a measured improvement.

**Tools:** Python, llama.cpp, Unsloth, PEFT (LoRA), TRL, BERTScore

[Notebook](Gen%20AI%20%28Cmplaints%20classification%20with%20fine%20tuning%29/Customer_review_Clssification_and_summarization_project.ipynb) · [Project folder](Gen%20AI%20%28Cmplaints%20classification%20with%20fine%20tuning%29)

### DreamBooth fine-tuning of Stable Diffusion

A technique exercise built on starter code from a university deep-learning course: DreamBooth fine-tuning of the Stable Diffusion 2 UNet on a few images tied to a rare token, with and without prior preservation, and image generation before, during and after training.

**Tools:** Python, PyTorch, Hugging Face Diffusers

[Project folder](Text%20To%20image%20using%20Stable%20Diffusion)

## Skills shown

- Retrieval-augmented generation with hybrid search, citations and refusals
- Safety screening before generation
- Structured output, zero-shot and few-shot prompting, and model comparison on fixed evaluation sets
- Parameter-efficient fine-tuning (LoRA) and DreamBooth fine-tuning

## Contact

**Ahmad Hassan** | AI Engineer and mentor

- Website: [ahmadhassanrx.com](https://ahmadhassanrx.com)
- Learning platform: [learn.ahmadhassanrx.com](https://learn.ahmadhassanrx.com)
- LinkedIn: [ahmad-hassan-79a44b1a3](https://www.linkedin.com/in/ahmad-hassan-79a44b1a3)
- GitHub: [ahmadhassan-aiops](https://github.com/ahmadhassan-aiops)
- All live apps: [Streamlit profile](https://share.streamlit.io/user/ahmadhassan-aiops)
