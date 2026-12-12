"""MQ-6 propane mapping for the bench rig (task 0405, beat 1).

Model (power law fit to the Hanwei MQ-6 LPG/propane sensitivity curve):
    Rs/Ro_ds = (ppm/1000)^-a        Ro_ds = Rs at 1000 ppm propane (datasheet)
    Rs/Ro_ds = S_air * (Rs/R0_rig)  S_air = Rs(clean air)/Rs(1000 ppm), >=~3.7
=>  ppm(r) = 1000 * (S_air*r)^(-1/a)   where r = Rs/R0_rig (rig clean-air ratio)
Inverse:
    r(ppm) = (ppm/1000)^-a / S_air
Nominal a=0.44, S_air=5 (Hanwei sensitivity spec floor). See LEL-CALIBRATION-0405.md
for uncertainty discussion; S_air is THE unknown the bench protocol pins down.
"""
LEL_PPM = 21000.0

def ppm_from_ratio(r, s_air=5.0, a=0.44):
    if r <= 0:
        raise ValueError("ratio must be positive")
    return 1000.0 * (s_air * r) ** (-1.0 / a)

def ratio_from_ppm(ppm, s_air=5.0, a=0.44):
    return (ppm / 1000.0) ** (-a) / s_air

def pct_lel_from_ratio(r, **kw):
    return 100.0 * ppm_from_ratio(r, **kw) / LEL_PPM

if __name__ == "__main__":
    for name, r in [("clean air", 1.0), ("Dec10 tank-change/smoke dip", 0.85),
                    ("0377 current trip", 0.55)]:
        print(f"{name:28s} r={r:.2f}  ~{ppm_from_ratio(r):7.0f} ppm  {pct_lel_from_ratio(r):5.2f} %LEL (nominal)")
    for label, ppm in [("warn 10%LEL", 2100), ("alarm 25%LEL", 5250)]:
        print(f"{label:28s} {ppm} ppm -> r={ratio_from_ppm(ppm):.3f}")
    # sanity: clean air must read ~0 ppm propane
    assert ppm_from_ratio(1.0) < 100
    assert abs(ratio_from_ppm(ppm_from_ratio(0.55)) - 0.55) < 1e-9
    print("round-trip OK")
