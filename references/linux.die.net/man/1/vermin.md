---
title: "vermin(1): Parses/processes Verilog HDL files - Linux man page"
source: "https://linux.die.net/man/1/vermin"
---

# vermin(1) - Linux man page

## Name

vermin - Parses and processes Verilog HDL files

## Syntax

vermin [ *VERILOGFILE* ]... [ *option* ]...

## Description

Parses Verilog HDL files for use by other tools. The Verilog grammar used is 1364-1995.

## Options

**-h[elp]**
: Prints out help screen.

**-emitmono *fname***
: Emit monolithic (parser view of) file to *fname* .

**-emitstems**
: Emit source code stems to stdout.

**-emitvars**
: Emit source code variables to stdout.

**-D *x*** = *y*
: Equivalent to 'define *X Y* in source.

**+define+ *x*** = *y*
: Equivalent to 'define *X Y* in source.

**+incdir+ *dirname***
: Add *dirname* to include search path.

**+libext+ *ext***
: Add *ext* to filename when searching for files.

**-pragma *name***
: Add *name* (synopsys, verilint, vertex) to accepted pragmas. Note that "vertex" is for legacy reasons; the executable name has since changed to avoid name clashes with an existing 3D modeling program.

**-y *dirname***
: Add directory *dirname* to source input path.

**-yi *dirname***
: Add directory *dirname* to source input path (case insensitive search).

**-f *filename***
: Insert args from filename. Does not work recursively.

## Examples

The following indicates that the library extension is .v and that the include directory is the current working directory and that the library directory is also the current working directory. Stems generation is enabled to generate a stems file for use with other tools. Various compile-time defines are also defined on the command line.

vermin XYZ450AC6V1.v -emitstems -y . +incdir+. +libext+.v -DUTLB_OutputData=0 -D__PORTALS_VERILOG__

## Authors

Anthony Bybell <[bybell@nc.rr.com](mailto:bybell@nc.rr.com)>

## See Also

***[rtlbrowse](https://linux.die.net/man/1/rtlbrowse)** (1) **[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)*