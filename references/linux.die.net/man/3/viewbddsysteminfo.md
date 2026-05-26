---
title: viewbddsysteminfo(3) - Linux man page
source: "https://linux.die.net/man/3/viewbddsysteminfo"
---

# viewbddsysteminfo(3) - Linux man page

## Name

viewbddsysteminfo - displays statistical informations.

## Synopsys

```
#include "bdd101.h"
void viewbddsysteminfo( BddSystem )
  bddsystem ∗BddSystem;
```

## Parameters

*BddSystem*

The **bdd** system to examines.

## Description

**viewbddsysteminfo** provides statistical informations on the **bdd** system *BddSystem* , for example the perfomance of the different caches. If a null pointer is given, the default **bdd** system is used.

## Return Value

**viewbddsysteminfo** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem ∗BddSystem;
   BddSystem = createbddsystem( 100, 1000, 100, 50000 );
   ...
   viewbddsysteminfo( BddSystem );
   destroybddsystem( BddSystem );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1) ****[viewbddsystem](https://linux.die.net/man/3/viewbddsystem)** (3).**