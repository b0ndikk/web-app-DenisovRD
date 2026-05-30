import math

# Задание 12: Угол между плоскостями


class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __sub__(self, other):
        """Вектор: self - other"""
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)


class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def cross(self, other):
        """Векторное произведение."""
        return Vector(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    def dot(self, other):
        """Скалярное произведение."""
        return self.x * other.x + self.y * other.y + self.z * other.z

    def magnitude(self):
        """Длина вектора."""
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)


def plane_angle(A, B, C, D):
    """
    Вычисляет угол между плоскостями ABC и BCD в градусах.
    X = AB × BC, Y = BC × CD
    cos(φ) = (X·Y) / (|X|·|Y|)
    """
    AB = B - A
    BC = B - C
    CD = D - C

    X = AB.cross(BC)
    Y = BC.cross(CD)

    dot = X.dot(Y)
    mag = X.magnitude() * Y.magnitude()

    if mag == 0:
        return 0.0

    cos_angle = dot / mag
    cos_angle = max(-1.0, min(1.0, cos_angle))  # clamp для точности float
    return math.degrees(math.acos(cos_angle))


if __name__ == '__main__':
    def read_point(prompt):
        coords = list(map(float, input(prompt).split()))
        return Point(*coords)

    A = read_point("Введите точку A (x y z): ")
    B = read_point("Введите точку B (x y z): ")
    C = read_point("Введите точку C (x y z): ")
    D = read_point("Введите точку D (x y z): ")
    print(f"Угол: {plane_angle(A, B, C, D):.2f}°")
