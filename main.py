#!/usr/bin/env python3
"""
Головний файл для демонстрації виконаних завдань
"""

import sys
from tasks.task1 import LinkedList
from tasks.task2 import PythagorasTree
from tasks.task3 import Graph, DijkstraAlgorithm, GraphVisualizer, create_sample_graph
from tasks.task4 import BinaryHeap, create_min_heap, create_max_heap, draw_heap
from tasks.task5 import TreeTraversal, create_sample_tree, create_balanced_tree
from tasks.task6 import greedy_algorithm, dynamic_programming, compare_algorithms, ITEMS
from tasks.task7 import MonteCarloSimulation, run_simulation


def task1_demo():
    """Демонстрація завдання 1: Робота з однозв'язним списком"""
    print("\n" + "="*60)
    print("ЗАВДАННЯ 1: Структури даних. Однозв'язний список")
    print("="*60 + "\n")
    
    print("1. СТВОРЕННЯ ТА ЗАПОВНЕННЯ СПИСКУ")
    print("-" * 40)
    ll = LinkedList()
    test_values = [7, 3, 9, 1, 5, 8, 2, 6]
    print(f"Додаємо елементи до списку: {test_values}")
    
    for value in test_values:
        ll.insert_at_end(value)
    
    print(f"Поточний список: {ll.display()}\n")
    
    print("2. РЕВЕРСУВАННЯ СПИСКУ")
    print("-" * 40)
    print(f"Список до реверсування: {ll.display()}")
    ll.reverse()
    print(f"Список після реверсування: {ll.display()}\n")
    
    ll.reverse()
    
    print("3. СОРТУВАННЯ СПИСКУ (метод злиття)")
    print("-" * 40)
    print(f"Несортований список: {ll.display()}")
    ll.merge_sort()
    print(f"Відсортований список: {ll.display()}\n")
    
    print("4. ЗЛИТТЯ ДВОХ ВІДСОРТОВАНИХ СПИСКІВ")
    print("-" * 40)
    
    list1 = LinkedList()
    list1_values = [1, 4, 7, 10, 13]
    for val in list1_values:
        list1.insert_at_end(val)
    print(f"Перший відсортований список: {list1.display()}")
    
    list2 = LinkedList()
    list2_values = [2, 3, 8, 11, 15]
    for val in list2_values:
        list2.insert_at_end(val)
    print(f"Другий відсортований список: {list2.display()}")
    
    merged_list = list1.merge_sorted_lists(list2)
    print(f"Результат злиття: {merged_list.display()}\n")
    
    print("5. ПЕРЕВІРКА КРАЙНІХ ВИПАДКІВ")
    print("-" * 40)
    
    empty_list = LinkedList()
    normal_list = LinkedList()
    for val in [5, 10, 15]:
        normal_list.insert_at_end(val)
    
    merged_with_empty = normal_list.merge_sorted_lists(empty_list)
    print(f"Злиття звичайного списку {normal_list.display()} з порожнім: {merged_with_empty.display()}")
    
    empty1 = LinkedList()
    empty2 = LinkedList()
    merged_empty = empty1.merge_sorted_lists(empty2)
    print(f"Злиття двох порожніх списків: {merged_empty.display()}")
    
    print("\n" + "="*60)
    print("Завдання 1 виконано успішно!")
    print("="*60)


