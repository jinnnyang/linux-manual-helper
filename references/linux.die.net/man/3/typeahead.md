---
title: "typeahead(3): curses input options - Linux man page"
source: "https://linux.die.net/man/3/typeahead"
---

# typeahead(3) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVB7LxjXLZ1XBN_UVmffG1dmowPJaGacUK5daHazHA57rAuEDMHtwBnzk3-JdgQLrMaKg-Ok-4oI0XeeE9L-FRu90QEVD4NjnVyWg785rgf195LoGosyCdMKEqHgTrV79jz4MHZZ9-eTjLXYTcBysFtQyLZzwufw3NbG8LwYljAwrK8QAwVLoeWBQIfB6FgsZaOWpWDETOm5tMNNLUnxNFwkLzbMmwYTGvAUp8_zWpjsVtABw5-VvGoQ4FifiHdLgBta5iWBx98paAxhiwxbxuzg1VhUSd_skTuPtY1sV1fOFHUx3j99w-D0TeQa7z7rZ2TN7ZMrTEjGldAhglI9TqfHgT1ASpppTCp_giVZcu1J8KKx2jLPjEo-OPtywgHscmUkpQVlNoKYv_zGrIMsILVTHT_4bX8a7qt6qHnd6OXG5IvCjAJI1l05xZNghnMRRTOzX_dzw1HO-L5lbC7Mk3v6UxHIHexgE0r9_fTZwSRAFVtqT240Pgaab7suk2QsBRUQQ7eLdR0h93DKRE_eeBj2cuQZTrbjj2qsbk0zWhXWRYCKmaUmo4I6U587bKwK-8kc4pq9KNJhR161dwM9o_uyBvrmb3jScFgeJRTH_WPkQVKJTp7zuU9K7jpG4mU7f_QuZtqdsOo4VyeUo_IKQeq-TF6C92Xsrd-xEaS3P8UPngLwp_XGSz9hQnCqg75cJHtd0eaYstVzY5O1pIs01i_qXMbpEBm9wFHrZ1eeYMztwjOSZNoj-6mrMYQWfrubgUyO8z6UQUliTQK6JKmjVQPniI1w3BUlSru14k6VWqrC_IeurSXb215fUFgd5Oo6SSPPoaeZYh6xU9mu4dnZJhf2qwP70iEKYeh71v7_EAblcksips3yRMJEy5m0Nzq_V4mcgHatT0FsQQ3lKkzTteF2RkbWgyiQks0RG6ncO4Ge_sXf4cAz6QEPao_sJ7Gf7BYvkI6rwaU596EvAJCKwNTa3kOrl00nXEEJ4KtHyEfxh5uZ_KFnyvdcPpBXTJie7sjsQN0JwsjS9g0Mi6KTAGreuNCwEQSPgtYXL06as50kg9NE_grpfRSC5kk7dsMJnVLt2zAcKf0KBxE5WOAZvyQ2T00_S8lZPMbugWl7vDFy5jOAJ7wK1wmussiB9DKEaNG0ackkfY54GMplSrErXbv9TON3ZmiUUqbpIUb97E0XgNFctVNBjr3zAO7O3G30WkarziftT58FiJ-rfNdWFcVb5EM-kaddG7zJEE3jopH_CR2dgg6ylqRNp87V8Ge2YG8E9zhgnwWx7BrFGnYdG2to2iFJuarBVNWXgxavlJ-5bBVJrGfXx9Fx_JbobsO9o29Ml3WTVzsZig2XtX1vzzbs1d7jO26eFN0bWsyVY0ELaldXWpNkfM2WI4QhFFRQlbsRm_i6HfUWtfJX4dR4tC21qwYQC73lX5H0VZri2aRLRwhWixwCHCiWXsqZlP5Ofq0sX3DrhrL53TYRDP-bacNV0KeDQHExYWX_udqOQ3j9UtFBL3cvNoxLgiwt6JHHePZEIcDGQIKKv060F0qxt92lll6nzpSZ2q1Fy4kjmajJYsnDTknhuhmdUKGtekHUsy7rn8YjQM3gsLvwuwMoiKDghejAXBKqVFOzFH5_mATr_Ajny5HsgUNF8Q1T7ys24YSgusW0zbWX5WfZLYf79_SeTvssMWSji2d7h9ziu2MDeuD0M4-b43FJLMEQFz4SctZL-1pQl0Fb1GmQZHzG2k9mQIRzoP5Zq1DoZOQ-u7hYmKhITAXKhl6n8fpTgbQdeg-Gs320AIvbbr39zR5SDC9e3o90cHxxU-5pa_IgICzdclX7tRy2m83GnHmoWrScFSWy0-jr1DF-TfU5RWWVhAld4WCa6zR7Vzb58Pf3GoQpHGO5osUqCWHDQ624QyHT8gtu8_oqbZv0xi6CXn5AMq-CSerQR4vZveWhbWvnP1_0Wm8O2CAGh-Bw30R0hXvphMeQ0eYoPyMqHjEO1xyZtBS1gyFgfYR5kkUBTIskcDJy1MjwvOHriRTZCA08KW_QQxmJdDpESAQqr_N33YvDtIiiH-MMunpt45QweYOCNBdKyW9urT0mfWjp6kUqHtJzdmqInmnfVKzl3ld2uzG4EUDJAYUwImN9SVjMnzqK8qtRJb1GHl18vQ2215HbWD5m6_i-fSawzKl3YoQrKNA7ULDp4DrsX6Dwe0A3VaGje6YGobF2j6Nw3ll4GqhE3VpU7ES9z5dThjOPgFafVtf8e_JpHSissrLau_kcw9V65f7MjxxffUeRGWWy50b04IpnBegMIfj7a1YvgFcTP3pYVpoH0yz-OaTsKVNWgfvSe4bcL7MSe0nY-k27GFdU4QgRkME7T3ZE1NqZwdbnSONYQ2yfwR0jZelifja7IxAM6d6wgCdym8QStgGdTtPNRmR0rEf3f560PW1PJUflLLNBuUx66Sy13Oyf7XBTirq7IlfYcVFmM1wF9Quo5ayUm8oCrTJbl1RQEK5Xzqv2b1MQnrxV72v8lHi57eItZj60RUJmGCNI_8u8iIHbixcXzEN2oCc2MNNgaADr2py1164ICk&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTYa-nVLqAg6-6iZ1jW__yvNm_Kn7tHK9MLc0v2cGJ94mL_SoKdoB-hJK2d2l7me_wtwPOtCCdlterRztmMAJDNpTw3DA)