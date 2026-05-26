---
title: "getablexprlength(3): gives length of expression - Linux man page"
source: "https://linux.die.net/man/3/getablexprlength"
---

# getablexprlength(3) - Linux man page

## Name

getablexprlength - gives the length of an expression.

## Synopsys

```
#include "abl101.h"
long getablexprlength( Expr )
  chain_list ∗Expr;
```

## Parameters

*Expr*

Expression.

## Description

**getablexprlength** gives the length of an expression.

## Return Value

**getablexprlength** returns the length of *Expr* .

## Example

```
#include "abl101.h"
   chain_list ∗ExprA;
   chain_list ∗ExprB;
   chain_list ∗ExprAorB;
   ExprA = createablatom( "a" );
   ExprB = createablatom( "b" );
   ExprAorB  = createablbinexpr( ABL_OR, ExprA, ExprB );
   /* displays 2 */
   printf( "%d", getablexprlength( ExprAorB ) );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)