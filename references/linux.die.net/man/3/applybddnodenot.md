---
title: "applybddnodenot(3): complements bdd - Linux man page"
source: "https://linux.die.net/man/3/applybddnodenot"
---

# applybddnodenot(3) - Linux man page

## Name

applybddnodenot - complements a **bdd** .

## Synopsys

```
#include "bdd101.h"
bddnode ∗applybddnodenot( BddSystem, BddNode )
  bddsystem ∗BddSystem;
  bddnode   ∗BddNode;
```

## Parameters

*BddSystem*

The **bdd** system.

*BddNode*

The **bdd** node to complement.

## Description

**applybddnodenot** complements *BddNode* in the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**applybddnodenot** returns a pointer to the resulting **bdd** node with its number of external reference incremented.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   bddnode    ∗BddNode;
   chain_list ∗Expr;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   addbddcircuitin( (bddcircuit ∗)0, "i0", 0, BDD_IN_MODE_FIRST );
   addbddcircuitin( (bddcircuit ∗)0, "i1", 0, BDD_IN_MODE_FIRST );
   BddNode = applybddnode( (bddsystem ∗)0,
                           ABL_AND,
                           searchbddcircuitin( (bddcircuit ∗)0, "i0" ),
                           searchbddcircuitin( (bddcircuit ∗)0, "i1" ) );
   BddNode = applybddnodenot( (bddsystem ∗)0, decbddrefext( BddNode ) );
   Expr = convertbddcircuitabl( (bddcircuit ∗)0, BddNode );
   /* displays (i0 nand i1) */
   viewablexpr( Expr, ABL_VIEW_VHDL );
   freeablexpr( Expr );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)