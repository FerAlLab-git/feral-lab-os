---
name: modernize-paper-repo
description: "Turn the code repository of a published paper into a maintained R package without silently changing its results. Use when someone wants to modernize, refactor, restructure, package or clean up the code behind a published or accepted paper, bring an old paper repository up to lab standards, make a published analysis reproducible again, or fix a bug found in published code. Covers saving a baseline from the original code, stopping for the maintainer's approval, refactoring until the results match the baseline, putting each change in results in its own commit with old and new values, and showing coauthors any change to published results before it is pushed. Do NOT use for a new model repository or for naming questions (use lab-conventions), for reviewing code without restructuring it (use model-code-review), for calibration (use dm-calibration), or for the code of a paper that is not yet accepted."
---

# Modernizing the repository of a published paper

The numbers in a published paper are on record, and other people may have used them. A
refactor can change one without any error or warning, and a real bug fix can contradict the
paper before its authors know about it. The steps below are ordered to prevent both: save
what the original code produces, agree on a plan, match the saved results, and only then
change anything.

There are two points where you stop and wait for a person:

1. **After the baseline (end of Phase 1).** The maintainer approves the plan before any
   refactoring starts.
2. **Before pushing a change to published results (Phase 4).** The coauthors see it first.

Approval of one is not approval of the other. Finding sensitive data is a third reason to
stop, at any time (see Phase 1).

## Rules for every phase

- **Published results stay reproducible.** A change to any number needs the maintainer's
  approval, its own commit, and its old and new values in `NEWS.md`.
- **Do not fix bugs while refactoring.** Reproduce them, list them, and ask. Otherwise a
  difference from the baseline could be a fix or a new mistake, and you cannot tell which.
- **Never edit the original code, data or figures.** Moving them is fine.
- **Never invent references, affiliations, ORCIDs, grant numbers, parameter definitions or
  data sources.** Ask, and mark what is missing as `TODO`. Ask also which email address to
  publish for the maintainer in `DESCRIPTION`.
- **Describe what the paper says and what the code does.** Do not write what the authors
  intended, or call something an error, unless they have said so.
- **Never push to the default branch.** Get approval for each kind of push: the tag, the
  branch, the pull request.

