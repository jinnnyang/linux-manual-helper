---
title: "simpablexpr(3): simplies expression - Linux man page"
source: "https://linux.die.net/man/3/simpablexpr"
---

# simpablexpr(3) - Linux man page

## Name

simpablexpr - simplies an expression.

## Synopsys

```
#include "abl101.h"
chain_list ∗simpablexpr( Expr )
  chain_list ∗Expr;
```

## Parameters

*Expr*

Expression to simplfy.

## Description

**simpablexpr** simplifies *Expr* . The expression pointer *Expr* MUSTN'T be used after the call to this function.

## Return Value

**simpablexpr** returns a pointer to the simplied expression.

## Example

```
#include "abl101.h"
  chain_list ∗Expr;
  Expr = createablbinexpr( ABL_AND,
                           createablatom( "'0'" ),
                           createablatom( "'1'" ) );
  Expr = simpablexpr( Expr );
  /* displays '0' */
  viewablexpr( Expr, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****[simpdupablexpr](https://linux.die.net/man/3/simpdupablexpr)** (3).**