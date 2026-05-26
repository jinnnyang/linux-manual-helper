---
title: t1binary(1) - Linux man page
source: "https://linux.die.net/man/1/t1binary"
---

# t1binary(1) - Linux man page

## Name

t1binary - convert PostScript Type 1 font from ASCII to binary

## Synopsis

**t1binary** [ **-l** *length* ] [ *input* [ *output* ]]

## Description

**t1binary** converts Adobe Type 1 font programs in PFA (hexadecimal) format to PFB (binary) format. If the file *output* is not specified output goes to the standard output. If the file *input* is not specified input comes from the standard input.

## Options

**--block-length=** *length,* **-l** *length*
: Set the maximum length of sections in PFB output to *length.* The default length is as large as memory allows.

## See Also

***[t1ascii](https://linux.die.net/man/1/t1ascii)** (1)* , ***[t1unmac](https://linux.die.net/man/1/t1unmac)** (1)* , ***[t1mac](https://linux.die.net/man/1/t1mac)** (1)* , ***[t1disasm](https://linux.die.net/man/1/t1disasm)** (1)* , ***[t1asm](https://linux.die.net/man/1/t1asm)** (1)*

*Adobe Type 1 Font Format*

## Authors

Lee Hetherington ([ilh@lcs.mit.edu](mailto:ilh@lcs.mit.edu))  
Eddie Kohler ([ekohler@gmail.com](mailto:ekohler@gmail.com))

Ported to Microsoft C/C++ Compiler and MS-DOS operating system by Kai-Uwe Herbing ([herbing@netmbx.netmbx.de](mailto:herbing@netmbx.netmbx.de)).