"""Recompute the network measures of Leeson et al. (2024) from the CSV files.

    python3 scripts/reproduce_paper.py

Prints the published values next to the recomputed ones and writes, into results/:
  centrality_lcc.csv   every node of the largest connected component with its four centralities
  top20_<measure>.csv  the top-20 tables (paper Tables 1-4)
  art_collectors.csv   art owners and their degree (paper Table 6)
  summary.csv          the comparison table printed below
Betweenness on ~3,400 nodes takes about a minute.
"""
import statistics as st
from pathlib import Path

import networkx as nx
import pandas as pd

from load_data import build_graph, largest_component, load

OUT = Path(__file__).resolve().parent.parent / "results"

# Values published in the paper (text, Tables 1-6), data collected on 12 February 2024.
PAPER = {
    "persons listed": 27788,
    "persons sanctioned": 10691,
    "War & Art objects": 1948,
    "nodes with connections": 7023,
    "LCC nodes": 3470,
    "LCC edges": 4745,
    "FSB: connected individuals": 257,
    "Central Bank: connected individuals": 25,
    "mean degree centrality (LCC)": 0.0008,
    "mean betweenness (LCC)": 0.0020,
    "max betweenness (LCC)": 0.6787,
    "second betweenness (LCC)": 0.2248,
    "mean closeness (LCC)": 0.1307,
    "max closeness (LCC)": 0.2301,
    "mean eigenvector (LCC)": 0.0035,
    "max eigenvector (LCC)": 0.7066,
    "clustering coefficient (LCC)": 0.4821,
    "mean degree, art owners": 7.6429,
    "mean degree, other persons": 2.8073,
    "artworks registered, Vekselberg": 272,
    "top-20 by degree: sanctioned": 9,
    "top-20 by betweenness: sanctioned": 17,
    "top-20 by closeness: sanctioned": 17,
    "top-5 by eigenvector: sanctioned": 5,
    "eigenvector ranks 6-258: share not sanctioned": 0.854,
}


def main():
    d = load()
    g = build_graph(d)
    lcc = largest_component(g)
    print(f"Network: {g.number_of_nodes():,} nodes, {g.number_of_edges():,} edges; "
          f"largest component {lcc.number_of_nodes():,} nodes, {lcc.number_of_edges():,} edges")

    m = {
        "degree": nx.degree_centrality(lcc),
        "eigenvector": nx.eigenvector_centrality(lcc, max_iter=1000),
        "betweenness": nx.betweenness_centrality(lcc),
        "closeness": nx.closeness_centrality(lcc),
    }
    OUT.mkdir(exist_ok=True)
    rows = [dict(node=n, kind=lcc.nodes[n]["kind"], id=int(n[1:]), name_en=lcc.nodes[n]["label"],
                 sanctioned=lcc.nodes[n]["sanctioned"], n_connections=lcc.degree(n), **{k: v[n] for k, v in m.items()})
            for n in lcc.nodes]
    cent = pd.DataFrame(rows).sort_values("n_connections", ascending=False)
    cent.to_csv(OUT / "centrality_lcc.csv", index=False, encoding="utf-8-sig")
    ranked = {}
    for k in m:
        ranked[k] = cent.sort_values([k, "id"], ascending=[False, True])   # ties in ascending ID, as in the paper
        top = ranked[k].head(20)
        top[["kind", "id", "name_en", "sanctioned", "n_connections", k]].to_csv(
            OUT / f"top20_{k}.csv", index=False, encoding="utf-8-sig")
        print(f"\nTop 10 by {k} (* = sanctioned)")
        for x in top.head(10).itertuples():
            print(f"  {getattr(x, k):.4f}  {x.name_en}{' *' if x.sanctioned else ''}")
    s12 = lambda df: int(df.sanctioned.sum())  # noqa: E731

    # art owners (persons) and their degree in the whole network
    own = d["art_owners"]
    own = own[own.owner_type == "person"].dropna(subset=["owner_id"])
    counts = own.groupby("owner_id").object_id.nunique()
    p = d["persons"].set_index("person_id")
    deg = dict(g.degree())
    coll = pd.DataFrame([dict(person_id=int(i), name_en=p.loc[int(i), "name_en"], artworks=int(n),
                              degree=deg.get(f"p{int(i)}", 0), in_network=f"p{int(i)}" in deg)
                         for i, n in counts.items()]).sort_values("artworks", ascending=False)
    coll.to_csv(OUT / "art_collectors.csv", index=False, encoding="utf-8-sig")
    collectors = {f"p{int(i)}" for i in counts.index}
    others = [v for n, v in deg.items() if n[0] == "p" and n not in collectors]
    vek = coll[coll.name_en.str.contains("VEKSELBERG", case=False)].artworks

    def org(name):
        hit = [n for n in g.nodes if g.nodes[n]["kind"] == "company" and name in g.nodes[n]["label"]]
        return g.degree(hit[0]) if hit else 0

    bet = sorted(m["betweenness"].values(), reverse=True)
    pers = d["persons"]
    ours = {
        "persons listed": len(pers),
        "persons sanctioned": int(pers.sanctioned.sum()),
        "War & Art objects": len(d["art_objects"]),
        "nodes with connections": g.number_of_nodes(),
        "LCC nodes": lcc.number_of_nodes(),
        "LCC edges": lcc.number_of_edges(),
        "FSB: connected individuals": org("Federal Security Service"),
        "Central Bank: connected individuals": org("Central Bank of the Russian Federation"),
        "mean degree centrality (LCC)": st.mean(m["degree"].values()),
        "mean betweenness (LCC)": st.mean(bet),
        "max betweenness (LCC)": bet[0],
        "second betweenness (LCC)": bet[1],
        "mean closeness (LCC)": st.mean(m["closeness"].values()),
        "max closeness (LCC)": max(m["closeness"].values()),
        "mean eigenvector (LCC)": st.mean(m["eigenvector"].values()),
        "max eigenvector (LCC)": max(m["eigenvector"].values()),
        "clustering coefficient (LCC)": nx.average_clustering(lcc),
        "mean degree, art owners": st.mean(coll[coll.in_network].degree),
        "mean degree, other persons": st.mean(others),
        "artworks registered, Vekselberg": int(vek.iloc[0]) if len(vek) else 0,
        "top-20 by degree: sanctioned": s12(ranked["degree"].head(20)),
        "top-20 by betweenness: sanctioned": s12(ranked["betweenness"].head(20)),
        "top-20 by closeness: sanctioned": s12(ranked["closeness"].head(20)),
        "top-5 by eigenvector: sanctioned": s12(ranked["eigenvector"].head(5)),
        "eigenvector ranks 6-258: share not sanctioned": 1 - ranked["eigenvector"].iloc[5:258].sanctioned.mean(),
    }
    summ = pd.DataFrame([dict(measure=k, paper=PAPER[k], this_dataset=round(ours[k], 4)) for k in PAPER])
    summ.to_csv(OUT / "summary.csv", index=False, encoding="utf-8-sig")
    print("\n" + summ.to_string(index=False))


if __name__ == "__main__":
    main()
