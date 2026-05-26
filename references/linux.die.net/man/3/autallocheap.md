---
title: "autallocheap(3): heap memory allocator - Linux man page"
source: "https://linux.die.net/man/3/autallocheap"
---

# autallocheap(3) - Linux man page

## Name

autallocheap - heap memory allocator

## Synopsys

```
#include "aut101.h"
char *autallocheap( Size )
   unsigned int Size;
```

## Parameters

*Size*

Number of memory bytes to be contiguously allocated

## Description

**autallocheap** returns a block of *Size* bytes length, allocated on the heap. The memory block is set to zero. Its use is strongly encouraged when the *Size* is very small.

## Return Value

**autallocheap** returns a pointer to a *Size* bytes long block.

## Errors

**"autalloc: alloc error, can't continue !"**

: System break can't be moved anymore, no more memory can be retrieved from the system.

## Example

```
#include "aut101.h"
typedef struct bipointer
{
  struct bipointer ∗NEXT;
  void             ∗DATA;
} bipointer;
bipointer ∗addbipointer( Data );
  void ∗Data;
{
  bipointer ∗Bp = (bipointer ∗)autallocheap( sizeof( bipointer ) );
  Bp->DATA = Data; return Bp;
}
```

## See Also

****[aut](https://linux.die.net/man/1/aut)** (1), **[autresizeblock](https://linux.die.net/man/3/autresizeblock)** (3), **[autallocblock](https://linux.die.net/man/3/autallocblock)** (3), **[autfreeblock](https://linux.die.net/man/3/autfreeblock)** (3), **[autfreeheap](https://linux.die.net/man/3/autfreeheap)** (3).**