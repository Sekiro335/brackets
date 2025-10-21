def solve():
    """
    Решение задачи по логистике контейнеров
    
    Максимизирует экономическую суммарную стоимость перевозки контейнеров.
    
    Формула стоимости состоит из двух частей:
    1. Для каждого контейнера: значение * сумма всех последующих контейнеров
    2. Для отсортированных контейнеров: значение * количество оставшихся позиций
    """
    # Читаем первую строку
    line1 = input().split()
    k = int(line1[0])  # количество машин
    
    # Проверяем, есть ли второй параметр в первой строке  
    if len(line1) > 1:
        c_n = int(line1[1])  # максимальное количество контейнеров на машину
        
        # Читаем значения контейнеров
        containers = list(map(int, input().split()))
        
        # Проверяем, можем ли мы перевезти все контейнеры
        max_capacity = k * c_n
        if len(containers) > max_capacity:
            print(-1)
            return
        
        # Вычисляем максимальную суммарную стоимость
        n = len(containers)
        
        # Часть 1: каждый контейнер умножается на сумму последующих
        part1 = 0
        suffix_sum = sum(containers)
        for value in containers:
            part1 += value * (suffix_sum - value)
            suffix_sum -= value
        
        # Часть 2: контейнеры сортируются по убыванию и умножаются на позицию
        sorted_containers = sorted(containers, reverse=True)
        part2 = 0
        for i, value in enumerate(sorted_containers):
            part2 += value * (n - i)
        
        # Итоговая стоимость
        total = part1 + part2
        print(total)
    else:
        # Альтернативный формат входных данных
        try:
            # Читаем вторую строку
            second_line = list(map(int, input().split()))
            
            # Читаем третью строку
            third_line = list(map(int, input().split()))
            
            # У нас k машин, вторая строка - данные контейнеров, третья - дополнительные параметры
            weights = second_line
            prices = third_line
            
            # Проверяем возможность перевозки всех контейнеров
            if len(weights) > k:
                print(-1)
                return
            
            # Выбираем контейнеры с максимальной стоимостью
            items = sorted(enumerate(prices), key=lambda x: x[1], reverse=True)
            
            # Выбираем top-k контейнеров
            selected = [items[i][1] for i in range(min(k, len(items)))]
            
            if len(selected) < len(weights):
                print(-1)
            else:
                print(' '.join(map(str, selected)))
        except Exception:
            # Ошибка формата данных
            print(-1)

if __name__ == "__main__":
    solve()
