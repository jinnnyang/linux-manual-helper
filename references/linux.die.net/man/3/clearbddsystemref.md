---
title: clearbddsystemref(3) - Linux man page
source: "https://linux.die.net/man/3/clearbddsystemref"
---

# clearbddsystemref(3) - Linux man page

## Name

clearbddsystemref - clears the references for all **bdd** nodes.

## Synopsys

```
#include "bdd101.h"
void clearbddsystemref( BddSystem )
  bddsystem ΒddSystem;
```

## Parameters

*BddSystem*

The **bdd** system.

## Description

**clearbddsystemref** clears the internal and external references of all the **bdd** nodes in the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**clearbddsystemref** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   ...
   clearbddsystemref( (bddsystem ∗)0 );
   ...
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1), ****[clearbddsystemrefint](https://linux.die.net/man/3/clearbddsystemrefint)** (3), **[clearbddsystemrefext](https://linux.die.net/man/3/clearbddsystemrefext)** (3).**