import requests

def test_api():
    api_key = "410e3a6"
    cidade = "São Paulo, SP"
    url = f"https://api.hgbrasil.com/weather?key={api_key}&city_name={cidade}"
    reposta = requests.get(url)

    assert reposta.status_code == 200, "A resposta da API não foi bem sucedida"

    dados = reposta.json()
    assert "results" in dados, "a estrutura do json mudou ou está incorreta"

    print("Teste da API concluído com sucesso!")

if __name__ == "__main__":  test_api()