def task2_demo():
    """Демонстрація завдання 2: Фрактал 'дерево Піфагора'"""
    print("\n" + "="*60)
    print("ЗАВДАННЯ 2: Рекурсія. Дерево Піфагора")
    print("="*60 + "\n")
    
    print("Дерево Піфагора - це фрактал, який будується рекурсивно")
    print("з гілок, що розгалужуються під заданим кутом.\n")
    
    try:
        import matplotlib
        tree = PythagorasTree(initial_size=100, angle=25, reduction_factor=0.75)
    except ImportError as e:
        print(f"\n❌ Помилка: {e}")
        print("\nДля візуалізації потрібен matplotlib.")
        print("Встановіть його командою: pip install matplotlib")
        return
    
    while True:
        try:
            level = input("Введіть рівень рекурсії (1-12, рекомендовано 7-10): ")
            level = int(level)
            if 1 <= level <= 12:
                break
            else:
                print("Рівень має бути від 1 до 12")
        except ValueError:
            print("Введіть ціле число")
        except KeyboardInterrupt:
            print("\nПовернення до меню...")
            return
    
    print(f"\nМалюємо дерево Піфагора з рівнем рекурсії {level}...")
    
    stats = tree.get_statistics(level)
    print(f"\nСтатистика дерева:")
    print(f"  - Кількість гілок: {stats['total_branches']}")
    print(f"  - Теоретична кількість: {stats['theoretical_branches']}")
    print(f"  - Коефіцієнт зменшення: {stats['reduction_factor']:.4f}")
    
    print("\nЗакрийте вікно з графіком для продовження...")
    
    tree.draw(level)
    
    print("\n" + "="*60)
    print("Завдання 2 виконано успішно!")
    print("="*60)


def task3_demo():
    """Демонстрація завдання 3: Алгоритм Дейкстри"""
    print("\n" + "="*60)
    print("ЗАВДАННЯ 3: Алгоритм Дейкстри")
    print("="*60 + "\n")
    
    print("Алгоритм Дейкстри для знаходження найкоротших шляхів")
    print("у зваженому графі з використанням бінарної купи.\n")
    
    try:
        import matplotlib
        import networkx
    except ImportError as e:
        print(f"\n❌ Помилка: {e}")
        print("\nДля візуалізації потрібні matplotlib та networkx.")
        print("Встановіть їх командою: pip install matplotlib networkx")
        return
    
    graph = create_sample_graph()
    
    print("Створено граф з наступними вершинами:", sorted(graph.get_vertices()))
    print("\nРебра графа (формат: вершина1 -- вершина2: вага):")
    edges = sorted(graph.get_edges())
    for from_v, to_v, weight in edges[:5]:
        print(f"  {from_v} -- {to_v}: {weight}")
    if len(edges) > 5:
        print(f"  ... (всього {len(edges)} ребер)")
    
    print("\nДоступні вершини:", ', '.join(sorted(graph.get_vertices())))
    start_vertex = input("Введіть початкову вершину (або Enter для 'A'): ").strip().upper()
    if not start_vertex or start_vertex not in graph.get_vertices():
        start_vertex = 'A'
    
    dijkstra = DijkstraAlgorithm(graph)
    
    print(f"\nЗнаходження найкоротших шляхів від вершини {start_vertex}...")
    distances, predecessors = dijkstra.find_shortest_paths(start_vertex)
    
    print(f"\nНайкоротші відстані від {start_vertex}:")
    for vertex in sorted(distances.keys()):
        if distances[vertex] == float('inf'):
            print(f"  до {vertex}: ∞ (недосяжна)")
        else:
            print(f"  до {vertex}: {distances[vertex]}")
    
    print("\nВізуалізація графа з відстанями...")
    print("(Закрийте вікно з графіком для продовження)")
    
    visualizer = GraphVisualizer()
    visualizer.visualize_graph(graph, distances, start_vertex)
    
    end_vertices = [v for v in graph.get_vertices() if v != start_vertex]
    print("\nДоступні кінцеві вершини:", ', '.join(sorted(end_vertices)))
    end_vertex = input("Введіть кінцеву вершину для виділення шляху (або Enter для 'F'): ").strip().upper()
    if not end_vertex or end_vertex not in end_vertices:
        end_vertex = 'F' if 'F' in end_vertices else end_vertices[0]
    
    path, distance = dijkstra.find_shortest_path(start_vertex, end_vertex)
    
    print(f"\nНайкоротший шлях від {start_vertex} до {end_vertex}:")
    if path:
        print(f"  Шлях: {' → '.join(path)}")
        print(f"  Довжина: {distance}")
        
        print("\nВізуалізація з виділеним шляхом...")
        print("(Закрийте вікно з графіком для продовження)")
        visualizer.visualize_graph(graph, distances, start_vertex, path)
    else:
        print("  Шлях не знайдено")
    
    print("\n" + "="*60)
    print("Завдання 3 виконано успішно!")
    print("="*60)


