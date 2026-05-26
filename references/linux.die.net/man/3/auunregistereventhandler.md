---
title: auunregistereventhandler(3) - Linux man page
source: "https://linux.die.net/man/3/auunregistereventhandler"
---

# auunregistereventhandler(3) - Linux man page

## **Name**

**AuUnregisterEventHandler** - remove an event handler.

## **Synopsis**

#include <audio/audiolib.h>

void **AuUnregisterEventHandler** ( *server* , *handler* )  
**AuServer** * *server* ;

**AuEventHandlerRec** * *handler* ;

## **Arguments**

*server*
: Specifies the connection to the audio server.

*handler*
: Specifies the handler to unregister.

## **Description**

**AuUnregisterEventHandler** removes *handler* for use by **AuDispatchEvent** .

## **See Also**

**AuRegisterEventHandler** .

audiolib - **Network Audio System** C Language Interface