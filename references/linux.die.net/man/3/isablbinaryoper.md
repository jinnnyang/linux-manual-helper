---
title: "isablbinaryoper(3): tests if operator is binary - Linux man page"
source: "https://linux.die.net/man/3/isablbinaryoper"
---

# isablbinaryoper(3) - Linux man page

## Name

isablbinaryoper - tests if an operator is binary.

## Synopsys

```
#include "abl101.h"
int isablbinaryoper( Oper )
  long Oper;
```

## Parameters

*Oper*

Operator number.

## Description

**isablbinaryoper** tests if *Oper* is binary.

## Return Value

**isablbinaryoper** returns 1 if *Oper* is binary, -1 if *Oper* is not a valid number, and 0 otherwise.

## Example

```
#include "abl101.h"
  /* displays    1 0 */
  printf( "%d  ", isablbinaryoper( ABL_OR  ) );
  printf( "%d0, isablbinaryoper( ABL_NOT ) );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)