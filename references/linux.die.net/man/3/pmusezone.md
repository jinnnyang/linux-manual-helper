---
title: "pmusezone(3): re-establish reporting timezone - Linux man page"
source: "https://linux.die.net/man/3/pmusezone"
---

# pmusezone(3) - Linux man page

## Name

**pmUseZone** - re-establish a reporting timezone

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmUseZone(const int** *tz_handle* **);**

**cc ... -lpcp**

## Description

The current reporting timezone effects the timezone used by **[pmctime](https://linux.die.net/man/3/pmctime)** (3) and **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3).

The argument *tz_handle* identifies a reporting timezone as previously established by a call to **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3) or **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), and this becomes the current reporting timezone.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmctime](https://linux.die.net/man/3/pmctime)** (3), **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3) and **[pmwhichzone](https://linux.die.net/man/3/pmwhichzone)** (3).

## Diagnostics

A return value less than zero indicates the value of *tz_handle* is not legal.

## Referenced By

**[__pmconverttime](https://linux.die.net/man/3/__pmconverttime)** (3), **[__pmparsetime](https://linux.die.net/man/3/__pmparsetime)** (3), **[pmmktime](https://linux.die.net/man/3/pmmktime)** (3), **[pmparsetimewindow](https://linux.die.net/man/3/pmparsetimewindow)** (3)