from abc import ABC, abstractmethod

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, items: list[int]) -> list[int]:
        pass

class Ascending(SortStrategy):
    def sort(self, items: list[int]) -> list[int]:
        return sorted(items)

class Descending(SortStrategy):
    def sort(self, items: list[int]) -> list[int]:
        return sorted(items, reverse=True)

class Sorter:
    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy

    def sort(self, items: list[int]) -> list[int]:
        return self.strategy.sort(items)

class Handler:
    def __init__(self, kind: str, name: str, next_handler: "Handler | None" = None):
        self.kind = kind
        self.name = name
        self.next_handler = next_handler

    def handle(self, request: str) -> str:
        if request == self.kind:
            return self.name
        if self.next_handler is not None:
            return self.next_handler.handle(request)
        return "Не найдено"

class TrackIterator:
    def __init__(self, tracks: tuple[str, ...]):
        self._tracks = tracks
        self._index = 0

    def __iter__(self) -> "TrackIterator":
        return self

    def __next__(self) -> str:
        if self._index >= len(self._tracks):
            raise StopIteration
        track = self._tracks[self._index]
        self._index += 1
        return track

class Playlist:
    def __init__(self, tracks: list[str]):
        self._tracks = tuple(tracks)

    def __iter__(self) -> TrackIterator:
        return TrackIterator(self._tracks)

data = [3, 1, 2, 1]
sorter = Sorter(Ascending())
assert sorter.sort(data) == [1, 1, 2, 3]
sorter.strategy = Descending()
assert sorter.sort(data) == [3, 2, 1, 1]
assert data == [3, 1, 2, 1]
assert sorter.sort([]) == []

tech = Handler("tech", "Техподдержка")
billing = Handler("bill", "Бухгалтерия", tech)
assert billing.handle("bill") == "Бухгалтерия"
assert billing.handle("tech") == "Техподдержка"
assert billing.handle("other") == "Не найдено"

backup = Handler("bill", "Другой отдел")
primary = Handler("bill", "Основной отдел", backup)
assert primary.handle("bill") == "Основной отдел"

tracks = ["Первый трек", "Второй трек"]
playlist = Playlist(tracks)
tracks.append("Третий трек")
first = iter(playlist)
second = iter(playlist)
assert iter(first) is first
assert next(first) == "Первый трек"
assert next(first) == "Второй трек"
assert next(second) == "Первый трек"
assert next(first, "Конец") == "Конец"
assert next(first, "Конец") == "Конец"
assert next(second) == "Второй трек"
assert list(second) == []
assert list(playlist) == ["Первый трек", "Второй трек"]
assert list(playlist) == ["Первый трек", "Второй трек"]
assert list(Playlist([])) == []
