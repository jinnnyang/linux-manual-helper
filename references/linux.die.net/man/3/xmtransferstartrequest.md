---
title: xmtransferstartrequest(3) - Linux man page
source: "https://linux.die.net/man/3/xmtransferstartrequest"
---

# xmtransferstartrequest(3) - Linux man page

## Name

**XmTransferStartRequest** - A toolkit function that begins a MULTIPLE transfer

## Synopsis

```
#include <Xm/Transfer.h>

 void XmTransferStartRequest (
 XtPointer transfer_id );
```

## Description

**XmTransferStartRequest** begins a **MULTIPLE** request. The **MULTIPLE** request may contain one or more calls to **XmTransferValue** . Your application concludes a **MULTIPLE** request by calling **XmTransferSendRequest** .

**XmTransferStartRequest** is typically called by a destination callback or by a transfer procedure.

**transfer_id**
: Specifies a unique indentifier for the data transfer operation. You should use the **transfer_id** passed in the **XmDestinationCallbackStruct** or **XmSelectionCallbackStruct** .

## Related

**[xmtransfersetparameters](https://linux.die.net/man/3/xmtransfersetparameters)** (3), **[xmtransfersendrequest](https://linux.die.net/man/3/xmtransfersendrequest)** (3), and **[xmtransfervalue](https://linux.die.net/man/3/xmtransfervalue)** (3).

## Referenced By

**[xmtransferdone](https://linux.die.net/man/3/xmtransferdone)** (3)