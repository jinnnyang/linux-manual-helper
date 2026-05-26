---
title: "stapex(5): systemtap examples - Linux man page"
source: "https://linux.die.net/man/5/stapex"
---

# stapex(5) - Linux man page

## Name

stapex - systemtap examples

## Language Basics

These examples give a feel for basic systemtap syntax and control structures.

: 
  ```
  global odds, evens
  
  probe begin {
    # "no" and "ne" are local integers
    for (i=0; i<10; i++) {
      if (i % 2) odds [no++] = i
      else evens [ne++] = i
    }
    delete odds[2]
    delete evens[3]
    exit ()
  }
  
  probe end {
    foreach (x+ in odds) {
      printf ("odds[%d] = %d0, x, odds[x])
    }
    foreach (x in evens-) {
      printf ("evens[%d] = %d0, x, evens[x])
    }
  }
  ```

This prints:
: 
  ```
  odds[1] = 1
  odds[3] = 5
  odds[4] = 7
  odds[5] = 9
  evens[5] = 8
  evens[4] = 6
  evens[2] = 2
  evens[1] = 0
  ```

Note that all variables types are inferred, and that all locals and globals are automatically initialized.

This script prints the primes between 0 and 49.
: 
  ```
  function isprime (x) {
    if (x < 2) return 0
    for (i=2; i<x; i++) {
      if (x % i == 0) return 0
      if (i * i > x) break
    }
    return 1
  }
  probe begin {
    for (i=0; i<50; i++)
      if (isprime (i)) printf("%d0, i)
    exit()
  }
  ```

This script demonstrates recursive functions.
: 
  ```
  function  fibonacci (i) {
    if (i < 1) error ("bad number")
    if (i == 1) return 1
    if (i == 2) return 2
    return fibonacci (i-1) + fibonacci (i-2)
  }
  probe begin {
    printf ("11th fibonacci number: %d0, fibonacci (11))
    exit ()
  }
  ```

Any larger number may exceed the MAXACTION or MAXNESTING limits, and result in an error.

## Probing

To trace entry and exit from a function, use a pair of probes:

: 
  ```
  probe kernel.function("sys_mkdir") { println ("enter") }
  probe kernel.function("sys_mkdir").return { println ("exit") }
  ```

To list the probeable functions in the kernel, use the last-pass option to the translator. That output needs to be filtered because each inlined function instance is listed separately.
: 
  ```
  % stap -p2 -e 'probe kernel.function("*") {}' | sort | uniq
  ```

## See Also

