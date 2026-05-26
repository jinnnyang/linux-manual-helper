---
title: "addbddnodelist(3): adds node in chain_list - Linux man page"
source: "https://linux.die.net/man/3/addbddnodelist"
---

# addbddnodelist(3) - Linux man page

## Name

addbddnodelist - adds a node in a *chain_list* .

## Synopsys

```
#include "bdd101.h"
chain_list ∗addbddnodelist( BddSystem, HeadList, BddNode )
  bddsystem  ∗BddSystem;
  chain_list ∗HeadList;
  bddnode    ∗BddNode;
```

## Parameters

*BddSystem*

The **bdd** system.

*HeadList*

The head of the *chain_list* .

*BddNode*

The **bdd** node to add.

## Description

**addbddnodelist** adds the node *BddNode* in the ordered list *HeadList* , in the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used. The number of external reference of *BddNode* is incremented.

## Return Value

**addbddnodelist** returns the new head of the list.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   bddnode    ∗BddNode;
   chain_list ∗BddList;
   chain_list ∗Expr;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   BddList    = (chain_list ∗)0;
   BddList = addbddnodelist( (bddsystem ∗)0, BddList,
                             addbddcircuitin( (bddcircuit ∗)0,
                                              "i0", 0, BDD_IN_MODE_FIRST ) );
   BddList = addbddnodelist( (bddsystem ∗)0, BddList,
                              addbddcircuitin( (bddcircuit ∗)0,
                                               "i1", 0, BDD_IN_MODE_FIRST );
   BddList = addbddnodelist( (bddsystem ∗)0, BddList,
                             addbddcircuitin( (bddcircuit ∗)0,
                                              "i2", 0, BDD_IN_MODE_FIRST );
   BddNode = applybddnodelist( (bddsystem ∗)0, ABL_AND, BddList );
   delbddnodelist( (bddsystem ∗)0, BddList );
   Expr = convertbddcircuitabl( (bddcircuit ∗)0, BddNode );
   /* displays (i0 and i1 and i2) */
   viewablexpr( Expr, ABL_VIEW_VHDL );
   freeablexpr( Expr );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)