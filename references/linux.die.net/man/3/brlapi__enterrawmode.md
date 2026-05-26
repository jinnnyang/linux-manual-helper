---
title: brlapi__enterrawmode(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/brlapi__enterrawmode"
---

# brlapi__enterrawmode(3) - Linux man page

## Name

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIQqMNbDe9S8HNwzEd9MmY4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -34%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -31%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)

Driver-Specific modes - Raw and Suspend Modes mechanism.

**Functions**

int BRLAPI_STDCALL **brlapi_enterRawMode** (const char *driver)
int BRLAPI_STDCALL **brlapi__enterRawMode** ( **brlapi_handle_t** *handle, const char *driver)
int BRLAPI_STDCALL **brlapi_leaveRawMode** (void)
int BRLAPI_STDCALL **brlapi__leaveRawMode** ( **brlapi_handle_t** *handle)
ssize_t BRLAPI_STDCALL **brlapi_sendRaw** (const void *buffer, size_t size)
ssize_t BRLAPI_STDCALL **brlapi__sendRaw** ( **brlapi_handle_t** *handle, const void *buffer, size_t size)
ssize_t BRLAPI_STDCALL **brlapi_recvRaw** (void *buffer, size_t size)
ssize_t BRLAPI_STDCALL **brlapi__recvRaw** ( **brlapi_handle_t** *handle, void *buffer, size_t size)
int BRLAPI_STDCALL **brlapi_suspendDriver** (const char *driver)
int BRLAPI_STDCALL **brlapi__suspendDriver** ( **brlapi_handle_t** *handle, const char *driver)
int BRLAPI_STDCALL **brlapi_resumeDriver** (void)
int BRLAPI_STDCALL **brlapi__resumeDriver** ( **brlapi_handle_t** *handle)

## Detailed Description

If the application wants to directly talk to the braille terminal, it should use Raw Mode. In this special mode, the driver gives the whole control of the terminal to it: *brltty* doesn't work any more.

For this, it simply has to call **brlapi_enterRawMode()** , then **brlapi_sendRaw()** and **brlapi_recvRaw()** , and finally give control back thanks to **brlapi_leaveRawMode()** .

Special care of the terminal should be taken, since one might completely trash the terminal's data, or even lock it! The application should always check for terminal's type thanks to **brlapi_getDriverName()** .

The client can also make brltty close the driver by using **brlapi_suspendDriver()** , and resume it again with **brlapi_resumeDriver()** . This should not be used if possible: raw mode should be sufficient for any use. If not, please ask for features :)

## Function Documentation

**int BRLAPI_STDCALL brlapi__enterRawMode (brlapi_handle_t * handle, const char * driver)**

**int BRLAPI_STDCALL brlapi__leaveRawMode (brlapi_handle_t * handle)**

**ssize_t BRLAPI_STDCALL brlapi__recvRaw (brlapi_handle_t * handle, void * buffer, size_t size)**

**int BRLAPI_STDCALL brlapi__resumeDriver (brlapi_handle_t * handle)**

**ssize_t BRLAPI_STDCALL brlapi__sendRaw (brlapi_handle_t * handle, const void * buffer, size_t size)**

**int BRLAPI_STDCALL brlapi__suspendDriver (brlapi_handle_t * handle, const char * driver)**

**int BRLAPI_STDCALL brlapi_enterRawMode (const char * driver)**

Switch to Raw mode

**Parameters:**
: *driver* Specifies the name of the driver for which the raw communication will be established.

**Returns:**
: 0 on success, -1 on error

**int BRLAPI_STDCALL brlapi_leaveRawMode (void)**

Leave Raw mode

**Returns:**
: 0 on success, -1 on error

**ssize_t BRLAPI_STDCALL brlapi_recvRaw (void * buffer, size_t size)**

Get Raw data

**Parameters:**
: *buffer* points on a buffer where the function will store the received data; *  
  size* holds the buffer size.

**Returns:**
: its size, -1 on error or signal interruption

**int BRLAPI_STDCALL brlapi_resumeDriver (void)**

Resume braille driver

**Returns:**
: -1 on error

**ssize_t BRLAPI_STDCALL brlapi_sendRaw (const void * buffer, size_t size)**

Send Raw data

**Parameters:**
: *buffer* points on the data; *  
  size* holds the packet size.

**Returns:**
: size on success, -1 on error

**int BRLAPI_STDCALL brlapi_suspendDriver (const char * driver)**

Suspend braille driver

**Parameters:**
: *driver* Specifies the name of the driver which will be suspended.

**Returns:**
: -1 on error