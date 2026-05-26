---
title: "tig(1): text-mode interface for git - Linux man pagetemu"
source: "https://linux.die.net/man/1/tig"
---

# tig(1) - Linux man page

## Name

tig - text-mode interface for git

## Synopsis

```
tig        [options] [revisions] [--] [paths]
tig show   [options] [revisions] [--] [paths]
tig blame  [rev] path
tig status
tig <      [git command output]
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CvL2cFz0CarP8MKSwgeAP3aLImQKi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJzxdgnNsCDPqgDAcgDywSqBNQBT9AVusBm6vvZW7pcyKPlw7WLiCpLy1aV1jtzjDe7Hh2zujqYW96Cpexkdu7-nt-AJD0cAYDDXygb870yo-3-i-J_W6YRzoNm1GFTD1F8Ugd4TX8o6BbH17zv5rN-Lak5rZWdRl8jRXG54phJk8Cfd5h_SKVtZm18QLLjf1deCt8cuBN9t2R49DNL-9RkE7Aims5qamHwu4sv4ZjmcOBAH0MZPeiVLo_-nISPaDGdHrWAU-JhRYOsgWujRmlVmDB_DQQLCNXrKtn-9YaVcS5RS0OwASHABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj3ytHFirKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIlOjRxYqylAMVJFgABh1dETIj8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMB49EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE&num=1&cid=CAQS0QEABaugfbD-CiFUOxiKe6mzSexTyvKZZ5DIXzawU9zvN6wlUqnnnTNSzt0SXpKijv5TKkh9XXVXXoyf2tdWRK8iUPOn-BFMuxkQRje-Qv6tBVlPCsjAB9tdMRioOtlxhtLGvNnW7J93fIU4z-jr3tb9qdeiV3_8QvNmb6rGLou3zL395l9ANsWBvs9QiFe8KkG4WAo_BpfVN3ZZonsApxdaXnoOO_YKlH4wFSGXfPYcMza0z0kqFsRdan9-2EHwKQ8KWM6-VJ0t7aTIg2A_Jc1Q6RgB&sig=AOD64_1gcErSGPCeWEUGDyr5Doeuha23eQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE)[aaPanel - Linux Control Panel](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CvL2cFz0CarP8MKSwgeAP3aLImQKi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJzxdgnNsCDPqgDAcgDywSqBNQBT9AVusBm6vvZW7pcyKPlw7WLiCpLy1aV1jtzjDe7Hh2zujqYW96Cpexkdu7-nt-AJD0cAYDDXygb870yo-3-i-J_W6YRzoNm1GFTD1F8Ugd4TX8o6BbH17zv5rN-Lak5rZWdRl8jRXG54phJk8Cfd5h_SKVtZm18QLLjf1deCt8cuBN9t2R49DNL-9RkE7Aims5qamHwu4sv4ZjmcOBAH0MZPeiVLo_-nISPaDGdHrWAU-JhRYOsgWujRmlVmDB_DQQLCNXrKtn-9YaVcS5RS0OwASHABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj3ytHFirKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIlOjRxYqylAMVJFgABh1dETIj8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMB49EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE&num=1&cid=CAQS0QEABaugfbD-CiFUOxiKe6mzSexTyvKZZ5DIXzawU9zvN6wlUqnnnTNSzt0SXpKijv5TKkh9XXVXXoyf2tdWRK8iUPOn-BFMuxkQRje-Qv6tBVlPCsjAB9tdMRioOtlxhtLGvNnW7J93fIU4z-jr3tb9qdeiV3_8QvNmb6rGLou3zL395l9ANsWBvs9QiFe8KkG4WAo_BpfVN3ZZonsApxdaXnoOO_YKlH4wFSGXfPYcMza0z0kqFsRdan9-2EHwKQ8KWM6-VJ0t7aTIg2A_Jc1Q6RgB&sig=AOD64_1gcErSGPCeWEUGDyr5Doeuha23eQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE)[aaPanel](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CvL2cFz0CarP8MKSwgeAP3aLImQKi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJzxdgnNsCDPqgDAcgDywSqBNQBT9AVusBm6vvZW7pcyKPlw7WLiCpLy1aV1jtzjDe7Hh2zujqYW96Cpexkdu7-nt-AJD0cAYDDXygb870yo-3-i-J_W6YRzoNm1GFTD1F8Ugd4TX8o6BbH17zv5rN-Lak5rZWdRl8jRXG54phJk8Cfd5h_SKVtZm18QLLjf1deCt8cuBN9t2R49DNL-9RkE7Aims5qamHwu4sv4ZjmcOBAH0MZPeiVLo_-nISPaDGdHrWAU-JhRYOsgWujRmlVmDB_DQQLCNXrKtn-9YaVcS5RS0OwASHABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj3ytHFirKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIlOjRxYqylAMVJFgABh1dETIj8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMB49EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE&num=1&cid=CAQS0QEABaugfbD-CiFUOxiKe6mzSexTyvKZZ5DIXzawU9zvN6wlUqnnnTNSzt0SXpKijv5TKkh9XXVXXoyf2tdWRK8iUPOn-BFMuxkQRje-Qv6tBVlPCsjAB9tdMRioOtlxhtLGvNnW7J93fIU4z-jr3tb9qdeiV3_8QvNmb6rGLou3zL395l9ANsWBvs9QiFe8KkG4WAo_BpfVN3ZZonsApxdaXnoOO_YKlH4wFSGXfPYcMza0z0kqFsRdan9-2EHwKQ8KWM6-VJ0t7aTIg2A_Jc1Q6RgB&sig=AOD64_1gcErSGPCeWEUGDyr5Doeuha23eQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE)[Install](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CvL2cFz0CarP8MKSwgeAP3aLImQKi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJzxdgnNsCDPqgDAcgDywSqBNQBT9AVusBm6vvZW7pcyKPlw7WLiCpLy1aV1jtzjDe7Hh2zujqYW96Cpexkdu7-nt-AJD0cAYDDXygb870yo-3-i-J_W6YRzoNm1GFTD1F8Ugd4TX8o6BbH17zv5rN-Lak5rZWdRl8jRXG54phJk8Cfd5h_SKVtZm18QLLjf1deCt8cuBN9t2R49DNL-9RkE7Aims5qamHwu4sv4ZjmcOBAH0MZPeiVLo_-nISPaDGdHrWAU-JhRYOsgWujRmlVmDB_DQQLCNXrKtn-9YaVcS5RS0OwASHABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj3ytHFirKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIlOjRxYqylAMVJFgABh1dETIj8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMB49EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE&num=1&cid=CAQS0QEABaugfbD-CiFUOxiKe6mzSexTyvKZZ5DIXzawU9zvN6wlUqnnnTNSzt0SXpKijv5TKkh9XXVXXoyf2tdWRK8iUPOn-BFMuxkQRje-Qv6tBVlPCsjAB9tdMRioOtlxhtLGvNnW7J93fIU4z-jr3tb9qdeiV3_8QvNmb6rGLou3zL395l9ANsWBvs9QiFe8KkG4WAo_BpfVN3ZZonsApxdaXnoOO_YKlH4wFSGXfPYcMza0z0kqFsRdan9-2EHwKQ8KWM6-VJ0t7aTIg2A_Jc1Q6RgB&sig=AOD64_1gcErSGPCeWEUGDyr5Doeuha23eQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CvL2cFz0CarP8MKSwgeAP3aLImQKi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJzxdgnNsCDPqgDAcgDywSqBNQBT9AVusBm6vvZW7pcyKPlw7WLiCpLy1aV1jtzjDe7Hh2zujqYW96Cpexkdu7-nt-AJD0cAYDDXygb870yo-3-i-J_W6YRzoNm1GFTD1F8Ugd4TX8o6BbH17zv5rN-Lak5rZWdRl8jRXG54phJk8Cfd5h_SKVtZm18QLLjf1deCt8cuBN9t2R49DNL-9RkE7Aims5qamHwu4sv4ZjmcOBAH0MZPeiVLo_-nISPaDGdHrWAU-JhRYOsgWujRmlVmDB_DQQLCNXrKtn-9YaVcS5RS0OwASHABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj3ytHFirKUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIlOjRxYqylAMVJFgABh1dETIj8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMB49EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE&num=1&cid=CAQS0QEABaugfbD-CiFUOxiKe6mzSexTyvKZZ5DIXzawU9zvN6wlUqnnnTNSzt0SXpKijv5TKkh9XXVXXoyf2tdWRK8iUPOn-BFMuxkQRje-Qv6tBVlPCsjAB9tdMRioOtlxhtLGvNnW7J93fIU4z-jr3tb9qdeiV3_8QvNmb6rGLou3zL395l9ANsWBvs9QiFe8KkG4WAo_BpfVN3ZZonsApxdaXnoOO_YKlH4wFSGXfPYcMza0z0kqFsRdan9-2EHwKQ8KWM6-VJ0t7aTIg2A_Jc1Q6RgB&sig=AOD64_1gcErSGPCeWEUGDyr5Doeuha23eQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8-PRxYqylAMVJFgABh1dETIjEAEYASAAEgKnsfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXe_vYYdsoMtL26i4EEIdoZ6D274EVYQiBzNUWSyeYsBU6FtaxFCr9yQXsrMniyUV93RNBrXSDdwb_rashlpD08zz9ub_T88Do_SjAtvGL6zSfk819DoAAQ23XXGgpNowNqWCJMd5MRdOQOXw190fO3J9Vw3-e3b50tYVhqh2Sdm1gpsEPU_OWocWte7MOiPg1sH7a6IeFDzfvAaC0d3yRwCeDim7WtqxlNuQsMMSasARkaZoXbboG_fAHMC40el9ebupmxnbig3a9ym2vRmeuvlIkhfNmyH37bapmFSBfOox-wY_mA6vb03Bs4VhaEiJsumgA3lnE61I8YBOa_BBnbQgN8aJGizm2VmINes-XfwkFivdJFlgni-DnjIAB5iDczJW7EOzcxtuo9YxSnL0eSQ5ZU3GvoEjXd248tpY6JXNLYyqg03VTsmqPowt4zhqswxiM0X-0F_1lChxqtfK55X-pF9Z940xxScromBoJseBcslpcbkx0CGYDrE3Y0TbDnkYInAZkbrbdxLBq2KpArYXFPErri4hX5NpZZbEb_8yQxDr1V8-iTate-EQiqRQJXIXrS1rptZ1_JGdcvvj0EaU_io1J0ZxMrF1jLB0QAaA66SdC_4637jsd85Nw8GnBHVUW_JMtGNn1O6AmZF7l4DlsPW3jMIegCccuny9NxG8GX-jLza0ztAbvDwrQoK2-bVf0NHuRni0hdbeQE7fAuAGLkZtC-i0flRSxXO6q2svRTM6E8f4f0xiLCH_45E3WioblEer2JqupR05xy47Mdpp89asBmseLyh-4bOm63FzZg0PCdRUwxf9A-nCWtaagiuAyXRUCCwi24iEfLVXqY4Kttfo-qKZi4Ik4KvNiL_cCfxTY2obT70T9HC2z_uQBvTbfTqKBVliaJqdyZSHKtB_x1Hr1hjHhyent6N9RLD_beAuuj7cgUTHgUIdMx1kCQgedhWpOi02LoWg-uS0t2rb4owQIqzXzDyTApKZnikPwQMr4F5h6nVniE3m3vKtaAS3yYMRW0ZD6bfwlUyvVMh4EaRL0byPGaE8IHEutmbuBBn9F-IrBjebCvjDQJdpz2_TEfK5QX9nKjIa5nwDqpeBqRT_3QVR3-W-Wa5qevfn05o5jReFGWbOLQaKsr2CmHlxSl7pTSBlue1d_x8sp6EGy7_-ZbNLTMq48Ob41_YzGPtjtSbC92FMVYROLw2o8NaXLDh4WNcSjdiQQjFxdtDIvm4b66drPqbfRGSFlwszqwWbwvpE1v9paDr4aWgrFuZ5iAEVbIY3UJVoiw3Wh024CWS36U5h81o2BQrWf_NTrXuee2EZ3nwUbhQM64ubB-694ZLcltjPM7VpqyQwn4uZLeML3KCUH6uZdlB8etbB8F4Lt6GjLLGjAlE7jhGTYz4LwSzUZ6jjTpyVrdR7eL7VWhhwaWBEeudHyu0i6GESIUwDhMKLSh0XCkqEFks-tEJxmeuV6hZKQA4D1abyh1IITBmni6cxS0X3ebKQZU0NIup9C66k_iS9fLOrELaboHpysQopASIfdwC3pvowcyVNKrl1WJmw-iuIIjggWwzo9-3JLJL0fiIfvqCS3PmelqmxacBBzFO7yAJOqD8S-_JKTbJXHvDpvP_MtHn6CjYdoUbHw2gQw_bX4MZtWwUcDWfCvtFJsmRHnQzK1wBkh7eoexAbeomaag7nKnHGZTsybvTFk5aGPwnsfhGVvjtXq7_KNKiQF6Mi2KIss_6mxPkDC5LU04KRfApxqxE7e8_AIQBrkEBmZXutkXzuyoW9kL-EI-tQccQbS2oSsOVt2W_aHzp9Rc8Axu-Xz-GTVPwHegBhZMM6ZbtCfsZO1-bI77VkGNFD4jtzxir1-U456Th0IxtflrakJeteQayvIiFOPq8MhqILOkRK1V-S5On0qbEST2aPQsz6DWo7jlRy37vGfwMoGe3s9nyle5bBivDOHSAgglaaGqNE0IaPyqYz2IKk3ssUb1GrDXvIKFwzJuso7d7dTora8zvNpjyzLGIM1oyAFP6N5_FW4hpUMyGWa2VFajqlUHrxlDc0d784sBBG1as89Yu0DOu9P8lQIGA9sxVWPf9DcX55Jd1XClzUHjoNLgDIVckeWtct1w_CPimZGTgZ-9BY_hvkLzJszpDxtJ8TXtQmdelg9uo4YdJ9sH2bfvgBsA97mhzPaTeunGoh_NfgWrKUAWRxNhnXBTQh9bItZkQRG3CBZsbmN51-YkhYozAJRe8iBPI9EkHEz4Fgxpkt70MMb2migLb3nuOcIbFm7vVDov4doblI_XvePVUumfJuhln62h7yUFJTEyBUOeDhUxr2irsqSjt38SeQ5Qi3_zZFL-5jVAUDrwwbhpYuWAhHr7LGwULJXb5EQesJ3n7v1Hn94NX_bKdDHbLGj-FwnDV0F9psN7LMSMJ_vHsy7GrdiF-AUGQQz2UoJS-P5XiL3LTIx3y737gOhfIlTbdrGGfme67RAbxMihZ78asGSJ-4fb1s1moKkABPV2-CZ5ln8DWDJsljjj7xT_RjAuK70tNwYWqdlDynN-27jID3sgObvdYAgf2KSiB0zkM8ZGuyV7cr9PCIciYKIWpllc0sQfIDojjiM9F7b-18478J5a-juOzJkqqR6EOw&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRH10XbNl7YbecmrmeyIS9-d43NYbyezjGXWQPeha_qH0ihiaxfBW75YMCMmREDYeiyS0WDj4DOoMQEZR-ADGpuyBhvqQ)

Browse changes in a git repository. Additionally, **tig** (1) can also act as a pager for output of various git commands.

When browsing repositories, **tig** (1) uses the underlying git commands to present the user with various views, such as summarized commit log and showing the commit with the log message, diffstat, and the diff.

Using **tig** (1) as a pager, it will display input from stdin and try to colorize it.

## Options

Command line options recognized by tig include all valid **[git-log](https://linux.die.net/man/1/git-log)** (1) and **[git-diff](https://linux.die.net/man/1/git-diff)** (1) options, as well as the following subcommands and tig specific options. The first command line parameter not starting with "-" is interpreted as being either a revision specification or a path and will end the option parsing. All following options will be passed untouched to the underlying git command.

show

: Open diff view using the given git show options.

blame
: Show given file annotated or blamed by commits. Optionally limited from given revision.

status
: Start up in status view.

-v, --version
: Show version and exit.

-h, --help
: Show help message and exit.

## Examples

Display the current branch:

: 
  ```
  $ tig
  ```

Display one or more specific branches:
: 
  ```
  $ tig test master
  ```

Display all branches:
: 
  ```
  $ tig --all
  ```

Display differences between two branches:
: 
  ```
  $ tig test..master
  ```

Display changes for a single file:
: 
  ```
  $ tig -- README
  ```

Display contents of the README file in a specific revision:
: 
  ```
  $ tig show tig-0.8:README
  ```

Display revisions between two dates for a specific file:
: 
  ```
  $ tig --after="2004-01-01" --before="2006-05-16" -- README
  ```

## Environment Variables

In addition to environment variables used by git (e.g. GIT_DIR), tig defines the ones below. The command related environment variables have access to the internal state of tig via replacement variables, such as %(commit) and %(blob). See manpage:tigrc[5] for a full list.

TIGRC_USER

: Path of the user configuration file (defaults to ~/.tigrc).

TIGRC_SYSTEM
: Path of the system wide configuration file (defaults to {sysconfdir}/tigrc).

TIG_LS_REMOTE
: Set command for retrieving all repository references. The command should output data in the same format as **[git-ls-remote](https://linux.die.net/man/1/git-ls-remote)** (1).

TIG_DIFF_OPTS
: The diff options to use in the diff view. The diff view uses **[git-show](https://linux.die.net/man/1/git-show)** (1) for formatting and always passes --patch-with-stat, --find-copies-harder, and -C.

## Files

*~/.tigrc*

: User configuration file. See manpage:tigrc[5] for examples.

*/etc/tigrc*
: System wide configuration file.

*$GIT_DIR/config* , '~/.gitconfig, '/etc/etc/gitconfig
: Git configuration files. Read on start-up with the help of **[git-config](https://linux.die.net/man/1/git-config)** (1).

## Bugs

Known bugs and problems:

: • Proper locale support: in it's current state tig is pretty much UTF-8 only.

## Copyright

Copyright © 2006-2010 Jonas Fonseca < **[fonseca@diku.dk](mailto:fonseca@diku.dk)** [1] >

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

manpage:tigrc[5], manpage:tigmanual[7], **git** (7), **[gitk](https://linux.die.net/man/1/gitk)** (1)

Online resources:

: • Homepage: **[http://jonas.nitro.dk/tig/](http://jonas.nitro.dk/tig/)**
: • Manual: **[http://jonas.nitro.dk/tig/manual.html](http://jonas.nitro.dk/tig/manual.html)**
: • Tarballs: **[http://jonas.nitro.dk/tig/releases/](http://jonas.nitro.dk/tig/releases/)**
: • Git URL: git://repo.or.cz/tig.git (mirror) or **[http://jonas.nitro.dk/tig/tig.git](http://jonas.nitro.dk/tig/tig.git)** (master)
: • Gitweb: **[http://repo.or.cz/w/tig.git](http://repo.or.cz/w/tig.git)**

## Notes

1.

[fonseca@diku.dk](mailto:fonseca@diku.dk)
: [mailto:fonseca@diku.dk](mailto:fonseca@diku.dk)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH_0Wyts1E3KUMVA9JpBFTA&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSbdNgVfV5pgiLdd2dgNO3e4FiScmWxgwJm-n_ZU3Aii0A22DtxOdgUgwqLcFq4numBIlFeHKYBqXo5aMOM6sCI0WP-5w)