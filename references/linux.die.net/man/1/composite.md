---
title: "composite(1): overlaps one image over another - Linux man page"
source: "https://linux.die.net/man/1/composite"
---

# composite(1) - Linux man page

## Name

composite - overlaps one image over another.

## Synopsis

**composite [** *options* **... ]** *change-file base-file* **[** *mask-file* **]** *output-image*

## Overview

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWczqIAAiKgrci7Nc8Pt29t3t8LlZyqSqnL_ya57Zuq3eH9pa5lDAPhaFwIj122PYrQXorwnTmdGjoCdGyM1K9r4INPNf2odDAIpaMj05mkHnlUhBAqZRKQSfEDpLNTeW7J64IqxVLiqLk0Lqf8jIa4Pf-mHnWcSQwRZEbbUwvs7FmYSjN8VjbEzPiPtom5cvBXnSnGs1PVjTyU8-OrG3I9cGyyMf1MPEfUu08W2ThNLVxRXUFZ68BAwHU6YrZjJ9ksQHqGp8DROKb_Wr7RRt11k5gZtZcnoV3_9RgL3gTFGDWSD0CpcEP2HvmM8EQ-0AUd99Lk_6oAPffTJahGMMAzy12QzD5tEdVhf3h7TfqfkFOo8oy7-5LRD9QqYA2wzvGXx1b-ZlahiL7WVr96Rr7_TTmQVwV0kQBCjCk2U8fNKEDiYNHepC2erI-Qjp6bo4GBjueCF1CJ0Yz9a71ifY7Qad9vouz_9BysqTT9bJTkGNODd5vLZIZJWmGFGI936E-BobrEf04JD5iDxDZtPsuNDvovhFvi7wLaTDxjHPh3-g44DauSxwk31RAmFLkXJw2zVWsLevPEKAflMwi2RcV4i2WSK8Pl8-fsyEmMIwAEGfuDA3juiy9YGYEKah0koPrJIKByZASLjkq44s7XBk8CU_0BES-dRhGxRjhuIw9BqnOUt6_j848emTQkblBTeUu39qEl1nM5pGtiFljlDWI0fC3I3jgy4avozV45FfgylMFSIYcpBi9vFMK4TOOxvr_13FG8RgxbovBH8_JB_lUz7trxF3BHxUqHzJZoWONf1_w3AsSFbe5ig5afsPUh-q3f6cLjQlOzgCiODsFFOsKl2CQBehzY0uVNv3Vu1MBtPVaP8EnMjAUlQ50uiY3-nCA53i9ZJNc9zZsVd27ZQfffsAZ1_COCjOoJMFvFdRKA_4mcWML23chuBPMae-bLAkPVeBqUX5jS-q-KndyA80DL8HDA23wmqKOg4Zp4RzcNg7X0VbVH2RTfu9BVfMO5nnPDX0jdLIzkzhb5CVMFtholyZyaDA551D8AqGZuNPd7ukq1-H_NJ2k8PMugFijkoeDRftDxf06TgwQvQ41hLyjPRWBvw6zBC45mVnEkwvo1hG5DPFwUSc-u2265gNPjVqmbGJQf26icUNDnlsUSgE6nJ1UC-WfTebPeYkAehC715FKhROdEQ1s9fs7We4ZoMN-PrFL4H9l1X654p32O-94rPAyL5_IB5Oi1YBvTS65sNURqMHqEBhw9uYPqqe3IN3v2EsBNCg7BBE3S5HJtGDptEZFFBUBH11xIm-hOgErMCAURTCWcWh9-pwb6v46MIoLUUtf52Oyj3EG5dhWi4hSFmheST4l6ZDf7gcq9PcS10D3yfnhob58MQTc4DxFodXHKvsKsz3qNVcQEaIeXyckZORCVIa1xlyF1FBiz7LlK12zR240esxOnE7zOxBDCnfTlJuI2KA594-FStCpfdPUX6zt3gOZJfRn-v7cqZc-8JpjGxTqEuvsTjT7B82x-d3iGTioNn0TODEjJWmMx_HmKzOW-4EqS9Mx98sMqq1tBSxC05MBVbBTW7bc0TbU_COXXpQYX1_I8bDf7Ro0Rn2v6Y7kqmIwLC94kYx2zuJpXZswJMk2DYuZtFHv1zRPB9E04HDvZMBcWh5alQuyrCD6brLCbr7hGRrwLowk7C7nycqPRaEiqcsy9GaVMXP3XkttZvVfpt5XLS5XcrXe9FX28cWF_PwSIM6R410vErX1y-G4nHdHKee2ySMZXsS4RB2Rgkoq1kLaxn9XUJnnmMOp6TZCSbzhyXwiomK26QaIKmuflxh3_joIv47M9iCITaWze9anoPAYFrzYRKQnFTAnmPtDT7K5z5LkgHGNjV8GpVQvx3qwoho1TCeMpkqaLC2LhWMquQBPLUxviE4dqjWm03N7WVrfJFBYCbX5mP1Lysg5uSGkCQiCR-_b5gvovI2-bdTqJzM8T15cofNQmZ5hXr--xZsntFjOJVVBrkjbfYQg0-HDWiuHvoXOV8GbjgkS8dkD_ljJnwcEwQt7xUKAl5Aq6BQ3h8-6oQCrcBXYbLQZ5qwO5cCliGCsfsXZPDL8CrOorDsdyPVrl_TSFwo4GNVOemdVvGO8qv__bOkxalKiY8ld3mgweQN6bnjwAG-8wgdvDqvq0cCT8b2eYABbbvBX47SQlemFSEgltIUo7QMCptKVpzIDOjPW7UqzpfE9F1-wvEb62r6Xe1n4y4ZPVuLoubuiXtLQwhbxfSlGuw3b0DLnV3PTMwMEkvx7vKvyiWfUhkNXQGk1ZcWSjYYxs2-iBtzfKyGSWJ41SVNfxfzM9RFwipOPyRpRotoQBT4N9XgWL8dUPOI0ya3P8o5zg66AxBTlrelPPVs7LL7gfsHfvbml2Ib6843jhOY1r7fiQVnRX1ys0VMr1lHUIL0Fr447WMJvDAknAchMqGaU&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQtsE8Keiid-EYwctp8OyuvzWyd7Pih4FzovdRiJV0ti-hi4GL4zWUnaT_xAp7oWQWG64s60RZ7wVd6wyhg4vdFPjiEcg) The **composite** program is a member of the ***[imagemagick](https://linux.die.net/man/1/imagemagick)** (1)* suite of tools. Use it to overlap one image over another.

For more information about the composite command, point your browser to file:///usr/share/doc/ImageMagick-6.5.4/www/composite.html or [http://www.imagemagick.org/script/composite.php](http://www.imagemagick.org/script/composite.php).

## Description

Image Settings: -affine matrix affine transform matrix  
-authenticate value decrypt image with this password  
-blue-primary point chromaticity blue primary point  
-channel type apply option to select image channels  
-colorspace type alternate image colorspace  
-comment string annotate image with comment  
-compose operator composite operator  
-compress type type of pixel compression when writing the image  
-decipher filename convert cipher pixels to plain pixels  
-define format:option  
define one or more image format options  
-depth value image depth  
-density geometry horizontal and vertical density of the image  
-display server get image or font from this X server  
-dispose method layer disposal method  
-dither method apply error diffusion to image  
-encipher filename convert plain pixels to cipher pixels  
-encoding type text encoding type  
-endian type endianness (MSB or LSB) of the image  
-filter type use this filter when resizing an image  
-font name render text with this font  
-format "string" output formatted image characteristics  
-gravity type which direction to gravitate towards  
-green-primary point chromaticity green primary point  
-interlace type type of image interlacing scheme  
-interpolate method pixel color interpolation method  
-label string assign a label to an image  
-limit type value pixel cache resource limit  
-matte store matte channel if the image has one  
-monitor monitor progress  
-page geometry size and location of an image canvas (setting)  
-pointsize value font point size  
-quality value JPEG/MIFF/PNG compression level  
-quiet suppress all warning messages  
-red-primary point chromaticity red primary point  
-regard-warnings pay attention to warning messages  
-sampling-factor geometry  
horizontal and vertical sampling factor  
-scene value image scene number  
-seed value seed a new sequence of pseudo-random numbers  
-size geometry width and height of image  
-support factor resize support: > 1.0 is blurry, < 1.0 is sharp  
-transparent-color color  
transparent color  
-treedepth value color tree depth  
-tile repeat composite operation across and down image  
-units type the units of image resolution  
-verbose print detailed information about the image  
-virtual-pixel method  
virtual pixel access method  
-white-point point chromaticity white point

Image Operators: -blend geometry blend images  
-colors value preferred number of colors in the image  
-displace geometry shift image pixels defined by a displacement map  
-dissolve value dissolve the two images a given percent  
-extract geometry extract area from image  
-geometry geometry location of the composite image  
-identify identify the format and characteristics of the image  
-monochrome transform image to black and white  
-negate replace every pixel with its complementary color  
-profile filename add ICM or IPTC information profile to image  
-quantize colorspace reduce colors in this colorspace  
-repage geometry size and location of an image canvas (operator)  
-rotate degrees apply Paeth rotation to the image  
-resize geometry resize the image  
-sharpen geometry sharpen the image  
-stegano offset hide watermark within an image  
-stereo combine two image to create a stereo anaglyph  
-strip strip image of all profiles and comments  
-thumbnail geometry create a thumbnail of the image  
-transform affine transform image  
-type type image type  
-unsharp geometry sharpen the image  
-watermark geometry percent brightness and saturation of a watermark  
-write filename write images to this file

Miscellaneous Options: -debug events display copious debugging information  
-help print program options  
-log format format of debugging information  
-list type print a list of supported option arguments  
-version print version information

By default, the image format of 'file' is determined by its magic number. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify 'file' as '-' for standard input or output.

## See Also

***[imagemagick](https://linux.die.net/man/1/imagemagick)** (1)*

## Copyright

**Copyright © 1999-2009 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/ImageMagick-6.5.4/www/license.html or [http://www.imagemagick.org/script/license.php](http://www.imagemagick.org/script/license.php)**

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXya3ZOGntI5ZN3sbUljHWFuks-lGgbHcimy5l7ez4SLKMD6l5GiKj3aiZ3CIO1tkODhu3P0UlKCzRTHY0nHh89qDRPuKBqMGwJHMUPM4sFRnoOiHcs-WKImReGLoV-qHTraC6CPIFOgHJD_rh1LM6kz70_tbRNuhFAdIUf4f0HBBmMXmNs3RbPmSE_AWBV6jtcNHo7hlMBNC0dXX9VCbq06CXkqeGoC-tBoDgQLVQzWOZrqR1I2RBtF8wbaBuUj8kOv3LzXLpZsj_ma3TTEp1zimqN22cXNwRhKVlBACw21h-B9R2TYFi1JhBZctCKV9m4Fc55LiQScfmg-_V3iSkLpttCEgv38s-r_mpBenrUz1OTreYqy0z58cOsIiTKeuO4dxqAITsBsL6icOZrvetjIrkKIj8DXKyTi1qyu8vXc6UVFAnEJRaJO5K0CHVnUMxwoDGThwZyX7cD1QN-VktgLo7oX9aeH3IZpLu8wKP85ncgnG0QKIlNyGjg5PnMqYrLCvRiqKKeZEe1Yg91yl4IkfLjkT6t_C7dMTZEfWzAkg_fMGhOx7tT06SMb6zeSPLdqkOWue3A_ZkRjeuqAGbeqlfNVzHqgax-MbatnSZI6Dnsx5HigTcJ_-517bWFcv5u5ojTAxN4JPrlDpxzU2nGv75KpK5ihaatdKa64ZOIa98iNWrbKbCNfugntrCIskKuhqKxlfWJ0L8auigVvUCb3wSu-AxYKuv9rhM3dcbnMHe4-6Jt2Walyu7QUIaqK31tDYEUQbWRpOFh6DMPV_eS3zmE5xQNlKg4x8oiMMoiog9qHVaVWls9UEr4aIb3yR864ye1Q1MAmU-feUuFvBS7Jfpv4loLLB89y_X8gCsp9852lDfvNnfzC6D61suorkZxifwYkoghJREWXJHHf9M4oLVypANXhblEWQWrVSKoBOdTWE8H0g75j5R8U_Bkh3uToAfKy0pAlhIC-jhnt62_Gacj_6qlJkIq5rccpn1gkLB0bKQ-nzMr3_EsRQSrCqkKoqCm-3Mq0VOQy_6wJPVgaVNDNymFVnPGvSt3_zAwG_DMfTuG_hvbpsVRv7AsK-XsBAYbKoMbcJZslKGgm0nTR7MWo6OkFmmEn2wLTpCIsrglgfNaIUec15Bc0Bu108fuc9dUJ8uWzGe9c3vr87lVw5tUBMfKygHKllFad0LK5HZFSybHgUB-NINKJj8xG3DcOdFmM-e6IKFX2fZSwjEWpRKevdYorYorW5Fe893lUH6O43Aek9zm0hraeu5mWNeQgloEV7YLHDVmtH6lJtuSEiGto8W5N-670banpmgU2Xdn2xeM9fyGAQxMUK5_q64rDzoHCaAuc3xbpuRWwU9d3Y7fxAtfuXjfUoEIJjgXLhKwim6JlDLteqYRuRbdx3cE_KuWeOOUk56QGUWPe96yQycy0kglNXobxQRL5RhnzWD4ieadbHjka8dnLrQZhzCPJyM7FVYoAEZ5nOUGAkaJ_bF5_n-gEiY1uyB0Fae3OPDKdEk003YQLO3VhrdnVfFiEn-l2Q1JCbtEUpz4hmXfULLGfzpGCvh-wK8uj0pkOA2zLLYRq3roW-sTucpJQxrvjVV8JRIsFeHE9u0Pzxn0ZohycW-pfeaxufbXHCnRqIGR3ylBF2_4tJi0rWuiDpmYQnZfZ5mSoWjVeA3YvjkTnXcVMycrQHVprTvrEXkVBHSAwFdV3XEeB-vPFHdANpfh6B2J76gCsnos0cmtM1Owotmkq6RX57PBE6Z0vH3MzkIrdPINYkFHfdstDG-cJj2jJOqSnHKtuWbWK1nk8fJ-wWgHzMOd8y-iFr9GrsNYxUgtqEII6s3_6DpeY_ewCSOGU4K-b85NwtpuTmI0UlOs0pKHKTbDV1P59H1giMP2FWsIabXzWjNbZKuKS1agrj1G9e4BVGUkNdXLnApLgMPRpsmLy3hXq_tBV7fLnZDMjRy4UWSnjrQXe-iOvmXVXyccY9qD5HW1VkkQE038tkSl5lXTA3wVQuygeNvRrmBlkHOZfy72Sp4Y5KyHYgU7EIjBIGVYQEbGxKfh36hqJrRjvYaCjjK8PeA3IS69Gu-VLWG0hRpdT2LjDX7CgXInS1fAxWVbWyTOCAxJrjM2gVV2f_yfniK_btrUvdLvOb4xHu6k8POtNbvyI82jqAulL-50N6gXGJKD5JP5yXB709vpywyHV9dzmOuAcEe2-9acJOP058BL9PzaBBNZrlO7HvM1kWXS5Llmb2jHLIOJjBhdRRMDdaTrseNtgn_h3w1OD5kvV_2r_EoCK4YvrMVo8nzjWbVvY3LuYHCsFwYg6lsWZVhFQjSfUavTAad53vhvblqcMvMLKwsfoWv4oT5QsgBLceic-Fwzf2XzbpEPofF29lZIUOV3I9R7Zvp3xBXIGs-f8K1k90xXqlJ6vncaPTbv2esq_CM6W9wWLJUeV3SBSOfqpHF55_8FycFv-pQGXkVMIccsAsdaJDIwlPAKRU5y12OLkuMQI_SplDuoPGW7sVXM6aZ12X6-rA&opi=122715837)Learn moreReplayLearn more