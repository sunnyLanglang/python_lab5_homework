import re

# 读取文件 Чтение файла
with open('task1-en.txt', 'r', encoding='utf-8') as file:
    text = file.read()

# 1. 所有以'e'结尾的单词 Все слова, оканчивающиеся на 'e'
words = re.findall(r'\b[a-zA-Z]+e\b', text)
print("Слова, оканчивающиеся на 'e':")
for word in words:
    print(word)

print("\n\n")

# 2. 所有在圆括号中的数字 Все числа в круглых скобках
numbers = re.findall(r'\(([+-]?\d*\.?\d+)\)', text)
print("Числа в круглых скобках:")
for number in numbers:
    print(number)