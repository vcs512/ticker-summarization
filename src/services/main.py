import json
from datetime import datetime
from pathlib import Path

import pandas as pd
import tqdm

from src.core.ticker import get_ticker_performance
from src.schemas.config import Config

CONFIG_PATH = Path("config/config.json")


def load_config(config_path: Path = CONFIG_PATH) -> Config:
    """Load and validate the configuration from a JSON file.

    Args:
        config_path: Path to the JSON configuration file.

    Returns:
        Config: A validated Config instance.
    """
    with open(config_path) as f:
        return Config.model_validate(json.load(f))


if __name__ == "__main__":
    config = load_config()
    today = datetime.now()

    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)

    summary_df = pd.DataFrame()
    for ticker_str in tqdm.tqdm(
        iterable=config.tickers, gui=False, desc="Retrieving tickers"
    ):
        ticker_performance_df = get_ticker_performance(
            ticker_str=ticker_str,
            past_period_months=config.past_period_months,
            recent_period_days=config.recent_period_days,
        )
        summary_df = pd.concat(objs=(summary_df, ticker_performance_df))

    summary_df.insert(loc=0, column="YEAR", value=today.year)
    summary_df.insert(loc=1, column="MONTH", value=today.month)
    summary_df.insert(loc=2, column="DAY", value=today.day)

    print(summary_df)

    file_path = Path(
        output_dir, f"{today.year}_{today.month:02}_{today.day:02}.csv"
    )
    summary_df.to_csv(path_or_buf=file_path, index=False)
    print(f"Saved at {file_path}")
