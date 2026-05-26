---
title: brlapi__getdrivername(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/brlapi__getdrivername"
---

# brlapi__getdrivername(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIQqMNbDe9S8HNwzEd9MmY4&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -26%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQP_ZYic1f3w8TlU5myKAUbsP01iPvKq1b8AqsvUAnlynGriH9paJJRFc5zaexJx4x_qGlG-8ynbzXFIQ-M4mwGLldO-g)