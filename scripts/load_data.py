"""Load the CSV files and build the social network used by Leeson et al. (2024).

The network is undirected. Its nodes are persons and the legal entities linked to persons; its edges are the
person-person and person-company rows of relationships.csv (the connections shown on person profile pages).
Company-company rows are left out: they appeared only on company pages, which the study did not use.
"""
from pathlib import Path

import networkx as nx
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"


def read(name):
    return pd.read_csv(DATA / f"{name}.csv", encoding="utf-8-sig", low_memory=False)


def load():
    return dict(persons=read("persons"), companies=read("companies"), relationships=read("relationships"),
                art_objects=read("art_objects"), art_owners=read("art_owners"))


def node(kind, xid):
    """Node key: 'p123' for person 123, 'c274' for company 274."""
    return f"{kind[0]}{int(xid)}"


def build_graph(d=None):
    d = d or load()
    p = d["persons"].set_index("person_id")
    c = d["companies"].set_index("company_id")
    r = d["relationships"]
    r = r[~((r.source_type == "company") & (r.target_type == "company"))].fillna({"source_role_en": "",
                                                                                   "target_role_en": ""})
    owners = d["art_owners"]
    n_art = owners[owners.owner_type == "person"].dropna(subset=["owner_id"]).groupby("owner_id").object_id.nunique()

    g = nx.Graph()
    for x in r.itertuples():
        a, b = node(x.source_type, x.source_id), node(x.target_type, x.target_id)
        if g.has_edge(a, b):      # the same pair may be stored in both directions
            g[a][b]["rows"] += 1
            continue
        g.add_edge(a, b, rows=1, source_role=x.source_role_en, target_role=x.target_role_en)
    for n in g.nodes:
        xid = int(n[1:])
        if n[0] == "p":
            row = p.loc[xid]
            g.nodes[n].update(kind="person", label=row.name_en, status=int(row.status),
                              sanctioned=int(row.sanctioned), n_artworks=int(n_art.get(xid, 0)))
        else:
            row = c.loc[xid]
            g.nodes[n].update(kind="company", label=row.name_en, status=int(row.status),
                              sanctioned=int(row.sanctioned), n_artworks=0)
    return g


def largest_component(g):
    return g.subgraph(max(nx.connected_components(g), key=len)).copy()
