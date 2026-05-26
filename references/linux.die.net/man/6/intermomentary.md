---
title: intermomentary(6) - Linux man page
source: "https://linux.die.net/man/6/intermomentary"
---

# intermomentary(6) - Linux man page

## Name

intermomentary - Visualize the momentary and aggregate intersections between slowly moving circles.

## Synopsis

**intermomentary** [-display *host:display.screen* ] [-foreground *color* ] [-background *color* ] [-num-discs *disc count* ] [-draw-delay *delayms* ] [-max-riders *maxr* ] [-max-radius *maxradius* ] [-fps]

## Description

The Intersection Momentary is a fun visualization defining the relationships between objects with Casey Reas, William Ngan, and Robert Hodgin. Commissioned for display at the Whitney Museum of American Art.

A surface filled with 100 medium to small sized circles. Each circle has a different size and direction, but moves at the same slow rate. Display:

A. The instantaneous intersections of the circles.  
B. The aggregate intersections of the circles.

The circles begin with a radius of 1 pixel and slowly increase to some arbitrary size. Circles are drawn with small moving points along the perimeter. The intersections are rendered as glowing orbs. Glowing orbs are rendered only when a perimeter point moves past the intersection point.

Ported to XScreensaver from the art project "InterMomentary" at [http://www.complexification.net](http://www.complexification.net/) by J.Tarbell

## Options

*intermomentary* accepts the following options:

**-num-discs *disc count* (Default: *85* )**
: Number of slowly moving and growing discs to use. The more discs, the more CPU power.

**-draw-delay *delayms* (Default: *30000* )**
: Delay in ms between drawing cycles. More delay, slower (but smoother and less CPU intensive.) art.

**-max-riders *maxrider* (Default: *40* )**
: Maximum number of 'riders', single dots moving around the edge of the discs.

**-max-radius *maxradius* (Default: *100* )**
: Maximum possible radius of a disc.

**-fps**
: Display the current frame rate and CPU load.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## Bugs

Setting the background to anything besides black confuses the intensity
: algorithm and will look terrible.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2003 by J. Tarbell ([complex@complexification.net](mailto:complex@complexification.net), [http://www.complexification.net](http://www.complexification.net/)).

Ported to XScreensaver 2004 by Mike Kershaw ([dragorn@kismetwireless.net](mailto:dragorn@kismetwireless.net))

## Author

J. Tarbell <[complex@complexification.net](mailto:complex@complexification.net)>, Jun-03

Mike Kershaw <[dragorn@kismetwireless.net](mailto:dragorn@kismetwireless.net)>, Oct-04

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUY02aIQx3-iMVt3hPya9NtN_IcMzAxJqB03sk4c6cdC2eCyPVVgZ_7D_TeNGXlzov646nQPfWbyC-00B4gOn7vjMxZKSKRXYF0FkDcChwT8vrUusRPiwJGwvpZiOakQt7nbwPRHjAoIHbb1ksHHOaK5ErX4hdXdmmn312mcOw8tXVUOQ4WaX4qrsqHQa01k1h2fdFbeYAZDp5mRbz34N_QQfF36BX1bmmdJLSNc39ezD_TbWu0KZ1X3wGEySLHyETO6apn3FBXNTnEk0V69Hc80uDYbPUSvrLH6KCG2APr45cKz3EcjDefBDeiKp6G_cuP2ImX7UCZkmMlRBfUCi2MSBqfV2jbmqMZDxbcrlUoc27MCLM4TD02A_h5p2eRWAn8xQLi7e4wirsvOVvFYPveT2caN9n9VG5-Ng25Tkhwd8NZIqpERtoCoRBMfpQXUlZegHmf4oIOp-m6GVUlOyAIQvFlof7p0vq47Wrqtrh9gru3Xfio_4wOicxRnN9jmcLtOBpScsPAX4TGaBspT84GHPS0_lk87P9q8mU1DwCWJRFlFSdiySWRb3RqIslJk557HgfZY0JsesVK_KzMacvlwips4KRNcJascOqjFuw0uXnMCLptxt_I81DZ-gieoxXLVaRxUWxhiFtffVmmpRRJcY7ymOT7USD5dRpAbeH1PLlrEr9X1AYG6dJIaZnpiwJ1kXRePHBEwlcOpLy9qY38aO0XCfm27Ythyq-OZrtBVPUMiwmCdGEEqXpuhsq5JrM8gyyca1lTVTtNZ1CCh-PamZpJSEc6zSm1qShXEWAKGTG-F7F-l9wCjN4iEBHY9KlYyfUM2wwqeAjM5ba4huU8sTD1tx1PE8inysgt6o3zRTuYqU1jPIISyt7cc4kkeMFOTgCez4PJyuGa3S3vd6vopozQOutZysupVO503rvssuZr1Th43FK4akfTGecXu_LAgHyX9MtS902AF92U8ge7FuqI9_EAjPvN8V6irrxXRzkSBla1AJqFPOQh_XaxskOOCRLdJ1nh4OvUkGDRpgWA5-ayBbCoo_afN9GaPhKfy3sB0RrnCW91775jT16OUM8Edna86ElPte36NHMBFRvmoYZFoTydeY7mCxjWkJ59t7TC3zYGqUhgkwRLZDR3R6KbRcB4HnKkWd4msQgxolHMr7Z1zBakf-imLqWaaL9-93MLaylb_Tl6f0ZTntKIHzdcIMBdcNqwGPBQaFZVLV6lMf-zkNKFsopFTm4VypkThv1tELCKan1fG6VNLQEG8BZFGDN_mPJizDmdIPQ8ZoRG48Gb8xllMP-HOd6Kw-JvP1HlfSyWyUaxXDxCetULOwJL240v6OFWTAbUpkNTyRLGwtm1MPJu6FWTjAIuHnbAr4H6o2BUnHVe78PhsaeDHfag6Lldpom-pvEG2GfOZkci8jQ6J6JlM_7U6xTasNi8T-BTaHlfMP2k0TM_B2DZSz5IPGK2kJ3t8zZm0pnUn2f8qiC5DQ6RsXlTW-mMvjTjyTS1dh0JLdiCDTjvLwRHnHiADPv_4GyM0eG0k3zWw7DfzHQwbQNElfB_v2uHPBm05onL_LM9F75tOzb40hMZ8Qveo8usnHqSl4EqS83kWdLSk1PUGdh-SY6cct2Zd1Znv34IM17a7Ba6bcmvbCXQY6k2J2hdX1jLMdX2klYfr3Tr7UEwEJmlpD6luMapZ8JC_YH_sJrpVfb1aB_RkndOy62Mcfzo29B0E0KuEA3dfWxNKnR5uE1aEb1rNkuR20-nol00o-tMxhMdqxlIaRP0QQdGlXEKkrQFq8IPRlJm78Bb7Y5otRiRDQpCO0Bcwm-GEHQPcbMmUgYJ1hQUqK7M-KTtbRP6fKZqU3ZsE8D6kLYiUuaqigN_7uijTT87_frUsodOXt1fsdXqHo54MINpkl6kDoMeUv_qoYd21VfHPJ_d65kXq0uCN7tyP0RqM2wBGpy6hLHcQv7j-nnZeEsMKdEwAtIbUhezQA6AV5NztOpZcJhAFjaCnPGHPGPbk3ik8_92WRAPS-KFWPruJaX2VFPNI2PYXHrOlROMZ8suMgJ9-ExoqW40RNE7kkQ3ImZtL4T6hMPcSlcdFBTyv92KFEMKb8wgJDxJ2mTatprJJNt1BC1SLs1pZ_bO9tQvrvMmYCPg7GV7UExFWUNbi3yC3JPYnGD08_nPizs0-WoEVep6ERPBSGizwsZllvRcD9yZo1ACRPLIHpaOARVCVD1HYCQecqQMiUY-uddxLThVoahGl5zbm9Gmhn-nATTQFaa3ib7P8Wy5wFDUEZeT97PxPAVKp-1U55l2vgcUYUUkbZMXrQgF2C9c3sh5Vyu9-80gjrooILVJzaXnIF2BrLVl5KpqlrEo3ElOk3c6A4m_3Ne2hLPs89EdYjrXjaJfzSNT4VKBe-ZcLqRBaG8b6_O_rGqCBr9zI5Q6yXjXWIHm5RJpZQK8tSxEpNhYbASf3rwno0b3GSczrn9yfXNdcs4CzvcdWqNSAGSko6rlACSvAaUd8W5YLfDF&opi=122715837)Learn moreReplayLearn more