---
title: simplifdconebdd(3) - Linux man page
source: "https://linux.die.net/man/3/simplifdconebdd"
---

# simplifdconebdd(3) - Linux man page

## Name

**simplifDcOneBdd** - simplifies a BDD with don't cares on its on-set part

## Synopsys

```
#include "logmmm.h"
pNode simplifDcOneBdd(pBdd1,pBdd2)
pNode pBdd1;
pNode pBdd2;
```

## Parameters

*pBdd1*

BDD to simplify

*pBdd2*

"don't care" function

## Description

**simplifDcOneBdd()** simplifies *pBdd1* with *pBdd2* . *pBdd2* must be included imperatively in the on-set part of pBdd1. This function returns a BDD that depends to the order of the BDD.

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"  
pNode nodeA,nodeB;  
pNode res,res1,res2;

initializeBdd(SMALL_BDD);  
nodeA = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);  
nodeB = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);
res1 = applyBinBdd(XOR,nodeA,nodeB);

/* res1 = (XOR a b) */

res2 = applyBinBdd(AND,notBdd(nodeA),nodeB);

/* res2 = (AND (not a) b) */

res = simplifDcOneBdd(res1,res2);

/* res1 and res2 = res2 */
/* res = (AND a (not b)) */  
**destroyBdd** (1);

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[simplifdczerobdd](https://linux.die.net/man/3/simplifdczerobdd)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[composebdd](https://linux.die.net/man/3/composebdd)** (3), **[upvarbdd](https://linux.die.net/man/3/upvarbdd)** (3).