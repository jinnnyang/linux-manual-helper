---
title: xkbchangedeviceinfo(3) - Linux man page
source: "https://linux.die.net/man/3/xkbchangedeviceinfo"
---

# xkbchangedeviceinfo(3) - Linux man page

## Name

XkbChangeDeviceInfo - Update the server's description of a device with the changes noted in an XkbDeviceChangesRec

## Synopsis

**Bool XkbChangeDeviceInfo (Display *** *dpy* **, XkbDeviceInfoPtr** *device_info* **, XkbDeviceChangesPtr** *changes* **);**

## Arguments

*- dpy*

connection to X server
*- device_info*
: local copy of device state and configuration

*- changes*
: note specifying changes in device_info

## Description

*XkbChangeDeviceInfo* updates the server's description of the device specified in *device_info->device_spec* with the changes specified in *changes* and contained in *device_info.* The update is made by an *XkbSetDeviceInfo* request.

## Structures

Changes to an Xkb extension device may be tracked by listening to XkbDeviceExtensionNotify events and accumulating the changes in an XkbDeviceChangesRec structure. The changes noted in the structure may then be used in subsequent operations to update either a server configuration or a local copy of an Xkb extension device configuration. The changes structure is defined as follows:

```
typedef struct _XkbDeviceChanges {
    unsigned int         changed;        /∗ bits indicating what has changed */
    unsigned short       first_btn;      /∗ number of first button which changed, if any */
    unsigned short       num_btns;       /∗ number of buttons that have changed */
    XkbDeviceLedChangesRec leds;
} XkbDeviceChangesRec,*XkbDeviceChangesPtr;
```

## See Also

**[xkbsetdeviceinfo](https://linux.die.net/man/3/xkbsetdeviceinfo)** (3)