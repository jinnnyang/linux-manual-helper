---
title: "xclock(1): analog/digital clock for X - Linux man page"
source: "https://linux.die.net/man/1/xclock"
---

# xclock(1) - Linux man page

## Name

xclock - analog / digital clock for X

## Synopsis

**xclock** [ **-help** ] [ **-analog** | **-digital** ] [ **-brief** ] [ **-chime** ] [ **-hd** *color* ] [ **-hl** *color* ] [ **-update** *seconds* ] [ **-strftime** *format* ] [ **-twelve** | **-twentyfour** | **-utime** ] [ **-padding** *number* ] [ **-norender** ] [ **-render** ] [ **-sharp** ] [ **-face** *pattern* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CR_fDIFcCaobnH7vIs8IP057y2ATUgfmDhwHI2vLR5hWxjPqg5wgQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTZAU_QZzRN0rvK42Z4iJ-0kiNt4e67RKtRC1OdbKPOWaYN4CMGK7kRgXZn57ClHt1wZEw_6F5NcnxNKgJNlg7CBWy5dpzJhfZUvPNu3WsejtjOx3OqmaaX3-NcnZ1qO1uENa7KmgzWtv94e85P_UnZgPocrkqfjZw5oBK3mmpyz0xsXiPoQs8YMyebnItuhNygnOVyxEJjAx-Zs9C_QDlfVwl5R0YlHRJpTDGqNfBVU4o_FWP09JhBNNIigXkeAXWDWbx57gwKZX7cQ8tecEebdVXW3TXmUX_IrjnABMy1hqXWBYgFluLd5legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli73s6vo7KUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwi2_M-vo7KUAxU75EwCHVOPHEvwDQKIDgnYEw3QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAKXtQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIhvfPr6OylAMVO-RMAh1TjxxLEAEYASAAEgLBMvD_BwE&num=1&cid=CAQS0QEABaugfVwwDG61klQa9RpPQ75P8_Y_e6pVGU2Yvk70o8LVnPkbWHuJ3D2XgTMsyKo7OGIFvJL8ut0r4UqyxKLarjfMvmOrx87scCEiJabr1JADw_AmbcS5qU010NbbG07uHaXJcK4vCSmkJDHDXnGCr1WndaoTnY0YY_lciFEyb-TVbqok6mRtV13BFh6k5gZ8kb88NZUy5gxupL7k1QDxa9AT3LQAin4K4vf5mmtgXamiaH_oXXw6tZ9rfHbeLVKggnwzNzR3g253yGo8e9OSfhgB&sig=AOD64_0xvINVNbNxeLElrkyCfOAYwPcmYg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D194961840844%26utm_campaign%3D23569330454%26utm_content%3D797539799734%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv()_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23569330454%26gclid%3DEAIaIQobChMIhvfPr6OylAMVO-RMAh1TjxxLEAEYASAAEgLBMvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWM3wsXMaZeLudoLr-HnF1ZakBFNH_PJea5ucTv49OiKnkL8XuQq3cqYdJirBOYNHCv233QashwusCH2T0Rhkhe0bzuNG_xIri0kPFA9uHGyGSC05v5aLYEClDO2u9UMmiFVdRydtMmJBzSutLYbpn7KzDYxfhxg1Od6fJ_Nq4gpHKeqzgcGYJahcRB0GLTqU3dSnKvOmMLrDN585QJaUQtG7BZpD5yJEcJFBK9NXKzamll9VaTwIt7_ClaA1EA-k2zhZzepfVc2P3TieP-fDe4_r7taFRHr_KFZf7eQG9lY0OsZ-ics0g0PB38FyZUK448EDsN3pvND6VWbwVkk2z4zAeAbCwW5AXrKj-Yh4XbEkvQ951OKTkK9wWVvnQ-cusLmxL59DxP76tG8HZK-cM903zKm0lbVOE5HNgyHtjZC2NgicGJZpwkRoccu8Yf8SMorwC2I2O4qL5_wY20T5RJgByRkSufoNoZIPDMQOlQ65Sc4X3R2F51QJQh4eSAEH0pHbz919-Isx--O5HmBx6EAbWlUhF06d7fWasWElzsBbBJEjsR9gbf957_OXdUno0dF-N9b7qDRsypUusKOSLocW1RRd6mznqMZ_kHzcGEnngORuhR1cmlAW143SawveUIW-nwWAYcjqsD-_VOCI3DuwKLTIfQcYN30ESEPvjJNVIi-oPyr9nI4bBF9cF4s_SA9Apck8-qfccJ-YCxNBLtpg_12PjLr7ih4dTAUyFrr54ttYhzn1K7041iv-ieQuqX7ARyOMyLYltLMd70zNUPD8kgXk2kiqMG8O29-g5yyJw5hmn4Sb1ATGiWwDhw94S96RORVr5jLDtknInl7g_3ftyIQQ3k1k3ktOtcZhASf3WhTsK-K7_OmwVTmK5ZAT55t5mlB3mDiEAkTBiI2Q2mbwG_2RYbh4_C1xngok2lyIDF16uTcLUDZVo3XSbNHh5zlxiaeD0m8cmi-Zt-MNJe-9TJetI7z5W_bdtrfBVRdJ7BxsOKPVkM7Kpvxut1-v65mGdFD3io-L1Ggr8F9byW4KyqrpHK36gWnhPxG8lLaNT9lDxhUhXOgyEC7zRtGV0WozuGRLo2khWJ6Cap3zPcUp4rfaPjsIeW2I3LbFkaa3jaLZ4OudkeXIfhNM2hbu7wmCEL7uLFWcktGJH3gwdOYMfOKGMVnmZviarJ-Akd914uQswsj9hkvL8r4IZLuyrz3ojz8edMZ6pq1Fb70aXyvFCFSBjnuwoFl-DG4IHZS95S8d-DcEWboYiaanWuuGQexx5qpbVdLXMJN1CLOH0kU18vNBVB_TdRnaZFgSVcKBhe_dfb-6pajBJyfXvqijuw3racyBerfArxHRJzaM-iYG7KMSN99jXnFgBh4UsykgKWW5xf_mIETYeHAZGfqpTVEiP24cenYtBvUXqNy2OtQLmPu_gPQzgexV1c0FA050bM5uInaBuUrkryv0Ojun7cDCeaeuhmpCcnVTLgiTpht2BHhVpxmoXXlPvRKTreYwe2nIsMobF85HU5WpSXK4mqLW63S5RaWqik-5w_H0VYd0AAOZB8QGq_th0qCUR2cInH32kW5gSw6JfY0PO0TfefFceGbBDNlOnXwH-drb2ekfXsuD7T-japMniNRjON2fSkFd8uFhrXpf08WIL2tGpMYtNf12-DvfDWw5RcLuVMU_MvKNVt400icqGK7bqEW1Trh1CJzuzgPcIFBfkj37AuiCAyM4nyAILVEVD94YDZ-88lfRkiKpG0enwzaYPTypYrk95dUWHkOFICLZXiTyX-sKG4pJ_QcdkqQ26gsmKqbEXpT79U9kzbUg5b0EcipjixkQHPftIf1tBsmm8R5jt5OR7RymurKqB920J31ENekjkYEIOrdN6zeDUcap0PATW6gnW8sGwwowBRF3wsY-OYddCChnDmjWAVrNpLkhid4Yc_yNGE4xL-kK81crNe9iYfe1oSIGAApomUropnTJ3thsOg0_KH5pOm_Uywxr_fDebxXfWhEItnEDAqzcq9GBN-1ILKlg2qj_26mw4K0w0b5VoJBF6QqBZxesozp63nYHocP-VLYF1a_DMiyzcSIrfZBeGrrICsoxXnwqQQ2toMCJozAjyUjd18UdHHp_eKv1fBV7U5TkaZnqjbBJUBVsyyzmL0JiP3wKhlJdRRrNnr3VEfwBaMoGQbKQ6ZN-W01PG8bboLsBtdLnn_8OczZnchfkKUuP87FEBwmDUaKi1TVF6HjHgY18pAGj1xViLzisWy7-PP46Ikj34ByCZQV6hwXYSp1ZbG9szAEIqbuxrIN-gZiHDaZDzg9jUmMaOXyWxW8UNiYOssBoa3UdnPAOemHYDmv8pNo47FKXFBK1iTb4SZVTqbSscQxPAN&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQwQ-9wB_E7lTCMaqlsOF-KfLm3suZg7mGLoJOaGsZDx23GWlrkP3LUjQMtEz9-fFuVQ8wQUdIMH-9mdPtznNDP147bHQ)

