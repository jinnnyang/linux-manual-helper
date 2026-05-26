---
title: addbddvarfirst(3) - Linux man page
source: "https://linux.die.net/man/3/addbddvarfirst"
---

# addbddvarfirst(3) - Linux man page

## Name

addbddvarfirst - adds a new variable, before all others.

## Synopsys

```
#include "bdd101.h"
bddnode ∗addbddvarfirst( BddSystem )
  bddsystem ∗BddSystem;
```

## Parameters

*BddSystem*

The **bdd** system.

## Description

**addbddvarfirst** creates a new variable, with the number 0, in the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**addbddvarfirst** returns a pointer to the **bdd** node of the new variable.

## Errors

**"no more variables, error !"**

: There is no variable number left.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddnode    ∗BddNode;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddNode = addbddvarfirst( (bddsystem ∗)0 );
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)