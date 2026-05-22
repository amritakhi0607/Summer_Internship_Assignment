from selenium.webdriver.common.by import By
import time


def search_tweets(driver, keyword):

    query = keyword.replace(" ", "%20")

    search_url = f"https://x.com/search?q={query}&src=typed_query"

    driver.get(search_url)

    input(
        f"\nLogin/check tweets for '{keyword}', "
        "then press ENTER..."
    )

    # ====================================
    # Auto Scroll Tweets
    # ====================================

    for _ in range(5):

        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(3)

    # ====================================
    # Extract Tweets
    # ====================================

    tweets = driver.find_elements(By.TAG_NAME, "article")

    return tweets