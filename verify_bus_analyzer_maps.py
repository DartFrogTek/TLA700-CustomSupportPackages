"""Static consistency checks; run with Python 3 from repository root."""
from pathlib import Path
import re,csv
base=Path(__file__).resolve().parent
# Literal mapping, independent of generator's arithmetic, from Tek P6434 tables 5/6.
slots=dict(zip(range(7,39,2),['3_7','3_6','3_5','3_4','3_3','3_2','3_1','3_0','2_7','2_6','2_5','2_4','2_3','2_2','2_1','2_0']))
slots.update(zip(range(8,39,2),['1_7','1_6','1_5','1_4','1_3','1_2','1_1','1_0','0_7','0_6','0_5','0_4','0_3','0_2','0_1','0_0']))
for bus,count in [('ISA',88),('PCI',62)]:
    d=base/bus
    rows=list(csv.DictReader((d/'BusAnalyzer_Acquisition_Map.csv').open()))
    t=(d/(bus+'.tla')).read_text(encoding='ascii')
    h=(d/(bus+'.h')).read_text()
    assert t.count('{')==t.count('}')
    ch=re.findall(r'CjmChannel "([^"]+)" "\$([^$]+)\$"',t)
    assert len(ch)==count==len(rows)==len({a for a,b in ch})==len({b for a,b in ch})
    for r in rows:
        pin=int(r['amp_pin'][1:]); probe={'P0':'A','P1':'C','P2':'D'}[r['probe']]
        expected='CK0' if (probe,pin)==('A',5) else probe+slots[pin]
        assert r['TLA_file_id']==expected and (expected,r['logical_name']) in ch,r
    gr={}
    for name,ls in re.findall(r'CjmChannelGroup "UserGrp" "\$([^$]+)\$" \{.*?ClaGroupDefinition" "\$\$" = \{ "([^"]+)"',t,re.S):
        gr[name]=list(reversed(ls.split()))
    assert set().union(*map(set,gr.values()))=={name for _,name in ch}
    assert all(len(g)<=32 and len(g)==len(set(g)) for g in gr.values())
    for r in csv.DictReader((d/'BusAnalyzer_Decoder_Groups.csv').open()):
        assert gr[r['group']][int(r['bit_LSB0'])]==r['logical_name']
    masks=dict((name,int(val,16)) for name,val in re.findall(r'#define\s+(\w+)\s+(0x[0-9A-Fa-f]+)',h))
    if bus=='ISA':
        for g in ['ISA_Control','ISA_DMA','ISA_IRQ']:
            for i,n in enumerate(gr[g]): assert masks[n]==1<<i,(n,i)
        assert gr['ISA_Address']==['ISA_ADDR_%02d'%i for i in range(24)]
        assert gr['ISA_Data']==['ISA_DATA_%02d'%i for i in range(16)]
        assert 'ISA_IRQ2' not in [n for _,n in ch]
    else:
        for i,n in enumerate(gr['PCI']):
            if n.startswith('PCI_C_BE'): assert masks['PCI_C_BE'] & (1<<i)
            else: assert masks[n]==1<<i,(n,i)
        assert gr['PCIAD']==['PCI_AD%d'%i for i in range(32)]
        assert 'PCI_RESERVED' not in [n for _,n in ch]
    print(f'{bus}: {count} unique signals; AMP-to-TLA mapping, group membership and decoder masks PASS')
print('Static verification only; TLA load, vendor ABI and capture not tested.')
