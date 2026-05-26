---
title: xmaddprotocols(3) - Linux man page
source: "https://linux.die.net/man/3/xmaddprotocols"
---

# xmaddprotocols(3) - Linux man page

## Name

**XmAddProtocols** - A VendorShell function that adds the protocols to the protocol manager and allocates the internal tables

## Synopsis

```
#include <Xm/Protocols.h>
 void XmAddProtocols (
 Widget shell ,
 Atom property ,
 Atom *protocols ,
 Cardinal num_protocols );
```

## Description

**XmAddProtocols** adds the protocols to the protocol manager and allocates the internal tables.

**XmAddWMProtocols** is a convenience interface. It calls **XmAddProtocols** with the property value set to the atom returned by interning **WM_PROTOCOLS** .

*shell*

Specifies the widget with which the protocol property is associated

*property*

Specifies the protocol property

*protocols*

Specifies the protocol **Atoms**
*num_protocols*
: Specifies the number of elements in *protocols*

For a complete definition of VendorShell and its associated resources, see **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3).

## Related

**[vendorshell](https://linux.die.net/man/3/vendorshell)** (3), **[xmaddwmprotocols](https://linux.die.net/man/3/xmaddwmprotocols)** (3), **[xminternatom](https://linux.die.net/man/3/xminternatom)** (3), and **[xmremoveprotocols](https://linux.die.net/man/3/xmremoveprotocols)** (3).