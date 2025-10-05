# 🧠 AI-Powered Product Pricing and Information Agent  
> Automating e-commerce product analysis with **n8n**, **Streamlit**, **Pinecone**, and **SerpAPI**

![Workflow Overview](assets/workflow-preview.png)

![Workflow Overview](assets/workflow-preview2.png)

---

## 🎥 Demo Video  
📺 **Watch the Full Walkthrough on YouTube:**  
[![Watch on YouTube](https://img.shields.io/badge/▶️%20Watch%20Demo-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://youtu.be/qUxlfVkbERQ)

---

## 🚀 Project Overview  
This project demonstrates a fully automated **AI-driven pricing and information workflow** that integrates data scraping, translation, and intelligent price decision-making.  
Built with **n8n** and **Streamlit**, the system automates product evaluation and user question answering — seamlessly combining multiple AI tools and APIs.

---

## 🕸️ 1. Web Scraping & RAG Creation  
We start by collecting product data using **HTTPS Request nodes** in n8n.  
Raw JSON responses are cleaned using a **Code Node**, merged with **Merge Nodes**, and then translated to English via the **Google Translate tool**.

To make the data compatible with **Pinecone Vector Store**, we:  
- Convert JSON → HTML → Markdown  
- Turn Markdown into a file object (since Pinecone doesn’t accept string input)  
- Upload to the **Vector Store** to create the RAG base.  

> 💡 *For more complex data, tools like FireCrawl or Llama can also be used.*

---

## ⚙️ 2. Data and Request Handling  
The workflow receives a **POST request** from the **Streamlit interface**, which collects product details from users.  
- Product data is fetched from **Shopify**  
- HTML tags are removed with a **Code Node**  
- Translations are handled by **Google Translate**  
- Data is simplified and sent to the **AI Agent**

This ensures all product information is clean and standardized before processing.

---

## 🤖 3. AI Agent (RAG)  
The AI Agent compares incoming products against the **Pinecone Vector Store**.  
If no similar data is found, it performs a **SerpAPI Google Search** to gather relevant pricing insights.

The Agent then:  
- Calculates a **final product price**  
- Logs the results to **Google Sheets** using the Offer Tool  
- Uses the **Calculator tool** when necessary  
- Operates based on a carefully crafted **Agent Prompt**

> 🧠 The Agent combines context reasoning with live data to ensure consistent, explainable pricing.

---

## 💬 4. AI Agent for User Interaction  
Streamlit allows users to ask product-related questions.  
Each question is sent via **Webhook** to the AI Agent, which:  
- Searches **Pinecone Vector Store** for relevant context  
- Falls back to **SerpAPI** for web-based information  
- Returns the result as JSON to **Respond to Webhook**, which displays the answer in Streamlit  

> From the user’s perspective, it feels like talking to a smart AI assistant specialized in your own products.

---

## 🧩 5. Error Handling  
> **When an error occurs, an automated email notification is sent to the administrator.**

This ensures workflow reliability and quick issue resolution.

---

## 🧰 Technologies Used  
| Tool | Purpose |
|------|----------|
| **n8n** | Workflow automation and orchestration |
| **Streamlit** | Frontend interface for user input |
| **Shopify** | Product data source |
| **Google Translate API** | Language standardization |
| **SerpAPI** | Web data and live market search |
| **Pinecone** | Vector store for RAG |
| **Google Sheets** | Offer and pricing storage |
| **OpenAI / AI Agent** | Price reasoning and question answering |

---

## 🪄 Features  
✅ Automated product data collection and cleaning  
✅ Language translation and formatting  
✅ AI-based price evaluation using RAG  
✅ User Q&A via Streamlit interface  
✅ Google Sheet integration for price tracking  
✅ Email notification system for errors  

---

## 📸 Gallery  
![Workflow Overview](assets/1.PNG)
![Workflow Overview](assets/2.PNG)
![Workflow Overview](assets/3.PNG)
![Workflow Overview](assets/4.PNG)
![Workflow Overview](assets/5.PNG)
![Workflow Overview](assets/6.PNG)
![Workflow Overview](assets/7.PNG)

