# 🎮 AI Video Game Recommendation System (RAG with Ollama + Chroma)

## 📌 Overview

This project is a **Retrieval-Augmented Generation (RAG)** system that answers questions about video games using:

* Local LLM (**Ollama - llama3.2**)
* Vector database (**ChromaDB**)
* Embeddings (**mxbai-embed-large**)

It retrieves relevant game reviews from a dataset and generates intelligent answers based on them.

---

## 🚀 Features

* 🔍 Semantic search using embeddings
* 🤖 Local LLM (no API required)
* 📊 Uses real game data (reviews, ratings, metadata)
* ⚡ Fast retrieval with Chroma vector database
* 💬 Interactive CLI chatbot

---

## 🏗️ Project Structure

```
ailocal/
│── main.py                 # Main chatbot application
│── vector.py               # Vector DB creation and retriever
│── games_march2025_cleaned.csv   # Dataset
│── chroma_langchain_db/    # Vector database (auto-generated)
│── venv/                   # Virtual environment
│── .gitignore
│── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone <your-repo-url>
cd ailocal
```

### 2. Create virtual environment

```
python -m venv venv
```

### 3. Activate environment

**Windows:**

```
.\venv\Scripts\activate
```

### 4. Install dependencies

```
pip install -U langchain langchain-ollama langchain-chroma pandas
```

---

## 🤖 Setup Ollama Models

Install and pull required models:

```
ollama pull llama3.2
ollama pull mxbai-embed-large
```

---

## ▶️ Run the Project

```
python main.py
```

You will see:

```
Enter your question (q to quit):
```

Example queries:

* Which is the best action game?
* Recommend games with high graphics quality
* Best games under low price

---

## 🧠 How It Works

1. **Data Processing**

   * Reads CSV dataset
   * Converts rows into documents

2. **Embedding**

   * Uses `mxbai-embed-large` to convert text → vectors

3. **Storage**

   * Stores embeddings in ChromaDB

4. **Retrieval**

   * Finds top relevant documents for a query

5. **Generation**

   * Passes context to LLM (llama3.2)
   * Generates final answer

---

## 📊 Metadata Used

Each game includes:

* Metacritic score
* User score
* Price
* Platform compatibility (Windows, Mac, Linux)
* Developer / Publisher
* Genres & categories
* Release date

---

## ⚠️ Notes

* `chroma_langchain_db/` is ignored in Git
* Make sure CSV file exists in project root
* First run may take time (embedding generation)

---

## 🔥 Future Improvements

* Add Streamlit or web UI
* Advanced filtering (price, genre, rating)
* Top-N recommendation system
* Multi-query retrieval
* GPU optimization

---

## 👨‍💻 Author

Developed as a local AI project using LangChain + Ollama.

---

## 📜 License

This project is open-source and free to use.