`lab-conventions` holds the naming and coding rules, and
[FerAlLab-git/project-template](https://github.com/FerAlLab-git/project-template) holds the
folder layout. Use `model-code-review` to review the original code in Phase 1.

## Phase 1: baseline and plan

Change nothing in the repository in this phase. Work on an export of the published version
in a temporary folder.

**1. Establish the starting point.** Find the commit that matches the paper; it may not be
the latest one. Read the paper, and list every number and figure it reports from this code.
Ask who the maintainer and the coauthors are, if it is not clear.

**2. Check for sensitive data.** Look in the files *and* in the whole git history, including
deleted files and other branches, for restricted or individual-level data, credentials, and
local paths. Look inside data files such as `.RData` and `.rds` too. Do this before you move,
commit, push or publish anything, and again before each push.

If you find any, stop: do not move, commit, push or publish anything until the maintainer
decides what to do. Report what it is and where, without repeating the values. If the
repository is already public, say so right away. Do not delete files or rewrite the history
on your own; deleting a file does not remove it from the history.

**3. Run the original code unmodified.** Record how long it takes, the R and package
versions, and everything that fails. If it needs a change to run at all (a path, a removed
function), make the smallest one in the export and write it down.

If the full analysis would take hours, do not start it. Time a small part, estimate the
total, and propose a smaller baseline at the stop in step 6: the same code and seed with
fewer iterations, individuals or scenarios. Say what it would not cover. The full analysis
then runs once before merging (Phase 3).

**4. Save the baseline.** Save the results from the *original functions*, in full precision:

- Every value the code computes, not only those the paper reports: all scenarios, thresholds
  and grid points. A bug in a refactor often shows up only where nobody was looking.
- The script that creates the baseline, and `sessionInfo()`. The script should read inputs
  from the original script, not retype them.

Run it twice. If anything differs, find the source: a missing seed, or a package that breaks
ties at random. Those results need a tolerance or a seed, and you must know which ones they
are before you compare anything with them.

**If the code draws random numbers,** save the seed, the output of `RNGkind()` and the R
version with the baseline. R 3.6.0 changed how `sample()` draws in two cases, so the same
seed can give other results in older code, sometimes for only some of the numbers:

- `prob` is not given.
- `prob` is given, `replace = TRUE`, and more than 200 values are reasonably probable, because
  R then uses Walker's alias method. Resampling posterior draws by importance weight is a
  common example.

Before you call a result of code written before R 3.6.0 irreproducible, run
`RNGkind(sample.kind = "Rounding")` before the script sets its seed, and compare again. R
warns about this sampler; that is expected. If it reproduces the paper, use it for the
baseline and for the tests.

**5. Compare three things:** the paper, the original output, and what the code actually does.
Check rounding before calling something a difference. Check units, labels and definitions
too, not only values: a number can be right and described wrongly.

**6. Report, then stop.** Give the maintainer:

- Whether the original code reproduces the paper, number by number.
- What you found, in three groups: no effect on results, changes only how a figure looks,
  and **changes a published result**. For the last group, give old and new values.
- Places where the paper and the code disagree and you cannot tell which is right. Ask;
  do not choose.
- The plan: package name and version, the files to create, the order of commits, the
  dependencies to pin, and the tolerance for each comparison.
- For stochastic code, any planned change to the order of the draws, with the number of seeds
  and the tolerance you propose for it. For long runs, the smaller baseline.
- Any sensitive data you found, and the options for it.
- Your questions, each with a recommended answer.

**Do not start Phase 2 until the maintainer approves the plan.** The original request to
modernize the repository is not that approval, because the maintainer had not seen the
findings when making it. If only part is approved, do that part.

## Phase 2: refactor until the results match

Tag the published commit (for example `v1.0.0-paper`) and work on a branch. Make small
commits, in this order:

1. The baseline and the script that creates it.
2. Original files moved to `<Journal>_<year>/`, with a short README. Confirm that their
   contents did not change.
3. Package setup from the template: `DESCRIPTION`, license, `renv.lock`. Keep the existing
   license and copyright line. Pin a dependency to a commit if a release changes results.
4. Data, with documentation.
5. Functions, with tests that compare them with the baseline.
6. Analysis scripts that write every table and figure.
7. README, `NEWS.md`, `CITATION.cff`, `CLAUDE.md` and continuous integration.
8. Changes in how figures look, one commit per kind of change.
9. **Changes in results, last, one commit each** (Phase 4).

Keep step 9 last. Everything before it matches the paper, so it can be pushed and reviewed
while the coauthors look at the rest.

**Tests against the baseline.** Compare every saved value. Quantities that are chosen or
counted (an optimal strategy, a sample size) must match exactly. Computed quantities need a
stated tolerance, such as 1e-8, with a reason if it is looser. Compare dimensions and names
as well, so that a reordered table cannot pass.

**Stochastic code.** While the order of the draws is unchanged, require an exact match with
the same seed and `RNGkind()`. The tolerance above is for floating-point rounding, never for
Monte Carlo error: a result that is only "close" means that the draws changed. Vectorizing a
loop, drawing in another order, adding a draw, or running in parallel all change the order.

If a change alters that order, put it in its own commit, after the refactor matches exactly.
Then run the old and the new code with many seeds and compare the difference between their
means with its Monte Carlo error, using the number of seeds and the tolerance agreed at the
stop in Phase 1. One seed proves nothing here. If this changes a published value, even within
Monte Carlo error, Phase 4 applies.

**Things that change results or figures without an error:**

- Text columns became factors by default before R 4.0.0. Later versions can swap the colors
  and markers of groups in old plotting code.
- Values matched by column position instead of by name.
- Ties broken at random, as in `max.col()`, and a newer version of a package with another
  default.
- Vectors recycled when the lengths differ.
- Numbers used as names: `100000` can become `"1e+05"` and stop matching.

## Phase 3: verify

Run these, and report the actual output:

- The full test suite and R CMD check: 0 errors, 0 warnings, and an explanation for any note.
- **A clean clone:** restore the packages, run the analysis, and confirm that `git status`
  shows no changed table or figure.
- **Planted bugs:** in copies of the package, add one bug at a time (a dropped square root, a
  shifted index, a wrong unit) and confirm that a test fails for each. Add a test for any bug
  that gets through.
- **Every figure, by eye,** beside the published one. Look for swapped colors, wrong axis
  labels and cut-off legends.
- The example in the README, run as written.
- **The full analysis, once, before merging,** if the baseline was a smaller one. Compare it
  with the published results, and tell the maintainer if it has not been run yet.
- **Sensitive data,** again, in everything that will be pushed or sent, including the baseline
  files and the git bundle.

## Phase 4: changes to published results

This covers any change to a value in the paper, to what a figure shows, or to how a result is
described, including a correct bug fix and a new definition or unit for the same number. A
change in style that shows the same data (colors, a legend that was cut off) does not count.

**1. Get the maintainer's approval** for each change, separately.

**2. Commit locally**, on a separate branch that starts after the last commit that matches
the paper, so that pushing the refactor cannot publish a change by accident. Make one commit
per change, with its tests. In `NEWS.md`, list old and new values for every scenario, not
only the headline. Fill tables from computed results with a script, never by hand. If the
original behavior is easy to keep, offer it as an argument. Say in the README what differs,
and point to the tag for the published values.

**3. Prepare what the coauthors need,** in a folder outside the repository:

- A short note with what differs, old and new values, and what does not change.
- The new figures as PNG.
- A draft of the pull request description, not posted.
- A `git bundle` with every local branch and tag, since the commits exist only on one
  computer. Clone from it to check that it works.

**4. Stop. Do not push until the maintainer confirms that the coauthors have seen it.**

- This covers every place other people can read: any branch, a draft pull request, its
  description, an issue, a release. In a public repository, all of them are public.
- It also covers text. A `NEWS.md` entry, README section or commit message that states the
  new result discloses it as much as the code does. Hold those commits too.
- The maintainer's approval of the change, or a general "push it", is not this confirmation.
  If it is not clear, ask: "Have your coauthors seen this change?"
- If they have not, offer to push the commits before the first change in results, and hold
  the rest.
- If a change to published results is already pushed, say so right away. Do not rewrite the
  history or delete anything without being asked.

**5. After confirmation,** merge the changes into the refactor branch, push it, and open a
draft pull request. The maintainer merges it. Whether the journal needs a correction is a
decision for the authors: raise the question once, and record the answer.

## What to report at the end

- What changed, commit by commit, and which commits are pushed and which are only local.
- The result of each check in Phase 3, including any you could not run.
- Every published value that changed, old and new, and whether the coauthors have seen it.
- What is still open: `TODO` items, and questions waiting for an answer.
