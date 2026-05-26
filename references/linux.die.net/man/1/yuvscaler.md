---
title: yuvscaler(1) - Linux man page
source: "https://linux.die.net/man/1/yuvscaler"
---

# yuvscaler(1) - Linux man page

## Name

yuvscaler - UPscales or DOWNscales a YUV4MPEG2 stream to a specified

format

## Synopsis

**yuvscaler** [ **-I** *input_keyword* ] [ **-M** *mode_keyword* ] [ **-O** *output_keyword* ] [ **-n p** | **s** | **n** ] [ **-v 0** - **2** ] [ **-h** ]

## Description

**yuvscaler** is a general (UP or DOWN) scaling utility that is provided to allow conversion between different video formats. It reads in a YUV4MPEG2 format stream from stdin (such as that produced by **lav2yuv** ) and outputs such stream to stdout (e.g. to be consumed by **mpeg2enc** ). The most common use of yuvscaler is to generate input suitable for MPEG encoding to VCD or SVCD formats using ***[mpeg2enc](https://linux.die.net/man/1/mpeg2enc)** (1)* .

**yuvscaler** will automatically take into account PAL/SECAM and NTSC format, as well as widescreen (16:9) format and interlacing. Use of yuvscaler was designed to be straightforward.

## Examples

**VCD encoding:**  
lav2yuv my-file.avi | yuvscaler -O VCD | mpeg2enc -f 1 -o vcd.%d.m1v

**SVCD encoding:**  
lav2yuv my-file.qt | yuvscaler -O SVCD | mpeg2enc -f 4 -o svcd.%d.m2v

**Encoding anamorphic 16:9 as letterboxed VCD:**  
lav2yuv my-ana16-9.eli | yuvscaler -M WIDE2VCD | mpeg2enc -f 1 -o letterbox_vcd.%d.m1v

**Encoding anamorphic 16:9 as letterboxed SVCD:**  
lav2yuv my-ana16-9.eli | yuvscaler -M WIDE2STD -O SVCD | mpeg2enc -f 4 -o letterbox_svcd.%d.m2v

**Encoding anamorphic 16:9 as letterboxed DVD:**  
lav2yuv my-ana16-9.eli | yuvscaler -M WIDE2STD -O DVD | mpeg2enc -f 8 -o letterbox_dvd.%d.m2v

## Options

**-I *input_keyword***
Specifies input processing options. Input options may be combined by using
: multiple **-I** flags. Possible *input_keyword* s are:

**USE_WidthxHeight+WidthOffset+HeightOffset** to select a useful area of
: the input frame (all multiple of 2, Height and HeightOffset multiple of 4 if interlaced), the rest of the image being discarded

**ACTIVE_WidthxHeight+WidthOffset+HeightOffset** to select an active area
: 
  of the input frame (all multiple of 2, Height and HeightOffset multiple of 4 if interlaced), the rest of the image being
  
  made black

**-M *mode_keyword***
Sets the scaling mode options. Scaling mode options can be combined by giving several
: **-M** flags. Possible are:

**BICUBIC** - to use the (Mitchell-Netravalli) high-quality bicubic upsacling
: and/or downscaling algorithm

**RESAMPLE** - to use a classical resampling algorithm -only for
: downscaling- that goes much faster than bicubic. For coherence reason, **yuvscaler** will use RESAMPLE if only downscaling is necessary, BICUBIC if not.

**WIDE2STD** - convert widescreen anamorphic (16:9) input video
: into letterboxed (4:3), generating necessary black lines. Note that for MPEG applications if your *player* can properly decode anamorphic video you may wish to leave the video unscaled and simply specify the approprate format during MPEG encoding (see ***[mpeg2enc](https://linux.die.net/man/1/mpeg2enc)** (1)* ).

**RATIO_WidthIn_WidthOut_HeightIn_HeightOut** to specified
: scaling ratios of WidthIn/WidthOut for width and HeightIN/HeightOut for height to be applied to the useful area. The output frames that result from scaling can have a different format than the output format specified using **-O** **options** (s). In this case, **yuvscaler** automatically generate necessary black lines and columns and/or skips necessary lines and columns to center the scaled image in the output frame.

**WIDE2VCD** to scale anamorphic widescreen (16:9) frames into letterboxed
: VCD format (equivalent to -M WIDE2STD -O VCD).

**FASTVCD** to transcode full sized frames to VCD
: (equivalent to -M RATIO_2_1_2_1 -O VCD, see below).

**FAST_WIDE2VCD** to transcode full-sized anamorphic (16:9) frames to
: letter-boxed VCD (equivalent to -M WIDE2STD -M RATIO_2_1_2_1 -O VCD, see below).

**NO_HEADER** to suppress stream header generation on output
**MMX** to use MMX functions for BICUBIC scaling (experimental feature!!)
**-O *output_keyword***
Sets the output frame format options. Output format
: options can be combined by giving several **-O** flags. By default, output frames size will be the same as input frame sizes, as well as output frames interlacing if coherent with output keyword specification which prevails, top_first if not.

**MONOCHROME** to generate monochrome frames on output. Chrominance
: information for the scaled pixels is set neutral (white). MPEG encoding of black and white video will be both inefficient *and* show annonying chrominance artifacts unless this is done.

**VCD** to generate VCD compliant frames on output (taking care of
: PAL and NTSC standards). Non-interlaced output.

**SVCD** to generate SVCD compliant frames on output (taking care of
: PAL and NTSC standards). Top-field-first interlaced frames.

**DVD** to generate DVD compliant frames on output (taking care of
: PAL and NTSC standards). Top-field-first interlaced frames.

**SIZE_WidthxHeight** to generate frames of size WidthxHeight on
: output (multiple of 4)

If VCD, SVCD or DVD keywords are not used, output interlacing is taken of the
: same type as input. By default, output frames size will be the same as input frame size.

**-n p|s|n**
: (usually not necessary) if norm could not be determined from data flux, specifies the OUTPUT norm for VCD/SVCD (p=pal,s=secam,n=ntsc).

**-v 0|1|2**
: Specifies the degree of verbosity: 0=quiet, 1=normal, 2=verbose/debug

**-h**
: Prints a summary of command line syntax.

**Note:** The most useful downscaling ratios are handled using dedicated optimised scaling routines. They are:

RATIO_WidthIn_WidthOut_2_1 => Full-sized frame to VCD downscaling
RATIO_3_2_1_1 => Full-sized frame to SVCD downscaling
RATIO_1_1_4_3 => WIDE2STD downscaling mode
RATIO_WidthIn_WidthOut_1_1 => downscaling only concerns width, not height
RATIO_1_1_HeightIn_HeightOut => downscaling only concerns height, not width
RATIO_2_1_2_1 => FASTVCD, slightly width distorted (real ratio 45 to 22) but faster
: full-sized frame to VCD downscaling (-M RATIO_2_1_2_1 -O VCD)

RATIO_WidthIn_WidthOut_8_3 => specific to WIDE2VCD downscaling (-M WIDE2STD -O VCD)
RATIO_2_1_8_3 => specific to (slighly distorted) FAST_WIDE2VCD downscaling (-M WIDE2STD -M RATIO_2_1_2_1 -O VCD)
RATIO_1_1_1_1 => copy useful input part of possible several files into output frames

## Author

This man page was written by Xavier Biquard et al.  
If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: *[mjpeg-users@lists.sourceforge.net](mailto:mjpeg-users@lists.sourceforge.net)*

For more info, see our website at
: [http://mjpeg.sourceforge.net/](http://mjpeg.sourceforge.net/)

## See Also

***[mjpegtools](https://linux.die.net/man/1/mjpegtools)** (1)* , ***[lavpipe](https://linux.die.net/man/1/lavpipe)** (1)* , ***[lav2yuv](https://linux.die.net/man/1/lav2yuv)** (1) **[mpeg2enc](https://linux.die.net/man/1/mpeg2enc)** (1)*

## Referenced By

**[jpeg2yuv](https://linux.die.net/man/1/jpeg2yuv)** (1), **[mp2enc](https://linux.die.net/man/1/mp2enc)** (1), **[mplex](https://linux.die.net/man/1/mplex)** (1), **[png2yuv](https://linux.die.net/man/1/png2yuv)** (1), **[yuv2lav](https://linux.die.net/man/1/yuv2lav)** (1), **[yuvfps](https://linux.die.net/man/1/yuvfps)** (1), **[yuvinactive](https://linux.die.net/man/1/yuvinactive)** (1), **[yuvmedianfilter](https://linux.die.net/man/1/yuvmedianfilter)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C3YeQJGICaofpKJGgjeYPyf7f8Arq-9uEhwGx0oj1qRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE4wFP0NMKPzEQ0UECMmOh4ErZCOzYHIlkm4ZIT9Mtm4Os6N4az1mA0J57omt9pFtlP5d3zgmGm1Egl9BGQOlIX1CnobMtCCFx8jwab7GY1iRFpzw7Kcupd_HqiySKyfy_yT26MMG_z2iIGhpo2e7TbCbh4qqHKlQRD8ngr_PtsDi9Voa4ARLkSVR9a10sBV5MhGraHHpl4UIjedbL3KeA-XSr6eyo7kbFtSxVXpynMHXl3OAOpkzplqufAdcVLeTEHz3mHOwl32vIimI3iRMa6I_RPFchz6K9YOlS6I3ukqklRN4jXMAE69ec2cgFiAWag92TV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMr5r_CtspQDsQlWqbjMGQa7mIAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCN2OsPCtspQDFRFQwwYdSf8XrvANAogOCdgTDdAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjkyNDY0NDU2NDRQBroXAjgBqhgXCQAAAAAQR_RAEgo5MjQ2NDQ1NjQ0GAGyGAkSAqpTGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh4uw8K2ylAMVEVDDBh1J_xeuEAEYASAAEgJmv_D_BwE&num=1&cid=CAQS5QEABaugfZDG6MECSq1t2BVXF5Z94b8oSzYmBUFsRbbIEkCdk7LOid0XaB31acRg9jpXycrmGujULJ5r3EWW46eLrev1bNYr0xABMg-_02k8DV016kUey5QL9VylCTQLBypMOrnKy4I5yXkg53Vhbf5blSE3v19YUL8BwV83QNXKCG6SbQXF1_92t2bmHOPfjAK93V1Mb8RWE5ar11HWKiOS94nXax3l3kQ9S7f29cp0SW-IV9lMMWa6cVwB_2UuF9-pC6GunCyeifahOoR3nxq6QONhfIVTKnwoRMXnwbG0GTmyhGBIGAE&sig=AOD64_2a1wTDFHXugOMlX6iZ35qUbVCGPg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313161195%26utm_campaign%3D23395254682%26utm_content%3D789432421839%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMIh4uw8K2ylAMVEVDDBh1J_xeuEAEYASAAEgJmv_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWa0XOBSX7XPeROvRhmMfipznZP7wYSVNHung4jSiTdseZ9d7UheCzNcyuIY77TWQow-pplE4nNPteR6BDxJkHuWs79AB9M5kjwVeRCnkYU6w5No7ymiy46pkNFeGJBjY0p-OgXaF6DKtAGOysUjqbPjB835y2Kslaaz6E3b9ajyR7GgLJP5EI5tgAW4HoknLdAw8KgU6EUxu4meGxEZndiyOPxiR6wVaLmJvqfpzWxe1ANKsf5QaapVYiGjxsHrTjCcZ110vC2D4p-ze1ddRwNc8jdAPtavwbLXxuxARy30rw8k8Oem9iWr05jxXdjDN80jI5YH9VKPCR8cx1DMRyUZbprWWo8B_ELMj4HwNgHavzjD_CiXkikU4GSD64fHd3zWg7vxgcVy9WOMzmFPUpECFVny-Hc-m3CyCBkuvrhzk-LpKQQXCRpaFQnNmpAqRKINKcY5lnVfhoptcMX72Myd9T5Zp9DA3iHXC5gtBpqHpLRlTnqMgobww9jSKSiaXW7IjvH2VK8aG0iTbL0KzuABprKeHUlibkE1rpQrukPf4m7R8OG7NNlF7ROPSR_yOoB7rDCsYeM5cOdNXRMGMKXGsCWS0Ql5sEm3CpSVTbjoSSuS1sF8oiJagpwlRa4QUBjGupLCz6LK7r2N7t4JjEWn1px-g1XUtLQJr5DEJHlZkNerJJPs_mNK3D9X2sv2XVfzrFhD3yi_SObmyeYfLdPt9CjZIl1FYdzrBjlVXSJsnlJtCVGHZ1DKIa67JQdc5WVvOT1_JyXAmVtQtstLbOu_MRKnxCjAr3jrJdx8Umkno-FKOPkqHb0-HzqyMTFL-zLJGbl519kmrcoz0DhyVtHiLzeh8Tai_fWPbzIt_aaAXwtOqP2Mb7uCSN8spmI9yCxEkLVciqRxMUhy6Lbka7LLjZiw8nyXpnQxLnlY-Rwuuii4DXXwtdnD8474qyoRVfbtJPPjdfUR9GYhmY2fEyM9jsLDrbZnijJcThOtWjDW4oZzed7LseEi2W4O9irnxg4O40S9wGxYKcc3HJa0xxDVlq-K0zIUbDrYJarszYWc4Q1uoTwTkrro0mHo-HNESeR2-0TzIlqT3FHR7U_OWPYj_NPckvvn9kdLkETcfOo3zpi-tAG94W4QQSywdqj9q15spsvGZmzI5wSMP3NNAhcrZXo8DeVhVOeB7UDtWBKRJeXyLhUq8-vKL9pEJMKrT4mF2-1zO9pjjYf5e2MMCfLaVxbAMzCY-T5PmaaYnBJOywflg3tvhjh8Z89EKtAaZviA865RGgER_mVOYniGj0Q-QvtORb9h3xWVjGn3eWJnNRVc5gcsaewSCdxAn7KTarvS3DOBf_dps9z2TZfrgHrphxtYgzpZ-4SwFlNwCahK9LDtP_PxzQCaaCVpJOPaW4dHd2mU-1jjG5fmyv4korYqu8yM5RiMxWjE7ktvkAeN4yMfg4LYSWLyVGwco5cXbKBxEIPuXMZyQIYwj9wyLOCzo2JKJ70jrUiXRkGjGOcICIGjvjX_LlvLYCYg3BwEyrvP7tis6eOMnbv5XaHoZZ3qaZl1Lzg0J95XcZHH7zI4SbXJgjINdjGJxk9pKpTpYmrsAsC0zu4rkAGGQKVLe8jmpi2QqKKFWk6mPwbPfc49gHAfsztocD6rcqG5gvHqvfPSbc7Qf24NywsqIRuTRvUKPPq75-iMy8FEkx0Rk9HFulnRWSztofeNjzpbkl22qOOX6r0pBQAZZv13CWSJd3GSOEnvzyWlxIdxYamUBoB8D9KXAf1ilQ0viin81Gm70QYXYcsKGMjbHAacmk5HZK4GbHsEGHC9CAn7qt_2qXNe7hM9LMfJIiV8uNpgVPDUk1H5gMEyszZylexzdhLLwpi2hUQTlvWSG-IWHMEJA7tBnohkQqsh1wMLffGFq4387gBHFw8wvbBKf1XCdCn3Inp2KpmjNcjsITrl9E-3yQecq900YJE6Mkoc8Z80NDAlUb3wGRu0lbKaFBViMJZGsTNfWAJ-okbKlvqmqlcqpdboCpu9pkmcSxkKMpKSvXCPdJL1VUA7RY6bTu4SMFywWupAh7uSqQ-1s1U1czUi-FcYpKSCYHR2v4vzS8uJhB1-zb_xuusHPoqcTKwmQ_vQtbdh90ADENfiJQes2JjDRBCS_3hikDstDVRhngcwnmlHiPCrkClfjgYs9hLufCKUhVnMpDQUr0vVd54QwBtxSp2HbBiASEjIsfkoxpbR_HNMDBRpYEzoLaCq1_QoyAqHsHcq6urUd3eKY1rEpes9A8fBQsy9fhB85MI5Gai9KUoP1M4_wqTEW9asdbAVFGFwIKMN_I7xy-P5gRjH1E17zgq3FMeFVWEOs91Fzt4MJ_ZR4NnHotxeJs7sxO1LFod3bILbmCRcKnyBUvfEbU5-AZSgXTYAkbuz20sY4Smg7Dci7Jyo8Bg_WL2hfI66yBhTDnkrDTOifNC9-AVfnjYP1ZVuC8eoQbxDWmhepTs-4o-RQNXq-Ud1Y8qdst-2nJe6KQa-ruxh6E0M1kUH9kapbei8a4G4wKPpF5TMIb0ZQYGBzmmmO-OqBmU-E9Z8oJmpmCMa1ioOogNB5HoD_nE5qaWGC5MytA99SKnIqDUlc_wbBHQZ0ugw42AfVHvsZlBkmiGYqV7aCsrDEZ6Qn-RTHaBDWjcGcv6p8U0OwCmLWCgg-P6dbNi1eQZsAUIG14Pzb_ThKM9O474YFcW8UHiD38CUTLhkgcaVFi7nA&opi=122715837)