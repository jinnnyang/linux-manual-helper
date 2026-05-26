---
title: segmbkrds(3) - Linux man page
source: "https://linux.die.net/man/3/segmbkrds"
---

# segmbkrds(3) - Linux man page

## Name

segmbkrds - adds to RDS figure a segment from a MBK figure

## Synopsys

```
#include "rfmnnn.h"
 rdsrec_list ∗segmbkrds( Figure, Segment, Lynx )
    rdsfig_list ∗Figure;
    phseg_list  ∗Segment;
    char         Lynx;
```

## Parameter

*Figure*

The RDS figure which has to receive the converted segment.

*Segment*

MBK segment to convert to RDS rectangle.

*Lynx*

Flag used for the segment conversion. If the parameter Lynx is set to 0 then this is the normal conversion mode. If the parameter Lynx is set to 1 then the rds structure generated permits to extract equipotentials rectangles.

## Description

The *segmbkrds* function converts and creates a RDS segment from a MBK segment. The segment is attached to the RDS figure in parameter of the segmbkrds function. See the *rdsfig_list* structure in librds.

## Return Value

Pointer to the newly created RDS segment.

## Errors

**"Rds202: rdsalloc error, can't continue !"**

: it's impossible to allocate the memory size desired

## Example

```
#include "mphnnn.h"
        #include "mutnnn.h"
        #include "rdsnnn.h"
        #include "rfmnnn.h"
        #include "rtlnnn.h"
        typedef struct UserStruct
         {
           char ∗STRING;
           void ∗USER1;
         } UserStruct;
        main()
          {
            phfig_list  ∗MbkFigure;
            rdsfig_list ∗RdsFigure;
            rdsrec_list ∗Segment;
            mbkenv();
            rdsenv();
            loadrdsparam();
            RdsFigure =
               addrdsfig ("core",sizeof ( UserStruct ) );
            MbkFigure->PHSEG =
               addphseg ( MbkFigure, ALU1, 1, 1, 1, 2, 12, "seg_alu1");
            Segment = segmbkrds (RdsFigure, MbkFigure->PHSEG, 0);
            viewrdsrec ( Segment );
          }
```

## See Also

**librds, librfm, viewrfmseg, loadrdsparam**