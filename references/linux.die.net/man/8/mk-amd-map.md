---
title: "mk-amd-map(8): create database maps for Amd - Linux man page"
source: "https://linux.die.net/man/8/mk-amd-map"
---

# mk-amd-map(8) - Linux man page

## Name

**mk-amd-map** - create database maps for Amd

## Synopsis

**mk-amd-map** [ **-p** ] *mapname*

## Description

**mk-amd-map** creates the database maps used by the keyed map lookups in ***[amd](https://linux.die.net/man/8/amd)** (8)* . It reads input from the named file and outputs them to a correspondingly named hashed database.

**-p**
: This option prints the map on standard output instead of generating a database. This is usually used to merge continuation lines into one physical line.

## See Also

***[amd](https://linux.die.net/man/8/amd)** (8)* .

''am-utils'' ***[info](https://linux.die.net/man/1/info)** (1)* entry.

*Linux NFS and Automounter Administration* by Erez Zadok, ISBN 0-7821-2739-8, (Sybex, 2001).

[http://www.am-utils.org](http://www.am-utils.org/)

*Amd - The 4.4 BSD Automounter*

## Authors

Jan-Simon Pendry <[jsp@doc.ic.ac.uk](mailto:jsp@doc.ic.ac.uk)>, Department of Computing, Imperial College, London, UK.

Erez Zadok <[ezk@cs.sunysb.edu](mailto:ezk@cs.sunysb.edu)>, Computer Science Department, Stony Brook University, New York, USA.

Other authors and contributors to am-utils are listed in the **AUTHORS** file distributed with am-utils.