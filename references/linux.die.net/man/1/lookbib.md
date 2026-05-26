---
title: "lookbib(1): search bibliographic databases - Linux man page"
source: "https://linux.die.net/man/1/lookbib"
---

# lookbib(1) - Linux man page

## Name

lookbib - search bibliographic databases

## Synopsis

**lookbib** [ **-v** ] [ **-i** *string* ] [ **-t** *n* ] *filename* ...

It is possible to have whitespace between a command line option and its parameter.

## Description

lookbib prints a prompt on the standard error (unless the standard input is not a terminal), reads from the standard input a line containing a set of keywords, searches the bibliographic databases *filename* ... for references containing those keywords, prints any references found on the standard output, and repeats this process until the end of input. For each database *filename* to be searched, if an index *filename* **.i** created by ***[indxbib](https://linux.die.net/man/1/indxbib)** (1)* exists, then it will be searched instead; each index can cover multiple databases.

## Options

**-v**
: Print the version number.

**-i** *string*
: When searching files for which no index exists, ignore the contents of fields whose names are in *string* .

**-t** *n*
: Only require the first *n* characters of keys to be given. Initially *n* is 6.

## Files

*filename* **.i**
: Index files.

## See Also

***[refer](https://linux.die.net/man/1/refer)** (1)* , ***[lkbib](https://linux.die.net/man/1/lkbib)** (1)* , ***[indxbib](https://linux.die.net/man/1/indxbib)** (1)*

## Referenced By

**[groff](https://linux.die.net/man/1/groff)** (1)