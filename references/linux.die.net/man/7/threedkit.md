---
title: "threedkit(7): set of functions for 3D support - Linux man page"
source: "https://linux.die.net/man/7/threedkit"
---

# threedkit(7) - Linux man page

## Name

threedkit - a set of functions for 3D support.

## Description

The 3dkit consists mainly of the following triangle functions **[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3), **[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3), **[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3), **[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3), **[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3), **[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3), **[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3).

Beware, these functions are not a direct part of the svgalib library. Instead their source is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution.

In case of any such problem, simply get an svgalib distribution from the net. You even don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

The functions are defined in the *tri.o* and *triangl.o* files (or their resp. sources) which you must link to your program.

## EXPLANATION ON 3DKIT.C

This is main engine for 3D rendering.

Program flow:

**1.**

The function called from outside of *3dkit.c* is **TD_drawsolid** . This first calculates the rotation matrix from the camera rotation angles (see below for more details). It then allocates memory for the temporary array for holding temporary coords in subsequently called functions. It also sorts the surfaces from furthest to closest; according to the distance of the centre grid-point of each surface from the camera.
It also establishes whether **ROTATE_OBJECT** option is on and zero's the camera position if so --- this is for displaying the object at the screen centre like in a 3D CAD package, as apposed to virtual reality where the object can be anywhere and the actual camera position can move.

In the case of **ROTATE_OBJECT** being on, although the camera position is zero, some distance has to be placed between the camera and the object (or else it would appear to be infinitely large on the screen). This is done using the variable *s_cam* which is initialized to *distance* which is set by the calling application. It then loops through each surface (ordering them in the way they were just sorted --- i.e. according to *sortarray* indexing) and calls one of five graphic routines to write the 3D surface to the hardware.
**2.**

Assume that **TD_drawsolid** then calls **TD_drawmesh** . Here, each surface grid point is first **TD_translate** 'd into a 2D screen point and stored in the *temp* array. There are obviously w(idth)*h(eight) points in the grid.
Following, each line from the 2D temp array is drawn on the screen. To draw the surface, the corner wishbone (two lines) from each grid square is drawn while advancing across and the down. After completing the scan, the furthest two edges of the surface must then be filled in, vis.: _ _ _ _ _ _
: 
  |_|_|_|_|_|_  
  |_|_|_|_|_|_  
  |_|_|_|_|_|_  
  |_|_|_|_|_|_  
  |_|_|_|_|_|_  
  | | | | | |
  
  To understand the object rotation, a knowledge of matrix multiplication is required. I once derived a camera rotation before I learned matrix computation. It amounted to the same thing, but was unnecessarily complicated to optimise.

**3.**

**TD_translate** called from **TD_drawmesh** (and others) converts from the 3D grid point coordinate to the 2D screen coordinate using: **(a)** the three camera position coordinates, (or the single camera distance value, *s_cam* , if **ROTATE_OBJECT** is set), and **(b)** the three camera rotation angles. However, the three camera rotation angles have already been converted into a rotation matrix when **TD_calc_rotation_matrix** was called by **TD_draw_solid** .
To convert from a 3D coordinate to a 2D screen coordinate, the camera position (or more correctly, the position of the object from the camera) must first be added to each of the 3D grid coordinates. If the user has chosen to use 32 bit values for the discription of the surface, then these must be right shifted to the same size as the 16 bit case.

*x* , *y* and *z* now hold the 3D position of the object relative to the camera centre (or in these terms, the centre of the video screen **RIGHT ON** the screen). The vector **[** *x y z* **]** must now be multiplied by the rotation matrix. The *xt* value must also have the camera distance, *s_cam* , added to it in case the **ROTATE_CAMERA** is set (in which case *x_cam* , *y_cam* and *z_cam* (the camera position) will be zero and instead *s_cam* will have a value to provide the necessary object-camera distance). A test is also made as to whether this value is zero or negative. In the case, the point is too close to the camera, or behind the camera, and must not be drawn.

After the multiplication, the resulting vector **[** *xt yt zt* **]** has been rotated to be aligned with screen. The vector is now adjusted for perspective by dividing the *yt* and *zt* values (horizontal and vertical respectively) by the *xt* value (into the screen). Division is done by **muldiv64** because the intermediate product is larger than 32 bits. *xscale* and *yscale* are factors that scale the image to size. *posx* and *posy* is just the centre of the screen, or more precisely:

