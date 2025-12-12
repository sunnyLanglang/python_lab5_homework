import re

# 读取文件内容 Чтение содержимого файла
with open('task_add.txt', 'r', encoding='utf-8') as file:
    content = file.read()

# 更精确的正则表达式模式
# 1. 日期模式 Шаблон для дат
date_pattern = r'''
    \s  # 前面有一个空格
    (
        # Формат格式1: YYYY-MM-DD, YYYY/MM/DD, YYYY.MM.DD
        (?:19|20)\d{2}[-/.](?:0[1-9]|1[0-2])[-/.](?:0[1-9]|[12]\d|3[01])|
        # Формат格式2: DD-MM-YYYY, DD/MM/YYYY, DD.MM.YYYY
        (?:0[1-9]|[12]\d|3[01])[-/.](?:0[1-9]|1[0-2])[-/.](?:19|20)\d{2}|
        # Формат格式3: MM-DD-YYYY, MM/DD/YYYY, MM.DD.YYYY
        (?:0[1-9]|1[0-2])[-/.](?:0[1-9]|[12]\d|3[01])[-/.](?:19|20)\d{2}
    )
'''

# 2. 电子邮件模式 Шаблон для электронной почты
email_pattern = r'\s([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})'

# 3. 更严格的网站地址模式（只匹配标准URL）Более строгий шаблон для веб-адресов (только стандартные URL)
url_pattern = r'\s(https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?)'

# 查找所有匹配项 Поиск всех совпадений
dates = re.findall(date_pattern, content, re.VERBOSE)
emails = re.findall(email_pattern, content, re.IGNORECASE)
urls = re.findall(url_pattern, content, re.IGNORECASE)

# 处理日期结果 Обработка результатов дат
dates = [date[0] for date in dates if date[0]] if isinstance(dates[0], tuple) else dates

# 去重并限制为5个 Удаление дубликатов и ограничение до 5 элементов
unique_dates = list(dict.fromkeys(dates))[:5]
unique_emails = list(dict.fromkeys(emails))[:5]
unique_urls = list(dict.fromkeys(urls))[:5]

# 输出结果 Вывод результатов
print("Найденные даты в файле:")
for i, date in enumerate(unique_dates, 1):
    print(f"{i}. {date}")

print("\nНайденные адреса электронной почты:")
for i, email in enumerate(unique_emails, 1):
    print(f"{i}. {email}")

print("\nНайденные веб-адреса:")
for i, url in enumerate(unique_urls, 1):
    print(f"{i}. {url}")

print("\nИтого:")
print(f"Даты: {len(unique_dates)} шт")
print(f"Электронная почта: {len(unique_emails)} шт")
print(f"Веб-адреса: {len(unique_urls)} шт")