from selenium.webdriver.common.by import By


def extract_tweet_data(tweet, keyword):

    try:

        tweet_text = tweet.text

        # ====================================
        # Username
        # ====================================

        try:
            username = tweet.find_element(
                By.XPATH,
                './/span[contains(text(),"@")]'
            ).text

        except:
            username = "Not Found"


        # ====================================
        # Tweet Link
        # ====================================

        tweet_link = "Not Found"

        for link in tweet.find_elements(By.TAG_NAME, "a"):

            href = link.get_attribute("href")

            if href and "/status/" in href:

                tweet_link = href
                break


        # ====================================
        # Timestamp
        # ====================================

        try:
            timestamp = tweet.find_element(
                By.TAG_NAME,
                "time"
            ).get_attribute("datetime")

        except:
            timestamp = "Not Found"


        # ====================================
        # Media Link
        # ====================================

        media_link = "Not Found"

        try:

            media_elements = tweet.find_elements(
                By.TAG_NAME,
                "video"
            )

            if len(media_elements) > 0:

                media_link = media_elements[0].get_attribute("src")

        except:
            pass


        # ====================================
        # Engagement Stats
        # ====================================

        replies = "0"
        reposts = "0"
        likes = "0"
        views = "0"

        try:

            buttons = tweet.find_elements(By.CSS_SELECTOR, '[role="button"]')

            values = []

            for button in buttons:

                text = button.text.strip()

                if text:
                    values.append(text)

            if len(values) >= 4:

                replies = values[-4]
                reposts = values[-3]
                likes = values[-2]
                views = values[-1]

        except:
            pass


        # ====================================
        # Return Structured Data
        # ====================================

        return {

            "keyword": keyword,
            "username": username,
            "tweet_text": tweet_text,
            "tweet_link": tweet_link,
            "media_link": media_link,
            "timestamp": timestamp,
            "replies": replies,
            "reposts": reposts,
            "likes": likes,
            "views": views
        }

    except Exception as e:

        print("Extraction Error:", e)

        return None