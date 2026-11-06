import random
from typing import Generator

Event = tuple[str, str]

PLAYERS: list[str] = ["alice", "bob", "charlie", "dylan"]
ACTIONS: list[str] = ["run", "eat", "sleep", "grab", "move", "swim",
                      "climb", "jump", "use", "release"]


def gen_event() -> Generator[Event, None, None]:
    """Endlessly yield random (name, action) events, one per next()."""
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))


def consume_event(events: list[Event]) -> Generator[Event, None, None]:
    while len(events) > 0:
        index: int = random.randrange(len(events))
        yield events.pop(index)


def main() -> None:
    print("=== Game Data Stream Processor ===")
    stream: Generator[Event, None, None] = gen_event()
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} did action {action}")

    events: list[Event] = []
    for _ in range(10):
        events.append(next(stream))
    print(f"Built list of {len(events)} events: {events}")

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
