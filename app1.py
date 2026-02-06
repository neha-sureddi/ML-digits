from flask import Flask, render_template, request
import pickle
import numpy as np
from PIL import Image
import os
from sklearn.datasets import load_digits

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads/'

# Load model
with open('digits_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Preprocess uploaded image
def preprocess_image(image_path):
    img = Image.open(image_path).convert('L')  # Convert to grayscale
    img = img.resize((8, 8))                   # Resize to 8x8 like digits dataset
    img = np.array(img)
    img = 255 - img   
    img = (img / 255.0) * 16             # Scale to 0–16 like sklearn digits
    img = np.clip(img, 0, 16)            # Removes small noise                
    flat = img.flatten().reshape(1, -1)        # Flatten to shape (1, 64)
    return flat

@app.route('/')
def home():
    return render_template('predict.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'digit_image' not in request.files:
        return 'No file uploaded'
    
    file = request.files['digit_image']
    if file.filename == '':
        return 'No file selected'
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    processed = preprocess_image(filepath)
    prediction = model.predict(processed)[0]

    return render_template('predict.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)

