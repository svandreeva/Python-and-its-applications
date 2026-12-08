import pandas as pd
import matplotlib.pyplot as plt

# Загрузка данных
cr = pd.read_csv('constructor_results.csv')
cs = pd.read_csv('constructor_standings.csv')
cnstr = pd.read_csv('constructors.csv')
race_data = pd.read_csv('races.csv')

# Фильтрация данных для McLaren
mclaren_id = cnstr[cnstr['constructorRef'] == 'mclaren']['constructorId'].values[0]
mclaren_data = pd.merge(
    pd.merge(cr[cr['constructorId'] == mclaren_id], cs[cs['constructorId'] == mclaren_id], on=['raceId', 'constructorId'], suffixes=('_results', '_standings')), race_data, on=['raceId']
)

# Функция для создания всех графиков
def create_plots(data):
    plt.figure(figsize=(12, 8))

    # Линейный график средней оценки по годам
    avg_points_per_year = data.groupby('year')['points_results'].mean().reset_index()
    plt.subplot(2, 2, 1)
    plt.plot(avg_points_per_year['year'], avg_points_per_year['points_results'], marker='o')
    plt.title('Средние очки по годам для McLaren')
    plt.xlabel('Год')
    plt.ylabel('Средние очки')
    plt.grid(True)

    # График рассеяния для очков и позиций
    plt.subplot(2, 2, 2)
    scatter = plt.scatter(data['points_results'], data['position'], c=data['year'], cmap='viridis', alpha=0.7)
    plt.colorbar(scatter, label='Год')
    plt.title('Рассеяние: Очки и Позиции')
    plt.xlabel('Очки')
    plt.ylabel('Позиция')
    plt.gca().invert_yaxis()  # Инвертируем ось y

    # Группировка данных по годам для средних очков и побед
    avg_data = data.groupby('year').agg({'points_results': 'mean', 'wins': 'max'}).reset_index()

    # Создание 3D графика
    ax = plt.subplot(2, 2, 3, projection='3d')
    x = avg_data['year']
    y = avg_data['points_results']
    z = avg_data['wins']

    ax.scatter(x, y, z, color='b', s=50, alpha=0.6)
    ax.set_xlabel('Год')
    ax.set_ylabel('Средние очки (За год)')
    ax.set_zlabel('Количество побед (За год)')
    ax.set_title('3D график: Средние очки и победы команды McLaren по годам')

    # Гистограмма для очков
    plt.subplot(2, 2, 4)
    plt.hist(data['points_results'], bins=20, color='skyblue', edgecolor='black')
    plt.title('Гистограмма очков')
    plt.xlabel('Очки')
    plt.ylabel('Частота')

    plt.tight_layout()
    plt.show()

    # Горизонтальный срез
    sliced_data = data[(data['points_results'] > 0) & (data['position'] < 20)]  # Условие
    plt.figure(figsize=(12, 8))

    # Линейный график для горизонтального среза
    avg_points_per_year_sliced = sliced_data.groupby('year')['points_results'].mean().reset_index()
    plt.subplot(2, 2, 1)
    plt.plot(avg_points_per_year_sliced['year'], avg_points_per_year_sliced['points_results'], marker='o')
    plt.title('Средние очки по годам (Срез)')
    plt.xlabel('Год')
    plt.ylabel('Средние очки')
    plt.grid(True)

    # График рассеяния для горизонтального среза
    plt.subplot(2, 2, 2)
    scatter = plt.scatter(sliced_data['points_results'], sliced_data['position'], c=sliced_data['year'], cmap='plasma', alpha=0.7)
    plt.colorbar(scatter, label='Год')
    plt.title('Рассеяние: Очки и Позиции (Срез)')
    plt.xlabel('Очки')
    plt.ylabel('Позиция')
    plt.gca().invert_yaxis()  # Инвертируем ось y

    # Группировка данных по годам для среднего очков и побед (срез)
    avg_data_sliced = sliced_data.groupby('year').agg({'points_results': 'mean', 'wins': 'max'}).reset_index()

    # 3D график для горизонтального среза
    ax = plt.subplot(2, 2, 3, projection='3d')
    x_sliced = avg_data_sliced['year']
    y_sliced = avg_data_sliced['points_results']
    z_sliced = avg_data_sliced['wins']

    ax.scatter(x_sliced, y_sliced, z_sliced, color='orange', s=50, alpha=0.6)
    ax.set_xlabel('Год')
    ax.set_ylabel('Средние очки (За год)')
    ax.set_zlabel('Количество побед (За год)')
    ax.set_title('3D график (Срез): Средние очки и победы команды McLaren по годам')

    # Гистограмма для горизонтального среза
    plt.subplot(2, 2, 4)
    plt.hist(sliced_data['points_results'], bins=20, color='lightgreen', edgecolor='black')
    plt.title('Гистограмма очков (Срез)')
    plt.xlabel('Очки')
    plt.ylabel('Частота')
    plt.tight_layout()
    plt.show()

# Создание графиков
create_plots(mclaren_data)