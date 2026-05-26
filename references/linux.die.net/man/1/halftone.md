---
title: halftone(1) - Linux man page
source: "https://linux.die.net/man/1/halftone"
---

# halftone(1) - Linux man page

## Name

halftone - simple halftone pattern of moving mass points

## Synopsis

**halftone** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-count *number* ] [-spacing *number* ] [-sizefactor *number* ] [-delay *number* ] [-minmass *number* ] [-maxmass *number* ] [-minspeed *number* ] [-maxspeed *number* ]

## Description

Draws the gravity force in each point on the screen seen through a halftone dot pattern. The gravity force is calculated from a set of moving mass points. View it from a distance for best effect.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-count *number***
: How many mass points to move around. Default: 10

**-spacing *number***
: Distance between each halftone dot. Default: 14

**-sizefactor *number***
: How big each halftone dot should be drawn compared to the spacing value. Default: 1.5

**-minmass *number***
: The minimum mass of each mass point. Default: 0.001

**-maxmass *number***
: The maximum mass of each mass point. Default: 0.02

**-minspeed *number***
: The minimum speed of each mass point. Default: 0.001

**-maxspeed *number***
: The maximum speed of each mass point. Default: 0.02 **-delay *number*** Per-frame delay, in microseconds. Default: 10000

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2002 by Peter Jaric. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Peter Jaric [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUzGlHyQ3sGJ-n8UQQNXxLHFlu3LAYZmkucXAXVpifPyYUJWdEiqmQQHMjK0r7QvN5eu_mBpDCRRi9LsynIFm6eZrGyWG9Yyk8u9Bd5BjvJu7PKZhGbeaZPExAeAeaXRf71-qaU-V7EfrxbdmOd88mOA60yXc3F5bGe7_T5lZPTrG9COv4FhfjmrHZ_q4FVs4YCyiIXqcIKjaTSw7s-4pj8dsC-1Pp4_FteKyqgl1-HUD5PDiUkn2W0pMr7X0AyGpYUAcVXnn1n8gIJvI9IwZFKfWlu2HuqS6hvsFwZOU2Xa_F3IOnUstFBBNUrh8b_3K7niaCGBtCy63SqPEBdcK6bZgFQ6M19db5By7lAyfy747V5R5VYYcudtpOVfNKwKOpXp4ITpxWrzNaWiyZHhQxCzF_avFXO1vHLzqFEXIVBvcq36fiWU2V0WGSCp7bnhrOI5FC4mQqgiHTV0Lg9luS-i8c2iHjljHf9EJHRQYxn4hhJdOwUdmpJd14RGuctHBqI5PZmt7MvuZwY8vXkORbT-7Ib6tF5MROlJhqkrJrtBMO7nZxl_g9aR12xhbG6nMbSKHZ5lO4qepv6U7nGzfmkNddp068_oyTdbcL9bk42dR7y07UJhKxMbuBn7_UHzFktIE88QKCLSo0eL9Zibdg9d7vf5tCLBJxGz--EVRCQ3PX_EI3Qh3Fn2PplX-N0hNCW1TpOjez4bMSUnrQOEUHVgZMhmdgcqnaXWsN3roTPeI9jbaiUnIxeGb0PLc0UddzBr4u-GLdDM1Ynsq21UAGeG3x8O2M__9Kdmcxw3YOc7X6xNWKotCAtuxS6YNq87X6gLvPu2-1OtyFc9v8AyzBRH-XQi75feEdzeQppXTwLBSRlUpwqhVigHHWNlHzsXM178zu7wYVEsMRULj7Fcogrfqpb-DHQiR8d3U42DKSuxTNQItpO9l_rjOeMe3dyt5s9vNDVROiTG36pkZvB5WJPi4xurzbWUg74P0AWScvqJq54LtYmaRg-_h_NsemsCJy9oBSyTTi-DSCj6ebI-mjg5EMWertUxf6CLd3znXODAQpJLoBGL8RmU6hJEZm3cVT69diCiI6EngcSbjHUsqkmrixxnF7TqMOJquQIOufdNVG2HR-mSJX7mVs4NFwMS8MVJi3a3qnqHHG0DhkWvobs_WLjazb8qurT6zjWbXAH6M3di3akrL-trW6BI9A3DktOcXPr3kziCpbVMvxYr5I2dFO692uO5Cs5vvKtTWL1ZYk1ZYW9xfqduCQC25zkCpJjaxWIGul0EftWr0TTH6s0U2mSDV9uGMnfBC61kS_xZm12DrYDhStsBZxmxAboIZ5it_YEuto__E484wVVTiORKOFlBhXN9XTHlLwO13l_YvVzoZanylbMYG1nMsLBYeUTK5apudGJ7OYXAebfqjA6PIMeRR75OdzRRt6lWBMpDJQykDfj_plVJm5OFYp0woWqS0Ij8iRKg0QBE4Jk4K1U1_nk0zyo6srZ3GblIrnCvFCpsQCG61rD2HkZLgLSeV7OLZxn_SRQZ6HvWUCM0dWTzFasLMq_R2rDGD5Ce3OEkIwx0WtjkDKwLAizT3_onPvmrUDOUYIDyVvVUMSkFr4ofy-qOTvMp3qjXCGEc3ZNk4iug9paWLf3PACfXtcN4gxA9YCScMDOE6qe--ZTpJzncCFG64scm7r1sjGw27igfiE_RwQR_E7cBYJFEkRLl-7X2qYHgv9V9Iyrtx_t7hMs0YBPPBMt9E-2eh8O6ruKR0wk-ucJsexjZuJqZK5ChMogcxptplSGF-hFLTJ_J-BeYQ3yiQz9Ot6BCzP1Z_L_Z3AWrPDOOUtolmQZ5GyXLDiNMVv5mq1xAi6SmgsKExPWIxSITCQ8nyZcbTvwTaZX47UBnYJYJKGHA2-2MJSbBsBSsEQPbvldtqZwmtylHkdxvMfTa2vAH_mTRF_b0NtfkZijcSH9rCjxR3P2v4HWNui74lJcrlnWgQFW5ESZoolshQwF7ha6lcl80G_pP-2lSYUpFI0KA2S9YVQScdEtcAb8HewqY6DVib7soenzNCq3SR5mzUQPufSvd8eIN2Xw80LthovNsAdGekvMUoAZylwifdM_DLQGo6bXonNK0pPys0rKpPE1BfxwC5enneCn_QVS6Bx2VaXPhHKpM5n2zl3IiMpPDeGL_NsT1RjikOD2MgJt3Fy_ey97lvWkIFd5XKOW02Z0Ct8SuOU8vgOHNrMkhHCTlX-B66nCzeilgkWWhc_2hNp5oQ-Qv0jt8gVRGZeKRivXZMcRC6pHid6_V05JXdXkJC5hXr4Cf6LAzB7CvH0Lnl-6e_-gFDaLF70Fqm6k1aLFbn4pHJZtfXaUQ6Vh5F9LOfY0Epk5JgnzYq53dmG82eKHXYVAhpVioPUR_vXdLioddNz2nqldExJcyL8xBUO68eYWM7FjN0n9ytjn_mEe6Ku52wsiOm178xV1YjnYbGuZFeZf4WNxgjA6A9rG9ITl4W0dBkT8nnvmM6TUClAbQ-N42JzMp-GFA2TU-ma-B_3NGJ4tfKs51N6Co-NnDzFspSXzYY5WAn2aav2eK6Ru0ROv4NldAXbWkkAgkfgOzUpWN5cjRJum4EVERvmEytmZfVEp0E4t3btk4RMtuoIuYWe1DcbdpufjPSdgDs2kKmidEuvs_pmyNKA7dgSPVIQdqgC8P8J7hqSYJ1o3tMLpl86xmPY8a-JAumsNkGe4m_vy_4uO9tZ4pUeFbmFK8Qw-jnUt0TZUcuIPN0lU7FnQCNRR30BJVZBNoq2OtDTX9mBaUeXGbXjxJZuLybDafs-bkC85ggJrGQV-O07wa89VS4OL58SyjBsFEK3gz1BPQte24cLFQ_NA3ja-zB_INKQ_xYhGmCCP57G2GqIOb-mcjkC6Lc5aPn7F62nXd9GAKzHRaq-7Y_xnJypi4TbtmrVn3dUNqnZ5oEMptuE7z-nRvexOc-g_HtM0d3SokwQ-z5TK_j47Cj7BgZT-fs3aDG2KU4qu2YgYRkUj6-Sp9IM5Ov27oHxQp-WfZ9YBE2hXltG0ImodwaSvDON8P30hb5pooWrapsImg&opi=122715837)Learn moreReplayLearn more