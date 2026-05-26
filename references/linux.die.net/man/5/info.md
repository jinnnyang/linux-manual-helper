---
title: "info(5): readable online documentation - Linux man page"
source: "https://linux.die.net/man/5/info"
---

# info(5) - Linux man page

## Name

info - readable online documentation

## Description

The Info file format is an easily-parsable representation for online documents. It can be read by ***[emacs](https://linux.die.net/man/1/emacs)** (1)* and ***[info](https://linux.die.net/man/1/info)** (1)* among other programs.

Info files are usually created from ***[texinfo](https://linux.die.net/man/5/texinfo)** (5)* sources by ***[makeinfo](https://linux.die.net/man/1/makeinfo)** (1)* , but can be created from scratch if so desired.

For a full description of the Texinfo language and associated tools, please see the Texinfo manual (written in Texinfo itself). Most likely, running this command from your shell:

```
info texinfo
```

or this key sequence from inside Emacs:

```
M-x info RET m texinfo RET
```

will get you there.

## Availability

[ftp://ftp.gnu.org/pub/gnu/texinfo-<version>.tar.gz](ftp://ftp.gnu.org/pub/gnu/texinfo-%3Cversion%3E.tar.gz)  
or any GNU mirror site.

## Reporting Bugs

Please send bug reports to [bug-texinfo@gnu.org](mailto:bug-texinfo@gnu.org), general questions and discussion to [help-texinfo@gnu.org](mailto:help-texinfo@gnu.org).

## See Also

**[info](https://linux.die.net/man/1/info)** (1), **[install-info](https://linux.die.net/man/1/install-info)** (1), **[makeinfo](https://linux.die.net/man/1/makeinfo)** (1), **[texi2dvi](https://linux.die.net/man/1/texi2dvi)** (1),  
**[texindex](https://linux.die.net/man/1/texindex)** (1).  
**[emacs](https://linux.die.net/man/1/emacs)** (1), **[tex](https://linux.die.net/man/1/tex)** (1).  
**[texinfo](https://linux.die.net/man/5/texinfo)** (5).