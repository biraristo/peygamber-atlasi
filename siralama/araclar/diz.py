"""Kaynaklardan çıkarılmış ham sure dizileri. D: iniş sıralamaları, M: mushaf tertipleri."""
import json,os
_h=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ham_diziler.json'),encoding='utf8'))
D,M,KAH=_h['D'],_h['M'],_h['KAH']
BL={int(k):v for k,v in _h['BL'].items()}
def tek(l):
    """Tekrarları ayıklar: (ilk geçişler, mükerrerler)"""
    o=[];d=[]
    for x in l: (d if x in o else o).append(x)
    return o,d
