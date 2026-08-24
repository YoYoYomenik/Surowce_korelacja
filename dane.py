import numpy as np
import pandas as pd
import yfinance as yf

#zloto = yf.download("GC=F", start = "2000-01-01", end="2026-01-01")
#print(zloto.head(5))
#print(zloto.info())

surowce = {

    # METALE
    "Zloto": "GC=F",
    "Srebro": "SI=F",
    "Miedz": "HG=F",
    "Aluminium": "ALI=F",
    "Platyna": "PL=F",
    "Pallad": "PA=F",

    # ENERGIA
    "Ropa_WTI": "CL=F",
    "Ropa_Brent": "BZ=F",
    "Gaz_ziemny": "NG=F",

    # ZBOZA
    "Kukurydza": "ZC=F",
    "Pszenica_Chicago": "ZW=F",
    "Ryz": "ZR=F",

    # SOJA
    "Soja": "ZS=F",
    "Olej_sojowy": "ZL=F",

    # SOFT COMMODITIES
    "Kakao": "CC=F",
    "Kawa": "KC=F",
    "Cukier": "SB=F",
    "Bawelna": "CT=F",
    "Sok_pomaranczowy": "OJ=F",

    # ZWIERZETA
    "Bydlo": "LE=F",
    "Trzoda_chlewna": "HE=F"
}

tickery = list(surowce.values())
tytuly=list(surowce.keys())
dane=yf.download(tickery, start="2001-01-01", end="2026-01-01")

nazwy = {val: k for k, val in surowce.items()}

dane=dane.rename(columns=nazwy)
print(dane.head(5))
print(dane.info())

dane_otwarcia=dane["Open"]
print(dane_otwarcia.head(5))

dane.to_csv("surowce_wszystkie.csv")
dane_otwarcia.to_csv("surowce_otwarcia.csv")