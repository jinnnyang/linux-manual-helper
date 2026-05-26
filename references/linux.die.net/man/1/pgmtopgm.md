---
title: "pgmtopgm(1): copy PGM image - Linux man page"
source: "https://linux.die.net/man/1/pgmtopgm"
---

# pgmtopgm(1) - Linux man page

## Name

pgmtopgm - copy PGM image

## Synopsis

**pgmtopgm**

## Description

This program is part of **Netpbm** (1).

**pgmtopgm** simply copies a PGM image from Standard Input to Standard Output. This may seem an unnecessary duplication of **cat** , but remember that a PGM program can read a PBM image as if it were PGM. So **pgmtopgm** can read either a PBM or PGM image and produce a PGM image as output.

Even that is of limited usefulness because of the fact that almost any program to which you would feed the resulting PGM image could also just take the original image directly. However, sometimes you really need a true PGM image.

When you know you have a PBM image and want a PGM image, **pbmtopgm** is a more general way to do that conversion.

## See Also

**[ppmtoppm](https://linux.die.net/man/1/ppmtoppm)** (1), **[pamtopam](https://linux.die.net/man/1/pamtopam)** (1), **[pamtopnm](https://linux.die.net/man/1/pamtopnm)** (1), **[pbmtopgm](https://linux.die.net/man/1/pbmtopgm)** (1), **pbm** (1), **pgm** (1),

## History

This program was added to Netpbm in Release 10.9 (September 2002).

## Referenced By

**[pambackground](https://linux.die.net/man/1/pambackground)** (1), **[pamditherbw](https://linux.die.net/man/1/pamditherbw)** (1), **[pnmtopnm](https://linux.die.net/man/1/pnmtopnm)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVSo2Ys1AxXkF7d5PjvFBBBRH6plFLrJpXbHnkfUzthDVeQBM9kKAqWDaGWF8MOem2KORUydns3BGXbu7o3czgcj9pkpMSNHrrBVI6-aTTLaLZhyDjISdOir0nYwTM0Wxfgy5e070nw-sZT6yKkWILYL08gthd9AOsBMaBHcGXkPlFNAqmIxnAMTIn4QRuQHRSA8AcgamvfCLDKyIEEWiwFo3lqRNH6nyvSCzZoCmQfmFvY8lFMOjrfO59GhF-OUVlwlVAuF3yoZD4vOTg9Jrw3EuLp9OP8_xwBKwdKk4Afkmr5__DVCjbMwIySfOu_LiRyNXobSMwHcBTAzSqKkRq6RJ_gdFRo9i1DdZerFJChg2KOVbNxVwOUiXZ2nQ-TuSnr_bGDL4gONjhr--VMR9DRpqPH81znSf1dxeNDnhxukutSS6zh2THjEBU1aD2hKWX8QHs1bt87CXw-j8Jj23EF-HKf1uXI9DGdezdQJ9wtv5balWT4KsQooKpkSpMBAScAs3EaGVnNGNgF2dW1vegnvWJ5dTwjuI3q9KTqT0xzSYvKxCj40vftmKzxcZKtHKAxqRIybYg6jvtpjSm78UBDXLbo4U_h2uvUj0CkyEHgGeJRHS-92qpYK31EoTylZXZa5JA6ZxPI4fOkMhPeYHUX9oec1BihXJSxvxwYaL-J6riqaEvp2tAbTORh40-eDNbCXDPAmF_41Qsu9fS7pXyxKr-EmJ_l6VOpbMbnw_xDwDICrO-fe9o7vYSFzAaWKXhwgWIWQl_UYVYeYf6mT5_NDjj6GFr2Fi9GMGer05dlLCbAxcoLJV4RuwerPa1hL-MpRiuym31_8RYFFZknmGR1Ko0DVU2YcZ7JIfED7WUkquaCB69C4eeqBCwwzHREdiCy_Uk68ui2mEFIuBulqxzun7QfSUkysWjche4GwBnxCnq1LZVBru2fNgHJC35sy0tM3AhG4yktf2XuoqkJXTiR7SyhvCdbT4WUjdLU2vifvMUwsbHKMT4EgJaCcCkw7NAzUzQQ_gKEVI0k1p1MNdoh7U-S_nwo3l8KIytaLr02uY8n6BSE3JE21g6mOJTic5lauXKrDseRMHm8x_iqODi-Jbv8brd_iVv_oL65irzaA1sNkycMel_8t6jKEyXoS22zJMA5Ir1vKbitqkt27ZLrV-zuj3Q9bsDYVk0hMQf5WxoRpxVWRMGbk1uGXZcl0J6qt-VpBIjRbEk70qx997fOImJ-GHWkez9EWwQkHNU3T3P2Yafg-WBDepsfPGhMqWX_3hplBQkUjrd33sNWqWLmfZDh9VVE2WAHZcLHdUih2Hb2MP15n2TmykDf68qgL7nnZIBFy8Cu85Ce5Fq3FxoIRr42Fxe5DWFcjGY6Cf_VojqLQgfNB27zZrD3kOpVqvm_-8iagej0-LVLC1B8GlAGup-4BP5eITFaXpOtwxwRrV_wCnhvI7T_HnV9vE6JjwDa7-RAGPAHE5SC3-HANBS0_279G_h2zvADXJFtmRoRz4AP9cQ4ovQFp3Cc3kGVBBvX5Ge9zIB1znRcUtTy1HFHklEH6fjRRyEORUJ5aYYWiSUzBeoBYhugYuRjf6Er6EY6QVxxQ9HnE-p0otoO_o0E52EKOOfNUKMNuKJ1Cpu2uoXDDrxfBYeRtn4SV_pPBfMZvY7WsYYqf_UwKVQtYoukbtOG9tH8gH8hyHma3xvNYkAEBcsBgpIuHJS-1EPWxXxYjSKgm9woqzS3_MtVAUnSlyATVF8Cy90UI8oSHQKWSiGs8Elv8toCL59WYnpeot4-6n2FeiqjLTJbQHGS0RVIvSWl1v28o-VlmjZKLiYiXwhyABO7hoPu2Zlxag8TsAWQrqIZBC7y41IQfcLY9FSGRPgFsbsEYombtQ25Ou82-2wIF_fgL4uS-jgo4MKtyve9yRb1Qt_WYdgwy2CQRUrQmL0yORLFCKSxE-Ol4Xc2J_mBQUC1m7k_812jKAmXxg3rYPSYt5dKjHv_wn9miQveJscCoXLKLdgdch7w56CfDwi7HB2jqtuawClAkc9aKZqhfHAnU_oevj8-_8Li9hsj-jVRLyzBGKGcAiuORJr8DHgQ8GQ5Tem7eI2yzKf1UdfWTJNFpkN_UxElBNpNHJEGPJce-q7BVVzprlGgLheSw_pFwfWbxrqXyG2TIW7PqOum2nAzcGUokr9CQZ4gDqT2WQtottFvCNoC0tMgO0gwLDve7qteTOESl-LH-xY6ommHeBQZXnzK1XPEscbPR0yZizPGy1xmbFtGFAYzylLLA1p4SmRC54ppFILITv4zdnCpYDE_6oNFERH2kZb2PJ0pDK8lEsiPMpO3KP8SRlVVnmUUf1OkiJ3FODFPP1aaUlYTugk7OJSBYzW7LaeLHysSnnKV1-1bGCkdYNtoSe30zxT8b9kYyyTNBrdTSjDXHUHTPCQFnzwr2X612bbzbOZr8cSvgEGEI_6gPFtLeJNHYEi0yyTAMEDlVZXew0BO0w-J8YuLfjAOc0BO6KvbIA44IniM01EbFMeXKTIL4bCQ72WaZsAKjxGlhR_PvutbXB85BJAYRrlCMkCS5Sv-498l103ycgkXuqj1LbMzYVaj1G8&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSIloBmQSfjXWWpvA6t66v215pznWEsIglbxHAFcDLbQwPngb-k00O7gaa242A9dVRdqjfpmTkFkk3q_63WEVuhkffKug)