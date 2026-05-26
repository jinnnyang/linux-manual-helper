---
title: xmremoveprotocols(3) - Linux man page
source: "https://linux.die.net/man/3/xmremoveprotocols"
---

# xmremoveprotocols(3) - Linux man page

## Name

**XmRemoveProtocols** - A VendorShell function that removes the protocols from the protocol manager and deallocates the internal tables

## Synopsis

```
#include <Xm/Xm.h>
#include <Xm/Protocols.h>
 void XmRemoveProtocols (
 Widget shell ,
 Atom property ,
 Atom * protocols ,
 Cardinal num_protocols );
```

## Description

**XmRemoveProtocols** removes the protocols from the protocol manager and deallocates the internal tables. If any of the protocols are active, it will update the handlers and update the property if *shell* is realized.

**XmRemoveWMProtocols** is a convenience interface. It calls **XmRemoveProtocols** with the property value set to the atom returned by interning **WM_PROTOCOLS** .

*shell*

Specifies the widget with which the protocol property is associated

*property*

Specifies the protocol property

*protocols*

Specifies the protocol atoms
*num_protocols*
: Specifies the number of elements in protocols

For a complete definition of VendorShell and its associated resources, see **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3).

## Related

**[vendorshell](https://linux.die.net/man/3/vendorshell)** (3), **[xmaddprotocols](https://linux.die.net/man/3/xmaddprotocols)** (3), **[xminternatom](https://linux.die.net/man/3/xminternatom)** (3), and **[xmremovewmprotocols](https://linux.die.net/man/3/xmremovewmprotocols)** (3).

## Referenced By

**[xmactivateprotocol](https://linux.die.net/man/3/xmactivateprotocol)** (3)