---
title: "migspeed(8): Test speed of page migration - Linux man page"
source: "https://linux.die.net/man/8/migspeed"
---

# migspeed(8) - Linux man page

## Name

migspeed - Test the speed of page migration

## Synopsis

**migspeed** -p pages from-nodes to-nodes

## Description

**migspeed** attempts to move a sample of pages from the indicated node to the target node and measures the time it takes to perform the move.

**-p pages**

The default sample is 1000 pages. Override that with another number.

## Notes

Requires an NUMA policy aware kernel with support for page migration (Linux 2.6.16 and later).

## Copyright

Copyright 2007 Christoph Lameter, Silicon Graphics, Inc. migratepages is under the GNU General Public License, v.2

## See Also

***[numactl](https://linux.die.net/man/8/numactl)** (8)*