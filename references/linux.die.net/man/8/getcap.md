---
title: "getcap(8): examine file capabilities - Linux man page"
source: "https://linux.die.net/man/8/getcap"
---

# getcap(8) - Linux man page

## Name

getcap - examine file capabilities

## Synopsis

**getcap** [-v] [-r] [-h] *filename* [ ... ]

## Description

**getcap** displays the name and capabilities of each specified

## Options

**-r**
: enables recursive search.

**-v**
: enables to display all searched entries, even if it has no file-capabilities.

**-h**
: prints quick usage. *filename* . One file per line.

## See Also

***[cap_get_file](https://linux.die.net/man/3/cap_get_file)** (3)* , ***[cap_to_text](https://linux.die.net/man/3/cap_to_text)** (3)* , ***[setcap](https://linux.die.net/man/8/setcap)** (8)*

## Referenced By

**[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[capsh](https://linux.die.net/man/1/capsh)** (1)