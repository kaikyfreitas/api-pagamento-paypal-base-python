# API Base para Pagamentos com PayPal (Python + Flask)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-2.2-lightgrey?logo=flask)
![PayPal](https://img.shields.io/badge/PayPal-API-003087?logo=paypal)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

Uma aplicação base que demonstra a integração de um fluxo de pagamento utilizando a API REST do PayPal com um backend em Python, usando o microframework Flask. O fluxo é baseado em redirecionamentos, onde o usuário é enviado ao site do PayPal para aprovar a compra e depois retorna para a aplicação.

## ✨ Features

-   **Fluxo de Redirecionamento:** Implementa o fluxo padrão do PayPal de criar um pagamento, obter aprovação do usuário e executar a transação.
-   **SDK do PayPal:** Utiliza o SDK oficial (`paypalrestsdk`) para facilitar a comunicação com a API.
-   **Backend com Flask:** Demonstra como estruturar rotas para iniciar, confirmar e cancelar pagamentos.
-   **Ambiente de Testes (Sandbox):** Configurado para usar o ambiente de Sandbox do PayPal, permitindo testes seguros sem transações reais.
-   **Gerenciamento de Credenciais:** Utiliza um arquivo `.env` para armazenar o Client ID e o Client Secret de forma segura.

## 📦 Instalação e Configuração

1.  **Crie uma App no PayPal Developer:**
    -   Acesse o [PayPal Developer Dashboard](https://developer.paypal.com/).
    -   Crie uma nova App no ambiente **Sandbox** para obter seu `Client ID` e `Client Secret`.

2.  **Clone o repositório e crie o ambiente virtual:**
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd api-pagamento-paypal-base-python
    python -m venv venv
    .\venv\Scripts\Activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure suas credenciais:**
    -   Crie um arquivo `.env` na raiz do projeto.
    -   Adicione suas credenciais do Sandbox:
    ```
    PAYPAL_MODE=sandbox
    PAYPAL_CLIENT_ID=SEU_CLIENT_ID_DO_PAYPAL_AQUI
    PAYPAL_CLIENT_SECRET=SEU_CLIENT_SECRET_DO_PAYPAL_AQUI
    ```

## ▶️ Como Executar

Com o ambiente virtual ativo, inicie o servidor Flask:
```bash
python app.py