from pathlib import Path

INGREDIENTS = ["brown butter", "white miso", "lemon"]
METHOD = "whisked glossy over hot pasta"
PAYOFF = "nutty, salty, bright — tastes like a chef reduced it for hours; it took four minutes"
# Three cheap ingredients, one expensive-tasting line.


def compose():
    joined = ", ".join(INGREDIENTS[:-1]) + ", and " + INGREDIENTS[-1]
    return f"{joined.capitalize()} {METHOD}: {PAYOFF}."


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compose(), encoding="utf-8")


main()
