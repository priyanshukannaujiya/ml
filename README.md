# Machine Learning Lab Practicals Guide 🎯

Complete, exam-ready study guide formatted for easy revision. Strictly covers theory, runnable beginner-friendly python code, and line-by-line explanations.

---

### 👉 Experiment 1: Linear Regression

**📚 THEORY**
Linear Regression is a **supervised learning algorithm** used for predicting a **continuous value** based on input features. It finds the **best-fit straight line** (y = mx + c) that minimizes the error between your predicted answers and the actual real-world answers.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Loads the numpy library to create and manage numbers in arrays.
* `from sklearn.linear_model import LinearRegression`: Loads the built-in linear regression math from scikit-learn.
* `X = np.array([[1], [2], [3], [4], [5]])`: Creates input data (machine learning models need this as a 2D array).
* `y = np.array([2, 4, 5, 4, 5])`: Creates the output target answers for the given inputs.
* `model = LinearRegression()`: Creates an empty linear regression machine learning model.
* `model.fit(X, y)`: Teaches the model by showing it the `X` inputs and `y` answers.
* `prediction = model.predict([[6]])`: Asks the trained model to guess the answer for a new unseen input, 6.
* `print("Prediction:", prediction)`: Shows the final guessed number on the screen.

---

### 👉 Experiment 2: Logistic Regression

**📚 THEORY**
Logistic Regression is a **classification algorithm** used to predict a **binary outcome** (like 0 or 1, Pass or Fail). Instead of a straight line, it uses an **S-shaped curve (Sigmoid function)** to squash probability numbers between 0 and 1.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Imports the numpy library to work with numerical data arrays.
* `from sklearn.linear_model import LogisticRegression`: Imports the logistic regression tool for classification.
* `X = np.array([[1], [2], [4], [5], [6]])`: Creates the input data, representing hours studied.
* `y = np.array([0, 0, 1, 1, 1])`: Creates target labels, where 0 means fail and 1 means pass.
* `model = LogisticRegression()`: Initializes the logistic regression machine learning model.
* `model.fit(X, y)`: Trains the model using our study hours and pass/fail results.
* `prediction = model.predict([[3]])`: Makes the model predict if a student studying 3 hours will pass.
* `print("Will pass?:", prediction)`: Prints the predicted categorical result (0 or 1) to the screen.

---

### 👉 Experiment 3: Support Vector Machine (SVM)

**📚 THEORY**
Support Vector Machine (SVM) finds the best **hyperplane (decision boundary)** that widely separates different classes of data. It focuses on the **support vectors**, which are the data points closest to the separating line, to maximize the distance (margin) between categories.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Loads numpy to handle our dataset as numerical arrays.
* `from sklearn.svm import SVC`: Imports the Support Vector Classifier (SVC) tool from scikit-learn.
* `X = np.array([[1, 2], [1, 4], [5, 6], [5, 8]])`: Creates 4 input points, each having two features (X and Y coordinates).
* `y = np.array([0, 0, 1, 1])`: Assigns a class (group 0 or group 1) to each of the distinct input points.
* `model = SVC(kernel='linear')`: Creates an SVM model that specifically uses a basic straight line to separate data.
* `model.fit(X, y)`: Makes the SVM learn exactly where to draw the best line between class 0 and class 1.
* `prediction = model.predict([[6, 6]])`: Asks the model to classify a brand new point at coordinates [6,6].
* `print("Predicted class:", prediction)`: Prints the group number (0 or 1) that the new point belongs to.

---

### 👉 Experiment 4: Hebbian Learning Algorithm

**📚 THEORY**
Hebbian Learning is a biological concept turned into math, following the rule: **"Neurons that fire together, wire together."** It updates network connections by multiplying the input with the output, **strengthening the weight** if both signals are active simultaneously.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Brings in numpy for handling numbers easily.
* `X = np.array(...)`: Creates a table of logic gate inputs converted to positive 1 and negative 1.
* `Y = np.array(...)`: Creates the desired true/false output answers for those respective inputs.
* `w = np.array([0, 0])`: Starts the model's memory (weights) at zero.
* `b = 0`: Starts the model's bias (an extra adjustment number) at zero.
* `for i in range(len(X)):`: Starts a loop to read through every single row of our data.
* `w = w + X[i] * Y[i]`: Updates weights by multiplying the current input with output (the Hebbian rule formula).
* `b = b + Y[i]`: Updates the bias by simply adding the current target output to it.
* `print("Final Weights:", w)`: Displays the final mathematical weight values the network learned.

---

### 👉 Experiment 5: Expectation-Maximization (EM) Algorithm

**📚 THEORY**
The EM algorithm is a **clustering method** used when there are hidden (unobserved) variables in your data. It alternates between an **Expectation (E) step** (guessing missing data) and a **Maximization (M) step** (updating parameters based on those guesses) until it gets the best result.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Loads numpy to make building coordinate data arrays easier.
* `from sklearn.mixture import GaussianMixture`: Imports the specific EM algorithm called Gaussian Mixture Model.
* `X = np.array(...)`: Creates 4 generic data points grouped loosely in two completely different areas.
* `em_model = GaussianMixture(n_components=2)`: Sets up the EM algorithm and tells it to search for exactly "2" clusters.
* `em_model.fit(X)`: Runs the alternating Expectation and Maximization math until it finds the best groupings.
* `clusters = em_model.predict(X)`: Asks the model to assign each original point to cluster number 0 or 1.
* `print("Assigned Clusters:", clusters)`: Shows the array of cluster labels assigned to the screen.

