---
title: "xstar(1): X11 animated n-body solver - Linux man page"
source: "https://linux.die.net/man/1/xstar"
---

# xstar(1) - Linux man page

## Name

XStar Version 2.2 - X11 animated n-body solver

## Synopsis

**xstar [-hrRMv] [-b** *stars]* **[-g** *geometry]* **[-d** *host:display]* **[-t** *timeout]* **[-D** *delay]* **[-B** *buf_factor]* **[-c** *star_color]* **[-C** *bg_color]* **[-a** *float]* **[-m** *[taylor3|rk4|gpemce8|ab7|am7]]* **[-l** *float]* **[-T** *num_pts]*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C4oWsNF4CavfOLdHms8IPvp-mKNSB-YOHAfje8tHmFaGm-PPQHRABIIeJ9QFgiYvEhPQToAHss_LAAcgBAqgDAcgDyQSqBOIBT9AjAYCUe9IJtJ5czNroh92jOc1fos_9d6T7Fe9LMtdsnWxtXULHmSU9toCsyTex9BPJvcDqZSwITkVUR3SexuIGFFZ3lteTkRyFaecVYoCohj606OdY1lVwr7pNeqfcDldxE7ry4TOdd340LXIRLFVbsdTaraNBiVj3jip7zZa8l9odNxythmJpmr9Hzt8Qe83X5oALw1JQYjTDyAhvbodAHkFd3NZbR_YUbuzJR_RZwenWzYkR5s98olwRi7fPYNwymIf90fTuVSILwT4z0tY07DvSArb0EQ_8LKe8AsphQsAEnLaGpdYFiAWW4t3mV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB5TksQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-k4I-qspQDsQlWqbjMGQa7mIAKAZgLAcgLAaIMCyoGCgSW4rECkAEBqg0CSlDIDQHqDRMI4r3hj6qylAMVUfNMAh2-jwkF8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAHB380ASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI97jhj6qylAMVUfNMAh2-jwkFEAEYASAAEgIyqPD_BwE&num=1&cid=CAQSiAIABaugfTPiQXkVf6LnaGrUZ9q1hO022RPhNSseB7XxTp7r74_-N74l0l3c3OS5KFgJawlTDMVPrCLok9u6_tyoKJpXiaWyREUDwNNRmhm66ojrps_MNffzisj7Q36ck_zxSVF8T5spwLO52Fjsyja4qpQL5BTqzzAfFbfOxWhTtRcPsmljqOoSEENVERmFCPgSLJLHNYM5r0RAYEgAlY4Xu4e9iafOsjcgGgYy591GaZEBcv4jJz5ph_M2iK1kBqQl6LOtiTvMvsfywcNsFQEo_2-Usnouz0iUJ63LdMWDQjUOUMPODNwrZyjdzUBUdgy2qX8R5gHRDVWbi71zVklABWagwWqh3yEYAQ&sig=AOD64_2pF82N1wYU3BlB1OzTpu5DRLGcVA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D194961840924%26utm_campaign%3D23569330454%26utm_content%3D797539799758%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv()_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23569330454%26gclid%3DEAIaIQobChMI97jhj6qylAMVUfNMAh2-jwkFEAEYASAAEgIyqPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXwRBN5QkZVvm0kwdCYi7vozKiKp0-0PEddMIr6ztc0i4-wxORonY-KtCCsRTm4aiP8rMgxNiHup_IYKeS0bLYyr2bpu4b18qZclk3j0m4ruMbnH-U1Za7ubxX_TVY2bYiDychiflHg5Jdhlaa8mzaQH-37VTgOhIirgyskVwvIwPsjPof6hhgaS8OPmMfNN3u1TevYxfKtTqJI205mT4IWoqu_rG8d13se73d68Qz9sG8IdAVxrsudd61MvO5s0ZdUhLcmeRVaNcYsgMA_B6yXnFUqvdoZprRU8wMhe67jzCAdftZrp4urKqukV78LLjxSbUjm7w22nN-me-lhwkZ04p31D5bWldm9BjS3HWpNUiIihJrIL3caatOazH5fNFTFBEjsegzzpYcvtHQ6w38aS8G1CIl6sf-0vdkKlzMIl5oW5sgiOk3e0L0dC5Tls_ZDRrU_5-3yvKETaUXLOQwMhM4FBqi2LHHN5Cf9AmW1FWOGnVu5uncyQBMKaysqs8V5uGJTPnFQH7SA5Q0iKk3qBBHxlbUgJhm--8_IfHEL4uPCean4ujGoZugPjglww1zQp6nvY57tZ-TZkis-mLsbxU1yEzjpPgZDOH5C-4yH6DUpM8_onu4NBleDjjzSDfIhCVxOz8q_23Mn8DhrCotCRvTMB0zZerjSoIl3nMfWHwewBte7JKEnPPQZruI8oN3qRVExCY6ycsElGGPG8Usjq52kuljJVdumXzs96GDpLzbFhEOIMFvnUCE66z0tXp0YPY5ShvUZrHg-3yRtbW-9pJUKFto-Qe28-VapVRQRRv4llkDoD-Mdb5tr8zJYoZVJPDA28TmmzsgdEOIK0BOM-sPcOpbyJfgtHZ1d5DDEzZKnrfkTv9F8nOiu8UzbbIl3fT2psP3vM8fXJZfMHQOscwR6gHA1qdB0MVWjYdkadHWFGMfbTjft9NBkbJDisVBcQJ7TNyQ1NkvuDUg3tUuM_rY8OojOfR4C1VybeEhRKNN640Nrg-dvixMkE_cLywm_b6lyHUQqm8KHlA9mmOp5SBMSpHZC_NzScJOitKb1n3ccc6WapHcqabjTg6hbxFVxDPIE--7EQKvnCo0df8NU5P4C_kvy3eLqIGsyWqrLy46zVe4m7TFqqjlqXvCa5RloO3OnxEQFFU3XGAHwq6xeSCZdg8B4wE99ApZ5nMATK8b25wYGI0pNXKkSOYOCHHrkJlLZ2WCJYkxLsViFMwSgUA9E2oFSqURcCdG9Lqj4JxtwvdcYQlw-tVDRCset_XdYvHORjGfQX_YREBsbQ_O6RTtnqT1ikPoCFieGl5vt7uIt6R371Dzju5Uhqo-uOX6WsB2KeLzzoWOrZRdTYYnJ38xwkIs30C11g2Zal-wy_hIXJuUO9FQulNoNPz68BzOwEUpR5t-3ufpWZVtMSuP7CWkDOlrCT8rGAGndyF-icnWofH7I-GddIoM7PieeAY2In4hoSYSW88vH_riOwLDfQy5K7wIPvFioKvjYR93TG4rciZ4H5ydV_G22jFud38I5ZhXNUD_rfVvkUh6iWwQ3_LQi10hncgwnkjhIK8XOc6k4SnKvSEq8570NNbczYaOf2v2t1zYn21EW17c-sDDaC10aXkQT2AMM1v5b_2vvPNYv4ylGlrHirvPhFFqeAdH6kCqEDM_rUbhPZ3e_d94kz4HjkmgQvl6hAYEJuDuu3kxNlEsRvBSNkyiU-09Mww1MNMl3dedhhnzMs6klRi84HDKlJ6Uk2X9ETfXIUP1VlWZL2Taod7oGbsAi3SaPLyBYRVRZD2IX7RQP0i_-AEfBxV6dETYMYmfVVeZZacgQs_iAmfEHSnxBp9XQ1bj85GzdL1ENhm-RZqyhItlLvODNKCocjsw2l-f96DuRwm6DdiLaS6U0IPZUhp-hAdvh5NyfW2ML3UyElO-TEDU4wWcATyOL63cWjJwW4xnYAgvy1dGPtYMITNDzVEFDU6QNcTN3QlI20OsH4gfLTz-BebZQV4FPmWB7Naa2nerEcwlWRSkW3CeFiKwvkOZpoQgeHuvbBA1pdHK-t4Yqmt9gx_dOp2g7Hh4ChFpkX0gGvmA_gWgkz5XNGOIquN2VC6qYF5cFuGGfAdQq32MsTVAcTloxmzoKH-VojqPaKweln5pS--jHK78ZhKymCBJ4UQy8nBuv8WD32pHthvzDiaIn0UkwM5LAkE0K44Y--9TPKUalPfnHCloVNPlIZp1MYfrt2I8fQLEH5ZlhAMu1p81uIA-QQ9qRxvoATzBtYd35stAYA66Lf2m9BcScjqLsO2drmYiFVXCwvLCJyBbECg35Zb1xK0aplaJdiwfTqDnqLmpAzHYWUK-88ZAkqqHb98D9mGF2BdpmFRE6TIJ5HXvPRdx9uAWKzeqzqMTXksB6yGSY6b8f0q8v388FSZL8MVKah1to1jfeB0y7Lv3b6gxOBvsMhjDiMFdIrYCfPOpJDTVvzEO9WX6dz6EyVN5TgxO-TqSmC11VaK8aMXsYn3RrIOwf8nBtIVLIL7uY4JPTJJt5OzePXbfQo3NPjXCGHgoWZcwdWutFGy3hK3MD2XQe0EvIlVf9mLNTPyL9y3ASaO1GLxqVbs_tToPODfNkjlNfyxtYhZoGl4Eot1-mEgmF20R-ki3xzLLpRqxeXK99WsYnpyppi13N6sMJxfbemqeNYeMH_ZQmYEe4ztnF7GUiSpcsCtVndTVg5H0nXOUsRjNyLR_hnxwgcyINYHotye1Hy6EyThysgvuql6vIyZIK2STttVltjzROx1WEVR-0Clw5XrFeJTNR48qDD9a6MB7-g_XHIMlEejl3jRTQJFhugT_aVt3-PEZBd6xWnZrbtOznHEuEiMNIVIe8ZyFiHrzTd-ff&opi=122715837)

