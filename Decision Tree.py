from sklearn.tree import DecisionTreeClassifier

# Training data
X = [[1, 1], [1, 0], [0, 1], [0, 0]]

# Output labels
y = [1, 1, 0, 0]

# Create and train Decision Tree model
model = DecisionTreeClassifier()
model.fit(X, y)

# Prediction
result = model.predict([[1, 0]])

print("Prediction:", result)
