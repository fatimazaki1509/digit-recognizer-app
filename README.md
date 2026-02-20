# ✍️ Handwritten Digit Recognition App

A deep learning web application that recognizes handwritten digits (0–9) using a trained neural network model and provides predictions through an interactive Streamlit interface.

---
<img width="1915" height="1024" alt="Screenshot 2026-02-20 122317" src="https://github.com/user-attachments/assets/b5bb0ab4-3de5-4b56-b01a-b7a89d758bfc" />
<img width="1829" height="937" alt="Screenshot 2026-02-20 122551" src="https://github.com/user-attachments/assets/15e3df82-202e-489e-94f8-4f17b2d9395a" />



## 🚀 Project Overview

This project demonstrates how machine learning models can be deployed as real-world web applications.
The system takes an image of a handwritten digit and predicts the number using a trained Artificial Neural Network (ANN).

The model is trained on grayscale digit images and deployed using Streamlit for easy interaction.

---

## 📊 Dataset Used

**MNIST Handwritten Digit Dataset**

* 70,000 grayscale images of digits (0–9)
* Image size: 28 × 28 pixels
* Training samples: 60,000
* Test samples: 10,000

This dataset is widely used as a benchmark for image classification problems.

---

## 🧠 Model Architecture

The model is a **Sequential Artificial Neural Network** consisting of:

* Flatten Layer – converts 2D image to 1D vector
* Dense Layer (ReLU activation)
* Dense Layer (ReLU activation)
* Dense Layer (ReLU activation)
* Output Layer (Softmax activation)

---

## 🔬 Activation Functions

### ReLU (Rectified Linear Unit)

Used in hidden layers to introduce non-linearity and improve training speed.

### Softmax

Used in the output layer to convert predictions into class probabilities.

---

## 📉 Loss Function

### Sparse Categorical Cross Entropy

Used for multi-class classification problems where labels are integers.

It measures the difference between predicted probabilities and true class labels.

---

## ⚙️ Optimizer Used

**Adam Optimizer**

Chosen because it:

* Adapts learning rate automatically
* Converges faster
* Works well for image classification tasks

---

## 📈 Model Evaluation

The model is evaluated using:

* Accuracy Score
* Loss value
* Confusion Matrix
* Training vs Validation Accuracy Graph
* Training vs Validation Loss Graph

The confusion matrix helps visualize which digits are misclassified.

---

## 🖥️ Deployment

The trained model is deployed as a web app using **Streamlit**.

Users can:

* Upload a handwritten digit image
* View the predicted number
* See prediction confidence

---

## 🛠️ Technologies Used

* Python
* TensorFlow / Keras
* NumPy
* OpenCV
* PIL
* Streamlit
* Matplotlib

---

## 📂 Project Structure

```
digit-recognizer-app/
│
├── app.py                # Streamlit web application
├── digit_model.h5        # Trained neural network model
├── requirements.txt      # Required libraries
└── README.md             # Project documentation
```

---

## ▶️ How to Run Locally

1. Clone the repository
2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the app

```
streamlit run app.py
```

---

## 🌍 Live Demo

https://digit-recognizer-app-hcyw8sxf3xzjzembght35w.streamlit.app/

---

## 🎯 Learning Outcomes

Through this project I learned:

* Image preprocessing for neural networks
* Training deep learning classification models
* Using activation & loss functions correctly
* Evaluating models using confusion matrix
* Deploying ML models as web apps

---

## 👩‍💻 Author

**Fatima Zaki**
Engineering Student | AI & Web Development Enthusiast

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub and feel free to connect!
