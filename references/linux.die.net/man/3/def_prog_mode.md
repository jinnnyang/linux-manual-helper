---
title: "def_prog_mode(3): low-level curses routines - Linux man page"
source: "https://linux.die.net/man/3/def_prog_mode"
---

# def_prog_mode(3) - Linux man page

## Name

**def_prog_mode** , **def_shell_mode** , **reset_prog_mode** , **reset_shell_mode** , **resetty** , **savetty** , **getsyx** , **setsyx** , **ripoffline** , **curs_set** , **napms** - low-level **curses** routines

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-B_GeX9iiqJmvsMa_hs1ppmmj7y2JTdVfU6ij-rlD7K_yVW-1hfXFIoOZBDN1bcR4GsGEvgmUS76ioLmgI9jnu7Gdis5rNPfhI6MqSO6MpA-V7HxjQ)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsuB-pi5z1bmoX3lvEEJduGZdjafQO_mjX4lFXEyuAGN6vNgmz7EyXJIphdF6CgUQGchWfpWTvQB_oZJ6Gn60PVezKdmXM5w-w0I3Ja4NKlLRQs9Mjm2i0UjKs5rrDbMwJxJQcBmdYEvMMy2TSFTtInYgwyiAmm-NGZkZD4EiH4Guzsn0j5z5XusNMVccsFttCrM2hsmTLpFBTqhN_ICmN-q7tXHmoFIpAxlryHqdTV69j2kUET0AHUr5xh42D_Elhz6Azk77Qe3v1GoV38t5JZwvyownFBNVWZUWUTN4eEqffIcmWI8By5im2shmhfx9-zZq8W4YJYvvVz0tqEYPkVWpDtABBQJ5cBofCTOU2XNGVfJuOY5b4iruToy4o9Eud4X_5K0ckh_9l0mRT3ZVUEX_XjmtDVERXNzlvH1q47SSzFMxFpXef9C4ItRxMqVtR4VhdRe_4-QisutXIWqBTnV2HaaIhhBOlNc0ojbUycNbASJO3Y7jFoseCdgrBkk1PPi7LtoMs2yw8Lym6km0Yn2uUxW9EewJaXkaGaljbVDMuRZubSfFg5MCHzBC4Db5-gs29dKV0AOmb6ixr0fOZIZzaQ_sDgu2_0Y41mDH6pOR4jtN2g3eSfSpWRU2mPGP59gNEH5xNbWZ_8vomLfvjI4ciKOg4HGcA9VjmRPCeC-5ZLVLpzTFNPv3mwYsDs3AJZ2C7av24NTBg21ZGfJyuCkYbGftaofd7AWsxQy7ODZD3qPDR-ZEiIbZUcvI1gmVqQUuXXt-XUHWNkPuGzLHRK--IfFJ-2TRzrMpUZuC_nLjejvWg73rTmn2xh3Ay2xwVd5uBU7C7M5xmJh7eS0M_Xli4EsGv-7TYuWzwAvoIDIdxjF7UJdPZ0Pc2qLn1Jsu0KBTxGkgKklwEHomHiN8892IX1XULFZszo-BwQjNVfsdoJkdi5wM9fhEdQE0zS9dDgCR73ad6WD20n_9MT_79EzU1u0RU0Myf3PB70I2KJywk8TQ_jKD2wmmrDJJChozb0VtV7Qob-KqEwr-QN-4Qi4JLoso2FtNgkCFh4ce8ImT4ihvKFhJplF71o46BS9kzGVYiTbRByDsF4_vxcPByJmo6xjCRVX59NUqYeA9vGxGuAsj32mjzNeEpJC9WT48rnLHjNBt62fW2lz0u5Itu9s4lfWjbUijkITYUWIDRU2_Jq_ZEpS-FwiU21jZkvgiOY70iSdKbdwlF2wsVJkE02qtLfUDTAMhQsGTtuqc4TiZfWXwOewpa1lY-EfUbSUn2i0jMT3jvR4Cy7ci85g7juspAkTDjCLttskD3C-2iFd4yPJOm-ukgYVd4nwfPDOhuB4XBTqY7x7a9FyZnhOhrhpFvIlS0lvGzKLbSu-__LmAZQDbxxfvxg6Prk6OltpHJBIahlY8OkiKC779pRBZuH4adU6agM6r62tOqee5tegr3cGjloDPnGMuZayytxBfiTCJ-VR74XOoiyF39iIoIuh4s7OmDuHiS7GBttBS2mq32kq3n4DtnMCm3MuSODNR9zVymu0SeNE50cXksbCZena3pdg2pzzjk3EAlAVEf0pQKJQ76ZEaA8l-F66DNN4Abdbz2XtjLBUoKrs3OvZZgt7oOY_MCzBNkcpTy_MSNh_e0y2Hpqq192z1k48CmxAQx19t3BdjrTIwJdDk8BGOXQmBmHXNnRXCEf_D6iy0fEWCRo8a6FDMaY-VDFr6gE&sai=AMfl-YSnzQ3ChFmZLGnX8i8Taus8U8K5i3Zw07aObDPCvJRaafqy_qBPZTZFJ733sboBDwlgiw3kjGaakFMqxx8yqUcfY-RWfPrD0iVG2zoCyYcghHfojG6lsJQjNITmUpj5hzU8H5ey6A1bOuVFqSIuWq7NXjwo6V-XXb7385qm96tuEvIAL2wij6BPo283orqNVxu_uhpXkDvgOUvtqi2KazTlCefKixc0TQqQggNpdUFFEQU_ywslD7QYfSvzO1pGbis2h-OwSKE7rT0gVLM7a4Atn0YjzdP160oMXQPVdjwIP77RoBSR5JN60eazkFcwuF0ELU3A12UKN13vtmeZVcaHNn6HqJ6pOXLiy4ME0iriE0QDqBI-paZUwtUs3ugw6IWcHBHLhd2KztYdSh0k6o_BQcegqbnYKozr3oFgezVDeW0GFXVqxMSw5HXnvC61qH8cSszcsT-_vd1LrycqWD7H0vDcuabwhACJJ9ty_XwD2kfr0faPY_IbdFP5Pd0E4nIEXtYfg5c14Luh6YV19qdMZMd5HrKaTkS0UzjeV9_LtPNDQKQ6dW0ZbDa7R09vyCEZxQi9-4A4b2vGwAqoK_HuYtZfDzmYUD999B0Etamx1Uen_PzkXSY5O6lvYTWUA97FpmLySnuuoJXKYAaQBnOu73lowUXbT1ErYFJGJ3V5d17aEM91NLwIdqYd4mHAtvCfhxfc9V0uLlqOKGqygWUtEUXzr4DWbiHGWD_Co2UGCsH_K4asXYjp08eO5bA&sig=Cg0ArKJSzBkwVsXnADsa&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVovq4DDXCTnq89A4UETurn83ZEdouqFWQG-Udojcx42eubZixFiFapeM-vn2EhWFurzahu00KUYfVtGIcpsv8yRuX0EgMHOyIoN_lxHxVz8YqFx0k0bCMHyQxfIvLRCNJ9Zy0vu0Y0p8e_TEJk0-DHvqercs2FxciVHfNpXRiugrwg1gKj_mxVR3HhxePWRiyply9-RciYBuesQp5rekx3o_4Mls40vFgyHsnn2IB8sq2CR6modEaGrfUcSHLfKeswhWbG3LOSaSlZNz6jEZLk2y_R2Zo1TuKZ8XkCpJnWeUiipX4I0U21rTvtHGj-Qh4cL3-P8hRlrmTuWAheLcmqnrx8L6jFmU3n4ZalGTsNxebzaIpTVLnzq30vOhv8s6u1uGbzanDcbOjFmwnKnpY1_PEAjcZEpZccwXTFKTc-ypgmse2IbevuzWkLGkGjpVokkIXbcTKgUlQpQiazYn4izT8QSesan7pj_rIIlpuLUt_47JR-_bM3FtxXOv9VDFpWZzV2QvJN4VakH2bea7GqwyNtHiIVAzyS6XcjJLE7Q1tQ2Ct2QbOTHawtmjcPwQ0bqVwyu5ePytgH7KC4K3AO2To7klggD47aA1wu_YVl05VwLhZA36HUmkMC_Ue1mDG6sfF5kAm7rlnKOZYvr1tp2CTHRlGeF-QLQ8LuP5F7WvFQd_Cumq4rowLIUfl0xqfDtZCWnpC9y4QjbY413f7BhHUhlo5uCCbfe7WWQVZfwV9MpqJ0AP2HR3dcyNLtEoVGq4Y42cIKYoSwRtdoaREQvkREEb_rpteB1C--CoZxA5lthDPGHamtaP6vYpPO7sT5IjRXN4c7T96Q8Tj83FyFURI1x5vHZ0LtD6327hjrfDPlgEAvCA5MciDPQOFmSyekv_el3I6B0F3cw9u_86oH3FtvooNnbpN3BHVNcSvlWXJgYbR7fUvmN0neo32oAMg8WSUMCvtHVKLsGbkFE_mdWq4Hie71wFd51Uo1oRRrAh7TPcFWG54d6rIzCHRgr5K-EGG_HjPxSmJ4jGQyd7qKd5gau4jx7Xi24OdJPJIiJSZWhf6C2D5mJ27xgtT7y3Q7u5uwlRfJ231512H5WehDinG6-1QdDBtmHg1fB_K6imFUbyLaLzWzjqSwDrdAeMezqTuQPFzv_2a5bmXezhfcboGldh4E5RYh5tEpFjMXJ2vPhicaVKFQt5xvKYtPATwljGOYZeZN_s_NEg7Z4shA-T6BU4EngE1fNgU5sLXrWf4XbDO5k96w9-KONDPIeL3TkknjPght_SudYZlkGfvWY71RljvrXUwDDdzkZZ3g2DVOcKF4PZj8W96LxvcKlZoQoLLZEehtVf_AC6BaUmJwmfmg4EdELYlvPkiNjvRsKiy_TTeMYGCndcIOlV-_lA-H896wpPiTA4F1CJLFpYSYxIvahqJZAsgs9MQ5B0buud-h-_HEIDX_zK8wyAJamjZnenwrgckOlNA85_hpq6rAkN9WqCzHpB2DokdD1jp165OeVlga-bs2M1VGcNDfgKq-yDNMWppRT_aUcUHcEZXzC6J_-gUyDgqK6ilQl9c06kVIEoHh34PI07rhYFqQ9xTz2vqEM7vhZdroiG6YbAz6EPyS1B_fcRp_qBYj74uKIU-9u7YVUlt2csPrEImYap2UTitqU6yIr5f06jK739jT3Yps7OkPxz1LYOVT-ex1a7Yk6AHnEFmceaLwmv5n7pB399ThDlurGs4_RRYav_Lgd_6tapDMRe-rWmM3ibVhOkxQLTjwITeDHKKAWMiVmzOH1BEqitsRojuBmqsGIkLBho3Yu-0tLXtRpPCoQoBNYgwdncqOVpp5O9DJDBVyWQcfROyR6s1fegN8fsC9Yi3_D1zWR1Iupmsps7vdrGFykeCL5bnqBVHxRNQNqxYu3AINJ1ufqEUgeFqBb-MzXchiw-tch9uUEcRwoL3gK3B4FeywE7vJ4IPm6XeXapN1dTo5b9HMVFPqMMTFtnBQgKqwQV0thDVrXJCF4FI1P3Za6BeC__-E-2jvTt3kN7WXddBz6qXBwUbfiJzDQRZ7-7YFPNj3_HpSp0M769z_eFtd91eNAJfGaoSI_hZJQhqKCkiX_m5OUVvX01IwUYOzqtf0_79F8ALtNlRmHof8FI5lR5CIxAfxYuqSMdZXNRa6Ekyvk3vP4Xv7cJMA3ZkUIzhfwJ50ltxSkj20JLDaix28enfxGkecGkSX9Cmbg8LVikSx9TqNmRJd8tpSO0Y08eiXppHOZYKUsL8x1HZAI-HEN6bCxNeFGoSzZg2GIqNVliG9_fS7Opg-WpHRgM7LU6q-epbvp138bEGJE9OI0g6VpE0va4_WqbctoIZJzEGJHqtMmWil96Ru0jY5CVPuZDXkT_s)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTe7MGcxGd2xAJH0O5oZJUP6WZgoxAQDkGbBN1rbqdMIIhGpFPk31vmHPl7uFaqAdUKSCUKvulSQoBRxMgj0lM4eOfBvw)

