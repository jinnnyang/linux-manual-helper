---
title: createabloper(3) - Linux man page
source: "https://linux.die.net/man/3/createabloper"
---

# createabloper(3) - Linux man page

## Name

createabloper - creates the head of an operator expression.

## Synopsys

```
#include "abl101.h"
 chain_list ∗createabloper( Oper )
  long Oper;
```

## Parameters

*Oper*

The operator number.

## Description

**createabloper** creates the head of an operator expression. Arguments can be added to this expression with the *addablhexpr* and *addablqexpr* functions. *Operator* can take the following values ABL_AND, ABL_OR, ABL_AND, ABL_XOR, ABL_NOT, ABL_NOR, ABL_NAND, ABL_NXOR, ABL_STABLE, ABL_AF, ABL_AG, ABL_AX, ABL_AU, ABL_EF, ABL_EG, ABL_EX, ABL_EU.

## Return Value

**createabloper** returns a pointer to the new operator expression.

## Errors

**"ablcreate: bad operator xx !",**

: The operator number must be defined.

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

**[abl](https://linux.die.net/man/1/abl)** (1) ****[createablatom](https://linux.die.net/man/3/createablatom)** (3), **[createablnotexpr](https://linux.die.net/man/3/createablnotexpr)** (3), **[createablbinexpr](https://linux.die.net/man/3/createablbinexpr)** (3), **[createablunaryexpr](https://linux.die.net/man/3/createablunaryexpr)** (3), **[createablxorbinexpr](https://linux.die.net/man/3/createablxorbinexpr)** (3), **[addablhexpr](https://linux.die.net/man/3/addablhexpr)** (3), **[addablqexpr](https://linux.die.net/man/3/addablqexpr)** (3).**