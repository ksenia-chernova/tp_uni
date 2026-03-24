import time
from pathlib import Path

def naive_string_search_line_by_line(line, pattern):
    n = len(line)
    m = len(pattern)
    
    for i in range(n - m + 1):
        j = 0
        while j < m and line[i + j] == pattern[j]:
            j += 1
        if j == m:
            return True
    
    return False

def search_password_in_files(password, root_dir):
    found_files = []
    root_path = Path(root_dir)
    
    txt_files = list(root_path.rglob("*.txt"))
    
    print(f"Найдено {len(txt_files)} txt файлов для поиска...")
    
    for file_path in txt_files:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                line_number = 0
                lines_with_matches = []
                
                for line in file:
                    line_number += 1
                    if naive_string_search_line_by_line(line, password):
                        lines_with_matches.append({
                            'line_number': line_number,
                            'line_content': line.strip()
                        })
                
                if lines_with_matches:
                    for match in lines_with_matches:
                        found_files.append({
                            'file_path': str(file_path),
                            'file_name': file_path.name,
                            'line_number': match['line_number'],
                            'line_content': match['line_content']
                        })
                        
        except Exception as e:
            print(f"Ошибка при чтении файла {file_path}: {e}")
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
        for result in found_results:
            print(f"   Файл: {result['file_name']}")
            print(f"   Путь: {result['file_path']}")
            print(f"   Строка №{result['line_number']}: {result['line_content']}\n")
    else:
        print(f"Пароль '{password}' не найден в файлах.")
    
    print(f"Время выполнения: {execution_time:.2f} секунд")

if __name__ == "__main__":
    main()