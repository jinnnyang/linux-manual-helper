---
title: "gl_trisetcolorlookup(3): manages color lookup - Linux man page"
source: "https://linux.die.net/man/3/gl_trisetcolorlookup"
---

# gl_trisetcolorlookup(3) - Linux man page

## Name

gl_trisetcolorlookup, gl_trigetcolorlookup - manages a color lookup

table for shadowing

## Synopsis

**#include <triangle.h>**

**void gl_trisetcolorlookup(int** *i* **, long** *color* **);**  
**long gl_trigetcolorlookup(int** *i* **);**

## Description

**gl_trisetcolorlookup** sets the color of an index *i* in the table used in more than 256 color modes to interpolate tables.

Note that it is your responsibility to set all the intermediate color values.

You can use this function to create the index table, but remember not to let *i* go over 4096.

**gl_trigetcolorlookup** retrieves a previously set value from the table.

Beware, these functions are not a direct part of the svgalib library. Instead their source is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution.

In case of any such problem, simply get an svgalib distribution from the net. Yo don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

The functions are defined in the *tri.o* and *triangl.o* files (or their resp. sources) which you must link to your program.

## See Also

***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3)* , ***[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3)* , ***[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3)* , ***[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3)* , ***[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

> Paul Sheer  
> P O BOX 890507  
> Lyndhurst  
> Johannesburg 2106  
> South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWWpp01WGs4L8W8Fm38F9kzgN4w0qyBrUctvkbjptrmT_xsZiHEogZekGoMEHu7lj40lIQ6_MiVcLzpYefmqJuZOwkcvHqVuwrBsPxGkvoLFfp5Ot9CsiyPTdrBb__VXCyHXp7l3_8DuLn5EG-2sb7g4XaXUAPE8IyZ342mDXuzJloTeyOTr5r-4lYNcxLXE-VdKORRJsH_t-kVuH9KupEshTPJxRTPwn64JzdATX_9i-jQku48nnm8ytivSNq6CmcPsPwcHVQb7F_yQhmB-nRFgmxTmEswKUN5ZrG8QOwY5nb3yFnvnmF5YxehA8-e16xuguBCqt84AmtKv1N0XqrVYwN1qdPBiCjTqZ-UJfEAONjTqOsHKfSjWuJGfokxF9x7FBVCSO2DMa4FkUAcA2Lj6QxKo3f9pKya091F74LgohZstqcdDm_Vr0clqOlbP6MU3dFlMwWjHiiGG4we-y-NL5CbgJceihsR0La4FNHQUvrynZxmtUkypvkXdxDxWmqFs7YqHe-5Y1YDYObEFIFY16vWrXf6JPGvDRGTZsEXX_qbqhKHrXFPbr2jpkE8oPoG8VO9mgJPo-hBPWYZbohAHGgKwxD_ZD5dU9qjompOBJ_TpHsSGfPM-i54DNO6HoyFROySa2g9IPBMqMEK3P3GCCfkdJUQPk_vnCRjxCsIMhHqDAxUHK4vc5qYVRP8X0aVOQFvmS4x5QuoZtWqm_zzrYOTlmGLFMG4hNbKZDrBNT8vyvUOP5oNJ0Zs06i0YViE8C0z1KViRTvgn9zACOk9lLpWKp3_nKqMlo4aj0Brhn3QyDQFvQNoIGJNbsRabd5lSyTMfQE9Z2ciU0zTPl6v3W2-1SbkLGgKU_mkIYjyFBUYddDUifTT4QDAAE5EzVdb09qiWFF8DEV-1WrdCqblk2fhareOWzVJjQRfZQ2HdKMwNedsO24P6A9XkzByLnDAGH9enhmLgHhs_Fjvh7uYB-funPqiaBdYCt3_eW5HghOAJ2LoaNuhk1rItXJ9F35Lku1Kv6QVs7z0imBFy12ToOPJ_LebjxKms-c9teal0hC2zsYje5vq-5hsc5b9ANHmachNIs__7Deydti6enyBdiEQRHIR_yceXeYJQKxDzjoK8rv8P30Xku7K-r_iFy0wJSkekP9u8J7ea3M1ZCAqIlJHiaWd5NVH8XQggtrWaSnnCU_Iwum6U4UM2i0D5jF1pJiEJM69OjQVNU91o-dKR1vwW7nMj6MeLrcsb4lfqjA71xV9TPhNXjWQfLq49huO5UZHibNrvEWIJSsT86J62Uzex2l-69EUitu0NFhZ3VfvMOMiUiQfwlwpiRyOSfAXkxTEIupzDIPIumTTlHgYqQvR44OJ6MFKnlWnzW1ikJU6YgYPbxMwq9JO_Wb370ci3jQbMBN24o1-d3zGuVm0-4rTWOjQAqQCxmX1E1_kWthkNdDUocuou3olOsoDI3UMt_swLbB_mk-e0GRU3h7nW1ke_NISsi5JJk84dJ2jQQ7DAf4yq_MekoLa6Niav7qMb6g22_UjqqtoACZOxOS7xpY3grji-9MKjEAI3PiDT49P5t0JOljZ3Xj-vTPm-S2HkEW0nPNOLM6h1aWalzvwwj4JGa-L6Z6lWvPXzQXej-F6s19XX9nIJXVJB-V_T5bRcVoV571aRm_-M0AJiOisRjn-v3pRKDZ0VM6_nGGjQvC7KDQmI57P9Aout7HEGwFpdjijdAT7Oo4HKobsWyLXkUMBbUGN2tIxYoFCC6XrvdGdFtOOtsq86AaaPFpepSlbggjAmiKrS2W9vwH2OlCoi0tFR-WvaZsAEnr528X19EhscDATWJqMGg28JDQIy4XY-15MHrWZdAJDy0JJTABPQp4DIbPBQbfgNf7qB_WxrYIwulzeuB9dstvanB5vbPPiVtGDwBqNR8V6KYLfbVIlEwfU8WdTO1VQJiw9o5YGEMMLjt3BTfH-qZtHgfpKqsJCieHQ5ec2qxVL3IWmp1_4ioaKbpBVAeGN_z3kfZMKxtyeKuitx1lBjHKUrnML_glPr8mvoCshRZBNoYn5vIzsPKg3T8V6xXZRt8JnG6uIuuxsOiFKY3osmr-PmfsDi7ESTFMSqWd54Dk7Qzm39qU44QQCMlpRBH5mkfjGfmBd_0_b2-UNb5LF1_2uxhjjPoPEX1YYarkmyZ15lNlap4-3TF-QL-TzlDRdnLLiR59D31FRgvQjxUmQLt4wMoJ1aY2yglKGe_CPAh8QOLu6A7Jh3k-SUae4eFL-gqRs1JHYAMEjTCnnGdTCxK9ReSKtn7eztbQ2Yb3rNiUjOkRRWg3tWV2BUuNPdW2mbiWjpo5WlFDc_AnZF7RRjn7TbJ0UbbWYmRZAZyBcHrAXrYFzP9GgUld5Lx1epk2UD7XgdTmOVrpJ8OSMu_Mi30KZRhYan6D5G2JamBtmmTdfKoehfHdL9Lxm3yDf2ZoYv6ADf4ispMkErKXP8B6sprsrBHCOsJGqSAOx6DKEGY6-Ko0hIfRMgqAxkXmNNxFqKIu4npQy1Ae32gAVVlYMDsijZrAIsnGmPBHsDaHvT2g4SZZcYITw8t0K2FJwuv0s-Wx9A8OAC-2c8R8I0gxQt_SXBHXx0_EnLIH8FvmuQexwUw&opi=122715837)Learn moreReplayLearn more