---
title: "daemonize(1): run program as Unix daemon - Linux man page"
source: "https://linux.die.net/man/1/daemonize"
---

# daemonize(1) - Linux man page

## Name

daemonize - run a program as a Unix daemon

## Synopsis

**daemonize** [-a] [-c *directory* ] [-e *stderr* ] [-o *stdout* ] [-p *pidfile* ] [-l *lockfile* ] [-u *user* ] [-v] *path [arg] ...*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrGLF-o4BaqWPNISytdEPia6eqAKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAp0qKCVbv4M-qAMByAPLBKoE2wFP0OoonR2yAk8VIQLoEZ6o6NvHX0GpSS_6VHA4zYBLp7EDiwJPXgIwKzitEHgSonZ6EYB182WkiaHAozvlH_V3NAuaBLkSoegxhdkmujW_AqqCzaj6juTX9COII1Jum3mQxNLHu9_5HpX7WrYG7JWdzbQBYmJM4gOEGxf_eELvzG4sljdg7c5Q5I7P2yXnfdM4SC2UxpzPffnIY6aPr1W2ty0Jj_hQI34tY_pOlZqw7s4dfwgtVDyvnH0onuls_CeEB13G2DJ3Fxwlza3lo4Rt0xL81L8-rM1yHDvABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj59Mm_5LCUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiR_My_5LCUAxUEWS0EHQmXByXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE&num=1&cid=CAQS0gEABaugfcbssSHEIY83N4TlJkGDCr5AkYoMhuQNkMZLr9H06y7Uui26XBVsQafAhzTaVH4kfNsl8SFlDFeNigzzeq960GGVjTY3oSMDswuMv4iWfGD_rhRs6jdu66H9_fQYg26t0C-4vKDpRaR1JwFfWG_F5VNptr0-qZk4osR3Hu4i-nmrhQup9cyIOolW9j4jM92SoyMsw95LOv_C0VPkCOZ5cyFEzneLjX7AJUgqVTdyy2x58U-dit077gYhUaMsOqTRlQIQe26VyGuvlzl1r2UYAQ&sig=AOD64_1vIP4CdBpeCwz8kQeIAaWlso7eZA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrGLF-o4BaqWPNISytdEPia6eqAKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAp0qKCVbv4M-qAMByAPLBKoE2wFP0OoonR2yAk8VIQLoEZ6o6NvHX0GpSS_6VHA4zYBLp7EDiwJPXgIwKzitEHgSonZ6EYB182WkiaHAozvlH_V3NAuaBLkSoegxhdkmujW_AqqCzaj6juTX9COII1Jum3mQxNLHu9_5HpX7WrYG7JWdzbQBYmJM4gOEGxf_eELvzG4sljdg7c5Q5I7P2yXnfdM4SC2UxpzPffnIY6aPr1W2ty0Jj_hQI34tY_pOlZqw7s4dfwgtVDyvnH0onuls_CeEB13G2DJ3Fxwlza3lo4Rt0xL81L8-rM1yHDvABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj59Mm_5LCUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiR_My_5LCUAxUEWS0EHQmXByXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE&num=1&cid=CAQS0gEABaugfcbssSHEIY83N4TlJkGDCr5AkYoMhuQNkMZLr9H06y7Uui26XBVsQafAhzTaVH4kfNsl8SFlDFeNigzzeq960GGVjTY3oSMDswuMv4iWfGD_rhRs6jdu66H9_fQYg26t0C-4vKDpRaR1JwFfWG_F5VNptr0-qZk4osR3Hu4i-nmrhQup9cyIOolW9j4jM92SoyMsw95LOv_C0VPkCOZ5cyFEzneLjX7AJUgqVTdyy2x58U-dit077gYhUaMsOqTRlQIQe26VyGuvlzl1r2UYAQ&sig=AOD64_1vIP4CdBpeCwz8kQeIAaWlso7eZA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrGLF-o4BaqWPNISytdEPia6eqAKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAp0qKCVbv4M-qAMByAPLBKoE2wFP0OoonR2yAk8VIQLoEZ6o6NvHX0GpSS_6VHA4zYBLp7EDiwJPXgIwKzitEHgSonZ6EYB182WkiaHAozvlH_V3NAuaBLkSoegxhdkmujW_AqqCzaj6juTX9COII1Jum3mQxNLHu9_5HpX7WrYG7JWdzbQBYmJM4gOEGxf_eELvzG4sljdg7c5Q5I7P2yXnfdM4SC2UxpzPffnIY6aPr1W2ty0Jj_hQI34tY_pOlZqw7s4dfwgtVDyvnH0onuls_CeEB13G2DJ3Fxwlza3lo4Rt0xL81L8-rM1yHDvABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj59Mm_5LCUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiR_My_5LCUAxUEWS0EHQmXByXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE&num=1&cid=CAQS0gEABaugfcbssSHEIY83N4TlJkGDCr5AkYoMhuQNkMZLr9H06y7Uui26XBVsQafAhzTaVH4kfNsl8SFlDFeNigzzeq960GGVjTY3oSMDswuMv4iWfGD_rhRs6jdu66H9_fQYg26t0C-4vKDpRaR1JwFfWG_F5VNptr0-qZk4osR3Hu4i-nmrhQup9cyIOolW9j4jM92SoyMsw95LOv_C0VPkCOZ5cyFEzneLjX7AJUgqVTdyy2x58U-dit077gYhUaMsOqTRlQIQe26VyGuvlzl1r2UYAQ&sig=AOD64_1vIP4CdBpeCwz8kQeIAaWlso7eZA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrGLF-o4BaqWPNISytdEPia6eqAKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAp0qKCVbv4M-qAMByAPLBKoE2wFP0OoonR2yAk8VIQLoEZ6o6NvHX0GpSS_6VHA4zYBLp7EDiwJPXgIwKzitEHgSonZ6EYB182WkiaHAozvlH_V3NAuaBLkSoegxhdkmujW_AqqCzaj6juTX9COII1Jum3mQxNLHu9_5HpX7WrYG7JWdzbQBYmJM4gOEGxf_eELvzG4sljdg7c5Q5I7P2yXnfdM4SC2UxpzPffnIY6aPr1W2ty0Jj_hQI34tY_pOlZqw7s4dfwgtVDyvnH0onuls_CeEB13G2DJ3Fxwlza3lo4Rt0xL81L8-rM1yHDvABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj59Mm_5LCUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiR_My_5LCUAxUEWS0EHQmXByXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE&num=1&cid=CAQS0gEABaugfcbssSHEIY83N4TlJkGDCr5AkYoMhuQNkMZLr9H06y7Uui26XBVsQafAhzTaVH4kfNsl8SFlDFeNigzzeq960GGVjTY3oSMDswuMv4iWfGD_rhRs6jdu66H9_fQYg26t0C-4vKDpRaR1JwFfWG_F5VNptr0-qZk4osR3Hu4i-nmrhQup9cyIOolW9j4jM92SoyMsw95LOv_C0VPkCOZ5cyFEzneLjX7AJUgqVTdyy2x58U-dit077gYhUaMsOqTRlQIQe26VyGuvlzl1r2UYAQ&sig=AOD64_1vIP4CdBpeCwz8kQeIAaWlso7eZA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrGLF-o4BaqWPNISytdEPia6eqAKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAp0qKCVbv4M-qAMByAPLBKoE2wFP0OoonR2yAk8VIQLoEZ6o6NvHX0GpSS_6VHA4zYBLp7EDiwJPXgIwKzitEHgSonZ6EYB182WkiaHAozvlH_V3NAuaBLkSoegxhdkmujW_AqqCzaj6juTX9COII1Jum3mQxNLHu9_5HpX7WrYG7JWdzbQBYmJM4gOEGxf_eELvzG4sljdg7c5Q5I7P2yXnfdM4SC2UxpzPffnIY6aPr1W2ty0Jj_hQI34tY_pOlZqw7s4dfwgtVDyvnH0onuls_CeEB13G2DJ3Fxwlza3lo4Rt0xL81L8-rM1yHDvABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj59Mm_5LCUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiR_My_5LCUAxUEWS0EHQmXByXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE&num=1&cid=CAQS0gEABaugfcbssSHEIY83N4TlJkGDCr5AkYoMhuQNkMZLr9H06y7Uui26XBVsQafAhzTaVH4kfNsl8SFlDFeNigzzeq960GGVjTY3oSMDswuMv4iWfGD_rhRs6jdu66H9_fQYg26t0C-4vKDpRaR1JwFfWG_F5VNptr0-qZk4osR3Hu4i-nmrhQup9cyIOolW9j4jM92SoyMsw95LOv_C0VPkCOZ5cyFEzneLjX7AJUgqVTdyy2x58U-dit077gYhUaMsOqTRlQIQe26VyGuvlzl1r2UYAQ&sig=AOD64_1vIP4CdBpeCwz8kQeIAaWlso7eZA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrGLF-o4BaqWPNISytdEPia6eqAKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAp0qKCVbv4M-qAMByAPLBKoE2wFP0OoonR2yAk8VIQLoEZ6o6NvHX0GpSS_6VHA4zYBLp7EDiwJPXgIwKzitEHgSonZ6EYB182WkiaHAozvlH_V3NAuaBLkSoegxhdkmujW_AqqCzaj6juTX9COII1Jum3mQxNLHu9_5HpX7WrYG7JWdzbQBYmJM4gOEGxf_eELvzG4sljdg7c5Q5I7P2yXnfdM4SC2UxpzPffnIY6aPr1W2ty0Jj_hQI34tY_pOlZqw7s4dfwgtVDyvnH0onuls_CeEB13G2DJ3Fxwlza3lo4Rt0xL81L8-rM1yHDvABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj59Mm_5LCUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiR_My_5LCUAxUEWS0EHQmXByXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE&num=1&cid=CAQS0gEABaugfcbssSHEIY83N4TlJkGDCr5AkYoMhuQNkMZLr9H06y7Uui26XBVsQafAhzTaVH4kfNsl8SFlDFeNigzzeq960GGVjTY3oSMDswuMv4iWfGD_rhRs6jdu66H9_fQYg26t0C-4vKDpRaR1JwFfWG_F5VNptr0-qZk4osR3Hu4i-nmrhQup9cyIOolW9j4jM92SoyMsw95LOv_C0VPkCOZ5cyFEzneLjX7AJUgqVTdyy2x58U-dit077gYhUaMsOqTRlQIQe26VyGuvlzl1r2UYAQ&sig=AOD64_1vIP4CdBpeCwz8kQeIAaWlso7eZA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrGLF-o4BaqWPNISytdEPia6eqAKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAp0qKCVbv4M-qAMByAPLBKoE2wFP0OoonR2yAk8VIQLoEZ6o6NvHX0GpSS_6VHA4zYBLp7EDiwJPXgIwKzitEHgSonZ6EYB182WkiaHAozvlH_V3NAuaBLkSoegxhdkmujW_AqqCzaj6juTX9COII1Jum3mQxNLHu9_5HpX7WrYG7JWdzbQBYmJM4gOEGxf_eELvzG4sljdg7c5Q5I7P2yXnfdM4SC2UxpzPffnIY6aPr1W2ty0Jj_hQI34tY_pOlZqw7s4dfwgtVDyvnH0onuls_CeEB13G2DJ3Fxwlza3lo4Rt0xL81L8-rM1yHDvABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj59Mm_5LCUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiR_My_5LCUAxUEWS0EHQmXByXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE&num=1&cid=CAQS0gEABaugfcbssSHEIY83N4TlJkGDCr5AkYoMhuQNkMZLr9H06y7Uui26XBVsQafAhzTaVH4kfNsl8SFlDFeNigzzeq960GGVjTY3oSMDswuMv4iWfGD_rhRs6jdu66H9_fQYg26t0C-4vKDpRaR1JwFfWG_F5VNptr0-qZk4osR3Hu4i-nmrhQup9cyIOolW9j4jM92SoyMsw95LOv_C0VPkCOZ5cyFEzneLjX7AJUgqVTdyy2x58U-dit077gYhUaMsOqTRlQIQe26VyGuvlzl1r2UYAQ&sig=AOD64_1vIP4CdBpeCwz8kQeIAaWlso7eZA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIpfTMv-SwlAMVBFktBB0JlwclEAEYASAAEgKTAvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUVtAxQRGoUtJaTKKRz6TV0MB4w13vfBCjfXobyBUKT0jXRukmydm5Hb-17CK_zrl6LjW7iRYX2IcvBTEZ4QDneHn8B8-KUYPJ-YPnrCllqNOs3JP8znJkNZ452Fy88ot26C_n_g984bErazUr4fH-4efMnkBVMQocNmAwC6GMQS7ed3Xel8iTWddJROd1u-USrlqCbNvt0AnYLSlKI1tpU5xXx0KNODWOasuihULHFo2emefXOgknxRkrZEeqZ2eY_eg1nQxvrFRMmvxYZXAo5e4ppYYJTbpWqg06nBjQHzhNVRSxR06yKSPFH9BOU2xdLEdRSzQg-iOYDKEpls3sOiMqD25zC7TR4qdQ_uJnPrtHU1lst1G4mdcAMT98O8TQ1DRTGECKY57OMA6feiRoBtSuDcYuOh3V1ITOhHXa69Cwje0a_76JZqcoICpWuh11KO4xSUqtK0HzTIAnrSR_fxs5oHGz9hgXuJLEYqa3-6AwlGSPAUcANwEImaeQPLMRwYpoZX9KKDFrnZPcSvIiI4P2hMnwEVXjhke7OUerS0gyoWmuZgqWGwu4l_X-fuu2FChCjNQY12jubXAJdTQVyyJnYrH92ybjlYBarb__zOaQUQdNcie9rgATtenP_BBdQ_EinRicuTkltTssoNf3A92ARUBGF_pxMVIOUGqSAw84ZLUpJEemuqFvK0gq1ds833O1-GZOvT8IxuNLdQKNef5MlPypSbDLFi6Nq4KH1yqNj2un79jiUVi2a3HiULCOSqiu4IHHeVjQTllGvawCROSbpajFoa_ujWJsNZruSG_e54QDgv_Unr9fPr-28JD9SqqHu2iHLCJEP9AUK3Vyk4fGWJkTa1-zOG6W8gmOJ1XqLYmlSRlresRd-KOfWEGUTwTNmVCqVdoRRuIgGQm4v04C-RmnogjQbtrWi5mIylX92eLk4wKxJhJJevhyeDw2dmi6ubT1zVqwtp8KQaTmluyjxI2IfiMoWp1T02X6hsXi5wU2aBEAWFhAjZiTBVGttopoZz4JRcrBp6f35rUnIGQBSodVFZgWHQ5FUQii7XMJAFR3pa1OLIjvTdWZz9RFUf_ONdhY6FTXnKLmW9gyv7-I86RmsUnnn8Yt17IOT_QR1-I7wSNobSidL2BgBR37m60wF0mku0Vk51Wmh4ajB3QBPkBp7uAXpc8VT24UBuM-ZXdk4U_Y4Ik5JWZ1x8rH-dfQq4DPWtrD5aI4eL-gcoCZLFECuumqTkcEyWfqoraAzXEK9M7flHWxGAz5qNvZD5z0RpjG8s_PrXgf8WDPLM9gu5_j6w-F3zPJfnf6LFkqeT8D-A2mwB-3PhnEAVtB6pkJ7-o7uxcIqQpSPodocGNrMTBIBS2WrCCN7JjTaDkVU2SmH7ERMIQugIRAFGOlkwDVbHPDCknG9lfLGnU6046BrfqVHqUPtQVG3KmACKv3EjfrA0XPEllfYL6YMLdoWQlTqse3e1xo0E-oazwta4D4LbuGp0HmNHIQocRg-Tm2k-TMcFxMMOD8nCk7yHaAJQba3MMVMMQrIH8QXPlIWUc8oRHsgu0jx8qTiZE96YgT0mEKASca6C-vgVR3iWBH8Of5P2WJOpGaEaNXqlhRvzLz004cr9SGt-FV1QNtce_8cvv0fBZG--mcYSaJWQFlj7fxBCbQbK05_zlzpBsqGeRiokvtk8bkL9p5oxFsHLFbmOw-Rut46D7zrhwnIpPKOZK0PFpFQ7Zv7dy_UTi8BvGMEExsLtQOFC-k7sChH1dHY6a2UOGVyr73WieT0nWJNF4-3b3sw2FPpqLW3d1SWofvIFTTt1tj7Ek77SgYuuowX5yooHoV1_IgjKIp9YU_4dSCvxWgS5qz9OviWikGlC9XBz3JlmK5QRZW_9CVC5sciIScr8Olrw_syNJXrlbQsJmbRY5y5GuwyTY4iIpPEkisQA25Os4TayCdaNRIliRUPvxWgdU73NbXBTZXQiHd8egBmn8j2xEOfpdEcZxiAtRGhf_3Wozv4k1kAIR2-E6qQI_1dQa7zqfl-TTLd2BXBgoArpbU8asNAqVHXgeK9HlEXisPW6hblzGEpQAny7dLCH96-rp4woX8v2d5NCjxGbNfBlLQ3sPn93clFwql_qP7GEN6tKPt6o-kU2WhH28ECedAVftPcdSrTpQUGGwNuB0_bbj1VtLd73apCneFIkE7ER0WXmXxlwVWW7wAgq8QxNN176Ak7BPBprnfjm9XchwXWrcBwl-ED17_n3cLaDJKFhRQSMUtMKpyMEwDjvLvEFd6OsqDNr6Ivv9OEaa2Nc82N4uGp_QXzBgBTxSiYYBY3VRuZiJhwtvxZKt0EyhMihJ1Ozpx0PQ-0I0rdl4FgPAB08MtvO2mPNsKo_eYrRnaqORc839TbbwUYbUhSmSxqRHE&opi=122715837)

