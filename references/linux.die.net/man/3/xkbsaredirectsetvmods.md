---
title: xkbsaredirectsetvmods(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xkbsaredirectsetvmods"
---

# xkbsaredirectsetvmods(3) - Linux man page

## Name

XkbSARedirectSetVMods - Sets the vmods0 and vmods1 of act from v

## Synopsis

**void XkbSARedirectSetVMods (XkbRedirectKeyAction** *act* **, unsigned int** *v* **);**

## Arguments

*- act*

action in which to set vmods

*- v*

new value for virtual modifiers

## Description

Actions associated with the XkbRedirectKeyAction structure generate KeyPress and KeyRelease events containing a keycode different from the key that was pressed or released.

The *type* field for the XkbRedirectKeyAction structure should always be XkbSA_RedirectKey. Key presses cause a KeyPress event for the key specified by the *new_key* field instead of the actual key. The state reported in this event reports the current effective modifiers changed as follows: any real modifiers selected by the *mods_mask* field are set to corresponding values from the *mods* field. Any real modifiers bound to the virtual modifiers specified by the *vmods_mask0* and *vmods_mask1* fields are either set or cleared, depending on the corresponding values in the *vmods0* and *vmods1* fields. If the real and virtual modifier definitions specify conflicting values for a single modifier, the real modifier definition has priority.

Key releases cause a KeyRelease event for the key specified by the *new_key* field instead of the actual key. The state for this event consists of the effective keyboard modifiers at the time of the release, changed as described previously.

The XkbSA_RedirectKey action normally redirects to another key on the same device as the key that caused the event, unless that device does not belong to the input extension KeyClass, in which case this action causes an event on the core keyboard device. (The input extension categorizes devices by breaking them into classes. Keyboards, and other input devices with keys, are classified as KeyClass devices by the input extension.)

The *vmods_mask0* and *vmods_mask1* fields actually represent one *vmods_mask* value. Xkb provides macros to convert between the two formats.

*XkbSARedirectSetVModsMask* sets the *vmods0* and *vmods1* of *act* from *v.*

## Structures

```
typedef struct_XkbRedirectKeyAction {
    unsigned char   type;        /∗ XkbSA_RedirectKey */
    unsigned char   new_key;     /∗ keycode to be put in event */
    unsigned char   mods_mask;   /∗ mask of real mods to be reset */
    unsigned char   mods;        /∗ mask of real mods to take values from */
    unsigned char   vmods_mask0; /∗ first half of mask of virtual mods to be reset */
    unsigned char   vmods_mask1; /∗ other half of mask of virtual mods to be reset */
    unsigned char   vmods0;      /∗ first half of mask of virtual mods to take values from */
    unsigned char   vmods1;      /∗ other half of mask of virtual mods to take values from */
} XkbRedirectKeyAction;
```

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELj0Nb-ep_-QN6B8KrormgU&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)