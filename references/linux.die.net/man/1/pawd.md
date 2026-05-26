---
title: "pawd(1): print automounter working directory - Linux man page"
source: "https://linux.die.net/man/1/pawd"
---

# pawd(1) - Linux man page

## Name

pawd - print automounter working directory

## Synopsis

**pawd** [ *path* ... ]

## Description

**pawd** is used to print the current working directory, adjusted to reflect proper paths that can be reused to go through the automounter for the shortest possible path. In particular, the path printed back does not include any of **Amd** 's local mount points. Using them is unsafe, because **Amd** may unmount managed file systems from the mount points, and thus including them in paths may not always find the files within.

Without any arguments, **pawd** will print the automounter adjusted current working directory. With any number of arguments, it will print the adjusted path of each one of the arguments.

## See Also

***[amd](https://linux.die.net/man/8/amd)** (8)* , ***[amq](https://linux.die.net/man/8/amq)** (8)* , ***[pwd](https://linux.die.net/man/1/pwd)** (1)* .

''am-utils'' ***[info](https://linux.die.net/man/1/info)** (1)* entry.

*Linux NFS and Automounter Administration* by Erez Zadok, ISBN 0-7821-2739-8, (Sybex, 2001).

[http://www.am-utils.org](http://www.am-utils.org/)

*Amd - The 4.4 BSD Automounter*

## Authors

Erez Zadok <[ezk@cs.sunysb.edu](mailto:ezk@cs.sunysb.edu)>, Computer Science Department, Stony Brook University, Stony Brook, New York, USA.

Other authors and contributors to am-utils are listed in the **AUTHORS** file distributed with am-utils.