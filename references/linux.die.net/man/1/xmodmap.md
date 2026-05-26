---
title: xmodmap(1) - Linux man page
source: "https://linux.die.net/man/1/xmodmap"
---

# xmodmap(1) - Linux man page

## Name

xmodmap - utility for modifying keymaps and pointer button mappings in X

## Synopsis

**xmodmap** [-options ...] [filename]

## Description

The *xmodmap* program is used to edit and display the keyboard *modifier map* and *keymap table* that are used by client applications to convert event keycodes into keysyms. It is usually run from the user's session startup script to configure the keyboard according to personal tastes.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cf1RygVsCaslwpOSzwg_0x-eJB9Kos4SHAbbSlvjmFQoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTgAU_QCPE5WXGCBJpVhsmN4U0Wup_-rrpFMTiO1mNkuLH4_ZevH6BOLAEO99dKyoAQYrMR4kLds2Pcz4XVipEWMjK9Mbsb9jBh4Z1z_u-mO2DDVnQofjc-uMUzLU0Hff463j986kuVuApOtaae5Fle5gTISCa_6o-YN7hofu5GGLSql2V7kTWF73XANDhZVTSeUyIHLacbpv-t1Z6neixVtEyyhNaTnXaXHxyHQOubRPVgfG-ivm0M3HwIBzMIjWFd1DSjc6J1s8tZq9RgJyI8aci8KNkUIeDSftcqGdfS4oDtwATc6OaW2QWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY7qH0xaeylAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMI3Lj1xaeylAMVJPJMAh304zlx8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIj2CUESCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIibX1xaeylAMVJPJMAh304zlxEAEYASAAEgJ8g_D_BwE&num=1&cid=CAQS9AEABaugfQUBPJBIHpsEa9ijZM2nPdKPrRc5vgdyY8Kp-Mjm81mI7YgPX7lo2EliwROh978Bc_qkT04Zai-AiBbDsFYDNSR3VbeS_Fj9FJTDcCzwl8Yfy9dktlWlvaOtNZQV9leL65YX9M7Is1o4lapAkVxkOEsAIlUPlCQ4-1z9fpIfQgeWB9Rj8QDhDeBzx5_J8g1Pk-MFcbX4CT9X22AoYgSMAPHAsTKrGlHKhY_c7g_QpXTrM7WoLKgqCxxolACabQJvYunPrPGl66RiHK2Iecce0zb6o8LR-7EL48MtPkPf03EGYpge7WaSURvMl8oFzPPmGAE&sig=AOD64_1OTKOvQxwmHz0YpMVT8OFdmpkY_Q&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269340%26utm_campaign%3D23535535876%26utm_content%3D805129866607%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIibX1xaeylAMVJPJMAh304zlxEAEYASAAEgJ8g_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVFGac6fxhuK4iS41WPBKEmOkW7bIl_BnWdxaVFf0I7Sq00WsUK9FDgH7YsRlIYJSF3kzENkBy_oo5NZa-aVfAJvMOBtFs5YzjC3FVxEKARjmQGzHzImcb9yRX-_Ps2EeE-_bwyjERIbbr43nIiv8krl19RVwsvUUXUr5phIfWcEQH7Zqjq3B_QSzYLtyfZ90mGQ-qY_BXbUsX0pX2DGXpEJCLLd9wwQucavSQXb-WF73HW1-_XjX4Pph1SaOm-fANgrHhpA1IHo6nJMo2TkQVSaX0XsSbWbmhhtfoN1R8jSJFpibp_b7-yKyshuKzgp3Tozp1KcaIpfavzTJoiGD51vVXgv2IbB40es22iQtpBzzj4tt-9g3j7HzQNOsRX2TQSx1fsZ-etC_n5G0HSpWMr1N-jkCpqP3xBnLx0ybB5VylLcUPirTm6Vr7UvzSjxW_fx3tmLpJZGPRwNGElnhoX7M6uuPuSTnOZ8p10SveqevbVnvZYAmdpmmYylEmbmqbOeE1_XN9dh8rJJLihSx5Q74RljNm2UIVgl5VCPhp3yXYA2xpXCI4RrR4FMarhi8zBFFsxi9dBTtBco0YRSh4vYbioqB_oPOI7ksC6VT7o3DmZleqeQwOVzGr6NHrDrty_6ewxz4eKemWJmlBgx8mNry0STHAOxRsL7YO7khpGtYGnaKAooj-YjJSPtASCAdrfHYyD4xffSKuQcbKzgiNVpsjRnEt3MNFNholN8nDuF9JT-jGigF27SZS79pK_Yls-OF_lMrqCLPAkURowA_XgFF4f_IubZTqXANo2YBYtHPKHHO3dRS7qlqbt4AfMGxWTh15rNukp9ugoFQprGcTS8HvnzN1Ae68T2eZ1BozX6-5-TSO3ZMNTaSK0WzSHGm_JG0nmakY0TtgiRhY5o-Ath3LUd8snwudOaEmzI4iPc6bBfjseWYrPTfMgOSaXKGf_6-2l_5msJ3pZdTrG714eO-a4jmsD7oxNBQoB7mKetJm364Qz49JMYfiNgHGyoAd6ywg82ri8vl1Q1rXTnyBECOBBgofqHL1vzed_Y78L-C3kmhac0bXEPZEMSLlYJWU4oY7NpBW4eBU8dtGWgh4qBpQuVOQRIScQNloCesFWwbDwAipfiurPbZaGEdth5e35NHUzqce9E7DT7SP-pZJF1fHDzvd-3lvT6HFKN35srwZgzSrAH9WIT6hmOe_P8e7MD4STQUfoEePHJGGBijv0_v_g-Q4toVDnXu7AxR0ozPKGdZRAxH42LzayABChm6AcsxarYoH3MMFvsUbWaCAP9spp2_LLVTTXIrMn-WjvUb0_Vn3Q26peXmmrwnX9SOJrwxUxaT5IHcOAXnk__Sv2hItnbhzXqifBMbkSd7Z2ewqrm3qyeQLG13_of3HMAkpOrSeAwTVg-yhUmuS6nf3Sbf6EPsKV3PbUrZMinTFgtshgXdI2nZF-4OprObuD0aD86-1KTojfHVRhH8PV2iS8vGGgW1D_iyMIeTMTgqs_sVjDHfIfv7rUJcD05S9QTabKurRAhGBfagMBaSFL7HtE6_SWer7p7Odis4sngroG5H_arFGAvfAqeGx6uPK71mkU5ay0G1NcBzorz8yATGmUvATCpYqmSl-cfHYiqKUa3ea2H99qZgRinAZ9YwckmYaOp9yg4EMAY8ES0_yYdXv1dzSaKjBaXaDQK0ivxVk6ITqmuFsmBa_2EDZWBgaD9t-T3UDyceWxkbHihyXH-pdAM0mgV-0p_IFKYBB5b44t-E7Tkudud7AXbBJZVcTnfXTDX3dn7lXg_-p9Lh1qxy7PAKBny0Uq5k7GuOYhWmDcmXHvzOx98yEO7dJGw3QAflgpzuUCq0aj_LrUQBfaJYqGaLLZPk98gpt5p4rlKR2Dx59nQ6E4itdTaVWaK5C9Dn1dCDwnlxGDx2rPdFKuD_F7U390xGBicpzOVOSE9_mVat_3YEqmRnSZ86Ypvb0aMvAghsbssylUyJvJ92tORv-6NzYCel53cAytHbg1Q9Tk2g3y8Sm9xB6h0DCirf936lZtCRwUJNdRjdKLiZayerWRYk1jtBt8yXKR9KojCR-HRlrbr-Ll2JDOl887kyUn3vN0eSUHUAGKolpTERkaWKSd-FqlkWH0VAAiVU9CIzAs9Q6m1CICq8UvxQAlZzNhxkIKIeniu8jZu07Li_YbII6s5kKLbvNnztfgXSEHt_BUs6iaOrOkppDdtYLPqwKBckLctwavq9rz-uiQo-d8RQY9KIvvwnL03cGZ7MtkkYzu7wwBfT2gvImHE3Ombx_cUvB2nVAw16CivVxNNZx6XeLuuXc4LSMHDeUchQsIfQUfuTCRadnQXXOBGguDDdZj9ANOuvw2cbDY6F8Wn7L1dcZeGAyJ-GXzFFwuLDfudE5kTi8mwhqkcvH6MxLwhqCVFE6gTHECrQ0&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQEfpmJ1KU87v_AWLToU9ReqZ9MBrFfsnJASS19OkUb2B9znZfyAEQK61cp2fSqJv2xsG0KF-amdiyLWMI3WVkuPy9AJg)

