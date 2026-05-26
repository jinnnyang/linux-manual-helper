---
title: "mlpack_pca(1): principal components analysis - Linux man page"
source: "https://linux.die.net/man/1/mlpack_pca"
---

# mlpack_pca(1) - Linux man page

## Name

**pca** - principal components analysis

## Synopsis

```
pca  [ -h ] [ -v ]  -i   string   -o   string  [ -d   int ]  -s
```

## Description

This program performs principal components analysis on the given dataset. It will transform the data onto its principal components, optionally performing dimensionality reduction by ignoring the principal components with the smallest eigenvalues.

## Required Options

**--input_file (-i) [** *string* **]**

: Input dataset to perform PCA on.

**--output_file (-o) [** *string* **]**
: File to save modified dataset to.

## Options

**--help (-h)**

: Default help info.

**--info [** *string* **]**
: Get help on a specific module or option. Default value ''.

**--new_dimensionality (-d) [** *int* **]**
: Desired dimensionality of output dataset. If 0, no dimensionality reduction is performed. Default value 0.

**--scale (-s)**
: If set, the data will be scaled before running PCA, such that the variance of each feature is 1.

**--verbose (-v)**
: Display informational messages and the full list of parameters and timers at the end of execution.

## Additional Information

For further information, including relevant papers, citations, and theory, consult the documentation found at [http://www.mlpack.org](http://www.mlpack.org/) or included with your distribution of MLPACK.