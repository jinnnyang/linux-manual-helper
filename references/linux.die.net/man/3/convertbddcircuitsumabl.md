---
title: convertbddcircuitsumabl(3) - Linux man page
source: "https://linux.die.net/man/3/convertbddcircuitsumabl"
---

# convertbddcircuitsumabl(3) - Linux man page

## Name

convertbddcircuitsumabl - converts a **bdd** node to an **abl** expression.

## Synopsys

```
#include "bdd101.h"
chain_list ∗convertbddcircuitsumabl( BddCircuit, BddNode )
  bddcircuit ∗BddCircuit;
  bddnode    ∗BddNode;
```

## Parameters

*BddCircuit*

The **bdd** circuit.

*BddNode*

The **bdd** node to convert.

## Description

**convertbddcircuitsumabl** converts the **bdd** node to a non optimal **abl** expression. The *BddCircuit* is used to translate the variable nodes into atomic expressions. If a null pointer is given, the default **bdd** circuit is used.

## Return Value

**convertbddcircuitsumabl** returns a pointer to the **abl** expression translated.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   bddnode    ∗BddNode;
   chain_list ∗Expr;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   Expr = createablbinexpr( ABL_AND,
                            createablatom( "i0" ),
                            createablatom( "i1" ) );
   BddNode = addbddcircuitsumabl( BddCircuit, Expr );
   freeablexpr( Expr );
   Expr = convertbddcircuitsumabl( BddCircuit, BddNode );
   /* displays (i0 and i1) */
   viewablexpr( Expr, ABL_VIEW_VHDL );
   freeablexpr( Expr );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1), **[abl](https://linux.die.net/man/1/abl)** (1), ****[addbddcircuitabl](https://linux.die.net/man/3/addbddcircuitabl)** (3).**