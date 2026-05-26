---
title: clearbddsystemrefint(3) - Linux man page
source: "https://linux.die.net/man/3/clearbddsystemrefint"
---

# clearbddsystemrefint(3) - Linux man page

## Name

clearbddsystemrefint - clears the internal references for all **bdd** nodes.

## Synopsys

```
#include "bdd101.h"
void clearbddsystemrefint( BddSystem )
  bddsystem ΒddSystem;
```

## Parameters

*BddSystem*

The **bdd** system.

## Description

**clearbddsystemrefint** clears the internal references of all the **bdd** nodes in the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**clearbddsystemrefint** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   ...
   clearbddsystemrefint( (bddsystem ∗)0 );
   ...
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1), ****[clearbddsystemref](https://linux.die.net/man/3/clearbddsystemref)** (3), **[clearbddsystemrefext](https://linux.die.net/man/3/clearbddsystemrefext)** (3).**