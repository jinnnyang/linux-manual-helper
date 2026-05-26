---
title: jday(1) - Linux man page
source: "https://linux.die.net/man/1/jday"
---

# jday(1) - Linux man page

## Name

jday, j2d - astronomical julian date conversion utilities

## Synopsis

**jday**

**jday [-d [-]year-mm-dd hh:mm:ss]**
**jday [--version]**
**jday [--h[elp]]**
**j2d <julian decimal date>**
**j2d [--version]**
**j2d [--h[elp]]**

## Description

*jday and j2d* are command line utilities to convert calendar dates to astronomical julian dates, and julian dates to calendar dates. There is a corresponding library *libjday.a* which can be used for the same functionality within applications.

## Options

*jday* accepts the following options:

**none at all**
: *jday* will simply print out the julian date based on the date and time found on the system.

**[year [month [day [hour [minute [second]]]]]]**
: Always in that order, to override that value found on the system.

**-d [-]year-mm-dd hh:mm:ss**
: Specify a year in the same format as that printed out by *j2d*

*j2d* accepts the following options:
**<julian decimal date>**
: This is the only, and required argument to *j2d*

*both commands* accept the following options:
**--version**
: Display the version of the programs.

**--h[elp]**
: Display a command help message

## Examples

**$ jday 1970 1 1 12 0 0**  
2440588.000000  
$ jday 0 1 1 12 0 0  
1721058.000000  
$ jday -4712 1 1 12 0 0  
0.000000  
$ jday -d -4712-01-01 12:00:00  
0.000000  
$ j2d 0.0  
-4712-01-01 12:00:00  
$ j2d 1721058.0  
0-01-01 12:00:00  
$ j2d 2440588.0  
1970-01-01 12:00:00

## See Also

