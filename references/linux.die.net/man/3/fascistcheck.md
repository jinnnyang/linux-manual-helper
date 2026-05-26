---
title: fascistcheck(3) - Linux man page
source: "https://linux.die.net/man/3/fascistcheck"
---

# fascistcheck(3) - Linux man page

## Name

FascistCheck - a pro-active password checker library

## Synopsis

**#include <crack.h>**

**static char const CRACKLIB_DICTPATH[] = ...;**

**extern char const ***  
**FascistCheck(char const passwd[], char const dictpath[]);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C6tWceWkCaqC5GI7zs8IP99SqsAOC4viDhwHC6u3S7xShpvjz0B0QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTmAU_QPVYJ9ILyzai1lF4PNHpiXvbA4fV_KZlYThtUK65846JE9nyx5CQt4yBkLnxP1gQ9SEnN-u23ZQfgkMDL0zF8yO7XH_HbdBc8an0jnCalxTb6IEypD1wI2Ye96hDnM6tlU4GtHAO4EQH0Jve_MJy_Om0AFWriUFXroJuR5WYOlJTxsC18Swhfg5_1g1lEUCoHiW2OKN7COCa6VvM1LYQ5S83gZdsccZRe8CEyHszv7SgZfL0vq_5ZMEasOF9EgBHOxLT0iKhISoxgvKRSup8mtRbXfejB5A9jJw8TiHDQdIQYTOtowAT7t_qr2QWIBdit5_9WoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY1cOh77SylAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIv96i77SylAMVjvlMAh13qgo28A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAGDd7kASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI4Nmi77SylAMVjvlMAh13qgo2EAEYASAAEgL0wvD_BwE&num=1&cid=CAQS0QEABaugfW6ANueTydaJrKqMgILlS9-mpUfSfQU5_qOaVjkRCz7uGSzhRddTH3y_fXmNYci3LVlnxksMMtv4QdrJlja_BewtcFYE_cNuKf6eO4zMoH_SG4TKhXgHn3k2bMW_ojDQGlv717JmJRD2KvcVSYduz97EHS__i0G-Gu9uHnEoH15-AgrirPKZS_AuF6mH4xJc0vm6zcAA54TOeWHrNAMMt25YdhWXXUnwao-vJcLVpt8Rd7JRcf6nW3CVOmQhkBswftemBz_4IKICFiGZKxgB&sig=AOD64_2M_ckoLFgUz243Lbs3Ip9VhtV2tA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195781630971%26utm_campaign%3D23353480920%26utm_content%3D799220720767%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23353480920%26gclid%3DEAIaIQobChMI4Nmi77SylAMVjvlMAh13qgo2EAEYASAAEgL0wvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVDngzmaaQ9VCywHBU24F0di_zoITNwolhH6WGKryQxPkceVQYbY2trX2gyg6MPdxM31JgBMXj9MWRc3asrQZtDbrAvVOcguCPvzs7fQWRBT7Y10cTxp8OZitaUFzjrdq3uEIPhGYQXmYsB9fPDqipYxsDv_KwYcx9lXh9nbuGvUyj7Y2lcS6hFIo2DtZqX2kYhAjc7QYtpUVc3nJKwZ_ILCVsdCDHMsFhLtjZpoY9gJZCzorkciyQ0nFMr51mlEG4Qgmlgw5mbiquASL8bIlO41_vJh87HOGXmSa2NKnLZlMiMk9rXA0PHTr3S6bcx5LwNYHl0JVIanm0FUr4A35klUGo6wHWTway5Q5Ve4YymNx5PO9TpAe69MzwhK1UkG3FBm0zatd1bdydpE2gDFpwaapMQSa2wYPrGpmpyefBFCqioI5kBEypRNwhXNJ1vLPXrO1qWYj4WzirkGGHSk0AE7an3WgVZ5L4v2xHz-j3SHRqcJznxIEibkeWXbMHM-YG0Kqnk9SO57K9hZgxQggfIOk-3tRnYY3BD2rmKjwV-rrocCts4In4Sh2S4BfrK24t7NaMNcV4TjDRfTjCEatMC0YmSLtk8eZla-vOgrG3yX5MLguhrJ-RPzkRbcuyrKTmqwxrX2q7VL3bnwH4IzwMweLWKWeFZjX2nYg9Vo2kCjhBDbBzS8oUh88YU16B0OIzxxoErQnFue4dPd4nEj-20xtrNcX3AUIu8iqw3cGFB-aP1Saf8bVP1lU0dMs44emU0Ad1tXC2woOPPnJ6mkqM8QpQ1abLalfm6p3STReSeIZdcAd2qXaJKhX0IZBFbzwYJFC5y-2VgWEYVXQyRxit9m_LxvXM8TqtCewce77LEeeqd828m990xGxVfJA_AEx909ixt-npM9sTQzbWfquHcI1p-Fke9qQOcIVbbwVi8P3uxlhp2oSPtALs3SjKX-XGbb3CLnkjb193KuNoZnbUqP22Ka5rV8viu-ZmSrjLAsLqdM-88cJShq-hTnJvfoGxQybkfD4F_fCJ8E-n5oia_ChxNA-c2JMPh3jii7f0G04VRwedsOAYd1isvCJ3LMzw10NSdhwfzseYSwiJYcZ0sL1KzKbaT0k9GvFxa9JEV7d29RR-DC3r_fftW9rkCsXojU4JzJYHo5XVaDA-MvI9fox8weMyhFL5tXtkVVfKZkqruJ9dXLJ9mVgSmteqaSxaFWnkivLaS1RERPitEFR0RBAhR1Qt6-6O5-7p0vjZiI2qwysDGU17tZ3M6uJhdtd0aJBHoF_x5a-yPt_KbXUQz5IGiv_wPtrmzG36zltbHTTCUdJHjSe4WsG5raVqQ0A5dojWjHq9D00kGTWoT7uPTuHhVKUYStrnxe3GBzha8sKww5IaKnpFAatzyEhJfcVvl-VETyqv0Xz9JR3wPnnsHpUx1XbqU2tD52EigVvLWuKqdvg3mUUz2HxFR5nl4PwLcDH7AF-vMgGFE4WqBbZpXIHf7KnyuGLQRaRSYNxzZKRewbgE9fppuk0s8MerO-ChKIFaN6aJa8Rben0njcP7gedIJGFMSD67SMhvuvB31u14wEfX5j8oLZrm-S_41EUyK03K1pbBo2rMOxwcpILIcLZBUrGyphNWB7iCPNP5JKt7DV257z2dIyD6XDsYsTL94joxk0sJNwEIT6RVse7-AocOdga-v7v3_2JRuusNgSvsNAJG69F_wiF_bb4_jJeUOEj0TLJHr_-SPcwB9i0hJjoHxKwxzOlQFsyRaW6_1m-y3yQdTWQQUJh6UPWg5OLL_NW8r3i5JT0jdCciCDdrOVvwm03jJY_KCSefpcbREJKWv-y1npwfqTkMbnI-I4Kgh9Tr4LleMMcfpBn42f52FUQqdYPjJCg7C9aP8towTwHokh8IIp_xf7hDD8LHCoFNCykzI0VL41u6dacaMeVqdmbi1X_zD8y15O87d_ULqRCCUljSIP7sXdFtbrFD0eXFPY1GNJrxQ_IRngE6_HAv5emLNdMZZ9xu1S-RJ9DD_5f-R3rWmVfsAmlBVpx7kM_S2SaP6ZHiuUb1i-rtOfOhKq41qsKF5uR0b8508HTqosE2iOL6GlorE_AT8dhFep3iW6hbMjxutpqVueckabX9dJpPT7ovukwkel1K4ITQfV5U7Xyc_a1eUhGIsD_pQ1cFzki1zUjMtQoaxwnue_fHlXL55Xs3dQKmXG6TKMOKUlBGRk9i2_sJUyQlGfQjse9QjoFDzRUtUYQbDe1Lraywuofmt2sYXR8G34mGlRvAjdUjSq7GqkrEa-697-zNJo8P5P8n6yV4cZRWFBsDmf50_66Vb3V_saLubn2AIiQwx9-265tfxmwZUsl27zZSMnPw0WWOTrkELeei7hSqaZZl1NfasXgsaLrE&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSykPw-hLTO2y2qGzmIotfjGpA2McTUSw_JRBnytgeIGYHsz0d-xT-4LBNHH5gmBW9jN7DUPJ5CNRMfe8_kuRGeN3mtcQ) cracklib is a library containing the **FascistCheck** C function which may be used in a "passwd" like program. The idea is simple: try to prevent users from choosing passwords that could be guessed by "crack" by filtering them out, at source. cracklib is an offshoot of the the version 5 of the "crack" software and contains a considerable number of ideas nicked from the new software.

