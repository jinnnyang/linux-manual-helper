---
title: xmaddwmprotocolcallback(3) - Linux man page
source: "https://linux.die.net/man/3/xmaddwmprotocolcallback"
---

# xmaddwmprotocolcallback(3) - Linux man page

## Name

**XmAddWMProtocolCallback** - A VendorShell convenience interface that adds client callbacks for a protocol

## Synopsis

```
#include <Xm/Protocols.h>
 void XmAddWMProtocolCallback (
 Widget shell ,
 Atom protocol ,
 XtCallbackProc callback ,
 XtPointer closure );
```

## Description

**XmAddWMProtocolCallback** is a convenience interface. It calls **XmAddProtocolCallback** with the property value set to the atom returned by interning **WM_PROTOCOLS** .

*shell*

Specifies the widget with which the protocol property is associated

*protocol*

Specifies the protocol **Atom**

*callback*

Specifies the procedure to call when a protocol message is received

*closure*

Specifies the client data to be passed to the callback when it is invoked
For a complete definition of VendorShell and its associated resources, see **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3).

## Related

**[vendorshell](https://linux.die.net/man/3/vendorshell)** (3), **[xmaddprotocolcallback](https://linux.die.net/man/3/xmaddprotocolcallback)** (3), **[xminternatom](https://linux.die.net/man/3/xminternatom)** (3), and **[xmremovewmprotocolcallback](https://linux.die.net/man/3/xmremovewmprotocolcallback)** (3).