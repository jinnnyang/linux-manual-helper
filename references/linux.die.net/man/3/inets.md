---
title: "inets(3): inets services API - Linux man page"
source: "https://linux.die.net/man/3/inets"
---

# inets(3) - Linux man page

## Name

inets - The inets services API

## Description

This module provides the most basic API to the clients and servers, that are part of the Inets application, such as start and stop.

## Common Data Types

Type definitions that are used more than once in this module:

*service() = ftpc | tftp | httpc | httpd*

*property() = atom()*

## Exports

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DteR-7zjGHmbI6nDTGVP8d2t9FxD96Sh_OFOYnRMU34j74fMLdNawq1URnzDICWj5ifkO1E5zCCAoMEl2uFsgSaxKMHZhRlGrxHUWgSzML874zRjo)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvpUowNNEfvztXvONE3p4RLXm8lrJ01xtQ4RgisHUUQYsJFuUa_bzftt3HWnbaw_x0SOVYumPWoli-MvIiMVtGh6ttohz22FHwtufJsXGy_2lyuYrinMc8W38KMHQcgxvlqDDXtumv6KUF6eJiJK6v2jfN8HCtuv40pytTE9mkHBhvEqzApDv2P14eurrl6XgVUN_1dEopy_O4qL-X5MVWHEeX_a6AAVmDdXwolh_isw_cpxgfjCjRi_roxKIkOG7znkhMz4QlHEUbRkKUiOMHyJfRrkt6nfFRxvCQJ-ISyu1Np5JE0bKLTu43skTLpjs64Xhte3eAMYwvWnkzMOaYcNKCqZRLlkA4qVh6J0fYqIG3Sg4erqa83ovcbZlrf8Ga_u9bImGJxH09ITLc8dnxUl8UmlVFzuHS5LEuCmHakaNY8rzt1fEU6HO4AQ509TTd4EsNUPD3eckZkczbiB9hjzC1mDh59c8LI39qiZFn_s7KMvHxVqZ3KjvpOb9C27flttVb6McDJwC6gsKn3hMHIMNl097rwPeCP-jMOjfq9IuTRj7FjLV0VJ22hxdstFNzzz8BuTbCp2_v3ckS2tHGXEVuKwEnFLB6qR1gdYWDbBS_bYJNanAD0H5Rt4gUUEvPVgOk5UHHDx15EdAo5AiI8uxuShg0X9gX4F8OS-zUn7VO4dri1Swqk6fjeesjtiBpe7h2U5o7e1W_5e-IjcwrTWP-EC7Sy76_sT589HVTOTqjbUVmYQSFpfZ6KwMiGXfv1VidCk1y7dCsbzroJqTvdKlw1q18IsXk0zpsej_hB5HLl3ePTEEr0P8jWA68BcO6ildefhPSxGxfHxgQ3KB7F2A4DkHuz7ZPgrJxzZItToknp9DdK_2sUYyg9m2Qjeq-qHq_8PwKalczMxsGJparG36sTOS58cfsDsdRCEBWUv9PwUHlgIMbTqC0C8TDbnIIUPwel7mTErtyS-0jbwupPgDWWcaHOt2YtMYISDGjzTotdaIfO0SiwsXTONZMPGk7LpYOWlRI-VDqNpzKMCPF-csmXAO8iUbujB5G-ZqrHQz-TRefkTJXaS7DUV9ZuZLOxidYe2RKYS9MF-quLTvZAz0kYUfrI90qQjyTBRqNowPOBWj9v8W9fTp4fxPoz9hSWsqpqVfRfeSOhuoywhvqd1FrZeV3uy3t6qIdIdP9rxwn9Zm5Cj6WipKOWfMSpb1VWVeFttyuDMRhnjzAu-6_uAYvi7wcDz6x3vzSfK2ZBiPqq2gP8cBD0NGdjGYL_mEa4XNafUjuMndyHpTRsyFnIOsztGB_GvtHbpIqbWJC0v2X0cfiWZ9dWgxGhlA538gi71oxoAq1b3Zsy0aHTmuN4WqIVGymqdU2m-kjNN-WzpKT1_RHx2B6kHYtVdtL2kSMME8I6Bpu4EpxIKgI8yggMAL9HYHBTQ1CWm5l26RDXvIOt74OjZl-6XzhJl8jbne6mvBm9nrlrcMD6LXbc0zg9bGsBhoLwQJqUOZgCR9msJcsrYZimPSbG1ICJ8-PLgrhUvRZOZ_j7c6RRIrsYEhCX48HGiyQlzMWSeZnzKhMWnjJ_hQfsq7LWJqjVYE0ntEslXm5pWf_zUuHym36FFQUTGF48dE1YmGT2ynfLsfYYaA0VJ7jjqyxURV7IkFqAVzPPc7dVY_L9ZC4C7sfauHn9uEJgZMAL1bgcTB_HtVjjX5bIMJgh_-Ko&sai=AMfl-YQtc9HnIYDZBpvrr4YpZbgENLYi_QaUfTkvFtYYEIwK-KdQO_N3ONcMVxgB0kd9TLkPjV6DJOHBJh7V_77lprDWBkxWDxiV7Bbde8TnlU5HGFx5iMweWDhVH0hNUiMr6mz8MMLRN5yiRHDzMHx_YHzin7t_C0-EwcklUpKslWIaInvyU7kXZB4Lw1M1MCA8DNWMOV7WCVqXVeZQCjQthDDR4-Bwaa4T2eRXbTwykz-VIqwnYEME8KRgNeacGtL00aogG_lBPTJB_3hA2wO8tPDIEqesgWLF55ROFLJAgDu0BDnQY5V3kHDImaE2nBb3KfaaV-cXc78v0Ad0PqmxgUc3yMMpZ-wkHV_1MJn8fpP-ysFerMSsFySSNGSHfJmtGg4erDKj5uhv5_O5UGs6BgHDNc1wpauQIR2_MZ3k65MLDej_-4vrB4RChPLeVyng8JjD_pbUYosmC10dI4ryQt2zx-CQdMc7LAnLDZwIA4VZht1LnOwgNhEldcyY5g8dd0cThrb1r-J8LJ2UlsuLTISH5ws_3JntM4OLFBD64lOjHyceYK5d9hYgMDFND7APZ9OA5VVQ5o9jvn2kAEucmyRWK0gDrOgZcRgvyMveYRAr-uJTldfyopogNjmkmj8fd_xXUB9aNJkZtefeVNQyPHOG1rgxRKxsEYnPsaa7I0qnRcjl6e4qMhmS6NG2MzB5r0DADlsQeEY4YqiFgUZQb6qcAxSXiTBP6rjS6HtO4Rusr-refwFExSYca7FCV-o&sig=Cg0ArKJSzL5IjPEjKu_C&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWUgZpPs6nh-AOaN8cLup8l1cxHVwyiK246U3lB92tGa4fYJeebLTdeniM7779hjXeD87X4ZQDDTL1TbOc0B9F5ToVjrxlEMpgduF_KOKse2qNi2K31JFvw1qUYBJRh5V7H03BnNukVTWrbqv2r4HqNUYl4lMfupwF71fmdZ9Ldzw8JcMZ8gDuIYOT2hI8wyUmoNLK9ZUEsaA2lmmc_9pNRWnt9PepCreZn3J9PeuCQaLzwwMo8QyPNrEsgp4vSuk3oTx9NQierA7oMu7egXtsK_f52f2PI-QXkhOoXkqaQtOdzjFast_VQEpRjQDQTQ8p9EctIilVyW6GTuJK3CAOS9E8rSLdLcgWCoYU8XFjLdhh4EFyljAkVe04m4P0DycQjAbi_m5EisdmO6LVVz3KoKbtGdWFpyIAUWSVvU-AwOCzDMs1zlmyCjs_iFFPiNR3m5AM1ETVEaw0AY63BnXu3QPZtPeVsjoy7UpWFQHTZN7Jr5Nkf4Mtx3hsOi82gF2vAdAVD9yB68Wd61HuIFURLx29BicLclWgHPjG-qo2HpQd53v97TOEGiT7pc1nYIz-K4Q9FOpMTTgKLMlyhrGGa7lFbo4ptZhiLAYFDO2l64fKLYGe99tcpjME2KBo4dXgt8rSAjZxCym1vQY6iACD6bNWedMkuqDN3XZrA3DwShHfeGssFgV6gSxtTLoAhEfU_NlhgzWoOSrzKHAWnaoRFZgKX0STFB41ZtoIwasucJ_CWzA8YsXwjgisABI11CKAFXac4AMMBa746jiqMer5FtLFdl7-oq9RgKVyZcN7gpS_4z4x4V-TpxkvK1blqRWcp78iWd45z5HAESVHAU2rPsSraq7XMviZEI5QTfnNuVwIgdfrhAnwtYlL2r9f9qSloh0QRsS_vDFJ83_WzXid6ZGzK731Y0adfxz7q2GPDua9F_Z4OrFHiw4bvB6Hsft3Q47HlDluYaWW6u8oTOSgbotrlmUQAKKhkl7TGsgmfjPitI5yphbo-fd0yXacLwW-CwxMmLvlszWT2hCda3Dook0hhCy4QZeDjPt8rLHpDPFyFjg1qdl8xeymmpKlUya4LAXwekC5rCPxaHEvq5SxZdkN7BT_lORcHxUE65UF-ozQyy5FTvq920KkvPPCIFzygGlRINBPX73unzkvW1RqpL5qJk1Mthls3JXwE-fobvfa_KUFlianqYIiSge3URzBnGR-0kX1CSimj1OlEscSZmdUPpt1Z0LGZ3GsyHEZlYnb6NVDQ7rh8tblZeBndHqhAG9ztnVDLFhlkzzwf398EwsKuXrLHPD3NVr8PZEQvS3uew6UJLrV2pDfJM7W2-HhirARXq2ZUuVfQske8zdjnFaC0LbVGHgI6l_GMoHJD37d-gizuqbvRSYJV6wUvMr3M2xNlttG9fdy76ICxBN5UDWhw95xm502OFyk0rgTWjFmGJNPKAYS8_PpCBqj9Qp1Vb5hw6mjsoXk5SkV1KyarLp1eC4GfDHYMUaRWEkMnkw8VbY2K92Sx6AODFvxrba9iqBiLJ2D_nDlrPYeTatJC4eUUZy0sVN-4T7xztFiAlWJf-gg1aXB0XrQ_eE1HjWYf1MR3sceGI0a59m4Dq4Fzv0wJpT9_7GXTMIpDX5yaVoEvhPUXsqWEjrJ2xzMVTn7A-42M5Bu7_X4YmCtD0XTxrp_fGiXJJiaq9xKr19MwKnA_tRes5-e74AfuV2LcUFDog7bvj0dALFRbDR8aK1cV-6FtHnxgPuDko_FKzKtpMtEzy8VLP1Ls-UEBDR1dz3tYqSlg2v_HMo9L-sJkJ-xn4m26F1SB_MwpCDbMgBya6XSZE3dsc7ypbjlM-bs6nDNNhND6qTcpv1U1fj0py8ac0Ypitu_ibY9EC08QgmuzQiqBnFHOxnsREnzqLpdsjg_hrYJELekEaY8SZVESI3Vx9O6-lmLopb7_Piyk0HutSjmF06DvVLvFsbEj-_7zkJyM6aUB2EW2yB4GMk7sQLABbU7ylAz17XOYoCpsP5hmcyK5JAfHmKy1ylOnzD9e-wndl3K92QHpQNtJ0S3fdjkIKtGh7Gd5PZm4c-rp90oKmaAyp8sPECIMhDoPyqxwo4RnuAPQdXrCc4p3kuAnNIzsMuEfs0zyT_TQy6S-Qt_0DxT3DDog2SzwNDhZUQMc85HA-gj7Edf29fgcrzSXeTnKwo2z2FL440norXmgcchEQl-orr9gbGHvSPrU6yMvfbNPqUm4V68vRubz6gxdxA0KKnoLbCs4ehTc1c8LnNCUrypnzrKbMC3mnS2N5fQ2fNYSutSHdQLCXGXQ2y4tpxp7mMpUdlV0zvYPWWdP8vgNzSJTiGM9FNc0GVRpv-_sow7RJV9NxV9l1R0j0C91)

