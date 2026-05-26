---
title: "notbdd(3): complements BDD - Linux man page"
source: "https://linux.die.net/man/3/notbdd"
---

# notbdd(3) - Linux man page

## Name

**notBdd** - complements a BDD

## Synopsys

```
#include "logmmm.h"
pNode notBdd(pBdd)
pNode pBdd;
```

## Parameter

*pBdd*

BDD to complement

## Description

**notBdd()** applies NOT operator to *pBdd* .

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"  
pNode nodeA;

initializeBdd(SMALL_BDD);  
nodeA = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);

displayBdd(notBdd(nodeA),1);

/* it will display  
@nodeA INDEX = 2 LOW = ONE HIGH = ZERO  
*/  
**destroyBdd** (1);

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[applybinbdd](https://linux.die.net/man/3/applybinbdd)** (3), **[applybdd](https://linux.die.net/man/3/applybdd)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[composebdd](https://linux.die.net/man/3/composebdd)** (3), **[addlistbdd](https://linux.die.net/man/3/addlistbdd)** (3), **[displaybdd](https://linux.die.net/man/3/displaybdd)** (3), **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3).

## Referenced By

**[numbernodeallbdd](https://linux.die.net/man/3/numbernodeallbdd)** (3), **[numbernodebdd](https://linux.die.net/man/3/numbernodebdd)** (3), **[simplifdczerobdd](https://linux.die.net/man/3/simplifdczerobdd)** (3), **[supportchain_listbdd](https://linux.die.net/man/3/supportchain_listbdd)** (3), **[upvarbdd](https://linux.die.net/man/3/upvarbdd)** (3)