---
title: "isablunaryoper(3): tests if operator is unary - Linux man page"
source: "https://linux.die.net/man/3/isablunaryoper"
---

# isablunaryoper(3) - Linux man page

## Name

isablunaryoper - tests if an operator is unary.

## Synopsys

```
#include "abl101.h"
int isablunaryoper( Oper )
  long Oper;
```

## Parameters

*Oper*

Operator number.

## Description

**isablunaryoper** tests if *Oper* is unary.

## Return Value

**isablunaryoper** returns 1 if *Oper* is unary, -1 if *Oper* is not a valid number, and 0 otherwise.

## Example

```
#include "abl101.h"
  /* displays    0 1 */
  printf( "%d  ", isablunaryoper( ABL_OR  ) );
  printf( "%d0, isablunaryoper( ABL_NOT ) );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)