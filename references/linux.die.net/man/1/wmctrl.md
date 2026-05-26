---
title: wmctrl(1) - Linux man page
source: "https://linux.die.net/man/1/wmctrl"
---

# wmctrl(1) - Linux man page

## Name

wmctrl - interact with a EWMH/NetWM compatible X Window Manager.

## Synopsis

**wmctrl** [ *options* | *actions* ] *...*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CCLF8SFICauywOP-x5t0P9fD0iAui1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJ68WE9BOgAdHA8rACyAEJqQLYV7mVGcCDPqgDAcgDywSqBN0BT9ClhUTO2dicCMB_lY5WGWbpLdte3A6LFiUs_bzI-ikV7Qq1J-NQO5HqU_RCFBCWhMxsUAkQbBTJMFcwwr7Nqk6WoVgBUwE7VTh-1wJYWS62D7qxrlpteerfUTEVkTPDCIBIqjCH4yhPw9gJRiEOm4lPvAU_m15dO6BGzQkxclAfG-NicIpxRxZlSs3m92NY698pICu7ta1PWLyESGUqUxvCz52z030MDyZJ9MvlhNopjRKVlzgtt4gYfhOJj8__-hIYCqPzOhbZB419J0JsXZrGdFngUa5dOq4e3gLABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljo2sPgnrKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIsvrE4J6ylAMV_5i5BR11OB2x8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAPj0CEESCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE&num=1&cid=CAQS_AEABaugfY2CnJscRAYQsYYxLVzlqcG3SxB1OZwtRm1JjGbhVkcfO9XWusbkcwfWRyy7S8rU-zE7EanqzqajKrDvhj4n79-Izf-k7AkV9uqdcadzYoe_MdfO7MLz5Z2POg39Nsb_Y4pJVVu6z_Xw0IQVH9CD2qsd5pBBVHBTQW0xRjMYrkKUAEbuT2TbT2V4qlTLxwS3OksklIPfjssXQ2zfehyZwXQjtrHmSDPvMTHMYBhA1hoT7vHqdnB1xQUSXYUAMg3RQMQie0YGqacHqLlPuaDA4ZYtQKlSf4tGrFWay7LeCBEwatv56CJUGX12OH3_p-Tis9W6CV15-JIYAQ&sig=AOD64_3Wcf6SLzTZFWPrKezzPBRD-2i2LA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE)[Best hosting panel 2024](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CCLF8SFICauywOP-x5t0P9fD0iAui1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJ68WE9BOgAdHA8rACyAEJqQLYV7mVGcCDPqgDAcgDywSqBN0BT9ClhUTO2dicCMB_lY5WGWbpLdte3A6LFiUs_bzI-ikV7Qq1J-NQO5HqU_RCFBCWhMxsUAkQbBTJMFcwwr7Nqk6WoVgBUwE7VTh-1wJYWS62D7qxrlpteerfUTEVkTPDCIBIqjCH4yhPw9gJRiEOm4lPvAU_m15dO6BGzQkxclAfG-NicIpxRxZlSs3m92NY698pICu7ta1PWLyESGUqUxvCz52z030MDyZJ9MvlhNopjRKVlzgtt4gYfhOJj8__-hIYCqPzOhbZB419J0JsXZrGdFngUa5dOq4e3gLABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljo2sPgnrKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIsvrE4J6ylAMV_5i5BR11OB2x8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAPj0CEESCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE&num=1&cid=CAQS_AEABaugfY2CnJscRAYQsYYxLVzlqcG3SxB1OZwtRm1JjGbhVkcfO9XWusbkcwfWRyy7S8rU-zE7EanqzqajKrDvhj4n79-Izf-k7AkV9uqdcadzYoe_MdfO7MLz5Z2POg39Nsb_Y4pJVVu6z_Xw0IQVH9CD2qsd5pBBVHBTQW0xRjMYrkKUAEbuT2TbT2V4qlTLxwS3OksklIPfjssXQ2zfehyZwXQjtrHmSDPvMTHMYBhA1hoT7vHqdnB1xQUSXYUAMg3RQMQie0YGqacHqLlPuaDA4ZYtQKlSf4tGrFWay7LeCBEwatv56CJUGX12OH3_p-Tis9W6CV15-JIYAQ&sig=AOD64_3Wcf6SLzTZFWPrKezzPBRD-2i2LA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE)[aaPanel](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CCLF8SFICauywOP-x5t0P9fD0iAui1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJ68WE9BOgAdHA8rACyAEJqQLYV7mVGcCDPqgDAcgDywSqBN0BT9ClhUTO2dicCMB_lY5WGWbpLdte3A6LFiUs_bzI-ikV7Qq1J-NQO5HqU_RCFBCWhMxsUAkQbBTJMFcwwr7Nqk6WoVgBUwE7VTh-1wJYWS62D7qxrlpteerfUTEVkTPDCIBIqjCH4yhPw9gJRiEOm4lPvAU_m15dO6BGzQkxclAfG-NicIpxRxZlSs3m92NY698pICu7ta1PWLyESGUqUxvCz52z030MDyZJ9MvlhNopjRKVlzgtt4gYfhOJj8__-hIYCqPzOhbZB419J0JsXZrGdFngUa5dOq4e3gLABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljo2sPgnrKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIsvrE4J6ylAMV_5i5BR11OB2x8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAPj0CEESCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE&num=1&cid=CAQS_AEABaugfY2CnJscRAYQsYYxLVzlqcG3SxB1OZwtRm1JjGbhVkcfO9XWusbkcwfWRyy7S8rU-zE7EanqzqajKrDvhj4n79-Izf-k7AkV9uqdcadzYoe_MdfO7MLz5Z2POg39Nsb_Y4pJVVu6z_Xw0IQVH9CD2qsd5pBBVHBTQW0xRjMYrkKUAEbuT2TbT2V4qlTLxwS3OksklIPfjssXQ2zfehyZwXQjtrHmSDPvMTHMYBhA1hoT7vHqdnB1xQUSXYUAMg3RQMQie0YGqacHqLlPuaDA4ZYtQKlSf4tGrFWay7LeCBEwatv56CJUGX12OH3_p-Tis9W6CV15-JIYAQ&sig=AOD64_3Wcf6SLzTZFWPrKezzPBRD-2i2LA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE)[Install](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CCLF8SFICauywOP-x5t0P9fD0iAui1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJ68WE9BOgAdHA8rACyAEJqQLYV7mVGcCDPqgDAcgDywSqBN0BT9ClhUTO2dicCMB_lY5WGWbpLdte3A6LFiUs_bzI-ikV7Qq1J-NQO5HqU_RCFBCWhMxsUAkQbBTJMFcwwr7Nqk6WoVgBUwE7VTh-1wJYWS62D7qxrlpteerfUTEVkTPDCIBIqjCH4yhPw9gJRiEOm4lPvAU_m15dO6BGzQkxclAfG-NicIpxRxZlSs3m92NY698pICu7ta1PWLyESGUqUxvCz52z030MDyZJ9MvlhNopjRKVlzgtt4gYfhOJj8__-hIYCqPzOhbZB419J0JsXZrGdFngUa5dOq4e3gLABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljo2sPgnrKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIsvrE4J6ylAMV_5i5BR11OB2x8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAPj0CEESCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE&num=1&cid=CAQS_AEABaugfY2CnJscRAYQsYYxLVzlqcG3SxB1OZwtRm1JjGbhVkcfO9XWusbkcwfWRyy7S8rU-zE7EanqzqajKrDvhj4n79-Izf-k7AkV9uqdcadzYoe_MdfO7MLz5Z2POg39Nsb_Y4pJVVu6z_Xw0IQVH9CD2qsd5pBBVHBTQW0xRjMYrkKUAEbuT2TbT2V4qlTLxwS3OksklIPfjssXQ2zfehyZwXQjtrHmSDPvMTHMYBhA1hoT7vHqdnB1xQUSXYUAMg3RQMQie0YGqacHqLlPuaDA4ZYtQKlSf4tGrFWay7LeCBEwatv56CJUGX12OH3_p-Tis9W6CV15-JIYAQ&sig=AOD64_3Wcf6SLzTZFWPrKezzPBRD-2i2LA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CCLF8SFICauywOP-x5t0P9fD0iAui1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJ68WE9BOgAdHA8rACyAEJqQLYV7mVGcCDPqgDAcgDywSqBN0BT9ClhUTO2dicCMB_lY5WGWbpLdte3A6LFiUs_bzI-ikV7Qq1J-NQO5HqU_RCFBCWhMxsUAkQbBTJMFcwwr7Nqk6WoVgBUwE7VTh-1wJYWS62D7qxrlpteerfUTEVkTPDCIBIqjCH4yhPw9gJRiEOm4lPvAU_m15dO6BGzQkxclAfG-NicIpxRxZlSs3m92NY698pICu7ta1PWLyESGUqUxvCz52z030MDyZJ9MvlhNopjRKVlzgtt4gYfhOJj8__-hIYCqPzOhbZB419J0JsXZrGdFngUa5dOq4e3gLABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljo2sPgnrKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIsvrE4J6ylAMV_5i5BR11OB2x8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAPj0CEESCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE&num=1&cid=CAQS_AEABaugfY2CnJscRAYQsYYxLVzlqcG3SxB1OZwtRm1JjGbhVkcfO9XWusbkcwfWRyy7S8rU-zE7EanqzqajKrDvhj4n79-Izf-k7AkV9uqdcadzYoe_MdfO7MLz5Z2POg39Nsb_Y4pJVVu6z_Xw0IQVH9CD2qsd5pBBVHBTQW0xRjMYrkKUAEbuT2TbT2V4qlTLxwS3OksklIPfjssXQ2zfehyZwXQjtrHmSDPvMTHMYBhA1hoT7vHqdnB1xQUSXYUAMg3RQMQie0YGqacHqLlPuaDA4ZYtQKlSf4tGrFWay7LeCBEwatv56CJUGX12OH3_p-Tis9W6CV15-JIYAQ&sig=AOD64_3Wcf6SLzTZFWPrKezzPBRD-2i2LA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI7PTE4J6ylAMV_5i5BR11OB2xEAEYASAAEgIzdfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUyHmewwY7VmIg11A6UnegOaXRl8lMB7Fa7l5h2FgzwnSqW8JJ7PQb2JRKLuU3IvMsUFoXQeU5aC_i8I45LHMgDwXX_FopZrvFDgz7lZtnPxbpjWg7k4fdZWPuNihuuqN5vVlt_6r1NCI4ZzF9PwyEUqyc0jzhOYRTKylBePUPGrI8o2E348FnQYHA8m0SLAjpxVeop9R7C7qxnF7BmPf-EFBjUiv4u64dwivTToeAB1BOOPfvvsO2FQnZLGiKe7NdxYWaozoLE5jLPBMldPvz7_axikEsYO805CoJXHQUt4WfnottOg1cwaexnq6yOtdl8mOgKC2Xe0BAl9e4XrTqAh4hhtZo_aEvjk8Hadnhq0zzFdoz2cn0JO5z5z2NST6NHy8b0VtHgnLFna7MtJd7VYbEjtPk613pHEEFS2PqJKbVumql6U8p1NTjBG11p-gsiMLrWPeiTi1RmqvF5g2m9Jqvo49gRQGblC4hFvC-U9xigyutYF5V_mdKhEtsPmKuKFh7IQLtcl-DFgX-SCwz7Oxjjh15xoEvUTCitcN9pZ0wMqIos8cv4VY2uheGdZEce0Dln8Ay2P5cwsyBT48-UE3sxBIqJwA0dUEBNUVPST7Pd9p0ypFXGrla3bxl-Ja-Mp58q3mPNtFW1DZr2ESzbqm22fy6RKIVQxaDeQq6VHHHK4Y1bjpt-yUOk8rWM4GK3uhigeubkAmwF0R0hBQUgYsrryBNX73fieUhFWIXNt7x-Ir0azh2J5k0ffIb4qgWIrEOZh_2msssX3N7Pj7qiX_v-Rzawg6jNbsoviSsPiyL_hYk_iWs5KTFNEM08o2nXQnYyXUzbsJo4AC1uNWRK6NlIqf6-gG8DY-bhX4DbDa5W4SZi29JvoJpuWomqZbWvhNmg8c0o3gJB3hpt__08Gch9fNY7Qt7gqCJtxf-mKyftsRlc2u-uJac9ernbWVblyEaSO0KCjyDFNVk46kuuqlPoZgb_hkTzCt7BZeY0ZWlgfjRLJ2d6K-HVAi9Jel9MXSaOodnhLRfgtCDJI_LsCxlT9wr6CrZ8jHqsVWalhWB72PSz3nMB6pcZ-DPL4msho0KYwqkBXSJL_bwwwZjDYVGC0083hVXutDtsGvushTvUwvGhWZJjCSW35wr0Tf--CwPbz1RKJ6-1qftPs0zTrLlIhO8AFy2yKlX6ePgPdP4fUInssFOgUpiqdrRIrrK_wF5q86RQo-SCQDz-2IhpAFDRE8zQNf9Ahoyvp0DLPy0gtVCwTCjs40szgVmLIKmZHxpGtsqGfmBOjKOkOEZRX7GKx1nP_F1ejDvLyuAIWesYn0VqaEm5kTfu924SLY7D1I19inGELbXT_40QZ6AQLsaHXszCX-8JZROEDehHqCDVPZT0XueHU4Hr21FF7_I_8IsbEQBqhHQ1KRWUzdymE4X4VcQO5AjQKNoLfCSEK40VbIxFklhVKj1XiINaYsGsNZlT2B4L7UiL9uOn3lGiF9DTMrrdH4IUCu2OIq6z61DH3sWJmxxLMp4XpiPXZ8e0MkeLic64nyerOgQ2HEMgzgQpsEzDSb5ViYypVD8vwXJ3CyobsKTG5GVyPcynFtgNxl16zgdNyrEeDshXMlzo4tJWkYKgZxdB6I5LiuCqGNLrXRVLGV1y73kXpCKjNwvZNhAVbPi4MDp_Dwf9dmjZjAfDnrSZJHr-XIQi5SKaJs83tgmp_DDR_fdxDtCx5T_4U1PNIrBwuHIFVbIhq8sD5joaDtmk-PcV0_pEJLmhFXkGpTKbtVdk4BtrQyuImelGtquJsOL9DwUPctmpDZsRtnvZxEvfFTB5Btqe01o9EWw9H3lYJBhLn7qur8pp8bbKqSiK_NedbLyp8ZKTEsBCAcj6wKWOUxWycd1NPIpeanH3cDsbQ4UyZxqPA_dSmfl2N2XfevTPazaM8ysENSa1ab1kIM2bve5vFZkD1dNChaV_l30opvvmUVM1pz3TyHwqkPLwbzoRQWYfy2vlRZoLB3uZf0oAXcHlIQvnzhTfc_YZHBAglVufUAtN27FDczy0qIWv-RoQ-fwzkMDP__u5zzTk6yS-Ahh-ToA5z5FUjaZylZyoC1r6WduMEjbQI2VPFtF8C4XU3wsMCm_VdTxiIIPCQomTXvP2qFqRqkjxMHUNlLyP_xGJxgsj_RvDCg_oWjv3sb9f9whhQk5m0XnAoxD8o6X6Sa6VKALXidRSxMMSTY6oIjQgT8H2RtP7CI3kNxdo25_D_IQA1SBUTLoHlQLM1Wft-HSXMSsxqZZECAXP8KnMSiBKbUU5S64WACfeeYQ_3qXi8010J_iFigeYYvPd2pjfeHzTodjguu0yB40eeCPrWLYOrA_1wtvIkylZVHPTvbneVV4rvIR1R5vvl9BOZ-OLf_w3rr7EfXhDZ7iQUQqTgKtPu6iB2iKwwUOErY3HpoeIzHM5G_pZ79YwxyRsJb3zZ1V3e9ETTLvKGi69gnJZ5wExdisdkLky7j7DvApiTYa9S5GicIOtkR_pMuaPYFul2_LtOM9HZuZmB2K0oy4HUXETuTMKZWjZxn1tpmixIspPt7e8eRvS-8evXdbw4XsuLbntD0753K7nUmqcVaLktJjY-0zyX5GqPd5c3j89BjUqQd7UcEPM0JOtBIwX5XiMuq49fT88UzoQqXqDpyvU-lXjOA775mZgcIekUiH4yXkJcYCsFNHpVnSxcwTJJ1ceoKnWxCePevBgK0uVn6aHIg-BBDCGrVafW7TwLmH9jwx6AhKL45YxMTyibey56zSD97wvlYMIqvo8YaYzXsYHizuCBSSGyw1QlIvnBFvmEYq-_19KgiOVGf07UIYP-pBXcLh5my0dXPsru2-X-SL1Df_ah-fycf6usvO97rWRwFt4sdSek9rN-T-4iy12Zwp0wtM8OGK3vpsCTX2Mg3JVJTV1brsTQJvOQnreUfkHR8svGNeKttxkSo2qI4sEKqlXF7vWzMYTM-HDkt1b2UetP6Y4J5ET--HksUI7AuIzJGZoU3fWFZlQkkx6aQJJnFwDs6hbBY7rSuutCBSig0ymS22DVR6bn3VXOE4jDHah1bZMQeRz8A&opi=122715837)

