"""Exercise 1: polymorphic processing of a data stream."""

from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    """Common interface of every data processor of the Code Nexus."""

    def __init__(self, name: str) -> None:
        self.name: str = name
        self._storage: list[tuple[int, str]] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Tell whether this processor can ingest the given data."""

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Process the data and store it internally."""

    def _store(self, items: list[str]) -> None:
        """Store already converted items, each with its processing rank."""
        for item in items:
            self._storage.append((self._rank, item))
            self._rank += 1

    def output(self) -> tuple[int, str]:
        """Extract the oldest stored item along with its processing rank."""
        if not self._storage:
            raise IndexError(f"{self.name}: no data left to output")
        return self._storage.pop(0)

    @property
    def total_processed(self) -> int:
        """Number of items ingested since the processor was created."""
        return self._rank

    @property
    def remaining(self) -> int:
        """Number of items still waiting to be extracted."""
        return len(self._storage)


def _is_number(value: Any) -> bool:
    """Return True for int and float values (bool is not a number here)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_log(value: Any) -> bool:
    """Return True for a non-empty dict of string key-value pairs."""
    return (isinstance(value, dict) and len(value) > 0
            and all(isinstance(key, str) and isinstance(val, str)
                    for key, val in value.items()))


class NumericProcessor(DataProcessor):
    """Processes int, float and lists of them (mixed lists included)."""

    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def validate(self, data: Any) -> bool:
        if _is_number(data):
            return True
        return (isinstance(data, list) and len(data) > 0
                and all(_is_number(item) for item in data))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        values: list[int | float] = data if isinstance(data, list) else [data]
        self._store([str(value) for value in values])


class TextProcessor(DataProcessor):
    """Processes str and lists of str."""

    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        return (isinstance(data, list) and len(data) > 0
                and all(isinstance(item, str) for item in data))

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        texts: list[str] = data if isinstance(data, list) else [data]
        self._store(list(texts))


class LogProcessor(DataProcessor):
    """Processes dicts of string key-value pairs and lists of them."""

    def __init__(self) -> None:
        super().__init__("Log Processor")

    def validate(self, data: Any) -> bool:
        if _is_log(data):
            return True
        return (isinstance(data, list) and len(data) > 0
                and all(_is_log(item) for item in data))

    @staticmethod
    def _format(entry: dict[str, str]) -> str:
        """Turn a log dict into a single line."""
        if "log_level" in entry and "log_message" in entry:
            return f"{entry['log_level']}: {entry['log_message']}"
        return ", ".join(f"{key}: {value}" for key, value in entry.items())

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        entries: list[dict[str, str]] = (data if isinstance(data, list)
                                         else [data])
        self._store([self._format(entry) for entry in entries])


class DataStream:
    """Routes each element of a stream to a processor able to handle it."""

    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        """Add a processor to the ones the stream can route data to."""
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        """Send each element to the first registered processor accepting it.

        The stream never asks what an element is: it asks each processor,
        through the common validate/ingest interface, and lets the
        processor's own overriding methods decide.
        """
        for element in stream:
            handled: bool = False
            for proc in self._processors:
                if not proc.validate(element):
                    continue
                try:
                    proc.ingest(element)
                    handled = True
                except (ValueError, TypeError) as error:
                    print(f"DataStream error - {proc.name} failed: {error}")
                break
            if not handled:
                print("DataStream error - Can't process element in stream: "
                      f"{element}")

    def print_processors_stats(self) -> None:
        """Print how much each registered processor ingested and holds."""
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
            return
        for proc in self._processors:
            print(f"{proc.name}: total {proc.total_processed} items "
                  f"processed, remaining {proc.remaining} on processor")


def consume(proc: DataProcessor, count: int) -> None:
    """Extract up to count items from a processor."""
    for _ in range(min(count, proc.remaining)):
        proc.output()


def main() -> None:
    """Demonstrate a polymorphic data stream."""
    print("=== Code Nexus - Data Stream ===")
    print()
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    print()
    print("Registering Numeric Processor")
    numeric = NumericProcessor()
    stream.register_processor(numeric)

    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    print()
    print(f"Send first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print()
    print("Registering other data processors")
    text = TextProcessor()
    log = LogProcessor()
    stream.register_processor(text)
    stream.register_processor(log)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print()
    print("Consume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    consume(numeric, 3)
    consume(text, 2)
    consume(log, 1)
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
