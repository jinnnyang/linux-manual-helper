---
title: "ttk_addpadding(3): Tk themed geometry utilities - Linux man page"
source: "https://linux.die.net/man/3/ttk_addpadding"
---

# ttk_addpadding(3) - Linux man page

## Name

Ttk_MakeBox, Ttk_PadBox, Ttk_ExpandBox, Ttk_PackBox, Ttk_StickBox, Ttk_PlaceBox, Ttk_BoxContains, Ttk_MakePadding, Ttk_UniformPadding, Ttk_AddPadding, Ttk_RelievePadding, Ttk_GetPaddingFromObj, Ttk_GetBorderFromObj, Ttk_GetStickyFromObj - Tk themed geometry utilities

## Synopsis

```
#include <tkTheme.h>

 Ttk_Box
 Ttk_MakeBox (int  x , int  y , int  width , int  height );

Ttk_Box
 Ttk_PadBox (Ttk_Box  parcel , Ttk_Padding  padding );

Ttk_Box
 Ttk_ExpandBox (Ttk_Box  parcel , Ttk_Padding  padding );

Ttk_Box
 Ttk_PackBox (Ttk_Box * cavity , int  width , int  height , Ttk_Side  side );

Ttk_Box
 Ttk_StickBox (Ttk_Box  parcel , int  width , int  height , unsigned  sticky );

Ttk_Box
 Ttk_PlaceBox (Ttk_Box * cavity , int  width , int  height , Ttk_Side  side , unsigned  sticky );

Ttk_Box
 Ttk_AnchorBox (Ttk_Box  parcel , int  width , int  height , Tk_Anchor  anchor );

Ttk_Padding
 Ttk_MakePadding (short  left , short  top , short  right , short  bottom );

Ttk_Padding
 Ttk_UniformPadding (short  border );

Ttk_Padding
 Ttk_AddPadding (Ttk_Padding  padding1 , Ttk_Padding  padding2 ;

Ttk_Padding
 Ttk_RelievePadding (Ttk_Padding  padding , int  relief );

int
 Ttk_BoxContains (Ttk_Box  box , int  x , int  y );

int
 Ttk_GetPaddingFromObj (Tcl_Interp * interp , Tk_Window  tkwin , Tcl_Obj * objPtr , Ttk_Padding * padding_rtn );

int
 Ttk_GetBorderFromObj (Tcl_Interp * interp , Tcl_Obj * objPtr , Ttk_Padding * padding_rtn );

int
 Ttk_GetStickyFromObj (Tcl_Interp * interp , Tcl_Obj * objPtr , int * sticky_rtn );
```

