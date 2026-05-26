---
title: "teachjove(1): learn how to use JOVE editor - Linux man page"
source: "https://linux.die.net/man/1/teachjove"
---

# teachjove(1) - Linux man page

## Name

teachjove - learn how to use the JOVE editor

## Synopsis

**teachjove** [ **-s** *sharedir* ]

## Description

TEACHJOVE is a simple program that calls up the JOVE editor on a special file that is an interactive tutorial for the JOVE editor. Once in JOVE all you do is follow the instructions and by doing so you will learn all about JOVE! NOTE: TEACHJOVE actually makes a copy of the tutorial in your home directory; if you ever want to start over (if you trash the file by accident) all you need to do is remove the file *~/teach-jove* and run teachjove again.

TEACHJOVE recognizes the following switch:

**-s** *sharedir*
: Allows the user to specify the directory in which the special teach-jove file can be found (default /usr/share/jove).

## Files

*/usr/share/jove/teach-jove* - THE special file.

## See Also

***[jove](https://linux.die.net/man/1/jove)** (1)* - to learn about JOVE in general.

## Author

Jonathan Payne