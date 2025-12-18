class Vehicle:
    """Базовий клас 'Транспортний засіб'"""
    
    def __init__(self, name, cost, speed, year):
        self.__name = name
        self.__cost = cost
        self.__speed = speed
        self.__year = year
    
    def get_name(self):
        """Повертає назву транспортного засобу"""
        return self.__name
    
    def get_cost(self):
        """Повертає вартість"""
        return self.__cost
    
    def get_speed(self):
        """Повертає швидкість"""
        return self.__speed
    
    def get_year(self):
        """Повертає рік випуску"""
        return self.__year
    
    def set_name(self, name):
        """Встановлює назву"""
        self.__name = name
    
    def set_cost(self, cost):
        """Встановлює вартість"""
        if cost >= 0:
            self.__cost = cost
    
    def set_speed(self, speed):
        """Встановлює швидкість"""
        if speed >= 0:
            self.__speed = speed
    
    def set_year(self, year):
        """Встановлює рік випуску"""
        if 1900 <= year <= 2025:
            self.__year = year
    
    def display_info(self):
        """Виводить інформацію про транспортний засіб"""
        print(f"Назва: {self.__name}")
        print(f"Вартість: ${self.__cost:,.2f}")
        print(f"Швидкість: {self.__speed} км/год")
        print(f"Рік випуску: {self.__year}")
    
    def get_type(self):
        """Повертає тип транспортного засобу"""
        return "Транспортний засіб"

class Airplane(Vehicle):
    """Клас 'Літак' - успадковує Vehicle"""
    
    def __init__(self, name, cost, speed, year, altitude, passengers):
        super().__init__(name, cost, speed, year)
        self.__altitude = altitude
        self.__passengers = passengers
    
    def get_altitude(self):
        """Повертає висоту польоту"""
        return self.__altitude
    
    def get_passengers(self):
        """Повертає кількість пасажирів"""
        return self.__passengers
    
    def set_altitude(self, altitude):
        """Встановлює висоту польоту"""
        if altitude >= 0:
            self.__altitude = altitude
    
    def set_passengers(self, passengers):
        """Встановлює кількість пасажирів"""
        if passengers >= 0:
            self.__passengers = passengers
    
    def display_info(self):
        """Виводить інформацію про літак"""
        print(f"\n{'='*50}")
        print(f"ТИП: ЛІТАК")
        print(f"{'='*50}")
        super().display_info()
        print(f"Висота польоту: {self.__altitude} м")
        print(f"Кількість пасажирів: {self.__passengers}")
        print(f"{'='*50}")
    
    def get_type(self):
        """Повертає тип транспортного засобу"""
        return "Літак"

class Car(Vehicle):
    """Клас 'Автомобіль' - успадковує Vehicle"""
    
    def __init__(self, name, cost, speed, year, fuel_type, engine_volume):
        super().__init__(name, cost, speed, year)
        self.__fuel_type = fuel_type
        self.__engine_volume = engine_volume
    
    def get_fuel_type(self):
        """Повертає тип палива"""
        return self.__fuel_type
    
    def get_engine_volume(self):
        """Повертає об'єм двигуна"""
        return self.__engine_volume
    
    def set_fuel_type(self, fuel_type):
        """Встановлює тип палива"""
        self.__fuel_type = fuel_type
    
    def set_engine_volume(self, engine_volume):
        """Встановлює об'єм двигуна"""
        if engine_volume > 0:
            self.__engine_volume = engine_volume
    
    def display_info(self):
        """Виводить інформацію про автомобіль"""
        print(f"\n{'='*50}")
        print(f"ТИП: АВТОМОБІЛЬ")
        print(f"{'='*50}")
        super().display_info()
        print(f"Тип палива: {self.__fuel_type}")
        print(f"Об'єм двигуна: {self.__engine_volume} л")
        print(f"{'='*50}")
    
    def get_type(self):
        """Повертає тип транспортного засобу"""
        return "Автомобіль"

class Ship(Vehicle):
    """Клас 'Корабель' - успадковує Vehicle"""
    
    def __init__(self, name, cost, speed, year, passengers, home_port):
        super().__init__(name, cost, speed, year)
        self.__passengers = passengers
        self.__home_port = home_port
    
    def get_passengers(self):
        """Повертає кількість пасажирів"""
        return self.__passengers
    
    def get_home_port(self):
        """Повертає порт приписки"""
        return self.__home_port
    
    def set_passengers(self, passengers):
        """Встановлює кількість пасажирів"""
        if passengers >= 0:
            self.__passengers = passengers
    
    def set_home_port(self, home_port):
        """Встановлює порт приписки"""
        self.__home_port = home_port
    
    def display_info(self):
        """Виводить інформацію про корабель"""
        print(f"\n{'='*50}")
        print(f"ТИП: КОРАБЕЛЬ")
        print(f"{'='*50}")
        super().display_info()
        print(f"Кількість пасажирів: {self.__passengers}")
        print(f"Порт приписки: {self.__home_port}")
        print(f"{'='*50}")
    
    def get_type(self):
        """Повертає тип транспортного засобу"""
        return "Корабель"

