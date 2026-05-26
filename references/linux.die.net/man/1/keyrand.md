---
title: "keyrand(1): utility for collecting random data - Linux man page"
source: "https://linux.die.net/man/1/keyrand"
---

# keyrand(1) - Linux man page

## Name

keyrand - utility for collecting random data

## Synopsis

**keyrand** { *bits* } { *outfile* }

## Description

**keyrand** is a tool which collects a given number of random bits from the kernel random number generator, presenting a text-based user interface showing progress.

The random data is read from /dev/random and appended to the output file *outfile* , which must already exist.

## Examples

The following example will collect 1024 bits of random data and append them to the file data:

: 
  ```
  # keyrand 1024 data
  ```

## Files

/dev/random

## See Also

**[genkey](https://linux.die.net/man/1/genkey)** (1)