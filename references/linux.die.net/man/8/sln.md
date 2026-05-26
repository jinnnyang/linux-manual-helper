---
title: "sln(8): create symbolic links - Linux man page"
source: "https://linux.die.net/man/8/sln"
---

# sln(8) - Linux man page

## Name

sln - create symbolic links

## Synopsis

**sln** *source dest*  
**sln** *filelist*

## Description

The **sln** program creates symbolic links. Unlike the ***[ln](https://linux.die.net/man/1/ln)** (1)* program, it is statically linked. This means that if for some reason the dynamic linker is not working, **sln** can be used to make symbolic links to dynamic libraries.

The command line has two forms. In the first form, it creates *dest* as a new symbolic link to *source* .

In the second form, *filelist* is a list of space-separated pathname pairs, and the effect is as if **sln** was executed once for each line of the file, with the two pathnames as the arguments.

The **sln** program supports no command-line options.

## See Also

***[ln](https://linux.die.net/man/1/ln)** (1)* , ***[ldconfig](https://linux.die.net/man/8/ldconfig)** (8)* , ***[ld.so](https://linux.die.net/man/8/ld.so)** (8)*