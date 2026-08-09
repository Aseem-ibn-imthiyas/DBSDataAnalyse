import pandas as pd
import pandas as pd
import numpy as np
import re
from abc import ABC, abstractmethod


class IPreprocessor(ABC):

    @abstractmethod
    def preprocess(self, df: pd.DataFrame) -> pd.DataFrame:
        pass


class IAnalyzer(ABC):

    @abstractmethod
    def analyze(self):
        pass


class EnhancedPreprocessor(IPreprocessor):

    def preprocess(self, df: pd.DataFrame) -> pd.DataFrame:

        df = df.copy()

        rename_map = {
            "publication date": "publication_year",
            "book publisher": "publisher",
            "ISBN": "isbn",
            "BNB id": "bnb_id"
        }

        for old, new in rename_map.items():
            if old in df.columns:
                df.rename(columns={old: new}, inplace=True)

        def extract_year(val):
            match = re.search(r"(19|20)\d{2}", str(val))
            return int(match.group()) if match else np.nan

        df["publication_year"] = df["publication_year"].apply(extract_year)

        def clean_isbn(val):
            first = str(val).split("/")[0]
            cleaned = re.sub(r"[^0-9Xx]", "", first)
            return cleaned if cleaned else np.nan

        df["isbn"] = df["isbn"].apply(clean_isbn)

        def clean_author(val):
            return re.split(r"[;,\|]", str(val))[0].strip()

        df["author"] = df["author"].apply(clean_author)

        return df


class MissingISBNAnalyzer(IAnalyzer):

    def __init__(self, df):
        self.df = df

    def analyze(self):

        total = len(self.df)

        missing = self.df["isbn"].isna().sum()

        percent = (missing / total) * 100 if total > 0 else 0

        return {
            "total": total,
            "missing": missing,
            "percent": percent
        }


class TopAuthorsAnalyzer(IAnalyzer):

    def __init__(self, df):
        self.df = df

    def analyze(self):
        return self.df["author"].value_counts().head(5)


class PublicationTrendsAnalyzer(IAnalyzer):

    def __init__(self, df):
        self.df = df

    def analyze(self):
        return self.df.groupby("publication_year").size()
    

# Test Area

def test_year_extraction():

    df = pd.DataFrame({
        "publication date": ["2023", "Published in 2022"],
        "author": ["A", "B"],
        "ISBN": ["1", "2"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    assert df["publication_year"].tolist() == [2023, 2022]


def test_author_cleaning():

    df = pd.DataFrame({
        "publication date": [2023],
        "author": ["A; B"],
        "ISBN": ["1"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    assert df["author"].iloc[0] == "A"


def test_isbn_cleaning():

    df = pd.DataFrame({
        "publication date": [2023],
        "author": ["A"],
        "ISBN": ["12345/999"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    assert df["isbn"].iloc[0] == "12345"


def test_missing_isbn_count():

    df = pd.DataFrame({
        "publication date": [2020, 2021],
        "author": ["A", "B"],
        "ISBN": ["123", None]
    })

    df = EnhancedPreprocessor().preprocess(df)

    result = MissingISBNAnalyzer(df).analyze()

    assert result["missing"] == 1


def test_missing_isbn_percentage():

    df = pd.DataFrame({
        "publication date": [2020, 2021],
        "author": ["A", "B"],
        "ISBN": [None, None]
    })

    df = EnhancedPreprocessor().preprocess(df)

    result = MissingISBNAnalyzer(df).analyze()

    assert result["percent"] == 100.0


def test_no_missing_isbn():

    df = pd.DataFrame({
        "publication date": [2021, 2022],
        "author": ["A", "B"],
        "ISBN": ["111", "222"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    result = MissingISBNAnalyzer(df).analyze()

    assert result["missing"] == 0


def test_top_authors():

    df = pd.DataFrame({
        "publication date": [2020, 2020, 2021],
        "author": ["A", "A", "B"],
        "ISBN": ["1", "2", "3"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    result = TopAuthorsAnalyzer(df).analyze()

    assert result.index[0] == "A"


def test_publication_trends():

    df = pd.DataFrame({
        "publication date": [2020, 2020, 2021],
        "author": ["A", "B", "C"],
        "ISBN": ["1", "2", "3"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    result = PublicationTrendsAnalyzer(df).analyze()

    assert result.loc[2020] == 2


def test_publication_trends_single_year():

    df = pd.DataFrame({
        "publication date": [2022],
        "author": ["A"],
        "ISBN": ["1"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    result = PublicationTrendsAnalyzer(df).analyze()

    assert result.loc[2022] == 1


def test_publication_trends_multiple_years():

    df = pd.DataFrame({
        "publication date": [2020, 2021, 2021, 2022],
        "author": ["A", "B", "C", "D"],
        "ISBN": ["1", "2", "3", "4"]
    })

    df = EnhancedPreprocessor().preprocess(df)

    result = PublicationTrendsAnalyzer(df).analyze()

    assert result.loc[2021] == 2


# !pytest -v test_main.py