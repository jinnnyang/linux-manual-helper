---
title: xvqueryportattributes(3) - Linux man page
source: "https://linux.die.net/man/3/xvqueryportattributes"
---

# xvqueryportattributes(3) - Linux man page

## Name

XvQueryPortAttributes - return list of attributes of a video port

## Synopsis

**#include <X11/extensions/Xvlib.h>**

```
XvAttribute* XvQueryPortAttributes(Display *  dpy  ,
                 XvPortID   port  ,  int *  p_num_attributes  );
```

## Arguments

*dpy*

Specifies the connection to the X server.

*port*

Specifies the port whose adaptor is to be queried for its list of attributes.
*p_num_attributes*
: A pointer to where the number of attributes returned in the array is written.

## Description

**XvQueryPortAttributes** (3) **returns** the **number** of **attributes** and an array of XvAttributes valid for the given port. The array may be freed with **[xfree](https://linux.die.net/man/3/xfree)** (3).

## Return Values

XvAttribute has the following structure:

typedef struct { int flags; int min_value; int max_value; char *name; } XvAttribute;

*flags*

May be XvGettable or XvSettable or both OR'd together indicating the particular attribute is readable, writeable or readable and writeable.
*min_value*
: The minimum attribute values which are valid for the driver.

The maximum attribute values which are valid for the driver.

*name*

A string describing the name of the attribute that may be used to retrieve the Atom for the particular attribute.

## Diagnostics

[XvBadPort]

: Generated if the requested port does not exist.

## See Also

**[xvgetportattribute](https://linux.die.net/man/3/xvgetportattribute)** (3), **[xvsetportattribute](https://linux.die.net/man/3/xvsetportattribute)** (3)

## Referenced By

**[xv](https://linux.die.net/man/3/xv)** (3)