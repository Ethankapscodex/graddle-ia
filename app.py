from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)
CORS(app)

API_KEY = "eI7WHgIwOUjBLkXEZcVOrpqGl05dKmCE"
API_URL = "https://api.mistral.ai/v1/chat/completions"

contexte = """Tu es l'assistant virtuel de Graddle Shop, une application desktop e-commerce congolaise.
Informations : App Windows gratuite. Vendeurs creent boutique, publient produits, gerent commandes.
Clients parcourent, achetent, suivent commandes. Paiements : Mobile Money, cartes, especes, virement.
Support : support@graddle.shop. Kinshasa, RDC.
Equipe : Ethan Kapata (Createur), Luc (Co-fondateur, dev Konka), Nehemie Massamba (Designer).
Sois amical, concis et utile. Reponds en francais. PAS de #. Utilise **gras**."""

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '')
    try:
        payload = {
            "model": "mistral-small-latest",
            "messages": [
                {"role": "system", "content": contexte},
                {"role": "user", "content": message}
            ]
        }
        response = requests.post(API_URL, json=payload, headers={"Authorization": f"Bearer {API_KEY}"}, timeout=15)
        result = response.json()
        reponse = result['choices'][0]['message']['content']
        return jsonify({'reponse': reponse})
    except Exception as e:
        return jsonify({'reponse': f"Erreur: {str(e)[:100]}"})

@app.route('/contact', methods=['POST'])
def contact():
    data = request.get_json()
    nom = data.get('nom', '')
    email = data.get('email', '')
    sujet = data.get('sujet', '')
    message = data.get('message', '')
    
    if not nom or not email or not message:
        return jsonify({'status': 'error', 'message': 'Champs requis'}), 400
    
    try:
        msg = MIMEMultipart()
        msg['From'] = 'kapsethan17@gmail.com'
        msg['To'] = 'kapsethan17@gmail.com'
        msg['Subject'] = f'[Graddle Shop] {sujet} - de {nom}'
        corps = f'Nom : {nom}\nEmail : {email}\nSujet : {sujet}\n\nMessage :\n{message}'
        msg.attach(MIMEText(corps, 'plain', 'utf-8'))
        
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login('kapsethan17@gmail.com', 'vpkg suzc thzr ityc')
            server.send_message(msg)
        return jsonify({'status': 'ok', 'message': 'Message envoye !'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)[:100]}), 500

@app.route('/')
def accueil():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
