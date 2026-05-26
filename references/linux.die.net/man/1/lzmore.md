---
title: "lzmore(1): view xz/lzma compressed files - Linux man page"
source: "https://linux.die.net/man/1/lzmore"
---

# lzmore(1) - Linux man page

## Name

xzmore, lzmore - view xz or lzma compressed (text) files

## Synopsis

**xzmore** [ *filename ...* ]  
**lzmore** [ *filename ...* ]

## Description

**xzmore** is a filter which allows examination of ***[xz](https://linux.die.net/man/1/xz)** (1)* or ***[lzma](https://linux.die.net/man/1/lzma)** (1)* compressed text files one screenful at a time on a soft-copy terminal.

To use a pager other than the default **more,** set environment variable **PAGER** to the name of the desired program. The name **lzmore** is provided for backward compatibility with LZMA Utils.

**e** or **q**
: When the prompt --More--(Next file: *file* ) is printed, this command causes **xzmore** to exit.

**s**
: When the prompt --More--(Next file: *file* ) is printed, this command causes **xzmore** to skip the next file and continue.

For list of keyboard commands supported while actually viewing the content of a file, refer to manual of the pager you use, usually ***[more](https://linux.die.net/man/1/more)** (1)* .

## See Also

***[more](https://linux.die.net/man/1/more)** (1)* , ***[xz](https://linux.die.net/man/1/xz)** (1)* , ***[xzless](https://linux.die.net/man/1/xzless)** (1)* , ***[zmore](https://linux.die.net/man/1/zmore)** (1)*