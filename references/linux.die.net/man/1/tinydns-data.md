---
title: tinydns-data(1) - Linux man page
source: "https://linux.die.net/man/1/tinydns-data"
---

# tinydns-data(1) - Linux man page

## Name

**tinydns-data**

## Synopsis

**tinydns-data** [ **OPTIONS** ]

## Description

**tinydns-data** is used to generate the binary file 'data.cdb', used by **tinydns** server to answer the user requests. **tinydns-data** reads the DNS information from a file 'data' in the current directory and writes a binary file data.cdb in the same directory. One can update 'data.cdb' while **tinydns** is running. **tinydns-data** leaves the old .cdb file intact in case if something goes wrong while updating data.cdb.

## Options

**-h --help**

: print this help.

**-v --version**
: print version information.

## Bugs

Report bugs to <[pj.pandit@yahoo.co.in](mailto:pj.pandit@yahoo.co.in)>

## Author

Prasad J Pandit

## Referenced By

**[axfr-get](https://linux.die.net/man/1/axfr-get)** (1), **[axfrdns](https://linux.die.net/man/8/axfrdns)** (8)