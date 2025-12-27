import random

def generator ():
    prefixes = ["Меч", "Посох", "Амулет", "Кольцо", "Плащ", "Шлем", "Кинжал", "Сфера"]
    elements = ["Лунного", "Солнечного", "Древнего", "Проклятого", "Небесного", "Теневого"]
    suffixes = ["Мороза", "Пламени", "Разума", "Хаоса", "Света", "Пустоты", "Вечности"]

    effects = [
        "усиливает заклинания стихии в 2 раза",
        "восстанавливает 5% здоровья при ударе",
        "дает невидимость в тени",
        "увеличивает скорость передвижения на 20%",
        "позволяет понимать язык животных",
        "отражает 10% входящего урона обратно в противника"
    ]

    rarities = {
        "Обычный": (100, 500),
        "Редкий": (501, 1500),
        "Эпический": (1501, 5000),
        "Легендарный": (5001, 20000)
    }

    
    name = f"{random.choice(prefixes)} {random.choice(elements)} {random.choice(suffixes)}"
    rarity = random.choice(list(rarities.keys()))
    effect = random.choice(effects)
    
    
    price_range = rarities[rarity]
    price = random.randint(price_range[0], price_range[1])

    print(f"Новый Артефакт")
    print(f"Артефакт: {name}")
    print(f"Редкость: {rarity}")
    print(f"Эффект: {effect}")
    print(f"Цена: {price} золотых")
    print("-" * 30)


if __name__ == "__main__":
    generator()