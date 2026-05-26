---
title: pamstretch-gen(1) - Linux man page
source: "https://linux.die.net/man/1/pamstretch-gen"
---

# pamstretch-gen(1) - Linux man page

## Name

pamstretch-gen - use pamstretch and pamscale to scale by non-integer values

## Synopsis

**pamstretch-gen** *N* [ *pnmfile* ]

## Description

This program is part of **Netpbm** (1).

**pamstretch-gen** is a program which uses **[pamstretch](https://linux.die.net/man/1/pamstretch)** (1), **[pnmfile](https://linux.die.net/man/1/pnmfile)** (1), **and pamscale** (1) **to** smoothly **scale** up **a** PNM **file** by any ratio; it's like a more general version of pamstretch (hence the name). But other than the 'any ratio' bit, it's much the same as pamstretch. :-)

## Limitations

The program uses **awk** just to make some simple floating-point calculations, which is probably overkill. But using **dc** makes my head hurt.

## See Also

**[pamstretch](https://linux.die.net/man/1/pamstretch)** (1), **[pamscale](https://linux.die.net/man/1/pamscale)** (1)

## Author

Russell Marks ( *[russell.marks@ntlworld.com](mailto:russell.marks@ntlworld.com)* ).