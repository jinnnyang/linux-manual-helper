---
title: glxcopycontext(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/glxcopycontext"
---

# glxcopycontext(3) - Linux man page

## Name

glXCopyContext - copy state from one rendering context to another

## C Specification

void **glXCopyContext** ( Display **dpy* ,

GLXContext *src* ,

GLXContext *dst* ,

unsigned long *mask* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOBo_bBMJO-mCJL8ZyCHEKU&pixel=true) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*dpy*

Specifies the connection to the X server.

*src*

Specifies the source context.

*dst*

Specifies the destination context.

*mask*

Specifies which portions of *src* state are to be copied to *dst* .

## Description

**glXCopyContext** copies selected groups of state variables from *src* to *dst* . *mask* indicates which groups of state variables are to be copied. *mask* contains the bitwise OR of the same symbolic names that are passed to the GL command **glPushAttrib** . The single symbolic constant **GL_ALL_ATTRIB_BITS** can be used to copy the maximum possible portion of rendering state.

The copy can be done only if the renderers named by *src* and *dst* share an address space. Two rendering contexts share an address space if both are nondirect using the same server, or if both are direct and owned by a single process. Note that in the nondirect case it is not necessary for the calling threads to share an address space, only for their related rendering contexts to share an address space.

Not all values for GL state can be copied. For example, pixel pack and unpack state, render mode state, and select and feedback state are not copied. The state that can be copied is exactly the state that is manipulated by the GL command **  
glPushAttrib** .

An implicit **glFlush** is done by **glXCopyContext** if *src* is the current context for the calling thread.

## Notes

A *process* is a single execution environment, implemented in a single address space, consisting of one or more threads.

A *thread* is one of a set of subprocesses that share a single address space, but maintain separate program counters, stack spaces, and other related global data. A *thread* that is the only member of its subprocess group is equivalent to a *process* .

## Errors

**BadMatch** is generated if rendering contexts *src* and *dst* do not share an address space or were not created with respect to the same screen.

**BadAccess** is generated if *dst* is current to any thread (including the calling thread) at the time **glXCopyContext** is called.

**GLXBadCurrentWindow** is generated if *src* is the current context and the current drawable is a window that is no longer valid.

**GLXBadContext** is generated if either *src* or *dst* is not a valid GLX context.

## See Also

**glPushAttrib** , **glXCreateContext** , **glXIsDirect**