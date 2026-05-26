---
title: "defaultcolormap(3): macros/functions - Linux man pagetemu"
source: "https://linux.die.net/man/3/defaultcolormap"
---

# defaultcolormap(3) - Linux man page

## Name

AllPlanes, BlackPixel, WhitePixel, ConnectionNumber, DefaultColormap, DefaultDepth, XListDepths, DefaultGC, DefaultRootWindow, DefaultScreenOfDisplay, DefaultScreen, DefaultVisual, DisplayCells, DisplayPlanes, DisplayString, XMaxRequestSize, XExtendedMaxRequestSize, LastKnownRequestProcessed, NextRequest, ProtocolVersion, ProtocolRevision, QLength, RootWindow, ScreenCount, ScreenOfDisplay, ServerVendor, VendorRelease - Display macros and functions

## Syntax

unsigned long AllPlanes;

unsigned long BlackPixel(Display * *display* , int *screen_number* );
unsigned long WhitePixel(Display * *display* , int *screen_number* );
int ConnectionNumber(Display * *display* );
Colormap DefaultColormap(Display * *display* , int *screen_number* );
int DefaultDepth(Display * *display* , int *screen_number* );
int *XListDepths(Display * *display* , int *screen_number* , int *count_return* );
GC DefaultGC(Display * *display* , int *screen_number* );
Window DefaultRootWindow(Display * *display* );
Screen *DefaultScreenOfDisplay(Display * *display* );
int DefaultScreen(Display * *display* );
Visual *DefaultVisual(Display * *display* , int *screen_number* );
int DisplayCells(Display * *display* , int *screen_number* );
int DisplayPlanes(Display * *display* , int *screen_number* );
char *DisplayString(Display * *display* );
long XMaxRequestSize(Display * *display* )
long XExtendedMaxRequestSize(Display * *display* )
unsigned long LastKnownRequestProcessed(Display * *display* );
unsigned long NextRequest(Display * *display* );
int ProtocolVersion(Display * *display* );
int ProtocolRevision(Display * *display* );
int QLength(Display * *display* );
Window RootWindow(Display * *display* , int *screen_number* );
int ScreenCount(Display * *display* );
Screen *ScreenOfDisplay(Display * *display* , int *screen_number* );
char *ServerVendor(Display * *display* )
int VendorRelease(Display * *display* )

## Arguments

*display*

Specifies the connection to the X server.
*screen_number*
: Specifies the appropriate screen number on the host server.

*count_return*
: Returns the number of depths.

## Description

The *AllPlanes* macro returns a value with all bits set to 1 suitable for use in a plane argument to a procedure.

The *BlackPixel* macro returns the black pixel value for the specified screen.

The *WhitePixel* macro returns the white pixel value for the specified screen.

The *ConnectionNumber* macro returns a connection number for the specified display.

The *DefaultColormap* macro returns the default colormap ID for allocation on the specified screen.

The *DefaultDepth* macro returns the depth (number of planes) of the default root window for the specified screen.

The *XListDepths* function returns the array of depths that are available on the specified screen. If the specified screen_number is valid and sufficient memory for the array can be allocated, *XListDepths* sets count_return to the number of available depths. Otherwise, it does not set count_return and returns NULL. To release the memory allocated for the array of depths, use *XFree* .

The *DefaultGC* macro returns the default GC for the root window of the specified screen.

The *DefaultRootWindow* macro returns the root window for the default screen.

The *DefaultScreenOfDisplay* macro returns the default screen of the specified display.

The *DefaultScreen* macro returns the default screen number referenced in the *XOpenDisplay* routine.

The *DefaultVisual* macro returns the default visual type for the specified screen.

The *DisplayCells* macro returns the number of entries in the default colormap.

The *DisplayPlanes* macro returns the depth of the root window of the specified screen.

The *DisplayString* macro returns the string that was passed to *XOpenDisplay* when the current display was opened.

The *XMaxRequestSize* function returns the maximum request size (in 4-byte units) supported by the server without using an extended-length protocol encoding. Single protocol requests to the server can be no larger than this size unless an extended-length protocol encoding is supported by the server. The protocol guarantees the size to be no smaller than 4096 units (16384 bytes). Xlib automatically breaks data up into multiple protocol requests as necessary for the following functions: *XDrawPoints* , *XDrawRectangles* , *XDrawSegments* , *XFillArcs* , *XFillRectangles* , and *XPutImage* .

The *XExtendedMaxRequestSize* function returns zero if the specified display does not support an extended-length protocol encoding; otherwise, it returns the maximum request size (in 4-byte units) supported by the server using the extended-length encoding. The Xlib functions *XDrawLines* , *XDrawArcs* , *XFillPolygon* , *XChangeProperty* , *XSetClipRectangles* , and *XSetRegion* will use the extended-length encoding as necessary, if supported by the server. Use of the extended-length encoding in other Xlib functions (for example, *XDrawPoints* , *XDrawRectangles* , *XDrawSegments* , *XFillArcs* , *XFillRectangles* , *XPutImage* ) is permitted but not required; an Xlib implementation may choose to split the data across multiple smaller requests instead.

The *LastKnownRequestProcessed* macro extracts the full serial number of the last request known by Xlib to have been processed by the X server.

The *NextRequest* macro extracts the full serial number that is to be used for the next request.

The *ProtocolVersion* macro returns the major version number (11) of the X protocol associated with the connected display.

The *ProtocolRevision* macro returns the minor protocol revision number of the X server.

The *QLength* macro returns the length of the event queue for the connected display.

The *RootWindow* macro returns the root window.

The *ScreenCount* macro returns the number of available screens.

The *ScreenOfDisplay* macro returns a pointer to the screen of the specified display.

The *ServerVendor* macro returns a pointer to a null-terminated string that provides some identification of the owner of the X server implementation.

The *VendorRelease* macro returns a number related to a vendor's release of the X server.

## See Also

**[blackpixelofscreen](https://linux.die.net/man/3/blackpixelofscreen)** (3), **[imagebyteorder](https://linux.die.net/man/3/imagebyteorder)** (3), **[iscursorkey](https://linux.die.net/man/3/iscursorkey)** (3), **[xopendisplay](https://linux.die.net/man/3/xopendisplay)** (3) *  
Xlib - C Language X Interface*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEq2y68aZCVSUmvMjNiLtuk&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSou8DThQNnd8UfgOVXljUBjujQ6PMvDss85V1Ggs-460RMoFuRlqpDv1CJP44vzY0XhuTcDR52XNiANSLLSTMOEOPQZQ)