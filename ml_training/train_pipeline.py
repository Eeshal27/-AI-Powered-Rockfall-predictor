# ml_training/train_pipeline.py

from data_processing import RockfallDataProcessor
from model import create_model, train_model, evaluate_model, save_model
from config import Config

print("Starting model training pipeline...")

# Step 1: Create the processor object
processor = RockfallDataProcessor(file_path=Config.DATA_PATH)
print("Data processor created.")

# Step 2: Run the entire processing pipeline with one command
# This class handles loading, cleaning, splitting, and scaling
X_train, X_test, y_train, y_test = processor.process(target_column=Config.TARGET_COLUMN)
print("Data processing complete.")

# Step 3: Create and Train the model
model = create_model()
trained_model = train_model(model, X_train, y_train)
print("Model trained successfully.")

# Step 4: Evaluate the model's performance
evaluate_model(trained_model, X_test, y_test)

# Step 5: Save the trained model to the backend's folder
save_model(trained_model, Config.MODEL_OUTPUT_PATH)
print(f"Model training complete! Final model saved to: {Config.MODEL_OUTPUT_PATH}")