---
title: "xlistdeviceproperties(3): device's properties - Linux man page"
source: "https://linux.die.net/man/3/xlistdeviceproperties"
---

# xlistdeviceproperties(3) - Linux man page

## Name

XListDeviceProperties - List a device's properties.

## Synopsis

```
#include <X11/extensions/XInput.h>

Atom* XListDeviceProperties( Display *display,
                             XDevice *device,
                             int *nprops_return);

display
       Specifies the connection to the X server.

device
       The device to list the properties for.

nprops_return
       Specifies the number of Atoms returned.
```

## Description

```
The XListDeviceProperties function returns a list of the
properties associated with the input device specified in
device. Each device may have an arbitrary number of properties
attached, some of which were created by the driver and/or
server, others created by clients at runtime.
```

: 
  ```
  The client is expected to free the list of properties using
  XFree.
  ```
: 
  ```
  XListDeviceProperties can generate a BadDevice error.
  ```

## Diagnostics

```
BadDevice
       An invalid device was specified. The device does not
       exist.
```

## See Also

```
xchangedeviceproperty (3),
 xgetdeviceproperty (3),
 xdeletedeviceproperty (3)
```