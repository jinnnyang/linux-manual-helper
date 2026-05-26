---
title: "nhfsgraph(8): Run nhfsstone over multiple loads - Linux man page"
source: "https://linux.die.net/man/8/nhfsgraph"
---

# nhfsgraph(8) - Linux man page

## Name

nhfsgraph - Run **nhfsstone** over multiple loads

## Synopsis

**nhfsgraph <plotfile>**

## Description

Produce a PostScript graph of nhfsstone numbers. The input **<plotfile>** must contain ***plot** (5)* number pairs derived from runs of **nhfsstone** at different loads.

If you want something other than PostScript output, edit the script and replace **psplot** with **plot** .

## See Also

***[nhfsstone](https://linux.die.net/man/8/nhfsstone)** (8)* , ***[nhfsrun](https://linux.die.net/man/8/nhfsrun)** (8)* , ***[nhfsnums](https://linux.die.net/man/8/nhfsnums)** (8)* , ***plot** (5)* , ***[plot](https://linux.die.net/man/1/plot)** (1)* , ***psplot** (1)*