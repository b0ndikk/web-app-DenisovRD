# Задание 11: Средние оценки


def compute_average_scores(scores):
    """
    scores: список из X кортежей, каждый из N оценок.
    Возвращает кортеж из N средних баллов студентов.
    """
    if not scores:
        return ()
    n = len(scores[0])
    averages = []
    for i in range(n):
        avg = sum(subject[i] for subject in scores) / len(scores)
        averages.append(round(avg, 1))
    return tuple(averages)


if __name__ == '__main__':
    n, x = map(int, input("Введите N (студентов) и X (предметов): ").split())
    scores = []
    for _ in range(x):
        row = tuple(map(float, input("Оценки по предмету: ").split()))
        scores.append(row)
    result = compute_average_scores(scores)
    for avg in result:
        print(avg)
