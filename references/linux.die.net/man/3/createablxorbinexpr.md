---
title: createablxorbinexpr(3) - Linux man page
source: "https://linux.die.net/man/3/createablxorbinexpr"
---

# createablxorbinexpr(3) - Linux man page

## Name

createablxorbinexpr - creates an 'xor' or 'xnor' operator expression.

## Synopsys

```
#include "abl101.h"
chain_list *createablxorbinexpr( Oper, Expr1, Expr2 )
  long        Oper;
  chain_list ∗Expr1;
  chain_list ∗Expr2;
```

## Parameters

*Oper*

Operator ABL_XOR or ABL_NXOR.

*Expr1*

First expression.

*Expr2*

Second expression.

## Description

**createablxorbinexpr** creates a binary 'xor' or 'xnor' operator expression with the 'and', 'or' form. **createablbinexpr** simplifies eventually the sub-expressions. The expression pointers *Expr1* and *Expr2* MUSTN'T be used after the call to this function.

## Return Value

**createablxorbinexpr** returns a pointer to the new operator expression.

## Errors

**"ablcreate: bad operator xx !",**

: *Operator* must be ABL_XOR or ABL_NXOR.

## Example

```
#include "abl101.h"
   chain_list ∗ExprA;
   chain_list ∗ExprB;
   chain_list ∗ExprAxorB;
   ExprA = createablatom( "a" );
   ExprB = createablatom( "b" );
   ExprAxorB  = createablxorbinexpr( ABL_XOR, ExprA, ExprB );
   /* displays (a and (not b) or (b and (not a)) */
   viewablexpr( ExprAxorB, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1) **[abl](https://linux.die.net/man/1/abl)** (1) ****[createablatom](https://linux.die.net/man/3/createablatom)** (3), **[createabloper](https://linux.die.net/man/3/createabloper)** (3), **[createablbinexpr](https://linux.die.net/man/3/createablbinexpr)** (3), **[createablunaryexpr](https://linux.die.net/man/3/createablunaryexpr)** (3), **[createablnotexpr](https://linux.die.net/man/3/createablnotexpr)** (3), **[addablhexpr](https://linux.die.net/man/3/addablhexpr)** (3), **[addablqexpr](https://linux.die.net/man/3/addablqexpr)** (3).**