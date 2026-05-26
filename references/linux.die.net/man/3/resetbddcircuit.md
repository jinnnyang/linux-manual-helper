---
title: "resetbddcircuit(3): resets bdd circuit - Linux man page"
source: "https://linux.die.net/man/3/resetbddcircuit"
---

# resetbddcircuit(3) - Linux man page

## Name

resetbddcircuit - resets a **bdd** circuit.

## Synopsys

```
#include "bdd101.h"
void resetbddcircuit( BddCircuit )
  bddcircuit ∗BddCircuit;
```

## Parameters

*BddCircuit*

The **bdd** circuit to reset.

## Description

**resetbddcircuit** resets the **bdd** circuit *BddCircuit* . If a null pointer is given, the default **bdd** circuit is used.

## Return Value

**resetbddcircuit** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   ...
   resetbddcircuit( (bddcircuit ∗)0 );
   ...
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1), ****[createbddcircuit](https://linux.die.net/man/3/createbddcircuit)** (3), **[destroybddcircuit](https://linux.die.net/man/3/destroybddcircuit)** (3).**