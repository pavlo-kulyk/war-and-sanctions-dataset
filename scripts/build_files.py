"""Build the derived files from the CSVs: the Gephi network and the Excel workbook.

    python3 scripts/build_files.py

network.gexf               the network of load_data.build_graph() for Gephi (node and edge attributes included)
war_and_sanctions_2024-02-12.xlsx  every CSV of data/ as one sheet
"""
from pathlib import Path

import networkx as nx
import pandas as pd

from load_data import DATA, build_graph

ROOT = Path(__file__).resolve().parent.parent
SHEETS = ["persons", "companies", "relationships", "art_objects", "art_owners", "art_sources",
          "person_categories", "person_subcategories"]


def main():
    g = build_graph()
    nx.write_gexf(g, ROOT / "network.gexf")
    print(f"network.gexf: {g.number_of_nodes():,} nodes, {g.number_of_edges():,} edges")

    with pd.ExcelWriter(ROOT / "war_and_sanctions_2024-02-12.xlsx", engine="openpyxl") as xw:
        for s in SHEETS:
            df = pd.read_csv(DATA / f"{s}.csv", encoding="utf-8-sig", dtype=str, keep_default_na=False)
            df.to_excel(xw, sheet_name=s, index=False)
            print(f"  sheet {s}: {len(df):,} rows")
    print("war_and_sanctions_2024-02-12.xlsx written")


if __name__ == "__main__":
    main()
