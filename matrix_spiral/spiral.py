from typing import List


def spiral_counterclockwise(matrix: List[List[int]]) -> List[int]:
    """
    Обход квадратной матрицы по спирали против часовой стрелки,
    начиная с левого верхнего угла.
    Направления: вниз → вправо → вверх → влево.
    Не мутирует входную матрицу.
    """
    if not matrix:
        return []

    n = len(matrix)
    result: List[int] = []

    top, bottom = 0, n - 1
    left, right = 0, n - 1

    while top <= bottom and left <= right:
        for r in range(top, bottom + 1):
            result.append(matrix[r][left])
        left += 1

        for c in range(left, right + 1):
            result.append(matrix[bottom][c])
        bottom -= 1

        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][right])
            right -= 1

        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[top][c])
            top += 1

    return result