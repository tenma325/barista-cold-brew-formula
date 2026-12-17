"""3分で仕込めるコールドブリュー濃縮液のレシピを書くプログラム。

家庭のキッチンスケールと瓶とフィルターだけで作れる
水出しコーヒーの濃縮液を、180字以内に収めた。
豆と水のグラム数を明記し、粗挽きの目安、16時間の
浸漬、1対1の希釈までを一つのレシピに詰めている。
苦味を防ぐプロの秘密として、最初に少量の湯ではなく
水で豆を2分間ブルームさせる手順を添えた。
再現性と比較のしやすさを意識した配合の記録である。
"""

from pathlib import Path

ENTRY = "Cold brew concentrate: 60 g coarse-ground coffee + 600 g cold water, steep 16 h, filter, dilute 1:1; pro secret: bloom the grounds 2 min first to keep bitterness out."


def has_exact_amounts(text: str) -> bool:
    """Return True when both gram amounts are present.

    A repeatable cold brew lives or dies on its ratio, so
    the recipe must state the coffee and water weights in
    grams rather than vague scoops or handfuls.
    """
    return "60 g" in text and "600 g" in text


def within_cap(text: str = ENTRY) -> bool:
    """Return True when the recipe fits the 180 character cap.

    The bounty enforces a hard cap on what the program
    writes, so the check guards the cap and the single
    line shape before anything reaches the output file.
    """
    return len(text) <= 180 and "\n" not in text


def ratio_note(text: str = ENTRY) -> str:
    """Return the brew ratio the recipe is built on.

    Sixty grams into six hundred grams of water is a one
    to ten concentrate, which the 1:1 dilution then opens
    up into a balanced drinking strength.
    """
    if "60 g" in text and "600 g" in text:
        return "ratio-1-to-10-concentrate"
    return "ratio-unstated"


def bitterness_guard_note() -> str:
    """Return a note on how the recipe keeps bitterness out.

    Cold water plus a short bloom keeps the harsh notes
    from extracting early, and this note keeps that guard
    visible beside the recipe itself.
    """
    return "Cold water and a two-minute bloom keep the bitter edge out."


def main() -> None:
    assert has_exact_amounts(ENTRY)
    print(bitterness_guard_note())
    assert within_cap()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {ratio_note()})")


if __name__ == "__main__":
    main()
