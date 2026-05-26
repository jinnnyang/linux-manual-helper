---
title: "mmroff(1): reference preprocessor - Linux man page"
source: "https://linux.die.net/man/1/mmroff"
---

# mmroff(1) - Linux man page

## Name

mmroff - reference preprocessor

## Synopsis

**mmroff** [ *-x* ] *groff_arguments*

## Description

**mmroff** is a simple preprocessor for **groff** , it is used for expanding references in **mm** , see ****[groff_mm](https://linux.die.net/man/7/groff_mm)** (7)** . **groff** is executed twice, first with **-z** and **-rRef=1** to collect all references and then to do the real processing when the reference file is up to date.

**-x**

Just create the reference file. This can be used to refresh the reference file, it isn't always needed to have accurate references and by using this option **groff** will only be run once.

## Author

Jörgen Hägg, Lund, Sweden <[jh@axis.se](mailto:jh@axis.se)>.

## Files

**/usr/share/groff/1.18.1.4/tmac/tmac.m**

**/usr/share/groff/1.18.1.4/tmac/mm/*.cov**
**/usr/share/groff/1.18.1.4/tmac/mm/*.MT**
**/usr/share/groff/1.18.1.4/tmac/mm/locale**

## See Also

****[groff_mm](https://linux.die.net/man/7/groff_mm)** (7), **[groff_mmse](https://linux.die.net/man/7/groff_mmse)** (7), groff** (1), **[troff](https://linux.die.net/man/1/troff)** (1), **[tbl](https://linux.die.net/man/1/tbl)** (1), **[pic](https://linux.die.net/man/1/pic)** (1), **[eqn](https://linux.die.net/man/1/eqn)** (1)