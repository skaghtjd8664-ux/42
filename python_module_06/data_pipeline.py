"""Exercise 2: a full data pipeline with duck-typed export plugins."""

from abc import ABC, abstractmethod
from typing import Any, Protocol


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


class ExportPlugin(Protocol):
    """Anything with this method is an export plugin: no inheritance."""

    def process_output(self, data: list[tuple[int, str]]) -> None:
        """Export the (rank, value) pairs extracted from a processor."""
        ...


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        """Consume up to nb items from every processor and export them."""
        for proc in self._processors:
            data: list[tuple[int, str]] = []
            try:
                for _ in range(min(nb, proc.remaining)):
                    data.append(proc.output())
            except IndexError as error:
                print(f"DataStream error - {error}")
            if data:
                plugin.process_output(data)


def csv_field(value: str) -> str:
    """Quote a CSV field when it holds a separator, a quote or a newline."""
    if any(char in value for char in ',"\n\r'):
        return '"' + value.replace('"', '""') + '"'
    return value


def json_string(value: str) -> str:
    """Encode a str as a JSON string literal."""
    escapes: dict[str, str] = {
        '"': '\\"', "\\": "\\\\", "\n": "\\n", "\r": "\\r", "\t": "\\t",
        "\b": "\\b", "\f": "\\f",
    }
    encoded: list[str] = []
    for char in value:
        if char in escapes:
            encoded.append(escapes[char])
        elif ord(char) < 0x20:
            encoded.append(f"\\u{ord(char):04x}")
        else:
            encoded.append(char)
    return '"' + "".join(encoded) + '"'


class CSVExportPlugin:
    """Exports values as one CSV line. Compatible with ExportPlugin."""

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(csv_field(value) for _, value in data))


class JSONExportPlugin:
    """Exports values as a JSON object. Compatible with ExportPlugin."""

    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs: list[str] = [f"{json_string(f'item_{rank}')}: "
                            f"{json_string(value)}"
                            for rank, value in data]
        print("JSON Output:")
        print("{" + ", ".join(pairs) + "}")


def main() -> None:
    """Run a full data pipeline: stream in, plugins out."""
    print("=== Code Nexus - Data Pipeline ===")
    print()
    print("Initialize Data Stream...")
    stream = DataStream()
    print()
    stream.print_processors_stats()

    print()
    print("Registering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    first_batch: list[Any] = [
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
    print(f"Send first batch of data on stream: {first_batch}")
    stream.process_stream(first_batch)
    print()
    stream.print_processors_stats()

    print()
    print("Send 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVExportPlugin())
    print()
    stream.print_processors_stats()

    second_batch: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR", "log_message": "500 server crash"},
            {"log_level": "NOTICE",
             "log_message": "Certificate expires in 10 days"},
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print()
    print(f"Send another batch of data: {second_batch}")
    stream.process_stream(second_batch)
    print()
    stream.print_processors_stats()

    print()
    print("Send 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExportPlugin())
    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
