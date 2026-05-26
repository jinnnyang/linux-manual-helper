---
title: "xv(3): X Window System video extension - Linux man page"
source: "https://linux.die.net/man/3/xv"
---

# xv(3) - Linux man page

## Name

Xv - X Window System video extension

## Description

The X Video Extension (Xv) extension provides support for video adaptors attached to an X display. It takes the approach that a display may have one or more video adaptors, each of which has one or more ports through which independent video streams pass.

An adaptor may be able to display video in a drawable, capture video from a drawable, or both. It translates between video encoding (NTSC, PAL, SECAM, etc...) and drawable format (depth and visual-id pair). An adaptor may support multiple video encodings and/or multiple drawable formats.

Clients use ***Xv** (3)* to gain access and manage sharing of a display's video resources. Typically, a client will use ***[xvqueryextension](https://linux.die.net/man/3/xvqueryextension)** (3)* to determine the status of the extension, ***[xvqueryadaptors](https://linux.die.net/man/3/xvqueryadaptors)** (3)* to get a description of what video adaptors exist, and ***[xvqueryencodings](https://linux.die.net/man/3/xvqueryencodings)** (3)* to get a description of what video encodings an adaptor supports.

Once a client has determined what video resources are available, it is free to put video into a drawable or get video from a drawable, according the capabilities supported. Clients can select to receive events when video activity changes in a drawable and when port attributes have changed.

The Xv protocol version 2.2 and later is extended to support client images in alternate colorspaces (XvImages). Xv adaptors which are capable of displaying XvImages will have the XvImageMask field set in the type field of the XvAdaptorInfo. XvImage formats supported by the port may be queried with ***[xvlistimageformats](https://linux.die.net/man/3/xvlistimageformats)** (3)* . XvImages may be created with the help of ***[xvcreateimage](https://linux.die.net/man/3/xvcreateimage)** (3)* or ***[xvshmcreateimage](https://linux.die.net/man/3/xvshmcreateimage)** (3)* ; XvImages may be displayed with ***[xvputimage](https://linux.die.net/man/3/xvputimage)** (3)* or ***[xvshmputimage](https://linux.die.net/man/3/xvshmputimage)** (3)* . The Port attributes of the port specified in the Xv(Shm)PutImage command will be valid for the image operation when applicable. There will be a port encoding with the name "XV_IMAGE". The width and height of that encoding will indicate the maximum source image size.

## Summary of Library Functions

The following is a summary of Xv library functions and events:

***[xvcreateimage](https://linux.die.net/man/3/xvcreateimage)** (3)* - create an XvImage

***[xvgetportattribute](https://linux.die.net/man/3/xvgetportattribute)** (3)* - return current port attribute value

***[xvgetstill](https://linux.die.net/man/3/xvgetstill)** (3)* - capture a single frame of video from a drawable

***[xvgetvideo](https://linux.die.net/man/3/xvgetvideo)** (3)* - capture video from a drawable

***[xvgrabport](https://linux.die.net/man/3/xvgrabport)** (3)* - lock port for exclusive use by client

***[xvlistimageformats](https://linux.die.net/man/3/xvlistimageformats)** (3)* - return list of image formats for a port

***[xvportnotify](https://linux.die.net/man/3/xvportnotify)** (3)* - event generated when port attributes change

***[xvputimage](https://linux.die.net/man/3/xvputimage)** (3)* - write a XvImage to a drawable

***[xvputstill](https://linux.die.net/man/3/xvputstill)** (3)* - write a single frame of video to a drawable

***[xvputvideo](https://linux.die.net/man/3/xvputvideo)** (3)* - write video into a drawable

***[xvqueryadaptors](https://linux.die.net/man/3/xvqueryadaptors)** (3)* - return adaptor information for a screen

***[xvquerybestsize](https://linux.die.net/man/3/xvquerybestsize)** (3)* - determine the optimum drawable region size

***[xvqueryencodings](https://linux.die.net/man/3/xvqueryencodings)** (3)* - return list of encodings for an adaptor

***[xvqueryextension](https://linux.die.net/man/3/xvqueryextension)** (3)* - return version and revision of extension

***[xvqueryportattributes](https://linux.die.net/man/3/xvqueryportattributes)** (3)* - return list of attributes of a port

***[xvselectportnotify](https://linux.die.net/man/3/xvselectportnotify)** (3)* - enable or disable XvPortNotify events

***[xvselectvideonotify](https://linux.die.net/man/3/xvselectvideonotify)** (3)* - enable or disable XvVideoNotify events

***[xvsetportattribute](https://linux.die.net/man/3/xvsetportattribute)** (3)* - set an attribute for a port

***[xvshmcreateimage](https://linux.die.net/man/3/xvshmcreateimage)** (3)* - create an XvImage in shared memory

***[xvshmputimage](https://linux.die.net/man/3/xvshmputimage)** (3)* - write a XvImage in shared memory to a drawable

***[xvstopvideo](https://linux.die.net/man/3/xvstopvideo)** (3)* - stop active video

***[xvungrabport](https://linux.die.net/man/3/xvungrabport)** (3)* - release a grabbed port

***[xvvideonotify](https://linux.die.net/man/3/xvvideonotify)** (3)* - event generated for video processing

Each of these functions and events is described in its own Xv man page.