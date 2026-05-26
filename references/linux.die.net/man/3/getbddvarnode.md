---
title: "getbddvarnode(3): gives bdd node of variable - Linux man page"
source: "https://linux.die.net/man/3/getbddvarnode"
---

# getbddvarnode(3) - Linux man page

## Name

getbddvarnode - gives the **bdd** node of a variable.

## Synopsys

```
#include "bdd101.h"
bddnode ∗getbddvarnode( BddSystem, Variable )
  bddsystem ∗BddSystem;
  bddvar     Variable;
```

## Parameters

*BddSystem*

The **bdd** system.

*Variable*

The variable number.

## Description

**getbddvarnode** gives the **bdd** node of the variable number *Variable* , in the **bdd** system BddSystem. If a null pointer is given, the default **bdd** system is used.

## Return Value

**getbddvarnode** returns a pointer to the variable **bdd** node.

## Errors

**"variable xxx out of range, error !"**

: The *Variable* parameter must be less or equal to the *BddSystem->NUMBER_VAR* field.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddnode    ∗BddNode;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   addbddvar( (bddsystem ∗)0, 0 );
   BddNode = getbddvarnode( (bddsystem ∗)0, 0 );
   ...
   destroybddsystem( (bddsystem ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)