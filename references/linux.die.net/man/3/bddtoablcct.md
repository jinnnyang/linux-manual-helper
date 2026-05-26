---
title: bddtoablcct(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/bddtoablcct"
---

# bddtoablcct(3) - Linux man page

## Name

**bddToAblCct** - converts a BDD into an ABL within a circuit

## Synopsys

```
#include "logmmm.h"
chain_list *bddToAblCct(pC,pBdd)
pCircuit pC;
pNode pBdd;
```

## Parameters

*pC*

Circuit in which is made the conversion

*pBdd*

BDD to convert

## Description

**bddToAblCct()** converts *pBdd* into an expression. This function returns a result that depends from the ordering of the primary input. This function provides the basic method for the logical optimizer called in BOP.

## Example

#include "mutnnn.h"

/* mbk utilities */
#include "logmmm.h"  
chain_list *expr;  
pNode res;  
pCircuit pC;

initializeBdd(SMALL_BDD);  
pC = initializeCct("circuit 1",10,10);

addInputCct(pC,"a");  
addInputCct(pC,"b");

/* let's suppose that res = (OR a b) */

expr = bddToAblCct(pC,applyBinBdd(OR,  
createNodeTermBdd(searchInputCct(pC,"a"))),  
createNodeTermBdd(searchInputCct(pC,"b")));  
displayExpr(expr);

/* it will display  
(OR a b)  
*/

destroyCct(pC);  
**destroyBdd** (1);

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **[bdd](https://linux.die.net/man/1/bdd)** (1), **[abl](https://linux.die.net/man/1/abl)** (1), **[abltobddcct](https://linux.die.net/man/3/abltobddcct)** (3).

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEILdmR436FJ_M4Ov9BpIBgM&pixel=true) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT5pDo72h3LT9wkkhHGslfzy3U-sxYFlT41vxQf24l7ZULfo4_YWIMTqUr4WkDCPvG7Cs3XBXg9SEfKhrdPQZP3Y06OCA)