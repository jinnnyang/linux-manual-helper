---
title: "createbddcircuit(3): creates bdd circuit - Linux man pagetemu"
source: "https://linux.die.net/man/3/createbddcircuit"
---

# createbddcircuit(3) - Linux man page

## Name

createbddcircuit - creates a **bdd** circuit.

## Synopsys

```
#include "bdd101.h"
  bddcircuit ∗createbddcircuit( Name, NumberIn, NumberOut, BddSystem )
  char      ∗Name;
  long       NumberIn;
  long       NumberOut;
  bddsystem ∗BddSystem;
```

## Parameters

*Name*

Name of the **bdd** circuit.

*NumberIn*

Number of inputs.

*NumberOut*

Number of outputs.

*BddSystem*

The **bdd** system to work on.

## Description

**createbddcircuit** creates a **bdd** circuit with the name *Name* , with *NumberIn* inputs, and *NumberOut* outputs. This **bdd** circuit will use the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**createbddcircuit** returns a pointer to the **bdd** circuit created.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   ...
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1), ****[resetbddcircuit](https://linux.die.net/man/3/resetbddcircuit)** (3), **[destroybddcircuit](https://linux.die.net/man/3/destroybddcircuit)** (3).**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEA4ipC0piUZ7OhLlh7cLIw&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSXEhSJyN_NocztvhglUALIXOVfB1O5LA1yl4aToUGhEVjm5OKikfcsWWYwtolmShWvH4Za_UlMgBNEFGHL0DL8XSBIcA)