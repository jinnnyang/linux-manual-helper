---
title: mvinnwstr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/mvinnwstr"
---

# mvinnwstr(3) - Linux man page

## Name

**inwstr** , **innwstr** , **winwstr** , **winnwstr** , **mvinwstr** , **mvinnwstr** , **mvwinwstr** , **mvwinnwstr** - get a string of **wchar_t** characters from a curses window

## Synopsis

```
#include <curses.h>

int inwstr(wchar_t *  str  );
int innwstr(wchar_t *  str  , int   n  );
int winwstr(WINDOW *  win  , wchar_t *  str  );
int winnwstr(WINDOW *  win  , wchar_t *  str  , int   n  );
int mvinwstr(int   y  , int   x  , wchar_t *  str  );
int mvinnwstr(int   y  , int   x  , wchar_t *  str  , int   n  );
int mvwinwstr(WINDOW *  win  , int   y  , int   x  , wchar_t *  str  );
int mvwinnwstr(WINDOW *  win  , int   y  , int   x  , wchar_t *  str  , int   n  );
```

## Description

These routines return a string of **wchar_t** characters in *wstr* , extracted starting at the current cursor position in the named window. Attributes are stripped from the characters. The four functions with *n* as the last argument return a leading substring at most *n* bytes long (exclusive of the trailing NUL). Transfer stops at the end of the current line, or when *n* bytes have been stored at the location referenced by *wstr* .

If the size *n* is not large enough to store a complete character, an error is generated.

## Notes

Note that all routines except **winnwstr** may be macros.

## Return Values

All routines return **ERR** upon failure. Upon successful completion, the * **inwstr** routines return **OK** , and the * **innwstr** routines return the number of characters read into the string.

## See Also

**curses** (3X), **curs_instr** (3X), **curs_in_wchstr** (3X)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDqgrUL_wv5gYegTkMUuMb8&pixel=true) ![https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)