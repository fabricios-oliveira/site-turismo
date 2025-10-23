# Este é o app_site.py (Projeto 2: site-turismo)

from flask import Flask, render_template
import requests # A biblioteca para fazer chamadas de API

# 1. Inicializa o aplicativo Flask
app = Flask(__name__)

# 2. Define a URL da API. 
#    Para conectar ao API Gateway, você deve substituir a URL local
#    pela URL pública que o seu Gateway de API fornece.
#    Exemplo: "https://sua-url-do-api-gateway.com"
API_SISTEMA_URL = "http://127.0.0.1:8000" # <- MUDE ESTA LINHA para a URL do seu API Gateway

API_PACOTES_ENDPOINT = "/api/pacotes"
# 3. Cria a rota principal (a página inicial do site)
@app.route("/")
def homepage():
    print("Site: Recebi um pedido para a homepage.")
    
    # 4. Tenta "conversar" com a API do sistema-turismo
    try:
        # Faz a chamada GET para a URL da sua outra API
        response = requests.get(f"{API_SISTEMA_URL}{API_PACOTES_ENDPOINT}")
        
        # Verifica se a API respondeu com sucesso (código 200)
        response.raise_for_status() 
        
        # Pega a resposta em JSON
        dados = response.json()
        pacotes = dados.get("pacotes", []) # Pega a lista de pacotes
        
        print(f"Site: Consegui dados da API: {pacotes}")
        
    except requests.RequestException as e:
        # Se a API (servidor da porta 8000) estiver desligada ou der erro
        print(f"Site: ERRO! Não consegui conectar na API. Erro: {e}")
        pacotes = [] # Define uma lista vazia para não quebrar o site

    # 5. Renderiza um arquivo HTML, passando a lista de pacotes para ele
    # (Vamos criar esse HTML no próximo passo)
    return render_template("homepage.html", lista_de_pacotes=pacotes)


# 6. Permite que a gente rode o site com o comando "python app_site.py"
if __name__ == "__main__":
    # Roda o servidor do SITE na porta 5000 (diferente da API)
    app.run(debug=True, port=5000)