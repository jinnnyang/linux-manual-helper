---
title: simplifdczerobdd(3) - Linux man page
source: "https://linux.die.net/man/3/simplifdczerobdd"
---

# simplifdczerobdd(3) - Linux man page

## Name

**simplifDcZeroBdd** - simplifies a BDD with don't cares on its off-set part

## Synopsys

```
#include "logmmm.h"
pNode simplifDcZeroBdd(pBdd1,pBdd2)
pNode pBdd1;
pNode pBdd2;
```

## Parameters

*pBdd1*

BDD to simplify

*pBdd2*

"don't care" function

## Description

**simplifDcZeroBdd()** simplifies *pBdd1* with *pBdd2* . *pBdd2* must be included imperatively in the off-set part of pBdd1. This function returns a BDD that depends to the order of the BDD.

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"  
pNode nodeA,NodeB;  
pNode res,res1,res2;

initializeBdd(SMALL_BDD);  
nodeA = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);  
nodeB = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);
res1 = applyBinBdd(OR,nodeA,nodeB);

/* res1 = (OR a b) */

res2 = applyBinBdd(NOR,nodeA,nodeB);

/* res2 = (NOR a b) */

res = simplifDcZeroBdd(res1,res2);

/* res1 and res2 = 0 */
displayBdd(res,1);

/* it will display  
@res ONE  
*/  
**destroyBdd** (1);

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[simplifdconebdd](https://linux.die.net/man/3/simplifdconebdd)** (3), **[applybdd](https://linux.die.net/man/3/applybdd)** (3), **[notbdd](https://linux.die.net/man/3/notbdd)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[applybinbdd](https://linux.die.net/man/3/applybinbdd)** (3), **[addlistbdd](https://linux.die.net/man/3/addlistbdd)** (3), **[displaybdd](https://linux.die.net/man/3/displaybdd)** (3), **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3).