---
title: "cssh(1): Cluster administration tool - Linux man page"
source: "https://linux.die.net/man/1/cssh"
---

# cssh(1) - Linux man page

## Name

cssh, crsh, ctel - Cluster administration tool

## Synopsis

cssh [options] [[user@]<server>[:port]|<tag>] [...] crsh [options] [[user@]<server>[:port]|<tag>] [...] ctel [options] [<server>[:port]|<tag>] [...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[CDN加速包 限  
时优惠](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-F38_I0Bao2KINOL_tMPwfuV8A390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3QFP0E4mdx1REJ_sxf8msGcaW827Rv9iQWRxZjlV8ZVjvJ-4jfKJgZdlefOFfu3DiHecwrdCqQYt50OwpIkVCbR4dUWglL91iWyfn7WPaPu4M3r3IVDo9B86IhJwmsxdAq737_HwPefx-bff3_BR2XRh5yei9_dkKNSM3UymrE5db9wy41nhXr-QWGaPTw2CJtcxNvslM0TlG2_hm1iG126j7KvnzaU123jUh18mQUGaSgLM1Hp9YkIVBSQC3mOU8IGn9Gqjw-5bvmFfhW2PGUKe-4Ds68x0DLNHPiAeNMAE-dX4w9MFiAWNrevHV4AHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLyIpsbjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwj9_6nG47CUAxXThX8EHcF9Bd7wDQKIDgnYEwOIFArQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE&num=1&cid=CAQS0QEABaugfZQEK_VaGTKirMaIswxjWjnP-i2fVlKH8XvL2U5mQ0g5Xdzr6vP21P48Wk4Lj4Of8AFb4jmnNeOGtyXN7mGoB77dnjJbqhG_3wlI1Lqbmo0zSdbt2k75r-YbVLL2K48dxZsWiV9ChTUP5IZ-ozhX_GLJa9zyMM_nz_6aVe5_55-V36Q2c3-nb7fR5V0cgRMQ-nuS6e-6MbO8bfPqs7FQIpcip-Fat3g-Rex9E3xa18GdZpw6PVOuw1DcqcLu5JFfoKMgKr86Zfv54Gjw6RgB&sig=AOD64_3N7u3H12h5Vk8nAzB_myh6hfPDtw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[多种规格和加速区域，低延迟，高  
并发，稳定流畅网络体验，适配视频  
直播，境外加速等场景。](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-F38_I0Bao2KINOL_tMPwfuV8A390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3QFP0E4mdx1REJ_sxf8msGcaW827Rv9iQWRxZjlV8ZVjvJ-4jfKJgZdlefOFfu3DiHecwrdCqQYt50OwpIkVCbR4dUWglL91iWyfn7WPaPu4M3r3IVDo9B86IhJwmsxdAq737_HwPefx-bff3_BR2XRh5yei9_dkKNSM3UymrE5db9wy41nhXr-QWGaPTw2CJtcxNvslM0TlG2_hm1iG126j7KvnzaU123jUh18mQUGaSgLM1Hp9YkIVBSQC3mOU8IGn9Gqjw-5bvmFfhW2PGUKe-4Ds68x0DLNHPiAeNMAE-dX4w9MFiAWNrevHV4AHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLyIpsbjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwj9_6nG47CUAxXThX8EHcF9Bd7wDQKIDgnYEwOIFArQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE&num=1&cid=CAQS0QEABaugfZQEK_VaGTKirMaIswxjWjnP-i2fVlKH8XvL2U5mQ0g5Xdzr6vP21P48Wk4Lj4Of8AFb4jmnNeOGtyXN7mGoB77dnjJbqhG_3wlI1Lqbmo0zSdbt2k75r-YbVLL2K48dxZsWiV9ChTUP5IZ-ozhX_GLJa9zyMM_nz_6aVe5_55-V36Q2c3-nb7fR5V0cgRMQ-nuS6e-6MbO8bfPqs7FQIpcip-Fat3g-Rex9E3xa18GdZpw6PVOuw1DcqcLu5JFfoKMgKr86Zfv54Gjw6RgB&sig=AOD64_3N7u3H12h5Vk8nAzB_myh6hfPDtw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-F38_I0Bao2KINOL_tMPwfuV8A390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3QFP0E4mdx1REJ_sxf8msGcaW827Rv9iQWRxZjlV8ZVjvJ-4jfKJgZdlefOFfu3DiHecwrdCqQYt50OwpIkVCbR4dUWglL91iWyfn7WPaPu4M3r3IVDo9B86IhJwmsxdAq737_HwPefx-bff3_BR2XRh5yei9_dkKNSM3UymrE5db9wy41nhXr-QWGaPTw2CJtcxNvslM0TlG2_hm1iG126j7KvnzaU123jUh18mQUGaSgLM1Hp9YkIVBSQC3mOU8IGn9Gqjw-5bvmFfhW2PGUKe-4Ds68x0DLNHPiAeNMAE-dX4w9MFiAWNrevHV4AHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLyIpsbjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwj9_6nG47CUAxXThX8EHcF9Bd7wDQKIDgnYEwOIFArQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE&num=1&cid=CAQS0QEABaugfZQEK_VaGTKirMaIswxjWjnP-i2fVlKH8XvL2U5mQ0g5Xdzr6vP21P48Wk4Lj4Of8AFb4jmnNeOGtyXN7mGoB77dnjJbqhG_3wlI1Lqbmo0zSdbt2k75r-YbVLL2K48dxZsWiV9ChTUP5IZ-ozhX_GLJa9zyMM_nz_6aVe5_55-V36Q2c3-nb7fR5V0cgRMQ-nuS6e-6MbO8bfPqs7FQIpcip-Fat3g-Rex9E3xa18GdZpw6PVOuw1DcqcLu5JFfoKMgKr86Zfv54Gjw6RgB&sig=AOD64_3N7u3H12h5Vk8nAzB_myh6hfPDtw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-F38_I0Bao2KINOL_tMPwfuV8A390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3QFP0E4mdx1REJ_sxf8msGcaW827Rv9iQWRxZjlV8ZVjvJ-4jfKJgZdlefOFfu3DiHecwrdCqQYt50OwpIkVCbR4dUWglL91iWyfn7WPaPu4M3r3IVDo9B86IhJwmsxdAq737_HwPefx-bff3_BR2XRh5yei9_dkKNSM3UymrE5db9wy41nhXr-QWGaPTw2CJtcxNvslM0TlG2_hm1iG126j7KvnzaU123jUh18mQUGaSgLM1Hp9YkIVBSQC3mOU8IGn9Gqjw-5bvmFfhW2PGUKe-4Ds68x0DLNHPiAeNMAE-dX4w9MFiAWNrevHV4AHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLyIpsbjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwj9_6nG47CUAxXThX8EHcF9Bd7wDQKIDgnYEwOIFArQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE&num=1&cid=CAQS0QEABaugfZQEK_VaGTKirMaIswxjWjnP-i2fVlKH8XvL2U5mQ0g5Xdzr6vP21P48Wk4Lj4Of8AFb4jmnNeOGtyXN7mGoB77dnjJbqhG_3wlI1Lqbmo0zSdbt2k75r-YbVLL2K48dxZsWiV9ChTUP5IZ-ozhX_GLJa9zyMM_nz_6aVe5_55-V36Q2c3-nb7fR5V0cgRMQ-nuS6e-6MbO8bfPqs7FQIpcip-Fat3g-Rex9E3xa18GdZpw6PVOuw1DcqcLu5JFfoKMgKr86Zfv54Gjw6RgB&sig=AOD64_3N7u3H12h5Vk8nAzB_myh6hfPDtw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIjfipxuOwlAMV04V_BB3BfQXeEAEYASAAEgJZlvD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU6mxo9p4gkVzVjREimWYskitKgv90myf-G_OfeaD4pcGF0qacTbx7b5n6AC2isNMEL6qfUX-PCq5KwAjIa6eDJfvNi3BSAixSGS_xo1JrlJ3wwfglVl5qdedN-m_TvIig2DPUksFl6hX9dD4RQ_mm6mJf0epJPYpkw9Ves2mtsdV9G4q8x95meyMf1QtbXoZxoi75sGf74_S_v3E49F6JprR85pqN6q0tF0q3ehcUzRnqLve-HT8xRiZUiXaFnJUp3f8LzLF_sBrEo3za0zkfWcmdhNIFUyhfGZJG_T_rcN0OXcoMdcparScVeeztWM5XDKgoQpi_L4sPvh_AuJ3qwWAp38hOdhXyhhKRg2PggVfmxwIuigk3ttgKscDeoBA6bnuJoFslmVMdXgzHpez2ns9tUY0rcDt1Xks7QQ-kzoCHJSOa8ESinYv6SJATNoIuIoIAQzWHO4a8D7ahTDpGObciFx_QetrnkeR_DUMF7r2iN_h5NS7dTpuoEWlh_6hA-nYxEbxqOg2d9dyvMwUXvFNpQ0VjYs5GYgjoFHY5fID-893xR5ddRnHNncAoZzvTaM6nyiGmlTOlujhL0a93y8XkqdHaWhq11e3qt-JIiNvfMdRAgVR1Gq3M_kp5FkALk3Y-13celqxxYBWvsZ4C525uS0WqVXyPSk1YmW9nwY_xrEWdkiqvtM0l0bD6oGWpryQrbZuCuhM0WPGqqp9puS7PT4d0ZhmMHmDXdWiMSkwye7ZSLOZuwr5zVtjWT6EASF6a6dk4XYFfn87eBJEEwLXZhL0tKaafpvJPK1piEXFx62VZFdJ4XmQUmLtp5W-6eRxdDhwlYKRetruuAHxsbnpOw94PXVFAbFF07rGyfooBY5i7ZI9OiNgP64yWk_lGuRffWm6LmJ5GeEk5zPazwwfKomClEvUK2EdDt2zkmZvCw6oEEtpsbIzTZ7FIKgCgX6OOESGLEEeG2N3Uwa8NTCQYi2eWEFNuO-U2BKnEVWduGv3LeyeMMhgZ3uKXSzloXEOgUbWEJRXOkYAAqhEsY_DbZ7Z-XVLUxfDXWLZyBMViHYvY3mKS0dyixaSurJHvxtH-0sM2VbKDvzxZX7WT7c7oD_OwLSZgZnt9itut3lL06wkAfpJc6GpFwRBKhRudvD-uon-BX0ibY_SrxTgxpzm4RhyEbVvSuP-Jcg1SphUVx-ZcMZiTrAM5NMh6727Fqb0VXoXptX5zkTYgiqcJqxg2hZQ1yUM0nzwe5OfcmsTa1uzGmJRqB1OBhZ17MT3rBMohO0YkgWvjuJjOvu3WBsYv6b4-NhVW4cE5IKzXCvI84ogWsQtnyAU2NjpqQz62nz-pW0BVWvvWG7PG5NrAa9lTthV1FAyGJOg_jQrYOd6xJ6bhOXifASx8T1cOwgos9EpaTkp8qOefJztP8yLLU8ZOj_OSP23j8-Gf7-4BP8pKUF3cD0-w64NyiLH3rjk9nUB8FJT1IClSkfdG-CG6xwDjUSLKnMRNgbo3x74aNp8JGHXpmv6J0aLqL26EOzR4l_234f-kIe33hIdHjszxWBtm_MEZ5-xZXZwLOeviCFe-o9fJQqkazaTBTmg7DvlkMqr8iNivPtxQGVwYMDs0I8npLV22H54Ug1kmmFKKCi_e_yqBE-hzR9Pj4VInLk54oBpn5CTCquCG4F8y-A61Yo0hoEiISfQU0tQE_-Wp68HCCGvwuaPn4aU_EDDUm3cFiOLiY24-mKQtK6ymNjtO-Lm2iv1D5e7hpvq-L3YqdWirC3qlzwQhy6zBFLHTJMHtY_94r4mGAafhohdBw-GjfI7glt-YB5iQ98P_y0OkdZZZweHtoQnK1oG5OXP0rQh90NwYrpTwuSRnIMh_4f9mVIxb6FNNe381IWd_YPYfgnNBfaTu9gFAHetGUOZfQgJsLr-XCErarKAjjulRNmIMzlf94uUTpT14nG3uwV3w788h9fkMADnikxbg0HiFPHWGnmZPWlcQbkUmbg3tXct59ZfsQaZ52ttlLyJNkHjH_81y420Bn05ILAHwmUqNm3M9aU8r1L1AMC9lxCvj-VLn1MMSC6DUxPUteEmmNWuRRNr6YduuAC9ILFy9OoiR4xORP0O90Cv2NzlpAkvn4hhVwX-1j3TIksuMyuikKaNgvyDGmn1ZevhD-IesvH7Gb5MyYrtPl6_gIDWIthUNPeqdpbdlIMiyCTTnb_iuVZOEfzMYLrVmeLCAVzrgONoRLe-pXf7pAvQwVFKLR-30I1b96BCZ6HWNg2MGI7ATWdh-6SL7QayKoNxqpvLydeq1sXQPx6wXOhxWAWmkuwfcsiFSnD-WoQ_EVjYqwOCK_RcyYQqNU9BphVIKOAxtQjcnD962k3xriyeYVywPMlQV5XoOGh_EgceUFvUf5rtLMpxL_WxITvDs3FaZvxG4MAfsEFTrLL4lNVXOp2Q&opi=122715837)

The command opens an administration console and an xterm to all specified hosts. Any text typed into the administration console is replicated to all windows. All windows may also be typed into directly.

This tool is intended for (but not limited to) cluster administration where the same configuration or commands must be run on each node within the cluster. Performing these commands all at once via this tool ensures all nodes are kept in sync.

Connections are opened via ssh so a correctly installed and configured ssh installation is required. If, however, the program is called by "crsh" then the rsh protocol is used (and the communications channel is insecure), or by "ctel" then telnet is used.

Extra caution should be taken when editing system files such as /etc/inet/hosts as lines may not necessarily be in the same order. Assuming line 5 is the same across all servers and modifying that is dangerous. Better to search for the specific line to be changed and double-check before changes are committed.

**Further Notes**

Please also see " KNOWN BUGS ".
• The dotted line on any sub-menu is a tear-off, i.e. click on it and the sub-menu is turned into its own window.

• Unchecking a hostname on the Hosts sub-menu will unplug the host from the cluster control window, so any text typed into the console is not sent to that host. Re-selecting it will plug it back in.

• If your window manager menu bars are obscured by terminal windows see the "screen_reserve_XXXXX" options in the *csshrc* file (see " FILES ").

• If the terminals overlap too much see the "terminal_reserve_XXXXX" options in the *csshrc* file (see " FILES ").

• If the code is called as crsh instead of cssh (i.e. a symlink called crsh points to the cssh file or the file is renamed) rsh is used as the communications protocol instead of ssh.

• If the code is called as ctel instead of cssh (i.e. a symlink called ctel points to the cssh file or the file is renamed) telnet is used as the communications protocol instead of ssh.

• When using cssh on a large number of systems to connect back to a single system (e.g. you issue a command to the cluster to scp a file from a given location) and when these connections require authentication (i.e. you are going to authenticate with a password), the sshd daemon at that location may refuse connects after the number specified by MaxStartups in sshd_config is exceeded. (If this value is not set, it defaults to 10.) This is expected behavior; sshd uses this mechanism to prevent DoS attacks from unauthenticated sources. Please tune sshd_config and reload the SSH daemon, or consider using the ~/.ssh/authorized_keys mechanism for authentication if you encounter this problem.

• If client windows fail to open, try running:
"cssh -e {single host name}"

This will test the mechanisms used to open windows to hosts. This could be due to either the "-xrm" terminal option which enables "AllowSendEvents" (some terminal do not require this option, other terminals have another method for enabling it - see your terminal documention) or the "ConnectTimeout" ssh option (see the configuration option "-o" or file "csshrc" below to resolve this).

## Options

Some of these options may also be defined within the configuration file. Default options are shown as appropriate.

--action,-a '<command>'
: Run the command in each session, i.e. "-a 'vi /etc/hosts'" to drop straight into a vi session. NOTE: not all communications methods support this (ssh and rsh should, telnet will not).

--cluster-file,-c <file>
: Use supplied file as additional cluster file (see also " FILES ")

--config-file,-C <file>
: Use supplied file as additional configuration file (see also " FILES ")

-d

DEPRECATED . See '--debug'.

-D

DEPRECATED . See '--debug'.
--debug [number].
: Enable debugging. Either a level can be provided or the option can be repeated multiple times. Maximum level is 4.

--evaluate,-e [user@]<hostname>[:port]
: Display and evaluate the terminal and connection arguments so display any potential errors. The <hostname> is required to aid the evaluation.

--tile,-g|--no-tile,-G
: Enable|Disable window tiling (overriding the config file)

--help,-h|-?
: Show basic help text, and exit

--man,-H
: Show full help test (the man page), and exit

--username,-l $LOGNAME
: Specify the default username to use for connections (if different from the currently logged in user). **NOTE:** will be overridden by <user>@<host>

--options,-o "-x -o ConnectTimeout=10" - for ssh connections
--options,-o "" - for rsh connections
: 
  Specify arguments to be passed to ssh or rsh when making the connection.
  
  **NOTE:** any "generic" change to the method (i.e. specifying the ssh port to use) should be done in the medium's own config file (see ssh_config and *$HOME* */.ssh/config* ).

--port,-p <port>
: Specify an alternate port for connections.

--autoquit,-q|--no-autoquit,-Q
: Enable|Disable automatically quiting after the last client window has closed (overriding the config file)

--show-history,-s
: IN BETA: Show history within console window. This code is still being worked upon, but may help some users.

--term-args,-t ""
: Specify arguments to be passed to terminals being used

--title,-T " CSSH "
: Specify the initial part of the title used in the console and client windows

--output-config,-u
: Output the current configuration in the same format used by the *$HOME* */.csshrc* file.

--version,-v
: Show version information and exit

## Arguments

The following arguments are support:

[user@]<hostname>[:port] ...
: Open an xterm to the given hostname and connect to the administration console. An optional port number can be used if sshd is not listening on standard port (e.g not listening on port 22) and ssh_config cannot be used.

<tag> ...
: 
  Open a series of xterms defined by <tag> within either /etc/clusters or *$HOME* */.csshrc* (see " FILES ").
  
  Note: specifying a username on a cluster tag will override any usernames defined in the cluster

## Key Shortcuts

The following key shortcuts are available within the console window, and all of them may be changed via the configuration files.

Control-q
: Quit the program and close all connections and windows

Control-+
: Open the 'Add **Host** (s) or **Cluster** (s)' dialogue box. Mutiple host or cluster names can be entered, separated by spaces.

Alt-n
: 
  Paste in the hostname part of the specific connection string to each client, minus any username or port, i.e.
  
  "scp /etc/hosts server:files/<Alt-n>.hosts"
  
  would replace the <Alt-n> with the client's name in each window

Alt-r
: Retile all the client windows

## Examples

Open up a session to 3 servers

: $ cssh server1 server2 server3

Open up a session to a cluster of servers identified by the tag 'farm1' and give the controlling window a specific title, where the cluster is defined in one of the default configuration files
: $ cssh -T 'Web Farm Cluster 1' farm1

Connect to different servers using different login names. NOTE: this can also be achieved by setting up appropriate options in the *.ssh/config* file. Do not close cssh when last terminal exits.
: $ cssh -Q user1@server1 admin@server2

Open up a cluster defined in a non-default configuration file
: $ cssh -c $HOME/cssh.config db_cluster

Use telnet on port 2022 instead of ssh
: $ ctel -p 2022 server1 server2

Use rsh instead of ssh
: $ crsh server1 server2

## Files

*/etc/clusters*

: 
  This file contains a list of tags to server names mappings. When any name is used on the command line it is checked to see if it is a tag. If it is a tag, then the tag is replaced with the list of servers. The formated is as follows:
  
  <tag> [user@]<server> [user@]<server> [...]
  
  ```
  i.e.
  
  # List of servers in live
  live admin1@server1 admin2@server2 server3 server4
  ```
  
  All comments (marked by a #) and blank lines are ignored. Tags may be nested, but be aware of recursive tags which are not checked for.
  
  Clusters may also be specified either directly (see "clusters" configuration options) or indirectly (see "extra_cluster_file" configuration option) in the users *$HOME* */.csshrc* file.
  
  NOTE: there is a special cluster tag called "default" - any tags or hosts included within this tag will be automatically opened if no other tags are specified on the command line.

*/etc/csshrc* & *$HOME/.csshrc*
: 
  This file contains configuration overrides - the defaults are as marked. Default options are overwritten first by the global file, and then by the user file.
  
  **NOTE:** values for entries do not need to be quoted unless it is required for passing arguments, i.e.
  
  ```
  terminal_allow_send_events="-xrm '*.VT100.allowSendEvents:true'"
  ```
  
  should be written as
  
  ```
  terminal_allow_send_events=-xrm '*.VT100.allowSendEvents:true'
  ```
: always_tile = yes
: Setting to anything other than "yes" does not perform window tiling (see also -G).
: auto_quit = yes
: Automatically quit after the last client window closes. Set to anything other than "yes" to disable. Can be overridden by "-Q" on the command line.
: clusters = <blank>
: 
  Define a number of cluster tags in addition to (or to replace) tags defined in the */etc/clusters* file. The format is:
  
  ```
  clusters = <tag1> <tag2> <tag3>
  <tag1> = host1 host2 host3
  <tag2> = user@host4 user@host5 host6
  <tag3> = <tag1> <tag2>
  ```
  
  As with the */etc/clusters* file, be sure not to create recursivly nested tags.
: comms = ssh
: Sets the default communication method (initially taken from the name of program, but can be overridden here).
: console_position = <null>
: Set the initial position of the console - if empty then let the window manager decide. Format is '+<x>+<y>', i.e. '+0+0' is top left hand corner of the screen, '+0-70' is bottom left hand side of screen (more or less).
: extra_cluster_file = <null>
: 
  Define an extra cluster file in the format of */etc/clusters* . Multiple files can be specified, seperated by commas. Both ~ and $HOME are acceptable as a to reference the users home directory, i.e.
  
  ```
  extra_cluster_file = ~/clusters, $HOME/clus
  ```
: ignore_host_errors
: THIS OPTION IS DEPRECATED . It has been left in so current systems continue to function as expected.
: key_addhost = Control-Shift-plus
: Default key sequence to open AddHost menu. See below notes on shortcuts.
: key_clientname = Alt-n
: Default key sequence to send cssh client names to client. See below notes on shortcuts.
: key_paste = Control-v
: Default key sequence to paste text into the console window. See below notes on shortcuts.
: key_quit = Control-q
: Default key sequence to quit the program (will terminate all open windows). See below notes on shortcuts.
: key_retilehosts = Alt-r
: Default key sequence to retile host windows. See below notes on shortcuts.
: max_addhost_menu_cluster_items = 6
: Maximum number of entries in the 'Add Host' menu cluster list before scrollbars are used
: max_host_menu_items = 30
: Maximum number of hosts to put into the host menu before starting a new column
: menu_host_autotearoff = 0
: menu_send_autotearoff = 0
: When set to non-0 will automatically tear-off the host or send menu at program start
: mouse_paste = Button-2 (middle mouse button)
: Default key sequence to paste text into the console window using the mouse. See below notes on shortcuts.
: rsh_args = <blank>
: ssh_args = "-x -o ConnectTimeout=10"
: 
  Sets any arguments to be used with the communication method (defaults to ssh arguments).
  
  **NOTE:** The given defaults are based on OpenSSH, not commercial ssh software.
  
  **NOTE:** Any "generic" change to the method (i.e. specifying the ssh port to use) should be done in the medium's own config file (see ssh_config and *$HOME* */.ssh/config* ).
: screen_reserve_top = 0
: screen_reserve_bottom = 60
: screen_reserve_left = 0
: screen_reserve_right = 0
: Number of pixels from the screen side to reserve when calculating screen geometry for tiling. Setting this to something like 50 will help keep cssh from positioning windows over your window manager's menu bar if it draws one at that side of the screen.
: rsh = /path/to/rsh
: ssh = /path/to/ssh
: Depending on the value of comms, set the path of the communication binary.
: terminal = /path/to/terminal
: Path to the x-windows terminal used for the client.
: terminal_args = <blank>
: Arguments to use when opening terminal windows. Otherwise takes defaults from *$HOME* */.Xdefaults* or $<$HOME/.Xresources> file.
: terminal_font = 6x13
: Font to use in the terminal windows. Use standard X font notation.
: terminal_reserve_top = 5
: terminal_reserve_bottom = 0
: terminal_reserve_left = 5
: terminal_reserve_right = 0
: Number of pixels from the terminal side to reserve when calculating screen geometry for tiling. Setting these will help keep cssh from positioning windows over your scroll and title bars or otherwise overlapping the windows too much.
: terminal_colorize = 1
: If set to 1 (the default), then "-bg" and "-fg" arguments will be added to the terminal invocation command-line. The terminal will be colored in a pseudo-random way based on the host name; while the color of a terminal is not easily predicted, it will always be the same color for a given host name. After a while, you will recognize hosts by their characteristic terminal color.
: terminal_bg_style = dark
: If set to dark, the the terminal background will be set to black and the foreground to the pseudo-random color. If set to light, then the foreground will be black and the background the pseudo-random color. If terminal_colorize is zero, then this option has no effect.
: terminal_size = 80x24
: Initial size of terminals to use (note: the number of lines (24) will be decreased when resizing terminals for tiling, not the number of characters (80))
: terminal_title_opt = -T
: Option used with "terminal" to set the title of the window
: terminal_allow_send_events = -xrm '*.VT100.allowSendEvents:true'
: Option required by the terminal to allow XSendEvents to be received
: title = cssh
: Title of windows to use for both the console and terminals.
: unmap_on_redraw = no
: Tell Tk to use the UnmapWindow request before redrawing terminal windows. This defaults to "no" as it causes some problems with the FVWM window manager. If you are experiencing problems with redraws, you can set it to "yes" to allow the window to be unmapped before it is repositioned.
: use_hotkeys = yes
: Setting to anything other than "yes" will disable all hotkeys.
: user = $LOGNAME
: Sets the default user for running commands on clients.
: window_tiling = yes
: Perform window tiling (set to "no" to disable)
: window_tiling_direction = right
: Direction to tile windows, where "right" means starting top left and moving right and then down, and anything else means starting bottom right and moving left and then up
: **NOTE:** The key shortcut modifiers must be in the form "Control", "Alt", or "Shift", i.e. with the first letter capitalised and the rest lower case. Keys may also be disabled individually by setting to the word "null".

*$HOME/.csshrc_send_menu*
: 
  This (optional) file contains items to populate the send menu. The default entry could be written as:
  
  ```
  <send_menu>
    <menu title="Hostname">
        <command>%s</command>
        <accelerator>ALT-n</accelerator>
    </menu>
  </send_menu>
  ```
  
  Submenus can also be specified as follows:
  
  ```
  <send_menu>
    <menu title="Default Entries">
      <detach>yes</detach>
      <menu title="Hostname">
          <command>%s</command>
          <accelerator>ALT-n</accelerator>
      </menu>
    </menu>
  </send_menu>
  ```
  
  **Caveats:**
: There is currently no strict format checking of this file.
: The format of the file may change in the future
: If the file exists the default entry (Hostname) is not added
: The following replacement macros are available:
: 
  %s
  
  Hostname part of the specific connection string to each client, minus any username or port
  
  %u
  
  Username part of the connection string to each client
  
  %h
  
  Hostname of server where cssh is being run from
  
  %n
  
  < RETURN > code
: **NOTE:** requires XML::Simple to be installed

## Known Bugs

1.

Catering for IPv6 addresses is minimal. This is due to a conflict between IPv6 addresses and port numbers within the same server definition since they both use the same seperator, i.e. is the following just an IPv6 address, or an address + port number of 2323?
: 
  ```
  2001:db8::1428:2323
  ```
  
  Exactly - I cannot tell either. the IPv6 address without a port is assumed in those cases where it cannot be determined and a warning is issued.
  
  Possible work arounds include:

a.

Use square brackets around the IPv6 address, i.e. [2001:db8::1428]:2323 or [2001:db8::1428:2323] as appropriate so there is no ambiguity

b.

Use the full IPv6 address if also using a port number - the 8th colon is assumed to be the port seperator.

c.

Define the IPv6 address in your /etc/hosts file, DNS or other name service lookup mechanism and use the hostname instead of the address.

2.

Swapping virtual desktops can a redraw of all the terminal
windows. This is due to a lack of distinction within Tk between switching desktops and minimising/maximising windows. Until Tk can tell the difference between the two events, there is no fix (apart from rewriting everything directly in X)
Anyone with any good ideas to fix the above bugs is more than welcome to get in touch and/or provide a patch.

## Reporting Bugs

• If you have issues running cssh, first try:
"cssh -e [user@]<hostname>[:port]"

This performs two tests to confirm cssh is able to work properly with the settings provided within the *.csshrc* file (or internal defaults).
```
1. test the terminal window works with the options provided

2. test ssh works to a host with the configured arguments
```

Configuration options to watch for in ssh are

```
- Doesnt understand "-o ConnectTimeout=10" - remove the option
  in the F<.csshrc> file

- OpenSSH-3.8 using untrusted ssh tunnels - use "-Y" instead of "-X"
  or use "ForwardX11Trusted yes' in ssh_config (if you change the
  default ssh options from -x to -X)
```
• If you require support, please run the following commands and post it on the web site in the support/problems forum:
"perl -V"

"perl -MTk -e 'print $Tk::VERSION,$/'"

"perl -MX11::Protocol -e 'print $X11::Protocol::VERSION,$/'"

"cat /etc/csshrc $HOME/.csshrc"
• Use the debug switches (-d, -D, or -dD) will turn on debugging output. However, please only use this option with one host at a time, i.e. "cssh -d <host>" due to the amount of output produced (in both main and child windows).

## See Also

<[http://clusterssh.sourceforge.net/](http://clusterssh.sourceforge.net/)>, ssh, Tk::overview, X11::Protocol, perl

## Author

Duncan Ferguson

## Credits

clusterssh is distributed under the GNU public license. See the file *LICENSE* for details.

A web site for comments, requests, bug reports and bug fixes/patches is available at <[http://clusterssh.sourceforge.net/](http://clusterssh.sourceforge.net/)>