**daemonize** runs a command as a Unix daemon. As defined in W. Richard Stevens' 1990 book, *Unix Network Programming* (Addison-Wesley, 1990), a daemon is 'a process that executes 'in the background' (i.e., without an associated terminal or login shell) either waiting for some event to occur, or waiting to perform some specified task on a periodic basis.' Upon startup, a typical daemon program will:

Close all open file descriptors (especially standard input, standard
: output and standard error)

Change its working directory to the root filesystem, to ensure that
: it doesn't tie up another filesystem and prevent it from being unmounted

Reset its
: *umask* value

Run in the background (i.e.,
: *fork* )

Disassociate from its process group (usually a shell), to insulate
: itself from signals (such as HUP) sent to the process group

Ignore all terminal I/O signals
Disassociate from the control terminal (and take steps not to reacquire one)
Handle any
: SIGCLD signals

Most programs that are designed to be run as daemons do that work for themselves. However, you'll occasionally run across one that does not. When you must run a daemon program that does not properly make itself into a true Unix daemon, you can use **daemonize** to force it to run as a true daemon.

## Options

-a
: Append to the output files, rather than overwriting them (which is the default). Only applicable if *-e* and/or *-o* are specified.

-c *directory*
: Specifies the directory to which to change before running the program. Defaults to "/". The choice for this option is important. The file system containing the daemon's working directory cannot be unmounted while the daemon is running. That's why most daemons are careful to use a working directory on the root file system.

