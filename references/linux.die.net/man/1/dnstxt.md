---
title: dnstxt(1) - Linux man page
source: "https://linux.die.net/man/1/dnstxt"
---

# dnstxt(1) - Linux man page

## Synopsis

**dnstxt** [ **OPTIONS** ] <domain-name> [<domain-name> ...]

## Description

**dnstxt** accepts a list of fully qualified domain names, queries and displays TXT records for each of them. Each record is displayed on a separate line.

A TXT record is used to store any human readable text. Lately it has been known to store binary data such as Sender Policy Framework(SPF) details or opportunistic encryption details etc.

## Options

**-h --help**

: print this help

**-v --version**
: print version information

## Bugs

Report bugs to <[pj.pandit@yahoo.co.in](mailto:pj.pandit@yahoo.co.in)>

## Manual Author

Prasad J Pandit