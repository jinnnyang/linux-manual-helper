---
title: "obnam-viewprof(1): Python profiler output - Linux man page"
source: "https://linux.die.net/man/1/obnam-viewprof"
---

# obnam-viewprof(1) - Linux man page

## Name

obnam-viewprof - show Python profiler output

## Synopsis

**obnam-viewprof** *profile* [ *sort-order* ]

## Description

**obnam-viewprof** shows a plain text version of Python profiler output. You can generate such output from Obnam by setting the **OBNAM_PROFILE** environment variable to a filename. The profile will be written to that filename, and you should give it to **obnam-viewprof** as an argument.

The *sort-order* argument defaults to **cumulative** and can be any of the orderings that the Python pstats library supports.

**obnam-viewprof** is mainly useful for those developing ***[obnam](https://linux.die.net/man/1/obnam)** (1)* .

## See Also

***[obnam](https://linux.die.net/man/1/obnam)** (1)* .