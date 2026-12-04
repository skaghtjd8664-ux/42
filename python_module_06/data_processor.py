"""Exercise 0: an abstract data processor and three specialisations."""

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


def test_validation(proc: DataProcessor, samples: list[Any]) -> None:
    """Show what the validate method answers for each sample."""
    for sample in samples:
        print(f" Trying to validate input '{sample}': "
              f"{proc.validate(sample)}")


def test_invalid_ingest(proc: DataProcessor, data: Any, label: str) -> None:
    """Ingest invalid data without validating it first."""
    print(f" Test invalid ingestion of {label} without prior validation:")
    try:
        proc.ingest(data)
    except ValueError as error:
        print(f" Got exception: {error}")


def test_extraction(proc: DataProcessor, data: Any, count: int,
                    label: str) -> None:
    """Ingest valid data, then extract some of it."""
    print(f" Processing data: {data}")
    proc.ingest(data)
    plural: str = "value" if count == 1 else "values"
    print(f" Extracting {count} {plural}...")
    for _ in range(count):
        rank, value = proc.output()
        print(f" {label} {rank}: {value}")


def main() -> None:
    """Exercise every specialised processor."""
    print("=== Code Nexus - Data Processor ===")

    print()
    print("Testing Numeric Processor...")
    numeric = NumericProcessor()
    test_validation(numeric, [42, "Hello"])
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest("foo")
    except ValueError as error:
        print(f" Got exception: {error}")
    test_extraction(numeric, [1, 2, 3, 4, 5], 3, "Numeric value")

    print()
    print("Testing Text Processor...")
    text = TextProcessor()
    test_validation(text, [42, "Hello"])
    test_invalid_ingest(text, [1, "two"], "mixed list [1, 'two']")
    test_extraction(text, ["Hello", "Nexus", "World"], 1, "Text value")

    print()
    print("Testing Log Processor...")
    log = LogProcessor()
    test_validation(log, ["Hello", {"log_level": "INFO",
                                    "log_message": "Valid entry"}])
    test_invalid_ingest(log, {"log_level": 3}, "dict {'log_level': 3}")
    test_extraction(log, [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ], 2, "Log entry")


if __name__ == "__main__":
    main()
