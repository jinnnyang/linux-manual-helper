---
title: ex12bit(3) - Linux man page
source: "https://linux.die.net/man/3/ex12bit"
---

# ex12bit(3) - Linux man page

## Name

ex12bit - How to fake a 12-bit truecolor mode on an 8-bit card. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example ex12bit**

## Description

This program sets up a 12-bit mode on any 8-bit card, by setting up a 256-colour palette that will fool the eye into grouping two 8-bit pixels into one 12-bit pixel. In order to do this, you make your 256-colour palette with all the combinations of blue and green, assuming green ranges from 0-15 and blue from 0-14. This takes up 16x15=240 colours. This leaves 16 colours to use as red (red ranges from 0-15). Then you put your green/blue in one pixel, and your red in the pixel next to it. The eye gets fooled into thinking it's all one pixel.

The example starts setting a normal 256 color mode, and construct a special palette for it. But then comes the trick: you need to write to a set of two adjacent pixels to form a single 12 bit dot. Two eight bit pixels is the same as one 16 bit pixel, so after setting the video mode you need to hack the screen bitmap about, halving the width and changing it to use the 16 bit drawing code. Then, once you have packed a color into the correct format (using the makecol12() function below), any of the normal Allegro drawing functions can be used with this 12 bit display!

Things to note:

The horizontal width is halved, so you get resolutions like 320x480, 400x600, and 512x768.

Because each dot is spread over two actual pixels, the display will be darker than in a normal video mode.

Any bitmap data will obviously need converting to the correct 12 bit format: regular 15 or 16 bit images won't display correctly...

Although this works like a truecolor mode, it is actually using a 256 color palette, so palette fades are still possible!

