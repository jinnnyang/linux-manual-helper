---
title: "brlapi_write(3): text to braille display - Linux man page"
source: "https://linux.die.net/man/3/brlapi_write"
---

# brlapi_write(3) - Linux man page

## Name

Writing on the braille display - Write text to the braille display.

**Data Structures**

struct **brlapi_writeArguments_t**

**Defines**

#define **BRLAPI_DISPLAY_DEFAULT** -1
#define **BRLAPI_CURSOR_LEAVE** -1
#define **BRLAPI_CURSOR_OFF** 0
#define **BRLAPI_WRITEARGUMENTS_INITIALIZER** { BRLAPI_DISPLAY_DEFAULT, 0, 0, NULL, -1, NULL, NULL, BRLAPI_CURSOR_LEAVE, NULL }

**Functions**

int BRLAPI_STDCALL **brlapi_writeText** (int cursor, const char *text)
int BRLAPI_STDCALL **brlapi__writeText** ( **brlapi_handle_t** *handle, int cursor, const char *text)
int BRLAPI_STDCALL **brlapi_writeDots** (const unsigned char *dots)
int BRLAPI_STDCALL **brlapi__writeDots** ( **brlapi_handle_t** *handle, const unsigned char *dots)
int BRLAPI_STDCALL **brlapi_write** (const **brlapi_writeArguments_t** *arguments)
int BRLAPI_STDCALL **brlapi__write** ( **brlapi_handle_t** *handle, const **brlapi_writeArguments_t** *arguments)

## Detailed Description

After **brlapi_enterTtyMode()** has been called, the application can call one of these functions to write things on the braille display.

**Note:**

: 
  Be sure to call **brlapi_enterTtyMode()** *before* calling **brlapi_write()** , or else you'll get an error. This is particularly not always trivial when writing multithreaded applications.
  
  Dots are coded as described in ISO/TR 11548-1: a dot pattern is coded by a byte in which bit 0 is set iff dot 1 is up, bit 1 is set iff dot 2 is up, ... bit 7 is set iff dot 8 is up. This also corresponds to the low-order byte of the coding of unicode's braille row U+2800.
  
  Text is translated by the server one to one, by just using a simple wchar_t to pattern table, i.e. no contraction/expansion is performed, because the client would then have no way to know how wide the output would be and thus the quantity of text to feed. If contraction/expansion is desired, the client should perform it itself (e.g. thanks to liblouis or gnome-braille) and send the resulting dot patterns. This is actually exactly the same problem as font rendering on a graphical display: for better control, nowadays all font rasterization is performed on the client side, and mere pixmaps are sent to the X server.

## Define Documentation

**#define BRLAPI_CURSOR_LEAVE -1**

Do not change the cursor's state or position.

**See also:**
: **brlapi_writeText() brlapi_write() brlapi_writeArguments_t**

**#define BRLAPI_CURSOR_OFF 0**

Do not display the cursor.

**See also:**
: **brlapi_writeText() brlapi_write() brlapi_writeArguments_t**

**#define BRLAPI_DISPLAY_DEFAULT -1**

Write to the default display on the braille device.

**See also:**
: **brlapi_write() brlapi_writeArguments_t**

**#define BRLAPI_WRITEARGUMENTS_INITIALIZER { BRLAPI_DISPLAY_DEFAULT, 0, 0, NULL, -1, NULL, NULL, BRLAPI_CURSOR_LEAVE, NULL }**

