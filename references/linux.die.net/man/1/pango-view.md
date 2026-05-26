---
title: "pango-view(1): Pango text viewer - Linux man page"
source: "https://linux.die.net/man/1/pango-view"
---

# pango-view(1) - Linux man page

## Name

pango-view - Pango text viewer

## Description

### Usage:

pango-view [OPTION...] - FILE

### Help Options:

**-h** , **--help**
: Show help options

**--help-all**
: Show all help options

**--help-cairo**
: Options understood by the cairo backend

### Cairo backend options:

**--annotate** = *1* or 2
: Annotate the output

### Application Options:

**--no-auto-dir**
: No layout direction according to contents

**--backend** = *cairo* /xft/ft2/x
: Pango backend to use for rendering (default: cairo)

**--background** = *red* /#rrggbb/#rrggbbaa/transparent
: Set the background color

**-q** , **--no-display**
: Do not display (just write to file or whatever)

**--dpi** = *number*
: Set the resolution

**--align** = *left* /center/right
: Text alignment

**--ellipsize** = *start* /middle/end
: Ellipsization mode

**--font** = *description*
: Set the font description

**--foreground** = *red* /#rrggbb/#rrggbbaa
: Set the text color

**--gravity** = *south* /east/north/west/auto
: Base gravity: glyph rotation

**--gravity-hint** = *natural* /strong/line
: Gravity hint

**--header**
: Display the options in the output

**--height=** +points/-numlines
: Height in points (positive) or number of lines (negative) for ellipsizing

**--hinting** = *none* /auto/full
: Hinting style

**--indent** = *points*
: Width in points to indent paragraphs

**--justify**
: Align paragraph lines to be justified

**--language** = *en_US* /etc
: Language to use for font selection

**--margin** = *CSS-style* numbers in pixels
: Set the margin on the output in pixels

**--markup**
: Interpret text as Pango markup

**-o** , **--output** = *file*
: Save rendered image to output file

**--pangorc** = *file*
: pangorc file to use (default is ./pangorc)

**--pixels**
: Use pixel units instead of points (sets dpi to 72)

**--rtl**
: Set base direction to right-to-left

**--rotate** = *degrees*
: Angle at which to rotate results

**-n** , **--runs** = *integer*
: Run Pango layout engine this many times

**--single-par**
: Enable single-paragraph mode

**-t** , **--text** = *string*
: Text to display (instead of a file)

**--version**
: Show version numbers

**--waterfall**
: Create a waterfall display

**-w** , **--width** = *points*
: Width in points to which to wrap lines or ellipsize

**--wrap** = *word* /char/word-char
: Text wrapping mode (needs a width to be set)

