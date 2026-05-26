---
title: pmgetchildrenstatus(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/pmgetchildrenstatus"
---

# pmgetchildrenstatus(3) - Linux man page

## Name

**pmGetChildrenStatus** - return the descendent nodes of a PMNS node and their respective status

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmGetChildrenStatus(const char *** *name* **, char ***** *offspring* **, int **** *status* **);**

**cc ... -lpcp**

## Description

Given a fully qualified pathname to a node in the current Performance Metrics Name Space (PMNS), as identified by *name* , **pmGetChildrenStatus** returns via *offspring* a list of the relative names of all of the immediate descendent nodes of *name* in the current PMNS.

As a special case, if *name* is an empty string (i.e. **""** ), the immediate descendents of the root node in the PMNS will be returned.

If *status* is not NULL, then **pmGetChildrenStatus** will also return the status of each child via *status.* The status will refer to either a leaf node (with value **PMNS_LEAF_STATUS** ) or a non-leaf node (with value **PMNS_NONLEAF_STATUS** ).

Normally, **pmGetChildrenStatus** will return the number of descendent names discovered, else a value less than zero for an error. The value zero indicates that *name* is a valid metric name, i.e. is associated with a leaf node in the PMNS.

The resulting list of pointers *offspring* **and** the values (the relative names) that the pointers reference will have been allocated by **pmGetChildrenStatus** with a single call to **malloc** (3C), and it is the responsibility of the **pmGetChildrenStatus** caller to **free** ( *offspring* ) to release the space when it is no longer required. The same holds true for the *status* array.

When an error occurs, or *name* is a leaf node (i.e. the result of **pmGetChildrenStatus** is less than one), both *offspring* and *status* are undefined (no space will have been allocated, and so calling **free** (3C) is a singularly bad idea).

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3) function.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

**PM_ERR_NOPMNS**

: Failed to access a PMNS for operation. Note that if the application hasn't a priori called **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) and wants to use the distributed PMNS, then a call to **pmGetChildrenStatus** must be made inside a current context.

**PM_ERR_NAME**
: The pathname *name* is not valid in the current PMNS

**PM_ERR_***
: Other diagnostics are for protocol failures when accessing the distributed PMNS.

## Referenced By

**[pmnameall](https://linux.die.net/man/3/pmnameall)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUiDVPapvi2sneokYFMuRU&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTftnXXOl6IW1ZUBcg3JS2lRACLtQECOtjS5i-0LRofGMpL0vwWtbBgZBiR0iWeEPOUQtazqdnxUj58Vy7u0EKQ81Vu-Q)