---
title: pgmtoy4m(1) - Linux man page
source: "https://linux.die.net/man/1/pgmtoy4m"
---

# pgmtoy4m(1) - Linux man page

## Name

pgmtoy4m - Convert mpeg2dec pgm and pgmpipe output to YUV4MPEG2

## Synopsis

**pgmtoy4m** [ *options* ]

## Description

**pgmtoy4m** repacks the PGM output from **mpeg2dec** into YUV4MPEG2 4:2:0p. No actual changes to the data are made. The data is unpacked from the quasi-PGM format and placed in YUV4MPEG2 format with the specified sample aspect, frame rate and field order. Output must be either to a pipe or a file, leaving stdout as a terminal will elicit an error and the program will exit.

## Options

**pgmtoy4m** accepts the following options:

**-v** *num*
: Set verbosity level. (default: 0)

**-h**
: Print a usage summary and exit.

**-i** *t|b|p*
: Set the interlacing mode. Top field first (t), bottom field first (b) or progressive/ *none (p)* . (default: t)

**-a** *sar*
: Set the sample aspect ratio. (default: 10:11)

**-r** *frame rate*
: Set the frame rate. (default: 30000:1001)

## Examples

```
mpeg2dec -s -o pgmpipe file.mpg | pgmtoy4m -a 10:11 -r 24000:1001 -i b | yuvplay

mpeg2dec -s -o pgm file.mpg
cat *.pgm | pgmtoy4m -r 30000:1001 -i t | yuvplay
```

## Notes

This program is specifically designed to work with the output of mpeg2dec and is **NOT** a general PGM (NetPBM) tool!

From the introduction in the source file:

```
* Note: mpeg2dec uses a variation of the PGM format - they're really not
* "Grey Maps" but rather a catenation of the 420P data (commonly called
* "YUV").    The type is P5 ("raw") and the number of rows is really
* the total of the Y', Cb and Cr heights.   The Cb and Cr data is "joined"
* together.  After the Y' rows you have 1 row of Cb and 1 row of Cr per

* "row" of PGM data.
* NOTE: You MAY need to know the field order (top/bottom field first),
*      sample aspect ratio and frame rate because the PGM format makes
*      none of that information available!
```

## Author

This manpage was written by Steven Schultz (sms at 2bsd dot com).

## Bugs

