---
title: getcpat(3) - Linux man page
source: "https://linux.die.net/man/3/getcpat"
---

# getcpat(3) - Linux man page

## Name

**GETCPAT** , GENPAT Package

## Synopsis

```
GETCPAT();
```

## Description

Return the date of the current pattern (in ps). The current pattern is set by AFFECT or INIT, GETCPAT will return the date of the last modified (affected or initialised) pattern.

## Example

```
int t;
t = GETCPAT();
```

## See Also

**[genpat](https://linux.die.net/man/1/genpat)** (1), **[pat](https://linux.die.net/man/5/pat)** (5), **[affect](https://linux.die.net/man/3/affect)** (3)