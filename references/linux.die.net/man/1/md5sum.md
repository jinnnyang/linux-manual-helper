---
title: "md5sum(1): compute/check MD5 message digest - Linux man page"
source: "https://linux.die.net/man/1/md5sum"
---

# md5sum(1) - Linux man page

## Name

md5sum - compute and check MD5 message digest

## Synopsis

**md5sum** [ *OPTION* ]... [ *FILE* ]...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/14347829330240378846)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CZaaj-8wBatbbO4CgjeYP9tug0A-8j_2ChwHD9Z3kuxX6qYT9-gIQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTfAU_QNGDbXseMfauuKaYECT2EIoaM7BCMx3Asad4iR64tMilUrs-GNeVNUyPipUHk7hv1veVWurTeKNHVB--owc3W0VLqAGgp9x-h-jNlEHOHPiEKNnLXZs0GI31IcAFQv74lvIvyer2GgoIRoqMMufI96nbp2dsNWifqjvXpNCVmgTYBbCv7VN00kE9dG0Vw-gmogOLxv2qlpEK6sV_hftiSh3TsOa0ZZm9Sq0uDdTNuqDL4tbs1eomweV2RDDk115J0Spdj360Ci7dRu1bH02vg5gzI7bXD3MLILPKOXi_ABIGot9nQBYgF682vlVegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj7q77Qn7GUA7EJVqm4zBkGu5iACgGYCwHICwGiDD5iGQoXY29tLmFtb21lZGlhLm11c2NsZW1hdGVqGQoXY29tLmFtb21lZGlhLm1hZG11c2NsZXN4AYgBAZABAaoNAkpQyA0B6g0TCLvJv9CfsZQDFQBQwwYd9i0I-vANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACwhPBAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIlsW_0J-xlAMVAFDDBh32LQj6EAEYASAAEgIGlvD_BwE&num=1&cid=CAQS0gEABaugfUkwAFSlaD7l6_B8xNwLJDvZnXb0vBmL5CAv-C5fLA_pZZrXQ8enX6d76zgFCVVrmmzFqaXpHRGflI-ZjL7GOyUYsKtZuGKRCEKPredIY5VejxXBNnkVYp5sgKTi-npMiuMzgXVN0qwuM15Ys0rcdLxtdi7h1Gd75uP1k87U7C-v_ez41OYKtXGP-XFaRGr0FFY7IV4NBj8h70kNUgjoq2L0JpFn2fjOVv8o50zDQyZaUxX8kVCe88HSzwSz66OiVrbh6klvViJKm9x2HzEYAQ&sig=AOD64_1ibn4G6ta1x8kDnHeiCb1-YFlzTA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D193461081089%26utm_campaign%3D23398704875%26utm_content%3D789819940035%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_240%25D1%2585400_22-10-25%26gad_source%3D5%26gad_campaignid%3D23398704875%26gclid%3DEAIaIQobChMIlsW_0J-xlAMVAFDDBh32LQj6EAEYASAAEgIGlvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXnau9y2WvlIBKhXHpQuGrsepca7atvL3HHg5fRUVpb8Msmj1EwaatoSvy3lNuXwi0ou0gFf-u9Di7JJ9uhIdui3p1RIkWWG_qnzsIgjwvpwAgxmcOrxwFF_0DFjgFywI5svcOz3WV-mHX84p_-91UJOfggRnQMBg2N2Q-wkXZxzUPYpCGOSHRaukdWcYru_gDRQMAjeymRYtFiP7O053D9lvhaj_FYLdAy5dBh7AIbbEM5rFuy9Qow5l6IuhCUrTbRV2by9Fv_C9uuYLOUaL9evU6uW-K1lRAUb_TasaD9U614S7W87tAnbx9cisByiOkKctOy5UxhG7_UODnw1JlYId8XNlD4FpMCiDH1Dg7qi2kKi-TfsrNrcCBhtR0Uhu3xH2pmw4dM4ZUut9Oa1V9wBuNU6RQRWzq-8hrTSxKTS1oyvl43gn05LGO4FqS5ib-CoocfXINNH9Q0CMWWU7pt_rPZW5W7X2jfHVWMpdBBL5og71VLclJPASxjXB5P4hcj2WAoDttJpAAA7P_ZzwNRNk9kIEjOd9Xc-82Vt5DbefgF0k7vb3_cWsSQNbwiHUVjA7zu-_ED79ihd9k4eSlrdrupFb08UW3a3_jVqhW5UkRxnTm3Rb7aTJHxHCW5ndvwTvKhPEe1FQHlTlgegFRKo_uCPM0D50b-CYjvm7dgvPelAQ2rLwtKdJtrxDkGJ_wI93YyxDEXMqBV2V9WmxRfBX5o4WeVwwlIe2Q1nJTpECHb_efru4-tGxuNsIQJCxcjnDjACGPpg8zs82zF6dpACMdbUpcN6h8gbT0Zc_GufVFNbgU1Pdv6Yd1u5STa7TtHZdbPl6RAr28-fVAcU9e8Cgy5v-BnBXGk_4c_ROvTB2rBceqvntBeYqz6Yc0UmGTGt70oxhs6ILdp7UdCQi0-OwxSX20G3BxIqqQHDs8f5qgqXCB6gk0akqI-HkcxeVkrwC1TMOgU2Yq0krWHqZURp78l6379tdP1XLxRILdJwQ37lNmQq6mpF7sfyA2UMBnlgYODsaJMif4I-5PSWVoQn1QzI2mWpe2mkgrUhDPoztsigy3u1LFAug-2cid1XlokXyTNx4VzrhWhiWpi-zMQm2Pb3dPGaoD9HQvfOph8ssh6RVpmqeR1hD4mcCAEz1-Dq1oOmhxAyZBGY15MacbG-p2xAZBGS1LEB4K7X_kHkKPeEzoTHOm3lIINac9gzFSkKiA0L2FDNXx0OMMDiJCLkW9EnY5nnYwvOfyfpvZ9pH_tqJ7HzmyUPypkr6N7CC4NJ-awARzbyfWsd2aw5oDRqlcWm2n6oq6f0EJejbLprVs8k3FmNTFfTi8IRpumQhmA9x2ZuRwEExncuXWYp4DfufnhO8Dy0gGmriRdqbd_P0w-mmNsARXRH8newI3auO8UhCxb2ou3bwN2pttUHMNMFpHU2ecJrmjbivw5YoADjzfzHr-MZQYfrtQuUM7z6dqAxgb3Pt08L9OKQF7Bg7pNShEpyXNtx17gxSmuYdtcvbyUjxw7qytDHsJwnaABGA289-bx6c4lmavWTwh-WWvBKJ6-qEot4-DeyY1bvZQ2rknSqN7ObFTbHJ3uGRIkCCiBfLmiEYwTDrmhekA69NAHyAT-j_VeStC9EvfBKNqAaFbk4vKyl9_-M3ddGjooBwkJnchlFoeUWt0AWuZOFgUhqUDXxj-_42A7aFvo9LvQ_A5mOrWHvFXhzBa7Cjip-KQkYY44fJp0LBFMJvCFO5KISJxsz3d-mROV78ccN2gg-ST8wtvHBdkM1DLxT7bJyGhR80hNiMe0cm5U_TDsyIAbkhS3KG-JtqFgXtXXGOWBe4HFbWqMS7bLoNzgegf9bN3W0LytHOyOm3EsrxkWAjMGv2vYnk7V2CxE2N1ydnKxKqqkdvQdH44UR7g4v5DYuSPu8jIs-XyWs3wk6wqXAMjVTLE0DU84rnWIU0FK3Lb9rgZOKgjq_suVT06HMHeIuzh6V3Q44-aT0c8TAZe2wQ6BG6bpgXbp57FpPpoYXaaXvKXoRI5GhyO5m5XgodSda76nbgsOCXp5ypS6NP4DyzZzMHMojP-BEaZU0l2zoTUliSCkUyZGq1BWaBC5WhN2yM9XQ58vcw9uWJM49zwva-szbXh6MF17q_7y2LNeLZUgnzQtFeg5Q59QlOfKS0QfFH4QAhrxaqhBkPhYmQZqMbwAvXmUDBNJab00EoEnYujHs27jQ_IRA3jbraqqata6Y-yeeyg6AnGn_pugsqMYnZwALdq1ghLmxjqkrlA8mQs2uGx9jxBBqI8CFT-XA0EJMt8DHSKkrOB4jSL52q83-hTfPC1cYabPIHJQlGDqo0XjSsHMOQuUwwrswNiZ6IfEVc9UlzVH5RwDvK_dBlyZW0Xw_IttP_DWxRSB4Dzpp0X24TKToj6qylXkB_6GBYyUFPhLIoZo8kJXOU1ym-21DOGPfzWJkUDpI9hXeyOTHW2Bmzw0gJ7eMPVVJDh9GRLMyJlD5c9kaA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRz27C8VOyIqXjFvxPhcCkPfQoSopbIu53Dg0kzso2OK9i5X32cc7qAostQe89MEOqbWcNzNPN7UEd5cxy2VcWRAxDBEA)