Possible but none known at the present time. [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXEJ0t-nbj_L9sSyPNa0nCalDJcb_BCwo1ZlXc8O9JTv8LbH_j68AEwAxTUuhE_t8yhjdAZs_R7PKQs7uGcyQJv0egZcriztt7Iyg84x7hZzrFPS6E8GuHn89YNyKbMPSA1uqjLUp8LgSNzyJe5jr8saWEieeZILvMHar3Mo-JgHyPN3qXb7646bIZQvaTqeXNEDLFgsOyXYhHuDsCH5wkfhFMI6blxrlYEt3TF9s1yyFZBcs7O40kQV15ySGw2Jwm2-daLLGbOCML1ImTffq_kh_egI0SMkPkhKclC45w_wN3TFNZaMrBXsqeWht2oTBgPMOuy_fGYLXn-THocdWQimSFsBiW7a_fgv3O918KtxqEG6bx098Gql04Ub3W4PwCWU1JBJH_exYpRZvGGuC8-VZAJ8I8bda_Eznxs8s6fu7HBE7YQZXk8EZc8se1LYkWQKIcsY-EDZWH6w7lBiXyC5GWalbr4J6rj8wgeI1EifYPjqTHpFe55ij3bxpsNlAdGV_S1pFxl0Wld3z8TmOjLcGgxy6XtMLgWgketDLp8m0alQuNtDNdsVtfu-s86yDQ8nnewiabFehe1eTSNXJzN-7D9_-nhHqthMf0b0SRBePVaxfw3DQzk7eLYgkeHj6FeeY_KNiXykn5KNH6khVE3mChYft4IylERrvrTGKTojkjpf3Tj6JVPevVnq3R6oi9xVdeegVax25F_Ng_Ts48AR7JXxJqOOXolxovXZtMuBdi1DZi2J6Rg_F_Ok7TbWJvwJImuXC8M_wnnGVh75mMOGaniFKGEb6z3UiMtZM4oPZ6rMsH4ch485DKpaTSXkXrHR0xIUHzjCVt3etZILqQIB4P4L5qDNdbG1EnlHXcf-dpMAG53W1ixKpngGCMhbZYgJ9j17Xu1yYUF5Zy9MsXbETJaq048exYroRw7zY9RU1bYaGDVi9xuZe6TGqA1hlN14jtU_JmBl31lU--sgpdEMSNcyCsBEJeqZEsUo10RgOL9LaHyF8F19clxbe2Ce2GWAqOLeiYPGTwWgbgEdHtqlxcgGYrOUIhJcpzSCXbV3TIZkOkCSsr8T_IOW4Gi5bPs3_bzAwPEQKIDWfhH2qdOXjrgPSIOFMTcmfyE6PtksitK2IP_dhSF_U7RxWMCPXa2vWuImF8vTY-K7aQy6hrTc2viZxqbZqbdTNuHsacLW_y5NwwHXhT0k617UAQXTiblEJWyk359WfU3FMjaBR2iqPr2VtC20M4kKKSNj4Fn0y680Vr_zwA72bXdSlWvwoBLfzjDvlFGp2sWEkI3hFrdJJqP1MEQRApL4EzXndoJPbr3f93UcThxWUHss2LDR5BEGMeHElebxMmOR63_U7vbtuLQ34vJH0nQx7XWXANjfvX0c1QiprvxOBmx9xJ8bI2gM3FOKhH7cg_sD67g76q3lGzmVnj96uUYxUcxORvVo4FskDB4DvDjlsNfu3Ex3dDJst5CZYhTIuGPrVBtuzTYg3xGnYPGIJVN9uE_iOirzTv6QM-8HI8aGjJTdS8AbZp9rzmCU8KKjcwlDV8BX7l4Q_pNBmemLzqII6HEaPfjvg6lDgYFZMBvt2HXtJcXUvFlF0Lk-JY-9Y2GGiwqD8lbk_a7mKselXXK_7D-B1bR34FSYGD251AWqVKNJI5vYdEt1m5zN6hJBmzyosgq-DRiYkKl6sK7Hp4twlHBR2ITiCBJCk-Jw6xcnKF3MNmtLVIFP-7js-8hirT4pdtfPduT5I0iwD3TcVMd3Ul_qq1a_rb_pqp45JygupDB0TQPX-NQ8UwXkKe5uFHF4QJF2KvxoaOVN2AG-iSD7mm_BPjG_fcGcUAYW-v7-azDSWrwClB1iTAj1pxPtJeta9fARMsA3P-NtBQn1QSLkblpDw9WBhDNBee-HK3rR2i3-wQMJEm4kzRjnmxYmnj7Sg50UwC65P3tacOD6xAwQ9REfH-wR5y3Il0RzCZBCXMUNAk9XTxyKNx8BACMgH0f3OdU2nVOmqiyYSmBLCdLMM4m7-83yxl4hEbKFethdUGPSzqAwNJhUZJD6dRhxyMARAoMVUFUZ4ONFBA-CF-dIf31VhJGY-sw3T3Qbt6o9K0W6-s_j6zu0_B6igRRRhqGk5THSiMfJvh6C85Q3FGAa7HkyVsl6zpVau6-Nd5aN8AIA8lInCLGZ1nNLAdikAgUEjWVe3n8l7MYO4SfjGcUDa18tEbRvDd3UznDhU1MMlEt5LPoLLK40DvY7XmlwVyIn0N5iwkVEMGzo04gd5LDi1rG--_Zz4E549PZRNRZDp7oEBbY9krbiCoLvsXzJuyMrrC9Fg04VIIcimCFPM9gs9Z7Xv28J9LoBpQCnooV4Ssa1l7pFViZY1YveYmGLG0yLiPx_cclycCeC68LmB4hcL-R9LI50x6--6ZCZSGDQqUmiIvwnoyt4XT5dmvfP81Y0qQrXIdEkN9KWvRI3RVPbx-V1DTcxOBixOMT0COgJxudCueeppsfgKOHnVobDD3C4R1S0zGPHN_xxOrgruPmBTH5SpFJshuzZQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTc1Uvh2QlXT40Xo2-na9vPIJx5cZ2MPDhS8q3FmpeL1B3VE_t0eD2FmawNfrfe4MPfumqXvZpgmGDh87VNy86ifif6rg)