class TransportManager:
    """Клас для управління колекцією транспортних засобів"""
    
    def __init__(self):
        self.__vehicles = []
    
    def add_vehicle(self, vehicle):
        self.__vehicles.append(vehicle)
        print(f"✓ {vehicle.get_type()} '{vehicle.get_name()}' додано до бази")
    
    def remove_vehicle(self, index):
        if 0 <= index < len(self.__vehicles):
            removed = self.__vehicles.pop(index)
            print(f"✓ {removed.get_type()} '{removed.get_name()}' видалено")
            return True
        else:
            print("✗ Неправильний індекс")
            return False
    
    def display_all(self):
        """Виводить інформацію про всі транспортні засоби"""
        if not self.__vehicles:
            print("\nБаза даних порожня")
            return
        
        print(f"\n{'='*50}")
        print(f"ВСЬОГО ТРАНСПОРТНИХ ЗАСОБІВ: {len(self.__vehicles)}")
        print(f"{'='*50}")
        for i, vehicle in enumerate(self.__vehicles):
            print(f"\n[{i}] ", end="")
            vehicle.display_info()
    
    def search_by_type(self, vehicle_type):
        results = [v for v in self.__vehicles if v.get_type() == vehicle_type]
        return results
    
    def search_by_year(self, year):
        results = [v for v in self.__vehicles if v.get_year() == year]
        return results
    
    def search_by_speed_range(self, min_speed, max_speed):
        results = [v for v in self.__vehicles 
                   if min_speed <= v.get_speed() <= max_speed]
        return results
    
    def search_by_cost_range(self, min_cost, max_cost):
        results = [v for v in self.__vehicles 
                   if min_cost <= v.get_cost() <= max_cost]
        return results
    
    def display_search_results(self, results, search_criteria):
        """Виводить результати пошуку"""
        if not results:
            print(f"\n✗ За критерієм '{search_criteria}' нічого не знайдено")
            return
        
        print(f"\n{'='*50}")
        print(f"РЕЗУЛЬТАТИ ПОШУКУ: {search_criteria}")
        print(f"Знайдено: {len(results)}")
        print(f"{'='*50}")
        for vehicle in results:
            vehicle.display_info()

def main():
    print("="*60)
    print("СИСТЕМА УПРАВЛІННЯ ТРАНСПОРТНИМИ ЗАСОБАМИ")
    print("="*60)
    
    manager = TransportManager()
    
    print("\n1. ДОДАВАННЯ ТРАНСПОРТНИХ ЗАСОБІВ")
    print("-"*60)
    
    plane1 = Airplane("Boeing 747", 350000000, 900, 2015, 12000, 416)
    manager.add_vehicle(plane1)
    
    plane2 = Airplane("Airbus A380", 445000000, 945, 2018, 13100, 853)
    manager.add_vehicle(plane2)
    
    car1 = Car("Tesla Model S", 95000, 250, 2023, "Електро", 0)
    manager.add_vehicle(car1)
    
    car2 = Car("BMW X5", 75000, 230, 2022, "Дизель", 3.0)
    manager.add_vehicle(car2)
    
    car3 = Car("Toyota Camry", 35000, 210, 2021, "Бензин", 2.5)
    manager.add_vehicle(car3)
    
    ship1 = Ship("Titanic II", 500000000, 45, 2020, 2435, "Southampton")
    manager.add_vehicle(ship1)
    
    ship2 = Ship("Queen Mary 2", 800000000, 56, 2019, 2620, "New York")
    manager.add_vehicle(ship2)
    
    print("\n2. ВИВЕДЕННЯ ВСІХ ТРАНСПОРТНИХ ЗАСОБІВ")
    print("-"*60)
    manager.display_all()
    
    print("\n3. ПОШУК ЗА ТИПОМ: Літак")
    print("-"*60)
    results = manager.search_by_type("Літак")
    manager.display_search_results(results, "Тип: Літак")
    
    print("\n4. ПОШУК ЗА РОКОМ ВИПУСКУ: 2022")
    print("-"*60)
    results = manager.search_by_year(2022)
    manager.display_search_results(results, "Рік: 2022")
    
    print("\n5. ПОШУК ЗА ДІАПАЗОНОМ ШВИДКОСТІ: 200-250 км/год")
    print("-"*60)
    results = manager.search_by_speed_range(200, 250)
    manager.display_search_results(results, "Швидкість: 200-250 км/год")
    
    print("\n6. ПОШУК ЗА ДІАПАЗОНОМ ВАРТОСТІ: $50,000 - $100,000")
    print("-"*60)
    results = manager.search_by_cost_range(50000, 100000)
    manager.display_search_results(results, "Вартість: $50,000-$100,000")
    
    print("\n7. ДЕМОНСТРАЦІЯ ГЕТТЕРІВ ТА СЕТТЕРІВ")
    print("-"*60)
    print(f"Назва першого літака: {plane1.get_name()}")
    print(f"Висота польоту: {plane1.get_altitude()} м")
    print(f"Кількість пасажирів: {plane1.get_passengers()}")
    
    print("\nЗміна параметрів...")
    plane1.set_altitude(15000)
    plane1.set_passengers(450)
    print(f"Нова висота: {plane1.get_altitude()} м")
    print(f"Нова кількість пасажирів: {plane1.get_passengers()}")
    
    print("\n8. ВИДАЛЕННЯ ТРАНСПОРТНОГО ЗАСОБУ")
    print("-"*60)
    manager.remove_vehicle(2)
    
    print("\n9. ФІНАЛЬНИЙ СПИСОК")
    print("-"*60)
    manager.display_all()
    
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА")
    print("="*60)

if __name__ == "__main__":
    main()
