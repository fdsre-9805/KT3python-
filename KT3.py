# Задание 1
"""def get_books(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()[1:]
        return list(map(lambda line: [
            line.split('|')[0],
            line.split('|')[1],
            line.split('|')[2],
            int(line.split('|')[3]),
            float(line.split('|')[4].strip())
        ], lines))


print(get_books("books.csv"))"""


# Задание 2
"""def filtered_books(books, query):
    filtered = filter(lambda b: query.lower() in b[1].lower(), books)
    return list(map(lambda b: [
        b[0],
        b[1] + ", " + b[2],
        b[3],
        b[4]
    ], filtered))


print(filtered_books(get_books("books.csv"), "python"))"""


# Задание 3
"""def calculate_totals(books):
    return list(map(lambda b: (b[0], round(b[2] * b[3], 2)), books))


print(calculate_totals(filtered_books(get_books("books.csv"), "python")))"""