**wmctrl** is a command that can be used to interact with an X Window manager that is compatible with the EWMH/NetWM specification. **wmctrl** can query the window manager for information, and it can request that certain window management actions be taken.

**wmctrl** is controlled entirely by its command line arguments. The command line arguments are used to specify the action to be performed (with options that modify behavior) and any arguments that might be needed to perform the actions.

The following sections define the supported actions and options. Arguments to the actions and options are written in the form *<ARGNAME>* in the descriptions below. The detailed syntax for writing arguments are in a single section dedicated to that purpose.

## Actions

The following command line arguments can be specified to invoke a **wmctrl** action. Only one action can be executed with the invocation of the **wmctrl** command.

**-a** *<WIN>*
: Switch to the desktop containing the window *<WIN>* , raise the window, and give it focus.

**-b ( add | remove | toggle),** *prop1* **[,** *prop2* **]**
: Add, remove, or toggle up to two window properties simultaneously. The window that is being modified must be identified with a **-r** action. The property change is achived by using the EWMH _NET_WM_STATE request. The supported property names (for *prop1* and *prop2* ) are **modal** , **sticky** , **maximized_vert** , **maximized_horz** , **shaded** , **skip_taskbar** , **skip_pager** , **hidden** , **fullscreen** , **above** and **below** . Two properties are supported to allow operations like maximizing a window to full screen mode. Note that this action is made up of exactly two shell command line arguments.

