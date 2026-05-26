---
title: "xparsecolor(3): obtain color values - Linux man page"
source: "https://linux.die.net/man/3/xparsecolor"
---

# xparsecolor(3) - Linux man page

## Name

XQueryColor, XQueryColors, XLookupColor, XParseColor - obtain color values

## Syntax

int XQueryColor(Display * *display* , Colormap *colormap* , XColor * *def_in_out* );

int XQueryColors(Display * *display* , Colormap *colormap* , XColor *defs_in_out* [], int *ncolors* );
Status XLookupColor(Display * *display* , Colormap *colormap* , char * *color_name* , XColor * *exact_def_return* , XColor * *screen_def_return* );
Status XParseColor(Display * *display* , Colormap *colormap* , char * *spec* , XColor * *exact_def_return* );

## Arguments

*colormap*

Specifies the colormap.
*color_name*
: Specifies the color name string (for example, red) whose color definition structure you want returned.

*def_in_out*
: Specifies and returns the RGB values for the pixel specified in the structure.

*defs_in_out*
: Specifies and returns an array of color definition structures for the pixel specified in the structure.

*display*

Specifies the connection to the X server.
*exact_def_return*
: Returns the exact RGB values.

*ncolors*

Specifies the number of *XColor* structures in the color definition array.
*screen_def_return*
: Returns the closest RGB values provided by the hardware.

*spec*

Specifies the color name string; case is ignored.
*exact_def_return*
: Returns the exact color value for later use and sets the *DoRed* , *DoGreen* , and *DoBlue* flags.

## Description

The *XQueryColor* function returns the current RGB value for the pixel in the *XColor* structure and sets the *DoRed* , *DoGreen* , and *DoBlue* flags. The *XQueryColors* function returns the RGB value for each pixel in each *XColor* structure and sets the *DoRed* , *DoGreen* , and *DoBlue* flags in each structure.

*XQueryColor* and *XQueryColors* can generate *BadColor* and *BadValue* errors.

The *XLookupColor* function looks up the string name of a color with respect to the screen associated with the specified colormap. It returns both the exact color values and the closest values provided by the screen with respect to the visual type of the specified colormap. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. *XLookupColor* returns nonzero if the name is resolved; otherwise, it returns zero.

The *XParseColor* function looks up the string name of a color with respect to the screen associated with the specified colormap. It returns the exact color value. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. *XParseColor* returns nonzero if the name is resolved; otherwise, it returns zero.

*XLookupColor* and *XParseColor* can generate *BadColor* error.

## Color Names

An RGB Device specification is identified by the prefix ''rgb:'' and conforms to the following syntax:

```
rgb: <red>/<green>/<blue>

   <red> ,  <green> ,  <blue>  :=  h  |  hh  |  hhh  |  hhhh
    h  := single hexadecimal digits (case insignificant)
```

Note that *h* indicates the value scaled in 4 bits, *hh* the value scaled in 8 bits, *hhh* the value scaled in 12 bits, and *hhhh* the value scaled in 16 bits, respectively.

For backward compatibility, an older syntax for RGB Device is supported, but its continued use is not encouraged. The syntax is an initial sharp sign character followed by a numeric specification, in one of the following formats:

The R, G, and B represent single hexadecimal digits. When fewer than 16 bits each are specified, they represent the most significant bits of the value (unlike the ''rgb:'' syntax, in which values are scaled). For example, the string ''#3a7'' is the same as ''#3000a0007000''.

An RGB intensity specification is identified by the prefix ''rgbi:'' and conforms to the following syntax:

```
rgbi: <red>/<green>/<blue>
```

Note that red, green, and blue are floating-point values between 0.0 and 1.0, inclusive. The input format for these values is an optional sign, a string of numbers possibly containing a decimal point, and an optional exponent field containing an E or e followed by a possibly signed integer string.

The standard device-independent string specifications have the following syntax:

```
CIEXYZ: <X>/<Y>/<Z>
 CIEuvY: <u>/<v>/<Y>
 CIExyY: <x>/<y>/<Y>
 CIELab: <L>/<a>/<b>
 CIELuv: <L>/<u>/<v>
 TekHVC: <H>/<V>/<C>
```

All of the values (C, H, V, X, Y, Z, a, b, u, v, y, x) are floating-point values. The syntax for these values is an optional plus or minus sign, a string of digits possibly containing a decimal point, and an optional exponent field consisting of an ''E'' or ''e'' followed by an optional plus or minus followed by a string of digits.

## Diagnostics

*BadColor*

A value for a Colormap argument does not name a defined Colormap.

*BadValue*

Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.

## See Also