-e *stderr*
: 
  Redirect standard error to the specified file, instead of "/dev/null".
  
  **Warning:** Be careful where you redirect the output! The file system containing the open file cannot be unmounted as long as the file is open. For best results, make sure that this output file is on the same file system as the daemon's working directory. (See the *-c* option.)

-E *name=value*
: Add an environment variable to the environment the daemon will see. The parameter must be of the form *name=value.* This parameter may be specified multiple times.

-o *stdout*
: 
  Redirect standard output to the specified file, instead of "/dev/null".
  
  **Warning:** Be careful where you redirect the output! The file system containing the open file cannot be unmounted as long as the file is open. For best results, make sure that this output file is on the same file system as the daemon's working directory. (See the *-c* option.)

-p *pidfile*
: Causes **daemonize** to write the numeric process ID (PID) of the running daemon to the specified file. This option is useful when the program being daemonized doesn't create its own PID file.

-l *lockfile*
: Single-instance checking. Causes **daemonize** to ensure that no more than one instance of the daemon is running by placing an exclusive lock on given lockfile. If another process already has a lock on the lockfile, *daemonize* exits.

It *is* possible to use the *pidfile* as the lock file (e.g., "-p /var/run/foo -l /var/run/foo"), though typical daemons use separate files.

NOTE: If the executed program decides to close all file descriptors, the single-instance locking will not work, since the lock depends on an open file descriptor. (The operating system kernel removes the lock once the process holding the lock closes the file or exits.) Normal processes that do not daemonize themselves do not usually close all file descriptors.

