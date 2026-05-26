---
title: "aa_init(3): open output display for AA-lib - Linux man page"
source: "https://linux.die.net/man/3/aa_init"
---

# aa_init(3) - Linux man page

## Name

aa_init - open the output display for AA-lib.

## Synopsis

**#include <aalib.h>**

**aa_context *aa_init  
(  
const struct aa_driver *driver,**

**const struct aa_hardware_params *defparams,**

**const void *driverdata**

**);**

## **Parameters**

**const struct aa_driver *driver**
: Driver you want to use. Available drivers are listed in the NULL terminated aa_drivers array.

**const struct aa_hardware_params *defparams**
: Hardware parameters you want. Use aa_defparams for default values.

**const void *driverdata**
: This pointer is passed dirrectly to driver used to specify additional driver dependent parameters.

## Description

This is the most primitive AA-lib initialization function. Allows better control over the process than the easier to use aa_autoinit function.

Every AA-lib program ought to have call to aa_parseoptions before first call to aa_init.

## Returns

Pointer to new AA-lib context or NULL if failed.

## See Also

***[save_d](https://linux.die.net/man/3/save_d)** (3)* , ***[mem_d](https://linux.die.net/man/3/mem_d)** (3)* , ***[aa_help](https://linux.die.net/man/3/aa_help)** (3)* , ***[aa_formats](https://linux.die.net/man/3/aa_formats)** (3)* , ***[aa_fonts](https://linux.die.net/man/3/aa_fonts)** (3)* , ***[aa_dithernames](https://linux.die.net/man/3/aa_dithernames)** (3)* , ***[aa_drivers](https://linux.die.net/man/3/aa_drivers)** (3)* , ***[aa_kbddrivers](https://linux.die.net/man/3/aa_kbddrivers)** (3)* , ***[aa_mousedrivers](https://linux.die.net/man/3/aa_mousedrivers)** (3)* , ***[aa_kbdrecommended](https://linux.die.net/man/3/aa_kbdrecommended)** (3)* , ***[aa_mouserecommended](https://linux.die.net/man/3/aa_mouserecommended)** (3)* , ***[aa_displayrecommended](https://linux.die.net/man/3/aa_displayrecommended)** (3)* , ***[aa_defparams](https://linux.die.net/man/3/aa_defparams)** (3)* , ***[aa_defrenderparams](https://linux.die.net/man/3/aa_defrenderparams)** (3)* , ***[aa_scrwidth](https://linux.die.net/man/3/aa_scrwidth)** (3)* , ***[aa_scrheight](https://linux.die.net/man/3/aa_scrheight)** (3)* , ***[aa_mmwidth](https://linux.die.net/man/3/aa_mmwidth)** (3)* , ***[aa_mmheight](https://linux.die.net/man/3/aa_mmheight)** (3)* , ***[aa_imgwidth](https://linux.die.net/man/3/aa_imgwidth)** (3)* , ***[aa_imgheight](https://linux.die.net/man/3/aa_imgheight)** (3)* , ***[aa_image](https://linux.die.net/man/3/aa_image)** (3)* , ***[aa_text](https://linux.die.net/man/3/aa_text)** (3)* , ***[aa_attrs](https://linux.die.net/man/3/aa_attrs)** (3)* , ***[aa_currentfont](https://linux.die.net/man/3/aa_currentfont)** (3)* , ***[aa_autoinit](https://linux.die.net/man/3/aa_autoinit)** (3)* , ***[aa_autoinitkbd](https://linux.die.net/man/3/aa_autoinitkbd)** (3)* , ***[aa_autoinitmouse](https://linux.die.net/man/3/aa_autoinitmouse)** (3)* , ***[aa_recommendhi](https://linux.die.net/man/3/aa_recommendhi)** (3)* , ***[aa_recommendlow](https://linux.die.net/man/3/aa_recommendlow)** (3)* , ***[aa_initkbd](https://linux.die.net/man/3/aa_initkbd)** (3)* , ***[aa_initmouse](https://linux.die.net/man/3/aa_initmouse)** (3)* , ***[aa_close](https://linux.die.net/man/3/aa_close)** (3)* , ***[aa_uninitkbd](https://linux.die.net/man/3/aa_uninitkbd)** (3)* , ***[aa_uninitmouse](https://linux.die.net/man/3/aa_uninitmouse)** (3)* , ***[aa_fastrender](https://linux.die.net/man/3/aa_fastrender)** (3)* , ***[aa_render](https://linux.die.net/man/3/aa_render)** (3)* , ***[aa_puts](https://linux.die.net/man/3/aa_puts)** (3)* , ***[aa_printf](https://linux.die.net/man/3/aa_printf)** (3)* , ***[aa_gotoxy](https://linux.die.net/man/3/aa_gotoxy)** (3)* , ***[aa_hidecursor](https://linux.die.net/man/3/aa_hidecursor)** (3)* , ***[aa_showcursor](https://linux.die.net/man/3/aa_showcursor)** (3)* , ***[aa_getmouse](https://linux.die.net/man/3/aa_getmouse)** (3)* , ***[aa_hidemouse](https://linux.die.net/man/3/aa_hidemouse)** (3)* , ***[aa_showmouse](https://linux.die.net/man/3/aa_showmouse)** (3)* , ***[aa_registerfont](https://linux.die.net/man/3/aa_registerfont)** (3)* , ***[aa_setsupported](https://linux.die.net/man/3/aa_setsupported)** (3)* , ***[aa_setfont](https://linux.die.net/man/3/aa_setfont)** (3)* , ***[aa_getevent](https://linux.die.net/man/3/aa_getevent)** (3)* , ***[aa_getkey](https://linux.die.net/man/3/aa_getkey)** (3)* , ***[aa_resize](https://linux.die.net/man/3/aa_resize)** (3)* , ***[aa_resizehandler](https://linux.die.net/man/3/aa_resizehandler)** (3)* , ***[aa_parseoptions](https://linux.die.net/man/3/aa_parseoptions)** (3)* , ***[aa_edit](https://linux.die.net/man/3/aa_edit)** (3)* , ***[aa_createedit](https://linux.die.net/man/3/aa_createedit)** (3)* , ***[aa_editkey](https://linux.die.net/man/3/aa_editkey)** (3)* , ***[aa_putpixel](https://linux.die.net/man/3/aa_putpixel)** (3)* , ***[aa_recommendhikbd](https://linux.die.net/man/3/aa_recommendhikbd)** (3)* , ***[aa_recommendlowkbd](https://linux.die.net/man/3/aa_recommendlowkbd)** (3)* , ***[aa_recommendhimouse](https://linux.die.net/man/3/aa_recommendhimouse)** (3)* , ***[aa_recommendlowmouse](https://linux.die.net/man/3/aa_recommendlowmouse)** (3)* , ***[aa_recommendhidisplay](https://linux.die.net/man/3/aa_recommendhidisplay)** (3)* , ***[aa_recommendlowdisplay](https://linux.die.net/man/3/aa_recommendlowdisplay)** (3)*