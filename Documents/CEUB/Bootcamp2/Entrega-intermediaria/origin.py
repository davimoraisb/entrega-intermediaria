import requests

def buscar_clima():
    api_key = "4107e3a6"
    
    print("=== Consulta de Clima ===")
    cidade = input("Digite a cidade (ex: Brasilia,DF): ").strip()

    url = f"https://api.hgbrasil.com/weather?key={api_key}&city_name={cidade}"

    try:
        resposta = requests.get(url)
        dados = resposta.json()
        
        if 'results' in dados:
            resultados = dados['results']
            
            print("-" * 30)
            print(f"📍 Cidade Retornada: {resultados['city']}")
            print(f"🌡️ Temperatura: {resultados['temp']}°C")
            print(f"☁️ Condição: {resultados['description']}")
            print(f"💨 Velocidade do vento: {resultados['wind_speedy']}")
            print("-" * 30)
        else:
            print("Erro: Estrutura de dados inválida.")

    except Exception as e:
        print(f"Erro na conexão: {e}")

if __name__ == "__main__":
    buscar_clima()