---
title: "gml2gv(1): GML-DOT converter - Linux man page"
source: "https://linux.die.net/man/1/gml2gv"
---

# gml2gv(1) - Linux man page

## Name

gml2gv - GML-DOT converter

## Synopsis

**gml2gv** [ **-?** ] [ **-o** *outfile* ] [ *files* ]

## Description

**gml2gv** converts a graph specified in the GML format to a graph in the GV (formerly DOT) format.

## Options

The following options are supported:

**-?**
: Prints usage information and exits.

**-o** *outfile*
: Prints output to the file *outfile* . If not given, **gml2gv** uses stdout.

## Operands

The following operand is supported:

*files*
: Names of files containing 1 or more graphs in GML. If no *files* operand is specified, the standard input will be used.

## Return Codes

Return **0** if there were no problems during conversion; and non-zero if any error occurred.

## Limitations

As both the graph and graphics models of GV and GML differ significantly, the conversion is at best approximate. In particular, it is not clear how multiedges are differentiated in GML, so multiedges are created in GV with no user-available key. Also, no attribute information is lost, in that any GML attributes that aren't converted to GV equivalents are retained as attributes in the output graph.

## Authors

Emden R. Gansner <[erg@research.att.com](mailto:erg@research.att.com)>

## See Also

***[dot](https://linux.die.net/man/1/dot)** (1)* , ***libcgraph** (3)*