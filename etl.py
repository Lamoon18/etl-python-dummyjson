import os
import json
import requests


def extract_data(endpoint):
    response = requests.get(endpoint)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro ao extrair dados da API: {response.status_code}")
        return None


def load_data(data, path):
    os.makedirs(path, exist_ok=True)
    id = data["id"]
    with open(f"{path}/{id}.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def loop_load_data(endpoint, path):
    i = 1
    while True:
        data = extract_data(endpoint + str(i))
        if data:
            load_data(data, path)
        else:
            print(f"Encerrado em: {endpoint}{i}")
            break
        i += 1


loop_load_data("https://dummyjson.com/users/", "users")
loop_load_data("https://dummyjson.com/products/", "products")