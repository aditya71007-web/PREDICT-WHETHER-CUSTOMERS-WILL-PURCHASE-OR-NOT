import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Sample dataset
X = np.array([
    [20, 2, 1],
    [22, 2, 1],
    [30, 3, 1],
    [20, 1, 0],
    [25, 1, 1],
    [18, 1, 0]
])

y = np.array([1, 1, 1, 0, 1, 0])

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)


def predict_eye_problems(age: int, hours: int, addiction_status: int):
    user_data = np.array([[age, hours, addiction_status]])
    prediction = model.predict(user_data)

    if prediction[0] == 1:
        return "The person is likely to have eye problems."
    else:
        return "The person is unlikely to have eye problems."