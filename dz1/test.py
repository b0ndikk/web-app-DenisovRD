import subprocess
import pytest
import os

INTERPRETER = 'python3'


def run_script(filename, input_data=None):
    proc = subprocess.run(
        [INTERPRETER, filename],
        input='\n'.join(input_data if input_data else []),
        capture_output=True,
        text=True,
        check=False
    )
    return proc.stdout.strip()


# Задача 1: hello.py
def test_hello():
    assert run_script('hello.py') == "Hello, World!"


# Задача 2: python_if_else.py
@pytest.mark.parametrize("n, expected", [
    ("1", "Weird"),
    ("2", "Not Weird"),
    ("4", "Not Weird"),
    ("5", "Weird"),
    ("6", "Weird"),
    ("20", "Weird"),
    ("21", "Weird"),
    ("22", "Not Weird"),
    ("100", "Not Weird"),
])
def test_python_if_else(n, expected):
    assert run_script('python_if_else.py', [n]) == expected


# Задача 3: arithmetic_operators.py
@pytest.mark.parametrize("a, b, expected", [
    ("3", "5", ["8", "-2", "15"]),
    ("10", "2", ["12", "8", "20"]),
    ("100", "200", ["300", "-100", "20000"]),
    ("0", "0", ["0", "0", "0"]),
    ("-5", "3", ["-2", "-8", "-15"]),
])
def test_arithmetic_operators(a, b, expected):
    output = run_script('arithmetic_operators.py', [a, b]).split('\n')
    assert output == expected


# Задача 4: division.py
@pytest.mark.parametrize("a, b, expected_int, expected_float", [
    ("3", "5", "0", "0.6"),
    ("10", "2", "5", "5.0"),
    ("7", "3", "2", "2.3333333333333335"),
    ("100", "30", "3", "3.3333333333333335"),
])
def test_division_normal(a, b, expected_int, expected_float):
    output = run_script('division.py', [a, b]).split('\n')
    assert output[0] == expected_int
    assert abs(float(output[1]) - float(expected_float)) < 1e-10


def test_division_by_zero():
    output = run_script('division.py', ["5", "0"])
    assert output == "division by zero :/"


# Задача 5: loops.py
@pytest.mark.parametrize("n, expected", [
    ("1", "0"),
    ("3", "0\n1\n4"),
    ("5", "0\n1\n4\n9\n16"),
    ("10", "\n".join(str(i*i) for i in range(10))),
])
def test_loops(n, expected):
    assert run_script('loops.py', [n]) == expected


# Задача 6: print_function.py
@pytest.mark.parametrize("n, expected", [
    ("1", "1"),
    ("3", "123"),
    ("5", "12345"),
    ("10", "12345678910"),
])
def test_print_function(n, expected):
    assert run_script('print_function.py', [n]) == expected


# Задача 7: second_score.py
@pytest.mark.parametrize("input_lines, expected", [
    (["5", "2 3 6 6 5"], "5"),
    (["4", "1 2 3 4"], "3"),
    (["3", "10 10 10"], "10"),
    (["2", "5 5"], "5"),
    (["6", "7 8 9 9 8 7"], "8"),
])
def test_second_score(input_lines, expected):
    assert run_script('second_score.py', input_lines) == expected


# Задача 8: nested_list.py
@pytest.mark.parametrize("input_lines, expected", [
    (["5", "Гарри", "37.21", "Берри", "37.21", "Тина", "37.2", "Акрити", "41", "Харш", "39"],
     "Берри\nГарри"),
    (["3", "a", "10", "b", "20", "c", "30"], "b"),
    (["4", "x", "5", "y", "5", "z", "6", "w", "4"], "x\ny"),
    (["2", "first", "100", "second", "200"], "second"),
])
def test_nested_list(input_lines, expected):
    assert run_script('nested_list.py', input_lines) == expected


# Задача 9: lists.py
def test_lists_example():
    input_data = [
        "12",
        "insert 0 5",
        "insert 1 10",
        "insert 0 6",
        "print",
        "remove 6",
        "append 9",
        "append 1",
        "sort",
        "print",
        "pop",
        "reverse",
        "print"
    ]
    expected = "[6, 5, 10]\n[1, 5, 9, 10]\n[9, 5, 1]"
    assert run_script('lists.py', input_data) == expected


def test_lists_other():
    input_data = [
        "5",
        "append 1",
        "append 2",
        "insert 1 3",
        "print",
        "pop"
    ]
    expected = "[1, 3, 2]"
    assert run_script('lists.py', input_data) == expected


# Задача 10: swap_case.py
@pytest.mark.parametrize("s, expected", [
    ("Www.MosPolytech.ru", "wWW.mOSpOLYTECH.RU"),
    ("Pythonist 2", "pYTHONIST 2"),
    ("Hello World!", "hELLO wORLD!"),
    ("123 abc DEF", "123 ABC def"),
    ("", ""),
])
def test_swap_case(s, expected):
    assert run_script('swap_case.py', [s]) == expected


# Задача 11: split_and_join.py
@pytest.mark.parametrize("line, expected", [
    ("this is a string", "this-is-a-string"),
    ("one", "one"),
    ("hello world", "hello-world"),
    ("a b c d", "a-b-c-d"),
])
def test_split_and_join(line, expected):
    assert run_script('split_and_join.py', [line]) == expected


