---
title: "viewbddcircuit(3): displays bdd circuit - Linux man page"
source: "https://linux.die.net/man/3/viewbddcircuit"
---

# viewbddcircuit(3) - Linux man page

## Name

viewbddcircuit - displays a **bdd** circuit.

## Synopsys

```
#include "bdd101.h"
void viewbddcircuit( BddCircuit, ViewIndex )
  bddcircuit ∗BddCircuit;
  char       ViewName;
```

## Parameters

*BddCircuit*

The **bdd** circuit to display.

*ViewName*

Flag to display more informations.

## Description

**viewbddcircuit** displays the **bdd** circuit *BddCircuit* . If *ViewName* is true, **viewbddcircuit** displays also the field *NAME_IN* . If a null pointer is given, the default **bdd** circuit is used.

## Return Value

**viewbddcircuit** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   ...
   viewbddcircuit( (bddcircuit ∗)0, 0 );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)