**-c** *<WIN>*
: Close the window *<WIN>* gracefully.

**-d**

List all desktops managed by the window manager. One line is output for each desktop, with the line broken up into space separated columns. The first column contains an integer desktop number. The second column contains a '*' character for the current desktop, otherwise it contains a '-' character. The next two columns contain the fixed string **DG:** and then the desktop geometry as ' *<width>* x *<height>* ' ( *e.g.* '1280x1024'). The following two columns contain the fixed string **VP:** and then the viewport position in the format ' *<y>* , *<y>* ' ( *e.g.* '0,0'). The next three columns after this contains the fixed string **WA:** and then two columns with the workarea geometry as ' *X* , *Y* and *W* x *H* ' ( *e.g.* '0,0 1280x998'). The rest of the line contains the name of the desktop (possibly containing multiple spaces).
**-e** *<MVARG>*
: Resize and move a window that has been specified with a **-r** action according to the *<MVARG>* argument.

**-g** *w* **,** *h*

Change the geometry (common size) of all desktops so they are *w* pixels wide and *h* pixels high. *w* and *h* must be positive integers. A window manager may ignore this request.

**-h**

Print help text about program usage.
**-I** *name*
: Set the icon name (short title) of the window specified by a **-r** action to *name* .

**-k ( on | off )**
: Turn on or off the window manager's "show the desktop" mode (if the window manager implements this feature).

