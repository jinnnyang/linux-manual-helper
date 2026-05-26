---
title: "delablexprnum(3): deletes operand in expression - Linux man pagetemu"
source: "https://linux.die.net/man/3/delablexprnum"
---

# delablexprnum(3) - Linux man page

## Name

delablexprnum - deletes an operand in an expression.

## Synopsys

```
#include "abl101.h"
void delablexprnum( Expr, Number )
  chain_list ∗Expr;
  int         Number;
```

## Parameters

*Expr*

Expression where to delete an operand.

*second_param*

Operand number.

## Description

**delablexprnum** deletes the operand *Number* + 1 in *Expr* .

## Return Value

**delablexprnum** returns nothing.

## Example

```
#include "abl101.h"
   chain_list ∗ExprA;
   chain_list ∗ExprB;
   chain_list ∗ExprC;
   chain_list ∗ExprAorBorC;
   ExprA = createablatom( "a" );
   ExprB = createablatom( "b" );
   ExprC = createablatom( "c" );
   ExprAorBorC = createablbinexpr( ABL_OR, ExprA, ExprB );
   ExprAorBorC = createablbinexpr( ABL_OR, ExprAorBorC, ExprC );
   ...
   delablexprnum( ExprAorBorC, 2 );
   /* displays (a or b) */
   viewablexpr( ExprAorBorC, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****[freeablexpr](https://linux.die.net/man/3/freeablexpr)** (3), **[delablexpr](https://linux.die.net/man/3/delablexpr)** (3).**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEnnuBSOa6ejx98O-v5YXCE&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQMa1YYwFdnexDAgUW2HAeBgqPLkYCr_t4K51sN8DWI0uECDMDScTRQmaiKtV17gydjPzzwDZuADQOIkkoQcumlJouMMA)