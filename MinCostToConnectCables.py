import heapq

def min_cost_to_connect_cables(cables):
    """
    Обчислює мінімальні витрати на об'єднання мережевих кабелів.
    
    Args:
        cables (list[int]): Список довжин кабелів.
        
    Returns:
        int: Мінімальні загальні витрати.
    """
    if not cables:
        return 0
    
    # Якщо кабель один, витрати на з'єднання дорівнюють 0
    if len(cables) == 1:
        return 0

    # Створюємо копію списку, щоб не змінювати вхідні дані (побічний ефект)
    cables = list(cables)

    # Створюємо купу (min-heap) зі списку кабелів. 
    # heapq.heapify перетворює список на купу in-place за O(N).
    heapq.heapify(cables)
    
    total_cost = 0
    
    # Повторюємо, поки в купі не залишиться один об'єднаний кабель
    while len(cables) > 1:
        # Витягуємо два найменші кабелі
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        # Витрати на це конкретне з'єднання
        current_connection_cost = first + second
        
        # Додаємо до загальних витрат
        total_cost += current_connection_cost
        
        # Кладемо новий об'єднаний кабель назад у купу
        heapq.heappush(cables, current_connection_cost)
        
    return total_cost

# Приклад використання
if __name__ == "__main__":
    cable_lengths = [4, 3, 2, 6]
    result = min_cost_to_connect_cables(cable_lengths)
    print(f"Довжини кабелів: [4, 3, 2, 6]")
    print(f"Мінімальні витрати: {result}")
    
    # Перевірка іншого прикладу
    cable_lengths_2 = [1, 2, 5, 10, 35, 89]
    result_2 = min_cost_to_connect_cables(cable_lengths_2)
    print(f"Довжини кабелів: [1, 2, 5, 10, 35, 89]")
    print(f"Мінімальні витрати: {result_2}")
