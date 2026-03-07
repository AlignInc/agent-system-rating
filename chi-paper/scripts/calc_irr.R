#!/usr/bin/env Rscript

suppressPackageStartupMessages({
  library(readr)
  library(dplyr)
  library(purrr)
  library(tibble)
  library(irrCAC)
})

args <- commandArgs(trailingOnly = TRUE)

input_path <- if (length(args) >= 1) args[[1]] else "supplementary/irr-doublecode.csv"
output_dir <- if (length(args) >= 2) args[[2]] else "supplementary"

irr_df <- read_csv(input_path, show_col_types = FALSE)

ord_vars <- c(
  "deployment_proximity",
  "evidence_sufficiency",
  "capability",
  "authority",
  "watch",
  "trace",
  "spillover",
  "governance",
  "nominal_level"
)

nom_vars <- c("artifact_class", "cert_status")

extract_ci_bounds <- function(est_df) {
  ci <- est_df$conf.int[1]

  if (is.character(ci)) {
    parts <- strsplit(gsub("[()]", "", ci), ",")[[1]]
    return(as.numeric(trimws(parts)))
  }

  as.numeric(ci)[1:2]
}

score_var <- function(df, var, weighted = TRUE) {
  x <- as.matrix(df[, c(paste0(var, "_r1"), paste0(var, "_r2"))])
  weights <- if (weighted) "quadratic" else "unweighted"

  gwet <- gwet.ac1.raw(x, weights = weights)$est
  alpha <- krippen.alpha.raw(x, weights = weights)$est
  pa <- pa.coeff.raw(x, weights = weights)$est
  ci_bounds <- extract_ci_bounds(gwet)

  tibble(
    variable = var,
    scale = if (weighted) "ordinal" else "nominal",
    primary_metric = if (weighted) "Gwet AC2 (quadratic)" else "Gwet AC1",
    percent_agreement = round(as.numeric(pa$coeff.val[1]), 4),
    gwet_coeff = round(as.numeric(gwet$coeff.val[1]), 4),
    gwet_ci_low = round(ci_bounds[1], 4),
    gwet_ci_high = round(ci_bounds[2], 4),
    alpha = round(as.numeric(alpha$coeff.val[1]), 4)
  )
}

ord_results <- map_dfr(ord_vars, ~score_var(irr_df, .x, weighted = TRUE))
nom_results <- map_dfr(nom_vars, ~score_var(irr_df, .x, weighted = FALSE))

results <- bind_rows(ord_results, nom_results)

out_results <- file.path(output_dir, "irr-results.csv")
write_csv(results, out_results)

confusions <- map_dfr(
  c(ord_vars, nom_vars),
  function(var) {
    irr_df %>%
      transmute(
        r1 = as.character(.data[[paste0(var, "_r1")]]),
        r2 = as.character(.data[[paste0(var, "_r2")]])
      ) %>%
      count(
        r1,
        r2,
        name = "n"
      ) %>%
      mutate(variable = var, .before = 1)
  }
)

out_confusions <- file.path(output_dir, "irr-confusions.csv")
write_csv(confusions, out_confusions)

cat("Wrote:\n")
cat(" - ", out_results, "\n", sep = "")
cat(" - ", out_confusions, "\n", sep = "")
