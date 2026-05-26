---
title: "name(3): convert between names/window tokens - Linux man pagetemu"
source: "https://linux.die.net/man/3/name"
---

# name(3) - Linux man page

## Name

Tk_Name, Tk_PathName, Tk_NameToWindow - convert between names and window tokens

## Synopsis

```
#include <tk.h>

 Tk_Uid
 Tk_Name ( tkwin )

char *
 Tk_PathName ( tkwin )

Tk_Window
 Tk_NameToWindow ( interp, pathName, tkwin )
```

## Arguments

Tk_Window *tkwin* (in)

Token for window.

Tcl_Interp **interp* (out)

Interpreter to use for error reporting.

CONST char **pathName* (in)

Character string containing path name of window.

_________________________________________________________________

## Description

Each window managed by Tk has two names, a short name that identifies a window among children of the same parent, and a path name that identifies the window uniquely among all the windows belonging to the same main window. The path name is used more often in Tk than the short name; many commands, like **bind** , expect path names as arguments.

The **Tk_Name** macro returns a window's short name, which is the same as the *name* argument passed to **Tk_CreateWindow** when the window was created. The value is returned as a Tk_Uid, which may be used just like a string pointer but also has the properties of a unique identifier (see the manual entry for **Tk_GetUid** for details).

The **Tk_PathName** macro returns a hierarchical name for *tkwin* . Path names have a structure similar to file names in Unix but with dots between elements instead of slashes: the main window for an application has the path name ''.''; its children have names like ''.a'' and ''.b''; their children have names like ''.a.aa'' and ''.b.bb''; and so on. A window is considered to be be a child of another window for naming purposes if the second window was named as the first window's *parent* when the first window was created. This is not always the same as the X window hierarchy. For example, a pop-up is created as a child of the root window, but its logical parent will usually be a window within the application.

The procedure **Tk_NameToWindow** returns the token for a window given its path name (the *pathName* argument) and another window belonging to the same main window ( *tkwin* ). It normally returns a token for the named window, but if no such window exists **Tk_NameToWindow** leaves an error message in *interp->result* and returns NULL. The *tkwin* argument to **Tk_NameToWindow** is needed because path names are only unique within a single application hierarchy. If, for example, a single process has opened two main windows, each will have a separate naming hierarchy and the same path name might appear in each of the hierarchies. Normally *tkwin* is the main window of the desired hierarchy, but this need not be the case: any window in the desired hierarchy may be used.

## Keywords

name, path name, token, window

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHLMDR1tZbESlCpfV-bEy3w&pixel=true) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQsLW94cpwj_TYnZVx22ZtK0MXjIFKrNbHOGXmJjnUom-Djl2Y1fOnYSGTr_G-SMm6u1nGH-4A5JPgfwDqGHQEelRthnQ)