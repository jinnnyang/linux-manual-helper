---
title: "object(3): Object widget class - Linux man page"
source: "https://linux.die.net/man/3/object"
---

# object(3) - Linux man page

## Name

**Object** - The Object widget class

## Synopsis

```
#include <Xm/Xm.h>
```

## Description

Object is never instantiated. Its sole purpose is as a supporting superclass for other widget classes.

**Classes**

The class pointer is **objectClass** .

The class name is **Object** .

**New Resources**

The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a **.Xdefaults** file, remove the **XmN** or **XmC** prefix and use the remaining letters. To specify one of the defined values for a resource in a **.Xdefaults** file, remove the **Xm** prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using **XtSetValues** (S), retrieved by using **XtGetValues** (G), or is not applicable (N/A).
**XmNdestroyCallback**
: Specifies a list of callbacks that is called when the gadget is destroyed.

**Translations**

There are no translation for Object.

## Referenced By

**[core](https://linux.die.net/man/3/core)** (3), **[lesstif](https://linux.die.net/man/1/lesstif)** (1), **[objcmdwrite](https://linux.die.net/man/3/objcmdwrite)** (3), **[rectobj](https://linux.die.net/man/3/rectobj)** (3), **[unnamedobj](https://linux.die.net/man/3/unnamedobj)** (3), **[wmshell](https://linux.die.net/man/3/wmshell)** (3), **[xmarrowbuttongadget](https://linux.die.net/man/3/xmarrowbuttongadget)** (3), **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3), **[xmdesktop](https://linux.die.net/man/3/xmdesktop)** (3), **[xmdialogshellext](https://linux.die.net/man/3/xmdialogshellext)** (3), **[xmdragicon](https://linux.die.net/man/3/xmdragicon)** (3), **[xmdragovershell](https://linux.die.net/man/3/xmdragovershell)** (3), **[xmdropsitemanager](https://linux.die.net/man/3/xmdropsitemanager)** (3), **[xmdroptransfer](https://linux.die.net/man/3/xmdroptransfer)** (3), **[xmgadget](https://linux.die.net/man/3/xmgadget)** (3), **[xmgrabshell](https://linux.die.net/man/3/xmgrabshell)** (3), **[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3), **[xmprotocol](https://linux.die.net/man/3/xmprotocol)** (3), **[xmpushbuttongadget](https://linux.die.net/man/3/xmpushbuttongadget)** (3), **[xmsash](https://linux.die.net/man/3/xmsash)** (3), **[xmseparatorgadget](https://linux.die.net/man/3/xmseparatorgadget)** (3), **[xmtearoffbutton](https://linux.die.net/man/3/xmtearoffbutton)** (3), **[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3), **[xmvendorshell](https://linux.die.net/man/3/xmvendorshell)** (3), **[xmworld](https://linux.die.net/man/3/xmworld)** (3)