---
title: "ziptorrent(1): torrentzip zip archives - Linux man page"
source: "https://linux.die.net/man/1/ziptorrent"
---

# ziptorrent(1) - Linux man page

## Name

ziptorrent - torrentzip zip archives

## Synopsis

**ziptorrent** [ **-hnVv** ] **archive Op ...**

## Description

**ziptorrent** torrentzips **archive.** This is a restricted file format used for using bittorrent on zip files. Please see ***[zip_set_archive_flag](https://linux.die.net/man/3/zip_set_archive_flag)** (3)* for details on what information gets lost through this process.

Supported options:

> **-h**
> : Display a short help message and exit.
> 
> **-n**
> : Don't actually change archives, just print what would be done.
> 
> **-V**
> : Display version information and exit.
> 
> **-v**
> : Be verbose: print which archives are already torrentzipped and which need to be rezipped.

## Exit Status

**ziptorrent** exits 0 on success and Gt]1 if an error occurred.

## See Also

***[zipcmp](https://linux.die.net/man/1/zipcmp)** (1)* , ***[zipmerge](https://linux.die.net/man/1/zipmerge)** (1)* , ***[libzip](https://linux.die.net/man/3/libzip)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>