"""
Glitserinning sindirish ko'rsatkichi n(lambda, T) - hisoblash moduli.

Manba: "Chromatic dispersion and thermal coefficients of hygroscopic liquids:
5 glycols and glycerol", Scientific Data (2023), 2024-yildagi tuzatilgan koeffitsientlar bilan.
https://pmc.ncbi.nlm.nih.gov/articles/PMC10719242/

Model (lam - mikrometrda, T - Selsiyda):
  n^2(lam, 20C) = A + B_IR*lam^2/(lam^2 - C_IR) + B_UV*lam^2/(lam^2 - C_UV)
  dn/dT         = A_T + B_T/(lam - C_T)
  n(lam, T)     = n(lam, 20C) + dn/dT * (T - 20)

Aniqlik diapazoni: lam = 394..1071 nm, T = 1..45 C. Undan tashqarisi - ekstrapolyatsiya.
"""
from math import sqrt

A, B_IR, C_IR, B_UV, C_UV = 1.6062, 0.0622, 7.99, 0.53803, 0.0181
A_T, B_T, C_T = -2.395e-4, -6.2e-6, 0.18

LAM_MIN, LAM_MAX = 394.0, 1071.0   # nm
T_MIN, T_MAX = 1.0, 45.0           # C
T_REF = 20.0


def n20(lam_nm: float) -> float:
    """20 C dagi sindirish ko'rsatkichi (lam nm da)."""
    l = lam_nm / 1000.0
    l2 = l * l
    return sqrt(A + B_IR * l2 / (l2 - C_IR) + B_UV * l2 / (l2 - C_UV))


def dn_dT(lam_nm: float) -> float:
    """Haroratga bog'liq o'zgarish, 1/C."""
    l = lam_nm / 1000.0
    return A_T + B_T / (l - C_T)


def n(lam_nm: float, temp_c: float) -> float:
    return n20(lam_nm) + dn_dT(lam_nm) * (temp_c - T_REF)


def in_range(lam_nm: float, temp_c: float) -> bool:
    return LAM_MIN <= lam_nm <= LAM_MAX and T_MIN <= temp_c <= T_MAX
