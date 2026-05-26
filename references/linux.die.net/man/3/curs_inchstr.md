---
title: curs_inchstr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/curs_inchstr"
---

# curs_inchstr(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH_0Wyts1E3KUMVA9JpBFTA&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS80c5MlG9pV4ibwq1ZKuntM67uNlkYN9rClM0ZhnBHP1-1KzXaPl0rgMweWxqsQs8_RC5iFvJiC-NbQKqka4690MfRxw)