**#include <curses.h>**

**int def_prog_mode(void);  
int def_shell_mode(void);  
int reset_prog_mode(void);  
int reset_shell_mode(void);  
int resetty(void);  
int savetty(void);  
void getsyx(int y, int x);  
void setsyx(int y, int x);  
int ripoffline(int line, int (*init)(WINDOW *, int));  
int curs_set(int visibility);  
int napms(int ms);**

## Description

The following routines give low-level access to various **curses** capabilities. Theses routines typically are used inside library routines.

The **def_prog_mode** and **def_shell_mode** routines save the current terminal modes as the "program" (in **curses** ) or "shell" (not in **curses** ) state for use by the **reset_prog_mode** and **reset_shell_mode** routines. This is done automatically by **initscr** . There is one such save area for each screen context allocated by **newterm()** .

The **reset_prog_mode** and **reset_shell_mode** routines restore the terminal to "program" (in **curses** ) or "shell" (out of **curses** ) state. These are done automatically by **endwin** and, after an **endwin** , by **doupdate** , so they normally are not called.

The **resetty** and **savetty** routines save and restore the state of the terminal modes. **savetty** saves the current state in a buffer and **resetty** restores the state to what it was at the last call to **savetty** .

The **getsyx** routine returns the current coordinates of the virtual screen cursor in *y* and *x* . If **leaveok** is currently **TRUE** , then **-1** , **-1** is returned. If lines have been removed from the top of the screen, using **ripoffline** , *y* and *x* include these lines; therefore, *y* and *x* should be used only as arguments for **setsyx** .

