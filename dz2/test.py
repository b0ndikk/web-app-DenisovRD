import pytest
import sys
import os
import math
from io import StringIO

# Импорт функций из файлов решений
from fact import fact_rec, fact_it
from show_employee import show_employee
from sum_and_sub import sum_and_sub
from process_list import process_list_lc as process_list_comp, process_list_gen
from my_sum import my_sum
from my_sum_argv import my_sum_argv
from files_sort import sort_files
from file_search import search_file
from email_validation import fun, filter_mail
from fibonacci import fibonacci, cube
from average_scores import compute_average_scores
from plane_angle import Point, plane_angle
from phone_number import sort_phone
from people_sort import name_format
from complex_numbers import Complex
from circle_square_mk import circle_square_mk
from log_decorator import function_logger

class TestTasks:
    # 1) fact.py (8 тестов)
    @pytest.mark.parametrize("n,expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
    def test_fact_rec(self, n, expected):
        assert fact_rec(n) == expected

    @pytest.mark.parametrize("n,expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
    def test_fact_it(self, n, expected):
        assert fact_it(n) == expected

    # 2) show_employee.py (3 теста)
    @pytest.mark.parametrize("name,salary,expected", [
        ("Иван", 30000, "Иван: 30000 ₽"),
        ("Петр", 100000, "Петр: 100000 ₽"),
        ("Анна", None, "Анна: 100000 ₽")
    ])
    def test_show_employee(self, name, salary, expected):
        if salary is None:
            assert show_employee(name) == expected
        else:
            assert show_employee(name, salary) == expected

    # 3) sum_and_sub.py (3 теста)
    @pytest.mark.parametrize("a,b,expected", [
        (10, 5, (15, 5)),
        (0, 0, (0, 0)),
        (-1, 1, (0, -2))
    ])
    def test_sum_and_sub(self, a, b, expected):
        assert sum_and_sub(a, b) == expected

    # 4) process_list.py (6 тестов)
    @pytest.mark.parametrize("arr,expected", [
        ([1, 2, 3, 4], [4, 16]),
        ([], []),
        ([1, 3, 5], [])
    ])
    def test_process_list_comp(self, arr, expected):
        assert process_list_comp(arr) == expected

    @pytest.mark.parametrize("arr,expected", [
        ([1, 2, 3, 4], [4, 16]),
        ([], []),
        ([1, 3, 5], [])
    ])
    def test_process_list_gen(self, arr, expected):
        assert list(process_list_gen(arr)) == expected

    # 5) my_sum.py (4 теста)
    @pytest.mark.parametrize("args,expected", [
        ((1, 2, 3), 6),
        ((10,), 10),
        ((), 0),
        ((0.5, 0.5), 1.0)
    ])
    def test_my_sum(self, args, expected):
        assert my_sum(*args) == expected

    # 6) my_sum_argv.py (3 теста)
    def test_my_sum_argv_basic(self, capsys):
        sys.argv = ['my_sum_argv.py', '1', '2', '3']
        my_sum_argv()
        assert capsys.readouterr().out.strip() == "6"

    def test_my_sum_argv_empty(self, capsys):
        sys.argv = ['my_sum_argv.py']
        my_sum_argv()
        assert capsys.readouterr().out.strip() == ""

    def test_my_sum_argv_error(self, capsys):
        sys.argv = ['my_sum_argv.py', 'abc']
        my_sum_argv()
        assert "Ошибка" in capsys.readouterr().out

    # 7) files_sort.py (2 теста)
    def test_sort_files(self, tmp_path, capsys):
        (tmp_path / "b.txt").write_text("1")
        (tmp_path / "a.py").write_text("2")
        (tmp_path / "c.txt").write_text("3")
        sort_files(str(tmp_path))
        out = capsys.readouterr().out.splitlines()
        # Сначала .py, потом .txt (лексикографически внутри)
        assert out == ["a.py", "b.txt", "c.txt"]

    # 8) file_search.py (2 теста)
    def test_search_file_found(self, tmp_path, capsys):
        f = tmp_path / "find_me.txt"
        f.write_text("line1\nline2\nline3\nline4\nline5\nline6")
        search_file("find_me.txt", str(tmp_path))
        out = capsys.readouterr().out
        assert "Файл найден" in out
        assert "line1" in out
        assert "line5" in out
        assert "line6" not in out

    # 9) email_validation.py (10 тестов)
    @pytest.mark.parametrize("email,expected", [
        ("lara@mospolytech.ru", True),
        ("brian-23@mospolytech.ru", True),
        ("britts_54@mospolytech.ru", True),
        ("wrong@format", False),
        ("no_at_symbol.com", False),
        ("too@many@at.com", False),
        ("illegal!!@web.com", False),
        ("user@invalid_web.com", False),
        ("user@web.toolongext", False),
        ("@no-user.com", False)
    ])
    def test_email_val(self, email, expected):
        assert fun(email) == expected

    # 10) fibonacci.py (5 тестов)
    @pytest.mark.parametrize("n,expected", [
        (0, []),
        (1, [0]),
        (2, [0, 1]),
        (5, [0, 1, 1, 8, 27]),
        (3, [0, 1, 1])
    ])
    def test_fib_cube(self, n, expected):
        res = list(map(cube, fibonacci(n)))
        assert res == expected

    # 11) average_scores.py (3 теста)
    def test_average_scores_basic(self):
        scores = [(89, 90, 78, 93, 80), (90, 91, 85, 88, 86), (91, 92, 83, 89, 90.5)]
        expected = (90.0, 91.0, 82.0, 90.0, 85.5)
        assert compute_average_scores(scores) == expected

    def test_average_scores_single(self):
        scores = [(100,), (50,)]
        assert compute_average_scores(scores) == (75.0,)

    # 12) plane_angle.py (3 теста)
    def test_plane_angle_90(self):
        a = Point(0, 0, 0)
        b = Point(1, 0, 0)
        c = Point(1, 1, 0)
        d = Point(1, 1, 1)
        # Векторы: AB=(1,0,0), BC=(0,1,0), CD=(0,0,1)
        # X = ABxBC = (0,0,1)
        # Y = BCxCD = (1,0,0)
        # Угол между (0,0,1) и (1,0,0) = 90
        assert abs(plane_angle(a, b, c, d) - 90.0) < 1e-5

    # 13) phone_number.py (5 тестов)
    def test_phone_sort(self):
        nums = ["07895462130", "89875641230", "9195969878"]
        expected = ["+7 (789) 546-21-30", "+7 (919) 596-98-78", "+7 (987) 564-12-30"]
        assert sort_phone(nums) == expected

    def test_phone_cleanup(self):
        assert sort_phone(["+7 900 123-45-67"]) == ["+7 (900) 123-45-67"]

    # 14) people_sort.py (3 теста)
    def test_people_sort_basic(self):
        people = [["Mike", "Thomson", "20", "M"], ["Robert", "Bustle", "32", "M"], ["Andria", "Bustle", "30", "F"]]
        res = list(name_format(people))
        assert res == ["Mr. Mike Thomson", "Ms. Andria Bustle", "Mr. Robert Bustle"]

    # 15) complex_numbers.py (6 тестов)
    def test_complex_ops(self):
        c = Complex(2, 1)
        d = Complex(5, 6)
        assert str(c + d) == "7.00+7.00i"
        assert str(c - d) == "-3.00-5.00i"
        assert str(c * d) == "4.00+17.00i"
        assert str(c / d) == "0.26-0.11i"
        assert str(c.mod()) == "2.24+0.00i"
        assert str(d.mod()) == "7.81+0.00i"

    # 16) circle_square_mk.py (2 теста)
    def test_circle_square_mk(self):
        # Проверяем, что значение близко к pi при большом n
        area = circle_square_mk(1, 100000)
        assert abs(area - math.pi) < 0.1

    # 17) log_decorator.py (1 тест)
    def test_log_decorator(self, tmp_path):
        log_file = tmp_path / "test.log"
        @function_logger(str(log_file))
        def add(a, b): return a + b
        add(1, 2)
        content = log_file.read_text()
        assert "add" in content
        assert "(1, 2)" in content
        assert "3" in content

if __name__ == "__main__":
    sys.exit(pytest.main(["-v", __file__]))
