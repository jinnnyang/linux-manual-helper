---
title: mouse_setposition_6d(3) - Linux man page
source: "https://linux.die.net/man/3/mouse_setposition_6d"
---

# mouse_setposition_6d(3) - Linux man page

## Name

mouse_getposition_6d, mouse_setposition_6d, mouse_setrange_6d - provide an interface to 3d mice

## Synopsis

**#include <vgamouse.h>**

**void mouse_getposition_6d(int *** *x* **, int *** *y* **, int *** *z* **, int *** *rx* **, int *** *ry* **, int *** *rz* **);**  
**void mouse_setposition_6d(int** *x* **, int** *y* **, int** *z* **, int** *rx* **, int** *ry* **, int** *rz* **, int** *dim_mask* **);**  
**void mouse_setrange_6d(int** *x1* **, int** *x2* **, int** *y1* **, int** *y2* **, int** *z1* **, int** *z2* **, int** *rx1* **, int** *rx2* **, int** *ry1* **, int** *ry2* **, int** *rz1* **, int** *rz2* **, int** *dim_mask* **);**

## Description

These routines provide the same function as ***[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3)* , ***[mouse_gety](https://linux.die.net/man/3/mouse_gety)** (3)* , ***[mouse_setxrange](https://linux.die.net/man/3/mouse_setxrange)** (3)* , ***[mouse_setyrange](https://linux.die.net/man/3/mouse_setyrange)** (3)* , ***[mouse_setposition](https://linux.die.net/man/3/mouse_setposition)** (3)* , and ***[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3)* , except that they work in all six dimensions, x, y, z, and rotations about those axes.

For **mouse_getposition_6d()** , **NULL** pointers may be passed for any coordinate you don't care to know about. Those dimensions will be ignored.

**mouse_setposition_6d()** and **mouse_setrange_6d()** take an additional argument called *dim_mask* , which should be an logical or of the following: **MOUSE_XDIM** , **MOUSE_YDIM** , **MOUSE_ZDIM** , **MOUSE_RXDIM** , **MOUSE_RYDIM** , or **MOUSE_RZDIM** . **MOUSE_2DIM** , **MOUSE_3DIM** , **MOUSE_6DIM** can be used as shorthand for the XY, XYZ, or XYZRxRyRz dimensions. The position or ranges will only be set if that dimension is included in *dim_mask* .

The 6d mouse routines can be used safely with **any** mouse type, including standard 2D mice.

When used with mice that support fewer than six axes, the other coordinates will always return zero (or whatever value you set them to).

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[mouse_close](https://linux.die.net/man/3/mouse_close)** (3)* , ***[mouse_init](https://linux.die.net/man/3/mouse_init)** (3)* , ***[mouse_setposition](https://linux.die.net/man/3/mouse_setposition)** (3)* , ***[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3)* , ***[mouse_setscale](https://linux.die.net/man/3/mouse_setscale)** (3)* , ***[mouse_setwrap](https://linux.die.net/man/3/mouse_setwrap)** (3)* , ***[mouse_setxrange](https://linux.die.net/man/3/mouse_setxrange)** (3)* , ***[mouse_update](https://linux.die.net/man/3/mouse_update)** (3)* , ***[mouse_waitforupdate](https://linux.die.net/man/3/mouse_waitforupdate)** (3)* , ***[vga_setmousesupport](https://linux.die.net/man/3/vga_setmousesupport)** (3)* , ***[mouse_seteventhandler](https://linux.die.net/man/3/mouse_seteventhandler)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[spin](https://linux.die.net/man/6/spin)** (6) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXfU8r3ToXiuu76Bn87eEyub-rwqAOEFEi8ioTcWsoXm7aoG4vGBh-S5ydL2gXbFj3PL_zuUyLUVzMPqT3VpqO157wDYZnDHfGCsgQvA53oXpMdzd5PISm-GKFCGmaFGQMidaBUJKntTaMlZMKJP9HdbqzQU3gGDxMtx5j7TXXEw6N1nQeXCmw_T0BTEnScWFHaSzVuOtrJjArvJViD4ZX-qEUqCqVVDMf0GQHU8NT7OVdrgIzQzjmQyt3uWMYIXRdXfEMoAlCkeP50rvgjOEW2_KFRvzHGRwH6T3eiGhQC2zMxDqa_V3UL2pMcW9lbyNQhz0EpKGSZPWgMvnNQwYE0dkLyzDz8KOgh6whFpV1iM0HR2qteI_lUtEJJj4Modpu6XzBwxGz_nOrMxfxSgQnvXfCoexW0snZrVFrSwfNuaN-0B5veMYyfIP2MRoQ2nRAB63aM2N5qMpoAe4cexIMnOS8BG1xWnY3ynN2K2VNx0qZjeJuTeyatoi5B-Cf9JmoqlbQMnSFs6foD7JSUoVT9JRJNCWeDNNjfF_Ctld0JoZLH_zLmub5J-J9mAdiSKWPntah9Jcon9ecUEnJYPsUkJgaiMt6GzysnhAJh3MmtSkqjgaLhldYh8Va1JAti8IbyY2mmhj6W9Q1yGVhKW93x3lTGETYhqlYove6--5Rek2X0rCk6IUph0VAr7Hr-Xpl1h9z3iMxmtfCk7IV-6rOl1nF9zEGNtbpi2A9HehC4jwZTXpXJgdRJ_hoeZNqYqQ-TWTXJkBUYwZFDzntZSnlbNnJ-hiUmQNsPkYVf-Ccf5Hat-HJHHrMiLJsTO0CFJv1GmqNTYlEroYJDyEZj6N17MpEOgV72Dn92rmQpuFvn4s6Kp-NpaFAbNbQYxvrC7HnY1PxcsXm2PCQ5Rr6ZEFfh__YBZ0E1SC5ybgiwWR0SJXw_5-omTuyqmKRBzPd_5x-F5AHMG1g-FipdCA_Pdt_Ueknoie7j8d2MY_hTw0566dgIO5-7QS3tvgkKUvV5jWWjtfSuKsigC6sxSYJdKSQ8L1-wCvBKGhfMj0wIAuEzNLucf17jkrVQ2TGNTfiIt44EaIwQVEeHpkpcb1c70qvqOYl6yCSpCX78v8t2Y8Tlxm6_ZmMwLLftI7lqOrylNyQLO5yT4vN3R1x4-JvQCW1bDnNX4sYHIiHYms12x2wAbEoCbX7cCSc-fgqNv0Y3sOOyjjXZa43hHMLdtvww5W5jGHrxTd8nIhmwaCHHlKWtxJqjoWkkk0UpemxW5D29GC-1cNQQfHAQHPMsf0cUkegi62BrhIUN4PkXSEGommXEuXJHqR3dtZ4mdKU_HiXQ7yBLPLxD9bsTXQ7h-wGBrTpVwbjLBXk6n_3tPWCuFRKHxWlpBOiIJb2x02nViw7vhsPA7s6B2WneYw8Vooll79jks52Gy9iX9bZldYEeEyUSihhUTlczh5QAJedLS_VV_7GdUPkumXBvW-8-OsCKD_tGsN7IHGqiUeL8PAg3mL9t_IfHMDQRb2V4IZKDpICqSMIqorHU8nfS6LCzNfjoIW1mTrVC8jaynaMZmQXXWAh6sMmAirjwXNP7wyKImVC2seWwx4KCCySnqOiHNX4s_Zxl1GZnUE1LRWyeIsAq2aYrxMgxp1jSeKkihyzZT-ywrRJ0j9gvgcvAUcnVmULk_kEKY3hWtGYmudP4rmQ6zl1PwG587v1BD8KQjQcvxrxYMxUNI0HWZg3JLp8Bgw2Y0jm7TwzKVA2t5Lj5-9WfY7kO3ZBajBKTdRPNa29TH6kgvlwludUL9y7aieowldq8GOBQt9LJOaM-RjncQqQEDLTbO5he0TTxjllKpmaZf0PMzRc0pydGf5Hkx_blwfhmsE-DXLjeXlSN7a9phZ3ikbDTM9XFT_3hD-0ZvazSG4LmHWFF1xziEHOdRww5TRw0hVTVhp1uiz4mqFN7zutkly2mfouAf6MKfEj3pwUwBRynA18f1aTB5LEioBxiO-WV36do0jaNdRcCt4pY-6Wt5ZUjC72Yj9EjvpqjOCX7zcQmt7gRUd4C6zuK__uo7VeDOVWKtyegXPg9bJfdIypiO8JHkNnG4nShmPHWosI-aOGqgMdKLMbG8vvQvVCICDV-Ur2l7p10LTPSyoKZLACQKRXvEb9bIXAOosi4qXRj6IvbxeOPPp04YJO3bAEey8aTxuaHxhIFE1s_nVRQQ7YTSIe1-VTwgDQM89KRoizPLrETyucA-NBHlEmElz6nNv8Ejo-17ZuHlmMAfpk95M9JOvKkZ3WOIJTE9iP_EfLnn5FfO4ct-O07_MYK0ApI4JpnIzzT0jVAxDky7vyHSzsBwsAauB6vFQA30q_S-hwWqLryfn22DTavxAGHz5LDJ-tDBEHRrLMfe6qu0AQgYxs3rN4Hs2hLO94rdsuUOJkXxf88tx2n45qUerHTfgS1u-iF1fa7cT7JrBLZDRyFXPRf61xuZYR-MDYMOO7DYYyRRzG15W16UoIvAYb_oYSdLeNps8jTRH6IzwtI8vroeFx5MrmAbOM_ib75sRM90lDprczHKXQB6oU3NcfeNwh5e2glHCg&opi=122715837)Learn moreReplayLearn more