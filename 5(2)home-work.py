file_path = input("Введіть шлях до файлу: ")

try:
    file = open(file_path, "r", encoding="utf-8")
    content = file.read()
    print(content)
    file.close()
except:
    print("Файл не знайдено")
