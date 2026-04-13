from typing import Protocol, runtime_checkable, Callable, Optional
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")


@runtime_checkable
class DataStrategy(Protocol):
    """Structural typing: any class with an 'examine' method fits."""

    def examine(self, df: pd.DataFrame, sample_size: Optional[int] = None) -> None:
        pass


class DataTypesStrategy:
    def examine(self, df: pd.DataFrame) -> None:
        logging.info("\n--- Data Types and Non-Null Counts ---")
        df.info()


class SummaryStatisticsStrategy:
    def examine(self, df: pd.DataFrame, sample_size: Optional[int] = None) -> None:
        working_df = df
        if sample_size and sample_size < len(df):
            logging.info(f"Sampling {sample_size} rows for analysis...")
            working_df = df.sample(n=sample_size, random_state=42)

        logging.info("\n--- Summary Statistics ---")
        print(working_df.describe())

        if not working_df.select_dtypes(include=["str"]).empty:
            logging.info("\n--- Summary Statistics (Categorical) ---")
            print(working_df.describe(include=["str"]))
        else:
            logging.info("\nNo categorical features found.")


class Examiner:
    """The context handler."""

    def __init__(self, strategy: DataStrategy | Callable[[pd.DataFrame], None]) -> None:
        self.strategy = strategy

    def execute(self, df: pd.DataFrame, sample_size: Optional[int] = None) -> None:
        if df.empty:
            logging.warning("DataFrame is empty.")
            return

        if hasattr(self.strategy, "examine"):
            self.strategy.examine(df, sample_size=sample_size)
        else:
            self.strategy(df)


if __name__ == "__main__":
    # # -- Example of a Functional Strategy
    # def missing_values_strategy(df: pd.DataFrame):
    #     logging.info("\n--- Missing Values Report ---")
    #     print(df.isnull().sum())

    # df_sample = pd.DataFrame({"A": [1, 2], "B": ["x", "y"]})

    # # Class
    # inspector = Examiner(SummaryStatisticsStrategy())
    # inspector.execute(df_sample)

    # # Function
    # inspector.strategy = missing_values_strategy
    # inspector.execute(df_sample)

    # # -- Sample Size Cap
    # # a massive dataframe
    # big_df = pd.DataFrame({"val": range(1000000)})

    # inspector = Examiner(SummaryStatisticsStrategy())

    # # Fast: Only looks at 1,000 rows
    # inspector.execute(big_df, sample_size=1000)

    # # Comprehensive: Looks at everything (default)
    # inspector.execute(big_df)
    pass
