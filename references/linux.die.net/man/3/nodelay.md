---
title: "nodelay(3): curses input options - Linux man page"
source: "https://linux.die.net/man/3/nodelay"
---

# nodelay(3) - Linux man page

## Name

**cbreak** , **nocbreak** , **echo** , **noecho** , **halfdelay** , **intrflush** , **keypad** , **meta** , **nodelay** , **notimeout** , **raw** , **noraw** , **noqiflush** , **qiflush** , **timeout** , **wtimeout** , **typeahead** - **curses** input options

## Synopsis

**#include <curses.h>**

**int cbreak(void);  
int nocbreak(void);  
int echo(void);  
int noecho(void);  
int halfdelay(int tenths);  
int intrflush(WINDOW *win, bool bf);  
int keypad(WINDOW *win, bool bf);  
int meta(WINDOW *win, bool bf);  
int nodelay(WINDOW *win, bool bf);  
int raw(void);  
int noraw(void);  
void noqiflush(void);  
void qiflush(void);  
int notimeout(WINDOW *win, bool bf);  
void timeout(int delay);  
void wtimeout(WINDOW *win, int delay);  
int typeahead(int fd);**

## Description

Normally, the tty driver buffers typed characters until a newline or carriage return is typed. The **cbreak** routine disables line buffering and erase/kill character-processing (interrupt and flow control characters are unaffected), making characters typed by the user immediately available to the program. The **nocbreak** routine returns the terminal to normal (cooked) mode.

Initially the terminal may or may not be in **cbreak** mode, as the mode is inherited; therefore, a program should call **cbreak** or **nocbreak** explicitly. Most interactive programs using **curses** set the **cbreak** mode. Note that **cbreak** overrides **raw** . [See **curs_getch** (3X) for a discussion of how these routines interact with **echo** and **noecho** .]

The **echo** and **noecho** routines control whether characters typed by the user are echoed by **getch** as they are typed. Echoing by the tty driver is always disabled, but initially **getch** is in echo mode, so characters typed are echoed. Authors of most interactive programs prefer to do their own echoing in a controlled area of the screen, or not to echo at all, so they disable echoing by calling **noecho** . [See **curs_getch** (3X) for a discussion of how these routines interact with **cbreak** and **nocbreak** .]

The **halfdelay** routine is used for half-delay mode, which is similar to **cbreak** mode in that characters typed by the user are immediately available to the program. However, after blocking for *tenths* tenths of seconds, ERR is returned if nothing has been typed. The value of **tenths** must be a number between 1 and 255. Use **nocbreak** to leave half-delay mode.

If the **intrflush** option is enabled, ( *bf* is **TRUE** ), when an interrupt key is pressed on the keyboard (interrupt, break, quit) all output in the tty driver queue will be flushed, giving the effect of faster response to the interrupt, but causing **curses** to have the wrong idea of what is on the screen. Disabling ( *bf* is **FALSE** ), the option prevents the flush. The default for the option is inherited from the tty driver settings. The window argument is ignored.

The **keypad** option enables the keypad of the user's terminal. If enabled ( *bf* is **TRUE** ), the user can press a function key (such as an arrow key) and **wgetch** returns a single value representing the function key, as in **KEY_LEFT** . If disabled ( *bf* is **FALSE** ), **curses** does not treat function keys specially and the program has to interpret the escape sequences itself. If the keypad in the terminal can be turned on (made to transmit) and off (made to work locally), turning on this option causes the terminal keypad to be turned on when **wgetch** is called. The default value for keypad is false.

