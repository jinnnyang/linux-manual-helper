---
title: brlapi_info(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/brlapi_info"
---

# brlapi_info(3) - Linux man page

## Name

Getting Terminal information - How to get information about the connected Terminal.

**Defines**

#define **BRLAPI_MAXNAMELENGTH** 31

**Functions**

int BRLAPI_STDCALL **brlapi_getDriverName** (char *buffer, size_t size)
int BRLAPI_STDCALL **brlapi__getDriverName** ( **brlapi_handle_t** *handle, char *buffer, size_t size)
int BRLAPI_STDCALL **brlapi_getDisplaySize** (unsigned int *x, unsigned int *y)
int BRLAPI_STDCALL **brlapi__getDisplaySize** ( **brlapi_handle_t** *handle, unsigned int *x, unsigned int *y)

## Detailed Description

Before using Raw mode or key codes, the application should always check the type of the connected terminal, to be sure it is really the one it expects.

One should also check for display size, so as to adjust further displaying on it.

## Define Documentation

**#define BRLAPI_MAXNAMELENGTH 31**

Maximum name length for names embeded in BrlAPI packets, not counting any termination \0 character

## Function Documentation

**int BRLAPI_STDCALL brlapi__getDisplaySize (brlapi_handle_t * handle, unsigned int * x, unsigned int * y)**

**int BRLAPI_STDCALL brlapi__getDriverName (brlapi_handle_t * handle, char * buffer, size_t size)**

**int BRLAPI_STDCALL brlapi_getDisplaySize (unsigned int * x, unsigned int * y)**

Return the size of the braille display

**int BRLAPI_STDCALL brlapi_getDriverName (char * buffer, size_t size)**

Return the complete name of the driver used by *brltty*

This function fills its argument with the whole name of the braille terminal if available, terminated with a '\0'.

**Parameters:**
: *buffer* is the buffer given by the application; *  
  size* is the maximum size for the name buffer.

**Returns:**
: -1 on error, or a positive value giving the size of the needed buffer, if the supplied one is to small (same as snprintf()).

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECI_TE2IqaHt2cl_YS2zvIU&pixel=true) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)