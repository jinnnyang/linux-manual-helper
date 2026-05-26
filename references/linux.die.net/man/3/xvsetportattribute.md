---
title: xvsetportattribute(3) - Linux man page
source: "https://linux.die.net/man/3/xvsetportattribute"
---

# xvsetportattribute(3) - Linux man page

## Name

XvSetPortAttribute - sets an attribute of a video port

## Synopsis

**#include <X11/extensions/Xvlib.h>**

```
int XvSetPortAttribute(Display *dpy, XvPortID port,
   Atom attribute, int value);
```

## Arguments

*dpy*
: Specifies the connection to the X server.

*port*
: Specifies the port for which the attribute is to be used.

*attribute*
: Identifies the port attribute to be set by this request. Can be one of the table entries under the column "String," below.

*value*
: Identifies the value to which *attribute* is to be set. Can be one of the table entries under the column "Type," below.

## Description

***XvSetPortAttribute** (3)* permits a client to set the port attribute  
to specified values. This request supports the following values:

|                  |                |                  |
|------------------|----------------|------------------|
|                  |                |                  |
| Attribute String | Type           | Default          |
|                  |                |                  |
| "XV_ENCODING"    | XvEncodingID   | Server dependent |
| "XV_HUE"         | [-1000...1000] | 0                |
| "XV_SATURATION"  | [-1000...1000] | 0                |
| "XV_BRIGHTNESS"  | [-1000...1000] | 0                |
| "XV_CONTRAST"    | [-1000...1000] | 0                |

The supplied encoding must be one of the encodings listed for the adaptor, otherwise an Encoding error results.

If the adaptor does not support the exact hue, saturation, brightness, and contrast levels supplied, the closest levels supported are assumed. Use ***[xvgetportattribute](https://linux.die.net/man/3/xvgetportattribute)** (3)* to query the resulting levels.

When an ***XvSetPortAttribute** (3)* request is processed, a ***[xvportnotify](https://linux.die.net/man/3/xvportnotify)** (3)* event is generated for all clients that have requested notification of port changes using ***[xvselectportnotify](https://linux.die.net/man/3/xvselectportnotify)** (3)* .

## Return Values

[Success]
: Returned if ***XvSetPortAttribute** (3)* completed successfully.

[XvBadExtension]
: Returned if the Xv extension is unavailable.

[XvBadAlloc]
: Returned if ***[xvselectvideonotify](https://linux.die.net/man/3/xvselectvideonotify)** (3)* failed to allocate memory to process the request.

## Diagnostics

[XvBadPort]
: Generated if the requested port does not exist.

[XvBadEncoding]
: Generated if an encoding is specified that does not exist.

[BadMatch]
: Generated if the requested attribute atom does not specify an attribute supported by the adaptor.

## See Also

***[xvgetportattribute](https://linux.die.net/man/3/xvgetportattribute)** (3)* , ***[xvqueryportattributes](https://linux.die.net/man/3/xvqueryportattributes)** (3)* , ***[xvselectportnotify](https://linux.die.net/man/3/xvselectportnotify)** (3)* , ***[xvportnotify](https://linux.die.net/man/3/xvportnotify)** (3)*

## Referenced By

**[xv](https://linux.die.net/man/3/xv)** (3)