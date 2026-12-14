number = int(input())

bit_enabled = (number & (1 << 3)) != 0
result = number << 3

print(f"3-й біт увімкнений: {bit_enabled}, Число * 8: {result}")