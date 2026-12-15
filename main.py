from pathlib import Path

TEXT = """1 FACE Laras,34,Indonesian: oval face,square jaw;eyes 32mm apart,#3B2416,left squint;straight brows;broad flat nose;full lower lip,chin cleft;tan skin #B07A4F,pores,3mm mole L cheekbone,scar R brow;wavy hair #171310,center part,widow's peak.
2 STYLE 35mm film,ISO400 grain,palette #B07A4F/#171310/#E8DCC8/#5A6B4F/#8C3B2E,contrast1.25.
3 LIGHT key45degL,15deg up,5200K;fill3800K,key:fill4:1;rim6500K R-rear;shadow R,catchlight10o'clock.
4 TEMPLATE [FACE][STYLE][LIGHT]verbatim+[SCENE=dawn market][POSE=chin level][WARDROBE=rust#8C3B2E][CAMERA=85mm f/2.8];slots only.Neg:no new mole,blue eyes,plastic,extra fingers.
5 SCENES same mole/squint+45deg5200K:A dawn market,basket;B rainy workshop,fixing radio;C rooftop dusk,watering plants.
6 CHECK reject if:mole/squint/cleft gone>ref0.75>0.85;shadow L/Kelvin off>relight,same seed;hex outside palette>remap;eyes/hands wrong>inpaint;no grain>add ISO400.
7 REUSE swap FACE only,keep STYLE/LIGHT;seed4217,ref0.75,steps30,CFG6.5."""

def main():
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        out = Path(__file__).parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    print(len(TEXT))

if __name__ == "__main__":
    main()
