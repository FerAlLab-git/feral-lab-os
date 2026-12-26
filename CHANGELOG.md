# Changelog

All notable changes to the `decision-modeling` plugin are recorded here. Versions follow
[Semantic Versioning](https://semver.org/). The version in
`plugins/decision-modeling/.claude-plugin/plugin.json` is what Claude Code uses to detect an
update, so every release changes it and adds an entry below.

## [0.2.0] - 2026-12-26

### Added

- `modernize-paper-repo`: turning the code of a published paper into a maintained R package.
  It stops for the maintainer's approval after saving a baseline, does not push a change to
  published results until the coauthors have seen it, and stops if it finds sensitive data.
  It also covers stochastic code and long runs. Nothing to do for users.

### Changed

- `dm-calibration`: the description is shorter, so that the skill can be uploaded to
  claude.ai, which allows at most 1,024 characters. The guidance in the skill is the same.
  Nothing to do for users.

## [0.1.1] - 2026-12-14

### Changed

- `dm-calibration`: `imisr` is now on CRAN, so the IMIS example installs it with
  `install.packages("imisr")` instead of from GitHub. Nothing to do for users.

## [0.1.0] - 2026-11-03

### Added

- `dm-calibration`: setting up, extending and debugging model calibrations, with references
  on likelihood choice, the PRE-CISE pre-calibration workflow, non-identifiability and
  parallelization.
- `model-code-review`: reviewing R decision-model code for correctness, reproducibility and
  computational efficiency.
- `lab-conventions`: FerAl Lab coding and naming conventions, based on the DARTH coding
  framework. Project folder layout lives in
  [FerAlLab-git/project-template](https://github.com/FerAlLab-git/project-template).
