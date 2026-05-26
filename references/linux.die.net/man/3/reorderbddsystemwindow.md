---
title: reorderbddsystemwindow(3) - Linux man page
source: "https://linux.die.net/man/3/reorderbddsystemwindow"
---

# reorderbddsystemwindow(3) - Linux man page

## Name

reorderbddsystemwindow - reorders the **bdd** nodes of a **bdd** system.

## Synopsys

```
#include "bdd101.h"
void reorderbddsystemwindow( BddSystem )
  bddsystem ∗BddSystem;
```

## Parameters

*BddSystem*

The **bdd** system.

## Description

**reorderbddsystemwindow** reorders all the **bdd** nodes of the **bdd** system *BddSystem* , in order to minimize the total number of **bdd** nodes. If a null pointer is given, the default **bdd** system is used.

## Return Value

**reorderbddsystemwindow** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem ∗BddSystem;
   BddSystem = createbddsystem( 100, 1000, 100, 50000 );
   ...
   reorderbddsystemwindow( BddSystem );
   ...
   destroybddsystem( BddSystem );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)