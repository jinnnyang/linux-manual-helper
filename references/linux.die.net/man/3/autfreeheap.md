---
title: autfreeheap(3) - Linux man page
source: "https://linux.die.net/man/3/autfreeheap"
---

# autfreeheap(3) - Linux man page

## Name

autfreeheap - releases a memory block, and put it on the heap.

## Synopsys

```
#include "aut101.h"
void autfreeheap( Pointer, Size )
   char         ∗Pointer;
   unsigned int Size;
```

## Parameters

*Pointer*

Pointer to be given back to the heap.

*Size*

Size of the block previously allocated by *autallocheap* .

## Description

**autfreeheap** frees a pointer and puts the block back to the heap. Its use is necessary to free memory blocks, previously allocated by *autallocheap* .

## Return Value

**autfreeheap** returns nothing.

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
  Bp->DATA = Data;
  return Bp;
}
void delbipointer( Bp );
  bipointer ∗Bp;
{
  autfreeheap( Pointer, sizeof( bipointer ) );
}
```

## See Also

**[aut](https://linux.die.net/man/1/aut)** (1), ****[autresizeblock](https://linux.die.net/man/3/autresizeblock)** (3), **[autallocheap](https://linux.die.net/man/3/autallocheap)** (3), **[autallocblock](https://linux.die.net/man/3/autallocblock)** (3), **[autfreeblock](https://linux.die.net/man/3/autfreeblock)** (3).**