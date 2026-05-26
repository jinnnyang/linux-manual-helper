---
title: createnodetermbdd(3) - Linux man page
source: "https://linux.die.net/man/3/createnodetermbdd"
---

# createnodetermbdd(3) - Linux man page

## Name

**createNodeTermBdd** - creates a terminal node of variable.

## Synopsys

```
#include "logmmm.h"
pNode createNodeTermBdd(index)
short index;
```

## Parameter

*index*

associated index

## Description

**createNodeTermBdd()** creates a terminal node corresponding to *index* . Because of reduction table, this function always returns the same *pNode* for a given *index* . 0 and 1 *index* are reserved to the *zero* and *one* nodes.

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"  
pNode nodeA;

initializeBdd(SMALL_BDD);  
nodeA = **createNodeTermBdd** (3);  
displayBdd(nodeA,1);

/* it will display  
@nodeA INDEX = 2 LOW = ZERO HIGH = ONE  
*/
nodeA = **createNodeTermBdd** (3);

/* nodeA doesn't change */
**destroyBdd** (1);

## Error

"createNodeTermBdd : error - index < 2" *  
index* must be strictly higher than 1.

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[applybinbdd](https://linux.die.net/man/3/applybinbdd)** (3), **[applybdd](https://linux.die.net/man/3/applybdd)** (3), **[addlistbdd](https://linux.die.net/man/3/addlistbdd)** (3), **[displaybdd](https://linux.die.net/man/3/displaybdd)** (3), **[notbdd](https://linux.die.net/man/3/notbdd)** (3).

## Referenced By

**[composebdd](https://linux.die.net/man/3/composebdd)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[gcnodebdd](https://linux.die.net/man/3/gcnodebdd)** (3), **[numbernodeallbdd](https://linux.die.net/man/3/numbernodeallbdd)** (3), **[numbernodebdd](https://linux.die.net/man/3/numbernodebdd)** (3), **[simplifdconebdd](https://linux.die.net/man/3/simplifdconebdd)** (3), **[simplifdczerobdd](https://linux.die.net/man/3/simplifdczerobdd)** (3), **[supportchain_listbdd](https://linux.die.net/man/3/supportchain_listbdd)** (3), **[upvarbdd](https://linux.die.net/man/3/upvarbdd)** (3)