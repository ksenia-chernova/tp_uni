import time
from pathlib import Path

def build_table(pattern):
    m = len(pattern)
    table = {}
    
    for i in range(m - 1):
        table[pattern[i]] = m - 1 - i
    
    return table

def boyer_moore_horspool_search_with_table(text, pattern, table):
    n = len(text)
    m = len(pattern)
    
    if m == 0 or n == 0 or m > n:
        return []
    
    results = []
    i = 0
    
    while i <= n - m:
        j = m - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
            
        if j < 0:
            results.append(i)
            i += 1
        else:
            skip = table.get(text[i + m - 1], m)
            i += skip
    
    return results

def search_password_in_files(password, root_dir):
    found_files = []
    root_path = Path(root_dir)
    txt_files = list(root_path.rglob("*.txt"))
    
    print(f"Найдено {len(txt_files)} txt файлов для поиска...")

    table = build_table(password)
    
    for file_path in txt_files:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                line_number = 0
                
                for line in file:
                    line_number += 1
                    matches = boyer_moore_horspool_search_with_table(line, password, table)
                    if matches:
                        found_files.append({
                            'file_path': str(file_path),
                            'file_name': file_path.name,
                            'line_number': line_number,
                            'line_content': line.strip(),
                            'positions': matches
                        })
                        
        except Exception as e:
            continue
    
    return found_files

def main():
    password = input("Введите пароль для поиска: ").strip()
    
    passwords_dir = "Passwords"
    
    print(f"Начинаем поиск пароля '{password}' в директории '{passwords_dir}'...")
    
    start_time = time.time()
    found_results = search_password_in_files(password, passwords_dir)
    end_time = time.time()
    execution_time = end_time - start_time
    
    if found_results:
        print(f"\nНайдено {len(found_results)} вхождений:")
        for result in found_results:
            print(f"   Файл: {result['file_name']}")
            print(f"   Путь: {result['file_path']}")
            print(f"   Строка №{result['line_number']}: {result['line_content']}")
            print()
    else:
        print(f"Пароль '{password}' не найден в файлах.")
    
    print(f"Время выполнения: {execution_time:.2f} секунд")

if __name__ == "__main__":
    main()
