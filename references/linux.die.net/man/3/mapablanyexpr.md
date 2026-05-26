---
title: mapablanyexpr(3) - Linux man page
source: "https://linux.die.net/man/3/mapablanyexpr"
---

# mapablanyexpr(3) - Linux man page

## Name

mapablanyexpr - applies a function to all operands.

## Synopsys

```
#include "abl101.h"
int mapablanyexpr( Function, Expr )
  void      (∗Function)();
  chain_list ∗Expr;
```

## Parameters

*Function*

Function name to apply to all operands.

*Expr*

Expression to scan.

## Description

**mapablanyexpr** applies *Function* to all operands of *Expr* .

## Return Value

**mapablanyexpr** returns the value of a logical OR applied on the results of the application of the function on the arguments of an operator expression.

## Example

```
#include "abl101.h"
   int MapFunction( MapExpr )
     chain_list ∗MapExpr;
   {
     if ( ABL_ATOM( MapExpr ) )
     {
       if ( ABL_ATOM_VALUE( MapExpr ) == getablatomzero() )
       {
         return( 1 );
       }
     }
     return( 0 );
   }
   ...
   chain_list ∗Expr;
   ...
   mapablanyexpr( MapFunction, Expr );
   ...
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****[mapablexpr](https://linux.die.net/man/3/mapablexpr)** (3), **[mapableveryexpr](https://linux.die.net/man/3/mapableveryexpr)** (3).**