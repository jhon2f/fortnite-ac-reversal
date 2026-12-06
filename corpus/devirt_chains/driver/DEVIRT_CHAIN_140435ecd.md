# Devirtualized pseudocode — chain driver_140435ecd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140435ecd` |
| seed | `0xae7be644b71f5e90` |
| insns_emulated | `3457` |
| expected_insns | `1197` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb30f1d6ba086c7ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1119 |
| raw mem_writes | 5932 |
| stmts after lifting | 2797 |
| constant-only writes before fold | 1188 |
| constant-only writes after fold  | 1188 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 635 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.98 |

## Final register state (meta.final_regs)

```
   rax = 0xf3a266eba8effba0
   rcx = 0xe1e5a55f288b6875
   rdx = 0xb30f1d6ba086b6f8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb30f1d6ba086c7ec
```

## CSE common sub-expressions

```
    t1 = (v3076 ^ v3074)
    t2 = (v3080 * v3074)
    t3 = (v3091 >> 0x3c)
    t4 = (v3100 >> 0x20)
    t5 = (v3102 >> (zext<64>(extract<7:0>(v3093)) & 0x3f))
    t6 = (v3109 ^ v3087)
    t7 = (v3116 * v3074)
    t8 = (v3129 ^ v3127)
    t9 = (v3131 * v3127)
   t10 = (v3142 >> 0x3c)
   t11 = (v3151 >> 0x20)
   t12 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t13 = (v3160 ^ v3138)
   t14 = (v3167 * v3127)
   t15 = (v3174 ^ v3123)
   t16 = (v3185 ^ v3178)
   t17 = (v3196 ^ v3194)
   t18 = (v3198 * v3194)
   t19 = (v3209 >> 0x3c)
   t20 = (v3218 >> 0x20)
   t21 = (v3220 >> (zext<64>(extract<7:0>(v3211)) & 0x3f))
   t22 = (v3227 ^ v3205)
   t23 = (v3234 * v3194)
   t24 = (v3241 ^ v3123)
   t25 = (v3263 ^ v3245)
   t26 = (v3265 | v3187)
   t27 = concat(0x0, ((v3284 == 1) ? 0x1 : 0x0))
   t28 = (v3290 ^ v3288)
   t29 = (v3292 * v3288)
   t30 = (v3303 >> 0x3c)
   t31 = (v3312 >> 0x20)
   t32 = (v3314 >> (zext<64>(extract<7:0>(v3305)) & 0x3f))
   t33 = (v3321 ^ v3299)
   t34 = (v3328 * v3288)
   t35 = (v3335 ^ v3123)
   t36 = concat(0x0, ((v3361 == 1) ? 0x1 : 0x0))
   t37 = (v3380 * v3367)
   t38 = (v3388 ^ v3386)
   t39 = (v3392 * v3386)
   t40 = (v3403 >> 0x3c)
   t41 = (v3412 >> 0x20)
   t42 = (v3414 >> (zext<64>(extract<7:0>(v3405)) & 0x3f))
   t43 = zext<?>(v3428)
   t44 = (v3421 ^ v3399)
   t45 = (v3447 * v3386)
   t46 = (v3390 ^ v3458)
   t47 = (v3462 * v3458)
   t48 = (v3473 >> 0x3c)
   t49 = (v3482 >> 0x20)
   t50 = (v3484 >> (zext<64>(extract<7:0>(v3475)) & 0x3f))
   t51 = (v3500 ^ v3498)
   t52 = (v3513 * v3498)
   t53 = (v3524 >> 0x3c)
   t54 = (v3533 >> 0x20)
   t55 = (v3535 >> (zext<64>(extract<7:0>(v3526)) & 0x3f))
   t56 = (v3491 ^ v3469)
   t57 = (v3549 * v3458)
   t58 = (v3542 ^ v3520)
   t59 = (v3560 * v3498)
   t60 = (v3573 ^ v3571)
   t61 = (v3575 * v3571)
   t62 = (v3586 >> 0x3c)
   t63 = (v3595 >> 0x20)
   t64 = (v3597 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t65 = (v3604 ^ v3582)
   t66 = (v3611 * v3571)
   t67 = (v3454 ^ v3556)
   t68 = (v3567 ^ v3556)
   t69 = (v3618 ^ v3556)
   t70 = (v3654 ^ v3647)
   t71 = concat(0x0, ((v3668 == 1) ? 0x1 : 0x0))
   t72 = (v3690 ^ v3640)
   t73 = (v3714 ^ v3633)
   t74 = concat(0x0, ((v3728 == 1) ? 0x1 : 0x0))
   t75 = (v3745 ^ v3743)
   t76 = (v3747 * v3743)
   t77 = (v3758 >> 0x3c)
   t78 = (v3780 >> 0x20)
   t79 = (v3782 >> (zext<64>(extract<7:0>(v3760)) & 0x3f))
   t80 = (v3789 ^ v3754)
   t81 = (v3796 * v3743)
   t82 = (v3809 ^ v3807)
   t83 = (v3811 * v3807)
   t84 = (v3822 >> 0x3c)
   t85 = (v3831 >> 0x20)
   t86 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
   t87 = (v3840 ^ v3818)
   t88 = (v3847 * v3807)
   t89 = (v3854 ^ v3803)
   t90 = (v3889 ^ v3882)
   t91 = concat(0x7fff001fee, ((v3896 == 1) ? 0x1 : 0x0))
   t92 = (v3917 ^ v3915)
   t93 = (v3930 * v3915)
   t94 = (v3941 >> 0x3c)
   t95 = (v3950 >> 0x20)
   t96 = (v3952 >> (zext<64>(extract<7:0>(v3943)) & 0x3f))
   t97 = (v3959 ^ v3937)
   t98 = (v3966 * v3915)
   t99 = (v3973 ^ v3803)
  t100 = (v3995 ^ v3977)
  t101 = concat(extract<63:8>(v3647), ((v4002 == 1) ? 0x1 : 0x0))
  t102 = (v4023 ^ v4021)
  t103 = (v4025 * v4021)
  t104 = (v4036 >> 0x3c)
  t105 = (v4045 >> 0x20)
  t106 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
  t107 = (v4054 ^ v4032)
  t108 = (v4061 * v4021)
  t109 = (v4068 ^ v3803)
  t110 = (v4079 ^ v4072)
  t111 = concat(extract<63:8>(v3556), ((v4086 == 1) ? 0x1 : 0x0))
  t112 = concat(extract<63:8>(v3647), (((v4002 == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)))
  t113 = concat(extract<63:8>(v3647), ((((v4002 == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) & ((v4086 == 1) ? 0x1 : 0x0)))
  t114 = zext<?>(v4224)
  t115 = zext<?>(v4227)
  t116 = (v3723 | v3663)
  t117 = (v4235 | v4523)
  t118 = (v4496 | v3692)
  t119 = concat(extract<63:8>(v4619), ((v4644 == 0) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v4619), (((v4644 == 0) ? 0x1 : 0x0) & 0xfe))
  t121 = zext<?>(v4663)
  t122 = (v4664 | v4626)
  t123 = (v4684 * v4666)
  t124 = (v4690 + v4686)
  t125 = (v4692 * 0x600000000400)
  t126 = (v5109 * v3429)
  t127 = (v5132 - v5117)
  t128 = (v5144 + v5136)
  t129 = (v4855 + v5146)
  t130 = (v5714 ^ v5710)
  t131 = (v5716 * v5710)
  t132 = (v5727 >> 0x3c)
  t133 = (v5736 >> 0x20)
  t134 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
  t135 = (v5745 ^ v5723)
  t136 = (v5762 * v5710)
  t137 = (v5769 ^ v3123)
  t138 = (v5782 ^ v5780)
  t139 = (v5784 * v5780)
  t140 = (v5795 >> 0x3c)
  t141 = (v5804 >> 0x20)
  t142 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
  t143 = (v5820 + v5773)
  t144 = (v5813 ^ v5791)
  t145 = (v5830 * v5780)
  t146 = (v5837 ^ v3556)
  t147 = (v5822 * v5859)
  t148 = (v5874 - v5861)
  t149 = (v5886 + v5861)
  t150 = (v5909 - v5901)
  t151 = (v5919 + v5911)
  t152 = concat(0x0, (((v3728 == 1) ? 0x1 : 0x0) & ((v3697 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((v3728 == 1) ? 0x1 : 0x0) & ((v3697 == 1) ? 0x1 : 0x0)) & 0x1))
  t154 = zext<?>(v5946)
  t155 = zext<?>(v5949)
  t156 = (v5921 * v5950)
  t157 = (v5968 + v5901)
  t158 = (v5982 ^ v5980)
  t159 = (v5984 * v5980)
  t160 = (v5995 >> 0x3c)
  t161 = (v6004 >> 0x20)
  t162 = (v6006 >> (zext<64>(extract<7:0>(v5997)) & 0x3f))
  t163 = (v6013 ^ v5991)
  t164 = (v6020 * v5980)
  t165 = (v6027 ^ v3803)
  t166 = (v6038 - v5972)
  t167 = (v6031 - v5972)
  t168 = (v6052 - v6048)
  t169 = (v6108 + v6060)
  t170 = (v6110 * v4228)
  t171 = (v6048 + v6147)
  t172 = (v6151 + v5972)
  t173 = (v6129 - v5972)
  t174 = (v6161 - v6048)
  t175 = (v6169 - v6147)
  t176 = (v6185 - v6153)
  t177 = (v6209 + v6201)
  t178 = (v6153 + v4723)
  t179 = (v6320 * v6322)
  t180 = (v6322 - v6312)
  t181 = (v6328 + v6286)
  t182 = zext<?>(v6374)
  t183 = (v6375 + v6292)
  t184 = (v6324 + v6292)
  t185 = (v6382 - v6308)
  t186 = (v6390 - v6308)
  t187 = (v6424 * v6336)
  t188 = (v6398 - v6426)
  t189 = (v6336 - v6426)
  t190 = (v6406 - v6426)
  t191 = (v6414 + v6426)
  t192 = (v6430 * v6462)
  t193 = (v6438 - v6464)
  t194 = (v6446 - v6464)
  t195 = (v6454 + v6464)
  t196 = (v6535 - v6537)
  t197 = (v6372 >> 0x4)
  t198 = (v6556 * v6539)
  t199 = (v6602 - v6537)
  t200 = (v6604 - v6598)
  t201 = (v6539 - v6598)
  t202 = (v6598 + v6537)
  t203 = (v6612 * v6462)
  t204 = (v6628 + v6636)
  t205 = (v6620 - v6636)
  t206 = zext<?>(v6683)
  t207 = zext<?>(v6691)
  t208 = zext<?>(v6696)
  t209 = (v5754 * v5859)
  t210 = (v6720 - v6705)
  t211 = zext<?>(v6769)
  t212 = zext<?>(v6777)
  t213 = (v6803 >> 0x16)
  t214 = zext<?>(v6812)
  t215 = zext<?>(v6815)
  t216 = concat(0x0, (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6857)
  t219 = zext<?>(v6868)
  t220 = zext<?>(v6876)
  t221 = zext<?>(v6885)
  t222 = zext<?>(v6894)
  t223 = (v6886 << 0x16)
  t224 = (v6778 | v6902)
  t225 = (v6681 >> 0x2c)
  t226 = zext<?>(v6932)
  t227 = concat(0x0, (((~(v6949) & ~(v6953)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6957)
  t229 = concat(0x0, ((v6978 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6982)
  t231 = zext<?>(v6990)
  t232 = concat(0x0, (((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7015)
  t234 = zext<?>(v7024)
  t235 = concat(0x0, ((v7045 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7049)
  t237 = zext<?>(v7057)
  t238 = zext<?>(v7065)
  t239 = zext<?>(v7074)
  t240 = zext<?>(v7083)
  t241 = zext<?>(v7092)
  t242 = (v7101 & v6909)
  t243 = (v7103 + v5146)
  t244 = (v7093 << 0x2c)
  t245 = (v7110 + v7118)
  t246 = (v7139 | v7141)
  t247 = (v7150 - v7135)
  t248 = (v7152 * v7143)
  t249 = (v7164 + v5117)
  t250 = (v7166 + v7135)
  t251 = (v7184 + v7182)
  t252 = (v7186 + v7160)
  t253 = (v7233 * v3429)
  t254 = (v7261 | v4228)
  t255 = (v7268 | v7141)
  t256 = (v7295 - v7255)
  t257 = (v7297 * v7286)
  t258 = (v7315 - v7255)
  t259 = (v7255 + v7325)
  t260 = (v7329 - v7305)
  t261 = (v7337 + v7305)
  t262 = (v7361 + v7353)
  t263 = (v7396 | v3997)
  t264 = (v7405 - v7407)
  t265 = concat(extract<63:8>(v7377), 0xfe)
  t266 = (v7398 | v3891)
  t267 = concat(extract<63:8>(v7428), ((v7433 == 0) ? 0x1 : 0x0))
  t268 = concat(extract<63:8>(v7428), (((v7433 == 0) ? 0x1 : 0x0) & 0xfe))
  t269 = zext<?>(v7452)
  t270 = (v7455 * v7409)
  t271 = (v7462 + v7407)
  t272 = (v7487 * v7489)
  t273 = (v7275 * v7489)
  t274 = (v7501 * v7499)
  t275 = (v7503 + v7491)
  t276 = (v7495 * v7485)
  t277 = (v7519 * v7489)
  t278 = (v7489 * v7499)
  t279 = (v7521 + v7515)
  t280 = (v7525 + v7515)
  t281 = (v7588 * v3367)
  t282 = (v7590 * v4666)
  t283 = (v7594 + v3460)
  t284 = concat(0xf0fe7f8ea54a41, ((v3896 == 1) ? 0x1 : 0x0))
  t285 = concat(0xf0fe7f8ea54a41, (((v3896 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)))
  t286 = concat(0xf0fe7f8ea54a41, ((((v3896 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4002 == 1) ? 0x1 : 0x0)))
  t287 = zext<?>(v7673)
  t288 = zext<?>(v7699)
  t289 = zext<?>(v7704)
  t290 = zext<?>(v7742)
  t291 = zext<?>(v7786)
  t292 = concat(extract<63:8>(v7787), (((v3668 == 1) ? 0x1 : 0x0) & ((v3697 == 1) ? 0x1 : 0x0)))
  t293 = concat(extract<63:8>(v7787), ((((v3668 == 1) ? 0x1 : 0x0) & ((v3697 == 1) ? 0x1 : 0x0)) & 0x1))
  t294 = zext<?>(v7804)
  t295 = zext<?>(v7809)
  t296 = zext<?>(v7817)
  t297 = (v7649 * v7818)
  t298 = (v7818 * v7641)
  t299 = extract<127:64>((zext<?>(v7818) * 0xac59eb991da8ce60))
  t300 = (v7830 + v7825)
  t301 = (v7829 + v2985)
  t302 = (v7834 + zext<?>(v7844))
  t303 = (v5589 + v6722)
  t304 = (v7897 + v7882)
  t305 = (v7918 - v7899)
  t306 = (v7920 + v7928)
  t307 = (v7141 * v7930)
  t308 = zext<?>(v7966)
  t309 = zext<?>(v7969)
  t310 = zext<?>(v7977)
  t311 = zext<?>(v7988)
  t312 = zext<?>(v7993)
  t313 = zext<?>(v8001)
  t314 = zext<?>(v8010)
  t315 = zext<?>(v8013)
  t316 = zext<?>(v8022)
  t317 = (v8030 >> 0x15)
  t318 = (v8039 >> 0x14)
  t319 = zext<?>(v8048)
  t320 = concat(0x0, ((v8065 == 1) ? 0x1 : 0x0))
  t321 = concat(0x0, (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v8090)
  t323 = zext<?>(v8093)
  t324 = zext<?>(v8104)
  t325 = zext<?>(v8109)
  t326 = zext<?>(v8118)
  t327 = (v8119 << 0x15)
  t328 = (v8023 | v8129)
  t329 = zext<?>(v8143)
  t330 = zext<?>(v8151)
  t331 = (v8159 >> 0x2a)
  t332 = (v7964 >> 0x29)
  t333 = zext<?>(v8175)
  t334 = concat(0x0, ((v8192 == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, ((v8212 == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v8216)
  t337 = zext<?>(v8219)
  t338 = zext<?>(v8227)
  t339 = zext<?>(v8251)
  t340 = concat(0x0, ((v8258 == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v8262)
  t342 = zext<?>(v8265)
  t343 = concat(0x0, (((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v8290)
  t345 = (v8299 & v8136)
  t346 = zext<?>(v8308)
  t347 = zext<?>(v8318)
  t348 = zext<?>(v8323)
  t349 = zext<?>(v8331)
  t350 = zext<?>(v8340)
  t351 = zext<?>(v8349)
  t352 = (v8341 << 0x2a)
  t353 = (v8301 | v8357)
  t354 = concat(0x0, (((v8212 == 1) ? 0x1 : 0x0) & ((v8065 == 1) ? 0x1 : 0x0)))
  t355 = concat(0x0, (((v8192 == 1) ? 0x1 : 0x0) | (((v8212 == 1) ? 0x1 : 0x0) & ((v8065 == 1) ? 0x1 : 0x0))))
  t356 = (v8385 >> 0x3f)
  t357 = concat(0x0, ((v8399 == 1) ? 0x1 : 0x0))
  t358 = concat(0x0, (((v8399 == 1) ? 0x1 : 0x0) & (((v8192 == 1) ? 0x1 : 0x0) | (((v8212 == 1) ? 0x1 : 0x0) & ((v8065 == 1) ? 0x1 : 0x0)))))
  t359 = concat(extract<63:8>(v8291), ((v8412 == 1) ? 0x1 : 0x0))
  t360 = concat(extract<63:8>(v8291), (((v8412 == 1) ? 0x1 : 0x0) | (((v8399 == 1) ? 0x1 : 0x0) & (((v8192 == 1) ? 0x1 : 0x0) | (((v8212 == 1) ? 0x1 : 0x0) & ((v8065 == 1) ? 0x1 : 0x0))))))
  t361 = concat(extract<63:8>(v8291), ((((v8412 == 1) ? 0x1 : 0x0) | (((v8399 == 1) ? 0x1 : 0x0) & (((v8192 == 1) ? 0x1 : 0x0) | (((v8212 == 1) ? 0x1 : 0x0) & ((v8065 == 1) ? 0x1 : 0x0))))) ^ extract<7:0>(v8387)))
  t362 = (0xffffffffffff39b1 + (v8442 + v8444))
  t363 = concat(extract<63:8>(v8324), (((~(v8436) & ~(v8440)) == 1) ? 0x1 : 0x0))
  t364 = concat(0x0, (((v8258 == 1) ? 0x1 : 0x0) & v8248))
  t365 = concat(0x0, ((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) | (((v8258 == 1) ? 0x1 : 0x0) & v8248)))
  t366 = zext<?>(v8607)
  t367 = zext<?>(v8616)
  t368 = concat(extract<63:8>(v8580), ((v8630 == 1) ? 0x1 : 0x0))
  t369 = concat(extract<63:8>(v8580), (((v8630 == 1) ? 0x1 : 0x0) & ((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) | (((v8258 == 1) ? 0x1 : 0x0) & v8248))))
  t370 = ((extract<0:0>((v8364 >> 0x3f)) == 0) ? v8364 : (v8364 & (v8364 - 0x8000000000000000)))
  t371 = (v8642 + v6722)
  t372 = (v8644 - v7882)
  t373 = concat(extract<63:8>(v8580), ((((v8630 == 1) ? 0x1 : 0x0) & ((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) | (((v8258 == 1) ? 0x1 : 0x0) & v8248))) | (((~(v8436) & ~(v8440)) == 1) ? 0x1 : 0x0)))
  t374 = concat(extract<63:8>(v8580), (((((v8630 == 1) ? 0x1 : 0x0) & ((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) | (((v8258 == 1) ? 0x1 : 0x0) & v8248))) | (((~(v8436) & ~(v8440)) == 1) ? 0x1 : 0x0)) ^ ((((v8412 == 1) ? 0x1 : 0x0) | (((v8399 == 1) ? 0x1 : 0x0) & (((v8192 == 1) ? 0x1 : 0x0) | (((v8212 == 1) ? 0x1 : 0x0) & ((v8065 == 1) ? 0x1 : 0x0))))) ^ extract<7:0>(v8387))))
  t375 = zext<?>(v8675)
  t376 = (v8676 << 0x3f)
  t377 = (v8652 + v8678)
  t378 = (v8685 - v8693)
  t379 = (v8695 * v4536)
  t380 = (v8707 - v8693)
  t381 = (v8709 - v8703)
  t382 = (v8693 + v7899)
  t383 = (v8729 + v8703)
  t384 = (v8745 + v8737)
  t385 = (v8774 + v5841)
  t386 = (v8776 * v8784)
  t387 = (v8790 - v8786)
  t388 = (v8806 - v8786)
  t389 = (v8826 + v8824)
  t390 = (v8786 + v4723)
  t391 = (v8852 + v8844)
  t392 = (v8887 * v8889)
  t393 = (v8895 * v8889)
  t394 = (v8901 + v8897)
  t395 = (v8897 - v8911)
  t396 = (v8915 + v8442)
  t397 = (v8923 * v8784)
  t398 = (v8915 - v8925)
  t399 = (v8937 + v8929)
  t400 = (v8929 - v8947)
  t401 = (v8959 + v8951)
  t402 = (v8961 * v4228)
  t403 = (v8951 - v8969)
  t404 = (v8442 + v8973)
  t405 = (v9001 + v8993)
  t406 = (v8891 + v4775)
  t407 = (v9015 + v8911)
  t408 = (v9023 + v8925)
  t409 = (v9031 + v8947)
  t410 = (v9039 + v8969)
  t411 = (v9071 + v9063)
  t412 = (v9073 + v8446)
  t413 = zext<?>(v9171)
  t414 = (v9232 * v9230)
  t415 = (v9238 >> 0x20)
  t416 = (v9247 >> 0x3c)
  t417 = (v9240 >> (zext<64>(extract<7:0>(v9249)) & 0x3f))
  t418 = (v9256 ^ v9234)
  t419 = (v9263 * v9230)
  t420 = (v9270 ^ v9174)
  t421 = (v9123 << 0x4)
  t422 = (v9281 | v9228)
  t423 = concat(extract<63:8>(v9167), 0x0)
  t424 = (v9299 * v9274)
  t425 = (v9305 ^ v9174)
  t426 = (v9307 ^ v9301)
  t427 = (v9321 * v9274)
  t428 = (v9327 - v9323)
  t429 = extract<63:56>(v2048)
  t430 = extract<55:48>(v2048)
  t431 = extract<47:40>(v2048)
  t432 = extract<39:32>(v2048)
  t433 = extract<31:24>(v2048)
  t434 = extract<23:16>(v2048)
  t435 = extract<15:8>(v2048)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2054)
  t444 = extract<55:48>(v2054)
  t445 = extract<47:40>(v2054)
  t446 = extract<39:32>(v2054)
  t447 = extract<31:24>(v2054)
  t448 = extract<23:16>(v2054)
  t449 = extract<15:8>(v2054)
  t450 = extract<63:56>(v2058)
  t451 = extract<55:48>(v2058)
  t452 = extract<47:40>(v2058)
  t453 = extract<39:32>(v2058)
  t454 = extract<31:24>(v2058)
  t455 = extract<23:16>(v2058)
  t456 = extract<15:8>(v2058)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2053)
  t472 = extract<55:48>(v2053)
  t473 = extract<47:40>(v2053)
  t474 = extract<39:32>(v2053)
  t475 = extract<31:24>(v2053)
  t476 = extract<23:16>(v2053)
  t477 = extract<15:8>(v2053)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2057)
  t486 = extract<55:48>(v2057)
  t487 = extract<47:40>(v2057)
  t488 = extract<39:32>(v2057)
  t489 = extract<31:24>(v2057)
  t490 = extract<23:16>(v2057)
  t491 = extract<15:8>(v2057)
  t492 = extract<63:56>(v2403)
  t493 = extract<55:48>(v2403)
  t494 = extract<47:40>(v2403)
  t495 = extract<39:32>(v2403)
  t496 = extract<31:24>(v2403)
  t497 = extract<23:16>(v2403)
  t498 = extract<15:8>(v2403)
  t499 = extract<63:56>(v2059)
  t500 = extract<55:48>(v2059)
  t501 = extract<47:40>(v2059)
  t502 = extract<39:32>(v2059)
  t503 = extract<31:24>(v2059)
  t504 = extract<23:16>(v2059)
  t505 = extract<15:8>(v2059)
  t506 = extract<63:56>(v2049)
  t507 = extract<55:48>(v2049)
  t508 = extract<47:40>(v2049)
  t509 = extract<39:32>(v2049)
  t510 = extract<31:24>(v2049)
  t511 = extract<23:16>(v2049)
  t512 = extract<15:8>(v2049)
  t513 = extract<63:56>(v3123)
  t514 = extract<55:48>(v3123)
  t515 = extract<47:40>(v3123)
  t516 = extract<39:32>(v3123)
  t517 = extract<31:24>(v3123)
  t518 = extract<23:16>(v3123)
  t519 = extract<15:8>(v3123)
  t520 = (v3339 - v3346)
  t521 = extract<63:56>(v3367)
  t522 = extract<55:48>(v3367)
  t523 = extract<47:40>(v3367)
  t524 = extract<39:32>(v3367)
  t525 = extract<31:24>(v3367)
  t526 = extract<23:16>(v3367)
  t527 = extract<15:8>(v3367)
  t528 = (extract<31:0>(v3365) & extract<31:0>(v3286))
  t529 = extract<63:56>(v3429)
  t530 = extract<55:48>(v3429)
  t531 = extract<47:40>(v3429)
  t532 = extract<39:32>(v3429)
  t533 = extract<31:24>(v3428)
  t534 = extract<23:16>(v3428)
  t535 = extract<15:8>(v3428)
  t536 = extract<63:56>(v3460)
  t537 = extract<55:48>(v3460)
  t538 = extract<47:40>(v3460)
  t539 = extract<39:32>(v3460)
  t540 = extract<31:24>(v3460)
  t541 = extract<23:16>(v3460)
  t542 = extract<15:8>(v3460)
  t543 = extract<63:56>(v3556)
  t544 = extract<55:48>(v3556)
  t545 = extract<47:40>(v3556)
  t546 = extract<39:32>(v3556)
  t547 = extract<31:24>(v3556)
  t548 = extract<23:16>(v3556)
  t549 = extract<15:8>(v3556)
  t550 = extract<63:56>(v3663)
  t551 = extract<55:48>(v3663)
  t552 = extract<47:40>(v3663)
  t553 = extract<39:32>(v3663)
  t554 = extract<31:24>(v3663)
  t555 = extract<23:16>(v3663)
  t556 = extract<15:8>(v3663)
  t557 = ((v3668 == 1) ? 0x1 : 0x0)
  t558 = extract<31:0>(v3681)
  t559 = extract<63:56>(v3692)
  t560 = extract<55:48>(v3692)
  t561 = extract<47:40>(v3692)
  t562 = extract<39:32>(v3692)
  t563 = extract<31:24>(v3692)
  t564 = extract<23:16>(v3692)
  t565 = extract<15:8>(v3692)
  t566 = ((v3697 == 1) ? 0x1 : 0x0)
  t567 = extract<63:56>(v3891)
  t568 = extract<55:48>(v3891)
  t569 = extract<47:40>(v3891)
  t570 = extract<39:32>(v3891)
  t571 = extract<31:24>(v3891)
  t572 = extract<23:16>(v3891)
  t573 = extract<15:8>(v3891)
  t574 = ((v3896 == 1) ? 0x1 : 0x0)
  t575 = extract<63:56>(v3078)
  t576 = extract<55:48>(v3078)
  t577 = extract<47:40>(v3078)
  t578 = extract<39:32>(v3078)
  t579 = extract<31:24>(v3078)
  t580 = extract<23:16>(v3078)
  t581 = extract<15:8>(v3078)
  t582 = extract<63:56>(v3803)
  t583 = extract<55:48>(v3803)
  t584 = extract<47:40>(v3803)
  t585 = extract<39:32>(v3803)
  t586 = extract<31:24>(v3803)
  t587 = extract<23:16>(v3803)
  t588 = extract<15:8>(v3803)
  t589 = extract<63:56>(v3997)
  t590 = extract<55:48>(v3997)
  t591 = extract<47:40>(v3997)
  t592 = extract<39:32>(v3997)
  t593 = extract<31:24>(v3997)
  t594 = extract<23:16>(v3997)
  t595 = extract<15:8>(v3997)
  t596 = ((v4002 == 1) ? 0x1 : 0x0)
  t597 = extract<63:56>(v4081)
  t598 = extract<55:48>(v4081)
  t599 = extract<47:40>(v4081)
  t600 = extract<39:32>(v4081)
  t601 = extract<31:24>(v4081)
  t602 = extract<23:16>(v4081)
  t603 = extract<15:8>(v4081)
  t604 = ((v4086 == 1) ? 0x1 : 0x0)
  t605 = ((((v4002 == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) & ((v4086 == 1) ? 0x1 : 0x0))
  t606 = zext<?>(v4223)
  t607 = (v4224 & 0x1)
  t608 = extract<63:56>(v4228)
  t609 = extract<55:48>(v4228)
  t610 = extract<47:40>(v4228)
  t611 = extract<39:32>(v4228)
  t612 = extract<31:24>(v4227)
  t613 = extract<23:16>(v4227)
  t614 = extract<15:8>(v4227)
  t615 = extract<63:56>(v4536)
  t616 = extract<55:48>(v4536)
  t617 = extract<47:40>(v4536)
  t618 = extract<39:32>(v4536)
  t619 = extract<31:24>(v4536)
  t620 = extract<23:16>(v4536)
  t621 = extract<15:8>(v4536)
  t622 = extract<63:56>(v4619)
  t623 = extract<55:48>(v4619)
  t624 = extract<47:40>(v4619)
  t625 = extract<39:32>(v4619)
  t626 = extract<31:24>(v4619)
  t627 = extract<23:16>(v4619)
  t628 = extract<15:8>(v4619)
  t629 = (((v4644 == 0) ? 0x1 : 0x0) & 0xfe)
  t630 = zext<?>(v4662)
  t631 = extract<63:56>(v4666)
  t632 = extract<55:48>(v4666)
  t633 = extract<47:40>(v4666)
  t634 = extract<39:32>(v4666)
  t635 = extract<31:24>(v4666)
  t636 = extract<23:16>(v4666)
  t637 = extract<15:8>(v4666)
  t638 = extract<63:56>(v4708)
  t639 = extract<55:48>(v4708)
  t640 = extract<47:40>(v4708)
  t641 = extract<39:32>(v4708)
  t642 = extract<31:24>(v4708)
  t643 = extract<23:16>(v4708)
  t644 = extract<15:8>(v4708)
  t645 = extract<63:56>(v4736)
  t646 = extract<55:48>(v4736)
  t647 = extract<47:40>(v4736)
  t648 = extract<39:32>(v4736)
  t649 = extract<31:24>(v4736)
  t650 = extract<23:16>(v4736)
  t651 = extract<15:8>(v4736)
  t652 = extract<63:56>(v4749)
  t653 = extract<55:48>(v4749)
  t654 = extract<47:40>(v4749)
  t655 = extract<39:32>(v4749)
  t656 = extract<31:24>(v4749)
  t657 = extract<23:16>(v4749)
  t658 = extract<15:8>(v4749)
  t659 = extract<63:56>(v4762)
  t660 = extract<55:48>(v4762)
  t661 = extract<47:40>(v4762)
  t662 = extract<39:32>(v4762)
  t663 = extract<31:24>(v4762)
  t664 = extract<23:16>(v4762)
  t665 = extract<15:8>(v4762)
  t666 = extract<63:56>(v4777)
  t667 = extract<55:48>(v4777)
  t668 = extract<47:40>(v4777)
  t669 = extract<39:32>(v4777)
  t670 = extract<31:24>(v4777)
  t671 = extract<23:16>(v4777)
  t672 = extract<15:8>(v4777)
  t673 = extract<63:56>(v4790)
  t674 = extract<55:48>(v4790)
  t675 = extract<47:40>(v4790)
  t676 = extract<39:32>(v4790)
  t677 = extract<31:24>(v4790)
  t678 = extract<23:16>(v4790)
  t679 = extract<15:8>(v4790)
  t680 = extract<63:56>(v4803)
  t681 = extract<55:48>(v4803)
  t682 = extract<47:40>(v4803)
  t683 = extract<39:32>(v4803)
  t684 = extract<31:24>(v4803)
  t685 = extract<23:16>(v4803)
  t686 = extract<15:8>(v4803)
  t687 = extract<63:56>(v4842)
  t688 = extract<55:48>(v4842)
  t689 = extract<47:40>(v4842)
  t690 = extract<39:32>(v4842)
  t691 = extract<31:24>(v4842)
  t692 = extract<23:16>(v4842)
  t693 = extract<15:8>(v4842)
  t694 = extract<63:56>(v5117)
  t695 = extract<55:48>(v5117)
  t696 = extract<47:40>(v5117)
  t697 = extract<39:32>(v5117)
  t698 = extract<31:24>(v5117)
  t699 = extract<23:16>(v5117)
  t700 = extract<15:8>(v5117)
  t701 = extract<63:56>(v5146)
  t702 = extract<55:48>(v5146)
  t703 = extract<47:40>(v5146)
  t704 = extract<39:32>(v5146)
  t705 = extract<31:24>(v5146)
  t706 = extract<23:16>(v5146)
  t707 = extract<15:8>(v5146)
  t708 = extract<63:56>(v5165)
  t709 = extract<55:48>(v5165)
  t710 = extract<47:40>(v5165)
  t711 = extract<39:32>(v5165)
  t712 = extract<31:24>(v5165)
  t713 = extract<23:16>(v5165)
  t714 = extract<15:8>(v5165)
  t715 = extract<63:56>(v5841)
  t716 = extract<55:48>(v5841)
  t717 = extract<47:40>(v5841)
  t718 = extract<39:32>(v5841)
  t719 = extract<31:24>(v5841)
  t720 = extract<23:16>(v5841)
  t721 = extract<15:8>(v5841)
  t722 = ((((v3728 == 1) ? 0x1 : 0x0) & ((v3697 == 1) ? 0x1 : 0x0)) & 0x1)
  t723 = zext<?>(v5945)
  t724 = (v5946 & extract<31:0>(v3681))
  t725 = extract<63:56>(v5950)
  t726 = extract<55:48>(v5950)
  t727 = extract<47:40>(v5950)
  t728 = extract<39:32>(v5950)
  t729 = extract<31:24>(v5949)
  t730 = extract<23:16>(v5949)
  t731 = extract<15:8>(v5949)
  t732 = extract<63:56>(v6267)
  t733 = extract<55:48>(v6267)
  t734 = extract<47:40>(v6267)
  t735 = extract<39:32>(v6267)
  t736 = extract<31:24>(v6267)
  t737 = extract<23:16>(v6267)
  t738 = extract<15:8>(v6267)
  t739 = (0xf & extract<31:0>(v6372))
  t740 = extract<63:56>(v6516)
  t741 = extract<55:48>(v6516)
  t742 = extract<47:40>(v6516)
  t743 = extract<39:32>(v6516)
  t744 = extract<31:24>(v6516)
  t745 = extract<23:16>(v6516)
  t746 = extract<15:8>(v6516)
  t747 = extract<63:56>(v6580)
  t748 = extract<55:48>(v6580)
  t749 = extract<47:40>(v6580)
  t750 = extract<39:32>(v6580)
  t751 = extract<31:24>(v6580)
  t752 = extract<23:16>(v6580)
  t753 = extract<15:8>(v6580)
  t754 = extract<63:56>(v6660)
  t755 = extract<55:48>(v6660)
  t756 = extract<47:40>(v6660)
  t757 = extract<39:32>(v6660)
  t758 = extract<31:24>(v6660)
  t759 = extract<23:16>(v6660)
  t760 = extract<15:8>(v6660)
  t761 = (0x43871b66 | extract<31:0>(v6681))
  t762 = extract<31:0>((v5274 + v6681))
  t763 = (v6691 - v6683)
  t764 = extract<63:56>(v6705)
  t765 = extract<55:48>(v6705)
  t766 = extract<47:40>(v6705)
  t767 = extract<39:32>(v6705)
  t768 = extract<31:24>(v6705)
  t769 = extract<23:16>(v6705)
  t770 = extract<15:8>(v6705)
  t771 = extract<63:56>(v6722)
  t772 = extract<55:48>(v6722)
  t773 = extract<47:40>(v6722)
  t774 = extract<39:32>(v6722)
  t775 = extract<31:24>(v6722)
  t776 = extract<23:16>(v6722)
  t777 = extract<15:8>(v6722)
  t778 = extract<63:56>((v5589 + v6722))
  t779 = extract<55:48>((v5589 + v6722))
  t780 = extract<47:40>((v5589 + v6722))
  t781 = extract<39:32>((v5589 + v6722))
  t782 = extract<31:24>((v5589 + v6722))
  t783 = extract<23:16>((v5589 + v6722))
  t784 = extract<15:8>((v5589 + v6722))
  t785 = (v6691 & 0x3fffff)
  t786 = (v6696 & 0x3fffff)
  t787 = extract<31:0>((v6787 + v6805))
  t788 = (0x17b9a10e | extract<31:0>(v6805))
  t789 = (0x71b66 - v6769)
  t790 = (v6777 - v6769)
  t791 = (v6812 + extract<31:0>(v6838))
  t792 = (v6857 & 0x3fffff)
  t793 = (v6857 - v6815)
  t794 = (v6876 - extract<31:0>(v6855))
  t795 = (0x3fffff & v6885)
  t796 = (0xb485e | extract<31:0>(v6916))
  t797 = (0x39a10e - v6868)
  t798 = (extract<31:0>(v6805) + extract<31:0>(v6838))
  t799 = (v6957 & 0x3fffff)
  t800 = (extract<31:0>(v6980) & extract<31:0>(v6838))
  t801 = (v6982 | extract<31:0>(v6955))
  t802 = (v6894 - v6868)
  t803 = (v6815 + extract<31:0>(v6855))
  t804 = -(v7015)
  t805 = (v7024 & 0x3fffff)
  t806 = (extract<31:0>(v7047) & extract<31:0>(v6855))
  t807 = (v7049 | extract<31:0>(v7013))
  t808 = (v7057 + v6932)
  t809 = (0xb485e + extract<31:0>(v6916))
  t810 = (v7074 + v6990)
  t811 = (v7083 - v7065)
  t812 = extract<63:56>(v7194)
  t813 = extract<55:48>(v7194)
  t814 = extract<47:40>(v7194)
  t815 = extract<39:32>(v7194)
  t816 = extract<31:24>(v7194)
  t817 = extract<23:16>(v7194)
  t818 = extract<15:8>(v7194)
  t819 = extract<63:56>(v7377)
  t820 = extract<55:48>(v7377)
  t821 = extract<47:40>(v7377)
  t822 = extract<39:32>(v7377)
  t823 = extract<31:24>(v7377)
  t824 = extract<23:16>(v7377)
  t825 = extract<15:8>(v7377)
  t826 = (((v7433 == 0) ? 0x1 : 0x0) & 0xfe)
  t827 = zext<?>(v7451)
  t828 = extract<63:56>(v7466)
  t829 = extract<55:48>(v7466)
  t830 = extract<47:40>(v7466)
  t831 = extract<39:32>(v7466)
  t832 = extract<31:24>(v7466)
  t833 = extract<23:16>(v7466)
  t834 = extract<15:8>(v7466)
  t835 = extract<63:56>(v7569)
  t836 = extract<55:48>(v7569)
  t837 = extract<47:40>(v7569)
  t838 = extract<39:32>(v7569)
  t839 = extract<31:24>(v7569)
  t840 = extract<23:16>(v7569)
  t841 = extract<15:8>(v7569)
  t842 = extract<63:56>(v7598)
  t843 = extract<55:48>(v7598)
  t844 = extract<47:40>(v7598)
  t845 = extract<39:32>(v7598)
  t846 = extract<31:24>(v7598)
  t847 = extract<23:16>(v7598)
  t848 = extract<15:8>(v7598)
  t849 = extract<31:0>(v7666)
  t850 = ((((v3896 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4002 == 1) ? 0x1 : 0x0))
  t851 = zext<?>(v7698)
  t852 = (v7699 & 0x1)
  t853 = (v7704 | 0x1)
  t854 = ((((v3668 == 1) ? 0x1 : 0x0) & ((v3697 == 1) ? 0x1 : 0x0)) & 0x1)
  t855 = zext<?>(v7803)
  t856 = (extract<31:0>(v7807) & v7804)
  t857 = (v7809 | v7742)
  t858 = extract<63:56>(v7842)
  t859 = extract<55:48>(v7842)
  t860 = extract<47:40>(v7842)
  t861 = extract<39:32>(v7842)
  t862 = extract<31:24>(v7842)
  t863 = extract<23:16>(v7842)
  t864 = extract<15:8>(v7842)
  t865 = extract<63:56>(v7861)
  t866 = extract<55:48>(v7861)
  t867 = extract<47:40>(v7861)
  t868 = extract<39:32>(v7861)
  t869 = extract<31:24>(v7861)
  t870 = extract<23:16>(v7861)
  t871 = extract<15:8>(v7861)
  t872 = extract<63:56>(v7882)
  t873 = extract<55:48>(v7882)
  t874 = extract<47:40>(v7882)
  t875 = extract<39:32>(v7882)
  t876 = extract<31:24>(v7882)
  t877 = extract<23:16>(v7882)
  t878 = extract<15:8>(v7882)
  t879 = extract<63:56>(v7899)
  t880 = extract<55:48>(v7899)
  t881 = extract<47:40>(v7899)
  t882 = extract<39:32>(v7899)
  t883 = extract<31:24>(v7899)
  t884 = extract<23:16>(v7899)
  t885 = extract<15:8>(v7899)
  t886 = extract<63:56>(v7930)
  t887 = extract<55:48>(v7930)
  t888 = extract<47:40>(v7930)
  t889 = extract<39:32>(v7930)
  t890 = extract<31:24>(v7930)
  t891 = extract<23:16>(v7930)
  t892 = extract<15:8>(v7930)
  t893 = extract<63:56>(v7949)
  t894 = extract<55:48>(v7949)
  t895 = extract<47:40>(v7949)
  t896 = extract<39:32>(v7949)
  t897 = extract<31:24>(v7949)
  t898 = extract<23:16>(v7949)
  t899 = extract<15:8>(v7949)
  t900 = extract<31:0>(v7964)
  t901 = (v7966 & 0x1e256)
  t902 = (v7969 + v7969)
  t903 = extract<31:0>((v7964 + v7986))
  t904 = (v7988 & 0x1fffff)
  t905 = -(v7977)
  t906 = extract<31:0>((v7964 + v8002))
  t907 = (v8010 + 0x11e256)
  t908 = (v8013 & 0x1fffff)
  t909 = (extract<31:0>(v8041) & 0x54ccf)
  t910 = (v7993 - 0x11e256)
  t911 = (v8022 - v7993)
  t912 = extract<31:0>(v8088)
  t913 = (extract<31:0>(v8032) + extract<31:0>(v8071))
  t914 = extract<31:0>((v8094 + v8102))
  t915 = (v8104 - v8048)
  t916 = (v8109 - v8090)
  t917 = (v8104 & 0x1fffff)
  t918 = (v8118 & 0x1fffff)
  t919 = (extract<31:0>(v8168) & 0x1af4ef)
  t920 = (v8143 - 0x12a667)
  t921 = (v8093 & 0x1fffff)
  t922 = extract<31:0>(v8214)
  t923 = (v8216 & extract<31:0>(v8071))
  t924 = (v8219 | extract<31:0>(v8198))
  t925 = (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0)
  t926 = (v8048 + v8090)
  t927 = extract<31:0>(v8260)
  t928 = (v8262 & v8090)
  t929 = (v8151 - v8143)
  t930 = (v8227 + extract<31:0>(v8161))
  t931 = (v8265 | extract<31:0>(v8288))
  t932 = extract<31:0>((v8291 + v8316))
  t933 = (v8318 & 0x1fffff)
  t934 = (v8318 - v8175)
  t935 = (v8331 - v8308)
  t936 = (0x1fffff & v8340)
  t937 = (v8290 & 0x1fffff)
  t938 = (v8323 - 0xd7a77)
  t939 = (v8349 - v8323)
  t940 = extract<63:56>(v8446)
  t941 = extract<55:48>(v8446)
  t942 = extract<47:40>(v8446)
  t943 = extract<39:32>(v8446)
  t944 = extract<31:24>(v8446)
  t945 = extract<23:16>(v8446)
  t946 = extract<15:8>(v8446)
  t947 = extract<63:56>(v8461)
  t948 = extract<55:48>(v8461)
  t949 = extract<47:40>(v8461)
  t950 = extract<39:32>(v8461)
  t951 = extract<31:24>(v8461)
  t952 = extract<23:16>(v8461)
  t953 = extract<15:8>(v8461)
  t954 = extract<63:56>(v8474)
  t955 = extract<55:48>(v8474)
  t956 = extract<47:40>(v8474)
  t957 = extract<39:32>(v8474)
  t958 = extract<31:24>(v8474)
  t959 = extract<23:16>(v8474)
  t960 = extract<15:8>(v8474)
  t961 = extract<63:56>(v8487)
  t962 = extract<55:48>(v8487)
  t963 = extract<47:40>(v8487)
  t964 = extract<39:32>(v8487)
  t965 = extract<31:24>(v8487)
  t966 = extract<23:16>(v8487)
  t967 = extract<15:8>(v8487)
  t968 = extract<63:56>(v8500)
  t969 = extract<55:48>(v8500)
  t970 = extract<47:40>(v8500)
  t971 = extract<39:32>(v8500)
  t972 = extract<31:24>(v8500)
  t973 = extract<23:16>(v8500)
  t974 = extract<15:8>(v8500)
  t975 = extract<63:56>(v8513)
  t976 = extract<55:48>(v8513)
  t977 = extract<47:40>(v8513)
  t978 = extract<39:32>(v8513)
  t979 = extract<31:24>(v8513)
  t980 = extract<23:16>(v8513)
  t981 = extract<15:8>(v8513)
  t982 = extract<63:56>(v8526)
  t983 = extract<55:48>(v8526)
  t984 = extract<47:40>(v8526)
  t985 = extract<39:32>(v8526)
  t986 = extract<31:24>(v8526)
  t987 = extract<23:16>(v8526)
  t988 = extract<15:8>(v8526)
  t989 = extract<63:56>(v8539)
  t990 = extract<55:48>(v8539)
  t991 = extract<47:40>(v8539)
  t992 = extract<39:32>(v8539)
  t993 = extract<31:24>(v8539)
  t994 = extract<23:16>(v8539)
  t995 = extract<15:8>(v8539)
  t996 = extract<63:56>(v8552)
  t997 = extract<55:48>(v8552)
  t998 = extract<47:40>(v8552)
  t999 = extract<39:32>(v8552)
  t1000 = extract<31:24>(v8552)
  t1001 = extract<23:16>(v8552)
  t1002 = extract<15:8>(v8552)
  t1003 = extract<63:56>(v8565)
  t1004 = extract<55:48>(v8565)
  t1005 = extract<47:40>(v8565)
  t1006 = extract<39:32>(v8565)
  t1007 = extract<31:24>(v8565)
  t1008 = extract<23:16>(v8565)
  t1009 = extract<15:8>(v8565)
  t1010 = extract<63:56>(v8580)
  t1011 = extract<55:48>(v8580)
  t1012 = extract<47:40>(v8580)
  t1013 = extract<39:32>(v8580)
  t1014 = extract<31:24>(v8580)
  t1015 = extract<23:16>(v8580)
  t1016 = extract<15:8>(v8580)
  t1017 = (v8308 + v8175)
  t1018 = -(v8607)
  t1019 = (v8616 & 0x1fffff)
  t1020 = (((((v8630 == 1) ? 0x1 : 0x0) & ((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) | (((v8258 == 1) ? 0x1 : 0x0) & v8248))) | (((~(v8436) & ~(v8440)) == 1) ? 0x1 : 0x0)) ^ ((((v8412 == 1) ? 0x1 : 0x0) | (((v8399 == 1) ? 0x1 : 0x0) & (((v8192 == 1) ? 0x1 : 0x0) | (((v8212 == 1) ? 0x1 : 0x0) & ((v8065 == 1) ? 0x1 : 0x0))))) ^ extract<7:0>(v8387)))
  t1021 = zext<?>(v8674)
  t1022 = extract<63:56>(v8755)
  t1023 = extract<55:48>(v8755)
  t1024 = extract<47:40>(v8755)
  t1025 = extract<39:32>(v8755)
  t1026 = extract<31:24>(v8755)
  t1027 = extract<23:16>(v8755)
  t1028 = extract<15:8>(v8755)
  t1029 = extract<63:56>(v8868)
  t1030 = extract<55:48>(v8868)
  t1031 = extract<47:40>(v8868)
  t1032 = extract<39:32>(v8868)
  t1033 = extract<31:24>(v8868)
  t1034 = extract<23:16>(v8868)
  t1035 = extract<15:8>(v8868)
  t1036 = concat(v8568, v8569, v8570, v8571, v8572, v8573, v8574, v8575, v8583, v8584, v8585, v8586, v8587, v8588, v8589, v8590)
  t1037 = extract<63:56>(v9137)
  t1038 = extract<55:48>(v9137)
  t1039 = extract<47:40>(v9137)
  t1040 = extract<39:32>(v9137)
  t1041 = extract<31:24>(v9137)
  t1042 = extract<23:16>(v9137)
  t1043 = extract<15:8>(v9137)
  t1044 = extract<63:56>(v9167)
  t1045 = extract<55:48>(v9167)
  t1046 = extract<47:40>(v9167)
  t1047 = extract<39:32>(v9167)
  t1048 = extract<31:24>(v9167)
  t1049 = extract<23:16>(v9167)
  t1050 = extract<15:8>(v9167)
  t1051 = extract<7:0>(v9323)
  t1052 = (0x2 * extract<7:0>(v9323))
  t1053 = (0x3 * extract<7:0>(v9323))
  t1054 = (0x4 * extract<7:0>(v9323))
  t1055 = (0x5 * extract<7:0>(v9323))
  t1056 = (0x6 * extract<7:0>(v9323))
  t1057 = (0x7 * extract<7:0>(v9323))
  t1058 = (0x8 * extract<7:0>(v9323))
  t1059 = (0x9 * extract<7:0>(v9323))
  t1060 = (0xa * extract<7:0>(v9323))
  t1061 = (0xb * extract<7:0>(v9323))
  t1062 = (0xc * extract<7:0>(v9323))
  t1063 = (0xd * extract<7:0>(v9323))
  t1064 = (0xe * extract<7:0>(v9323))
  t1065 = (0xf * extract<7:0>(v9323))
  t1066 = (0x10 * extract<7:0>(v9323))
  t1067 = (0x11 * extract<7:0>(v9323))
  t1068 = (0x12 * extract<7:0>(v9323))
  t1069 = (0x13 * extract<7:0>(v9323))
  t1070 = (0x14 * extract<7:0>(v9323))
  t1071 = (0x15 * extract<7:0>(v9323))
  t1072 = (0x16 * extract<7:0>(v9323))
  t1073 = (0x17 * extract<7:0>(v9323))
  t1074 = (0x18 * extract<7:0>(v9323))
  t1075 = (0x19 * extract<7:0>(v9323))
  t1076 = (0x1a * extract<7:0>(v9323))
  t1077 = (0x1b * extract<7:0>(v9323))
  t1078 = (0x1c * extract<7:0>(v9323))
  t1079 = (0x1d * extract<7:0>(v9323))
  t1080 = (0x1e * extract<7:0>(v9323))
  t1081 = (0x1f * extract<7:0>(v9323))
  t1082 = (0x20 * extract<7:0>(v9323))
  t1083 = (0x21 * extract<7:0>(v9323))
  t1084 = (0x22 * extract<7:0>(v9323))
  t1085 = (0x23 * extract<7:0>(v9323))
  t1086 = (0x24 * extract<7:0>(v9323))
  t1087 = (0x25 * extract<7:0>(v9323))
  t1088 = (0x26 * extract<7:0>(v9323))
  t1089 = (0x27 * extract<7:0>(v9323))
  t1090 = (0x28 * extract<7:0>(v9323))
  t1091 = (0x29 * extract<7:0>(v9323))
  t1092 = (0x2a * extract<7:0>(v9323))
  t1093 = (0x2b * extract<7:0>(v9323))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141704e6c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d2b788: mov rbp, rsp
    rbp = v2770;

    // 0x140d2b792: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140d2b79a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140d2b7af: mov rsi, rax
    rsi = v2798;

    // 0x140d2b808: imul rdx, rcx
    rdx = v2904;

    // 0x140d2b880: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140d2b88f: mov rdx, rcx
    rdx = v3072;

    // 0x140d2b892: mov r9, rcx
    r9 = v3072;

    // 0x140d2b895: xor rdx, rax
    rdx = t1;

    // 0x140d2b898: imul rdx, rax
    rdx = t2;

    // 0x140d2b89c: mov rcx, rdx
    rcx = v3087;

    // 0x140d2b89f: shr rcx, 0x3c
    rcx = t3;

    // 0x140d2b8a3: mov rsi, rdx
    rsi = v3087;

    // 0x140d2b8a6: shr rsi, 0x20
    rsi = t4;

    // 0x140d2b8aa: shr rsi, cl
    rsi = t5;

    // 0x140d2b8ad: xor rsi, rdx
    rsi = t6;

    // 0x140d2b8b0: imul rsi, rax
    rsi = t7;

    // 0x140d2b8be: mov rdx, r9
    rdx = v3078;

    // 0x140d2b8c1: xor rdx, rax
    rdx = t8;

    // 0x140d2b8c4: imul rdx, rax
    rdx = t9;

    // 0x140d2b8c8: mov rcx, rdx
    rcx = v3138;

    // 0x140d2b8cb: shr rcx, 0x3c
    rcx = t10;

    // 0x140d2b8cf: mov rdi, rdx
    rdi = v3138;

    // 0x140d2b8d2: shr rdi, 0x20
    rdi = t11;

    // 0x140d2b8d6: shr rdi, cl
    rdi = t12;

    // 0x140d2b8d9: xor rdi, rdx
    rdi = t13;

    // 0x140d2b8dc: imul rdi, rax
    rdi = t14;

    // 0x140d2b8e0: xor rdi, rsi
    rdi = t15;

    // 0x140d2b8ed: xor rax, rdi
    rax = t16;

    // 0x140d2b8fa: mov rdi, r9
    rdi = v3078;

    // 0x140d2b8fd: xor rdi, rdx
    rdi = t17;

    // 0x140d2b900: imul rdi, rdx
    rdi = t18;

    // 0x140d2b904: mov rcx, rdi
    rcx = v3205;

    // 0x140d2b907: shr rcx, 0x3c
    rcx = t19;

    // 0x140d2b90b: mov r8, rdi
    r8 = v3205;

    // 0x140d2b90e: shr r8, 0x20
    r8 = t20;

    // 0x140d2b912: shr r8, cl
    r8 = t21;

    // 0x140d2b915: xor r8, rdi
    r8 = t22;

    // 0x140d2b918: imul r8, rdx
    r8 = t23;

    // 0x140d2b91c: xor r8, rsi
    r8 = t24;

    // 0x140d2b92d: xor rcx, r8
    rcx = t25;

    // 0x140d2b932: or rcx, rax
    rcx = t26;

    // 0x140d2b935: sete dl
    rdx = t27;

    // 0x140d2b942: mov rdi, r9
    rdi = v3078;

    // 0x140d2b945: xor rdi, rax
    rdi = t28;

    // 0x140d2b948: imul rdi, rax
    rdi = t29;

    // 0x140d2b94c: mov rcx, rdi
    rcx = v3299;

    // 0x140d2b94f: shr rcx, 0x3c
    rcx = t30;

    // 0x140d2b953: mov r8, rdi
    r8 = v3299;

    // 0x140d2b956: shr r8, 0x20
    r8 = t31;

    // 0x140d2b95a: shr r8, cl
    r8 = t32;

    // 0x140d2b95d: xor r8, rdi
    r8 = t33;

    // 0x140d2b960: imul r8, rax
    r8 = t34;

    // 0x140d2b964: xor r8, rsi
    r8 = t35;

    // 0x140d2b976: sete cl
    rcx = t36;

    // 0x140d2b979: mov rsi, rcx
    rsi = v3363;

    // 0x140d2b97c: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140d2b995: imul rcx, rax
    rcx = t37;

    // 0x140d2b9a3: mov r8, rcx
    r8 = v3382;

    // 0x140d2b9a6: mov r10, rcx
    r10 = v3382;

    // 0x140d2b9a9: xor r8, rdi
    r8 = t38;

    // 0x140d2b9ac: imul r8, rdi
    r8 = t39;

    // 0x140d2b9b0: mov rcx, r8
    rcx = v3399;

    // 0x140d2b9b3: shr rcx, 0x3c
    rcx = t40;

    // 0x140d2b9b7: mov rax, r8
    rax = v3399;

    // 0x140d2b9ba: shr rax, 0x20
    rax = t41;

    // 0x140d2b9be: shr rax, cl
    rax = t42;

    // 0x140d2b9c1: and esi, edx
    rsi = t43;

    // 0x140d2b9c7: xor rax, r8
    rax = t44;

    // 0x140d2b9ca: imul rax, rdi
    rax = t45;

    // 0x140d2b9d8: mov rsi, r10
    rsi = v3390;

    // 0x140d2b9db: xor r10, rdx
    r10 = t46;

    // 0x140d2b9de: imul r10, rdx
    r10 = t47;

    // 0x140d2b9e2: mov rcx, r10
    rcx = v3469;

    // 0x140d2b9e5: shr rcx, 0x3c
    rcx = t48;

    // 0x140d2b9e9: mov rbx, r10
    rbx = v3469;

    // 0x140d2b9ec: shr rbx, 0x20
    rbx = t49;

    // 0x140d2b9f0: shr rbx, cl
    rbx = t50;

    // 0x140d2b9fd: mov r11, rsi
    r11 = v3460;

    // 0x140d2ba04: xor r11, rdi
    r11 = t51;

    // 0x140d2ba07: imul r11, rdi
    r11 = t52;

    // 0x140d2ba0b: mov rcx, r11
    rcx = v3520;

    // 0x140d2ba0e: shr rcx, 0x3c
    rcx = t53;

    // 0x140d2ba12: mov r8, r11
    r8 = v3520;

    // 0x140d2ba15: shr r8, 0x20
    r8 = t54;

    // 0x140d2ba19: shr r8, cl
    r8 = t55;

    // 0x140d2ba1c: xor rbx, r10
    rbx = t56;

    // 0x140d2ba1f: imul rbx, rdx
    rbx = t57;

    // 0x140d2ba23: xor r8, r11
    r8 = t58;

    // 0x140d2ba26: imul r8, rdi
    r8 = t59;

    // 0x140d2ba34: mov rdi, rsi
    rdi = v3460;

    // 0x140d2ba37: xor rdi, rdx
    rdi = t60;

    // 0x140d2ba3a: imul rdi, rdx
    rdi = t61;

    // 0x140d2ba3e: mov rcx, rdi
    rcx = v3582;

    // 0x140d2ba41: shr rcx, 0x3c
    rcx = t62;

    // 0x140d2ba45: mov r10, rdi
    r10 = v3582;

    // 0x140d2ba48: shr r10, 0x20
    r10 = t63;

    // 0x140d2ba4c: shr r10, cl
    r10 = t64;

    // 0x140d2ba4f: xor r10, rdi
    r10 = t65;

    // 0x140d2ba52: imul r10, rdx
    r10 = t66;

    // 0x140d2ba5a: xor rax, rbx
    rax = t67;

    // 0x140d2ba5d: xor r8, rbx
    r8 = t68;

    // 0x140d2ba60: xor r10, rbx
    r10 = t69;

    // 0x140d2ba6f: xor rdx, r10
    rdx = t70;

    // 0x140d2ba76: sete cl
    rcx = t71;

    // 0x140d2ba86: xor rcx, r8
    rcx = t72;

    // 0x140d2ba9d: xor r15, rax
    r15 = t73;

    // 0x140d2baa0: sete cl
    rcx = t74;

    // 0x140d2bab4: mov rdi, r9
    rdi = v3078;

    // 0x140d2bab7: xor rdi, rax
    rdi = t75;

    // 0x140d2baba: imul rdi, rax
    rdi = t76;

    // 0x140d2babe: mov rcx, rdi
    rcx = v3754;

    // 0x140d2bac1: shr rcx, 0x3c
    rcx = t77;

    // 0x140d2bac5: mov rsi, r12
    rsi = v2673;

    // 0x140d2bacf: mov rdx, rdi
    rdx = v3754;

    // 0x140d2bad2: shr rdx, 0x20
    rdx = t78;

    // 0x140d2bad6: shr rdx, cl
    rdx = t79;

    // 0x140d2bad9: xor rdx, rdi
    rdx = t80;

    // 0x140d2badc: imul rdx, rax
    rdx = t81;

    // 0x140d2baea: mov rdi, r9
    rdi = v3078;

    // 0x140d2baed: xor rdi, rax
    rdi = t82;

    // 0x140d2baf0: imul rdi, rax
    rdi = t83;

    // 0x140d2baf4: mov rcx, rdi
    rcx = v3818;

    // 0x140d2baf7: shr rcx, 0x3c
    rcx = t84;

    // 0x140d2bafb: mov r8, rdi
    r8 = v3818;

    // 0x140d2bafe: shr r8, 0x20
    r8 = t85;

    // 0x140d2bb02: shr r8, cl
    r8 = t86;

    // 0x140d2bb05: xor r8, rdi
    r8 = t87;

    // 0x140d2bb08: imul r8, rax
    r8 = t88;

    // 0x140d2bb1c: xor r8, rdx
    r8 = t89;

    // 0x140d2bb29: xor rax, r8
    rax = t90;

    // 0x140d2bb33: sete r12b
    r12 = t91;

    // 0x140d2bb45: mov r8, r9
    r8 = v3078;

    // 0x140d2bb4f: xor r8, rdi
    r8 = t92;

    // 0x140d2bb52: imul r8, rdi
    r8 = t93;

    // 0x140d2bb56: mov rcx, r8
    rcx = v3937;

    // 0x140d2bb59: shr rcx, 0x3c
    rcx = t94;

    // 0x140d2bb5d: mov r11, r8
    r11 = v3937;

    // 0x140d2bb60: shr r11, 0x20
    r11 = t95;

    // 0x140d2bb64: shr r11, cl
    r11 = t96;

    // 0x140d2bb67: xor r11, r8
    r11 = t97;

    // 0x140d2bb6a: imul r11, rdi
    r11 = t98;

    // 0x140d2bb6e: xor r11, rdx
    r11 = t99;

    // 0x140d2bb82: xor rax, r11
    rax = t100;

    // 0x140d2bb8c: sete r10b
    r10 = t101;

    // 0x140d2bb9e: mov r8, r9
    r8 = v3078;

    // 0x140d2bba1: xor r8, rdi
    r8 = t102;

    // 0x140d2bba4: imul r8, rdi
    r8 = t103;

    // 0x140d2bba8: mov rcx, r8
    rcx = v4032;

    // 0x140d2bbab: shr rcx, 0x3c
    rcx = t104;

    // 0x140d2bbaf: mov r11, r8
    r11 = v4032;

    // 0x140d2bbb2: shr r11, 0x20
    r11 = t105;

    // 0x140d2bbb6: shr r11, cl
    r11 = t106;

    // 0x140d2bbb9: xor r11, r8
    r11 = t107;

    // 0x140d2bbbc: imul r11, rdi
    r11 = t108;

    // 0x140d2bbc0: xor r11, rdx
    r11 = t109;

    // 0x140d2bbcd: xor rax, r11
    rax = t110;

    // 0x140d2bbd7: sete bl
    rbx = t111;

    // 0x140d2bbdd: mov r8, qword ptr [rsi + 0xf0]
    r8 = v2406;

    // 0x140d2bbee: mov r11, r8
    r11 = v4105;

    // 0x140d2bbf1: xor r11, r9
    r11 = v4107;

    // 0x140d2bbf8: mov rcx, r11
    rcx = v4118;

    // 0x140d2bbff: mov rsi, r11
    rsi = v4118;

    // 0x140d2bc13: mov rdx, r8
    rdx = v4105;

    // 0x140d2bc16: xor rdx, rdi
    rdx = v4147;

    // 0x140d2bc1d: mov rcx, rdx
    rcx = v4158;

    // 0x140d2bc24: mov rax, rdx
    rax = v4158;

    // 0x140d2bc2b: shr rax, cl
    rax = v4173;

    // 0x140d2bc3c: and r10b, r12b
    r10 = t112;

    // 0x140d2bc3f: and r10b, bl
    r10 = t113;

    // 0x140d2bc42: movzx ecx, r10b
    rcx = t114;

    // 0x140d2bc46: and ecx, r14d
    rcx = t115;

    // 0x140d2bc49: mov r11, rcx
    r11 = v4228;

    // 0x140d2bc53: mov r10, qword ptr [rbp - 0x38]
    r10 = v3059;

    // 0x140d2bc60: mov r9, rsi
    r9 = v4194;

    // 0x140d2bc87: mov rdi, r8
    rdi = v4105;

    // 0x140d2bc8e: mov rdx, r8
    rdx = v4105;

    // 0x140d2bc91: xor rdx, rax
    rdx = v4296;

    // 0x140d2bc98: mov rcx, rdx
    rcx = v4320;

    // 0x140d2bc9f: mov rsi, rdx
    rsi = v4320;

    // 0x140d2bcb3: mov r8, r9
    r8 = v4266;

    // 0x140d2bcdc: mov rdx, rdi
    rdx = v4298;

    // 0x140d2bcdf: xor rdx, rax
    rdx = v4396;

    // 0x140d2bce6: mov rcx, rdx
    rcx = v4407;

    // 0x140d2bced: mov rsi, rdx
    rsi = v4407;

    // 0x140d2bd21: or r15, qword ptr [rbp - 0x48]
    r15 = t116;

    // 0x140d2bd39: or r11, rcx
    r11 = t117;

    // 0x140d2bd68: mov rdx, rcx
    rdx = v4584;

    // 0x140d2bd6b: or rdx, rax
    rdx = v4505;

    // 0x140d2bd72: mov rax, r11
    rax = v4536;

    // 0x140d2bd75: or rax, rdx
    rax = v4617;

    // 0x140d2bd78: mov rdx, rax
    rdx = v4619;

    // 0x140d2bd82: or r15, qword ptr [rbp - 0x20]
    r15 = t118;

    // 0x140d2bd86: setne al
    rax = t119;

    // 0x140d2bd89: or al, r10b
    rax = t119;

    // 0x140d2bd8c: and al, bl
    rax = t120;

    // 0x140d2bd8e: movzx ecx, al
    rcx = t121;

    // 0x140d2bd91: or rcx, rdx
    rcx = t122;

    // 0x140d2bda5: imul rax, rcx
    rax = t123;

    // 0x140d2bdb3: add rcx, rax
    rcx = t124;

    // 0x140d2bdc3: mov rax, qword ptr [rbp - 0x128]
    rax = v2673;

    // 0x140d2bdca: imul rcx, qword ptr [rax + 0x48]
    rcx = t125;

    // 0x140d2bdd6: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140d2bde0: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140d2bdeb: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140d2bdf6: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140d2be04: mov rbx, qword ptr [rax + 0xc0]
    rbx = v2390;

    // 0x140d2be0b: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140d2be19: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x140d2be24: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x140d2be4b: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x140d2be59: mov r9, qword ptr [rax + 0xe8]
    r9 = v2051;

    // 0x140d2be60: mov rax, qword ptr [rbp - 0xc0]
    rax = v2912;

    // 0x140d2be67: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2937;

    // 0x140d2be7c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2864;

    // 0x140d2be83: mov rcx, r15
    rcx = v4889;

    // 0x140d2be96: mov r8, qword ptr [rbp - 0x100]
    r8 = v2838;

    // 0x140d2be9d: imul rdx, r8
    rdx = v4903;

    // 0x140d2bea1: mov r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x140d2bef1: mov rcx, r15
    rcx = v4889;

    // 0x140d2bf04: imul rdx, r8
    rdx = v5010;

    // 0x140d2bf5c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x140d2bf66: imul rdx, qword ptr [rbp - 0x80]
    rdx = t126;

    // 0x140d2bf76: sub rax, rdx
    rax = t127;

    // 0x140d2bf83: add rcx, rax
    rcx = t128;

    // 0x140d2bf8d: add r9, rcx
    r9 = t129;

    // 0x140d2bfb1: mov r14, r13
    r14 = v2794;

    // 0x140d2bfc5: mov rcx, rdx
    rcx = v5211;

    // 0x140d2bfd8: mov r11, qword ptr [rbp - 0x118]
    r11 = v3040;

    // 0x140d2bfe9: imul rsi, r10
    rsi = v5231;

    // 0x140d2bffd: mov r9, qword ptr [rcx + rax]
    r9 = v5068;

    // 0x140d2c01e: imul rsi, r10
    rsi = v5295;

    // 0x140d2c025: mov r13, rbx
    r13 = v4775;

    // 0x140d2c04c: mov rax, r14
    rax = v5203;

    // 0x140d2c05f: imul rdx, r8
    rdx = v5366;

    // 0x140d2c083: imul r10, r11
    r10 = v5405;

    // 0x140d2c087: mov r14, r11
    r14 = v5239;

    // 0x140d2c0a3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3059;

    // 0x140d2c0ab: add rdx, rsi
    rdx = v5453;

    // 0x140d2c0bb: mov r11, r13
    r11 = v5315;

    // 0x140d2c0e7: imul rsi, r8
    rsi = v5512;

    // 0x140d2c0ff: imul r11, r14
    r11 = v5559;

    // 0x140d2c110: mov rcx, qword ptr [r10 + rcx]
    rcx = v5068;

    // 0x140d2c133: mov rdx, r12
    rdx = v4917;

    // 0x140d2c156: mov r15, rax
    r15 = v5354;

    // 0x140d2c194: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3078;

    // 0x140d2c19b: mov r11, r14
    r11 = v5712;

    // 0x140d2c19e: xor r11, r10
    r11 = t130;

    // 0x140d2c1a1: imul r11, r10
    r11 = t131;

    // 0x140d2c1a5: mov rcx, r11
    rcx = v5723;

    // 0x140d2c1a8: shr rcx, 0x3c
    rcx = t132;

    // 0x140d2c1ac: mov rbx, r11
    rbx = v5723;

    // 0x140d2c1af: shr rbx, 0x20
    rbx = t133;

    // 0x140d2c1b3: shr rbx, cl
    rbx = t134;

    // 0x140d2c1c3: xor rbx, r11
    rbx = t135;

    // 0x140d2c1c6: imul rbx, r10
    rbx = t136;

    // 0x140d2c1ca: xor rbx, qword ptr [rbp - 0x30]
    rbx = t137;

    // 0x140d2c1d8: mov r10, qword ptr [rbp - 0x68]
    r10 = v3460;

    // 0x140d2c1dc: xor r10, rsi
    r10 = t138;

    // 0x140d2c1df: imul r10, rsi
    r10 = t139;

    // 0x140d2c1e3: mov rcx, r10
    rcx = v5791;

    // 0x140d2c1e6: shr rcx, 0x3c
    rcx = t140;

    // 0x140d2c1ea: mov rax, r10
    rax = v5791;

    // 0x140d2c1ed: shr rax, 0x20
    rax = t141;

    // 0x140d2c1f1: shr rax, cl
    rax = t142;

    // 0x140d2c1fe: add rcx, rbx
    rcx = t143;

    // 0x140d2c201: xor rax, r10
    rax = t144;

    // 0x140d2c204: imul rax, rsi
    rax = t145;

    // 0x140d2c208: xor rax, qword ptr [rbp - 0x28]
    rax = t146;

    // 0x140d2c213: mov r12, qword ptr [rbp - 0x80]
    r12 = v3429;

    // 0x140d2c217: imul rcx, r12
    rcx = t147;

    // 0x140d2c22b: sub r10, rcx
    r10 = t148;

    // 0x140d2c231: imul r10, rdx
    r10 = v5876;

    // 0x140d2c239: add r10, rcx
    r10 = t149;

    // 0x140d2c23c: mov rcx, rax
    rcx = v5841;

    // 0x140d2c23f: sub rcx, r10
    rcx = t150;

    // 0x140d2c24c: add rsi, rcx
    rsi = t151;

    // 0x140d2c24f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3730;

    // 0x140d2c256: and cl, byte ptr [rbp - 1]
    rcx = t152;

    // 0x140d2c259: and cl, r8b
    rcx = t153;

    // 0x140d2c25c: movzx eax, cl
    rax = t154;

    // 0x140d2c25f: and eax, dword ptr [rbp - 0xc]
    rax = t155;

    // 0x140d2c266: imul rsi, rax
    rsi = t156;

    // 0x140d2c26a: add rsi, r10
    rsi = t157;

    // 0x140d2c277: mov rbx, r14
    rbx = v5712;

    // 0x140d2c27a: xor rbx, r10
    rbx = t158;

    // 0x140d2c27d: imul rbx, r10
    rbx = t159;

    // 0x140d2c281: mov rcx, rbx
    rcx = v5991;

    // 0x140d2c284: shr rcx, 0x3c
    rcx = t160;

    // 0x140d2c288: mov r11, rbx
    r11 = v5991;

    // 0x140d2c28b: shr r11, 0x20
    r11 = t161;

    // 0x140d2c28f: shr r11, cl
    r11 = t162;

    // 0x140d2c292: xor r11, rbx
    r11 = t163;

    // 0x140d2c295: imul r11, r10
    r11 = t164;

    // 0x140d2c299: xor r11, qword ptr [rbp - 0xb8]
    r11 = t165;

    // 0x140d2c2aa: sub r10, rsi
    r10 = t166;

    // 0x140d2c2ad: imul r10, qword ptr [rbp - 0x48]
    r10 = v6040;

    // 0x140d2c2b2: sub r11, rsi
    r11 = t167;

    // 0x140d2c2b5: sub r11, r10
    r11 = t168;

    // 0x140d2c2c2: mov r14, qword ptr [rbp - 0x60]
    r14 = v4105;

    // 0x140d2c2c6: xor r14, rbx
    r14 = v6068;

    // 0x140d2c2cd: mov rcx, r14
    rcx = v6079;

    // 0x140d2c2d4: mov rdi, r14
    rdi = v6079;

    // 0x140d2c2e8: add rcx, r11
    rcx = t169;

    // 0x140d2c300: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t170;

    // 0x140d2c308: lea rax, [r10 + rcx]
    rax = t171;

    // 0x140d2c30c: add rax, rsi
    rax = t172;

    // 0x140d2c30f: sub rdi, rsi
    rdi = t173;

    // 0x140d2c312: sub rdi, r10
    rdi = t174;

    // 0x140d2c315: sub rdi, rcx
    rdi = t175;

    // 0x140d2c322: sub rcx, rax
    rcx = t176;

    // 0x140d2c325: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4584;

    // 0x140d2c330: sub rdi, rcx
    rdi = v6177;

    // 0x140d2c33d: add rsi, rdi
    rsi = t177;

    // 0x140d2c340: add rax, qword ptr [rbp - 0x138]
    rax = t178;

    // 0x140d2c347: add rax, rcx
    rax = v6219;

    // 0x140d2c34a: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4505;

    // 0x140d2c35e: mov r8, r9
    r8 = v5274;

    // 0x140d2c364: add rax, rsi
    rax = v6227;

    // 0x140d2c378: mov rsi, rcx
    rsi = v6286;

    // 0x140d2c37b: mov rax, qword ptr [rbp - 0x148]
    rax = v4937;

    // 0x140d2c388: imul r8, rdx
    r8 = v6300;

    // 0x140d2c399: mov r10, qword ptr [rbp - 0x90]
    r10 = v4736;

    // 0x140d2c3a0: imul rdi, r10
    rdi = t179;

    // 0x140d2c3a4: sub r10, rax
    r10 = t180;

    // 0x140d2c3a7: add r10, rcx
    r10 = t181;

    // 0x140d2c3c0: mov r14, qword ptr [rbp - 0x58]
    r14 = v4790;

    // 0x140d2c3c4: and ecx, r14d
    rcx = t182;

    // 0x140d2c3c7: add rcx, rsi
    rcx = t183;

    // 0x140d2c3ca: add rdi, rsi
    rdi = t184;

    // 0x140d2c3cd: sub rcx, r8
    rcx = t185;

    // 0x140d2c3d0: sub rdi, r8
    rdi = t186;

    // 0x140d2c3da: mov rax, qword ptr [rbp - 0x28]
    rax = v5950;

    // 0x140d2c3de: mov rsi, rax
    rsi = v6422;

    // 0x140d2c3e1: imul rsi, r10
    rsi = t187;

    // 0x140d2c3e5: sub rcx, rsi
    rcx = t188;

    // 0x140d2c3e8: sub r10, rsi
    r10 = t189;

    // 0x140d2c3eb: sub rdi, rsi
    rdi = t190;

    // 0x140d2c3ee: add r8, rsi
    r8 = t191;

    // 0x140d2c3f1: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4536;

    // 0x140d2c3f8: imul rcx, rsi
    rcx = t192;

    // 0x140d2c3fc: sub r10, rcx
    r10 = t193;

    // 0x140d2c3ff: sub rdi, rcx
    rdi = t194;

    // 0x140d2c402: add r8, rcx
    r8 = t195;

    // 0x140d2c409: sub rdi, r10
    rdi = v6476;

    // 0x140d2c40c: add r8, r10
    r8 = v6484;

    // 0x140d2c413: add r8, rdi
    r8 = v6504;

    // 0x140d2c41d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4749;

    // 0x140d2c424: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4803;

    // 0x140d2c428: sub r8, rdx
    r8 = t196;

    // 0x140d2c435: or rdi, rax
    rdi = v6422;

    // 0x140d2c441: shr r14, cl
    r14 = t197;

    // 0x140d2c44b: imul rdi, r8
    rdi = t198;

    // 0x140d2c44f: mov rcx, r14
    rcx = v6580;

    // 0x140d2c452: sub rcx, rdx
    rcx = t199;

    // 0x140d2c455: sub rcx, rdi
    rcx = t200;

    // 0x140d2c458: sub r8, rdi
    r8 = t201;

    // 0x140d2c45b: add rdi, rdx
    rdi = t202;

    // 0x140d2c45e: imul rcx, rsi
    rcx = t203;

    // 0x140d2c462: add rdi, rcx
    rdi = t204;

    // 0x140d2c465: sub r8, rcx
    r8 = t205;

    // 0x140d2c46d: add r8, rdi
    r8 = v6640;

    // 0x140d2c47a: mov rax, qword ptr [rbp - 0x158]
    rax = v4777;

    // 0x140d2c481: or edi, eax
    rdi = t206;

    // 0x140d2c483: lea ecx, [r9 + rax]
    rcx = t207;

    // 0x140d2c487: mov r15d, ecx
    r15 = t207;

    // 0x140d2c48a: sub ecx, edi
    rcx = t208;

    // 0x140d2c48c: imul r13, r12
    r13 = t209;

    // 0x140d2c49e: sub rdi, r13
    rdi = t210;

    // 0x140d2c4b7: and r15d, ebx
    r15 = t211;

    // 0x140d2c4ba: and ecx, ebx
    rcx = t212;

    // 0x140d2c4bc: mov rdi, r9
    rdi = v5274;

    // 0x140d2c4c9: mov r10, rax
    r10 = v6681;

    // 0x140d2c4cc: shr r10, 0x16
    r10 = t213;

    // 0x140d2c4d0: lea r12d, [rdi + r10]
    r12 = t214;

    // 0x140d2c4d4: or edi, r10d
    rdi = t215;

    // 0x140d2c4dd: seta r11b
    r11 = t216;

    // 0x140d2c4e7: seta r8b
    r8 = t217;

    // 0x140d2c4eb: add r12d, r11d
    r12 = t218;

    // 0x140d2c4ee: mov r15d, r12d
    r15 = t218;

    // 0x140d2c4f1: and r15d, ebx
    r15 = t219;

    // 0x140d2c4f4: sub r12d, edi
    r12 = t220;

    // 0x140d2c4f7: sub r12d, r8d
    r12 = t221;

    // 0x140d2c4fa: and ebx, r12d
    rbx = t222;

    // 0x140d2c4fd: shl r12, 0x16
    r12 = t223;

    // 0x140d2c501: or rcx, r12
    rcx = t224;

    // 0x140d2c504: shr rax, 0x2c
    rax = t225;

    // 0x140d2c50f: or r12d, eax
    r12 = t226;

    // 0x140d2c518: seta r13b
    r13 = t227;

    // 0x140d2c51c: add r10d, r11d
    r10 = t228;

    // 0x140d2c529: sete r14b
    r14 = t229;

    // 0x140d2c52d: and r14d, r11d
    r14 = t230;

    // 0x140d2c530: or r14d, r13d
    r14 = t231;

    // 0x140d2c539: seta r10b
    r10 = t232;

    // 0x140d2c53d: add edi, r8d
    rdi = t233;

    // 0x140d2c540: neg edi
    rdi = t234;

    // 0x140d2c54a: sete bl
    rbx = t235;

    // 0x140d2c54d: and ebx, r8d
    rbx = t236;

    // 0x140d2c550: or ebx, r10d
    rbx = t237;

    // 0x140d2c553: add ebx, r12d
    rbx = t238;

    // 0x140d2c556: add r9d, eax
    r9 = t239;

    // 0x140d2c559: add r9d, r14d
    r9 = t240;

    // 0x140d2c55c: sub r9d, ebx
    r9 = t241;

    // 0x140d2c569: and rdi, rcx
    rdi = t242;

    // 0x140d2c56c: add rdi, qword ptr [rbp - 0x160]
    rdi = t243;

    // 0x140d2c573: shl r9, 0x2c
    r9 = t244;

    // 0x140d2c577: add rdi, r9
    rdi = t245;

    // 0x140d2c57a: mov r14, qword ptr [rbp - 0x50]
    r14 = v5884;

    // 0x140d2c57e: imul rdi, r14
    rdi = v7125;

    // 0x140d2c582: mov rax, qword ptr [rbp - 0xc8]
    rax = v4619;

    // 0x140d2c589: mov r15, qword ptr [rbp - 0x28]
    r15 = v5950;

    // 0x140d2c58d: or rax, r15
    rax = t246;

    // 0x140d2c590: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5165;

    // 0x140d2c597: sub rcx, rdi
    rcx = t247;

    // 0x140d2c59a: imul rcx, rax
    rcx = t248;

    // 0x140d2c59e: mov rax, qword ptr [rbp - 0x88]
    rax = v5686;

    // 0x140d2c5a5: add rax, qword ptr [rbp - 0x170]
    rax = t249;

    // 0x140d2c5ac: add rax, rdi
    rax = t250;

    // 0x140d2c5af: mov rdx, rax
    rdx = v7174;

    // 0x140d2c5bc: add rax, rdx
    rax = t251;

    // 0x140d2c5bf: add rax, rcx
    rax = t252;

    // 0x140d2c5e8: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4775;

    // 0x140d2c607: imul rcx, qword ptr [rbp - 0x80]
    rcx = t253;

    // 0x140d2c60c: mov rax, qword ptr [rbp - 0x48]
    rax = v4523;

    // 0x140d2c610: or rax, r14
    rax = v7259;

    // 0x140d2c613: or rax, qword ptr [rbp - 0xf0]
    rax = t254;

    // 0x140d2c61a: or rax, r15
    rax = t255;

    // 0x140d2c61d: mov rdi, rax
    rdi = v7275;

    // 0x140d2c620: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4584;

    // 0x140d2c627: or rdi, r11
    rdi = v7282;

    // 0x140d2c62a: mov r10, qword ptr [rbp - 0x60]
    r10 = v4105;

    // 0x140d2c62e: lea r8, [rdx + r10]
    r8 = v7247;

    // 0x140d2c632: sub r8, rcx
    r8 = t256;

    // 0x140d2c635: imul r8, rdi
    r8 = t257;

    // 0x140d2c647: add rdi, rdx
    rdi = v7247;

    // 0x140d2c658: sub rdi, rcx
    rdi = t258;

    // 0x140d2c65b: add rcx, rdx
    rcx = t259;

    // 0x140d2c65e: sub rdi, r8
    rdi = t260;

    // 0x140d2c661: add rcx, r8
    rcx = t261;

    // 0x140d2c66e: add rdx, rcx
    rdx = t262;

    // 0x140d2c671: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4505;

    // 0x140d2c67c: add rdx, rdi
    rdx = v7363;

    // 0x140d2c683: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4081;

    // 0x140d2c68a: or rcx, qword ptr [rbp - 0x1a0]
    rcx = t263;

    // 0x140d2c691: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4790;

    // 0x140d2c695: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6580;

    // 0x140d2c69c: sub rdi, rsi
    rdi = t264;

    // 0x140d2c69f: mov dl, byte ptr [rbp - 3]
    rdx = t265;

    // 0x140d2c6a8: or dl, bl
    rdx = t265;

    // 0x140d2c6aa: or rcx, qword ptr [rbp - 0x1a8]
    rcx = t266;

    // 0x140d2c6b1: setne cl
    rcx = t267;

    // 0x140d2c6b4: or cl, bl
    rcx = t267;

    // 0x140d2c6b6: and cl, dl
    rcx = t268;

    // 0x140d2c6b8: movzx ecx, cl
    rcx = t269;

    // 0x140d2c6bb: or rcx, qword ptr [rbp - 0x40]
    rcx = v7453;

    // 0x140d2c6bf: imul rcx, rdi
    rcx = t270;

    // 0x140d2c6c3: add rcx, rsi
    rcx = t271;

    // 0x140d2c6d8: mov r8, qword ptr [rbp - 0x20]
    r8 = v4803;

    // 0x140d2c6dc: imul rsi, r8
    rsi = t272;

    // 0x140d2c6e0: imul rax, r8
    rax = t273;

    // 0x140d2c6ee: mov rcx, rax
    rcx = v7495;

    // 0x140d2c6f1: imul rcx, rdi
    rcx = t274;

    // 0x140d2c6f5: add rcx, rsi
    rcx = t275;

    // 0x140d2c6f8: imul rax, rdx
    rax = t276;

    // 0x140d2c706: imul rdx, r8
    rdx = t277;

    // 0x140d2c70a: imul r8, rdi
    r8 = t278;

    // 0x140d2c70e: add rdx, rax
    rdx = t279;

    // 0x140d2c711: add r8, rax
    r8 = t280;

    // 0x140d2c718: add rcx, rdx
    rcx = v7507;

    // 0x140d2c71b: sub r8, rdx
    r8 = v7537;

    // 0x140d2c722: add r8, rcx
    r8 = v7549;

    // 0x140d2c733: imul rax, qword ptr [rbp - 0x1b8]
    rax = t281;

    // 0x140d2c73b: imul rax, qword ptr [rbp - 0x190]
    rax = t282;

    // 0x140d2c743: add rax, qword ptr [rbp - 0x68]
    rax = t283;

    // 0x140d2c74b: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4829;

    // 0x140d2c763: mov r10, qword ptr [rbp - 0x188]
    r10 = v4816;

    // 0x140d2c77d: mov al, byte ptr [rbp - 6]
    rax = t284;

    // 0x140d2c780: and al, byte ptr [rbp - 5]
    rax = t285;

    // 0x140d2c783: and al, byte ptr [rbp - 7]
    rax = t286;

    // 0x140d2c786: mov edx, eax
    rdx = t287;

    // 0x140d2c788: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5660;

    // 0x140d2c794: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3059;

    // 0x140d2c79a: mov r8, rsi
    r8 = v7689;

    // 0x140d2c79d: movzx edx, dl
    rdx = t288;

    // 0x140d2c7a0: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3040;

    // 0x140d2c7a7: and edx, esi
    rdx = t289;

    // 0x140d2c7ae: mov r8, qword ptr [rbp - 0x100]
    r8 = v2838;

    // 0x140d2c7ba: or edx, eax
    rdx = t290;

    // 0x140d2c7c6: mov rax, rdi
    rax = v7687;

    // 0x140d2c7d7: or esi, edx
    rsi = t290;

    // 0x140d2c7d9: mov eax, dword ptr [rbp - 0xc]
    rax = t291;

    // 0x140d2c7dc: and al, byte ptr [rbp - 1]
    rax = t292;

    // 0x140d2c7df: and al, r8b
    rax = t293;

    // 0x140d2c7e2: movzx edx, al
    rdx = t294;

    // 0x140d2c7e5: mov rax, qword ptr [rbp - 0x130]
    rax = v3730;

    // 0x140d2c7ec: and eax, edx
    rax = t295;

    // 0x140d2c7ee: or eax, esi
    rax = t296;

    // 0x140d2c7f0: imul r10, rax
    r10 = t297;

    // 0x140d2c7f4: mul rcx
    rax = t298;
    rdx = t299;

    // 0x140d2c7f7: add rdx, r10
    rdx = t300;

    // 0x140d2c7fa: add rax, qword ptr [rbp - 0x78]
    rax = t301;

    // 0x140d2c802: adc rdx, qword ptr [rbp - 0x70]
    rdx = t302;

    // 0x140d2c80a: mov rax, qword ptr [rbp - 0x18]
    rax = t303;

    // 0x140d2c80e: imul rax, r14
    rax = v7880;

    // 0x140d2c816: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6705;

    // 0x140d2c81a: add rcx, rax
    rcx = t304;

    // 0x140d2c821: mov rax, qword ptr [rbp - 0xe8]
    rax = v4842;

    // 0x140d2c828: sub rax, rcx
    rax = t305;

    // 0x140d2c835: add rax, rcx
    rax = t306;

    // 0x140d2c83f: imul r15, rax
    r15 = t307;

    // 0x140d2c847: mov r12, qword ptr [rbp - 0x120]
    r12 = v4762;

    // 0x140d2c84e: mov eax, r12d
    rax = t308;

    // 0x140d2c851: and eax, 0x1e256
    rax = t309;

    // 0x140d2c856: add eax, eax
    rax = t310;

    // 0x140d2c85d: lea esi, [r12 + rdx]
    rsi = t311;

    // 0x140d2c867: and esi, r15d
    rsi = t312;

    // 0x140d2c86a: neg eax
    rax = t313;

    // 0x140d2c86c: lea r14d, [r12 + rax]
    r14 = t314;

    // 0x140d2c870: add r14d, 0x11e256
    r14 = t315;

    // 0x140d2c877: and r14d, r15d
    r14 = t316;

    // 0x140d2c87a: mov rcx, r12
    rcx = v7964;

    // 0x140d2c87d: shr rcx, 0x15
    rcx = t317;

    // 0x140d2c881: mov rax, r12
    rax = v7964;

    // 0x140d2c884: shr rax, 0x14
    rax = t318;

    // 0x140d2c888: and eax, 0x54ccf
    rax = t319;

    // 0x140d2c892: setb r13b
    r13 = t320;

    // 0x140d2c89b: seta dl
    rdx = t321;

    // 0x140d2c89e: mov edi, edx
    rdi = t322;

    // 0x140d2c8a0: add ecx, r13d
    rcx = t323;

    // 0x140d2c8a8: lea esi, [rcx + rdx]
    rsi = t324;

    // 0x140d2c8ab: mov ebx, esi
    rbx = t324;

    // 0x140d2c8ad: sub esi, eax
    rsi = t325;

    // 0x140d2c8af: sub esi, edi
    rsi = t326;

    // 0x140d2c8b1: mov r11d, esi
    r11 = t326;

    // 0x140d2c8b4: shl rsi, 0x15
    rsi = t327;

    // 0x140d2c8b8: or r14, rsi
    r14 = t328;

    // 0x140d2c8bb: and ebx, r15d
    rbx = t329;

    // 0x140d2c8be: and r11d, r15d
    r11 = t330;

    // 0x140d2c8c1: mov r8, r12
    r8 = v7964;

    // 0x140d2c8c4: shr r8, 0x2a
    r8 = t331;

    // 0x140d2c8c8: shr r12, 0x29
    r12 = t332;

    // 0x140d2c8cc: and r12d, 0x1af4ef
    r12 = t333;

    // 0x140d2c8d7: setb sil
    rsi = t334;

    // 0x140d2c8e3: sete dl
    rdx = t335;

    // 0x140d2c8e6: mov ecx, edx
    rcx = t336;

    // 0x140d2c8e8: and ecx, r13d
    rcx = t337;

    // 0x140d2c8eb: or ecx, esi
    rcx = t338;

    // 0x140d2c8f0: mov r10d, edi
    r10 = t322;

    // 0x140d2c8f6: add eax, edi
    rax = t339;

    // 0x140d2c8f8: sete r9b
    r9 = t340;

    // 0x140d2c8fc: mov edi, r9d
    rdi = t341;

    // 0x140d2c8ff: and edi, r10d
    rdi = t342;

    // 0x140d2c908: seta r10b
    r10 = t343;

    // 0x140d2c90c: add ecx, r8d
    rcx = t344;

    // 0x140d2c919: and rax, r14
    rax = t345;

    // 0x140d2c91c: or edi, r10d
    rdi = t346;

    // 0x140d2c925: lea r11d, [rcx + r8]
    r11 = t347;

    // 0x140d2c929: mov ebx, r11d
    rbx = t347;

    // 0x140d2c92c: and ebx, r15d
    rbx = t348;

    // 0x140d2c92f: sub r11d, r12d
    r11 = t349;

    // 0x140d2c932: sub r11d, edi
    r11 = t350;

    // 0x140d2c935: and r15d, r11d
    r15 = t351;

    // 0x140d2c938: shl r11, 0x2a
    r11 = t352;

    // 0x140d2c93c: or rax, r11
    rax = t353;

    // 0x140d2c93f: and dl, r13b
    rdx = t354;

    // 0x140d2c942: or sil, dl
    rsi = t355;

    // 0x140d2c945: mov r11, qword ptr [rbp - 0x120]
    r11 = v4762;

    // 0x140d2c94c: shr r11, 0x3f
    r11 = t356;

    // 0x140d2c956: sete dl
    rdx = t357;

    // 0x140d2c959: and dl, sil
    rdx = t358;

    // 0x140d2c95f: setb cl
    rcx = t359;

    // 0x140d2c962: or cl, dl
    rcx = t360;

    // 0x140d2c964: xor cl, r11b
    rcx = t361;

    // 0x140d2c974: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6267;

    // 0x140d2c97b: lea r11, [rdx + rsi - 0xc64f]
    r11 = t362;

    // 0x140d2c983: mov r14, qword ptr [rbp - 0x128]
    r14 = v2673;

    // 0x140d2c98d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6516;

    // 0x140d2c998: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6660;

    // 0x140d2c9a3: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4708;

    // 0x140d2c9ae: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7194;

    // 0x140d2c9bc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7377;

    // 0x140d2c9c7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7466;

    // 0x140d2c9d2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7569;

    // 0x140d2c9dd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7598;

    // 0x140d2c9e8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7861;

    // 0x140d2c9f3: seta bl
    rbx = t363;

    // 0x140d2c9f6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7842;

    // 0x140d2ca01: and r9b, byte ptr [rbp - 0xc]
    r9 = t364;

    // 0x140d2ca05: or r10b, r9b
    r10 = t365;

    // 0x140d2ca08: add edi, r12d
    rdi = t366;

    // 0x140d2ca0b: neg edi
    rdi = t367;

    // 0x140d2ca13: sete sil
    rsi = t368;

    // 0x140d2ca17: and sil, r10b
    rsi = t369;

    // 0x140d2ca1a: btr rax, 0x3f
    rax = t370;

    // 0x140d2ca1f: add rax, qword ptr [rbp - 0xa0]
    rax = t371;

    // 0x140d2ca26: sub rax, qword ptr [rbp - 0x18]
    rax = t372;

    // 0x140d2ca2a: or sil, bl
    rsi = t373;

    // 0x140d2ca2d: xor sil, cl
    rsi = t374;

    // 0x140d2ca30: movzx ecx, sil
    rcx = t375;

    // 0x140d2ca34: shl rcx, 0x3f
    rcx = t376;

    // 0x140d2ca38: add rax, rcx
    rax = t377;

    // 0x140d2ca3b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7949;

    // 0x140d2ca3f: sub rax, rsi
    rax = t378;

    // 0x140d2ca42: imul rax, qword ptr [rbp - 0x110]
    rax = t379;

    // 0x140d2ca4a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7930;

    // 0x140d2ca51: sub rcx, rsi
    rcx = t380;

    // 0x140d2ca54: sub rcx, rax
    rcx = t381;

    // 0x140d2ca5c: add rsi, qword ptr [rbp - 0x30]
    rsi = t382;

    // 0x140d2ca60: add rsi, rax
    rsi = t383;

    // 0x140d2ca6d: add rax, rsi
    rax = t384;

    // 0x140d2ca70: add rax, rcx
    rax = v8747;

    // 0x140d2ca84: add rax, qword ptr [rbp - 0xb0]
    rax = t385;

    // 0x140d2ca8b: mov r8, qword ptr [rbp - 0x28]
    r8 = v5950;

    // 0x140d2ca8f: imul rax, r8
    rax = t386;

    // 0x140d2ca9d: sub rcx, rax
    rcx = t387;

    // 0x140d2caa0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4584;

    // 0x140d2caab: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6129;

    // 0x140d2cab2: sub rsi, rax
    rsi = t388;

    // 0x140d2cab5: sub rsi, rcx
    rsi = v8808;

    // 0x140d2cab8: mov rdi, rsi
    rdi = v8816;

    // 0x140d2cac5: add rsi, rdi
    rsi = t389;

    // 0x140d2cac8: add rax, qword ptr [rbp - 0x138]
    rax = t390;

    // 0x140d2cacf: add rax, rcx
    rax = v8836;

    // 0x140d2cadc: add rcx, rax
    rcx = t391;

    // 0x140d2cadf: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4505;

    // 0x140d2caea: add rcx, rsi
    rcx = v8854;

    // 0x140d2cafe: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3429;

    // 0x140d2cb02: imul rax, rcx
    rax = t392;

    // 0x140d2cb10: imul rsi, rcx
    rsi = t393;

    // 0x140d2cb1e: add rcx, rsi
    rcx = t394;

    // 0x140d2cb21: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8903;

    // 0x140d2cb26: sub rsi, rcx
    rsi = t395;

    // 0x140d2cb29: lea rdi, [rsi + rdx]
    rdi = t396;

    // 0x140d2cb2d: imul rdi, r8
    rdi = t397;

    // 0x140d2cb31: sub rsi, rdi
    rsi = t398;

    // 0x140d2cb3e: add r8, rsi
    r8 = t399;

    // 0x140d2cb41: imul r8, qword ptr [rbp - 0x48]
    r8 = v8939;

    // 0x140d2cb46: sub rsi, r8
    rsi = t400;

    // 0x140d2cb53: add r9, rsi
    r9 = t401;

    // 0x140d2cb56: imul r9, qword ptr [rbp - 0xf0]
    r9 = t402;

    // 0x140d2cb5e: sub rsi, r9
    rsi = t403;

    // 0x140d2cb61: add rdx, rsi
    rdx = t404;

    // 0x140d2cb68: sub rsi, rdx
    rsi = v8973;

    // 0x140d2cb75: add r10, rsi
    r10 = t405;

    // 0x140d2cb7c: add rax, qword ptr [rbp - 0x108]
    rax = t406;

    // 0x140d2cb83: add rax, rcx
    rax = t407;

    // 0x140d2cb86: add rax, rdi
    rax = t408;

    // 0x140d2cb89: add rax, r8
    rax = t409;

    // 0x140d2cb8c: add rax, r9
    rax = t410;

    // 0x140d2cb8f: add rax, rdx
    rax = v9047;

    // 0x140d2cb92: add rax, r10
    rax = v9055;

    // 0x140d2cb9f: add rcx, rax
    rcx = t411;

    // 0x140d2cba2: add rcx, r11
    rcx = t412;

    // 0x140d2cba5: mov r12, r14
    r12 = v8448;

    // 0x140d2cbaf: pop rbp
    rbp = v2057;

    // 0x1403d5179: mov rsp, r12
    rsp = v9089;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8461;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8474;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8487;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8500;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8513;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8526;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8539;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8552;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t413;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8755;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002605e: mov rax, rcx
    rax = v9117;

    // 0x140026061: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14002606b: mov r10, rdx
    r10 = v9174;

    // 0x14002606e: imul r10, r9
    r10 = t414;

    // 0x140026072: mov r11, r10
    r11 = v9234;

    // 0x140026075: shr r11, 0x20
    r11 = t415;

    // 0x140026079: mov rcx, r10
    rcx = v9234;

    // 0x14002607c: shr rcx, 0x3c
    rcx = t416;

    // 0x140026080: shr r11, cl
    r11 = t417;

    // 0x140026083: xor r11, r10
    r11 = t418;

    // 0x140026086: imul r11, r9
    r11 = t419;

    // 0x14002608a: xor r11, rdx
    r11 = t420;

    // 0x14002608d: shl r8, 4
    r8 = t421;

    // 0x140026091: or r8, rax
    r8 = t422;

    // 0x140026094: mov bl, byte ptr [r8 + 8]
    rbx = t423;

    // 0x140026098: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400260ab: imul rax, r11
    rax = t424;

    // 0x1400260b9: xor rcx, rdx
    rcx = t425;

    // 0x1400260bc: xor rcx, rax
    rcx = t426;

    // 0x1400260c9: imul rax, r11
    rax = t427;

    // 0x1400260d4: sub rdx, rax
    rdx = t428;

    // 0x1400260d7: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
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
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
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
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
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
    *(uint8_t*)0x7fff001feecf = t450;
    *(uint8_t*)0x7fff001feece = t451;
    *(uint8_t*)0x7fff001feecd = t452;
    *(uint8_t*)0x7fff001feecc = t453;
    *(uint8_t*)0x7fff001feecb = t454;
    *(uint8_t*)0x7fff001feeca = t455;
    *(uint8_t*)0x7fff001feec9 = t456;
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
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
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
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t471;
    *(uint8_t*)0x7fff001fef3e = t472;
    *(uint8_t*)0x7fff001fef3d = t473;
    *(uint8_t*)0x7fff001fef3c = t474;
    *(uint8_t*)0x7fff001fef3b = t475;
    *(uint8_t*)0x7fff001fef3a = t476;
    *(uint8_t*)0x7fff001fef39 = t477;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t478;
    *(uint8_t*)0x7fff001fef46 = t479;
    *(uint8_t*)0x7fff001fef45 = t480;
    *(uint8_t*)0x7fff001fef44 = t481;
    *(uint8_t*)0x7fff001fef43 = t482;
    *(uint8_t*)0x7fff001fef42 = t483;
    *(uint8_t*)0x7fff001fef41 = t484;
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
    *(uint8_t*)0x7fff001fef67 = t485;
    *(uint8_t*)0x7fff001fef66 = t486;
    *(uint8_t*)0x7fff001fef65 = t487;
    *(uint8_t*)0x7fff001fef64 = t488;
    *(uint8_t*)0x7fff001fef63 = t489;
    *(uint8_t*)0x7fff001fef62 = t490;
    *(uint8_t*)0x7fff001fef61 = t491;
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
    *(uint8_t*)0x7fff001fef97 = t492;
    *(uint8_t*)0x7fff001fef96 = t493;
    *(uint8_t*)0x7fff001fef95 = t494;
    *(uint8_t*)0x7fff001fef94 = t495;
    *(uint8_t*)0x7fff001fef93 = t496;
    *(uint8_t*)0x7fff001fef92 = t497;
    *(uint8_t*)0x7fff001fef91 = t498;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t499;
    *(uint8_t*)0x7fff001fef9e = t500;
    *(uint8_t*)0x7fff001fef9d = t501;
    *(uint8_t*)0x7fff001fef9c = t502;
    *(uint8_t*)0x7fff001fef9b = t503;
    *(uint8_t*)0x7fff001fef9a = t504;
    *(uint8_t*)0x7fff001fef99 = t505;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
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

    // 0x140435ee4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141704e7d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141704e8e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d2b787: push rbp
    *(uint8_t*)0x7fff001fee37 = t485;
    *(uint8_t*)0x7fff001fee36 = t486;
    *(uint8_t*)0x7fff001fee35 = t487;
    *(uint8_t*)0x7fff001fee34 = t488;
    *(uint8_t*)0x7fff001fee33 = t489;
    *(uint8_t*)0x7fff001fee32 = t490;
    *(uint8_t*)0x7fff001fee31 = t491;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d2b7bc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x41d748d6533ccd43;

    // 0x140d2b7bf: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140d2b7cf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x41d748d6533ccd44;

    // 0x140d2b7d5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2838;

    // 0x140d2b7e3: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140d2b7ed: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2864;

    // 0x140d2b7f4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140d2b80c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xac;
    *(uint8_t*)0x7fff001fed76 = 0x5a;
    *(uint8_t*)0x7fff001fed75 = 0xc;
    *(uint8_t*)0x7fff001fed74 = 0x9b;
    *(uint8_t*)0x7fff001fed73 = 0x32;
    *(uint8_t*)0x7fff001fed72 = 0xa6;
    *(uint8_t*)0x7fff001fed71 = 0xed;
    *(uint64_t*)0x7fff001fed70 = v2912;

    // 0x140d2b823: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x140d2b834: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0xdb;
    *(uint8_t*)0x7fff001fec76 = 0x74;
    *(uint8_t*)0x7fff001fec75 = 0x96;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0xb2;
    *(uint8_t*)0x7fff001fec72 = 0x16;
    *(uint8_t*)0x7fff001fec71 = 0x3f;
    *(uint64_t*)0x7fff001fec70 = v2958;

    // 0x140d2b84a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2985;

    // 0x140d2b852: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3004;

    // 0x140d2b863: cmp r13, rax
    *(bytes<0>*)<sym> = 0x13e04cd4cbff4fc8;

    // 0x140d2b876: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef89b64c5f8234d6;

    // 0x140d2b87c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3059;

    // 0x140d2b91f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v3123;

    // 0x140d2b973: cmp r8, rax
    *(bytes<0>*)<sym> = t520;

    // 0x140d2b984: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t521;
    *(uint8_t*)0x7fff001fec7e = t522;
    *(uint8_t*)0x7fff001fec7d = t523;
    *(uint8_t*)0x7fff001fec7c = t524;
    *(uint8_t*)0x7fff001fec7b = t525;
    *(uint8_t*)0x7fff001fec7a = t526;
    *(uint8_t*)0x7fff001fec79 = t527;
    *(uint64_t*)0x7fff001fec78 = v3367;

    // 0x140d2b9c1: and esi, edx
    *(bytes<0>*)<sym> = t528;

    // 0x140d2b9c3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t529;
    *(uint8_t*)0x7fff001fedb6 = t530;
    *(uint8_t*)0x7fff001fedb5 = t531;
    *(uint8_t*)0x7fff001fedb4 = t532;
    *(uint8_t*)0x7fff001fedb3 = t533;
    *(uint8_t*)0x7fff001fedb2 = t534;
    *(uint8_t*)0x7fff001fedb1 = t535;
    *(uint64_t*)0x7fff001fedb0 = v3429;

    // 0x140d2ba00: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t536;
    *(uint8_t*)0x7fff001fedce = t537;
    *(uint8_t*)0x7fff001fedcd = t538;
    *(uint8_t*)0x7fff001fedcc = t539;
    *(uint8_t*)0x7fff001fedcb = t540;
    *(uint8_t*)0x7fff001fedca = t541;
    *(uint8_t*)0x7fff001fedc9 = t542;
    *(uint64_t*)0x7fff001fedc8 = v3460;

    // 0x140d2ba56: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t543;
    *(uint8_t*)0x7fff001fee0e = t544;
    *(uint8_t*)0x7fff001fee0d = t545;
    *(uint8_t*)0x7fff001fee0c = t546;
    *(uint8_t*)0x7fff001fee0b = t547;
    *(uint8_t*)0x7fff001fee0a = t548;
    *(uint8_t*)0x7fff001fee09 = t549;
    *(uint64_t*)0x7fff001fee08 = v3556;

    // 0x140d2ba72: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t550;
    *(uint8_t*)0x7fff001fedee = t551;
    *(uint8_t*)0x7fff001feded = t552;
    *(uint8_t*)0x7fff001fedec = t553;
    *(uint8_t*)0x7fff001fedeb = t554;
    *(uint8_t*)0x7fff001fedea = t555;
    *(uint8_t*)0x7fff001fede9 = t556;
    *(uint64_t*)0x7fff001fede8 = v3663;

    // 0x140d2ba79: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee24 = t557;
    *(uint32_t*)0x7fff001fee24 = t558;

    // 0x140d2ba89: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t559;
    *(uint8_t*)0x7fff001fee16 = t560;
    *(uint8_t*)0x7fff001fee15 = t561;
    *(uint8_t*)0x7fff001fee14 = t562;
    *(uint8_t*)0x7fff001fee13 = t563;
    *(uint8_t*)0x7fff001fee12 = t564;
    *(uint8_t*)0x7fff001fee11 = t565;
    *(uint64_t*)0x7fff001fee10 = v3692;

    // 0x140d2ba8d: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t566;
    *(uint8_t*)0x7fff001fee2f = t566;

    // 0x140d2baa3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3730;

    // 0x140d2bac8: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x140d2bb0f: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3040;

    // 0x140d2bb2c: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t567;
    *(uint8_t*)0x7fff001fec8e = t568;
    *(uint8_t*)0x7fff001fec8d = t569;
    *(uint8_t*)0x7fff001fec8c = t570;
    *(uint8_t*)0x7fff001fec8b = t571;
    *(uint8_t*)0x7fff001fec8a = t572;
    *(uint8_t*)0x7fff001fec89 = t573;
    *(uint64_t*)0x7fff001fec88 = v3891;

    // 0x140d2bb37: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = t574;
    *(uint8_t*)0x7fff001fee2a = t574;

    // 0x140d2bb48: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t575;
    *(uint8_t*)0x7fff001fed8e = t576;
    *(uint8_t*)0x7fff001fed8d = t577;
    *(uint8_t*)0x7fff001fed8c = t578;
    *(uint8_t*)0x7fff001fed8b = t579;
    *(uint8_t*)0x7fff001fed8a = t580;
    *(uint8_t*)0x7fff001fed89 = t581;
    *(uint64_t*)0x7fff001fed88 = v3078;

    // 0x140d2bb71: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t582;
    *(uint8_t*)0x7fff001fed7e = t583;
    *(uint8_t*)0x7fff001fed7d = t584;
    *(uint8_t*)0x7fff001fed7c = t585;
    *(uint8_t*)0x7fff001fed7b = t586;
    *(uint8_t*)0x7fff001fed7a = t587;
    *(uint8_t*)0x7fff001fed79 = t588;
    *(uint64_t*)0x7fff001fed78 = v3803;

    // 0x140d2bb85: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t589;
    *(uint8_t*)0x7fff001fec96 = t590;
    *(uint8_t*)0x7fff001fec95 = t591;
    *(uint8_t*)0x7fff001fec94 = t592;
    *(uint8_t*)0x7fff001fec93 = t593;
    *(uint8_t*)0x7fff001fec92 = t594;
    *(uint8_t*)0x7fff001fec91 = t595;
    *(uint64_t*)0x7fff001fec90 = v3997;

    // 0x140d2bb90: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = t596;
    *(uint8_t*)0x7fff001fee29 = t596;

    // 0x140d2bbd0: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t597;
    *(uint8_t*)0x7fff001fec9e = t598;
    *(uint8_t*)0x7fff001fec9d = t599;
    *(uint8_t*)0x7fff001fec9c = t600;
    *(uint8_t*)0x7fff001fec9b = t601;
    *(uint8_t*)0x7fff001fec9a = t602;
    *(uint8_t*)0x7fff001fec99 = t603;
    *(uint64_t*)0x7fff001fec98 = v4081;

    // 0x140d2bbda: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t604;
    *(uint8_t*)0x7fff001fee2b = t604;

    // 0x140d2bc42: movzx ecx, r10b
    *(bytes<0>*)<sym> = t605;
    *(bytes<0>*)<sym> = t606;

    // 0x140d2bc46: and ecx, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x140d2bc4c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t608;
    *(uint8_t*)0x7fff001fed46 = t609;
    *(uint8_t*)0x7fff001fed45 = t610;
    *(uint8_t*)0x7fff001fed44 = t611;
    *(uint8_t*)0x7fff001fed43 = t612;
    *(uint8_t*)0x7fff001fed42 = t613;
    *(uint8_t*)0x7fff001fed41 = t614;
    *(uint64_t*)0x7fff001fed40 = v4228;

    // 0x140d2bc6f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe06d9d5dccce12ba;

    // 0x140d2bc77: mov dword ptr [rbp - 0xf8], edx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140d2bc8a: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4105;

    // 0x140d2bcb6: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4266;

    // 0x140d2bcc7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xba5a2a53cfe50d2b;

    // 0x140d2bcce: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140d2bd15: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xddebf970046e230c;

    // 0x140d2bd1b: mov dword ptr [rbp - 0xf4], edx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x140d2bd2a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4505;

    // 0x140d2bd35: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4523;

    // 0x140d2bd3c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t615;
    *(uint8_t*)0x7fff001fed26 = t616;
    *(uint8_t*)0x7fff001fed25 = t617;
    *(uint8_t*)0x7fff001fed24 = t618;
    *(uint8_t*)0x7fff001fed23 = t619;
    *(uint8_t*)0x7fff001fed22 = t620;
    *(uint8_t*)0x7fff001fed21 = t621;
    *(uint64_t*)0x7fff001fed20 = v4536;

    // 0x140d2bd49: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0xfe;

    // 0x140d2bd61: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4584;

    // 0x140d2bd6e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4599;

    // 0x140d2bd7b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t622;
    *(uint8_t*)0x7fff001fed6e = t623;
    *(uint8_t*)0x7fff001fed6d = t624;
    *(uint8_t*)0x7fff001fed6c = t625;
    *(uint8_t*)0x7fff001fed6b = t626;
    *(uint8_t*)0x7fff001fed6a = t627;
    *(uint8_t*)0x7fff001fed69 = t628;
    *(uint64_t*)0x7fff001fed68 = v4619;

    // 0x140d2bd8e: movzx ecx, al
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x140d2bd94: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t631;
    *(uint8_t*)0x7fff001feca6 = t632;
    *(uint8_t*)0x7fff001feca5 = t633;
    *(uint8_t*)0x7fff001feca4 = t634;
    *(uint8_t*)0x7fff001feca3 = t635;
    *(uint8_t*)0x7fff001feca2 = t636;
    *(uint8_t*)0x7fff001feca1 = t637;
    *(uint64_t*)0x7fff001feca0 = v4666;

    // 0x140d2bdcf: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t638;
    *(uint8_t*)0x7fff001fec86 = t639;
    *(uint8_t*)0x7fff001fec85 = t640;
    *(uint8_t*)0x7fff001fec84 = t641;
    *(uint8_t*)0x7fff001fec83 = t642;
    *(uint8_t*)0x7fff001fec82 = t643;
    *(uint8_t*)0x7fff001fec81 = t644;
    *(uint64_t*)0x7fff001fec80 = v4708;

    // 0x140d2bdd9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x5e;
    *(uint8_t*)0x7fff001fecfe = 0x1;
    *(uint8_t*)0x7fff001fecfd = 0xb;
    *(uint8_t*)0x7fff001fecfc = 0x9c;
    *(uint8_t*)0x7fff001fecfb = 0x92;
    *(uint8_t*)0x7fff001fecfa = 0x78;
    *(uint8_t*)0x7fff001fecf9 = 0x9c;
    *(uint64_t*)0x7fff001fecf8 = v4723;

    // 0x140d2bde4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t645;
    *(uint8_t*)0x7fff001feda6 = t646;
    *(uint8_t*)0x7fff001feda5 = t647;
    *(uint8_t*)0x7fff001feda4 = t648;
    *(uint8_t*)0x7fff001feda3 = t649;
    *(uint8_t*)0x7fff001feda2 = t650;
    *(uint8_t*)0x7fff001feda1 = t651;
    *(uint64_t*)0x7fff001feda0 = v4736;

    // 0x140d2bdef: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t652;
    *(uint8_t*)0x7fff001fed56 = t653;
    *(uint8_t*)0x7fff001fed55 = t654;
    *(uint8_t*)0x7fff001fed54 = t655;
    *(uint8_t*)0x7fff001fed53 = t656;
    *(uint8_t*)0x7fff001fed52 = t657;
    *(uint8_t*)0x7fff001fed51 = t658;
    *(uint64_t*)0x7fff001fed50 = v4749;

    // 0x140d2bdfd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t659;
    *(uint8_t*)0x7fff001fed16 = t660;
    *(uint8_t*)0x7fff001fed15 = t661;
    *(uint8_t*)0x7fff001fed14 = t662;
    *(uint8_t*)0x7fff001fed13 = t663;
    *(uint8_t*)0x7fff001fed12 = t664;
    *(uint8_t*)0x7fff001fed11 = t665;
    *(uint64_t*)0x7fff001fed10 = v4762;

    // 0x140d2be12: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t666;
    *(uint8_t*)0x7fff001fecde = t667;
    *(uint8_t*)0x7fff001fecdd = t668;
    *(uint8_t*)0x7fff001fecdc = t669;
    *(uint8_t*)0x7fff001fecdb = t670;
    *(uint8_t*)0x7fff001fecda = t671;
    *(uint8_t*)0x7fff001fecd9 = t672;
    *(uint64_t*)0x7fff001fecd8 = v4777;

    // 0x140d2be20: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t673;
    *(uint8_t*)0x7fff001fedde = t674;
    *(uint8_t*)0x7fff001feddd = t675;
    *(uint8_t*)0x7fff001feddc = t676;
    *(uint8_t*)0x7fff001feddb = t677;
    *(uint8_t*)0x7fff001fedda = t678;
    *(uint8_t*)0x7fff001fedd9 = t679;
    *(uint64_t*)0x7fff001fedd8 = v4790;

    // 0x140d2be2b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t680;
    *(uint8_t*)0x7fff001fee16 = t681;
    *(uint8_t*)0x7fff001fee15 = t682;
    *(uint8_t*)0x7fff001fee14 = t683;
    *(uint8_t*)0x7fff001fee13 = t684;
    *(uint8_t*)0x7fff001fee12 = t685;
    *(uint8_t*)0x7fff001fee11 = t686;
    *(uint64_t*)0x7fff001fee10 = v4803;

    // 0x140d2be36: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4816;

    // 0x140d2be44: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4829;

    // 0x140d2be52: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t687;
    *(uint8_t*)0x7fff001fed4e = t688;
    *(uint8_t*)0x7fff001fed4d = t689;
    *(uint8_t*)0x7fff001fed4c = t690;
    *(uint8_t*)0x7fff001fed4b = t691;
    *(uint8_t*)0x7fff001fed4a = t692;
    *(uint8_t*)0x7fff001fed49 = t693;
    *(uint64_t*)0x7fff001fed48 = v4842;

    // 0x140d2be6b: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x53a61466e25731a0;

    // 0x140d2bebb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x58;
    *(uint8_t*)0x7fff001fecee = 0x18;
    *(uint8_t*)0x7fff001feced = 0xda;
    *(uint8_t*)0x7fff001fecec = 0x1b;
    *(uint8_t*)0x7fff001feceb = 0x15;
    *(uint8_t*)0x7fff001fecea = 0x7b;
    *(uint8_t*)0x7fff001fece9 = 0xa9;
    *(uint64_t*)0x7fff001fece8 = v4937;

    // 0x140d2becf: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x53;
    *(uint8_t*)0x7fff001fece6 = 0x76;
    *(uint8_t*)0x7fff001fece5 = 0xc;
    *(uint8_t*)0x7fff001fece4 = 0x9a;
    *(uint8_t*)0x7fff001fece3 = 0xac;
    *(uint8_t*)0x7fff001fece2 = 0xa9;
    *(uint8_t*)0x7fff001fece1 = 0xe;
    *(uint64_t*)0x7fff001fece0 = v4957;

    // 0x140d2bee0: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec60 = v4957;

    // 0x140d2bf1b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x8a;
    *(uint8_t*)0x7fff001fecbe = 0xa1;
    *(uint8_t*)0x7fff001fecbd = 0x6b;
    *(uint8_t*)0x7fff001fecbc = 0x61;
    *(uint8_t*)0x7fff001fecbb = 0xc0;
    *(uint8_t*)0x7fff001fecba = 0xc0;
    *(uint8_t*)0x7fff001fecb9 = 0x29;
    *(uint64_t*)0x7fff001fecb8 = v5040;

    // 0x140d2bf3c: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec67 = 0xb4;
    *(uint8_t*)0x7fff001fec66 = 0x85;
    *(uint8_t*)0x7fff001fec65 = 0xee;
    *(uint8_t*)0x7fff001fec64 = 0x68;
    *(uint64_t*)0x7fff001fec60 = v5068;

    // 0x140d2bf6b: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t694;
    *(uint8_t*)0x7fff001fecc6 = t695;
    *(uint8_t*)0x7fff001fecc5 = t696;
    *(uint8_t*)0x7fff001fecc4 = t697;
    *(uint8_t*)0x7fff001fecc3 = t698;
    *(uint8_t*)0x7fff001fecc2 = t699;
    *(uint8_t*)0x7fff001fecc1 = t700;
    *(uint64_t*)0x7fff001fecc0 = v5117;

    // 0x140d2bf86: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t701;
    *(uint8_t*)0x7fff001fecd6 = t702;
    *(uint8_t*)0x7fff001fecd5 = t703;
    *(uint8_t*)0x7fff001fecd4 = t704;
    *(uint8_t*)0x7fff001fecd3 = t705;
    *(uint8_t*)0x7fff001fecd2 = t706;
    *(uint8_t*)0x7fff001fecd1 = t707;
    *(uint64_t*)0x7fff001fecd0 = v5146;

    // 0x140d2bf90: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t708;
    *(uint8_t*)0x7fff001fecce = t709;
    *(uint8_t*)0x7fff001feccd = t710;
    *(uint8_t*)0x7fff001feccc = t711;
    *(uint8_t*)0x7fff001feccb = t712;
    *(uint8_t*)0x7fff001fecca = t713;
    *(uint8_t*)0x7fff001fecc9 = t714;
    *(uint64_t*)0x7fff001fecc8 = v5165;

    // 0x140d2bfae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x13e04cd4cbff4fc7;

    // 0x140d2c028: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v4775;

    // 0x140d2c114: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5589;

    // 0x140d2c122: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5579;

    // 0x140d2c165: mov dword ptr [rcx + rsi], edx
    *(uint8_t*)0x7fff001fec63 = 0x46;
    *(uint8_t*)0x7fff001fec62 = 0x99;
    *(uint8_t*)0x7fff001fec61 = 0xd6;
    *(uint32_t*)0x7fff001fec60 = 0x4699d6a0;

    // 0x140d2c176: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xca;
    *(uint8_t*)0x7fff001fedae = 0x9;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0x40;
    *(uint8_t*)0x7fff001fedab = 0xa6;
    *(uint8_t*)0x7fff001fedaa = 0x5;
    *(uint8_t*)0x7fff001feda9 = 0x70;
    *(uint64_t*)0x7fff001feda8 = v5686;

    // 0x140d2c20c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t715;
    *(uint8_t*)0x7fff001fed86 = t716;
    *(uint8_t*)0x7fff001fed85 = t717;
    *(uint8_t*)0x7fff001fed84 = t718;
    *(uint8_t*)0x7fff001fed83 = t719;
    *(uint8_t*)0x7fff001fed82 = t720;
    *(uint8_t*)0x7fff001fed81 = t721;
    *(uint64_t*)0x7fff001fed80 = v5841;

    // 0x140d2c235: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5884;

    // 0x140d2c25c: movzx eax, cl
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x140d2c25f: and eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t724;

    // 0x140d2c262: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t725;
    *(uint8_t*)0x7fff001fee0e = t726;
    *(uint8_t*)0x7fff001fee0d = t727;
    *(uint8_t*)0x7fff001fee0c = t728;
    *(uint8_t*)0x7fff001fee0b = t729;
    *(uint8_t*)0x7fff001fee0a = t730;
    *(uint8_t*)0x7fff001fee09 = t731;
    *(uint64_t*)0x7fff001fee08 = v5950;

    // 0x140d2c2f9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x7d;
    *(uint8_t*)0x7fff001fed7c = 0x26;
    *(uint8_t*)0x7fff001fed7b = 0xa3;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0xfe;
    *(uint64_t*)0x7fff001fed78 = v6129;

    // 0x140d2c367: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t732;
    *(uint8_t*)0x7fff001fed8e = t733;
    *(uint8_t*)0x7fff001fed8d = t734;
    *(uint8_t*)0x7fff001fed8c = t735;
    *(uint8_t*)0x7fff001fed8b = t736;
    *(uint8_t*)0x7fff001fed8a = t737;
    *(uint8_t*)0x7fff001fed89 = t738;
    *(uint64_t*)0x7fff001fed88 = v6267;

    // 0x140d2c3ad: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0xd7;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0xa5;
    *(uint8_t*)0x7fff001fecf4 = 0xa;
    *(uint8_t*)0x7fff001fecf3 = 0xb3;
    *(uint8_t*)0x7fff001fecf2 = 0x5;
    *(uint8_t*)0x7fff001fecf1 = 0x85;
    *(uint64_t*)0x7fff001fecf0 = v5660;

    // 0x140d2c3c4: and ecx, r14d
    *(bytes<0>*)<sym> = t739;

    // 0x140d2c416: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t740;
    *(uint8_t*)0x7fff001fed9e = t741;
    *(uint8_t*)0x7fff001fed9d = t742;
    *(uint8_t*)0x7fff001fed9c = t743;
    *(uint8_t*)0x7fff001fed9b = t744;
    *(uint8_t*)0x7fff001fed9a = t745;
    *(uint8_t*)0x7fff001fed99 = t746;
    *(uint64_t*)0x7fff001fed98 = v6516;

    // 0x140d2c444: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t747;
    *(uint8_t*)0x7fff001feda6 = t748;
    *(uint8_t*)0x7fff001feda5 = t749;
    *(uint8_t*)0x7fff001feda4 = t750;
    *(uint8_t*)0x7fff001feda3 = t751;
    *(uint8_t*)0x7fff001feda2 = t752;
    *(uint8_t*)0x7fff001feda1 = t753;
    *(uint64_t*)0x7fff001feda0 = v6580;

    // 0x140d2c470: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t754;
    *(uint8_t*)0x7fff001fed56 = t755;
    *(uint8_t*)0x7fff001fed55 = t756;
    *(uint8_t*)0x7fff001fed54 = t757;
    *(uint8_t*)0x7fff001fed53 = t758;
    *(uint8_t*)0x7fff001fed52 = t759;
    *(uint8_t*)0x7fff001fed51 = t760;
    *(uint64_t*)0x7fff001fed50 = v6660;

    // 0x140d2c481: or edi, eax
    *(bytes<0>*)<sym> = t761;

    // 0x140d2c483: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t762;

    // 0x140d2c48a: sub ecx, edi
    *(bytes<0>*)<sym> = t763;

    // 0x140d2c490: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t764;
    *(uint8_t*)0x7fff001fee06 = t765;
    *(uint8_t*)0x7fff001fee05 = t766;
    *(uint8_t*)0x7fff001fee04 = t767;
    *(uint8_t*)0x7fff001fee03 = t768;
    *(uint8_t*)0x7fff001fee02 = t769;
    *(uint8_t*)0x7fff001fee01 = t770;
    *(uint64_t*)0x7fff001fee00 = v6705;

    // 0x140d2c4a1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t771;
    *(uint8_t*)0x7fff001fed96 = t772;
    *(uint8_t*)0x7fff001fed95 = t773;
    *(uint8_t*)0x7fff001fed94 = t774;
    *(uint8_t*)0x7fff001fed93 = t775;
    *(uint8_t*)0x7fff001fed92 = t776;
    *(uint8_t*)0x7fff001fed91 = t777;
    *(uint64_t*)0x7fff001fed90 = v6722;

    // 0x140d2c4a8: add qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t778;
    *(uint8_t*)0x7fff001fee1e = t779;
    *(uint8_t*)0x7fff001fee1d = t780;
    *(uint8_t*)0x7fff001fee1c = t781;
    *(uint8_t*)0x7fff001fee1b = t782;
    *(uint8_t*)0x7fff001fee1a = t783;
    *(uint8_t*)0x7fff001fee19 = t784;
    *(uint64_t*)0x7fff001fee18 = t303;

    // 0x140d2c4b7: and r15d, ebx
    *(bytes<0>*)<sym> = t785;

    // 0x140d2c4ba: and ecx, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x140d2c4d0: lea r12d, [rdi + r10]
    *(bytes<0>*)<sym> = t787;

    // 0x140d2c4d4: or edi, r10d
    *(bytes<0>*)<sym> = t788;

    // 0x140d2c4da: cmp r8d, r15d
    *(bytes<0>*)<sym> = t789;

    // 0x140d2c4e4: cmp ecx, r15d
    *(bytes<0>*)<sym> = t790;

    // 0x140d2c4eb: add r12d, r11d
    *(bytes<0>*)<sym> = t791;

    // 0x140d2c4f1: and r15d, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x140d2c4f4: sub r12d, edi
    *(bytes<0>*)<sym> = t793;

    // 0x140d2c4f7: sub r12d, r8d
    *(bytes<0>*)<sym> = t794;

    // 0x140d2c4fa: and ebx, r12d
    *(bytes<0>*)<sym> = t795;

    // 0x140d2c50f: or r12d, eax
    *(bytes<0>*)<sym> = t796;

    // 0x140d2c515: cmp r14d, r15d
    *(bytes<0>*)<sym> = t797;

    // 0x140d2c51c: add r10d, r11d
    *(bytes<0>*)<sym> = t798;

    // 0x140d2c522: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t799;

    // 0x140d2c52d: and r14d, r11d
    *(bytes<0>*)<sym> = t800;

    // 0x140d2c530: or r14d, r13d
    *(bytes<0>*)<sym> = t801;

    // 0x140d2c536: cmp ebx, r15d
    *(bytes<0>*)<sym> = t802;

    // 0x140d2c53d: add edi, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x140d2c540: neg edi
    *(bytes<0>*)<sym> = t804;

    // 0x140d2c544: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t805;

    // 0x140d2c54d: and ebx, r8d
    *(bytes<0>*)<sym> = t806;

    // 0x140d2c550: or ebx, r10d
    *(bytes<0>*)<sym> = t807;

    // 0x140d2c553: add ebx, r12d
    *(bytes<0>*)<sym> = t808;

    // 0x140d2c556: add r9d, eax
    *(bytes<0>*)<sym> = t809;

    // 0x140d2c559: add r9d, r14d
    *(bytes<0>*)<sym> = t810;

    // 0x140d2c55c: sub r9d, ebx
    *(bytes<0>*)<sym> = t811;

    // 0x140d2c5c2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t812;
    *(uint8_t*)0x7fff001fed6e = t813;
    *(uint8_t*)0x7fff001fed6d = t814;
    *(uint8_t*)0x7fff001fed6c = t815;
    *(uint8_t*)0x7fff001fed6b = t816;
    *(uint8_t*)0x7fff001fed6a = t817;
    *(uint8_t*)0x7fff001fed69 = t818;
    *(uint64_t*)0x7fff001fed68 = v7194;

    // 0x140d2c67f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t819;
    *(uint8_t*)0x7fff001fedd6 = t820;
    *(uint8_t*)0x7fff001fedd5 = t821;
    *(uint8_t*)0x7fff001fedd4 = t822;
    *(uint8_t*)0x7fff001fedd3 = t823;
    *(uint8_t*)0x7fff001fedd2 = t824;
    *(uint8_t*)0x7fff001fedd1 = t825;
    *(uint64_t*)0x7fff001fedd0 = v7377;

    // 0x140d2c6b8: movzx ecx, cl
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x140d2c6c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t828;
    *(uint8_t*)0x7fff001fedde = t829;
    *(uint8_t*)0x7fff001feddd = t830;
    *(uint8_t*)0x7fff001feddc = t831;
    *(uint8_t*)0x7fff001feddb = t832;
    *(uint8_t*)0x7fff001fedda = t833;
    *(uint8_t*)0x7fff001fedd9 = t834;
    *(uint64_t*)0x7fff001fedd8 = v7466;

    // 0x140d2c725: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t835;
    *(uint8_t*)0x7fff001fee16 = t836;
    *(uint8_t*)0x7fff001fee15 = t837;
    *(uint8_t*)0x7fff001fee14 = t838;
    *(uint8_t*)0x7fff001fee13 = t839;
    *(uint8_t*)0x7fff001fee12 = t840;
    *(uint8_t*)0x7fff001fee11 = t841;
    *(uint64_t*)0x7fff001fee10 = v7569;

    // 0x140d2c747: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t842;
    *(uint8_t*)0x7fff001fedce = t843;
    *(uint8_t*)0x7fff001fedcd = t844;
    *(uint8_t*)0x7fff001fedcc = t845;
    *(uint8_t*)0x7fff001fedcb = t846;
    *(uint8_t*)0x7fff001fedca = t847;
    *(uint8_t*)0x7fff001fedc9 = t848;
    *(uint64_t*)0x7fff001fedc8 = v7598;

    // 0x140d2c786: mov edx, eax
    *(bytes<0>*)<sym> = t849;

    // 0x140d2c79d: movzx edx, dl
    *(bytes<0>*)<sym> = t850;
    *(bytes<0>*)<sym> = t851;

    // 0x140d2c7a7: and edx, esi
    *(bytes<0>*)<sym> = t852;

    // 0x140d2c7ba: or edx, eax
    *(bytes<0>*)<sym> = t853;

    // 0x140d2c7d9: mov eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t558;

    // 0x140d2c7e2: movzx edx, al
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x140d2c7ec: and eax, edx
    *(bytes<0>*)<sym> = t856;

    // 0x140d2c7ee: or eax, esi
    *(bytes<0>*)<sym> = t857;

    // 0x140d2c7fe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t858;
    *(uint8_t*)0x7fff001fedbe = t859;
    *(uint8_t*)0x7fff001fedbd = t860;
    *(uint8_t*)0x7fff001fedbc = t861;
    *(uint8_t*)0x7fff001fedbb = t862;
    *(uint8_t*)0x7fff001fedba = t863;
    *(uint8_t*)0x7fff001fedb9 = t864;
    *(uint64_t*)0x7fff001fedb8 = v7842;

    // 0x140d2c806: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t865;
    *(uint8_t*)0x7fff001fedc6 = t866;
    *(uint8_t*)0x7fff001fedc5 = t867;
    *(uint8_t*)0x7fff001fedc4 = t868;
    *(uint8_t*)0x7fff001fedc3 = t869;
    *(uint8_t*)0x7fff001fedc2 = t870;
    *(uint8_t*)0x7fff001fedc1 = t871;
    *(uint64_t*)0x7fff001fedc0 = v7861;

    // 0x140d2c812: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t872;
    *(uint8_t*)0x7fff001fee1e = t873;
    *(uint8_t*)0x7fff001fee1d = t874;
    *(uint8_t*)0x7fff001fee1c = t875;
    *(uint8_t*)0x7fff001fee1b = t876;
    *(uint8_t*)0x7fff001fee1a = t877;
    *(uint8_t*)0x7fff001fee19 = t878;
    *(uint64_t*)0x7fff001fee18 = v7882;

    // 0x140d2c81d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t879;
    *(uint8_t*)0x7fff001fee06 = t880;
    *(uint8_t*)0x7fff001fee05 = t881;
    *(uint8_t*)0x7fff001fee04 = t882;
    *(uint8_t*)0x7fff001fee03 = t883;
    *(uint8_t*)0x7fff001fee02 = t884;
    *(uint8_t*)0x7fff001fee01 = t885;
    *(uint64_t*)0x7fff001fee00 = v7899;

    // 0x140d2c838: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t886;
    *(uint8_t*)0x7fff001fed4e = t887;
    *(uint8_t*)0x7fff001fed4d = t888;
    *(uint8_t*)0x7fff001fed4c = t889;
    *(uint8_t*)0x7fff001fed4b = t890;
    *(uint8_t*)0x7fff001fed4a = t891;
    *(uint8_t*)0x7fff001fed49 = t892;
    *(uint64_t*)0x7fff001fed48 = v7930;

    // 0x140d2c843: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t893;
    *(uint8_t*)0x7fff001fedfe = t894;
    *(uint8_t*)0x7fff001fedfd = t895;
    *(uint8_t*)0x7fff001fedfc = t896;
    *(uint8_t*)0x7fff001fedfb = t897;
    *(uint8_t*)0x7fff001fedfa = t898;
    *(uint8_t*)0x7fff001fedf9 = t899;
    *(uint64_t*)0x7fff001fedf8 = v7949;

    // 0x140d2c84e: mov eax, r12d
    *(bytes<0>*)<sym> = t900;

    // 0x140d2c851: and eax, 0x1e256
    *(bytes<0>*)<sym> = t901;

    // 0x140d2c856: add eax, eax
    *(bytes<0>*)<sym> = t902;

    // 0x140d2c85d: lea esi, [r12 + rdx]
    *(bytes<0>*)<sym> = t903;

    // 0x140d2c867: and esi, r15d
    *(bytes<0>*)<sym> = t904;

    // 0x140d2c86a: neg eax
    *(bytes<0>*)<sym> = t905;

    // 0x140d2c86c: lea r14d, [r12 + rax]
    *(bytes<0>*)<sym> = t906;

    // 0x140d2c870: add r14d, 0x11e256
    *(bytes<0>*)<sym> = t907;

    // 0x140d2c877: and r14d, r15d
    *(bytes<0>*)<sym> = t908;

    // 0x140d2c888: and eax, 0x54ccf
    *(bytes<0>*)<sym> = t909;

    // 0x140d2c890: cmp esi, edx
    *(bytes<0>*)<sym> = t910;

    // 0x140d2c898: cmp r14d, esi
    *(bytes<0>*)<sym> = t911;

    // 0x140d2c89e: mov edi, edx
    *(bytes<0>*)<sym> = t912;

    // 0x140d2c8a0: add ecx, r13d
    *(bytes<0>*)<sym> = t913;

    // 0x140d2c8a8: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t914;

    // 0x140d2c8ad: sub esi, eax
    *(bytes<0>*)<sym> = t915;

    // 0x140d2c8af: sub esi, edi
    *(bytes<0>*)<sym> = t916;

    // 0x140d2c8bb: and ebx, r15d
    *(bytes<0>*)<sym> = t917;

    // 0x140d2c8be: and r11d, r15d
    *(bytes<0>*)<sym> = t918;

    // 0x140d2c8cc: and r12d, 0x1af4ef
    *(bytes<0>*)<sym> = t919;

    // 0x140d2c8d5: cmp ebx, edx
    *(bytes<0>*)<sym> = t920;

    // 0x140d2c8dd: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t921;

    // 0x140d2c8e6: mov ecx, edx
    *(bytes<0>*)<sym> = t922;

    // 0x140d2c8e8: and ecx, r13d
    *(bytes<0>*)<sym> = t923;

    // 0x140d2c8eb: or ecx, esi
    *(bytes<0>*)<sym> = t924;

    // 0x140d2c8f3: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t925;
    *(uint32_t*)0x7fff001fee24 = v8090;

    // 0x140d2c8f6: add eax, edi
    *(bytes<0>*)<sym> = t926;

    // 0x140d2c8fc: mov edi, r9d
    *(bytes<0>*)<sym> = t927;

    // 0x140d2c8ff: and edi, r10d
    *(bytes<0>*)<sym> = t928;

    // 0x140d2c905: cmp r11d, ebx
    *(bytes<0>*)<sym> = t929;

    // 0x140d2c90c: add ecx, r8d
    *(bytes<0>*)<sym> = t930;

    // 0x140d2c91c: or edi, r10d
    *(bytes<0>*)<sym> = t931;

    // 0x140d2c925: lea r11d, [rcx + r8]
    *(bytes<0>*)<sym> = t932;

    // 0x140d2c92c: and ebx, r15d
    *(bytes<0>*)<sym> = t933;

    // 0x140d2c92f: sub r11d, r12d
    *(bytes<0>*)<sym> = t934;

    // 0x140d2c932: sub r11d, edi
    *(bytes<0>*)<sym> = t935;

    // 0x140d2c935: and r15d, r11d
    *(bytes<0>*)<sym> = t936;

    // 0x140d2c950: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t937;

    // 0x140d2c95c: cmp ebx, r8d
    *(bytes<0>*)<sym> = t938;

    // 0x140d2c967: cmp r15d, ebx
    *(bytes<0>*)<sym> = t939;

    // 0x140d2c98a: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fee47 = t940;
    *(uint8_t*)0x7fff001fee46 = t941;
    *(uint8_t*)0x7fff001fee45 = t942;
    *(uint8_t*)0x7fff001fee44 = t943;
    *(uint8_t*)0x7fff001fee43 = t944;
    *(uint8_t*)0x7fff001fee42 = t945;
    *(uint8_t*)0x7fff001fee41 = t946;
    *(uint64_t*)0x7fff001fee40 = v8446;

    // 0x140d2c994: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t947;
    *(uint8_t*)0x7fff001fee4e = t948;
    *(uint8_t*)0x7fff001fee4d = t949;
    *(uint8_t*)0x7fff001fee4c = t950;
    *(uint8_t*)0x7fff001fee4b = t951;
    *(uint8_t*)0x7fff001fee4a = t952;
    *(uint8_t*)0x7fff001fee49 = t953;
    *(uint64_t*)0x7fff001fee48 = v8461;

    // 0x140d2c99f: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t954;
    *(uint8_t*)0x7fff001fee76 = t955;
    *(uint8_t*)0x7fff001fee75 = t956;
    *(uint8_t*)0x7fff001fee74 = t957;
    *(uint8_t*)0x7fff001fee73 = t958;
    *(uint8_t*)0x7fff001fee72 = t959;
    *(uint8_t*)0x7fff001fee71 = t960;
    *(uint64_t*)0x7fff001fee70 = v8474;

    // 0x140d2c9aa: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t961;
    *(uint8_t*)0x7fff001fee8e = t962;
    *(uint8_t*)0x7fff001fee8d = t963;
    *(uint8_t*)0x7fff001fee8c = t964;
    *(uint8_t*)0x7fff001fee8b = t965;
    *(uint8_t*)0x7fff001fee8a = t966;
    *(uint8_t*)0x7fff001fee89 = t967;
    *(uint64_t*)0x7fff001fee88 = v8487;

    // 0x140d2c9b5: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t968;
    *(uint8_t*)0x7fff001fef2e = t969;
    *(uint8_t*)0x7fff001fef2d = t970;
    *(uint8_t*)0x7fff001fef2c = t971;
    *(uint8_t*)0x7fff001fef2b = t972;
    *(uint8_t*)0x7fff001fef2a = t973;
    *(uint8_t*)0x7fff001fef29 = t974;
    *(uint64_t*)0x7fff001fef28 = v8500;

    // 0x140d2c9c0: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t975;
    *(uint8_t*)0x7fff001fef36 = t976;
    *(uint8_t*)0x7fff001fef35 = t977;
    *(uint8_t*)0x7fff001fef34 = t978;
    *(uint8_t*)0x7fff001fef33 = t979;
    *(uint8_t*)0x7fff001fef32 = t980;
    *(uint8_t*)0x7fff001fef31 = t981;
    *(uint64_t*)0x7fff001fef30 = v8513;

    // 0x140d2c9cb: mov qword ptr [r14 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t982;
    *(uint8_t*)0x7fff001fef46 = t983;
    *(uint8_t*)0x7fff001fef45 = t984;
    *(uint8_t*)0x7fff001fef44 = t985;
    *(uint8_t*)0x7fff001fef43 = t986;
    *(uint8_t*)0x7fff001fef42 = t987;
    *(uint8_t*)0x7fff001fef41 = t988;
    *(uint64_t*)0x7fff001fef40 = v8526;

    // 0x140d2c9d6: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t989;
    *(uint8_t*)0x7fff001fef66 = t990;
    *(uint8_t*)0x7fff001fef65 = t991;
    *(uint8_t*)0x7fff001fef64 = t992;
    *(uint8_t*)0x7fff001fef63 = t993;
    *(uint8_t*)0x7fff001fef62 = t994;
    *(uint8_t*)0x7fff001fef61 = t995;
    *(uint64_t*)0x7fff001fef60 = v8539;

    // 0x140d2c9e1: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t996;
    *(uint8_t*)0x7fff001fef96 = t997;
    *(uint8_t*)0x7fff001fef95 = t998;
    *(uint8_t*)0x7fff001fef94 = t999;
    *(uint8_t*)0x7fff001fef93 = t1000;
    *(uint8_t*)0x7fff001fef92 = t1001;
    *(uint8_t*)0x7fff001fef91 = t1002;
    *(uint64_t*)0x7fff001fef90 = v8552;

    // 0x140d2c9ec: mov qword ptr [r14 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t1003;
    *(uint8_t*)0x7fff001fefae = t1004;
    *(uint8_t*)0x7fff001fefad = t1005;
    *(uint8_t*)0x7fff001fefac = t1006;
    *(uint8_t*)0x7fff001fefab = t1007;
    *(uint8_t*)0x7fff001fefaa = t1008;
    *(uint8_t*)0x7fff001fefa9 = t1009;
    *(uint64_t*)0x7fff001fefa8 = v8565;

    // 0x140d2c9fa: mov qword ptr [r14 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t1010;
    *(uint8_t*)0x7fff001fefa6 = t1011;
    *(uint8_t*)0x7fff001fefa5 = t1012;
    *(uint8_t*)0x7fff001fefa4 = t1013;
    *(uint8_t*)0x7fff001fefa3 = t1014;
    *(uint8_t*)0x7fff001fefa2 = t1015;
    *(uint8_t*)0x7fff001fefa1 = t1016;
    *(uint64_t*)0x7fff001fefa0 = v8580;

    // 0x140d2ca08: add edi, r12d
    *(bytes<0>*)<sym> = t1017;

    // 0x140d2ca0b: neg edi
    *(bytes<0>*)<sym> = t1018;

    // 0x140d2ca0d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t1019;

    // 0x140d2ca30: movzx ecx, sil
    *(bytes<0>*)<sym> = t1020;
    *(bytes<0>*)<sym> = t1021;

    // 0x140d2ca73: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1022;
    *(uint8_t*)0x7fff001fefb6 = t1023;
    *(uint8_t*)0x7fff001fefb5 = t1024;
    *(uint8_t*)0x7fff001fefb4 = t1025;
    *(uint8_t*)0x7fff001fefb3 = t1026;
    *(uint8_t*)0x7fff001fefb2 = t1027;
    *(uint8_t*)0x7fff001fefb1 = t1028;
    *(uint64_t*)0x7fff001fefb0 = v8755;

    // 0x140d2caed: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1029;
    *(uint8_t*)0x7fff001fefde = t1030;
    *(uint8_t*)0x7fff001fefdd = t1031;
    *(uint8_t*)0x7fff001fefdc = t1032;
    *(uint8_t*)0x7fff001fefdb = t1033;
    *(uint8_t*)0x7fff001fefda = t1034;
    *(uint8_t*)0x7fff001fefd9 = t1035;
    *(uint64_t*)0x7fff001fefd8 = v8868;

    // 0x1403d517c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x1403d5181;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t1036;

    // 0x1403d5189: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x1403d518d;

    // 0x140026058: push rsi
    *(uint8_t*)0x7fff001feff7 = t1037;
    *(uint8_t*)0x7fff001feff6 = t1038;
    *(uint8_t*)0x7fff001feff5 = t1039;
    *(uint8_t*)0x7fff001feff4 = t1040;
    *(uint8_t*)0x7fff001feff3 = t1041;
    *(uint8_t*)0x7fff001feff2 = t1042;
    *(uint8_t*)0x7fff001feff1 = t1043;
    *(uint64_t*)0x7fff001feff0 = v9137;

    // 0x140026059: push rbx
    *(uint8_t*)0x7fff001fefef = t1044;
    *(uint8_t*)0x7fff001fefee = t1045;
    *(uint8_t*)0x7fff001fefed = t1046;
    *(uint8_t*)0x7fff001fefec = t1047;
    *(uint8_t*)0x7fff001fefeb = t1048;
    *(uint8_t*)0x7fff001fefea = t1049;
    *(uint8_t*)0x7fff001fefe9 = t1050;
    *(uint64_t*)0x7fff001fefe8 = v9167;

    // 0x1400260d7: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x1400260d9;

    // 0xb30f1d6ba086b6f8: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1051;
    *(uint8_t*)0xf3a266eba8effba0 = t1051;

    // 0xb30f1d6ba086b6fa: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1052;
    *(uint8_t*)0xf3a266eba8effba0 = t1052;

    // 0xb30f1d6ba086b6fc: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1053;
    *(uint8_t*)0xf3a266eba8effba0 = t1053;

    // 0xb30f1d6ba086b6fe: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1054;
    *(uint8_t*)0xf3a266eba8effba0 = t1054;

    // 0xb30f1d6ba086b700: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1055;
    *(uint8_t*)0xf3a266eba8effba0 = t1055;

    // 0xb30f1d6ba086b702: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1056;
    *(uint8_t*)0xf3a266eba8effba0 = t1056;

    // 0xb30f1d6ba086b704: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1057;
    *(uint8_t*)0xf3a266eba8effba0 = t1057;

    // 0xb30f1d6ba086b706: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1058;
    *(uint8_t*)0xf3a266eba8effba0 = t1058;

    // 0xb30f1d6ba086b708: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1059;
    *(uint8_t*)0xf3a266eba8effba0 = t1059;

    // 0xb30f1d6ba086b70a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1060;
    *(uint8_t*)0xf3a266eba8effba0 = t1060;

    // 0xb30f1d6ba086b70c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1061;
    *(uint8_t*)0xf3a266eba8effba0 = t1061;

    // 0xb30f1d6ba086b70e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1062;
    *(uint8_t*)0xf3a266eba8effba0 = t1062;

    // 0xb30f1d6ba086b710: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1063;
    *(uint8_t*)0xf3a266eba8effba0 = t1063;

    // 0xb30f1d6ba086b712: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1064;
    *(uint8_t*)0xf3a266eba8effba0 = t1064;

    // 0xb30f1d6ba086b714: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1065;
    *(uint8_t*)0xf3a266eba8effba0 = t1065;

    // 0xb30f1d6ba086b716: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1066;
    *(uint8_t*)0xf3a266eba8effba0 = t1066;

    // 0xb30f1d6ba086b718: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1067;
    *(uint8_t*)0xf3a266eba8effba0 = t1067;

    // 0xb30f1d6ba086b71a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1068;
    *(uint8_t*)0xf3a266eba8effba0 = t1068;

    // 0xb30f1d6ba086b71c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1069;
    *(uint8_t*)0xf3a266eba8effba0 = t1069;

    // 0xb30f1d6ba086b71e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1070;
    *(uint8_t*)0xf3a266eba8effba0 = t1070;

    // 0xb30f1d6ba086b720: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1071;
    *(uint8_t*)0xf3a266eba8effba0 = t1071;

    // 0xb30f1d6ba086b722: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1072;
    *(uint8_t*)0xf3a266eba8effba0 = t1072;

    // 0xb30f1d6ba086b724: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1073;
    *(uint8_t*)0xf3a266eba8effba0 = t1073;

    // 0xb30f1d6ba086b726: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1074;
    *(uint8_t*)0xf3a266eba8effba0 = t1074;

    // 0xb30f1d6ba086b728: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1075;
    *(uint8_t*)0xf3a266eba8effba0 = t1075;

    // 0xb30f1d6ba086b72a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1076;
    *(uint8_t*)0xf3a266eba8effba0 = t1076;

    // 0xb30f1d6ba086b72c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1077;
    *(uint8_t*)0xf3a266eba8effba0 = t1077;

    // 0xb30f1d6ba086b72e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1078;
    *(uint8_t*)0xf3a266eba8effba0 = t1078;

    // 0xb30f1d6ba086b730: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1079;
    *(uint8_t*)0xf3a266eba8effba0 = t1079;

    // 0xb30f1d6ba086b732: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1080;
    *(uint8_t*)0xf3a266eba8effba0 = t1080;

    // 0xb30f1d6ba086b734: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1081;
    *(uint8_t*)0xf3a266eba8effba0 = t1081;

    // 0xb30f1d6ba086b736: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1082;
    *(uint8_t*)0xf3a266eba8effba0 = t1082;

    // 0xb30f1d6ba086b738: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1083;
    *(uint8_t*)0xf3a266eba8effba0 = t1083;

    // 0xb30f1d6ba086b73a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1084;
    *(uint8_t*)0xf3a266eba8effba0 = t1084;

    // 0xb30f1d6ba086b73c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1085;
    *(uint8_t*)0xf3a266eba8effba0 = t1085;

    // 0xb30f1d6ba086b73e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1086;
    *(uint8_t*)0xf3a266eba8effba0 = t1086;

    // 0xb30f1d6ba086b740: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1087;
    *(uint8_t*)0xf3a266eba8effba0 = t1087;

    // 0xb30f1d6ba086b742: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1088;
    *(uint8_t*)0xf3a266eba8effba0 = t1088;

    // 0xb30f1d6ba086b744: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1089;
    *(uint8_t*)0xf3a266eba8effba0 = t1089;

    // 0xb30f1d6ba086b746: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1090;
    *(uint8_t*)0xf3a266eba8effba0 = t1090;

    // 0xb30f1d6ba086b748: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1091;
    *(uint8_t*)0xf3a266eba8effba0 = t1091;

    // 0xb30f1d6ba086b74a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1092;
    *(uint8_t*)0xf3a266eba8effba0 = t1092;

    // 0xb30f1d6ba086b74c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t1093;
    *(uint8_t*)0xf3a266eba8effba0 = t1093;
```