This code only works in linear screen modes (don't try Mode-X).

## See Also

***[bitmap](https://linux.die.net/man/3/bitmap)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[matrix](https://linux.die.net/man/3/matrix)** (3)* , ***[palette](https://linux.die.net/man/3/palette)** (3)* , ***[rgb](https://linux.die.net/man/3/rgb)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[apply_matrix](https://linux.die.net/man/3/apply_matrix)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[circle](https://linux.die.net/man/3/circle)** (3)* , ***[clear_bitmap](https://linux.die.net/man/3/clear_bitmap)** (3)* , ***[clear_keybuf](https://linux.die.net/man/3/clear_keybuf)** (3)* , ***[clear_to_color](https://linux.die.net/man/3/clear_to_color)** (3)* , ***[create_bitmap](https://linux.die.net/man/3/create_bitmap)** (3)* , ***[create_bitmap_ex](https://linux.die.net/man/3/create_bitmap_ex)** (3)* , ***[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3)* , ***[ellipsefill](https://linux.die.net/man/3/ellipsefill)** (3)* , ***[fade_out](https://linux.die.net/man/3/fade_out)** (3)* , ***[fixcos](https://linux.die.net/man/3/fixcos)** (3)* , ***[fixed](https://linux.die.net/man/3/fixed)** (3)* , ***[fixsin](https://linux.die.net/man/3/fixsin)** (3)* , ***[fixtoi](https://linux.die.net/man/3/fixtoi)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[get_rotation_matrix](https://linux.die.net/man/3/get_rotation_matrix)** (3)* , ***[getpixel](https://linux.die.net/man/3/getpixel)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[itofix](https://linux.die.net/man/3/itofix)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[line](https://linux.die.net/man/3/line)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[masked_blit](https://linux.die.net/man/3/masked_blit)** (3)* , ***[putpixel](https://linux.die.net/man/3/putpixel)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_clip_rect](https://linux.die.net/man/3/set_clip_rect)** (3)* , ***[set_color](https://linux.die.net/man/3/set_color)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[text_height](https://linux.die.net/man/3/text_height)** (3)* , ***[text_length](https://linux.die.net/man/3/text_length)** (3)* , ***[textout_ex](https://linux.die.net/man/3/textout_ex)** (3)* , ***[textprintf_ex](https://linux.die.net/man/3/textprintf_ex)** (3)*

## Referenced By

**[apply_matrix_f](https://linux.die.net/man/3/apply_matrix_f)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWrDG0IJ6pW98ZhklJpfK0hQn9WHQTCo2kVZggjeXTlpr10eEcpytiWWZQRDhGKhJCk16_rjceGGIiKSnEK94oWoW0-AjmKip8BtBvXs4g4heOk-Ohbp1tIJMrD6POAfNRtIldiGU0m6O0V4KMlYiyb_hzzWr6WWYLhYGQp7Mp5ymfTh1xR-wrpmjUdmmXpeE39hZI94Js5AQp9vCdrM7GhZu7JMmTj1Ny7vR_ytFIZAKw-DT-3zSrFuoOWtWlJLlQmR3vPfq-TyqH6eIKk9-SC2BDWXuCHTktzLRpvTKB7x0sN2tosaQJaG_pwNy-aL62FliE1CLoZqzTA_C7T0InX8YsErA6nbchB7TEphlmD5Mq611l7tcFgcIxN6biuBrS3FTiLyMUCj9sZHZFM89Gi5JbzNY5o26MaaaRCiqzudOkJMoMDLkvbcvLLam5L2YawfiRy0R76xzMeTv5UXoBvXD7pYRZGOtXDYdG0rLrLuL57Df85kY59P78UAWOlZxRcmtLc3-mL_0iyVReP6Qq28r_89g368L7FKbEWf3myQ3JBkhLO7tdnMCeuQtXd1_c4NLFrhncPNcT09-rtrnp0VukwPff_TOZJpxH-FttXLoywqQJBZo0jq6M6t6LAFcCLT9-5oj8AlKU50zUYGCLbo6ZD6ifQ5SWch-yesp1vIrOzDZmmPbxBOhv7oVEpvsvxJTzVbbxVeIxfGykegWz0G0aS31wfZbe7YtJKvahkwaceCYqPBayITZf1EuS7dFtWGKwec4-_2FXstsl1v76Uf4zf9-S1NzTeRq9sqrVucddo2ckeseW2bcj3hSLkdGNg0L0qzFK0lHO-7I8ex-2DU3MCOgUiJHR9Cq3ilPt_MFJjC0DT3lDtHg-vIlYPWsbkFduQULvPdDg3NDK6Y_vc1ufAH8LHekYHNjj5KUyiHBW2cNMA2J7Q2KSvZIIFTe3yazTFCVzjgZLOpm_CSimpqxfZx8kzVYQVsJHJTjD9fc6_78ICQgAnyn_e_bIHXjKT-fSTrxth04_xn0a6T9ebn1pcwEPOUBNjkdSm6c-3nbX4sDmKnrQ94HdsaEKzMVP9lwwB0LcRQ6fMbSnpGMVtFTGMhaZlui0FyZ9uN2lRkoibXzwQV4TfAVlfqOcaKsfryr8XlsPui0hH3P4JjS8GfPowGmELdeLdFaJ56PW3tOENwAXUFDFUjmkBaLD32AdqRHnIYCv-cGAqWZgIG3ZqFtp9Ea6LdSoZ-V8S7A0NsTMvalvJinMFrAbK64tfKmKuW6MuBxix1V0gjRkckgJMgNIx9nD0zJaPfR-fpTKdYd4BHQYHN7ixJwm_i2dW0zcu-QIePLhDHqaGhJ6vATc8_wCOpYN0xRUi8t_cwvrbSadFXWiCc3YxRjwZbkMPDw9X77YmH3x8agrUQzc8qcZTMqqYdCoRknvePQxaqF6RJbu76g_DkdCY-Cnf2FwyAuaFx0MM4TY1lhHcHEBdb2gtQCgjh8oA8tiWVfiemDhPtch7oBnv8tx5wBKZ9t6XNmh2rroa6GJPiMZ-kUygSkGjjQz2KBy4bVm6bve118sU4VYMDMZSyjbTrcbMDR36n512wfsI2ImEmazRdZASRnOhZdo5Y9252T4iLz9REbylohgy2l9ByCmswMXWHQKWm4gXL3VGSJv5O9pkONSqer2T0clrMR-xT3T_a-64n7zL86_qnLJOwksw2yx7cKPYArb45R-IRGfDauAOgow5N9e9k2mkvbDEXWyd_CBPvE7skZq6JX6ICgMBs934t56lb_J244LuSA-87s6G0axR4zrJ399NKXD2RX49u0u0YNbERbLkd37Dd3zAAWddGVr3Q6nJoRSrwSLjvWs1vHtsWA2DqBL1wysQ0ZefF9jZ0kwZMvxidy2y8rTcBt3uO7fTuMqI8ML2xOKpU-av_MWhz5NW6gGDZ50F5DHdckvQGjdQTy-_lbxnaWS4e4AJ3Z0Es16dCJEioUfwiirLhMg3gBEHVdsVUvHHYTISwSnludGiiQk1DeKFDkL4u-aaxO34033HwS97OuwKxEj767I9qS9cOU5SslYvihgG9Synd8sKuueoRTMbpycbecrfg8FWN4RYtZxKw6GsZSfo8pbi73x507J_RGVADsLcW2KU8Dag2Hb1PXNXABBJvfVmNLvEo9km8Yr_dMQs2nK0kixvPYy36fZKXCri-fRp03UmOM49-qHfjswX3XCHfVe2HXBt00a3x4CIVP7XHcvBzfr6X5P_0PMKgtq8_KioZBplkTH8s9z8Rr1kZBVDQAfduxHYn3y-LTfUwAEFPGy6wM7mPnuOdpIfQkfztxEBAbMoOKnEKfbmCUfYd8F8s9wo3-Qzh61Ki26qbJxWcaHLjo6eL8bsweqOoZtiDtm8pT-St84vAm_GDFddHVb4Raa1Psak7Nb3SPdDnakaRJUthEJFBQRghY2sXa1Lb3u5CB8eWStf3rbFQ4F9toVzv2oM-Y7BEBwd7zYk8tpVdO6pwa4HFRYf&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR1UZgnb1BjpnHxSk9xsAKJZuCw4Trb82GsB91hSreFhHFyusoraJlTfqRnaD9SWdQJbjZgyYJgbhQa-zw5J1-eI-VQbA)