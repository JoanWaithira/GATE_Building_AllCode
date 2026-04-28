from __future__ import annotations

from pathlib import Path

import pandas as pd

from app.utils.openweather_client import build_client_from_env


RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

FORECAST_FILE = RAW_DIR / "weather_forecast.csv"
HISTORY_FILE = RAW_DIR / "weather_history.csv"


def append_deduplicated(existing_file: Path, new_df: pd.DataFrame) -> pd.DataFrame:
    if existing_file.exists():
        old_df = pd.read_csv(existing_file)
        old_df["timestamp"] = pd.to_datetime(old_df["timestamp"], utc=True)
        combined = pd.concat([old_df, new_df], ignore_index=True)
    else:
        combined = new_df.copy()

    combined["timestamp"] = pd.to_datetime(combined["timestamp"], utc=True)
    combined = combined.sort_values("timestamp")
    combined = combined.drop_duplicates(subset=["timestamp"], keep="last")
    return combined.reset_index(drop=True)


def run() -> None:
    client = build_client_from_env()

    forecast_df = client.fetch_hourly_forecast()
    forecast_df.to_csv(FORECAST_FILE, index=False)
    print(f"Saved weather forecast -> {FORECAST_FILE}")

    current_df = client.fetch_current_weather()
    history_df = append_deduplicated(HISTORY_FILE, current_df)
    history_df.to_csv(HISTORY_FILE, index=False)
    print(f"Updated weather history -> {HISTORY_FILE}")


if __name__ == "__main__":
    run()