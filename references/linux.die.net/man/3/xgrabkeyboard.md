---
title: "xgrabkeyboard(3): grab keyboard - Linux man page"
source: "https://linux.die.net/man/3/xgrabkeyboard"
---

# xgrabkeyboard(3) - Linux man page

## Name

XGrabKeyboard, XUngrabKeyboard - grab the keyboard

## Syntax

int XGrabKeyboard(Display * *display* , Window *grab_window* , Bool *owner_events* , int *pointer_mode* , int *keyboard_mode* , Time *time* );

int XUngrabKeyboard(Display * *display* , Time *time* );

## Arguments

*display*

Specifies the connection to the X server.
*grab_window*
: Specifies the grab window.

*keyboard_mode*
: Specifies further processing of keyboard events. You can pass *GrabModeSync* or *GrabModeAsync* .

*owner_events*
: Specifies a Boolean value that indicates whether the keyboard events are to be reported as usual.

*pointer_mode*
: Specifies further processing of pointer events. You can pass *GrabModeSync* or *GrabModeAsync* .

*time*

Specifies the time. You can pass either a timestamp or *CurrentTime* .

## Description

The *XGrabKeyboard* function actively grabs control of the keyboard and generates *FocusIn* and *FocusOut* events. Further key events are reported only to the grabbing client. *XGrabKeyboard* overrides any active keyboard grab by this client. If owner_events is *False* , all generated key events are reported with respect to grab_window. If owner_events is *True* and if a generated key event would normally be reported to this client, it is reported normally; otherwise, the event is reported with respect to the grab_window. Both *KeyPress* and *KeyRelease* events are always reported, independent of any event selection made by the client.

If the keyboard_mode argument is *GrabModeAsync* , keyboard event processing continues as usual. If the keyboard is currently frozen by this client, then processing of keyboard events is resumed. If the keyboard_mode argument is *GrabModeSync* , the state of the keyboard (as seen by client applications) appears to freeze, and the X server generates no further keyboard events until the grabbing client issues a releasing *XAllowEvents* call or until the keyboard grab is released. Actual keyboard changes are not lost while the keyboard is frozen; they are simply queued in the server for later processing.

If pointer_mode is *GrabModeAsync* , pointer event processing is unaffected by activation of the grab. If pointer_mode is *GrabModeSync* , the state of the pointer (as seen by client applications) appears to freeze, and the X server generates no further pointer events until the grabbing client issues a releasing *XAllowEvents* call or until the keyboard grab is released. Actual pointer changes are not lost while the pointer is frozen; they are simply queued in the server for later processing.

If the keyboard is actively grabbed by some other client, *XGrabKeyboard* fails and returns *AlreadyGrabbed* . If grab_window is not viewable, it fails and returns *GrabNotViewable* . If the keyboard is frozen by an active grab of another client, it fails and returns *GrabFrozen* . If the specified time is earlier than the last-keyboard-grab time or later than the current X server time, it fails and returns *GrabInvalidTime* . Otherwise, the last-keyboard-grab time is set to the specified time ( *CurrentTime* is replaced by the current X server time).

*XGrabKeyboard* can generate *BadValue* and *BadWindow* errors.

The *XUngrabKeyboard* function releases the keyboard and any queued events if this client has it actively grabbed from either *XGrabKeyboard* or *XGrabKey* . *XUngrabKeyboard* does not release the keyboard and any queued events if the specified time is earlier than the last-keyboard-grab time or is later than the current X server time. It also generates *FocusIn* and *FocusOut* events. The X server automatically performs an *UngrabKeyboard* request if the event window for an active keyboard grab becomes not viewable.

## Diagnostics

