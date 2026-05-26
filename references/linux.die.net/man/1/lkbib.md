---
title: "lkbib(1): search bibliographic databases - Linux man page"
source: "https://linux.die.net/man/1/lkbib"
---

# lkbib(1) - Linux man page

## Name

lkbib - search bibliographic databases

## Synopsis

**lkbib** [ **-v** ] [ **-i** *fields* ] [ **-p** *filename* ] [ **-t** *n* ] *key* ...

It is possible to have whitespace between a command line option and its parameter.

## Description

**lkbib** searches bibliographic databases for references that contain the keys *key* ... and prints any references found on the standard output. **lkbib** will search any databases given by **-p** options, and then a default database. The default database is taken from the **REFER** environment variable if it is set, otherwise it is **/usr/dict/papers/Ind** . For each database *filename* to be searched, if an index *filename* **.i** created by ***[indxbib](https://linux.die.net/man/1/indxbib)** (1)* exists, then it will be searched instead; each index can cover multiple databases.

## Options

**-v**
: Print the version number.

**-p** *filename*
: Search *filename* . Multiple **-p** options can be used.

**-i** *string*
: When searching files for which no index exists, ignore the contents of fields whose names are in *string* .

**-t** *n*
: Only require the first *n* characters of keys to be given. Initially *n* is 6.

## Environment

**REFER**
: Default database.

## Files

:((0w' **/usr/dict/papers/Ind'u+2n)*2u>(0u-0u)) .TP /usr/dict/papers/Ind Default database to be used if the **REFER**** environment variable is not set. *filename* **.i** Index files.

## See Also

***[refer](https://linux.die.net/man/1/refer)** (1)* , ***[lookbib](https://linux.die.net/man/1/lookbib)** (1)* , ***[indxbib](https://linux.die.net/man/1/indxbib)** (1)*

## Referenced By

**[groff](https://linux.die.net/man/1/groff)** (1)