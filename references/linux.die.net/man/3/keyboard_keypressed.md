---
title: keyboard_keypressed(3) - Linux man page
source: "https://linux.die.net/man/3/keyboard_keypressed"
---

# keyboard_keypressed(3) - Linux man page

## Name

keyboard_keypressed - check if a key is pressed when in raw keyboard mode

## Synopsis

**#include <vgakeyboard.h>**

**int keyboard_keypressed(int** *scancode* **);**

## Description

When in raw keyboard mode this routine checks if the key with *scancode* is pressed and returns **KEY_PRESSED** or **KEY_NOTPRESSED** accordingly. Actually **KEY_PRESSED** is 1 and **KEY_NOTPRESSED** is 0, s.t. you can use constructs like:

**if(keyboard_keypressed(SCANCODE_ENTER)) {**  
/* do something */  
**}**

Please note that keyboard events will only be processed when you occasionally call ***[keyboard_update](https://linux.die.net/man/3/keyboard_update)** (3)* or ***[keyboard_waitforupdate](https://linux.die.net/man/3/keyboard_waitforupdate)** (3)* .

***[keyboard_translatekeys](https://linux.die.net/man/3/keyboard_translatekeys)** (3)* allows certain remap operations which make certain keys (digits, enter) which might have several physical keys show up under the same scancodes.

Here are the supported scancodes. The names of the **#defines** originate from the US keyboard layout, for other countries, they'll refer to the key in the same physical location, but the keycap will have a different inscription. For the list below, add **SCANCODE_** in front of the names to get the right name for your C source. That means, if it lists **BACKSLASH** below, you shall use **SCANCODE_BACKSLASH** as symbol in your program. In addition to the names below we also have **SCANCODE_0** - **SCANCODE_9** , **SCANCODE_KEYPAD0** - **SCANCODE_KEYPAD9** , **SCANCODE_A** - **SCANCODE_Z** , and **SCANCODE_F1** - **SCANCODE_F12** .

The other key names are **ESCAPE** , **MINUS** , **EQUAL** , **BACKSPACE** , **TAB** , **BRACKET_LEFT** , **BRACKET_RIGHT** , **ENTER** , **LEFTCONTROL** , **SEMICOLON** , **APOSTROPHE** , **GRAVE** , **LEFTSHIFT** , **BACKSLASH** , **COMMA** , **PERIOD** , **SLASH** , **RIGHTSHIFT** , **KEYPADMULTIPLY** , **LEFTALT** , **SPACE** , **CAPSLOCK** , **NUMLOCK** , **SCROLLLOCK** , **CURSORUPLEFT** , **CURSORUP** , **CURSORUPRIGHT** , **KEYPADMINUS** , **CURSORLEFT** , **CURSORRIGHT** , **KEYPADPLUS** , **CURSORDOWNLEFT** , **CURSORDOWN** , **CURSORDOWNRIGHT** , **KEYPADPERIOD** , **LESS** , **KEYPADENTER** , **RIGHTCONTROL** , **CONTROL** , **KEYPADDIVIDE** , **PRINTSCREEN** , **RIGHTALT** , **BREAK** , **BREAK_ALTERNATIVE** , **HOME** , **CURSORBLOCKUP** , **PAGEUP** , **CURSORBLOCKLEFT** , **CURSORBLOCKRIGHT** , **END** , **CURSORBLOCKDOWN** , **PAGEDOWN** , **INSERT** , and **REMOVE** .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[keytest](https://linux.die.net/man/6/keytest)** (6)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[keyboard_seteventhandler](https://linux.die.net/man/3/keyboard_seteventhandler)** (3)* , ***[keyboard_init](https://linux.die.net/man/3/keyboard_init)** (3)* , ***[keyboard_init_return_fd](https://linux.die.net/man/3/keyboard_init_return_fd)** (3)* , ***[keyboard_close](https://linux.die.net/man/3/keyboard_close)** (3)* , ***[keyboard_setdefaulteventhandler](https://linux.die.net/man/3/keyboard_setdefaulteventhandler)** (3)* , ***keyboard_keypressed** (3)* , ***[keyboard_clearstate](https://linux.die.net/man/3/keyboard_clearstate)** (3)* , ***[keyboard_translatekeys](https://linux.die.net/man/3/keyboard_translatekeys)** (3)* , ***[keyboard_update](https://linux.die.net/man/3/keyboard_update)** (3)* , ***[keyboard_waitforupdate](https://linux.die.net/man/3/keyboard_waitforupdate)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[keyboard_getstate](https://linux.die.net/man/3/keyboard_getstate)** (3), **[vga_getkey](https://linux.die.net/man/3/vga_getkey)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV8xZwK_6Tu-ELcuCMwxTfK7noSlWLgM9jKjEa71WHxoc7laPUiMklEVTshlI_W0vDe22NPy0KUjlP3-Vilvncf-kXP3gZIh3GB2jpXbJMBFbP_KD8hvuuk0Uw2Uo0v_CRSv0lHUeBV0kAkFFSgfwMOBUPArxOPGz-qRSqMLH5_YgUPbdBGnOSiZwLaRBisWLuNe3Cz9sY613OgJszf2A2qjLDVjpHFp-S8IToRw5yvI4V1GjkxyJwax7fo6wm2rljKhT7vgCGfh7-4z0IMVNO_x8J6PEOPMoveEvT-udaArSe24VWoFYoaxYfS_FOkZO4EAwI_Z22jYI1XjyJFIz0xgqJ48S7M9MAfSffN6oRVXvDW-FjnjBFaM3C2Aa3TIWFVURBXCBhLZKfUaDqL3QlUXQ-HeyVYqFFtEcOMG3J-5cyV10eUnAhtdrwT8wYsF7zPXymaQy5QXB99PSf1dQ3ugJ0KCkR-EXLqr9cdT5-eyiwjOH3Fa5DuxSesIIDKwdPem9hCHD5vBaLcwK3xVxL9SlP40TgYv8jMYztkm4doVOIHOLaLB8w0FlkeA2upkyyiFVvtSQvWJ3-zaYWWj7Vf-99qUvIKUp-kX0AAFNbiUUvgdJCLeEKxMCIRnKEftObYDRBrZkYZdRKDge_BaagvhWrWKvBGzLgLEi6_DULXKQ8r0RIRQkC694GR2FN4YQ_n656gAZCFnGlGZPz2fw4jchJXrtuMN08Wi9hLCjqT4yecVFrI7ki0daQq-MLyw_nd8R1j3c7l-fJ50oj_5Zdrc41e-y22lVML8VtkAd80efuiH2XVj9aDJASwQT5fk0oZIS_zXX60AT8pVVORjw9vv2Oky4m54Bz7wpV5GLrhNZrX5tj_irtOFjpFmBBmVk58zFaMW-Et8X92tYp8vI_TrbPzJ4R-oM_EaTjFdwt018Vu0mxCjolrCVilUFVreyCrQJtehFFM47Ji6zTDEtlIUWfaxy7NNGZFc1TzWPlDSqwnNYJRtCtEEe6zqTUR07xN8g4FIquumfKVYP2mrIjIk4CKJLSzD40wGBcR0V1oyuOHJhMccysrYoVOFmI8itPRUiAgaD5vdm6UdITbO0zKwSCn7Dj7jOXFKdv5uaeucRfSRpJUuJijTzvqfwOoRmZv-FL4lrzcEE9C7oD-_93awOoKmU3zq02jnfVLKmcPEgb9BqdTuQZXSy9La7gRpNVRrwE5ougxzgOogHQHymhbAhIxuNe4F61HDFzO2wskeNnbJLViXRr2ynIe66Q_fugmn3Saj6RBbBU9UaTJFI2NQYxVOI_i_dsPnv4NZrMvRUrUJnx0I5BaUlwOCjF7Pgyx9E6U_qXW9imnAusVcPUNaEMYpusywS-DOi0RBiC0rkdV2QuSF5si1lRMh4J7HWmgvWAl6NCurUwyV6UKttwKAiqQq1AVQFXZRs_n5Ud7hRLdqdHx2fPAGOBB8IHzqT4NbeyPhQbG85X2dk5mgManY0UzJgIUkeEY2FtlONr08HB2-ZbGNGb_woGQ9ZwDWiLv6lh3ToxsvEO9fUyeWvQIpXoq5giGvDHxG7Ntr7rJIDJLXyOEEgCoAYeCkwkToS0xBua0jp6gVo18mtZ5Aujh14zwJQOp8qURiPbQAAy5DRk0fM141du-EfxXQJADqqj82okWSMn93nHXn73Wmom12rxolwg_8JeV1qcfV0AF43wJXBE3ffQTB8zKfKIumAT3w0_FhLeiwHHzN46tEvmyZeS7cdrypxPelQjwdzUO-OG2XlTlL-R-_KxqghT3wlAAw4WFozRZk2C5NastDP_-C8xv7wlgnXb65bSsMdPb6O969z5qRl26080qCmi-fybJNSRifG_85Ra2yEL5olUbaE2frIL381-WkGNkruSqVCwEoqyFGlLPaAwu75dLUVBJUe07NGY0KHvY-KpbbHfFJ363Kia2N2ew5BvrorrDgT1wsF5laodOC4lE3Q2AyF3HuZOhoEq1j6mcFxLMIw0YyX66jDwAFlCXteQDXNiFMyQhpOURqCMVXwqB6MGD6_TNIlJcUBxxNELnI6eVT-3VmK4nUTtuL4s3AkkrlaB44uCXOk5rlab3vvjDall_7tC30iEnxGNoTc8HE4oJwJpLFHQpMO8QnFw-3rB-coqBh58A_vM6-ZHtdbEMuqjZywLjRqZt2xvCnxHDxRYeSVj_8UrwSPonhky0DFjgrKY_nXgfF5w523f98AVKuPNOOGGtS3JY3s-LtI8O8XwIYXVMNPjZQTBgyxTOuo_cBQD4As16wlR2WsRq559SUY1xrf7fAoemQfe0C_Pi5lhX1y3-59QGfO2rk1IdVUq-rXNwvAg3giuB8CfLFPeuk1C5ehWJpvfwKTHCJYsh73OvQAxB13I70JxJcORC1SpVBufBk4gmO2feYr2HXdnool8PpC-s0MDP9sdWyyg8k0q1eqbvg9Kx48Vin3_7JJobGpWfEV_rUXSMlr2HUCNkfc1x6RYDOVzqwx41HnXrL42gxygBqcusmiHdwm0_AfAyg_bWrqdh9fo4mAIzMVLi7QPhJcCAObju-_5yxx_5W6_9aIx6z7y5qlEzPHlbpaP9K2pG8FdpBb1bvpaWDfOJbJE8CW0P0PjUlifolxFfC2iLtLsHWtJOw-qZZ2SMspOWjARjFHGL3odaQSMPcxxvvf5RA57WYKPtJ8LKuBmJios3jHyiuyVlhLXovc3RE1EjHtlies_0LuY_CANrGTwvxdoYMNqAUaZpDtCvJWQsT2EJhIAJO8syayGuTUBz76FarOUAP1RLr5POCXbNWC9MnlAeaHkJ05Ofyn13Vp4UiN7SBX_vnFLVPhLi-vUlbbLMcAJc9Pa8ROILri-UZCAh4ugEoCdb5jCGhOUd6w8udEoBPioNqMf_4sMN2zlLw50tUX4m74EHXKb1uEA66JPM8RgDrswZ-eTQNlqA0rNnzU1LyLafDuWfj38&opi=122715837)Learn moreReplayLearn more