---
title: "xrecolorcursor(3): change cursors - Linux man page"
source: "https://linux.die.net/man/3/xrecolorcursor"
---

# xrecolorcursor(3) - Linux man page

## Name

XRecolorCursor, XFreeCursor, XQueryBestCursor - manipulate cursors

## Syntax

int XRecolorCursor(Display * *display* , Cursor *cursor* , XColor * *foreground_color* , XColor * *background_color* );

int XFreeCursor(Display * *display* , Cursor *cursor* );
Status XQueryBestCursor(Display * *display* , Drawable *d* , unsigned int *width* , unsigned int *height* , unsigned int * *width_return* , unsigned int * *height_return* );

## Arguments

*background_color*

: Specifies the RGB values for the background of the source.

*cursor*

Specifies the cursor.

*d*

Specifies the drawable, which indicates the screen.

*display*

Specifies the connection to the X server.
*foreground_color*
: Specifies the RGB values for the foreground of the source.

*width*

*height*

Specify the width and heightof the cursor that you want the size information for.
*width_return*
*height_return*
: Return the best width and height that is closest to the specified width and height.

## Description

The *XRecolorCursor* function changes the color of the specified cursor, and if the cursor is being displayed on a screen, the change is visible immediately. The pixel members of the *XColor* structures are ignored; only the RGB values are used.

*XRecolorCursor* can generate a *BadCursor* error.

The *XFreeCursor* function deletes the association between the cursor resource ID and the specified cursor. The cursor storage is freed when no other resource references it. The specified cursor ID should not be referred to again.

*XFreeCursor* can generate a *BadCursor* error.

Some displays allow larger cursors than other displays. The *XQueryBestCursor* function provides a way to find out what size cursors are actually possible on the display. It returns the largest size that can be displayed. Applications should be prepared to use smaller cursors on displays that cannot support large ones.

*XQueryBestCursor* can generate a *BadDrawable* error.

## Diagnostics

*BadCursor*

A value for a Cursor argument does not name a defined Cursor.
*BadDrawable*
: A value for a Drawable argument does not name a defined Window or Pixmap.

## See Also

