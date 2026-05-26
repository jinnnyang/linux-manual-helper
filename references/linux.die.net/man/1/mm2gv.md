---
title: "mm2gv(1): Matrix Market-DOT converters - Linux man page"
source: "https://linux.die.net/man/1/mm2gv"
---

# mm2gv(1) - Linux man page

## Name

mm2gv - Matrix Market-DOT converters

## Synopsis

**mm2gv** [ **-u?** ] [ **-o** *outfile* ] [ *file* ]

## Description

**mm2gv** converts a sparse matrix of the Matrix Market format to a graph in the GV (formerly DOT) format.

## Options

The following options are supported:

**-u**
: If specified, the graph is assumed to be undirected. By default the graph generated is directed.

**-o** *outfile*
: Prints output to the file *outfile* . If not given, **mm2gv** uses stdout.

## Operands

The following operand is supported:

*file*
: Name of the file in MatrixMarket format. If no *file* operand is specified, the standard input will be used.

## Return Codes

Return **0** if there were no problems during conversion; and non-zero if any error occurred.

## Limitations

Currently the matrix entry values are not used.

## Authors

Yifan Hu <[yifanhu@research.att.com](mailto:yifanhu@research.att.com)>

## Additional Info

See [http://math.nist.gov/MatrixMarket/](http://math.nist.gov/MatrixMarket/) for description of the format and [http://www.cise.ufl.edu/research/sparse/matrices/](http://www.cise.ufl.edu/research/sparse/matrices/) for a large collection of sparse matrices in this format.