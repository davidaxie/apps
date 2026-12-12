#!/usr/bin/env python3
"""Convert OpenFlights .dat files (ODbL) in data-raw/ into compact JSON for ContrailKit."""
import csv, json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = os.path.join(root, "data-raw")
out = os.path.join(root, "Packages/ContrailKit/Sources/ContrailKit/Resources")
N = lambda v: None if v in ("\\N", "", "-", "N/A") else v

countries = {}
for r in csv.reader(open(os.path.join(raw, "countries.dat"), encoding="utf-8")):
    name, iso = r[0], N(r[1])
    if iso: countries[name] = iso

airports = []
for r in csv.reader(open(os.path.join(raw, "airports.dat"), encoding="utf-8")):
    iata, icao, tz, typ = N(r[4]), N(r[5]), N(r[11]), r[12]
    if typ != "airport" or not tz or not (iata or icao): continue
    airports.append({"iata": iata, "icao": icao, "name": r[1], "city": r[2], "country": r[3],
                     "cc": countries.get(r[3]), "lat": round(float(r[6]), 5), "lon": round(float(r[7]), 5),
                     "alt": int(float(r[8])) if N(r[8]) else 0, "tz": tz})
airlines = []
for r in csv.reader(open(os.path.join(raw, "airlines.dat"), encoding="utf-8")):
    if r[0] in ("-1", "1"): continue
    iata, icao = N(r[3]), N(r[4])
    if not (iata or icao): continue
    airlines.append({"name": r[1], "iata": iata, "icao": icao, "callsign": N(r[5]),
                     "country": N(r[6]), "active": r[7] == "Y"})
planes = [{"name": r[0], "iata": N(r[1]), "icao": N(r[2])}
          for r in csv.reader(open(os.path.join(raw, "planes.dat"), encoding="utf-8"))]
for name, data in [("airports", airports), ("airlines", airlines), ("aircraft", planes)]:
    json.dump(data, open(os.path.join(out, f"{name}.json"), "w"), separators=(",", ":"), ensure_ascii=False)
    print(name, len(data))