def task4_demo():
    """Демонстрація завдання 4: Візуалізація бінарної купи"""
    print("\n" + "="*60)
    print("ЗАВДАННЯ 4: Візуалізація бінарної купи")
    print("="*60 + "\n")
    
    print("Візуалізація бінарної купи у вигляді дерева.")
    print("Купа - це повне бінарне дерево з особливою властивістю:\n")
    print("- Мін-купа: батько <= дітей")
    print("- Макс-купа: батько >= дітей\n")
    
    print("Виберіть тип купи:")
    print("1. Мін-купа (Min Heap)")
    print("2. Макс-купа (Max Heap)")
    print("3. Обидва типи")
    
    choice = input("\nВаш вибір (1/2/3, або Enter для 3): ").strip()
    if not choice:
        choice = "3"
    
    print("\nВведіть елементи масиву через пробіл")
    print("(або Enter для прикладу: 4 10 3 5 1 8 9 7 2 6)")
    
    array_input = input("Елементи: ").strip()
    if array_input:
        try:
            array = list(map(int, array_input.split()))
        except ValueError:
            print("Некоректний ввід. Використовуємо приклад.")
            array = [4, 10, 3, 5, 1, 8, 9, 7, 2, 6]
    else:
        array = [4, 10, 3, 5, 1, 8, 9, 7, 2, 6]
    
    print(f"\nПочатковий масив: {array}")
    
    try:
        import matplotlib
        import networkx
    except ImportError as e:
        print(f"\n❌ Помилка: {e}")
        print("\nДля візуалізації потрібні matplotlib та networkx.")
        print("Встановіть їх командою: pip install matplotlib networkx")
        return
    
    if choice in ["1", "3"]:
        print("\n--- МІН-КУПА ---")
        min_heap = create_min_heap(array)
        print(f"Масив після heapify: {min_heap.get_array()}")
        print("Властивість: кожен батько <= своїх дітей")
        print("\nВізуалізація (закрийте вікно для продовження)...")
        draw_heap(min_heap, "Мін-купа (Min Heap)")
    
    if choice in ["2", "3"]:
        print("\n--- МАКС-КУПА ---")
        max_heap = create_max_heap(array)
        print(f"Масив після heapify: {max_heap.get_array()}")
        print("Властивість: кожен батько >= своїх дітей")
        print("\nВізуалізація (закрийте вікно для продовження)...")
        draw_heap(max_heap, "Макс-купа (Max Heap)")
    
    print("\n--- ПРИКЛАД З ЗАВДАННЯ ---")
    example_array = [0, 4, 1, 5, 10, 3]
    print(f"Масив з прикладу: {example_array}")
    heap_example = BinaryHeap(heap_type='min')
    heap_example.heap = example_array
    print("\nВізуалізація (закрийте вікно для продовження)...")
    draw_heap(heap_example, "Дерево з прикладу завдання")
    
    print("\n" + "="*60)
    print("Завдання 4 виконано успішно!")
    print("="*60)


