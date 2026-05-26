---
title: "vmmouse(4): VMware Mouse input driver - Linux man page"
source: "https://linux.die.net/man/4/vmmouse"
---

# vmmouse(4) - Linux man page

## Name

vmmouse - VMware Mouse input driver

## Synopsis

```
Section InputDevice  Identifier idevname  Driver vmmouse  ...
EndSection
```

## Description

**vmmouse** is an XFree86 input driver for mice. The driver supports most available mouse types and interfaces. USB mice are only supported on some OSs, and the level of support for PS/2 mice depends on the OS.

The **vmmouse** driver functions as a pointer input device, and may be used as the X server's core pointer. Multiple mice are supported by multiple instances of this driver.

## Configuration Details

Please refer to ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* for general configuration details and for options that can be used with all input drivers. This section only covers configuration details specific to this driver.

The driver will automatically detect if the vmmouse device is present and if it is not, it will load the regular **mouse** driver and attempt to fall back to it. There are no **vmmouse** specific options, but if you set *****[mouse](https://linux.die.net/man/4/mouse)** (4)*** options, they will be passed on.

See the *****[mouse](https://linux.die.net/man/4/mouse)** (4)*** man page for details on these options.

## See Also

***[xorg](https://linux.die.net/man/1/xorg)** (1)* , ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* , ***[xserver](https://linux.die.net/man/1/xserver)** (1)* , ***[x](https://linux.die.net/man/7/x)** (7)* , ***[mouse](https://linux.die.net/man/4/mouse)** (4)*

## Authors

Copyright © 1999-2007 VMware, Inc.