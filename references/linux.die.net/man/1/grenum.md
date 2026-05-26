---
title: "grenum(1): advanced refdes renumber utility - Linux man page"
source: "https://linux.die.net/man/1/grenum"
---

# grenum(1) - Linux man page

## Name

**grenum** - An advanced refdes renumber utility

## Synopsis

**grenum** [-v|--version -h|--help -p|--pagejump] *infile1.sch* infile2.sch ...

## Description

The **grenum** program will renumber the refdes definitions read from *infile.*

## Options

-p, --pagejump
: This will switch on the page jump mode. It means that refdes's from each *inputfile* gets renumbered from 100,200... etc.

-v, --version
: prints version information

-h, --help
: prints help message

## Return Value

**grenum** will return **0** if all files processed successfully, **1** if there was no input file specified, **2** if I/O files can't be opened/written, **3** if there is parse error in input file, **4** if there is not enough memory to store refdes prefixes.

## Bugs

If you find one, please report it to:

## Author

Levente Kovacs

[Levente.Kovacs@interware.hu](mailto:Levente.Kovacs@interware.hu)

## See Also

*****[gschem](https://linux.die.net/man/1/gschem)** (1)***