---
title: tred(1) - Linux man page
source: "https://linux.die.net/man/1/tred"
---

# tred(1) - Linux man page

## Name

tred - transitive reduction filter for directed graphs

## Synopsis

**tred** [ *files* ]

## Description

**tred** computes the transitive reduction of directed graphs, and prints the resulting graphs to standard output. This removes edges implied by transitivity. Nodes and subgraphs are not otherwise affected. The ''meaning'' and validity of the reduced graphs is application dependent. **tred** is particularly useful as a preprocessor to *dot* to reduce clutter in dense layouts.

Undirected graphs are silently ignored.

## Operands

The following operand is supported:

*files*
: Names of files containing 1 or more graphs in dot format. If no *files* operand is specified, the standard input will be used.

## Bugs

Using bitmaps internally would substantially decrease running time.

## Diagnostics

If a graph has cycles, its transitive reduction is not uniquely defined. In this case *tred* emits a warning.

## Authors

Stephen C. North <[north@research.att.com](mailto:north@research.att.com)>  
Emden R. Gansner <[erg@research.att.com](mailto:erg@research.att.com)>

## See Also

***[gc](https://linux.die.net/man/1/gc)** (1)* , ***[dot](https://linux.die.net/man/1/dot)** (1)* , ***[acyclic](https://linux.die.net/man/1/acyclic)** (1)* , ***[gvpr](https://linux.die.net/man/1/gvpr)** (1)* , ***[gvcolor](https://linux.die.net/man/1/gvcolor)** (1)* , ***[ccomps](https://linux.die.net/man/1/ccomps)** (1)* , ***[sccmap](https://linux.die.net/man/1/sccmap)** (1)* , ***libgraph** (3)*

## Referenced By

**[bcomps](https://linux.die.net/man/1/bcomps)** (1), **[gvgen](https://linux.die.net/man/1/gvgen)** (1), **[nop](https://linux.die.net/man/1/nop)** (1), **[unflatten](https://linux.die.net/man/1/unflatten)** (1)