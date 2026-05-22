import undetected_chromedriver as uc
import pandas as pd
import time

from scraper.scraper import search_tweets
from scraper.parser import extract_tweet_data
from scraper.downloader import download_media
from scraper.utils import create_folder


# ====================================
# Open Browser
# ====================================

driver = uc.Chrome(version_main=148)

driver.get("https://x.com")

print("X Homepage Opened Successfully")

time.sleep(5)


# ====================================
# Read Keywords
# ====================================

with open("keywords.txt", "r") as f:

    keywords = f.read().splitlines()


# ====================================
# Process Keywords
# ====================================

for keyword in keywords:

    print(f"\nSearching Tweets for: {keyword}")

    folder = create_folder(keyword)

    tweets = search_tweets(driver, keyword)

    tweets_data = []


    # ====================================
    # Process Tweets
    # ====================================

    for i, tweet in enumerate(tweets[:10], start=1):

        data = extract_tweet_data(tweet, keyword)

        if data:

            tweets_data.append(data)

            print("\n============================\n")

            print("Keyword:", data["keyword"])
            print("Username:", data["username"])
            print("Timestamp:", data["timestamp"])

 


    # ====================================
    # Save CSV + JSON
    # ====================================

    df = pd.DataFrame(tweets_data)

    df.drop_duplicates(

        subset=["tweet_link"],

        inplace=True
    )

    df.to_csv(

        f"{folder}/tweets.csv",

        index=False
    )

    df.to_json(

        f"{folder}/tweets.json",

        orient="records",

        indent=4
    )

    print(f"\nSaved Data for {keyword}")


# ====================================
# Close Browser
# ====================================

input("\nPress ENTER to close browser...")

driver.quit()