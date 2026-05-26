---
title: "pmsleep(1): portable subsecond-capable sleep - Linux man page"
source: "https://linux.die.net/man/1/pmsleep"
---

# pmsleep(1) - Linux man page

## Name

**pmsleep** - portable subsecond-capable sleep

## Synopsis

**$PCP_BINADM_DIR/pmsleep** *interval*

## Description

**pmsleep** sleeps for *interval.* The *interval* argument follows the syntax described in **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1) for **-t,** and in the simplest form may be an unsigned integer or floating point constant (the implied units in this case are seconds).

## Diagnostics

The exit status is 0 for success, or 1 for a malformed command line. If the underlying **nanosleep (2)** system call fails, an errno is returned.

## See Also

**[sleep](https://linux.die.net/man/1/sleep)** (1), **[nanosleep](https://linux.die.net/man/3/nanosleep)** (3).