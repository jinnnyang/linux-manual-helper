---
title: "tk_clipboardappend(3): Manage clipboard - Linux man pagetemu"
source: "https://linux.die.net/man/3/tk_clipboardappend"
---

# tk_clipboardappend(3) - Linux man page

## Name

Tk_ClipboardClear, Tk_ClipboardAppend - Manage the clipboard

## Synopsis

```
#include <tk.h>

 int
 Tk_ClipboardClear ( interp, tkwin )

int
 Tk_ClipboardAppend ( interp, tkwin, target, format, buffer )
```

## Arguments

Tcl_Interp **interp* (in)

Interpreter to use for reporting errors.

Tk_Window *tkwin* (in)

Window that determines which display's clipboard to manipulate.

Atom *target* (in)

Conversion type for this clipboard item; has same meaning as *target* argument to **Tk_CreateSelHandler** .

Atom *format* (in)

Representation to use when data is retrieved; has same meaning as *format* argument to **Tk_CreateSelHandler** .

char **buffer* (in)

Null terminated string containing the data to be appended to the clipboard.

_________________________________________________________________

## Description

These two procedures manage the clipboard for Tk. The clipboard is typically managed by calling **Tk_ClipboardClear** once, then calling **Tk_ClipboardAppend** to add data for any number of targets.

**Tk_ClipboardClear** claims the CLIPBOARD selection and frees any data items previously stored on the clipboard in this application. It normally returns **TCL_OK** , but if an error occurs it returns **TCL_ERROR** and leaves an error message in *interp->result* . **Tk_ClipboardClear** must be called before a sequence of **Tk_ClipboardAppend** calls can be issued.

**Tk_ClipboardAppend** appends a buffer of data to the clipboard. The first buffer for a given *target* determines the *format* for that *target* . Any successive appends for that *target* must have the same format or an error will be returned. **Tk_ClipboardAppend** returns **TCL_OK** if the buffer is successfully copied onto the clipboard. If the clipboard is not currently owned by the application, either because **Tk_ClipboardClear** has not been called or because ownership of the clipboard has changed since the last call to **Tk_ClipboardClear** , **Tk_ClipboardAppend** returns **TCL_ERROR** and leaves an error message in *interp->result* .

In order to guarantee atomicity, no event handling should occur between **Tk_ClipboardClear** and the following **Tk_ClipboardAppend** calls (otherwise someone could retrieve a partially completed clipboard or claim ownership away from this application).

**Tk_ClipboardClear** may invoke callbacks, including arbitrary Tcl scripts, as a result of losing the CLIPBOARD selection, so any calling function should take care to be reentrant at the point **Tk_ClipboardClear** is invoked.

## Keywords

append, clipboard, clear, format, type

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGFkDMALUsHT17omcjv9flM&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ2EkjiUgzYb3dbr83tvvKk-YlPYvaB8Q4miaPTVsqg5RmY-DrD7GPLIJ49BwVaEpk7PeeWloKhV3a7JHtYf54G41vtkg)