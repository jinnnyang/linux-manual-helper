---
title: incbddrefint(3) - Linux man page
source: "https://linux.die.net/man/3/incbddrefint"
---

# incbddrefint(3) - Linux man page

## Name

incbddrefint - increments the internal reference of a **bdd** node.

## Synopsys

```
#include "bdd101.h"
bddnode ∗incbddrefint( BddNode )
  bddnode ∗BddNode;
```

## Parameters

*BddNode*

The **bdd** node.

## Description

**incbddrefint** increments the number of internal reference of the **bdd** node *BddNode* .

## Return Value

**incbddrefint** returns the *BddNode* pointer.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   bddnode    ∗BddNode;
   chain_list ∗Expr;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   BddNode = addbddcircuitin( (bddcircuit ∗)0, "i0", 0, BDD_IN_MODE_FIRST );
   BddNode = addbddnode( (bddsystem ∗)0, BddNode->INDEX, BddNode->LOW, BddNode->HIGH );
   Expr = convertbddcircuitabl( (bddcircuit ∗)0, BddNode );
   incbddrefint( BddNode );
   /* displays Node VAR: 0  INDEX: 2  MARK: 0  REF_EXT: 1  REF_INT: 1 */
   viewbddnode( (bddsystem ∗)0, BddNode );
   /* displays (not i0) */
   viewablexpr( Expr, ABL_VIEW_VHDL );
   freeablexpr( Expr );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)