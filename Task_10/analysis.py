import pandas as pd
import matplotlib.pyplot as plt
from glob import glob


# ====================================
# Read All CSV Files
# ====================================

csv_files = glob(
    "../Task_8_9/data/videos/*/tweets.csv"
)

all_data = []

for file in csv_files:

    try:

        df = pd.read_csv(file)

        all_data.append(df)

    except Exception as e:

        print("File Read Error:", e)


# ====================================
# Merge All Data
# ====================================

merged_df = pd.concat(
    all_data,
    ignore_index=True
)

print("\nAll CSV Files Merged Successfully")


# ====================================
# Remove Duplicates
# ====================================

merged_df.drop_duplicates(
    subset=["tweet_link"],
    inplace=True
)


# ====================================
# Clean Likes Column
# ====================================

merged_df["likes"] = merged_df["likes"].astype(str)

merged_df["likes"] = (
    merged_df["likes"]
    .str.replace("K", "000", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("Not Found", "0", regex=False)
)

merged_df["likes"] = pd.to_numeric(
    merged_df["likes"],
    errors="coerce"
)

merged_df["likes"] = merged_df["likes"].fillna(0)

merged_df["likes"] = merged_df["likes"].astype(float)


# ====================================
# Basic Statistics
# ====================================

total_posts = len(merged_df)

unique_creators = merged_df["username"].nunique()

most_common_keywords = merged_df["keyword"].value_counts()

average_likes = merged_df["likes"].mean()

top_posts = merged_df.sort_values(
    by="likes",
    ascending=False
).head(5)


# ====================================
# Visualization 1
# Keyword Frequency
# ====================================

plt.figure(figsize=(10, 6))

most_common_keywords.plot(kind="bar")

plt.title("Most Common Keywords")

plt.xlabel("Keywords")

plt.ylabel("Number of Tweets")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "visualizations/keyword_frequency.png"
)

plt.close()


# ====================================
# Visualization 2
# Likes Distribution
# ====================================

plt.figure(figsize=(10, 6))

merged_df["likes"].hist(bins=20)

plt.title("Likes Distribution")

plt.xlabel("Likes")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    "visualizations/likes_distribution.png"
)

plt.close()


# ====================================
# Save Summary Report
# ====================================

with open(
    "summary_report.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write("TASK 10 - DATA SUMMARY REPORT\n")

    f.write("=" * 50 + "\n\n")

    f.write(
        f"Total Posts Collected: {total_posts}\n"
    )

    f.write(
        f"Total Unique Creators: {unique_creators}\n"
    )

    f.write(
        f"Average Likes: {average_likes:.2f}\n\n"
    )

    f.write("Most Common Keywords:\n\n")

    f.write(str(most_common_keywords))

    f.write("\n\n")

    f.write("Top Performing Posts:\n\n")

    f.write(
        top_posts[
            [
                "username",
                "tweet_text",
                "likes",
                "tweet_link"
            ]
        ].to_string()
    )


print("\nSummary Report Generated Successfully")

print("\nVisualizations Saved Successfully")