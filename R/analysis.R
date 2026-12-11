# Independent R cross-check of the cleaned dataset produced by Python.
# Install once if required:
# install.packages(c("tidyverse", "rstatix"))

library(tidyverse)
library(rstatix)

input_file <- "data/processed/soil_metals_clean.csv"
output_dir <- "outputs"
dir.create(file.path(output_dir, "tables"), recursive = TRUE, showWarnings = FALSE)
dir.create(file.path(output_dir, "figures"), recursive = TRUE, showWarnings = FALSE)

if (!file.exists(input_file)) {
  stop("Cleaned CSV not found. Run `python scripts/analyze.py` first.")
}

soil <- read_csv(input_file, show_col_types = FALSE) %>%
  mutate(
    group = factor(group),
    Pb = as.numeric(Pb)
  ) %>%
  filter(!is.na(group), !is.na(Pb), Pb >= 0)

# Descriptive statistics
pb_summary <- soil %>%
  group_by(group) %>%
  summarise(
    n = n(),
    mean = mean(Pb, na.rm = TRUE),
    median = median(Pb, na.rm = TRUE),
    sd = sd(Pb, na.rm = TRUE),
    q1 = quantile(Pb, 0.25, na.rm = TRUE),
    q3 = quantile(Pb, 0.75, na.rm = TRUE),
    minimum = min(Pb, na.rm = TRUE),
    maximum = max(Pb, na.rm = TRUE),
    .groups = "drop"
  )

write_csv(pb_summary, file.path(output_dir, "tables", "pb_summary_by_group_R.csv"))

# Exploratory non-parametric group comparison
if (n_distinct(soil$group) >= 2) {
  kw <- kruskal_test(soil, Pb ~ group)
  write_csv(kw, file.path(output_dir, "tables", "kruskal_wallis_R.csv"))

  pairwise <- wilcox_test(soil, Pb ~ group, p.adjust.method = "holm")
  write_csv(pairwise, file.path(output_dir, "tables", "pairwise_wilcoxon_R.csv"))
}

# Screening comparison; contextual screening comparator, not a safety boundary
screening <- soil %>%
  group_by(group) %>%
  summarise(
    n = n(),
    samples_at_or_above_400 = sum(Pb >= 400, na.rm = TRUE),
    proportion_at_or_above_400 = mean(Pb >= 400, na.rm = TRUE),
    .groups = "drop"
  )

write_csv(screening, file.path(output_dir, "tables", "pb_screening_R.csv"))

# Publication-style figure
p <- ggplot(soil, aes(x = group, y = Pb)) +
  geom_boxplot(outlier.shape = NA, fill = "grey85") +
  geom_jitter(width = 0.15, alpha = 0.45, size = 1.7) +
  scale_y_log10() +
  labs(
    title = "Soil lead concentrations by sampling group",
    x = "Sampling group",
    y = "Lead concentration (mg/kg; log10 scale)",
    caption = "Exploratory analysis of the EPA Tuccillo et al. (2023) dataset."
  ) +
  theme_minimal(base_size = 12)

ggsave(
  filename = file.path(output_dir, "figures", "pb_by_group_R.png"),
  plot = p, width = 9, height = 6, dpi = 300
)

message("R cross-check complete. Review outputs/tables and outputs/figures.")
