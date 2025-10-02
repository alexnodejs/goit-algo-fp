"""
Завдання 6: Жадібні алгоритми та динамічне програмування
Вибір їжі з найбільшою сумарною калорійністю в межах обмеженого бюджету
"""

from typing import Dict, List, Tuple


# Дані про їжу
ITEMS = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(items: Dict, budget: int) -> Tuple[List[str], int, int]:
    """
    Жадібний алгоритм для вибору страв з максимальним співвідношенням калорій до вартості
    
    :param items: словник з стравами та їх параметрами
    :param budget: доступний бюджет
    :return: кортеж (список обраних страв, загальна калорійність, загальна вартість)
    """
    if budget <= 0:
        return [], 0, 0
    
    # Обчислюємо співвідношення калорій до вартості для кожної страви
    efficiency = []
    for name, params in items.items():
        if params["cost"] > 0:  # Уникаємо ділення на нуль
            ratio = params["calories"] / params["cost"]
            efficiency.append((name, ratio, params["cost"], params["calories"]))
    
    # Сортуємо за співвідношенням (від більшого до меншого)
    efficiency.sort(key=lambda x: x[1], reverse=True)
    
    selected_items = []
    total_cost = 0
    total_calories = 0
    
    # Жадібно вибираємо страви
    for name, ratio, cost, calories in efficiency:
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories
    
    return selected_items, total_calories, total_cost


def dynamic_programming(items: Dict, budget: int) -> Tuple[List[str], int, int]:
    """
    Алгоритм динамічного програмування для оптимального вибору страв
    (Задача про рюкзак 0/1)
    
    :param items: словник з стравами та їх параметрами
    :param budget: доступний бюджет
    :return: кортеж (список обраних страв, загальна калорійність, загальна вартість)
    """
    if budget <= 0:
        return [], 0, 0
    
    # Перетворюємо словник у списки для зручності
    item_names = list(items.keys())
    n = len(item_names)
    
    if n == 0:
        return [], 0, 0
    
    # Створюємо таблицю DP
    # dp[i][w] = максимальна калорійність при використанні перших i предметів з бюджетом w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    # Заповнюємо таблицю DP
    for i in range(1, n + 1):
        item_name = item_names[i - 1]
        cost = items[item_name]["cost"]
        calories = items[item_name]["calories"]
        
        for w in range(budget + 1):
            # Не беремо поточний предмет
            dp[i][w] = dp[i - 1][w]
            
            # Беремо поточний предмет, якщо вистачає бюджету
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)
    
    # Відновлюємо оптимальний набір страв
    selected_items = []
    total_calories = dp[n][budget]
    total_cost = 0
    w = budget
    
    for i in range(n, 0, -1):
        # Якщо значення змінилося, значить цей предмет був взятий
        if dp[i][w] != dp[i - 1][w]:
            item_name = item_names[i - 1]
            selected_items.append(item_name)
            total_cost += items[item_name]["cost"]
            w -= items[item_name]["cost"]
    
    # Повертаємо у правильному порядку
    selected_items.reverse()
    
    return selected_items, total_calories, total_cost


def compare_algorithms(items: Dict, budget: int) -> Dict:
    """
    Порівняння результатів жадібного алгоритму та динамічного програмування
    
    :param items: словник з стравами та їх параметрами
    :param budget: доступний бюджет
    :return: словник з результатами порівняння
    """
    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)
    
    return {
        "greedy": {
            "items": greedy_result[0],
            "calories": greedy_result[1],
            "cost": greedy_result[2],
            "efficiency": greedy_result[1] / greedy_result[2] if greedy_result[2] > 0 else 0
        },
        "dynamic": {
            "items": dp_result[0],
            "calories": dp_result[1],
            "cost": dp_result[2],
            "efficiency": dp_result[1] / dp_result[2] if dp_result[2] > 0 else 0
        },
        "budget": budget,
        "optimal": "dynamic" if dp_result[1] >= greedy_result[1] else "greedy"
    }


