---
title: "dmx(3): X Window System DMX extension - Linux man page"
source: "https://linux.die.net/man/3/dmx"
---

# dmx(3) - Linux man page

## Name

DMX - X Window System DMX (Distributed Multihead X) extension

## Description

The DMX extension provides support for communication with and control of ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server. Attributes of the ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server and of the back-end screens attached to the server can be queried and modified via this protocol.

## Summary of Library Functions

The following is a summary of DMX library functions:

***[dmxqueryextension](https://linux.die.net/man/3/dmxqueryextension)** (3)* - determine if DMX is available

***[dmxqueryversion](https://linux.die.net/man/3/dmxqueryversion)** (3)* - determine DMX extension version

***[dmxsync](https://linux.die.net/man/3/dmxsync)** (3)* - flush protocol requests between ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* and back-end X servers

***[dmxforcewindowcreation](https://linux.die.net/man/3/dmxforcewindowcreation)** (3)* - force immediate back-end window creation

***[dmxgetscreencount](https://linux.die.net/man/3/dmxgetscreencount)** (3)* - determine number of back-end screens

***[dmxgetscreenattributes](https://linux.die.net/man/3/dmxgetscreenattributes)** (3)* - determine back-end screen attributes

***[dmxchangescreensattributes](https://linux.die.net/man/3/dmxchangescreensattributes)** (3)* - change back-end screen attributes

***[dmxaddscreen](https://linux.die.net/man/3/dmxaddscreen)** (3)* - attach a new back-end screen

***[dmxremovescreen](https://linux.die.net/man/3/dmxremovescreen)** (3)* - detach a back-end screen

***[dmxgetwindowattributes](https://linux.die.net/man/3/dmxgetwindowattributes)** (3)* - determine back-end window attributes

***[dmxgetdesktopattributes](https://linux.die.net/man/3/dmxgetdesktopattributes)** (3)* - determine global bounding box

***[dmxchangedesktopattributes](https://linux.die.net/man/3/dmxchangedesktopattributes)** (3)* - change global bounding box

***[dmxgetinputcount](https://linux.die.net/man/3/dmxgetinputcount)** (3)* - determine number of input devices

***[dmxgetinputattributes](https://linux.die.net/man/3/dmxgetinputattributes)** (3)* - determine input device attributes

***[dmxaddinput](https://linux.die.net/man/3/dmxaddinput)** (3)* - attach a new backend or console input

***[dmxremoveinput](https://linux.die.net/man/3/dmxremoveinput)** (3)* - detach an input

***[dmxaddbackendinput](https://linux.die.net/man/3/dmxaddbackendinput)** (3)* - attach a new back-end input

***[dmxaddconsoleinput](https://linux.die.net/man/3/dmxaddconsoleinput)** (3)* - attach a new console input

Each of these functions is described in its own man page.

## See Also

***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* , ***[xdmxconfig](https://linux.die.net/man/1/xdmxconfig)** (1)* , ***[vdltodmx](https://linux.die.net/man/1/vdltodmx)** (1)*