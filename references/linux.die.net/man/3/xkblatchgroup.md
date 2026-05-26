---
title: "xkblatchgroup(3): Latches keysym group - Linux man page"
source: "https://linux.die.net/man/3/xkblatchgroup"
---

# xkblatchgroup(3) - Linux man page

## Name

XkbLatchGroup - Latches the keysym group

## Synopsis

**Bool XkbLatchGroup (Display *** *display* **, unsigned int** *device_spec* **, unsigned int** *group* **);**

## Arguments

*display*

: connection to the X server

*device_spec*
: device ID, or XkbUseCoreKbd

*group*

index of the keysym group to latch

## Description

*XkbLatchGroup* sends a request to the server to latch the specified *group* and does not wait for a reply. It returns True if the request was sent and False otherwise.

Reference the keysym group indices with these symbolic constants:

## Return Values

True

The *XkbLatchGroup* function returns True if a request was sent to the server to latch the specified *group.*

False

The *XkbLatchGroup* function returns False if the request was not sent.