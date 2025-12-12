import re
import csv

# 读取整个文件内容Чтение всего содержимого файла
with open('task3.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# 定义正则表达式，按优先级：日期、邮箱、URL、ID、姓氏Определение регулярных выражений, в порядке приоритета: дата, email, URL, ID, фамилия
pattern = r'(?P<date>\d{4}-\d{2}-\d{2})|(?P<email>[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})|(?P<url>https?://[^\s]+)|(?P<id>\b\d+\b)|(?P<name>\b[A-Z][a-z]+\b)'

fields = []
for match in re.finditer(pattern, text):
    for name, value in match.groupdict().items():
        if value:
            fields.append((name, value))
            break

# 每5个字段为一个记录Каждые 5 полей составляют одну запись
records = []
for i in range(0, len(fields), 5):
    chunk = fields[i:i+5]
    if len(chunk) == 5:
        # 转换为字典以便按类型排序Преобразование в словарь для сортировки по типам
        record_dict = dict(chunk)
        # 确保五种类型都有Убедиться, что есть все пять типов
        if set(record_dict.keys()) == {'id', 'name', 'email', 'date', 'url'}:
            # 按指定顺序：ID, 姓氏, 邮箱, 日期, 网站В указанном порядке: ID, фамилия, email, дата, сайт
            records.append([
                record_dict['id'],
                record_dict['name'],
                record_dict['email'],
                record_dict['date'],
                record_dict['url']
            ])

# 保存为CSV Сохранение в CSV
with open('task3.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['ID', 'Surname', 'Email', 'Registration Date', 'Website'])
    writer.writerows(records)

print(f"Обработка завершена! Всего обработано {len(records)} записей.")
print("Данные сохранены в файл task3.csv.")

# 显示整理后的数据Отображение обработанных данных
print("\nОбработанные данные:")
print("-" * 80)
for row in records:
    print(f"ID: {row[0]}, Фамилия: {row[1]}, Email: {row[2]}, Дата регистрации: {row[3]}, Сайт: {row[4]}")