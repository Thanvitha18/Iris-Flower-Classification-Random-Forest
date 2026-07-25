# 🌲 Iris Flower Classification using Random Forest

## 📌 Project Overview

This project uses the **Random Forest Classifier** to predict the species of an iris flower based on its sepal and petal measurements. The model is trained using the Iris dataset from Scikit-learn and demonstrates how an ensemble learning algorithm can improve classification performance.

---

## 📂 Dataset

This project uses the **Iris Dataset** available in Scikit-learn.

### Features

* Sepal Length (cm)
* Sepal Width (cm)
* Petal Length (cm)
* Petal Width (cm)

### Target Classes

* Setosa
* Versicolor
* Virginica

---

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* Scikit-learn

---

## 🚀 Machine Learning Workflow

1. Import the required libraries
2. Load the Iris dataset
3. Convert the dataset into a Pandas DataFrame
4. Prepare features and target
5. Split the dataset into training and testing sets
6. Train the Random Forest Classifier
7. Make predictions
8. Evaluate the model using Accuracy Score
9. Predict the species of a new flower
10. Display feature importance

---

## 🌲 Algorithm Used

**Random Forest Classifier**

Random Forest is an ensemble machine learning algorithm that combines multiple Decision Trees. Each tree makes its own prediction, and the final prediction is determined by majority voting, making the model more robust and less prone to overfitting.

---

## 📈 Model Performance

* **Algorithm:** Random Forest Classifier
* **Accuracy:** **93.33% (0.9333)**

> *Note: Model accuracy may vary slightly depending on the train-test split and model parameters.*

---

## ⭐ Feature Importance

The model calculates the importance of each feature in making predictions. Typically, **petal length** and **petal width** are the most influential features for classifying Iris flowers.

---

## 📷 Output

The project displays:

* Model accuracy
* Predicted flower species
* Feature importance scores

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <repository-link>
```

### 2. Install the required packages

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python iris_random_forest.py
```

---

## 📁 Project Structure

```text
Iris_Flower_Classification_Random_Forest/
│── iris_random_forest.py
│── requirements.txt
│── README.md
```

---

## 🎯 Learning Outcomes

Through this project, I learned:

* Random Forest Classification
* Ensemble Learning
* Train-Test Split
* Model Training
* Predictions
* Accuracy Evaluation
* Feature Importance
* Machine Learning Workflow using Scikit-learn

---

## 📚 Future Improvements

* Tune hyperparameters such as `n_estimators` and `max_depth`
* Compare Random Forest with Decision Tree, KNN, and SVM
* Evaluate the model using additional metrics such as Precision, Recall, and F1-Score

---

⭐ If you found this project helpful, feel free to star the repository!
