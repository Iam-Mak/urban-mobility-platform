from pathlib import Path
from urllib.error import HTTPError, URLError
import urllib.request
import calendar
import argparse

BASE_URL = (
    "https://data.smartdublin.ie/"
    "dublinbikes-api/bikes/dublin_bikes/historical/stations.csv"
)


def ingest_dublin_bikes(year: int, month: int) -> None:
    days_in_month = calendar.monthrange(year, month)[1]

    start_date = f"{year}-{month:02d}-01"
    end_date = f"{year}-{month:02d}-{days_in_month:02d}"

    output_dir = Path(f"data/raw/dublin_bikes/" f"year={year}/month={month:02d}")

    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"dublin_bikes_{year}_{month:02d}.csv"

    if output_file.exists():
        print(f"File already exists: {output_file}")
        return

    url = f"{BASE_URL}?dt_start={start_date}&dt_end={end_date}"

    try:
        urllib.request.urlretrieve(url, output_file)

        print(f"Ingested: {start_date} to {end_date}")
        print(f"Output: {output_file}")

    except HTTPError as e:
        print(f"HTTP error: {e.code} - {e.reason}")

    except URLError as e:
        print(f"Connection error: {e.reason}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest historical Dublin Bikes data")

    parser.add_argument("--year", type=int, required=True, help="Year to ingest")

    parser.add_argument("--month", type=int, required=True, help="Month to ingest")

    args = parser.parse_args()

    ingest_dublin_bikes(args.year, args.month)
