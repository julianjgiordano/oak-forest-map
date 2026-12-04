"""Add the power-line structures and wires measured from the 2019 lidar to beneath/data/p75.json (4 Dec 2026).

Input: Longwall Posters/01_Data/power_lidar_2019.json (from Longwall Posters/05_Scripts/power_lidar/, USGS 3DEP
PA_WesternPA_1_2019). Writes the key "power3d": st = [id, kind, h, d, top] (kind steel_dc | steel_de | gantry | wood;
top = height above ground, ft), sp = [{a, b, sag, c: [[za, zb, offA, offB], ...]}] (conductor heights above ground at
each end, sideways offsets from the pole axis, mid-span sag in ft). The older keys (power, towers, poles) are kept.

Usage: python3 build_beneath_power.py <beneath/data/p75.json> <power_lidar_2019.json>
"""
import json, sys
P, S = sys.argv[1], sys.argv[2]
m = json.load(open(P)); s = json.load(open(S))
st = [[x["id"], x["kind"], x["h"], x["d"], x["top"]] for x in s["structures"]]
sp = []
for x in s["spans"]:
    c = [[w["za"], w["zb"], w["off"], w.get("offb", w["off"])] for w in x["cond"]]
    sp.append({"a": x["a"], "b": x["b"], "sag": x["sag"], "c": c})
m["power3d"] = {"src": "USGS 3DEP 2019 lidar", "st": st, "sp": sp}
json.dump(m, open(P, "w"), separators=(",", ":"))
print(len(st), "structures,", len(sp), "spans")
