---
title: "lzless(1): view xz/lzma compressed files - Linux man page"
source: "https://linux.die.net/man/1/lzless"
---

# lzless(1) - Linux man page

## Name

xzless, lzless - view xz or lzma compressed (text) files

## Synopsis

**xzless** [ *file* ...]  
**lzless** [ *file* ...]

## Description

**xzless** is a filter that displays pagefulls of uncompressed text from compressed **file** (s) to a terminal. It works on files compressed with ***[xz](https://linux.die.net/man/1/xz)** (1)* or ***[lzma](https://linux.die.net/man/1/lzma)** (1)* . If no *files* are given, **xzless** reads from standard input.

**xzless** uses ***[less](https://linux.die.net/man/1/less)** (1)* as its only pager. Unlike **xzmore** , the choice of pagers is not alterable by an environment variable. Commands are based on both ***[more](https://linux.die.net/man/1/more)** (1)* and ***[vi](https://linux.die.net/man/1/vi)** (1)* , and allow back and forth movement and searching. See the ***[less](https://linux.die.net/man/1/less)** (1)* manual for more information.

The command named **lzless** is provided for backward compatibility with LZMA Utils.

## Environment

**LESSMETACHARS**
: A list of characters special to the shell. Set by **xzless** unless it is already set in the environment.

**LESSOPEN**
: Set to a command line to invoke the ***[xz](https://linux.die.net/man/1/xz)** (1)* decompressor for preprocessing the input files to ***[less](https://linux.die.net/man/1/less)** (1)* .

## See Also

***[less](https://linux.die.net/man/1/less)** (1)* , ***[xz](https://linux.die.net/man/1/xz)** (1)* , ***[xzmore](https://linux.die.net/man/1/xzmore)** (1)* , ***[zless](https://linux.die.net/man/1/zless)** (1)*