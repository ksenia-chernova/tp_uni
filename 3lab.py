def bubble_sort(arr):
    """
    Сортировка пузырьком для чисел и строк
    """
    if not arr:
        return arr
    
    n = len(arr)
    # Создаем копию массива, чтобы не изменять оригинал
    arr = arr.copy()
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Универсальное сравнение для чисел и строк
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # Если не было обменов, массив уже отсортирован
        if not swapped:
            break
    return arr


def radix_exchange_sort(arr, bit=None):
    """
    Сортировка радикс обмен для чисел и строк
    """
    if not arr:
        return arr
    
    # Создаем копию массива
    arr = arr.copy()
    
    def get_max_bits():
        """Определяем максимальное количество бит/символов"""
        if all(isinstance(x, (int, float)) for x in arr):
            # Для чисел: находим максимальное значение и вычисляем количество бит
            max_val = max(abs(x) for x in arr if isinstance(x, int))
            return max_val.bit_length() if max_val > 0 else 1
        else:
            # Для строк: находим максимальную длину
            return max(len(str(x)) for x in arr)
    
    def get_bit_value(element, bit_pos, total_bits):
        """
        Получаем значение бита/символа для элемента
        Для чисел: биты (с младшего к старшему)
        Для строк: символы (с начала к концу)
        """
        if isinstance(element, (int, float)):
            # Для чисел работаем с битовым представлением
            if bit_pos >= total_bits:
                return 0
            return (element >> bit_pos) & 1
        else:
            # Для строк работаем с символами
            element_str = str(element)
            if bit_pos >= len(element_str):
                return 0  # Если строка короче, считаем что символ = 0
            return ord(element_str[bit_pos])
    
    def radix_sort_recursive(sub_arr, current_bit, max_bits):
        """Рекурсивная функция радикс сортировки"""
        if len(sub_arr) <= 1 or current_bit < 0:
            return sub_arr
        
        # Разделяем на элементы с 0 и 1 в текущем бите
        zeros = []
        ones = []
        
        for item in sub_arr:
            bit_val = get_bit_value(item, current_bit, max_bits)
            if bit_val == 0:
                zeros.append(item)
            else:
                ones.append(item)
        
        # Рекурсивно сортируем обе части для следующего бита
        zeros_sorted = radix_sort_recursive(zeros, current_bit - 1, max_bits)
        ones_sorted = radix_sort_recursive(ones, current_bit - 1, max_bits)
        
        return zeros_sorted + ones_sorted
    
    # Определяем количество бит/символов
    max_bits = get_max_bits()
    
    # Для строк используем порядок от старшего символа к младшему
    if any(isinstance(x, str) for x in arr):
        # Для строк сортируем от первого символа к последнему
        return radix_sort_recursive(arr, max_bits - 1, max_bits)
    else:
        # Для чисел сортируем от младшего бита к старшему
        return radix_sort_recursive(arr, 0, max_bits)


def radix_exchange_sort_optimized(arr):
    """
    Оптимизированная версия радикс обмена (in-place для чисел)
    """
    if not arr:
        return arr
    
    arr = arr.copy()
    
    # Проверяем тип данных
    is_string = any(isinstance(x, str) for x in arr)
    
    if is_string:
        # Для строк используем другую стратегию - MSD radix sort
        return msd_radix_sort_strings(arr)
    else:
        # Для чисел используем битовую сортировку
        return radix_sort_numbers(arr)


def radix_sort_numbers(arr):
    """Радикс сортировка для чисел"""
    if not arr:
        return arr
    
    # Находим максимальное число для определения количества бит
    max_num = max(abs(x) for x in arr)
    max_bits = max_num.bit_length() if max_num > 0 else 1
    
    def sort_by_bit(sub_arr, bit_pos):
        if len(sub_arr) <= 1 or bit_pos < 0:
            return sub_arr
        
        zeros = []
        ones = []
        
        for num in sub_arr:
            if (num >> bit_pos) & 1:
                ones.append(num)
            else:
                zeros.append(num)
        
        zeros_sorted = sort_by_bit(zeros, bit_pos - 1)
        ones_sorted = sort_by_bit(ones, bit_pos - 1)
        
        return zeros_sorted + ones_sorted
    
    return sort_by_bit(arr, max_bits - 1)  # Старший бит сначала


def msd_radix_sort_strings(arr):
    """MSD Radix Sort для строк"""
    if len(arr) <= 1:
        return arr
    
    # Находим максимальную длину строки
    max_len = max(len(str(x)) for x in arr)
    
    def sort_by_char(sub_arr, char_pos):
        if len(sub_arr) <= 1 or char_pos >= max_len:
            return sub_arr
        
        # Создаем корзины для каждого возможного символа
        buckets = [[] for _ in range(256)]  # ASCII
        
        for string in sub_arr:
            s = str(string)
            if char_pos < len(s):
                # Используем ASCII код символа
                char_code = ord(s[char_pos])
                buckets[char_code].append(string)
            else:
                # Строки короче текущей позиции идут в первую корзину
                buckets[0].append(string)
        
        # Собираем результат и рекурсивно сортируем каждую корзину
        result = []
        for bucket in buckets:
            if bucket:
                result.extend(sort_by_char(bucket, char_pos + 1))
        
        return result
    
    return sort_by_char(arr, 0)


# Тестирование
def test_sorts():
    print("Тестирование сортировок:\n")
    
    # Тестовые данные
    test_cases = [
        ("Числа", [64, 34, 25, 12, 22, 11, 90]),
        ("Отрицательные числа", [64, -34, 25, -12, 0, 11, -90]),
        ("Строки", ["apple", "banana", "cherry", "date", "berry"]),
        ("Смешанные строки", ["zebra", "apple", "123", "Apple", "!@#"]),
        ("Одинаковые элементы", [5, 2, 8, 2, 5, 5, 3]),
        ("Пустой массив", []),
        ("Один элемент", [42]),
    ]
    
    for name, test_data in test_cases:
        print(f"=== {name} ===")
        print(f"Исходные данные: {test_data}")
        
        try:
            bubble_result = bubble_sort(test_data)
            print(f"Пузырьком:       {bubble_result}")
        except Exception as e:
            print(f"Пузырьком - ошибка: {e}")
        
        try:
            radix_result = radix_exchange_sort_optimized(test_data)
            print(f"Радикс обмен:    {radix_result}")
        except Exception as e:
            print(f"Радикс обмен - ошибка: {e}")
        
        print()


# Демонстрация работы
if __name__ == "__main__":
    test_sorts()
    
    # Дополнительные примеры
    print("\n" + "="*50)
    print("Дополнительные примеры:")
    print("="*50)
    
    # Пример с числами
    numbers = [170, 45, 75, 90, 2, 802, 24, 66]
    print(f"Числа: {numbers}")
    print(f"Пузырьком:    {bubble_sort(numbers)}")
    print(f"Радикс обмен: {radix_exchange_sort_optimized(numbers)}")
    print()
    
    # Пример со строками
    strings = ["cat", "apple", "dog", "banana", "elephant"]
    print(f"Строки: {strings}")
    print(f"Пузырьком:    {bubble_sort(strings)}")
    print(f"Радикс обмен: {radix_exchange_sort_optimized(strings)}")