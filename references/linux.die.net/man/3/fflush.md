---
title: "fflush(3): flush stream - Linux man page"
source: "https://linux.die.net/man/3/fflush"
---

# fflush(3) - Linux man page

## Name

fflush - flush a stream

## Synopsis

**#include <[stdio.h](https://linux.die.net/include/stdio.h)>**

**int fflush(FILE *** *stream* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cf1gJN20CaujIIKzK7OsP2tbtmQKC4viDhwGS5u3S7xShpvjz0B0QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTfAU_QH2NcsMQKjtCK24eUfNUjfK3OSchIZhMrEtS6If1smeFXR_gt1H8xV5iMx_U5aazTqL1-cDJz8LkyjQGMkME06Yd-5gHu6CtAvjRiauH1cY2sQ9NUbrdN3RxESzHcS8k1H_ljaWUw5aBlTJInD-Q6zsuYrnluqIv0phnOWhxrUs7MCewpRdUOPPLV-3DLaa3tofNAlBMoUSup7GQL6YYlI0IJHsBkWqmElgbyv5xbcZBwFNmo8pMZPWXnpVrthGKPSxFDdtcKgnlB_qy4_Eby_FIzC2_n2uaSgxOXaBHABMK3lPvHBYgF2K3n_1agBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliyqZG4uLKUA7EJVqm4zBkGu5iACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwjBxJK4uLKUAxUsJXsHHVprOyPwDQKIDgnYEw3QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA4DjlQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIqMCSuLiylAMVLCV7Bx1aazsjEAEYASAAEgJq9fD_BwE&num=1&cid=CAQS5QEABaugfcajJvgJ2zbfgy-0HaOd91W2bItp-GQzeC0dy7iOLk0D97w8qRRgRuBP8YfO6ZrDUcs7RoFiulHGRlVqYue63njfuXcyulVdw4TEiYK0rlymGeV-0zhbjEBO84mSfutS-HGzVPgZYTy2Qb3nbxlGlXzUlCBKh1tpECA3L8eKcMthq6q0tVQ0XllT5bkFeREwWcqnbOcjjRLvk3ldJoGCBRVmNvvkc5ggzdE8QuXIP7qCR46UUvs9L9dtGFevlAL4v2ZaxY26mfqG1kR12PaGys0DdecG_Db_y0VBjG5d6UP7GAE&sig=AOD64_1g814RZ7IXrI1Azd9ni0CzZKxEVw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191115893698%26utm_campaign%3D23353480920%26utm_content%3D799220720623%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23353480920%26gclid%3DEAIaIQobChMIqMCSuLiylAMVLCV7Bx1aazsjEAEYASAAEgJq9fD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUVVvw-JmZTiRn3Qz3iRPzG_K2__Rb0SzA9HgHuTDW0ZqWK0a9WYIVbXZlpE-95yaW_peedGbFWszXbNQ68zCX_fKPPNzkm82rGDjNci_4GqUHOKiPTolRPShs513lyxaBjQ5eZO-_hJX06OVtFHjKZIQrG2T9-cfPftITFg8QgO3Iup4bGNUBp8fBrqLwrABZ9SyTP7_QXcxDNzZrCSD_mdOzOSJAqMSMbzJtAn1fjhSuNKNYoop-aPlIavFShKdXxBQi1L-MkTQleGFo8_CKzSr0_sUFGllKI_4j3_g55rpl_Nya6FisfT1tvBQ5QqHNK6sVu9fCYvj4PC8xPey-7zv3s7iWOiZlWxFH4BMXHSpH7kJSSNF6-EX4Kxzec6bogeetKirCvut2fAAVYvJzO2t36kshJfYFRrETf_THv3Ja_Cdv4E5i8MvqxWUyfkqRRYbqP8iwf-3ViFkYQdyl5t6hvvQ0pYW5fF-BV8ssl7om22ioew3eEI4PqCf5fW6LCv6LOYv2KEuf3BKSSfDZQkB07lVnZaQruQM5vYhKKwbEhHy1Hpt8wWjKGXzAyIG9sdxYqjsBllZU4NZwqZvYXamR19ZqCmV_yBcO1aiMMe0RWTFVdF03kqZ36mmUoU9BSCheE8mbIq8_vXOWt89ubp3FeD8fpZPd5F3az82C8hERYGaoLdqkik7jaBQPYYQyAEJyr4mbHpAuhn9g2cqpfMEAHXuQF4kov7t-koQ6ue_8xd6CypBfnh7aqnAABTMJ7M5lMQg4W59pZUdROTXGUyLYvF4vAoXosnm-j8oNcs1XyOMgKhDUJk-AC12NocNttNmPpnT1bhNz5HCaxtnEmUHgj9p9ju8L77SrmFUUnByiMuG0wa6qD7Md8IwDziNmbcLt8ElbJ5Bg5Hq_uVfII6sxShqLeX7vxfazTjgMHoZKpvHUeC3ZN3pzT2mP-JWVLYkpC6HplqzqPF8vQ0e4Afeya1pREcwjBThlu-x-VbvOHTEl341SEJD2p-8wIow7QiZZnBZbZt_nOfE7EKbq68D0B6_QtTGCB8-WT2HNx7owqvjfA0geK21hbxe7vgWPPAT49hcYRtaX8a5lRspdnY5yl1Jq4Dd9Q5YruBUz9CQD3m_EvADYXCPMdkZnsoYAagxUIRqfZXhNQAGR3CnJNncXr7ugiWNA_toskhzRDENH8aDiMSrP0gCF8Eaw3cq5BghQUGEc4t-e2X6ToDEeQKKl1CYeCKoJbHB0aloVkhF_zs83WVSMeWAiEkFnrCrX5eZxHhHZ07VlHAxIOB4zt5ApLkTkVPRHDOL5rOOGDT7S6ldxzxo9S1QpQWt-2mqXamtES2pYPgCLHkiT-S7_GqHSiCMHJ-YrIiC8AEDbSuku4imrVRj7YTKarGhLsyAb1b2N0NJllZ5tplXiAWQlczuWx23b7_7Nkpd9itweLHCF2RgElySb0nerjMGhe7wtoMiijOVrd-UTTSum-5hH8z3tDh4zgzjDa4x_b21TMsmsz453eRNNbS2qeiZ4jR1F2vOJpopEJmXx_t37kuknuDrpy7AuoVexu2DFlqAxyeQf_cJePrxar1v9KNkNMz9NjoduDMlkL1ziDXDr4hr1sNgFPkPnmq_PG5VNSh8RKdb4M3OclyAD_2pR3SQ74poXFWeT1ObtEx6KrUUrWxaAR5YYQGHwweylVKIMBjQmsKHQ_DGeb1z0lgkaPqTByZjq9qULGnrFtB3zvA5EPkaNgM425tA1Vl7G4YCQhcifmJ2XQYaG8UtGXFdcNMygO1vfmpcy63f5INzakgY0e4pmETtnUppFYKyUAPKSESuAaJ4145a-UGuN0VbgGmFx17CidZv5xscbDNUbFSx0AJ5su_ZSQh46-xUWKxd1YHDiA6J3qDXG2gMp473U4W47eEmyDRdsX_HBqDBjRLetAQUsAruu76OJPNTLcadVHwZSGsdJie1dkVDHjFxbaHjblMCyRsQ5AoCFAIbaY9GO6n1NdnQW5sKitLjZaUsCCObIK6CJlOcxi-U8GZxKBgS0XlW1Y4vhMvb3cAQLqxXqXRwGpcNQBxYd8z6CaLjIGX7L-xhmkfA67DEDMBQdAClw0Z-ewBT2OmVMDY2cjBEIairPBqloUTlBp3Zs89SO04R7ph0vAAYa0S8srDdtC-oIpyQPyPVkM32NRe88FuqJvZxH7FE9sUNioQLaDuVVxvsRhwXAJnBtfkeVWr2FdmxfR0gZFSgvxJPYT-wN5xcFh5PDuDSEoO_KZ3eWH_uU51NtIfVuWgC6Q2iLR-MFfCs21QD0qCQpO7I7n1l-L8F2jfZ_9wDnuglG5SyyLLbZWPygKTX_1ntzvDIfCkBnGji3JvtPqBmhFNVUM0P7MWui4jmouOQRBrflq5GEbLreiZS3b1BLlQ41Va9fbOTVDfFdm7BSGcW_c07OGzn_4hiR_m1njxzdBMj6co5V09V1FUxHg_qsboeCkQu3w8ZD9rD1Q1D-PMtFdtPHyIEPnUU9rzW3VClIg0kQMAyrrAyMVOMtP7KVO-6e744xyM5IIxy6GgL03NhaAw_PVckufQD9QZ7bHd4_m2X0zc8eBplbx7Gp1aG0BFhtehpqdSPc_yTwQJrelzcOoV2Br-3S3QFQ3XtXATgflRVxFUxWTMHXx4Rdp3_4o59i-OpnG9EaM3VC1ci0-H6mDtnav9CU9ftLhIG9mSm9DTtajvtwruqF3O9F1Vl1y5YHMZelYN1XOkMsloizBHu3TZibtjjMP&opi=122715837) For output streams, **fflush** () forces a write of all user-space buffered data for the given output or update *stream* via the stream's underlying write function. For input streams, **fflush** () discards any buffered data that has been fetched from the underlying file, but has not been consumed by the application. The open status of the stream is unaffected.

