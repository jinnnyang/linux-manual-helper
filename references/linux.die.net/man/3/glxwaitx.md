---
title: glxwaitx(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/glxwaitx"
---

# glxwaitx(3) - Linux man page

## Name

glXWaitX - complete X execution prior to subsequent GL calls

## C Specification

void **glXWaitX** ( void )

## Description

X rendering calls made prior to **glXWaitX** are guaranteed to be executed before GL rendering calls made after **glXWaitX** . Although the same result can be achieved using **XSync** , **glXWaitX** does not require a round trip to the server, and it is therefore more efficient in cases where client and server are on separate machines.

**glXWaitX** is ignored if there is no current GLX context.

## Notes

**glXWaitX** may or may not flush the GL stream.

## Errors

**GLXBadCurrentWindow** is generated if the drawable associated with the current context of the calling thread is a window, and that window is no longer valid.

## See Also

**glFinish** , **glFlush** , **glXWaitGL** , **XSync**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFeacVw1p5Ej7muKysVIjjA&pixel=true) ![https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)