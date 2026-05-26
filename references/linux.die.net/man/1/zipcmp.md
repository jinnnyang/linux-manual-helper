---
title: "zipcmp(1): compare contents of zip archives - Linux man page"
source: "https://linux.die.net/man/1/zipcmp"
---

# zipcmp(1) - Linux man page

## Name

zipcmp - compare contents of zip archives

## Synopsis

**zipcmp** [ **-hiqVv** ] **zip1 zip2**

## Description

**zipcmp** compares the zip archives **zip1** and **zip2** and checks if they contain the same files, comparing their names, uncompressed sizes, and CRCs. File order and compressed size differences are ignored.

Supported options:

> **-h**
> : Display a short help message and exit.
> 
> **-i**
> : Compare names ignoring case distinctions.
> 
> **-q**
> : Quiet mode. Compare **-v** .
> 
> **-v**
> : Verbose mode. Print details about differences to stdout. (This is the default.)
> 
> **-V**
> : Display version information and exit.

## Exit Status

**zipcmp** exits 0 if the two zip archives contain the same files, 1 if they differ, and Gt]1 if an error occurred.

## See Also

***[zipmerge](https://linux.die.net/man/1/zipmerge)** (1)* , ***[ziptorrent](https://linux.die.net/man/1/ziptorrent)** (1)* , ***[libzip](https://linux.die.net/man/3/libzip)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>