**-l**

List the windows being managed by the window manager. One line is output for each window, with the line broken up into space separated columns. The first column always contains the window identity as a hexadecimal integer, and the second column always contains the desktop number (a -1 is used to identify a sticky window). If the **-p** option is specified the next column will contain the PID for the window as a decimal integer. If the **-G** option is specified then four integer columns will follow: x-offset, y-offset, width and height. The next column always contains the client machine name. The remainder of the line contains the window title (possibly with multiple spaces in the title).

**-m**

Display information about the window manager and the environment.

**-n** *N*

Change the number of desktops to *N* (a non-negative integer).
**-N** *name*
: Set the name (long title) of the window specified by a **-r** action to *name* .

**-o** *x* **,** *y*

Change the viewport for the current desktop. The values *x* and *y* are numeric offsets that specify the position of the top left corner of the viewport. A window manager may ignore this request.
**-r** *<WIN>*
: Specify a target window for an action.

**-R** *<WIN>*
: Move the window *<WIN>* to the current desktop, raise the window, and give it focus.

**-s** *<DESK>*
: Switch to the desktop *<DESK>* .

**-t** *<DESK>*
: Move a window that has been specified with the **-r** action to the desktop *<DESK>* .

**-T** *name*
: Set the both the name (long title) and icon name (short title) of the window specified by a **-r** action to *name* . This action is like using the **-N** and **-I** actions at the same time (which would otherwise be impossible since **wmctrl** can execute only one action at a time).

