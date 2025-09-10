# -*- coding: utf-8 -*-
"""
Song Adder Tool (Updated)

This script now appends new songs directly to the existing
'low_popularity_spotify_data.csv' file, matching its column structure.
"""
import csv
import os

# --- Configuration ---
# We will now write directly to one of the original data files.
OUTPUT_CSV_FILE = 'low_popularity_spotify_data.csv'

# --- Full CSV Header ---
# This header matches the columns in your 'low_popularity_spotify_data.csv' file.
# The script will only ask for the data we can get, and the rest will be left blank.
CSV_HEADER = [
    'time_signature', 'key', 'playlist_genre', 'speechiness', 'instrumentalness',
    'track_analysis_url', 'duration_ms', 'energy', 'playlist_name', 'track_uri',
    'danceability', 'track_name', 'mode', 'uri', 'type', 'track_id',
    'audio_features', 'playlist_id', 'liveness', 'tempo', 'acousticness',
    'loudness', 'track_album_name', 'track_artist' # Added artist to be safe
]

# --- Helper function for clean titles ---
def print_header(title):
    print("\n" + "=" * 50)
    print(f"      {title}")
    print("=" * 50)

# --- Main function to get user input ---
def get_song_details_from_user():
    """Prompts the user for all necessary song details and returns them as a dictionary."""
    print("\nPlease provide the following details for the new song.")
    print("You can get these from a site like TuneBat.")
    
    song_details = {}
    
    # Prompts for the 13 core attributes we can find online.
    prompts = [
        ("Track Name", "track_name", str),
        ("Artist Name", "track_artist", str),
        ("Album Name", "track_album_name", str), # Added Album Name
        ("Energy (e.g., 0.56)", "energy", float),
        ("Danceability (e.g., 0.63)", "danceability", float),
        ("Tempo / BPM (e.g., 94)", "tempo", float),
        ("Loudness in dB (e.g., -6)", "loudness", float),
        ("Liveness (e.g., 0.11)", "liveness", float),
        ("Acousticness (e.g., 0.15)", "acousticness", float),
        ("Duration in milliseconds (e.g., 244000)", "duration_ms", int),
        ("Speechiness (e.g., 0.03)", "speechiness", float),
        ("Instrumentalness (e.g., 0)", "instrumentalness", float),
        ("Key (e.g., 0 for C)", "key", int),
        ("Mode (0 for Minor, 1 for Major)", "mode", int)
    ]
    
    for prompt_text, key, data_type in prompts:
        while True:
            try:
                # For non-essential text fields, allow them to be blank
                if data_type is str:
                    value = input(f"  - {prompt_text}: ")
                    song_details[key] = value
                    break
                else: # For numbers, require a valid input
                    value = input(f"  - {prompt_text}: ")
                    song_details[key] = data_type(value)
                    break
            except ValueError:
                print(f"    ! Invalid input. Please enter a valid number for {prompt_text}.")

    return song_details

# --- Function to write to CSV ---
def append_to_csv(song_details):
    """Appends a new row with the song details to the CSV file."""
    
    # Check if the file exists. If it doesn't, we can't append.
    if not os.path.isfile(OUTPUT_CSV_FILE):
        print(f"\nERROR: The file '{OUTPUT_CSV_FILE}' was not found.")
        print("Please make sure this script is in the same folder as your data files.")
        return

    try:
        # Open the file in 'append' mode ('a').
        with open(OUTPUT_CSV_FILE, 'a', newline='', encoding='utf-8') as f:
            # DictWriter is great because it will match our data to the correct column
            # using the header. Any key in song_details that is not in the header is ignored.
            # Any column in the header that is not in song_details is left blank.
            writer = csv.DictWriter(f, fieldnames=CSV_HEADER, extrasaction='ignore')
            
            # We do NOT write a header, because the file already has one.
            writer.writerow(song_details)
            
        print(f"\n---> Success! '{song_details['track_name']}' has been added to {OUTPUT_CSV_FILE}")
    except IOError as e:
        print(f"\nERROR: Could not write to file. {e}")


# --- Main Loop ---
if __name__ == "__main__":
    print_header("Add a New Song to Your Dataset")
    
    while True:
        new_song = get_song_details_from_user()
        append_to_csv(new_song)
        
        another = input("\nAdd another song? (yes/no): ").lower()
        if another != 'yes':
            print("Goodbye!")
            break
