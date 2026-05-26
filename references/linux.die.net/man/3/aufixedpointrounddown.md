---
title: aufixedpointrounddown(3) - Linux man page
source: "https://linux.die.net/man/3/aufixedpointrounddown"
---

# aufixedpointrounddown(3) - Linux man page

## **Name**

**AuFixedPointRoundDown** - get the rounded down integer portion of a fixed point value.

## **Synopsis**

#include <audio/audiolib.h>

**AuFixedPointRoundDown** ( *fp* )  
**AuFixedPoint** *fp* ;

## **Arguments**

*fp*
: Specifies the fixed point to round down.

## **Description**

**AuFixedPointRoundDown** returns the rounded down integer portion of fp.

**AuFixedPointRoundDown** is implemented as a macro.

## **See Also**

**AuFixePointFractionalAddend** , **AuFixePointFromFraction** , **AuFixePointFromSum** , **AuFixePointIntegralAddend** , **AuFixePointRoundUp** .

audiolib - **Network Audio System** C Language Interface