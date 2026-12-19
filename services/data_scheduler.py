
import time
import logging

from data_collector import collect_all_data

# Configure logging
logging.basicConfig(
    filename="data_collection.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_collection():
    """Run data collection and record the result."""

    try:
        results = collect_all_data()

        for provider, status in results.items():
            logging.info("%s: %s", provider, status)

        print("Data collection completed:", results)

    except Exception as error:
        logging.exception("Data collection failed")
        print("Collection error:", error)


if __name__ == "__main__":

    print("TeamPulse automatic data collector started.")

    while True:
        run_collection()

        print("Next collection in 6 hours.")

        # Wait for six hours
        time.sleep(6 * 60 * 60)
