from string import printable

alf = printable[:19]

for x in alf:
    num = int(f"34{x}7765", 19) + int(f"28{x}43", 19) + int(f"512{x}6", 19)
    if num % 17 == 0:
        print(num // 17)
        break