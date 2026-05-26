---
title: jigglypuff(6) - Linux man page
source: "https://linux.die.net/man/6/jigglypuff"
---

# jigglypuff(6) - Linux man page

## Name

jigglypuff - save your screen by tormenting your eyes.

## Synopsis

**jigglypuff** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-delay *number* ] [-cycles *number* ] [-wireframe] [-fps] [-color *colorspec* ] [-spooky] [-complexity *n* ] [-speed *n* ] [-spherism *n* ] [-hold *n* ] [-distance *n* ] [-damping *n* ]

## Description

This draws all manners of obscene, spastic, puffy, vaguely ball-shaped objects orbiting lazily about the screen, with a dizzying array of mostly pointless options.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-delay *number***
: Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).

**-wireframe**
: Render in wireframe instead of solid. Default: render solid.

**-fps**
: Display the current frame rate, CPU load, and polygon count.

**-tetra | -no-tetra**
: Whether to start the shape in the form of a tetrahedron. The default is to start as a sphere.

**-color *colorspec***
: Available options for colorspec are: cycle, flowerbox, clownpuke, chrome and #xxxxxx (i.e an (old-style) X color specification.) Default: cycle

**-spooky *n***
: This option controls a kind of interesting effect obtained by using unnormalized normal vectors (how's that for an oxymoron?) in OpenGL. A value of zero disables the effect. Other values vary the lengths of the normals proportionally. Okay, so it's not very spooky. Sue me. Default: 0

**-complexity *n***
: Valid options are 1, 2, and 3. Everything else is treated as though it were 2, which is the default. This controls the number of polygons in the 'thing'. A value of 1 yields 1024, and the values go up in powers of 4. (i.e. 4096, 16384.) note: There is an inherent lack of stability  
  at lower complexity, which can cause the shape to devolve into a 'flying snotrag'.

**-speed *n***
: Controls how fast the blob moves around the screen. Default: 500.

**-spherism, -hold, -distance, -damping**
: These options control the 'jigglyness'. The best way to explain these is to explain how jigglypuff works. Basically, the shape is a tetrahedron whose faces are subdivided into a number of triangles, forming a mesh. Each of the vertices of the mesh has two different forces applied to it: one proportional to its distance from the surface of a sphere, and one proportional to the difference of the distance to each of its neighbors in the mesh to a given ideal distance. In short, one tries to move the points into the configuration of a sphere, and the other tries to push them back into a tetrahedron. The catch is that the points have inertia, so they always overshoot their target, and hence they oscillate. The magnitudes of the two forces is controlled by the options 'spherism' and 'hold'; 'distance' specifies the distance the vertices seek to keep from their neighbors, with 500 corresponding to the size of the start tetrahedron. e.g. if you were to give the options '-tetra -spherism 0 -distance 500', you would end up with a stable tetrahedron. The 'damping' option can help to keep the blob from collapsing or flying apart. The option specifies the speed at which damping starts, hence lower values mean more damping. Defaults: spherism: 75; hold: 800; distance: 100; damping: 500.

**-random**
: Probably the only parameter you'l ever need. Overrides almost all of the parameters with random values. The values affected are: speed, spherism, hold, distance, damping, spooky, color, wireframe and tetra. Default: off

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2003 by Keith Macleod. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

By Keith Macleod [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVIhVeqqc0EYAFQ5U7xxkX0eXKjVbOp9yGnQqK9YrlsHL_VvyTJ9bswxCM8omkX7ug3GaU-liY88eTV12o-fp-HY7rwrrkEqEjjYNlaANtfUPX-rP-mn0GgC2W17Vo7Gt5x7xCJztuY81e4YUwwDW4wHyZtG3v74GqFI5y3V7KuwEOqZGJ5FxASFaiopXXPLs-EAMm4vmLqmm0tjmf0uQMp4PLFZG9QRYIOIT9qFIMXpqeq2ZXaLENFM23XSCHbbreRGchQqMSQcZ58KEY31v-L37XCswENsrq0IvL3IZ--YXefFIpeHR850CVyYj6y6jrNOCBl6XRHNmT0SdawRE2fAo7eYnry7njhCcMIDPHK-Xgfr_vtWsVTOoAKPd8yCK3_rlpFujVoACJfXQWDA69eZKQQeXkmVk9iG30yLxzxv6rWfxrDVvxXwRaJAL_RYmm3JzX0eRuwMyDPXVkq_9FaXC3LBvFYSImjFu9ybeYUUh0awlJVnhey1NYh9Pz94HOrVqWIcodVtl_QTxb9rn5agYd5HwiSTtycT4Z9u1nSOm_cK5EVXoB0MRD2AjOYVTiLIXO-2RXHUCiHYn3j1vtJZYOAf4FggU_5ljIA4U5c7hpoA6YxkmhbJbkyVavJTwyfgELZpiUToJotbaJQhtQELJUbcBQk7AcQJgNYfPudVyShPlekmdUcJPRVrImehi5yZ1Pf0h7U-5oF6fcXLmPihBGjN9MzqZmTi_mwMLxDWewmPtrRVOGjYd0dJHcy_5xvCrThOJ9uI0mFpaZCpSpquzwwz-OX5RYFt30QYSEduqk6KpEGztMyAXNz1vPzdmCMutoEquLJx4yxKyJXq5r2H3qBAVhyA25eC14MogZ1casocOme71PkvIW4ysH8wWIlCHCyyAwmc3kqmSYst7fHmBpXJMsG3_ZQfsDWJEnJSG5yqB8JhdQ1AV6x1oDKcEhx8g9SU6m6shWmZOj96rBAREwbzs3tEWbNsSvVYpSk2i0eD8SRTTpRcLbluLtIXIq_fvSV5LXYkS7HRnrf-eBdpQEeVjw1Nns6HMjUfagImGraPTXAYIfYEvDl-2zmNaxXUDs4YXk2t8sZce_Ps2XoOWzboTR9GLp_2ZDlWKNfRdDiXynmKf1rAWoaQefWJRCzFWXMTFbXq8btGkBSbHMR_iFLt2zHrA_2DPU5a_I35-XJtCUVh7KgUXGGpxtx5yc8W_HMEh9OOnvjcw80cS_V-rHlOdlsshof_TBclJGEMuwyJBJ2pX-HOS1QyPGXyCIyNRH3ZbXyWJbghTlAltYzbF7TDuHeGbxZW1unygk7Ftv0FQx0HVVhqgJDuZ4u_3_BSnwWlZc7GkN8MZG4OlrMMvP32HtlXQL-L68i2l-eWMeFb6Uq9BZziEHtjoUYPu4ZmwXEpWvbnEWj0FILK9QSr7WsV6sWe47Za58A-fX2kQJssXrL538EqE0-6Zobq5yk2DCUQJRADSVFBoBpUq8Id3CfmsC_dAHdaw_FmhBR2s9Rh46-NqH7HBLY610U3UWlcB1hOTYF_NcRQn9FB9NLddb6fbdooJru956YP4tF9JdpOb84APva7jxgXwmsefKaUNBrqc0eu44F7dSx8MfWc9N-JLhkzjrpfi73GN1yws3ThM1yKnNsWuL0C66E_LjP8EkE0b93WmMMweoaHAoUp0RWfvvLZtbh4Avmr_lBnPb01cd4wTyHWiHrC2npF1d6d5APtDEWeJ7zAxn8JFw63Zmci6QIUlQEReq1zmskJEmJVZaRucl0wScsYs989ZG0MxpkBeMJb3vcZgGg4ceShcjeStIcB67Lm48trdiAjgQbkg1lpAR35P41ZDiVv70OPTUYmsStBGIrSMjMWYB1VPZN2oCmfB6iG0RQB985V3hkVU9RDr8ePbL-BaajjdfhEjOISjCDlNmVnUAr5UAHmTBjqgiXjuhTqt1g-0lC29vNgdMUofVDTO3awep6Q5VUQX6hl0fAodigo--gHNuTkhIAsEYNwN1P4kugL6KpyAQ_z1Yk2UgdT__kE5kYHvD6n27_vDGp1uf63tBgqdQI_C2zqCBTSQU6PTGqwzW9plAE6IVZpA4qMxeTs3Bb1-V8Z4QyxuXzW1d-6bOM-zOiamXQY_yDe6z2lMn5YcMWO-6F4XBx0HDZjEH25uDApcRDgQkJCXtk3VNncL_J81UayjYuWssVbJdUKbBtldMgzkhBBz3WN-G-Qi6TGukOjXDS5uWWD84eoaJ9tuAByaFZgvDKjcp5EYaJAz8N0rjac8boxqAy5fsozuyCx6VfMnIGIcKvO6nhNPQw7nAYaggRC_S-OrFwl-2pGMDH7wQ_2TIadMmbNg7ai-bL8qP-ZhkOOndZVbgPMfaPEL8kVMKWpc5_wm2LS83ObnmbL1BIOcy8_eMl4T5BQCCB7_lbsyBAeH1_7T5IPqPvsGwvwvbHeXb7_O9tQvZvpaTZS8qrtf0EqC84kfP2_ecwMJZQEwnDppYz-n4vTpp-hvzmsj0xwAv3sj67hR0yZpNn9WzOxDYiSmQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRLXMFGKonZn55mVwExrtRLVCRoxih1jFGMQRJ8Ubl7uW5h7tI1v47pVtR0KN7GqGUeWTaHOR2jiA6Qmzd7Yw2rEloO9A)