**[xcreatecolormap](https://linux.die.net/man/3/xcreatecolormap)** (3), **[xcreatefontcursor](https://linux.die.net/man/3/xcreatefontcursor)** (3), **[xdefinecursor](https://linux.die.net/man/3/xdefinecursor)** (3) *  
Xlib - C Language X Interface*

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVxgv_rqJt6s-BLBklotwfJXf9xys6calpWcX7q7huo3niZeF0X5f6XOr2NqqD-_D7fOjheE7wVYzldewnyoh5u47gMledLdd-DWi1CvsYksVFJ9MJuw5D-YSVoPlYNl7W6L_Lj9JXEh2NNyDJ6SUWXouUdEkPmih6LDYhbru4e13pej82QKalKvggWa8BnHAf9DegxHdfiCwEDML50KAKlueg0jDO_rc_5Ov3uiMEKREGnoN-XkkfG4n2J5Du4y2mGK3HqSwJccuwNDIFEFK3b6KgDyMVVrha_jyvQJaMenJO90cFcjWiX_1QdJ6qhAyqjU5hYuoUGxlWs8LcTpgYjBBt-f-CUZuFc1G5om6d7KVsoHLfoIw70U6KTactYcniSSU7IkHG5dt80mR08cPfCR_VnFhbe4Pkiw3sqhoYVbewvMG2upyBRI8qQRE2NUkhOL8puqvEuDfCqArRF17KMjAI--3uuIr_hXLgV_kRFweuDPzUUmtS7Okt2RuPVYvYDZJkncMU0qLVidZIVfGr9ypVNZmAh5uQ9X5VjsacwNy8e24NapqW6SAygjc2kxHDSdO7tASvw8LKfvRBAbOYamWzHlK5zUEpLLz1UK5BF4jpme9rjnLin0ClEPPQYCY2nFJVX32d4aR0zBZpJrhC1wyoMh4jqExSl_9SMfbwEdXbL78n__mJ11JPbCSNxkEozQpjoZl5Xex8JbYQEDRnaUemqkMGQMYRRZg_NyBzTujy9ABqlsVUqbWfLRUZRjFLukyK3Ti0EmYq6S9QqcfO69tR3OXlI3PshORfn0VPZhIEX6cQ_4AU8EMF0E9hPSuNcYvxA-fq92gLwkmkvc42huYV3dweDhGAm60Waq4v7lkQv6TiPJNOCmTDjnmQoNYGMmVCldEVkCgf1oIbZp9PiW2kkJNAH5d6NQwI7s73UuMeofddTgLEUP1_eoHEGwwyrku_xrPAju6fzd2k1gDwkhByoEcFPT2_FSma-PeKjM6cCNCEgNYxqOsAh6IMTOY_GupY7DqEkj6pzCxdBFGoilH07ZG2mfF8iwZhVl526zGxV41h6CuToFt0yj34_a4f1zg8bgDTrtlu6gNJzxzg_Yey9CLZYNjAxl7oGyoirjxtBZsua3Q0EYFqwIpebf6hcQOznCi3FJBxtUQSqF2SYzBdIGaJ_ZmcKrsOZ-gsm6cXEEF9fCeaDTBKOYTwTuyDSt_WfONql2BPLWznlMlfwSp_10xlWB1g2M40gTeQd_MlVlEFZptUGTi0QvTSomuRxygc23PUG_IIkDq4KflkFNApWoP--USXVHr8PI2d8e7yKZsydexDBPo8A1MvHWFgpFHCnf_ac6bZAjmMKxDwOKVYZ6uN3NvOZQx3vhv-daF-N09wg3I3KfF2VUsESAjOF59_smXwG2oXeY8EZCcrWgl0e8nQuaYknqOIkDwtlGppcWABiFB_jTUtjToBpzwNRnVDSggqTcZaq3crIDNXBs-wbNhrtaaAFzPVXZkddpbGhDXkoxati12mJUJgYnnASffZJvcqeiRXk3HdrSw2La6GllQhsHH619_pgCI4xNndwWT8Qh7XiBImhj2h1Kz3Ea1xaV_wHhokDxFH_ptmh8qIujyI4NUe6j2WNbdUQTmHaf0OyubNuxnHRkcqnIcqUBjJiat__6-7tc5Wh4ihtQShUsZ61GYPz-Vgp9eKOCbX0SLo2374QsfQKRzOEQljzuniXlFqygmbakPZzuUr3eFF2p76wAxscOOTUobnYe8avAIqxb5ZaJoH3iKTI8FB0rEsBJ7ExAuP2uwhZ7KdjZKEwkurNuQnq89KlyS2-ed8ywURlBChfDTEk8MZe11W9NduAXsaM5z9qgrFHuoD_TiBgMvY_Q8OJ_3hzozp6wm6aogGDozk8JuGb12HShi9rqFEqG2myl4-pY2lvC3s9FYGYyH5bXTm455f_CcBCe6lkrW9SJ5wgSiktxfob36Q8JsGjnjhylDIj4VFGOMBPeiQ2a8flDRno9cO0hh3yGMnlo-sWmVHNKUnOmschwxKUGRP4z9s9TVfyW1whPpOAczKasxFxhsnO1NqlkURjpfQMX4WSvZt276EaCpK7bSE1iv8yxcqtn7AzA7ZX4MeFkgdUOwkYutIP90SDA5ukcktE6wKjpmjTVZuogHfpxqp3-5w_ADZKbyZ0qMAOL__JShhmNp52MThrCCGYFLu1mlkK84kmPdJhGdquwGAtCMbR0qMr0EmqsU3nRg6FToofOFy74jVStFg5NH1ujXCLDRn8u8pLlTctjFyADGQCSKn0YmmBIHgvbMW7S3ij_iY5gyLV27JqawuN9p7ccI0kkEsZnPd2aDI5-l-EWkQ7M2_uc-oiKf-zuGv0irY5aDUluAsOaCwsLGnGbHhs7viRBFGDIOb4ZAhcyLfrMfnIpJJtx_JhS-ISNTfs0qMTr-F5VuwjPWcbte0ucm6_m03Dx4_SQn2C8CjgfE5NjjtWiL28zzcqF6Nhza2Z4CDOO8kxe8Z7RMCZvazRCMrOF2unCLPbKO9kI-uWmseXzq_5GZGueuC3bUSCcQ-GrBIhDop2XnjvDpOo0OuF9-cr9ZL5ooQbUvinYjiry9pGHHV_Jz4naketvFi6XMJ-no-i&opi=122715837)Learn moreReplayLearn more