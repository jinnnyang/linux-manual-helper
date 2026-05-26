---
title: "lis_wtime(3): measure elapsed time - Linux man page"
source: "https://linux.die.net/man/3/lis_wtime"
---

# lis_wtime(3) - Linux man page

## Name

lis_wtime - measure the elapsed time

## Synopsis

#include "lis.h"

**LIS_INT lis_wtime** ( **LIS_INT* argc** , **char** argv** []);

## Description

Measure the elapsed time.

## Input

**None**

## Output

The elapsed time in seconds from the given point

is returned as the double precision number

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: 
  An
  
  error occurred

## Note

To measure the processing time, call **lis_wtime** to get the starting time, call it again to get the ending time, and calculate the difference.

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)