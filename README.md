# Job Information Extractor (GenAI App)

This project is a **Streamlit-based GenAI application** that extracts structured job information from unstructured text such as articles or job descriptions.

The app uses a **large language model (LLM)** to identify:
- Job name
- Years of experience (YOE)
- Key responsibilities

---

## What the app does

1. User pastes an article or job description into the UI  
2. The text is sent to an LLM using LangChain  
3. The LLM output is converted into structured data using a schema  
4. The extracted information is displayed clearly in the UI  

---

## Tech stack used

- Python  
- Streamlit (frontend UI)  
- LangChain (LLM orchestration)  
- Groq (LLM inference using Llama 3)  
- Pydantic (output validation and schema enforcement)  