Print or check MD5 (128-bit) checksums. With no FILE, or when FILE is -, read standard input.

**-b** , **--binary**
: read in binary mode

**-c** , **--check**
: read MD5 sums from the FILEs and check them

**-t** , **--text**
: read in text mode (default)

Note: There is no difference between binary and text mode option on GNU system.

### The following three options are useful only when verifying checksums:

**--quiet**
: don't print OK for each successfully verified file

**--status**
: don't output anything, status code shows success

**-w** , **--warn**
: warn about improperly formatted checksum lines

**--help**
: display this help and exit

**--version**
: output version information and exit

The sums are computed as described in RFC 1321. When checking, the input should be a former output of this program. The default mode is to print a line with checksum, a character indicating type ('*' for binary, ' ' for text), and name for each FILE.

## Author

Written by Ulrich Drepper, Scott Miller, and David Madore.

## Reporting Bugs

Report md5sum bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report md5sum translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **md5sum** is maintained as a Texinfo manual. If the **info** and **md5sum** programs are properly installed at your site, the command

**info coreutils aqmd5sum invocationaq**

should give you access to the complete manual.

## Referenced By

**[cksfv](https://linux.die.net/man/1/cksfv)** (1), **[fdupes](https://linux.die.net/man/1/fdupes)** (1), **[jigdo-file](https://linux.die.net/man/1/jigdo-file)** (1), **[mcookie](https://linux.die.net/man/1/mcookie)** (1), **[mkxauth](https://linux.die.net/man/1/mkxauth)** (1), **[monit](https://linux.die.net/man/1/monit)** (1), **[mtree](https://linux.die.net/man/8/mtree)** (8), **[openvas-nvt-sync](https://linux.die.net/man/8/openvas-nvt-sync)** (8), **[openvpn](https://linux.die.net/man/8/openvpn)** (8), **[prelink](https://linux.die.net/man/8/prelink)** (8), **[xorriso](https://linux.die.net/man/1/xorriso)** (1), **[xorrisofs](https://linux.die.net/man/1/xorrisofs)** (1)