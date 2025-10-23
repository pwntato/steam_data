# Steam Game Playtime Fetcher

This script fetches a user's Steam game inventory and playtimes and saves it to a JSON file.

## Setup

This project uses `pyenv` and `direnv` to manage the Python environment and environment variables.

1.  **Install pyenv and direnv.**

2.  **Set up the environment.**

    This project uses a `.python-version` file to specify the Python version, and an `.envrc` file to manage environment variables. Create a `.envrc` file in the root of the project and add the following lines:

    ```
    export STEAM_KEY="YOUR_STEAM_KEY"
    export STEAM_ID="YOUR_STEAM_ID"
    pyenv activate steam-data
    ```

    Replace `"YOUR_STEAM_KEY"` and `"YOUR_STEAM_ID"` with your actual Steam API key and Steam ID.

3.  **Allow direnv to load the environment.**

    Run the following command in your terminal:

    ```
    direnv allow .
    ```

## Installation

Once the environment is set up, install the required Python libraries:

```
pip install requests
```

## Usage

To run the script, execute the following command:

```
python steam_games.py
```

The script will fetch the game data and save it to a file named `game_time.json`.