def task5_demo():
    """Демонстрація завдання 5: Візуалізація обходу дерева"""
    print("\n" + "="*60)
    print("ЗАВДАННЯ 5: Візуалізація обходу бінарного дерева")
    print("="*60 + "\n")
    
    print("Візуалізація обходу дерева в глибину (DFS) та в ширину (BFS).")
    print("Використовуються стек та черга, НЕ рекурсія.")
    print("Кольори змінюються від темних до світлих відтінків.\n")
    
    try:
        import matplotlib
        import networkx
    except ImportError as e:
        print(f"\n❌ Помилка: {e}")
        print("\nДля візуалізації потрібні matplotlib та networkx.")
        print("Встановіть їх командою: pip install matplotlib networkx")
        return
    
    print("Виберіть дерево для демонстрації:")
    print("1. Приклад з завдання (7 вузлів)")
    print("2. Збалансоване дерево (висота 3, 15 вузлів)")
    print("3. Збалансоване дерево (висота 4, 31 вузол)")
    
    tree_choice = input("\nВаш вибір (1/2/3, або Enter для 1): ").strip()
    if not tree_choice:
        tree_choice = "1"
    
    if tree_choice == "1":
        tree = create_sample_tree()
        print("\nДерево з прикладу:")
        print("       0")
        print("      / \\")
        print("     4   1")
        print("    / \\ / \\")
        print("   5 10 3  2")
    elif tree_choice == "2":
        tree = create_balanced_tree(3)
        print("\nЗбалансоване дерево висотою 3")
    else:
        tree = create_balanced_tree(4)
        print("\nЗбалансоване дерево висотою 4")
    
    traversal = TreeTraversal(tree)
    
    print("\nВиберіть тип обходу:")
    print("1. DFS (обхід в глибину)")
    print("2. BFS (обхід в ширину)")
    print("3. Обидва для порівняння")
    
    choice = input("\nВаш вибір (1/2/3, або Enter для 3): ").strip()
    if not choice:
        choice = "3"
    
    delay_input = input("\nЗатримка між кроками в секундах (Enter для 0.5): ").strip()
    try:
        delay = float(delay_input) if delay_input else 0.5
    except ValueError:
        delay = 0.5
    
    if choice in ["1", "3"]:
        print("\n--- DFS (Обхід в глибину) ---")
        dfs_steps = traversal.get_traversal_steps('dfs')
        print("Порядок обходу (використовується стек):")
        for step in dfs_steps[:10]:
            print(f"  Крок {step['step']}: Вузол {step['node_value']} (колір: {step['color']})")
        if len(dfs_steps) > 10:
            print(f"  ... (всього {len(dfs_steps)} кроків)")
        
        print("\nВізуалізація DFS (закрийте вікно для продовження)...")
        traversal.visualize_traversal('dfs', delay=delay)
    
    if choice in ["2", "3"]:
        print("\n--- BFS (Обхід в ширину) ---")
        bfs_steps = traversal.get_traversal_steps('bfs')
        print("Порядок обходу (використовується черга):")
        for step in bfs_steps[:10]:
            print(f"  Крок {step['step']}: Вузол {step['node_value']} (колір: {step['color']})")
        if len(bfs_steps) > 10:
            print(f"  ... (всього {len(bfs_steps)} кроків)")
        
        print("\nВізуалізація BFS (закрийте вікно для продовження)...")
        traversal.visualize_traversal('bfs', delay=delay)
    
    if choice == "3":
        print("\n--- Порівняння DFS та BFS ---")
        dfs_order = [str(s['node_value']) for s in dfs_steps]
        bfs_order = [str(s['node_value']) for s in bfs_steps]
        
        print(f"DFS (стек):  {' → '.join(dfs_order)}")
        print(f"BFS (черга): {' → '.join(bfs_order)}")
        
        print("\nВисновки:")
        print("- DFS йде вглиб дерева, досліджуючи гілку до кінця")
        print("- BFS обходить дерево по рівнях, від кореня до листя")
        print("- Кольори змінюються від темного (#12288c) до світлого (#76a8f0)")
    
    print("\n" + "="*60)
    print("Завдання 5 виконано успішно!")
    print("="*60)


