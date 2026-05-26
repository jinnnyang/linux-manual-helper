---
title: "delrdsfigrec(3): deletes rectangle of figure - Linux man page"
source: "https://linux.die.net/man/3/delrdsfigrec"
---

# delrdsfigrec(3) - Linux man page

## Name

delrdsfigrec - deletes a rectangle of a figure

## Synopsys

```
#include"rdsnnn.h"
 int delrdsfigrec( Figure, Rectangle )
      rdsfig_list ∗Figure;
      rdsrec_list ∗Rectangle;
```

## Parameter

*Figure*

Figure which contains the rectangle to delete.

*Rectangle*

The rectangle to delete

## Description

The *delrdsfigrec* function deletes a rectangle object (which is composed of the rdsrec_list structure and an eventually added structure) from a figure.

## Return Value

1 => The rectangle has been deleted.  
0 => The rectangle doesn't exist.

## Errors

None

## Example

```
#include "mutnnn.h"
        #include "rdsnnn.h"
        #include "rtlnnn.h"
        typedef struct UserStruct
         {
           char ∗STRING;
           void ∗USER1;
         } UserStruct;
         main()
          {
            rdsfig_list ∗Figure;
            rdsrec_list ∗Rectangle;
            int          Result;
            mbkenv();
            rdsenv();
            loadrdsparam();
            Figure = addrdsfig ("core",sizeof ( UserStruct ) );
            Rectangle =
             addrdsfigrec(Figure,"Alu1",RDS_ALU1,2,4,12,1);
            /∗
              deletes the rectangle of the figure
            ∗/
            Result = delrdsfigrec ( Figure,Rectangle );
            if ( Result == 0 ) printf("Rectangle not found !\n");
          }
```

## See Also

**librds, allocrdsfigrec**