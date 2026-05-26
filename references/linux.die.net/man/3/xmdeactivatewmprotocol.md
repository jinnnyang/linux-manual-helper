---
title: xmdeactivatewmprotocol(3) - Linux man page
source: "https://linux.die.net/man/3/xmdeactivatewmprotocol"
---

# xmdeactivatewmprotocol(3) - Linux man page

## Name

**XmDeactivateWMProtocol** - A VendorShell convenience interface that deactivates a protocol without removing it

## Synopsis

```
#include <Xm/Xm.h>
#include <Xm/Protocols.h>
 void XmDeactivateWMProtocol (
 Widget shell ,
 Atom protocol );
```

## Description

**XmDeactivateWMProtocol** is a convenience interface. It calls **XmDeactivateProtocol** with the property value set to the atom returned by interning **WM_PROTOCOLS** .

*shell*

Specifies the widget with which the protocol property is associated

*protocol*

Specifies the protocol atom
For a complete definition of VendorShell and its associated resources, see **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3).

## Related

**[vendorshell](https://linux.die.net/man/3/vendorshell)** (3), **[xmactivatewmprotocol](https://linux.die.net/man/3/xmactivatewmprotocol)** (3), **[xmdeactivateprotocol](https://linux.die.net/man/3/xmdeactivateprotocol)** (3), and **[xminternatom](https://linux.die.net/man/3/xminternatom)** (3).