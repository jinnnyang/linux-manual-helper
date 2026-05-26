---
title: simpdupablexpr(3) - Linux man page
source: "https://linux.die.net/man/3/simpdupablexpr"
---

# simpdupablexpr(3) - Linux man page

## Name

simpdupablexpr - duplicates and simplies an expression.

## Synopsys

```
#include "abl101.h"
chain_list ∗simpdupablexpr( Expr )
  chain_list ∗Expr;
```

## Parameters

*Expr*

Expression to simplfy.

## Description

**simpdupablexpr** simplifies *Expr* .

## Return Value

**simpdupablexpr** returns a pointer to the simplied expression.

## Example

```
#include "abl101.h"
  chain_list ∗Expr;
  chain_list ∗ExprSimp;
  Expr = createablbinexpr( ABL_AND,
                           createablatom( "'0'" ),
                           createablatom( "'1'" ) );
  ExprSimp = simpdupablexpr( Expr );
  /* displays ('0' and '1')  '0' */
  viewablexpr( Expr, ABL_VIEW_VHDL );
  viewablexpr( ExprSimp, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****simpdupablexpr** (3).**

## Referenced By

**[simpablexpr](https://linux.die.net/man/3/simpablexpr)** (3)