If the *stream* argument is NULL, **fflush** () flushes *all* open output streams.

For a nonlocking counterpart, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

Upon successful completion 0 is returned. Otherwise, **EOF** is returned and *errno* is set to indicate the error.

## Errors

**EBADF**
: *Stream* is not an open stream, or is not open for writing.

The function **fflush** () may also fail and set *errno* for any of the errors specified for ***[write](https://linux.die.net/man/2/write)** (2)* .

## Conforming to

C89, C99, POSIX.1-2001, POSIX.1-2008.

The standards do not specify the behavior for input streams. Most other implementations behave the same as Linux.

## Notes

Note that **fflush** () only flushes the user-space buffers provided by the C library. To ensure that the data is physically stored on disk the kernel buffers must be flushed too, for example, with ***[sync](https://linux.die.net/man/2/sync)** (2)* or ***[fsync](https://linux.die.net/man/2/fsync)** (2)* .

## See Also

***[fsync](https://linux.die.net/man/2/fsync)** (2)* , ***[sync](https://linux.die.net/man/2/sync)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[fclose](https://linux.die.net/man/3/fclose)** (3)* , ***[fopen](https://linux.die.net/man/3/fopen)** (3)* , ***[setbuf](https://linux.die.net/man/3/setbuf)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[buffchan](https://linux.die.net/man/8/buffchan)** (8), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fclose](https://linux.die.net/man/3/explain_fclose)** (3), **[explain_fclose_or_die](https://linux.die.net/man/3/explain_fclose_or_die)** (3), **[explain_fflush](https://linux.die.net/man/3/explain_fflush)** (3), **[explain_fflush_or_die](https://linux.die.net/man/3/explain_fflush_or_die)** (3), **[fcloseall](https://linux.die.net/man/3/fcloseall)** (3), **[fgetln](https://linux.die.net/man/3/fgetln)** (3), **[fmemopen](https://linux.die.net/man/3/fmemopen)** (3), **[fpurge](https://linux.die.net/man/3/fpurge)** (3), **[fseek](https://linux.die.net/man/3/fseek)** (3), **[popen](https://linux.die.net/man/3/popen)** (3), **[stdin](https://linux.die.net/man/3/stdin)** (3), **[stdio](https://linux.die.net/man/3/stdio)** (3), **[xdr](https://linux.die.net/man/3/xdr)** (3)