*XStar* is an X11 client that ''solves'' the n-body problem, and displays the results on the screen. It starts by putting a bunch of stars on the screen, and then it lets the inter-body gravitational forces move the stars around. The result is a lot of neat wandering paths, as the stars interact and collide. Try using the display mode options (-c, -C, -R, or -M) to make things more colorful.

## Options

*XStar* has the following options:

**-h**

Display the usage message and exit.
**-b** *stars*
: Select the number of stars to initially have in the star system. The default is 15 stars, the minimum is 2 and the maximum is 249.

**-r**

Use root window.
**-g** *[=][<width>x<height>][{+-}<xoffset>{+-}<yoffset>]*
: Selects the initial window size and location. If the -r option is also selected, then the offset is used to move the "center of the star system" around. That is, you can use the -g option to move the interesting stuff to a free spot of your screen.

**-d** *host:display*
: As in -d spacsun:0.0 or -d unix:0.0.

**-t** *timeout*
: Use XStar as your screen saver with the given no-activity timeout value (in seconds).

**-D** *delay*
: Periodically wait for 'delay' milliseconds to keep from using 100% of the CPU. The default is 0 ms. This doesn't always work incredibly well to reduce the CPU usage because most Unix schedulers notice that XStar is not using as much CPU as it could and they increases XStar's priority. On the other hand, it does make the display rate vary less as collisions decrease the number of stars.

