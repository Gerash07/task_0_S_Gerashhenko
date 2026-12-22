import psycopg2
import pandas as pd

connection = None

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5435",
        user="postgres",
        password="student",
        database="student_task"
    )
    print("✓ Подключение установлено")

    # 1–2. JOIN prices и products → DataFrame
    query = """
        SELECT
            p.id AS product_id,
            p.name AS product_name,
            p.category,
            pr.price,
            pr.created_at
        FROM prices pr
        JOIN products p ON pr.product_id = p.id
    """
    df = pd.read_sql(query, connection)
    print(df.head(10))
    print(df.info())
    print(f"\nВсего записей: {len(df)}")
    print(f"Уникальных товаров: {df['product_id'].nunique()}")
    print(f"Уникальных категорий: {df['category'].nunique()}")

    # 3. Описательная статистика по price
    print("\n=== Статистика по ценам ===")
    metrics = {
        'Среднее (mean)': df['price'].mean(),
        'Медиана (median)': df['price'].median(),
        'Ст. отклонение (std)': df['price'].std(),
        'Минимум (min)': df['price'].min(),
        'Максимум (max)': df['price'].max(),
    }
    for name, val in metrics.items():
        print(f"{name:25s}: {val:.2f} руб.")

    # 4. Квартили и IQR
    q1 = df['price'].quantile(0.25)
    q2 = df['price'].quantile(0.50)
    q3 = df['price'].quantile(0.75)
    iqr = q3 - q1
    print(f"\nQ1 (25%): {q1:.2f} руб.")
    print(f"Q2 (50%): {q2:.2f} руб.")
    print(f"Q3 (75%): {q3:.2f} руб.")
    print(f"IQR (Q3-Q1): {iqr:.2f} руб.")

    # Товары с ценой выше Q3
    above_q3 = df[df['price'] > q3][['product_name', 'category', 'price']]
    print("\n=== Товары с ценой выше Q3 ===")
    print(above_q3.sort_values('price', ascending=False).to_string(index=False))

    # 5. Группировка по категории
    by_cat = df.groupby('category')['price'].agg(
        count='count',
        mean='mean',
        median='median',
        std='std'
    ).round(2).sort_values('mean', ascending=False)
    print("\n=== Статистика по категориям (по убыванию средней цены) ===")
    print(by_cat.to_string())

    # 6. Разброс цен по товарам
    by_product = df.groupby(['product_id', 'product_name', 'category'])['price'].agg(
        min_price='min',
        max_price='max'
    ).reset_index()
    by_product['spread'] = by_product['max_price'] - by_product['min_price']
    top5 = by_product.sort_values('spread', ascending=False).head(5)
    print("\n=== Топ-5 товаров с наибольшим разбросом цен ===")
    print(top5[['product_name', 'category', 'min_price', 'max_price', 'spread']].to_string(index=False))

except Exception as error:
    print(f"Ошибка: {error}")

finally:
    if connection is not None:
        connection.close()
        print("\nСоединение закрыто.")