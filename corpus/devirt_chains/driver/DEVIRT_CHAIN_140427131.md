# Devirtualized pseudocode — chain driver_140427131

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140427131` |
| seed | `0x4448f1e955122b7c` |
| insns_emulated | `4000` |
| expected_insns | `1803` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x10ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1670 |
| raw mem_writes | 5883 |
| stmts after lifting | 3363 |
| constant-only writes before fold | 1802 |
| constant-only writes after fold  | 1802 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1074 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.90 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff0e8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x10b0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2983)
    t2 = concat(extract<63:8>(v2984), (extract<7:0>(v2792) & 0x7f))
    t3 = zext<?>(v3175)
    t4 = concat(extract<63:8>(v3178), (extract<7:0>(v2792) & 0x7f))
    t5 = zext<?>(v3196)
    t6 = zext<?>(v3199)
    t7 = concat(extract<63:8>(v3207), (extract<7:0>(v3199) & 0x7f))
    t8 = concat(extract<63:8>(v2984), 0x0)
    t9 = zext<?>(v3233)
   t10 = zext<?>(v3236)
   t11 = concat(extract<63:8>(v3237), extract<7:0>(v3236))
   t12 = zext<?>(v3253)
   t13 = concat(extract<63:8>(v3200), extract<7:0>(v3199))
   t14 = zext<?>(v3272)
   t15 = concat(extract<63:8>(v3273), (extract<7:0>(v3199) & 0x7f))
   t16 = zext<?>(v3282)
   t17 = concat(0x0, extract<7:0>(v3236))
   t18 = zext<?>(v3343)
   t19 = zext<?>(v3347)
   t20 = zext<?>(v3352)
   t21 = zext<?>(v3360)
   t22 = zext<?>(v3379)
   t23 = zext<?>(v3384)
   t24 = zext<?>(v3392)
   t25 = zext<?>(v3459)
   t26 = zext<?>(v3479)
   t27 = (v3123 + v3480)
   t28 = (v3500 - v3498)
   t29 = zext<?>(v3512)
   t30 = zext<?>(v3522)
   t31 = zext<?>(v3540)
   t32 = concat(0x0, ((v3546 == 0) ? 0x1 : 0x0))
   t33 = zext<?>(v3550)
   t34 = zext<?>(v3572)
   t35 = concat(0x0, ((v3600 == 0) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v3600 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3606)
   t38 = zext<?>(v3614)
   t39 = zext<?>(v3622)
   t40 = zext<?>(v3633)
   t41 = concat(0x0, (((~(v3650) & ~(v3654)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3658)
   t43 = zext<?>(v3661)
   t44 = concat(extract<63:8>(v3273), ((extract<7:0>(v3199) & 0x7f) >> 0x4))
   t45 = concat(extract<63:8>(v3348), (v3346 << 0x3))
   t46 = concat(extract<63:8>(v3348), ((v3346 << 0x3) | ((extract<7:0>(v3199) & 0x7f) >> 0x4)))
   t47 = zext<?>(v3691)
   t48 = zext<?>(v3700)
   t49 = zext<?>(v3709)
   t50 = zext<?>(v3712)
   t51 = zext<?>(v3722)
   t52 = concat(extract<63:16>(v3739), ((extract<15:0>(v3712) + extract<15:0>(v3661)) + zext<?>(v3733)))
   t53 = concat(0x0, (((~(v3767) & ~(v3771)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3782)
   t55 = concat(extract<63:16>(v3783), (extract<15:0>(v3656) + extract<15:0>(v3712)))
   t56 = concat(0x0, ((v3791 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v3795)
   t58 = zext<?>(v3803)
   t59 = zext<?>(v3811)
   t60 = concat(extract<63:16>(v3828), (extract<15:0>(v3811) + zext<?>(v3822)))
   t61 = zext<?>(v3838)
   t62 = zext<?>(v3846)
   t63 = zext<?>(v3854)
   t64 = zext<?>(v3862)
   t65 = zext<?>(v3870)
   t66 = (v3880 ^ v3878)
   t67 = (v3882 * v3878)
   t68 = (v3893 >> 0x3c)
   t69 = (v3902 >> 0x20)
   t70 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t71 = (v3911 ^ v3889)
   t72 = (v3927 ^ v3925)
   t73 = (v3929 * v3925)
   t74 = (v3940 >> 0x3c)
   t75 = (v3949 >> 0x20)
   t76 = (v3951 >> (zext<64>(extract<7:0>(v3942)) & 0x3f))
   t77 = (v3918 * v3878)
   t78 = (v3958 ^ v3936)
   t79 = (v3969 * v3925)
   t80 = (v3976 ^ v3965)
   t81 = (v3989 ^ v3987)
   t82 = (v3991 * v3987)
   t83 = (v4002 >> 0x3c)
   t84 = (v4011 >> 0x20)
   t85 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t86 = (v4027 ^ v3980)
   t87 = (v4020 ^ v3998)
   t88 = (v4036 * v3987)
   t89 = (v4043 ^ v3965)
   t90 = (v4054 ^ v4047)
   t91 = (v4056 | v4029)
   t92 = (v3871 ^ v4070)
   t93 = (v4072 * v4070)
   t94 = (v4083 >> 0x3c)
   t95 = (v4092 >> 0x20)
   t96 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t97 = (v4101 ^ v4079)
   t98 = (v4108 * v4070)
   t99 = (v4115 ^ v3965)
  t100 = (v4126 ^ v4119)
  t101 = zext<?>(v4136)
  t102 = zext<?>(v4139)
  t103 = concat(extract<63:8>(v4140), (extract<7:0>(v4139) ^ 0x1))
  t104 = (v4128 | v4063)
  t105 = concat(0x0, ((v4166 == 0) ? 0x1 : 0x0))
  t106 = zext<?>(v4171)
  t107 = zext<?>(v4174)
  t108 = (v3502 * v4175)
  t109 = (v4199 - v3498)
  t110 = (v3498 + v4193)
  t111 = (v4201 - v4193)
  t112 = (v4432 - v4434)
  t113 = zext<?>(v4623)
  t114 = zext<?>(v4626)
  t115 = zext<?>(v4636)
  t116 = zext<?>(v4639)
  t117 = (v4656 >> 0x1d)
  t118 = zext<?>(v4667)
  t119 = zext<?>(v4670)
  t120 = concat(0x0, (((~(v4687) & ~(v4691)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v4695)
  t122 = zext<?>(v4704)
  t123 = (v4705 << 0x1d)
  t124 = (v4640 | v4715)
  t125 = (v4729 >> 0x3a)
  t126 = concat(0x0, extract<7:0>(v4731))
  t127 = zext<?>(v4753)
  t128 = concat(extract<63:8>(v4754), (((~(v4763) & ~(v4767)) == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v4696), ((v4776 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, ((((~(v4687) & ~(v4691)) == 1) ? 0x1 : 0x0) & ((v4776 == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, (((((~(v4687) & ~(v4691)) == 1) ? 0x1 : 0x0) & ((v4776 == 1) ? 0x1 : 0x0)) | (((~(v4763) & ~(v4767)) == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, ((((((~(v4687) & ~(v4691)) == 1) ? 0x1 : 0x0) & ((v4776 == 1) ? 0x1 : 0x0)) | (((~(v4763) & ~(v4767)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4731)))
  t133 = zext<?>(v4803)
  t134 = (v4804 << 0x3a)
  t135 = (v4722 & v4813)
  t136 = (v4815 | v4806)
  t137 = (v4829 - v4831)
  t138 = (v4899 - v4901)
  t139 = (v4903 - v4895)
  t140 = (v4954 + v4822)
  t141 = (v4822 - v5157)
  t142 = (v5605 ^ v5601)
  t143 = (v5607 * v5601)
  t144 = (v5618 >> 0x3c)
  t145 = (v5627 >> 0x20)
  t146 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
  t147 = (v5636 ^ v5614)
  t148 = (v5653 * v5601)
  t149 = (v5666 ^ v5664)
  t150 = (v5670 * v5664)
  t151 = (v5681 >> 0x3c)
  t152 = (v5690 >> 0x20)
  t153 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
  t154 = (v5699 ^ v5677)
  t155 = (v5706 * v5664)
  t156 = (v5713 ^ v5660)
  t157 = (v5724 ^ v5717)
  t158 = (v5748 ^ v5746)
  t159 = (v5752 * v5746)
  t160 = (v5763 >> 0x3c)
  t161 = (v5772 >> 0x20)
  t162 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
  t163 = (v5781 ^ v5759)
  t164 = (v5788 * v5746)
  t165 = (v5795 ^ v5660)
  t166 = (v5819 ^ v5799)
  t167 = (v5850 + v5858)
  t168 = (v5860 - v5383)
  t169 = (v5881 | v5733)
  t170 = concat(0x0, ((v5888 == 1) ? 0x1 : 0x0))
  t171 = (v5894 ^ v5892)
  t172 = (v5896 * v5892)
  t173 = (v5907 >> 0x3c)
  t174 = (v5916 >> 0x20)
  t175 = (v5918 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
  t176 = (v5925 ^ v5903)
  t177 = (v5932 * v5892)
  t178 = (v5939 ^ v5806)
  t179 = (v5950 ^ v5943)
  t180 = concat(0x0, ((v5957 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5974)
  t182 = (v5841 + v5870)
  t183 = (v5563 - v5984)
  t184 = (v6000 + v5992)
  t185 = (v5645 * v5982)
  t186 = (v6002 + v6010)
  t187 = (v6035 - v5870)
  t188 = (v5984 + v5383)
  t189 = (v6114 * v5982)
  t190 = (v6120 - v6116)
  t191 = (v6136 + v6116)
  t192 = (v6144 + v6152)
  t193 = (v6638 * v5982)
  t194 = (v6670 + v6678)
  t195 = (v7290 * v7306)
  t196 = (v7298 - v7308)
  t197 = (v7324 + v7308)
  t198 = (v7340 + v7320)
  t199 = (v7792 ^ v7788)
  t200 = (v7794 * v7788)
  t201 = (v7805 >> 0x3c)
  t202 = (v7814 >> 0x20)
  t203 = (v7816 >> (zext<64>(extract<7:0>(v7807)) & 0x3f))
  t204 = (v7823 ^ v7801)
  t205 = (v7839 ^ v7837)
  t206 = (v7841 * v7837)
  t207 = (v7852 >> 0x3c)
  t208 = (v7861 >> 0x20)
  t209 = (v7863 >> (zext<64>(extract<7:0>(v7854)) & 0x3f))
  t210 = (v7830 * v7788)
  t211 = (v7870 ^ v7848)
  t212 = (v7881 * v7837)
  t213 = (v7888 ^ v7877)
  t214 = (v7901 ^ v7899)
  t215 = (v7905 * v7899)
  t216 = (v7916 >> 0x3c)
  t217 = (v7925 >> 0x20)
  t218 = (v7927 >> (zext<64>(extract<7:0>(v7918)) & 0x3f))
  t219 = (v7941 ^ v7892)
  t220 = (v7934 ^ v7912)
  t221 = (v7963 * v7899)
  t222 = (v7970 ^ v7877)
  t223 = (v7981 ^ v7974)
  t224 = (v8005 ^ v8003)
  t225 = (v8007 * v8003)
  t226 = (v8018 >> 0x3c)
  t227 = (v8027 >> 0x20)
  t228 = (v8029 >> (zext<64>(extract<7:0>(v8020)) & 0x3f))
  t229 = (v8036 ^ v8014)
  t230 = (v8043 * v8003)
  t231 = (v8050 ^ v7877)
  t232 = (v8061 ^ v8054)
  t233 = (v8133 | v7950)
  t234 = (v8135 | v8070)
  t235 = concat(0x0, ((v8147 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v8153)
  t237 = (v8183 ^ v8181)
  t238 = (v8185 * v8181)
  t239 = (v8196 >> 0x3c)
  t240 = (v8205 >> 0x20)
  t241 = (v8207 >> (zext<64>(extract<7:0>(v8198)) & 0x3f))
  t242 = (v8214 ^ v8192)
  t243 = (v8221 * v8181)
  t244 = (v8228 ^ v5660)
  t245 = (v8232 + v8098)
  t246 = (v8260 + v8252)
  t247 = (v8823 - v8825)
  t248 = (v8827 - v8816)
  t249 = (v8835 + v8843)
  t250 = (v8816 + v8862)
  t251 = (v8843 - v8879)
  t252 = (v8889 * v8891)
  t253 = (v8891 + v8881)
  t254 = (v8893 + v8881)
  t255 = (v8897 - v8825)
  t256 = (v8905 - v8913)
  t257 = (v8973 - v8879)
  t258 = (v8999 + v8991)
  t259 = (v9011 - v8879)
  t260 = (v9051 + v9043)
  t261 = (v9061 + v8862)
  t262 = (v9101 + v9093)
  t263 = (v9144 * v9146)
  t264 = (v9154 + v9146)
  t265 = (v9148 + v9154)
  t266 = (v9162 - v9212)
  t267 = (v9164 - v9212)
  t268 = zext<?>(v9282)
  t269 = zext<?>(v9285)
  t270 = zext<?>(v9293)
  t271 = zext<?>(v9302)
  t272 = zext<?>(v9307)
  t273 = zext<?>(v9315)
  t274 = zext<?>(v9324)
  t275 = zext<?>(v9327)
  t276 = zext<?>(v9336)
  t277 = (v9344 >> 0x1c)
  t278 = (v9353 >> 0x1b)
  t279 = zext<?>(v9362)
  t280 = concat(0x0, ((v9379 == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, (((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v9404)
  t283 = zext<?>(v9415)
  t284 = zext<?>(v9420)
  t285 = zext<?>(v9429)
  t286 = (v9430 << 0x1c)
  t287 = (v9337 | v9440)
  t288 = zext<?>(v9454)
  t289 = zext<?>(v9462)
  t290 = (v9472 >> 0x38)
  t291 = (v9470 >> 0x37)
  t292 = concat(extract<63:8>(v9481), (extract<7:0>(v9481) & 0xee))
  t293 = concat(0x2a1b3, ((v9518 == 1) ? 0x1 : 0x0))
  t294 = concat(extract<63:8>(v9405), ((v9531 == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, (((v9379 == 1) ? 0x1 : 0x0) & ((v9531 == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, ((((v9379 == 1) ? 0x1 : 0x0) & ((v9531 == 1) ? 0x1 : 0x0)) | ((v9518 == 1) ? 0x1 : 0x0)))
  t297 = concat(extract<63:8>(v9463), (((~(v9551) & ~(v9555)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v9559)
  t299 = zext<?>(v9567)
  t300 = concat(extract<63:8>(v9568), ((v9581 == 1) ? 0x1 : 0x0))
  t301 = concat(0x0, ((((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0) & ((v9581 == 1) ? 0x1 : 0x0)))
  t302 = concat(0x0, (((((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0) & ((v9581 == 1) ? 0x1 : 0x0)) | (((~(v9551) & ~(v9555)) == 1) ? 0x1 : 0x0)))
  t303 = concat(0x0, ((((((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0) & ((v9581 == 1) ? 0x1 : 0x0)) | (((~(v9551) & ~(v9555)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9481) & 0xee)))
  t304 = concat(0x0, (((((v9379 == 1) ? 0x1 : 0x0) & ((v9531 == 1) ? 0x1 : 0x0)) | ((v9518 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9474)))
  t305 = concat(0x0, (zext<16>(((((((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0) & ((v9581 == 1) ? 0x1 : 0x0)) | (((~(v9551) & ~(v9555)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9481) & 0xee))) * 0xaf))
  t306 = concat(0x0, ((((((v9379 == 1) ? 0x1 : 0x0) & ((v9531 == 1) ? 0x1 : 0x0)) | ((v9518 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9474)) + extract<7:0>((zext<16>(((((((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0) & ((v9581 == 1) ? 0x1 : 0x0)) | (((~(v9551) & ~(v9555)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9481) & 0xee))) * 0xaf))))
  t307 = concat(0x0, (((((((v9379 == 1) ? 0x1 : 0x0) & ((v9531 == 1) ? 0x1 : 0x0)) | ((v9518 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9474)) + extract<7:0>((zext<16>(((((((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0) & ((v9581 == 1) ? 0x1 : 0x0)) | (((~(v9551) & ~(v9555)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9481) & 0xee))) * 0xaf))) + 0x77))
  t308 = zext<?>(v9635)
  t309 = (v9636 << 0x38)
  t310 = (v9447 & v9645)
  t311 = (v9647 | v9638)
  t312 = (v9691 * v9654)
  t313 = (v9780 | v7943)
  t314 = (v9782 | v7983)
  t315 = concat(0x0, ((v9820 == 0) ? 0x1 : 0x0))
  t316 = (v9824 | v5726)
  t317 = (v9826 | v5821)
  t318 = concat(0x0, ((v9845 == 0) ? 0x1 : 0x0))
  t319 = zext<?>(v9849)
  t320 = (v9857 | v9801)
  t321 = (v9859 * v9793)
  t322 = (v9870 * v9866)
  t323 = (v9872 + v9795)
  t324 = (v9866 * v9789)
  t325 = (v9890 + v9886)
  t326 = (v9927 - v9933)
  t327 = (v9935 + v8955)
  t328 = (v9951 + v9943)
  t329 = (v9929 - v9933)
  t330 = (v9983 + v9975)
  t331 = (v10051 * v10053)
  t332 = (v10053 - v10059)
  t333 = (v10061 + v10069)
  t334 = (v10087 - v10018)
  t335 = (v10095 - v10047)
  t336 = (v10103 + v10069)
  t337 = zext<?>(v10216)
  t338 = zext<?>(v10225)
  t339 = zext<?>(v10236)
  t340 = concat(0x0, ((v10253 == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v10263)
  t342 = zext<?>(v10274)
  t343 = zext<?>(v10282)
  t344 = concat(0x0, ((v10302 == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v10306)
  t346 = zext<?>(v10314)
  t347 = zext<?>(v10322)
  t348 = (v10323 - v10330)
  t349 = (v10332 * v4175)
  t350 = (v10340 + v10330)
  t351 = (v10352 - v10344)
  t352 = -(v10344)
  t353 = (v10374 - v10362)
  t354 = (v10396 - v10362)
  t355 = (v10414 - v10362)
  t356 = (v10436 - v10362)
  t357 = (v10362 + v10344)
  t358 = (v9850 | v10573)
  t359 = (v10587 * v10580)
  t360 = (v10593 + v10589)
  t361 = (v10595 * v3084)
  t362 = (v10956 + v3097)
  t363 = (v10977 + v10950)
  t364 = (v11000 * v10580)
  t365 = (v11006 + v11002)
  t366 = (v11008 * v3123)
  t367 = (v11053 * v11033)
  t368 = (v11963 - v11955)
  t369 = (v11973 + v11965)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2050)
  t378 = extract<55:48>(v2050)
  t379 = extract<47:40>(v2050)
  t380 = extract<39:32>(v2050)
  t381 = extract<31:24>(v2050)
  t382 = extract<23:16>(v2050)
  t383 = extract<15:8>(v2050)
  t384 = extract<63:56>(v2054)
  t385 = extract<55:48>(v2054)
  t386 = extract<47:40>(v2054)
  t387 = extract<39:32>(v2054)
  t388 = extract<31:24>(v2054)
  t389 = extract<23:16>(v2054)
  t390 = extract<15:8>(v2054)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2051)
  t406 = extract<55:48>(v2051)
  t407 = extract<47:40>(v2051)
  t408 = extract<39:32>(v2051)
  t409 = extract<31:24>(v2051)
  t410 = extract<23:16>(v2051)
  t411 = extract<15:8>(v2051)
  t412 = extract<63:56>(v2053)
  t413 = extract<55:48>(v2053)
  t414 = extract<47:40>(v2053)
  t415 = extract<39:32>(v2053)
  t416 = extract<31:24>(v2053)
  t417 = extract<23:16>(v2053)
  t418 = extract<15:8>(v2053)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v2403)
  t434 = extract<55:48>(v2403)
  t435 = extract<47:40>(v2403)
  t436 = extract<39:32>(v2403)
  t437 = extract<31:24>(v2403)
  t438 = extract<23:16>(v2403)
  t439 = extract<15:8>(v2403)
  t440 = extract<63:56>(v2059)
  t441 = extract<55:48>(v2059)
  t442 = extract<47:40>(v2059)
  t443 = extract<39:32>(v2059)
  t444 = extract<31:24>(v2059)
  t445 = extract<23:16>(v2059)
  t446 = extract<15:8>(v2059)
  t447 = extract<63:56>(v2049)
  t448 = extract<55:48>(v2049)
  t449 = extract<47:40>(v2049)
  t450 = extract<39:32>(v2049)
  t451 = extract<31:24>(v2049)
  t452 = extract<23:16>(v2049)
  t453 = extract<15:8>(v2049)
  t454 = extract<63:56>(v2792)
  t455 = extract<55:48>(v2792)
  t456 = extract<47:40>(v2792)
  t457 = extract<39:32>(v2792)
  t458 = extract<31:24>(v2792)
  t459 = extract<23:16>(v2792)
  t460 = extract<15:8>(v2792)
  t461 = extract<31:0>(v2792)
  t462 = extract<63:56>(v3006)
  t463 = extract<55:48>(v3006)
  t464 = extract<47:40>(v3006)
  t465 = extract<39:32>(v3006)
  t466 = extract<31:24>(v3006)
  t467 = extract<23:16>(v3006)
  t468 = extract<15:8>(v3006)
  t469 = extract<63:56>(v3019)
  t470 = extract<55:48>(v3019)
  t471 = extract<47:40>(v3019)
  t472 = extract<39:32>(v3019)
  t473 = extract<31:24>(v3019)
  t474 = extract<23:16>(v3019)
  t475 = extract<15:8>(v3019)
  t476 = extract<63:56>(v3058)
  t477 = extract<55:48>(v3058)
  t478 = extract<47:40>(v3058)
  t479 = extract<39:32>(v3058)
  t480 = extract<31:24>(v3058)
  t481 = extract<23:16>(v3058)
  t482 = extract<15:8>(v3058)
  t483 = extract<63:56>(v3084)
  t484 = extract<55:48>(v3084)
  t485 = extract<47:40>(v3084)
  t486 = extract<39:32>(v3084)
  t487 = extract<31:24>(v3084)
  t488 = extract<23:16>(v3084)
  t489 = extract<15:8>(v3084)
  t490 = extract<63:56>(v3097)
  t491 = extract<55:48>(v3097)
  t492 = extract<47:40>(v3097)
  t493 = extract<39:32>(v3097)
  t494 = extract<31:24>(v3097)
  t495 = extract<23:16>(v3097)
  t496 = extract<15:8>(v3097)
  t497 = extract<63:56>(v3110)
  t498 = extract<55:48>(v3110)
  t499 = extract<47:40>(v3110)
  t500 = extract<39:32>(v3110)
  t501 = extract<31:24>(v3110)
  t502 = extract<23:16>(v3110)
  t503 = extract<15:8>(v3110)
  t504 = extract<63:56>(v3123)
  t505 = extract<55:48>(v3123)
  t506 = extract<47:40>(v3123)
  t507 = extract<39:32>(v3123)
  t508 = extract<31:24>(v3123)
  t509 = extract<23:16>(v3123)
  t510 = extract<15:8>(v3123)
  t511 = extract<63:56>(v3136)
  t512 = extract<55:48>(v3136)
  t513 = extract<47:40>(v3136)
  t514 = extract<39:32>(v3136)
  t515 = extract<31:24>(v3136)
  t516 = extract<23:16>(v3136)
  t517 = extract<15:8>(v3136)
  t518 = extract<63:56>(v3149)
  t519 = extract<55:48>(v3149)
  t520 = extract<47:40>(v3149)
  t521 = extract<39:32>(v3149)
  t522 = extract<31:24>(v3149)
  t523 = extract<23:16>(v3149)
  t524 = extract<15:8>(v3149)
  t525 = (v3196 >> 0x7)
  t526 = (v3233 >> 0xe)
  t527 = extract<7:0>(v2792)
  t528 = zext<?>(v3252)
  t529 = extract<31:0>(v3264)
  t530 = (v3253 & 0x7f)
  t531 = extract<63:56>(v3283)
  t532 = extract<55:48>(v3283)
  t533 = extract<47:40>(v3283)
  t534 = extract<39:32>(v3283)
  t535 = extract<31:24>(v3282)
  t536 = extract<23:16>(v3282)
  t537 = extract<15:8>(v3282)
  t538 = extract<7:0>(v3199)
  t539 = zext<?>(v3342)
  t540 = extract<7:0>(v3236)
  t541 = zext<?>(v3346)
  t542 = (v3347 << 0xe)
  t543 = (v3343 << 0x7)
  t544 = extract<63:56>(v3361)
  t545 = extract<55:48>(v3361)
  t546 = extract<47:40>(v3361)
  t547 = extract<39:32>(v3361)
  t548 = extract<31:24>(v3360)
  t549 = extract<23:16>(v3360)
  t550 = extract<15:8>(v3360)
  t551 = extract<31:0>((v3361 + v3283))
  t552 = (v3379 & 0x3fff)
  t553 = (v3384 | v3352)
  t554 = extract<15:8>(v3392)
  t555 = extract<15:0>(v3392)
  t556 = zext<?>(v3458)
  t557 = (extract<31:0>(v3084) & 0x6e924e5a)
  t558 = extract<63:56>(v3480)
  t559 = extract<55:48>(v3480)
  t560 = extract<47:40>(v3480)
  t561 = extract<39:32>(v3480)
  t562 = extract<31:24>(v3479)
  t563 = extract<23:16>(v3479)
  t564 = extract<15:8>(v3479)
  t565 = (v3459 >> 0xb)
  t566 = -(v3459)
  t567 = (v3522 & 0x7ff)
  t568 = (v3512 + extract<31:0>(v3548))
  t569 = -(v3550)
  t570 = extract<15:0>(v3572)
  t571 = (extract<31:0>(v3604) & extract<31:0>(v3548))
  t572 = (v3606 | extract<31:0>(v3602))
  t573 = (v3379 - v3459)
  t574 = (v3622 & 0x7ff)
  t575 = (extract<15:0>(v3540) - extract<15:0>(v3633))
  t576 = extract<31:0>(v3656)
  t577 = (v3658 - v3550)
  t578 = (v3622 + 0x2)
  t579 = (v3691 & 0x7ff)
  t580 = ((v3346 << 0x3) | ((extract<7:0>(v3199) & 0x7f) >> 0x4))
  t581 = zext<?>(v3708)
  t582 = (v3709 & 0x1f)
  t583 = (v3661 + v3712)
  t584 = (extract<15:0>(v3700) - extract<15:0>(v3633))
  t585 = extract<31:24>(v3712)
  t586 = extract<23:16>(v3712)
  t587 = extract<15:8>(v3712)
  t588 = extract<7:0>(v3712)
  t589 = (extract<15:0>(v3572) - extract<15:0>(v3722))
  t590 = (extract<31:0>(v3793) & extract<31:0>(v3656))
  t591 = (v3795 | extract<31:0>(v3773))
  t592 = (v3803 - v3614)
  t593 = (((extract<15:0>(v3712) + extract<15:0>(v3661)) + zext<?>(v3733)) - extract<15:0>(v3722))
  t594 = (v3722 << 0xb)
  t595 = (v3838 | v3633)
  t596 = (v3811 << 0x16)
  t597 = (v3846 & 0x3fffff)
  t598 = (v3862 | v3854)
  t599 = (extract<15:0>(v3811) + zext<?>(v3822))
  t600 = zext<?>(v4135)
  t601 = (v4136 >> 0xf)
  t602 = (extract<7:0>(v4139) ^ 0x1)
  t603 = zext<?>(v4170)
  t604 = (v4171 & extract<31:0>(v4168))
  t605 = extract<63:56>(v4175)
  t606 = extract<55:48>(v4175)
  t607 = extract<47:40>(v4175)
  t608 = extract<39:32>(v4175)
  t609 = extract<31:24>(v4174)
  t610 = extract<23:16>(v4174)
  t611 = extract<15:8>(v4174)
  t612 = extract<63:56>(v4582)
  t613 = extract<55:48>(v4582)
  t614 = extract<47:40>(v4582)
  t615 = extract<39:32>(v4582)
  t616 = extract<31:24>(v4582)
  t617 = extract<23:16>(v4582)
  t618 = extract<15:8>(v4582)
  t619 = extract<31:0>(v4621)
  t620 = (v4623 & 0x1fffffff)
  t621 = extract<31:0>((v4634 + v4621))
  t622 = (v4636 & 0x1fffffff)
  t623 = extract<31:0>(v4660)
  t624 = (v4667 & 0x1fffffff)
  t625 = (v4626 - v4639)
  t626 = extract<31:0>(v4693)
  t627 = (extract<31:0>(v4660) + v4695)
  t628 = (v4704 & 0x1fffffff)
  t629 = (v4670 - v4753)
  t630 = (v4695 & 0x1fffffff)
  t631 = ((((((~(v4687) & ~(v4691)) == 1) ? 0x1 : 0x0) & ((v4776 == 1) ? 0x1 : 0x0)) | (((~(v4763) & ~(v4767)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4731))
  t632 = zext<?>(v4802)
  t633 = extract<63:56>(v5726)
  t634 = extract<55:48>(v5726)
  t635 = extract<47:40>(v5726)
  t636 = extract<39:32>(v5726)
  t637 = extract<31:24>(v5726)
  t638 = extract<23:16>(v5726)
  t639 = extract<15:8>(v5726)
  t640 = extract<63:56>(v5660)
  t641 = extract<55:48>(v5660)
  t642 = extract<47:40>(v5660)
  t643 = extract<39:32>(v5660)
  t644 = extract<31:24>(v5660)
  t645 = extract<23:16>(v5660)
  t646 = extract<15:8>(v5660)
  t647 = extract<63:56>(v5821)
  t648 = extract<55:48>(v5821)
  t649 = extract<47:40>(v5821)
  t650 = extract<39:32>(v5821)
  t651 = extract<31:24>(v5821)
  t652 = extract<23:16>(v5821)
  t653 = extract<15:8>(v5821)
  t654 = extract<63:56>(v5952)
  t655 = extract<55:48>(v5952)
  t656 = extract<47:40>(v5952)
  t657 = extract<39:32>(v5952)
  t658 = extract<31:24>(v5952)
  t659 = extract<23:16>(v5952)
  t660 = extract<15:8>(v5952)
  t661 = (extract<31:0>(v5972) & extract<31:0>(v5890))
  t662 = extract<63:56>(v5982)
  t663 = extract<55:48>(v5982)
  t664 = extract<47:40>(v5982)
  t665 = extract<39:32>(v5982)
  t666 = extract<31:24>(v5974)
  t667 = extract<23:16>(v5974)
  t668 = extract<15:8>(v5974)
  t669 = extract<63:56>(v7384)
  t670 = extract<55:48>(v7384)
  t671 = extract<47:40>(v7384)
  t672 = extract<39:32>(v7384)
  t673 = extract<31:24>(v7384)
  t674 = extract<23:16>(v7384)
  t675 = extract<15:8>(v7384)
  t676 = extract<63:56>(v7943)
  t677 = extract<55:48>(v7943)
  t678 = extract<47:40>(v7943)
  t679 = extract<39:32>(v7943)
  t680 = extract<31:24>(v7943)
  t681 = extract<23:16>(v7943)
  t682 = extract<15:8>(v7943)
  t683 = extract<63:56>(v7983)
  t684 = extract<55:48>(v7983)
  t685 = extract<47:40>(v7983)
  t686 = extract<39:32>(v7983)
  t687 = extract<31:24>(v7983)
  t688 = extract<23:16>(v7983)
  t689 = extract<15:8>(v7983)
  t690 = extract<63:56>(v8063)
  t691 = extract<55:48>(v8063)
  t692 = extract<47:40>(v8063)
  t693 = extract<39:32>(v8063)
  t694 = extract<31:24>(v8063)
  t695 = extract<23:16>(v8063)
  t696 = extract<15:8>(v8063)
  t697 = (extract<31:0>(v8151) | v5974)
  t698 = extract<63:56>(v8232)
  t699 = extract<55:48>(v8232)
  t700 = extract<47:40>(v8232)
  t701 = extract<39:32>(v8232)
  t702 = extract<31:24>(v8232)
  t703 = extract<23:16>(v8232)
  t704 = extract<15:8>(v8232)
  t705 = extract<63:56>(v9115)
  t706 = extract<55:48>(v9115)
  t707 = extract<47:40>(v9115)
  t708 = extract<39:32>(v9115)
  t709 = extract<31:24>(v9115)
  t710 = extract<23:16>(v9115)
  t711 = extract<15:8>(v9115)
  t712 = extract<31:0>(v9280)
  t713 = (v9282 & 0x53d9aa5)
  t714 = (v9285 + v9285)
  t715 = extract<31:0>((v9280 + v9278))
  t716 = (v9302 & 0xfffffff)
  t717 = -(v9293)
  t718 = extract<31:0>((v9280 + v9316))
  t719 = (v9324 + 0x53d9aa5)
  t720 = (v9327 & 0xfffffff)
  t721 = (extract<31:0>(v9355) & 0x5436628)
  t722 = (v9307 - 0x53d9aa5)
  t723 = (v9336 - v9307)
  t724 = (extract<31:0>(v9346) + extract<31:0>(v9385))
  t725 = extract<31:0>((v9405 + v9413))
  t726 = (v9415 - v9362)
  t727 = (v9420 - extract<31:0>(v9402))
  t728 = (v9415 & 0xfffffff)
  t729 = (v9429 & 0xfffffff)
  t730 = (v9454 - 0x2a1b314)
  t731 = (v9404 & 0xfffffff)
  t732 = (v9462 - v9454)
  t733 = (v9362 | extract<31:0>(v9402))
  t734 = -(v9559)
  t735 = (v9567 & 0xfffffff)
  t736 = (((((((v9379 == 1) ? 0x1 : 0x0) & ((v9531 == 1) ? 0x1 : 0x0)) | ((v9518 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9474)) + extract<7:0>((zext<16>(((((((~(v9396) & ~(v9400)) == 1) ? 0x1 : 0x0) & ((v9581 == 1) ? 0x1 : 0x0)) | (((~(v9551) & ~(v9555)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9481) & 0xee))) * 0xaf))) + 0x77)
  t737 = zext<?>(v9634)
  t738 = (extract<31:0>(v9847) & extract<31:0>(v9822))
  t739 = extract<63:56>(v9906)
  t740 = extract<55:48>(v9906)
  t741 = extract<47:40>(v9906)
  t742 = extract<39:32>(v9906)
  t743 = extract<31:24>(v9906)
  t744 = extract<23:16>(v9906)
  t745 = extract<15:8>(v9906)
  t746 = extract<63:56>(v9997)
  t747 = extract<55:48>(v9997)
  t748 = extract<47:40>(v9997)
  t749 = extract<39:32>(v9997)
  t750 = extract<31:24>(v9997)
  t751 = extract<23:16>(v9997)
  t752 = extract<15:8>(v9997)
  t753 = (v3360 + v3282)
  t754 = (v10216 + 0x2)
  t755 = (v10225 & 0x7ff)
  t756 = (extract<15:0>(v10236) - 0x2)
  t757 = (v3712 + extract<31:0>(v10259))
  t758 = (v10263 << 0xb)
  t759 = (v10274 | v10236)
  t760 = extract<15:0>(v10263)
  t761 = (extract<31:0>(v10304) & extract<31:0>(v10259))
  t762 = (v10306 << 0x16)
  t763 = (v10314 | v10282)
  t764 = extract<63:56>(v10552)
  t765 = extract<55:48>(v10552)
  t766 = extract<47:40>(v10552)
  t767 = extract<39:32>(v10552)
  t768 = extract<31:24>(v10552)
  t769 = extract<23:16>(v10552)
  t770 = extract<15:8>(v10552)
  t771 = extract<63:56>(v10603)
  t772 = extract<55:48>(v10603)
  t773 = extract<47:40>(v10603)
  t774 = extract<39:32>(v10603)
  t775 = extract<31:24>(v10603)
  t776 = extract<23:16>(v10603)
  t777 = extract<15:8>(v10603)
  t778 = extract<63:56>(v10981)
  t779 = extract<55:48>(v10981)
  t780 = extract<47:40>(v10981)
  t781 = extract<39:32>(v10981)
  t782 = extract<31:24>(v10981)
  t783 = extract<23:16>(v10981)
  t784 = extract<15:8>(v10981)
  t785 = extract<63:56>(v11016)
  t786 = extract<55:48>(v11016)
  t787 = extract<47:40>(v11016)
  t788 = extract<39:32>(v11016)
  t789 = extract<31:24>(v11016)
  t790 = extract<23:16>(v11016)
  t791 = extract<15:8>(v11016)
  t792 = extract<63:56>(v11697)
  t793 = extract<55:48>(v11697)
  t794 = extract<47:40>(v11697)
  t795 = extract<39:32>(v11697)
  t796 = extract<31:24>(v11697)
  t797 = extract<23:16>(v11697)
  t798 = extract<15:8>(v11697)
  t799 = extract<63:56>(v11723)
  t800 = extract<55:48>(v11723)
  t801 = extract<47:40>(v11723)
  t802 = extract<39:32>(v11723)
  t803 = extract<31:24>(v11723)
  t804 = extract<23:16>(v11723)
  t805 = extract<15:8>(v11723)
  t806 = extract<63:56>(v11736)
  t807 = extract<55:48>(v11736)
  t808 = extract<47:40>(v11736)
  t809 = extract<39:32>(v11736)
  t810 = extract<31:24>(v11736)
  t811 = extract<23:16>(v11736)
  t812 = extract<15:8>(v11736)
  t813 = extract<63:56>(v11762)
  t814 = extract<55:48>(v11762)
  t815 = extract<47:40>(v11762)
  t816 = extract<39:32>(v11762)
  t817 = extract<31:24>(v11762)
  t818 = extract<23:16>(v11762)
  t819 = extract<15:8>(v11762)
  t820 = extract<63:56>(v11775)
  t821 = extract<55:48>(v11775)
  t822 = extract<47:40>(v11775)
  t823 = extract<39:32>(v11775)
  t824 = extract<31:24>(v11775)
  t825 = extract<23:16>(v11775)
  t826 = extract<15:8>(v11775)
  t827 = extract<63:56>(v11788)
  t828 = extract<55:48>(v11788)
  t829 = extract<47:40>(v11788)
  t830 = extract<39:32>(v11788)
  t831 = extract<31:24>(v11788)
  t832 = extract<23:16>(v11788)
  t833 = extract<15:8>(v11788)
  t834 = extract<63:56>(v11801)
  t835 = extract<55:48>(v11801)
  t836 = extract<47:40>(v11801)
  t837 = extract<39:32>(v11801)
  t838 = extract<31:24>(v11801)
  t839 = extract<23:16>(v11801)
  t840 = extract<15:8>(v11801)
  t841 = extract<63:56>(v11097)
  t842 = extract<55:48>(v11097)
  t843 = extract<47:40>(v11097)
  t844 = extract<39:32>(v11097)
  t845 = extract<31:24>(v11097)
  t846 = extract<23:16>(v11097)
  t847 = extract<15:8>(v11097)
  t848 = extract<7:0>(v12320)
  t849 = (0x2 * extract<7:0>(v12320))
  t850 = (0x3 * extract<7:0>(v12320))
  t851 = (0x4 * extract<7:0>(v12320))
  t852 = (0x5 * extract<7:0>(v12320))
  t853 = (0x6 * extract<7:0>(v12320))
  t854 = (0x7 * extract<7:0>(v12320))
  t855 = (0x8 * extract<7:0>(v12320))
  t856 = (0x9 * extract<7:0>(v12320))
  t857 = (0xa * extract<7:0>(v12320))
  t858 = (0xb * extract<7:0>(v12320))
  t859 = (0xc * extract<7:0>(v12320))
  t860 = (0xd * extract<7:0>(v12320))
  t861 = (0xe * extract<7:0>(v12320))
  t862 = (0xf * extract<7:0>(v12320))
  t863 = (0x10 * extract<7:0>(v12320))
  t864 = (0x11 * extract<7:0>(v12320))
  t865 = (0x12 * extract<7:0>(v12320))
  t866 = (0x13 * extract<7:0>(v12320))
  t867 = (0x14 * extract<7:0>(v12320))
  t868 = (0x15 * extract<7:0>(v12320))
  t869 = (0x16 * extract<7:0>(v12320))
  t870 = (0x17 * extract<7:0>(v12320))
  t871 = (0x18 * extract<7:0>(v12320))
  t872 = (0x19 * extract<7:0>(v12320))
  t873 = (0x1a * extract<7:0>(v12320))
  t874 = (0x1b * extract<7:0>(v12320))
  t875 = (0x1c * extract<7:0>(v12320))
  t876 = (0x1d * extract<7:0>(v12320))
  t877 = (0x1e * extract<7:0>(v12320))
  t878 = (0x1f * extract<7:0>(v12320))
  t879 = (0x20 * extract<7:0>(v12320))
  t880 = (0x21 * extract<7:0>(v12320))
  t881 = (0x22 * extract<7:0>(v12320))
  t882 = (0x23 * extract<7:0>(v12320))
  t883 = (0x24 * extract<7:0>(v12320))
  t884 = (0x25 * extract<7:0>(v12320))
  t885 = (0x26 * extract<7:0>(v12320))
  t886 = (0x27 * extract<7:0>(v12320))
  t887 = (0x28 * extract<7:0>(v12320))
  t888 = (0x29 * extract<7:0>(v12320))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417125ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141731052: mov rbp, rsp
    rbp = v2770;

    // 0x14173105c: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14173106b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141731077: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141731090: mov rcx, rax
    rcx = v2833;

    // 0x1417310bd: mov rsi, rdx
    rsi = v2884;

    // 0x1417310c4: mov rax, rdi
    rax = v2805;

    // 0x1417310d9: mov rdx, rax
    rdx = v2922;

    // 0x1417310ec: imul rdx, rsi
    rdx = v2953;

    // 0x141731100: mov ebx, r10d
    rbx = t1;

    // 0x141731103: and bl, 0x7f
    rbx = t2;

    // 0x141731106: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141731111: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14173111d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141731132: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141731141: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141731150: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14173115f: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x14173116e: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14173117d: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141731189: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x141731198: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1417311a7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1417311c2: lea ecx, [rax + r10]
    rcx = t3;

    // 0x1417311c6: mov r8d, ecx
    r8 = t3;

    // 0x1417311c9: and r8b, 0x7f
    r8 = t4;

    // 0x1417311d2: mov esi, r10d
    rsi = t5;

    // 0x1417311d5: shr esi, 7
    rsi = t6;

    // 0x1417311d8: mov r9d, esi
    r9 = t6;

    // 0x1417311db: and r9b, 0x7f
    r9 = t7;

    // 0x1417311e2: seta bl
    rbx = t8;

    // 0x1417311e8: mov r8d, r10d
    r8 = t9;

    // 0x1417311eb: shr r8d, 0xe
    r8 = t10;

    // 0x1417311ef: add r8b, al
    r8 = t11;

    // 0x1417311f2: movzx ecx, cl
    rcx = t12;

    // 0x1417311f8: add sil, dil
    rsi = t13;

    // 0x1417311fb: mov r10d, esi
    r10 = t14;

    // 0x1417311fe: and r10b, 0x7f
    r10 = t15;

    // 0x141731202: and ecx, 0x7f
    rcx = t16;

    // 0x141731220: add dil, r8b
    rdi = t17;

    // 0x141731223: movzx esi, sil
    rsi = t18;

    // 0x141731227: movzx r8d, dil
    r8 = t19;

    // 0x14173122b: mov eax, r8d
    rax = t19;

    // 0x14173122e: shl eax, 0xe
    rax = t20;

    // 0x141731231: shl esi, 7
    rsi = t21;

    // 0x14173123b: lea r14d, [rsi + rcx]
    r14 = t22;

    // 0x14173123f: mov esi, r14d
    rsi = t22;

    // 0x141731242: and esi, 0x3fff
    rsi = t23;

    // 0x141731248: or esi, eax
    rsi = t24;

    // 0x141731259: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2818;

    // 0x141731260: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2922;

    // 0x141731274: imul rsi, qword ptr [rbp - 8]
    rsi = v3428;

    // 0x14173128a: movzx eax, word ptr [rdx + rax]
    rax = t25;

    // 0x14173129c: and r13d, edx
    r13 = t26;

    // 0x1417312a6: lea r11, [r15 + r13]
    r11 = t27;

    // 0x1417312b1: sub rdi, r11
    rdi = t28;

    // 0x1417312b4: mov r13d, eax
    r13 = t25;

    // 0x1417312b7: shr r13d, 0xb
    r13 = t29;

    // 0x1417312bb: mov ebx, eax
    rbx = t25;

    // 0x1417312bd: neg ebx
    rbx = t30;

    // 0x1417312c7: and ebx, ecx
    rbx = t31;

    // 0x1417312c9: setne r9b
    r9 = t32;

    // 0x1417312cd: add r13d, r9d
    r13 = t33;

    // 0x1417312d7: mov r12d, r13d
    r12 = t33;

    // 0x1417312da: neg r12d
    r12 = t34;

    // 0x1417312e6: setne r15b
    r15 = t35;

    // 0x1417312ea: sete sil
    rsi = t36;

    // 0x1417312ee: and esi, r9d
    rsi = t37;

    // 0x1417312f1: or esi, r15d
    rsi = t38;

    // 0x1417312f4: sub r14d, eax
    r14 = t39;

    // 0x1417312f7: mov eax, r14d
    rax = t39;

    // 0x1417312fa: and eax, ecx
    rax = t40;

    // 0x141731302: seta r15b
    r15 = t41;

    // 0x141731306: mov ebx, r15d
    rbx = t42;

    // 0x141731309: sub ebx, r13d
    rbx = t43;

    // 0x14173130c: shr r10b, 4
    r10 = t44;

    // 0x141731310: shl r8b, 3
    r8 = t45;

    // 0x141731314: or r8b, r10b
    r8 = t46;

    // 0x141731317: add r14d, 2
    r14 = t47;

    // 0x14173131b: and r14d, ecx
    r14 = t48;

    // 0x14173131e: movzx ecx, r8b
    rcx = t49;

    // 0x141731322: and ecx, 0x1f
    rcx = t50;

    // 0x141731325: mov r8d, ebx
    r8 = t43;

    // 0x141731328: add r8d, ecx
    r8 = t51;

    // 0x14173132f: mov r9d, ecx
    r9 = t50;

    // 0x141731332: mov r10d, ecx
    r10 = t50;

    // 0x14173133b: adc r9w, bx
    r9 = t52;

    // 0x141731345: seta bl
    rbx = t53;

    // 0x14173134a: mov r14d, r15d
    r14 = t54;

    // 0x14173134d: add r14w, r10w
    r14 = t55;

    // 0x141731351: sete cl
    rcx = t56;

    // 0x141731354: and ecx, r15d
    rcx = t57;

    // 0x141731357: or ecx, ebx
    rcx = t58;

    // 0x141731359: sub ecx, esi
    rcx = t59;

    // 0x14173135f: mov r14d, ecx
    r14 = t59;

    // 0x141731362: adc r14w, 0
    r14 = t60;

    // 0x141731367: shl r8d, 0xb
    r8 = t61;

    // 0x14173136b: or r8d, eax
    r8 = t62;

    // 0x14173136e: shl ecx, 0x16
    rcx = t63;

    // 0x141731371: and r8d, 0x3fffff
    r8 = t64;

    // 0x141731378: or r8d, ecx
    r8 = t65;

    // 0x141731385: mov r9, r8
    r9 = v3871;

    // 0x141731388: xor r9, rax
    r9 = t66;

    // 0x14173138b: imul r9, rax
    r9 = t67;

    // 0x14173138f: mov rcx, r9
    rcx = v3889;

    // 0x141731392: shr rcx, 0x3c
    rcx = t68;

    // 0x141731396: mov rsi, r9
    rsi = v3889;

    // 0x141731399: shr rsi, 0x20
    rsi = t69;

    // 0x14173139d: shr rsi, cl
    rsi = t70;

    // 0x1417313a0: xor rsi, r9
    rsi = t71;

    // 0x1417313ad: mov r15, r8
    r15 = v3871;

    // 0x1417313b0: xor r15, rbx
    r15 = t72;

    // 0x1417313b3: imul r15, rbx
    r15 = t73;

    // 0x1417313b7: mov rcx, r15
    rcx = v3936;

    // 0x1417313ba: shr rcx, 0x3c
    rcx = t74;

    // 0x1417313be: mov r9, r15
    r9 = v3936;

    // 0x1417313c1: shr r9, 0x20
    r9 = t75;

    // 0x1417313c5: shr r9, cl
    r9 = t76;

    // 0x1417313c8: imul rsi, rax
    rsi = t77;

    // 0x1417313cc: xor r9, r15
    r9 = t78;

    // 0x1417313cf: imul r9, rbx
    r9 = t79;

    // 0x1417313d3: xor r9, rsi
    r9 = t80;

    // 0x1417313e0: mov rbx, r8
    rbx = v3871;

    // 0x1417313e3: xor rbx, rax
    rbx = t81;

    // 0x1417313e6: imul rbx, rax
    rbx = t82;

    // 0x1417313ea: mov rcx, rbx
    rcx = v3998;

    // 0x1417313ed: shr rcx, 0x3c
    rcx = t83;

    // 0x1417313f1: mov r15, rbx
    r15 = v3998;

    // 0x1417313f4: shr r15, 0x20
    r15 = t84;

    // 0x1417313f8: shr r15, cl
    r15 = t85;

    // 0x141731405: xor rcx, r9
    rcx = t86;

    // 0x141731408: xor r15, rbx
    r15 = t87;

    // 0x14173140b: imul r15, rax
    r15 = t88;

    // 0x14173140f: xor r15, rsi
    r15 = t89;

    // 0x14173141c: xor rax, r15
    rax = t90;

    // 0x14173141f: or rax, rcx
    rax = t91;

    // 0x14173142c: xor r8, r9
    r8 = t92;

    // 0x14173142f: imul r8, r9
    r8 = t93;

    // 0x141731433: mov rcx, r8
    rcx = v4079;

    // 0x141731436: shr rcx, 0x3c
    rcx = t94;

    // 0x14173143a: mov rbx, r8
    rbx = v4079;

    // 0x14173143d: shr rbx, 0x20
    rbx = t95;

    // 0x141731441: shr rbx, cl
    rbx = t96;

    // 0x141731444: xor rbx, r8
    rbx = t97;

    // 0x141731447: imul rbx, r9
    rbx = t98;

    // 0x14173144b: xor rbx, rsi
    rbx = t99;

    // 0x141731458: xor rcx, rbx
    rcx = t100;

    // 0x14173145b: movzx esi, r14w
    rsi = t101;

    // 0x14173145f: shr esi, 0xf
    rsi = t102;

    // 0x141731462: xor sil, 1
    rsi = t103;

    // 0x141731468: or rcx, rax
    rcx = t104;

    // 0x14173146b: setne bl
    rbx = t105;

    // 0x14173146e: movzx eax, sil
    rax = t106;

    // 0x141731472: and eax, ebx
    rax = t107;

    // 0x14173147b: imul rdi, rax
    rdi = t108;

    // 0x141731483: mov rax, r14
    rax = v4197;

    // 0x141731486: sub rax, r11
    rax = t109;

    // 0x141731489: add r11, rdi
    r11 = t110;

    // 0x14173148c: sub rax, rdi
    rax = t111;

    // 0x14173148f: mov rbx, qword ptr [rbp - 8]
    rbx = v2884;

    // 0x141731493: imul rax, rbx
    rax = v4217;

    // 0x141731497: mov r10, qword ptr [rbp - 0x28]
    r10 = v2818;

    // 0x1417314e2: mov r15, r10
    r15 = v4231;

    // 0x1417314ee: mov rax, qword ptr [rbp - 0x20]
    rax = v2922;

    // 0x141731508: mov r13, r9
    r13 = v4308;

    // 0x14173151a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x141731521: add rcx, rsi
    rcx = v4376;

    // 0x14173154f: mov rax, r14
    rax = v4197;

    // 0x141731552: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3110;

    // 0x141731556: sub rax, rdx
    rax = t112;

    // 0x141731559: mov r11, rax
    r11 = v4436;

    // 0x14173157d: mov rcx, rdi
    rcx = v4374;

    // 0x141731593: imul rdi, rbx
    rdi = v4494;

    // 0x1417315bb: add r12, rdi
    r12 = v4502;

    // 0x1417315c2: or r8, r9
    r8 = v4276;

    // 0x1417315c9: imul r11, r8
    r11 = v4444;

    // 0x1417315e8: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3097;

    // 0x1417315ef: mov r9d, ebx
    r9 = t113;

    // 0x1417315f2: and r9d, eax
    r9 = t114;

    // 0x1417315f9: lea r14d, [rdi + rbx]
    r14 = t115;

    // 0x1417315fd: and r14d, eax
    r14 = t116;

    // 0x141731600: mov r8, rdi
    r8 = v4634;

    // 0x141731607: mov r10, rbx
    r10 = v4621;

    // 0x14173160a: mov r11, rbx
    r11 = v4621;

    // 0x14173160d: shr r10, 0x1d
    r10 = t117;

    // 0x141731611: mov r13d, r10d
    r13 = t118;

    // 0x141731614: and r13d, eax
    r13 = t119;

    // 0x14173161c: seta bl
    rbx = t120;

    // 0x14173161f: add r8d, ebx
    r8 = t121;

    // 0x141731622: add r10d, r8d
    r10 = t122;

    // 0x141731625: mov r9d, r10d
    r9 = t122;

    // 0x141731628: shl r10, 0x1d
    r10 = t123;

    // 0x14173162c: or r14, r10
    r14 = t124;

    // 0x14173162f: mov r10, r11
    r10 = v4658;

    // 0x141731632: shr r10, 0x3a
    r10 = t125;

    // 0x14173163a: add dil, r10b
    rdi = t126;

    // 0x14173163d: and r9d, eax
    r9 = t127;

    // 0x141731643: seta r9b
    r9 = t128;

    // 0x14173164e: sete r8b
    r8 = t129;

    // 0x141731652: and bl, r8b
    rbx = t130;

    // 0x141731655: or bl, r9b
    rbx = t131;

    // 0x141731658: add bl, dil
    rbx = t132;

    // 0x14173165b: movzx edi, bl
    rdi = t133;

    // 0x14173165e: shl rdi, 0x3a
    rdi = t134;

    // 0x14173166c: and r14, rax
    r14 = t135;

    // 0x14173166f: or r14, rdi
    r14 = t136;

    // 0x141731672: mov rdi, r14
    rdi = v4822;

    // 0x141731675: mov r8, qword ptr [rbp - 0x60]
    r8 = v3032;

    // 0x141731679: sub rdi, r8
    rdi = t137;

    // 0x14173167c: mov rax, qword ptr [rbp - 0x18]
    rax = v4308;

    // 0x141731684: add rdi, r8
    rdi = v4831;

    // 0x1417316a8: mov r10, qword ptr [rbp - 8]
    r10 = v2884;

    // 0x1417316ac: imul rdi, r10
    rdi = v4885;

    // 0x1417316b0: mov rsi, rdx
    rsi = v4434;

    // 0x1417316b7: sub rsi, rdx
    rsi = t138;

    // 0x1417316ba: sub rsi, rdi
    rsi = t139;

    // 0x1417316c1: mov rdx, rax
    rdx = v4841;

    // 0x1417316c4: add rsi, rdi
    rsi = v4895;

    // 0x1417316d4: mov r8, qword ptr [rbp - 0x40]
    r8 = v2901;

    // 0x1417316f2: mov r13, qword ptr [rbp - 0x30]
    r13 = v2805;

    // 0x14173170e: mov r11, qword ptr [rbp - 0x10]
    r11 = v4463;

    // 0x141731716: add r9, r14
    r9 = t140;

    // 0x14173171d: add r9, r8
    r9 = v4974;

    // 0x141731731: mov r9, qword ptr [rbp - 0x20]
    r9 = v2922;

    // 0x141731735: mov rdi, r9
    rdi = v5057;

    // 0x141731748: mov r12, qword ptr [rbp - 0x80]
    r12 = v4357;

    // 0x141731753: add rsi, r8
    rsi = v5085;

    // 0x141731789: imul rax, r10
    rax = v5143;

    // 0x141731794: sub r14, rsi
    r14 = t141;

    // 0x14173179b: add rsi, r14
    rsi = v5157;

    // 0x14173179e: add r14, rax
    r14 = v5151;

    // 0x1417317ce: mov rsi, r9
    rsi = v5057;

    // 0x1417317e5: mov rdx, r13
    rdx = v4964;

    // 0x1417317eb: add rax, rdi
    rax = v5298;

    // 0x141731817: mov r13, r15
    r13 = v4306;

    // 0x14173181a: mov rsi, r9
    rsi = v5057;

    // 0x141731834: mov r15, rdx
    r15 = v5296;

    // 0x141731837: add rax, rdi
    rax = v5375;

    // 0x141731856: mov r8, qword ptr [rbp - 0x88]
    r8 = v4582;

    // 0x14173185d: mov r9, qword ptr [rbp - 0x58]
    r9 = v3110;

    // 0x141731873: mov rdi, rdx
    rdi = v5423;

    // 0x141731889: or rax, rdi
    rax = v5438;

    // 0x1417318ab: or rax, rdx
    rax = v5536;

    // 0x1417318c9: mov rax, r10
    rax = v5572;

    // 0x1417318dd: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3136;

    // 0x1417318e4: mov rdi, r8
    rdi = v5603;

    // 0x1417318e7: xor rdi, rsi
    rdi = t142;

    // 0x1417318ea: imul rdi, rsi
    rdi = t143;

    // 0x1417318ee: mov rcx, rdi
    rcx = v5614;

    // 0x1417318f1: shr rcx, 0x3c
    rcx = t144;

    // 0x1417318f5: mov r9, rdi
    r9 = v5614;

    // 0x1417318f8: shr r9, 0x20
    r9 = t145;

    // 0x1417318fc: shr r9, cl
    r9 = t146;

    // 0x14173190c: xor r9, rdi
    r9 = t147;

    // 0x14173190f: imul r9, rsi
    r9 = t148;

    // 0x14173191d: mov rsi, r8
    rsi = v5603;

    // 0x141731920: mov rbx, r8
    rbx = v5603;

    // 0x141731923: xor rsi, rax
    rsi = t149;

    // 0x141731926: imul rsi, rax
    rsi = t150;

    // 0x14173192a: mov rcx, rsi
    rcx = v5677;

    // 0x14173192d: shr rcx, 0x3c
    rcx = t151;

    // 0x141731931: mov rdi, rsi
    rdi = v5677;

    // 0x141731934: shr rdi, 0x20
    rdi = t152;

    // 0x141731938: shr rdi, cl
    rdi = t153;

    // 0x14173193b: xor rdi, rsi
    rdi = t154;

    // 0x14173193e: imul rdi, rax
    rdi = t155;

    // 0x141731942: xor rdi, r9
    rdi = t156;

    // 0x14173194f: xor rax, rdi
    rax = t157;

    // 0x141731952: mov r8, rax
    r8 = v5726;

    // 0x141731966: mov rsi, rbx
    rsi = v5668;

    // 0x141731969: mov r12, rbx
    r12 = v5668;

    // 0x14173196c: xor rsi, rax
    rsi = t158;

    // 0x14173196f: imul rsi, rax
    rsi = t159;

    // 0x141731973: mov rcx, rsi
    rcx = v5759;

    // 0x141731976: shr rcx, 0x3c
    rcx = t160;

    // 0x14173197a: mov rdi, rsi
    rdi = v5759;

    // 0x14173197d: shr rdi, 0x20
    rdi = t161;

    // 0x141731981: shr rdi, cl
    rdi = t162;

    // 0x141731984: xor rdi, rsi
    rdi = t163;

    // 0x141731987: imul rdi, rax
    rdi = t164;

    // 0x14173198b: xor rdi, r9
    rdi = t165;

    // 0x14173198e: mov rbx, r9
    rbx = v5660;

    // 0x14173199f: xor r9, rdi
    r9 = t166;

    // 0x1417319c3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2792;

    // 0x1417319ca: lea r14, [rsi + rcx]
    r14 = t167;

    // 0x1417319ce: sub r14, r15
    r14 = t168;

    // 0x1417319d1: imul r14, qword ptr [rbp - 8]
    r14 = v5862;

    // 0x1417319d8: mov rcx, r9
    rcx = v5821;

    // 0x1417319db: or rcx, r8
    rcx = t169;

    // 0x1417319de: sete dil
    rdi = t170;

    // 0x1417319ec: mov r9, r12
    r9 = v5750;

    // 0x1417319ef: xor r9, r8
    r9 = t171;

    // 0x1417319f2: imul r9, r8
    r9 = t172;

    // 0x1417319f6: mov rcx, r9
    rcx = v5903;

    // 0x1417319f9: shr rcx, 0x3c
    rcx = t173;

    // 0x1417319fd: mov r12, r9
    r12 = v5903;

    // 0x141731a00: shr r12, 0x20
    r12 = t174;

    // 0x141731a04: shr r12, cl
    r12 = t175;

    // 0x141731a07: xor r12, r9
    r12 = t176;

    // 0x141731a0a: imul r12, r8
    r12 = t177;

    // 0x141731a0e: xor r12, rbx
    r12 = t178;

    // 0x141731a1b: xor rcx, r12
    rcx = t179;

    // 0x141731a2a: sete cl
    rcx = t180;

    // 0x141731a2d: and ecx, edi
    rcx = t181;

    // 0x141731a2f: mov rdi, rcx
    rdi = v5975;

    // 0x141731a32: add rax, r14
    rax = t182;

    // 0x141731a35: sub rdx, rax
    rdx = t183;

    // 0x141731a42: add rcx, rdx
    rcx = t184;

    // 0x141731a45: imul r11, rdi
    r11 = t185;

    // 0x141731a4d: add rcx, r11
    rcx = t186;

    // 0x141731a50: mov r9, qword ptr [rbp - 0x20]
    r9 = v2922;

    // 0x141731a57: sub rsi, r14
    rsi = t187;

    // 0x141731a5f: sub rsi, rcx
    rsi = v6043;

    // 0x141731a62: add rax, r15
    rax = t188;

    // 0x141731a65: add rax, rcx
    rax = v6063;

    // 0x141731a6d: add rax, rsi
    rax = v6071;

    // 0x141731a9c: imul rcx, rdi
    rcx = t189;

    // 0x141731aa3: sub rax, rcx
    rax = t190;

    // 0x141731aa9: add r8, rcx
    r8 = t191;

    // 0x141731aac: imul rax, qword ptr [rbp - 0x38]
    rax = v6128;

    // 0x141731ab1: add r8, rax
    r8 = t192;

    // 0x141731ab4: mov r15, rdx
    r15 = v6093;

    // 0x141731af0: mov rdx, r15
    rdx = v6164;

    // 0x141731af9: mov r10, rdx
    r10 = v6241;

    // 0x141731b0b: mov rax, r15
    rax = v6164;

    // 0x141731b54: mov rbx, r15
    rbx = v6164;

    // 0x141731b62: mov r10, r15
    r10 = v6164;

    // 0x141731bff: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5572;

    // 0x141731c13: mov r9, qword ptr [rbp - 8]
    r9 = v2884;

    // 0x141731c17: imul r10, r9
    r10 = v6609;

    // 0x141731c2e: imul rsi, qword ptr [rbp - 0x48]
    rsi = t193;

    // 0x141731c33: add rax, rsi
    rax = t194;

    // 0x141731c45: mov rsi, r13
    rsi = v5349;

    // 0x141731c4e: sub rcx, rax
    rcx = v6705;

    // 0x141731c62: add r10, rax
    r10 = v6731;

    // 0x141731c65: mov r12, qword ptr [rbp - 0x10]
    r12 = v4463;

    // 0x141731c6d: add r10, rdx
    r10 = v6739;

    // 0x141731c84: mov rax, qword ptr [rbp - 0x100]
    rax = v3045;

    // 0x141731ca6: lea r14, [r11 + r15]
    r14 = v6804;

    // 0x141731caa: imul r14, r9
    r14 = v6823;

    // 0x141731cd4: mov rax, qword ptr [rbp - 0x58]
    rax = v6279;

    // 0x141731cfe: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6241;

    // 0x141731d2d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6416;

    // 0x141731d72: add r11, rsi
    r11 = v7098;

    // 0x141731d95: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2818;

    // 0x141731da7: sub rax, r11
    rax = v7188;

    // 0x141731dbb: add r14, r11
    r14 = v7218;

    // 0x141731dcf: add rax, rcx
    rax = v7244;

    // 0x141731de6: mov r14, rdx
    r14 = v7171;

    // 0x141731df6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5572;

    // 0x141731e01: mov r15, qword ptr [rbp - 0x48]
    r15 = v5982;

    // 0x141731e05: imul rcx, r15
    rcx = t195;

    // 0x141731e09: sub rax, rcx
    rax = t196;

    // 0x141731e0c: imul rax, qword ptr [rbp - 0x38]
    rax = v7312;

    // 0x141731e15: add rsi, rcx
    rsi = t197;

    // 0x141731e18: mov r9, rsi
    r9 = v7332;

    // 0x141731e25: mov r8, qword ptr [rbp - 0x60]
    r8 = v3032;

    // 0x141731e29: mov rdi, r8
    rdi = v7344;

    // 0x141731e33: mov rcx, rdi
    rcx = v7355;

    // 0x141731e3a: mov rdx, rdi
    rdx = v7355;

    // 0x141731e44: add r9, rax
    r9 = t198;

    // 0x141731e5f: mov rsi, r8
    rsi = v7344;

    // 0x141731e62: mov r10, r8
    r10 = v7344;

    // 0x141731e6c: mov rcx, rsi
    rcx = v7427;

    // 0x141731e73: mov rdi, rsi
    rdi = v7427;

    // 0x141731e80: mov r9, rdi
    r9 = v7456;

    // 0x141731e94: mov rcx, r8
    rcx = v7474;

    // 0x141731e9b: mov rsi, r8
    rsi = v7474;

    // 0x141731ebd: mov rdi, r10
    rdi = v7418;

    // 0x141731ec7: mov rcx, rdi
    rcx = v7536;

    // 0x141731ece: mov r8, rdi
    r8 = v7536;

    // 0x141731f09: mov rdi, r10
    rdi = v7418;

    // 0x141731f13: mov rcx, rdi
    rcx = v7619;

    // 0x141731f1a: mov r8, rdi
    r8 = v7619;

    // 0x141731f21: shr r8, cl
    r8 = v7634;

    // 0x141731f45: mov rdi, qword ptr [rbp - 8]
    rdi = v2884;

    // 0x141731f68: imul rsi, r13
    rsi = v7721;

    // 0x141731f76: imul r13, rdx
    r13 = v7733;

    // 0x141731f97: mov rbx, rax
    rbx = v7768;

    // 0x141731fa8: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3136;

    // 0x141731faf: mov rdi, r11
    rdi = v7790;

    // 0x141731fb2: xor rdi, rdx
    rdi = t199;

    // 0x141731fb5: imul rdi, rdx
    rdi = t200;

    // 0x141731fb9: mov rcx, rdi
    rcx = v7801;

    // 0x141731fbc: shr rcx, 0x3c
    rcx = t201;

    // 0x141731fc0: mov rax, rdi
    rax = v7801;

    // 0x141731fc3: shr rax, 0x20
    rax = t202;

    // 0x141731fc7: shr rax, cl
    rax = t203;

    // 0x141731fca: xor rax, rdi
    rax = t204;

    // 0x141731fd7: mov r10, r11
    r10 = v7790;

    // 0x141731fda: xor r10, r9
    r10 = t205;

    // 0x141731fdd: imul r10, r9
    r10 = t206;

    // 0x141731fe1: mov rcx, r10
    rcx = v7848;

    // 0x141731fe4: shr rcx, 0x3c
    rcx = t207;

    // 0x141731fe8: mov rdi, r10
    rdi = v7848;

    // 0x141731feb: shr rdi, 0x20
    rdi = t208;

    // 0x141731fef: shr rdi, cl
    rdi = t209;

    // 0x141731ff2: imul rax, rdx
    rax = t210;

    // 0x141731ff6: xor rdi, r10
    rdi = t211;

    // 0x141731ff9: imul rdi, r9
    rdi = t212;

    // 0x141731ffd: xor rdi, rax
    rdi = t213;

    // 0x14173200a: mov r9, r11
    r9 = v7790;

    // 0x14173200d: mov r12, r11
    r12 = v7790;

    // 0x141732010: xor r9, rdx
    r9 = t214;

    // 0x141732013: imul r9, rdx
    r9 = t215;

    // 0x141732017: mov rcx, r9
    rcx = v7912;

    // 0x14173201a: shr rcx, 0x3c
    rcx = t216;

    // 0x14173201e: mov r10, r9
    r10 = v7912;

    // 0x141732021: shr r10, 0x20
    r10 = t217;

    // 0x141732025: shr r10, cl
    r10 = t218;

    // 0x141732032: xor rcx, rdi
    rcx = t219;

    // 0x141732035: mov r11, rcx
    r11 = v7943;

    // 0x14173203f: xor r10, r9
    r10 = t220;

    // 0x141732042: imul r10, rdx
    r10 = t221;

    // 0x141732046: xor r10, rax
    r10 = t222;

    // 0x141732053: xor rcx, r10
    rcx = t223;

    // 0x141732056: mov r10, rcx
    r10 = v7983;

    // 0x14173206a: mov rdi, r12
    rdi = v7903;

    // 0x14173206d: xor rdi, rdx
    rdi = t224;

    // 0x141732070: imul rdi, rdx
    rdi = t225;

    // 0x141732074: mov rcx, rdi
    rcx = v8014;

    // 0x141732077: shr rcx, 0x3c
    rcx = t226;

    // 0x14173207b: mov r9, rdi
    r9 = v8014;

    // 0x14173207e: shr r9, 0x20
    r9 = t227;

    // 0x141732082: shr r9, cl
    r9 = t228;

    // 0x141732085: xor r9, rdi
    r9 = t229;

    // 0x141732088: imul r9, rdx
    r9 = t230;

    // 0x14173208c: xor r9, rax
    r9 = t231;

    // 0x141732099: xor rax, r9
    rax = t232;

    // 0x14173209c: mov rdi, rax
    rdi = v8063;

    // 0x1417320ad: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4308;

    // 0x1417320b3: sub r13, r8
    r13 = v7735;

    // 0x1417320ce: mov rax, r10
    rax = v7990;

    // 0x1417320d1: or rax, r11
    rax = t233;

    // 0x1417320d4: or rax, rdi
    rax = t234;

    // 0x1417320dc: sete al
    rax = t235;

    // 0x1417320df: or eax, r15d
    rax = t236;

    // 0x1417320e4: mov r11, rax
    r11 = v8161;

    // 0x1417320f5: mov rdi, r12
    rdi = v7903;

    // 0x1417320f8: xor rdi, rax
    rdi = t237;

    // 0x1417320fb: imul rdi, rax
    rdi = t238;

    // 0x1417320ff: mov rcx, rdi
    rcx = v8192;

    // 0x141732102: shr rcx, 0x3c
    rcx = t239;

    // 0x141732106: mov r9, rdi
    r9 = v8192;

    // 0x141732109: shr r9, 0x20
    r9 = t240;

    // 0x14173210d: shr r9, cl
    r9 = t241;

    // 0x141732110: xor r9, rdi
    r9 = t242;

    // 0x141732113: imul r9, rax
    r9 = t243;

    // 0x141732117: xor r9, qword ptr [rbp - 0x70]
    r9 = t244;

    // 0x141732122: lea rax, [r9 + r13]
    rax = t245;

    // 0x141732126: sub rax, rdx
    rax = v8250;

    // 0x141732133: add r10, rax
    r10 = t246;

    // 0x141732142: mov rcx, r13
    rcx = v8098;

    // 0x141732145: sub rcx, rax
    rcx = v8287;

    // 0x14173215f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3071;

    // 0x141732166: mov r11, rax
    r11 = v8309;

    // 0x141732169: xor r11, r9
    r11 = v8307;

    // 0x141732170: mov rcx, r11
    rcx = v8320;

    // 0x141732177: mov rbx, r11
    rbx = v8320;

    // 0x14173218b: mov r15, rax
    r15 = v8309;

    // 0x14173218e: xor r15, r14
    r15 = v8349;

    // 0x141732195: mov rcx, r15
    rcx = v8360;

    // 0x14173219c: mov r12, r15
    r12 = v8360;

    // 0x1417321ce: mov r12, rax
    r12 = v8309;

    // 0x1417321d1: mov r14, rax
    r14 = v8309;

    // 0x1417321d4: xor r14, r11
    r14 = v8427;

    // 0x1417321db: mov rcx, r14
    rcx = v8440;

    // 0x1417321e2: mov r15, r14
    r15 = v8440;

    // 0x141732203: mov r14, qword ptr [rbp - 0x10]
    r14 = v4463;

    // 0x14173222e: mov r14, r12
    r14 = v8429;

    // 0x141732231: xor r14, r11
    r14 = v8540;

    // 0x141732238: mov rcx, r14
    rcx = v8551;

    // 0x14173223f: mov r15, r14
    r15 = v8551;

    // 0x141732271: mov r15, r11
    r15 = v8614;

    // 0x14173227e: mov r11, r12
    r11 = v8429;

    // 0x141732281: xor r11, r9
    r11 = v8623;

    // 0x141732288: mov rcx, r11
    rcx = v8634;

    // 0x14173228f: mov r14, r11
    r14 = v8634;

    // 0x1417322ad: sub r13, rdx
    r13 = v8692;

    // 0x1417322b0: sub r13, r10
    r13 = v8700;

    // 0x1417322b3: sub r13, rdi
    r13 = v8708;

    // 0x1417322ca: add rsi, r8
    rsi = v8734;

    // 0x1417322cd: add rsi, qword ptr [rbp - 8]
    rsi = v8742;

    // 0x1417322d1: add rsi, rdi
    rsi = v8750;

    // 0x1417322e5: mov r12, r15
    r12 = v8621;

    // 0x1417322ec: add rax, rcx
    rax = v8768;

    // 0x141732300: mov r13, qword ptr [rbp - 0x28]
    r13 = v2818;

    // 0x141732307: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3123;

    // 0x14173230e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2805;

    // 0x141732312: sub rcx, r10
    rcx = t247;

    // 0x141732315: sub rcx, rax
    rcx = t248;

    // 0x141732322: add rcx, rdx
    rcx = t249;

    // 0x141732325: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7768;

    // 0x141732329: or rsi, qword ptr [rbp - 0x50]
    rsi = v7704;

    // 0x14173232d: imul rcx, rsi
    rcx = v8845;

    // 0x141732331: mov r14, rsi
    r14 = v8855;

    // 0x141732338: lea r8, [rax + rcx]
    r8 = t250;

    // 0x14173233c: sub rdx, r8
    rdx = t251;

    // 0x141732349: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3006;

    // 0x141732350: imul rsi, rdi
    rsi = t252;

    // 0x141732354: add rdi, rdx
    rdi = t253;

    // 0x141732357: add rsi, rdx
    rsi = t254;

    // 0x14173235a: mov rdx, r10
    rdx = v8825;

    // 0x14173235d: sub rdi, r10
    rdi = t255;

    // 0x141732360: mov r10, qword ptr [rbp - 0x38]
    r10 = v8116;

    // 0x141732368: sub rsi, rdx
    rsi = t256;

    // 0x14173236b: mov r15, rdx
    r15 = v8913;

    // 0x14173236e: sub rsi, rdi
    rsi = v8929;

    // 0x141732371: mov r11, qword ptr [rbp - 0x18]
    r11 = v8161;

    // 0x14173238d: mov r9, rdx
    r9 = v8955;

    // 0x141732390: sub r9, r8
    r9 = t257;

    // 0x141732393: sub r9, rdi
    r9 = v8975;

    // 0x141732396: sub r9, rsi
    r9 = v8983;

    // 0x1417323a3: add rdx, r9
    rdx = t258;

    // 0x1417323b4: sub r9, r8
    r9 = t259;

    // 0x1417323bc: sub r9, rdi
    r9 = v9015;

    // 0x1417323bf: sub r9, rsi
    r9 = v9027;

    // 0x1417323c2: sub r9, rdx
    r9 = v9035;

    // 0x1417323cf: add r8, r9
    r8 = t260;

    // 0x1417323d5: add rax, rcx
    rax = t261;

    // 0x1417323d8: add rax, rdi
    rax = v9069;

    // 0x1417323db: add rax, rsi
    rax = v9077;

    // 0x1417323de: add rax, rdx
    rax = v9085;

    // 0x1417323eb: add rcx, rax
    rcx = t262;

    // 0x1417323f2: add rcx, r8
    rcx = v9103;

    // 0x1417323fc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2901;

    // 0x141732411: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3019;

    // 0x141732418: imul rsi, rdx
    rsi = t263;

    // 0x141732429: lea r9, [rax + rdx]
    r9 = t264;

    // 0x14173242d: add rsi, rax
    rsi = t265;

    // 0x14173244e: mov rax, rcx
    rax = v9136;

    // 0x141732454: imul rdx, r14
    rdx = v9204;

    // 0x141732458: sub r9, rdx
    r9 = t266;

    // 0x14173245f: sub rsi, rdx
    rsi = t267;

    // 0x141732466: sub rsi, r9
    rsi = v9228;

    // 0x141732479: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3136;

    // 0x141732480: mov ecx, r12d
    rcx = t268;

    // 0x141732483: and ecx, eax
    rcx = t269;

    // 0x141732485: add ecx, ecx
    rcx = t270;

    // 0x141732487: lea edx, [r12 + rax]
    rdx = t271;

    // 0x141732491: and edx, r14d
    rdx = t272;

    // 0x141732494: neg ecx
    rcx = t273;

    // 0x141732496: lea edi, [r12 + rcx]
    rdi = t274;

    // 0x14173249a: add edi, 0x53d9aa5
    rdi = t275;

    // 0x1417324a0: and edi, r14d
    rdi = t276;

    // 0x1417324a3: mov r8, r12
    r8 = v9280;

    // 0x1417324a6: shr r8, 0x1c
    r8 = t277;

    // 0x1417324aa: mov rbx, r12
    rbx = v9280;

    // 0x1417324ad: shr rbx, 0x1b
    rbx = t278;

    // 0x1417324b1: and ebx, 0x5436628
    rbx = t279;

    // 0x1417324bc: setb r10b
    r10 = t280;

    // 0x1417324c4: seta al
    rax = t281;

    // 0x1417324c7: add r8d, r10d
    r8 = t282;

    // 0x1417324d0: lea ecx, [r8 + r11]
    rcx = t283;

    // 0x1417324d4: mov r15d, ecx
    r15 = t283;

    // 0x1417324d7: sub ecx, ebx
    rcx = t284;

    // 0x1417324d9: sub ecx, eax
    rcx = t285;

    // 0x1417324db: mov edx, ecx
    rdx = t285;

    // 0x1417324dd: shl rcx, 0x1c
    rcx = t286;

    // 0x1417324e1: or rdi, rcx
    rdi = t287;

    // 0x1417324e4: and r15d, r14d
    r15 = t288;

    // 0x1417324e7: and edx, r14d
    rdx = t289;

    // 0x1417324ea: mov rcx, r12
    rcx = v9280;

    // 0x1417324ed: mov r14, r12
    r14 = v9280;

    // 0x1417324f0: shr r14, 0x38
    r14 = t290;

    // 0x1417324f4: shr rcx, 0x37
    rcx = t291;

    // 0x1417324f8: and cl, 0xee
    rcx = t292;

    // 0x141732510: setb r11b
    r11 = t293;

    // 0x14173251b: sete r8b
    r8 = t294;

    // 0x14173251f: and r10b, r8b
    r10 = t295;

    // 0x141732522: or r10b, r11b
    r10 = t296;

    // 0x141732528: seta dl
    rdx = t297;

    // 0x14173252b: or ebx, eax
    rbx = t298;

    // 0x14173252d: neg ebx
    rbx = t299;

    // 0x141732535: sete bl
    rbx = t300;

    // 0x141732538: and al, bl
    rax = t301;

    // 0x14173253a: or al, dl
    rax = t302;

    // 0x14173253c: or al, cl
    rax = t303;

    // 0x14173253e: add r10b, r14b
    r10 = t304;

    // 0x141732541: mul r12b
    rax = t305;

    // 0x141732544: add r10b, al
    r10 = t306;

    // 0x141732547: add r10b, 0x77
    r10 = t307;

    // 0x14173254b: movzx eax, r10b
    rax = t308;

    // 0x14173254f: shl rax, 0x38
    rax = t309;

    // 0x14173255d: and rdi, rcx
    rdi = t310;

    // 0x141732560: or rdi, rax
    rdi = t311;

    // 0x141732563: mov rax, qword ptr [rbp - 0x40]
    rax = v9259;

    // 0x141732567: sub rax, r9
    rax = v9661;

    // 0x14173256a: sub rax, rsi
    rax = v9663;

    // 0x14173257a: mov rdx, rax
    rdx = v9681;

    // 0x141732587: imul rax, rdi
    rax = t312;

    // 0x14173258b: lea rcx, [rdx + rdi]
    rcx = v9654;

    // 0x14173258f: add rax, rdx
    rax = v9693;

    // 0x141732592: mov r13, qword ptr [rbp - 8]
    r13 = v9212;

    // 0x14173259d: add r13, r9
    r13 = v9224;

    // 0x1417325a0: add r13, rsi
    r13 = v9255;

    // 0x1417325a3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8507;

    // 0x1417325ab: sub rax, rcx
    rax = v9699;

    // 0x1417325ae: add r13, rcx
    r13 = v9735;

    // 0x1417325b1: mov r15, qword ptr [rbp - 0x48]
    r15 = v8621;

    // 0x1417325b9: add r13, rax
    r13 = v9757;

    // 0x1417325c0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8063;

    // 0x1417325c7: or rcx, qword ptr [rbp - 0x118]
    rcx = t313;

    // 0x1417325dc: mov r8, qword ptr [rbp - 0x60]
    r8 = v3032;

    // 0x1417325e4: mov r11, qword ptr [rbp - 0x180]
    r11 = v4276;

    // 0x1417325eb: or r11, rbx
    r11 = v9799;

    // 0x1417325f0: or rcx, qword ptr [rbp - 0x120]
    rcx = t314;

    // 0x1417325f7: setne sil
    rsi = t315;

    // 0x1417325fb: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5952;

    // 0x141732602: or rdi, qword ptr [rbp - 0x160]
    rdi = t316;

    // 0x14173260b: or rdi, qword ptr [rbp - 0x168]
    rdi = t317;

    // 0x141732612: setne cl
    rcx = t318;

    // 0x141732615: and ecx, esi
    rcx = t319;

    // 0x141732617: mov r10, rcx
    r10 = v9850;

    // 0x14173261a: or r10, r11
    r10 = t320;

    // 0x14173261d: imul r10, r8
    r10 = t321;

    // 0x14173262b: imul rsi, r10
    rsi = t322;

    // 0x14173262f: add rsi, rdx
    rsi = t323;

    // 0x141732640: imul r10, rax
    r10 = t324;

    // 0x141732644: add r10, rdx
    r10 = t325;

    // 0x14173264b: add r10, rsi
    r10 = v9876;

    // 0x14173265c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x141732664: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2792;

    // 0x14173266b: sub rdx, rdi
    rdx = t326;

    // 0x14173266e: add rdx, qword ptr [rbp - 0x108]
    rdx = t327;

    // 0x14173267f: add rsi, rdx
    rsi = t328;

    // 0x141732686: sub rax, rdi
    rax = t329;

    // 0x141732689: lea rdx, [rsi + rdi]
    rdx = v9933;

    // 0x14173268d: sub rax, rsi
    rax = v9965;

    // 0x14173269a: add rsi, rax
    rsi = t330;

    // 0x1417326a1: add rsi, rdx
    rsi = v9973;

    // 0x1417326b6: mov rax, qword ptr [rbp - 0x10]
    rax = v9174;

    // 0x1417326ca: mov r14, qword ptr [rbp - 0x70]
    r14 = v8855;

    // 0x1417326ce: imul rdi, r14
    rdi = v10037;

    // 0x1417326dc: mov rax, qword ptr [rbp - 0xb8]
    rax = v3058;

    // 0x1417326e3: imul rdx, rax
    rdx = t331;

    // 0x1417326eb: sub rax, r8
    rax = t332;

    // 0x1417326f8: add rax, r9
    rax = t333;

    // 0x1417326fb: mov r10, rax
    r10 = v10071;

    // 0x1417326fe: mov r12, qword ptr [rbp - 0x38]
    r12 = v8116;

    // 0x141732706: sub rdx, r10
    rdx = v10055;

    // 0x141732709: sub rdx, rsi
    rdx = t334;

    // 0x14173270c: sub rdx, rdi
    rdx = t335;

    // 0x14173270f: add rdx, r9
    rdx = t336;

    // 0x141732712: sub rax, r10
    rax = v10071;

    // 0x141732715: add r10, r8
    r10 = v10059;

    // 0x141732718: mov r13, qword ptr [rbp - 0x18]
    r13 = v8161;

    // 0x141732720: sub rax, rdx
    rax = v10119;

    // 0x141732723: add r10, rdx
    r10 = v10127;

    // 0x141732733: mov rsi, r15
    rsi = v9755;

    // 0x141732736: or rsi, rbx
    rsi = v9733;

    // 0x141732740: mov r10, rbx
    r10 = v9733;

    // 0x141732747: add rdx, rax
    rdx = v10189;

    // 0x14173274e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3361;

    // 0x141732755: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3283;

    // 0x14173275c: add eax, edx
    rax = t337;

    // 0x14173275e: add eax, 2
    rax = t338;

    // 0x141732766: and eax, edx
    rax = t339;

    // 0x14173276e: setb dl
    rdx = t340;

    // 0x141732771: mov edi, dword ptr [rbp - 0xdc]
    rdi = t50;

    // 0x141732777: add edi, edx
    rdi = t341;

    // 0x141732779: mov esi, edi
    rsi = t341;

    // 0x14173277b: shl esi, 0xb
    rsi = t342;

    // 0x14173277e: or esi, eax
    rsi = t343;

    // 0x141732785: sete al
    rax = t344;

    // 0x141732788: and eax, edx
    rax = t345;

    // 0x14173278a: shl eax, 0x16
    rax = t346;

    // 0x14173278d: or eax, esi
    rax = t347;

    // 0x14173278f: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3480;

    // 0x141732796: sub rax, rdx
    rax = t348;

    // 0x141732799: imul rax, qword ptr [rbp - 0x190]
    rax = t349;

    // 0x1417327a1: add rax, rdx
    rax = t350;

    // 0x1417327a4: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4974;

    // 0x1417327ab: sub rbx, rax
    rbx = t351;

    // 0x1417327ae: imul rbx, r14
    rbx = v10354;

    // 0x1417327bc: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3071;

    // 0x1417327c7: sub rdx, rax
    rdx = t352;

    // 0x1417327ca: sub rdx, rbx
    rdx = t353;

    // 0x1417327db: sub rsi, rax
    rsi = t352;

    // 0x1417327de: sub rsi, rbx
    rsi = t354;

    // 0x1417327e1: mov rdi, r9
    rdi = v10368;

    // 0x1417327e4: sub rdi, rax
    rdi = t352;

    // 0x1417327e7: sub rdi, rbx
    rdi = t355;

    // 0x1417327f8: sub r8, rax
    r8 = t352;

    // 0x1417327fb: sub r8, rbx
    r8 = t356;

    // 0x1417327fe: add rbx, rax
    rbx = t357;

    // 0x141732805: sub rsi, rdx
    rsi = v10404;

    // 0x141732808: sub rdi, rdx
    rdi = v10422;

    // 0x14173280b: sub r8, rdx
    r8 = v10444;

    // 0x14173280e: mov rax, rbx
    rax = v10452;

    // 0x141732811: add rax, rdx
    rax = v10488;

    // 0x141732818: mov r9, r13
    r9 = v10135;

    // 0x14173281b: sub rdi, rsi
    rdi = v10472;

    // 0x14173281e: sub r8, rsi
    r8 = v10480;

    // 0x141732821: add rax, rsi
    rax = v10490;

    // 0x141732828: sub r8, rdi
    r8 = v10512;

    // 0x14173282b: add rax, rdi
    rax = v10520;

    // 0x141732832: add rax, r8
    rax = v10540;

    // 0x14173283c: mov r8, r11
    r8 = v9801;

    // 0x14173283f: or r8, r15
    r8 = v10571;

    // 0x141732842: or rcx, r8
    rcx = t358;

    // 0x14173284f: imul rax, rcx
    rax = t359;

    // 0x14173285d: add rdx, rax
    rdx = t360;

    // 0x141732860: imul rdx, qword ptr [rbp - 0x1b8]
    rdx = t361;

    // 0x141732874: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6164;

    // 0x141732895: mov r13, rsi
    r13 = v10620;

    // 0x1417328a0: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6279;

    // 0x1417328bb: mov r11, qword ptr [rbp - 0x170]
    r11 = v6753;

    // 0x1417328c2: mov r15, qword ptr [rbp - 0x140]
    r15 = v7248;

    // 0x1417328d3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6241;

    // 0x1417328e2: mov r11, rsi
    r11 = v10738;

    // 0x1417328f8: mov r14, qword ptr [rbp - 0x80]
    r14 = v6416;

    // 0x141732906: mov rsi, rbx
    rsi = v10687;

    // 0x14173292e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7384;

    // 0x141732935: mov rax, qword ptr [rax + rsi]
    rax = v6574;

    // 0x141732939: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6396;

    // 0x141732963: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2818;

    // 0x14173296f: or rdx, r8
    rdx = v10573;

    // 0x14173298e: add r10, qword ptr [rbp - 0xf0]
    r10 = t362;

    // 0x141732995: mov r8, r9
    r8 = v10502;

    // 0x141732998: or rdx, r9
    rdx = v10941;

    // 0x14173299b: imul r10, rdx
    r10 = v10960;

    // 0x14173299f: add r10, rsi
    r10 = t363;

    // 0x1417329b0: imul rdx, rcx
    rdx = t364;

    // 0x1417329be: add rcx, rdx
    rcx = t365;

    // 0x1417329c1: imul rcx, qword ptr [rbp - 0x98]
    rcx = t366;

    // 0x1417329d0: mov rcx, r12
    rcx = v10081;

    // 0x1417329d3: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3136;

    // 0x1417329ec: add rdx, r9
    rdx = v11033;

    // 0x1417329f9: imul rsi, r9
    rsi = t367;

    // 0x141732a0b: add rsi, r14
    rsi = v11055;

    // 0x141732a12: add rdx, rsi
    rdx = v11045;

    // 0x141732a15: sub r14, rsi
    r14 = v11061;

    // 0x141732a20: add r14, rdx
    r14 = v11077;

    // 0x141732a23: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9174;

    // 0x141732a27: sub rdx, r13
    rdx = v11105;

    // 0x141732a3c: add rcx, r13
    rcx = v10674;

    // 0x141732a3f: sub rax, rcx
    rax = v10875;

    // 0x141732a46: add rax, rcx
    rax = v11129;

    // 0x141732a49: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3149;

    // 0x141732a50: sub rcx, rax
    rcx = v11157;

    // 0x141732a57: add rcx, rax
    rcx = v11149;

    // 0x141732a66: mov rax, qword ptr [rbp - 0xc0]
    rax = v3071;

    // 0x141732a6d: mov rdi, rax
    rdi = v11192;

    // 0x141732a73: mov rcx, rax
    rcx = v11192;

    // 0x141732a84: mov r8, rsi
    r8 = v11219;

    // 0x141732a92: add r8, r12
    r8 = v11232;

    // 0x141732a9c: mov r11, r9
    r11 = v11244;

    // 0x141732aa3: add r11, r8
    r11 = v11236;

    // 0x141732b1a: mov rdi, rdx
    rdi = v11274;

    // 0x141732b9a: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v2673;

    // 0x141732ba1: mov r11, qword ptr [rbp - 0x128]
    r11 = v8793;

    // 0x141732bac: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9115;

    // 0x141732bb8: mov rcx, qword ptr [rbp - 8]
    rcx = v9761;

    // 0x141732bc1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9906;

    // 0x141732bca: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9997;

    // 0x141732bd6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10193;

    // 0x141732be2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10552;

    // 0x141732bf1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10603;

    // 0x141732c00: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10981;

    // 0x141732c0c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11016;

    // 0x141732c4d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11171;

    // 0x141732c54: sub r10, rcx
    r10 = v11859;

    // 0x141732c57: mov r9, qword ptr [rbp - 0x20]
    r9 = v8507;

    // 0x141732c5f: sub rax, rcx
    rax = v11868;

    // 0x141732c62: add rcx, r10
    rcx = v11884;

    // 0x141732c65: sub rax, r10
    rax = v11888;

    // 0x141732c68: mov r10, qword ptr [rbp - 0x48]
    r10 = v8621;

    // 0x141732c70: add rax, rcx
    rax = v11896;

    // 0x141732c85: mov rcx, qword ptr [rbp - 0x178]
    rcx = v7659;

    // 0x141732c8f: mov r14, qword ptr [rbp - 0x38]
    r14 = v8116;

    // 0x141732c97: add rax, rcx
    rax = v11939;

    // 0x141732c9a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v8232;

    // 0x141732ca1: sub rdx, rax
    rdx = t368;

    // 0x141732cae: add rcx, rdx
    rcx = t369;

    // 0x141732cb1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8161;

    // 0x141732cb9: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8674;

    // 0x141732cc3: sub rdx, rcx
    rdx = v11991;

    // 0x141732cc6: mov rsi, rdx
    rsi = v11999;

    // 0x141732cdd: add rax, rcx
    rax = v12019;

    // 0x141732cf1: add rcx, rdx
    rcx = v12037;

    // 0x141732d0e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7704;

    // 0x141732d12: imul r8, rdi
    r8 = v12072;

    // 0x141732d20: imul rdi, rax
    rdi = v12086;

    // 0x141732d36: sub rdi, rax
    rdi = v12088;

    // 0x141732d4a: sub rdi, rcx
    rdi = v12106;

    // 0x141732d5e: sub rdi, rdx
    rdi = v12128;

    // 0x141732d72: sub rdi, rsi
    rdi = v12150;

    // 0x141732d75: mov r9, rdi
    r9 = v12172;

    // 0x141732d90: add r8, rax
    r8 = v12196;

    // 0x141732d93: add r8, rcx
    r8 = v12204;

    // 0x141732d96: add r8, rdx
    r8 = v12212;

    // 0x141732d99: add r8, rsi
    r8 = v12220;

    // 0x141732d9c: add r8, rdi
    r8 = v12228;

    // 0x141732db6: pop rbp
    rbp = v2057;

    // 0x14046f39a: mov rsp, r12
    rsp = v11682;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11697;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11710;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11723;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11736;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11749;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11762;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11775;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11788;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11801;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11097;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11918;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046f3aa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t384;
    *(uint8_t*)0x7fff001fee96 = t385;
    *(uint8_t*)0x7fff001fee95 = t386;
    *(uint8_t*)0x7fff001fee94 = t387;
    *(uint8_t*)0x7fff001fee93 = t388;
    *(uint8_t*)0x7fff001fee92 = t389;
    *(uint8_t*)0x7fff001fee91 = t390;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t391;
    *(uint8_t*)0x7fff001feece = t392;
    *(uint8_t*)0x7fff001feecd = t393;
    *(uint8_t*)0x7fff001feecc = t394;
    *(uint8_t*)0x7fff001feecb = t395;
    *(uint8_t*)0x7fff001feeca = t396;
    *(uint8_t*)0x7fff001feec9 = t397;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t412;
    *(uint8_t*)0x7fff001fef3e = t413;
    *(uint8_t*)0x7fff001fef3d = t414;
    *(uint8_t*)0x7fff001fef3c = t415;
    *(uint8_t*)0x7fff001fef3b = t416;
    *(uint8_t*)0x7fff001fef3a = t417;
    *(uint8_t*)0x7fff001fef39 = t418;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t419;
    *(uint8_t*)0x7fff001fef46 = t420;
    *(uint8_t*)0x7fff001fef45 = t421;
    *(uint8_t*)0x7fff001fef44 = t422;
    *(uint8_t*)0x7fff001fef43 = t423;
    *(uint8_t*)0x7fff001fef42 = t424;
    *(uint8_t*)0x7fff001fef41 = t425;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t433;
    *(uint8_t*)0x7fff001fef96 = t434;
    *(uint8_t*)0x7fff001fef95 = t435;
    *(uint8_t*)0x7fff001fef94 = t436;
    *(uint8_t*)0x7fff001fef93 = t437;
    *(uint8_t*)0x7fff001fef92 = t438;
    *(uint8_t*)0x7fff001fef91 = t439;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t440;
    *(uint8_t*)0x7fff001fef9e = t441;
    *(uint8_t*)0x7fff001fef9d = t442;
    *(uint8_t*)0x7fff001fef9c = t443;
    *(uint8_t*)0x7fff001fef9b = t444;
    *(uint8_t*)0x7fff001fef9a = t445;
    *(uint8_t*)0x7fff001fef99 = t446;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t447;
    *(uint8_t*)0x7fff001fefb6 = t448;
    *(uint8_t*)0x7fff001fefb5 = t449;
    *(uint8_t*)0x7fff001fefb4 = t450;
    *(uint8_t*)0x7fff001fefb3 = t451;
    *(uint8_t*)0x7fff001fefb2 = t452;
    *(uint8_t*)0x7fff001fefb1 = t453;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140427148: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417125cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417125dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141731051: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141731064: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t454;
    *(uint8_t*)0x7fff001feda6 = t455;
    *(uint8_t*)0x7fff001feda5 = t456;
    *(uint8_t*)0x7fff001feda4 = t457;
    *(uint8_t*)0x7fff001feda3 = t458;
    *(uint8_t*)0x7fff001feda2 = t459;
    *(uint8_t*)0x7fff001feda1 = t460;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141731073: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14173107f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141731093: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x65;
    *(uint8_t*)0x7fff001fecae = 0xf0;
    *(uint8_t*)0x7fff001fecad = 0x4c;
    *(uint8_t*)0x7fff001fecac = 0x82;
    *(uint8_t*)0x7fff001fecab = 0x4d;
    *(uint8_t*)0x7fff001fecaa = 0x61;
    *(uint8_t*)0x7fff001feca9 = 0x11;
    *(uint64_t*)0x7fff001feca8 = v2833;

    // 0x1417310a4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x14b01b34b6b4717b;

    // 0x1417310b7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x14b01b34b6b4717c;

    // 0x1417310c0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2884;

    // 0x1417310ca: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2901;

    // 0x1417310d5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x141731100: mov ebx, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x14173110a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb5;
    *(uint8_t*)0x7fff001fed3e = 0x66;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0x11;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0xbd;
    *(uint8_t*)0x7fff001fed39 = 0x1;
    *(uint64_t*)0x7fff001fed38 = v2993;

    // 0x141731116: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t462;
    *(uint8_t*)0x7fff001fed8e = t463;
    *(uint8_t*)0x7fff001fed8d = t464;
    *(uint8_t*)0x7fff001fed8c = t465;
    *(uint8_t*)0x7fff001fed8b = t466;
    *(uint8_t*)0x7fff001fed8a = t467;
    *(uint8_t*)0x7fff001fed89 = t468;
    *(uint64_t*)0x7fff001fed88 = v3006;

    // 0x141731122: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t469;
    *(uint8_t*)0x7fff001fed86 = t470;
    *(uint8_t*)0x7fff001fed85 = t471;
    *(uint8_t*)0x7fff001fed84 = t472;
    *(uint8_t*)0x7fff001fed83 = t473;
    *(uint8_t*)0x7fff001fed82 = t474;
    *(uint8_t*)0x7fff001fed81 = t475;
    *(uint64_t*)0x7fff001fed80 = v3019;

    // 0x14173112e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3032;

    // 0x14173113a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3045;

    // 0x141731149: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t476;
    *(uint8_t*)0x7fff001fed7e = t477;
    *(uint8_t*)0x7fff001fed7d = t478;
    *(uint8_t*)0x7fff001fed7c = t479;
    *(uint8_t*)0x7fff001fed7b = t480;
    *(uint8_t*)0x7fff001fed7a = t481;
    *(uint8_t*)0x7fff001fed79 = t482;
    *(uint64_t*)0x7fff001fed78 = v3058;

    // 0x141731158: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3071;

    // 0x141731167: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = t483;
    *(uint8_t*)0x7fff001fec7e = t484;
    *(uint8_t*)0x7fff001fec7d = t485;
    *(uint8_t*)0x7fff001fec7c = t486;
    *(uint8_t*)0x7fff001fec7b = t487;
    *(uint8_t*)0x7fff001fec7a = t488;
    *(uint8_t*)0x7fff001fec79 = t489;
    *(uint64_t*)0x7fff001fec78 = v3084;

    // 0x141731176: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t490;
    *(uint8_t*)0x7fff001fed46 = t491;
    *(uint8_t*)0x7fff001fed45 = t492;
    *(uint8_t*)0x7fff001fed44 = t493;
    *(uint8_t*)0x7fff001fed43 = t494;
    *(uint8_t*)0x7fff001fed42 = t495;
    *(uint8_t*)0x7fff001fed41 = t496;
    *(uint64_t*)0x7fff001fed40 = v3097;

    // 0x141731185: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v3110;

    // 0x141731191: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t504;
    *(uint8_t*)0x7fff001fed9e = t505;
    *(uint8_t*)0x7fff001fed9d = t506;
    *(uint8_t*)0x7fff001fed9c = t507;
    *(uint8_t*)0x7fff001fed9b = t508;
    *(uint8_t*)0x7fff001fed9a = t509;
    *(uint8_t*)0x7fff001fed99 = t510;
    *(uint64_t*)0x7fff001fed98 = v3123;

    // 0x1417311a0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t511;
    *(uint8_t*)0x7fff001fed96 = t512;
    *(uint8_t*)0x7fff001fed95 = t513;
    *(uint8_t*)0x7fff001fed94 = t514;
    *(uint8_t*)0x7fff001fed93 = t515;
    *(uint8_t*)0x7fff001fed92 = t516;
    *(uint8_t*)0x7fff001fed91 = t517;
    *(uint64_t*)0x7fff001fed90 = v3136;

    // 0x1417311af: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t518;
    *(uint8_t*)0x7fff001fed66 = t519;
    *(uint8_t*)0x7fff001fed65 = t520;
    *(uint8_t*)0x7fff001fed64 = t521;
    *(uint8_t*)0x7fff001fed63 = t522;
    *(uint8_t*)0x7fff001fed62 = t523;
    *(uint8_t*)0x7fff001fed61 = t524;
    *(uint64_t*)0x7fff001fed60 = v3149;

    // 0x1417311bb: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = 0x10;
    *(uint8_t*)0x7fff001fec9e = 0xac;
    *(uint8_t*)0x7fff001fec9d = 0x43;
    *(uint8_t*)0x7fff001fec9c = 0x2b;
    *(uint8_t*)0x7fff001fec9b = 0x6e;
    *(uint8_t*)0x7fff001fec9a = 0xf1;
    *(uint8_t*)0x7fff001fec99 = 0x9b;
    *(uint64_t*)0x7fff001fec98 = v2975;

    // 0x1417311c2: lea ecx, [rax + r10]
    *(bytes<0>*)<sym> = t461;

    // 0x1417311d2: mov esi, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x1417311d5: shr esi, 7
    *(bytes<0>*)<sym> = t525;

    // 0x1417311df: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417311e8: mov r8d, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x1417311eb: shr r8d, 0xe
    *(bytes<0>*)<sym> = t526;

    // 0x1417311f2: movzx ecx, cl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x1417311fb: mov r10d, esi
    *(bytes<0>*)<sym> = t529;

    // 0x141731202: and ecx, 0x7f
    *(bytes<0>*)<sym> = t530;

    // 0x141731205: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t531;
    *(uint8_t*)0x7fff001fec8e = t532;
    *(uint8_t*)0x7fff001fec8d = t533;
    *(uint8_t*)0x7fff001fec8c = t534;
    *(uint8_t*)0x7fff001fec8b = t535;
    *(uint8_t*)0x7fff001fec8a = t536;
    *(uint8_t*)0x7fff001fec89 = t537;
    *(uint64_t*)0x7fff001fec88 = v3283;

    // 0x14173120c: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731212: test dil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731223: movzx esi, sil
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x141731227: movzx r8d, dil
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x14173122e: shl eax, 0xe
    *(bytes<0>*)<sym> = t542;

    // 0x141731231: shl esi, 7
    *(bytes<0>*)<sym> = t543;

    // 0x141731234: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t544;
    *(uint8_t*)0x7fff001fec86 = t545;
    *(uint8_t*)0x7fff001fec85 = t546;
    *(uint8_t*)0x7fff001fec84 = t547;
    *(uint8_t*)0x7fff001fec83 = t548;
    *(uint8_t*)0x7fff001fec82 = t549;
    *(uint8_t*)0x7fff001fec81 = t550;
    *(uint64_t*)0x7fff001fec80 = v3361;

    // 0x14173123b: lea r14d, [rsi + rcx]
    *(bytes<0>*)<sym> = t551;

    // 0x141731242: and esi, 0x3fff
    *(bytes<0>*)<sym> = t552;

    // 0x141731248: or esi, eax
    *(bytes<0>*)<sym> = t553;

    // 0x14173124a: mov word ptr [rdx + r11], si
    *(uint8_t*)0x7fff001fedc9 = t554;
    *(uint16_t*)0x7fff001fedc8 = t555;

    // 0x14173128a: movzx eax, word ptr [rdx + rax]
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x14173129c: and r13d, edx
    *(bytes<0>*)<sym> = t557;

    // 0x14173129f: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t558;
    *(uint8_t*)0x7fff001fec96 = t559;
    *(uint8_t*)0x7fff001fec95 = t560;
    *(uint8_t*)0x7fff001fec94 = t561;
    *(uint8_t*)0x7fff001fec93 = t562;
    *(uint8_t*)0x7fff001fec92 = t563;
    *(uint8_t*)0x7fff001fec91 = t564;
    *(uint64_t*)0x7fff001fec90 = v3480;

    // 0x1417312b7: shr r13d, 0xb
    *(bytes<0>*)<sym> = t565;

    // 0x1417312bd: neg ebx
    *(bytes<0>*)<sym> = t566;

    // 0x1417312c7: and ebx, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x1417312cd: add r13d, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x1417312d0: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x1417312da: neg r12d
    *(bytes<0>*)<sym> = t569;

    // 0x1417312e2: test r12w, r12w
    *(bytes<0>*)<sym> = t570;

    // 0x1417312ee: and esi, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x1417312f1: or esi, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x1417312f4: sub r14d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x1417312fa: and eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1417312ff: cmp bx, ax
    *(bytes<0>*)<sym> = t575;

    // 0x141731306: mov ebx, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x141731309: sub ebx, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x141731317: add r14d, 2
    *(bytes<0>*)<sym> = t578;

    // 0x14173131b: and r14d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x14173131e: movzx ecx, r8b
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x141731322: and ecx, 0x1f
    *(bytes<0>*)<sym> = t582;

    // 0x141731328: add r8d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x14173132b: cmp r14w, ax
    *(bytes<0>*)<sym> = t584;

    // 0x141731335: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = t585;
    *(uint8_t*)0x7fff001fed56 = t586;
    *(uint8_t*)0x7fff001fed55 = t587;
    *(uint8_t*)0x7fff001fed54 = t588;
    *(uint32_t*)0x7fff001fed54 = v3712;

    // 0x141731341: cmp r12w, r8w
    *(bytes<0>*)<sym> = t589;

    // 0x14173134a: mov r14d, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x141731354: and ecx, r15d
    *(bytes<0>*)<sym> = t590;

    // 0x141731357: or ecx, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x141731359: sub ecx, esi
    *(bytes<0>*)<sym> = t592;

    // 0x14173135b: cmp r9w, r8w
    *(bytes<0>*)<sym> = t593;

    // 0x141731367: shl r8d, 0xb
    *(bytes<0>*)<sym> = t594;

    // 0x14173136b: or r8d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x14173136e: shl ecx, 0x16
    *(bytes<0>*)<sym> = t596;

    // 0x141731371: and r8d, 0x3fffff
    *(bytes<0>*)<sym> = t597;

    // 0x141731378: or r8d, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x14173145b: movzx esi, r14w
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x14173145f: shr esi, 0xf
    *(bytes<0>*)<sym> = t601;

    // 0x14173146e: movzx eax, sil
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x141731472: and eax, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x141731474: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t605;
    *(uint8_t*)0x7fff001feca6 = t606;
    *(uint8_t*)0x7fff001feca5 = t607;
    *(uint8_t*)0x7fff001feca4 = t608;
    *(uint8_t*)0x7fff001feca3 = t609;
    *(uint8_t*)0x7fff001feca2 = t610;
    *(uint8_t*)0x7fff001feca1 = t611;
    *(uint64_t*)0x7fff001feca0 = v4175;

    // 0x1417314c4: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xf11def827a9db9c9;

    // 0x1417314cb: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4276;

    // 0x1417314df: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xf11def827a9db9ca;

    // 0x1417314e9: mov word ptr [rax + r11], si
    *(uint16_t*)0x7fff001fedc8 = 0xf17c;

    // 0x14173150b: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4308;

    // 0x141731512: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4357;

    // 0x14173154b: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x7f;
    *(uint8_t*)0x7fff001ff04c = 0xff;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x1f;
    *(uint8_t*)0x7fff001ff049 = 0xf1;
    *(uint64_t*)0x7fff001ff048 = v4411;

    // 0x141731569: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc6fc09d6ae1a1dd6;

    // 0x1417315be: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4463;

    // 0x1417315c5: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4564;

    // 0x1417315cd: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t612;
    *(uint8_t*)0x7fff001fedae = t613;
    *(uint8_t*)0x7fff001fedad = t614;
    *(uint8_t*)0x7fff001fedac = t615;
    *(uint8_t*)0x7fff001fedab = t616;
    *(uint8_t*)0x7fff001fedaa = t617;
    *(uint8_t*)0x7fff001feda9 = t618;
    *(uint64_t*)0x7fff001feda8 = v4582;

    // 0x1417315ef: mov r9d, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x1417315f2: and r9d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1417315f9: lea r14d, [rdi + rbx]
    *(bytes<0>*)<sym> = t621;

    // 0x1417315fd: and r14d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x141731611: mov r13d, r10d
    *(bytes<0>*)<sym> = t623;

    // 0x141731614: and r13d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x141731619: cmp r9d, r14d
    *(bytes<0>*)<sym> = t625;

    // 0x14173161f: add r8d, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x141731622: add r10d, r8d
    *(bytes<0>*)<sym> = t627;

    // 0x14173163d: and r9d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x141731640: cmp r13d, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x141731647: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t630;

    // 0x14173165b: movzx edi, bl
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x141731687: mov qword ptr [r12 + rsi], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x60;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x4;
    *(uint64_t*)0x7fff001ff028 = v4847;

    // 0x1417316fc: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v4974;

    // 0x141731720: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v5029;

    // 0x141731769: mov byte ptr [rdi + rsi], bl
    *(uint8_t*)0x7fff001ff050 = 0x1;

    // 0x1417317bd: mov byte ptr [r14 + rsi], al
    *(uint8_t*)0x7fff001ff040 = 0x0;

    // 0x141731807: mov dword ptr [rdi + rax], esi
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x141731853: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x10;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x1000;

    // 0x14173187e: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x141731892: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417318ae: mov qword ptr [r8 + r9], rax
    *(uint64_t*)0x7fff001fedc8 = v5543;

    // 0x1417318cc: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5572;

    // 0x141731955: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t633;
    *(uint8_t*)0x7fff001fecd6 = t634;
    *(uint8_t*)0x7fff001fecd5 = t635;
    *(uint8_t*)0x7fff001fecd4 = t636;
    *(uint8_t*)0x7fff001fecd3 = t637;
    *(uint8_t*)0x7fff001fecd2 = t638;
    *(uint8_t*)0x7fff001fecd1 = t639;
    *(uint64_t*)0x7fff001fecd0 = v5726;

    // 0x141731991: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t640;
    *(uint8_t*)0x7fff001fedc6 = t641;
    *(uint8_t*)0x7fff001fedc5 = t642;
    *(uint8_t*)0x7fff001fedc4 = t643;
    *(uint8_t*)0x7fff001fedc3 = t644;
    *(uint8_t*)0x7fff001fedc2 = t645;
    *(uint8_t*)0x7fff001fedc1 = t646;
    *(uint64_t*)0x7fff001fedc0 = v5660;

    // 0x1417319a2: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t647;
    *(uint8_t*)0x7fff001fecce = t648;
    *(uint8_t*)0x7fff001feccd = t649;
    *(uint8_t*)0x7fff001feccc = t650;
    *(uint8_t*)0x7fff001feccb = t651;
    *(uint8_t*)0x7fff001fecca = t652;
    *(uint8_t*)0x7fff001fecc9 = t653;
    *(uint64_t*)0x7fff001fecc8 = v5821;

    // 0x141731a1e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t654;
    *(uint8_t*)0x7fff001fecde = t655;
    *(uint8_t*)0x7fff001fecdd = t656;
    *(uint8_t*)0x7fff001fecdc = t657;
    *(uint8_t*)0x7fff001fecdb = t658;
    *(uint8_t*)0x7fff001fecda = t659;
    *(uint8_t*)0x7fff001fecd9 = t660;
    *(uint64_t*)0x7fff001fecd8 = v5952;

    // 0x141731a2d: and ecx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x141731a49: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t662;
    *(uint8_t*)0x7fff001fedee = t663;
    *(uint8_t*)0x7fff001feded = t664;
    *(uint8_t*)0x7fff001fedec = t665;
    *(uint8_t*)0x7fff001fedeb = t666;
    *(uint8_t*)0x7fff001fedea = t667;
    *(uint8_t*)0x7fff001fede9 = t668;
    *(uint64_t*)0x7fff001fede8 = v5982;

    // 0x141731ac1: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141731afc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6241;

    // 0x141731b05: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141731b12: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6279;

    // 0x141731b20: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731b28: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731b5b: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6396;

    // 0x141731b69: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6416;

    // 0x141731b74: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731b82: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731b8c: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731b96: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731c70: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x7c;
    *(uint8_t*)0x7fff001fecc6 = 0x7b;
    *(uint8_t*)0x7fff001fecc5 = 0x45;
    *(uint8_t*)0x7fff001fecc4 = 0xca;
    *(uint8_t*)0x7fff001fecc3 = 0x61;
    *(uint8_t*)0x7fff001fecc2 = 0xca;
    *(uint8_t*)0x7fff001fecc1 = 0xa9;
    *(uint64_t*)0x7fff001fecc0 = v6753;

    // 0x141731c8e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6783;

    // 0x141731c9f: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6164;

    // 0x141731ce2: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731cea: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731cfa: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001fedcf = 0xc8;
    *(uint8_t*)0x7fff001fedce = 0xf9;
    *(uint8_t*)0x7fff001fedcd = 0x7b;
    *(uint8_t*)0x7fff001fedcc = 0x70;
    *(uint8_t*)0x7fff001fedcb = 0x57;
    *(uint8_t*)0x7fff001fedca = 0x4a;
    *(uint8_t*)0x7fff001fedc9 = 0x55;
    *(uint64_t*)0x7fff001fedc8 = v6574;

    // 0x141731d34: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731d3b: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731d4f: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731d5a: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141731dd2: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7248;

    // 0x141731e47: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t669;
    *(uint8_t*)0x7fff001fecfe = t670;
    *(uint8_t*)0x7fff001fecfd = t671;
    *(uint8_t*)0x7fff001fecfc = t672;
    *(uint8_t*)0x7fff001fecfb = t673;
    *(uint8_t*)0x7fff001fecfa = t674;
    *(uint8_t*)0x7fff001fecf9 = t675;
    *(uint64_t*)0x7fff001fecf8 = v7384;

    // 0x141731f2e: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xc8;
    *(uint8_t*)0x7fff001fecbe = 0x7e;
    *(uint8_t*)0x7fff001fecbd = 0xe9;
    *(uint8_t*)0x7fff001fecbc = 0x33;
    *(uint8_t*)0x7fff001fecbb = 0xa4;
    *(uint8_t*)0x7fff001fecba = 0x63;
    *(uint8_t*)0x7fff001fecb9 = 0x86;
    *(uint64_t*)0x7fff001fecb8 = v7659;

    // 0x141731f52: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7704;

    // 0x141731f9a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7768;

    // 0x141732038: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t676;
    *(uint8_t*)0x7fff001fed1e = t677;
    *(uint8_t*)0x7fff001fed1d = t678;
    *(uint8_t*)0x7fff001fed1c = t679;
    *(uint8_t*)0x7fff001fed1b = t680;
    *(uint8_t*)0x7fff001fed1a = t681;
    *(uint8_t*)0x7fff001fed19 = t682;
    *(uint64_t*)0x7fff001fed18 = v7943;

    // 0x141732059: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t683;
    *(uint8_t*)0x7fff001fed16 = t684;
    *(uint8_t*)0x7fff001fed15 = t685;
    *(uint8_t*)0x7fff001fed14 = t686;
    *(uint8_t*)0x7fff001fed13 = t687;
    *(uint8_t*)0x7fff001fed12 = t688;
    *(uint8_t*)0x7fff001fed11 = t689;
    *(uint64_t*)0x7fff001fed10 = v7983;

    // 0x14173209f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t690;
    *(uint8_t*)0x7fff001fed26 = t691;
    *(uint8_t*)0x7fff001fed25 = t692;
    *(uint8_t*)0x7fff001fed24 = t693;
    *(uint8_t*)0x7fff001fed23 = t694;
    *(uint8_t*)0x7fff001fed22 = t695;
    *(uint8_t*)0x7fff001fed21 = t696;
    *(uint64_t*)0x7fff001fed20 = v8063;

    // 0x1417320c6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8116;

    // 0x1417320df: or eax, r15d
    *(bytes<0>*)<sym> = t697;

    // 0x1417320e7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8161;

    // 0x14173211b: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t698;
    *(uint8_t*)0x7fff001fecee = t699;
    *(uint8_t*)0x7fff001feced = t700;
    *(uint8_t*)0x7fff001fecec = t701;
    *(uint8_t*)0x7fff001feceb = t702;
    *(uint8_t*)0x7fff001fecea = t703;
    *(uint8_t*)0x7fff001fece9 = t704;
    *(uint64_t*)0x7fff001fece8 = v8232;

    // 0x14173213e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8274;

    // 0x141732212: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8507;

    // 0x14173225d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6dd08fb9cef52f08;

    // 0x1417322a3: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x65;
    *(uint8_t*)0x7fff001fed06 = 0x7f;
    *(uint8_t*)0x7fff001fed05 = 0x71;
    *(uint8_t*)0x7fff001fed04 = 0xc6;
    *(uint8_t*)0x7fff001fed03 = 0xd2;
    *(uint8_t*)0x7fff001fed02 = 0xdf;
    *(uint8_t*)0x7fff001fed01 = 0xb2;
    *(uint64_t*)0x7fff001fed00 = v8674;

    // 0x1417322e8: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8621;

    // 0x1417322ef: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x38;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0xac;
    *(uint8_t*)0x7fff001fed0c = 0xf8;
    *(uint8_t*)0x7fff001fed0b = 0xe3;
    *(uint8_t*)0x7fff001fed0a = 0x53;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint64_t*)0x7fff001fed08 = v8793;

    // 0x141732334: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8855;

    // 0x141732386: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x23;
    *(uint8_t*)0x7fff001fed2e = 0x38;
    *(uint8_t*)0x7fff001fed2d = 0xab;
    *(uint8_t*)0x7fff001fed2c = 0x19;
    *(uint8_t*)0x7fff001fed2b = 0xe0;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x1b;
    *(uint64_t*)0x7fff001fed28 = v8955;

    // 0x1417323f5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t705;
    *(uint8_t*)0x7fff001fed8e = t706;
    *(uint8_t*)0x7fff001fed8d = t707;
    *(uint8_t*)0x7fff001fed8c = t708;
    *(uint8_t*)0x7fff001fed8b = t709;
    *(uint8_t*)0x7fff001fed8a = t710;
    *(uint8_t*)0x7fff001fed89 = t711;
    *(uint64_t*)0x7fff001fed88 = v9115;

    // 0x14173243d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x96;
    *(uint8_t*)0x7fff001fee26 = 0x46;
    *(uint8_t*)0x7fff001fee25 = 0xc7;
    *(uint8_t*)0x7fff001fee24 = 0xa3;
    *(uint8_t*)0x7fff001fee23 = 0xed;
    *(uint8_t*)0x7fff001fee22 = 0xdb;
    *(uint8_t*)0x7fff001fee21 = 0xf2;
    *(uint64_t*)0x7fff001fee20 = v9174;

    // 0x141732462: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9212;

    // 0x141732470: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9259;

    // 0x141732480: mov ecx, r12d
    *(bytes<0>*)<sym> = t712;

    // 0x141732483: and ecx, eax
    *(bytes<0>*)<sym> = t713;

    // 0x141732485: add ecx, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x141732487: lea edx, [r12 + rax]
    *(bytes<0>*)<sym> = t715;

    // 0x141732491: and edx, r14d
    *(bytes<0>*)<sym> = t716;

    // 0x141732494: neg ecx
    *(bytes<0>*)<sym> = t717;

    // 0x141732496: lea edi, [r12 + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x14173249a: add edi, 0x53d9aa5
    *(bytes<0>*)<sym> = t719;

    // 0x1417324a0: and edi, r14d
    *(bytes<0>*)<sym> = t720;

    // 0x1417324b1: and ebx, 0x5436628
    *(bytes<0>*)<sym> = t721;

    // 0x1417324ba: cmp edx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1417324c2: cmp edi, edx
    *(bytes<0>*)<sym> = t723;

    // 0x1417324c7: add r8d, r10d
    *(bytes<0>*)<sym> = t724;

    // 0x1417324d0: lea ecx, [r8 + r11]
    *(bytes<0>*)<sym> = t725;

    // 0x1417324d7: sub ecx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x1417324d9: sub ecx, eax
    *(bytes<0>*)<sym> = t727;

    // 0x1417324e4: and r15d, r14d
    *(bytes<0>*)<sym> = t728;

    // 0x1417324e7: and edx, r14d
    *(bytes<0>*)<sym> = t729;

    // 0x14173250d: cmp r15d, r11d
    *(bytes<0>*)<sym> = t730;

    // 0x141732514: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t731;

    // 0x141732525: cmp edx, r15d
    *(bytes<0>*)<sym> = t732;

    // 0x14173252b: or ebx, eax
    *(bytes<0>*)<sym> = t733;

    // 0x14173252d: neg ebx
    *(bytes<0>*)<sym> = t734;

    // 0x14173252f: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t735;

    // 0x14173254b: movzx eax, r10b
    *(bytes<0>*)<sym> = t736;
    *(bytes<0>*)<sym> = t737;

    // 0x1417325bc: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9761;

    // 0x141732615: and ecx, esi
    *(bytes<0>*)<sym> = t738;

    // 0x14173264e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t739;
    *(uint8_t*)0x7fff001fedf6 = t740;
    *(uint8_t*)0x7fff001fedf5 = t741;
    *(uint8_t*)0x7fff001fedf4 = t742;
    *(uint8_t*)0x7fff001fedf3 = t743;
    *(uint8_t*)0x7fff001fedf2 = t744;
    *(uint8_t*)0x7fff001fedf1 = t745;
    *(uint64_t*)0x7fff001fedf0 = v9906;

    // 0x1417326a4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t746;
    *(uint8_t*)0x7fff001fee06 = t747;
    *(uint8_t*)0x7fff001fee05 = t748;
    *(uint8_t*)0x7fff001fee04 = t749;
    *(uint8_t*)0x7fff001fee03 = t750;
    *(uint8_t*)0x7fff001fee02 = t751;
    *(uint8_t*)0x7fff001fee01 = t752;
    *(uint64_t*)0x7fff001fee00 = v9997;

    // 0x141732739: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10169;

    // 0x14173274a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10193;

    // 0x14173275c: add eax, edx
    *(bytes<0>*)<sym> = t753;

    // 0x14173275e: add eax, 2
    *(bytes<0>*)<sym> = t754;

    // 0x141732766: and eax, edx
    *(bytes<0>*)<sym> = t755;

    // 0x14173276a: cmp ax, 2
    *(bytes<0>*)<sym> = t756;

    // 0x141732777: add edi, edx
    *(bytes<0>*)<sym> = t757;

    // 0x14173277b: shl esi, 0xb
    *(bytes<0>*)<sym> = t758;

    // 0x14173277e: or esi, eax
    *(bytes<0>*)<sym> = t759;

    // 0x141732782: test di, di
    *(bytes<0>*)<sym> = t760;

    // 0x141732788: and eax, edx
    *(bytes<0>*)<sym> = t761;

    // 0x14173278a: shl eax, 0x16
    *(bytes<0>*)<sym> = t762;

    // 0x14173278d: or eax, esi
    *(bytes<0>*)<sym> = t763;

    // 0x141732835: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t764;
    *(uint8_t*)0x7fff001fed6e = t765;
    *(uint8_t*)0x7fff001fed6d = t766;
    *(uint8_t*)0x7fff001fed6c = t767;
    *(uint8_t*)0x7fff001fed6b = t768;
    *(uint8_t*)0x7fff001fed6a = t769;
    *(uint8_t*)0x7fff001fed69 = t770;
    *(uint64_t*)0x7fff001fed68 = v10552;

    // 0x141732868: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t771;
    *(uint8_t*)0x7fff001feda6 = t772;
    *(uint8_t*)0x7fff001feda5 = t773;
    *(uint8_t*)0x7fff001feda4 = t774;
    *(uint8_t*)0x7fff001feda3 = t775;
    *(uint8_t*)0x7fff001feda2 = t776;
    *(uint8_t*)0x7fff001feda1 = t777;
    *(uint64_t*)0x7fff001feda0 = v10603;

    // 0x1417328ac: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417328c9: mov qword ptr [rsi + r11], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v10715;

    // 0x1417328cd: cmp eax, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = 0x20c4a7f;

    // 0x141732900: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173290d: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173291d: cmp r11d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x1476dc00;

    // 0x1417329a2: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t778;
    *(uint8_t*)0x7fff001fee0e = t779;
    *(uint8_t*)0x7fff001fee0d = t780;
    *(uint8_t*)0x7fff001fee0c = t781;
    *(uint8_t*)0x7fff001fee0b = t782;
    *(uint8_t*)0x7fff001fee0a = t783;
    *(uint8_t*)0x7fff001fee09 = t784;
    *(uint64_t*)0x7fff001fee08 = v10981;

    // 0x1417329c9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t785;
    *(uint8_t*)0x7fff001fed9e = t786;
    *(uint8_t*)0x7fff001fed9d = t787;
    *(uint8_t*)0x7fff001fed9c = t788;
    *(uint8_t*)0x7fff001fed9b = t789;
    *(uint8_t*)0x7fff001fed9a = t790;
    *(uint8_t*)0x7fff001fed99 = t791;
    *(uint64_t*)0x7fff001fed98 = v11016;

    // 0x141732a5a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11171;

    // 0x141732aec: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141732b23: cmp r12, r8
    *(bytes<0>*)<sym> = v11232;

    // 0x141732b29: cmp rdx, r8
    *(bytes<0>*)<sym> = v11274;

    // 0x141732b4d: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xbbe3c01;

    // 0x141732b7a: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141732b86: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141732b97: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xd83e88f;

    // 0x141732ba8: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0xac;
    *(uint8_t*)0x7fff001fee44 = 0xf8;
    *(uint8_t*)0x7fff001fee43 = 0xe3;
    *(uint8_t*)0x7fff001fee42 = 0x53;
    *(uint8_t*)0x7fff001fee41 = 0x2;
    *(uint64_t*)0x7fff001fee40 = v11684;

    // 0x141732bb3: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t792;
    *(uint8_t*)0x7fff001fee4e = t793;
    *(uint8_t*)0x7fff001fee4d = t794;
    *(uint8_t*)0x7fff001fee4c = t795;
    *(uint8_t*)0x7fff001fee4b = t796;
    *(uint8_t*)0x7fff001fee4a = t797;
    *(uint8_t*)0x7fff001fee49 = t798;
    *(uint64_t*)0x7fff001fee48 = v11697;

    // 0x141732bbc: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11710;

    // 0x141732bc5: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t799;
    *(uint8_t*)0x7fff001fee8e = t800;
    *(uint8_t*)0x7fff001fee8d = t801;
    *(uint8_t*)0x7fff001fee8c = t802;
    *(uint8_t*)0x7fff001fee8b = t803;
    *(uint8_t*)0x7fff001fee8a = t804;
    *(uint8_t*)0x7fff001fee89 = t805;
    *(uint64_t*)0x7fff001fee88 = v11723;

    // 0x141732bce: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t806;
    *(uint8_t*)0x7fff001feece = t807;
    *(uint8_t*)0x7fff001feecd = t808;
    *(uint8_t*)0x7fff001feecc = t809;
    *(uint8_t*)0x7fff001feecb = t810;
    *(uint8_t*)0x7fff001feeca = t811;
    *(uint8_t*)0x7fff001feec9 = t812;
    *(uint64_t*)0x7fff001feec8 = v11736;

    // 0x141732bda: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11749;

    // 0x141732be9: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t813;
    *(uint8_t*)0x7fff001fef36 = t814;
    *(uint8_t*)0x7fff001fef35 = t815;
    *(uint8_t*)0x7fff001fef34 = t816;
    *(uint8_t*)0x7fff001fef33 = t817;
    *(uint8_t*)0x7fff001fef32 = t818;
    *(uint8_t*)0x7fff001fef31 = t819;
    *(uint64_t*)0x7fff001fef30 = v11762;

    // 0x141732bf8: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t820;
    *(uint8_t*)0x7fff001fef3e = t821;
    *(uint8_t*)0x7fff001fef3d = t822;
    *(uint8_t*)0x7fff001fef3c = t823;
    *(uint8_t*)0x7fff001fef3b = t824;
    *(uint8_t*)0x7fff001fef3a = t825;
    *(uint8_t*)0x7fff001fef39 = t826;
    *(uint64_t*)0x7fff001fef38 = v11775;

    // 0x141732c04: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t827;
    *(uint8_t*)0x7fff001fef46 = t828;
    *(uint8_t*)0x7fff001fef45 = t829;
    *(uint8_t*)0x7fff001fef44 = t830;
    *(uint8_t*)0x7fff001fef43 = t831;
    *(uint8_t*)0x7fff001fef42 = t832;
    *(uint8_t*)0x7fff001fef41 = t833;
    *(uint64_t*)0x7fff001fef40 = v11788;

    // 0x141732c13: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t834;
    *(uint8_t*)0x7fff001fef96 = t835;
    *(uint8_t*)0x7fff001fef95 = t836;
    *(uint8_t*)0x7fff001fef94 = t837;
    *(uint8_t*)0x7fff001fef93 = t838;
    *(uint8_t*)0x7fff001fef92 = t839;
    *(uint8_t*)0x7fff001fef91 = t840;
    *(uint64_t*)0x7fff001fef90 = v11801;

    // 0x141732c1e: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t841;
    *(uint8_t*)0x7fff001fef9e = t842;
    *(uint8_t*)0x7fff001fef9d = t843;
    *(uint8_t*)0x7fff001fef9c = t844;
    *(uint8_t*)0x7fff001fef9b = t845;
    *(uint8_t*)0x7fff001fef9a = t846;
    *(uint8_t*)0x7fff001fef99 = t847;
    *(uint64_t*)0x7fff001fef98 = v11097;

    // 0x141732c73: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11918;

    // 0x141732cf4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xaa;
    *(uint8_t*)0x7fff001fefde = 0x3d;
    *(uint8_t*)0x7fff001fefdd = 0xd4;
    *(uint8_t*)0x7fff001fefdc = 0x87;
    *(uint8_t*)0x7fff001fefdb = 0x7b;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0x15;
    *(uint64_t*)0x7fff001fefd8 = v12049;

    // 0x14046f39d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x14046f3a2;

    // 0x14046f3aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x14046f3ae;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t848;
    *(uint8_t*)0x7fff001ff0e8 = t848;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t849;
    *(uint8_t*)0x7fff001ff0e8 = t849;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t850;
    *(uint8_t*)0x7fff001ff0e8 = t850;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t851;
    *(uint8_t*)0x7fff001ff0e8 = t851;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t852;
    *(uint8_t*)0x7fff001ff0e8 = t852;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t853;
    *(uint8_t*)0x7fff001ff0e8 = t853;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t854;
    *(uint8_t*)0x7fff001ff0e8 = t854;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t855;
    *(uint8_t*)0x7fff001ff0e8 = t855;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t856;
    *(uint8_t*)0x7fff001ff0e8 = t856;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t857;
    *(uint8_t*)0x7fff001ff0e8 = t857;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t858;
    *(uint8_t*)0x7fff001ff0e8 = t858;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t859;
    *(uint8_t*)0x7fff001ff0e8 = t859;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t860;
    *(uint8_t*)0x7fff001ff0e8 = t860;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t861;
    *(uint8_t*)0x7fff001ff0e8 = t861;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t862;
    *(uint8_t*)0x7fff001ff0e8 = t862;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t863;
    *(uint8_t*)0x7fff001ff0e8 = t863;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t864;
    *(uint8_t*)0x7fff001ff0e8 = t864;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t865;
    *(uint8_t*)0x7fff001ff0e8 = t865;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t866;
    *(uint8_t*)0x7fff001ff0e8 = t866;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t867;
    *(uint8_t*)0x7fff001ff0e8 = t867;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t868;
    *(uint8_t*)0x7fff001ff0e8 = t868;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t869;
    *(uint8_t*)0x7fff001ff0e8 = t869;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t870;
    *(uint8_t*)0x7fff001ff0e8 = t870;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t871;
    *(uint8_t*)0x7fff001ff0e8 = t871;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t872;
    *(uint8_t*)0x7fff001ff0e8 = t872;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t873;
    *(uint8_t*)0x7fff001ff0e8 = t873;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t874;
    *(uint8_t*)0x7fff001ff0e8 = t874;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t875;
    *(uint8_t*)0x7fff001ff0e8 = t875;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t876;
    *(uint8_t*)0x7fff001ff0e8 = t876;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t877;
    *(uint8_t*)0x7fff001ff0e8 = t877;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t878;
    *(uint8_t*)0x7fff001ff0e8 = t878;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t879;
    *(uint8_t*)0x7fff001ff0e8 = t879;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t880;
    *(uint8_t*)0x7fff001ff0e8 = t880;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t881;
    *(uint8_t*)0x7fff001ff0e8 = t881;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t882;
    *(uint8_t*)0x7fff001ff0e8 = t882;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t883;
    *(uint8_t*)0x7fff001ff0e8 = t883;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t884;
    *(uint8_t*)0x7fff001ff0e8 = t884;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t885;
    *(uint8_t*)0x7fff001ff0e8 = t885;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t886;
    *(uint8_t*)0x7fff001ff0e8 = t886;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t887;
    *(uint8_t*)0x7fff001ff0e8 = t887;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0e8 = t888;
    *(uint8_t*)0x7fff001ff0e8 = t888;
```
