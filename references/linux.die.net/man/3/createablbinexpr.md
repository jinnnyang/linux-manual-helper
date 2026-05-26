---
title: createablbinexpr(3) - Linux man page
source: "https://linux.die.net/man/3/createablbinexpr"
---

# createablbinexpr(3) - Linux man page

## Name

createablbinexpr - creates a binary operator expression.

## Synopsys

```
#include "abl101.h"
chain_list ∗createablbinexpr( Oper, Expr1, Expr2 )
  long        Oper;
  chain_list ∗Expr1;
  chain_list ∗Expr2;
```

## Parameters

*Oper*

The operator number.

*Expr1*

The first expression.

*Expr2*

The second expression.

## Description

**createablbinexpr** creates the binary operator expression *Expr1 Operator Expr2* . If the operator of *Expr1* and/or *Expr2* , and *Operator* are identicals **createablbinexpr** merges eventually the sub-expressions. The expression pointers *Expr1* and *Expr2* MUSTN'T be used after the call to this function.

## Return Value

**createablbinexpr** returns a pointer to the new operator expression.

## Errors

**"ablcreate: bad operator xx !",**

: *Operator* must be defined and must be a binary operator.

## Example

```
#include "abl101.h"
   chain_list ∗ExprA;
   chain_list ∗ExprB;
   chain_list ∗ExprAorB;
   ExprA = createablatom( "a" );
   ExprB = createablatom( "b" );
   ExprAorB  = createablbinexpr( ABL_OR, ExprA, ExprB );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1) ****[createablatom](https://linux.die.net/man/3/createablatom)** (3), **[createabloper](https://linux.die.net/man/3/createabloper)** (3), **[createablxorbinexpr](https://linux.die.net/man/3/createablxorbinexpr)** (3), **[createablunaryexpr](https://linux.die.net/man/3/createablunaryexpr)** (3), **[createablnotexpr](https://linux.die.net/man/3/createablnotexpr)** (3), **[addablhexpr](https://linux.die.net/man/3/addablhexpr)** (3), **[addablqexpr](https://linux.die.net/man/3/addablqexpr)** (3).**