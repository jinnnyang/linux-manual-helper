---
title: im_measure(3) - Linux man page
source: "https://linux.die.net/man/3/im_measure"
---

# im_measure(3) - Linux man page

## Name

im_measure - measure colour patches off images

## Synopsis

#include <vips/vips.h>

DOUBLEMASK *im_measure(in, box, h, v, sel, nsel, name)  
IMAGE *in;  
IMAGE_BOX *box;  
int h, v;  
int *sel;  
int nsel;  
char *name;

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVBe97Z4bQwr16Mqd5rPTlkKhMH4UC4y9wGN0lgapd4rRsDOQv001AIY80_fv4Jpr-KaMytemYpj2Xt4YG0q1MI8cjTekP_umAkDJN9aJzBIz3HOofGIOyKwKSOn3MwIq4Y3tARS3dU75XrmOI5ZANJ6RzhnAnPbdzA-JLQIufhBaWZs-yUs-Fffh-b4iXhJBKhY2-v2JBUtQyN41D9qL8qOE7CmMeOskfD-UeSCVUcqmsekgTfp5EXX7ic7YlFMj5kpbP2udkh3kj7cebZApq3ZavdYqZ7f47PUroMzDKkrNmLJr-iJaBpd7njSXT1sSfU0G6zeqsaGfVfBsowMhDDJfQpcoVxSYactqwnGY09-xnL6zr_VgCl_2S_PHZsJxx7gHVNdW7B3nlFLlmHifm1N4iUlYdwNR0tktBwWhiJnHAf0hgJtnzk7681AULo9VRhIBgYkYruv6bEKtG1q5am4MyQ2IpDaUOSz64rDadUVz2FpIhiq888yu2t2179vvgw1QmJGy6OVIzhN3li9q83VLC3GITaTExqZRhJJcHEZQ-9aDA-ogfjtW3XUHcYnqNX1SSxqzpwOaNdjzXXo1AUort2aS8QUIVASa_8wdCu9UOXOPixUXTeSATlM4cZcF9_tXZ5MCv9m3U8cuhueC3xATw1PwFlOiU0nCdzpekhKhCOrfymUSVnzCXBYkKIRNy7_NenJRYYpmETL8bTB3jUvpjP5PAhU0L75eAu_PIaeEAz6LkfCMo_QcTbztlORETZXw6Bb5_c_4tLHIFXFEtuqhq0K5jMh85r571lwWfc-gU7eUxKkkg5-xaVRK-62N1N_9LspqcSfIo_ibcMIakmXoBye3xIzZsmuuJcMKGoCD8WNSVezmdmZu8fO6jU_MZN3TYwHQvEKSwfSjLCNAwaIHJRSVr7GqJ3DbCFTtEd0yQXHAltIPmvPz0fzXbk88F4lPeR7BHiMVKgvkMOavHfdBwLrFAVMavSuH6R1XohgdOnQP3iD5RogL8jqEsYs91yPFtGp2cC8vznDtSDFHxJarA_7XnIfGbKleaMg-sQlQgLdTVQLasuSwj1kJQSHGy7SlJph_fyxxEMyvxtkoMZD6yOp38AkQXQX8ARa34nnB6lF39CYXjxPw6PSpbM1qnaLSLCtd-_V5CKm5EQZEAg86PpywLT7cRPdmcdRDh6riwK9WjeS6v9tsz34PYHxXmXfI7KsP3rRCTbsvlZ0KexX0nlkYZCteIZkfs4aRSQIz1GapsmL36iKYzTcslRumOascR58RzvoOmrljAScU0H4Hxo82FlkkfYKB_zpeHKFpR81hXWJt9BSDbGVFA9nCFMYJslI-Veaddkg3kdqUY-at2RmSSpMTOnldNqlR-X-42VQ1jHGRivECWAVYe7xCB9YRRigikzXIBeyE-ZxRp2p-UndTf3wf_Cymgs9_N6zAEAGOiS3EGzstzh26gxqPq_-2esPMVveV1l7Wdu8h2EGTruVmbHyCB8uDDVLu3nZYbx7miuHPQf1EbYq5oqbN0sQQ8NfKSstK-F2jlh8E-AlgQG-ods_20WWJ5lEryKmPqu9E8Q6t2YK-0W2dz1R28a-Cm6zqP_4jHe6LVAmVGrtND2gVCVwN9Sajdf1tSEsoWBOvWIFahFw5Yzi5HpKUO1m3TAcfVTUtrhUG1pheH9j9npBg0ZPAtjOgE0aiHlReA-9nNb5kUplFMRcOtdH6SYYwDOZcn02OZ5oAWicmuGIeqcPMGyoGi6hOgl1PqMbV9iJdPtYPMAoSw_5wNQx1-lhQvYmKYyIu-sztFrZHQdLy4UksCLCVZGS7uNWG8_k1QPwfUHKPmAda2uA6zNWt6ST7k1lg5zUiU0HGsY0XQKBh1rzzoNYTw7iR6QCnKoeQq-cWnOd6RIS_LhZ1A8EtuURL9egiAaSqpA3yAFj_8bL8bFY4dGSSCFZbNT0U-hy5fCkaZFWeSXROaR0wnxauNPmG4s3NlfsnDy-YPCe-sEQ9nEc3sWQdLEunxZAgC1i3MDxtVEU56cThBfUoUh3rdKGKrSHnhllY97V8bnpHGBHGsQUG9NWL5vur9R8XIkZrt_km33T4B7d9OTZ8eJ-AZ_QyE0FQDLBdqVVdvrDGo6W7XYsur-sgLAv5mdwW6TCTAYjNWlYfZataW8LBzNsEj7BR87WaIwuI-jpXqjKG1yEaND5FjfZkwlaKQQGreForZvyf01PQikXdMlulEAgGKs0L3TJmSGt07sYROH8Gn4S9Q4m4iF8CDyQuffK3Feg_eiQQDkLJs8bha7p-S-HDeW6EJjLMESmao0z4FoUap256SJu0Ip7TDMeMwh2YIZ8TqDcAhkRzVKULCYjsEKRIt4wTHx-Lugib9jbVd0OAZHWW20kVez7IqoTqK5dksc32Bh3qLhoWP09fcJoijjGMeEy1F8P5JzJcB2cW8EHn2L4IHbcfeFnQS2jxzOyyhQCfTx3EyKjO-9SxNbbgOLJTuwDXX3WPUxshspKyiBO1kY7Q&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQhCS7a_U8PMULkEYCyJquNeL3WowFu3_SQBy2py1rNWqXrA8n6Rej7v4EtFc_HR9e840RlLEfTxNoLbgmP7kp4ovfXXg) Analyse a grid of colour patches, producing a DOUBLEMASK of averages. Pass an IMAGE, an IMAGE_BOX, the number of horizontal and vertical patches, an array giving the numbers of the patches to measure (patches are numbered left-to-right, top-to-bottom, starting with 1) and the name we should give the output mask. Return a DOUBLEMASK in which rows are patches and columns are bands. Only the central 50% of each patch is averaged.

Example: 6 band image of 4x2 block of colour patches.  
+---+---+---+---+  
| 1 | 2 | 3 | 4 |  
+---+---+---+---+  
| 5 | 6 | 7 | 8 |  
+---+---+---+---+

Then call im_measure( im, box, 4, 2, { 2, 4 }, 2, "fred" ) makes a mask "fred" which has 6 columns, two rows. The first row contains the averages for patch 2, the second for patch 4.

Output warnings: a warning is issued if the standard deviation of any patch is greater than 20% of the mean of that patch.

## Return Value

NULL on error.

## See Also

***[im_avg](https://linux.die.net/man/3/im_avg)** (3)* , ***[im_deviate](https://linux.die.net/man/3/im_deviate)** (3)* , ***[im_stats](https://linux.die.net/man/3/im_stats)** (3)* .

## Referenced By

**[im_matinv](https://linux.die.net/man/3/im_matinv)** (3)