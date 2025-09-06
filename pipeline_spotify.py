"""
Basic pipeline using Spotipy and Pandas to retrieve artist information from Spotify.

This script:
1. Authenticates with the Spotify API using credentials stored in a .env file.
2. Searches for an artist on Spotify.
3. Extracts the artist's name, popularity, and follower count.
4. Stores the results in a Pandas DataFrame.
"""

import os
import pandas as pd
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv


# ==============================
# 1. Load environment credentials
# ==============================

# Load variables from the .env file (client_id, client_secret)
load_dotenv()

client_id = os.getenv("client_id")
client_secret = os.getenv("client_secret")

# Create the credentials manager to authenticate with the Spotify API
client_credentials_manager = SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
)

# Initialize Spotify client with authentication
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

# ==============================
# 2. Artist search
# ==============================

# Artist name to search for
artist_name = "Dimash"

# Perform search filtered by resource type (artist)
result = sp.search(q=f"artist:{artist_name}", type="artist")

# Extract list of found artists
artists = result["artists"]["items"]

# ==============================
# 3. Process search results
# ==============================

# Create a list to store artist data
artist_list = []

for artist in artists:
    name = artist["name"]
    popularity = artist["popularity"]
    followers = artist["followers"]["total"]

    # Append each artist record to the list
    artist_list.append([name, popularity, followers])


# ==============================
# 4. Export results to DataFrame
# ==============================

# Create a Pandas DataFrame with the corresponding columns
df_artists = pd.DataFrame(artist_list, columns=["name", "popularity", "followers"])

# Display results
print(df_artists)