---
title: curs_in_wch(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/curs_in_wch"
---

# curs_in_wch(3) - Linux man page

## Name

**in_wch** , **mvin_wch** , **mvwin_wch** , **win_wch** - extract a complex character and rendition from a window

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH_0Wyts1E3KUMVA9JpBFTA&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT8Qh3OzeH76WP9mVR6UH7kbTlz6qXy_5puXxeJsuVHTWdZQdwyUKfjeSYFIQ7bvsUOgUup_umtLNIgCYHdSL4gswM7Xg)

**#include <curses.h>**

**int in_wch(cchar_t *** *wcval* **);  
int mvin_wch(int** *y* **, int** *x* **, cchar_t *** *wcval* **);  
int mvwin_wch(WINDOW *** *win* **, int** *y* **, int** *x* **, cchar_t *** *wcval* **);  
int win_wch(WINDOW *** *win* **, cchar_t *** *wcval* **);**

## Description

These functions extract the complex character and rendition from the current position in the named window into the **cchar_t** object referenced by wcval.

## Return Value

No errors are defined in the XSI Curses standard. This implementation checks for null pointers, returns ERR in that case. Also, the *mv* routines check for error moving the cursor, returning ERR in that case. Otherwise they return OK

## Notes

Note that all of these routines may be macros.

## Portability

These functions are described in the XSI Curses standard, Issue 4.

## See Also

**curses** (3X), **curs_inch** (3X).