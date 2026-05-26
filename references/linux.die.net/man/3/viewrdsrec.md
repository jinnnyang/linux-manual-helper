---
title: viewrdsrec(3) - Linux man page
source: "https://linux.die.net/man/3/viewrdsrec"
---

# viewrdsrec(3) - Linux man page

## Name

viewrdsrec - Displays caracteristics of a rectangle

## Synopsys

```
#include "rdsnnn.h"
  void viewrdsrec( Rectangle )
   rdsrec_list ∗Rectangle;
```

## Parameters

*Rectangle* The rectangle to display.

## Description

The *viewrdsrec* function displays rectangle's caracteristics :

: - its coordinates (X,Y,DX,DY)
: 
  - its Layer
  
  - its name
  
  - its field FLAGS

## Return Value

nothing

## Errors

none

## Example

```
#include "mutnnn.h"
        #include "rdsnnn.h"
        #include "rtlnnn.h"
           main()
          {
            rdsfig_list ∗Figure;
            rdsrec_list ∗Rectangle;
            mbkenv();
            rdsenv();
            loadrdsparam();
            Figure = addrdsfig ("core",sizeof ( UserStruct ) );
            Rectangle =
             addrdsfigrec(Figure,"Alu1",RDS_ALU1,2,4,12,1);
            /∗
              visualization of rectangle's caracteristics
            ∗/
            /* */ viewrdsrec ( Rectangle );
          }
```

## See Also

**librds, viewrdsfig, viewrdsins**