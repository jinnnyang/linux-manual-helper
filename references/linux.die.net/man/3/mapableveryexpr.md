---
title: mapableveryexpr(3) - Linux man page
source: "https://linux.die.net/man/3/mapableveryexpr"
---

# mapableveryexpr(3) - Linux man page

## Name

mapableveryexpr - applies a function to all operands.

## Synopsys

```
#include "abl101.h"
int mapableveryexpr( Function, Expr )
  void      (∗Function)();
  chain_list ∗Expr;
```

## Parameters

*Function*

Function name to apply to all operands.

*Expr*

Expression to scan.

## Description

**mapableveryexpr** applies *Function* to all operands of *Expr* .

## Return Value

**mapableveryexpr** returns the value of a logical AND applied on the results of the application of the function on the arguments of the expression *Expr* .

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
   mapableveryexpr( MapFunction, Expr );
   ...
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****[mapablexpr](https://linux.die.net/man/3/mapablexpr)** (3), **[mapablanyexpr](https://linux.die.net/man/3/mapablanyexpr)** (3).**