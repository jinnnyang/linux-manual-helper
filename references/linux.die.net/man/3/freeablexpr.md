---
title: "freeablexpr(3): frees expression - Linux man page"
source: "https://linux.die.net/man/3/freeablexpr"
---

# freeablexpr(3) - Linux man page

## Name

freeablexpr - frees an expression.

## Synopsys

```
#include "abl101.h"
  void freeablexpr( Expr )
   chain_list ∗Expr;
```

## Parameters

*Expr*

Expression to free.

## Description

**freeablexpr** frees the expression *Expr* even if this expression is not a valid one.

## Return Value

**freeablexpr** returns nothing.

## Example

```
#include "abl101.h"
   chain_list ∗ExprA;
   chain_list ∗ExprB;
   chain_list ∗ExprAorB;
   ExprA = createablatom( "a" );
   ExprB = createablatom( "b" );
   ExprAorB  = createablbinexpr( ABL_OR, ExprA, ExprB );
   ...
   freeablexpr( ExprAorB );
   ExprAorB = (chain_list ∗)0;
   ...
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1) ****[delablexpr](https://linux.die.net/man/3/delablexpr)** (3).**

## Referenced By

**[delablexprnum](https://linux.die.net/man/3/delablexprnum)** (3), **[dupablexpr](https://linux.die.net/man/3/dupablexpr)** (3)