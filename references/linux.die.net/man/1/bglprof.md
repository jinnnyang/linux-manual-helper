---
title: bglprof(1) - Linux man page
source: "https://linux.die.net/man/1/bglprof"
---

# bglprof(1) - Linux man page

## Name

bglprof - display call graph profile data for Bigloo programs

## Synopsis

**bglprof** [ options ] [ *objfile* [ *gmon.out* ] ]

## Description

**bglprof** is a front-end to the **gprof** program. Any option that applied to **gprof** suits for **bglprof** . **bglprof** reads an extra monitoring file, the *bmon.out* file. This file is generated when executing a program that has been linked by **Bigloo** making use of the *-p* option. See the **glprof** manual for an detailed documentation.

## Options

**-v**
: verbose mode.

## Example

Here is the sequence of commands to get a Bigloo profile:

$ bigloo foo.scm -p -unsafe -O4 -c

$ bigloo foo.o -p -unsafe -O4 -c -o a.out

$ ./a.out

$ bglprof

## See Also

***[bigloo](https://linux.die.net/man/1/bigloo)** (1)* , ***prof** (1)* , ***[gprof](https://linux.die.net/man/1/gprof)** (1)*

## Author

Manuel SERRANO,

[Manuel.Serrano@inria.fr](mailto:Manuel.Serrano@inria.fr)

## Referenced By

**[bglafile](https://linux.die.net/man/1/bglafile)** (1), **[bgldepend](https://linux.die.net/man/1/bgldepend)** (1), **[bgljfile](https://linux.die.net/man/1/bgljfile)** (1)