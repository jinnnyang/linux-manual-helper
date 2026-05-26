---
title: dstebz(l) - Linux man page
source: "https://linux.die.net/man/l/dstebz"
---

# dstebz(l) - Linux man page

## Name

DSTEBZ - computes the eigenvalues of a symmetric tridiagonal matrix T

## Synopsis

SUBROUTINE DSTEBZ(

RANGE, ORDER, N, VL, VU, IL, IU, ABSTOL, D, E, M, NSPLIT, W, IBLOCK, ISPLIT, WORK, IWORK, INFO )

CHARACTER

ORDER, RANGE

INTEGER

IL, INFO, IU, M, N, NSPLIT

DOUBLE

PRECISION ABSTOL, VL, VU

INTEGER

IBLOCK( * ), ISPLIT( * ), IWORK( * )

DOUBLE

PRECISION D( * ), E( * ), W( * ), WORK( * )

## Purpose

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWC_ydNdR-f0fy0EDawZiijgwl9ww7BsAg9-3IkAZ7bWX3NdKdBrygxE4Dr6vIRjogjLJ9sbMiGpPCYbnv_oe86IYbTgTQ_Z5tqlRdu-EA8t5wwlyANusG8YUJ7pAuB__X1_mUiQcYo9XxzHG4wrKbYdXUccV3UIHuUyxN_u_kXuma12Q-vzJOuPVWebk79n2yxO292nlk1NvYeWt935XhvbjPUCbw3ze5lnj4jxPT0q68dj8Ng3x35XOeuf5VX-_VlI1f6_v9cmPf6UJ3NJENipFkqm4YsJZlJBBG6IrwR3iDw2YEVVx_LJfL5WnoXOj29PM4WsaDHvgALaYH6Dx648kSVzkvdvaiKReAUftm52ZNc3a0AUw2yl-BqTJ-m35FNv7VfOcogmhbcxXu66mf17yIpkN-zncQFW44vIu7r5VSvixUT-P4KKzYA5vmW5j-ZYobtl3V4F52UERj8UPsW2ipSrylAn9Ld6j4f28Ds7_LR3RjqytCs-lcR3x7lHs_R7_-p1dtzEugmNDYFSVo5cD__jmRi1zO7AelksG9F7oH5h8xszgHXj2NoWLzoCSXIt1b1ZLBsaXE5FDx5rOd2znCCgIdGLE7_jOGGMYvtcQOJ8UcwZ-iDxi2lOOqMlzYLMIqqcKFUsmyRwXOxaN6ti8cV6SYo3593A9to6_ec-jc2uNTMOUNU5KLEwdJ3jFg8M6_GKA6Mqh3rUcig_ktsSIL1BtU_mmWyP2hep4-QItiWORrCL6YcY5vMwr_QBvS8EP7DeKaBwUNaliKFtbWVrqgBUKwYMRjMqaBQ2_mXsWg0H7wMQ2PWnJRIkHLs5hwUGgiFdC-FTN38vQ7p4iVhuODKNhRlfqkap7WsjtvQaljhlKXLEbtPxcYy__NXxzHipdh_kQp6rKiZYE3LK1F7y8WDtU33C4HEEmdBpnCgv7XC6Wd2abbWBf8UkRDecF5gfAQWDidxeStCIJuwO42LS235ou71EosYLBnp5BHL_xUKBVGP-8e5K81giHooPQMeL7SOvIPHuTfzBO-ISzOUt4EPOSGPlJOUDIVcNs3z5ImrFZL5m-AtCXWAp8jSTG9TB4MrGsotHuujRvoI1fQWG3Mt7Cjgcm0N8_C0SdQm4ifbY3tIbrEuYFypvxisC2-BvOO6adW_5bNYaofH6toIKisw7WSiwcyVLGosGD1hZ13MxI9OBoarL1SMvTo80JyDKuZXUbBtIuxFnMnJBxo32gMX9jQk2R4Flt53BA0cvetql0aDUUUrHAXdXywFfB8YmYEtjURUFV1lSpCcbwXzRrabst0ThjcnQVCYnneKCxt0odr-HROSuWCafPNYrVK7AoemPNZaxtvUy_kguF1aDsu4UUEjvqovEBgX0VGLcWCIrc_JjIDr1NtOkFw-jd8U2Lsixqzatf0RCuRqIx10ObbDIr1oC5qiGillSH9MPvHMCVYn23HCwvupesbdBiiQ3SAp0bu4U9cfbU45fpNNnQcS0ulTIe0Hi3uevkQxoRbQjfBuUtmZDQ42e0YqXfsMgegFtpaQEjQUAY2LIlxrBxowqzQVVAEAxeXV-y6P6cgsVuxznloz552p4JMF_EW56gu-nFIGSFPQt9p-Bs05KRGGavU4nRhl-J2YlpeZ2jZSocDapSxIDchNdL1KEkV38OoojM4ikDjTsJEnSPpWSwAwI8Xsx6Sk2wnDrcjh_uH2Ev6U922a7KP_D9aJRGghW7a5Iu3FHehze0LF-IL8dNuIR76iGyfVtVJIdnBOpO3kGCYuanvbwnyrgnP5iACD9IFkj9jvzAFsp-UewSuz8VYrF6GU5T4syEKSzkATrH4DGuHd17i5TipXiXho8fbv_x0tJ0Zpv0uYWKhUkWq11XVbM0-RZXKf3aYOsYuNFNtXR_6XjYEXAP6WNmE4_Jwd7du7eL2LtG62hSjtJd1yaTYP8phw3llSvXFd2uEkzfui54ZHk3ArjfNwmn12vJ_nVLo5LC09VwDPtXkzUoi-fH4GMjSlPjeysy1vmo6RLNdY5iNJziIPG655Iv3rx62J8mlYi0WQ1qX88K6vWAyqRja-jc9gCq-n-BlMqcSDhLOdi6juwKaHD1cOob4CFwjaXaqIfnEZZZJ7zZSDfe3VSTUbVxDcHpXVU_hkJgE16vH6By3C8uTDZMKo4EkQ2X7KgZnv0rlyyWhDGBpNAuTEgjlrRpq4LE0KtOhrG9vBLjDTYe9RGnceuHc9-1I18Y2P5i7Bp3Q_1RLPcDHosb-d5SeRjYz43J0fxKBZNNW_X-Zw9GQ6vPb5Pbl2AXwkhT5nzHfFgpvp1nMHb0bbrncv52sAIdTSlK-pQ3jjfyIJpNDKjsakZkkv76xjXR5jzGqwBIB1ttPFDwpfT9Zhhka632O1eZHU6pAicxfD8XOogCZTwXhu__x1msz2XGWsXLxtD74MxsYWQaLoNJ5c2bGK5hMMvrXHRWM3o5LNgSGBLAUOsrgid1kurmgotmbVrnXhY7bx-r_Qww&opi=122715837)Learn moreReplayLearn more

