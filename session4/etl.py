import pandas as pd
import numpy as np
from abc import ABC, abstractmethod


# ======================
# Abstract Base Pipeline
# ======================

class BaseETL(ABC):

    @abstractmethod
    def extract(self):
        pass

    @abstractmethod
    def transform(self, df):
        pass

    @abstractmethod
    def load(self, df):
        pass


# ======================
# Extract Stage
# ======================

class StudentExtractorCSV(BaseETL):

    def __init__(self, filepath):
        self.filepath = filepath

    def extract(self):
        print("Extracting data...")
        df = pd.read_csv(self.filepath)
        return df

    def transform(self, df):
        pass

    def load(self, df):
        pass


# ======================
# Transform Stage
# ======================

class StudentTransformer(BaseETL):

    def extract(self):
        pass

    def transform(self, df):

        print("Transforming data...")

        # Remove duplicates
        # df = df.drop_duplicates()
        df = df.drop_duplicates().copy()

        # Handle missing values
        df["weight"] = df["weight"].fillna(df["weight"].mean())
        df["height"] = df["height"].fillna(df["height"].mean())

        # Convert datatype
        df["rollno"] = df["rollno"].astype(int)

        # Name cleaning
        df["name"] = df["name"].str.strip().str.title()

        # BMI Calculation using NumPy vectorization
        df["BMI"] = df["weight"] / np.square(df["height"])

        # Total Marks
        subjects = [
            "subject1",
            "subject2",
            "subject3",
            "subject4",
            "subject5"
        ]

        df["total_marks"] = df[subjects].sum(axis=1)

        # Percentage Calculation
        df["percentage"] = df["total_marks"] / 5

        # Grade Assignment
        df["grade"] = np.where(
            df["percentage"] >= 90, "A",
            np.where(
                df["percentage"] >= 75, "B",
                np.where(
                    df["percentage"] >= 60, "C", "D"
                )
            )
        )

        return df

    def load(self, df):
        pass

class StudentTransformerV2(BaseETL):

    def extract(self):
        pass

    def transform(self, df):

        print("Transforming data...")

        # Remove duplicates
        df = df.drop_duplicates().copy()

        # Handle missing values
        df["weight"] = df["weight"].fillna(df["weight"].mean())
        df["height"] = df["height"].fillna(df["height"].mean())

        # Convert datatype
        df["rollno"] = df["rollno"].astype(int)

        # Name cleaning
        df["name"] = df["name"].str.strip().str.title()

        # BMI Calculation using NumPy vectorization
        df["BMI"] = df["weight"] / np.square(df["height"])

        return df

    def load(self, df):
        pass
# ======================
# Load Stage
# ======================

class StudentLoader(BaseETL):

    def __init__(self, output_path):
        self.output_path = output_path

    def extract(self):
        pass

    def transform(self, df):
        pass

    def load(self, df):

        print("Loading data into JSON format...")

        df.to_json(
            self.output_path,
            orient="records",
            indent=4
        )

        print("Pipeline completed successfully ✅ JSON file created.")


class StudentExtractorJSON(BaseETL):
    def __init__(self, filepath):
        self.filepath = filepath

    def extract(self):
        print("Extracting data from JSON...")
        df = pd.read_json(self.filepath)
        return df

    def transform(self, df):
        pass

    def load(self, df):
        pass

# ======================
# Pipeline Orchestrator
# ======================

class StudentETLPipeline:

    def __init__(self, input_path, output_path):

        self.extractor = StudentExtractorJSON(input_path)
        self.transformer = StudentTransformerV2()
        self.loader = StudentLoader(output_path)

    def run_pipeline(self):

        df = self.extractor.extract()

        df = self.transformer.transform(df)

        self.loader.load(df)


# ======================
# Run Pipeline
# ======================

if __name__ == "__main__":

    pipeline = StudentETLPipeline(
        "students.json",
        "processed_students_etl.json"
    )

    pipeline.run_pipeline()