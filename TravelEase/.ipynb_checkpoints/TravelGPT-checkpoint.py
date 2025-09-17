import pandas as pd
import torch
import numpy as np
from transformers import BertTokenizer, BertModel
from sklearn.metrics.pairwise import cosine_similarity
from joblib import load
import openai
import PyPDF2

class ChatGenerator:
    def __init__(self, openai_api_key):
        # Load OpenAI and BERT models
        openai.api_key = openai_api_key
            
    def chat(self, query, dataset):
        # Combine query and retrieved document content for response generation
        #Gabungin Query dengan text yang udah di extract dari PDF. Tapi karena ada batas maksimal Query GPT API, jadi masing2 file pdf hanya dimasukkan 500 words pertama saja.

        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Here is the information you need:" + dataset + "Answer with less than 300 words."},
                {"role": "user", "content": query}
            ],
            max_tokens=250,
            temperature=0.5
        )
        #Suruh GPT bikinin response & recommendation dari 3 file yang sudah di retrieve & dimasukkan ke GPT barusan.

        return {
            "response": response.choices[0].message.content,
        }