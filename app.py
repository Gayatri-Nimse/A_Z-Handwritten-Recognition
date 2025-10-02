from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import os
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import to_categorical
from sklearn.model_selection import train_test_split
from model import create_model
from PIL import Image

app = Flask(__name__)

DATA_FOLDER = "data"
MODEL_FOLDER = "saved_model"
MODEL_PATH = os.path.join(MODEL_FOLDER, "az_model.h5")

model = None
os.makedirs(MODEL_FOLDER, exist_ok=True)

@app.route('/train', methods=['POST'])
def train_model():
    global model
    train_csv = os.path.join(DATA_FOLDER, "train.csv")
    df = pd.read_csv(train_csv)

    y = df.iloc[:, 0].values
    X = df.iloc[:, 1:].values

    X = X.astype('float32') / 255.0
    y = to_categorical(y, 26)

    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

    model = create_model()
    model.fit(X_train, y_train, epochs=2, validation_data=(X_val, y_val))
    model.save(MODEL_PATH)

    return jsonify({"message": "Model trained and saved successfully"})

@app.route('/test', methods=['POST'])
def test_model():
    global model
    if model is None:
        model = load_model(MODEL_PATH)

    test_csv = os.path.join(DATA_FOLDER, "test.csv")
    df = pd.read_csv(test_csv)

    y = df.iloc[:, 0].values
    X = df.iloc[:, 1:].values
    X = X.astype('float32') / 255.0
    y = to_categorical(y, 26)

    loss, acc = model.evaluate(X, y, verbose=0)
    return jsonify({"loss": float(loss), "accuracy": float(acc)})


@app.route('/predict', methods=['POST'])
def predict():
    global model
    if model is None:
        model = load_model(MODEL_PATH)

    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400


    img = Image.open(file).convert("L")  
    img = img.resize((28, 28))            
    img = np.array(img)                   
    img = img.reshape(1, 784).astype("float32") / 255.0  


    prediction = model.predict(img)
    class_idx = int(np.argmax(prediction))
    letter = chr(class_idx + 65) 

    return jsonify({"predicted_class": class_idx, "predicted_letter": letter})


if __name__ == "__main__":
    app.run(debug=True)


