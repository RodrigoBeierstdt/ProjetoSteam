import requests


def get_most_played():

    url = "https://api.steampowered.com/ISteamChartsService/GetMostPlayedGames/v1/"
    response = requests.get(url, timeout=5)

    data = response.json()

    return data["response"]["ranks"]


def get_game_details(appid):

    try:

        url = f"https://store.steampowered.com/api/appdetails?appids={appid}&cc=br"
        response = requests.get(url, timeout=5)

        data = response.json()

        if str(appid) not in data:
            return None

        game_data = data[str(appid)]

        if not game_data["success"]:
            return None

        info = game_data["data"]

        name = info.get("name", "Desconhecido")

        if "price_overview" in info:
            price = info["price_overview"]["final_formatted"]
        else:
            price = "Grátis"

        # capa do jogo
        image = f"https://cdn.cloudflare.steamstatic.com/steam/apps/{appid}/header.jpg"

        # link do jogo
        link = f"https://store.steampowered.com/app/{appid}"

        return {
            "name": name,
            "price": price,
            "image": image,
            "link": link
        }

    except:
        return None


def get_top_games():

    games = get_most_played()

    results = []

    for game in games[:10]:

        appid = game["appid"]

        players = game.get("concurrent_in_game", "N/A")

        details = get_game_details(appid)

        if details:

            results.append({
                "name": details["name"],
                "players": players,
                "price": details["price"],
                "image": details["image"],
                "link": details["link"]
            })

    return results