def task6_demo():
    """Демонстрація завдання 6: Жадібні алгоритми та динамічне програмування"""
    print("\n" + "="*60)
    print("ЗАВДАННЯ 6: Жадібні алгоритми та динамічне програмування")
    print("="*60 + "\n")
    
    print("Задача вибору їжі з найбільшою калорійністю в межах бюджету.")
    print("Порівняння двох підходів:\n")
    print("1. Жадібний алгоритм - вибирає страви з найкращим співвідношенням")
    print("   калорій до вартості")
    print("2. Динамічне програмування - знаходить оптимальний набір страв\n")
    
    print("ДОСТУПНІ СТРАВИ:")
    print("-" * 40)
    for name, params in ITEMS.items():
        print(f"  {name:<12} - Вартість: {params['cost']:>3} грн, Калорії: {params['calories']:>3}")
    
    print("\n" + "="*50)
    print("АНАЛІЗ ЕФЕКТИВНОСТІ СТРАВ")
    print("="*50)
    print(f"{'Страва':<12} {'Калорії':<10} {'Вартість':<10} {'Кал/грн':<10}")
    print("-"*50)
    
    efficiency = []
    for name, params in ITEMS.items():
        ratio = params["calories"] / params["cost"] if params["cost"] > 0 else 0
        efficiency.append((name, params["calories"], params["cost"], ratio))
    
    efficiency.sort(key=lambda x: x[3], reverse=True)
    for name, calories, cost, ratio in efficiency:
        print(f"{name:<12} {calories:<10} {cost:<10} {ratio:<10.2f}")
    
    print("\n" + "="*50)
    print("ТЕСТУВАННЯ АЛГОРИТМІВ")
    print("="*50)
    
    print("\nВиберіть режим тестування:")
    print("1. Інтерактивний (введіть свій бюджет)")
    print("2. Автоматичний (тестування з різними бюджетами)")
    print("3. Обидва режими")
    
    choice = input("\nВаш вибір (1/2/3, або Enter для 3): ").strip()
    if not choice:
        choice = "3"
    
    if choice in ["1", "3"]:
        print("\n--- ІНТЕРАКТИВНИЙ РЕЖИМ ---")
        budget_input = input("Введіть бюджет (грн, або Enter для 100): ").strip()
        try:
            budget = int(budget_input) if budget_input else 100
        except ValueError:
            budget = 100
        
        print(f"\nРезультати для бюджету {budget} грн:")
        print("-" * 50)
        
        greedy_items, greedy_calories, greedy_cost = greedy_algorithm(ITEMS, budget)
        print("\nЖАДІБНИЙ АЛГОРИТМ:")
        print(f"  Обрані страви: {', '.join(greedy_items) if greedy_items else 'Немає'}")
        print(f"  Калорійність: {greedy_calories}")
        print(f"  Вартість: {greedy_cost} грн")
        print(f"  Залишок: {budget - greedy_cost} грн")
        
        dp_items, dp_calories, dp_cost = dynamic_programming(ITEMS, budget)
        print("\nДИНАМІЧНЕ ПРОГРАМУВАННЯ:")
        print(f"  Обрані страви: {', '.join(dp_items) if dp_items else 'Немає'}")
        print(f"  Калорійність: {dp_calories}")
        print(f"  Вартість: {dp_cost} грн")
        print(f"  Залишок: {budget - dp_cost} грн")
        
        if dp_calories > greedy_calories:
            diff = dp_calories - greedy_calories
            print(f"\n✅ Динамічне програмування дає кращий результат (+{diff} калорій)")
        elif dp_calories == greedy_calories:
            print("\n✅ Обидва алгоритми дають однаковий результат")
        else:
            print("\n⚠️ Жадібний алгоритм дав кращий результат (помилка в коді?)")
    
    if choice in ["2", "3"]:
        print("\n--- АВТОМАТИЧНИЙ РЕЖИМ ---")
        print("Тестування з бюджетами: 50, 75, 100, 125, 150 грн\n")
        
        test_budgets = [50, 75, 100, 125, 150]
        results = []
        
        print(f"{'Бюджет':<10} {'Жадібний':<30} {'Динамічний':<30} {'Кращий':<10}")
        print(f"{'(грн)':<10} {'(страви / калорії)':<30} {'(страви / калорії)':<30} {'алгоритм':<10}")
        print("-" * 80)
        
        for budget in test_budgets:
            comparison = compare_algorithms(ITEMS, budget)
            
            greedy = comparison["greedy"]
            dynamic = comparison["dynamic"]
            
            greedy_str = f"{len(greedy['items'])} страв / {greedy['calories']} кал"
            dynamic_str = f"{len(dynamic['items'])} страв / {dynamic['calories']} кал"
            
            optimal = "DP" if dynamic['calories'] > greedy['calories'] else "Однаково"
            
            print(f"{budget:<10} {greedy_str:<30} {dynamic_str:<30} {optimal:<10}")
            
            results.append({
                'budget': budget,
                'greedy_calories': greedy['calories'],
                'dp_calories': dynamic['calories']
            })
        
        print("\n" + "="*50)
        print("СТАТИСТИКА:")
        print("-"*50)
        
        dp_wins = sum(1 for r in results if r['dp_calories'] > r['greedy_calories'])
        equal = sum(1 for r in results if r['dp_calories'] == r['greedy_calories'])
        
        print(f"Динамічне програмування краще: {dp_wins} разів")
        print(f"Однакові результати: {equal} разів")
        
        if dp_wins > 0:
            avg_improvement = sum(r['dp_calories'] - r['greedy_calories'] 
                                for r in results 
                                if r['dp_calories'] > r['greedy_calories']) / dp_wins
            print(f"Середнє покращення: {avg_improvement:.1f} калорій")
    
    print("\n" + "="*60)
    print("ВИСНОВКИ:")
    print("-"*60)
    print("• Жадібний алгоритм: O(n log n), швидкий, але не завжди оптимальний")
    print("• Динамічне програмування: O(n*W), повільніший, але гарантує оптимум")
    print("• Для малих бюджетів результати часто співпадають")
    print("• Чим більший бюджет, тим більша ймовірність, що ДП знайде кращий результат")
    
    print("\n" + "="*60)
    print("Завдання 6 виконано успішно!")
    print("="*60)


