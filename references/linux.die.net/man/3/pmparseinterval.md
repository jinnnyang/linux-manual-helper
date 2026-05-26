---
title: pmparseinterval(3) - Linux man page
source: "https://linux.die.net/man/3/pmparseinterval"
---

# pmparseinterval(3) - Linux man page

## Name

**pmParseInterval** - convert interval string to **timeval** structure

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmParseInterval(const char *** *string* **, struct timeval *** *rslt* **, char **** *errmsg* **);**

**cc ... -lpcp**

## Description

**pmParseInterval** parses the argument *string* specifying an interval of time and fills in the **tv_sec** and **tv_usec** components of the *rslt* structure to represent that interval.

The input *string* is most commonly the argument following a **-t** command line option to a PCP application, and the syntax is fully described in **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1).

**pmParseInterval** returns 0 and *errmsg* is undefined if the parsing is successful.

If the given *string* does not conform to the required syntax **pmParseInterval** returns -1 and a dynamically allocated error message string in *errmsg* . The error message is terminated with a newline and includes the text of the input *string* along with an indicator of the position at which the error was detected, e.g.

: *4minutes 30mumble  
  ^ -- unexpected value*

In the case of an error, the caller is responsible for calling **free** (3C) to release the space allocated for *errmsg* .

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3) and **[pmparsetimewindow](https://linux.die.net/man/3/pmparsetimewindow)** (3).

## Referenced By

**[__pmconverttime](https://linux.die.net/man/3/__pmconverttime)** (3), **[__pmparsectime](https://linux.die.net/man/3/__pmparsectime)** (3), **[__pmparsetime](https://linux.die.net/man/3/__pmparsetime)** (3)