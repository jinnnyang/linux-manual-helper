---
title: reorderbddsystemsimple(3) - Linux man page
source: "https://linux.die.net/man/3/reorderbddsystemsimple"
---

# reorderbddsystemsimple(3) - Linux man page

## Name

reorderbddsystemsimple - reorders the **bdd** nodes of a **bdd** system.

## Synopsys

```
#include "bdd101.h"
void reorderbddsystemsimple( BddSystem )
  bddsystem ∗BddSystem;
```

## Parameters

*BddSystem*

The **bdd** system.

## Description

**reorderbddsystemsimple** reorders all the **bdd** nodes of the **bdd** system *BddSystem* , in order to minimize the total number of **bdd** nodes. If a null pointer is given, the default **bdd** system is used.

## Return Value

**reorderbddsystemsimple** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem ∗BddSystem;
   BddSystem = createbddsystem( 100, 1000, 100, 50000 );
   ...
   reorderbddsystemsimple( BddSystem );
   ...
   destroybddsystem( BddSystem );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)