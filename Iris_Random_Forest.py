import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
iris=load_iris()
data=pd.DataFrame(iris.data,columns=iris.feature_names)
data['species']=iris.target
print(data.head(5))
print(data.shape)
X=data.drop("species",axis=1)
y=data['species']
X_train,X_test,y_train,y_test=train_test_split(X,y,train_size=0.2,random_state=42)
model=RandomForestClassifier(n_estimators=100,random_state=42)
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
accuracy=accuracy_score(y_test,y_pred)
print("Accuracy= ",accuracy)
new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(new_flower)

print("Predicted Class:", iris.target_names[prediction[0]])
importance=model.feature_importances_

for feature, score in zip(iris.feature_names,importance):
    print(f"{feature}: {score:.3f}")

