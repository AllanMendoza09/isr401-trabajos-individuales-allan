"""Valida los datos reales de TA-IND-02 y reproduce Kano, votación y Spearman.

Solo usa módulos de la biblioteca estándar. Ejecución desde TA-IND-02:
    python datos/calcular_resultados.py
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
RESULTS = BASE / "calculos"
TABLES = ROOT / "tablas"
IDS = [f"RF-{i:02d}" for i in range(1, 13)] + [f"RNF-{i:02d}" for i in range(1, 9)]
CATEGORIES = ("Must", "Should", "Could", "Won't")
LABELS = (
    "Me gusta", "Es algo que espero", "Me resulta indiferente",
    "Puedo tolerarlo", "No me gusta",
)
KANO_GRID = (
    ("Q", "A", "A", "A", "O"),
    ("R", "I", "I", "I", "M"),
    ("R", "I", "I", "I", "M"),
    ("R", "I", "I", "I", "M"),
    ("R", "R", "R", "R", "Q"),
)


def read_rows(name):
    with (BASE / name).open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_rows(name, headers, rows):
    RESULTS.mkdir(parents=True, exist_ok=True)
    with (RESULTS / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(rows)


def ranks_desc(values):
    """Rangos medios descendentes; los valores iguales comparten rango."""
    order = sorted(range(len(values)), key=lambda i: (-values[i], i))
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i + 1
        while j < len(order) and values[order[j]] == values[order[i]]:
            j += 1
        rank = ((i + 1) + j) / 2
        for at in order[i:j]:
            ranks[at] = rank
        i = j
    return ranks


def pearson(x, y):
    assert len(x) == len(y) and len(x) > 1
    mean_x, mean_y = sum(x)/len(x), sum(y)/len(y)
    sx = [v - mean_x for v in x]
    sy = [v - mean_y for v in y]
    ax, ay = sum(v*v for v in sx), sum(v*v for v in sy)
    if ax == 0 or ay == 0:
        return None  # Sin variación no existe correlación de rangos.
    return sum(a*b for a,b in zip(sx,sy)) / math.sqrt(ax*ay)


def normalized_answer(raw):
    value = raw.strip().rstrip(".").strip()
    if value not in LABELS:
        raise ValueError(f"Respuesta Kano fuera de escala: {raw!r}")
    return LABELS.index(value)


def tex_safe(s):
    return str(s).replace("&", r"\&").replace("%", r"\%")


def main():
    req = read_rows("requisitos.csv")
    moscow = read_rows("moscow.csv")
    kano_spec = read_rows("kano_instrumento.csv")
    kano_rows = read_rows("kano_respuestas.csv")
    votes = read_rows("votacion.csv")
    assert len(req) == len(moscow) == 20
    assert {r["id"] for r in req} == {r["id"] for r in moscow} == set(IDS)
    assert len(kano_spec) == 8 and len({x["caracteristica_id"] for x in kano_spec}) == 8
    assert {k["requisito_id"] for k in kano_spec} <= set(IDS)
    mos = {r["id"]:r for r in moscow}
    assert all(mos[i]["categoria"] in CATEGORIES for i in IDS)
    effort = {i:int(mos[i]["esfuerzo"]) for i in IDS}
    assert all(v > 0 for v in effort.values())
    total_effort = sum(effort.values())
    must_effort = sum(effort[i] for i in IDS if mos[i]["categoria"] == "Must")
    assert must_effort * 100 <= total_effort * 60

    kano_seen = set()
    by_feature = defaultdict(Counter)
    kano_detail = []
    for r in kano_rows:
        key = (r["participante_id"], r["caracteristica_id"])
        assert key not in kano_seen, f"Respuesta Kano duplicada: {key}"
        kano_seen.add(key)
        cat = KANO_GRID[normalized_answer(r["funcional"])][normalized_answer(r["disfuncional"])]
        by_feature[r["caracteristica_id"]][cat] += 1
        kano_detail.append((r["participante_id"], r["caracteristica_id"],
                            r["funcional"], r["disfuncional"], cat))
    participants_k = [f"P{i:02d}" for i in range(1,6)]
    feature_ids = [f"K{i:02d}" for i in range(1,9)]
    assert kano_seen == {(p,k) for p in participants_k for k in feature_ids}
    assert len(kano_detail) == 40
    summary_kano = {}
    kano_summary_rows = []
    for k in feature_ids:
        ct = by_feature[k]
        max_count = max(ct.values())
        modes = [cat for cat in ("A","O","M","I","R","Q") if ct[cat] == max_count]
        summary_kano[k] = "/".join(modes)
        kano_summary_rows.append((k, next(x["requisito_id"] for x in kano_spec if x["caracteristica_id"] == k),
                                  *[ct[c] for c in ("A","O","M","I","R","Q")],
                                  "/".join(modes)))

    points = defaultdict(int)
    voter_totals = Counter()
    vote_keys = set()
    for r in votes:
        key = (r["participante_id"],r["requisito_id"])
        assert key not in vote_keys and r["requisito_id"] in IDS, f"Voto duplicado o ID ajeno: {key}"
        vote_keys.add(key)
        assert r["puntos"].isdigit(), f"Puntuación no entera: {r}"
        n = int(r["puntos"])
        assert n >= 0
        points[r["requisito_id"]] += n
        voter_totals[r["participante_id"]] += n
    voter_ids = ["P06","P07","P08"]
    assert vote_keys == {(p,i) for p in voter_ids for i in IDS}
    assert all(voter_totals[p] == 100 for p in voter_ids)
    assert sum(points.values()) == 300

    mos_values = [3-CATEGORIES.index(mos[i]["categoria"]) for i in IDS]
    vote_values = [points[i] for i in IDS]
    mos_ranks = ranks_desc(mos_values)
    vote_ranks = ranks_desc(vote_values)
    rho = pearson(mos_ranks,vote_ranks)
    assert rho is not None
    difference = [mos_ranks[i]-vote_ranks[i] for i in range(20)]
    comparison = [(item,mos[item]["categoria"],effort[item],points[item],
                   mos_ranks[j],vote_ranks[j],difference[j],abs(difference[j]))
                  for j,item in enumerate(IDS)]
    comparison.sort(key=lambda r:(-r[7],r[0]))

    write_rows("kano_pares_clasificadas.csv",("participante_id","caracteristica_id","funcional","disfuncional","categoria"),kano_detail)
    write_rows("kano_frecuencias.csv",("caracteristica_id","requisito_id","A","O","M","I","R","Q","predominante"),kano_summary_rows)
    write_rows("votacion_agregada.csv",("id","votos","rango_medio"),[(i,points[i],f"{vote_ranks[j]:.1f}") for j,i in enumerate(IDS)])
    write_rows("comparacion_rangos.csv",("id","moscow","esfuerzo","votos","rango_moscow","rango_votos","diferencia","diferencia_absoluta"),
               [(i,c,e,v,f"{rm:.1f}",f"{rv:.1f}",f"{d:.1f}",f"{ad:.1f}") for i,c,e,v,rm,rv,d,ad in comparison])
    RESULTS.mkdir(parents=True, exist_ok=True)
    data = {"registros_kano":len(kano_rows),"participantes_kano":5,"registros_votacion":len(votes),
            "votantes":3,"puntos_totales_votacion":sum(points.values()),
            "esfuerzo_total":total_effort,"esfuerzo_must":must_effort,
            "porcentaje_must":round(must_effort/total_effort*100,6),"spearman":round(rho,9),
            "rangos":"medios descendentes", "empates":"se conservan", "kano_moda":summary_kano}
    (RESULTS/"resumen.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

    TABLES.mkdir(exist_ok=True)
    # Tablas generadas desde los CSV de entrada: jamás corregir manualmente los resultados.
    with (TABLES/"tabla_comparacion.tex").open("w",encoding="utf-8") as out:
        out.write(r"\begin{longtable}{@{}lcrrrrr@{}}"+"\n")
        out.write(r"\caption{Discrepancias entre los rangos MoSCoW y de votación}\label{tab:discrepancias}\\"+"\n")
        out.write(r"\toprule ID & MoSCoW & Votos & $r_M$ & $r_V$ & $r_M-r_V$ & $|d|$\\\midrule"+"\n")
        out.write(r"\endfirsthead \toprule ID & MoSCoW & Votos & $r_M$ & $r_V$ & $r_M-r_V$ & $|d|$\\\midrule \endhead"+"\n")
        out.write(r"\bottomrule\endlastfoot"+"\n")
        for i,c,e,v,rm,rv,d,ad in comparison:
            out.write(f"{i} & {c} & {v} & {rm:.1f} & {rv:.1f} & {d:+.1f} & {ad:.1f}"+r" \\"+"\n")
        out.write(r"\end{longtable}"+"\n")
    with (TABLES/"tabla_kano.tex").open("w",encoding="utf-8") as out:
        out.write(r"\begin{table}[htbp]\centering\footnotesize"+"\n")
        out.write(r"\caption{Correspondencia de Kano, MoSCoW y votación}\label{tab:triangulacion}"+"\n")
        out.write(r"\begin{tabular}{@{}llcccrrrrrr@{}}"+"\n")
        out.write(r"\toprule K & ID & MoSCoW & Votos & Moda & A & O & M & I & R & Q\\\midrule"+"\n")
        for k,reqid,a,o,m,ii,r,q,mode in kano_summary_rows:
            out.write(f"{k} & {reqid} & {mos[reqid]['categoria']} & {points[reqid]} & {mode} & {a} & {o} & {m} & {ii} & {r} & {q}"+r" \\"+"\n")
        out.write(r"\bottomrule\end{tabular}\end{table}"+"\n")
    with (TABLES/"figura_rangos.tex").open("w",encoding="utf-8") as out:
        out.write(r"\begin{figure}[htbp]\centering"+"\n")
        out.write(r"\begin{tikzpicture}[x=0.32cm,y=0.24cm]"+"\n")
        out.write(r"\draw[->] (0,0) -- (21,0) node[right]{\scriptsize $r_M$};"+"\n")
        out.write(r"\draw[->] (0,0) -- (0,21) node[above]{\scriptsize $r_V$};"+"\n")
        out.write(r"\draw[dashed,gray] (0,0)--(20,20);"+"\n")
        for tick in (5,10,15,20):
            out.write(f"\\draw ({tick},0.3)--({tick},-0.3) node[below]{{\\tiny {tick}}};"+"\n")
            out.write(f"\\draw (0.3,{tick})--(-0.3,{tick}) node[left]{{\\tiny {tick}}};"+"\n")
        for j,item in enumerate(IDS):
            out.write(f"\\fill[blue!70!black] ({mos_ranks[j]:.2f},{vote_ranks[j]:.2f}) circle (1.65pt);"+"\n")
        out.write(r"\end{tikzpicture}"+"\n")
        out.write(r"\caption{Rangos medios de MoSCoW y votación de los veinte requisitos. La diagonal representa igualdad de rangos.}\label{fig:rangos}"+"\n")
        out.write(r"\end{figure}"+"\n")
    print(json.dumps(data,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
