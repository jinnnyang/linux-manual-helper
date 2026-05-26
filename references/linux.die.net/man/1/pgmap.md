---
title: pgmap(1) - Linux man page
source: "https://linux.die.net/man/1/pgmap"
---

# pgmap(1) - Linux man page

## Name

pgmap - utility for getting information from kernel's pagemap interface

## Synopsis

pgmap [-ndpFPs]

## Description

Pgmap utility gets informations from /proc/kpagecount, /proc/kpageflags and /proc/[pid]/pagemap. Using libpagemap library for that.

## Options

**-h**
: for help

**-n**
: simulate non-root = only RES and SWAP

**-d**
: without headers

**-p**
: prints numbers in pages (instead of default kB)

**-F**
: prints info from kpageflags file

**-P pid**
: prints only specified pid

**-s ID**
: sorting by [uss|pss|shr|res|swap|pid][+-]

## See Also

***[smem](https://linux.die.net/man/8/smem)** (8)*

## Bugs

-

## Author

Petr Holasek ([pholasek@redhat.com](mailto:pholasek@redhat.com))