"""Radio observation planner: bands, wavelength, resolution, protected lines."""
import math
C=299_792_458.0
BANDS=[("P",230,1000,"pulsar timing, HI surveys"),("L",1000,2000,"HI 21 cm, OH masers, pulsars"),
("S",2000,4000,"continuum, SETI"),("C",4000,8000,"continuum, methanol masers"),
("X",8000,12000,"VLBI, spacecraft tracking"),("Ku",12000,18000,"continuum"),
("K",18000,27000,"water masers 22 GHz"),("Ka",27000,40000,"continuum, VLBI"),
("Q",40000,50000,"molecular lines"),("W",75000,110000,"millimetre lines")]
PROTECTED=[(1400,1427,"HI 21 cm protected band"),(1610.6,1613.8,"OH protected band"),
(1660,1670,"OH main lines"),(22221,22249,"water vapour line region")]
def band_for(freq_mhz):
    for name,lo,hi,use in BANDS:
        if lo<=freq_mhz<hi: return {"band":name,"low_mhz":lo,"high_mhz":hi,"typical_use":use}
    return {"band":"outside","low_mhz":None,"high_mhz":None,"typical_use":"no listed receiver band"}
def plan_one(o):
    freq=float(o["freq_mhz"]); dish=float(o["dish_m"]); minutes=float(o.get("minutes",30))
    if freq<=0 or dish<=0 or minutes<=0: raise ValueError("freq_mhz, dish_m and minutes must be positive")
    wavelength=C/(freq*1e6)
    resolution_arcsec=math.degrees(1.22*wavelength/dish)*3600
    warnings=[label for lo,hi,label in PROTECTED if lo<=freq<=hi]
    return {"target":str(o.get("target","target")),"freq_mhz":freq,"dish_m":dish,"minutes":minutes,
      **band_for(freq),"wavelength_m":round(wavelength,6),"wavelength_cm":round(wavelength*100,3),
      "resolution_arcsec":round(resolution_arcsec,2),"collecting_area_m2":round(math.pi*(dish/2)**2,1),
      "protected_warnings":warnings}
def plan(observations):
    if not observations: raise ValueError("at least one observation is required")
    rows=[plan_one(o) for o in observations]
    bands=sorted({r["band"] for r in rows})
    summary={"targets":len(rows),"total_minutes":sum(r["minutes"] for r in rows),
      "bands_used":", ".join(bands),"protected_targets":sum(1 for r in rows if r["protected_warnings"]),
      "finest_resolution_arcsec":min(r["resolution_arcsec"] for r in rows)}
    return {"observations":rows,"summary":summary}
DEMO=[{"target":"HI galaxy survey","freq_mhz":1420.4,"dish_m":25,"minutes":120},
{"target":"OH maser","freq_mhz":1665.4,"dish_m":25,"minutes":60},
{"target":"Pulsar timing","freq_mhz":1400,"dish_m":64,"minutes":45},
{"target":"Continuum source","freq_mhz":5000,"dish_m":25,"minutes":30},
{"target":"Water maser","freq_mhz":22235,"dish_m":25,"minutes":90}]
def demo(): return {"agent":"ara1434","reference_date":"2026-12-18",**plan(DEMO)}
def grafico_svg():
    rows=demo()["observations"]; mx=max(r["minutes"] for r in rows)
    bars=""
    for i,r in enumerate(rows):
        y=70+i*64; w=int(560*r["minutes"]/mx)
        bars+=f'<text x="30" y="{y+24}" fill="#e9d5ff" font-size="16">{r["target"]}</text>'
        bars+=f'<rect x="270" y="{y}" width="{w}" height="34" rx="10" fill="#a78bfa"/>'
        bars+=f'<text x="{282+w}" y="{y+24}" fill="#fff" font-size="16">{r["minutes"]:.0f} min · {r["band"]}</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="430" viewBox="0 0 980 430">'
      '<rect width="980" height="430" fill="#070b16"/>'
      '<text x="30" y="42" fill="#fff" font-size="24" font-weight="bold">ARA 1434 · integration minutes by target</text>'
      +bars+"</svg>\n")
