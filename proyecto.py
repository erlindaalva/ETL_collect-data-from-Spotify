"""
Spotify Playlist Analysis for Latin America

This script:
1. Authenticates with the Spotify API using credentials stored in a .env file.
2. Extracts tracks from the official Spotify Top 50 playlists of several Latin American countries.
3. Collects key information such as track position, song name, artist(s), popularity, and country.
4. Loads the data into a Pandas DataFrame for analysis.
5. Uses SQL queries (via pandasql) to filter the top 10 songs per country.
6. Saves the final dataset into a CSV file for further use.
"""

import os
import spotipy
import pandas as pd
import pandasql as ps
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv


# ==============================
# 1. Load environment credentials
# ==============================

# Load Spotify API credentials from the .env file
load_dotenv()

client_id = os.getenv("client_id")
client_secret = os.getenv("client_secret")

# Authenticate with Spotify using Client Credentials flow
client_credentials_manager = SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
)
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)


# ==============================
# 2. Define playlists by country
# ==============================

# Dictionary with playlist IDs (Top 50) mapped to their respective country names
playlists = {
    '3nFw4Xx5YmbR9MQ7IcbksH': 'Alemania',
    '0FeZHvaLmeMP5dT47oS5Kn': 'Islandia' 
}

# ==============================
# 3. Extract track data from playlists
# ==============================

# List to store track information
tracks_data = []

# Iterate over each playlist and collect track details
for playlist_id, country in playlists.items():
    results = sp.playlist_tracks(playlist_id)
    
    for i, item in enumerate(results['items']):
        track = item['track']
        track_info = {
            "Position": i + 1,
            "Song Name": track["name"],
            "Artist(s)": ", ".join([artist["name"] for artist in track["artists"]]),
            "Popularity": track["popularity"],
            "Country": country
        }
        tracks_data.append(track_info)


# ==============================
# 4. Create DataFrame
# ==============================

df_tracks = pd.DataFrame(tracks_data)

# Show raw data
print(df_tracks)

# Sort values by Country and Position
df_sorted = df_tracks.sort_values(by=["Country", "Position"])


# ==============================
# 5. Query top 10 songs per country using SQL
# ==============================

query = """
SELECT * FROM df_tracks
WHERE Country IN ( 'Alemania', 'Islandia')
AND Position IN (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
ORDER BY Country, Position
"""

top_vikingo_sql = ps.sqldf(query, locals())


# ==============================
# 6. Export results
# ==============================

# Save filtered results to CSV file
output_file = "top_vikingo.csv"
top_vikingo_sql.to_csv(output_file, index=False)

print(f"Data saved to file: {output_file}")
print(top_vikingo_sql)
