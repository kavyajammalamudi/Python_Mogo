# # 1) What is Artificial Intelligence (AI)?

# # Artificial Intelligence (AI) is a branch of computer science that enables machines to mimic human intelligence by performing tasks like learning, reasoning, problem-solving, and decision-making.

# # Example: Voice assistants (Siri, Alexa), self-driving cars, chatbots.

# # 2) Features and Advantages of AI
# # Features of AI:

# # Learning: Improves with experience and data.

# # Reasoning: Can solve complex problems.

# # Perception: Recognizes speech, images, objects.

# # Adaptability: Adjusts to new data or environments.

# # Automation: Performs tasks without human intervention.

# # Advantages of AI:

# # Reduces human errors.

# # Can work 24/7 without fatigue.

# # Handles large datasets efficiently.

# # Fast decision-making.

# # Useful in healthcare, finance, robotics, etc.

# # 3) Main Components of AI

# # Machine Learning (ML): Systems that learn from data.

# # Neural Networks (NN): Inspired by the human brain, used for deep learning.

# # Natural Language Processing (NLP): Understands human language.

# # Computer Vision: Analyzes and interprets images/videos.

# # Robotics: AI-driven physical machines.

# # Expert Systems: Decision-making using rules and logic.

# # 4) What is Artificial Neural Network (ANN)?

# # An Artificial Neural Network (ANN) is a computational model inspired by the structure and working of the human brain. It consists of neurons (nodes) organized in layers that process data and learn patterns.

# # Example: Handwriting recognition, face recognition, image classification.

# # 5) Features, Advantages, Disadvantages, and Components of ANN
# # Features of ANN:

# # Works like the human brain (neurons + connections).

# # Learns from data through training.

# # Can detect hidden patterns and non-linear relationships.

# # Adapts to new information.

# # Advantages of ANN:

# # Handles noisy or incomplete data.

# # Learns complex, non-linear patterns.

# # High accuracy in image, speech, and text recognition.

# # Generalizes well (can work on unseen data).

# # Disadvantages of ANN:

# # Requires large datasets for training.

# # Computationally expensive (needs GPUs).

# # Works like a black box (hard to interpret how it makes decisions).

# # May overfit (learn too much from training data but fail on new data).

# # Main Components of ANN:

# # Input Layer: Takes raw data.

# # Hidden Layers: Perform computations & extract patterns.

# # Output Layer: Gives final result (prediction/classification).

# # Weights & Biases: Parameters that adjust during training.

# # Activation Functions: Decide if a neuron should “fire” (ReLU, Sigmoid, Tanh).

# # 6) What is Deep Learning and its Main Components?
# # Definition:

# # Deep Learning is a subset of Machine Learning that uses multi-layered Artificial Neural Networks to automatically learn complex features from large datasets.

# # Example: Self-driving cars (detecting pedestrians, traffic signs), ChatGPT, facial recognition.

# #  Main Components of Deep Learning:

# # Neural Networks (Deep NNs): With many hidden layers (hence “deep”).

# # Input Layer: Raw data (images, text, audio).

# # Multiple Hidden Layers: Extract complex hierarchical features.

# # Output Layer: Prediction/classification result.

# # Activation Functions: Introduce non-linearity (ReLU, Softmax, Sigmoid).

# # Loss Function: Measures error between prediction & actual output.

# # Optimization Algorithm: Adjusts weights (e.g., Gradient Descent, Adam).

# # Training Data: Large datasets to train the model.


# #19-09-2025

# # 1. What is Deep Learning? Explain its importance and applications in real-world problems.

# # Definition:
# # Deep Learning is a subset of Machine Learning (ML) based on Artificial Neural Networks (ANNs) with multiple hidden layers. It automatically learns hierarchical feature representations from raw data without the need for explicit manual feature extraction.

# # Importance:

# # Automatic Feature Extraction: Unlike traditional ML, deep learning can discover important features directly from raw data (images, text, audio).

# # Scalability: Handles massive datasets and high-dimensional data better.

# # State-of-the-art Accuracy: Achieves superior performance in tasks like image recognition, speech recognition, and NLP.

# # Versatility: Can work with unstructured data (images, text, audio) effectively.

# # Applications in Real World:

# # Computer Vision: Face recognition, medical imaging, autonomous driving.

# # Natural Language Processing: Chatbots, translation, sentiment analysis.

# # Speech Recognition: Virtual assistants like Alexa, Siri, Google Assistant.

# # Finance: Fraud detection, stock price prediction.

# # Healthcare: Disease diagnosis, drug discovery.

# # Robotics: Object detection, path planning.