def print_comparison_table(comparison: Dict):
    """
    Виведення порівняльної таблиці результатів
    
    :param comparison: словник з результатами порівняння
    """
    print("\n" + "="*70)
    print(f"ПОРІВНЯННЯ АЛГОРИТМІВ (Бюджет: {comparison['budget']})")
    print("="*70)
    
    # Заголовок таблиці
    print(f"{'Алгоритм':<20} {'Калорії':<12} {'Вартість':<12} {'Ефективність':<15}")
    print("-"*70)
    
    # Жадібний алгоритм
    greedy = comparison["greedy"]
    print(f"{'Жадібний':<20} {greedy['calories']:<12} {greedy['cost']:<12} {greedy['efficiency']:<15.2f}")
    
    # Динамічне програмування
    dynamic = comparison["dynamic"]
    print(f"{'Динамічний':<20} {dynamic['calories']:<12} {dynamic['cost']:<12} {dynamic['efficiency']:<15.2f}")
    print("-"*70)
    
    # Обрані страви
    print("\nОбрані страви:")
    print(f"  Жадібний:  {', '.join(greedy['items']) if greedy['items'] else 'Немає'}")
    print(f"  Динамічний: {', '.join(dynamic['items']) if dynamic['items'] else 'Немає'}")
    
    # Висновок
    if comparison['optimal'] == 'dynamic' and dynamic['calories'] > greedy['calories']:
        diff = dynamic['calories'] - greedy['calories']
        percent = (diff / greedy['calories'] * 100) if greedy['calories'] > 0 else 0
        print(f"\n✅ Динамічне програмування дає кращий результат:")
        print(f"   +{diff} калорій ({percent:.1f}% більше)")
    elif greedy['calories'] == dynamic['calories']:
        print("\n✅ Обидва алгоритми дають однаковий результат")
    else:
        print("\n✅ Жадібний алгоритм дав оптимальний результат")


def analyze_efficiency():
    """
    Аналіз ефективності страв для жадібного алгоритму
    """
    print("\n" + "="*60)
    print("АНАЛІЗ ЕФЕКТИВНОСТІ СТРАВ")
    print("="*60)
    
    efficiency_list = []
    for name, params in ITEMS.items():
        if params["cost"] > 0:
            ratio = params["calories"] / params["cost"]
            efficiency_list.append((name, params["calories"], params["cost"], ratio))
    
    # Сортуємо за ефективністю
    efficiency_list.sort(key=lambda x: x[3], reverse=True)
    
    print(f"{'Страва':<15} {'Калорії':<10} {'Вартість':<10} {'Калорій/грн':<12}")
    print("-"*60)
    
    for name, calories, cost, ratio in efficiency_list:
        print(f"{name:<15} {calories:<10} {cost:<10} {ratio:<12.2f}")
    
    print("-"*60)
    print("Примітка: Жадібний алгоритм вибирає страви в порядку зменшення")
    print("співвідношення калорій/вартість")


def demo():
    """Демонстрація роботи алгоритмів"""
    print("\n" + "#"*70)
    print("ДЕМОНСТРАЦІЯ: Жадібні алгоритми та динамічне програмування")
    print("#"*70)
    
    # Показуємо доступні страви
    print("\nДОСТУПНІ СТРАВИ:")
    print("-"*40)
    for name, params in ITEMS.items():
        print(f"  {name:<12} - Вартість: {params['cost']:>3} грн, Калорії: {params['calories']:>3}")
    
    # Аналіз ефективності
    analyze_efficiency()
    
    # Тестові бюджети
    test_budgets = [50, 75, 100, 125, 150]
    
    print("\n" + "="*70)
    print("ТЕСТУВАННЯ З РІЗНИМИ БЮДЖЕТАМИ")
    print("="*70)
    
    for budget in test_budgets:
        comparison = compare_algorithms(ITEMS, budget)
        print_comparison_table(comparison)
    
    # Детальний приклад
    print("\n" + "#"*70)
    print("ДЕТАЛЬНИЙ ПРИКЛАД (Бюджет: 100 грн)")
    print("#"*70)
    
    budget = 100
    
    # Жадібний алгоритм
    print("\n1. ЖАДІБНИЙ АЛГОРИТМ:")
    print("-"*40)
    greedy_items, greedy_calories, greedy_cost = greedy_algorithm(ITEMS, budget)
    print(f"   Обрані страви: {', '.join(greedy_items)}")
    print(f"   Загальна калорійність: {greedy_calories}")
    print(f"   Загальна вартість: {greedy_cost} грн")
    print(f"   Залишок бюджету: {budget - greedy_cost} грн")
    
    # Динамічне програмування
    print("\n2. ДИНАМІЧНЕ ПРОГРАМУВАННЯ:")
    print("-"*40)
    dp_items, dp_calories, dp_cost = dynamic_programming(ITEMS, budget)
    print(f"   Обрані страви: {', '.join(dp_items)}")
    print(f"   Загальна калорійність: {dp_calories}")
    print(f"   Загальна вартість: {dp_cost} грн")
    print(f"   Залишок бюджету: {budget - dp_cost} грн")
    
    # Висновок
    print("\n" + "="*70)
    print("ВИСНОВКИ:")
    print("-"*70)
    print("1. Жадібний алгоритм працює швидко (O(n log n)), але не завжди")
    print("   дає оптимальний результат")
    print("2. Динамічне програмування гарантує оптимальний результат,")
    print("   але має вищу складність (O(n*W), де W - бюджет)")
    print("3. Для малих бюджетів результати часто співпадають")
    print("4. Для великих бюджетів динамічне програмування може знайти")
    print("   кращу комбінацію страв")
    print("="*70)


if __name__ == "__main__":
    demo()
