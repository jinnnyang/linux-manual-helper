---
title: "ttk_getcurrenttheme(3): create/use Tk themes - Linux man page"
source: "https://linux.die.net/man/3/ttk_getcurrenttheme"
---

# ttk_getcurrenttheme(3) - Linux man page

## Name

Ttk_CreateTheme, Ttk_GetTheme, Ttk_GetDefaultTheme, Ttk_GetCurrentTheme - create and use Tk themes.

## Synopsis

```
Ttk_Theme Ttk_CreateTheme( interp ,  name ,  parentTheme );
Ttk_Theme Ttk_GetTheme( interp ,  name );
Ttk_Theme Ttk_GetDefaultTheme( interp );
Ttk_Theme Ttk_GetCurrentTheme( interp );
```

## Arguments

Tcl_Interp * *interp* (in)

The Tcl interpreter in which to register/query available themes.

Ttk_Theme *parentTheme* (in)

Fallback or parent theme from which the new theme will inherit elements and layouts.

const char * *name* (in)

The name of the theme.

_________________________________________________________________

## Description

## See Also

Ttk_RegisterLayout, Ttk_BuildLayout