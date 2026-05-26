---
title: "initializebdd(3): initializes BDDs system - Linux man page"
source: "https://linux.die.net/man/3/initializebdd"
---

# initializebdd(3) - Linux man page

## Name

**initializeBdd** - initializes the BDDs system

## Synopsys

```
#include "logmmm.h"
void initializeBdd(size)
int size;
```

## Parameter

*size*

First size of BDD system

## Description

**initializeBdd()** initializes the BDDs system. *size* can be equal to SMALL_BDD, MEDIUM_BDD or LARGE_BDD according to the application size. This function creates the *zero* and *one* node that correspond to the 0 and 1 boolean constants.

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"

initializeBdd(MEDIUM_BDD);

dislayBdd(one);  
/* it will display  
ONE  
*/

/* application using BDD ... */

**destroyBdd** (1);

## Error

"initializeBdd : error - size out of bound" *  
size* must be included into *SMALL_BDD* and *LARGE_BDD* .

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[destroybdd](https://linux.die.net/man/3/destroybdd)** (3), **[resetbdd](https://linux.die.net/man/3/resetbdd)** (3), **[markallbdd](https://linux.die.net/man/3/markallbdd)** (3), **[numbernodeallbdd](https://linux.die.net/man/3/numbernodeallbdd)** (3).