The exact position of the pinhole camera viewing the object.
**4.**

**TD_calc_rotation_matrix** calculates the nine entries of the 3 by 3 matrix used in **TD_translate** . In order that only integer arithmetic is performed, these values are stored and used as integers. Since this matrix's entries are always between -1 and +1, they have to be integer left shifted to give them accuracy. **TD_MULCONSTANT** scales them to sufficient bits of accuracy before they are converted to integers.
This also means that results (of multiplications with them) have to be scaled down by the same amount. This scaling is inherent in the final multiplication and division ( **muldiv64** ) done in the **TD_translate** function, so an extra division is not consumed.

The rotation matrix effectively rotates the vector by the Eulerian angles *alpha* , *beta* and *gamma* . These angles represent successive rotations about each of the 3D axes. You can test which angles do what by looking at the calling application. Their precise definitions are not all that important since you can get the keyboard to do the right thing with a little trial and error.
Intrisics of drawing non-transparent surfaces...

to be continued ?!

## See Also

**[vgagl](https://linux.die.net/man/7/vgagl)** (7), **[svgalib](https://linux.die.net/man/7/svgalib)** (7), **[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3), **[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3), **[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3), **[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3), **[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3), **[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3), **[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3), **[plane](https://linux.die.net/man/6/plane)** (6), **[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6).

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

: Paul Sheer  
  P O BOX 890507  
  Lyndhurst  
  Johannesburg 2106  
  South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

## Referenced By

**[currentcontext](https://linux.die.net/man/3/currentcontext)** (3), **[gl_allocatecontext](https://linux.die.net/man/3/gl_allocatecontext)** (3), **[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_clearscreen](https://linux.die.net/man/3/gl_clearscreen)** (3), **[gl_colorfont](https://linux.die.net/man/3/gl_colorfont)** (3), **[gl_compileboxmask](https://linux.die.net/man/3/gl_compileboxmask)** (3), **[gl_compiledboxmasksize](https://linux.die.net/man/3/gl_compiledboxmasksize)** (3), **[gl_copybox](https://linux.die.net/man/3/gl_copybox)** (3), **[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3), **[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3), **[gl_copyscreen](https://linux.die.net/man/3/gl_copyscreen)** (3), **[gl_disableclipping](https://linux.die.net/man/3/gl_disableclipping)** (3), **[gl_enableclipping](https://linux.die.net/man/3/gl_enableclipping)** (3), **[gl_enablepageflipping](https://linux.die.net/man/3/gl_enablepageflipping)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[gl_freecontext](https://linux.die.net/man/3/gl_freecontext)** (3), **[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3), **[gl_getpalettecolors](https://linux.die.net/man/3/gl_getpalettecolors)** (3), **[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3), **[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3), **[gl_hline](https://linux.die.net/man/3/gl_hline)** (3), **[gl_line](https://linux.die.net/man/3/gl_line)** (3), **[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3), **[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3), **[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3), **[gl_putboxpart](https://linux.die.net/man/3/gl_putboxpart)** (3), **[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3), **[gl_scalebox](https://linux.die.net/man/3/gl_scalebox)** (3), **[gl_setclippingwindow](https://linux.die.net/man/3/gl_setclippingwindow)** (3), **[gl_setcontext](https://linux.die.net/man/3/gl_setcontext)** (3), **[gl_setcontextvga](https://linux.die.net/man/3/gl_setcontextvga)** (3), **[gl_setcontextvgavirtual](https://linux.die.net/man/3/gl_setcontextvgavirtual)** (3), **[gl_setcontextvirtual](https://linux.die.net/man/3/gl_setcontextvirtual)** (3), **[gl_setcontextwidth](https://linux.die.net/man/3/gl_setcontextwidth)** (3), **[gl_setdisplaystart](https://linux.die.net/man/3/gl_setdisplaystart)** (3), **[gl_setfont](https://linux.die.net/man/3/gl_setfont)** (3), **[gl_setfontcolors](https://linux.die.net/man/3/gl_setfontcolors)** (3), **[gl_setpalettecolors](https://linux.die.net/man/3/gl_setpalettecolors)** (3), **[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3), **[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3), **[gl_setscreenoffset](https://linux.die.net/man/3/gl_setscreenoffset)** (3), **[gl_setwritemode](https://linux.die.net/man/3/gl_setwritemode)** (3), **[gl_writen](https://linux.die.net/man/3/gl_writen)** (3)