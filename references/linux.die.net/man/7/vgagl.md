---
title: vgagl(7) - Linux man page
source: "https://linux.die.net/man/7/vgagl"
---

# vgagl(7) - Linux man page

## Name

vgagl - a fast framebuffer-level graphics library based ion svgalib

## Table Of Contents

**0.** Introduction **  
1.** How to use vgagl **  
2.** Description of vgagl functions **  
3.** Macros defined in vgagl.h

## 0. INTRODUCTION

This is a fast framebuffer-level graphics library for linear 1, 2, 3 and 4 byte-per-pixel modes (256-color, hicolor, truecolor). It uses a limited number of functions from svgalib (libvga) for low-level hardware communication (the library is included in the svgalib shared image).

In particular, **[svgalib](https://linux.die.net/man/7/svgalib)** (7) maps the 64K VGA frame buffer window, and this library directly addresses the buffer. For SVGA modes that use more than 64K of screen memory, SVGA paging is required when writing to the physical screen; this is done automatically for most functions (at a certain cost).

Alternatively, any number of virtual screens of any type in system memory can be used, which can then be copied to the physical screen. There is also support for 4 bytes per pixel framebuffers (and copying them to a 3 bytes per pixel context), and limited planar 256 color mode support (copyscreen, aligned putbox).

The planar 256 color modes (available on all VGA cards) can now be used with a virtual screen, which is copied to the physical screen (with optional page-flipping).

Bitmaps are raw, with one (or more) bytes per pixel (like pixmaps in X), stored in row-major order. They are usually manipulated with the getbox and putbox functions.

**vgagl** does also make use of the graphic cards accelerator (if it is supported) in some situations.

A graphics context is just a structure that holds the size of the associated graphics screen, how it is organized, clipping status etc. You can define a custom virtual (system memory) graphics context of any size with the setcontextvirtual function. All operations work on the current context.

Any questions, bug-reports, additions, suggestions etc. are welcome.

## 1. HOW TO USE VGAGL

Programs that use **vgagl** must **#include <vgagl.h>** . Linking must be done with **-lvgagl -lvga** .

Functions in the **vgagl** library have the prefix **gl_*** . To initialize **vgagl** , the graphics context must be set. Example:

: **vga_setmode(G320x200x256);  
  gl_setcontextvga(G320x200x256);**

In this example, the context is set to the physical screen. The context can be saved (only the screen type, not the contents) into a variable, e.g.
: **GraphicsContext physicalscreen;  
  gl_getcontext(&physicalscreen).**

To define a virtual screen in system memory, use **[gl_setcontextvgavirtual](https://linux.die.net/man/3/gl_setcontextvgavirtual)** (3):
: **gl_setcontextvgavirtual(G320x200x256)**

which allocates space for a screen identical to 320x200x256 graphics mode, and makes this virtual screen the current graphics context.

The virtual screen can now be copied to the physical screen as follows:
: **gl_copyscreen(&physicalscreen);**

Note that with a virtual screen in system memory, it is possible to add fast X-Window support to a program, using MITSHM to copy the framebuffer to the screen window.

## 2. DESCRIPTION OF VGAGL FUNCTIONS

**Context management**

**[gl_getcontext](https://linux.die.net/man/3/gl_getcontext)** (3), **[currentcontext](https://linux.die.net/man/3/currentcontext)** (3)
: get the current graphics contents..

**[gl_setcontext](https://linux.die.net/man/3/gl_setcontext)** (3)
: set a previously saved context.

**[gl_setcontextvga](https://linux.die.net/man/3/gl_setcontextvga)** (3)
: set the context to the physical screen.

**[gl_setcontextvgavirtual](https://linux.die.net/man/3/gl_setcontextvgavirtual)** (3)
: set the context to a virtual mode.

**[gl_setcontextvirtual](https://linux.die.net/man/3/gl_setcontextvirtual)** (3)
: define a virtual context.

**[gl_allocatecontext](https://linux.die.net/man/3/gl_allocatecontext)** (3)
: allocate a graphics context.

**[gl_freecontext](https://linux.die.net/man/3/gl_freecontext)** (3)
: free a virtual screen.

**[gl_setcontextwidth](https://linux.die.net/man/3/gl_setcontextwidth)** (3), **[gl_setcontextheight](https://linux.die.net/man/3/gl_setcontextheight)** (3)
: set the dimension of a context.

**Drawing primitives**

**[gl_clearscreen](https://linux.die.net/man/3/gl_clearscreen)** (3)
: clear the screen.

**[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3)
: return pixel value corresponding to an rgb color.

**[gl_setpixel](https://linux.die.net/man/3/gl_setpixel)** (3), **[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)
: draw a pixel.

**[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3)
: return the color of a pixel.

**[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3)
: store color components of a pixel.

**[gl_hline](https://linux.die.net/man/3/gl_hline)** (3)
: draw a horizontal line.

**[gl_line](https://linux.die.net/man/3/gl_line)** (3)
: draw a line.

**[gl_circle](https://linux.die.net/man/3/gl_circle)** (3)
: draw a circle.

**[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3)
: fill a rectangular area.

**Copying of screen buffers and page flipping**

**[gl_copyscreen](https://linux.die.net/man/3/gl_copyscreen)** (3)
: copy the screen contents of contexts.

**[gl_setscreenoffset](https://linux.die.net/man/3/gl_setscreenoffset)** (3)
: set a memory offset for copyscreen.

**[gl_setdisplaystart](https://linux.die.net/man/3/gl_setdisplaystart)** (3)
: set the start of the screen are displayed.

**[gl_enablepageflipping](https://linux.die.net/man/3/gl_enablepageflipping)** (3)
: enables automatic page flipping.

**Clipping**

**[gl_disableclipping](https://linux.die.net/man/3/gl_disableclipping)** (3)
: disables clipping.

**[gl_enableclipping](https://linux.die.net/man/3/gl_enableclipping)** (3)
: enables clipping.

**[gl_setclippingwindow](https://linux.die.net/man/3/gl_setclippingwindow)** (3)
: set the clipping window.

**Text drawing primitives**

**[gl_setfont](https://linux.die.net/man/3/gl_setfont)** (3)
: set the text font to be used.

**[gl_setfontcolors](https://linux.die.net/man/3/gl_setfontcolors)** (3)
: set the font colors.

**[gl_expandfont](https://linux.die.net/man/3/gl_expandfont)** (3)
: expand a packed pixel font.

**[gl_colorfont](https://linux.die.net/man/3/gl_colorfont)** (3)
: change the color of a font.

**[gl_setwritemode](https://linux.die.net/man/3/gl_setwritemode)** (3)
: set the font writemode flags.

**[gl_write](https://linux.die.net/man/3/gl_write)** (3), **[gl_writen](https://linux.die.net/man/3/gl_writen)** (3)
: write a text string.

**[gl_printf](https://linux.die.net/man/3/gl_printf)** (3)
: formatted output to the graphics screen.

**[gl_font8x8](https://linux.die.net/man/3/gl_font8x8)** (3)
: a packed 8x8 pixel font.

**Pix- and Bitmap drawing**

**[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3)
: copy a rectangular pixmap from the screen to a buffer.

**[gl_copybox](https://linux.die.net/man/3/gl_copybox)** (3)
: copy a rectangular screen area.

**[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3)
: copy rectangular area from another context.

**[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3)
: copy a rectangular area to another context.

**[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3)
: copy a pixmap to a rectangular area.

**[gl_putboxpart](https://linux.die.net/man/3/gl_putboxpart)** (3)
: copy a partial pixmap to a rectangular area.

**[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3)
: copy a masked pixmap to a rectangular area.

**[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3)
: copy a compiled masked pixmap to a rectangular area.

**[gl_compileboxmask](https://linux.die.net/man/3/gl_compileboxmask)** (3)
: compress a masked bitmap.

**[gl_compiledboxmasksize](https://linux.die.net/man/3/gl_compiledboxmasksize)** (3)
: compute the size of a compiled masked box.

**[gl_scalebox](https://linux.die.net/man/3/gl_scalebox)** (3)
: scale a pixmap.

**Palette handling**

**[gl_getpalettecolor](https://linux.die.net/man/3/gl_getpalettecolor)** (3), **[gl_getpalettecolors](https://linux.die.net/man/3/gl_getpalettecolors)** (3), **[gl_getpalette](https://linux.die.net/man/3/gl_getpalette)** (3)
: read the color palette.

**[gl_setpalettecolor](https://linux.die.net/man/3/gl_setpalettecolor)** (3), **[gl_setpalettecolors](https://linux.die.net/man/3/gl_setpalettecolors)** (3), **[gl_setpalette](https://linux.die.net/man/3/gl_setpalette)** (3)
: set the color palette.

**[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3)
: set a 256-color RGB palette.

**Triangle primitives from threeDkit**

**[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3)
: draw a solid colored triangle.

**[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3)
: draw a triangle with interpolated colors.

**[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3)
: draw a solid pixmap mapped on a triangle.

**[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3)
: draw a shadowed pixmap mapped on a triangle.

**[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3), **[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3)
: manages a color lookup table for shadowing.

**[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3)
: set a triangle drawing function.

## 3. MACROS DEFINED IN VGAGL.H:

**WIDTH**

The width in pixels of the current graphics context.

**HEIGHT**

Height in pixels.
**BYTESPERPIXEL**
: Number of bytes per pixel (1, 2, 3 or 4).

**BYTEWIDTH**
: Width of a scanline in bytes.

**COLORS**

Number of colors.
**BITSPERPIXEL**
: Number of significant color bits.

**VBUF**

Address of the framebuffer.

**__clip**

Clipping flag.
**__clipx1**
**__clipy1**
: Top-left corner of clipping window.

**__clipx2**
**__clipy2**
: Bottom-right corner of clipping window.

## Bugs

For three bytes per pixel (true color) modes, it is possible that pixels cross a SVGA segment boundary. This should be correctly handled

by most functions, but you never know. It can be avoided by using a logical scanline length that is a divisor of 65536 (a power of 2), like 1024 (as opposed to 960) for 320x200 and 2048 (1920) for 640x480. For 800x600, this is impractical (4096 as opposed to 2400 doesn't fit in 2MB). Alternatively, avoid those functions by using a virtual screen.

## See Also

**[svgalib](https://linux.die.net/man/7/svgalib)** (7), **[libvga.config](https://linux.die.net/man/5/libvga.config)** (5), **[testgl](https://linux.die.net/man/6/testgl)** (6), **[threedkit](https://linux.die.net/man/7/threedkit)** (7), **[currentcontext](https://linux.die.net/man/3/currentcontext)** (3), **[gl_allocatecontext](https://linux.die.net/man/3/gl_allocatecontext)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_clearscreen](https://linux.die.net/man/3/gl_clearscreen)** (3), **[gl_colorfont](https://linux.die.net/man/3/gl_colorfont)** (3), **[gl_compileboxmask](https://linux.die.net/man/3/gl_compileboxmask)** (3), **[gl_compiledboxmasksize](https://linux.die.net/man/3/gl_compiledboxmasksize)** (3), **[gl_copybox](https://linux.die.net/man/3/gl_copybox)** (3), **[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3), **[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3), **[gl_copyscreen](https://linux.die.net/man/3/gl_copyscreen)** (3), **[gl_disableclipping](https://linux.die.net/man/3/gl_disableclipping)** (3), **[gl_enableclipping](https://linux.die.net/man/3/gl_enableclipping)** (3), **[gl_enablepageflipping](https://linux.die.net/man/3/gl_enablepageflipping)** (3), **[gl_expandfont](https://linux.die.net/man/3/gl_expandfont)** (3), **[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3), **[gl_font8x8](https://linux.die.net/man/3/gl_font8x8)** (3), **[gl_freecontext](https://linux.die.net/man/3/gl_freecontext)** (3), **[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3), **[gl_getcontext](https://linux.die.net/man/3/gl_getcontext)** (3), **[gl_getpalette](https://linux.die.net/man/3/gl_getpalette)** (3), **[gl_getpalettecolor](https://linux.die.net/man/3/gl_getpalettecolor)** (3), **[gl_getpalettecolors](https://linux.die.net/man/3/gl_getpalettecolors)** (3), **[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3), **[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3), **[gl_hline](https://linux.die.net/man/3/gl_hline)** (3), **[gl_line](https://linux.die.net/man/3/gl_line)** (3), **[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3), **[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3), **[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3), **[gl_putboxpart](https://linux.die.net/man/3/gl_putboxpart)** (3), **[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3), **[gl_scalebox](https://linux.die.net/man/3/gl_scalebox)** (3), **[gl_setclippingwindow](https://linux.die.net/man/3/gl_setclippingwindow)** (3), **[gl_setcontext](https://linux.die.net/man/3/gl_setcontext)** (3), **[gl_setcontextheight](https://linux.die.net/man/3/gl_setcontextheight)** (3), **[gl_setcontextvga](https://linux.die.net/man/3/gl_setcontextvga)** (3), **[gl_setcontextvgavirtual](https://linux.die.net/man/3/gl_setcontextvgavirtual)** (3), **[gl_setcontextvirtual](https://linux.die.net/man/3/gl_setcontextvirtual)** (3), **[gl_setcontextwidth](https://linux.die.net/man/3/gl_setcontextwidth)** (3), **[gl_setdisplaystart](https://linux.die.net/man/3/gl_setdisplaystart)** (3), **[gl_setfont](https://linux.die.net/man/3/gl_setfont)** (3), **[gl_setfontcolors](https://linux.die.net/man/3/gl_setfontcolors)** (3), **[gl_setpalette](https://linux.die.net/man/3/gl_setpalette)** (3), **[gl_setpalettecolor](https://linux.die.net/man/3/gl_setpalettecolor)** (3), **[gl_setpalettecolors](https://linux.die.net/man/3/gl_setpalettecolors)** (3), **[gl_setpixel](https://linux.die.net/man/3/gl_setpixel)** (3), **[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3), **[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3), **[gl_setscreenoffset](https://linux.die.net/man/3/gl_setscreenoffset)** (3), **[gl_setwritemode](https://linux.die.net/man/3/gl_setwritemode)** (3), **[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3), **[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3), **[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3), **[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3), **[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3), **[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3), **[gl_write](https://linux.die.net/man/3/gl_write)** (3), **[gl_writen](https://linux.die.net/man/3/gl_writen)** (3), **[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3).

## Author

There are many authors of svgalib. This page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The original documentation and most of **vgagl** was done by Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)> though.

## Referenced By

**[accel](https://linux.die.net/man/6/accel)** (6), **[bg_test](https://linux.die.net/man/6/bg_test)** (6), **[convfont](https://linux.die.net/man/1/convfont)** (1), **[dumpreg](https://linux.die.net/man/1/dumpreg)** (1), **[eventtest](https://linux.die.net/man/6/eventtest)** (6), **[fix132x43](https://linux.die.net/man/1/fix132x43)** (1), **[forktest](https://linux.die.net/man/6/forktest)** (6), **[fun](https://linux.die.net/man/6/fun)** (6), **[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[joystick_close](https://linux.die.net/man/3/joystick_close)** (3), **[joystick_getnumbuttons](https://linux.die.net/man/3/joystick_getnumbuttons)** (3), **[joystick_getx](https://linux.die.net/man/3/joystick_getx)** (3), **[joystick_init](https://linux.die.net/man/3/joystick_init)** (3), **[joystick_setdefaulthandler](https://linux.die.net/man/3/joystick_setdefaulthandler)** (3), **[joystick_update](https://linux.die.net/man/3/joystick_update)** (3), **[joytest](https://linux.die.net/man/6/joytest)** (6), **[keyboard_clearstate](https://linux.die.net/man/3/keyboard_clearstate)** (3), **[keyboard_close](https://linux.die.net/man/3/keyboard_close)** (3), **[keyboard_getstate](https://linux.die.net/man/3/keyboard_getstate)** (3), **[keyboard_init_return_fd](https://linux.die.net/man/3/keyboard_init_return_fd)** (3), **[keyboard_keypressed](https://linux.die.net/man/3/keyboard_keypressed)** (3), **[keyboard_setdefaulteventhandler](https://linux.die.net/man/3/keyboard_setdefaulteventhandler)** (3), **[keyboard_translatekeys](https://linux.die.net/man/3/keyboard_translatekeys)** (3), **[keyboard_waitforupdate](https://linux.die.net/man/3/keyboard_waitforupdate)** (3), **[keytest](https://linux.die.net/man/6/keytest)** (6), **[mach32info](https://linux.die.net/man/6/mach32info)** (6), **[mjoytest](https://linux.die.net/man/6/mjoytest)** (6), **[mouse_close](https://linux.die.net/man/3/mouse_close)** (3), **[mouse_getcaps](https://linux.die.net/man/3/mouse_getcaps)** (3), **[mouse_getposition_6d](https://linux.die.net/man/3/mouse_getposition_6d)** (3), **[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3), **[mouse_init](https://linux.die.net/man/3/mouse_init)** (3), **[mouse_seteventhandler](https://linux.die.net/man/3/mouse_seteventhandler)** (3), **[mouse_setposition](https://linux.die.net/man/3/mouse_setposition)** (3), **[mouse_setscale](https://linux.die.net/man/3/mouse_setscale)** (3), **[mouse_setwrap](https://linux.die.net/man/3/mouse_setwrap)** (3), **[mouse_setxrange](https://linux.die.net/man/3/mouse_setxrange)** (3), **[mouse_update](https://linux.die.net/man/3/mouse_update)** (3), **[mouse_waitforupdate](https://linux.die.net/man/3/mouse_waitforupdate)** (3), **[mousetest](https://linux.die.net/man/6/mousetest)** (6), **[plane](https://linux.die.net/man/6/plane)** (6), **[printftest](https://linux.die.net/man/6/printftest)** (6), **[restorefont](https://linux.die.net/man/1/restorefont)** (1), **[restorepalette](https://linux.die.net/man/1/restorepalette)** (1), **[restoretextmode](https://linux.die.net/man/1/restoretextmode)** (1), **[runx](https://linux.die.net/man/1/runx)** (1), **[scrolltest](https://linux.die.net/man/6/scrolltest)** (6), **[setmclk](https://linux.die.net/man/1/setmclk)** (1), **[speedtest](https://linux.die.net/man/6/speedtest)** (6), **[spin](https://linux.die.net/man/6/spin)** (6), **[testaccel](https://linux.die.net/man/6/testaccel)** (6), **[testlinear](https://linux.die.net/man/6/testlinear)** (6), **[textmode](https://linux.die.net/man/1/textmode)** (1), **[threed](https://linux.die.net/man/6/threed)** (6), **[vga_accel](https://linux.die.net/man/3/vga_accel)** (3), **[vga_bitblt](https://linux.die.net/man/3/vga_bitblt)** (3), **[vga_blitwait](https://linux.die.net/man/3/vga_blitwait)** (3), **[vga_claimvideomemory](https://linux.die.net/man/3/vga_claimvideomemory)** (3), **[vga_clear](https://linux.die.net/man/3/vga_clear)** (3), **[vga_copytoplanar16](https://linux.die.net/man/3/vga_copytoplanar16)** (3), **[vga_copytoplanar256](https://linux.die.net/man/3/vga_copytoplanar256)** (3), **[vga_copytoplane](https://linux.die.net/man/3/vga_copytoplane)** (3), **[vga_disabledriverreport](https://linux.die.net/man/3/vga_disabledriverreport)** (3), **[vga_drawline](https://linux.die.net/man/3/vga_drawline)** (3), **[vga_drawpixel](https://linux.die.net/man/3/vga_drawpixel)** (3), **[vga_drawscanline](https://linux.die.net/man/3/vga_drawscanline)** (3), **[vga_drawscansegment](https://linux.die.net/man/3/vga_drawscansegment)** (3), **[vga_dumpregs](https://linux.die.net/man/3/vga_dumpregs)** (3), **[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3), **[vga_fillblt](https://linux.die.net/man/3/vga_fillblt)** (3), **[vga_flip](https://linux.die.net/man/3/vga_flip)** (3), **[vga_getch](https://linux.die.net/man/3/vga_getch)** (3), **[vga_getcolors](https://linux.die.net/man/3/vga_getcolors)** (3), **[vga_getcurrentchipset](https://linux.die.net/man/3/vga_getcurrentchipset)** (3), **[vga_getcurrentmode](https://linux.die.net/man/3/vga_getcurrentmode)** (3), **[vga_getdefaultmode](https://linux.die.net/man/3/vga_getdefaultmode)** (3), **[vga_getkey](https://linux.die.net/man/3/vga_getkey)** (3), **[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3), **[vga_getmodename](https://linux.die.net/man/3/vga_getmodename)** (3), **[vga_getmodenumber](https://linux.die.net/man/3/vga_getmodenumber)** (3), **[vga_getmonitortype](https://linux.die.net/man/3/vga_getmonitortype)** (3), **[vga_getmousetype](https://linux.die.net/man/3/vga_getmousetype)** (3), **[vga_getpalette](https://linux.die.net/man/3/vga_getpalette)** (3), **[vga_getpalvec](https://linux.die.net/man/3/vga_getpalvec)** (3), **[vga_getpixel](https://linux.die.net/man/3/vga_getpixel)** (3), **[vga_getscansegment](https://linux.die.net/man/3/vga_getscansegment)** (3), **[vga_gettextmoderegs](https://linux.die.net/man/3/vga_gettextmoderegs)** (3), **[vga_hasmode](https://linux.die.net/man/3/vga_hasmode)** (3), **[vga_hlinelistblt](https://linux.die.net/man/3/vga_hlinelistblt)** (3), **[vga_imageblt](https://linux.die.net/man/3/vga_imageblt)** (3), **[vga_init](https://linux.die.net/man/3/vga_init)** (3), **[vga_lastmodenumber](https://linux.die.net/man/3/vga_lastmodenumber)** (3), **[vga_lockvc](https://linux.die.net/man/3/vga_lockvc)** (3), **[vga_oktowrite](https://linux.die.net/man/3/vga_oktowrite)** (3), **[vga_puttextfont](https://linux.die.net/man/3/vga_puttextfont)** (3), **[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3), **[vga_runinbackground_version](https://linux.die.net/man/3/vga_runinbackground_version)** (3), **[vga_safety_fork](https://linux.die.net/man/3/vga_safety_fork)** (3), **[vga_screenon](https://linux.die.net/man/3/vga_screenon)** (3), **[vga_setchipset](https://linux.die.net/man/3/vga_setchipset)** (3), **[vga_setchipsetandfeatures](https://linux.die.net/man/3/vga_setchipsetandfeatures)** (3), **[vga_setcolor](https://linux.die.net/man/3/vga_setcolor)** (3), **[vga_setdisplaystart](https://linux.die.net/man/3/vga_setdisplaystart)** (3), **[vga_setegacolor](https://linux.die.net/man/3/vga_setegacolor)** (3), **[vga_setflipchar](https://linux.die.net/man/3/vga_setflipchar)** (3), **[vga_setlinearaddressing](https://linux.die.net/man/3/vga_setlinearaddressing)** (3), **[vga_setlogicalwidth](https://linux.die.net/man/3/vga_setlogicalwidth)** (3), **[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3), **[vga_setmodex](https://linux.die.net/man/3/vga_setmodex)** (3), **[vga_setmousesupport](https://linux.die.net/man/3/vga_setmousesupport)** (3), **[vga_setpage](https://linux.die.net/man/3/vga_setpage)** (3), **[vga_setpalette](https://linux.die.net/man/3/vga_setpalette)** (3), **[vga_setpalvec](https://linux.die.net/man/3/vga_setpalvec)** (3), **[vga_setreadpage](https://linux.die.net/man/3/vga_setreadpage)** (3), **[vga_setrgbcolor](https://linux.die.net/man/3/vga_setrgbcolor)** (3), **[vga_setwritepage](https://linux.die.net/man/3/vga_setwritepage)** (3), **[vga_unlockvc](https://linux.die.net/man/3/vga_unlockvc)** (3), **[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3), **[vga_waitretrace](https://linux.die.net/man/3/vga_waitretrace)** (3), **[vga_white](https://linux.die.net/man/3/vga_white)** (3), **[vgatest](https://linux.die.net/man/6/vgatest)** (6), **[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)