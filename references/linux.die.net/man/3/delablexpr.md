---
title: "delablexpr(3): deletes expression - Linux man page"
source: "https://linux.die.net/man/3/delablexpr"
---

# delablexpr(3) - Linux man page

## Name

delablexpr - deletes an expression.

## Synopsys

```
#include "abl101.h"
  void delablexpr( Expr )
   chain_list ∗Expr;
```

## Parameters

*Expr*

Expression to delete.

## Description

**delablexpr** deletes the expression *Expr* .

## Return Value

**delablexpr** returns nothing.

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
   delablexpr( ExprAorB );
   ExprAorB = (chain_list ∗)0;
   ...
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1) ****[freeablexpr](https://linux.die.net/man/3/freeablexpr)** (3). **[delablexprnum](https://linux.die.net/man/3/delablexprnum)** (3).**

## Referenced By

**[dupablexpr](https://linux.die.net/man/3/dupablexpr)** (3)