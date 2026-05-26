---
title: glutmenudestroyfunc(3) - Linux man page
source: "https://linux.die.net/man/3/glutmenudestroyfunc"
---

# glutmenudestroyfunc(3) - Linux man page

## Name

**glutMenuDestroyFunc** - Destruction callback for menus.

## Library

OpenGLUT - menucallback

## Synopsis

**#include <openglut.h>**

*void*

**glutMenuDestroyFunc** ( *void( *callback )( void )* );

: 
  ## Parameters

*callback* Client menu destruction hook.

## Description

When a menu is destroyed, OpenGLUT will call this hook, if defined on that menu.

This callback is *not* bound to any window.

This callback *is* bound to a specific menu.

## Caveats

For emphasis, we repeat: This callback does not bind to any window.

## Todo

What on Earth is rationale for this feature? Menus should only be destroyed when we ask them to be destroyed, or when their window is destroyed. In the former case, we already know that the menu is being destroyed because we requested it. In the latter case, it is easy for the client to track that if they care, via window-destruction callbacks.

## See Also

**[glutclosefunc](https://linux.die.net/man/3/glutclosefunc)** (3) **[glutcreatemenu](https://linux.die.net/man/3/glutcreatemenu)** (3) **[glutdestroymenu](https://linux.die.net/man/3/glutdestroymenu)** (3)

BSD Epoch BSD

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUsutVKMqoxoShaQZeK72bdffMvoeUIc41jx8jJmzWTNh1Ig5a7qQYxrr9JKMx7U_GpscaxiXLHSKG8AOa_WG7CR-DUUwz5HKSrFYB2iB4s8KagqV0c8Pe8AzyS65f2WsSMaYzpq9N0h0Ufzqdfd9WHyRykIuRsz4Qz0bSIF0lo7-lTvQsoHS3MeqBtOHJNcArqQCKX_vHciShsRI-0EXsDnZTCLioPkqsFJYpPWMSzw15z_o5u1LYM85a8Z0qjobf-LGALL_9H9EiUBlyMtTOsPp25VIjfx9I6t-qSmD2rbawNZQxLG3kmGXxmm2vCtRyTa1SyXzt441rgD0L3u6OzvY_euFAwTfJrCdULhHbSq9ZrksEduXkPuY-gQghqgnwqkCvyaJt9pxcitE77Cppd1fccnViUYQuLYnDoiKykcELDawngRpNyN25irYbop2OwTRT_24D0e0xyE2-uf0FmUXVusa8hiV5esvw2GE4uT4G0SG69GdNbZVDdFmSJViJ6GXm5Ev3HHP0ILUT7dpVcI7wYnfUnihGQ9d9WsvJR_Zv9JYGBck5R4HtAJvzRysVp6fLXfePSlbc3043aSs765isabn9UOeUlAoGRyfRcifROTcV64HQq6rR3KAuXjjaTSNRNCItT4tL_a0m59oANu83jh8ZTA9JL3fEsFGP3h0csuDMl9N-sOLSyDLtW6-JL61AfcgN5a0O7uz41RT7_gGzTTMKaYrboUHbJYICF8rilp4OR2azS4PtsGj4gXwV23xdRjKf4WldNVE8apAH_V-FhLCzzaRWXwFsWAvAllM0n9frB8-bACfAgzi5ajzaknD6ta1CyVNdZpmcaIC0BjwLOBV6JjZx5RJMgSlK6EK3LAWy2xTYkNJ7WZTBWLc28m4f8vjN_5iVWYgddA3Y5r6deCSDbxd_1-te1JhllGnEGqLXSWCGAjm-laUGwSUclUhWjr3HQtPszGd8ZLrzvf5M9nCmopbrEpXrqI0DiHmYl2-AjNKWI5Oi_ZY4bJqimcMhS0FfbXcEo4TMFFjy-f2tC-y2UDh_YXFG1kyJWZpJ8YBtoeYg8hdhDgsBWQIE9iIHRs58DK-YTldOgUD4b9uADPBBB2qKMx7a30caf8Pp7V1cQrCWlag7rBHzR5NXioLqhAxI-ds5J9YcbopDrdAYqeYk5SdLL_Ii7OMaPhJocHHmGVJ81ApJh_2URH_34YWdZOCvjq60f_MbVxj0Mmwv3TiHTECkpI9FT32TyO-0HWO3NeJhUkaLknfb4Fd4rvkLHQrqOGF8Yr0mLAfWx5mwSdOz1VSiIl8cFF_GGX0jAGwPXgLTdsjqRKAkaMx7eVfX7YX_b6WKsX0tyJFk7WUJMQUZndA-3tat1_MA3ODsEwCDd-rN5kWHTWcLA7-thMIdYJgDKrumn3wTvmlVaqUML6gmh70uI77dkuMp2yM5C5PYn1vfxStRF_RdUKqPBQaBFzfa_sj670BjIAbb9qszn9rUyc6EwWHmMShKLtEqsxRmT8KA0p9z4XFxFjyp1YUpHMK2AEBcgtrQ6NSYo0Uoq9M_-XLLZi7QAlyZUXp-MgCZqXAlOx1RGbFw-EYlUEaPQFMQdzst9_4g6kIxBcFuG1qSMT5EPfAvcJQdH1aSfzpvXK139mnKnKFD2fKt3PBr1Cv3ja24LjVG1GJaM3xou-VH54JewMnqg0ePaSIJIrlghr0zxb2QkGZCiVtdrHm025Na9KnFR5suxWQRs_YDlO3mrMbl3VmoBi8-WG7kbzIrc9u-e_T0pmpgJEH330Llht26-a-mdRTiAsixVr2OsyxxWf6QKqrwB_DkuAn56aHJR1wiuKayJg-qBTbBPewW6_Zs5jufuKmsA4adg0FYSA9CTwTCLnXS6kXjVLSM5a9deUqM4Aw1NYbL0Go3WyTt4xXMAmyN4wO6_0D-phWY5CSb2uSx1BqdvpsJ2CuH7xukGpcb_QjKwdddIW1ZJlojUJpDfC9241YlnUDa9Spzwtr3YOggSO9Taz8njBvyjpnSmQgMvZwWeQUv99BgnVk7ms1zckn1cJ_0nRfiVP505MEo19qn-rC-hFr_TmdmQ4xoqtyfVm-ef9V4tq_Cbs8oD2eet0m6YnitVMtHPgvnC_dYYSGtRxeXbrkVMN6Rzdvi_gscODkbgNpv9GAJVg54n6-oM4Benllaw905mgMp_miVxpnGsn9RY2TxbmuuLmk8IJZ_Di_iTV6ZWtFHys5Met5o-09O2cObdse_Ii4FmejjWUcIzy3D4GDTF7oVVHQ3odG_G7UA7SGFwj6t8TF5_5nuv7k_FaMbSdTYs3zxt5Meu-OIUL42h_jkH-SkDt_CQGBZEO5fzF0Z0dTdylOWnLVAq7BNVlCnowqJ20KHXEgDBG7rZwqWvo00g1cPQHzchquhiJo-bJ9mUZWzWTqG8eFDGi9FiN7noStB-zANfGHsXuJX9au8nLe5_40mzxn12Iih2Cu1TU8LygFbiJpiG&opi=122715837)Learn moreReplayLearn more