---
title: "destroybddsystem(3): destroys bdd system - Linux man page"
source: "https://linux.die.net/man/3/destroybddsystem"
---

# destroybddsystem(3) - Linux man page

## Name

destroybddsystem - destroys a **bdd** system.

## Synopsys

```
#include "bdd101.h"
  void destroybddsystem( BddSystem )
  bddsystem ∗BddSystem;
```

## Parameters

*BddSystem*

The **bdd** system to destroy.

## Description

**destroybddsystem** destroys the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**destroybddsystem** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem ∗BddSystem;
   BddSystem = createbddsystem( 100, 1000, 100, 50000 );
   ...
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)