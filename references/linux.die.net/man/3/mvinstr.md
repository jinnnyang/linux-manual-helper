---
title: "mvinstr(3): string of char from curses window - Linux man pagetemu"
source: "https://linux.die.net/man/3/mvinstr"
---

# mvinstr(3) - Linux man page

## Name

**instr** , **innstr** , **winstr** , **winnstr** , **mvinstr** , **mvinnstr** , **mvwinstr** , **mvwinnstr** - get a string of characters from a **curses** window

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFpeuTg3oywcsJhShV5kdtM&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**#include <curses.h>**

**int instr(char *str);  
int innstr(char *str, int n);  
int winstr(WINDOW *win, char *str);  
int winnstr(WINDOW *win, char *str, int n);  
int mvinstr(int y, int x, char *str);  
int mvinnstr(int y, int x, char *str, int n);  
int mvwinstr(WINDOW *win, int y, int x, char *str);  
int mvwinnstr(WINDOW *win, int y, int x, char *str, int n);**

## Description

These routines return a string of characters in *str* , extracted starting at the current cursor position in the named window. Attributes are stripped from the characters. The four functions with *n* as the last argument return a leading substring at most *n* characters long (exclusive of the trailing NUL).

## Return Value

All of the functions return **ERR** upon failure, or the number of characters actually read into the string.

X/Open defines no error conditions. In this implementation, if the window parameter is null or the str parameter is null, a zero is returned.

## Notes

Note that all routines except **winnstr** may be macros.

## Portability

SVr4 does not document whether a length limit includes or excludes the trailing NUL.

The ncurses library extends the XSI description by allowing a negative value for *n* . In this case, the functions return the string ending at the right margin.

## See Also

**curses** (3X).