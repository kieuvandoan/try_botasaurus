from botasaurus.browser import browser, Driver


@browser
def scrape_heading_task(driver: Driver, data):
    # Visit the Omkar Cloud website
    driver.get("https://www.rakumachi.jp/")

    # Retrieve the heading element's text
    number_bukken = driver.get_text("span#js-propertySearchFormCount")

    # Save the data as a JSON file in output/scrape_heading_task.json
    return {
        "number_bukken": number_bukken
    }


# Initiate the web scraping task
scrape_heading_task()