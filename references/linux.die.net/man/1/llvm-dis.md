---
title: "llvm-dis(1): LLVM disassembler - Linux man page"
source: "https://linux.die.net/man/1/llvm-dis"
---

# llvm-dis(1) - Linux man page

## Name

llvm-dis - LLVM disassembler

## Synopsis

**llvm-dis** [ *options* ] [ *filename* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cri626cIBavueENaCtdEPsYXjiAaoyt2ChwG20pb45hUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3wFP0PQT9GAHSwzkswy3N9Dp7ssR7R3krRnTxvIKdHFfGpro4d6952fPbD7XyxcFAsbL3PQaXFq0qTpA0KDGPdcXCH2hValkv_WmI66riE9LmuvBhK-K0Y2XbXhU40OAK9AAY0CIC1DlrCzLokvCOVK4qL158A2A5T6cLPM8c03eWjhqbLt__SBF052eazshAtxvxqRJfUzCBkiKAcwL2S-4uguuDQAgpZnj9eLusVQrEDsMn4etOU33AbL0e9x8LR1AbRoVzDQtbcvd4BQFq_NZz8OQ8yKrc-ATffhDnutSwATc6OaW2QWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY5rDrgpaxlAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIqr7vgpaxlAMVVkEtBB2xwhhh8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIDZ-UASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIu7fvgpaxlAMVVkEtBB2xwhhhEAEYASAAEgJO4fD_BwE&num=1&cid=CAQS0QEABaugfd3htKaLVetO6-YsuGyX1Tu1Q9xy4mA6XkzqEEkJCubkiMd-tnQ6bRg-l3N04uOVuAtrHr0HRuaDF30m8dQJjtapXDNP_wpQRAvJKtw7adiCFv3hxYDX89uWVU0SM3qwVcHAnOkggHUOv4MLlTkmgkMxBPQWTWCQu3qs8JVIozPV1wnrSJxLxCnpG8shUS2fM02giWGUuq3FH2c5JyzIgOO_XT_pXuuGovNDPSZr2V7UmQ7gEEeAVJOncxlHZCfxc-SfdG_lNcqqDZ0iwRgB&sig=AOD64_3prUrnqyT_pmYtkNwcYP7jFyFCHw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269340%26utm_campaign%3D23535535876%26utm_content%3D805129866607%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIu7fvgpaxlAMVVkEtBB2xwhhhEAEYASAAEgJO4fD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVBFDF-5BoJJBw0DFLxh_GHyLYexgZPdK_ANEtgILUDMsIY3qdxnmXELqOI6LQYb2fjttW_giruLCxRTCy7BMdwkZ7JIOr--nsCqak-ffQZbfMLMAnL9NplKaTXFfM1cfR653QcZFqKxiEtM4LEYWzJx7NsbhbSgF494LdPxysS39Iyjkuu-vW2TxkSaH9F9xY7a_buxcMFJkVG0Q1_9QAIJzVh-G-HDjZP7zAI3kaWB3nYN_vCYrgPAnt5xL3KPhQT5sBYIOZ0heJJp_xucAMaG_Sth3unZX9r33DroD84e5-S9yTYwc4JAdv3DkhT78nxcY01mLENPgGKxx2pnmfIKzYVExWQwe-aONcbalXZLGQxJwS3XmOOth1S77TPm6jcU8VbIijcJgBnxyBVTTVRGxScsYocqhNLcicCbZ0hfsysag7jho_BnfBhUdDC-00myz8yk5cuZwHrNFTq5K3ghW7ne3EAUd-wUgL7Nq2-VPPPVuZCqnCeXP4_I-B_RY7elDKHjhauSqU6zRIOPJHVC5nxRxwLber6Ha6xyYhE20n7mRi1WL6WYJbjo-fq-u0vAv1HMdPKA3tBUZ4VecYqbwNXOSaUKGLF8WItCjJF1GcDFBLcNF4mTcGIwVriWmhrcyORa7wU6vHWzNWBhNJqE74s2uuzdc-YcVN_q09Eg1tLVySx0ulppH4LT196PImgT77muc-Q3MjfXpyhwbiIHdl1vXyV49r8d2bpo6xoFOJNbSSWB6nV9FvJsvOmNs-a5yZtl_wTywJgQ8mpe9uHTlgl7dK8Tp-6lq-Pgpa7k1UzpI7s76KP-d9KlP2J-zi-uYt_W7-CMQEoR2FOUXAPH2W1Nv9-oepCZ4RFpjd454kj1raZaatmRokcL7kSe8v5p6ESsr0Ca-6nCzLbzqAyGTOHcfI8k0D-Q6LkmYfp1a0eSLajdZjIIwkfxEl53zJ6RHm4zD5dG3UgerIqMFR8gEShJyv9mlDTVu-C1Udn-6ovEvpjRCgBuRrqkeqe2D-0G8DJqud-OfeYo374ZRYnsPMskXjtkPlZHwWmKgldZ4saL5jQEwLjn4M7VpFzVWoTkyaENy540L4y0VK_g6X6LdYI3J7kIZKxSm-_HR-PrVGyBSoau7qlqDdNbAzoC_0OnG5f5XSWpzlM_Xu7nb-z0vX2k1eYGYC4mpzf4K-Q7UeVlpzGdmD3BFRRRcScIK4Cn-6OBVI7WuCybqUUDxetAScdGuDkm2xqBZyK7ZorbCSqgUPLH_F-LTDmavWWSXzjh_DVrcQEmTTp4o6CsxsjbrzKepFoezXj9okxZs6Y8FIu6vdL0HBAKul37aTvHg0CuuJ32Upl8MKHYdhFwFRhI7jKV4XcaNZJgosM80FtMdAgaoaakcJMo226e342B32H78sZAQfq5crokkG9n6d13UpBiYIb5nK1XaY_cMbqXLmO21lBx068d4V75ZEYpmEWkPu_Owdbj5Z0yeKta_L20XGMeumIm6oSowXEO44VOJxL-vyhROns7W6df-pOmWD2CtnIUNO1IgSNUZA3OubCkCLI_I5EMmVM7IgDNgwvj3pw1PQjg7m8LterewDZvCzZcM7dQr5IkAZqT1mm7oc4DkNapnOmW38kTCGR4OiKzVM3jkWGS-sTrLyYdGE1JGiy_FCgc0Ci8P95QeDP06E1eL9FkGCdpdLrbtDAmg8pr1GCv2A9aWWBibdHBc8iFcDt6ROblF8Skwasj8rbOeOWNKVVmZqST7b4VdBEJp_jeE8UbGn7CYNu17VmbFE4AEfNhkW_Lam9SNKp-n_eRAE-PCxZ_-werwKU003XzpaDSF2184VIGUsbkQWc8WeS-v0VKDeUlieLPGzBXhn71BRWAydNJGVxhGr65RFvoNEeNRM38sbIDhZMjfmLRyT7_dSRw8eszBK_CVu5MlCDHCi9uerZlAgxDKmco1X3Vjs-8PqPxixEETqlm8wbHY-NtoF65-JEzWJ18dQ_aKx_U4XdxH--Xw-9d7MmSFUQKns-dBU1EyUPTnSUskNhlApGr1_gbXdVRIrQUuNi5L7e8tCShLaGzvr1sOoT3nqSoMCm7F-Q7TW2DbUonBPGZs2bIw-9KuJ2StGTQ5dcyBQEpEMwnX8C4qn_G_3Y6JUTNplwtXb7sA830Wht-29IjJfc5mg1DotPOVwvfy45DAKCZW3DIG06-9qrvRf2pSwABAFhp7y1StLw30tXpiuPJw6dv9Lsv1W6tuw3lrj49CJ_iNekzKWgiHiaR4wsouV7VVV-XQrTtaDu00fRE20hk1a0oE2R2Z5p47Dr9evVFWf3SdHd5GCddaoejU5Btx6Ex_BHcIPavo2lJAnr7GVSXnOnn1FQDDfRWX0kyQ&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQCr2lEwjsmXQq4-5T7mySMCJdvWWBX7huvG3VS6s3SO3VP0AM76gwZHWXWVvcPBQd3ZJej5WnRISY_1Jpl9GbcAtgG4g)

The **llvm-dis** command is the LLVM disassembler. It takes an LLVM bitcode file and converts it into human-readable LLVM assembly language.

If filename is omitted or specified as "-", **llvm-dis** reads its input from standard input.

If the input is being read from standard input, then **llvm-dis** will send its output to standard output by default. Otherwise, the output will be written to a file named after the input file, with a ".ll" suffix added (any existing ".bc" suffix will first be removed). You can override the choice of output file using the **-o** option.

## Options

**-f**

Enable binary output on terminals. Normally, **llvm-dis** will refuse to write raw bitcode output if the output stream is a terminal. With this option, **llvm-dis** will write raw bitcode regardless of the output device.
**-help**
: Print a summary of command line options.

**-o** *filename*
: Specify the output file name. If *filename* is -, then the output is sent to standard output.

## Exit Status

If **llvm-dis** succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.

## See Also

llvm-as

## Authors

Maintained by the LLVM Team (<[http://llvm.org](http://llvm.org)>).