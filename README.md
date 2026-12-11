# Soil Lead Patterns Across Yard, Site and Cemetery Soils

**Portfolio project | Environmental data analysis | Python | Jupyter Notebook**

## Project overview
This project analyses soil-metal concentration data from the U.S. Environmental Protection Agency (EPA) dataset associated with Tuccillo et al. (2023). It examines lead (Pb) concentrations across yard soils, site soils and cemetery soils.

## Research question
How do measured soil lead concentrations differ among the three sampling groups represented in the dataset?

## Objectives
1. Reshape the source workbook into sample-level data.
2. Summarise lead concentrations by sampling group.
3. Visualise lead distributions and variability.
4. Test group differences using Kruskal–Wallis and pairwise Mann–Whitney U tests with Holm adjustment.
5. Compare concentrations with a 400 mg/kg screening comparator.
6. Explore Spearman correlations among selected elements.

## Dataset and source
- Dataset: Tuccillo et al. (2023) dataset.
- Data catalogue: https://catalog.data.gov/dataset/tuccillo-et-al-2023-dataset
- Dataset DOI: https://doi.org/10.23719/1528280
- Associated paper: Tuccillo et al. (2023), *Complexities in attributing lead contamination to specific sources in an industrial area of Philadelphia, PA*, Heliyon, 9(5), e15666.
- Paper DOI: https://doi.org/10.1016/j.heliyon.2023.e15666
- Units: mg/kg (or ppm), as stated in the workbook metadata.

The workbook's `Soils Metals` worksheet is mapped to **Yard soils** (64 samples), `Site Metals` to **Site soils** (23 samples), and `Cemetary` to **Cemetery soils** (30 samples). The last worksheet is spelled `Cemetary` in the source workbook. The analysis includes 117 samples with lead measurements.

## Methods
The workbook stores elements in rows and sample identifiers in columns. The notebook reshapes each worksheet and combines them into a sample-level dataset. Concentrations are converted to numeric values; missing values are not imputed.

Analyses include descriptive statistics, a Kruskal–Wallis test, pairwise two-sided Mann–Whitney U tests with Holm adjustment, a descriptive 400 mg/kg screening comparison, and exploratory Spearman correlations.

## Results

### Lead concentrations

| Sampling group | n | Median (mg/kg) | Mean (mg/kg) | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|
| Yard soils | 64 | 756.5 | 864.8 | 51 | 3,548 |
| Site soils | 23 | 15,090 | 27,318.7 | 3,340 | 203,500 |
| Cemetery soils | 30 | 290 | 311.1 | 211 | 455 |

Site soils had the highest lead concentrations and widest range. The site-soil mean is considerably higher than its median, consistent with a right-skewed distribution and influence from very high observations. Yard soils also varied substantially; cemetery soils had the lowest median and a narrower range.

### Statistical comparison
The Kruskal–Wallis test indicated a statistically significant difference in lead distributions among the three groups: **H = 71.1084, p = 3.62 × 10⁻¹⁶**.

All pairwise comparisons remained statistically significant after Holm adjustment:

| Comparison | U statistic | Holm-adjusted p |
|---|---:|---:|
| Yard vs Site | 1.0 | 4.66 × 10⁻¹² |
| Yard vs Cemetery | 1,577.5 | 5.60 × 10⁻⁷ |
| Site vs Cemetery | 690.0 | 1.26 × 10⁻⁹ |

These results support differences in observed distributions; they do not identify causes or establish causality.

### 400 mg/kg screening comparator

| Sampling group | At or above 400 mg/kg | Percentage |
|---|---:|---:|
| Yard soils | 51/64 | 79.7% |
| Site soils | 23/23 | 100.0% |
| Cemetery soils | 7/30 | 23.3% |

This is a descriptive screening comparison only. The value should not be presented as a universal legal limit or site-specific regulatory determination without checking the applicable jurisdiction, land use and guidance.

### Exploratory correlations
In pooled sample-level data, lead showed positive Spearman correlations with barium (ρ = 0.874), chromium (ρ = 0.759), nickel (ρ = 0.756) and zinc (ρ = 0.675).

These correlations do not prove a common source. Group-level differences may drive pooled associations. Missingness also varies by element and worksheet; cadmium and cobalt, for example, are available only in the yard-soil worksheet. Interpret each correlation cautiously and consider group-stratified analysis before making source-attribution claims.

## Interpretation
The dataset shows strong heterogeneity in soil lead concentrations across the three sampling groups. Site-soil samples have markedly higher concentrations than yard-soil and cemetery samples. However, the yard-soil results indicate that elevated lead is not confined to the site-soil group. These observations support careful spatial assessment and further source investigation, rather than a causal conclusion based on group labels alone.

The workbook does not establish human exposure, bioavailability, dose or health outcome.

## Limitations
1. Groups may differ in sampling design, collection period and context; comparisons are observational.
2. The workbook does not provide exposure parameters required for EDI, HQ/THQ or cancer-risk calculations. These indices are intentionally not calculated.
3. The 400 mg/kg comparator is used descriptively, not as a universal regulatory threshold.
4. Pooled correlations may be confounded by group differences; element availability varies by worksheet.
5. Non-detects, analytical qualifiers, QA/QC details and sampling design should be reviewed against the paper and supporting information before formal risk assessment or source-apportionment claims.

## Reproducibility
Requirements: Python 3.10+, Jupyter Notebook, pandas, numpy, matplotlib, seaborn, scipy and openpyxl.

Install:
```bash
pip install -r requirements.txt
```

Run:
1. Clone or download the repository.
2. Keep the Excel workbook in `data/raw/`.
3. Launch Jupyter Notebook from the project root.
4. Open `soil_metals_analysis.ipynb`.
5. Run all cells in order.

The notebook writes cleaned data to `data/processed/`, tables to `outputs/tables/` and figures to `outputs/figures/`.

## Suggested GitHub repository description
Python analysis of EPA soil-metal data examining lead concentration patterns across yard, site and cemetery soils using non-parametric statistics, screening comparisons and exploratory correlations.

## Citation
Tuccillo, M. E., et al. (2023). *Complexities in attributing lead contamination to specific sources in an industrial area of Philadelphia, PA*. Heliyon, 9(5), e15666. https://doi.org/10.1016/j.heliyon.2023.e15666

Dataset DOI: https://doi.org/10.23719/1528280
