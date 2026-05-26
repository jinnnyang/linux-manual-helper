---
title: "reset_prog_mode(3): low-level curses routines - Linux man page"
source: "https://linux.die.net/man/3/reset_prog_mode"
---

# reset_prog_mode(3) - Linux man page

## Name

**def_prog_mode** , **def_shell_mode** , **reset_prog_mode** , **reset_shell_mode** , **resetty** , **savetty** , **getsyx** , **setsyx** , **ripoffline** , **curs_set** , **napms** - low-level **curses** routines

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-C5bz2xsgAh-kGzdDUoSgygAuxYPrt73eahGuzeqjdPwX1JJt9zzV8Fn4_bMSef556taCmBkxvP9BtePVafMeg564iK7dPuMTH2-viSuEBdIi6eQwM)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvzvqfjPxqhcVR5VKyi6_sfG8GYYZal90Xc2uwcE6rNs1SVkOw7yXeNaU5_EpNoPRReb8oicrf012qnNCDKItyw3lBheV1-1RK_gXujrP7nNcKeSJ8Wun9y24mp5lpsOLz8IJFmgFsGDNrqY_hXwVzQwW4eqWWVPV7b8C7SuKgNWrU2YJ2WHmeiUcpNPSg0UEv3j7WzQsk5gdb9a31b0gk6ghAfbMHuXz-90OgZeD7L2HtrBocYcjX4Zu5Hvnc9PeLqgOADTwAgjf4PtjbQSMaW2WWrK9vTCNJKbqBP7N7yjZswjmR7f_oJH23E-NbC3xaMogajKO0cGzZNBSg0Xif14W_XjQkgt4I8AdhWusnNZ1FMxvBh4oRgkqs35pyWFo5FD-CMSl99nTZCZqZqnRPv7DEvLQXZCThAwlvxKp1E1EfdThCCdF1HOauMzyGfLUzbH0MaLlrgvSAcPf6CDxizlQINYsamWH2lhTDAMfUySMKGy2dHTNExuZU_mzNEviSdO3hG5bC3ocLORCA-zd7quv3Gxj1ljhdiO50WC_Z2pZi9DBR7ejkDCr_kcw8pYDcqq6jmvlsGI67-beibDB4FpAyPUF0tz6PQEfX0-h6I7lsbPZCd8c_DUxmq_rXX_O0BPD5fc_4a6_2Munm4CBshy7puv9_knwE9Q4VWVuK2CkZPq7eVNAP_bDryIMDGKtkrqHPYCmBRbyQttREqI2EVuLF30VMpV_n5SHVOF0D5XY7AcxoMsy0ZQ7N-BktZC4bdL4KF6S1U5BD_R0vNUI2WlT-kxxFtnqekZgSQzkdfQQ7xK525ZgH--z_TpuAD8zRzpcpIl4DfbPtnFPdJFMwmsJ26GxfS0XgUghAoDP_E2aeiD0FYhV5LWkOHdXvHz_TI6IoWbfQjWQusxBtTacxy7LDag1n1CwgWNVkyj9f5klJpzSJmqeOHnRKsvw58UANMYkKMffBSHMAVTJvDQDIRoOBfoPf_sDuNMdZsD-2bZOBmvkuVQCiSAaegHd5gQgflbNWKXd2eN0_Ol9TSain2jFm1TC5N1He1MR_41EsiKSPQzE4dDXZMLnZ9i6yU83OhAakxUout3Wz2-I2QbDvih6-UqqOF2N1iTT8MXNSAfO7xb1GDc00gQAppiS_O49-AUfuWlrM0wAAkZHiEqWmdbOOECo3civr7dA0XRZxOBiGrhw8md0iXcjMTXY9d2HGs5O1qM8f0AH2lKVbjJjrfgOCz1Lm5TZP1rZ4cgcV0QxJF3lZy8pkL2ghNm3C4h0aNB7OS5Ccw8oPqakpJrzP6DfrmWWPdXfB7F0kPJAA-WgtCVWYaiETgxZj3hxrPlIdaVNMRJQLWPWGd01U6L4Zp8O5hcwvHOrDdrA18zA95bIVZ-5GZjiDQaHIGeK_8-aoR0TMFJ7jd9-5gZXka8tmf4cuW2vCgfD2KCtRfwkwtHTpW7tepM125jqtNrIx1HxmoQmsQvyag_LL1UWn7z5-H7ss7jHuT0a8vHmTT0eBTZftHbHFAvhFOC_OPVVnnyhiR8uyz69AQWJjHmDgnS1nOV6NHZll0eq02gL4c752lNbMQ66vcmeWcxmaOpzX9PUg5i7YXMSisscfNqEWpgS003jko--Kk8r5KpyZNfoMsZwrPGhsSot-n1XhqRcaQNHOpQsy_yZKLMRXsovtOqLmJpZ8dHzIAvas21HiPMMzODQ&sai=AMfl-YTAhgaeAaUE2QHySrJDSF0EyYvwAhrLLD9Td_AzoiNaGZq_K4hphikB7RAAEg30lTKhuuZwv6mr3DYER2F_4P5QxqbfU47y9tEryrYxhbjKe6wmd-FeVjgjrrELFxP0uRJl3Zmtn94rjTnM_OXfWJex9dCC1m6ZBeyvcyn7GDlFqzJdudtHO0ypsReqfUOK88_Bv7nxtkNdzEGzNjcLozbcErOs6dpvYoF0zfAywr8Af7ZuQIz_Ry5kmgzDzBumR2weOEmyUU0Aiv4MorZRO0iAaiyqgID2Wi7o74GXKAbXPP5O1VjzTpa7ulTq06u9gcMMJ_KcUrc2vd-C2WyRkAa4cNIe-0CSgL3l6wctFpAln_6C41oOsH5gO-nnseYzEd6agb-9exrL5Jd7YJIDPne8u5dCk79pyN59MaWX6vO9QgKJJpJhnj5ib4Qgf0Qv6gXwX3fO0rbN7KiU_mCjEZcy7omTXg_z8Kr_b-drW59MPTx5L_IuZ2ODZIHbxZRaM84aQnbijffu-SY4MC4lREZ-9ZD2mXAGgQPI8RaDs1OIW1j9_Oihu6phl_XnFhbylYp51J_927yUpBYO7kaghvZ3uL0H3HiWt-CDdg1TJGnoMUgxMsJ2SKqkcGi_8-2FJ0ogro8NIi08oIxaim75w6ZzzgaD7rG0scb4Io3uP8aaAjh9XZb85EueuRtm4KhsWp9_xluw4mVmf5Fa9YYQL77EkiVCcuFF2WZCw6h0IaSL18lbchnkaGPqrY6cxAeow8rN93q22iNHv8lz4eiyUNgbGkVKsWUWttQH8Pk7joxLhyi4AULjI4B8b5U&sig=Cg0ArKJSzIEktzUEAjmT&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWDneLd_ObJH9qe-sWmA-5wsoDnRJtfbgsZJN_mYiUU4dyZi41JT-yd8mfbjeaU6GlZDr6G0BRK6fNUIC3yfrkL-hNEP3AL49dyEKXJqBIL95vzGMqAEqcl1hhc32gP5pyo4nVsu6QiSyspgBf5MyXVM_65Eo4PM2OjqkbvFycF_pKcy2xnU1FsBdN0ptKDrwLhMLIojURGRcm0KbNPyTmwqLF6Ka4CtwdNoBxIzFLH7RU_yiE-4oMhuuU-CxG9d5zYdmagW6BuP-7XZIscvTH6nv_iKuSYfGsYD4TQ55N7CXtKTPIBBs4LE7nNsSH6Ul5YmUDcwAb0fRsl3h0nz_AGHgFEKlBd1NQz0wmcm3JMlqkssjo4sfEIganeGqOB67fiEWLt905WWxJiCCueU4aanbcVgTDv-4_ObMUnW9BqxcBr8NYMNEOjx21psfLLMk4ykmBnZIHepMPPmLckxhg858cZqm18fy4mMa75aeJnTvX3Ss7l8iqwD7vKbTlX7dwYC2OIYqxRM6VotM8MPTHieT7dV6IVSibqfY2zfHW-74YKQokpBQIGSJB7BVESddetyc5vG4k5fxnPea8cMS4WYGuv-E4ZxUtLEoqt0OlAQ8Au1CsZe_BFk9GHTADul71EPpsS6DQni2cdEMm5nt38gf5U9lJ7lLHd2T1s3f95HB-avEHnfoRt_i96iXzEclVVqkqbbIlg5wlPv8rnOLI9YqgM7cVvV8gA0bfI8uXeKNaoHqTf9AddOiGqjX-iwzJtAQ1of5oZ2BFNComqGiSPJP4KOtYqkKtX60hdV-FlrYxZLVT8nYkUVCHt_rAkc46PoY1LpVJRwy8kgCICEqyLVnYi5nY_8Z1YU-HA52Jarrw-1ZYMM2N_CTOYI36YnL3Wsaa7y3EELn-F9q97zEos8MjivreFZBmifOpCbbs9pmG6NeMnKXJS39nYl3VVe6rDdQ2C9UhwvtDcxNTFBURf5iuejGJHdeo-OzkdJptQRUv65b9QnP61-5sbG3VwMixRr4mG5oEfu_td5rJ-PAbJ9AsY-ARkkbHo4QQsaL-Kxl6p8YQsVjAs1zaiHOvDzUhc5qR6aEKPBspFEgB_LrhRnLgIvVQpssoYA-MSqUTYxwqUBhJezXOPBXwWYP4XdYayl1Ns2nBxRChUC9NKwu15WB3MC-BkOnjd2Wyarzkpe1R7_XO6CMEaWKsZ2wYA4QaWXILi67y7vG_VgII5L3-_n1ea8CV4WuS-d4jWUI9yAJp2r6iGSWyTJOBDUDdU_jIN4ih4uMOWJn3cx-BRMElOqgBAMY6Y0S9ugXutGJqKDNReqLcXqe2Y9l_R9t2RAQd2jvvRcmrUMW2y55tBBfOA1s3PfhKCZXeJX7dEfAYWeI5Y1tyuAyyv7t6KLagPoErmyDqxeHUfEUuYfUtOW57TTmyxyJXDq4hjpoLkXxl9cO_HxxNVP5FEzWyiCTGTLj271JaLWEM7_IJCWaMm6Ixp06NrhU6ApFAp04WHYbtekbK3RgyX7Q9Ybd8xlDZGWjKK3Pj_cLs-Q3Wx6N2TrQLEqEWVrwiyMqVI-gtkLVbeG_YIA6fAYOkroZnPDgxhNqJsyBrI5OMbDs63sCU5qZhHDY3LkvmoP0WYfUDGAF37ieGYFc5ygdHYGzHOv2r65WGMwnkD499vJKxbr_HHgmlJ8i6KyI19V7O3J1YuorthQnqN8nRFUFRQz0pFBQQiWdVSOl8XwvpalssPS1apGLBAeFTcSRG04_QfSPT6gzOKC9PB2glli1cNQc4DwJvnJC0JSwQ8BnZDObQlrS108J0sc-EGelAkJ58XbgCGRPRYCRIPj0njR7bnXgjuXdCoewyu3GnqwCT5Jsa6vKdlJrzOi8QNv7Zd-ow3iOC_Nl7yy-UTl0KBo2jLYzG3NizUkPgxnRx9K-g5BP3tvWAt4tM17L2fbpke65LzM1Xeg_ml5NVrGNUB9FIe62pXPJsoOjWJANp1WShipgjW8hWZ59k5YQCSR5cwBoxZnxTuKtLBW3OzzcI4i7-5ou6_-d6dxCAEp6et38jaLaoxoUzloR2rHhjScHf8pGlLyToysBHJcCU2fatl_eSb3fgNQI3zDVLpulmKCekbSnhoBRSKLPdF7fm8diHI3kNE87KUAYD4r7tuDa8z35rOWNYMPpvTJ148CH9USPuSKnUl3nbYLNTj9wOT9VLlVS-AjrWo-RyNmG0qn-h6owrxHbaV8VbgmY0PJCVCh1OeAS0E4ANU4IHJuTGc4uDWFTOuqUCOeKOwWqOIxuTX5zXcOmaa9y9TwXo3QU7LqyHxnIYqRybDzHFJV3bTZz_pVY11rpPdDYTFtaizE7VzQyIt5Xm2kM7ht9rLLHcVkNlqmCVqh3KQVnXRY19ECzmnFZ_OKJPWDQ)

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW2ShUKVAvuqsgDOybT-FBRsUXKjUkb0245vPLVeI7wfHvzmrZIpPJpDr-EPNnYAMSYFl1SFJNfx7i12NvOQXZvoKy98gVEBYYOfmRaHx7HTynlWyza6OIAN1itnZ_gXj285QkelMe_nbzKI0MIRiEZ_LZ45GSIChSVxIkq2-9f7_5ezdec1LiDxFIHN8pNnObQvdrVkq0PywmP-SHm988KoHmC8ostgetxwXDzLGFRpbHQK5Q8N81jMHPOgAAIKhIIviDmijGvsuwyXrLo3H0jHKw7I3GGv6ewfJBDEYp9q8UbTNHW2hyGwOHAaCVi2WeTFQuC6c0edyFVAe3HTqFTiz2wCa6Tgh4crlSLWJxjnE39W0nZvjUkmjyVIVk4YS1qZ9FIIy3R-T6pfQMBZB7T5y7CtXDmkb1AAIWZfMmw2OLRoFO3a6Gj-wElKWUYIuQRsSP0_F3wX1dwqNqEH2SO62TpsW4PphsYyERQpwy-6P5XnlJOBBnJh2RB12-KvQY5BZnXYHQFFy4Rp97w7Zps5htS6ckEJIpH65x6QWBjP0jnnE9qkAj3KnkZekrpGRjDM83paFCDcMdK50ehQZuX4Bi0zwoRhKbCbGJyF14JlA1f3nFBqb4T4Mw-Z4PWFe3m0aEkHr4gpxLqChdSkL7zv72bclcM7Cus-pwWU9Jgl2dKwwWBRcdrvXjEE_U08I6OZ7D1PwoOD6JyOTFeR8M6OeiUKBg6BIoJsSYK13uDJdC1DmmQRQWaNkcvRXV8YO4s_I4YMswVlxcGN5ZF7537PVKPlN4bCaEbxBowzktvOA8MUd67nDoNK0EXcV7hUcTYAxY_nMO1dVOiWttg3jyZkrEwAPQTMWhhNPrs9wX4E73xBgmpaczVD0YoFhi60gV2P6TyrsXWac0RqYUTfdkZtu23O7ijJNdcXr3tQoApJb7dK8Gf-TCcGwK6W2-VAedk6toN9pOPAE-p40DDk5nTk_UXKIketQM6SKxFN0XBFa9Yj0xgOMtiYAsd_TMYv-t6_U4szEUknPbaWZgu50GLsz9jzuuAkK2TahflRI2eINCo-8DtBcndLHONSgkklWZpcq8ndSmr6ZK4hMW8A8ve3rehNBuGPiOhKt-5OGtCZpdACbClo0XnNWKWMneglBcnOFOCdnz0OQdfpa0udOr2i9Vt5GR-A1pEk1vISCf6w6PmsxLdPiqfRYVUXbdmdfgtXKI2Uqj0dCIWsHv41R4a6_g0PqqINYxYtp08xZXpNfPLYMSQLw2SDipLKDgF3CAUXitEIGiz_kyI5MGX5UjOQeEDBGOgEl6UAipwbdl31U6UBDrwM7grBLyFZnbbrDVwryLd-DMgsagN3qleVTF9oXQYara0_PP8TwtNxeaBGR1iHwuHaRuY0z7bj489W7cSBGJy2sG75l4qMSHacRTeCNqmqXjbTRjkdC004djW9KM7CU_WrKMEI921oZNYPgVfDen626R7l0oM2U7aUYQEQLCOJIKM0GMJyAFf3-wOjrLHtr8cY7eJZ_laWQPQJm0NmrgVKqo9Vw3l7TR8aJ_1OBZKoMkWi7SOCbO0NB7CG0WcQpY-mrBm5ZwN2hyDAOzxv7xv0uZ2henkLAIy1iLif438XuWbrlMU0nmcyOZ57JaS_xsVZnS-5-9vUccMUxt1Q6BTKJuZpP4KhxkgVEeEd5_llbyrjIj2LlX00NoHtbH4JfTIZUlZzv91_db1zdkraL52a_p7CEWxHaPrUkB2OH6jHdZsGSvm9kR0bkkyVoXaSc-ZJClW5UHswdfBa3ApvELl1x12pQ3WJxKyRjwyQsn1sjdv6zYab1UKUYdTyUlnVmZU4kijVi_GzL-tU0tVWJGgDQGE5w6tvbEiu7__I_qfo8kIeBY0bYnaSn-E4RnjKaA8F7l_VaSITiCukCtr6PLLFdbyZ88Yaje87GceyAPON10g5X1bH2mTn9BregJVCbpPVIUfA85ydycfnMB4lGdFmXujlW87-xd7QLXQaVyXgAOJj8CHD77WYfWnZaL-gqOg700qgh2olLqpWfFqkYonSQ9c4SemEJhn6Wox32KIV5w6HmSlkJaQlUB4Opy4tivijC0pKrEOqNnOmAAJnuvpPqUsY4b5SjEXnknBQX1r_XjqBQVzJzAO_Ebt5-yk_MAdm1EabY45sz6Z8V6PJN3PgIwouLj2MBtRPeBCe1LBBwB9LLDE5544O6RDGg20BIgGVcnsPRHrXBKahmSkaZM9JRUcs7l5DXIoUvjFN7uwpYQ0qgc9yTNvviOGwS7Z5te_xhvIGpRbUkiMt_SD5Yn3dLdtOnXGws5UNFVtmf0PxaTH_8no97wERTnTjnKzbsSUedA9cn1Ne6Nl8DWXuBrOgZXi9fDhfDjwgBRG3jsTPTAUtlbE-euXFPtkrcThKdT-xCb3ewhMmfYLlWGqmEefKJiTV4dxMUegN6f3puSCbXtgVeUYdoQhV_5NRVsfldxQm8n8_taGvWGl4kVyES2kwy5gu55hlv8wm4x613WmATt2mBYUiDWkX_LToICEQM84Pcz1kJI8xZLPVDNNpA1M4NLkXI_WF6EE29S3WgOloTbad2O7PSKV_htxHckbXoGBeAOh5gvVWcFy2V5jlEbxxOM-K9g0uQEv8DKeLYb7gaRN-D_OEP4oC1lFYDu0Ts0HR-FgM8z2i0i7mm4mtFRz5Q-Kdv53WPTJrNgqoNMAIG79-f_P49F3wpEO1w1gfgxnDZBzHX0hJPI2K3OE53hG-eBXJJStuUqDcC2jo5_1LvhxDqVj6kL3hMQRkbN6tFqYqb27r_Qf-iRO-3Xb42RTx8mUmv0p_H7JJfiXMaIY-6Cgwi3epjQv6mFCTsQ&opi=122715837)Learn moreReplayLearn more