# # 2. What are the main features of Deep Learning that distinguish it from traditional Machine Learning?
# # Aspect	                       Traditional ML	                                          Deep Learning (DL)
# # Feature Engineering     	Manual feature extraction required.	                     Learns features automatically from raw data.
# # Data Requirement	        Works well with small to medium datasets.	                Requires large amounts of data.
# # Performance	Limited          accuracy with complex data.	                            High accuracy in complex tasks.
# # Computation Power	         Less resource-intensive.	                                Requires GPUs/TPUs for training.
# # Interpretability	        More interpretable.	                                        Black-box, harder to interpret.
# # Applications	           Works well on structured/tabular data.	                    Excels in unstructured data (images, text, audio).

# # 3. Explain the working of a Feedforward Neural Network (FNN) with a neat diagram.

# # Definition:
# # A Feedforward Neural Network (FNN) is the simplest type of Artificial Neural Network where information flows only in one direction (input → hidden layers → output), with no cycles or feedback loops.

# # Working Steps:

# # Input Layer: Takes the features (e.g., pixels in an image, numerical values).

# # Hidden Layers: Perform weighted computations and apply activation functions (like ReLU, Sigmoid, Tanh) to introduce non-linearity.

# # Output Layer: Produces final prediction (classification/regression).

# # Forward Propagation: Data flows forward through layers.

# # Loss Calculation: Compare output with actual target using a loss function.

# # Backpropagation: Gradients are calculated and weights updated using optimization algorithms like Gradient Descent.

# # Diagram (simplified):

# # Input Layer → Hidden Layer(s) → Output Layer
# #    x1,x2,x3   →   h1,h2,h3    →   y (prediction)


# # 4. How can the MNIST dataset be used with TensorFlow to train a Feedforward Neural Network for handwritten digit recognition?
# import tensorflow as tf
# from tensorflow.keras import layers, models

# # Load dataset
# (x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# # Normalize data
# x_train, x_test = x_train / 255.0, x_test / 255.0

# # Flatten images (28x28 → 784)
# x_train = x_train.reshape(-1, 784)
# x_test = x_test.reshape(-1, 784)


# # Build FNN model:

# model = models.Sequential([
#     layers.Dense(128, activation='relu', input_shape=(784,)), 
#     layers.Dense(64, activation='relu'),
#     layers.Dense(10, activation='softmax')  # 10 classes (0–9)
# ])


# # Compile & train:

# model.compile(optimizer='adam',
#               loss='sparse_categorical_crossentropy',
#               metrics=['accuracy'])

# model.fit(x_train, y_train, epochs=5, batch_size=32, validation_data=(x_test, y_test))


# # Evaluate:

# test_loss, test_acc = model.evaluate(x_test, y_test)
# print("Test Accuracy:", test_acc)


# # 5. How can Feedforward Neural Networks (FNN) be applied to regression problems such as house price prediction and stock price prediction?

# # FNN for Regression:

# # Input Layer: Features (e.g., number of rooms, area, location for houses OR historical stock prices, volume, indicators for stocks).

# # Hidden Layers: Capture complex patterns and relationships between inputs.

# # Output Layer: Single neuron with linear activation (since regression predicts continuous values).

# # Loss Function: Mean Squared Error (MSE) or Mean Absolute Error (MAE).

# # Optimizer: Adam/SGD.

# import numpy as np
# import pandas as pd
# from sklearn.datasets import fetch_california_housing
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler
# import tensorflow as tf
# from tensorflow.keras import layers, models

# # 1. Load California housing dataset
# data = fetch_california_housing(as_frame=True)
# X = data.data   # Features
# y = data.target # Median house value (target)

# # 2. Train-test split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # 3. Feature scaling
# scaler = StandardScaler()
# X_train = scaler.fit_transform(X_train)
# X_test = scaler.transform(X_test)

# # 4. Build Feedforward Neural Network
# model = models.Sequential([
#     layers.Dense(128, activation='relu', input_shape=(X_train.shape[1],)),
#     layers.Dense(64, activation='relu'),
#     layers.Dense(32, activation='relu'),
#     layers.Dense(1, activation='linear')  # regression output
# ])

# # 5. Compile model
# model.compile(optimizer='adam', loss='mse', metrics=['mae'])

# # 6. Train model
# history = model.fit(
#     X_train, y_train,
#     validation_data=(X_test, y_test),
#     epochs=20, batch_size=32, verbose=1
# )

# # 7. Evaluate
# loss, mae = model.evaluate(X_test, y_test)
# print("Test Mean Absolute Error (in 100,000$ units):", mae)



#22-09-2025
# 1. What is a Convolutional Neural Network (CNN), and how does it differ from a traditional neural network?

# CNN is a type of deep learning model designed for processing structured grid data like images.

# Unlike traditional neural networks (Fully Connected layers) which treat input as a 1D vector, CNNs preserve the spatial structure of images by using convolution operations to automatically extract features.

# Difference:

# Traditional NN → ignores spatial information.

# CNN → captures local patterns (edges, textures, shapes) using convolution + pooling layers.

