---
title: devdupablxorexpr(3) - Linux man page
source: "https://linux.die.net/man/3/devdupablxorexpr"
---

# devdupablxorexpr(3) - Linux man page

## Name

devdupablxorexpr - duplicates and develops 'xor', 'nxor'.

## Synopsys

```
#include "abl101.h"
chain_list ∗devdupablxorexpr( Expr )
  chain_list ∗Expr;
```

## Parameters

*Expr*

Expression to develop.

## Description

**devdupablxorexpr** develops 'xor' or 'xnor' in *Expr* .

## Return Value

**devdupablxorexpr** returns a pointer to the modified expression.

## Example

```
#include "abl101.h"
  chain_list ∗Expr1;
  chain_list ∗Expr2;
  Expr1 = createablbinexpr( ABL_XOR,
                            createablatom( "a" ),
                            createablatom( "b" ) );
  Expr2 = devdupablxorexpr( Expr1 );
  /* displays (a and (not b)) or ((not a) and b) */
  viewablexpr( Expr2, ABL_VIEW_VHDL );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****devdupablxorexpr** (3).**

## Referenced By

**[devablxorexpr](https://linux.die.net/man/3/devablxorexpr)** (3)