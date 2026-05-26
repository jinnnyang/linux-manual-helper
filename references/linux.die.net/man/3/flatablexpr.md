---
title: "flatablexpr(3): merges operators of expression - Linux man page"
source: "https://linux.die.net/man/3/flatablexpr"
---

# flatablexpr(3) - Linux man page

## Name

flatablexpr - merges the operators of an expression

## Synopsys

```
#include "abl101.h"
void flatablexpr( Expr )
  chain_list ∗Expr;
```

## Parameters

*Expr*

Expression to flat.

## Description

**flatablexpr** merges all the common operators in *Expr* .

## Return Value

**flatablexpr** returns nothing.

## Example

```
#include "abl101.h"
  chain_list ∗Expr1;
  chain_list ∗Expr2;
  Expr1 = createbinexpr( ABL_OR,
                         createablatom( "a" ),
                         createablatom( "b" ) );
  Expr2 = createabloper( ABL_OR );
  addablhexpr( Expr2, createablatom( "c" ) );
  addablhexpr( Expr2, Expr1 );
  Expr1 = dupablexpr( Expr2 );
  flatablexpr( Expr1 );
  /* displays ((a or b) or c) (a or b or c) */
  viewablexpr( Expr2, ABL_VIEW_VHDL );
  viewablexpr( Expr1, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****[unflatablexpr](https://linux.die.net/man/3/unflatablexpr)** (3).**