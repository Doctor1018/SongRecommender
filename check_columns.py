# check_columns.py
import pandas as pd

# --- IMPORTANT ---
# Change these to your actual CSV filenames
file_path_1 = 'high_popularity_spotify_data.csv'  # <-- CHANGE THIS
file_path_2 = 'low_popularity_spotify_data.csv' # <-- CHANGE THIS
# ---

try:
    print("="*60)
    print(f"COLUMNS FOR THE FIRST FILE ({file_path_1}):")
    print("="*60)
    # Read only the header row to get column names
    df1_cols = pd.read_csv(file_path_1, nrows=0).columns.tolist()
    print(df1_cols)
    print("\n")

    print("="*60)
    print(f"COLUMNS FOR THE SECOND FILE ({file_path_2}):")
    print("="*60)
    # Read only the header row to get column names
    df2_cols = pd.read_csv(file_path_2, nrows=0).columns.tolist()
    print(df2_cols)
    print("="*60)

except FileNotFoundError as e:
    print(f"\nERROR: File not found -> {e}")
    print("Please make sure the filenames are correct.")
except Exception as e:
    print(f"An error occurred: {e}")