---
title: "destroybddcircuit(3): destroys bdd circuit - Linux man page"
source: "https://linux.die.net/man/3/destroybddcircuit"
---

# destroybddcircuit(3) - Linux man page

## Name

destroybddcircuit - destroys a **bdd** circuit.

## Synopsys

```
#include "bdd101.h"
 void destroybddcircuit( BddCircuit )
  bddcircuit ∗BddCircuit;
```

## Parameters

*BddCircuit*

The **bdd** circuit to destroy.

## Description

**destroybddcircuit** destroys the **bdd** circuit *BddCircuit* . If a null pointer is given, the default **bdd** circuit is used.

## Return Value

**destroybddcircuit** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   ...
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)

## Referenced By

**[createbddcircuit](https://linux.die.net/man/3/createbddcircuit)** (3), **[resetbddcircuit](https://linux.die.net/man/3/resetbddcircuit)** (3)