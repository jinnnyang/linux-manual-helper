---
title: "erasechar(3): curses environment query routines - Linux man pagetemu"
source: "https://linux.die.net/man/3/erasechar"
---

# erasechar(3) - Linux man page

## Name

**baudrate** , **erasechar** , **erasewchar** , **has_ic** , **has_il** , **killchar** , **killwchar** , **longname** , **term_attrs** , **termattrs** , **termname** - **curses** environment query routines

## Synopsis

**#include <curses.h>**

**int baudrate(void);  
char erasechar(void);  
int erasewchar(wchar_t *** *ch* **);  
bool has_ic(void);  
bool has_il(void);  
char killchar(void);  
int killwchar(wchar_t *** *ch* **);  
char *longname(void);  
attr_t term_attrs(void);  
chtype termattrs(void);  
char *termname(void);**

## Description

The **baudrate** routine returns the output speed of the terminal. The number returned is in bits per second, for example **9600** , and is an integer.

The **erasechar** routine returns the user's current erase character.

The **erasewchar** routine stores the current erase character in the location referenced by *ch* . If no erase character has been defined, the routine fails and the location referenced by *ch* is not changed.

The **has_ic** routine is true if the terminal has insert- and delete- character capabilities.

The **has_il** routine is true if the terminal has insert- and delete-line capabilities, or can simulate them using scrolling regions. This might be used to determine if it would be appropriate to turn on physical scrolling using **scrollok** .

The **killchar** routine returns the user's current line kill character.

The **killwchar** routine stores the current line-kill character in the location referenced by *ch* . If no line-kill character has been defined, the routine fails and the location referenced by *ch* is not changed.

The **longname** routine returns a pointer to a static area containing a verbose description of the current terminal. The maximum length of a verbose description is 128 characters. It is defined only after the call to **initscr** or **newterm** . The area is overwritten by each call to **newterm** and is not restored by **set_term** , so the value should be saved between calls to **newterm** if **longname** is going to be used with multiple terminals.

If a given terminal does not support a video attribute that an application program is trying to use, **curses** may substitute a different video attribute for it. The **termattrs** and **term_attrs** functions return a logical **OR** of all video attributes supported by the terminal using *A_* and *WA_* constants respectively. This information is useful when a **curses** program needs complete control over the appearance of the screen.

The **termname** routine returns the terminal name used by **setupterm** .

## Return Value

**longname** and **termname** return **NULL** on error.

Routines that return an integer return **ERR** upon failure and **OK** (SVr4 only specifies "an integer value other than **ERR** ") upon successful completion.

## Notes

Note that **termattrs** may be a macro.

## Portability

The XSI Curses standard, Issue 4 describes these functions. It changes the return type of **termattrs** to the new type **attr_t** . Most versions of curses truncate the result returned by **termname** to 14 characters.

## See Also

**curses** (3X), **curs_initscr** (3X), **curs_outopts** (3X)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGob4BlrdeC3PEfKeU27Nkg&pixel=true) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR1bkv5VBkB3Fs73hmUcvmPIG8EHcq3LOO8nv5KWNuNF_o-LfaErPeokeyVJu6KyllvPBYwoH9UtDhXJy4jGVdS9Thkyw)