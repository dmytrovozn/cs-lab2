def bin_fixed(value, bits):
    return format(value, f"0{bits}b")


def multiplication_column():
    m = 0b0101
    q = 0b0110
    bits = 4

    print("1. Множення двійкових чисел як є (в стовпчик)")
    print(f"M = {bin_fixed(m, bits)}_2 = {m}_10")
    print(f"Q = {bin_fixed(q, bits)}_2 = {q}_10")
    print()

    result = 0

    print("Часткові добутки:")
    for i in range(bits):
        bit = (q >> i) & 1

        if bit == 1:
            partial = m << i
            explanation = f"зсув M вліво на {i} розряд"
        else:
            partial = 0
            explanation = "додавання не виконується"

        result += partial
        print(f"q{i} = {bit}: {bin_fixed(partial, bits * 2)} - {explanation}")

    print()
    print(f"Результат: {bin_fixed(result, bits * 2)}_2 = {result}_10")
    print()


def division_shift_remainder():
    dividend = 0b1101
    divisor = 0b0011
    bits = 4

    print("2. Ділення на основі зсуву залишку")
    print(f"Ділене = {bin_fixed(dividend, bits)}_2 = {dividend}_10")
    print(f"Дільник = {bin_fixed(divisor, bits)}_2 = {divisor}_10")
    print()

    r = 0
    q = 0

    print("Кроки ділення:")

    for i in range(bits):
        current_bit = (dividend >> (bits - 1 - i)) & 1

        r = (r << 1) + current_bit

        print(f"Крок {i + 1}:")
        print(f"  наступний біт діленого = {current_bit}")
        print(f"  R після зсуву і додавання біта = {bin_fixed(r, bits)}")

        if r >= divisor:
            r = r - divisor
            q_bit = 1
            print("  R >= дільник, виконується віднімання")
        else:
            q_bit = 0
            print("  R < дільник, віднімання не виконується")

        q = (q << 1) + q_bit

        print(f"  біт частки = {q_bit}")
        print(f"  поточна частка Q = {bin_fixed(q, bits)}")
        print(f"  поточний залишок R = {bin_fixed(r, bits)}")
        print()

    print(f"Результат: частка = {bin_fixed(q, bits)}_2, залишок = {bin_fixed(r, bits)}_2")
    print()


def ieee754_addition():
    a = 5.75
    b = 2.5
    result = a + b

    print("3. Додавання чисел у форматі IEEE 754")
    print(f"a = {a}")
    print(f"b = {b}")
    print()

    print("Нормалізований двійковий вигляд чисел:")
    print("5.75_10 = 101.11_2 = 1.0111 * 2^2")
    print("2.5_10  = 10.1_2   = 1.01 * 2^1")
    print()

    print("Поля IEEE 754 для початкових чисел:")
    print("5.75: S = 0, E = 10000001, M = 01110000000000000000000")
    print("2.5:  S = 0, E = 10000000, M = 01000000000000000000000")
    print()

    print("Вирівнювання експонент:")
    print("1.01 * 2^1 = 0.101 * 2^2")
    print()

    print("Додавання мантис:")
    print("1.0111 + 0.1010 = 10.0001")
    print()

    print("Нормалізація результату:")
    print("10.0001 * 2^2 = 1.00001 * 2^3")
    print()

    print(f"Десятковий результат: {a} + {b} = {result}")
    print()

    print("Результат у форматі IEEE 754:")
    print("S = 0")
    print("E = 10000010")
    print("M = 00001000000000000000000")
    print()


def main():
    multiplication_column()
    division_shift_remainder()
    ieee754_addition()


main()