The **setsyx** routine sets the virtual screen cursor to *y* , *x* . If *y* and *x* are both **-1** , then **leaveok** is set. The two routines **getsyx** and **setsyx** are designed to be used by a library routine, which manipulates **curses** windows but does not want to change the current position of the program's cursor. The library routine would call **getsyx** at the beginning, do its manipulation of its own windows, do a **wnoutrefresh** on its windows, call **setsyx** , and then call **doupdate** .

The **ripoffline** routine provides access to the same facility that **slk_init** [see **curs_slk** (3X)] uses to reduce the size of the screen. **ripoffline** must be called before **initscr** or **newterm** is called. If *line* is positive, a line is removed from the top of **stdscr** ; if *line* is negative, a line is removed from the bottom. When this is done inside **initscr** , the routine **init** (supplied by the user) is called with two arguments: a window pointer to the one-line window that has been allocated and an integer with the number of columns in the window. Inside this initialization routine, the integer variables **LINES** and **COLS** (defined in **<curses.h>** ) are not guaranteed to be accurate and **wrefresh** or **doupdate** must not be called. It is allowable to call **wnoutrefresh** during the initialization routine.

**ripoffline** can be called up to five times before calling **initscr** or **newterm** .

The **curs_set** routine sets the cursor state is set to invisible, normal, or very visible for **visibility** equal to **0** , **1** , or **2** respectively. If the terminal supports the *visibility* requested, the previous *cursor* state is returned; otherwise, **ERR** is returned.

