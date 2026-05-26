---
title: zgrep(1) - Linux man page
source: "https://linux.die.net/man/1/zgrep"
---

# zgrep(1) - Linux man page

## Name

zgrep - search possibly compressed files for a regular expression

## Synopsis

**zgrep** [ grep_options ] **[ -e ]** *pattern filename* ...

## Description

*Zgrep* invokes *grep* on compressed or gzipped files. All options specified are passed directly to *grep* . If no file is specified, then the standard input is decompressed if necessary and fed to grep. Otherwise the given files are uncompressed if necessary and fed to *grep* .

If the GREP environment variable is set, *zgrep* uses it as the *grep* program to be invoked.

## Author

Charles Levert ([charles@comm.polymtl.ca](mailto:charles@comm.polymtl.ca))

## See Also

***[grep](https://linux.die.net/man/1/grep)** (1)* , ***[gzexe](https://linux.die.net/man/1/gzexe)** (1)* , ***[gzip](https://linux.die.net/man/1/gzip)** (1)* , ***[zdiff](https://linux.die.net/man/1/zdiff)** (1)* , ***[zforce](https://linux.die.net/man/1/zforce)** (1)* , ***[zmore](https://linux.die.net/man/1/zmore)** (1)* , ***[znew](https://linux.die.net/man/1/znew)** (1)*

## Referenced By

**[proc](https://linux.die.net/man/5/proc)** (5), **[xzgrep](https://linux.die.net/man/1/xzgrep)** (1)