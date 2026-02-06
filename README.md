# Handwritten Digit Classifier

## Overview
This is a web application accessible via a browser that allows users to upload an image of a handwritten digit. The application processes the image and predicts the digit (0-9) using a pre-trained Machine Learning model.

## Features
- **User-friendly Interface**: Simple web interface to upload images.
- **Image Preprocessing**: Automatically converts, resizes, and scales uploaded images to match the training data format.
- **Instant Prediction**: Displays the predicted digit immediately after upload.

## Technology Stack
- **Backend Framework**: Flask (Python)
- **Machine Learning**: Scikit-learn
- **Image Processing**: PIL (Pillow), NumPy
- **Frontend**: HTML, CSS (Basic)

## Prerequisites
Ensure, you have Python installed on your system. You will need the following Python libraries:

- Flask
- NumPy
- Pillow (PIL)
- Scikit-learn

## Setup and Installation
1.  **Clone or Download the Repository** to your local machine.
2.  **Install Dependencies**:
    Open your terminal or command prompt and run:
    ```bash
    pip install flask numpy pillow scikit-learn
    ```
3.  **Verify Model File**:
    Ensure the `digits_model.pkl` file is present in the project root directory.

## Running the Application
1.  Navigate to the project directory in your terminal.
2.  Run the application using:
    ```bash
    python app1.py
    ```
3.  Open your web browser and go to:
    `http://127.0.0.1:5000/`

## Usage
1.  Click on the "Choose File" button.
2.  Select an image of a handwritten digit from your computer.
3.  Click "Predict".
4.  The application will display the predicted digit.

## Project Structure
- `app1.py`: The main Flask application file handling routes and logic.
- `digits_model.pkl`: The pre-trained Scikit-learn model.
- `templates/predict.html`: The HTML template for the web interface.
- `static/uploads/`: Directory where uploaded images are temporarily saved.
