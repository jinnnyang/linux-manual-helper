---
title: "fstobdf(1): make BDF font from X font server - Linux man page"
source: "https://linux.die.net/man/1/fstobdf"
---

# fstobdf(1) - Linux man page

## Name

fstobdf - generate BDF font from X font server

## Synopsis

**fstobdf** [ **-server** *server* ] **-fn** *fontname*

## Description

The *fstobdf* program reads a font from a font server and prints a BDF file on the standard output that may be used to recreate the font. This is useful in testing servers, debugging font metrics, and reproducing lost BDF files.

## Options

**-server *servername***
: This option specifies the server from which the font should be read.

**-fn *fontname***
: This option specifies the font for which a BDF file should be generated.

## Environment

**FONTSERVER**
: default server to use

## See Also

***[xfs](https://linux.die.net/man/1/xfs)** (1)* , ***[bdftopcf](https://linux.die.net/man/1/bdftopcf)** (1)* , ***[fslsfonts](https://linux.die.net/man/1/fslsfonts)** (1)*

## Author

Olaf Brandt, Network Computing Devices  
Dave Lemke, Network Computing Devices

Jim Fulton, MIT X Consortium

## Referenced By

**[x](https://linux.die.net/man/7/x)** (7) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVx31YYUPN_3xsQqREANGDuYgOgx0t7T6e-MDjJw2Cz6Q100XVVTH88Szt9S_eoPIiPXx5h1tFY85AKgW59qXZKFdUhleb0mY7T9-OaGkJ0KpRuvURio5YZFB2K5o8HVvhWFk-k7y5m4dcjRjN2XqkhuvddHLu6FzcaMGX2NkGoM-ThO9awpfKc56AdscymugNADE6zVoDgrde5edD1wS9cFSBfI-OElsUsT_4YI_YR2GdoWq1ilYUqXv3O1ZP9wBduM56emyCLVXaMTMedTx8z9TrFONLxd5O7Uv5-LItQiAHacCJXcA3wMrPBxCfwYYxwmA9lqQXFr4XevRUNL5gyayppe4R_jgmAYxpGRYeYX5bfWGWHd5z5lBNRe9tkHegzTi8b1IG4v5wY9UFCjE3vwk5JwlL1K7jp3Ao9xjWnI-reEjdT5XkDQaugXYEWDASZeGNyFw-10MjGDk46gaPH9NKZJMo23WV34luFToDHCeIFWTDHABU2fpcCBEiIkHJTYy0mMFv1GKNAGDlreIIV-81pCFehwGVdT7FGHaVADfSzIi04DuB4ufQvVIorWZ-FzmVm7LDitMgUPUQx8tnswJs7UdDsxFXhCLtpYlT2sQRJCS4wC8OcSXVVQJ_R3TlUngsMqGGEljI8I2UjMfVtDiozxxpL2BYsMgJjDltnScTlp4C-NokJ0HssmjtsrZRPaMCrFdVIymRSRavNtMSWJS7lxXcihyyBii2R3Iq8fOVwo2ZzMJvrfc1m23jiykysmydZPrykIgRLvQIShELBpjCHWRnMauAvj6pofXhqzMleYmfc8z0KrEm2Az__XrGF5TyYejTPFwW7te8MTcqR8U6KlB2Sdhs9Z8EDSdwNPAWD46RVpsPuXFb-Om1sjZvO4jNZQSVnZi4nJG28OMOzfCppzoLtB5RrVOY9TLbMqN9au42ha33fzWBhks0X2T7auL1_ceNoj3fKVFcXsmmcphzkbucHrpUaOyLX8G-9FfDMZhLvCjL1x-DnBSMg0VYYO1RDQUEH56b_Jq1IoGiqK4G9_q5hl7Z2fYN_cclGiYaZXPWfX2OqLzsPecfluoZdr2aghtfvjwiPwbdJTIilgem2dF7AkukoHcjbqLeODJJHvkMvmQ4JroYHhMN1Nokq6XfV2q0wrOlygA6gnN2rkov88cSgSnopJqYqXqDZt4knJbV5geW_X1l58C18hZjnWulyo_Z7_g_HzTxJU6aJnikM_GP1lw1DG4uBTgj7IO6TtRnIi5yHhejLJhe6X0cctZ0ej9POvQHF4NW_CHWYyqGwp_aPVwHV6xcdrM2hvfvwUVmCKf1V9OgHy-iDMrh9BE6-3CidcxXTyc9FJqrp5IS33hE9L2ZkLUemUxFVjBAHGosmrlfnhTpyExcdpB93ConP1pMHiayd0jy_wjOk1n3j-9wAm3aKfh5w-BsLNUMxQkZt549C9Jl7fA_A5LAoXMKzpcLjCNBvY23-R0vFYUmK4C02twPCdO-VNgeuL-KEC5ZuCaLXW2opO3VjxzaVWWBDE2UDf5kCHV8fvlBp74yFKtc0me30vNxCSRtwu68NIzUKCZA-35AS84fCKpSOs4xmWdP9O_b9ZcAdfsPrw8EJ1h5DagKaYjc1m6qYAuoz5AJgLDPnH-gGZ4__JZ7mm1FfHh29eNQh2Kz72VLbtkKWutE5pes0_kkcTBRgXFuWoETQwrl2ulOZIEhw8rwCeqPPyMyQ_-RGGnrWJIrRPKK6tvPYiCoTUNRo5KEgMC6SZT7AQ58q_j1GYguMGPo0bkaOcD-j1YWSNz5ofEJR5HgKXtuaec6slUrfXA1Qk-4n2VPo1uqJWP0NyMfov6pq8cfHdRihDgEDYGaJf_5CShofbaMuQCwKjCyHQv7uxEPvVBLSWvRUV2ZBTRDJyPcA4WbKqqGb0emztJai5nqR7tjemlHPJVudvsdHLUM2uOnXvSzNjlo-7cIkN397kznuGvMmK7MZhpYEtCUwLrDL4oL7YqgFn3KfdK2cVpmT7ND-4CfTpZSV1cSFvpPBndnH3NCvCjkDaZM8Ex7kVCoz6xZnKHifGJJPOovbERPuPtfnGE2Sl7kAYXyzN964n9cL1FoRCXHwq0EEoOopzqo6mf4_yIso1QHbpTY7oNMfw5TnYiB8BHVdwriJIpqKhejEGl5OJmfRIDXOEkP-qpBCoh1KmcMvADnxwIXThsAR9Z7L7plZEENp3_Q7A75mvw4_rCBxQbJcoXBECEVAlpoiulIzIxSMzk9NeUnN5ruO6_pJdBPUhgtgccxKh4ccteS9T1bAG2OTEgGfjnWALeq7vaF1zekSlTcaMELYBGDQRbUU7TEVaaafYnIVOmdnVMd55RiKVpKFsdYzrPRR1FmWyxjZyf9fmJnkpbtU0CwvYvdLyWi75IdYUq6iVJGl48hrdd8eiNYhbOb1HFfRKma-iC73goPvboLDeQ82wEsvh40gwNqo6J5zuEQcdl2ZP05F_f6oaSTVrmZfQRDFNEhPEzOXWuuZ8P3zLk61SPvV&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS0VXOEV3LzrIXfKd2qBAPNxRC9rONpyA0G483cZVetbj6ufJ2hduKSHXD3LvhdABaKPKsbeB9IrfuulYSXTMPAwIoLOA)