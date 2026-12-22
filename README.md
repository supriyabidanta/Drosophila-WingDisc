# Single-nucleus RNA-seq of the Drosophila wing disc: iEC vs control

This project compares wing discs containing induced endocycling cells (iECs) with control discs. The question is whether polyploid iECs switch on programs that look like senescence, such as innate immune signalling (Toll, JAK-STAT) and stress responses. That is a hypothesis, and the current analysis does not settle it.

## Data

| | Nuclei | With a tissue label |
|---|---|---|
| iEC | 15,494 | 15,494 |
| Control | 13,199 | 12,834 |

The matrices have 11,442 genes. Nuclei are labelled Pouch, Hinge, Notum, PE (peripodial epithelium) or Hemocytes.

## What the analysis shows so far

`code/dge_results/` compares iEC with control nuclei inside each tissue, using Wilcoxon tests in Scanpy. Genes counted below have an adjusted p-value under 0.05 and at least a two-fold change.

| Tissue | Higher in iEC | Higher in control |
|---|---|---|
| Pouch | 166 | 583 |
| Hinge | 48 | 112 |
| Notum | 63 | 95 |
| PE | 151 | 446 |

These tables do not support the starting hypothesis:

- **JAK-STAT:** `Socs36E`, a standard target of this pathway, is *lower* in iEC in all four tissues (log2 fold change −0.9 to −1.4).
- **Toll:** none of the Toll genes checked (`Drs`, `Dif`, `nec`, `spz`) pass the cut-offs in any tissue.
- **Other consistent changes:** seven genes are higher in iEC in all four tissues (`CG17919`, `CG9095`, `Cpr49Ah`, `Drat`, `GstD3`, `cathD`, `rux`). `rux` blocks entry into mitosis, which fits endocycling cells.

## Limitations

- **One library per condition.** Every barcode comes from a single iEC or control library, so the tests treat nuclei as replicates. The p-values are too small, and a batch effect cannot be told apart from an iEC effect. These genes are candidates that need replicates.
- **The two libraries differ in depth and make-up.** The median nucleus has 1,755 counts in iEC and 2,365 in control. Notum nuclei are 36% of iEC and 19% of control, and Pouch nuclei 13% and 28%. Both can shift the comparison.
- **Quality control is light.** Doublets are not removed. The merged notebook picks variable genes with `seurat_v3` on log-normalised data, although that method expects raw counts. This affects the clusters and UMAPs, not the tables in `code/dge_results/`.
- **The saved pathway results are not reliable.** `output/CMG_merged/enrichment_results/` was made from the 100 genes with the largest fold change per tissue. None of them passes an adjusted p-value of 0.05, and genes from both conditions were mixed. `code/enrichment.py` replaces that step. It has not been run yet, so there are no corrected pathway results here.
- **The spatial maps are not measurements.** Single-nucleus data has no locations. The notebooks give each nucleus a random position on the tissue image, so `output/CMG_merged/spatial_maps/` cannot show where a gene is expressed.
- **Tissue labels** were supplied with the data as CSV files. The method used to assign them is not recorded here.

## Files

| Path | Contents |
|---|---|
| `code/CMG-Analysis-Integrating-merged.ipynb` | Both conditions together: quality control, clustering, comparison of iEC with control |
| `code/CMG-Analysis-Integrating-iEC-Ctrl.ipynb` | Each condition on its own: clustering and tissue markers |
| `code/enrichment.py` | Pathway enrichment, split by direction and limited to significant genes |
| `code/dge_results/` | iEC vs control tables per tissue |
| `rds-to-mtx.R` | Converts a Seurat object to the matrix files in `data/` |

## Run it

```bash
git clone https://github.com/supriyabidanta/Drosophila-WingDisc.git
cd Drosophila-WingDisc
pip install -r requirements.txt
jupyter lab

# Pathway enrichment, uses the g:Profiler web service
cd code
python enrichment.py
```

## Author

Supriya Bidanta, Indiana University Bloomington