def task7_demo():
    """Демонстрація завдання 7: Метод Монте-Карло"""
    print("\n" + "="*60)
    print("ЗАВДАННЯ 7: Метод Монте-Карло")
    print("="*60 + "\n")
    
    print("Симуляція кидання двох кубиків для визначення ймовірностей сум.")
    print("Порівняння з аналітичними результатами.\n")
    
    try:
        import matplotlib
    except ImportError as e:
        print(f"\n❌ Помилка: {e}")
        print("\nДля візуалізації потрібен matplotlib.")
        print("Встановіть його командою: pip install matplotlib")
        return
    
    print("Виберіть режим демонстрації:")
    print("1. Швидка симуляція (100,000 кидків)")
    print("2. Стандартна симуляція (1,000,000 кидків)")
    print("3. Велика симуляція (10,000,000 кидків)")
    print("4. Аналіз збіжності")
    print("5. Повна демонстрація")
    
    choice = input("\nВаш вибір (1-5, або Enter для 2): ").strip()
    if not choice:
        choice = "2"
    
    if choice in ["1", "2", "3"]:
        if choice == "1":
            num_trials = 100000
            print("\n⚡ Швидка симуляція (100,000 кидків)")
        elif choice == "2":
            num_trials = 1000000
            print("\n📊 Стандартна симуляція (1,000,000 кидків)")
        else:
            num_trials = 10000000
            print("\n🔥 Велика симуляція (10,000,000 кидків)")
            print("⏳ Це може зайняти кілька секунд...")
        
        simulation = MonteCarloSimulation(num_trials)
        
        print(f"\nВиконується симуляція {num_trials:,} кидків...")
        simulation.simulate()
        print("✅ Симуляція завершена!")
        
        simulation.calculate_probabilities()
        comparison = simulation.compare_with_analytical()
        
        simulation.print_table(comparison)
        
        show_plots = input("\nПоказати графіки? (y/n, або Enter для y): ").strip().lower()
        if show_plots != 'n':
            print("\n📊 Побудова графіків...")
            simulation.plot_comparison()
            
    elif choice == "4":
        print("\n📈 АНАЛІЗ ЗБІЖНОСТІ МЕТОДУ МОНТЕ-КАРЛО")
        print("-" * 50)
        
        checkpoints = [100, 500, 1000, 5000, 10000, 50000, 100000, 500000, 1000000]
        print(f"Точки перевірки: {checkpoints}")
        print("Аналізуємо збіжність для суми 7 (найбільш ймовірна)...")
        
        simulation = MonteCarloSimulation(1000000)
        simulation.plot_convergence(checkpoints)
        
        print("\n✅ Графік показує, як результати наближаються до теоретичного")
        print("   значення при збільшенні кількості кидків")
        
    else:
        print("\n🎯 ПОВНА ДЕМОНСТРАЦІЯ")
        print("-" * 50)
        
        simulation, comparison = run_simulation(1000000, show_plots=True)
    
    print("\n" + "="*60)
    print("ОСНОВНІ ВИСНОВКИ:")
    print("-"*60)
    print("1. Метод Монте-Карло дає результати, близькі до аналітичних")
    print("2. Точність зростає зі збільшенням кількості симуляцій")
    print("3. Найбільш ймовірна сума: 7 (≈16.67%)")
    print("4. Найменш ймовірні суми: 2 та 12 (≈2.78%)")
    print("5. Розподіл симетричний відносно суми 7")
    
    print("\n" + "="*60)
    print("Завдання 7 виконано успішно!")
    print("="*60)