The *xclock* program displays the time in analog or digital form. The time is continuously updated at a frequency which may be specified by the user.

## Options

*Xclock* accepts all of the standard X Toolkit command line options along with the additional options listed below:

**-help**

This option indicates that a brief summary of the allowed options should be printed on the standard error.

**-analog**

This option indicates that a conventional 12 hour clock face with tick marks and hands should be used. This is the default.
**-digital** or **-d**
: This option indicates that a 24 hour digital clock should be used.

**-brief**

This option indicates that the digital clock should only display the hours and minutes fields. The default is to show the full time and date information.

**-utime**

This option indicates that a digital clock should display seconds since the Epoch (in format '970012340 seconds since Epoch' instead of a standard 24-hour time.
**-strftime** *format*
: This option allows an **[strftime](https://linux.die.net/man/3/strftime)** (3) format string to be specified for the digital clock's display.

**-twelve**

This option indicates that a digital clock should display the time in twelve hour format.
**-twentyfour**
: This option indicates that a digital clock should display the time in twenty-four hour format. This is the default when a digital clock is used.

**-chime**

This option indicates that the clock should chime once on the half hour and twice on the hour.
**-hands** *color* (or **-hd** *color* )
: This option specifies the color of the hands on an analog clock. The default is *black* . This option is effectively ignored when Xrender is in use.

**-highlight** *color* (or **-hl** *color* )
: This option specifies the color of the edges of the hands on an analog clock, and is only useful on color displays. The default is *black* . This option is effectively ignored when Xrender is in use.

**-update** *seconds*
: This option specifies the frequency in seconds at which *xclock* should update its display. If the clock is obscured and then exposed, it will be updated immediately. A value of 30 seconds or less will enable a second hand on an analog clock. The default is 60 seconds.

**-padding** *number*
: This option specifies the width in pixels of the padding between the window border and clock text or picture. The default is 10 on a digital clock and 8 on an analog clock.

**-render**

This option tells *xclock* to use the Xrender extension to draw an anti-aliased face. This is the default if *xclock* has been compiled with Xrender support. Note that the color selection options and resources used when Xrender is in effect differ from the standard options.
**-norender**
: This option turns off the use of Xrender to draw the clock.

**-sharp**

This option tells *xclock* to use sharper edges when drawn using the Xrender extension.
**-face** *pattern*
: This option specifies the font to use in digital mode when the Xrender extension is used. Patterns are specified using the fontconfig face format described in the *Font Names* section of **fonts.conf** (5).

## X Defaults

This program uses the *Clock* widget. It understands all of the core resource names and classes as well as:

**width (** class **Width)**
: Specifies the width of the clock. The default for analog clocks is 164 pixels; the default for digital clocks is whatever is needed to hold the clock when displayed in the chosen font.

**height (** class **Height)**
: Specifies the height of the clock. The default for analog clocks is 164 pixels; the default for digital clocks is whatever is needed to hold the clock when displayed in the chosen font.

**update (** class **Interval)**
: Specifies the frequency in seconds at which the time should be redisplayed.

**foreground (** class **Foreground)**
: Specifies the color for the tick marks. The default depends on whether *reverseVideo* is specified. If *reverseVideo* is specified the default is *lwhite* , otherwise the default is *black* .

**hands (** class **Foreground)**
: Specifies the color of the insides of the clock's hands. The default depends on whether *reverseVideo* is specified. If *reverseVideo* is specified the default is *lwhite* , otherwise the default is *black* . Note that this resource is not used when Xrender is in effect.

**highlight (** class **Foreground)**
: Specifies the color used to highlight the clock's hands. The default is depends on whether *reverseVideo* is specified. If *reverseVideo* is specified the default is *lwhite* , otherwise the default is *black* . Note that this resource is not used when Xrender is in effect.

**analog (** class **Boolean)**
: Specifies whether or not an analog clock should be used instead of a digital one. The default is True.

**twentyfour (** class **Boolean)**
: Specifies whether or not a digital clock should display the time in twenty-four hour format. The default is True.

**chime (** class **Boolean)**
: Specifies whether or not a bell should be rung on the hour and half hour.

**padding (** class **Margin)**
: Specifies the amount of internal padding in pixels to be used. The default is 8.

**font (** class **Font)**
: Specifies the font to be used for the digital clock. Note that variable width fonts currently will not always display correctly. This font is only used when Xrender is not in effect.

**render (** class **Boolean)**
: Specifies whether or not the Xrender extension should be used for the display. The default is True if *xclock* has been compiled with Xrender support.

When Xrender is in effect, the following additional resources are understood:
**face (** class **FaceName)**
: Specify the pattern for the font to be used for the digital clock when Xrender is used. Patterns are specified using the fontconfig face format described in the *Font Names* section of **fonts.conf** (5).

**sharp (** class **Boolean)**
: Specifies if sharp edges should be used when rendering the clock. The default is False.

**buffer (** class **Boolean)**
: Specifies that the updates of the image are drawn to a pixmap before copied into the window instead drawing them into the window directly.

The defaults of the following color resources depend on whether *reverseVideo* is specified. If *reverseVideo* is specified the default is *lwhite* , otherwise the default is *black* .
**hourColor (** class **Foreground)**
: The color of the hour hand.

**minuteColor (** class **Foreground)**
: The color of the minute hand.

**secondColor (** class **Foreground)**
: The color of the second hand.

**majorColor (** class **Foreground)**
: The color of the major scale ticks (i. e. each five minutes).

**minorColor (** class **Foreground)**
: The color of the minor scale ticks (between major ticks).

## Widgets

In order to specify resources, it is useful to know the hierarchy of the widgets which compose *xclock* . In the notation below, indentation indicates hierarchical structure. The widget class name is given first, followed by the widget instance name.

```
XClock  xclock
```

Clock clock

## Environment

**DISPLAY**

to get the default host and display number.
**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## Files

*/usr/share/X11/app-defaults/XClock*

: specifies required resources

## See Also

**[x](https://linux.die.net/man/7/x)** (7), **[xrdb](https://linux.die.net/man/1/xrdb)** (1), **time** (3C), fonts.conf (5).

## Bugs

*Xclock* believes the system clock.

When in digital mode, the string should be centered automatically.

## Authors

Tony Della Fera (MIT-Athena, DEC)  
Dave Mankins (MIT-Athena, BBN)  
Ed Moy (UC Berkeley)

## Referenced By

**[rclock](https://linux.die.net/man/1/rclock)** (1), **[xnest](https://linux.die.net/man/1/xnest)** (1)