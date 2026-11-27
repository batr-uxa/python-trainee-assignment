from typing import List

import aiohttp

from .errors import MatrixFetchError
from .parser import parse_matrix
from .spiral import spiral_counterclockwise

DEFAULT_TIMEOUT = aiohttp.ClientTimeout(total=10)


async def _fetch_text(url: str, timeout: aiohttp.ClientTimeout = DEFAULT_TIMEOUT) -> str:
    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as response:
                if response.status >= 500:
                    raise MatrixFetchError(
                        f"Сервер вернул {response.status} для {url}"
                    )
                if response.status >= 400:
                    raise MatrixFetchError(
                        f"Клиентская ошибка {response.status} для {url}"
                    )
                return await response.text()
    except aiohttp.ClientConnectionError as exc:
        raise MatrixFetchError(f"Сетевая ошибка при запросе {url}: {exc}") from exc
    except aiohttp.ServerTimeoutError as exc:
        raise MatrixFetchError(f"Таймаут при запросе {url}: {exc}") from exc
    except aiohttp.ClientError as exc:
        raise MatrixFetchError(f"Ошибка HTTP-клиента для {url}: {exc}") from exc


async def get_matrix(url: str) -> List[int]:
    """
    Загружает квадратную матрицу по URL и возвращает её обход
    по спирали против часовой стрелки, начиная с левого верхнего угла.
    """
    text = await _fetch_text(url)
    matrix = parse_matrix(text)
    return spiral_counterclockwise(matrix)