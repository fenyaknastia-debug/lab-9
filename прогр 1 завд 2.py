class GrowthRate:
    """
    Клас для розрахунку темпу росту показника (у відсотках).
    Демонструє інкапсуляцію через властивості (properties).
    """

    def __init__(self, start_value: float, end_value: float):
        # Використовуємо сетери навіть при ініціалізації для перевірки даних
        self.start_value = start_value
        self.end_value = end_value

    # --- Робота з початковим значенням (start_value) ---

    @property
    def start_value(self):
        """Гетер для отримання початкового значення."""
        return self.__start_value

    @start_value.setter
    def start_value(self, value):
        """Сетер для встановлення початкового значення з валідацією."""
        if value <= 0:
            raise ValueError("Початкове значення повинно бути більшим за нуль!")
        self.__start_value = value

    # --- Робота з кінцевим значенням (end_value) ---

    @property
    def end_value(self):
        """Гетер для отримання кінцевого значення."""
        return self.__end_value

    @end_value.setter
    def end_value(self, value):
        """Сетер для встановлення кінцевого значення з валідацією."""
        if value <= 0:
            raise ValueError("Кінцеве значення повинно бути більшим за нуль!")
        self.__end_value = value

    # --- Основна логіка ---

    def calculate_growth_rate(self) -> float:
        """
        Метод для обчислення темпу росту за формулою:
        ((End - Start) / Start) * 100
        """
        # Використовуємо властивості для дотримання єдиного стилю
        return ((self.end_value - self.start_value) / self.start_value) * 100

    def __str__(self):
        """Текстове представлення об'єкта."""
        return f"Показник(початок={self.start_value}, кінець={self.end_value})"


# --- Блок демонстрації (Main) ---

if __name__ == "__main__":
    print("--- Програма розрахунку темпу росту ---")

    try:
        # Отримання даних від користувача
        val_start = float(input("Введіть початкове значення: "))
        val_end = float(input("Введіть кінцеве значення: "))

        # Створення екземпляру класу
        growth = GrowthRate(val_start, val_end)

        # Вивід інформації та результату
        print(f"Об'єкт створено: {growth}")
        rate = growth.calculate_growth_rate()
        print(f"Темп росту: {rate:.2f}%")

        # Демонстрація роботи сетера (спроба встановити некоректне значення)
        print("\nСпроба змінити початкове значення на -5...")
        growth.start_value = -5

    except ValueError as e:
        # Перехоплення помилок валідації та некоректного введення
        print(f"Помилка: {e}")
    except Exception as e:
        # Перехоплення інших можливих помилок
        print(f"Виникла непередбачувана помилка: {e}")