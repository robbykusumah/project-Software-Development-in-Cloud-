from flask import Flask, request, jsonify
from TravelGPT import ChatGenerator
import pandas as pd
import os
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
import phpserialize
import json

app = Flask(__name__)
chatbot = ChatGenerator(openai_api_key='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')

@app.route('/chat', methods=['POST'])
def chat():
    dataset = ""
    with open('dataset.txt', 'r', encoding='utf-8') as file:
        dataset = file.read()
    query = request.json.get('query')
    #Dapetin Query dari user dari Laravel.
    result = chatbot.chat(query, dataset)
    #Pakein function search_pdf_with_gpt untuk dapetin hasilnya.

    # Prepare JSON-serializable response
    json_result = {
        "response": result["response"],
    }
    
    return jsonify(json_result)

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000, debug=True)
    #Bikin koneksi ke port 5000.