DSTEBZ computes the eigenvalues of a symmetric tridiagonal matrix T. The user may ask for all eigenvalues, all eigenvalues in the half-open interval (VL, VU], or the IL-th through IU-th eigenvalues.  
To avoid overflow, the matrix must be scaled so that its  
largest element is no greater than overflow**(1/2) *  
underflow**(1/4) in absolute value, and for greatest  
accuracy, it should not be much smaller than that.  
See W. Kahan "Accurate Eigenvalues of a Symmetric Tridiagonal Matrix", Report CS41, Computer Science Dept., Stanford  
University, July 21, 1966.

## Arguments

RANGE (input) CHARACTER*1

: = 'A': ("All") all eigenvalues will be found.  
  = 'V': ("Value") all eigenvalues in the half-open interval (VL, VU] will be found. = 'I': ("Index") the IL-th through IU-th eigenvalues (of the entire matrix) will be found.

ORDER (input) CHARACTER*1
: = 'B': ("By Block") the eigenvalues will be grouped by split-off block (see IBLOCK, ISPLIT) and ordered from smallest to largest within the block. = 'E': ("Entire matrix") the eigenvalues for the entire matrix will be ordered from smallest to largest.

N (input) INTEGER
: The order of the tridiagonal matrix T. N >= 0.

VL (input) DOUBLE PRECISION
: VU (input) DOUBLE PRECISION If RANGE='V', the lower and upper bounds of the interval to be searched for eigenvalues. Eigenvalues less than or equal to VL, or greater than VU, will not be returned. VL < VU. Not referenced if RANGE = 'A' or 'I'.

IL (input) INTEGER
: IU (input) INTEGER If RANGE='I', the indices (in ascending order) of the smallest and largest eigenvalues to be returned. 1 <= IL <= IU <= N, if N > 0; IL = 1 and IU = 0 if N = 0. Not referenced if RANGE = 'A' or 'V'.

ABSTOL (input) DOUBLE PRECISION
: The absolute tolerance for the eigenvalues. An eigenvalue (or cluster) is considered to be located if it has been determined to lie in an interval whose width is ABSTOL or less. If ABSTOL is less than or equal to zero, then ULP*|T| will be used, where |T| means the 1-norm of T. Eigenvalues will be computed most accurately when ABSTOL is set to twice the underflow threshold 2*DLAMCH('S'), not zero.

