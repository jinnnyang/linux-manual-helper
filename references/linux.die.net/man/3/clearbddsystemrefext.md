---
title: clearbddsystemrefext(3) - Linux man page
source: "https://linux.die.net/man/3/clearbddsystemrefext"
---

# clearbddsystemrefext(3) - Linux man page

## Name

clearbddsystemrefext - clears the external references for all **bdd** nodes.

## Synopsys

```
#include "bdd101.h"
void clearbddsystemrefext( BddSystem )
  bddsystem ΒddSystem;
```

## Parameters

*BddSystem*

The **bdd** system.

## Description

**clearbddsystemrefext** clears the external references of all the **bdd** nodes in the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**clearbddsystemrefext** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   ...
   clearbddsystemrefext( (bddsystem ∗)0 );
   ...
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1), ****[clearbddsystemref](https://linux.die.net/man/3/clearbddsystemref)** (3), **[clearbddsystemrefint](https://linux.die.net/man/3/clearbddsystemrefint)** (3).**