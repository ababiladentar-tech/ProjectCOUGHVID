"""Menjalankan sel-sel kode DSP_Final.ipynb secara berurutan dengan batas waktu; ekstraksi dicicil lewat cache."""
import sys, json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.show = lambda *a, **k: plt.close("all")
nb = json.load(open(sys.argv[1], encoding="utf-8"))
g = {"display": print, "__name__": "__main__"}
budget = float(sys.argv[2])
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code":
        continue
    src = "".join(c["source"])
    exec(compile(src, f"cell{i}", "exec"), g)
    if "BATAS_WAKTU = None" in src:
        g["BATAS_WAKTU"] = budget
print("SELESAI SEMUA")
