#!/usr/bin/env python3
"""画塔罗牌（只输出牌面、位置与正逆位，不作预测）。

标准库实现，78 张：22 张大阿卡纳 + 4 花色 × 14 张小阿卡纳。
默认无放回；同一 --seed、同一参数可复现。输出不是医疗、法律、投资或人生决定。

示例：
  python -X utf8 tools/tarot.py --seed 20261220 --positions "现状,阻力,下一步"
  python -X utf8 tools/tarot.py --seed 7 --count 3 --upright-only
  python -X utf8 tools/tarot.py --seed 7 --positions "过去,现在,未来" --json
"""
from __future__ import annotations

import argparse
import json
import random
from typing import Iterable

MAJOR = [
    "The Fool", "The Magician", "The High Priestess", "The Empress",
    "The Emperor", "The Hierophant", "The Lovers", "The Chariot",
    "Strength", "The Hermit", "Wheel of Fortune", "Justice",
    "The Hanged Man", "Death", "Temperance", "The Devil",
    "The Tower", "The Star", "The Moon", "The Sun", "Judgement",
    "The World",
]
SUITS = ["Wands", "Cups", "Swords", "Pentacles"]
RANKS = ["Ace", "Two", "Three", "Four", "Five", "Six", "Seven",
         "Eight", "Nine", "Ten", "Page", "Knight", "Queen", "King"]


def full_deck() -> list[str]:
    """Return the 78-card deck in deterministic order."""
    deck = [f"{name} (Major Arcana)" for name in MAJOR]
    for suit in SUITS:
        deck.extend(f"{rank} of {suit}" for rank in RANKS)
    return deck


def draw(seed: int | None = None, count: int = 1, *,
         allow_repeats: bool = False, allow_reversed: bool = True,
         positions: Iterable[str] | None = None) -> list[dict]:
    """Draw cards; default is without replacement and with reversals possible."""
    deck = full_deck()
    labels = list(positions) if positions is not None else []
    if count < 1:
        raise ValueError("count must be >= 1")
    if not allow_repeats and count > len(deck):
        raise ValueError("without replacement, count cannot exceed 78")
    if labels and len(labels) != count:
        raise ValueError("positions count must equal count")

    rng = random.Random(seed)
    chosen: list[str] = []
    if allow_repeats:
        chosen = [rng.choice(deck) for _ in range(count)]
    else:
        chosen = rng.sample(deck, count)

    result = []
    for i, card in enumerate(chosen):
        reversed_ = bool(allow_reversed and rng.random() < 0.5)
        item = {
            "position": labels[i] if labels else f"card_{i + 1}",
            "card": card,
            "orientation": "reversed" if reversed_ else "upright",
        }
        result.append(item)
    return result


def render(cards: list[dict], seed: int | None) -> str:
    lines = [f"seed: {seed if seed is not None else 'random'}", f"cards: {len(cards)}", ""]
    for i, item in enumerate(cards, 1):
        lines.append(f"{i}. [{item['position']}] {item['card']} — {item['orientation']}")
    lines.extend(["", "说明：这里只列出牌面与位置，不作预测，也不替用户做决定。"])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="画塔罗牌（只出牌面/位置/正逆位）")
    parser.add_argument("--seed", type=int, default=None, help="随机种子；同种子同参数可复现")
    parser.add_argument("--count", type=int, default=None, help="抽牌数量；给了 positions 时以其数量为准")
    parser.add_argument("--positions", default=None, help="逗号分隔的位置名，例如：过去,现在,未来")
    parser.add_argument("--allow-repeats", action="store_true", help="允许放回（默认不放回）")
    parser.add_argument("--upright-only", action="store_true", help="只抽正位（默认支持正逆位）")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    positions = [x.strip() for x in args.positions.split(",") if x.strip()] if args.positions else None
    if args.count is None:
        args.count = len(positions) if positions else 1
    if positions and args.count != len(positions):
        parser.error("--count 必须与 --positions 的数量一致")
    try:
        cards = draw(args.seed, args.count, allow_repeats=args.allow_repeats,
                     allow_reversed=not args.upright_only, positions=positions)
    except ValueError as exc:
        parser.error(str(exc))

    if args.json:
        payload = {"seed": args.seed, "count": args.count,
                   "allow_repeats": args.allow_repeats, "cards": cards,
                   "notice": "仅牌面与位置，不作预测。"}
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(render(cards, args.seed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
