---
title: xmtransfersendrequest(3) - Linux man page
source: "https://linux.die.net/man/3/xmtransfersendrequest"
---

# xmtransfersendrequest(3) - Linux man page

## Name

**XmTransferSendRequest** - A toolkit function that transfers a MULTIPLE request

## Synopsis

```
#include <Xm/Transfer.h>

 void XmTransferSendRequest (
 XtPointer transfer_id ,
 Time time );
```

## Description

**XmTransferSendRequest** marks the end of a MULTIPLE request started by **XmTransferStartRequest** .

**transfer_id**
: Specifies a unique indentifier for the data transfer operation.

*time*

Specifies the time of the **XEvent** that triggered the data transfer. You should typically set this field to **XtLastTimestampProcessed** .

## Related

**[xmtransfersetparameters](https://linux.die.net/man/3/xmtransfersetparameters)** (3), **[xmtransferstartrequest](https://linux.die.net/man/3/xmtransferstartrequest)** (3), and **[xmtransfervalue](https://linux.die.net/man/3/xmtransfervalue)** (3).

## Referenced By

**[xmtransferdone](https://linux.die.net/man/3/xmtransferdone)** (3)