services() -> [{Service, Pid}]

> Types:
> : 
>   Service = service()  
>   Pid = pid()

> Returns a list of currently running services.
> 
> > Note:
> 
> Services started as *stand_alone* will not be listed.

services_info() -> [{Service, Pid, Info}]

> Types:
> : 
>   Service = service()  
>   Pid = pid()  
>   Info = [{Option, Value}]  
>   Option = property()  
>   Value = term()

> Returns a list of currently running services where each service is described by a [{Option, Value}] list. The information given in the list is specific for each service and it is probable that each service will have its own info function that gives you even more details about the service.

service_names() -> [Service]

> Types:
> : 
>   Service = service()

> Returns a list of available service names.

start() ->  
start(Type) -> ok | {error, Reason}

> Types:
> : 
>   Type = permanent | transient | temporary

> Starts the Inets application. Default type is temporary. See also *****[application](https://linux.die.net/man/3/application)** (3)*** .

stop() -> ok

> Stops the inets application. See also *****[application](https://linux.die.net/man/3/application)** (3)*** .

start(Service, ServiceConfig) -> {ok, Pid} | {error, Reason}  
start(Service, ServiceConfig, How) -> {ok, Pid} | {error, Reason}

> Types:
> : 
>   Service = service()  
>   ServiceConfig = [{Option, Value}]  
>   Option = property()  
>   Value = term()  
>   How = inets | stand_alone - default is inets

> Dynamically starts an inets service after the inets application has been started.
> 
> > Note:
> 
> Dynamically started services will not be handled by application takeover and failover behavior when inets is run as a distributed application. Nor will they be automatically restarted when the inets application is restarted, but as long as the inets application is up and running they will be supervised and may be soft code upgraded. Services started as *stand_alone* , e.i. the service is not started as part of the inets application, will lose all OTP application benefits such as soft upgrade. The "stand_alone-service" will be linked to the process that started it. In most cases some of the supervision functionality will still be in place and in some sense the calling process has now become the top supervisor.

stop(Service, Reference) -> ok | {error, Reason}

> Types:
> : 
>   Service = service() | stand_alone  
>   Reference = pid() | term() - service specified reference  
>   Reason = term()

> Stops a started service of the inets application or takes down a "stand_alone-service" gracefully. When the *stand_alone* option is used in start, only the pid is a valid argument to stop.

## See Also

*****[ftp](https://linux.die.net/man/3/ftp)** (3)*** , *****[httpc](httpc)** (3)*** , *****[httpd](httpd)** (3)*** , *****[tftp](https://linux.die.net/man/3/tftp)** (3)***

## Referenced By

**[http](http)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUolRxx1DF_EOVb2mNJbDG3OPQim0ycsNE4m5U1FYdpT92Zmyw35q82uW4RandRzdU_sM438_RBoNAzJneIp6_zkZUb3e_xNTOopnCzUG0OHZERRH_hy5zKsZNR8O4TFbZX1jQdESzOurEgSbiHwBQo3jaqCAU8AK8oeR_FYhU9jUqGtR1KUyEfLFEwjaK4nxvHsRBG6SzcwLuPhFz_HbBxzezt-zKGdl7D7WPDFo-WKLC884J4d7mYcyp-hopWL8X76oMZDjvQsSykdIvtLA87MqKtcy5NFTXz6jocSXOjfP3fUXfyPVhaKnx_Q8vW823a-ldOdXkWZwX8FkvNWx3OCTHGPBE8Wt6vJxSxp330BRBolzpW_LwZE0ZnyzQxI10t7M1z0G92cf892nceysHMV9afSIvD33nL-gUkwmSlVJxjWZ6TjwGiLgLFhbD3U4xDg3o5X8JcJeowrLh9IQgrEJyNKcwNHe9mKEkdwfqWA610KT1jXpnOeTH6Y7FwvTgaIIZ5iFxSe5TjHNAJC4VNIjAPi7wfd2FCt3UjE88GTWOT8iinojmEJlXvzj2gnDaxSuyFZ69g1rP1EHrtyUyw6eqgkg0jCmTSBUU9B6kSZop0yVptL3g8y2IU0BuKjIlJXiy4QJqjS7_bJv3-GkNoeQRtrVo6AIvtEbEE82JYW_46Oc9BrTewHmuXBnJnX7fJnCr8Tyqy9kxgX_BQ8HG9HDhK3gL6gcbPaf5duvcSjEki1UJ0FcydV16MPPHE--SEzTBlluw636jPj153LvqDyq6mW9Q1rLGdf3UK61JgYP7bVrSe8NxL37uxwVcmE795GdYRl7Yo9SYMyPJyDIsQ-uYQrni8NIqDv_3q6K7CvlZVHG1uGI7YchhPCvyRd2FtjS7BL2qj2CfH9BplNaE_ssVrhbk-7--6-8-4LzrPLIWNoaFVSVjsP1-163AM4Gex1DG56xEMPfBP9rMxzl0RZApzsDcquX6fCZYTRtMSUsKgTOazr6SQaDQ9dkt9D3o4w5xCZTaGoozja54uC774iOIM6riRNkQ7tDveCR5AJIS4rrDS0iK_JBzwmUNxdXcsHRUseoGs3G-bZ_F4pTfw07IKAKDtsgCd36mCUOhDtO5MJOFaQxVDqWL3sj70-E9AlBc_-fad2MH4o0HFZAuzHKgbx9PpmugDzHIzvZK-TVq-Z66rOG0SUck39ap1PGKjfW-fKna3qLsmuNj0C-x0ti27NlebehswB_M-h_5u_x4jb18TSlbpNduubw3-ZuXqCTV5RK7qQ-g4gddSuubdePQc7ZHsxClYkxZUW1u_DH126zizJmHS-O_AIcLMQUH-BQCVcG7vKLebVcRSYjSbRJ2Y2psKd-9G0jEVXO0OJ0AmV8GVlnDAJH9AoKeRRN_gRIBdMTR0WMIG_ncAhhH1o0YKVrWLD7DklMKhR7o36l45oYaxG2z69uIi86wsRlvDwKQuyTuxUwN05_u7jSV1dtBc_2aEiZrdg2lql5Au7-UeORfPty2VuJB_qPil2Ffs2pDW4mdfrx69A_DlfujmkoJgCIQ1WJN1g-lZAgPlLNNyBOrZva1GiOPq0fyjJsD6ZwR05e1QpFE5T62HfysnremnsHRRNWIqMnnMkrKOt0g3fIUrcV6Uz8R2jeaNO9_pdbP5Csbeut5nIsTbXUTMZ62mBQFWjHqumTr_gD1eunbw1cNCqiHV3b0RT6by05jCPXkDeriiD05F5RMI3zmT4qtKINhuRPn1zkrhUAhyA4Pww_CKuXyb_AGal6TKiR4m7wzaPygxND96yfT9p06zszetp2l2kuxnPxGuo5lY26_Kml6Xz7e_bA7grczUodXAq9KB5QCslKs_Mzr-du6UfMEWfiMlhUIT08tJjsYViYUXzHypPOUQxE_o3Z6X9fK6qe7K9ltLlGF6Zp6dfWKmKSU3dAAi3bCccXS2IjFz6HMuZtmTP4mc7hJjpNcjDQoJSd_YQmLXWmYcQ8zEER6yFTlxEJM-8jo71qNmYxE50hX_W6bK3ZDXJN-RBbSFt_sAnEL-h59xRaBbCl99d_os2luL6DCILZN05HUhjUy2tezxeLNN1QWYNi30FtXtXH4_SySwE_cyv0_4iQBIGgZZ_Qs09Sy5n0JQXs3wjBkF5b5fzeICXi-YRxJNqT0MIqdfPir2YHt9kd9EIinTMefE1E8r09ePEuSxHQS2cW5UdV-5iwEKqCpACMl8xdmHAjr8eB54BkAmJ86u29v7hpbedxUTorod7U_XNNaD3ui30h9i0A1j0upGaj_xKnGvbNyMNMH4TRoS0cSsmrNiJdyfqfLiwnddpRIcc_ZGW1XUfLlapJo-7D3sZCgfviQiyGibfJ2yFB37c257U4etPgDy4UuwyuODeudgS9GbRTL84xmCBOnWbf_qkjfm7tWueLClNQn5wqhIPA35Dax6oSXulHSYBKYnNKcK53g7Vv19VO4Qvr08H-LW_Lbv36oOFvAhp8x0cUi7qpC9iO8v_Yy&opi=122715837)Learn moreReplayLearn more