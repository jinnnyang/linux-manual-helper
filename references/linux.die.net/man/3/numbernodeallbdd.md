---
title: numbernodeallbdd(3) - Linux man page
source: "https://linux.die.net/man/3/numbernodeallbdd"
---

# numbernodeallbdd(3) - Linux man page

## Name

**numberNodeAllBdd** - count the number of nodes used in the BDD system

## Synopsys

```
#include "logmmm.h"
int numberNodeAllBdd()
```

## Description

**numberNodeAllBdd()** count the number of the nodes that are used in the BDD system

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"  
pNode nodeA,nodeB,nodeC;  
pNode res;  
chain_list *pt;

initializeBdd(SMALL_BDD);  
nodeA = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);  
nodeB = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);  
nodeC = **createNodeTermBdd** (4);  
pt = NULL;  
pt = addListBdd(pt,nodeA);  
pt = addListBdd(pt,nodeB);  
pt = addListBdd(pt,nodeC);  
res = applyBdd(OR,pt);  
printf("number of nodes = %d",numberNodeAllBdd());

/* it will display  
number of nodes = 5  
*/  
**destroyBdd** (1);

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[addlistbdd](https://linux.die.net/man/3/addlistbdd)** (3), **[numbernodebdd](https://linux.die.net/man/3/numbernodebdd)** (3), **[notbdd](https://linux.die.net/man/3/notbdd)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[composebdd](https://linux.die.net/man/3/composebdd)** (3), **[displaybdd](https://linux.die.net/man/3/displaybdd)** (3), **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3).

## Referenced By

**[destroybdd](https://linux.die.net/man/3/destroybdd)** (3), **[initializebdd](https://linux.die.net/man/3/initializebdd)** (3), **[markallbdd](https://linux.die.net/man/3/markallbdd)** (3), **[markbdd](https://linux.die.net/man/3/markbdd)** (3), **[resetbdd](https://linux.die.net/man/3/resetbdd)** (3)