*BadValue*

Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xallowevents](https://linux.die.net/man/3/xallowevents)** (3), **[xgrabbutton](https://linux.die.net/man/3/xgrabbutton)** (3), **[xgrabkey](https://linux.die.net/man/3/xgrabkey)** (3), **[xgrabpointer](https://linux.die.net/man/3/xgrabpointer)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xungrabserver](https://linux.die.net/man/3/xungrabserver)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXi0Z_hiG1FjHjh86sc54f8-ojtLL5xr-wAQTyPIxRvVfqjo2Tlhz8Fhp8oed55y_xH9PXDE5F85WNuDQvifoL6uSevdRoCyuc49G9YnXNChCZP5jv4T8YDJYP0fZspiNNImbCw2qXh_f0Mqij4sWhS6J02aPaL__h6WzdudCAjESDG_ilIo4CKfuFlhTZnyf5W0IYx1QVhawOwEL8NsuUBFI93jRpidMB-nhfyZubpOAuRKmKflEgE9gAcPzaz2eTrdlxVmGhqXRA1AlDjWp71y5ekKRnlCP5emUQLc_iyVfJo-4l4ZHJI34uHp7dmn0ghMAn_aqMAxIFyADgIsAdUKZXZQnlS3pJcG1Sl6KReYF3pVM3flj_mhZHaeIhRf_3lAKwfoUJ0rKSf4z1Lpjb1ibwOn-FUW9JnR7edHzInTgffC9wyta8Vw1-8Cho9QjJQTwFBpPVfEqmSy3UXWusGzttbp0qQTZ2NNOHWjdCjrBnZWhIe_n3HH9UqcC3VdpeDrGPAKokGsNlz9SY3s11-gT-WnhDozvc4Bg1A-ArnK8FNLoqodEvqzSp4hbGNO7C9VcwvZm0h8eigbyzRe-V9ooW7FmlibaIDU6Vi8IrXrnFce9cmcIL47KD7Fhj2UBUWJdAiYhToTsyUWUVFei9JEZ7w0zCx1UHwX0ghIn_1pEJ_2Nv2L68NlmJDJktylpmcPhnptDyaxaGUVAlokc9v3blOwZhaqhzMsKszOtNei4N1AMf0eZ_czXGKedhwq12Bqki0gTfDcgG4Zx0T3gExdxBpQ3N7eqiUeWjCXBAXZ-vjca3j1h520tutSrj4oAJdIjKFCwNR-wBq4rYyJ8JmesuL6_kRJL5sLslSnuxtfg8xgxTkWme-xYYh4Jpzvd-_BFydNDZGvgks6Fo6tmQvkKQTJn233j_WjxVV9vCMvNzE_1zm27qbxcNlb2TE5nSP9lhoH-ZvE0_K-r7P31TNOhzGgY1tNm79os-vwbZQW3u7DqP1txRk9QQ6Xx9b8pl40J254JnsslmZXQOjMw-_DY_Kx0fSiBWoxdZTEEoO1mt3A_0BuJY_BVTxVlMnM31gynouf_ECFzgKk1BtIsTIrnPy40e8Htmt7ljzvhk1TrC5UTiDGSxemkg28fvcyHXm_46kHTr_tV4qwkPH47izmXIt724fxVPn6QlklB6lVVKxfEXb69E1sHr2oVtKiYeyfRD_02jpRPkZgwgru1noPcKlxbr34gvE3rbKg1K7wfQ-cUgSZx5teAGvm--K5LV3ZcV2xul5zLUBIx8FaOm77-tZX9wsfQZwxeFD5MUAjdvvLttfrf8RUiTgXtzoNL-39eIM_7j946T2EcbvrVw1sZXZ2P1JyakNd6KEi1Iuq2NIOQzE5S343rB7q4XENKu_0lG2Dp5Y2mLcq8zHYaPsPemMsf0td7cYViw3Nl5cdjXAr-dC5_IavfN5OOm2wPMD7tWhvY5KXqXKWHmN6mCQ_26-ALBUbef-Tcw-ZPpLyiU0hPFGPpAo1A4PEihBHJuj7YuGkTheTcRqkbFOp7up8UikjrTWqiyhjoHbBYbmNgzUpDSPMq-B7W_zeZHW3FQ9aOc5AOE_egOqJ-_vpRgPBBMhIdJ5jM9QqusFSSyASWZt63wF1oL1qRgn45TDKk7rBjb0pIhmAHjYqaSwNKAUXDJ1hnIoA2vRCqBf5eVFmxOwKafxaM_J-GRQkDf2E7iznZLQUICtbCTWj4PWrditQ7C-toekuLksD84OlLygGbuNhK2C7Ee6JTN4bpBylbzlIgSV5vEUDjFR8Bbgzm0LhXS6Ncx4eUIHWTRLKnj9g15J2sKHqWCLlpQiFHb-H0afMx0I2EU-mDNkj2w1szCfskmEQg60DipzJWjKi5QeJdFWfikNpj9CMRHE42Ovu_GcRrS3B81E_wP6pHT34N7gvdZFSugKJI6f_xrPUrXa6LfuYI-r69aiewiDGqRG_ACTCH8oAyC71Lt0P-NTng9E69VR2ih2y1p5KV5-WdgcYARAziWZ9E0Og0zabvk24_HAJmFbtEX5IHOD_-IJd2hAN1x_TlSVA5eFCaPBdxqxfjYaG-93E7PxoO7hpEB7oKDx5BW8x0K8lgb5VgST3EnMglZrs6TFM85x0LmDLdYgsoTo6lDi5Cjuo2mH98k94x59-7kUwoCysah_LgoLTqNWYY6gFo3tVMfjXoV0vsXHNJ8TYd-MD6hUwRl3WzHU_TBPOVFKjpNlcjwN8mpj6XuNdFVknzxN1GCG6D5ImbKQBdpRkMO3XcJqip-xST_o0n-jQFW0DXzRXHY3J1J-UnRZnzku1zYa0ST75TrUirfDqgWxHm0oVj44e2bto3YY1LoIdiKlvThxdTfDBFNWaYsjkSBK_f2B74-y3SftVSQsj7SOvKcRozJWtL7R1ehJzRCXvGN_w1Cs332BmxHQ4Rt9zS4TMoFIydFSt5LQoJEC1unYeTjN_Neb__o5zIARiQxmNFeotTfCV1U_V3RROjMoEFhk8pyMaajn_oAQJj1fxoStnCyfvYF5Ke3RVajO-K79809K5ecMdw9JeyhNWQ&opi=122715837)Learn moreReplayLearn more