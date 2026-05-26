---
title: nlist(3) - Linux man page
source: "https://linux.die.net/man/3/nlist"
---

# nlist(3) - Linux man page

## Name

**nlist** - retrieve symbol table name list from an executable file

## Library

Utility functions from BSD systems (libbsd, -lbsd)

## Synopsis

**#include <bsd/nlist.h>**

*int*

**nlist** ( *const char *filename* , *struct nlist *nl* );

: 
  ## Description

The **nlist** () function retrieves name list entries from the symbol table of an executable file (see **a.out** (5)). The argument *nl* is set to reference the beginning of the list. The list is preened of binary and invalid data; if an entry in the name list is valid, the *n_type* and *n_value* for the entry are copied into the list referenced by *nl* . No other data is copied. The last entry in the list is always NULL.

## Return Values

The number of invalid entries is returned if successful; otherwise, if the file *filename* does not exist or is not executable, the returned value is -1.

## See Also

**a.out** (5)

## History

A **nlist** () function appeared in Version 6 AT&T UNIX.

BSD April 19, 1994 BSD

## Referenced By

**[undocumented](https://linux.die.net/man/3/undocumented)** (3)