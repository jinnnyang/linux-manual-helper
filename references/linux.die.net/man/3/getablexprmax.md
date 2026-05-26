---
title: getablexprmax(3) - Linux man page
source: "https://linux.die.net/man/3/getablexprmax"
---

# getablexprmax(3) - Linux man page

## Name

getablexprmax - applies a function to all operands.

## Synopsys

```
#include "abl101.h"
chain_list ∗getablexprmax( Function, Expr )
  int       (∗Function)();
  chain_list ∗Expr;
```

## Parameters

*Function*

Cost function.

*Expr*

Expression to scan.

## Description

**getablexprmax** applies the cost function *Function* to all operands of *Expr* .

## Return Value

**getablexprmax** returns the operand for which unction gives the maximum cost. The expression pointer returned MUSTN'T be modified after the call to this function.

## Errors

getablexprmax error ...

## Example

```
#include "abl101.h"
    int MapFunction( MapExpr )
      chain_list ∗MapExpr;
    {
      return( getabldepthexpr( MapExpr ) );
    }
    ...
    chain_list ∗Expr;
    chain_list ∗Expr1;
    Expr = createablbinexpr( ABL_AND,
                             createablatom( "a" ),
                             createablatom( "b" ) );
   Expr1 = getablexprmax( MapFunction, Expr );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)