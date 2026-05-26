---
title: iverilog-vpi(1) - Linux man page
source: "https://linux.die.net/man/1/iverilog-vpi"
---

# iverilog-vpi(1) - Linux man page

## Name

iverilog-vpi - Compile front end for VPI modules

## Synopsis

**iverilog-vpi** [--name= *name* ] *sourcefile* ...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CtXUrxLkBaui0L5aZjeYPlbbX2Q2i1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEBqQI14cShLMCDPqgDAcgDywSqBN8BT9Cg-xDmHF-jqLKN_gG7sN599EJb18pw27nFhsKMEmqjWm-nfL5DoZokLdzjyXPWkYPcQslbD-A6tqo7BhCSyXEukaGZMoI_Kj4DtvnH_LGjKYykRuh2BIDVf7m88WjzdIlOLAS5dU4TDSMJvSb6OgYhG72xPXZD1IA2epaNSAyUYtfb2reH29VXE_1-GaEL7cS8_sT5R2_jqtSZ6JQkm4LBD6MW920C7j-lSRGkQswmKEZl18cYjiivr1KGo-W2H38VJDZZPIsXeRwevyfZwuIP01PG-CEVg4mVg9XUpcAEzviFpfcCiAWP-Z3qJqAGAoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLmK6qaNsZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwjNquumjbGUAxWWTMMGHRXbNdvwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAuPUCQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRgCIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6Kbrpo2xlAMVlkzDBh0V2zXbEAEYASAAEgLRMvD_BwE&num=1&cid=CAQSiAIABaugfS0WFaoUGSkGddcIsL7NItBsE5xneBlluPezkAA31DVLBuHvXm-ZK3C4CpL1_MQQkBDtgvrimpDmqtOPAAAT3G-PFbfHdKNeBlgBT4NP5L1H080QhbVJSMjVvVhyVuVlwHHhYlE5LLNzBh_tfDRPBkbjLV28ZQIMVcOQ6UF5ivZaRS4XbTTACOuHU9iadalEcsrJspHrBV5WxYgGqlcxpa7UzlAOF1pGeVyPpRtr-iSiSEgpqOpXB6qwQcgbZmjVMT5Ms5IaD95SvuY2IUu89wfUHU4IxCo80XZbI5NCk9NhrHX1LLnNrdKLqC8efqCcJZknlGr5fvSOrm5j68Qb-r-Sz5QYAQ&sig=AOD64_1BCdsIAtShiIla7ZqS4551HbtPaw&client=ca-pub-5823754184406795&rf=1&nb=2&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI6Kbrpo2xlAMVlkzDBh0V2zXbEAEYASAAEgLRMvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW7e8ZZ7bjKCLV_YGXK_18Ez89EJEyx77XvC0sih9BwWSfkHth3pkq6pV4qWjqpzdzprMwKA7pWsrmX7rQb59zLPa6hKXJUFnhdrHVZ4UC6oCy6f95lVqmqa17UDqob_Npy07RtQDdPUcwGKRUiYYoKI8c7MdFlPaHSF1wT-HrmSaidIgxpVPyewXw2y3-_cBhO83CLXXKpsYob2lilU5MEMCNZA8VgcI9iHtwc4TR30AtHjmmzbhbcHQh7ZBcWavMnpcf30T8swAq2hpWYm6NkV3i86sFtCHKEMX5Aj09i8BVh76sQA1-6QEfG4dMWI4lu0lSism6yl0IYzhmIEr5trzgpCfgjdidy8swEIIh7ngm_MUmGaF-S0xU0UmKMgtu3fHTts0cmwBWlUlwhZDTMUh2OXazjAMYqKDCdN_v8FhUtGyLwXUpFkulGGDuwd176wFMKBDRChoF8-Pg89v95gBtOYmrlp-TIKGD-ph_jlslcFQxkT4KeFxuow6dsuF_CO88Uq7G9wFJhDNQYIk4aDmVLMeZJg2vp9A0jqlc22bpGK8manWJkJo5TCwVBOZfkIIakL47_7inqqB9dqI-Ido8Becg6pp8EXAfC9ColPs1u4AmxqY6HOZMk3BeG8IW4l_ARAhn7Yumf28T_hqrzNWBlwiozUr2-_IEi76Nzgy2mXdZlY8wx41CgEdn_ssAQFq4niM570d1JN5dNMf1SQEWT1LZiesMEseWbdzwEwAqb5O8ATRQyoY41hLcUBgepButBCfEHd4wuOa4BJon34WcXwCkOPhM0r4iaM21vGmBo7jlb3e13usYrQw7Nseg4zZb8vFPWBt8Oxs_upygc7BawiiBUg0FU1CDTiVktYSU5a1aSk4tYYcX0dMC4ytA1cu0z3506z0hvoPJ6jVOnJL0fLVbEn5B1_qrDPegTa6cpwxrX8v0wJTym6UzZFBkjm93fsRimx3nDgZpjKYqt4HJ3Zj87xSozQgwcinsJ9uN6BlcR7upCkbIAQ_jjROIjj7_YVin02nzpF6DXAlq_X7LPc_8Vn0U_K8ZTcyBKjsYt9HewujcGn_Q5u1ba6-Tabnzqj_QcC0hsSz_1a690WLDI-G-MsPbo0qhz6mgCOvhuYtIyxrGS31NtNrYOLzHMl-ub5tJKMqlSSXp331Kt8ToKz5zp4EHCir9oBLWRzcjPILd_zs9rrnUxJ7l6BdQuPkF2RaAARfwQYJ67FZMmd2i-aKsUJEoGG9nzz4nzl4ZMaS0MRiDHX_MujRaKDOk3yvRdt-YSeixkDSDi2mqAxzMoN5mvXLVRS7OYvv3A8hqfHJkSK3ubX83j52OIkl01OjWYlc5d5LquVUJ5JDUEm8XNjCyZDqF9dhcTNRn_NttYFX2rgUh3r9YKw3fZySPQ9arkNNK0fIvOTOQEt9LSN71v5RgERtNcmRJaaf2mM16b5QYkXPx9U3qLSgrBefgn3wQDfARoxklKNn7RdPO7UTgywpyGQMBK711cjEI6mFIkryZA1j9_tvYxsMZSaLGy_KR98PLF_5hdKEBQIHsaqVWb4OQOBnl_YS-G4z3XKOvv4inEhfBjXmg30LQPoksCVzsVZ2CA74rwpqwGkc502f7Gccvwi-zBAIJ9zPlzLelNrJHRPUHG5Xt2t7dSAdPRrBfzdB_IZyoPwyC18cTiwBCLD7S5ZybMC-NBLYgpJ8dNvDtcxG3nZcdafYDF4Q1K0wpHbYofHgJ3hs4kuLB-i2NGfr7sbvlMwfZ8jbAODgk0XNiCRddtwrZSRkKwQq2tZoKt36wYup2ehrO31kbrK63wHJq4Nl-X2iAR-6WYeAACiCARMF34xnkqTVauvZC4-DWAXAvakqTU9mP-W6V0A16zMaca-IKOOH-pGN_T-yEJ_1FXXotg4yJRwLsBUXG8_6G-mUf9DIfKMZAS3l-fZ8dOQKCb7eURYDljmX1kjV1GS9xMEnV22Ct2BztGwk-eYbD51IIum9vbfdpheyeqk-rsCANr6qtqQstgocGE7ZZtEwru96ajHpe3OxKWqGVSWmMNP-hDvnJ1zCFiq8Wt1VKZcCNvkJxcDX2V4BteXC0QvSS8ZDeIGaw_XqfsSx9X1qq4iTk7X2O-sbSSltN1BV1BA6dsOoHMM2rRYIDP04G-r6htiTH_GHW5rPlXxT-Qns6aLyYccfLJhNfslTQloCtOLciEl9Keupdd_EEfl9vZf7FS86_JNoZL-ElsJ6n16GOpYptIzVSDHZp12YSqdEHdMWAB7d1J_xqwRyVIHUFhZ5iAIWebt2V9Obuht0oK4b0leza5nMvtT1hv-wigsaMGzY1r8H5Oi5vYIhxZ1a1AjLHJeZKOuEGDRRj8NX_9tcvFMRaqLREaDLHlV39w9ot3szwBGpsxhKKgkye9WxmLX9ZGXsqd0QsPZ5Hk44v1pQ7kTVhC_hfli3tVePxITkAquRpA5C2jZyfcol5QKOjE0SEILZtP8ck47qq3kb57iANOgJKo9k2mavdLpwtQ7CRYOaRXm4yTZCOSKUXU5EBG7xLGq4plY6m46avDSrHIbQjiNqIi76TGEFH3yEO0qz2dI0mQcXO9CEbFHtXSU0ZrK5xsE6_xYZGpf8WOUO6X6uSx79_d447hqXeI48Tk9dozIqISnoPdyotcV62n7gYvDjj3EEqbGYax_YbKftbAu_FF1wmVzP2waxFElRsX1yYJ8r3nmOw2Y_3GXRYKvSdm88X5a7ry-KznH3K9CGZ6JIwlqM0p3XVn0mQcvsYbbsOvCohkmAYsn3ual6Due9c6nMLL1xqqBsIEWd5KSKYF7xC3ZAcOuu8kCqmOZzX3r38tzAK0Fk-8zIRF7tEXD4BuWCUwS6UKnC1vfMxal_CiI5_tzhxqkZXk_3cWSzslH1Fh-HsA8U4w6ZsosoLM-P_6QDyCEUnpP6XnOAdmMMkm6IumHiyb1DcKPqr3zw3Lxnh1SiWV88nUgAETuPMW3RfAsMZMYDfYHEeAWsR3l8G9yDRvJu8z-mQRqgerXFgK-efdUkrASTP0eddUUpEjrczch-nWCER0ov3AMceYwZekjNIQqvUFQ7XFc4KK4X-t85M6qbCjOXwJQJELSwy-0wH8&opi=122715837)

