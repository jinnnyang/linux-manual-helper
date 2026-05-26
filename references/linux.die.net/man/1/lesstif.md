---
title: "lesstif(1): open-source Motif replacement - Linux man page"
source: "https://linux.die.net/man/1/lesstif"
---

# lesstif(1) - Linux man page

## Name

LessTif - an open-source Motif replacement

## Summary

**LessTif** is a free replacement for OSF/Motif®.

As with Motif®, LessTif consists of a widget set, a window manager, and a UIL implementation (libMrm and the UIL compiler). In LessTif, our main area of attention is the widget set. We also have a working window manager mwm, but UIL is not under very active development.

LessTif is licensed under the LGPL, the Library Gnu Public License. The license itself accompanies LessTif in the file COPYING.LIB. More information can be obtained from the Free Software Foundation.

## Debugging

For more info on Debugging check out our documentation in HTML format.

## Environment Variables

DEBUG_SOURCES
: Colon-separated list of files from which debug output is generated. Special values "all"/"none" have obvious meaning. To block entries from a list, add a "-" prefix. You may use an asterisk "*" as a wildcard as well.

DEBUG_FILE
: If this variable exists, then the file is being used for output. If "%p" is part of the value of DEBUG_FILE, then it is replaced by the current process id.

DEBUG_PRINT_WIDGETID
: If this variable exists, then all widgets printed with XdbDebug() etc. will also print their widget ID. If the variable doesn't exist, then they only print their name for identification.

DEBUG_REDIRECT_XMWARNING
: 
  If this variable exists any output of _XmWarning()
  
  and equivalent functions is sent to the file specified by **DEBUG_FILE**

DEBUG_SIGNAL
: 
  Specifies the name of the signal which should be used to switch the built-in LessTif debugging system. Valid values depend on the system on which LessTif was compiled and is running and are a subset of:
  
  SIGUNUSED, SIGUSR1, SIGUSR2, SIGUSR3, SIGBREAK

DEBUG_TOGGLE
: Specifies the initial status of the built-in LessTif debugging system. Valid values are 'on' and 'off'

## Interfaces

The following interfaces exist to Set, Toggle and Query the current status of the debugging subsystem:

void **_LtDebugSet** (Boolean flag);

void **_LtDebugToggle** (void);

Boolean **_LtDebugQueryState** (void);

## Source Code

The major part of the source code which implements the debugging system of LessTif resides in */lib/Xm/DebugUtil.c* Using the preprocessor define *LESSTIF_PRODUCTION* the relevant code sections are en-/disabled during the build process.

## See Also

**Clients** :

