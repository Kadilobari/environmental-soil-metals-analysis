# Environmental Soil Metals Analysis and Incidental Soil-Ingestion Screening Assessment

**Portfolio project | Environmental data analysis | Human health risk assessment | Python | Jupyter Notebook**

## Project overview
This project analyses the EPA Tuccillo et al. (2023) soil-metals workbook and extends the original statistical analysis with a transparent, parameter-driven model for potential exposure through incidental soil ingestion.

The workbook contains three sampling groups:
- `Soils Metals` → Yard soils (64 samples)
- `Site Metals` → Site soils (23 samples)
- `Cemetary` → Cemetery soils (30 samples)

The analysis includes 117 samples with lead measurements. The workbook reports soil concentrations in mg/kg.

## Research questions
1. How do soil lead concentrations differ among yard, site and cemetery samples?
2. What are the distributions of measured metals across the groups?
3. What potential daily doses could be estimated for defined adult and child soil-ingestion scenarios, once exposure assumptions are documented?
4. Can non-cancer hazard or cancer risk be estimated for any metal for which chemical identity and authoritative toxicity values are appropriate?

## Important scientific boundary
This is a **soil-ingestion** assessment, not a dietary assessment. Soil concentration data cannot be substituted for metal concentrations in cassava, cocoyam, vegetables, fish or other food. The source workbook does not supply soil ingestion rates, body weights, exposure frequency/duration, contaminated-source fraction, bioavailability, chromium speciation, or a complete set of route- and species-specific toxicity values.

For that reason, exposure and toxicity templates are provided with blank values. The notebook deliberately skips ADD/LADD, HQ/HI and CR calculations until the required inputs are completed and cited. No exposure assumptions or toxicity values have been invented.

## Dataset and source
- Dataset catalogue: https://catalog.data.gov/dataset/tuccillo-et-al-2023-dataset
- Dataset DOI: https://doi.org/10.23719/1528280
- Associated paper: Tuccillo, M. E., et al. (2023). *Complexities in attributing lead contamination to specific sources in an industrial area of Philadelphia, PA*. Heliyon, 9(5), e15666.
- Paper DOI: https://doi.org/10.1016/j.heliyon.2023.e15666

## Methods
- Reshape the source workbook from elements-in-rows/sample-identifiers-in-columns into tidy sample-level data.
- Descriptive statistics by element and sampling group.
- Kruskal–Wallis test for lead distributions across groups.
- Pairwise Mann–Whitney U tests with Holm adjustment.
- Lead concentration visualisation.
- Parameter-driven incidental soil-ingestion dose calculation.
- HQ/HI only when a compatible oral RfD is documented.
- LADD/CR only when an appropriate cancer averaging time and species-/route-compatible oral cancer slope factor are documented.

### Incidental soil-ingestion equation
\[
ADD = \frac{C_s \times IR_s \times CF \times FI \times EF \times ED}{BW \times AT}
\]

Where `Cs` is soil concentration (mg/kg), `IRs` soil ingestion rate (mg/day), `CF` is 10⁻⁶ kg/mg, `FI` is fraction from the contaminated source, `EF` is exposure frequency (days/year), `ED` is exposure duration (years), `BW` is body weight (kg), and `AT` is averaging time (days).

For non-cancer assessment, averaging time is exposure duration × 365 days/year. Cancer averaging time must be specified for the lifetime scenario. ADD is potential dose at the ingestion boundary and is not automatically an absorbed dose.

## Risk metric interpretation
- `HQ = ADD / RfD`. HQ above 1 is a screening signal for further evaluation, not a probability of disease.
- `HI = sum of relevant HQs`. Only combine chemicals with sufficiently compatible target effects/organs and exposure assumptions.
- `CR = LADD × CSF`. Use only with a defensible cancer slope factor for the measured chemical species and oral route.
- Do not apply a Cr(VI) toxicity value to total chromium. Total-metal data do not establish chemical speciation.
- Do not invent a conventional oral RfD or oral cancer slope factor for lead; lead requires lead-specific assessment methods.

## Existing lead results
| Sampling group | n | Median Pb (mg/kg) | Mean Pb (mg/kg) | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|
| Yard soils | 64 | 756.5 | 864.8 | 51 | 3,548 |
| Site soils | 23 | 15,090 | 27,318.7 | 3,340 | 203,500 |
| Cemetery soils | 30 | 290 | 311.1 | 211 | 455 |

The original analysis reported a Kruskal–Wallis statistic H = 71.1084, p = 3.62 × 10⁻¹⁶. These are observational group differences and do not identify contamination sources or establish health effects.

## Repository structure
```text
environmental_soil_metals_HHRA/
├── data/
│   ├── raw/
│   │   └── Tuccillo et al. (2023) dataset.xlsx
│   └── processed/
├── outputs/
│   ├── figures/
│   └── tables/
├── soil_metals_HHRA_analysis.ipynb
├── exposure_parameters_template.csv
├── toxicity_values_template.csv
├── requirements.txt
└── README.md
```

## Run locally in Jupyter
1. Download/clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Open `soil_metals_HHRA_analysis.ipynb` in Jupyter Notebook.
4. Run all cells.
5. If you want dose/risk estimates, complete both CSV templates using a clearly defined receptor scenario and authoritative citations. Leave unsupported values blank.

## Dependencies
Python 3.10+, pandas, numpy, matplotlib, scipy, statsmodels, openpyxl and Jupyter.

## Limitations
1. Observational sampling groups may differ in sampling design and context.
2. Soil concentrations do not establish exposure, bioavailability, absorbed dose or health outcomes.
3. Exposure inputs and toxicity values are not provided in the workbook.
4. Chromium species are not resolved.
5. The dataset does not support dietary risk assessment.
6. The 400 mg/kg comparison from the original project is descriptive only and should not be represented as a universal regulatory threshold.

## References
- U.S. EPA. Risk Assessment Guidance for Superfund (RAGS), Volume I: Human Health Evaluation Manual, Part A. https://www.epa.gov/risk/risk-assessment-guidance-superfund-rags-volume-i-human-health-evaluation-manual-part
- U.S. EPA. Exposure Assessment Tools by Routes – Ingestion. https://www.epa.gov/expobox/exposure-assessment-tools-routes-ingestion
- ATSDR. Exposure Dose Guidance for Soil/Sediment Ingestion (2018). https://atsdr.cdc.gov/pha-guidance/resources/ATSDR-EDG-Soil-Sediment-Ingestion-508.pdf
- Tuccillo, M. E., et al. (2023). *Complexities in attributing lead contamination to specific sources in an industrial area of Philadelphia, PA*. Heliyon, 9(5), e15666. https://doi.org/10.1016/j.heliyon.2023.e15666
