"""Simple test script without ZenML to verify core ML logic works"""
import pandas as pd
from src.ingest_data import DataIngestorFactory
from src.handle_missing_values import MissingValueHandler, FillMissingValuesStrategy
from src.feature_engineering import FeatureEngineer, LogTransformation
from src.outlier_detection import OutlierDetector, ZScoreOutlierDetection
from src.data_splitter import DataSplitter, SimpleTrainTestSplitStrategy
from src.model_building import ModelBuilder, LinearRegressionStrategy
from src.model_evaluator import ModelEvaluator, RegressionModelEvaluationStrategy

print("🚀 Testing ML Pipeline without ZenML...")

# 1. Data Ingestion
print("\n1️⃣ Loading data...")
data_ingestor = DataIngestorFactory.get_data_ingestor(".zip")
df = data_ingestor.ingest("data/archive.zip")
print(f"   ✅ Loaded {len(df)} rows, {len(df.columns)} columns")

# 2. Handle Missing Values
print("\n2️⃣ Handling missing values...")
handler = MissingValueHandler(FillMissingValuesStrategy(method="mean"))
df_filled = handler.handle_missing_values(df)
print(f"   ✅ Missing values handled")

# 3. Feature Engineering
print("\n3️⃣ Applying feature engineering...")
engineer = FeatureEngineer(LogTransformation(features=["Gr Liv Area", "SalePrice"]))
df_engineered = engineer.apply_feature_engineering(df_filled)
print(f"   ✅ Log transformation applied")

# 4. Outlier Detection
print("\n4️⃣ Detecting and removing outliers...")
df_numeric = df_engineered.select_dtypes(include=["number"])
outlier_detector = OutlierDetector(ZScoreOutlierDetection(threshold=3))
df_clean = outlier_detector.handle_outliers(df_numeric, method="remove")
print(f"   ✅ Outliers removed: {len(df_numeric)} → {len(df_clean)} rows")

# 5. Data Splitting
print("\n5️⃣ Splitting data...")
splitter = DataSplitter(SimpleTrainTestSplitStrategy(test_size=0.2, random_state=42))
X_train, X_test, y_train, y_test = splitter.split(df_clean, target_column="SalePrice")
print(f"   ✅ Train: {len(X_train)} rows, Test: {len(X_test)} rows")

# 6. Model Building
print("\n6️⃣ Training model...")
model_builder = ModelBuilder(LinearRegressionStrategy())
model = model_builder.build_model(X_train, y_train)
print(f"   ✅ Model trained")

# 7. Model Evaluation
print("\n7️⃣ Evaluating model...")
evaluator = ModelEvaluator(RegressionModelEvaluationStrategy())
metrics = evaluator.evaluate(model, X_test, y_test)
print(f"   ✅ Evaluation complete:")
print(f"      - MSE: {metrics['Mean Squared Error']:.2f}")
print(f"      - R²:  {metrics['R-Squared']:.4f}")

print("\n✨ Pipeline completed successfully!")
print("\n💡 The core ML logic works! The issue is with ZenML configuration.")
print("   Consider using Python 3.10 or 3.11 for better ZenML compatibility.")
