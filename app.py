import os
import paypalrestsdk
from flask import Flask, redirect, url_for, render_template, request
from dotenv import load_dotenv

load_dotenv() # Carrega as variáveis do .env

app = Flask(__name__)

# --- Configuração do SDK do PayPal ---
paypalrestsdk.configure({
    "mode": os.getenv('PAYPAL_MODE'), # "sandbox" ou "live"
    "client_id": os.getenv('PAYPAL_CLIENT_ID'),
    "client_secret": os.getenv('PAYPAL_CLIENT_SECRET')
})

# --- Rota Principal ---
@app.route('/')
def index():
    return render_template('index.html')

# --- Rota para Iniciar o Pagamento ---
@app.route('/pay')
def pay():
    # Cria a estrutura do pagamento
    payment = paypalrestsdk.Payment({
        "intent": "sale",
        "payer": {
            "payment_method": "paypal"
        },
        "redirect_urls": {
            "return_url": url_for('success', _external=True),
            "cancel_url": url_for('cancel', _external=True)
        },
        "transactions": [{
            "item_list": {
                "items": [{
                    "name": "Produto Exemplo",
                    "sku": "001",
                    "price": "5.00",
                    "currency": "USD",
                    "quantity": 1
                }]
            },
            "amount": {
                "total": "5.00",
                "currency": "USD"
            },
            "description": "Uma descrição para o produto."
        }]
    })

    # Cria o pagamento na API do PayPal
    if payment.create():
        # Se criado com sucesso, encontra o link de aprovação e redireciona o usuário
        for link in payment.links:
            if link.rel == "approval_url":
                approval_url = str(link.href)
                return redirect(approval_url)
    else:
        # Se houver erro, exibe o erro
        print(payment.error)
        return "Erro ao criar pagamento."

# --- Rota de Sucesso (após aprovação do usuário no PayPal) ---
@app.route('/success')
def success():
    payment_id = request.args.get('paymentId')
    payer_id = request.args.get('PayerID')

    # Encontra o pagamento
    payment = paypalrestsdk.Payment.find(payment_id)

    # Executa o pagamento (confirma a transação)
    if payment.execute({"payer_id": payer_id}):
        return render_template('success.html')
    else:
        print(payment.error)
        return "Erro ao executar pagamento."

# --- Rota de Cancelamento ---
@app.route('/cancel')
def cancel():
    return render_template('cancel.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)