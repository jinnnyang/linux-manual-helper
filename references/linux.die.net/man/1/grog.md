---
title: "grog(1): guess options for groff command - Linux man page"
source: "https://linux.die.net/man/1/grog"
---

# grog(1) - Linux man page

## Name

grog - guess options for groff command

## Synopsis

**grog** [ **-** *option* ... ] [ *files* ... ]

## Description

**grog** reads *files* and guesses which of the ***[groff](https://linux.die.net/man/1/groff)** (1)* options **-e** , **-man** , **-me** , **-mm** , **-mom** , **-ms** , **-mdoc, -mdoc-old, -p** , **-R** , **-g** , **-G** , **-s** , and **-t** are required for printing *files* , and prints the groff command including those options on the standard output. A filename of **-** is taken to refer to the standard input. If no files are specified the standard input will be read. Any specified options will be included in the printed command. No space is allowed between options and their arguments. The only options recognized are **-C** (which is also passed on) to enable compatibility mode, and **-v** to print the version number.

For example,

**'grog -Tdvi paper.ms'**

will guess the appropriate command to print **paper.ms** and then run it after adding the **-Tdvi** option.

## See Also

***doctype** (1)* , ***[groff](https://linux.die.net/man/1/groff)** (1)* , ***[troff](https://linux.die.net/man/1/troff)** (1)* , ***[tbl](https://linux.die.net/man/1/tbl)** (1)* , ***[pic](https://linux.die.net/man/1/pic)** (1)* , ***[eqn](https://linux.die.net/man/1/eqn)** (1)* , ***[refer](https://linux.die.net/man/1/refer)** (1)* , ***[grn](https://linux.die.net/man/1/grn)** (1)* , ***grap** (1)* , ***[soelim](https://linux.die.net/man/1/soelim)** (1)*

## Referenced By

**[groffer](https://linux.die.net/man/1/groffer)** (1), **[magicfilter](https://linux.die.net/man/5/magicfilter)** (5), **[magicfilter](https://linux.die.net/man/8/magicfilter)** (8), **[roff](https://linux.die.net/man/7/roff)** (7), **[syf](https://linux.die.net/man/1/syf)** (1)