**[xalloccolor](https://linux.die.net/man/3/xalloccolor)** (3), **[xcreatecolormap](https://linux.die.net/man/3/xcreatecolormap)** (3), **[xstorecolors](https://linux.die.net/man/3/xstorecolors)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[vgd](https://linux.die.net/man/1/vgd)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXzO_l4_k79cA4CF-o5vdT6h5LzBi6OKi4Jeil64HvfNWJapbTzUTlkPYJa70w4Tw4VW-utKTvt1WnzZxeQJTBKPlRgm6be5dWe0ObqDrbpDm7LFKMUfot42L-D2a3Ci1_zGmg6UDT8QBfEADcKAZruc2dXQf7R2mPTUFzg9zSuS1ZBVp-5v_rgmMgljObdgsvNveMa7IRSKQV1Rh_lXc7udQBosg-tlHqxo0r2yiRpp3A64l4v0_fx2oel2QDLqIYk3ZrhVpud5xBDvi54bh9zUTg7D-7S0gg_NyntpkPa5mYbtZZMsv85YMEA-I9-7bcCKGMO5otrwkLQufQufpKpMkynACE6puuX9DaLL3vw3cn67fLFCNFLJMld1ePvlCzXZ05zDAISF3854GXYCSLCihVGk0j6fheg_yxWJF653sCSfS7ZbMLwDmhn7X2E6aFD2K4YmvIOeCqDCHF-Mbzz7rwi09zVh-QYQzyxQARGiX3vfi9qG7Jc-WsDkaf5LfdX51IwGzuqpSIpIxacO9cc-aKAFXmUfuBm_TmG1-3kWbKjx1_DQv3LXcDejiwXIXwk0YsCmEhGlClkZTRA6bsMGZZJHbs8XA2Mdzri2LlCkL4JZGVbNN79ErHdy9yuOgS38IHZ0ufEbwK1S7DffE4tADCDYm8LMulHsBodqkA44mlDT3y1PLk8lirGKg4QcPibcVt5ZgyqQGBiX5QdWlGLqGrbth7KXZSO20nxW8KVQeNtTuc4wpYZQkMVukoUjY7xjTXoGFwu2B1qGnHNn1pb7_MZhHsJ-JLcSB0pMT0pRqj9nDyp6UsRztQQ6W9D4xugm851NFNlxfQgLn02xkn4hgyA0m_o24Yg1-PpKJI_VSVKNSAXeQJhFdaBsJVdEFZZESGqNOVjPLyHEFfqredfdJQSsRnOMsNX1rczM4NFrvVI59Hwlzx5ciV41iy7BONh5jREK6gYQLFgcj14ZcchujG84ygAPFMMQhjBvjV1yIsqiabQTq2PAZLoNvsBiNz8zJO3tFeAm3WXm6pCsMdPNJ4ApvCsYKv7O9WFut0izgK7XjbXl4T6v2RuZ_xUVdKnKRV9gBGpN2uSQWbAjgyip8eyebxWxp65ZFshrspQOWPGIRgf3drk1JIjF23bAQvotXyfS6kG9Wcko6ldj1UxdNbXv53RiANQRAeEZNve8esbZQGXt1x_8SHANi4ZPk446lp2paf7n2SUxNAXR4b22hRlfc7892VZq3A8MT_ALwEO3GZj0gfVMErHXY0cCfi3oKyfpS9WCoqaMzmTGNE9fKu4jGwe-5SVXpgPXqp1hLEOgQRZjqCg_MyDHWU5yPLtKlGikExaHra633N4GMV_phCACtzWHNFDSYHZfH2QIxARZMzl5sPV4tJOAhO6svfdEpuZWcNWzNEf2SgWecglBSzoxgaRrlGbA4H_f6-Og8DoA-_DMugHHvq1MX169uvJGVTtP8gik1ndFBkwHcRczzYs8z78KwcKwUeQaxe4xMKcHPmvt7nlcJWS8S_Ek8Q8qqsuvDgAVtdL4xFr8p0RCpTEnd3W4iATkfSQNQ5w6fSuDW43C9Q2_yDBbT2AeYC5qtj5gve_OzuBjSFrXw5LeuxV52FrilWFxhyy1sQK7kY2I4hi23XQdYb4Lcx4OJcUUvwrJU5E0Sa8m8ShXgxyQMGL7o_g-ElbdSTX-q1eSkC4vVZ2kuZuYFhkiYydtZy7nBWzkj1ff24s8j0wGaW0W7IUhxISZjl0GrqiKjZKHjhv1xik7K5qNmUeUvRrvoXZoXvnTYqwI7-fgoF3spzMECiHLl2pdzSWNBxGjN6uApiY0nrsSpMDr2tfcTfOHGPDq5DQ6TaRr8VjAf2VfJ5SHkjFIdNLzmfwKBcNwO8wTkuaHK14sgnq5civrIAoFik8WslwI4pb0Hd6hn2EwNXY2tybTWM1_dl-j_3R3xs5XCmQ8N7jqdsdPNfOItEs227OFoEKhBO_KbtLYBFpgqYpjQb-_AzuHt7BeYW4E97zWb0qxcoYUJmToofgCN8wSY3hYXYEJ1Hq_5GJmZ-eQZeNyE0g-7XigL7byAH3zQfCgZ-8cCQhVd7BOs5rFHG-HKoicd4gwyGuBpAljodGsUtM-z3hVaMq5LeDiLTpoCSa2DhcyLQq-nWqGvEHsfCtqmlfNDUuTjF6cBOsh5SSEeEJYgpE6hKcb7oAkJ2nncpS0iDHSq3nuWW1rnJNlWdtz0xdNgJHLwhqpLHJnUjI2YlQs48gzkZJK_D9z1atYv1QKy-ngoxXMaYaqJIACwdV2GC-UnzsNbgcE52xapjEr1g14ndSLxwHx-z5Kp5IXTLEDVVf8q_9dgibdVbVXgQ1XX0-e99exKwIuDUjd3qT8CkaW_7d0RgHNRHWO-OSzk6WIAIn9WDmMAh9GErJR5GNG8yaRTtYQBXrffgeDy7HXDqDlKBACQZI3UsO15JihpH2IQkJFRYELP75HfIx1KKJNKSKdUKP7qmWh5SXhGXxL1DhbhpSQZGdtZXLXWkr7C6MoJZX8Q&opi=122715837)Learn moreReplayLearn more