from flask import Flask, request, jsonify
import openai
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow requests from your frontend

openai.api_key = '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'

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    
    response = openai.ChatCompletion.create(
        model='gpt-4o',
        messages=[
            {"role": "system", "content": "You are a helpful voice assistant that handles registration and booking inquiries for a company website."},
            {"role": "user", "content": user_message}
        ]
    )

    reply = response['choices'][0]['message']['content']
    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(port=5000)
