---
title: crtcmhdlr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/crtcmhdlr"
---

# crtcmhdlr(3) - Linux man page

## Name

Tk_CreateClientMessageHandler, Tk_DeleteClientMessageHandler - associate procedure callback with ClientMessage type X events

## Synopsis

```
#include <tk.h>

Tk_CreateClientMessageHandler ( proc )

 Tk_DeleteClientMessageHandler ( proc )
```

## Arguments

Tk_ClientMessageProc **proc* (in)

Procedure to invoke whenever a ClientMessage X event occurs on any display.

_________________________________________________________________

## Description

**Tk_CreateClientMessageHandler** arranges for *proc* to be invoked in the future whenever a ClientMessage X event occurs that isn't handled by **WM_PROTOCOL** . **Tk_CreateClientMessageHandler** is intended for use by applications which need to watch X ClientMessage events, such as drag and drop applications.

The callback to *proc* will be made by **Tk_HandleEvent** ; this mechanism only works in programs that dispatch events through **Tk_HandleEvent** (or through other Tk procedures that call **Tk_HandleEvent** , such as **Tk_DoOneEvent** or **Tk_MainLoop** ).

*Proc* should have arguments and result that match the type **Tk_ClientMessageProc** :

: 
  ```
  typedef int Tk_ClientMessageProc(
  ```
: 
  Tk_Window *tkwin* ,
  
  XEvent * *eventPtr* );

The *tkwin* parameter to *proc* is the Tk window which is associated with this event. *EventPtr* is a pointer to the X event.

Whenever an X ClientMessage event is processed by **Tk_HandleEvent** , the *proc* is called if it wasn't handled as a **WM_PROTOCOL** . The return value from *proc* is normally 0. A non-zero return value indicates that the event is not to be handled further; that is, *proc* has done all processing that is to be allowed for the event.

If there are multiple ClientMessage event handlers, each one is called for each event, in the order in which they were established.

**Tk_DeleteClientMessageHandler** may be called to delete a previously-created ClientMessage event handler: it deletes each handler it finds that matches the *proc* argument. If no such handler exists, then **Tk_DeleteClientMessageHandler** returns without doing anything. Although Tk supports it, it's probably a bad idea to have more than one callback with the same *proc* argument.

## Keywords

bind, callback, event, handler

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDRRkhzEoC0U6NrG0xD8hZ8&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR9EmdtYlSUibaudRT2yI6wzw0vZlIQ-wYndGKV2ZrUknNZj_-L8AvHvW9rM7k9jbEqqH8OjpNyCccSn88YZOMiAbgQjQ)