---

### 👉 Experiment 6: McCulloch-Pitts Model

**📚 THEORY**
The McCulloch-Pitts model is the **simplest artificial neuron**, acting basically as a logic gate. It simply multiplies inputs by weights, sums them up, and outputs a 1 **ONLY if the sum passes a strictly defined threshold value**.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Brings in the math library for numerical arrays.
* `inputs = np.array([1, 1])`: Defines the incoming signals to the neuron (both are "ON" or 1).
* `weights = np.array([1, 1])`: Sets the importance of both inputs equally to 1.
* `threshold = 2`: Defines the minimum score needed for the neuron to actually "fire".
* `net_input = np.dot(inputs, weights)`: Multiplies inputs by weights and adds them together (1*1 + 1*1 = 2).
* `if net_input >= threshold:`: Checks if our calculated score passed the required limit of 2.
* `output = 1`: If the threshold is met, the neuron turns ON and outputs the number 1.
* `else: output = 0`: If the threshold is not met, the neuron stays OFF and outputs 0.
* `print("Neuron Output:", output)`: Shows the final active/inactive decision of the mathematical neuron.

---

### 👉 Experiment 7: Single Layer Perceptron Learning Algorithm

**📚 THEORY**
A Single Layer Perceptron is the foundational neural network for **linearly separable data**. It takes inputs, multiplies them by weights, and guesses an output. If it is wrong, it immediately **updates its weights iteratively** backwards to reduce the error step-by-step.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Prepares python for handling math matrices.
* `X = np.array(...)`: Sets up four different input combinations (representing an OR logic gate).
* `y = np.array([0, 1, 1, 1])`: Provides the correct expected answers for an OR gate.
* `w = np.array([0.0, 0.0])`: Initializes the weight connections randomly as zero.
* `learning_rate = 0.1`: Sets how aggressively the model adjusts itself when it makes a mistake.
* `for epoch in range(10):`: Forces the code to repeat the entire learning process 10 full times.
* `for i in range(len(X)):`: A nested loop to look at each of the four data points individually.
* `prediction = 1 if np.dot(...) else 0`: It guesses 1 if the input/weight sum is positive, otherwise it guesses 0.
* `error = y[i] - prediction`: Calculates the mistake by subtracting the computer's guess from the true answer.
* `w = w + learning_rate * error * X[i]`: The formula that mathematically bumps the weights up or down to correct the error.
* `print("Trained Weights:", w)`: Displays the final, corrected weights after learning is done.

---

### 👉 Experiment 8: Error Backpropagation Perceptron Training Algorithm

**📚 THEORY**
Backpropagation is the core algorithm used in modern **multi-layer networks**. It makes a forward pass to calculate an output, finds the error, and then passes the error **backward through the hidden layers**, adjusting weights via calculus (gradient descent) to solve complex, non-linear problems.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Brings in numpy for structuring our numerical arrays.
* `from sklearn.neural_network import MLPClassifier`: Imports a ready-made neural network that handles backpropagation internally.
* `X = np.array(...)`: Creates input data representing the challenging XOR gate problem.
* `y = np.array([0, 1, 1, 0])`: Creates the specific correct answers for the XOR inputs.
* `model = MLPClassifier(hidden_layer_sizes=(2,), max_iter=1000)`: Creates a neural network with 1 hidden layer containing 2 neurons, allowing it a maximum of 1000 tries to learn.
* `model.fit(X, y)`: Starts the learning process, using backpropagation behind the scenes to optimize weights.
* `predictions = model.predict(X)`: Asks the fully trained network to predict answers for our original data points.
* `print("Predictions:", predictions)`: Prints what the network successfully learned.

---

### 👉 Experiment 9: Principal Component Analysis (PCA)

**📚 THEORY**
PCA is an unsupervised **dimensionality reduction technique**. It transforms massive datasets with many columns into a smaller dataset containing the most important patterns (Principal Components) while **retaining as much variance/information as possible**.

**🧠 LINE-BY-LINE EXPLANATION**
* `import numpy as np`: Starts numpy so we can easily create matrices.
* `from sklearn.decomposition import PCA`: Imports the PCA logic tool used to compress data.
* `X = np.array(...)`: Creates 3 rows of data, where each row has 3 different features (3 separate columns).
* `pca = PCA(n_components=2)`: Configures the PCA tool to compress our data down to just the 2 most important columns.
* `reduced_data = pca.fit_transform(X)`: Analyzes the math patterns and instantly compresses the dataset from 3 to 2 dimensions.
* `print("Original Shape:", X.shape)`: Shows the dimension size of the data before compression (which is 3 columns).
* `print("Reduced Shape:", reduced_data.shape)`: Shows the new, smaller dimension size after compression (which is 2 columns).
