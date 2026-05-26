---
title: audispatchevent(3) - Linux man page
source: "https://linux.die.net/man/3/audispatchevent"
---

# audispatchevent(3) - Linux man page

## **Name**

**AuDispatchEvent** - send event to the event handlers.

## **Synopsis**

#include <audio/audiolib.h>

**AuBool AuDispatchEvent** ( *server* , *event* )  
**AuServer** * *server* ;

**AuEvent** * *event* ;

## **Arguments**

*server*
: Specifies the connection to the audio server.

*event*
: Specifies the event to be dispatched.

## **Description**

**AuDispatchEvent** sends *event* to the registered event handlers and returns **AuTrue** if any of the event handlers returned **AuTrue** .

## **See Also**

**AuRegisterEventHandler** .

audiolib - **Network Audio System** C Language Interface