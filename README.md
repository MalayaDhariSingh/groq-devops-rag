# ⚡ DevOps-Ready RAG Chatbot

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![Docker](https://img.shields.io/badge/docker-containerized-blue)
![Python](https://img.shields.io/badge/python-3.9%2B-yellow)
![LangChain](https://img.shields.io/badge/LangChain-v0.3-orange)

> **A Cloud-Native AI Application.**
> This project demonstrates a Retrieval-Augmented Generation (RAG) system capable of chatting with PDF documents, containerized with **Docker**, and deployed via a fully automated **CI/CD pipeline** on GitHub Actions.

---

## 🏗️ Architecture Overview

This application bridges Generative AI with Modern DevOps practices.



### **The Tech Stack**
* **AI Engine:** [Groq LPU](https://groq.com/) (Inference Speed < 100ms) running **Llama 3**.
* **Framework:** LangChain (v0.3) & Streamlit.
* **Embeddings:** HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`).
* **Vector Database:** ChromaDB (Local Persistent Storage).
* **Containerization:** Docker (Multi-stage build).
* **CI/CD:** GitHub Actions -> GitHub Container Registry (GHCR).

---

## 🚀 How to Run (The Easy Way)

Since this project is containerized, you don't need to install Python or dependencies. You can pull the latest image directly from the GitHub Container Registry.

**Prerequisites:** [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed.

### **1. Run with Docker**
Run this single command in your terminal:

```bash
docker run -p 8501:8501 -e GROQ_API_KEY="your_groq_api_key_here" ghcr.io/YOUR_GITHUB_USERNAME/groq-devops-rag:main
Replace YOUR_GITHUB_USERNAME with your actual GitHub username.

Access the App: Open http://localhost:8501 in your browser.

💻 Local Development Setup
If you want to modify the code or run it without Docker:

1. Clone the Repository

Bash

git clone [https://github.com/YOUR_GITHUB_USERNAME/groq-devops-rag.git](https://github.com/YOUR_GITHUB_USERNAME/groq-devops-rag.git)
cd groq-devops-rag
2. Create a Virtual Environment

Bash

python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
3. Install Dependencies

Bash

pip install -r requirements.txt
4. Run the App

Bash

streamlit run app.py
🔄 The CI/CD Pipeline
This project includes a fully automated Continuous Integration/Continuous Deployment pipeline defined in .github/workflows/deploy.yml.

Workflow Steps:
Trigger: Pushes to the main branch.

Checkout: Pulls the latest code.

Build: Creates a Docker image containing the app and dependencies.

Login: Authenticates with the GitHub Container Registry (GHCR).

Push: Uploads the new image to the registry, making it instantly available for deployment.

📂 Project Structure
Plaintext

groq-devops-rag/
├── .github/workflows/
│   └── deploy.yml       # CI/CD Configuration
├── app.py               # Main Streamlit Application
├── Dockerfile           # Docker Image Configuration
├── requirements.txt     # Python Dependencies
└── README.md            # Documentation
🛠️ Implementation Details (Engineering Decisions)
Why Groq? I chose Groq over standard OpenAI APIs to demonstrate high-performance inference. The LPU architecture delivers tokens at nearly 500 T/s, making the RAG experience seamless.

Why Docker? Containerization ensures the application runs exactly the same on my local machine as it does in production, solving the "it works on my machine" problem.

Why GitHub Actions? By automating the build process, I ensure that every code change results in a deployable artifact without manual intervention.
