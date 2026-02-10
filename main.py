import requests
import os
from dotenv import load_dotenv


def get_game_list(rawg_token):
    url = f"https://api.rawg.io/api/games"
    params = {
        "key": rawg_token,
        "genres" : "strategy",
        "page_size" : 10,
        "metacritic" : "80, 100",
        "tags" : "multiplayer"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()


def main():
    load_dotenv()
    rawg_token = os.getenv("TOKEN")
    url_game = "https://rawg.io/games/"
    for game in get_game_list(rawg_token)['results']: 
        print(f"\nИмя игры: {game['name']}")
        print(f"Игра вышла: {game['released']}")
        print(f"Ссылка на игру:{url_game}{game['slug']}\n")
        url_screens = f"https://api.rawg.io/api/games/{game['id']}/screenshots"

        response = requests.get(url_screens, params={"key": rawg_token})
        response.raise_for_status()
        for screen in response.json()['results']:
            print(f"Cкриншоты игры:\n{screen['image']}")

        url_store = f"https://api.rawg.io/api/games/{game['id']}/stores"
        response = requests.get(url_store, params={"key": rawg_token})
        response.raise_for_status()
        for store in response.json()['results']:
            print(f"Магазины продающие игру {game['name']}:\n{store['url']}")


if __name__ == "__main__":
    main()