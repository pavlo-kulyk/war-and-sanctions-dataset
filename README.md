# WAR & SANCTIONS — persons, connections and artworks, 12 February 2024

**What this is.** The data of two public databases, as they stood on 12 February 2024: *War & Sanctions* (persons and legal entities sanctioned, or identified for sanctions, for supporting Russia's war against Ukraine, with their connections) and *War & Art* (artworks and cultural objects owned by sanctioned persons). The data are given in the form the public portals and their API showed them. Both portals ran from 2022 and were taken offline in March 2024.

**Author.** Pavlo Kulyk. The author designed the data model of the databases and the processes for collecting and updating the data. The databases were maintained as a voluntary initiative by a team of analysts led by the author while working at Ukraine's National Agency on Corruption Prevention (NACP).
**Version.** v2026.11, 30 November 2026 · DOI [10.5281/zenodo.24678571](https://doi.org/10.5281/zenodo.24678571) (resolves to the latest version)

## Why 12 February 2024

This is the date on which the data of the following study were collected; the dataset lets that study be repeated:

Leeson, M., Giovanelli, R., De Bernardin, M., & Traviglia, A. (2024). War, art, and sanctions: social network analysis on the NACP's databases of sanctioned Russian individuals and art collectors. *International Journal of Digital Humanities*, 6, 189–215. https://doi.org/10.1007/s42803-024-00089-y

It contains everything that study used — persons with their API v6 fields, connections with the type of each connection, the four legal entities linked to persons, and the War & Art objects — with the same internal IDs (person #1 is Abdulkhakim Gadzhiev, his connection #833 is Viktor Zolotov, as in the article). War & Art is given as of 14 February 2024: see [How the state of 12 February 2024 was established](#how-the-state-of-12-february-2024-was-established).

## What is in this repository

| File | What it is |
|---|---|
| `data/persons.csv` | 27,796 persons, one row each, 59 columns: names in three languages, position, reason for sanctions, categories, sanctions of 10 jurisdictions with dates and links, date and place of birth. |
| `data/companies.csv` | 11,834 legal entities, 55 columns: names, registration numbers, address, reason, sanctions of 10 jurisdictions. |
| `data/relationships.csv` | 13,326 connections (person–person, person–company, company–company) with the role of each side, in English and Ukrainian. |
| `data/art_objects.csv` | 1,948 War & Art objects: title, original title, artist, year, type, status, dimensions, materials, location, description. |
| `data/art_owners.csv` | 1,951 ownership rows: owner, purchase year, price, seller, buyer's representative. |
| `data/art_sources.csv` | 2,998 links to the published sources for the objects. |
| `data/person_categories.csv`, `data/person_subcategories.csv` | Lookup tables for the category columns of `persons.csv`. |
| `war_and_sanctions_2024-02-12.xlsx` | All of the above as one Excel workbook, one sheet per file. |
| `network.gexf` | The social network used in the study (7,033 nodes, 10,024 edges), for Gephi. |
| `results/` | Output of `reproduce_paper.py`: centralities of every node of the largest component, top-20 tables, art owners, and the comparison with the article. |
| `scripts/` | Python scripts that rebuild `network.gexf`, the workbook and `results/` from the CSV files. |
| `LICENSE`, `LICENSE-CODE`, `CITATION.cff` | Licences and citation metadata. |

The CSV files are UTF-8 with BOM (they open directly in Excel), comma-separated, with a header row. Text fields may contain line breaks inside quotes.

## What is not in the dataset, and why

- **Records that were not public.** Persons with internal status 0 or 4 and legal entities with status 0 (errors, duplicates, records withdrawn from the portal's lists) were not listed on the portal or returned by the API, and they are not published here. Connections and art ownership rows that point to such records are left out or shown without a name.
- **No photographs and no links to photographs** of persons, companies or objects.
- **No personal identifiers or contact details of persons**: the taxpayer-number, passport, home-address, phone, e-mail and social-network fields are left out, although some of them were in the API. Registration numbers that appear inside position or reason texts (mostly of companies) are kept as published.
- **No internal working fields** (analysts' comments, verification flags, import metadata).
- **No reports sent in by the public** (reports of sanctions violations, reports of connections, messages to War & Art); they contain the senders' personal data.
- **No stolen cultural heritage.** War & Art also listed objects looted from Ukrainian museums and sites. They were not used in the study and are not part of this release.
- Other sections of the portal (boycott of companies, components in Russian weapons, sport, and so on) are not included.

## Headline numbers to check your copy against

Persons 27,796: under sanctions (status 1) 10,743 · identified for sanctions (status 2) 16,581 · related persons (status 3) 472. Persons sanctioned by at least one of the 10 jurisdictions (`sanctioned` = 1) 10,658; by Ukraine 9,831, by Canada 2,012, by the USA 1,792, by the UK 1,763, by the EU 1,724, by Switzerland 1,625. Legal entities 11,834 (8,101 under sanctions). Connections 13,326, of which person–person 12,958; 257 persons are linked to the FSB. War & Art: 1,948 objects, 18 owners; the largest registered collections are those of Petr Aven (369 objects), Roman Abramovich (364), Vagit Alekperov (355), Viatcheslav Kantor (301) and Viktor Vekselberg (272).

## Reproducing the study

You need Python 3.10 or newer and the libraries in `scripts/requirements.txt` (pandas, networkx, openpyxl). From this folder:

```bash
python3 scripts/reproduce_paper.py
```

```bash
python3 scripts/build_files.py
```

The first script prints the top persons by each centrality and writes `results/`; the second rebuilds `network.gexf` and the Excel workbook.

**The network** (as in the study): undirected; nodes are persons and the legal entities connected to persons; edges are the person–person and person–company rows of `relationships.csv`, which are the connections that were shown on person profile pages. The 78 company–company rows are left out, because the study collected person pages only. A pair stored in both directions counts as one edge. Centralities are computed on the largest connected component with NetworkX defaults.

**What `results/summary.csv` shows** — the article's values against the values recomputed from this dataset:

| Measure | Article | This dataset |
|---|---|---|
| Persons | 27,788 | 27,796 |
| Persons sanctioned by at least one jurisdiction | 10,691 | 10,658 |
| War & Art objects | 1,948 | 1,948 |
| Nodes with connections | 7,023 | 7,033 |
| Largest component: nodes / edges | 3,470 / 4,745 | 3,444 / 4,668 |
| Persons connected to the FSB / to the Central Bank | 257 / 25 | 257 / 25 |
| Mean degree centrality | 0.0008 | 0.0008 |
| Betweenness: mean / maximum (Putin) / second (Mishustin) | 0.0020 / 0.6787 / 0.2248 | 0.0020 / 0.6663 / 0.2213 |
| Closeness: mean / maximum (Putin) | 0.1307 / 0.2301 | 0.1314 / 0.2311 |
| Eigenvector: mean / maximum (FSB) | 0.0035 / 0.7066 | 0.0035 / 0.7065 |
| Clustering coefficient | 0.4821 | 0.1558 |
| Mean degree: art owners / other persons | 7.6429 / 2.8073 | 6.9375 / 2.8015 |
| Objects registered to Viktor Vekselberg | 272 | 272 |
| Sanctioned among the top 20 by degree / betweenness / closeness | 9 / 17 / 17 | 11 / 18 / 17 |
| Sanctioned among the top 5 by eigenvector | 5 | 5 |
| Not sanctioned among ranks 6–258 by eigenvector | 85.4% | 85.4% |

The top of every ranking is the same as in the article's Tables 1–4: by degree the FSB, then Egorov, Shaskolsky and Artyukhin; by eigenvector the FSB, then Bortnikov, Ivanov, Korolev and Gavrilov; by betweenness Putin, Mishustin, Medvedev, Chuychenko and Egorov; by closeness Putin, Gutsan, Abramchenko and Golikova.

**What is not reproduced.** The clustering coefficient: NetworkX's average clustering on the same component gives 0.156, and the article does not say how 0.4821 was obtained. The size of the network differs slightly (largest component 3,444 nodes against 3,470). The mean degree of art owners depends on which owners are counted; `results/art_collectors.csv` lists all 18 with their degree.

## How the state of 12 February 2024 was established

The portal's database has no creation or change dates for persons, companies or connections. The state of 12 February 2024 was reconstructed from the last database dump (spring 2024) and checked against copies of the portal kept by the Internet Archive (Wayback Machine).

**Persons and legal entities that existed.** Profiles of persons with IDs up to 28,302 and of legal entities with IDs up to 12,163 were captured by the Wayback Machine by 1 January 2024; the first captures of higher IDs date from March 2024. Only records up to these IDs are included.

**Sanctions in force.** For each jurisdiction, a sanction is included if it was dated on or before 12 February 2024 (or undated); where the portal later overwrote the date, an earlier entry in the portal's own history of sanctions acts is used. Persons and entities whose every sanction came after 12 February 2024 are given status 2 (identified for sanctions), the status they had then. The portal's home page showed, for each jurisdiction, how many persons and legal entities were under its sanctions; the captures of 9 and 13 February 2024 are identical, and the dataset reproduces them closely:

| Under sanctions (status 1) | UA | EU | UK | USA | Canada | Switzerland | Australia | Japan |
|---|---|---|---|---|---|---|---|---|
| Persons, home page 13 Feb 2024 | 9,819 | 1,735 | 1,761 | 1,792 | 2,020 | 1,635 | 1,127 | 1,056 |
| Persons, this dataset | 9,815 | 1,723 | 1,760 | 1,785 | 2,012 | 1,625 | 1,126 | 1,055 |
| Legal entities, home page 13 Feb 2024 | 6,204 | 717 | 303 | 2,614 | 567 | 768 | 190 | 600 |
| Legal entities, this dataset | 6,200 | 718 | 303 | 2,608 | 567 | 714 | 190 | 600 |

The small shortfalls are sanctions that were lifted between February and the dump, or whose earlier date was not kept.

**Connections.** 434 person profiles were captured by the Wayback Machine between 15 December 2023 and 12 February 2024. All those captured from 1 January 2024 onwards show exactly the connections of the dump; of those captured on 31 December 2023 or earlier, eight show 18 connections fewer, added in the following weeks (one of them links the FSB to its chairman Bortnikov, a link the article reports). No connection disappeared. The connections are therefore given as in the dump.

**War & Art.** The War & Art home page counted 1,671 objects on 6 February 2024 — exactly the objects with `date_added` on or before that day — and 1,948 on 22 March 2024. The 1,948th object was entered on 14 February 2024. Since the article reports 1,948 objects, its War & Art data were collected on or after 14 February 2024, and this dataset gives War & Art as of that day: all 1,948 objects, 47 of them entered on 13 or 14 February.

## How to check a number yourself

```python
import pandas as pd
p = pd.read_csv("data/persons.csv", encoding="utf-8-sig", low_memory=False)
r = pd.read_csv("data/relationships.csv", encoding="utf-8-sig")
len(p), (p.status == 1).sum(), p.sanctioned.sum()              # 27796, 10743, 10658
(p.sanctions_ua == 1).sum()                                     # 9831
r[(r.target_type == "company") & (r.target_id == 274)].shape[0]  # 257 persons linked to the FSB
```

In Excel: in the `relationships` sheet, filter `target_id` = 274 and `target_type` = company to list the FSB's 257 connections.

## Things to know before analysing

- **Status is not guilt.** Status 1 means that at least one jurisdiction, or the portal's own analysts, listed the person as sanctioned; status 2 means the portal's analysts recommended sanctions; status 3 marks relatives and associates who were shown only because of their connection. A record here is not a finding of wrongdoing.
- **Sanctions are as of 12 February 2024.** `sanctioned` = 1 if any of the 10 flags is set; `n_jurisdictions` counts them. 113 status-1 persons have no flag set (their listing rested on the portal's own assessment or on a jurisdiction not among the 10).
- **Direction of a connection.** Read a row of `relationships.csv` as: *source* is the `source_role` of *target*, and *target* is the `target_role` of *source*. Row (1878, “daughter”, 620, “father”) means person 1878 is the daughter of person 620. Some connections are stored in both directions; 28 rows have no role.
- **Roles in English.** The portal stored roles in Ukrainian and translated the common ones when it rendered a page. `*_role_en` uses those translations; about 90 rare or misspelt roles were translated for this release. `*_role_uk` keeps the original wording.
- **Positions.** `position_*` is the job title as shown on the profile page (several titles are joined with a space).
- **Dates of birth and death** are text as entered (usually DD.MM.YYYY, sometimes a year only).
- **Company categories.** `companies.category_id` is the portal's internal category number; its list of names was not preserved.
- **Art objects.** `status_en` is the War & Art status of the object (1,507 objects are “Sanctioned asset”; the rest have none). `date_added` is the date the record was entered (20 June 2023 – 14 February 2024). Prices are in US dollars as published (`price_usd`); `price_original` and `currency_original` are filled where the price was published in another currency. Nine ownership rows have no owner: the purchase is documented but the buyer is not identified.
- **Two owner sources.** `art_owners.csv` merges the portal's ownership table with the owner stored on the object itself, exactly as the object page showed it. `main_owner` = 1 marks the current or principal owner.
- `top_50` = 1 marks the 50 persons the portal featured as its priority list.

## Data dictionary

### persons.csv

| Column | Filled rows | Meaning |
|---|---|---|
| `person_id` | 27,796 | Internal ID used by the portal and its API (the IDs cited in the article). |
| `status`, `status_label` | 27,796 | 1 under sanctions · 2 identified for application of sanctions · 3 related person. |
| `name_en`, `name_uk`, `name_ru` | 27,796 | Full name in English, Ukrainian, Russian. |
| `country` | 18,179 | Citizenship, ISO 3166-1 alpha-3. |
| `position_en`, `position_uk`, `position_ru` | 24,125 | Position or description as shown on the profile. |
| `reasoning_en`, `reasoning_uk`, `reasoning_ru` | 26,345 (en) | Reason for imposing (or recommending) sanctions. |
| `category_id`, `category_en` | 23,221 | Category (see `person_categories.csv`). |
| `subcategory_1_id` … `subcategory_3_en` | 22,174 / 1,398 / 271 | Subcategories at three levels (see `person_subcategories.csv`). |
| `sanctioned` | 27,796 | 1 if sanctioned by at least one of the 10 jurisdictions below. |
| `n_jurisdictions` | 27,796 | Number of the 10 jurisdictions that had imposed sanctions. |
| `sanctions_eu`, `_gb`, `_us`, `_ca`, `_ch`, `_au`, `_jp`, `_pl`, `_ua`, `_nz` | 27,796 | 1 if sanctions had been imposed by the EU, United Kingdom, USA, Canada, Switzerland, Australia, Japan, Poland, Ukraine, New Zealand. |
| `sanctions_*_date` | varies | Date sanctions were imposed by that jurisdiction (YYYY-MM-DD). |
| `url_*` | varies | Link to the official act of that jurisdiction. |
| `top_50` | 27,796 | 1 for the portal's top-50 list. |
| `date_bd`, `date_dead` | 24,813 / 48 | Date of birth, date of death (text). |
| `city_bd_en`, `city_bd_uk`, `city_bd_ru` | 20,207 (en) | Place of birth. |

### companies.csv

| Column | Filled rows | Meaning |
|---|---|---|
| `company_id` | 11,834 | Internal ID. |
| `status`, `status_label` | 11,834 | 1 under sanctions · 2 identified for application of sanctions · 3 related legal entity. |
| `name_en`, `name_uk`, `name_ru` | 11,834 | Name. |
| `country` | 11,590 | Country of registration, ISO 3166-1 alpha-3. |
| `category_id` | 7,953 | Internal category number (names not preserved). |
| `subcategory_1_id` … `subcategory_3_en` | 4,011 / 371 / 6 | Subcategories. |
| `ogrn`, `inn` | 11,508 / 10,995 | Russian state registration number and taxpayer number. |
| `reasoning_en`, `reasoning_uk`, `reasoning_ru` | 10,228 (en) | Reason for sanctions. |
| `address_en`, `address_uk`, `address_ru` | 11,744 | Registered address. |
| `sanctioned`, `n_jurisdictions`, `sanctions_*`, `sanctions_*_date`, `url_*` | | As in `persons.csv`. |
| `opensanctions_url` | 1,251 | Link to the entity's page on OpenSanctions. |

### relationships.csv

| Column | Filled rows | Meaning |
|---|---|---|
| `relation_id` | 13,326 | Internal ID of the connection. |
| `source_type`, `source_id` | 13,326 | `person` or `company`, and its ID. |
| `source_role_en`, `source_role_uk` | 13,298 | What the source is to the target (e.g. “daughter”). |
| `target_type`, `target_id` | 13,326 | `person` or `company`, and its ID. |
| `target_role_en`, `target_role_uk` | 13,298 | What the target is to the source (e.g. “father”). |

### art_objects.csv

| Column | Filled rows | Meaning |
|---|---|---|
| `object_id` | 1,948 | Internal ID (the number in the object's War & Art address). |
| `title_en`, `title_uk`, `title_ru` | 1,948 | Title. |
| `title_original` | 126 | Original title, where the object was known by another name. |
| `artist_en`, `artist_uk`, `artist_ru` | 1,491 (en) | Artist or maker. |
| `year` | 1,516 | Year or period of creation (text). |
| `type_id`, `type_en`, `type_uk` | 1,948 | Object type (Painting, Sculpture, Numismatics …). |
| `status_id`, `status_en` | 1,507 | War & Art status. |
| `dimensions_en`, `dimensions_uk` | 33 | Dimensions. |
| `materials_en`, `materials_uk` | 680 | Materials or technique. |
| `location_en`, `location_uk` | 625 | Where the object is kept, as published. |
| `description_en`, `description_uk`, `description_ru` | 130 (en) | Description. |
| `info_url`, `wikipedia_url` | 168 / 141 | Reference page about the object. |
| `date_added`, `date_updated` | 1,948 / 1,140 | Date the record was entered / last updated. |

### art_owners.csv

| Column | Filled rows | Meaning |
|---|---|---|
| `object_id` | 1,951 | Object (`art_objects.object_id`). |
| `owner_type`, `owner_id` | 1,942 | `person` or `company`, and its ID in `persons.csv` / `companies.csv`. |
| `owner_name_en`, `owner_name_uk` | 1,942 | Owner's name. |
| `main_owner` | 1,951 | 1 = principal / current owner. |
| `year_bought` | 323 | Year of purchase. |
| `price_usd` | 246 | Purchase price, US dollars. |
| `price_original`, `currency_original` | 5 | Price in the original currency. |
| `seller` | 289 | Seller (auction house, gallery, dealer). |
| `buyer_representative` | 2 | Person who bought on the owner's behalf. |

### art_sources.csv

| Column | Meaning |
|---|---|
| `object_id` | Object. |
| `url` | Published source (news report, auction record, investigation) about the object or its acquisition. |

## Licence

- Data (`data/`, `war_and_sanctions_2024-02-12.xlsx`, `network.gexf`, `results/`): [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0).
- Code (`scripts/`): [MIT](LICENSE-CODE).

The records were compiled from open sources (official sanctions acts, registers, media and investigations); the sources cited for each record are part of the data.

## Use of AI tools

The export, the reconstruction of the state of 12 February 2024, the scripts in `scripts/` and this documentation were made with the help of an AI coding assistant (Claude, Anthropic). No AI tool was used to compile or classify the records: they were researched and entered by the portal's analysts in 2022–2024. The translations of about 90 rare connection roles into English were made for this release. The author checked the scripts and their output against the data and is responsible for the dataset.

## How to cite

Kulyk, P. (2026). *WAR & SANCTIONS: persons, connections and artworks of the War & Sanctions and War & Art databases, 12 February 2024* (v2026.11) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24678571

This DOI always resolves to the latest version. Each version also has a DOI of its own, listed below; cite that one if you need the exact files you used.

If you reproduce or extend the network analysis, please also cite Leeson et al. (2024), above.

Machine-readable metadata is in `CITATION.cff`.

## Versions

| Version | Date | DOI | Changes |
|---|---|---|---|
| v2026.11 | 30 November 2026 | [10.5281/zenodo.24678572](https://doi.org/10.5281/zenodo.24678572) | First public release. |