D (input) DOUBLE PRECISION array, dimension (N)
: The n diagonal elements of the tridiagonal matrix T.

E (input) DOUBLE PRECISION array, dimension (N-1)
: The (n-1) off-diagonal elements of the tridiagonal matrix T.

M (output) INTEGER
: The actual number of eigenvalues found. 0 <= M <= N. (See also the description of INFO=2,3.)

NSPLIT (output) INTEGER
: The number of diagonal blocks in the matrix T. 1 <= NSPLIT <= N.

W (output) DOUBLE PRECISION array, dimension (N)
: On exit, the first M elements of W will contain the eigenvalues. (DSTEBZ may use the remaining N-M elements as workspace.)

IBLOCK (output) INTEGER array, dimension (N)
: At each row/column j where **E** (j) is zero or small, the matrix T is considered to split into a block diagonal matrix. On exit, if INFO = 0, **IBLOCK** (i) specifies to which block (from 1 to the number of blocks) the eigenvalue **W** (i) belongs. (DSTEBZ may use the remaining N-M elements as workspace.)

ISPLIT (output) INTEGER array, dimension (N)
: The splitting points, at which T breaks up into submatrices. The first submatrix consists of rows/columns 1 to **ISPLIT** (1), the second of rows/columns **ISPLIT** (1)+1 through **ISPLIT** (2), etc., and the NSPLIT-th consists of rows/columns ISPLIT(NSPLIT-1)+1 through ISPLIT(NSPLIT)=N. (Only the first NSPLIT elements will actually be used, but since the user cannot know a priori what value NSPLIT will have, N words must be reserved for ISPLIT.)

WORK (workspace) DOUBLE PRECISION array, dimension (4*N)
IWORK (workspace) INTEGER array, dimension (3*N)
INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value  
  > 0: some or all of the eigenvalues failed to converge or  
  were not computed:  
  =1 or 3: Bisection failed to converge for some eigenvalues; these eigenvalues are flagged by a negative block number. The effect is that the eigenvalues may not be as accurate as the absolute and relative tolerances. This is generally caused by unexpectedly inaccurate arithmetic. =2 or 3: RANGE='I' only: Not all of the eigenvalues  
  IL:IU were found.  
  Effect: M < IU+1-IL  
  Cause: non-monotonic arithmetic, causing the Sturm sequence to be non-monotonic. Cure: recalculate, using RANGE='A', and pick  
  out eigenvalues IL:IU. In some cases, increasing the PARAMETER "FUDGE" may make things work. = 4: RANGE='I', and the Gershgorin interval initially used was too small. No eigenvalues were computed. Probable cause: your machine has sloppy floating-point arithmetic. Cure: Increase the PARAMETER "FUDGE", recompile, and try again.

## Parameters

RELFAC DOUBLE PRECISION, default = 2.0e0

: The relative tolerance. An interval (a,b] lies within "relative tolerance" if b-a < RELFAC*ulp*max(|a|,|b|), where "ulp" is the machine precision (distance from 1 to the next larger floating point number.)