**-c** *star_color*
: Select the color of the stars. The default is White. Turns of the implicit -R option.

**-C** *bg_color*
: Select the color of the background. The default is Black. Turns of the implicit -R option.

**-R**

Rotate the star colors through the Rainbow. This is the default unless the -c or -C options are used. Very pretty, but uses up 48 color slots. This causes each star track to change colors as time passes, but at any given time, all stars have the same color. Also available with the 'r' runtime command.

**-M**

Assign multiple star colors. Also uses up 48 color slots. At any given time, each star has a unique color (unless there are too many stars to do this). This makes it much easier to see where a star has been. Also available with the 'm' runtime command.
**-a** *value*
: Adjusts the accuracy of the position calculations by a factor of ''value''. The larger the value, the more accurately XStar simulates the real world but the slower it runs. The value can be any floating point number greater than zero. The default value is 1.0. Any value greater than zero is valid, with values below 1 decreasing the accuracy and values above one increasing it.

**-m** *taylor3|rk4|gpemce8|ab7|am7*
: Selects the method to use for updating the star locations and velocities. The default method is ab7.
: **taylor3**

Use a taylor series expansion to get an order 2 method, but then uses previous acceleration values to extend it to a 3rd order method. This method is the fastest method and for accuracies below .8 (-a .8), it is also the most accurate.

: 
  **rk4**
  
  Use the Runge-Kutta method of 4th order. It is over 4 times as slow as taylor3, but it is not 4 times as accurate. It is used internally to initialize the taylor3, am7 and ab7 methods.
: **gpemce8**

Use an 8th order Gragg's polynomial extrapolation method with modifications for conservation of energy to make it a discrete mechanics method. This is by far the most accurate method, and when it's accuracy breaks down, the resulting star system preserves the constants of motion, that is, it conserves the energy of the system, the center of gravity, the linear and angular momentum, etc. It is also by far the slowest method and probably not useful except on a very fast machine or when you are using it as a benchmark to compare other methods.

: 
  **ab7**
  
  Use a 7th order Adam-Bashford method. This is the default and for accuracies in the range of .8 to 4, it is the most efficient method. It is slightly slower than the taylor3 method, especially when there are only a few stars.
  
  **am7**
  
  Use a 7th order Adam-Moulton predictor-corrector method. It is about twice as expensive as ab7, and not a whole lot more accurate.

