---
title: "allplanes(3): macros/functions - Linux man page"
source: "https://linux.die.net/man/3/allplanes"
---

# allplanes(3) - Linux man page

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

## Referenced By

**[xcreategc](https://linux.die.net/man/3/xcreategc)** (3), **[xerrorevent](https://linux.die.net/man/3/xerrorevent)** (3), **[xflush](https://linux.die.net/man/3/xflush)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW2p0oeD1Er1DalpFFnTVJ4N4vzQbPlCGGZpiNceUvKm5tYVtiHfsa9WRrqKRfZyCxlNQXW3xiMnhwuDat3SNjTdsIK5aw2O2Evft7lzxSQMfc76EZqzsgS8kbeui5BLSopJm3XHeMjSo7Jm3ZyMA2i2A_vHmEkhvUOQzNMn7_sDde-KDnlYO6HXzotFw6QN9rqYvHZZ1CqTlPlR-YNIEjENkWe64F8vHkt2eCq0Lc27EaFE1g4XN55Q0FaX_cSESznbJO64H7cAOabiMQUIr72KGB11iCfg9MhlIZn-QkMHA0vSJ0kHKBR3Kf_8Yc7rDkUSNfbNWahnyxonzGdJffrAmwo38QMYT8uCLNHI6xnefV158KTIGALDwjwh7T4Q0pidxpDr9NXczUdf5SHSfIa2O_BfJaF-Rd3uQT4Yc8hZ_IsNj5plgDRSeq0WJQOB26rzFu5tlhsCwWq-eALW50W_Xf_wQb801pq1xWVwFyNQkaw0Ax-AfxPek1gx0wfURuQ_9TuriRBZr8pR7S4N5kEPRPEmfATLisAcM7vQ7lSVDTaEpYgg6AoFC65KRw01K8tjmt64B9bomA8PkYWgcXQ4GFYul4nyujd4qXNbz0cn0SrFPlRrGJDkhpgHQLJS3EPlYrJupRyYpJcrvjjsFbl4gkZkHtIipB3N4c1tg1-M-utnsCTpzDDklhwk-u5zYzLnS3AjqjE1OvxuTdpxJUMbB4P9gD4o_TxWaNFkGW2aVsIhPgEPT_71wCeshYh2IJxbNGg7pctibmkwbxlAH5JZylsFHrpDJxpbYkkTufa2QnzABdyvjZHdAwdg9L1FYTr4rTZw6Wvnpym_J3BW9vI23Z6ESD85SAApUkuK5nJCXCN3i0TH6e780DrrFJZsO5rJaw6OlAz5Oy8LXu39GUbSk5_umZxVYEqJ59caVkVqgxaoquk84VQ-Oh_0KUzw4gkc8fR6sd0x_xPihweN6PLEUCsJhHDn-0pZcPg0fBXMYVyi5i6MNhHl6Jb3-f7Me7Y1VMLdyx7PO1ZNU0KSQqJNjg0-xEx3eIlKkYGkJ6ryZ6HEPLAtfsC64KQEiVBrcKPVQ8Ub37r_Lu6hFhkC8RbFWfUyMXC1zj4CgPBbTvbZ3yUZyyae0Nn5LxnwFIHlGl8dixWs5aiLIsPKlCGk0EJAkz6VA0chhXg9XKPePrtPp95LihOEHnHU8X9cN6SZEhfBuli_7X9NVcffYR_-3RzBY-B_a9ru_0L-5skSxE3tURo4b1dsxtMW62dh45bvmkNXqXo9YWZjnK5cpTOlE2kDxMJ70DJPb48m6uaFkWi1IDgyHEAuqBt-8nkCj6N0VO8j5fKiCbPuCkdNfBgPe91EcTjOiCZJKnfpogpFFmXozVLgVqgZoB_Ew7XmKt3T86esB6eLVDNCEj1HS8xak2zgsDsBuqd7eWwpUmRYMa2ONFa_loN5JAx7_b__9fM_Wxpdyq7345a24CfkZ-O2sqc8cQdVLRgQfTIl4CQpHcoXq0fx-nkp_g0feQIsxI1jFhQQnVBdVF-lFnRTg2GsBJKUxugYRapNnQ-PI9Ygt58M_a-AISVVXJcaqW64KW6mAQTj_U_LOrf-P61To6Stp403237RRyDDaeGIOhsVTBMD9HpKwnsr7QwuH7Mc6aGvSqeK48MtQPd_OSHWdEiEGQ0EtqgnTL5MKFZiVYjko3C2PIjAypJNrjErxuI6J5PzoBHjqImpuBAYcWgGv52AasfsRq0VUSV3NGFJCzlA9AvskJInLFhB_vsQ0RJAzgsOnwq_sM_DzJttXWzadsVeUzaWNklQg1ApAAElE1KYPRvon1aNogBfhCplwgauMgy9FFyz6KJxXnJDFi9FscBDjkngikubodLm9CCPa7zFEL58_wt3BvTZeB6trrZBBRBXrJw92T2rEwS98NSqVMfQ7LwogMrPsLp_FQHZmXCo7Ai0pRFGqM9VMWRx4DthpoLrD3GZrehrZtXNOH9MLT5cscFGIAPP_roWQsKPOP2_LZWb2pyOBPvVvJEYZtz7aQpQVBXMAOwgs4ruD2M4f-bGz_VyrPpj5BUTgYnbKIcUaHjNqGKJKsS3xxsnrgp1KtjEiel3GreiiLs_VAc2DkwnzGED-KIIACCGKAiEETbv3VZNyMaqi2XWb2om2b3vsgr0-lFw7LZigG66e2k9jjfdOzleQEhiWfUjfiNl52IuYIQCgKXY_ZgH4y3FpmHqR0HIvE0DCeZtu_cBXvaM0Qb7FlXgXqMoK3WfiTj1G9yE_9YGq9tvCtuJTeuWUuKcAQE9Kk9jFu4KUwlopx496vkGAGt9t59BhkGk1ldexwVRLfj0b-YoAHn0y-SgW_9KtKiatTTo1tr0hcdXc9bZlZ7rBmO7uhZsbyDrUkF7CNpZ1VGcWZziULlBCMXv1XL0mxEs0q1wwWnpdNdVumJgNGKzoSYo7imR_UcWQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaScKH18lW4Xoc4IIyT5ZTR5hrVCnKFvNgZuZ2KlgftIAKIUfAU2Gf021826ta16gVF6kuLjtHqu0Q2MAr2Y_FHB-KzxsQ)