# 2. Role of convolutional layers and filters (kernels) in feature extraction

# Convolutional Layer applies small filters (kernels) across the image.

# Each filter detects specific features like edges, corners, or textures.

# Multiple filters → learn different aspects of the image.

# Stacked layers → detect increasingly complex features (edges → shapes → objects).

# 3. Define stride and padding in CNN. How do they affect feature map size?

# Stride: Number of steps the filter moves over the input.

# Stride = 1 → detailed, larger feature maps.

# Stride = 2 → smaller feature maps, less detail, faster computation.

# Padding: Adding zeros around the input image to control output size.

# Valid Padding (no padding) → shrinks output.

# Same Padding (zero padding) → keeps same size feature map.

# 4. What is pooling in CNN? Compare max pooling and average pooling.

# Pooling reduces spatial size of feature maps → lowers computation + prevents overfitting.

# Max Pooling: takes maximum value in each region → keeps strongest feature.

# Average Pooling: takes average value → smoother, less effective for edges.

# 5. Why is ReLU activation function commonly used in CNNs?

# ReLU (Rectified Linear Unit): f(x) = max(0, x)

# Advantages:

# Avoids vanishing gradient problem.

# Faster convergence than sigmoid/tanh.

# Keeps only positive activations, improving sparsity.

# 6. Real-world applications of CNNs in computer vision

# Image classification (e.g., dogs vs cats).

# Object detection (e.g., YOLO, Faster R-CNN).

# Medical imaging (e.g., tumor detection in X-rays/CT scans).


# 7. MNIST dataset with CNN – Steps & Code

import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np

# 1. Load Dataset
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# 2. Preprocessing
x_train = x_train.reshape(-1, 28, 28, 1).astype("float32") / 255.0
x_test = x_test.reshape(-1, 28, 28, 1).astype("float32") / 255.0

# 3. Model Architecture
model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),
    layers.MaxPooling2D((2,2)),
    
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D((2,2)),
    
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# 4. Compile Model
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# 5. Train Model
history = model.fit(x_train, y_train, epochs=5, batch_size=64,
                    validation_data=(x_test, y_test))

# 6. Evaluate
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f"Test Accuracy: {test_acc:.4f}")





import tensorflow as tf                     # Import TensorFlow library
from tensorflow.keras import layers, models # Import layers (Conv2D, Dense, etc.) and models (Sequential)
import numpy as np                          # Import NumPy for numerical operations

# 1. Load Dataset (MNIST)
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()  
# Loads MNIST dataset -> (60,000 train images, 10,000 test images) of handwritten digits (28x28 pixels)

# 2. Preprocessing
x_train = x_train.reshape(-1, 28, 28, 1).astype("float32") / 255.0  
# Reshape training images: (-1 means auto-calc number of samples, 28x28 image, 1 channel for grayscale)
# Convert to float32 and normalize pixel values from [0–255] → [0–1]

x_test = x_test.reshape(-1, 28, 28, 1).astype("float32") / 255.0  
# Apply same preprocessing for test data

# 3. Model Architecture (CNN)
model = models.Sequential([                             # Sequential model: stack layers one after another
    
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),  
    # Conv2D: 32 filters, each 3x3 → extracts features (edges, patterns)
    # activation='relu' → introduce non-linearity
    # input_shape=(28,28,1) → image size 28x28, 1 channel (grayscale)

    layers.MaxPooling2D((2,2)),  
    # Downsamples feature maps → keeps max value in 2x2 regions → reduces size

    layers.Conv2D(64, (3,3), activation='relu'),  
    # Another Conv2D: 64 filters of size 3x3 → deeper features (corners, shapes)

    layers.MaxPooling2D((2,2)),  
    # Again pooling → further reduce size and computation

    layers.Flatten(),  
    # Converts 2D feature maps into 1D vector → ready for Dense layers

    layers.Dense(128, activation='relu'),  
    # Fully connected layer with 128 neurons → learns complex patterns

    layers.Dense(10, activation='softmax')  
    # Output layer with 10 neurons (digits 0–9)
    # softmax → converts outputs into probabilities (which digit it is)
])

# 4. Compile Model
model.compile(optimizer='adam',                          # Adam optimizer → efficient for training
              loss='sparse_categorical_crossentropy',    # Loss function for multi-class classification
              metrics=['accuracy'])                      # Track accuracy as performance metric

# 5. Train Model
history = model.fit(x_train, y_train, epochs=5, batch_size=64,  
                    validation_data=(x_test, y_test))  
# Train model on training data for 5 epochs
# batch_size=64 → updates weights after every 64 samples
# validation_data → check performance on test set during training

# 6. Evaluate Model
test_loss, test_acc = model.evaluate(x_test, y_test)     
# Evaluate model on test data → returns loss & accuracy

print(f"Test Accuracy: {test_acc:.4f}")  
# Print test accuracy up to 4 decimal places