Initially, whether the terminal returns 7 or 8 significant bits on input depends on the control mode of the tty driver [see **[termio](https://linux.die.net/man/7/termio)** (7)]. To force 8 bits to be returned, invoke **meta** ( *win* , **TRUE** ); this is equivalent, under POSIX, to setting the CS8 flag on the terminal. To force 7 bits to be returned, invoke **meta** ( *win* , **FALSE** ); this is equivalent, under POSIX, to setting the CS7 flag on the terminal. The window argument, *win* , is always ignored. If the terminfo capabilities **smm** (meta_on) and **rmm** (meta_off) are defined for the terminal, **smm** is sent to the terminal when **meta** ( *win* , **TRUE** ) is called and **rmm** is sent when **meta** ( *win* , **FALSE** ) is called.

The **nodelay** option causes **getch** to be a non-blocking call. If no input is ready, **getch** returns **ERR** . If disabled ( *bf* is **FALSE** ), **getch** waits until a key is pressed.

While interpreting an input escape sequence, **wgetch** sets a timer while waiting for the next character. If **notimeout(** *win* , **TRUE** ) is called, then **wgetch** does not set a timer. The purpose of the timeout is to differentiate between sequences received from a function key and those typed by a user.

The **raw** and **noraw** routines place the terminal into or out of raw mode. Raw mode is similar to **cbreak** mode, in that characters typed are immediately passed through to the user program. The differences are that in raw mode, the interrupt, quit, suspend, and flow control characters are all passed through uninterpreted, instead of generating a signal. The behavior of the BREAK key depends on other bits in the tty driver that are not set by **curses** .

When the **noqiflush** routine is used, normal flush of input and output queues associated with the **INTR** , **QUIT** and **SUSP** characters will not be done [see **[termio](https://linux.die.net/man/7/termio)** (7)]. When **qiflush** is called, the queues will be flushed when these control characters are read. You may want to call **noqiflush()** in a signal handler if you want output to continue as though the interrupt had not occurred, after the handler exits.

The **timeout** and **wtimeout** routines set blocking or non-blocking read for a given window. If *delay* is negative, blocking read is used (i.e., waits indefinitely for input). If *delay* is zero, then non-blocking read is used (i.e., read returns **ERR** if no input is waiting). If *delay* is positive, then read blocks for *delay* milliseconds, and returns **ERR** if there is still no input. Hence, these routines provide the same functionality as **nodelay** , plus the additional capability of being able to block for only *delay* milliseconds (where *delay* is positive).

The **curses** library does ''line-breakout optimization'' by looking for typeahead periodically while updating the screen. If input is found, and it is coming from a tty, the current update is postponed until **refresh** or **doupdate** is called again. This allows faster response to commands typed in advance. Normally, the input FILE pointer passed to **newterm** , or **stdin** in the case that **initscr** was used, will be used to do this typeahead checking. The **typeahead** routine specifies that the file descriptor *fd* is to be used to check for typeahead instead. If *fd* is -1, then no typeahead checking is done.

## Return Value

All routines that return an integer return **ERR** upon failure and OK (SVr4 specifies only "an integer value other than **ERR** ") upon successful completion, unless otherwise noted in the preceding routine descriptions.

X/Open does not define any error conditions. In this implementation, functions with a window parameter will return an error if it is null. Any function will also return an error if the terminal was not initialized. Also,

: **halfdelay**
: returns an error if its parameter is outside the range 1..255.

## Portability

These functions are described in the XSI Curses standard, Issue 4.

The ncurses library obeys the XPG4 standard and the historical practice of the AT&T curses implementations, in that the echo bit is cleared when curses initializes the terminal state. BSD curses differed from this slightly; it left the echo bit on at initialization, but the BSD **raw** call turned it off as a side-effect. For best portability, set echo or noecho explicitly just after initialization, even if your program remains in cooked mode.

## Notes

Note that **echo** , **noecho** , **halfdelay** , **intrflush** , **meta** , **nodelay** , **notimeout** , **noqiflush** , **qiflush** , **timeout** , and **wtimeout** may be macros.

The **noraw** and **nocbreak** calls follow historical practice in that they attempt to restore to normal ('cooked') mode from raw and cbreak modes respectively. Mixing raw/noraw and cbreak/nocbreak calls leads to tty driver control states that are hard to predict or understand; it is not recommended.

## See Also

**curses** (3X), **curs_getch** (3X), **curs_initscr** (3X), **[termio](https://linux.die.net/man/7/termio)** (7)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUD-NLyMOwCF6Adck-ELvBgX8k29UeLSZOZdOAgBTEoWsRFfDp4k-WG1HkioC-5Alugrmin0Ao-2v-G6VGbTOC5DTZ3AunFoaKx-Ld_QR-4r0k0O20Y0ipSJ5HApevZWI-TBOX_Vco8p5Pcs6v-hlBGu9Hv78ZnYz8ue00OFTD6c-sS1SZCLzPHqtEqylt96995ZhOUUnRbc8cs9PenNQ2_roCX8kHe6-VzaRVzx-DCxNsO4pT13fEDyVNKNcr383l0QM_QnCVofE7dm_BMIxsGB03NB0xWVXYtf9ORV2sFeWN0CarPeELJD2LqHUft5jjFRVzyGY5doTddze3UTWjwO4lLk1TB9JeADHEaw75P8mnDP6JGJt1nZn-C2vThlSv8jLDkT8fpjbn1-tvLroUtloCVxHFcAnUBzy4HQ7fQYTaU-QOECQ197K6YMiR3VYipCrRoleJ94Bzp4TmvZT22QU9-Cr3Nqu4VA39t2R_pZRTAiluTjbC2afzddehDN7gtkhEoIFc_UEdpjhdVXLfAyqPkYam_L6JpyXxjRTGApcJkkYSkXIUaaaHrIlCS7bFSz1ZSUpSUYlQHwUIxee7TORiDqdZQleTEI9yNQUhf7w9RERGjfJnhmwA8HD2GT8TAp1lKcZywsYi5-dWy0d1CrwwJXcTbpUhx2LEP29nEoiPSNT3IkaGy1eECkBv3xV-ec5hPOO6mTUgCpRJJXXwvIQxl9Q2QiRFdgposOusGBGGidT1e1o6BoJc6wd2rhLk31JUqOBwoiRenrMdx0HvLw2BvrdXM4dFDjq2pzqvY6Zlk2CNJfITxQteuJN71gdsFjkX_lTfEPPhDSOML9hx-0z9nnUc3wkVRQYpvXLWX8kV0hUzU7qU8DKhiqEufszevA1n6QxRekDkEYmyu3qVjQRR8X9v11Pn-yvtpTTbtGEjFqUboneMgDoJ6GBG2UC21jDPuFjyfjdrYpfLho3KcM9dldAcZxfmsaZtG5GfT3epFDDIe67sK03um3nmCFHu77C7dk9-YJZjuOyvP7SON1AdYUT-bbdfSqJBKY8LZssLKHAmMEq6zVWlBD0ZcqUm_iv_glqHf4Ljqdze_X8hLbgzJR2jEwUXvz6R1oI3kr5NrCx5Xw9OTwWpoQ1sRBq3d6rxZqyXBvjYthvyVjCXetjGdnD13DFP_U0wrJPoHzoO48YOPh1JIs_ZlJoqU1tbeawSauNHrXpxnSmsL9ytk0Msvm8XyclMjqw6FZ4c0x3bvbvrS12MKhY6VDKNOTmDRiXnzlcLQR9B8umxerp3afGy5KXmTk2sqgamS71WQO6MjplEcV7pvSzmIYJsyK18RmXIiXK86M4W34uDbSILpAPns23BEfS6hkEzy2XFt5UHnmUyXwrYx3_qq9CY0AM_G8lulLnA-E3_gR9AeTFnzLdPT0B4KucLeIailrINkKMRGcqYKsxJ2e-NWWqcFMMCB1JebS1QmepVg1mlFlLKjWa-O9oq-lrJXgTqRDTNyQbopd9YpUqS_4KDyP6BUrJ7CdMbd2d6JyHiI7eBE5eNNHtdnBVi0d6MAD_UyaASytrym90pfIeB3d7iMU8b3zeMdKW55HIvu2--PSNh_auYd6mSp2vuK52ewp2CeZDIztqeFqEnqpvZF-pb57P5z1HfQjFZd5_Yp7g8EiOV-8IOAHRqVKFIafSJTMDWhQyZ6ao6fJDeNNA8xkAI-iIjrrSu-9SNrt5fOv6sLlWeUxGiBYRTePKKT_yDZYcoJzFJ9ddb-JW1deqvIFugL0CoCV34OmAu8LYAXgoZQft5Cwj6Gl67yD92N6DZBlmvOjeWNv9OvoVzI3QZY72hCOqk-5qeSbxSB2jyRpb5NQF47IyZbtsDH21ak3GDqv2cS9QKGRNcsk8PKOdK7bWecVLbi2_H4JRS0JcSimo6AK7DtU7g3wgR9MkKNR7JkkEdqR4Av4_4zXCgIkMTNOQRCr1t7BKIsPywY-6iG9vFUKAx0iNE0g386G-2FdAwLj5YFdgPP8ZAuBVCrd2xmQg8tkVYkrrrM1UoBPO-JFeaXqJyfKps93PHaUAV98raD18SqXZdE6j6ldTuiYaUzgUBHrEUmH6NdB4y1iTXTUjKk5M5fsGkUH6cw4wLjEXVYJEmSpH6vtOZJUy_GyBM6oFXrbhWDurgu7XPDuIujHfCu5pME1K2nnoLHcbZouc_XI2baAyjaWpTGHtcvqwZTSXI11RWc_eW7H3zUnQ9Ka1TbBj8VRxK6_PjCc2Uvp7KkeYGGCgcv7xvTMhFQNEhJ5G6DLLBcQGipM0m10m7o4_UB4DppwqvLIRJZPsJVS545UkapISI3iMQOotdsF1BM78WNd4ibemiW83hJnOE0sfZvGS1lV12d9IaA7IyndeSgZaFq6HaN1gEpnEGlGifsycxzkRd533MGk4MuXrOM1K1GobX3c1Nuc5hDlAp7F-auEM6-rOIGe8yQfbY&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTDpQtnNIB2H3S8Vph-40elEcpJPcm8KfwieKcg6FPzqWxbn6Ezc88FsVRDRArSPKSp6G00aGasJUzBNsc8luhv0hmUZw)