## Arguments

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVpERi2_GpRefLUi0nBipYhdg5xVspgCtihDgZ5rk15uqshxuwmKjSMHtr2ps9KxKtGtYjBmLBtjjtUitTWwB_FpUjJES1hHXktnQexvgSd-NZSlwN_82YfuC2nIqDK_Ku09r8zOjSrpyFt2EzJfytWf5diS2N4V41pD2X80GaPzbgMcIEB4KxflKDJCJuJiHUSL7J-47OpEO3eHdafAsHzWkzbDwY6-m3ewLcBfbb9O6Lvsc8V78TQokrS9RWcVjPaHeV6RWNhqNEnNjTbbKoK_wag4Bmk47QxubjVrpCAchr5uWfWdAHmLj79qfKuiI8kmD_uDMWgqR8vpvlgvjlIaecNJSXXk6tk8jdFPLBIxO1rz3Zh0rw6ZxLDTfPDE1x5t47dxjYcQ6R-h1CXbgBS9oudQZ_CgHhrjgvTVF8xkY9-h7eyqwRBXEN5YxkvDTxaGwV7WspThgrG65Ir8rL-hcWiFgcGuKH7RujWy1c_Lv2P6ljwWQ1bpd2i_ldwtd4f5faEF_hlnxey_uEpWSmoBYiYzsKpv_x3Qxh7PNHpYTFuTiAoia_ZpKNRlF46C2UKupa4IvsmiE08niNtcR6IWrC3W7SnKmFT8RUyEU-nSMrkOvrloInUx03SSkwcy8clQDmrlCSONoX57wXFSDWq44Zm7BtN1iSRWV6vFVZCZUlWSN7vI7bWiCUfocIb6AvYn266OlCHk6qdLzot30IPIaqw2sW1QOUA06FskUFEm5D8hqx92zm_r9TY4W9CRob025bbBdMYOKv4BsOePhg0Ow3cYwdDPxVz6ZDCk6gKP0cvrJiQfITxqRfbXIk3_YKR0T4xaL0UT4pSqoBCE1gFospF2-caEOI1nE1W_A3HJHqJbICrsCUyiFyXvEvJptrztp4E5os1BVDAobX-6aabYEiLqLS-rJ2mKWHYk2awXTUhEfz-Sd14n2NGSjrh4f6zviz0WCVdYOqIpXpnH6AuZ_4pNclblKIEK7yXItTG2DfiP6h3y2Ffgt0ve5JEO1in9CkNNSvUHYdbRXqld8ji33rvmSx-VQqDuC-0CrSDxc8k_TH5rlBJCOHpTCUgzvbuuVihnj8o-WamIF4Azd1eqOhMMDs7pKw4oGRzEGCM3ZWj9DGRtpgjZkA52Zh5YkKUvGJ8xYE-22iIms0BT6j7z_ClnUFYE8hIw1ObzfpMFLWxtV9PV1WgrH_386EeJf1C_x9sFsDj20sj6AvMQ_9FBsy0kK9RtxH4BsO5z2dmuYvETkEkf-Z0zNg059-RiKVBQE8C8j9FDaz6goYNbcWwKBfFmfYTOiECgu38J6RJad7pOaFDqlB3zx5U5WljV9gnu37McC29xQx7rLVVy_donjag5NDD5UXhlh7L1yXoFa5hJo0gDRBNZ3-IddmtxEijdH60udR7cmn9Pix492-GOwhs63WOhkFVJvTvPg9Zy94oT2tboFTqe6wVTcs0bkXH0S5O1HTgBMnpYHYTGb1q6BY2Ks1rMV9IbrPVQ3DCYzLlZWay8CJ5q54Xy5c2lsUPD6XASkQke9_AD39HPWF3nY0YVrLGj7PDcDspUwq7SXs-9a3-ziRQedmndtnyYqBTbrULcFRbTQP5VVWZex6vmW-9RLkQu_KGmp63aLdUdJ3eG5W7ws-70ydRKulQJSak0KHnZwplGlWOjUXKA4hNOgG-Hpvd5EUxIUsbVuMX1hCmaCAHVTQ5dKqmx2yXgmAT1ulWkTAitzepUmTJisNztgWwiGTLls9rSrlU3EZUttWAV-aYBvzKRAHIDdqDPYDvxh_5dPn0b90OpryvdR-HcUZkQvCyOB_ygMhJBNU-wr1vNR0OguH4iCwFxJUUeFIMMDWc3MheDZnw68oJIOuypOSjaqy4u40BOKJecK7eQkwiEw7COAZ3qUZDJLrGaPTFZiyfK5q2llvR45xme4ju1nxP3pcs4UnwryP1KnUZftbRJcAMcTIyqTNCQ1hvAN699hYAzu2GQRJddo6JA7ecZWnB1RSv7Ia5u45HN3GCP-yIIsYeag3Uq0tPmgmnFJJrH3nar-DywUosJAF4L7kyMwU3de7FTNfsPgUnlsFeH6wbL0SbQmhFaWFuCp358u7LZxsL91c5kecpK23h9C0vy0E-5CX1a0bZ5O8zWVoNPGWJWRV8RRNUrft-86-J1Gno9M44ws23mNMt95-DdZ7rxfq7u7u2dB32LLQFsnCl-7fvkTlsdFJuk2jd7c1zOBpWlt0TFjkCD03IL24sLsyaa95wVKh_L7qQmzSo39PA02MW8tVViYOMjpgwxZ4GgEY7LigByNh9pmye0J-DxF609LyOMMzrID4dcfX01H9Ey_9YczGV1pELIb2V2P-A1HioNzh0K0faWbCNGg41SSPrSJV7OQ_RXvSaJ6Z7j3YtA96oRk8pSJgBK2R8yx8wwZ4ajacdU2QkKHZZKsiWn3DdRJdEBMaIr5IdNQ77qJMIMUsgWfDtfMf7W8AUn6dgVgJSCeeRumwU7qRl6BHoglMGaOF2H1CWpMqt-IVMbXf0A-MJ6HlWeXbXpO3DKUnBh31OBtUuIS-PtCZGMkEHUm850cNztjAW3Sg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTg86c7K8rVEv_Q660GOR7jGLm_2DwDP3-YBAUL-h0gCeE_0ZiSA7-LT7ghvvtQ6tWvqHbmqRMT0ayj4-eQDL670pQbOA)

