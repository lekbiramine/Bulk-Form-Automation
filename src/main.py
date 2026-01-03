from form_automation import init_browser, submit_form, logger
import pandas as pd
import os 

def main():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_PATH = os.path.join(BASE_DIR, "data", "input.csv")

    df = pd.read_csv(DATA_PATH)

    total_records = len(df)
    success_count = 0
    failure_count = 0

    driver = init_browser(headless=False)

    try:
        for _, record in df.iterrows():
            success = submit_form(driver, record)

            if success:
                success_count += 1
            else:
                failure_count += 1
    finally:
        driver.quit()

    success_rate = (success_count / total_records) * 100 if total_records else 0

    logger.info("========== RUN SUMMARY ==========")
    logger.info("Total records   : %d", total_records)
    logger.info("Successful      : %d", success_count)
    logger.info("Failed          : %d", failure_count)
    logger.info("Success rate    : %.2f%%", success_rate)
    logger.info("=================================")
        
if __name__ == "__main__":
    main()