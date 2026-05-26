---
title: "viewablexpr(3): displays expression - Linux man pagetemu"
source: "https://linux.die.net/man/3/viewablexpr"
---

# viewablexpr(3) - Linux man page

## Name

viewablexpr - displays an expression.

## Synopsys

```
#include "abl101.h"
void viewablexpr( Expr, Mode )
  chain_list ∗Expr;
  int         Mode;
```

## Parameters

*Expr*

Expression to display.

*Mode*

The notation type.

## Description

**viewablexpr** displays *Expr* in the notation specified by *Mode* . The following notation types are available ABL_VIEW_INFIX, ABL_VIEW_PREFIX, ABL_VIEW_POSTFIX or ABL_VIEW_VHDL.

## Return Value

**viewablexpr** returns nothing.

## Example

```
#include "abl101.h"
  chain_list ∗Expr;
  Expr = createabloper( ABL_OR );
  addablhexpr( Expr, createablatom( "a" ) );
  addablhexpr( Expr, createablatom( "b" ) );
  /* displays (a or b) */
  viewablexpr( Expr, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****[viewablexprstr](https://linux.die.net/man/3/viewablexprstr)** (3), **[viewablexprfile](https://linux.die.net/man/3/viewablexprfile)** (3).**

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO1QJmExNWE_kRyB3S_8oHc&pixel=true) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/201365d6a4d/329e35bd-a4e2-4955-865b-c621e9aecad2_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/201365d6a4d/329e35bd-a4e2-4955-865b-c621e9aecad2_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)