Tk_Anchor *anchor* (in)

One of the symbolic constants **TK_ANCHOR_N** , **TK_ANCHOR_NE** , etc. See ***[tk_getanchorfromobj](https://linux.die.net/man/3/tk_getanchorfromobj)** (3)* .

Ttk_Box * *cavity* (in/out)

A rectangular region from which a parcel is allocated.

short *border* (in)

Extra padding (in pixels) to add uniformly to each side of a region.

short *bottom* (in)

Extra padding (in pixels) to add to the bottom of a region.

Ttk_Box *box* (in)

Ttk_Box * *box_rtn* (out)

Specifies a rectangular region.

int *height* (in)

The height in pixels of a region.

Tcl_Interp * *interp* (in)

Used to store error messages.

int *left* (in)

Extra padding (in pixels) to add to the left side of a region.

Tcl_Obj * *objPtr* (in)

String value contains a symbolic name to be converted to an enumerated value or bitmask. Internal rep may be be modified to cache corresponding value.

Ttk_Padding *padding* (in)

Ttk_Padding * *padding_rtn* (out)

Extra padding to add on the inside of a region.

Ttk_Box *parcel* (in)

A rectangular region, allocated from a cavity.

int *relief* (in)

One of the standard Tk relief options (TK_RELIEF_RAISED, TK_RELIEF_SUNKEN, etc.). See **Tk_GetReliefFromObj** .

short *right* (in)

Extra padding (in pixles) to add to the right side of a region.

Ttk_Side *side* (in)

One of **TTK_SIDE_LEFT** , **TTK_SIDE_TOP** , **TTK_SIDE_RIGHT** , or **TTK_SIDE_BOTTOM** .

unsigned *sticky* (in)

A bitmask containing one or more of the bits **TTK_STICK_W** (west, or left), **TTK_STICK_E** (east, or right, **TTK_STICK_N** (north, or top), and **TTK_STICK_S** (south, or bottom). **TTK_FILL_X** is defined as a synonym for (TTK_STICK_W|TTK_STICK_E), **TTK_FILL_Y** is a synonym for (TTK_STICK_N|TTK_STICK_S), and **TTK_FILL_BOTH** and **TTK_STICK_ALL** are synonyms for (TTK_FILL_X|TTK_FILL_Y). See also: ***grid** (n)* .

Tk_Window *tkwin* (in)

Window whose screen geometry determines the conversion between absolute units and pixels.

short *top* (in)

Extra padding at the top of a region.

int *width* (in)

The width in pixels of a region.

int *x* (in)

X coordinate of upper-left corner of region.

int *y* (in)

Y coordinate of upper-left corner of region.

_________________________________________________________________

## Boxes

The **Ttk_Box** structure represents a rectangular region of a window:

: 
  ```
  typedef struct {
      int x;
      int y;
      int width;
      int height;
  } Ttk_Box;
  ```

All coordinates are relative to the window.

**Ttk_MakeBox** is a convenience routine that contsructs a **Ttk_Box** structure representing a region *width* pixels wide, *height* pixels tall, at the specified *x, y* coordinates.

**Ttk_PadBox** returns a new box located inside the specified *parcel* , shrunken according to the left, top, right, and bottom margins specified by *padding* .

**Ttk_ExpandBox** is the inverse of **Ttk_PadBox** : it returns a new box surrounding the specified *parcel* , expanded according to the left, top, right, and bottom margins specified by *padding* .

**Ttk_PackBox** allocates a parcel *width* by *height* pixels wide on the specified *side* of the *cavity* , and shrinks the *cavity* accordingly.

**Ttk_StickBox** places a box with the requested *width* and *height* inside the *parcel* according to the *sticky* bits.

**Ttk_PlaceBox** combines **Ttk_PackBox** and **Ttk_StickBox** : it allocates a parcel on the specified *side* of the *cavity* , places a box of the requested size inside the parcel according to *sticky* , and shrinks the *cavity* .

**Ttk_AnchorBox** places a box with the requested *width* and *height* inside the *parcel* according to the specified *anchor* option.

**Ttk_BoxContains** tests if the specified *x, y* coordinate lies within the rectangular region *box* .

## Paddding

The **Ttk_Padding** structure is used to represent borders, internal padding, and external margins:

: 
  ```
  typedef struct {
      short left;
      short top;
      short right;
      short bottom;
  } Ttk_Padding;
  ```

**Ttk_MakePadding** is a convenience routine that contsructs a **Ttk_Padding** structure with the specified left, top, right, and bottom components.

**Ttk_UniformPadding** constructs a **Ttk_Padding** structure with all components equal to the specified *border* .

**Ttk_AddPadding** adds two **Ttk_Padding** s together and returns a combined padding containing the sum of the individual padding components.

**Ttk_RelievePadding** adds an extra 2 pixels of padding to *padding* according to the specified *relief* . If *relief* is **TK_RELIEF_SUNKEN** , adds two pixels at the top and left so the inner region is shifted down and to the left. If it is **TK_RELIEF_RAISED** , adds two pixels at the bottom and right so the inner region is shifted up and to the right. Otherwise, adds 1 pixel on all sides. This is typically used in element geometry procedures to simulate a "pressed-in" look for pushbuttons.

## Conversion Routines

**Ttk_GetPaddingFromObj** converts the string in *objPtr* to a **Ttk_Padding** structure. The string representation is a list of up to four length specifications " *left top right bottom* ". If fewer than four elements are specified, *bottom* defaults to *top* , *right* defaults to *left* , and *top* defaults to *left* . See ****[tk_getpixelsfromobj](https://linux.die.net/man/3/tk_getpixelsfromobj)** (3)** for the syntax of length specifications.

**Ttk_GetBorderFromObj** is the same as **Ttk_GetPaddingFromObj** except that the lengths are specified as integers (i.e., resolution-dependant values like *3m* are not allowed).

**Ttk_GetStickyFromObj** converts the string in *objPtr* to a *sticky* bitmask. The string contains zero or more of the characters **n** , **s** , **e** , or **w** .

## See Also

**[tk_getrelieffromobj](https://linux.die.net/man/3/tk_getrelieffromobj)** (3), **[tk_getpixelsfromobj](https://linux.die.net/man/3/tk_getpixelsfromobj)** (3), **[tk_getanchorfromobj](https://linux.die.net/man/3/tk_getanchorfromobj)** (3)

## Keywords

geometry, padding, margins, box, region, sticky, relief