from typing import List

from .errors import MatrixFetchError


def parse_matrix(text: str) -> List[List[int]]:
    """
    Разбирает матрицу из текстового формата с рамками:
        +-----+-----+
        |  10 |  20 |
        +-----+-----+
    Возвращает список строк с целыми числами.
    """
    rows: List[List[int]] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("+"):
            continue
        if not line.startswith("|"):
            raise MatrixFetchError(f"Неожиданная строка в матрице: {line!r}")
        cells = line.strip("|").split("|")
        try:
            rows.append([int(cell.strip()) for cell in cells])
        except ValueError as exc:
            raise MatrixFetchError(f"Не удалось разобрать числа в строке: {line!r}") from exc

    if not rows:
        raise MatrixFetchError("Матрица пуста")

    n = len(rows)
    if any(len(row) != n for row in rows):
        raise MatrixFetchError("Матрица не квадратная")

    return rows