Pango module interface version: 1.6.0

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUiH57y3povs8wVlIRrteoPUi-cIDLNUEcnYUBz3lSevtGKMmjcS1vSGgTLC1gZ1XLhEZrRS4RDeYOvmV59aYGy5SFouZqh4bsLEkvLiW8RpBP8Xwyi2vgN6Xn0-yW6nr42dnYAtRoZSGB4PtevjdBnprLmMeMqc0nqt3tO80EPb3idtSAce7AtN4pho4ggpNmuBh8_9pIsXgOCP4Hl9J0ihkkqu5Ko4mRQSrf4BHLqv21ws-ihCVSprnAgYp-KWn3mzJNAoEwXHH2Q2bsehPhwx301bbTNIUXWzizKGfQ-5PdRry4tHuDvwpctfVBusUJeE7rVcOM7QqlzMfX8N8nux7M1Z3zE6zM2b5woNeN2hBubhU25BGDyP1RGjlGs7xl56Ywaki98fRDCshAP6QxqgkAmtN6XZvuP9WtHcHqM-YrmaPkIxQoUb1By3PFkO0HRgsYrYA6zyQ0cqpTUu8RK3838S23YlS42mIeRubGgkMAYZQIdA0_Zy_Q0VfeF_kBvYuBDE5DUGZBSloYmyFH_QDYY_uZ12k9ufSL323rSrcTmQoDJklf0MfA9tJZAIQZVBUFzscTRHRInrb4hJgB5Lf_AYxXeTJgGq1CjMiwvC0SYg7c4ZwuqsXMrWq6tX-XHE6_LVLfwLfDi1dB4Y9xuM7Knk3nJqqbvTYdU6hIwXMAc2tXn3nwAVnFAvQEtZV3Ph4_zMYE-x_NbvKp5MXuMiHZRV5PZ3rVVJkovVSQhe0nKdfWHeXck7lrgESHxk_ZPTD3FFzDcRphMxtDST3oBI5ejvsSbY-e2pYGb7OYYQ1RVmKpU-4vtbhJ9dv5Z_yEzxV2lik21b1zPxZqt35-8kmvwTHjVcyaX8qQMOpAkru49vZ1lWAvUEjWDwnv1nmz1ACCsTeBqitMyikRP68pE5WtwUR8KmmdsFCnl9IA-c6RdO2KwNmQ2gLyMb8JqyAdNUY5i_GQOPpBT3p6JhqtJdbAVfV_LILsc5_I_m-uJaKcv8gdzks-rtBUQc9F-D9Oyrf1RZCm3MBpgWp9cHgFaDpurFgvoJqF65wPC4trYBm2rs81JI2AMKcSHLWKm4clFNa2nIsmsj10WmqZ8SthUU5EZioCh0REpJKeDwilZRyBuj6w9-Qd1m1tJfVEyORMsLiQLKWjZSqN-Y2PAAC09NylGxuSnIDAzaPZ7bvjdmZYygtIuOD2X5XaUVj2RLCdOjdB59i8JzF-Tg0GXOMfR64znGKO5SjdQpsALkpUk3nToRUY_Sz_bIQv0mjKmhE4G6BV9kdETG1LcdefIl7eB-KdR24Y6JfeRqzuDvsToUuJvvR25viDMyCLOA8m6q397PoFPHZ7BKwC1Eb2_wBVOo9q7ntC1XsKGmWZ_2LgqzYHgyxnkBfXSG1GUw6SuVaEOgmkPRIU3dYtcIJKDJsuavt7uaysCHZazuKCiiTVvdfab8ksO71VaYwp0yl9Gvl71M8k0q50wMqqKedU-I5MsGkk4rhxNqA5JQEwt_R4KbGXr_L0vxpUzK-P9RkT2JTWG8i_JtyW1aMog78lh2Vyvh8gQ3LjyTm5_lDCDICRqgV2l-2FzzOeBHfQ2jzHKdOcxhfuDFUR6kpLiP5mRZue20FyngC0URxFbAcpPRhDbWph1dzOrz4xMyRasfUG_qfrSKKzA6QRWfWgClFTLpxXyDLovzjzktIeL0s4FxHEty6wPs8NNC5UyaeSr__P5A0N-qZuNnLMTtz5TfRaeaBvdYhlTco_bluGszjEvhcUlodsaPOvXUqPT95w_QUe9n_oK-TKHgTJm6S_RDpGzPps7gRl6JMh3xoymyieHUnloijM26mwy7RnYM5O4WyscHPB0JJ3itBsx5NUoORMUL8V0TcdNYssZR83xy982ZnaFzx2O7z_ptaccoGDxC7sgx48vDYWD7USMhYUrT33q_j4C6vX1cZ-ZfV2MOKaNfEc0zzmLScJYXRp1-GNTnZsCn9jk0ToYkNV8k0WAMMyZNLXkwVtvNHJjceoiS6_uxcoGsHF2pymNWAvvFjAT_1oe-KXxC_2WiFVxoMgnkD28muahMNI4Yalf-qpDdU3gpQZv-7hVB-nRpQAU8_bTyCbH5izpGTlkDky-lPQEseTewjL7OB8nilRul_-SNTIGimIyU_iyb3n-8dh672r30bFmy2PAUjR59U5hTqa4uzOL5T-sJTeEP4jAnu62gdzzvcZxibA07H3fETxE8N79WWlB3H0g7vewOYEkX8aEg_J7u5k5Bc58nIRBuIFu-I9WtUUFb8ckEuAI5FPdKoTyOSHZRk8ds35BwNDSLoJckbWv64jNf8-ZDUzAoe-Mjrce4Vlt3NpODaKtRFEW-46BBHmH0ptK88vxwKxpvSBS2m1T72sXB6Fqhv_ZkTUoq6pZu6a8gXas9DWX2HlzY-eu3owpVCXbv9bBozNscjGdGr6IL2FVBNj9rvrd_mNY72dcq5QtptLaXoz1gny-Pvr_Q1Of2tt10P3fXEgwO3aG9WFYlXf9o4ofhq3PwyzzcTxCudeq_CsbfpH3WTC4oGFzDPbyx28&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaREZxtILcFMrBxuqlixmPVbjwbZDnsHAkLR5g4gUfPFa2dv8bN2AokW4_cYy963wU2ux6e5x81u6zDoJ6S7ps8v-zy00g)