The following options may be used with *xmodmap* :

**-display** *display*
: This option specifies the host and display to use.

**-help**

This option indicates that a brief description of the command line arguments should be printed on the standard error channel. This will be done whenever an unhandled argument is given to *xmodmap.*
**-grammar**
: This option indicates that a help message describing the expression grammar used in files and with -e expressions should be printed on the standard error.

**-verbose**
: This option indicates that *xmodmap* should print logging information as it parses its input.

**-quiet**

This option turns off the verbose logging. This is the default.

**-n**

This option indicates that *xmodmap* should not change the mappings, but should display what it would do, like ***[make](https://linux.die.net/man/1/make)** (1)* does when given this option.
**-e** *expression*
: This option specifies an expression to be executed. Any number of expressions may be specified from the command line.

**-pm**

This option indicates that the current modifier map should be printed on the standard output. This is the default mode of operation if no other mode options are specified.

**-pk**

This option indicates that the current keymap table should be printed on the standard output.

**-pke**

This option indicates that the current keymap table should be printed on the standard output in the form of expressions that can be fed back to *xmodmap* .

**-pp**

This option indicates that the current pointer map should be printed on the standard output.

**-**

A lone dash means that the standard input should be used as the input file.
The *filename* specifies a file containing *xmodmap* expressions to be executed. This file is usually kept in the user's home directory with a name like *.xmodmaprc* .

## Expression Grammar

The *xmodmap* program reads a list of expressions and parses them all before attempting to execute any of them. This makes it possible to refer to keysyms that are being redefined in a natural way without having to worry as much about name conflicts.

The list of keysym names may be found in the header file *<X11/keysymdef.h>* (without the *XK_* prefix), supplemented by the keysym database */usr/share/X11/XKeysymDB* . Keysyms matching Unicode characters may be specified as "U0020" to "U007E" and "U00A0" to "U10FFFF" for all possible Unicode characters.

**keycode** *NUMBER* **=** *KEYSYMNAME ...*
: The list of keysyms is assigned to the indicated keycode (which may be specified in decimal, hex or octal and can be determined by running the *xev* program). Up to eight keysyms may be attached to a key, however the last four are not used in any major X server implementation. The first keysym is used when no modifier key is pressed in conjunction with this key, the second with Shift, the third when the Mode_switch key is used with this key and the fourth when both the Mode_switch and Shift keys are used.

**keycode any =** *KEYSYMNAME ...*
: If no existing key has the specified list of keysyms assigned to it, a spare key on the keyboard is selected and the keysyms are assigned to it. The list of keysyms may be specified in decimal, hex or octal.

**keysym** *KEYSYMNAME* **=** *KEYSYMNAME ...*
: The *KEYSYMNAME* on the left hand side is translated into matching keycodes used to perform the corresponding set of **keycode** expressions. Note that if the same keysym is bound to multiple keys, the expression is executed for each matching keycode.

**clear** *MODIFIERNAME*
: This removes all entries in the modifier map for the given modifier, where valid name are: **Shift** , **Lock** , **Control** , **Mod1** , **Mod2** , **Mod3** , **Mod4** , and **Mod5** (case does not matter in modifier names, although it does matter for all other names). For example, ''clear Lock'' will remove all any keys that were bound to the shift lock modifier.

**add** *MODIFIERNAME* **=** *KEYSYMNAME ...*
: This adds all keys containing the given keysyms to the indicated modifier map. The keysym names are evaluated after all input expressions are read to make it easy to write expressions to swap keys (see the EXAMPLES section).

**remove** *MODIFIERNAME* **=** *KEYSYMNAME ...*
: This removes all keys containing the given keysyms from the indicated modifier map. Unlike **add,** the keysym names are evaluated as the line is read in. This allows you to remove keys from a modifier without having to worry about whether or not they have been reassigned.

**pointer = default**
: This sets the pointer map back to its default settings (button 1 generates a code of 1, button 2 generates a 2, etc.).

**pointer =** *NUMBER ...*
: This sets the pointer map to contain the indicated button codes. The list always starts with the first physical button. Setting a button code to 0 disables events from that button.

Lines that begin with an exclamation point (!) are taken as comments.

If you want to change the binding of a modifier key, you must also remove it from the appropriate modifier map.

## Examples

Many pointers are designed such that the first button is pressed using the index finger of the right hand. People who are left-handed frequently find that it is more comfortable to reverse the button codes that get generated so that the primary button is pressed using the index finger of the left hand. This could be done on a 3 button pointer as follows:

```
%  xmodmap -e "pointer = 3 2 1"
```

Many applications support the notion of Meta keys (similar to Control keys except that Meta is held down instead of Control). However, some servers do not have a Meta keysym in the default keymap table, so one needs to be added by hand. The following command will attach Meta to the Multi-language key (sometimes labeled Compose Character). It also takes advantage of the fact that applications that need a Meta key simply need to get the keycode and don't require the keysym to be in the first column of the keymap table. This means that applications that are looking for a Multi_key (including the default modifier map) won't notice any change.

```
%  xmodmap -e "keysym Multi_key = Multi_key Meta_L"
```

Similarly, some keyboards have an Alt key but no Meta key. In that case the following may be useful:

```
%  xmodmap -e "keysym Alt_L = Meta_L Alt_L"
```

One of the more simple, yet convenient, uses of *xmodmap* is to set the keyboard's "rubout" key to generate an alternate keysym. This frequently involves exchanging Backspace with Delete to be more comfortable to the user. If the *ttyModes* resource in *xterm* is set as well, all terminal emulator windows will use the same key for erasing characters:

```
%  xmodmap -e "keysym BackSpace = Delete"
%  echo "XTerm*ttyModes:  erase ^?" | xrdb -merge
```

Some keyboards do not automatically generate less than and greater than characters when the comma and period keys are shifted. This can be remedied with *xmodmap* by resetting the bindings for the comma and period with the following scripts:

```
!
! make shift-, be < and shift-. be >
!
keysym comma = comma less
keysym period = period greater
```

One of the more irritating differences between keyboards is the location of the Control and Shift Lock keys. A common use of *xmodmap* is to swap these two keys as follows:

```
!
! Swap Caps_Lock and Control_L
!
remove Lock = Caps_Lock
remove Control = Control_L
keysym Control_L = Caps_Lock
keysym Caps_Lock = Control_L
add Lock = Caps_Lock
add Control = Control_L
```

This example can be run again to swap the keys back to their previous assignments.

The *keycode* command is useful for assigning the same keysym to multiple keycodes. Although unportable, it also makes it possible to write scripts that can reset the keyboard to a known state. The following script sets the backspace key to generate Delete (as shown above), flushes all existing caps lock bindings, makes the CapsLock key be a control key, make F5 generate Escape, and makes Break/Reset be a shift lock.

```
!
! On the HP, the following keycodes have key caps as listed:
!
!     101  Backspace
!      55  Caps
!      14  Ctrl
!      15  Break/Reset
!      86  Stop
!      89  F5
!
keycode 101 = Delete
keycode 55 = Control_R
clear Lock
add Control = Control_R
keycode 89 = Escape
keycode 15 = Caps_Lock
add Lock = Caps_Lock
```

## Environment

**DISPLAY**

to get default host and display number.

## See Also

**[x](https://linux.die.net/man/7/x)** (7), **[xev](https://linux.die.net/man/1/xev)** (1), **[setxkbmap](https://linux.die.net/man/1/setxkbmap)** (1), **[xstringtokeysym](https://linux.die.net/man/3/xstringtokeysym)** (3), *Xlib* documentation on key and pointer events

## Bugs

Every time a **keycode** expression is evaluated, the server generates a *MappingNotify* event on every client. This can cause some thrashing. All of the changes should be batched together and done at once. Clients that receive keyboard input and ignore *MappingNotify* events will not notice any changes made to keyboard mappings.

*Xmodmap* should generate "add" and "remove" expressions automatically whenever a keycode that is already bound to a modifier is changed.

There should be a way to have the *remove* expression accept keycodes as well as keysyms for those times when you really mess up your mappings.

## Author

Jim Fulton, MIT X Consortium, rewritten from an earlier version by David Rosenthal of Sun Microsystems.

## Referenced By

**[jwm](https://linux.die.net/man/1/jwm)** (1), **[keymaps](https://linux.die.net/man/5/keymaps)** (5), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1), **[xset](https://linux.die.net/man/1/xset)** (1), **[xterm](https://linux.die.net/man/1/xterm)** (1)