The **napms** routine is used to sleep for *ms* milliseconds.

## Return Value

Except for **curs_set** , these routines always return **OK** .

**curs_set** returns the previous cursor state, or **ERR** if the requested *visibility* is not supported.

X/Open defines no error conditions. In this implementation

: **def_prog_mode** , **def_shell_mode** , **reset_prog_mode** , **reset_shell_mode**
: return an error if the terminal was not initialized, or if the I/O call to obtain the terminal settings fails.
: **ripoffline**
: returns an error if the maximum number of ripped-off lines exceeds the maximum (NRIPS = 5).

## Notes

Note that **getsyx** is a macro, so **&** is not necessary before the variables *y* and *x* .

Older SVr4 man pages warn that the return value of **curs_set** "is currently incorrect". This implementation gets it right, but it may be unwise to count on the correctness of the return value anywhere else.

Both ncurses and SVr4 will call **curs_set** in **endwin** if **curs_set** has been called to make the cursor other than normal, i.e., either invisible or very visible. There is no way for ncurses to determine the initial cursor state to restore that.

## Portability

The functions **setsyx** and **getsyx** are not described in the XSI Curses standard, Issue 4. All other functions are as described in XSI Curses.

The SVr4 documentation describes **setsyx** and **getsyx** as having return type int. This is misleading, as they are macros with no documented semantics for the return value.

