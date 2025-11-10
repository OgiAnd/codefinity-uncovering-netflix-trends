import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_titles.csv")

# df.info()

# Task 1
# Step 1: Filter rows where release_year is 2010 or later
# Task 1: Filter and clean data
df = df[df["release_year"] >= 2010]

# Step 2: Drop all rows with any missing values
df = df.dropna()

# Task 2
counts = df['release_year'].value_counts().sort_index()  # sort by year
print("Title counts by year (release_year: count):")
print(counts.to_dict())
# Task 2: Titles by year (already done)
# ...

plt.figure(figsize=(10, 6))
counts.plot(kind='bar', color='skyblue')
plt.title("Number of Titles by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Task 3: Duration distributions (already done)
# ...

max_year = counts.idxmax()
max_count = counts.max()
print(f"The year with the highest number of titles is {max_year} ({max_count} titles).")
# Task 4: Identify the five most common genres
# Split the 'listed_in' column on commas and explode into one genre per row
genre_series = df["listed_in"].str.split(", ").explode()

# Task 3: Separate Movie and TV Show durations
# Extract movie durations in minutes (convert "90 min" to integer 90)
movie_df = df[df["type"] == "Movie"].copy()
movie_df["duration_min"] = movie_df["duration"].str.replace(" min", "").astype(int)
# Count occurrences of each genre and select the top five
genre_counts = genre_series.value_counts()
top_five_genres = genre_counts.head(5)

# Extract TV show durations in seasons (convert "3 Seasons" or "1 Season" to integer)
tv_df = df[df["type"] == "TV Show"].copy()
tv_df["seasons"] = tv_df["duration"].str.replace(" Seasons", "").str.replace(" Season", "").astype(int)

print("Sample movie durations (minutes):", movie_df["duration_min"].head().tolist())
print("Sample TV show seasons:", tv_df["seasons"].head().tolist())

# Task 3 Visualization: Distribution of durations
plt.figure(figsize=(12, 5))

# Movie durations histogram
plt.subplot(1, 2, 1)
plt.hist(movie_df["duration_min"], bins=20, color='salmon', edgecolor='black')
mode_movie = movie_df["duration_min"].mode()[0]
plt.axvline(mode_movie, color='darkred', linestyle='--', label=f"Mode: {mode_movie} min")
plt.title("Movie Duration Distribution")
plt.xlabel("Duration (minutes)")
plt.ylabel("Frequency")
plt.legend()

# TV show seasons histogram
plt.subplot(1, 2, 2)
plt.hist(tv_df["seasons"], bins=range(1, tv_df["seasons"].max() + 2), 
         color='lightgreen', edgecolor='black', align='left')
mode_tv = tv_df["seasons"].mode()[0]
plt.axvline(mode_tv, color='green', linestyle='--', label=f"Mode: {mode_tv} seasons")
plt.title("TV Show Seasons Distribution")
plt.xlabel("Number of Seasons")
plt.ylabel("Frequency")
plt.xticks(range(1, tv_df["seasons"].max() + 1))
plt.legend()

# Count occurrences of each genre and select the top five
genre_counts = genre_series.value_counts()
top_five_genres = genre_counts.head(5)

plt.tight_layout()
plt.show()
print("Top five genres and their counts:")
print(top_five_genres.to_dict())