*iverilog-vpi* is a tool to simplify the compilation of VPI modules for use with Icarus Verilog. It takes on the command line a list of C or C++ source files, and generates as output a linked VPI module. See the **[vvp](https://linux.die.net/man/1/vvp)** (1) man page for a description of how the linked module is loaded by a simulation.

The output is named after the first source file. For example, if the first source file is named *foo.c* , the output becomes *foo.vpi* .

## Options

*iverilog-vpi* accepts the following options:

**-l** *library*
: Include the named library in the link of the VPI module. This allows VPI modules to further reference external libraries.

**-I** *directory*
: Add *directory* to the list of directories that will be search for header files.

**-D** *define*
: Define a macro named *define* .

**--name=** *name*
: Normally, the output VPI module will be named after the first source file passed to the command. This flag sets the name (without the .vpi suffix) of the output vpi module.

**--install-dir**
: This flag causes the program to print the install directory for VPI modules, then exit. It is a convenience for makefiles or automated plug-in installers.

**--cflags, --ldflags and --ldlibs**
: These flags provide compile time information.

## Pc-only Options

The PC port of *iverilog-vpi* includes two special flags needed to support the more intractable development environment. These flags help the program locate parts that it needs.

**-mingw=** *path*
: Tell the program the root of the Mingw compiler tool suite. The **vvp** runtime is compiled with this compiler, and this is the compiler that *iverilog-vpi* expects to use to compile your source code. This is normally not needed, and if you do use it, it is only needed once. The compiler will save the *path* in the registry for use later.

**-ivl=** *path*
: Set for the use during compilation the root if the Icarus Verilog install. This is the place where you installed Icarus Verilog when you ran the installer. This flag is also only needed once, and the path is stored in the registry for future use.

## Unix-only Options

The UNIX version of *iverilog-vpi* includes additional flags to let Makefile gurus peek at the configuration of the *iverilog* installation. This way, Makefiles can be written that handle complex VPI builds natively, and without hard-coding values that depend on the system and installation. If used at all, these options must be used one at a time, and without any other options or directives.

**--cflags**
: Print the compiler flags (CFLAGS or CXXFLAGS) needed to compile source code destined for a VPI module.

**--ldflags**
: Print the linker flags (LDFLAGS) needed to link a VPI module.

**--ldlibs**
: Print the libraries (LDLIBS) needed to link a VPI module.

**-m32**

On 64bit systems that support it (and support vvp32) this flag requests a 32bit vpi binary instead of the default 64bit binary.
Example GNU makefile that takes advantage of these flags:
: CFLAGS = -Wall -O $(CFLAGS_$@)
: VPI_CFLAGS := $(shell iverilog-vpi --cflags)  
  CFLAGS_messagev.o = $(VPI_CFLAGS)  
  CFLAGS_fifo.o = $(VPI_CFLAGS)  
  messagev.o fifo.o: transport.h  
  messagev.vpi: messagev.o fifo.o
: iverilog-vpi $^

## Author

```
Steve Williams (steve@icarus.com)
```

## See Also

**[iverilog](https://linux.die.net/man/1/iverilog)** (1), **[vvp](https://linux.die.net/man/1/vvp)** (1), **<[http://www.icarus.com/eda/verilog/](http://www.icarus.com/eda/verilog/)>** , **<[http://www.mingw.org](http://www.mingw.org)>** ,

## Copyright

```
Copyright ©  2002-2009 Stephen Williams

This document can be freely redistributed according to the terms of the
GNU General Public License version 2.0
```