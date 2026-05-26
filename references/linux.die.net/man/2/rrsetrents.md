---
title: "rrsetrents(2): Set LAM route info - Linux man page"
source: "https://linux.die.net/man/2/rrsetrents"
---

# rrsetrents(2) - Linux man page

## Name

rrsetrents, rremrent - Set LAM route information.

## Synopsis

```
#include <rreq.h>
int rrsetrents (int node, struct route *rents, nrents);
int rremrent (int node, int remnode);
```

## Arguments

node
: where route information will be updated

rents
: array of route information structures (see ***getrents** (2)* )

nrents
: array length

remnode
: node whose route information will be removed

## Description

New nodes are added to the local route daemon by *rrsetrents()* . If the node already exists, its information is updated. Existing nodes are removed by *rremrent()* .

Simply changing information in the local route daemon does not ensure that the changes are immediately visible to client processes. The LAM runtime system caches route information and the cache should be flushed if node information is changed or removed.

## See Also

***[getrent](https://linux.die.net/man/2/getrent)** (2)*

## Referenced By

**[igrtp](https://linux.die.net/man/2/igrtp)** (2)