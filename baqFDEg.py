class Dog:
    """Класс для хранения данных о собаке и расчета ее суточной нормы КБЖУ."""

    # Коэффициенты активности для расчета суточной энергии (RER * коэффициент)
    ACTIVITY_MULTIPLIERS = {
        "низкая": 1.2,  # Стерилизованные, малоподвижные, склонность к полноте
        "средняя": 1.6,  # Обычные прогулки 1-2 часа в день
        "высокая": 2.0,  # Активные игры, спорт, рабочие собаки
        "щенок": 2.5  # Растущий организм (до 1 года)
    }

    def __init__(self, name: str, weight: float, activity: str):
        self.name = name
        self.weight = weight
        self.activity = activity.lower()
        self.daily_norms = self.calculate_norms()

    def calculate_norms(self) -> dict:
        """Расчет суточной потребности в калориях и БЖУ."""
        # Базовая потребность в энергии в покое (RER) = 70 * (вес ^ 0.75)
        rer = 70 * (self.weight ** 0.75)
        multiplier = self.ACTIVITY_MULTIPLIERS.get(self.activity, 1.6)

        kcal = rer * multiplier

        # Стандартное соотношение БЖУ для собак (примерно 30% белки, 15-20% жиры, остальное углеводы от калоража)
        # 1г белка = 4 ккал, 1г жира = 9 ккал, 1г углеводов = 4 ккал
        proteins = (kcal * 0.30) / 4
        fats = (kcal * 0.25) / 9
        carbs = (kcal * 0.45) / 4

        return {
            "kcal": round(kcal, 1),
            "proteins": round(proteins, 1),
            "fats": round(fats, 1),
            "carbs": round(carbs, 1)
        }

    def __str__(self):
        n = self.daily_norms
        return (f"Собака: {self.name} | Вес: {self.weight} кг | Активность: {self.activity}\n"
                f"Суточная норма: {n['kcal']} ккал (Б: {n['proteins']}г, Ж: {n['fats']}г, У: {n['carbs']}г)")


class Product:
    """Класс для описания продукта или промышленного корма (значения на 100 г)."""

    def __init__(self, name: str, kcal: float, proteins: float, fats: float, carbs: float,
                 is_commercial_feed: bool = False):
        self.name = name
        self.kcal = kcal
        self.proteins = proteins
        self.fats = fats
        self.carbs = carbs
        self.is_commercial_feed = is_commercial_feed


class RationCalculator:
    """Класс управления базой собак, продуктов и расчета рационов."""

    def __init__(self):
        self.dogs = []
        # Предзаполненная база базовых продуктов (на 100 г)
        self.products = {
            "говядина": Product("Говядина (нежирная)", 187, 18.9, 12.4, 0),
            "курица": Product("Куриная грудка", 113, 23.6, 1.9, 0.4),
            "гречка": Product("Гречка (отварная)", 110, 4.2, 1.1, 21.3),
            "рис": Product("Рис (отварной)", 116, 2.2, 0.5, 24.9),
            "тыква": Product("Тыква", 22, 1.0, 0.1, 4.4),
            "сухой корм": Product("Сухой корм (стандарт)", 360, 26.0, 15.0, 40.0, is_commercial_feed=True)
        }

    def register_dog(self):
        print("\n--- Регистрация питомца ---")
        name = input("Введите кличку собаки: ").strip()
        try:
            weight = float(input("Введите вес (в кг): "))
        except ValueError:
            print("Ошибка! Вес должен быть числом.")
            return

        print("Выберите уровень активности: низкая, средняя, высокая, щенок")
        activity = input("Активность: ").strip().lower()
        if activity not in Dog.ACTIVITY_MULTIPLIERS:
            print("Неизвестный уровень, установлена 'средняя' активность.")
            activity = "средняя"

        dog = Dog(name, weight, activity)
        self.dogs.append(dog)
        print(f"\nУспешно зарегистрирован! \n{dog}")


def add_product(self):
    print("\n--- Добавление нового продукта / корма ---")
    name = input("Название продукта: ").strip().lower()
    try:
        kcal = float(input("Калорийность (на 100 г): "))
        proteins = float(input("Белки (г на 100 г): "))
        fats = float(input("Жиры (г на 100 г): "))
        carbs = float(input("Углеводы (г на 100 г): "))
        is_feed = input("Это промышленный корм? (да/нет): ").strip().lower() == "да"
    except ValueError:
        print("Ошибка! Вводите числовые значения.")
        return

    self.products[name] = Product(name.capitalize(), kcal, proteins, fats, carbs, is_feed)
    print(f"Продукт '{name.capitalize()}' успешно добавлен в базу!")


def select_dog(self) -> Dog | None:
    if not self.dogs:
        print("Сначала зарегистрируйте хотя бы одну собаку!")
        return None

    print("\nВыберите собаку:")
    for idx, dog in enumerate(self.dogs, 1):
        print(f"{idx}. {dog.name} ({dog.weight} кг)")

    try:
        choice = int(input("Номер собаки: ")) - 1
        return self.dogs[choice]
    except (ValueError, IndexError):
        print("Неверный выбор.")
        return None


