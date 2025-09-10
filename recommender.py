# -*- coding: utf-8 -*-
"""
Song Recommender System for VS Code (Optimized for Large Local Files).

This script defines column names for two separate CSV files, merges them,
and builds a content-based recommendation model.
"""

import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics.pairwise import cosine_similarity

# --- 1. Define Columns, Data Types, and Load Datasets ---

# IMPORTANT: Update the file names to match your dataset files.
# These files should be in the same folder as this script.
file_path_1 = 'high_popularity_spotify_data.csv'  # <-- CHANGE THIS
file_path_2 = 'low_popularity_spotify_data.csv' # <-- CHANGE THIS

# --- Column Definitions ---
# These lists are based on the headings you provided.

file_1_cols = [
    'energy', 'tempo', 'danceability', 'playlist_genre', 'loudness', 'liveness',
    'duration_ms', 'time_signature', 'acousticness', 'key', 'speechiness',
    'instrumentalness', 'track_id', 'track_name', 'album_name', 'playlist_id',
    'track_uri', 'track_analysis_url', 'uri', 'playlist_name', 'mode'
]

file_2_cols = [
    'time_signature', 'key', 'playlist_genre', 'speechiness', 'instrumentalness',
    'track_analysis_url', 'duration_ms', 'energy', 'playlist_name', 'track_uri',
    'danceability', 'track_name', 'mode', 'uri', 'type', 'track_id',
    'audio_features', 'playlist_id', 'liveness', 'tempo', 'acousticness',
    'loudness', 'track_album_name'
]

# --- Memory Optimization ---
# Using 'category' dtype for text columns with many repeating values saves a lot of RAM.
# We define this for columns that are likely to have duplicates.
category_cols = [
    'playlist_genre', 'key', 'mode', 'time_signature', 'track_name',
    'album_name', 'playlist_id', 'playlist_name', 'type', 'track_album_name'
]
# Create dtype dictionaries for pandas
dtype_1 = {col: 'category' for col in file_1_cols if col in category_cols}
dtype_2 = {col: 'category' for col in file_2_cols if col in category_cols}


try:
    print("Loading datasets from local files...")
    # Load the CSVs using only the columns we need and our memory-efficient dtypes
    df1 = pd.read_csv(file_path_1, usecols=file_1_cols, dtype=dtype_1)
    df2 = pd.read_csv(file_path_2, usecols=file_2_cols, dtype=dtype_2)
    print("Datasets loaded successfully.")

    # Merge the two dataframes on the common 'track_id' column.
    df = pd.merge(df1, df2, on='track_id', how='inner', suffixes=('_file1', '_file2'))
    print("Datasets merged successfully.")
    print("Memory usage of merged dataframe:")
    df.info(memory_usage='deep')

except FileNotFoundError as e:
    print(f"\nERROR: File not found -> {e}")
    print("Please make sure your CSV files are in the same folder as the script and the filenames are correct.")
    exit()
except ValueError as e:
    print(f"\nERROR: A column was not found in one of the files -> {e}")
    print("Please check that the column lists above perfectly match your CSV files.")
    exit()


# --- 2. Data Cleaning and Feature Selection ---

feature_cols = [
    'energy', 'tempo', 'danceability', 'loudness', 'liveness',
    'duration_ms', 'acousticness', 'key', 'speechiness',
    'instrumentalness', 'mode'
]
track_name_col = 'track_name'

try:
    # Use the columns from file 1 by default (e.g., 'energy_file1')
    model_cols = [track_name_col + '_file1'] + [col + '_file1' for col in feature_cols]
    df_model = df[model_cols].copy()

    # Rename columns to be simpler (e.g., 'energy_file1' -> 'energy')
    df_model.columns = [track_name_col] + feature_cols

    df_model.dropna(inplace=True)
    df_model.drop_duplicates(subset=[track_name_col], keep='first', inplace=True)
    df_model.set_index(track_name_col, inplace=True)

    print(f"\nWorking with {len(df_model)} unique tracks and {len(feature_cols)} features.")

except KeyError:
    print("\nKeyError: A required column was not found after merging.")
    print("This can happen if a column like 'energy' or 'track_name' is missing from file 1.")
    exit()


# --- 3. Build the Recommendation Model ---

print("\nBuilding recommendation model...")
scaler = MinMaxScaler()
features_scaled = scaler.fit_transform(df_model)
cosine_sim = cosine_similarity(features_scaled)
indices = pd.Series(df_model.index, index=df_model.index)
print("Model built successfully!")


# --- 4. The Recommendation Function ---

def get_song_recommendations(liked_songs, min_songs=5):
    if len(liked_songs) < min_songs:
        return f"Please provide at least {min_songs} songs to get a good recommendation."

    liked_indices = [indices[title] for title in liked_songs if title in indices]

    if not liked_indices:
        return "Sorry, none of the songs you liked are in our dataset. Try some others."

    combined_sim_scores = cosine_sim[liked_indices].mean(axis=0)
    sim_scores_list = sorted(list(enumerate(combined_sim_scores)), key=lambda x: x[1], reverse=True)
    sim_scores_list = sim_scores_list[1:16]
    recommended_song_indices = [i[0] for i in sim_scores_list]
    recommended_songs = df_model.index[recommended_song_indices].tolist()
    final_recommendations = [song for song in recommended_songs if song not in liked_songs]
    return final_recommendations[:10]


# --- 5. Example Usage ---
# IMPORTANT: Find some actual song titles from your dataset to use here.
my_favorite_songs = [
    'Song Title 1 From Your File', 'Song Title 2 From Your File',
    'Song Title 3 From Your File', 'Song Title 4 From Your File',
    'Song Title 5 From Your File'
]
recommendations = get_song_recommendations(my_favorite_songs)

print("\n" + "="*50)
print(f"Since you like: {', '.join(my_favorite_songs)}")
print("\nBased on their musical features, you might also enjoy:")
print("="*50)
if isinstance(recommendations, list):
    for i, song in enumerate(recommendations):
        print(f"{i+1}. {song}")
else:
    print(recommendations)
print("="*50)
