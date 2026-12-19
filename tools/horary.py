# -*- coding: utf-8 -*-
"""卜卦占星排盘脚本（复用 tools/paipan.py）。

只输出盘面事实：上升/中天、七政、整宫位、相位；不替代 horary-* skill 的 R 节判读。
口径与 docs/排盘与星历.md、docs/实操规格书.md 第 4 节一致。
"""

import argparse
import json
import math
import sys
from datetime import datetime, timedelta
from pathlib import Path

# 允许从仓库根或 tools/ 下运行
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paipan  # noqa: E402

SCHEMA_VERSION = "1.0"
SIGN_RULER = {
    "白羊": "火星", "金牛": "金星", "双子": "水星", "巨蟹": "月亮",
    "狮子": "太阳", "处女": "水星", "天秤": "金星", "天蝎": "火星",
    "射手": "木星", "摩羯": "土星", "水瓶": "土星", "双鱼": "木星",
}


def fail(message, code=2):
    print(json.dumps({"ok": False, "error": message}, ensure_ascii=False))
    raise SystemExit(code)


def degree_in_sign(lon):
    return paipan.dms((lon % 30.0), "°")


def make_aspects(positions, orb_limit):
    out = []
    names = list(positions)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            diff = abs((positions[a] - positions[b]) % 360.0)
            if diff > 180:
                diff = 360 - diff
            best = None
            for ang, nm in paipan.ASPECTS:
                d = abs(diff - ang)
                if d <= orb_limit and (best is None or d < best[0]):
                    best = (d, ang, nm)
            if best:
                out.append({
                    "a": a, "b": b, "type": best[2],
                    "orb": round(best[0], 2),
                    "separation": round(diff, 2),
                })
    return out


def build_result(date, time, tz, lat, lon, place, question, orb_limit, house_system):
    if house_system != "whole-sign":
        fail("当前只支持 --house-system whole-sign")
    try:
        dt_local = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
    except ValueError as e:
        fail(f"日期/时间格式错误：{e}")
    if not (-90 <= lat <= 90):
        fail("纬度超出范围")
    if not (-180 <= lon <= 180):
        fail("经度超出范围")
    d = paipan.compute(place, dt_local, tz, lat, lon)
    pos = d["pos"]
    asc, mc = d["asc"], d["mc"]
    asc_sign = int((asc % 360.0) // 30)
    planets = []
    for name, lon_ in pos.items():
        house = (int((lon_ % 360.0) // 30) - asc_sign) % 12 + 1
        delta = (lon_ - pos["太阳"]) % 360.0
        planets.append({
            "name": name,
            "lon": round(lon_, 4),
            "sign": paipan.sign_of(lon_),
            "degree": degree_in_sign(lon_),
            "house": house,
            "oriental": bool(delta >= 180.0),
        })
    houses = []
    for h in range(1, 13):
        s = paipan.SIGNS[(asc_sign + h - 1) % 12]
        houses.append({"house": h, "sign": s, "ruler": SIGN_RULER[s]})
    moon = next(p for p in planets if p["name"] == "月亮")
    result = {
        "utc": (dt_local - timedelta(hours=tz)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "local_datetime": dt_local.strftime("%Y-%m-%dT%H:%M:%S"),
        "question": question or "",
        "place": place,
        "tz": tz,
        "house_system": house_system,
        "asc": {"lon": round(asc, 4), "sign": paipan.sign_of(asc), "degree": degree_in_sign(asc)},
        "mc": {"lon": round(mc, 4), "sign": paipan.sign_of(mc), "degree": degree_in_sign(mc)},
        "planets": planets,
        "houses": houses,
        "aspects": make_aspects(pos, orb_limit),
        "moon": {k: moon[k] for k in ("lon", "sign", "degree", "house")},
        "source_refs": ["tools/paipan.py", "docs/排盘与星历.md"],
    }
    return result, dt_local


def main():
    ap = argparse.ArgumentParser(description="卜卦占星排盘（整宫制；复用 tools/paipan.py）")
    ap.add_argument("--question", default="", help="所问之事，仅作标签")
    ap.add_argument("--date", default=None, help="提问日期 YYYY-MM-DD")
    ap.add_argument("--time", default=None, help="提问时间 HH:MM")
    ap.add_argument("--tz", type=float, default=8.0, help="时区偏移（小时）")
    ap.add_argument("--lat", type=float, default=None, help="纬度")
    ap.add_argument("--lon", type=float, default=None, help="经度")
    ap.add_argument("--place", default="", help="地点名（显示用）")
    ap.add_argument("--orb", type=float, default=6.0, help="相位容许度，默认 6.0")
    ap.add_argument("--house-system", default="whole-sign", help="宫制；当前只支持 whole-sign")
    ap.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    args = ap.parse_args()
    if not args.date or not args.time:
        fail("缺 --date 或 --time")
    if args.lat is None or args.lon is None:
        fail("缺 --lat 或 --lon（上升/中天必须）")
    try:
        result, _ = build_result(
            args.date, args.time, args.tz, args.lat, args.lon,
            args.place, args.question, args.orb, args.house_system,
        )
    except SystemExit:
        raise
    except Exception as e:
        fail(f"排盘失败：{e}")
    out = {
        "schema_version": SCHEMA_VERSION,
        "tool": "horary.py",
        "system": "卜卦占星",
        "input": {
            "question": args.question, "date": args.date, "time": args.time,
            "tz": args.tz, "lat": args.lat, "lon": args.lon,
            "place": args.place, "orb": args.orb, "house_system": args.house_system,
        },
        "result": result,
        "warnings": [
            "时区按输入偏移处理，不自动判定夏令时。",
            "当前仅支持整宫制；不输出分宫宫头。",
            "本工具只给盘面材料，不作吉凶断语；判读取 horary-* skill 的 R 节。",
        ],
        "missing_source": [],
        "source_refs": ["tools/paipan.py", "docs/排盘与星历.md"],
        "deterministic": True,
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        print(f"# 卜卦盘 {args.place} {args.date} {args.time} UTC{args.tz:+g}")
        print(f"上升 {result['asc']['sign']}{result['asc']['degree']} | 中天 {result['mc']['sign']}{result['mc']['degree']}")
        for p in result["planets"]:
            print(f"{p['name']}\t{p['sign']}{p['degree']}\t第{p['house']}宫\t{'东出' if p['oriental'] else '西没'}")
        print("相位：")
        for a in result["aspects"]:
            print(f"- {a['a']}—{a['b']} {a['type']} (orb {a['orb']}°)")
        print("提示：仅盘面材料，不作断语。")


if __name__ == "__main__":
    main()
