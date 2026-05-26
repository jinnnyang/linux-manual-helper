---
title: curs_in_wchstr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/curs_in_wchstr"
---

# curs_in_wchstr(3) - Linux man page

## Name

**in_wchstr** , **in_wchnstr** , **win_wchstr** , **win_wchnstr** , **mvin_wchstr** , **mvin_wchnstr** , **mvwin_wchstr** , **mvwin_wchnstr** - get an array of complex characters and renditions from a curses window

## Synopsis

```
#include <curses.h>

int in_wchstr(cchar_t *  wchstr  );
int in_wchnstr(cchar_t *  wchstr  , int   n  );
int win_wchstr(WINDOW *  win  , cchar_t *  wchstr  );
int win_wchnstr(WINDOW *  win  , cchar_t *  wchstr  , int   n  );
int mvin_wchstr(int   y  , int   x  , cchar_t *  wchstr  );
int mvin_wchnstr(int   y  , int   x  , cchar_t *  wchstr  , int   n  );
int mvwin_wchstr(WINDOW *  win  , int   y  , int   x  , cchar_t *  wchstr  );
int mvwin_wchnstr(WINDOW *  win  , int   y  , int   x  , cchar_t *  wchstr , int  n  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH_0Wyts1E3KUMVA9JpBFTA&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT6OsMAWXgXK1CEIZIyjQITYqzSD8-9D9r1CIPZskVR8NJbbieLL7JcqzYpY5M2hXx6kblsMO67ooi-KoOzfhow32ptLA)

These functions return an array of complex characters in *wchstr* , starting at the current cursor position in the named window. Attributes (rendition) are stored with the characters.

The **in_wchnstr** , **mvin_wchnstr** , **mvwin_wchnstr** and **win_wchnstr** fill the array with at most *n* **cchar_t** elements.

## Notes

Note that all routines except **win_wchnstr** may be macros.

Reading a line that overflows the array pointed to by *wchstr* with **in_wchstr** , **mvin_wchstr** , **mvwin_wchstr** or **win_wchstr** causes undefined results. Therefore, the use of **in_wchnstr** , **mvin_wchnstr** , **mvwin_wchnstr** , or **win_wchnstr** is recommended.

## Return Values

Upon successful completion, these functions return **OK** . Otherwise, they return **ERR** .

## Portability

The XSI Curses defines no error conditions. This implementation checks for null pointers, returning ERR in that case.

## See Also

Functions: **curses** (3X), **curs_in_wch** (3X), **curs_instr** (3X), **curs_inwstr** (3X) **curs_inchstr** (3X)