> ***[mwm](https://linux.die.net/man/1/mwm)** (1) **[uil](https://linux.die.net/man/1/uil)** (1) **[xmbind](https://linux.die.net/man/1/xmbind)** (1)*

**Tools** :

> ***ltversion** (1)*

**Other Widget Sets** :

> ***xbae** (1) **xlt** (1)*

**Motif Widgets** :

> ***[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3) **[xmarrowbutton](https://linux.die.net/man/3/xmarrowbutton)** (3) **[xmarrowbuttongadget](https://linux.die.net/man/3/xmarrowbuttongadget)** (3) **[xmbulletinboard](https://linux.die.net/man/3/xmbulletinboard)** (3) **[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3) **XmCascadeButtonGCacheObj** (3) **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3) **[xmcombobox](https://linux.die.net/man/3/xmcombobox)** (3) **[xmcommand](https://linux.die.net/man/3/xmcommand)** (3) **[xmdesktop](https://linux.die.net/man/3/xmdesktop)** (3) **[xmdialogshell](https://linux.die.net/man/3/xmdialogshell)** (3) **[xmdialogshellext](https://linux.die.net/man/3/xmdialogshellext)** (3) **[xmdisplay](https://linux.die.net/man/3/xmdisplay)** (3) **[xmdragcontext](https://linux.die.net/man/3/xmdragcontext)** (3) **[xmdragicon](https://linux.die.net/man/3/xmdragicon)** (3) **[xmdragovershell](https://linux.die.net/man/3/xmdragovershell)** (3) **[xmdrawingarea](https://linux.die.net/man/3/xmdrawingarea)** (3) **[xmdrawnbutton](https://linux.die.net/man/3/xmdrawnbutton)** (3) **[xmdropsitemanager](https://linux.die.net/man/3/xmdropsitemanager)** (3) **[xmdroptransfer](https://linux.die.net/man/3/xmdroptransfer)** (3) **[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3) **[xmform](https://linux.die.net/man/3/xmform)** (3) **[xmframe](https://linux.die.net/man/3/xmframe)** (3) **[xmgadget](https://linux.die.net/man/3/xmgadget)** (3) **[xmgrabshell](https://linux.die.net/man/3/xmgrabshell)** (3) **XmIconGCacheObj** (3) **[xmicongadget](https://linux.die.net/man/3/xmicongadget)** (3) **[xmlabel](https://linux.die.net/man/3/xmlabel)** (3) **XmLabelGCacheObj** (3) **[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3) **[xmlist](https://linux.die.net/man/3/xmlist)** (3) **[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3) **[xmmanager](https://linux.die.net/man/3/xmmanager)** (3) **[xmmenushell](https://linux.die.net/man/3/xmmenushell)** (3) **[xmmessagebox](https://linux.die.net/man/3/xmmessagebox)** (3) **[xmnotebook](https://linux.die.net/man/3/xmnotebook)** (3) **[xmpanedwindow](https://linux.die.net/man/3/xmpanedwindow)** (3) **[xmprimitive](https://linux.die.net/man/3/xmprimitive)** (3) **[xmprotocol](https://linux.die.net/man/3/xmprotocol)** (3) **[xmpushbutton](https://linux.die.net/man/3/xmpushbutton)** (3) **XmPushButtonGCacheObj** (3) **[xmpushbuttongadget](https://linux.die.net/man/3/xmpushbuttongadget)** (3) **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3) **[xmsash](https://linux.die.net/man/3/xmsash)** (3) **[xmscale](https://linux.die.net/man/3/xmscale)** (3) **[xmscreen](https://linux.die.net/man/3/xmscreen)** (3) **[xmscrollbar](https://linux.die.net/man/3/xmscrollbar)** (3) **[xmscrolledwindow](https://linux.die.net/man/3/xmscrolledwindow)** (3) **[xmselectionbox](https://linux.die.net/man/3/xmselectionbox)** (3) **[xmseparator](https://linux.die.net/man/3/xmseparator)** (3) **XmSeparatorGCacheObj** (3) **[xmseparatorgadget](https://linux.die.net/man/3/xmseparatorgadget)** (3) **[xmspinbox](https://linux.die.net/man/3/xmspinbox)** (3) **[xmtearoffbutton](https://linux.die.net/man/3/xmtearoffbutton)** (3) **[xmtext](https://linux.die.net/man/3/xmtext)** (3) **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) **[xmtogglebutton](https://linux.die.net/man/3/xmtogglebutton)** (3) **XmToggleButtonGCacheObj** (3) **[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3) **XmVendorShellExt** (3) **[xmworld](https://linux.die.net/man/3/xmworld)** (3)*

**Xt Widgets** :

> ***[applicationshell](https://linux.die.net/man/3/applicationshell)** (3) **[composite](https://linux.die.net/man/3/composite)** (3) **[core](https://linux.die.net/man/3/core)** (3) **[object](https://linux.die.net/man/3/object)** (3) **[overrideshell](https://linux.die.net/man/3/overrideshell)** (3) **[shell](https://linux.die.net/man/3/shell)** (3) **[toplevelshell](https://linux.die.net/man/3/toplevelshell)** (3) **[transientshell](https://linux.die.net/man/3/transientshell)** (3) **[wmshell](https://linux.die.net/man/3/wmshell)** (3) **[rect](https://linux.die.net/man/3/rect)** (3) **[unnamedobj](https://linux.die.net/man/3/unnamedobj)** (3) **[constraint](https://linux.die.net/man/3/constraint)** (3) **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3)*

**File Formats** :

> ***[mwmrc](https://linux.die.net/man/5/mwmrc)** (5)*

**Utility Functions** :

> ***[xmclipboard](https://linux.die.net/man/3/xmclipboard)** (3) **[lesstifinternals](https://linux.die.net/man/3/lesstifinternals)** (3)*

**Internet Resources** :

> The LessTif home page: [http://www.lesstif.org](http://www.lesstif.org/)
> 
> The Free Software Foundation (FSF) home page: [http://www.gnu.org](http://www.gnu.org/)
> 
> The OpenGroup (owners of OSF/Motif® and the X Window System) home page: [http://www.opengroup.org](http://www.opengroup.org/)

## Referenced By

**[virtualbindings](https://linux.die.net/man/5/virtualbindings)** (5)