---
title: bglmco(1) - Linux man page
source: "https://linux.die.net/man/1/bglmco"
---

# bglmco(1) - Linux man page

## Name

bglmco - produces module checksum object files.

## Synopsis

**bglmco** [ options ] [ sourcefile ]

## Description

**bglmco** reads *sourcefile* and produces a module checksum object file. This bglmco file is used to ensure modules coherence in Bigloo Makefiles.

## Options

**-v**
: Verbose mode

**-v**
: Verbose mode.

**-s**
: Silent mode.

**-o <file>**
: The name of the *bglmco* file to be generated.

## Example

An bglmco is created by ''bglmco foo.scm -o foo.mco''.

## See Also

***[bigloo](https://linux.die.net/man/1/bigloo)** (1)* , ***[bglafile](https://linux.die.net/man/1/bglafile)** (1)* , ***[bglmake](https://linux.die.net/man/1/bglmake)** (1)* , ***[bgltags](https://linux.die.net/man/1/bgltags)** (1)* , ***[makedepend](https://linux.die.net/man/1/makedepend)** (1)* , ***[make](https://linux.die.net/man/1/make)** (1)*

## Author

Manuel SERRANO, [Manuel.Serrano@inria.fr](mailto:Manuel.Serrano@inria.fr)