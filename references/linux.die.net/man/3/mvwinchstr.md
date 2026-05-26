---
title: mvwinchstr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/mvwinchstr"
---

# mvwinchstr(3) - Linux man page

## Name

**inchstr** , **inchnstr** , **winchstr** , **winchnstr** , **mvinchstr** , **mvinchnstr** , **mvwinchstr** , **mvwinchnstr** - get a string of characters (and attributes) from a **curses** window

## Synopsis

**#include <curses.h>**

**int inchstr(chtype *chstr);  
int inchnstr(chtype *chstr, int n);  
int winchstr(WINDOW *win, chtype *chstr);  
int winchnstr(WINDOW *win, chtype *chstr, int n);  
int mvinchstr(int y, int x, chtype *chstr);  
int mvinchnstr(int y, int x, chtype *chstr, int n);  
int mvwinchstr(WINDOW *win, int y, int x, chtype *chstr);  
int mvwinchnstr(WINDOW *win, int y, int x, chtype *chstr, int n);**

## Description

These routines return a NULL-terminated array of **chtype** quantities, starting at the current cursor position in the named window and ending at the right margin of the window. The four functions with *n* as the last argument, return a leading substring at most *n* characters long (exclusive of the trailing (chtype)0). Constants defined in **<curses.h>** can be used with the **&** (logical AND) operator to extract the character or the attribute alone from any position in the *chstr* [see **curs_inch** (3X)].

## Return Value

All routines return the integer **ERR** upon failure and an integer value other than **ERR** upon successful completion (the number of characters retrieved, exclusive of the trailing 0).

No error conditions are defined. If the *chstr* parameter is null, no data is returned, and the return value is zero.

## Notes

Note that all routines except **winchnstr** may be macros. SVr4 does not document whether the result string is 0-terminated; it does not document whether a length limit argument includes any trailing 0; and it does not document the meaning of the return value.

## Portability

These functions are described in the XSI Curses standard, Issue 4. It is no more specific than the SVr4 documentation on the trailing 0. It does specify that the successful return of the functions is **OK** .

## See Also

**curses** (3X), **curs_inch** (3X).

Comparable functions in the wide-character (ncursesw) library are described in **curs_in_wchstr** (3X).

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESED5gCzcvDUQrOWIUtfo0akk&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/765d8db1-bb86-4601-88af-d44fd1b8f222.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/765d8db1-bb86-4601-88af-d44fd1b8f222.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)