## See Also

**curses** (3X), **curs_initscr** (3X), **curs_outopts** (3X), **curs_refresh** (3X), **curs_scr_dump** (3X), **curs_slk** (3X)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVJTHRgqHiKpdLHkcRNtfPvgNuclTTyUifdFjKny_HJ9remigyfmkjTZH5H9Lcafn6sgSM4aW7bv1QLC8NC0U4ludBIfmqbhRN_F7nJtNQhve31LgZ1bwMhVi0tS3sT_fghMmJJI7Zmbl07Ca9Uox7CLtLyJunEZRsDgC43F4jt7zRJCPjf1TDy4jQzntjGP3dU_4ZvQ2-AzmK_Ikzy8UwuUiPGDkJMeHxW2pHbKsxqYiJNxkc0c0AZNyxzkeVCiJnEpxEYC0O2ZxH7Qgz8DwvKTL29ZiamrDDAc_Lfl8BXG7e9KkqxW8bTCNBpUx2WdZf14q68IxPHThkjUAkZPEPU5uaq-sahCbhAIlpHq7RyUZjhjVjMVzmE9V3EuNhqLVYKtMymYl_ZPquQJu813VvVMpsQ6Cr8RYV-LLXBJWnwghcqVGnbnELkqPekCj9JzJuxcez5gqYBUFMPjRkxz_gkjaxkoZgYE4zp5m0NdTDGW5W0zs7kR9xK0tmBA189JnXLHQPmBm1p8FG1tAhSFWKW6fZGZBYcjr3Z7_lm2dJ9fgc_-VRO-gIMZXyBZlsjJMv7awiU3HMHxx5LLly8djQK853LZvtRkigLu5Iq7VrIn7DZYQyJ0thPlpVd7EuOZr_tB6-1dz-0fyrcP6FPnj5Y5xkK9CWSEwfAJ0minylNMstsCaLhPzz3slNSXoVo6f-w1cMHTwgqh-geg4Zd_KH9iBeSMLVtHT9Xy-3JExf9VPt1rZNi2TUc6i68TNaf93vwNoXDpQoxkZNQ7-fQXMLmzTzeFOf2NUK3wz0breANj8ygN7M3KZVt0wKueqHZkWQYSknzXcpbrwQiKjmzOaVjsxjDBszdLXQLqZOYuRjj7WtDUE3-C9tCf7JKKvSPDe9wGIH7k4UO-Aqg12gLotwvzepedSAvvX628BYwWEXpkW4aDPIKU4ADIPP0NbgLpNhKwva5rYEi2UePnI7OMKgUCrc1v8XCOhkjRYT05z4ig3i7CfU5CV6Q9PmpesDLKx2JEqqAIraaria_CazSwGHm-cszKjMQDqQ1X7DlAGvYnbJ2eOR3UZ5x3nbyng7xpT3-mLVMDY0CcRoOSf-r6-KwG_7BoBld9F0oza3NgQeC8scMRvyQRpOWk6Koy05tzP7pTrWrRR4CKKwbRdcE4E--oL-bOphkkYpvtRB0hqZbq7J_cOoENbBfCysHFAgVhr8MHiZld6uTDAEWBoZQNrsSdlgEP9NmcaNZU6EB4EywlqfSxZrFPFHhXT9JtYnmUSGF-XAUyITxGFHA8qcgmhkanbtMCL1c8YoPxwaQgxV8uiXUIVLNzLz_MwsZxV5EZrOjAqrVSnvbVREBqWVLDp_OvTUx9qMdDoc5UUgepV1uFlWSBKCQEkXsO6BAzOLW1E1SeAb8RB5eGM832jYasfZTT7L7-7H2azKapVe_xvJf-xVTdJ6owbAmN1TligTG-L2FhYApR0vHV_v8VXUTDQd1emWZQtQurfdvglJHGFalkipZZoUrc_fD9fxY530tXPyD9Kx4vLYLB-8NplgD2CaKUgvQZmTZUpjJRzoAXqroPJ4hlRIFysI36-0oXr01ed6h0tVZ8K_Rk9U-8SAn5_T4VM0U5ZIJlfdttA1zX91twPca9h0-urjnFH-EsWSS5-mMVylv4pmUETWPJMioJP482FyoaAzDfWxvPc1du0X8ciHPg0EN8ZVY5xaU5fDzxl4wE_Np_tcYuKGs_ODk1oN-dca8xp5MaY3kDnZqn75-Sy0EmUbGxZJnrquvh9liXEZdCPMEkLb_utXRIkh_CWEEDMluV-g7YcMgeIS5ZYZpcAO2PiTxCl245lG9e7xs2Ckkk4C_wSNXilTB-ox5laekkCkrqhL9DbkeS6kXbH7BofVpQrtcPtcPAC6N0j7D4gEd7aN9nq-KBXXL9eqo_0Uex_8ld9-8cfWUevQUMaJkchJG4NNuL9ARIW1ZxrZkWenfxA3CmWTGQDmUOdrIXAUpSEc4_UoF-r8n7gfTaA5tbFZVchAbPkBRi5PoNWw2xP3XqIeUfY5r9qWDsvAN_WZo1-tbfqOqMKksKPzmFHwl4Fvj-9zRXRf89Z58bl1g_5QzuWwzD0eezMmZPrERC84PTt9_gT-zBHWPDiZ2eRQm6yX-TBQasZ_3BnO_Mb7Gg0Mn5pp83rBqW6buHGscVZdgaXeeDS5CuUalQR-rUbOLJR0MD08UqWrLHuBKMuOLzwBJQkk53gQVg340uB4j6MEHom8NV4Ug8MitItleBcEb5MmsGHt_JUgIuaPSZU5aZ3M_PuFitlV1yraXrseCGF45m5d5RPFXD1vLwcxd79tRXvukAIUDdqU9_sR9R2Ak9TeMbcbUZdLPo3iozogdA1S4bjNWP-tmzVCMzpnscqO9-YygwMx80wYUCfsMhQcyKepbXpWuRXaOGyKS-xgVwJeLUKVGvQXN6pXq3EXdHKX9qb0-POP1LNduR4Zbp7Cug1zrUjEjA1YIHTZ6mwjYJOfw6wY&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ0E8bpoTNhpJPxve4WYhK0fz7_lXHli7F7LKmBCtY9gRUOU_VlyXtBE6ZjZAPy2P3KnGNEStpDMxPeG7YPB3PskaYJDw)