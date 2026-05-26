---
title: rbldns-data(1) - Linux man page
source: "https://linux.die.net/man/1/rbldns-data"
---

# rbldns-data(1) - Linux man page

## Name

**rbldns-data**

## Synopsis

**rbldns-data** [ **OPTIONS** ]

## Description

**rbldns-data** is used to generate the binary file 'data.cdb', used by **rbldns** server to answer the user requests. **rbldns-data** reads the Real time Block List(RBL) or Dialup Users List(DUL) information from a file called 'data' in the current directory and writes a binary file 'data.cdb' in the same directory. One can update 'data.cdb' while **rbldns** is running. **rbldns-data** leaves the old .cdb file intact in case if something goes wrong while updating data.cdb.

## Options

**-h --help**

: print this help.

**-v --version**
: print version information.

## Bugs

Report bugs to <[pj.pandit@yahoo.co.in](mailto:pj.pandit@yahoo.co.in)>

## Author

Prasad J Pandit