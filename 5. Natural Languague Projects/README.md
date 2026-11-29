# Natural language processing projects

**Ahmad Hassan** | AI Engineer and mentor

Language tasks solved with open models and checked against hand labels written before any run.

Free Streamlit apps sleep when nobody has used them for a while, so the first visit can take up to a minute to wake. Each app's own repository holds the code, the saved model, a training script and tests.

| Project | What it does | Live app |
|---|---|---|
| [DeskBrief](#deskbrief) | Triages IT support tickets and drafts checked replies | [Open](https://deskbrief-support-ticket-application.streamlit.app/) |

## Projects

### DeskBrief

For each support ticket: a one-line summary, a category, a priority with a reply time and a draft reply. An open model finds the customer's own words for six warning signs, a written rule turns that evidence into the priority, and code checks every draft. Evaluated on hand labels written before any run, with every model call cached.

**Result.** With qwen3.8-27b on Groq: every category right, 74% of priorities (1 of 16 High tickets missed) and 29 of 31 replies through every check; tickets where the rule and the model disagree are marked for an agent.

**Tools:** Python, Groq (open models), pydantic, JSON schema, Streamlit

[Live app](https://deskbrief-support-ticket-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/deskbrief-support-ticket-application) · [Notebook](Bank%20customers%20complain%20Summarization%20task/Support_Ticket_Triage.ipynb) · [Project folder](Bank%20customers%20complain%20Summarization%20task)

## Skills shown

- Structured extraction with a strict JSON schema and pydantic validation
- Keeping a model's output grounded in the text (quotes must appear in the ticket)
- Rules and code checks around a model, and evaluation with cached, replayable calls

More language work with large language models is in [6. Gen AI Projects](../6.%20Gen%20AI%20Projects).

## Contact

**Ahmad Hassan** | AI Engineer and mentor

- Website: [ahmadhassanrx.com](https://ahmadhassanrx.com)
- Learning platform: [learn.ahmadhassanrx.com](https://learn.ahmadhassanrx.com)
- LinkedIn: [ahmad-hassan-79a44b1a3](https://www.linkedin.com/in/ahmad-hassan-79a44b1a3)
- GitHub: [ahmadhassan-aiops](https://github.com/ahmadhassan-aiops)
- All live apps: [Streamlit profile](https://share.streamlit.io/user/ahmadhassan-aiops)