FUDGE DOUBLE PRECISION, default = 2
: A "fudge factor" to widen the Gershgorin intervals. Ideally, a value of 1 should work, but on machines with sloppy arithmetic, this needs to be larger. The default for publicly released versions should be large enough to handle the worst machine around. Note that this has no effect on accuracy of the solution.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW5ytF73koI4jSSCWaBEcCgPdXgLKaiHDf7idpNQFrdwbrQ-5Ub9ukUAFIBBb-CjF78SbzvCyAMZHZbhiQDJL_J6GuBWHe77UM8j46pLK4kDiFzL3f4Ls1VK1n8URp0jXMELm3XG96Jwd5lhuuvFM8uFxaknN8pmaauYrqkI90hzPmgmI2tAN5XoZs3IauSsqaoImwkRV5jM5LDs3061ZYXQAlJGIpSe5K3dtUEYnMEJSSyO7ACoQT5q4TM009k167gIatHZaC9JBhj1EOnscIyUUG26Z0iSfvlBe_vQOQHCVsyAk0pJxnhyvnr19EJH0a8gW8iJ9inDMqrf-PwWVN-J-lV9ViknBFtHZfctQklKjE7o0ot1MZ6-0c1P37KiiP-69aCa5avxM2B02PqD1qnL8z_UVFBknDIlDjy6-5MQS0rDVuPGAAZdd55UFFCtu8q-oQlJsLbxMzRDau9F0M0RXe8k0kO5SPHn_2styUe1TPExaLkl2Xezb3iffuOJDcJ0qO5kuISkholVNI427eE_5gc0jxeFK2xiiBIzbrveY4G8T7feMKosqZ5wz-xJnjeF9bJNuqSuxBjy5cf0XT4NwSXjXm2wYM2momYKNuwzCgXNJpV9W7LQ-hjNIPk3nJeJypSPS3tlHIhkT32h33eMbZQfmv74rW9ICVvK2ci_ng8Ed5TeIfivROlkiRdgQK8G6G6A_k9KnQduv9Dcp32Ne4MLh6OfslQQkaJgYKLhjKXs_tuYuVt-NfCrhcIzYdfR842r7IhshXZCVxa8LZ4AzDlwY2ssICfUhxWa6eYoifC7p6aPxM4EV9Uq2eCWEAMmnm7kArKLk-zTURlhPGzf1mb5oG_8FVS4-1SI2FNBrHS2OqAKoAacPqxDKw9RxLBwz07_4HQRAc_7h3r0D_AW0aPsIgUvorHEve4k7LiuVYh1vBg4nvtCPqLtLEE-pYFc0l5zuPNXjqBl3ANN-JDCWWtDuvA79j2y3GJoYODCLS-9juVRUY5jSyBX2-N2xGktTxmnjBJonUu3PAipLtswFCpkudwq5dLtXPkLmO5Aiz2-IkVgtUYmT3rGf5Y8gPdnR0No7lgWkdbepsvlljFqHGl2DNKipWx6Iqu8-lrXqyMBxS7zXpwNK6FDOp2Nh9QFC1zyzhIB4n_kPnJHhY_cyqnNmI6TpcqQYki3tzZsL-esYNcubOyPZ3c-iEmG6I0uLvC-VX97c9fafAf56clQHW8curz9u8o0YQE8XQP8aYNJ2GUADPUeyZPlsgAdnScgjMbzI8sUreCzmyZcLwfn9S7a67wUDgwuE5rUdsp7U-CFRku7t6Lk-hYCD7oaaJmZrfh8ttqH1xWRk9iH0skQ-nNl9pdmdIObTluY1NRBjTTQxcRjzANqB5QQ71gSO_DGhWS06iPtBMlLU4s8VSovtKUAJU2K6KDw87ZPp2yhb8RWH2xqHNUisXzd_fGJG-m5AWqW6loaL-T_u8N6TxaJ-usyGfq13vpwdEHYr3WpFva-jKy2lSW_YyeYWCE9JXwB88aSQpjj7-aX39DOQ7QvkcNlL909VmXJmwQgcpGUSkwmGMnSC7gqfDOqUSMKhU0W7JuHMFAhm53uLDKlj-5mtpp89c11EmEkigyHHfqWhobS3SoD_2DqHuUkaJNK47dcnFgKSGb9CWCn81EohJ2seuQ9i3L9EU06yTH7rRVib04EaEOnpT5vlr50ot7bgilieUmTNdbaJxPjBLgee3sRSI5YPzheXcdhRqijDzBaBIGfEaiwiklyIezfCoN-nGzrRgonbIDfoxjaQ3TocXzxiEtKO4YN503jS_G4TzCk6T9sU1gfKb_OAfieEynVlJ63h7nJ9vfXUUoA38d3DVFhfGytxcALfniZDtz0o0y5XnJBEXKa7mvOTbmD6CYxBW1J1HbChOmGfTcUGxZKKEWKC-63kAA9OzSQm4bdytzSpU0yPX2Nuh0F4vFSVOJuqVKh7rpCbb6SlB41BP3AIKbDgAJa7cUC_ORy-Aie9qMQp5L-AMRsbb4zufHxHXhhEOVjiiNtZuuzswYFGknu_SyzF1sui0BbwvVt6XnyBgzpDtHaov-pv2OK3fNndWw7JjkLGRDUcGJ9PVFeP1yBUFdE4nBuyoHsrmwQhX9xyQ863i7CVUnZ0PHpPKHtzUsDXiAMLkeD2V4_nVEpF8k1TTx0OBjwuba2qmx3UONr5EkelpKT4AohV8By7yR1x0_8sSejxP3_9Zs_VEpux69HAlDMY4kfBFWVyDktQRQN_pyiCtq61tLXEB8HWsgDZGZMzbbZmGTqWS0X7JhlEjVd9-mqBOucmwgEmug_Nyv7SEZ99nHi-z9NvXyKSxw2LKGQVu7l9Kf_A9kOGHS0McDspA-i9gawa1L0dJj3CJufkzlGJdNtKxIdU-S0DTcKa3dEMk-Jlx1TgGNGFAsoOCWUD6yxaQaojqqJQ6gnG_qbeTi5iU9hd3-ZAL5n91xR8G4PvQl2uYUOrxWSw&opi=122715837)Learn moreReplayLearn more