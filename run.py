import asyncio
import logging

from matrix_spiral import get_matrix, MatrixFetchError

SOURCE_URL = (
    "https://raw.githubusercontent.com/avito-tech/"
    "python-trainee-assignment/main/matrix.txt"
)


async def main() -> None:
    try:
        result = await get_matrix(SOURCE_URL)

        print("Результат обхода по спирали:")
        print(result)

    except MatrixFetchError as exc:
        logging.error(f"Не удалось получить матрицу: {exc}")
    except Exception as exc:
        logging.exception(f"Непредвиденная ошибка: {exc}")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    asyncio.run(main())