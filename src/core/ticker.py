import pandas as pd
import yfinance as yf


def fetch_historical_data(
    ticker_str: str, period_str: str
) -> pd.DataFrame:
    """Fetch historical price data for a ticker from Yahoo Finance.

    Args:
        ticker_str: Stock ticker symbol.
        period_str: Yahoo Finance period string (e.g. "6mo").

    Returns:
        DataFrame with historical OHLCV data.
    """
    ticker = yf.Ticker(ticker=ticker_str)
    return ticker.history(period=period_str)


def compute_variation(
    current_price: float, historical_price: float
) -> float:
    """Compute percentage variation between two prices.

    Args:
        current_price: The newer price.
        historical_price: The older price.

    Returns:
        Percentage change from historical_price to current_price.
    """
    return ((current_price - historical_price) / historical_price) * 100


def get_ticker_performance(
    ticker_str: str,
    past_period_months: int,
    recent_period_days: int,
) -> pd.DataFrame:
    """Calculate performance metrics for a given ticker.

    Fetches historical data and computes price variation over the
    specified long-term and short-term windows, plus their ratio.

    Args:
        ticker_str: Stock ticker symbol.
        past_period_months: Long-term window in months.
        recent_period_days: Short-term window in trading days.

    Returns:
        pd.DataFrame: DataFrame with a single row containing ticker,
        current price, long/short-term variations, and ratio.
    """
    ticker = yf.Ticker(ticker=ticker_str)
    period_str = f"{past_period_months}mo"
    ticker_df = ticker.history(period=period_str)

    current_price = ticker.fast_info["last_price"]

    price_recent_ago = ticker_df["Close"].iloc[-(recent_period_days + 1)]
    var_recent = compute_variation(
        current_price=current_price, historical_price=price_recent_ago
    )

    price_past_ago = ticker_df["Close"].iloc[0]
    var_past = compute_variation(
        current_price=current_price, historical_price=price_past_ago
    )

    past_to_recent_ratio = var_recent / abs(var_past) * 100

    result = {
        "TICKER": ticker_str,
        "CURRENT PRICE": float(current_price),
        f"{past_period_months}-MONTH (%)": float(var_past),
        f"{recent_period_days}-DAY (%)": float(var_recent),
        f"{recent_period_days}-DAY / {past_period_months}-MONTH (%)": float(
            past_to_recent_ratio
        ),
    }
    result = {k: [v] for k, v in result.items()}
    return pd.DataFrame(data=result).round(decimals=3)
