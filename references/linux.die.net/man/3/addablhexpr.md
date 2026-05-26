---
title: addablhexpr(3) - Linux man page
source: "https://linux.die.net/man/3/addablhexpr"
---

# addablhexpr(3) - Linux man page

## Name

addablhexpr - adds a new argument in head of an expression.

## Synopsys

```
#include "abl101.h"
void addablhexpr( Expr1, Expr2 )
  chain_list *Expr1;
  chain_list *Expr2;
```

## Parameters

*Expr1*

First expression.

*Expr2*

Second expression.

## Description

**addablhexpr** adds *Expr2* in head of *Expr1* . The expression pointers *Expr2* MUSTN'T be used after the call to this function

## Return Value

**addablhexpr** returns nothing.

## Example

```
#include "abl101.h"
  chain_list ∗Expr;
  Expr = createabloper( ABL_OR );
  addablhexpr( Expr, createablatom( "a" ) );
  addablhexpr( Expr, createablatom( "b" ) );
  /* displays (a or b) */
  viewablexpr( Expr, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1) ****[createablatom](https://linux.die.net/man/3/createablatom)** (3), **[createabloper](https://linux.die.net/man/3/createabloper)** (3), **[createablxorbinexpr](https://linux.die.net/man/3/createablxorbinexpr)** (3), **[createablunaryexpr](https://linux.die.net/man/3/createablunaryexpr)** (3), **[createablbinexpr](https://linux.die.net/man/3/createablbinexpr)** (3), **[createablnotexpr](https://linux.die.net/man/3/createablnotexpr)** (3), **[addablqexpr](https://linux.die.net/man/3/addablqexpr)** (3).**