## Options

The following options modify the default actions, or they modify the interpretation of arguments.

**-F**

Window name arguments ( *<WIN>* ) are to be treated as exact window titles that are case sensitive. Without this options window titles are considered to be case insensitive substrings of the full window title.

**-G**

Include geometry information in the output of the **-l** action.

**-i**

Interpret window arguments ( *<WIN>* ) as a numeric value rather than a string name for the window. If the numeric value starts with the prefix '0x' it is assumed to be a hexadecimal number.

**-p**

Include PIDs in the window list printed by the **-l** action. Prints a PID of '0' if the application owning the window does not support it.

**-u**

Override auto-detection and force UTF-8 mode.

**-v**

Provide verbose output. This is really useful when debugging **wmctrl** itself.
**-w** *[ <WORKAROUND>[,<WORKAROUND>]... ]*
: Use workarounds specified in the argument.

**-x**

Include WM_CLASS in the window list or interpret <WIN> as the WM_CLASS name.

## Arguments

*<DESK>*

A Desktop is always specified by an integer which represents the desktop numbers. Desktop numbers start at 0. Use -1 to pin to all desktops.
*<MVARG>*
: A move and resize argument has the format **'** *g* **,** *x* **,** *y,* **w** *,* **h** *'.* All five components are integers. The first value, *g* , is the gravity of the window, with 0 being the most common value (the default value for the window). Please see the EWMH specification for other values.
: The four remaining values are a standard geometry specification: *x* **,** *y* is the position of the top left corner of the window, and *w* **,** *h* is the width and height of the window, with the exception that the value of -1 in any position is interpreted to mean that the current geometry value should not be modified.

