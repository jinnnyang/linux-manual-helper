---
title: "viewbddsystem(3): displays bdd system - Linux man page"
source: "https://linux.die.net/man/3/viewbddsystem"
---

# viewbddsystem(3) - Linux man page

## Name

viewbddsystem - displays a **bdd** system.

## Synopsys

```
#include "bdd101.h"
void viewbddsystem( BddSystem, ViewIndex )
  bddsystem ∗BddSystem;
  char       ViewIndex;
```

## Parameters

*BddSystem*

The **bdd** system to display.

*ViewIndex*

Flag to display more informations.

## Description

**viewbddsystem** displays the **bdd** system *BddSystem* . If *ViewIndex* is true, **viewbddsystem** displays also the two fields *INDEX_TO_VAR* and *VAR_TO_INDEX* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**viewbddsystem** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem ∗BddSystem;
   BddSystem = createbddsystem( 100, 1000, 100, 50000 );
   ...
   viewbddsystem( BddSystem, 0 );
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)

## Referenced By

**[viewbddsysteminfo](https://linux.die.net/man/3/viewbddsysteminfo)** (3)