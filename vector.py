from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd

df = pd.read_csv("games_march2025_cleaned.csv")
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_location = "./chroma_langchain_db"
add_documents = not os.path.exists(db_location)
if add_documents:
    documents = []
    ids = []
    for i, row in df.iterrows():
        name = str(row["name"]) if pd.notna(row["name"]) else ""
        review = str(row["reviews"]) if pd.notna(row["reviews"]) else ""
        document = Document(page_content=name+" "+review, 
                            metadata={"metacritic_score": row["metacritic_score"], 
                                      "positive_score": row["positive"],
                                      "release_date": row["release_date"],
                                      "required_age": row["required_age"],
                                      "price": row["price"],
                                      "dlc_count": row["dlc_count"],
                                      "windows_compatible": row["windows"],
                                      "mac_compatible": row["mac"],
                                      "linux_compatible": row["linux"],
                                      "supprted_languages": row["supported_languages"],
                                      "developer": row["developers"],
                                      "publisher": row["publishers"],
                                      "category": row["categories"],
                                      "genres": row["genres"],
                                      "user_score": row["user_score"],
                                      "score_rank": row["score_rank"],
                                      },
                            id=str(i))
        ids.append(str(i))
        documents.append(document)
vectorstore = Chroma(
    collection_name="Video_Games",
    persist_directory=db_location,
    embedding_function=embeddings,
)

if add_documents:
    vectorstore.add_documents(documents=documents, ids=ids)

retriever = vectorstore.as_retriever(search_kwargs={"k": 10})