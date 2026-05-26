---
title: xvisualinfo(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xvisualinfo"
---

# xvisualinfo(3) - Linux man page

## Name

XGetVisualInfo, XMatchVisualInfo, XVisualIDFromVisual, XVisualInfo - obtain visual information and visual structure

## Syntax

XVisualInfo *XGetVisualInfo(Display * *display* , long *vinfo_mask* , XVisualInfo * *vinfo_template* , int * *nitems_return* );

Status XMatchVisualInfo(Display * *display* , int *screen* , int *depth* , int *class* , XVisualInfo * *vinfo_return* );
VisualID XVisualIDFromVisual(Visual * *visual* );

## Arguments

*class*

Specifies the class of the screen.

*depth*

Specifies the depth of the screen.

*display*

Specifies the connection to the X server.
*nitems_return*
: Returns the number of matching visual structures.

*screen*

Specifies the screen.

*visual*

Specifies the visual type.
*vinfo_mask*
: Specifies the visual mask value.

*vinfo_return*
: Returns the matched visual information.

*vinfo_template*
: Specifies the visual attributes that are to be used in matching the visual structures.

## Description

The *XGetVisualInfo* function returns a list of visual structures that have attributes equal to the attributes specified by vinfo_template. If no visual structures match the template using the specified vinfo_mask, *XGetVisualInfo* returns a NULL. To free the data returned by this function, use *XFree* .

The *XMatchVisualInfo* function returns the visual information for a visual that matches the specified depth and class for a screen. Because multiple visuals that match the specified depth and class can exist, the exact visual chosen is undefined. If a visual is found, *XMatchVisualInfo* returns nonzero and the information on the visual to vinfo_return. Otherwise, when a visual is not found, *XMatchVisualInfo* returns zero.

The *XVisualIDFromVisual* function returns the visual ID for the specified visual type.

## Structures

The *XVisualInfo* structure contains:

/* Visual information mask bits */

: 
  ```
  /* Values */
  
  typedef struct {
  ```
  
  Visual *visual;
  
  VisualID visualid;
  
  int screen;
  
  int depth;
  
  int class;
  
  unsigned long red_mask;
  
  unsigned long green_mask;
  
  unsigned long blue_mask;
  
  int colormap_size;
  
  int bits_per_rgb;

} XVisualInfo;

## See Also

**[xfree](https://linux.die.net/man/3/xfree)** (3) *  
Xlib - C Language X Interface*

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELBX0Lgk4f9eYWCVFL-HoaI&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)