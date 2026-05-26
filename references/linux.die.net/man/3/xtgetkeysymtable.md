---
title: "xtgetkeysymtable(3): query keysyms/keycodes - Linux man pagetemu"
source: "https://linux.die.net/man/3/xtgetkeysymtable"
---

# xtgetkeysymtable(3) - Linux man page

## Name

XtGetKeysymTable, XtKeysymToKeycodeList - query keysyms and keycodes

## Syntax

Keysym* XtGetKeysymTable(Display* *display* , KeyCode* *min_keycode_return* , int * *keysyms_per_keycode_return* );

void XtKeysymToKeycodeList(Display* *display* , KeySym *keysym* , KeyCode** *keycodes_return* , Cardinal* *keycount_return* );

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAa-msiefbc-ANrjDWtnNIk&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*display*

Specifies the display whose table is required.
*min_keycode_return*
: Returns the minimum KeyCode valid for the display.

*keysyms_per_keycode_return*
: Returns the number of KeySyms stored for each KeyCode.

*keysym*

Specifies the KeySym for which to search.
*keycodes_return*
: Returns a list of KeyCodes that have *keysym* associated with them, or NULL if *keycount_return* is 0.

*keycount_return*
: Returns the number of KeyCodes in the keycode list.

## Description

*XtGetKeysymTable* returns a pointer to the Intrinsics' copy of the server's KeyCode-to-KeySym table. This table must not be modified.

The *XtKeysymToKeycodeList* procedure returns all the KeyCodes that have *keysym* in their entry for the keyboard mapping table associated with *display* . The caller should free the storage pointed to by *keycodes_return* using *XtFree* when it is no longer useful.

## See Also

*X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*