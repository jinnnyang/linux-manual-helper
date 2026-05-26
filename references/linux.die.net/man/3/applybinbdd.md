---
title: "applybinbdd(3): applies operator to two BDD - Linux man page"
source: "https://linux.die.net/man/3/applybinbdd"
---

# applybinbdd(3) - Linux man page

## Name

**applyBinBdd** - applies an operator to two BDD.

## Synopsys

```
#include "logmmm.h"
pNode applyBinBdd(oper,pBdd1,pBdd2)
short oper;
pNode pBdd1;
pNode pBdd2;
```

## Parameters

*oper*

operator number to apply (OR,AND,XOR,NAND,NOR,NXOR)

*pBdd1*

first argument

*pBdd2*

second argument

## Description

**applyBinBdd()** applies *oper* to *pBdd1* and *pBdd2* . This function provides the basic method for creating the representation of a boolean function.

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"  
pNode nodeA,nodeB;  
pNode res;

initializeBdd(SMALL_BDD);  
nodeA = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);  
nodeB = **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3);  
res = applyBinBdd(OR,nodeA,nodeB);  
displayBdd(res,1);

/* it will display  
@res INDEX = 3 LOW = @nodeA HIGH = ONE  
@nodeA INDEX = 2 LOW = ZERO HIGH = ONE  
*/  
**destroyBdd** (1);

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[applybdd](https://linux.die.net/man/3/applybdd)** (3), **[notbdd](https://linux.die.net/man/3/notbdd)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[composebdd](https://linux.die.net/man/3/composebdd)** (3), **[addlistbdd](https://linux.die.net/man/3/addlistbdd)** (3), **[displaybdd](https://linux.die.net/man/3/displaybdd)** (3), **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3).

## Referenced By

**[simplifdczerobdd](https://linux.die.net/man/3/simplifdczerobdd)** (3), **[upvarbdd](https://linux.die.net/man/3/upvarbdd)** (3)