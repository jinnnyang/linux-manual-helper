---
title: curs_legacy(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/curs_legacy"
---

# curs_legacy(3) - Linux man page

## Name

**getbegx** , **getbegy** , **getcurx** , **getcury** , **getmaxx** , **getmaxy** , **getparx** , **getpary** - get **curses** cursor and window coordinates

## Synopsis

**#include <curses.h>**

**int getbegx(WINDOW *win);  
int getbegy(WINDOW *win);  
int getcurx(WINDOW *win);  
int getcury(WINDOW *win);  
int getmaxx(WINDOW *win);  
int getmaxy(WINDOW *win);  
int getparx(WINDOW *win);  
int getpary(WINDOW *win);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEQYV9I7WDEqXIoZg1msIX8&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRpLMxMOOtVQr5mx3HK6SkZXMhcUdsV3YOgAUBR-0G2aL6ElUForWRpD2kD0c4igSHvLto65JUNZoc-BhgZABNIpmQQ7g)

The **getbegy** and **getbegx** functions return the same data as **getbegyx** .

The **getcury** and **getcurx** functions return the same data as **getyx** .

The **getmaxy** and **getmaxx** functions return the same data as **getmaxyx** .

The **getpary** and **getparx** functions return the same data as **getparyx** .

## Return Value

These functions return an integer, or ERR if the window parameter is null.

## Notes

All of these interfaces are provided as macros and functions. The macros are suppressed (and only the functions provided) when **NCURSES_OPAQUE** is defined. The standard forms such as **getyx** must be implemented as macros, and (in this implementation) are defined in terms of the functions described here, to avoid reliance on internal details of the WINDOW structure.

## Portability

These functions were supported on Version 7, BSD or System V implementations.

## See Also

**curses** (3X), **curs_getyx** (3X), **curs_opaque** (3X)