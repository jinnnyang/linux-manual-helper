---
title: "destroybdd(3): removes BDDs system - Linux man page"
source: "https://linux.die.net/man/3/destroybdd"
---

# destroybdd(3) - Linux man page

## Name

**destroyBdd** - removes the BDDs system

## Synopsys

```
#include "logmmm.h"
void destroyBdd(level)
```

## Parameter

*level*

desallocate level

## Description

**destroyBdd()** removes the BDDs system. This function can be called only after the **initializeBdd()** function. if *level = 0* the nodes are saved and it's possible to go through the BDD for treatements that don't modify the BDD (simulation for example).

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"

initializeBdd(MEDIUM_BDD);

/* application using BDD ... */

**destroyBdd** (1);

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[initializebdd](https://linux.die.net/man/3/initializebdd)** (3), **[gcnodebdd](https://linux.die.net/man/3/gcnodebdd)** (3), **[markallbdd](https://linux.die.net/man/3/markallbdd)** (3), **[numbernodeallbdd](https://linux.die.net/man/3/numbernodeallbdd)** (3), **[resetbdd](https://linux.die.net/man/3/resetbdd)** (3).