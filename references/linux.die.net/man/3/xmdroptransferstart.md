---
title: xmdroptransferstart(3) - Linux man page
source: "https://linux.die.net/man/3/xmdroptransferstart"
---

# xmdroptransferstart(3) - Linux man page

## Name

**XmDropTransferStart** - A Drag and Drop function that initiates a drop transfer

## Synopsis

```
#include <Xm/DragDrop.h>
 Widget XmDropTransferStart (
 Widget widget ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmDropTransferStart** initiates a drop transfer and uses the specified argument list to initialize an **XmDropTransfer** object. The DropTransfer object can be manipulated with **XtSetValues** and **XtGetValues** until the last call to the **XmNtransferProc** procedure is made. After that point, the result of using the widget pointer is undefined. The DropTransfer object is freed by the toolkit when a transfer is complete.

*widget*

Specifies the ID of the DragContext widget associated with the transaction

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of DropTransfer and its associated resources, see **[xmdroptransfer](https://linux.die.net/man/3/xmdroptransfer)** (3).

## Return

Returns the ID of the DropTransfer widget.

## Related

**[xmdragcontext](https://linux.die.net/man/3/xmdragcontext)** (3), **[xmdroptransfer](https://linux.die.net/man/3/xmdroptransfer)** (3), and **[xmdroptransferadd](https://linux.die.net/man/3/xmdroptransferadd)** (3).