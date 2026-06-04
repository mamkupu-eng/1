import struct

s = '20s i d'
v = struct.calcsize(s)
encrypt = 0xAA
def xor(data, key):
    return bytes(b ^ key for b in data)
def dat(name, age, group):
    name_b = name.encode('utf-8')[:20]
    name_b = name_b.ljust(20, b'\x00')
    return struct.pack(s, name_b, age, group)
def unpack(data):
    name_b, age, group = struct.unpack(s, data)
    name = name_b.decode('utf-8').rstrip('\x00')
    return name, age, group
def write(filename, student):
    try:
        with open(filename, "wb") as f:
            for name, age, group in student:
                packed = dat(name, age, group)
                en = xor(packed, encrypt)
                f.write(en)
        print(f'Записано {len(student)} студентов в {filename}')
    except IOError as e:
        print(f'Ошибка')
def read(filename):
    students = []
    try:
        with open(filename, 'rb') as f:
            while True:
                en = f.read(v)
                if not en:
                    break
                if len(en) < v:
                    print('Ошибка')
                    break
                dec = xor(en, encrypt)
                students.append(unpack(dec))
    except FileNotFoundError:
        print('Ошибка')
    except IOError as e:
        print('Ошибка')
    return students
def main():
    stu = [
        ("Иванова", 20, 4.8),
        ("Петров", 19, 4.2),
        ("Смирнова", 21, 4.9),
        ("Сидоров", 20, 3.8),
        ("Кузнецова", 22, 5.0),
        ("Попов", 18, 4.0),
        ("Васильева", 20, 4.5),
        ("Морозов", 21, 3.9),
        ("Новикова", 19, 4.7),
        ("Лебедев", 23, 4.3)
           ]
    filename = 'students.bin'
    write(filename, stu)
    loaded = read(filename)
    if loaded:
        print('Из файла:')
        print('{:<20} {:<8} {:<6}'.format('Фамилия', 'Возраст', 'Оценка'))
        print('-' * 35)
        for name, age, grade in read(filename):
            print(f'{name:<20} {age:<8} {grade:<6}')
    else:
        print("Нет данных")
if __name__ == '__main__':
    main()