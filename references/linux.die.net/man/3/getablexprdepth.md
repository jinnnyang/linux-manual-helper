---
title: "getablexprdepth(3): gives depth of expression - Linux man page"
source: "https://linux.die.net/man/3/getablexprdepth"
---

# getablexprdepth(3) - Linux man page

## Name

getablexprdepth - gives the depth of an expression.

## Synopsys

```
#include "abl101.h"
long getablexprdepth( Expr )
  chain_list ∗Expr;
```

## Parameters

*Expr*

Expression.

## Description

**getablexprdepth** gives the depth of an expression.

## Return Value

**getablexprdepth** returns the depth of *Expr* .

## Example

```
#include "abl101.h"
   chain_list ∗ExprA;
   chain_list ∗ExprB;
   chain_list ∗ExprAorB;
   ExprA = createablatom( "a" );
   ExprB = createablatom( "b" );
   ExprAorB  = createablbinexpr( ABL_OR, ExprA, ExprB );
   /* displays 1 */
   printf( "%d", getablexprdepth( ExprAorB ) );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)