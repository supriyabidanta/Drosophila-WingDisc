"""Pathway enrichment of the genes that change between iEC and control nuclei.

Run from this folder: python enrichment.py
Needs internet access, because g:Profiler is a web service.
"""
from pathlib import Path

import pandas as pd


def changed_genes(dge, group, max_padj=0.05, min_log2fc=1.0):
    """Genes significantly higher in ``group``, strongest evidence first.

    Each DGE table holds every gene twice, once per condition. Filter on
    ``group`` first, or genes that go up and down end up in the same list.
    """
    keep = (
        (dge["group"] == group)
        & (dge["pvals_adj"] < max_padj)
        & (dge["logfoldchanges"] > min_log2fc)
    )
    return dge[keep].sort_values("scores", ascending=False)["names"].tolist()


def main():
    from gprofiler import GProfiler

    out = Path("../output/CMG_merged/enrichment_by_direction")
    out.mkdir(parents=True, exist_ok=True)
    profiler = GProfiler(return_dataframe=True)
    for path in sorted(Path("dge_results").glob("DGE_*.csv")):
        # The fly gene "nan" (nanchung) must not be read as a missing value.
        dge = pd.read_csv(path, keep_default_na=False)
        dge["names"] = dge["names"].replace("", "nan")
        # Compare against the genes that were tested, not the whole genome.
        background = sorted(dge["names"].unique())
        for group in ("iEC", "Ctrl"):
            genes = changed_genes(dge, group)
            print(f"{path.stem}, higher in {group}: {len(genes)} genes")
            if not genes:
                continue
            result = profiler.profile(
                organism="dmelanogaster",
                query=genes,
                sources=["GO:BP", "KEGG", "REAC", "WP"],
                background=background,
                domain_scope="custom",
            )
            result.to_csv(out / f"{path.stem}_higher_in_{group}.csv", index=False)


if __name__ == "__main__":
    main()
