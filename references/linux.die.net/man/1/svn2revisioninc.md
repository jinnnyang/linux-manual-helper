---
title: svn2revisioninc(1) - Linux man page
source: "https://linux.die.net/man/1/svn2revisioninc"
---

# svn2revisioninc(1) - Linux man page

## Name

svn2revisioninc - The Lazarus utility to create revision.inc file from SVN repository.

## Synopsis

**svn2revisioninc**  
**svn2revisioninc** *[Options]* <repository path> <output file>  
**svn2revisioninc** *<repository* path> [Options] <output file>

## Description

**svn2revisioninc** is used by **Lazarus** build system to create revision.inc file from SVN repository.

## Notes

1st switchless parameter = <repository path> (default is current directory)
2nd switchless parameter = <output file> (default is default revision.inc)

## Options

**-h**
: Displays a short help message.

**--o**
: Output file. This overrides <output file>

**--c=<name>**
: Name of constant (default **RevisionStr** ).

**--s**
: write revision to stdout, do not create inc file

**--v**
: Be verbose

## See Also

***[lazarus-ide](https://linux.die.net/man/1/lazarus-ide)** (1)*
: ***[startlazarus](https://linux.die.net/man/1/startlazarus)** (1) **[lazbuild](https://linux.die.net/man/1/lazbuild)** (1) **[fpc](https://linux.die.net/man/1/fpc)** (1) **[ld](https://linux.die.net/man/1/ld)** (1) **[fpcmake](https://linux.die.net/man/1/fpcmake)** (1) **[make](https://linux.die.net/man/1/make)** (1)*

## Websites

***[http://www.lazarus.freepascal.org](http://www.lazarus.freepascal.org/)***