-u *user*
: Run the program as the specified user. This option only works if **daemonize** is invoked by the superuser. Note: For obvious reasons, it's very dangerous to install **daemonize** as a *setuid-to-root* executable. For that reason, **daemonize** will refuse to run if it detects that it has been installed that way.

-v
: Cause **daemonize** to write verbose messages to standard error, telling what it's doing as it daemonizes the program.

## Notes

If the host operating system provides the ***[daemon](https://linux.die.net/man/3/daemon)** (3)* library routine, **daemonize** will use it. Otherwise, **daemonize** uses its own version of ***[daemon](https://linux.die.net/man/3/daemon)** (3)* . This choice is made at compile time. (BSD 4.4-derived operating systems tend to provide their own ***[daemon](https://linux.die.net/man/3/daemon)** (3)* routine.)

FreeBSD 5.0 introduced a ***daemon** (1)* command that is similar to, but less functional, than **daemonize** .

## License

This program released under a BSD-style license. For more details, consult the LICENSE file accompanying the source distribution, or visit "[http://software.clapper.org/daemonize/LICENSE](http://software.clapper.org/daemonize/LICENSE)".

## See Also

***[daemon](https://linux.die.net/man/3/daemon)** (3)* , ***[setsid](https://linux.die.net/man/2/setsid)** (2)* , *****[flock](https://linux.die.net/man/2/flock)** (2)***

**daemonize** Home Page: [http://software.clapper.org/daemonize/](http://software.clapper.org/daemonize/)

## Author

Brian M. Clapper, *bmc <at> clapper <dot> org*

## Contributors

Support for the *-e* and *-o* options is based on a patch submitted by Tim Starling *(tstarling <at> wikimedia <dot> org).*

Support for the *-l* option is based on a patch submitted by Yakov Lerner *(iler.ml <at> gmail <dot> com).*