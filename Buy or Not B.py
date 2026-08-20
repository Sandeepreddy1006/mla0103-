from sklearn.tree import DecisionTreeClassifier

X = [[10], [20], [30], [40], [50]]
y = ["No", "No", "Yes", "Yes", "Yes"]

model = DecisionTreeClassifier()
model.fit(X, y)

age = [[35]]
result = model.predict(age)

print("Will Buy:", result[0])