**-l** *float*
: The minimum distance between stars before they collide. The default is one pixel. This value should be increased when decreasing the accuracy. You can also decrease the collision distance to be less than one pixel if you greatly increase the accuracy, but results can be confusing since entire loops could be contained within a single pixel. If this value is set too small for the current accuracy, then the star system will star displaying strange behaviors.

**-T** *num_pts*
: The number of points to display as star trails. The default is 16384 points, the minimum is 512 and the maximum is 24575. If you use a value less than the minimum, then no points will be remembered. Instead, the star trails will not erase themselves and the screen will be periodically cleared. Using the -T 0 option will greatly reduce the memory requirements of XStar.

**-B** *buf_factor*
: This changes the amount of buffering to be done with the X server. The default is 1.0, but any number greater than zero can be used to increase or decrease the buffering. If the stars appear to move in a jerky fashion, then you should decrease the buffering to a value between 0 and 1. If there is too much server/network load being generated by XStar, then increase the buffering factor.

**-v**

Display verbose internal debugging information. Several -v options

will make XStar more verbose.

## Run Time Commands

When XStar is running, it will accept a few commands from the keyboard. They are:

**d**

Add an immobile collapsar/gravity well.

**e**

Erase the star trails.

**n**

Reinitialize the star system with a new set of stars.

**+**

Add a star to the current star system. All future star systems will also have an additional star.

**-**

Delete a star from the current star system. XStar will try to delete the "least interesting" star. Often the deleted star will be off the screen. All future star systems will also have one less star.

**m**

Toggle to ''multiple color mode'', where each star has its own color.

**r**

Toggle to ''Rainbow mode'', where the stars will change color with time.

**p**

Pause the updating of the screen. Actually, XStar will continue to update the screen, but there will be a 3 second delay between updates. This is useful if XStar is using up too much CPU and you want to stop it for a short period of time.
Press p again to return to full speed.
**q**

Quit running XStar.

## Helpful Hints

If you find the system running too quickly, you can do any of the following things:

**1)**

Use the -D option to add a delay between updates. This also keeps XStar from using 100% of the CPU.

**2)**

Use the -a option to increase the accuracy of the system.

**3)**

Use the -b option to add additional stars. Doubling the number of stars will make XStar run about 4 times as slow.

**4)**

If you have increased the accuracy, you can then also slightly decrease the collision distance with the -l option. Don't over do it though, or you will start seeing strange things happen.

**5)**

Use the -m option to select a more accurate, but less efficient method such as rk4 or gpemce8.
If you find the system running too slowly, you can do any of the following things:
**1)**

Use the -b option to decrease the number of stars.

**2)**

Use the -a option to decrease the accuracy of the system. You probably will want to change the collision distance a little bit also by using the -l option.

**3)**

Use the -m option to select a less accurate, but faster method namely taylor3. If you decrease the accuracy below .8, taylor3 will be more accurate than ab7.

**4)**

Buy a faster computer, get a better optimizer for your compiler, or implement a faster method of calculating the star locations.
If you find the that XStar is using too much memory, you can do any of the following:
**1)**

Use the -T 0 option to eliminate the star trails. (Saves about 200k.)

**2)**

Do not use rainbow mode or multi-color mode. (Saves a little bit)

**3)**

Recompile XStar to use a smaller value for HASH_TABLE_BITS.

## Author

XStar's author is Wayne Schlitt, [wayne@midwestcs.com](mailto:wayne@midwestcs.com)

All comments, bug reports, bug fixes, enhancements, etc are welcome. Send them to me at [wayne@midwestcs.com](mailto:wayne@midwestcs.com).

This program started out as a heavily modified version of XGrav, which was written by David Flater ([dave@case50.ncsl.nist.gov](mailto:dave@case50.ncsl.nist.gov)) and posted to alt.sources on 1/21/95. I liked the program enough that I was really interested in it, but I didn't like it enough to leave it alone. The idea was Dave's, but I think that very little of his code is left. There is probably more code left from XSwarm, which Dave used to implement the X port of his n-body problem solving code. Xswarm's author is Jeff Butterworth ([butterwo@cs.unc.edu](mailto:butterwo@cs.unc.edu)).

Like XGrav, any claim to this program that I have (which isn't much) is under the GNU General Public License. Have fun with it.

Documentation converted to ''man'' format by Jeff Mogul ([mogul@wrl.dec.com](mailto:mogul@wrl.dec.com)), who also added the -m option.