import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.cluster import Birch
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, ConfusionMatrixDisplay

# Загрузка данных
data = pd.read_csv("StudentsPerformance_nnn.csv")
print(data.head()); print('```````````````````````````````````')

# Создание новых признаков
data['math_physics_avg'] = (data['math score'] + data['physics score']) / 2
data['reading_writing_avg'] = (data['reading score'] + data['writing score']) / 2

# Преобразование категориальных признаков
education_map = {
    "some high school": 0, "high school": 1, "some college": 2, "associate's degree": 3, "bachelor's degree": 4, "master's degree": 5 }

data['parental level of education'] = data['parental level of education'].map(education_map)
data['average_score'] = data[[ 'reading score', 'writing score', 'physics score']].mean(axis=1)
data['average_score_without_reading'] = data[['math score', 'writing score', 'physics score']].mean(axis=1)

race_map = {"group A": 0, "group B": 1, "group C": 2, "group D": 3, "group E": 4}
data['race'] = data['race/ethnicity'].map(race_map)

prep_lvl_map = {'none': 0, 'completed': 1}
data['prepare'] = data['test preparation course'].map(prep_lvl_map)

gender = {'male': 0, 'female': 1}
data['gender'] = data['gender'].map(gender)

lunch_map = {'standard': 1, 'free/reduced': 0}
data['lunch'] = data['lunch'].map(lunch_map)

# Создание входных данных для кластеризации
X_cluster = data[['math_physics_avg', 'reading_writing_avg', 'gender', 'prepare']]

# Инициализация и обучение модели Birch
model = Birch(n_clusters=8)
model.fit(X_cluster)

# Визуализация кластеризации Birch
plt.figure(figsize=(12, 4))
plt.subplot(1, 2, 1)
plt.scatter(data['math_physics_avg'], data['reading_writing_avg'], c=model.labels_, cmap='rainbow')

# Вычисление средних значений для линий
min_val = min(data['math_physics_avg'].min(), data['reading_writing_avg'].min())
max_val = max(data['math_physics_avg'].max(), data['reading_writing_avg'].max())
plt.plot([min_val, max_val], [min_val, max_val], color='black', linestyle='--', label='Средняя линия')

plt.xlabel('Средний балл за математику и физику')
plt.ylabel('Средний балл за чтение и письмо')
plt.title('Кластеризация с использованием Birch')
plt.legend()

# Кластеризация с Gaussian Mixture
X_gauss = data[['reading score', 'writing score', 'parental level of education', 'race']]

gauss_model = GaussianMixture(n_components=10)
gauss_model.fit(X_gauss)

# Визуализация кластеризации Gaussian Mixture
plt.subplot(1, 2, 2)
plt.scatter(data['reading score'], data['writing score'], c=gauss_model.predict(X_gauss), cmap='rainbow')
plt.xlabel('Баллы за чтение')
plt.ylabel('Баллы за письмо')
plt.title('Кластеризация (Gaussian): чтение vs письмо')
plt.show()

# Классификация. Модель KNeighborsClassifier
X_class = data[['reading score', 'writing score', 'physics score', 'math score']]
y_class = data['gender']

# Разделение на обучающую и тестовую выборки
X_train, X_test, y_train, y_test = train_test_split(X_class, y_class, test_size=0.2, random_state=42)

# Инициализация модели
best_k = 0
best_accuracy = 0

for k in range(1, 12):
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    knn_pred = knn.predict(X_test)
    accuracy = accuracy_score(y_test, knn_pred)
    #print(f"Точность для K={k}: {accuracy:.4f}")

    # Проверка, лучше ли текущая точность
    if accuracy > best_accuracy:
        best_k = k
        best_accuracy = accuracy

print(f"Лучшее значение K: {best_k}. Точность модели KNN составила: {best_accuracy:.4f}")

# Визуализация результатов классификации
plt.figure(figsize=(12, 4))
plt.subplot(1,2,1)
plt.scatter(data['math score'][:50], knn_pred[:50], c='r')
plt.scatter(data['math score'][:50], data['gender'][:50], c='g')
plt.title('KNN: Предсказание пола')

# Классификация моделью MLPC
X_class = data[['reading score', 'math score', 'physics score', 'gender']]
y_class = data['prepare']

# Разделение на обучающую и тестовую выборки
X_train, X_test, y_train, y_test = train_test_split(X_class, y_class, test_size=0.2, random_state=42)

mlp = MLPClassifier(hidden_layer_sizes=(50,), max_iter=2000)
mlp.fit(X_train, y_train)
mlp_pred = mlp.predict(X_test)

accuracy = accuracy_score(y_test, mlp_pred)
print(f"Точность модели MLPC составила: {accuracy:.4f}")

# Визуализация результатов классификации
plt.subplot(1,2,2)
plt.scatter(data['writing score'][:50], mlp_pred[:50], c='r')
plt.scatter(data['writing score'][:50], data['prepare'][:50], c='g')
plt.title("Результаты классификации MLPClassifier")

# Показать графики
plt.tight_layout()
plt.show()



