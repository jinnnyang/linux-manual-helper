---
title: setmetamode(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/setmetamode"
---

# setmetamode(1) - Linux man page

## Name

setmetamode - define the keyboard meta key handling

## Synopsis

**setmetamode** [ *{meta|bit|metabit | esc|prefix|escprefix}* ]

## Description

Without argument, **setmetamode** prints the current Meta key mode. With argument, it sets the Meta key mode as indicated. The setting before and after the change are reported.

The Meta key mode is specific for each VT (and the VT corresponding to stdin is used). One might use **setmetamode** in /etc/rc to define the initial state of the Meta key mode, e.g. by

: INITTY=/dev/tty[1-8]  
  for tty in $INITTY; do
: setmetamode escprefix < $tty
: done

## Options

esc prefix escprefix

: The Meta key sends an Escape prefix.

meta bit metabit
: The Meta key sets the high order bit of the character.

## See Also

**[loadkeys](https://linux.die.net/man/1/loadkeys)** (1)

## Referenced By

**[console_ioctl](https://linux.die.net/man/4/console_ioctl)** (4) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEA1iHDqan-9WuyhrIIPdU2s&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTc8MxSc2Rl7a_Y8UtXJSAeZ_5aNxzYxfseJGklUuNpzbmTW8Z61Rh3pyBa2oAGRDyMFKVA8vElCJrLczhjzxRNX87ivg)