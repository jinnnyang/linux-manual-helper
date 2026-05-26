---
title: "sigvec(2): BSD software signal facilities - Linux man page"
source: "https://linux.die.net/man/2/sigvec"
---

# sigvec(2) - Linux man page

## Name

sigvec - BSD software signal facilities

## Synopsis

**#include <bsd/signal.h>**

**int sigvec(int** *sig* **, struct sigvec *** *vec* **, struct sigvec *** *ovec* **);**

## Description

This interface is made obsolete by ***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* .

Under Linux **sigvec** is #define'd to **sigaction** , and provides at best a rough approximation of the BSD sigvec interface.

## Conforming to

BSD, SVr4

## See Also

***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* , ***[signal](https://linux.die.net/man/2/signal)** (2)*

## Referenced By

**[csh](https://linux.die.net/man/1/csh)** (1), **[kill](https://linux.die.net/man/1/kill)** (1), **[sigpause](https://linux.die.net/man/2/sigpause)** (2)