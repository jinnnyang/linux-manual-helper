---
title: mlpack_emst(1) - Linux man page
source: "https://linux.die.net/man/1/mlpack_emst"
---

# mlpack_emst(1) - Linux man page

## Name

**emst** - fast euclidean minimum spanning tree

## Synopsis

```
emst  [ -h ] [ -v ]  -i   string  [ -l   int ] [ -n ] [ -o   string ]
```

## Description

This program can compute the Euclidean minimum spanning tree of a set of input points using the dual-tree Boruvka algorithm.

The output is saved in a three-column matrix, where each row indicates an edge. The first column corresponds to the lesser index of the edge; the second column corresponds to the greater index of the edge; and the third column corresponds to the distance between the two points.

## Required Options

**--input_file (-i) [** *string* **]**

: Data input file.

## Options

**--help (-h)**

: Default help info.

**--info [** *string* **]**
: Get help on a specific module or option. Default value ''.

**--leaf_size (-l) [** *int* **]**
: Leaf size in the kd-tree. One-element leaves give the empirically best performance, but at the cost of greater memory requirements. Default value 1.

**--naive (-n)**
: Compute the MST using **O** (n^2) naive algorithm.

**--output_file (-o) [** *string* **]**
: Data output file. Stored as an edge list. Default value 'emst_output.csv'.

**--verbose (-v)**
: Display informational messages and the full list of parameters and timers at the end of execution.

## Additional Information

For further information, including relevant papers, citations, and theory, consult the documentation found at [http://www.mlpack.org](http://www.mlpack.org/) or included with your distribution of MLPACK.