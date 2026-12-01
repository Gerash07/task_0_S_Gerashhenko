breeding_ground = input("Введите название питательной среды:")
agar_consentration = input("Введите концентрацию агара (%):")
temperature = input("Введите температуру стерилизации (°C):")

with open("recipe.txt", "w", encoding="utf-8") as card:
    card.write(f"{breeding_ground}\n\t{agar_consentration}, {temperature}")
print("Файл 'recipe.txt' успешно сформирован!")
