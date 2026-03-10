class LoanPayment:
    """
    Клас для розрахунку щомісячного платежу за безвідсотковим кредитом.
    Використовує механізм властивостей (properties) для інкапсуляції.
    """

    def __init__(self, loan_amount: float, months: int):
        # Використовуємо сетери для ініціалізації, щоб спрацювала валідація
        self.loan_amount = loan_amount
        self.months = months

    # --- Робота з сумою кредиту (loan_amount) ---

    @property
    def loan_amount(self):
        """Гетер для отримання суми кредиту."""
        return self.__loan_amount

    @loan_amount.setter
    def loan_amount(self, value):
        """Сетер для встановлення суми кредиту з валідацією."""
        if value <= 0:
            raise ValueError("Сума кредиту повинна бути більшою за нуль!")
        self.__loan_amount = value

    # --- Робота з терміном (months) ---

    @property
    def months(self):
        """Гетер для отримання терміну кредиту."""
        return self.__months

    @months.setter
    def months(self, value):
        """Сетер для встановлення терміну з валідацією."""
        if value <= 0:
            raise ValueError("Термін кредиту повинен бути більшим за нуль!")
        self.__months = int(value)

    # --- Основна логіка ---

    def calculate_monthly_payment(self) -> float:
        """Метод для обчислення щомісячного платежу."""
        return self.loan_amount / self.months

    def __str__(self):
        """Текстове представлення об'єкта (єдиний стиль звернення через property)."""
        return f"Кредит: сума={self.loan_amount}, термін={self.months} міс."


# --- Блок демонстрації (Main) ---

if __name__ == "__main__":
    print("--- Програма розрахунку кредитного платежу ---")

    try:
        # Отримання даних від користувача
        amount = float(input("Введіть суму кредиту: "))
        term = int(input("Введіть термін (у місяцях): "))

        # Створення екземпляру класу
        loan = LoanPayment(amount, term)

        # Вивід інформації та результату
        print(f"Об'єкт створено: {loan}")
        payment = loan.calculate_monthly_payment()
        print(f"Щомісячний платіж: {payment:.2f} грн/міс")

        # Демонстрація роботи сетера (спроба встановити некоректне значення)
        print("\nСпроба змінити суму на -500...")
        loan.loan_amount = -500

    except ValueError as e:
        print(f"Помилка валідації: {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")