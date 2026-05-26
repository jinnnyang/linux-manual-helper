---
title: "autallocblock(3): memory allocator - Linux man page"
source: "https://linux.die.net/man/3/autallocblock"
---

# autallocblock(3) - Linux man page

## Name

autallocblock - memory allocator

## Synopsys

```
#include "aut101.h"
char *autallocblock( Size )
   unsigned int Size;
```

## Parameters

*Size*

Number of memory bytes to be contiguously allocated

## Description

**autallocblock** returns a block of *Size* bytes length. The memory block is set to zero.

## Return Value

**autallocblock** returns a pointer to a *Size* bytes long block.

## Errors

**"autalloc: alloc error, can't continue !"**

: System break can't be moved anymore, no more memory can be retrieved from the system.

## Example

```
#include "aut101.h"
char ∗ dup_str (s)
  char ∗ s;
{
  char ∗t = (char ∗)autalocblock( strlen (s) + (unsigned int)1);
  strcpy(t, s); return t;
}
```

## See Also

**[aut](https://linux.die.net/man/1/aut)** (1), ****[autresizeblock](https://linux.die.net/man/3/autresizeblock)** (3), **[autallocheap](https://linux.die.net/man/3/autallocheap)** (3), **[autfreeblock](https://linux.die.net/man/3/autfreeblock)** (3), **[autfreeheap](https://linux.die.net/man/3/autfreeheap)** (3).**