---
title: "sigblock(2): change signal mask - Linux man page"
source: "https://linux.die.net/man/2/sigblock"
---

# sigblock(2) - Linux man page

## Name

sigblock, siggetmask, sigsetmask, sigmask - manipulate the signal mask

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigblock(int** *mask* **);**

**int siggetmask(void);**

**int sigsetmask(int** *mask* **);**

**int sigmask(int** *signum* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-Arqm2zhjePziIGOfN713H9hetGrKB7gq7VvIBkFXXgDN5MPrjpq-FJtRwvHQ5VoAAstF8-dyM6A5dAmQroFWStqIf3M4FV2fpUxStyvRYs7X96VYE)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstdmUV1JFvFiA54HghzSWQDXq3Yrhvt7tboBJ4Yr8EqPLjNscRm9Cuasz-wphUIvwAtx5TFhdMOI1yuin8D8oqpT8ZdqWbsflwrh-pcJSFq6QrgozQHAIhMhv-92GrwnN5pacEQPvI9fvQokQSmpyRiD4Kdcs3hCAUyBkprlKTrHeW2zN95pv3gB1qb2nFpQf2gw6LE9g8lL-lXb9PzsbAomLaowAniySJmkCdTqtoNu9aspdWVX2spbteJxkHp-TBCf0qmgjuk3UDqAZEARrKxpoUl49KUvO3Q8Nrb7wc4EY3k1GHVRGhdrF3FJitjnKyK3BXUI1Gffd8UyPDS7zm5g2ZAjil90iNQJvtbnUzhA7y-TkBlAjgfpDuvwUOc42NZ3vmDGMHfW34gudG9iU0UEg7hPoL-CW43jqd3AN7wN3_IvHW2sbWX2ErOSjQ6ZmhkKLs8Wd8m2ZskQVIIA84KeUjrlk1Ad9OKJt_T2DFzUWooaxrKelqPRwOAOD1aHYVELuffHaIak-JgC92CeKlNmTryxsgr9S9ZDQZu2v6P_EO00GVDBT5mRSr2Re1kAlozMmBWdxvwTgltqs7pwfYKdjt86d0Yw0MRuh1o8oQlFtZaNYVBjaaTm54DIfNKkR7w3FvFTnalVb4Ms_MTuKeUZEjymXW9fXIhHd92p8H9HlPvRcQQq3cWIW87Xbceic62WJ1YDNJQpAgK53q66-itze7opNOXEqL7EnvgY7vprFqv3SqMOVtScA9Sgou8SFzX0zgJ7Utl-RGT_0iOHna0-jtxLiuN2VrxcLTYP5phB-16NiVe4gflF9wP0MdLn_N6lNadPwUNc23wypON8VO757uCbuKexDA2ThWjk9ysz2urmmma8CqnFdvyef6XGyP4mqX0R2nxJEmTjQ8E2K4kds0HtiOYkC95k94nYv0KdnsozXjB_vW5TbZfKluvtj6yCX34j1K-id0Q7z3L_l6WeRxvu--wUn5FterkX_hM5nuh7oPtVDz_Jc1oZ4QnZn6JAikrni159RV-hlsTMiRYhEgz4yeztiL3y3PGMhKgJ8tWtPv8MkFF60HTQwkWA4sSOtpIVkQOA0kmr__gHuxhb4R5EHK1M3rfeD1DCn0IEgE_ArgZqVQkIEkZtztAT_MarZ9aSjixJBZoBivoCvAjeQoezbTcwZZUuIOhTS1ImESU9CppTvLRkBzp6VYP-KY5mgFnLjXcHvGe-lQV4AyxNZFMqPAJk_L_5TJyzLQbnC5KH1j-RuUTQuZzkGOwSH4fCH4wBt4wzskU-1DWKv8jfb32xckLtjUZ9_kPn6hOY-7b50TOUJvurmXD8VmDutWuwNDB34WG9j-9fwL6_9EuumvU_xmqlDs_OHtZA-QwBGJQ2yABwFAlfxECPvECXr8sLxlLPlEljYaPiMWbXha0mHWjSKPpo2CE3N2YHUdtFBDs_KpFJIk8RcnRXmPivRMYMp09wDCdBLlm9iB283IaEYm4MKJwWqdBCmXADFx0DVxunFOTni68rIa3jyBN7ludfwtnYX84EwLyzkVbpnllltqXXEG5FIDU7eNbk6FkL1iLYuPS67VEvNpob_cEMlf8cjc4QdwaD_SVjA2WCKVku1AY&sai=AMfl-YQ9KeKJ5x6B4-K5xsQlmxX_o-4-T_LzrCmNnd3PUP3AfnDn6c88jCDg7Ir1axDc421RrBfyCqgF7kNJ0cGMGSJ8CTKxD8IU-9JpHOaU1tRuxPRQBcjtodgsqtlpk1g3u_s4X0n2_zpJPK87nHQaj1Cx51F7vITx6L9n2p6mgvhVWgnsmYhl6MLpAnxgEoL_0mCB1gNbZSiKcSxUGBt3DzEgd4XpbILXrajpd9LB5NjpUw258yFpJoIgjzc1Eqhl30bWkmh21qHkF8V82006uj8CUVGHOzBYFsJh6U4xEb-zghDIVpB9_-SkrjDnRjmjPzKt6pm4-30BZGsQvdxSkwcBXI761j7Yz3yNr9d4zKikl_1NRelXc_4hAxEl6sRxMojZ-aGMyljxBcgkYvb3xOIWYWkaWkUCVIBfXbDwsahCODj9z9gq9S68R9mfqwUZ-UrEUG7mxEmgoU8YIidJMwO1zwPFdkP9GM0xnhFc9mmAYyvuIXOZ8XpYjEt5v0bjkh_P8dzQyhH3ojDRQpR0GjZUiS8gWa5OjtDcO8tNK9H-m091IRAVypjNmbfByp9pBthggR52ZG8u-M7_1C4lur-N61XweeZjJaMBBq39CYWfPOytrvW5cQuzKJ-14y_7dF8ZmD6lcqUfYiEJTKSllLmqKVtEj0sINWdOEd6nZ9tGkvqWnNHcpS_5nwB6nn_A_tkwiNeCXL0-grjArMzjiFUkcYVZusg476fdE9c4th8M19Y_hodXkdrz9CVd&sig=Cg0ArKJSzE28ol2GBhfc&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWCCwbo4HC4sZB5qcpOerxVN1UEaI45ej-WqBXEbf3o3rS55cmjuIET4j-krKOkbhGoan9Rbop6XxSMZylxazehkDnBxfYIQyWPf4KpQYM86_8SN4K-_EHZCu0Y0JWpTmM7wBikDatyAdY2HKRX78uH0uOjtQdSIi1sh_oTvIIPwzZqOz2JUZ6xdwH6SadxaSho9KzYE8wqiguwqZvwwvDbPKkRPLIMH7TtWSEX0Ye1BlWbGqS528ZobvThA9izbfnwvnbIAjwEArJFhZeWdjrUNMvCOzoqcBAXm2GByg80ukZ2n-H7twh96eIr9QU_FnkuCbg0zn6R3nmKqnsk-xvKiTCe8bcU4iwW_AoJ2lUeaAmll_kQ7vkTH0nfw6LXI-7hrDsoHdk-Dt00VlBqS6ZbFmKm35Io54umzOO42HsNmqRpMkGRCg27n7eOkaFtexycyGXbHZVoxCbg9EdVeFcUBb0p42fKLyaAIr3HREc5Jgx8xqvp5S4m1kxPNC4T52cW6wzYR04JI8PuBTSzC2Lx77mkxd8vU_iiN8R8u9XKDVRXdzLLen15XDozustoDXQibEv4oO3z7-6o0FRriWKeKdGcUi5NSYjV2yVQzQTBiPBskszDCr9YhuKsjJmtRKVeJ_2kDPK-lhGlkFFcdPSgfIIouDoyv4WrOLsLahZ8QR6Id4-7GfbS0g4rG-y7Omo3ysvyfpk2ppKyp7qJSkwj1mRkbkFcL72PdnXoXUSz5ikTf6HE2hEB7ffaBYROAipy2uCobGyK4A6_4pgrjniBGvAzAjYcuEOituEToCgMdF56C7A4QlwLkA1GdDtWNEeopnbTwV2V24deKUcXlIiZtXYCWDI7x0Q1nfVygOcbkJmY1IO8qZTViNULk4XCX06CPcFvcCKk1ZkxetEHpl2HBTPYj7RFWWQFK5LPId98uiwYel2AzC9Qbth9qQdpNuGbOaE3aRvt-B1BxBMJIPPT3hez9sXMQN6xkwd3xz5d21QTJG5SSIJGYp2Q7HlmVH_7fD5684fhCnaOokz5wEgznZ9hIBauLmJ8yoPEN9Bnziv24RFlrvMVwlHpROSwnKl4h8etTdXl6DvYPwUT7AhoE7KWfLNbDadHdhoOza6IH2ycZ7Wt4Hwu9BQNeDPMv6GK_RHwoafWFJPWHmd1m1nGrZ0Ok5tuMdt6ENWCdILALYD30v4XJGCdERMKMpBchFmrc1KqYYEqEcGwfE8osra27ixlL--h33JHsRUA2OnVgiS83BnGF7UiqAsgzY6bNoA6CNoPeJHn77BuSK6ta2x2794xKQ-dXOusrQk4IKX1I5L0SbNI499m2XR5dgykUHgiG__sDyyweikXo_c-hB6EZvNn3nXfRtcpJFo3dR95f1hYKOMYYKtKaz-_dspLnO6ThdhqPk2wTpKGXHtZ_U2g4JZL-wNlaHfV-59uMubLy1HxQUY_JUUlUYSz8chXivdDQOL1GHzamg14Ilr8Yeqg8Ako7HYObxDGh_rDjrcVqVDV-bW5_WFhNANt6Egx69QsAnrAvLziiucOIuTQIKgy1Gx7-6H6l1byxoxJ4WsubyjcXlHGk66CISXpyREb7FctYcIAj2U7OiU_czAc8_cRR52OUOar83iikBECQJZ0C5KZIFAxqWLbnbi9C7cTqF6CM7rHmOhcyIVr6Nnc5T6xaVzyJDRfMIL9ge2l1rLWf3qS2osslUoPRphzVlXMb_1212361ynyy5-ohygvRoRk1gtuLa96ceZWdDJ28Cb9FVCO5QS4V1otbugQJJDflcVebq3QNFVkG9RuTlUTJMXmlqrk7ORs0OBuEusXs9g1jF_G7dJP0OMHYj-TzMEd-KDd6VhnhIACjy96JY--IjFM-U__3fk_gHRtK_1_-4gzohfkrM6_lBYN0_VN16nOrGfe2YtaNyPsRXhRlRoHpIc4vZr-I5L5OPQlj34fxzyqPLpIRbFhRVJDr7Klm66LREniiDu2cnjh2znvEuZRtZgPT-NYA5-PUxGXEKVtjJIa8Ib44ov4NH2OziMW0kfYJc_8K2DrSFnZ8e9TekOWSPjgruEapoZKPu-0O3118ws6kSU-4dyg426UO4FhekO_RQYsdBcIQrzRW35NrGAsXsuc80xQw32SSUaJKRJpuJ02ihH30pnptjuKvkczvE1FNBtVadyTDwiC5r2Kxal1fRO2OYRBr0eFBcSPan18BO9goWrKwYzpuJKsSh9HuI8jTv8AyxxP7_OEXhwVaJaOJKWI8mnOBZsLsC5q)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQdPu4m6DG3WLK-pMqYdAGhIZFBsZbF2eP9WPGgMK8e8GXzVPO7Vfh1tZia9uaB6Xyr80MpMwu2GxyQbeEeJgg1iKRsRw)

This interface is made obsolete by **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2).

The **sigblock** system call adds the signals specified in *mask* to the set of signals currently being blocked from delivery.

The **sigsetmask** system call replaces the set of blocked signals totally with a new set specified in *mask* . Signals are blocked if the corresponding bit in *mask* is a 1.

The current set of blocked signals can be obtained using **siggetmask** .

The **sigmask** macro is provided to construct the mask for a given *signum* .

## Return Value

**siggetmask** returns the current set of masked signals.

**sigsetmask** and **sigblock** return the previous set of masked signals.

## Notes

Prototypes for these functions are only available if **_BSD_SOURCE** is defined before the inclusion of any system header file.

It is not possible to block **SIGKILL** or **SIGSTOP** - this restriction is silently imposed by the system.

## Conforming To

4.4BSD. These function calls appeared in BSD 4.3 and are deprecated. Use the POSIX signal facilities for new programs.

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[sigpause](https://linux.die.net/man/2/sigpause)** (2)