**/usr/doc/systemtap*/examples** **[stap](https://linux.die.net/man/1/stap)** (1) **[stapprobes](https://linux.die.net/man/5/stapprobes)** (5) **[stapfuncs](https://linux.die.net/man/5/stapfuncs)** (5)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUxi1Opsc7-NvPdscUnOy8_NkZ5W228-lCT2rYT8IZzHqA2tVb1rkxf-KB01ohPQw79BLX1UGy6k9v90lB0SlgrQnos7elr9FcTneKNIUf1_wx3kddOfXkUU0bQchawNQMHJ5SFddFNCMFpc6IFtZ88T8Ge4yfGBvMgoN8AlHJSBp6uB-sJSe3fCexrFPEn5Ob7X43I56nOlDTe_f2ZKusNW2KHspBWkojn4GA7_gvVelAuAmtGnw0GgSYwROxjc9r_UE6o4OOsVLJNnR-5a4Ikd-6UHQJiqUJrjMaa-Xjnleu-FgLxKf36LH47dJhaFvhHQs-NuocmkGKURgtiSway_tr4y4b_dK3wBnk4GLxvdjg2TIJ3rVtelaNcq6JWE7cNAwLWvLN-Gn32edVJr7aTb4nbe6wfHwBylDaW2YzUC5TbA9DGzyd9veCvV1Qzv5RpgRrH-pToif332YZ58ymBum2AMMY_D1hRuMcP1Q_ngp1T9O_VB9DtOjjbfh2CZ6ihKfmtQV7ZwG0O6e_9Hl1R8JmPC8SM1i3TWyjg-L1Q4ZFI7CDe4CRGDpUHJPgSkW9OAnaZgaLQvdO1fyMnmeVTfgd40HGYpAOfpGmH09UoGELTQZnTFNhiTJceVaiwuE4ZeKgB09PzL4LmUHanjXkZLNJFN2lA_daK0PE1pHta4bMs_xiAFH31wq-S1eRtEIAYzv3Ar7a1VIIe67Qf54KnmF4ongYlw81K73mV9se68TUfF_n7NY5g5tTitdVRcs27ZL8VekPwz3zwwZ2wDR-e_nE3l74XG_5NhmiKYx4RmA967rELdfiU6PheTLSmXUj7fad5OrYVnBDiojBEBt0iOUrtpNx-ft101PhLB2kj6H-Y2izdmBKMGHVTXXzL3VvXWOZ9toUeVNiMTuNONeI2brFgdQk_aTC2c96f89Sfmva9kqF6OhXjXLwO-exmFaredwZPnIxRnrPgaUFN_RWjWxnIAYj9-NksdHoP9t5eqvVxK0J4oKocZ7ecP78PT2_yo9hf8QTw2KxJKUrZUvX0Mn4kNi-j5TFU0Fej6Qtuzyc2aImYL-e8PN9U1NuEV_KRbC4z8JULqmdhGDHWMP9FKdO1Le6HVwYzi2EW4dXCireGA3eFu0kTzlWlmpKO8VwAnW1jTwQUbZpV_Kf9gyZskRp01nHI09jsCb1jfDHIcANMSn_K0AlCwyhq7RHCKmtJM9iCLje73a7_3x5ria_ceaKHtbNK9VaW3hyZnOVkKOGxqyfzblIiEE2FH5q1iDYE5gFxQV5wNEkEpYCTnetYADz03skkiOjKEh52fPVIZVWt51QVVNcB7DOEYXOlDRrVlc2q_CLZrh6KYLicBki5dsfuKeJmKFDriioefuupwtXrIbdz8qswc1w2ZX75-rVskqegL9-n7sr_kb5EPhr99zWyw7_LruJkxSiHRfAKdEUvi5ZvblxY070gS5F9MfGZVYLZGBL3uy3RIKFTIhqqnEEwJahMM0FfPDuBqfPU6Lc2ZXo_0A-_J5KkqwiF_BTSA5eq1XKWo28roe8B-gX33WpPvnTcz-Q50r7ZIfbW5GFzaSV7LXJGc3NojhojnifGB7Y3RgdwGerpaJv1N9-53yB_lxIWbX6oVJvEhwfvea4E7L5fc5RPGnOZfLTxvAvjUy3t69y2a0Q-jahkv4QxgHulyS9l5AuDLk5CRuNg8K895P3Mg8hzBjXJmnfMQSupLDZyjU9zOrZkiPpZDjMUHL-Wtqk-FIlK3x7MsaDEX9STrbWW0jouNnEVlxSVCyw-OWa0WGMQUsq2pt9Q65qrKAmRFA0LSM49Cmi4VHetuE59Px3YHINvMgyeXCp09-4rETrar9LCIFu8ooeiz4kcbAzLmUVX1Q3CFL_wQCy5tWdu0A75v6GjjpQvT1Jmgq_zEl2W10Af91p2WrWJAodayDTgSxxAJVjTOXILeRyu-CjeVJIsBSuNLH6shZnMN_1f9S52sClEYkMeP6ch0lYEJFt74ndHIrYk5oBxoTvi_2T-LkcNeuknmWQB8EsL6rZpMj1dWJ3bSKmuq23dum1LV-7s_m36ePq4gvFGnwCLh204X9_YMclTVyn2Kv_lyW0dCEhE-0O_K3rrwkWzZ8dwe_EpixRwsjd_3wo4hGHnj98rD32hgzvHFw3JqKuCUdcP_XFybVarl9LOl10H0vc4lj92_d1QUey4ikJU_A43qhS9djoMEAs8cZ5Yj8DBPiK2zGbjTEQYqnY4nYH-mqj_a6qFHMup26CKzwy2Hb8H2Cuo01BLljOZv363eZgGSZYZM00CSqfyL_fjk22UE1FxS4gegTpYPXqxDMmkTl3fpwkfe9KNpI2Ku7JYp2pyt1-_C12r9yaflHRydtXBkPvwy5svwiMcqEKqU-trzNEG_Cg1-fLMp_nxfkuHQlI9azGas4IgU0EA9yZM1cDnvQRfoqg1-pwEdS_blrf2whJ-nL4qxBx42-wRPATHJUjXBVhVYWRbXF_2vfHFs_1njS3tI80yEHTlxWWVzGhpvVDzrHrznjRDbfbuJ1he2nXWCa9K55_SMd5YSht0xkZfuS9aoC6ZGyXyi21fjDufvsTva-5Eys7XKd_qYu-mSQn04uqjzwWkfBALIIh_lbuuXMJIqDrG-SPxo6H3_zHyQwTag2V-wvukQXhu6C_aBEoVfvvmzK8SlMIGxh_wm-KOvd5gV3bmVoaz8wo2GGag8RJINu68EBYLTtWIthvJThhlHkGZrK3uaoQW9g7BstVnOr59UM8o4U1U7LoUPNNDBgBMu-e-TNrvZcnPezb10ml9pQ&opi=122715837)Learn moreReplayLearn more