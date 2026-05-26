---
title: "autfreeblock(3): releases memory block - Linux man page"
source: "https://linux.die.net/man/3/autfreeblock"
---

# autfreeblock(3) - Linux man page

## Name

autfreeblock - releases a memory block

## Synopsys

```
#include "aut101.h"
void autfreeblock( Pointer )
   char ∗ Pointer;
```

## Parameters

*Pointer*

Pointer to be given back to the system

## Description

**autfreeblock** frees a pointer. It is now a day just an encapsulation of the system free function, but may evolve to a special allocator in the future. Its use is strongly encouraged.

## Return Value

**autfreeblock** returns nothing.

## Example

```
#include "aut101.h"
  char ∗Pointer;
  Pointer = autallocblock( 1024 );
  ...
  autfreeblock( Pointer );
```

## See Also

**[aut](https://linux.die.net/man/1/aut)** (1), ****[autresizeblock](https://linux.die.net/man/3/autresizeblock)** (3), **[autallocheap](https://linux.die.net/man/3/autallocheap)** (3), **[autallocblock](https://linux.die.net/man/3/autallocblock)** (3), **[autfreeheap](https://linux.die.net/man/3/autfreeheap)** (3).**