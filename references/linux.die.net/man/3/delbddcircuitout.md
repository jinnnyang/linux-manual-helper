---
title: delbddcircuitout(3) - Linux man page
source: "https://linux.die.net/man/3/delbddcircuitout"
---

# delbddcircuitout(3) - Linux man page

## Name

delbddcircuitout - deletes an output in a **bdd** circuit.

## Synopsys

```
#include "bdd101.h"
int delbddcircuitout( BddCircuit, OutputName )
  bddcircuit ∗BddCircuit;
  char       ∗OutputName;
```

## Parameters

*BddCircuit*

The **bdd** circuit.

*OutputName*

The name of the output to delete.

## Description

**delbddcircuitout** deletes the output *OutputName* in the **bdd** circuit *BddCircuit* . If a null pointer is given, the default **bdd** circuit is used. If the output *OutputName* exists, the number of external reference of the output node is decremented.

## Return Value

**delbddcircuitout** returns 1 if the output *OutputName* exist, 0 otherwise.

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
   delbddcircuitout( (bddcircuit ∗)0, "Out0" );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1) ****[searchbddcircuitout](https://linux.die.net/man/3/searchbddcircuitout)** (3), **[addbddcircuitout](https://linux.die.net/man/3/addbddcircuitout)** (3).**