def show_menu():
    """Відображення меню вибору завдань"""
    print("\n" + "#"*60)
    print(" ДЕМОНСТРАЦІЯ ВИКОНАНИХ ЗАВДАНЬ ")
    print("#"*60)
    print("\nВиберіть завдання для демонстрації:")
    print("1. Завдання 1: Однозв'язний список")
    print("2. Завдання 2: Дерево Піфагора")
    print("3. Завдання 3: Алгоритм Дейкстри")
    print("4. Завдання 4: Візуалізація купи")
    print("5. Завдання 5: Обхід дерева (DFS/BFS)")
    print("6. Завдання 6: Жадібні алгоритми та ДП")
    print("7. Завдання 7: Метод Монте-Карло")
    print("0. Вийти")
    print("-"*60)


def main():
    """Головна функція для запуску всіх демонстрацій"""
    
    while True:
        show_menu()
        
        try:
            choice = input("\nВаш вибір: ")
            
            if choice == "1":
                task1_demo()
                input("\nНатисніть Enter для повернення до меню...")
            elif choice == "2":
                task2_demo()
                input("\nНатисніть Enter для повернення до меню...")
            elif choice == "3":
                task3_demo()
                input("\nНатисніть Enter для повернення до меню...")
            elif choice == "4":
                task4_demo()
                input("\nНатисніть Enter для повернення до меню...")
            elif choice == "5":
                task5_demo()
                input("\nНатисніть Enter для повернення до меню...")
            elif choice == "6":
                task6_demo()
                input("\nНатисніть Enter для повернення до меню...")
            elif choice == "7":
                task7_demo()
                input("\nНатисніть Enter для повернення до меню...")
            elif choice == "0":
                print("\nДо побачення!")
                break
            else:
                print("Невірний вибір. Спробуйте ще раз.")
        except KeyboardInterrupt:
            print("\n\nВихід з програми...")
            break
        except Exception as e:
            print(f"Помилка: {e}")
            input("\nНатисніть Enter для продовження...")
    
    print("\n" + "#"*60)
    print(" КІНЕЦЬ ДЕМОНСТРАЦІЇ ")
    print("#"*60 + "\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "1":
            task1_demo()
        elif sys.argv[1] == "2":
            task2_demo()
        elif sys.argv[1] == "3":
            task3_demo()
        elif sys.argv[1] == "4":
            task4_demo()
        elif sys.argv[1] == "5":
            task5_demo()
        elif sys.argv[1] == "6":
            task6_demo()
        elif sys.argv[1] == "7":
            task7_demo()
        else:
            print(f"Невідоме завдання: {sys.argv[1]}")
            print("Використання: python main.py [1|2|3|4|5|6|7]")
    else:
        main()
        