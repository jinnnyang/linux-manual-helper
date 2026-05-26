---
title: "man.config(5): config data for man - Linux man page"
source: "https://linux.die.net/man/5/man.config"
---

# man.config(5) - Linux man page

## Name

man.config - configuration data for man

## Description

This file is read by ***[man](https://linux.die.net/man/1/man)** (1)* and contains (a) information on how to construct the search path for man, (b) full path names for various programs like nroff, eqn, tbl etc. used by man, and (c) a list with uncompressors for files with a given extension. An alternative version of this file can be specified with

> man -C private_man.config ...

The command names may be provided with options. Useful options to nroff can be found in ***[grotty](https://linux.die.net/man/1/grotty)** (1)* . For example, instead of the default line

> ```
> NROFF /usr/bin/groff -mandoc -Tlatin1
> ```

one may write

> ```
> NROFF /usr/bin/groff -mandoc -Tlatin1 -P-u -P-b
> ```

in order to suppress underlining and overstriking.

## Files

*@man_config_file@*

## Author

John W. Eaton was the original author of **man** . Zeyd M. Ben-Halim released man 1.2, and Andries Brouwer followed up with versions 1.3 thru 1.5p. Federico Lucifredi <[flucifredi@acm.org](mailto:flucifredi@acm.org)> is the current maintainer.

## See Also

***[col](https://linux.die.net/man/1/col)** (1)* , (g) ***[eqn](https://linux.die.net/man/1/eqn)** (1)* , (g) ***[pic](https://linux.die.net/man/1/pic)** (1)* , ***[groff](https://linux.die.net/man/1/groff)** (1)* , ***[grotty](https://linux.die.net/man/1/grotty)** (1)* , (g) ***[refer](https://linux.die.net/man/1/refer)** (1)* , (g) ***[tbl](https://linux.die.net/man/1/tbl)** (1)* , ***[less](https://linux.die.net/man/1/less)** (1)* , *man (1)* and ***[compress](https://linux.die.net/man/1/compress)** (1)* , ***[gzip](https://linux.die.net/man/1/gzip)** (1)* .