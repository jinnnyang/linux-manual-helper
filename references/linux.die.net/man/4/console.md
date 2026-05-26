---
title: "console(4): console terminal/virtual consoles - Linux man page"
source: "https://linux.die.net/man/4/console"
---

# console(4) - Linux man page

## Name

console - console terminal and virtual consoles

## Description

A Linux system has up to 63 *virtual consoles* (character devices with major number 4 and minor number 1 to 63), usually called */dev/ttyn* with 1 <= *n* <= 63. The current console is also addressed by */dev/console* or */dev/tty0* , the character device with major number 4 and minor number 0. The device files /dev/* are usually created using the script MAKEDEV, or using ***[mknod](https://linux.die.net/man/1/mknod)** (1)* , usually with mode 0622 and owner root.tty.

Before kernel version 1.1.54 the number of virtual consoles was compiled into the kernel (in tty.h: #define NR_CONSOLES 8) and could be changed by editing and recompiling. Since version 1.1.54 virtual consoles are created on the fly, as soon as they are needed.

Common ways to start a process on a console are: (a) tell ***[init](https://linux.die.net/man/8/init)** (8)* (in ***[inittab](https://linux.die.net/man/5/inittab)** (5)* ) to start a ***[mingetty](https://linux.die.net/man/8/mingetty)** (8)* (or ***[agetty](https://linux.die.net/man/8/agetty)** (8)* ) on the console; (b) ask ***[openvt](https://linux.die.net/man/1/openvt)** (1)* to start a process on the console; (c) start X--it will find the first unused console, and display its output there. (There is also the ancient ***doshell** (8)* .)

Common ways to switch consoles are: (a) use Alt+F *n* or Ctrl+Alt+F *n* to switch to console *n* ; AltGr+F *n* might bring you to console *n* +12 [here Alt and AltGr refer to the left and right Alt keys, respectively]; (b) use Alt+RightArrow or Alt+LeftArrow to cycle through the presently allocated consoles; (c) use the program ***[chvt](https://linux.die.net/man/1/chvt)** (1)* . (The key mapping is user settable, see ***[loadkeys](https://linux.die.net/man/1/loadkeys)** (1)* ; the above mentioned key combinations are according to the default settings.)

The command ***[deallocvt](https://linux.die.net/man/1/deallocvt)** (1)* (formerly **disalloc** ) will free the memory taken by the screen buffers for consoles that no longer have any associated process.

### Properties

Consoles carry a lot of state. I hope to document that some other time. The most important fact is that the consoles simulate vt100 terminals. In particular, a console is reset to the initial state by printing the two characters ESC c. All escape sequences can be found in ***[console_codes](https://linux.die.net/man/4/console_codes)** (4)* .

## Files

*/dev/console*  
*/dev/tty**

## See Also

***[chvt](https://linux.die.net/man/1/chvt)** (1)* , ***[deallocvt](https://linux.die.net/man/1/deallocvt)** (1)* , ***[loadkeys](https://linux.die.net/man/1/loadkeys)** (1)* , ***[mknod](https://linux.die.net/man/1/mknod)** (1)* , ***[openvt](https://linux.die.net/man/1/openvt)** (1)* , ***[console_codes](https://linux.die.net/man/4/console_codes)** (4)* , ***[console_ioctl](https://linux.die.net/man/4/console_ioctl)** (4)* , ***[tty](https://linux.die.net/man/4/tty)** (4)* , ***[ttys](https://linux.die.net/man/4/ttys)** (4)* , ***[charsets](https://linux.die.net/man/7/charsets)** (7)* , ***[agetty](https://linux.die.net/man/8/agetty)** (8)* , ***[init](https://linux.die.net/man/8/init)** (8)* , ***[mapscrn](https://linux.die.net/man/8/mapscrn)** (8)* , ***[mingetty](https://linux.die.net/man/8/mingetty)** (8)* , ***[resizecons](https://linux.die.net/man/8/resizecons)** (8)* , ***[setfont](https://linux.die.net/man/8/setfont)** (8)*

## Referenced By

**[byobu-launcher-install](https://linux.die.net/man/1/byobu-launcher-install)** (1), **[byobu-launcher-uninstall](https://linux.die.net/man/1/byobu-launcher-uninstall)** (1), **[vcsa](https://linux.die.net/man/4/vcsa)** (4)