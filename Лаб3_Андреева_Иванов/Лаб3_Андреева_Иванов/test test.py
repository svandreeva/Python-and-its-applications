
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import Birch
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression

# Загрузка данных
data = pd.read_csv('StudentsPerformance_nnn.csv')
print(data.head()); print('```````````````````````````````````')

# Создание новых признаков
data['math_physics_avg'] = (data['math score'] + data['physics score']) / 2
data['reading_writing_avg'] = (data['reading score'] + data['writing score']) / 2

# Преобразование категориальных признаков
education_map = {'some high school': 0, 'high school': 1, 'some college': 2, "associate's degree": 3, "bachelor's degree": 4, "master's degree": 5}

data['parental level of education'] = data['parental level of education'].map(education_map)
data['race'] = data['race/ethnicity'].map({'group A': 0, 'group B': 1, 'group C': 2, 'group D': 3, 'group E': 4})
data['prepare'] = data['test preparation course'].map({'none': 0, 'completed': 1})
data['gender'] = data['gender'].map({'male': 0, 'female': 1})
data['lunch'] = data['lunch'].map({'standard': 1, 'free/reduced': 0})

# Создание и обучение модели Birch
birch_model = Birch(n_clusters=8)
birch_model.fit(data[['math_physics_avg', 'reading_writing_avg', 'gender', 'prepare']])

# Визуализация Birch
plt.figure(figsize=(12, 4))
plt.subplot(1, 2, 1)
plt.scatter(data['math_physics_avg'], data['reading_writing_avg'], c=birch_model.labels_, cmap='rainbow')

# Вычисление средних значений для линий
min_val = min(data['math_physics_avg'].min(), data['reading_writing_avg'].min())
max_val = max(data['math_physics_avg'].max(), data['reading_writing_avg'].max())
plt.plot([min_val, max_val], [min_val, max_val], color='black', linestyle='--', label='Средняя линия')

plt.xlabel('Средний балл за математику и физику')
plt.ylabel('Средний балл за чтение и письмо')
plt.title('Кластеризация методом Birch')
plt.legend()

# Кластеризация Gaussian Mixture
X_gauss = data[['reading score', 'writing score', 'parental level of education', 'race']]

gauss_model = GaussianMixture(n_components=10)
gauss_model.fit(X_gauss)

# Визуализация Gaussian Mixture
plt.subplot(1, 2, 2)
plt.scatter(data['reading score'], data['writing score'], c=gauss_model.predict(X_gauss), cmap='rainbow')
plt.xlabel('Баллы за чтение')
plt.ylabel('Баллы за письмо')
plt.title('Кластеризация (Gaussian): чтение vs письмо')
plt.show()

# Классификация моделью KNN. Зависимость пола и баллов по математике
best_k = 0
best_accuracy = 0

for k in range(1, 13):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(data[['reading score', 'writing score', 'physics score']], data['gender'])
    pred = model.predict(data[['reading score', 'writing score', 'physics score']])
    accuracy = accuracy_score(data['gender'], pred)

    if accuracy > best_accuracy:
        best_k = k
        best_accuracy = accuracy

print(f"Лучшее значение K: {best_k}, Точность модели KNN: {best_accuracy:.4f}")

plt.figure(figsize=(12, 4))
plt.subplot(1,2,1)
plt.scatter(data['math score'][:50], pred[:50], c='r')
plt.scatter(data['math score'][:50], data['gender'][:50], c='g')
plt.title('KNN: Предсказание пола')

# Классификация моделью MLPC. Зависимость уровня подготовки и баллов по письму
hidden_layer_sizes = [(10,), (30,), (50,), (70,)]
best_size = 0
best_accuracy = 0

for size in hidden_layer_sizes:
    model = MLPClassifier(hidden_layer_sizes=size, max_iter=2000)
    model.fit(data[['reading score', 'physics score', 'math score', 'gender']], data['prepare'])
    pred = model.predict(data[['reading score', 'physics score', 'math score', 'gender']])
    accuracy = accuracy_score(data['prepare'], pred)

    if accuracy > best_accuracy:
        best_size = size
        best_accuracy = accuracy

print(f"Лучший размер слоя: {best_size}, Точность модели MLPC: {best_accuracy:.4f}")
print('\n```````````````````````````````')

plt.subplot(1,2,2)
plt.scatter(data['writing score'][:50], pred[:50], c='r')
plt.scatter(data['writing score'][:50], data['prepare'][:50], c='g')
plt.title('MLPC: Готовился ли студент?')
plt.show()

# Логистическая регрессия. Зависимость баллов за чтение от образования родителей
logreg = LogisticRegression(max_iter=2000)
scaler = StandardScaler()
X = data[['parental level of education', 'physics score', 'math score', 'writing score']]
X_scaled = scaler.fit_transform(X)  # Нормализация данных

# Целевой признак (бинаризация reading score)
Y = (data['reading score'] > 50).astype(int)

logreg.fit(X_scaled, Y)
pred = logreg.predict(X_scaled)

accuracy = accuracy_score(Y, pred)
print(f"Точность модели логистической регрессии: {accuracy:.4f}")
plt.scatter(pred[:130], data['parental level of education'][:130], c='r')
plt.scatter(data['reading score'][:130], data['parental level of education'][:130], c='g')
plt.show()

