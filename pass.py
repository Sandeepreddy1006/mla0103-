from sklearn.tree import DecisionTreeClassifier

X = [[20], [30], [40], [50], [60]]
y = ["Fail", "Fail", "Pass", "Pass", "Pass"]

model = DecisionTreeClassifier()
model.fit(X, y)

marks = [[45]]
result = model.predict(marks)

print("Result:", result[0])
