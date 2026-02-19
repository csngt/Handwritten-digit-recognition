Here is a clean and simple `README.md` file for your project:

---

# Handwritten Digit Recognition using CNN

## Project Overview

This project implements a Convolutional Neural Network (CNN) to recognize handwritten digits (0–9).

It consists of:

* `train.py` – Trains the CNN model using the MNIST dataset and saves the model.
* `app.py` – A simple paint-like GUI where users can draw a digit and get a live prediction.

The model is trained using the MNIST handwritten digit dataset available in TensorFlow.

---

## Requirements

Install the required libraries:

```
pip install tensorflow pillow numpy
```

Tkinter usually comes pre-installed with Python. If not, install it depending on your operating system.

---

## Dataset

The project uses the MNIST dataset:

* 60,000 training images
* 10,000 testing images
* Image size: 28x28 pixels
* 10 classes (digits 0 to 9)

The dataset is automatically downloaded when running `train.py`.

---

## How to Run

### Step 1: Train the Model

Run the training script:

```
python train.py
```

This will:

* Train the CNN model
* Save the trained model as `digit_model.h5`

Training needs to be done only once.

---

### Step 2: Run the Application

After training is complete, start the drawing application:

```
python app.py
```

A window will open where you can:

* Draw a digit using your mouse
* Click "Predict" to classify the digit
* Click "Clear" to erase and draw again

---

## Model Architecture

The CNN model includes:

* Convolutional layers
* MaxPooling layers
* Fully connected dense layers
* Softmax output layer for classification

The model uses:

* Adam optimizer
* Sparse categorical crossentropy loss
* Accuracy metric

---

## Project Structure

```
project_folder/
│
├── train.py
├── app.py
├── digit_model.h5
└── README.md
```

---

## Future Improvements

Possible enhancements:

* Add probability confidence display
* Improve brush smoothness
* Support letters (A–Z)
* Convert to a desktop executable
* Deploy as a web application

---

This project demonstrates a complete pipeline from model training to real-time handwritten digit prediction using a graphical interface.
