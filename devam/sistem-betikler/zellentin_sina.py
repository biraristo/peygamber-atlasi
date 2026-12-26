"""İki karşılaştırmanın sayılarını üretir. Belge ve mucize, tek ve geniş bir motiftir."""
from karsilastir import PS, Y, yer, oku


def hesapla():
    satirlar = []
    motif = set()
    for dosya in ("sistem", "veri"):
        for r in oku("ayet_motifleri." + dosya + ".csv"):
            s, _, _, ad = PS[r["pasaj_id"]]
            if ad == "isa" and r["motif_id"] == "belge-mucize":
                motif.add((s, int(r["ayet"])))
    for donem in ("mekki", "medeni", "tartismali"):
        tum = {p for p, (s, _, _, _) in PS.items() if yer[s] == donem}
        grup = {p for p in tum if PS[p][3] in {"salih", "hud", "suayb"}}
        tek = lambda ps: len({Y[p] for p in ps})
        ayetler = sorted((s, a) for s, a in motif if yer[s] == donem)
        satirlar.append((donem, tek(grup), tek(tum), len(grup), len(tum), ayetler))
    return satirlar


if __name__ == "__main__":
    for d, g, t, gp, tp, a in hesapla():
        print(f"{d} | Hûd, Sâlih ve Şuayb | {g}/{t} ayrı yer, {gp}/{tp} bölüm")
        print("Îsâ | belge-mucize |", len(a), "ayet", " ".join(f"{s}:{i}" for s, i in a))
