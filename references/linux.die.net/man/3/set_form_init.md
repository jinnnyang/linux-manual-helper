---
title: set_form_init(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/set_form_init"
---

# set_form_init(3) - Linux man page

## Name

**form_hook** - set hooks for automatic invocation by applications

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENrT-G862ffjXFWXW30CnvE&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTKkHFd9PTvLsXb-pSuTGnrxx3kq181kgzJc1-k49fRhZmczwaUFdteQtlij_4cUuQBRSus_TtL0DFyDtQA3RKa73Oh1w)

**#include <form.h>**  
int set_field_init(FORM *form, Form_Hook func);  
Form_Hook field_init(const FORM *form);  
int set_field_term(FORM *form, Form_Hook func);  
Form_Hook field_term(const FORM *form);  
int set_form_init(FORM *form, Form_Hook func);  
Form_Hook form_init(const FORM *form);  
int set_form_term(FORM *form, Form_Hook func);  
Form_Hook form_term(const FORM *form);

## Description

These functions make it possible to set hook functions to be called at various points in the automatic processing of input event codes by **form_driver** .

The function **set_field_init** sets a hook to be called at form-post time and each time the selected field changes (after the change). **field_init** returns the current field init hook, if any ( **NULL** if there is no such hook).

The function **set_field_term** sets a hook to be called at form-unpost time and each time the selected field changes (before the change). **field_term** returns the current field term hook, if any ( **NULL** if there is no such hook).

The function **set_form_init** sets a hook to be called at form-post time and just after a page change once it is posted. **form_init** returns the current form init hook, if any ( **NULL** if there is no such hook).

The function **set_form_term** sets a hook to be called at form-unpost time and just before a page change once it is posted. **form_init** returns the current form term hook, if any ( **NULL** if there is no such hook).

## Return Value

Routines that return pointers return **NULL** on error. Other routines return one of the following:

**E_OK**

The routine succeeded.
**E_SYSTEM_ERROR**
: System error occurred (see **errno** ).

## See Also

**curses** (3X), **form** (3X).

## Notes

The header file **<form.h>** automatically includes the header file **<curses.h>** .

## Portability

These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.

## Authors

Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.