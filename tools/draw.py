# -*- coding: utf-8 -*-
"""通用可复现抽卡（学习练习/象征取象/主题抽选；不是排盘或起课）。

按 docs/实操规格书.md 第 5.2 节实现：
- 固定卡池，权重均为 1.0；
- SHA256(pool_id|seed|i) 前 8 字节映射为 [0,1)；
- 按 card_id 升序累加权重选择；
- 默认不放回，--with-replacement 可放回。
"""

import argparse
import hashlib
import json
import secrets
import sys

SCHEMA_VERSION = "1.0"

POOLS = {
    "ziwei_main_stars": [
        ("ziwei-01", "紫微"), ("ziwei-02", "天机"), ("ziwei-03", "太阳"),
        ("ziwei-04", "武曲"), ("ziwei-05", "天同"), ("ziwei-06", "廉贞"),
        ("ziwei-07", "天府"), ("ziwei-08", "太阴"), ("ziwei-09", "贪狼"),
        ("ziwei-10", "巨门"), ("ziwei-11", "天相"), ("ziwei-12", "天梁"),
        ("ziwei-13", "七杀"), ("ziwei-14", "破军"),
    ],
    "liuren_month_generals": [
        ("liuren-01", "登明"), ("liuren-02", "河魁"), ("liuren-03", "从魁"),
        ("liuren-04", "传送"), ("liuren-05", "小吉"), ("liuren-06", "胜光"),
        ("liuren-07", "太乙"), ("liuren-08", "天罡"), ("liuren-09", "太冲"),
        ("liuren-10", "功曹"), ("liuren-11", "大吉"), ("liuren-12", "神后"),
    ],
    "qimen_eight_doors": [
        ("qimen-door-01", "休门"), ("qimen-door-02", "生门"),
        ("qimen-door-03", "伤门"), ("qimen-door-04", "杜门"),
        ("qimen-door-05", "景门"), ("qimen-door-06", "死门"),
        ("qimen-door-07", "惊门"), ("qimen-door-08", "开门"),
    ],
    "qimen_nine_stars": [
        ("qimen-star-01", "天蓬"), ("qimen-star-02", "天任"),
        ("qimen-star-03", "天冲"), ("qimen-star-04", "天辅"),
        ("qimen-star-05", "天英"), ("qimen-star-06", "天芮"),
        ("qimen-star-07", "天柱"), ("qimen-star-08", "天心"),
        ("qimen-star-09", "天禽"),
    ],
    "horary_twelve_houses": [
        (f"horary-house-{i:02d}", n)
        for i, n in enumerate([
            "第一宫", "第二宫", "第三宫", "第四宫", "第五宫", "第六宫",
            "第七宫", "第八宫", "第九宫", "第十宫", "第十一宫", "第十二宫",
        ], start=1)
    ],
    "occult_planets": [
        ("occult-planet-01", "土星"), ("occult-planet-02", "木星"),
        ("occult-planet-03", "火星"), ("occult-planet-04", "太阳"),
        ("occult-planet-05", "金星"), ("occult-planet-06", "水星"),
        ("occult-planet-07", "月亮"),
    ],
    "occult_elements": [
        ("occult-element-01", "火"), ("occult-element-02", "土"),
        ("occult-element-03", "风"), ("occult-element-04", "水"),
    ],
}


def fail(message, code=2):
    print(json.dumps({"ok": False, "error": message}, ensure_ascii=False))
    raise SystemExit(code)


def draw_one(pool, pool_id, seed, index):
    """从按 card_id 升序的 pool 中抽一张。返回 (card, u)。"""
    digest = hashlib.sha256(f"{pool_id}|{seed}|{index}".encode("utf-8")).digest()
    u = int.from_bytes(digest[:8], "big") / float(2 ** 64)
    total = sum(w for _, _, w in pool)
    target = u * total
    cumulative = 0.0
    chosen = pool[-1]
    for card in pool:
        cumulative += card[2]
        if target < cumulative:
            chosen = card
            break
    return chosen, u


def run(pool_id, n, seed=None, with_replacement=False):
    if pool_id not in POOLS:
        fail(f"未知卡池：{pool_id}；可用：{', '.join(sorted(POOLS))}")
    if n < 1:
        fail("--n 必须 >= 1")
    cards = [(cid, name, 1.0) for cid, name in sorted(POOLS[pool_id], key=lambda x: x[0])]
    if not with_replacement and n > len(cards):
        fail("不放回抽取时 n 不能大于牌数")
    generated = seed is None
    if generated:
        seed = str(secrets.randbits(64))
    available = list(cards)
    draws = []
    for i in range(n):
        pool = available if not with_replacement else cards
        card, u = draw_one(pool, pool_id, seed, i)
        cid, name, weight = card
        draws.append({
            "index": i,
            "card_id": cid,
            "name": name,
            "weight": weight,
            "u": u,
        })
        if not with_replacement:
            available.remove(card)
    result = {
        "pool_id": pool_id,
        "pool_size": len(cards),
        "draws": draws,
        "with_replacement": with_replacement,
        "algorithm": "sha256-first8-be/2^64-cumulative",
        "mode": "symbolic_draw",
        "warning": "非排盘、非传统起课、非预测",
        "seed_generated": generated,
    }
    return {
        "schema_version": SCHEMA_VERSION,
        "tool": "draw.py",
        "system": "通用抽卡",
        "input": {"pool": pool_id, "n": n, "seed": seed, "with_replacement": with_replacement},
        "result": result,
        "warnings": ["非排盘、非传统起课、非预测；只用于学习练习/象征取象/主题抽选。"],
        "missing_source": [],
        "source_refs": ["docs/实操规格书.md#5.2"],
        "deterministic": True,
        "seed": seed,
    }


def main():
    ap = argparse.ArgumentParser(description="通用可复现抽卡（非排盘、非预测）")
    ap.add_argument("--pool", required=True, help="卡池 id；见 docs/实操规格书.md")
    ap.add_argument("--n", type=int, default=1, help="抽几张，默认 1")
    ap.add_argument("--seed", default=None, help="随机种子字符串；缺省自动生成")
    ap.add_argument("--with-replacement", action="store_true", help="允许放回")
    ap.add_argument("--json", action="store_true", help="机器可读 JSON")
    args = ap.parse_args()
    out = run(args.pool, args.n, args.seed, args.with_replacement)
    if args.json:
        print(json.dumps(out, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        print(f"卡池 {out['input']['pool']}  seed={out['result']['seed_generated'] and '(generated)' or out['input']['seed']}")
        for d in out["result"]["draws"]:
            print(f"{d['index'] + 1}. {d['card_id']} {d['name']}  u={d['u']:.12f}")
        print("模式：symbolic_draw（非排盘、非传统起课、非预测）")


if __name__ == "__main__":
    main()
