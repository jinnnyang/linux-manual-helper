---
title: "gtty(2): unimplemented system calls - Linux man page"
source: "https://linux.die.net/man/2/gtty"
---

# gtty(2) - Linux man page

## Name

afs_syscall, break, fattach, fdetach, ftime, getmsg, getpmsg, gtty, isastream, lock, madvise1, mpx, prof, profil, putmsg, putpmsg, security, stty, tuxcall, ulimit, vserver - unimplemented system calls

## Synopsis

Unimplemented system calls.

## Description

These system calls are not implemented in the Linux kernel.

## Return Value

These system calls always return -1 and set *errno* to **ENOSYS** .

## Notes

Note that ***[ftime](https://linux.die.net/man/3/ftime)** (3)* , ***[profil](https://linux.die.net/man/3/profil)** (3)* and ***[ulimit](https://linux.die.net/man/3/ulimit)** (3)* are implemented as library functions.

Some system calls, like ***[alloc_hugepages](https://linux.die.net/man/2/alloc_hugepages)** (2)* , ***[free_hugepages](https://linux.die.net/man/2/free_hugepages)** (2)* , ***[ioperm](https://linux.die.net/man/2/ioperm)** (2)* , ***[iopl](https://linux.die.net/man/2/iopl)** (2)* , and ***[vm86](https://linux.die.net/man/2/vm86)** (2)* only exist on certain architectures.

Some system calls, like ***[ipc](https://linux.die.net/man/2/ipc)** (2)* , ***[create_module](https://linux.die.net/man/2/create_module)** (2)* , ***[init_module](https://linux.die.net/man/2/init_module)** (2)* , and ***[delete_module](https://linux.die.net/man/2/delete_module)** (2)* only exist when the Linux kernel was built with support for them.

## See Also

***[syscalls](https://linux.die.net/man/2/syscalls)** (2)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUHj5U17hLovFO780T_NDS1VSe9FXlWpWgKUx5W8G5qMpdcHsLProDcR31KGceO-NLVx5eC0o7HRFIxn0HLfYFWIwgU6ZnwYItlJd2aOEd7AlfIr5Zhj087kXEJrzEUIEXHb1pQ6sbj0-72e6eywg0G8OaSQJ6_vB3GFQG6hcu5FM-J67YV2mIuy2qlbmAscT38Q-phMHOpQQWgIQjdVw_9zcxKWtmO8Cp9ijP_83okwncGtWTwatjG2kjMbTNgprN8saH3CGM2X6j6OdBNJEheAU8ZQcqGowUF-34LIlla_peFFeNGE3yVIlIM10qpYBcBMhQ-eZ5MIioFjHsAmGZwQB-_xDmbhrQ4IKPzGAYqgtcVwAxytJ647oeT_t5VUMO1aRGAmkme9beuhSFOgeJfvbJmhuNiJx-udjLVqpX9Bs5AHiV4iacIVWZehm0dQUZAT_eLB-e5PWiO6DHqGmxDRehnCDTGoImr1BGL7g51OT4e_bDuAri-FoMyuWdHDzmsU9pgL_V0sTetk6nBY3yoN4y_K8EyNVhpt5mqRFcRc8FthAezN1eRolIebDZhmfa7pPQ7HX3oFq9Guxt00ozx0swOAWUpv0Kon4JL1rC7jQswVuag8eZcK6Oayce-i2DnvmVFE3LqWkd1ooEhqfntcV9XDI_La39sNAVo8BitwmJdRy6fZH6Fk21mqF-LtTTRdBKsHJsIqDEwdYHVn5E0aEvsAmm4IqlR-Yj8PZG0g80GL4m6vf6SQ1IDNrSBOdRuaXWONVwVZEFDkIsNzbUaNx9x2AugixbS7w6w9KFWfxEHS5IS72bj1XtDCjgylVdMNrnxcaCSWdIRFloNs7C_6NHy2ELOS7tCjeT1X1CKUtVXrs33zMFNueI59EFGmXIorDIp7GVJ3FMTFPVaqeRn3_v9vUdGBNE_XI1trD7PNZhmx6GgPUATu_QATtafosCMXHlTiMEvwSYyLBxKRfwc4ln3nF0Aq6uTJIxvAtaOXY4GkzUYU09Fo5YBqOaVODul7WLsmGo0tlK6Wy6LftczVtFb3xGKJToPwoLOojVvcdyamV6DibFXqnqoS5iHtYzlsNB-lv4pSK96gltUW54RqWS0ME1TPz2zE84mJ79xSpcPQ6Y0EZt37WOvqEuBJIFG-M6xmlvBSgf5ydZ1Q4lX4yoeoL6DIfeK0qjHwYgOqldnxlhuqG70oUdhFX-2aODxl_e8g4YeDIfCbHL4FA1Up17B9GN578WyR80YjM6AVQE7H93lMdGc0O9zJtQya8KFZEborzwwuf4ZW-CyZ0voxMDrx8WDFJ179McJFgvr9qkqTB0nAn8VJLhu7-TPr3XwWn659AK7bVDdU15Ran1PJe35MXfKxc6oP2HT0PX0YLUm3w8MHXD4nYLiwWwTNrhamCqQIRENPPdI7rKx5GSYm81kG4quYwE1XB--YhSGspkKjBpQ8C9ip2zzOfUzvc_UqUjyLzC6vEagY3BjNrI6SMbsbiakqQu3_9PZNg1wdOUqZUbKEpABJ2TN_RHDifXEfxKuGFDq3uNIwjlttsvbOKbX0Sh3zwJZWn--oIa_T0JxoZs6OlfaxWE2iYbvOWzBYtT9l4_TUzvbp9JR9V7TXRfsdOiO_iNbGy_qvaUmZiENQBefzHLnEwsX-DX25XO5-aJgokoW36IkfSX8fFJBPKWgUEMbtZywfop16-gsb_3ojyFUGFfUXZR90leal7FrfqdqENin0co2tz-cepY4sSjH9RXpqgoRaSmxVk_nXvVseH28zgsHYZ_F0yY2FjXhcG6KYWe_uYkIAE85KEMtFmedne-KdzGweCucMVolpsi_PYFS-YxlQMAResG_rPl_ltBqsi-JTc-4iWYpZFmiCPopCBnjd27Qz7q32qhW7yt_HVRxdkuwMqveZqzkLq7b-B_fQutbAk7AhEVlD1Yg6UYoHk416YeHOUf-RxiOb8C319pGdnFZ990NZx-5RlfkqzComdhhU0_0OF0Au8Sxb0h-i1PAFs3_B59eZnfyX4d0Day2-A_a4p3RTjgDWRiLXp-phyF5fl-cQKUQDN_RPizrlj1noehRqnwpyO-i2FNWI6ut0kWWFgqiseKjeG4Wh5FwWMaGyawAxweQMUaKo7znjYJ-7Hn1YEaX2D7XdaJa5qR_wZ87CYfqO317YRVK2FsfCpTUOO10_roaHfF3m-j5h3AEENy9Jp7UXxX3-ddSDnHzFIMvsyojk51eC_MuDKiFH0d1IIRrS37tEe4FZrY2CYDdjn6OXOInlEMGGbxNga7Ox0l_Gm2LVC7Gb1pF9hStonNSTaZiCrMINbwICwAXxQjSKWi9NE-bPe5W88w001XLLq3533rPUQc7S6RT6nJBKvKEZ2iJXCcJPrkZhCyCP7wbsi9KDFDshb4Mqnb7zJQxHkYJzCqagOlTrEtj_V20&opi=122715837)Learn moreReplayLearn more