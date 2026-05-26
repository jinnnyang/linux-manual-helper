---
title: "current_field(3): set/get form page number - Linux man pagetemu"
source: "https://linux.die.net/man/3/current_field"
---

# current_field(3) - Linux man page

## Name

**form_page** - set and get form page number

## Synopsis

**#include <form.h>**  
int set_current_field(FORM *form, FIELD *field);  
FIELD *current_field(const FORM *);  
int set_form_page(FORM *form, int n);  
int form_page(const FORM *form);  
int field_index(const FIELD *field);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKeOMiNFtagLngSQjA5cVZA&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSqN9n4SAHBrThefvlXbRTGP01znqcner6yEaAV8J-8IqQ5gtfXbhcJR15pjs9qPoLIN-mzKpfOCtXtf1utwgNDxaVPow)

The function **set_current field** sets the current field of the given form; **current_field** returns the current field of the given form.

The function **set_form_page** sets the form's page number (goes to page *n* of the form).

The function **form_page** returns the form's current page number.

The function **field_index** returns the index of the field in the field array of the form it is connected to. It returns **ERR** if the argument is the null pointer or the field is not connected.

## Return Value

Except for **form_page** , each routine returns one of the following:

**E_OK**

The routine succeeded.
**E_BAD_ARGUMENT**
: Routine detected an incorrect or out-of-range argument.

**E_BAD_STATE**
: Routine was called from an initialization or termination function.

**E_INVALID_FIELD**
: Contents of a field are not valid.

**E_REQUEST_DENIED**
: The form driver could not process the request.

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