Time Standard: [http://tycho.usno.navy.mil](http://tycho.usno.navy.mil/)  
Systems of time: [http://tycho.usno.navy.mil/systime.html](http://tycho.usno.navy.mil/systime.html)

## Copyright

Copyright © 1986-2005, Hiram Clawson

jday at hiram.ws
All rights reserved.
Redistribution and use in source and binary forms, with or
: without modification, are permitted provided that the following conditions are met:

Redistributions of source code must retain the above
: copyright notice, this list of conditions and the following disclaimer.

Redistributions in binary form must reproduce the
: above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

Neither name of The Museum of Hiram nor the names of
: its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND
: CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVx9T0vO8WL4Q6IAxKINDK6uPgBFzftSCgNjG8Izu1QjBSVbpja9HfOt2glV-0yfuqTyjwHW1lECGhZpiT5rYQNDgbPQDrCXoBi94i5g2Yo34dhy-YYQ-RMIc62nuMg4RJscXgETvabCwsWb3pSda0fgp0y70OuvI6nValKO2V4raGuCMZcBuPDzVovGo4X17XC91TGOBiSIjqNNr_Wok2mqATr2uAIFl_A59m0cum4iIgPTzvE1W5FzA2LXqOpEg3nuqnMQYpWTCJ0_0w0uaJtWw0G6mKLzsJEWsL5armKpMUgfRkE-DioW2rXbICFInpsyUkvlVhcZ6a48xcCdGwy6YS3HoHDOk21_mKUJwnyZuT8Hy-3-NW5pByV3OINvk_7VdVEWMCRiUlYrgHsxvt4ErtfnazV8D6CS7fXoHZdcrqc5jMdMFq4AVPatEXW7CfJyHEp6YBVablA9rag9eT6WalizX9W_edDgYJc4Rq0gedoKAn4OeyxeoZq0t6PMfD3mu8ANjcgv7_oIg17Dcemfol-JHE_aYUIFcSTbmhbSaBGJDtRCqWK_b6sHrOuV1E4V8NCC5pvtLr5fQMhW5Y1S_wpIvTcFW4nZ_Cyibboft-5xHWGv-svO6OBhVRhBJ5oeI54Sdu9e6m91fx1rDdMdUKoukxYi7VbJWqH98ULPDmSg2G0eDnQB1nekf_XsW8anJpsuYRlc642vI6Ejz4uv7GklspuAfOk1k8V9UU5lIHBgzOhFjNfDD3f3hAwywQ2oUDT453PLWE1p2MHqtNcKnZxoI4ym_K7Xy-enE6fPkVrDnHr3jlMheu4GbPJgFwZyseab2n0VLjPkwTMyH8Wc2wnDPmoQjHKtOdeX_8UAcB5mnuzYHtyV9BUVO2heycVZav94ntgg6QqyEcMYWLv9GC603_J-MYu58oKFM4UEcAAx2ejlikpQU1nteiBM0ouS7m1qlButZKlf-a31-gBuIP53pGXWZR4UKkSfIw0dICbNlYthNLpkBHgqziDCOZClpvJiKPo5ccISYYb52R5bKrJYHQy08EhlAPr0lhTiTyMmMaU7EeUNAyKqh-ypIEVb1f3dK5Vj41sG4L-eD48ucgRgpQsmtEaksQAMfoSPePjUE9Ear21gYLo9vBW7U0_WOQ_BR9odMwQuyuNHIzEhx5SfPeXxeaOHMVZqQKx8nQv-dmZomZ-JyEc8GCo7hMOr-RjbrXD8t4V8hCOwKoS8RPztcUVrltEppp5XMywgni69jor6eZbRwxJ0TFpzVoaIvrxxbZFUdZX8yugAWOixO_kINSDJKxqwsa-HLziBZKDLqgJls_eIGeEzA1WcCJl2CEl0UMJJgSI_x33mnjVGsoEMli4_0YD0gWhs1HyuxbtN_j1SgTzkGNg8dXMQ20lv4r02cCsNWq0u8hSz7yotJVvaN4VK3EXc0lQDti_ylIBGCEo5iaw-k7YV9UzCveFZ6j9rSqx4BybxfRkF8Vlksswcg8oLUq8Udq1LRYoHSrxY6OanEsk9UKhZ8gQb3f-X5vWl1KwsSFsMpoRFM3-nNNF7ljN762zdHtJzElRWprsIA6q2zQYjYTGm_BY0Ujoj5Qw9yU9vWS5MV2pthGQ7k1-CXN2X0DRi1_1wQim97HHK4aXWRmNqV7BbVhvKavu6CWVXbyzMH159Tupdq0kxpdrXU_sCOpyeqUs3TwdN6t0BrOGUIwZQ1M0tdDu9xd7JBVn-L4IcgqSh7WSczmTYwMBOwk8110KifbrcOjrVlwLRbhW_7hRb_slPVgXZo0cwpgXH_7Pd9oIZhp9gRvU3wm2_dl7WLPToAii_Ix12MBZGKzR0S7_gWNLMyQHYtytMzCYwo0lSxC1LvAEoN4Ntnf-HRCoD87tiqB9AzXhUbunoiLP-1gBjuAfKUcUmhtiFD_kEUW1mGIvNIuehrfcbOP9r2_33V-J3aCQqP-y88StTtnum1nDOsGRFcgmT6B9okZzdxScXpSXWGsCzBiPNd_nyAPMup3h_tzwjeu1udAFozI0ey6sY74XnSgWSPvxFv_Q6g8ZjDsj_VZXstlgMTrQjKm96yke1CyF1lbFQT11FrkazX5k84-aQ8oHgz4DvdT5BjxlOwpBVQ1Vbfmn7PSVi9HTjiPTNCstLcXNxU3Fp-e2NJxWnIANUuIyivJJga7ha0sKmheVt_AodCLUwUqeEdv78S4ZJeigk27oIF37t1wPaFjmkWwNCJWvMiJNGPZwVMZzhC7aRdQTnmlAAtuDNQ6hB-50LLme1R2jZZgkHs_805w-lFTHiFRzwbFiJa_keLRCmBloN4tdao3rcnGL1MG-4EyhlXKAjyBKgT5Pv5-4NZ3P2Sntsg5BXJbLhFdPBEfkEQRKv_mHzoVUo4P6f91iz3St0NM_uaS-Ax_vwfgEcnGvQypGR2ASd9qyeyUnIvzxC2_pxE7t8wEot_AY7ie_67l9Q6N8Rm6XUv7lJj4Gkx0R7cKc6Dq8j7sgjBR0AOk2u569U_pPI1PTq13SFs1IDQu7xGeNiWfplnMzdBt_JH7m-AJxVgDoYt2CVoUM-ElRrik4wssyxwAOCsNzVix3fxYAQmS_Ztel&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT9o9IuT7Wb4gL33t9FykyUOTnGjIL0Mgzh8PKEKS4JA2L_Vw395dx6vMRY_o5NWwVWEFdnNoXyYgoVFMN0W3CjyotLOA)