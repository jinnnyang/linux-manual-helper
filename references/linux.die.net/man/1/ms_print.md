---
title: "ms_print(1): post-processing tool for Massif - Linux man page"
source: "https://linux.die.net/man/1/ms_print"
---

# ms_print(1) - Linux man page

## Name

ms_print - post-processing tool for Massif

## Synopsis

**ms_print** [ *options* ] *massif-out-file*

## Description

**ms_print** takes an output file produced by the Valgrind tool Massif and prints the information in an easy-to-read form.

## Options

**-h --help**

: Show the help message.

**--version**
: Show the version number.

**--threshold=<m.n> [default: 1.0]**
: Same as Massif's **--threshold** option, but applied after profiling rather than during.

**--x=<4..1000> [default: 72]**
: Width of the graph, in columns.

**--y=<4..1000> [default: 20]**
: Height of the graph, in rows.

## See Also

**[valgrind](https://linux.die.net/man/1/valgrind)** (1), $INSTALL/share/doc/valgrind/html/index.html or [http://www.valgrind.org/docs/manual/index.html](http://www.valgrind.org/docs/manual/index.html).

## Author

Nicholas Nethercote.