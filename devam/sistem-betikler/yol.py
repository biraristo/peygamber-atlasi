"""Betiklerin ortak yolları. Hepsi bu dosyanın yerinden bulunur, elle yol yazılmaz."""
from pathlib import Path
IS = Path(__file__).resolve().parent
KOK = IS.parent.parent
VERI = f"{KOK}/sistem/veri/"
HAM = f"{KOK}/ham-metin/"          # indirilen metinler; git görmez
TUM = HAM + "tum/"
Path(TUM).mkdir(parents=True, exist_ok=True)