Allows to initialize a structure of type **brlapi_writeArguments_t * with default values: displayNumber = BRLAPI_DISPLAY_DEFAULT; (unspecified) regionBegin = regionSize = 0; (update the whole display, DEPRECATED and will be forbidden in next release. You must always express the region you wish to update) text = andMask = orMask = NULL; (no text, no attribute) cursor = BRLAPI_CURSOR_LEAVE; (don't touch cursor)**

## Function Documentation

**int BRLAPI_STDCALL brlapi__write (brlapi_handle_t * handle, const brlapi_writeArguments_t * arguments)**

**int BRLAPI_STDCALL brlapi__writeDots (brlapi_handle_t * handle, const unsigned char * dots)**

**int BRLAPI_STDCALL brlapi__writeText (brlapi_handle_t * handle, int cursor, const char * text)**

**int BRLAPI_STDCALL brlapi_write (const brlapi_writeArguments_t * arguments)**

Update a specific region of the braille display and apply and/or masks

**Parameters:**
: *arguments* gives information necessary for the update

regionBegin and regionSize must be filled for specifying which part of the display will be updated, as well as the size (in characters, not bytes) of the text, andMask and orMask members.

If given, the 'text' field holds the text that will be displayed in the region. The char string must hold exactly as many characters as the region fields express. For multibyte text, this is the number of *multibyte* caracters. Notably, combining and double-width caracters count for 1.

The actual length of the text in *bytes* may be specified thanks to textSize. If -1 is given, it will be computed thanks to strlen(), so 'text' must then be a NUL-terminated string.

The 'andMask' and 'orMask' masks, if present, are then applied on top of the text, one byte per character. This hence permits the superimposing of attributes over the text. For instance, setting an andMask mask full of **BRLAPI_DOTS(1,1,1,1,1,1,0,0)** will only keep (logical AND) dots 1-6, hence dropping dots 7 and 8. On the contrary, setting an orMask full of BRLAPI_DOT7|BRLAPI_DOT8 will add (logical OR) dots 7 and 8.

The 'charset' field, if present, specifies the charset of the 'text' field. If it is '', the current locale's charset (if any) is assumed. Else, the 8-bit charset of the server is assumed.

A special invocation is with an unmodified initialized structure: this clears the client's whole display, letting the display of other applications on the same tty or of applications 'under' the tty appear. See Concurrency management section of the BrlAPI documentation for more details.

**Returns:**
: 0 on success, -1 on error.

**int BRLAPI_STDCALL brlapi_writeDots (const unsigned char * dots)**

Write the given dots array to the display

**Parameters:**
: *dots* points on an array of dot information, one per character. Its size must hence be the same as what **brlapi_getDisplaySize()** returns.

**Returns:**
: 0 on success, -1 on error.

**int BRLAPI_STDCALL brlapi_writeText (int cursor, const char * text)**

Write the given \0-terminated string to the braille display

If the string is too long, it is cut. If it's too short, spaces are appended. The current LC_CTYPE locale is considered, unless it is left as default 'C', in which case the charset is assumed to be 8bits, and the same as the server's.

**Parameters:**
: *cursor* gives the cursor position; if equal to **BRLAPI_CURSOR_OFF** , no cursor is shown at all; if cursor== **BRLAPI_CURSOR_LEAVE** , the cursor is left where it is *  
  text* points to the string to be displayed.

**Returns:**
: 0 on success, -1 on error.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVqZ1rp6F-AB13DG2SVBbTSWGBD4HDCBXlaryG9NQxgWz_rHULa7jYP04Um50SQaw5zZDnp9GcwPLhZwa0gb2oypGIHHIOr-OVVO3eeNORxqtRknph_4zmpJfqTVuXZU5OcCg1KjqdIX4li9HhZhapZKmDB5NRoKopcONo0AgFLrWW6a9SrRjh3cbMbh3_GCumWDEV0mpkptfAq2stnZ2lpqINYKNEJJVJftdGAbMGg42e6Nxbji-fG8xzBFFYCC5--0IrTI4h2VUBp9gGeVnlsXrGsGox8AtKTkVY-4VDzDpqhbXEaFEeKB8SWWq74I4OfyQW4friBcOeis7tiJ_3zbTloCUT8eip-gKAbfQOksRNPw5Qx5itEin3-QGfPGBbjI4iICC4003QfTy216fiVIWgSf7mIb1TQf7236iICBPVO-CvOUA_3TVW33X645pMLGpuzm6Y3AkEFno0ODdtN7Hf2q1WxwaB_lvkSZhDvstsGQbtXkkjTOZ4S3KUKkKexbPU9m3TdSjtH0prcoMjd1-xt7A3gkpFtNXzmEI5NsWdP5KtQDM1S6pbUwLYBNhXUjIQotMFGYvUtyjfa8WcgNBrg8eDH8uu7B_sS-fXgAmnZlpTLO_lD_yBd08RyujgelZzZtQqh57zUd172PUa61PZwjdOSEv8ddH4fd1keaH1sni9IfMHBBfsVi8CrvgWeJVfuaJIhVlBSlmwCL7UrbtEh4wuc39wvl0jNFWg755g7vIgQaj_l3QuqUsH-uRGBmdtH6n7hHhks-d4BkV4oUEYZhcbEnrbjKfL29frdUNSeSWqmGrPLS7ll6bBacNqAq8T-r4aM7d7QZl6ivitj1x55iV--MnICmhaHuMz2EU2eQgdfxIhncw5cMbmRzXFU5Qk4On2aAWfu9pMX44R0Nic7xIGkBWMfkaGzqhhWl-t-KcD91kPXAR8uNdmgGY1aVfDqiG9GKH0D1mXAcm5R79EbpRXNA_S-fXGnZBtH6JjsdYV4hbaJUtcRlPHYTsDxa2wOLHzHLPsDgQ6fp3oRJHCS9TLdqP7ISuh5-UKfzTtUtovdnTyYGaC5aqhDR-gAJUNG6OUSy7Vcl6XlpQOyQEgyPpN-SBteogikyB3wNzjQ2bJCzSyKcH35bfYzJ3ksHhs-zgou2fVX7Vh3dTH82Qz98a3hcAvCWodi3aQGEh6nZtU8FEElYluzMKPQTkt_rojnODKmU-tCA25LLQ9TzbFfSYoT1Fh1NdXz6igGlJbG3_cqSXYvkmhSYf1kAVYBoWF4QlKP9CIc_fEMf1RqVWF9_4Nue_X3Ab6lPAi9EBFejvKXj8wk-HAUPNNBMWEnWpb_VtbFa0aA17NXysmtoxyaCxfOiljrBX5v7XHFpJCLHwnf_LJhFQ05XpfYoi9eYj7nCQW-3j4FspyvKl1MJkNwAp099HgchIGoxgiZU2j2hbycU5x9_myFnrfvYJed1C2tK0G0RWFs2NAOeq8HmkTa57cf656bbsME13x46bnFiVFNbWdLjOtoAGf3JtZbKr_LL2jGqzMtRxbptakSwjsNyKXgQQQ-_W6Im56lT-UlwPcguNTZsWdmWOkFknOaFZ_E8pxBfGG-IcH93u2tdESbRrdA2H92gL1-ztHXLLiRjqhxheUtw35u5V6JuI9zxe0vEHxE-kMcHhPU6QKtZAX61344XMfZ50kpnjrfIBYDEngmqhQazQVQ1K4n4vGToKpkKi1gbWuZSLtAj_5-Bv4e0YhaHOtUwZzE2nH-IC3tSQ8jvV72XKo5sf99zAo_GOusmlckjKg6Fp5Aomm-tm_qhfIE77NgvkXFSzqjuF_qGSTfIlES0lIxndy6bzy4lUcB_5s8HDLdXQjJn_ocW8dxO489y6_ZN7pZITHuVNHx_a-jQUZdUurysohH3qfbtznFf4pjRcvOyqjHH6Ea16xphEt3uKi34fNawMMBWxoupRfJHWsmKQbz4UmG-8ALcMntqilI9pcNy6r9h4Gdzp0V5olHIOMnz213ke4TuOKQRowdA9QX__QnaVbPH8shGF-9DVyDlACtgGQNNhX5qFRimXi1sKlbtr5TRQBYX3j6tUAkQRgSBODZ9RdEVvwuMiWyi0GY1yTvs9ErnKL9XCIdK8HrGXGdE3Tq3venSUluBQfv4JBhGu3L0rAGCeVwgtZlbFaHO-8aI5gc_b1HLxClj4vqpxmOxuPodhxtK4jdMh1xtJe2aFAnKaftJVK9c-ErWUUI7CMJQx6_ds8M2cf7DxajS8SO1fSW4Jm6sfwqax6-TizaSX-jVmhE0auShdX542JrDdNcNViEQaYV-XcyLROVEQTvc9editexAehtouYtjUcrBrsO6HQpRXEnI9je4zsWoC7T6Rw7xndKoA-G-6kVENCLGAgE3N7xTfV_Ac8nAVf7hSwAi44_oK6bopnJ8T2ENx9pd_rwRHYQqGiel_2eHGSX1Zps2Wr-CJUqLmgMHkSxxcbxRnzkBWNsg7S2eteONWNhUmfxuW-dAVe-d1R80kzbyJRHJVFAx9_mfzwk4jMhFja5RjIbNL_xf3XNjP98drADoKC9KHX7Jh1MZM72VSbYITLa5X7MFhiga7ZaUlvE2hRj65k4P-II3oLE3pgnF36bR5sGRJNIj1jTLTnHdEsJ8erUXwheO14IDxB-54DvPEEdXEn8rwatQ-bIDKUTV_uDr-mZtPyJb0RpiO4W4b-s_XaQs6S4NhW9p6ND5BRcCfeLU_W9wzqZphi6IJT60xb77VFyUH7d8UcgJkbaKAd1r5NR-0AKvRIMWCGloOsMx9Vixh8BPTqUsaHceEXucZOMJpXrFdF60Fz9G46YILtmbRCxtuOudCGy&opi=122715837)Learn moreReplayLearn more