def calculate_ration(self):
    dog = self.select_dog()
    if not dog:
        return

    print("\nВыберите тип рациона:")
    print("1. Только натуральная еда (или один выбранный тип)")
    print("2. Смешанный (Промышленный корм + обычная еда)")
    mode = input("Ваш выбор (1 или 2): ").strip()

    target = dog.daily_norms.copy()
    ration_plan = []

    # Если выбран смешанный тип, сначала учитываем корм
    if mode == "2":
        feeds = [p for p in self.products.values() if p.is_commercial_feed]
        if not feeds:
            print("В базе нет промышленных кормов. Добавьте их через меню.")
            return

        print("\nДоступные корма:")
        for idx, f in enumerate(feeds, 1):
            print(f"{idx}. {f.name} ({f.kcal} ккал/100г)")

        try:
            f_idx = int(input("Выберите корм (номер): ")) - 1
            selected_feed = feeds[f_idx]
            feed_grams = float(input(f"Сколько грамм '{selected_feed.name}' планируете давать в день? "))
        except (ValueError, IndexError):
            print("Ошибка ввода.")
            return

        # Вычитаем КБЖУ корма из суточной нормы
        factor = feed_grams / 100.0
        target["kcal"] -= selected_feed.kcal * factor
        target["proteins"] -= selected_feed.proteins * factor
        target["fats"] -= selected_feed.fats * factor
        target["carbs"] -= selected_feed.carbs * factor

        ration_plan.append((selected_feed.name, round(feed_grams, 1)))

        if target["kcal"] <= 0:
            print("\nВнимание! Указанная порция корма полностью покрывает или превышает суточную норму калорий.")
            self._print_final_ration(dog, ration_plan, target)
            return

    # Подбор обычных продуктов на оставшуюся норму
    print("\nДоступные обычные продукты:")
    natural_products = {k: v for k, v in self.products.items() if not v.is_commercial_feed}
    for name, prod in natural_products.items():
        print(f"- {prod.name} (Ккал: {prod.kcal}, Б: {prod.proteins}, Ж: {prod.fats}, У: {prod.carbs})")

    print("\nВведите названия продуктов через запятую, из которых хотите составить остаток рациона")
    chosen_names = [x.strip().lower() for x in input("Продукты (например: говядина, гречка, тыква): ").split(",")]

    valid_products = [natural_products[name] for name in chosen_names if name in natural_products]

    if not valid_products:
        print("Не найдено ни одного корректного продукта из списка.")
        return

    # Распределяем оставшиеся калории поровну между выбранными натуральными продуктами
    kcal_per_product = target["kcal"] / len(valid_products)

    for prod in valid_products:
        if prod.kcal > 0:
            grams = (kcal_per_product / prod.kcal) * 100.0
            ration_plan.append((prod.name, round(grams, 1)))

            factor = grams / 100.0
            target["kcal"] -= prod.kcal * factor
            target["proteins"] -= prod.proteins * factor
            target["fats"] -= prod.fats * factor
            target["carbs"] -= prod.carbs * factor

        self._print_final_ration(dog, ration_plan, target)

        def _print_final_ration(self, dog: Dog, plan: list, remainder: dict):
            print("\n" + "=" * 40)
            print(f"ИТОГОВЫЙ РАЦИОН ДЛЯ: {dog.name.upper()}")
            print("=" * 40)
            for item, grams in plan:
                print(f"• {item}: {grams} г")

            print("-" * 40)
            print("Отклонение от идеального баланса БЖУ:")
            print(f"Белки: {round(-remainder['proteins'], 1)} г | "
                  f"Жиры: {round(-remainder['fats'], 1)} г | "
                  f"Углеводы: {round(-remainder['carbs'], 1)} г")
            print("(Отрицательное значение означает нехватку, положительное — избыток)")
            print("=" * 40)

    def main_menu():
        app = RationCalculator()

        while True:
            print("\n=== КАЛЬКУЛЯТОР РАЦИОНА СОБАКИ ===")
            print("1. Зарегистрировать собаку")
            print("2. Посмотреть список собак")
            print("3. Добавить продукт или корм в базу")
            print("4. Рассчитать рацион")
            print("0. Выход")

            choice = input("Выберите действие: ").strip()

            if choice == "1":
                app.register_dog()
            elif choice == "2":
                if not app.dogs:
                    print("\nСписок пуст.")
                else:
                    for dog in app.dogs:
                        print("\n" + str(dog))
            elif choice == "3":
                app.add_product()
            elif choice == "4":
                app.calculate_ration()
            elif choice == "0":
                print("Выход из программы.")
                break
            else:
                print("Неверная команда, попробуйте снова.")

    if __name__ == "__main__":
        main_menu()