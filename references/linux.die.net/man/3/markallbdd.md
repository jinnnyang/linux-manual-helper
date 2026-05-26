---
title: "markallbdd(3): marks all nodes of BDDs system - Linux man page"
source: "https://linux.die.net/man/3/markallbdd"
---

# markallbdd(3) - Linux man page

## Name

**markAllBdd** - marks all the nodes of the BDDs system

## Synopsys

```
#include "logmmm.h"
void markAllBdd(value)
short value;
```

## Parameter

*value*

value to assign

## Description

**markAllBdd()** assigns to *value* the marks of all the nodes used in the BDDs system.

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[markbdd](https://linux.die.net/man/3/markbdd)** (3), **[numbernodebdd](https://linux.die.net/man/3/numbernodebdd)** (3), **[numbernodeallbdd](https://linux.die.net/man/3/numbernodeallbdd)** (3), **[supportchain_listbdd](https://linux.die.net/man/3/supportchain_listbdd)** (3).

## Referenced By

**[destroybdd](https://linux.die.net/man/3/destroybdd)** (3), **[gcnodebdd](https://linux.die.net/man/3/gcnodebdd)** (3), **[initializebdd](https://linux.die.net/man/3/initializebdd)** (3), **[resetbdd](https://linux.die.net/man/3/resetbdd)** (3)