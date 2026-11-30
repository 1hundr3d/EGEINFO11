from string import printable
alf = printable[:23]

for x in alf:
    num = int(f"7{x}38596", 23) + int(f"14{x}36", 23) + int(f"61{x}7", 23)
    if num % 22 == 0:
        print(num // 22)
        break