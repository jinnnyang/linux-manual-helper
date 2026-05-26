---
title: isablequalexpr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/isablequalexpr"
---

# isablequalexpr(3) - Linux man page

## Name

isablequalexpr - tests if two expressions are strictly identicals.

## Synopsys

```
#include "abl101.h"
int isablequalexpr( Expr1, Expr2 )
  chain_list ∗Expr1;
  chain_list ∗Expr2;
```

## Parameters

*Expr1*

First expression.

*Expr2*

Second expression.

## Description

**isablequalexpr** compares *Expr1* and *Expr2* .

## Return Value

if *Expr1* and *Expr2* are strictly identicals **isablequalexpr** returns 1 and 0 otherwise.

## Example

```
#include "abl101.h"
   chain_list ∗Expr1;
   chain_list ∗Expr2;
   Expr1 = createablbinexpr( ABL_AND,
                             createablatom( "a" ),
                             createablatom( "b" ) );
   Expr2 = createablbinexpr( ABL_AND,
                             createablatom( "a" ),
                             createablatom( "b" ) );
   /* displays 1 */
   printf( "%d", isablequalexpr( Expr1, Expr2 ) );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJokK1vYjMxTV4DJ_bwQkcI&pixel=true) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/2013f776f78/77e96b43-57cf-43de-a5ac-05a26638da18_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2013f776f78/77e96b43-57cf-43de-a5ac-05a26638da18_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQi5XTtRy06j0veXiEjXdnm4JBF4002f32LCzV7InGZoKxKju1Fkbl8oxodSgyR1DaRzPMgKyQEeRigsFE2o05n8M15KQ)