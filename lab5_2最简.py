import re

# 读取HTML文件 读取HTML文件
with open('task2.html', 'r', encoding='utf-8') as file:
    html = file.read()

# 使用正则表达式提取所有图像尺寸Используйте регулярные выражения для извлечения всех размеров изображений.
sizes = re.findall(r'sizes="(\d+x\d+)"|/splash_(\d+x\d+)\.png|og:image:width.*?content="(\d+)".*?og:image:height.*?content="(\d+)"', html, re.DOTALL)

# 处理结果Обработанные результаты.
result = []
for group in sizes:
    if group[0]:  # sizes属性Атрибут sizes
        result.append(group[0])
    elif group[1]:  # splash图像Сплэш-изображение
        result.append(group[1])
    elif group[2] and group[3]:  # Open Graph图像Open Graph изображения
        result.append(f"{group[2]}x{group[3]}")

# 输出Вывод
for size in result:
    print(size)
print(f"\nВсего: {len(result)} размеров")