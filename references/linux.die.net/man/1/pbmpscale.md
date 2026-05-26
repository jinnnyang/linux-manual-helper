---
title: pbmpscale(1) - Linux man page
source: "https://linux.die.net/man/1/pbmpscale"
---

# pbmpscale(1) - Linux man page

## Name

pbmpscale - enlarge a PBM image with edge smoothing

## Synopsis

**pbmpscale** *N* [ *pbmfile* ]

## Description

This program is part of **Netpbm** (1).

**pbmpscale** reads a PBM image as input, and outputs a PBM image enlarged N times. **pbmpscale** does this enlargement by pixel replication, with some additional smoothing of corners and edges.

## See Also

**[pamenlarge](https://linux.die.net/man/1/pamenlarge)** (1), **[pamscale](https://linux.die.net/man/1/pamscale)** (1), **pbm** (1)

## Author

Copyright © 1990 by Angus Duggan Copyright © 1989 by Jef Poskanzer.

Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. This software is provided 'as is' without express or implied warranty.

## Notes

**pbmpscale** works best for enlargements of 2. Enlargements greater than 2 should be done by as many enlargements of 2 as possible, followed by an enlargement by the remaining factor.