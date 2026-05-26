---
title: "mapablexpr(3): applies function to all operands - Linux man page"
source: "https://linux.die.net/man/3/mapablexpr"
---

# mapablexpr(3) - Linux man page

## Name

mapablexpr - applies a function to all operands.

## Synopsys

```
#include "abl101.h"
void mapablexpr( Function, Expr )
  void      (∗Function)();
  chain_list ∗Expr;
```

## Parameters

*Function*

Function name to apply to all operands.

*Expr*

Expression to scan.

## Description

**mapablexpr** applies *Function* to all operands of *Expr* .

## Return Value

**mapablexpr** returns nothing.

## Example

```
#include "abl101.h"
   void MapFunction( MapExpr )
     chain_list ∗MapExpr;
   {
     if ( ABL_ATOM( MapExpr ) )
     {
       printf( stdout, "%s", ABL_ATOM_VALUE( MapExpr ) );
     }
     else
     {
       mapablexpr( MapFunction, MapExpr );
     }
   }
   ...
   chain_list ∗Expr;
   ...
   mapablexpr( MapFunction, Expr );
   ...
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)

## Referenced By

**[mapablanyexpr](https://linux.die.net/man/3/mapablanyexpr)** (3), **[mapableveryexpr](https://linux.die.net/man/3/mapableveryexpr)** (3)