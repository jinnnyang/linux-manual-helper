---
title: "xkblockgroup(3): Locks keysym group - Linux man page"
source: "https://linux.die.net/man/3/xkblockgroup"
---

# xkblockgroup(3) - Linux man page

## Name

XkbLockGroup - Locks the keysym group

## Synopsis

**Bool XkbLockGroup (Display *** *display* **, unsigned int** *device_spec* **, unsigned int** *group* **);**

## Arguments

*display*

: connection to the X server

*device_spec*
: device ID, or XkbUseCoreKbd

*group*

index of the keysym group to lock

## Description

*XkbLockGroup* sends a request to the server to lock the specified *group* and does not wait for a reply. It returns True if the request was sent and False otherwise.

Reference the keysym group indices with these symbolic constants:

## Return Values

True

The *XkbLockGroup* function returns True when a request was sent to the server to lock the specified *group* and does not wait for a reply.

False

The *XkbLockGroup* function returns False if the request was not sent.