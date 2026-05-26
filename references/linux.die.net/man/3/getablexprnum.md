---
title: getablexprnum(3) - Linux man page
source: "https://linux.die.net/man/3/getablexprnum"
---

# getablexprnum(3) - Linux man page

## Name

getablexprnum - gives a specified operand of an expression.

## Synopsys

```
#include "abl101.h"
chain_list ∗getablexprnum( Expr, Number )
  chain_list ∗Expr;
  int        Number;
```

## Parameters

*Expr*

Expression.

*Number*

Operand number.

## Description

**getablexprnum** gives the operand *Number* of *Expr* .

## Return Value

**getablexprnum** returns the operand *Number* of *Expr* .

## Example

```
#include "abl101.h"
  chain_list ∗Expr;
  Expr = createablbinexpr( ABL_AND,
                           createablatom( "a" ),
                           createablatom( "b" ) );
  /* displays    b */
  viewablexpr( getablexprnum( Expr, 1 ), ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)