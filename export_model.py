"""
Export trained model from ZenML/MLflow to production format
"""
import joblib
import logging
from pathlib import Path
from sklearn.pipeline import Pipeline

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def export_model_from_mlflow():
    """Export model from MLflow runs"""
    try:
        import mlflow
        from mlflow.tracking import MlflowClient
        
        # Set MLflow tracking URI
        mlflow.set_tracking_uri("file:./mlruns")
        client = MlflowClient()
        
        # Get the latest run
        experiment = client.get_experiment_by_name("Default")
        if experiment:
            runs = client.search_runs(
                experiment_ids=[experiment.experiment_id],
                order_by=["start_time DESC"],
                max_results=1
            )
            
            if runs:
                run_id = runs[0].info.run_id
                logger.info(f"Found run: {run_id}")
                
                # Load model
                model_uri = f"runs:/{run_id}/model"
                model = mlflow.sklearn.load_model(model_uri)
                
                # Save to models directory
                models_dir = Path("models")
                models_dir.mkdir(exist_ok=True)
                
                model_path = models_dir / "model.pkl"
                joblib.dump(model, model_path)
                
                logger.info(f"✅ Model exported to {model_path}")
                return True
        
        logger.warning("No MLflow runs found")
        return False
        
    except Exception as e:
        logger.error(f"Error exporting from MLflow: {e}")
        return False


def export_model_from_pipeline():
    """Export model by running the training pipeline"""
    try:
        logger.info("Running training pipeline...")
        from pipelines.training_pipeline import ml_pipeline
        
        # Run pipeline
        run = ml_pipeline()
        
        # The model is saved in MLflow, so try to export from there
        return export_model_from_mlflow()
        
    except Exception as e:
        logger.error(f"Error running pipeline: {e}")
        return False


def create_mock_model():
    """Create a simple mock model for testing"""
    try:
        from sklearn.linear_model import LinearRegression
        from sklearn.preprocessing import StandardScaler
        from sklearn.pipeline import Pipeline
        import numpy as np
        
        logger.info("Creating mock model for testing...")
        
        # Create a simple pipeline
        model = Pipeline([
            ('scaler', StandardScaler()),
            ('regressor', LinearRegression())
        ])
        
        # Train on dummy data
        X_dummy = np.random.rand(100, 38)
        y_dummy = np.random.rand(100)
        model.fit(X_dummy, y_dummy)
        
        # Save model
        models_dir = Path("models")
        models_dir.mkdir(exist_ok=True)
        
        model_path = models_dir / "model.pkl"
        joblib.dump(model, model_path)
        
        logger.info(f"✅ Mock model created at {model_path}")
        return True
        
    except Exception as e:
        logger.error(f"Error creating mock model: {e}")
        return False


if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("Model Export Script")
    logger.info("=" * 60)
    
    # Try to export from MLflow first
    if export_model_from_mlflow():
        logger.info("✅ Model exported successfully from MLflow")
    # If that fails, try running the pipeline
    elif export_model_from_pipeline():
        logger.info("✅ Model exported successfully from pipeline")
    # If all else fails, create a mock model
    else:
        logger.warning("⚠️ Could not export trained model, creating mock model")
        if create_mock_model():
            logger.info("✅ Mock model created for testing")
        else:
            logger.error("❌ Failed to create model")
            exit(1)
    
    logger.info("=" * 60)
    logger.info("Export complete! You can now run: docker-compose up")
    logger.info("=" * 60)
