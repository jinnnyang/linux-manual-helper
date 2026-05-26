---
title: "resetbddsystem(3): resets bdd system - Linux man page"
source: "https://linux.die.net/man/3/resetbddsystem"
---

# resetbddsystem(3) - Linux man page

## Name

resetbddsystem - resets a **bdd** system.

## Synopsys

```
#include "bdd101.h"
void resetbddsystem( BddSystem )
  bddsystem ∗BddSystem;
```

## Parameters

*BddSystem*

The **bdd** system to reset.

## Description

**resetbddsystem** resets the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**resetbddsystem** returns nothing.

## Example

```
#include "bdd101.h"
   bddsystem ∗BddSystem;
   BddSystem = createbddsystem( 100, 1000, 100, 50000 );
   ...
   resetbddsystem( (bddsystem ∗)0 );
   destroybddsystem( BddSystem );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1) ****createbddsytem** (3), **destroybddsytem** (3).**