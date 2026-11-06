import sys

USAGE: str = (
    "No scores provided. "
    "Usage: python3 ft_score_analytics.py <score1> <score2> ...")


def parse_scores(args: list[str]) -> list[int]:
    scores: list[int] = []
    for arg in args:
        try:
            scores.append(int(arg))
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    if len(scores) == 0:
        raise ValueError(USAGE)
    return scores


def show_stats(scores: list[int]) -> None:
    total: int = sum(scores)
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {total}")
    print(f"Average score: {total / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


def main() -> None:
    print("=== Player Score Analytics ===")
    try:
        scores: list[int] = parse_scores(sys.argv[1:])
    except ValueError as err:
        print(err)
        return
    show_stats(scores)


if __name__ == "__main__":
    main()
