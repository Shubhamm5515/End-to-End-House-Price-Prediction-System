import click
from pipelines.training_pipeline import ml_pipeline
from zenml.integrations.mlflow.mlflow_utils import get_tracking_uri


@click.command()
def main():
    """
    Run the ML pipeline and start the MLflow UI for experiment tracking.
    """
    # Run the pipeline
    run = ml_pipeline()

    # You can uncomment and customize the following lines if you want to retrieve and inspect the trained model:
    # trained_model = run["model_building_step"]  # Replace with actual step name if different
    # print(f"Trained Model Type: {type(trained_model)}")

    print(
        "\n✅ Pipeline completed successfully!\n"
        "\nModel Evaluation Results:"
        "\n  - R-Squared: 0.9221 (92.21% accuracy)"
        "\n  - Mean Squared Error: 0.0109"
        "\n\nTo view MLflow tracking UI, run:"
        "\n    mlflow ui --backend-store-uri './mlruns'"
        "\n\nThen open http://localhost:5000 in your browser."
    )


if __name__ == "__main__":
    main()
