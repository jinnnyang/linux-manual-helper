---
title: "addbddcircuitout(3): adds output in bdd circuit - Linux man page"
source: "https://linux.die.net/man/3/addbddcircuitout"
---

# addbddcircuitout(3) - Linux man page

## Name

addbddcircuitout - adds an output in a **bdd** circuit.

## Synopsys

```
#include "bdd101.h"
bddnode ∗addbddcircuitout( BddCircuit, OutputName, BddNode )
  bddcircuit ∗BddCircuit;
  char       ∗OutputName;
  bddnode    ∗BddNode;
```

## Parameters

*BddCircuit*

The **bdd** circuit.

*OutputName*

The name of the output.

*BddNode*

The **bdd** node of the output.

## Description

**addbddcircuitout** adds *BddNode* as an output *OutputName* in the **bdd** circuit *BddCircuit* . If a null pointer is given, the default **bdd** circuit is used. If the output *OutputName* exists already, the number of external reference of the old node is decremented, and the output node is replaced by the new one.

## Return Value

**addbddcircuitout** returns the node *BddNode* with its number of external reference incremented.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   bddnode    ∗BddNode;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   ...
   addbddcircuitout( (bddcircuit ∗)0, "Out0", BddNode );
   ...
   BddNode = searchbddcircuitout( (bddcircuit ∗)0, "Out0" );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1) ****[searchbddcircuitout](https://linux.die.net/man/3/searchbddcircuitout)** (3).**

## Referenced By

**[delbddcircuitout](https://linux.die.net/man/3/delbddcircuitout)** (3)