import os
import requests
import json

def get_owned_games(api_key, steam_id):
    """
    Fetches the owned games for a Steam user.
    """
    url = f"http://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/?key={api_key}&steamid={steam_id}&format=json&include_appinfo=1"
    response = requests.get(url)
    response.raise_for_status()  # Raise an exception for bad status codes
    return response.json()

def main():
    """
    Main function to fetch and print game playtimes.
    """
    api_key = os.environ.get("STEAM_KEY")
    if not api_key:
        print("Error: STEAM_KEY environment variable not set.")
        return

    steam_id = os.environ.get("STEAM_ID")
    if not steam_id:
        print("Error: STEAM_ID environment variable not set.")
        return

    try:
        data = get_owned_games(api_key, steam_id)
        games = data.get("response", {}).get("games", [])

        # Sort games by playtime in descending order
        sorted_games = sorted(games, key=lambda x: x.get("playtime_forever", 0), reverse=True)

        game_playtimes = []
        for game in sorted_games:
            game_playtimes.append({
                "title": game.get("name"),
                "hours_played": round(game.get("playtime_forever", 0) / 60, 2)
            })

        with open("game_time.json", "w") as f:
            json.dump(game_playtimes, f, indent=4)

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from Steam API: {e}")
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON response from Steam API.")


if __name__ == "__main__":
    main()
