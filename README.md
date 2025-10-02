🚀 Handwritten Alphabet Recognition (A–Z) ✍️📖

Recognize handwritten English alphabets using a Flask API powered by a simple Sequential Neural Network (Dense layers only).

🌟 About

This project is a Machine Learning application built with Flask that can:

Train a model on the A_Z Handwritten Dataset

Test the trained model for accuracy

Predict handwritten alphabets (A–Z) from uploaded images

It provides a simple API interface for training, testing, and predictions.
Perfect for learning how to build ML models + expose them via Flask API.

🔧 Tech Stack

Backend: Flask (Python)

ML/DL: TensorFlow / Keras (Sequential Neural Network)

Data Processing: Pandas, NumPy, scikit-learn

Image Processing: Pillow (PIL)

Deployment: Localhost (Flask server, extendable to Render/Heroku/AWS)

✨ Features

✅ Train the model on handwritten dataset
✅ Test the model for accuracy & loss
✅ Predict alphabets (A–Z) from uploaded images
✅ API endpoints for easy integration with other apps
✅ Lightweight model (Dense layers only)

🏁 Getting Started
1️⃣ Clone the Repository
    git clone <your-repo-link>
    cd ML_APP

2️⃣ Create Virtual Environment
    python -m venv venv
    venv\Scripts\activate   # On Windows
    source venv/bin/activate # On Mac/Linux

3️⃣ Install Dependencies
    pip install -r requirements.txt

4️⃣ Prepare Dataset

  Make sure the dataset A_Z Handwritten Data.csv is in the data/ folder. Then run:

    python split_dataset.py

5️⃣ Run Flask Server
    python app.py


Server runs at: http://127.0.0.1:5000/

📡 API Endpoints & Postman Guide
1️⃣ Train the Model

URL: /train

Method: POST

Body: None

Postman Steps:

Open Postman → New Request → POST

URL: http://127.0.0.1:5000/train

Click Send

Response Example:
{

  "message": "Model trained and  saved successfully"

}

2️⃣ Test the Model

URL: /test

Method: POST

Body: None

Postman Steps:

Open Postman → New Request → POST

URL: http://127.0.0.1:5000/test

Click Send

Response Example:
{
    "accuracy": 0.8856624960899353,
    "loss": 0.4238474667072296
}

3️⃣ Predict Alphabet

URL: /predict

Method: POST

Body Type: form-data

Key: file → Type: File → Upload image of handwritten letter

Postman Steps:

Open Postman → New Request → POST

URL: http://127.0.0.1:5000/predict

Go to Body → form-data

Key = file, Type = File, select an image

Click Send

Response Example:
{
  "predicted_class": 8,
  "predicted_letter": "L"
}
💡 Tips for best predictions:

Image size: 28x28 pixels (grayscale).

Make sure the image is clear and centered.

📂 Project Structure

ML_APP/
│── data/
│   ├── A_Z Handwritten Data.csv   # Original dataset
│   ├── train.csv                  # Training set
│   ├── test.csv                   # Test set
│
│── saved_model/
│   └── az_model.h5                # Trained model
│
│── app.py                         # Flask API
│── model.py                       # Model architecture
│── split_dataset.py               # Dataset splitter
│── requirements.txt               # Dependencies
│── README.md                      # Documentation
│── venv/                          # Virtual environment 

🧠 Model Architecture

Input Layer: 784 neurons (28x28 flattened image)

Hidden Layer 1: Dense(16, ReLU)

Hidden Layer 2: Dense(16, ReLU)

Output Layer: Dense(26, Softmax) → Predicts letters A–Z

Loss Function: categorical_crossentropy

Metric: accuracy

✨ Future Improvements

🔹 Replace Dense model with CNN for higher accuracy
🔹 Add a frontend UI for real-time predictions
🔹 Deploy the API to cloud (Heroku, Render, AWS)

👩‍💻 Author

Developed as part of a Machine Learning project with Flask API 🚀