*<WIN>*

This argument specifies a window that is the target of an action. By default the argument is treated as if were a string, and windows are examined until one is found with a title the contains the specified string as a substring. The substring matching is done in a case insensitive manner. The **-F** option may be used to force exact, case sensitive title matching. The option **-i** may be used to interpret the window target as a numeric window identity instead of a string.
: 
  The window name string **:SELECT:** is treated specially. If this window name is used then **wmctrl** waits for the user to select the target window by clicking on it.
  
  The window name string **:ACTIVE:** may be used to instruct **wmctrl** to use the currently active window for the action.

*<WORKAROUND>*
: There is only one work around currently implemeted. It is specified by using the string **DESKTOP_TITLES_INVALID_UTF8** and it causes the printing of non-ASCII desktop tiles correctly when using Window Maker.

## Examples

Getting a list of windows managed by the window manager

: wmctrl -l

Getting a list of windows with PID and geometry information.
: wmctrl -p -G -l

Going to the window with a name containing 'emacs' in it
: wmctrl -a emacs

Shade a window with a title that contains the word 'mozilla'
: wmctrl -r mozilla -b add,shaded

Close a very specifically titled window sticky
: wmctrl -F -c 'Debian bug tracking system - Mozilla'

Toggle the 'stickiness' of a window with a specific window identity
: wmctrl -i -r 0x0120002 -b add,sticky

Change the title of window to a specified string but choose the window by clicking on it
: wmctrl -r :SELECT: -T "Selected Window"

## See Also

**[zenity](https://linux.die.net/man/1/zenity)** (1) is a useful dialog program for building scripts with **wmctrl** .

Some examples of EWMH/NetWM compatible window managers include recent versions of Enlightenment, Icewm, Kwin, Sawfish and Xfce.

## Author

wmctrl was written by Tomas Styblo <[tripie@cpan.org](mailto:tripie@cpan.org)>.

This manual page was written by Shyamal Prasad <[shyamal@member.fsf.org](mailto:shyamal@member.fsf.org)> for the Debian project (but may be used by others).

## Referenced By

**[fluxbox-remote](https://linux.die.net/man/1/fluxbox-remote)** (1), **[musca](https://linux.die.net/man/1/musca)** (1)