The first formal argument **password** is the potential password. The second formal argument **dictpath** is the full path name + filename prefix of the cracklib dictionary database. **FascistCheck** returns the NULL pointer for a good password, or a pointer to a diagnostic string if it is a weak password.

The database is in a binary format generated by the utilities ***crack_mkdict** (8)* and ***crack_packer** (8)* . On a Debian system the database is located in the directory defined by the static constant **CRACKLIB_DICTPATH** and is set to /var/cache/cracklib/cracklib_dict. None of the subroutines in the cracklib libraries have this location hard-coded into their implementations. It is generated daily with the program /etc/cron.daily/cracklib.

## Files

*/var/cache/cracklib/cracklib_dict.[hwm|pwd|pwi]*
: cracklib dictionary database files used by utilities.

*/etc/cron.daily/cracklib*
: cracklib daily cron program to rebuild the cracklib dictionary database.

*/etc/cracklib/cracklib.conf*
: cracklib configuration file used by the cracklib daily cron program to rebuild the cracklib dictionary database.

*/usr/sbin/crack_mkdict*
: cracklib shell script to create initial list of words for dictionary database.

*/usr/share/doc/cracklib2-dev/examples*
: Example ***cc** (1)* source files that show how **FascistCheck** is used.

## See Also

***crack_teststr** (8)* , ***crack_mkdict** (8)* , ***update-cracklib** (8)*  
/usr/share/doc/cracklib2-dev/examples  
/usr/share/doc/cracklib2/cracklib2.html  
/usr/share/doc/cracklib2-dev/cracklib2-dev.html

## Author

**cracklib2** is written by Alec Muffett <[alecm@crypto.dircon.co.uk](mailto:alecm@crypto.dircon.co.uk)>. Manual added by Jean Pierre LeJacq <[jplejacq@quoininc.com](mailto:jplejacq@quoininc.com)>.

## Referenced By

**[cracklib-check](https://linux.die.net/man/8/cracklib-check)** (8), **[cracklib-format](https://linux.die.net/man/8/cracklib-format)** (8)