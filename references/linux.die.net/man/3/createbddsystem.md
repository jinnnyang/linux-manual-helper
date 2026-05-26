---
title: "createbddsystem(3): creates bdd system - Linux man pagetemu"
source: "https://linux.die.net/man/3/createbddsystem"
---

# createbddsystem(3) - Linux man page

## Name

createbddsystem - creates a **bdd** system.

## Synopsys

```
#include "bdd101.h"
bddsystem ∗createbddsystem( ModelVar, ModelOper, MaxVar, MaxNode  )
  long   ModelVar;
  long   ModelOper;
  long   MaxVar;
  long   MaxNode;
```

## Parameters

*ModelVar*

Initial size of the hash table uses for a variable.

*ModelOper*

Size of the hash table uses as a cache.

*MaxVar*

Initial maximum number of variables.

*MaxNode*

Maximum nodes allowed.

## Description

**createbddsystem** creates and initializes a **bdd** system.

## Return Value

**createbddsystem** returns a pointer to the **bdd** system created.

## Errors

**"system model variable xxx error !"**

: The *ModelVar* parameter must be a positive value.

**"system model oper xxx error !"**
: The *ModelOper* parameter must be a positive value.

**"variable xxx out of range error !"**
: The *MaxVar* parameter must be less than *BDD_MAX_VAR* .

## Example

```
#include "bdd101.h"
   bddsystem ∗BddSystem;
   BddSystem = createbddsystem( 100, 1000, 100, 50000 );
   ...
   destroybddsystem( BddSystem );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1) ****resetbddsytem** (3), **destroybddsytem** (3).**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEA4ipC0piUZ7OhLlh7cLIw&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSF-R2xVfZEEVuzZXIznsgOPAefLaWLGMO3lqrL-5ZbOJ_Mzn0OtF5OqC7LFPtmbPfJNRRCq0hT6oLO191w3vvAP_D3BQ)