# Задача 12: max_word.py
def test_max_word():
    if not os.path.exists('example.txt'):
        pytest.skip("Файл example.txt не найден")
    output = run_script('max_word.py')
    lines = output.splitlines()
    assert len(lines) >= 1, "Должно быть выведено хотя бы одно слово"
    for word in lines:
        assert word.isalpha(), f"Выведено не слово: {word}"


# Задача 13: price_sum.py
def test_price_sum():
    if not os.path.exists('products.csv'):
        pytest.skip("Файл products.csv не найден")
    output = run_script('price_sum.py')
    parts = output.split()
    assert len(parts) == 3, "Должно быть три числа"
    for p in parts:
        try:
            val = float(p)
            assert abs(val - round(val, 2)
                       ) < 1e-10, f"Число {p} не округлено до двух знаков"
        except ValueError:
            assert False, f"Не число: {p}"


# Задача 14: anagram.py
@pytest.mark.parametrize("str1, str2, expected", [
    ("listen", "silent", "YES"),
    ("hello", "world", "NO"),
    ("abc", "cba", "YES"),
    ("aabb", "bbaa", "YES"),
    ("abc", "abcd", "NO"),
    (" ", " ", "YES"),
])
def test_anagram(str1, str2, expected):
    assert run_script('anagram.py', [str1, str2]) == expected


# Задача 15: metro.py
@pytest.mark.parametrize("input_lines, expected", [
    (["3", "10 20", "15 25", "5 30", "15"], "3"),
    (["2", "1 5", "6 10", "5"], "1"),
    (["3", "1 3", "4 6", "7 9", "5"], "1"),
    (["1", "0 100", "50"], "1"),
    (["0", "10"], "0"),
])
def test_metro(input_lines, expected):
    assert run_script('metro.py', input_lines) == expected


# Задача 16: minion_game.py
@pytest.mark.parametrize("s, expected", [
    ("BANANA", "Стюарт 12"),
    ("BANANANAAAS", "Ничья"),
    ("AEIOU", "Кевин 15"),
    ("BCDFG", "Стюарт 15"),
    ("A", "Кевин 1"),
    ("B", "Стюарт 1"),
])
def test_minion_game(s, expected):
    assert run_script('minion_game.py', [s]) == expected


# Задача 17: is_leap.py
@pytest.mark.parametrize("year, expected", [
    ("2000", "True"),
    ("1900", "False"),
    ("2024", "True"),
    ("2023", "False"),
    ("2400", "True"),
    ("2100", "False"),
])
def test_is_leap(year, expected):
    assert run_script('is_leap.py', [year]) == expected


# Задача 18: happiness.py
@pytest.mark.parametrize("input_lines, expected", [
    (["3 2", "1 5 3", "3 1", "5 7"], "1"),
    (["4 3", "1 2 3 4", "1 3", "2 4"], "0"),    # 1 и 3 +1, 2 и 4 -1 → итог 0
    (["2 2", "10 10", "10", "20"], "2"),        # оба элемента в A, B пусто
    # 10 в A (+1), 20 в B (-1), остальные не в сетах → 0? Нет, 20 в B -1 → итог 0? Пересчитаем: массив [10,20], A{10,30} → 10 +1, B{20,40} → 20 -1, итог 0. Ожидаем 0.
    (["2 2", "10 20", "10 30", "20 40"], "0"),
    # Уточним: в примере вывода 1, но у нас другой. Возьмём другой пример:
    (["3 2", "1 2 3", "1 2", "3"], "1"),        # 1,2 в A (+2), 3 в B (-1) → 1
])
def test_happiness(input_lines, expected):
    assert run_script('happiness.py', input_lines) == expected


# Задача 19: pirate_ship.py
@pytest.mark.parametrize("input_lines, expected_lines", [
    (["10 3", "gold 5 100", "silver 4 60", "copper 3 30"],
     ["gold 5.00 100.00", "silver 4.00 60.00", "copper 1.00 10.00"]),
    (["5 2", "diamond 3 90", "iron 4 40"],
     ["diamond 3.00 90.00", "iron 2.00 20.00"]),
    (["0 2", "item1 5 10", "item2 3 20"], []),
])
def test_pirate_ship(input_lines, expected_lines):
    output = run_script('pirate_ship.py', input_lines).splitlines()
    assert output == expected_lines


# Задача 20: matrix_mult.py
@pytest.mark.parametrize("input_lines, expected_lines", [
    (["2", "1 2", "3 4", "5 6", "7 8"],
     ["19 22", "43 50"]),  # результат умножения [[1,2],[3,4]] * [[5,6],[7,8]]
    (["3", "1 0 0", "0 1 0", "0 0 1", "1 2 3", "4 5 6", "7 8 9"],
     ["1 2 3", "4 5 6", "7 8 9"]),  # умножение на единичную
    (["2", "2 0", "0 2", "2 0", "0 2"],
     ["4 0", "0 4"]),
])
def test_matrix_mult(input_lines, expected_lines):
    output = run_script('matrix_mult.py', input_lines).splitlines()
    assert output == expected_lines
