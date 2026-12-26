from pydantic import BaseModel


class Config(BaseModel):
    """Configuration for ticker performance summarization.

    Attributes:
        tickers: List of stock ticker symbols to summarize.
        past_period_months: Number of months for the long-term window.
    """

    tickers: list[str]
    past_period_months: int
