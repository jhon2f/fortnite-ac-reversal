# Devirtualized pseudocode — chain driver_14046fba0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046fba0` |
| seed | `0x7085a55d633777f4` |
| insns_emulated | `3827` |
| expected_insns | `1122` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3ac5c0532799f232` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1074 |
| raw mem_writes | 6584 |
| stmts after lifting | 2510 |
| constant-only writes before fold | 1035 |
| constant-only writes after fold  | 1035 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xd723cb8a2df5e9f8
   rdx = 0x3ac5c0532799ddc2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3ac5c0532799f234
```

## CSE common sub-expressions

```
    t1 = (v2987 * v2792)
    t2 = (v2995 ^ v2993)
    t3 = (v2999 * v2993)
    t4 = (v3010 >> 0x3c)
    t5 = (v3019 >> 0x20)
    t6 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
    t7 = (v3028 ^ v3006)
    t8 = (v3062 * v2993)
    t9 = (v3075 ^ v3073)
   t10 = (v3077 * v3073)
   t11 = (v3088 >> 0x3c)
   t12 = (v3097 >> 0x20)
   t13 = (v3099 >> (zext<64>(extract<7:0>(v3090)) & 0x3f))
   t14 = (v3115 ^ v3113)
   t15 = (v3128 * v3113)
   t16 = (v3139 >> 0x3c)
   t17 = (v3148 >> 0x20)
   t18 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t19 = (v3106 ^ v3084)
   t20 = (v3164 * v3073)
   t21 = (v3157 ^ v3135)
   t22 = (v3175 * v3113)
   t23 = (v3188 ^ v3186)
   t24 = (v3190 * v3186)
   t25 = (v3201 >> 0x3c)
   t26 = (v3210 >> 0x20)
   t27 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t28 = (v3241 * v3226)
   t29 = (v3249 ^ v3247)
   t30 = (v3253 * v3247)
   t31 = (v3264 >> 0x3c)
   t32 = (v3273 >> 0x20)
   t33 = (v3275 >> (zext<64>(extract<7:0>(v3266)) & 0x3f))
   t34 = (v3219 ^ v3197)
   t35 = (v3289 * v3186)
   t36 = (v3282 ^ v3260)
   t37 = (v3300 * v3247)
   t38 = (v3315 ^ v3313)
   t39 = (v3317 * v3313)
   t40 = (v3328 >> 0x3c)
   t41 = (v3337 >> 0x20)
   t42 = (v3339 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t43 = (v3346 ^ v3324)
   t44 = (v3360 * v2049)
   t45 = (v3353 * v3313)
   t46 = (v3171 ^ v3069)
   t47 = (v3182 ^ v3069)
   t48 = (v3296 ^ v3069)
   t49 = (v3366 ^ v3307)
   t50 = concat(0x0, ((v3424 == 1) ? 0x1 : 0x0))
   t51 = concat(extract<63:8>(v2055), ((v3424 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v3463 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v3463 == 1) ? 0x1 : 0x0))
   t54 = (v3480 ^ v3388)
   t55 = concat(0x0, ((v3494 == 0) ? 0x1 : 0x0))
   t56 = (v3509 ^ v3381)
   t57 = concat(0x0, ((v3523 == 0) ? 0x1 : 0x0))
   t58 = (v3518 | v3489)
   t59 = concat(0x0, ((v3550 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3554)
   t61 = (v3588 ^ v3573)
   t62 = (v3590 * v3573)
   t63 = (v3601 >> 0x3c)
   t64 = (v3610 >> 0x20)
   t65 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t66 = (v3619 ^ v3597)
   t67 = (v3626 * v3573)
   t68 = (v3633 ^ v3311)
   t69 = (v3666 ^ v3659)
   t70 = (v3575 ^ v3690)
   t71 = (v3692 * v3690)
   t72 = (v3703 >> 0x3c)
   t73 = (v3712 >> 0x20)
   t74 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t75 = (v3721 ^ v3699)
   t76 = (v3728 * v3690)
   t77 = (v3735 ^ v3311)
   t78 = (v3746 ^ v3739)
   t79 = concat(extract<63:8>(v3251), ((v3753 == 0) ? 0x1 : 0x0))
   t80 = (v3772 ^ v3770)
   t81 = (v3774 * v3770)
   t82 = (v3785 >> 0x3c)
   t83 = (v3794 >> 0x20)
   t84 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
   t85 = (v3803 ^ v3781)
   t86 = (v3810 * v3770)
   t87 = (v3823 ^ v3821)
   t88 = (v3825 * v3821)
   t89 = (v3836 >> 0x3c)
   t90 = (v3856 >> 0x20)
   t91 = (v3858 >> (zext<64>(extract<7:0>(v3838)) & 0x3f))
   t92 = (v3865 ^ v3832)
   t93 = (v3872 * v3821)
   t94 = (v3879 ^ v3817)
   t95 = concat(0xd57e18ad18692f, ((v3909 == 1) ? 0x1 : 0x0))
   t96 = (v3919 ^ v3917)
   t97 = (v3932 * v3917)
   t98 = (v3943 >> 0x3c)
   t99 = (v3952 >> 0x20)
  t100 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
  t101 = (v3961 ^ v3939)
  t102 = (v3968 * v3917)
  t103 = (v3975 ^ v3817)
  t104 = concat(extract<63:8>(v3555), ((v4005 == 1) ? 0x1 : 0x0))
  t105 = (v3768 ^ v4013)
  t106 = (v4015 * v4013)
  t107 = (v4026 >> 0x3c)
  t108 = (v4035 >> 0x20)
  t109 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
  t110 = (v4044 ^ v4022)
  t111 = (v4051 * v4013)
  t112 = (v4058 ^ v3817)
  t113 = concat(0x6326e68993a2b6, ((v4077 == 1) ? 0x1 : 0x0))
  t114 = concat(extract<63:8>(v3251), (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v2055), (((v3424 == 0) ? 0x1 : 0x0) | (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0))))
  t116 = concat(0x18692f, (0x56 & (((v3424 == 0) ? 0x1 : 0x0) | (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0)))))
  t117 = concat(extract<63:8>(v3555), (((v4005 == 1) ? 0x1 : 0x0) & ((v3909 == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v3555), ((((v4005 == 1) ? 0x1 : 0x0) & ((v3909 == 1) ? 0x1 : 0x0)) & ((v4077 == 1) ? 0x1 : 0x0)))
  t119 = zext<?>(v4137)
  t120 = zext<?>(v4140)
  t121 = (v4141 | v4159)
  t122 = zext<?>(v4191)
  t123 = (v4192 | v4172)
  t124 = (v4212 * v4205)
  t125 = (v4218 + v4214)
  t126 = (v4230 * v4205)
  t127 = zext<?>(v4255)
  t128 = zext<?>(v4258)
  t129 = (v4266 + v4232)
  t130 = zext<?>(v4278)
  t131 = zext<?>(v4307)
  t132 = zext<?>(v4315)
  t133 = (v4228 * v2057)
  t134 = zext<?>(v4374)
  t135 = zext<?>(v4382)
  t136 = zext<?>(v4489)
  t137 = (v4503 * v4490)
  t138 = (v4509 + v4505)
  t139 = (v4511 * v3555)
  t140 = (v4505 - v4519)
  t141 = (v4481 + v4534)
  t142 = (v4572 * v2792)
  t143 = zext<?>(v4578)
  t144 = zext<?>(v4581)
  t145 = zext<?>(v4589)
  t146 = zext<?>(v4594)
  t147 = (v4611 >> 0x18)
  t148 = zext<?>(v4620)
  t149 = zext<?>(v4623)
  t150 = concat(0x0, (((~(v4640) & ~(v4644)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v4648)
  t152 = zext<?>(v4657)
  t153 = (v4658 << 0x18)
  t154 = (v4662 | v4595)
  t155 = zext<?>(v4676)
  t156 = (v4691 >> 0x30)
  t157 = zext<?>(v4700)
  t158 = concat(0x0, (((~(v4718) & ~(v4722)) == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, ((v4738 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v4742)
  t161 = zext<?>(v4750)
  t162 = zext<?>(v4758)
  t163 = (v4759 << 0x30)
  t164 = (v4669 & v4774)
  t165 = (v4776 | v4767)
  t166 = (v4790 - v4783)
  t167 = zext<?>(v4951)
  t168 = zext<?>(v4956)
  t169 = concat(0x0, (((~(v4995) & ~(v4999)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5003)
  t171 = zext<?>(v5012)
  t172 = zext<?>(v5023)
  t173 = (v5013 << 0x18)
  t174 = (v5031 | v4957)
  t175 = zext<?>(v5054)
  t176 = concat(0x0, (((~(v5072) & ~(v5076)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((v5092 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5096)
  t179 = zext<?>(v5104)
  t180 = zext<?>(v5112)
  t181 = (v5038 & v5121)
  t182 = (v5113 << 0x30)
  t183 = (v5123 | v5130)
  t184 = zext<?>(v5153)
  t185 = zext<?>(v5185)
  t186 = zext<?>(v5193)
  t187 = (v5203 - v5137)
  t188 = zext<?>(v5226)
  t189 = concat(extract<63:16>(v5227), (extract<15:0>(v5226) + zext<?>(v5259)))
  t190 = zext<?>(v5273)
  t191 = zext<?>(v5282)
  t192 = zext<?>(v5290)
  t193 = (v5588 * v5596)
  t194 = (v5557 + v5598)
  t195 = (v5602 - v5598)
  t196 = (v5635 - v5598)
  t197 = (v5643 - v5655)
  t198 = (v5667 + v5659)
  t199 = (v5610 + v5655)
  t200 = (v5618 - v5655)
  t201 = (v5677 + v5695)
  t202 = (v5685 - v5695)
  t203 = (v5823 * v5596)
  t204 = (v5846 - v5831)
  t205 = (v5862 + v5854)
  t206 = (v5831 + v5891)
  t207 = (v5561 - v5914)
  t208 = (v5883 + v5916)
  t209 = (v5906 - v5831)
  t210 = (v5932 - v5891)
  t211 = (v5914 + v2782)
  t212 = (v5948 + 0xfffffffffffffe88)
  t213 = (v5950 + v5958)
  t214 = (v5940 - v5958)
  t215 = (v5978 + v5970)
  t216 = (v5988 - v5990)
  t217 = (v6002 + v5992)
  t218 = (v6017 + v6009)
  t219 = (v6029 + v5992)
  t220 = (v6048 - v5990)
  t221 = (v6044 + v5990)
  t222 = (v6050 - v6044)
  t223 = (v6036 - v6044)
  t224 = (v6058 + v6076)
  t225 = (v6068 - v6076)
  t226 = (v6096 + v6088)
  t227 = (v6106 + v6080)
  t228 = (v6120 ^ v6118)
  t229 = (v6122 * v6118)
  t230 = (v6133 >> 0x3c)
  t231 = (v6142 >> 0x20)
  t232 = (v6144 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
  t233 = (v6151 ^ v6129)
  t234 = (v6173 * v6118)
  t235 = (v6190 ^ v6186)
  t236 = (v6192 * v6186)
  t237 = (v6203 >> 0x3c)
  t238 = (v6212 >> 0x20)
  t239 = (v6214 >> (zext<64>(extract<7:0>(v6205)) & 0x3f))
  t240 = (v6184 ^ v3069)
  t241 = (v6221 ^ v6199)
  t242 = (v6246 * v6186)
  t243 = (v6259 ^ v6257)
  t244 = (v6261 * v6257)
  t245 = (v6272 >> 0x3c)
  t246 = (v6281 >> 0x20)
  t247 = (v6283 >> (zext<64>(extract<7:0>(v6274)) & 0x3f))
  t248 = (v6290 ^ v6268)
  t249 = (v6297 * v6257)
  t250 = (v6253 ^ v6304)
  t251 = (v6315 ^ v6308)
  t252 = (v6326 ^ v6324)
  t253 = (v6328 * v6324)
  t254 = (v6339 >> 0x3c)
  t255 = (v6348 >> 0x20)
  t256 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
  t257 = (v6357 ^ v6335)
  t258 = (v6364 * v6324)
  t259 = (v6371 ^ v6304)
  t260 = (v6384 ^ v6382)
  t261 = (v6386 * v6382)
  t262 = (v6397 >> 0x3c)
  t263 = (v6406 >> 0x20)
  t264 = (v6408 >> (zext<64>(extract<7:0>(v6399)) & 0x3f))
  t265 = (v6422 ^ v6375)
  t266 = (v6424 | v6317)
  t267 = (v6415 ^ v6393)
  t268 = (v6438 * v6382)
  t269 = (v6445 ^ v6304)
  t270 = (v6456 ^ v6449)
  t271 = (v6465 + v6228)
  t272 = (v6467 * v5835)
  t273 = (v6499 - v6475)
  t274 = (v6458 | v6431)
  t275 = concat(0x0, ((v6518 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v6524)
  t277 = (v6536 ^ v6534)
  t278 = (v6538 * v6534)
  t279 = (v6549 >> 0x3c)
  t280 = (v6558 >> 0x20)
  t281 = (v6560 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
  t282 = (v6567 ^ v6545)
  t283 = (v6574 * v6534)
  t284 = (v6581 ^ v6304)
  t285 = (v6509 + v6475)
  t286 = (v6585 - v6592)
  t287 = (v6608 + v6600)
  t288 = (v6610 * v6532)
  t289 = (v6618 + v6592)
  t290 = (v6654 - v6633)
  t291 = (v6672 | v3668)
  t292 = concat(0x0, ((v6679 == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, (((v6679 == 1) ? 0x1 : 0x0) & 0x1))
  t294 = (v6692 ^ v6690)
  t295 = (v6694 * v6690)
  t296 = (v6705 >> 0x3c)
  t297 = (v6714 >> 0x20)
  t298 = (v6716 >> (zext<64>(extract<7:0>(v6707)) & 0x3f))
  t299 = zext<?>(v6731)
  t300 = zext<?>(v6736)
  t301 = (v6723 ^ v6701)
  t302 = (v6744 * v6690)
  t303 = (v6751 ^ v3311)
  t304 = (v6773 - v6633)
  t305 = (v6775 - v6666)
  t306 = (v6793 ^ v6791)
  t307 = (v6795 * v6791)
  t308 = (v6806 >> 0x3c)
  t309 = (v6815 >> 0x20)
  t310 = (v6817 >> (zext<64>(extract<7:0>(v6808)) & 0x3f))
  t311 = (v6831 + v6783)
  t312 = (v6824 ^ v6802)
  t313 = (v6841 * v6791)
  t314 = (v6848 ^ v3817)
  t315 = (v6833 * v6737)
  t316 = (v6666 + v6859)
  t317 = (v6863 + v6633)
  t318 = (v6873 - v6633)
  t319 = (v6875 - v6666)
  t320 = (v6883 - v6859)
  t321 = (v6899 - v6865)
  t322 = (v6865 + v4390)
  t323 = (v6909 + v6919)
  t324 = (v6891 - v6919)
  t325 = (v6939 + v6931)
  t326 = (v6941 * v4141)
  t327 = (v6949 + v6923)
  t328 = (v6974 - v6981)
  t329 = (v6991 + v6983)
  t330 = (v6993 * v3555)
  t331 = (v7001 + v6981)
  t332 = -(v7005)
  t333 = (v7023 + v7015)
  t334 = (v6532 | v6481)
  t335 = (v7040 * v7033)
  t336 = (v5527 - v7005)
  t337 = (v7059 - v7042)
  t338 = (v7075 + v7067)
  t339 = (v7025 - v7042)
  t340 = (v7042 + v7005)
  t341 = (v7103 | v6670)
  t342 = (v7077 * v7105)
  t343 = (v7085 - v7112)
  t344 = (v7093 + v7112)
  t345 = (v7132 + v7124)
  t346 = (v7116 * v7142)
  t347 = (v7134 + v7144)
  t348 = (v7169 - v7173)
  t349 = (v7183 + v7175)
  t350 = (v7210 - v7173)
  t351 = (v7212 - v7193)
  t352 = (v7220 * v6737)
  t353 = (v7228 + v7193)
  t354 = (v7173 + v7245)
  t355 = -(v7245)
  t356 = (v7261 * v7142)
  t357 = (v7269 + v7253)
  t358 = (v7292 | v3496)
  t359 = (v7294 | v7046)
  t360 = (v7301 | v3465)
  t361 = (v7308 * v7319)
  t362 = (v7333 - v7327)
  t363 = (v7345 + v7337)
  t364 = (v7327 + v7355)
  t365 = (v7363 - v7359)
  t366 = (v7373 + v7365)
  t367 = (v7319 - v7361)
  t368 = (v7383 - v7355)
  t369 = (v7375 * v7232)
  t370 = (v7391 - v7399)
  t371 = (v7399 + v7359)
  t372 = (v7419 + v7411)
  t373 = (v7403 * v7142)
  t374 = (v7421 + v7431)
  t375 = (v7105 * v7454)
  t376 = (v7460 * v7456)
  t377 = (v7462 + v7454)
  t378 = -(v7454)
  t379 = (v7486 * v7456)
  t380 = (v7488 + v7478)
  t381 = (v7492 * v7429)
  t382 = (v7500 + v7474)
  t383 = concat(0xa9e690a7798b05, ((v4077 == 1) ? 0x1 : 0x0))
  t384 = concat(0xa9e690a7798b05, (((v4077 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)))
  t385 = concat(0xa9e690a7798b05, ((((v4077 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)) & ((v3909 == 1) ? 0x1 : 0x0)))
  t386 = zext<?>(v7569)
  t387 = zext<?>(v7572)
  t388 = (v7573 | v6917)
  t389 = (v7587 | v7580)
  t390 = (v7589 * v7536)
  t391 = (v7600 + v5415)
  t392 = (v5434 + zext<?>(v7606))
  t393 = (v7631 * v4490)
  t394 = (v7633 + v4519)
  t395 = zext<?>(v7647)
  t396 = zext<?>(v7650)
  t397 = zext<?>(v7658)
  t398 = zext<?>(v7667)
  t399 = zext<?>(v7672)
  t400 = zext<?>(v7680)
  t401 = zext<?>(v7689)
  t402 = zext<?>(v7692)
  t403 = zext<?>(v7701)
  t404 = (v7709 >> 0x1f)
  t405 = (v7720 >> 0x1e)
  t406 = zext<?>(v7729)
  t407 = concat(0x0, ((v7746 == 1) ? 0x1 : 0x0))
  t408 = concat(0x0, (((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0))
  t409 = zext<?>(v7771)
  t410 = zext<?>(v7782)
  t411 = zext<?>(v7787)
  t412 = zext<?>(v7795)
  t413 = zext<?>(v7804)
  t414 = zext<?>(v7813)
  t415 = (v7805 << 0x1f)
  t416 = (v7702 | v7821)
  t417 = (v7835 >> 0x3e)
  t418 = (v7711 >> 0x3d)
  t419 = concat(0x4542a7, ((v7853 == 1) ? 0x1 : 0x0))
  t420 = concat(extract<63:8>(v7772), ((v7866 == 1) ? 0x1 : 0x0))
  t421 = concat(0x0, (((v7746 == 1) ? 0x1 : 0x0) & ((v7866 == 1) ? 0x1 : 0x0)))
  t422 = concat(0x0, ((((v7746 == 1) ? 0x1 : 0x0) & ((v7866 == 1) ? 0x1 : 0x0)) | ((v7853 == 1) ? 0x1 : 0x0)))
  t423 = zext<?>(v7884)
  t424 = concat(extract<63:8>(v7885), ((v7890 == 1) ? 0x1 : 0x0))
  t425 = concat(0x0, ((((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0) & ((v7890 == 1) ? 0x1 : 0x0)))
  t426 = concat(extract<63:8>(v7885), (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0))
  t427 = concat(extract<63:8>(v7885), ((((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0) | ((((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0) & ((v7890 == 1) ? 0x1 : 0x0))))
  t428 = concat(extract<63:8>(v7885), (((((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0) | ((((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0) & ((v7890 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7844)))
  t429 = concat(0x0, (((((v7746 == 1) ? 0x1 : 0x0) & ((v7866 == 1) ? 0x1 : 0x0)) | ((v7853 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7837)))
  t430 = concat(extract<63:8>(v7885), ~((((((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0) | ((((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0) & ((v7890 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7844))))
  t431 = concat(extract<63:8>(v7885), (~((((((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0) | ((((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0) & ((v7890 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7844))) + (((((v7746 == 1) ? 0x1 : 0x0) & ((v7866 == 1) ? 0x1 : 0x0)) | ((v7853 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7837))))
  t432 = (v8059 & v7828)
  t433 = zext<?>(v8069)
  t434 = (v8070 << 0x3e)
  t435 = (v8061 | v8072)
  t436 = (v8079 + v8086)
  t437 = (v8088 * v7033)
  t438 = (v8102 + v8086)
  t439 = (v8086 - v8096)
  t440 = (v8125 + v8117)
  t441 = (v8109 - v8096)
  t442 = (v8141 - v8137)
  t443 = (v8157 + v8149)
  t444 = (v7637 + v8096)
  t445 = (v8175 - v8096)
  t446 = (v8167 + v8137)
  t447 = (v8177 - v8137)
  t448 = (v8159 * v8201)
  t449 = (v8185 + v8203)
  t450 = (v8193 - v8203)
  t451 = (v8215 * v4172)
  t452 = (v8223 + v8207)
  t453 = (v8246 + v6228)
  t454 = (v8248 * v8256)
  t455 = (v8262 - v8258)
  t456 = (v8272 + v8258)
  t457 = (v8284 - v8276)
  t458 = (v8294 + v8286)
  t459 = (v8296 * v8201)
  t460 = (v6852 - v8276)
  t461 = (v8308 - v8304)
  t462 = (v8324 + v8316)
  t463 = (v8276 + v4390)
  t464 = (v8334 + v8304)
  t465 = (v8350 + v8342)
  t466 = (v8326 * v8360)
  t467 = (v8352 + v8362)
  t468 = (v8385 * v8256)
  t469 = (v8391 * v8256)
  t470 = (v8397 + v8393)
  t471 = (v8393 - v8407)
  t472 = (v8419 + v8411)
  t473 = (v8421 * v6532)
  t474 = (v8411 - v8429)
  t475 = (v8441 + v8433)
  t476 = (v8433 - v8451)
  t477 = (v8463 + v8455)
  t478 = (v8465 * v8201)
  t479 = (v8455 - v8473)
  t480 = (v8485 + v8477)
  t481 = (v8477 - v8495)
  t482 = (v8507 + v8499)
  t483 = (v8509 * v8360)
  t484 = (v8387 + v4403)
  t485 = (v8521 + v8407)
  t486 = (v8529 + v8429)
  t487 = (v8537 + v8451)
  t488 = (v8545 + v8473)
  t489 = (v8553 + v8495)
  t490 = (v8561 + v8517)
  t491 = (v8577 + v8569)
  t492 = (v8579 + v6953)
  t493 = zext<?>(v8677)
  t494 = (v8738 * v8736)
  t495 = (v8744 >> 0x20)
  t496 = (v8753 >> 0x3c)
  t497 = (v8746 >> (zext<64>(extract<7:0>(v8755)) & 0x3f))
  t498 = (v8762 ^ v8740)
  t499 = (v8769 * v8736)
  t500 = (v8776 ^ v8734)
  t501 = concat(extract<63:8>(v8673), 0x0)
  t502 = (v8791 * v8780)
  t503 = (v8797 ^ v8734)
  t504 = (v8799 ^ v8793)
  t505 = (v8813 * v8780)
  t506 = (v8819 - v8815)
  t507 = extract<63:56>(v2048)
  t508 = extract<55:48>(v2048)
  t509 = extract<47:40>(v2048)
  t510 = extract<39:32>(v2048)
  t511 = extract<31:24>(v2048)
  t512 = extract<23:16>(v2048)
  t513 = extract<15:8>(v2048)
  t514 = extract<63:56>(v2050)
  t515 = extract<55:48>(v2050)
  t516 = extract<47:40>(v2050)
  t517 = extract<39:32>(v2050)
  t518 = extract<31:24>(v2050)
  t519 = extract<23:16>(v2050)
  t520 = extract<15:8>(v2050)
  t521 = extract<63:56>(v2054)
  t522 = extract<55:48>(v2054)
  t523 = extract<47:40>(v2054)
  t524 = extract<39:32>(v2054)
  t525 = extract<31:24>(v2054)
  t526 = extract<23:16>(v2054)
  t527 = extract<15:8>(v2054)
  t528 = extract<63:56>(v2058)
  t529 = extract<55:48>(v2058)
  t530 = extract<47:40>(v2058)
  t531 = extract<39:32>(v2058)
  t532 = extract<31:24>(v2058)
  t533 = extract<23:16>(v2058)
  t534 = extract<15:8>(v2058)
  t535 = extract<63:56>(v2056)
  t536 = extract<55:48>(v2056)
  t537 = extract<47:40>(v2056)
  t538 = extract<39:32>(v2056)
  t539 = extract<31:24>(v2056)
  t540 = extract<23:16>(v2056)
  t541 = extract<15:8>(v2056)
  t542 = extract<63:56>(v2051)
  t543 = extract<55:48>(v2051)
  t544 = extract<47:40>(v2051)
  t545 = extract<39:32>(v2051)
  t546 = extract<31:24>(v2051)
  t547 = extract<23:16>(v2051)
  t548 = extract<15:8>(v2051)
  t549 = extract<63:56>(v2053)
  t550 = extract<55:48>(v2053)
  t551 = extract<47:40>(v2053)
  t552 = extract<39:32>(v2053)
  t553 = extract<31:24>(v2053)
  t554 = extract<23:16>(v2053)
  t555 = extract<15:8>(v2053)
  t556 = extract<63:56>(v2055)
  t557 = extract<55:48>(v2055)
  t558 = extract<47:40>(v2055)
  t559 = extract<39:32>(v2055)
  t560 = extract<31:24>(v2055)
  t561 = extract<23:16>(v2055)
  t562 = extract<15:8>(v2055)
  t563 = extract<63:56>(v2057)
  t564 = extract<55:48>(v2057)
  t565 = extract<47:40>(v2057)
  t566 = extract<39:32>(v2057)
  t567 = extract<31:24>(v2057)
  t568 = extract<23:16>(v2057)
  t569 = extract<15:8>(v2057)
  t570 = extract<63:56>(v2403)
  t571 = extract<55:48>(v2403)
  t572 = extract<47:40>(v2403)
  t573 = extract<39:32>(v2403)
  t574 = extract<31:24>(v2403)
  t575 = extract<23:16>(v2403)
  t576 = extract<15:8>(v2403)
  t577 = extract<63:56>(v2059)
  t578 = extract<55:48>(v2059)
  t579 = extract<47:40>(v2059)
  t580 = extract<39:32>(v2059)
  t581 = extract<31:24>(v2059)
  t582 = extract<23:16>(v2059)
  t583 = extract<15:8>(v2059)
  t584 = extract<63:56>(v2049)
  t585 = extract<55:48>(v2049)
  t586 = extract<47:40>(v2049)
  t587 = extract<39:32>(v2049)
  t588 = extract<31:24>(v2049)
  t589 = extract<23:16>(v2049)
  t590 = extract<15:8>(v2049)
  t591 = extract<63:56>(v2792)
  t592 = extract<55:48>(v2792)
  t593 = extract<47:40>(v2792)
  t594 = extract<39:32>(v2792)
  t595 = extract<31:24>(v2792)
  t596 = extract<23:16>(v2792)
  t597 = extract<15:8>(v2792)
  t598 = extract<63:56>(v2997)
  t599 = extract<55:48>(v2997)
  t600 = extract<47:40>(v2997)
  t601 = extract<39:32>(v2997)
  t602 = extract<31:24>(v2997)
  t603 = extract<23:16>(v2997)
  t604 = extract<15:8>(v2997)
  t605 = extract<63:56>(v3226)
  t606 = extract<55:48>(v3226)
  t607 = extract<47:40>(v3226)
  t608 = extract<39:32>(v3226)
  t609 = extract<31:24>(v3226)
  t610 = extract<23:16>(v3226)
  t611 = extract<15:8>(v3226)
  t612 = extract<63:56>(v3069)
  t613 = extract<55:48>(v3069)
  t614 = extract<47:40>(v3069)
  t615 = extract<39:32>(v3069)
  t616 = extract<31:24>(v3069)
  t617 = extract<23:16>(v3069)
  t618 = extract<15:8>(v3069)
  t619 = (v3402 - v3409)
  t620 = (v3395 - v3441)
  t621 = (extract<31:0>(v3478) & extract<31:0>(v3552))
  t622 = extract<63:56>(v3555)
  t623 = extract<55:48>(v3555)
  t624 = extract<47:40>(v3555)
  t625 = extract<39:32>(v3555)
  t626 = extract<31:24>(v3554)
  t627 = extract<23:16>(v3554)
  t628 = extract<15:8>(v3554)
  t629 = extract<63:56>(v3251)
  t630 = extract<55:48>(v3251)
  t631 = extract<47:40>(v3251)
  t632 = extract<39:32>(v3251)
  t633 = extract<31:24>(v3251)
  t634 = extract<23:16>(v3251)
  t635 = extract<15:8>(v3251)
  t636 = extract<63:56>(v3311)
  t637 = extract<55:48>(v3311)
  t638 = extract<47:40>(v3311)
  t639 = extract<39:32>(v3311)
  t640 = extract<31:24>(v3311)
  t641 = extract<23:16>(v3311)
  t642 = extract<15:8>(v3311)
  t643 = extract<63:56>(v3668)
  t644 = extract<55:48>(v3668)
  t645 = extract<47:40>(v3668)
  t646 = extract<39:32>(v3668)
  t647 = extract<31:24>(v3668)
  t648 = extract<23:16>(v3668)
  t649 = extract<15:8>(v3668)
  t650 = extract<63:56>(v3748)
  t651 = extract<55:48>(v3748)
  t652 = extract<47:40>(v3748)
  t653 = extract<39:32>(v3748)
  t654 = extract<31:24>(v3748)
  t655 = extract<23:16>(v3748)
  t656 = extract<15:8>(v3748)
  t657 = (v3894 - v3901)
  t658 = ((v3909 == 1) ? 0x1 : 0x0)
  t659 = extract<63:56>(v3768)
  t660 = extract<55:48>(v3768)
  t661 = extract<47:40>(v3768)
  t662 = extract<39:32>(v3768)
  t663 = extract<31:24>(v3768)
  t664 = extract<23:16>(v3768)
  t665 = extract<15:8>(v3768)
  t666 = extract<63:56>(v3817)
  t667 = extract<55:48>(v3817)
  t668 = extract<47:40>(v3817)
  t669 = extract<39:32>(v3817)
  t670 = extract<31:24>(v3817)
  t671 = extract<23:16>(v3817)
  t672 = extract<15:8>(v3817)
  t673 = (v3979 - v3997)
  t674 = ((v4005 == 1) ? 0x1 : 0x0)
  t675 = (v4062 - v4069)
  t676 = ((v4077 == 1) ? 0x1 : 0x0)
  t677 = ((((v4005 == 1) ? 0x1 : 0x0) & ((v3909 == 1) ? 0x1 : 0x0)) & ((v4077 == 1) ? 0x1 : 0x0))
  t678 = zext<?>(v4136)
  t679 = (v4137 & 0x1)
  t680 = extract<63:56>(v4141)
  t681 = extract<55:48>(v4141)
  t682 = extract<47:40>(v4141)
  t683 = extract<39:32>(v4141)
  t684 = extract<31:24>(v4140)
  t685 = extract<23:16>(v4140)
  t686 = extract<15:8>(v4140)
  t687 = extract<63:56>(v4172)
  t688 = extract<55:48>(v4172)
  t689 = extract<47:40>(v4172)
  t690 = extract<39:32>(v4172)
  t691 = extract<31:24>(v4172)
  t692 = extract<23:16>(v4172)
  t693 = extract<15:8>(v4172)
  t694 = (0x56 & (((v3424 == 0) ? 0x1 : 0x0) | (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0))))
  t695 = zext<?>(v4190)
  t696 = extract<63:56>(v4192)
  t697 = extract<55:48>(v4192)
  t698 = extract<47:40>(v4192)
  t699 = extract<39:32>(v4192)
  t700 = extract<31:24>(v4191)
  t701 = extract<23:16>(v4191)
  t702 = extract<15:8>(v4191)
  t703 = extract<31:0>(v3362)
  t704 = (v4255 << 0x1b)
  t705 = (v4258 ^ extract<31:0>(v3362))
  t706 = (v4278 >> 0x3)
  t707 = (v4307 ^ v4278)
  t708 = extract<63:56>(v4325)
  t709 = extract<55:48>(v4325)
  t710 = extract<47:40>(v4325)
  t711 = extract<39:32>(v4325)
  t712 = extract<31:24>(v4325)
  t713 = extract<23:16>(v4325)
  t714 = extract<15:8>(v4325)
  t715 = (v4315 << 0x13)
  t716 = (v4374 ^ v4315)
  t717 = extract<63:56>(v4416)
  t718 = extract<55:48>(v4416)
  t719 = extract<47:40>(v4416)
  t720 = extract<39:32>(v4416)
  t721 = extract<31:24>(v4416)
  t722 = extract<23:16>(v4416)
  t723 = extract<15:8>(v4416)
  t724 = extract<63:56>(v4442)
  t725 = extract<55:48>(v4442)
  t726 = extract<47:40>(v4442)
  t727 = extract<39:32>(v4442)
  t728 = extract<31:24>(v4442)
  t729 = extract<23:16>(v4442)
  t730 = extract<15:8>(v4442)
  t731 = ~(v4382)
  t732 = extract<63:56>(v4490)
  t733 = extract<55:48>(v4490)
  t734 = extract<47:40>(v4490)
  t735 = extract<39:32>(v4490)
  t736 = extract<31:24>(v4489)
  t737 = extract<23:16>(v4489)
  t738 = extract<15:8>(v4489)
  t739 = extract<63:56>(v4519)
  t740 = extract<55:48>(v4519)
  t741 = extract<47:40>(v4519)
  t742 = extract<39:32>(v4519)
  t743 = extract<31:24>(v4519)
  t744 = extract<23:16>(v4519)
  t745 = extract<15:8>(v4519)
  t746 = extract<63:56>(v4534)
  t747 = extract<55:48>(v4534)
  t748 = extract<47:40>(v4534)
  t749 = extract<39:32>(v4534)
  t750 = extract<31:24>(v4534)
  t751 = extract<23:16>(v4534)
  t752 = extract<15:8>(v4534)
  t753 = extract<63:56>(v4553)
  t754 = extract<55:48>(v4553)
  t755 = extract<47:40>(v4553)
  t756 = extract<39:32>(v4553)
  t757 = extract<31:24>(v4553)
  t758 = extract<23:16>(v4553)
  t759 = extract<15:8>(v4553)
  t760 = extract<31:0>(v4574)
  t761 = (v4578 & 0xfffffc)
  t762 = (v4589 & 0xffffff)
  t763 = extract<31:0>(v4613)
  t764 = (v4620 & 0xffffff)
  t765 = (v4581 - v4594)
  t766 = extract<31:0>(v4646)
  t767 = extract<31:0>((v4649 + v4613))
  t768 = (v4657 & 0xffffff)
  t769 = extract<31:0>(v4693)
  t770 = (v4623 - v4676)
  t771 = (v4648 & 0xffffff)
  t772 = (extract<31:0>(v4740) & extract<31:0>(v4646))
  t773 = (v4742 | extract<31:0>(v4724))
  t774 = (v4750 + v4700)
  t775 = (v4951 & 0xffffff)
  t776 = (v4581 - v4956)
  t777 = extract<31:0>(v5001)
  t778 = (extract<31:0>(v4613) + v5003)
  t779 = (v5012 & 0xffffff)
  t780 = (v4623 - v5023)
  t781 = (v5003 & 0xffffff)
  t782 = (extract<31:0>(v5094) & extract<31:0>(v5001))
  t783 = (v5096 | extract<31:0>(v5078))
  t784 = (v5104 + v5054)
  t785 = (v5153 & 0x3ffff)
  t786 = (extract<31:0>(v3362) >> 0x12)
  t787 = extract<31:0>(v5265)
  t788 = (v5273 << 0x12)
  t789 = (v5282 | v5193)
  t790 = extract<31:24>(v5290)
  t791 = extract<23:16>(v5290)
  t792 = extract<15:8>(v5290)
  t793 = extract<63:56>(v6110)
  t794 = extract<55:48>(v6110)
  t795 = extract<47:40>(v6110)
  t796 = extract<39:32>(v6110)
  t797 = extract<31:24>(v6110)
  t798 = extract<23:16>(v6110)
  t799 = extract<15:8>(v6110)
  t800 = extract<63:56>(v6228)
  t801 = extract<55:48>(v6228)
  t802 = extract<47:40>(v6228)
  t803 = extract<39:32>(v6228)
  t804 = extract<31:24>(v6228)
  t805 = extract<23:16>(v6228)
  t806 = extract<15:8>(v6228)
  t807 = (extract<31:0>(v6522) & 0x1)
  t808 = extract<63:56>(v6532)
  t809 = extract<55:48>(v6532)
  t810 = extract<47:40>(v6532)
  t811 = extract<39:32>(v6532)
  t812 = extract<31:24>(v6524)
  t813 = extract<23:16>(v6524)
  t814 = extract<15:8>(v6524)
  t815 = (((v6679 == 1) ? 0x1 : 0x0) & 0x1)
  t816 = zext<?>(v6730)
  t817 = (extract<31:0>(v6734) & v6731)
  t818 = extract<63:56>(v6755)
  t819 = extract<55:48>(v6755)
  t820 = extract<47:40>(v6755)
  t821 = extract<39:32>(v6755)
  t822 = extract<31:24>(v6755)
  t823 = extract<23:16>(v6755)
  t824 = extract<15:8>(v6755)
  t825 = extract<63:56>(v6953)
  t826 = extract<55:48>(v6953)
  t827 = extract<47:40>(v6953)
  t828 = extract<39:32>(v6953)
  t829 = extract<31:24>(v6953)
  t830 = extract<23:16>(v6953)
  t831 = extract<15:8>(v6953)
  t832 = extract<63:56>(v7033)
  t833 = extract<55:48>(v7033)
  t834 = extract<47:40>(v7033)
  t835 = extract<39:32>(v7033)
  t836 = extract<31:24>(v7033)
  t837 = extract<23:16>(v7033)
  t838 = extract<15:8>(v7033)
  t839 = extract<63:56>(v7148)
  t840 = extract<55:48>(v7148)
  t841 = extract<47:40>(v7148)
  t842 = extract<39:32>(v7148)
  t843 = extract<31:24>(v7148)
  t844 = extract<23:16>(v7148)
  t845 = extract<15:8>(v7148)
  t846 = extract<63:56>(v7101)
  t847 = extract<55:48>(v7101)
  t848 = extract<47:40>(v7101)
  t849 = extract<39:32>(v7101)
  t850 = extract<31:24>(v6736)
  t851 = extract<23:16>(v6736)
  t852 = extract<15:8>(v6736)
  t853 = extract<63:56>(v7273)
  t854 = extract<55:48>(v7273)
  t855 = extract<47:40>(v7273)
  t856 = extract<39:32>(v7273)
  t857 = extract<31:24>(v7273)
  t858 = extract<23:16>(v7273)
  t859 = extract<15:8>(v7273)
  t860 = extract<63:56>(v7435)
  t861 = extract<55:48>(v7435)
  t862 = extract<47:40>(v7435)
  t863 = extract<39:32>(v7435)
  t864 = extract<31:24>(v7435)
  t865 = extract<23:16>(v7435)
  t866 = extract<15:8>(v7435)
  t867 = ((((v4077 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)) & ((v3909 == 1) ? 0x1 : 0x0))
  t868 = zext<?>(v7568)
  t869 = (v7569 & 0x1)
  t870 = extract<63:56>(v7604)
  t871 = extract<55:48>(v7604)
  t872 = extract<47:40>(v7604)
  t873 = extract<39:32>(v7604)
  t874 = extract<31:24>(v7604)
  t875 = extract<23:16>(v7604)
  t876 = extract<15:8>(v7604)
  t877 = extract<31:0>(v6188)
  t878 = (v7647 & 0x2274fdc2)
  t879 = (v7650 + v7650)
  t880 = extract<31:0>((v7645 + v6188))
  t881 = (v7667 & 0x7fffffff)
  t882 = -(v7658)
  t883 = extract<31:0>((v7681 + v6188))
  t884 = (v7689 + 0x2274fdc2)
  t885 = (v7692 & 0x7fffffff)
  t886 = (extract<31:0>(v7722) & 0xa854f14)
  t887 = (v7672 - 0x2274fdc2)
  t888 = (v7701 - v7672)
  t889 = (extract<31:0>(v7713) + extract<31:0>(v7752))
  t890 = extract<31:0>((v7772 + v7780))
  t891 = (v7782 & 0x7fffffff)
  t892 = (v7782 - v7729)
  t893 = (v7795 - extract<31:0>(v7769))
  t894 = (0x7fffffff & v7804)
  t895 = (v7787 - 0x4542a78a)
  t896 = (v7771 & 0x7fffffff)
  t897 = (v7729 | extract<31:0>(v7769))
  t898 = (v7813 - v7787)
  t899 = extract<63:56>(v7911)
  t900 = extract<55:48>(v7911)
  t901 = extract<47:40>(v7911)
  t902 = extract<39:32>(v7911)
  t903 = extract<31:24>(v7911)
  t904 = extract<23:16>(v7911)
  t905 = extract<15:8>(v7911)
  t906 = extract<63:56>(v7924)
  t907 = extract<55:48>(v7924)
  t908 = extract<47:40>(v7924)
  t909 = extract<39:32>(v7924)
  t910 = extract<31:24>(v7924)
  t911 = extract<23:16>(v7924)
  t912 = extract<15:8>(v7924)
  t913 = extract<63:56>(v7937)
  t914 = extract<55:48>(v7937)
  t915 = extract<47:40>(v7937)
  t916 = extract<39:32>(v7937)
  t917 = extract<31:24>(v7937)
  t918 = extract<23:16>(v7937)
  t919 = extract<15:8>(v7937)
  t920 = extract<63:56>(v7950)
  t921 = extract<55:48>(v7950)
  t922 = extract<47:40>(v7950)
  t923 = extract<39:32>(v7950)
  t924 = extract<31:24>(v7950)
  t925 = extract<23:16>(v7950)
  t926 = extract<15:8>(v7950)
  t927 = extract<63:56>(v7963)
  t928 = extract<55:48>(v7963)
  t929 = extract<47:40>(v7963)
  t930 = extract<39:32>(v7963)
  t931 = extract<31:24>(v7963)
  t932 = extract<23:16>(v7963)
  t933 = extract<15:8>(v7963)
  t934 = extract<63:56>(v7504)
  t935 = extract<55:48>(v7504)
  t936 = extract<47:40>(v7504)
  t937 = extract<39:32>(v7504)
  t938 = extract<31:24>(v7504)
  t939 = extract<23:16>(v7504)
  t940 = extract<15:8>(v7504)
  t941 = extract<63:56>(v7623)
  t942 = extract<55:48>(v7623)
  t943 = extract<47:40>(v7623)
  t944 = extract<39:32>(v7623)
  t945 = extract<31:24>(v7623)
  t946 = extract<23:16>(v7623)
  t947 = extract<15:8>(v7623)
  t948 = extract<63:56>(v8011)
  t949 = extract<55:48>(v8011)
  t950 = extract<47:40>(v8011)
  t951 = extract<39:32>(v8011)
  t952 = extract<31:24>(v8011)
  t953 = extract<23:16>(v8011)
  t954 = extract<15:8>(v8011)
  t955 = (~((((((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0) | ((((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0) & ((v7890 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7844))) + (((((v7746 == 1) ? 0x1 : 0x0) & ((v7866 == 1) ? 0x1 : 0x0)) | ((v7853 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7837)))
  t956 = zext<?>(v8068)
  t957 = extract<63:56>(v8227)
  t958 = extract<55:48>(v8227)
  t959 = extract<47:40>(v8227)
  t960 = extract<39:32>(v8227)
  t961 = extract<31:24>(v8227)
  t962 = extract<23:16>(v8227)
  t963 = extract<15:8>(v8227)
  t964 = extract<63:56>(v8366)
  t965 = extract<55:48>(v8366)
  t966 = extract<47:40>(v8366)
  t967 = extract<39:32>(v8366)
  t968 = extract<31:24>(v8366)
  t969 = extract<23:16>(v8366)
  t970 = extract<15:8>(v8366)
  t971 = concat(v8001, v8002, v8003, v8004, v8005, v8006, v8007, v8008, v8014, v8015, v8016, v8017, v8018, v8019, v8020, v8021)
  t972 = extract<63:56>(v8643)
  t973 = extract<55:48>(v8643)
  t974 = extract<47:40>(v8643)
  t975 = extract<39:32>(v8643)
  t976 = extract<31:24>(v8643)
  t977 = extract<23:16>(v8643)
  t978 = extract<15:8>(v8643)
  t979 = extract<63:56>(v8673)
  t980 = extract<55:48>(v8673)
  t981 = extract<47:40>(v8673)
  t982 = extract<39:32>(v8673)
  t983 = extract<31:24>(v8673)
  t984 = extract<23:16>(v8673)
  t985 = extract<15:8>(v8673)
  t986 = extract<7:0>(v8815)
  t987 = (0x2 * extract<7:0>(v8815))
  t988 = (0x3 * extract<7:0>(v8815))
  t989 = (0x4 * extract<7:0>(v8815))
  t990 = (0x5 * extract<7:0>(v8815))
  t991 = (0x6 * extract<7:0>(v8815))
  t992 = (0x7 * extract<7:0>(v8815))
  t993 = (0x8 * extract<7:0>(v8815))
  t994 = (0x9 * extract<7:0>(v8815))
  t995 = (0xa * extract<7:0>(v8815))
  t996 = (0xb * extract<7:0>(v8815))
  t997 = (0xc * extract<7:0>(v8815))
  t998 = (0xd * extract<7:0>(v8815))
  t999 = (0xe * extract<7:0>(v8815))
  t1000 = (0xf * extract<7:0>(v8815))
  t1001 = (0x10 * extract<7:0>(v8815))
  t1002 = (0x11 * extract<7:0>(v8815))
  t1003 = (0x12 * extract<7:0>(v8815))
  t1004 = (0x13 * extract<7:0>(v8815))
  t1005 = (0x14 * extract<7:0>(v8815))
  t1006 = (0x15 * extract<7:0>(v8815))
  t1007 = (0x16 * extract<7:0>(v8815))
  t1008 = (0x17 * extract<7:0>(v8815))
  t1009 = (0x18 * extract<7:0>(v8815))
  t1010 = (0x19 * extract<7:0>(v8815))
  t1011 = (0x1a * extract<7:0>(v8815))
  t1012 = (0x1b * extract<7:0>(v8815))
  t1013 = (0x1c * extract<7:0>(v8815))
  t1014 = (0x1d * extract<7:0>(v8815))
  t1015 = (0x1e * extract<7:0>(v8815))
  t1016 = (0x1f * extract<7:0>(v8815))
  t1017 = (0x20 * extract<7:0>(v8815))
  t1018 = (0x21 * extract<7:0>(v8815))
  t1019 = (0x22 * extract<7:0>(v8815))
  t1020 = (0x23 * extract<7:0>(v8815))
  t1021 = (0x24 * extract<7:0>(v8815))
  t1022 = (0x25 * extract<7:0>(v8815))
  t1023 = (0x26 * extract<7:0>(v8815))
  t1024 = (0x27 * extract<7:0>(v8815))
  t1025 = (0x28 * extract<7:0>(v8815))
  t1026 = (0x29 * extract<7:0>(v8815))
  t1027 = (0x2a * extract<7:0>(v8815))
  t1028 = (0x2b * extract<7:0>(v8815))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ac0cfd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd1078: mov rbp, rsp
    rbp = v2770;

    // 0x141cd1082: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141cd108b: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141cd1093: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141cd1121: imul rax, rdx
    rax = v2975;

    // 0x141cd112f: imul rcx, rsi
    rcx = t1;

    // 0x141cd113d: mov rsi, rcx
    rsi = v2989;

    // 0x141cd1140: mov rdi, rcx
    rdi = v2989;

    // 0x141cd1143: xor rsi, rdx
    rsi = t2;

    // 0x141cd1146: imul rsi, rdx
    rsi = t3;

    // 0x141cd114a: mov rcx, rsi
    rcx = v3006;

    // 0x141cd114d: shr rcx, 0x3c
    rcx = t4;

    // 0x141cd1151: mov r13, rsi
    r13 = v3006;

    // 0x141cd1154: shr r13, 0x20
    r13 = t5;

    // 0x141cd1158: shr r13, cl
    r13 = t6;

    // 0x141cd1165: xor r13, rsi
    r13 = t7;

    // 0x141cd1168: imul r13, rdx
    r13 = t8;

    // 0x141cd1176: mov r8, rdi
    r8 = v2997;

    // 0x141cd1179: xor r8, rsi
    r8 = t9;

    // 0x141cd117c: imul r8, rsi
    r8 = t10;

    // 0x141cd1180: mov rcx, r8
    rcx = v3084;

    // 0x141cd1183: shr rcx, 0x3c
    rcx = t11;

    // 0x141cd1187: mov rax, r8
    rax = v3084;

    // 0x141cd118a: shr rax, 0x20
    rax = t12;

    // 0x141cd118e: shr rax, cl
    rax = t13;

    // 0x141cd119b: mov r11, rdi
    r11 = v2997;

    // 0x141cd11a2: xor r11, r9
    r11 = t14;

    // 0x141cd11a5: imul r11, r9
    r11 = t15;

    // 0x141cd11a9: mov rcx, r11
    rcx = v3135;

    // 0x141cd11ac: shr rcx, 0x3c
    rcx = t16;

    // 0x141cd11b0: mov rdx, r11
    rdx = v3135;

    // 0x141cd11b3: shr rdx, 0x20
    rdx = t17;

    // 0x141cd11b7: shr rdx, cl
    rdx = t18;

    // 0x141cd11ba: xor rax, r8
    rax = t19;

    // 0x141cd11bd: imul rax, rsi
    rax = t20;

    // 0x141cd11c1: xor rdx, r11
    rdx = t21;

    // 0x141cd11c4: imul rdx, r9
    rdx = t22;

    // 0x141cd11d2: mov r9, rdi
    r9 = v2997;

    // 0x141cd11d5: xor r9, rsi
    r9 = t23;

    // 0x141cd11d8: imul r9, rsi
    r9 = t24;

    // 0x141cd11dc: mov rcx, r9
    rcx = v3197;

    // 0x141cd11df: shr rcx, 0x3c
    rcx = t25;

    // 0x141cd11e3: mov r8, r9
    r8 = v3197;

    // 0x141cd11e6: shr r8, 0x20
    r8 = t26;

    // 0x141cd11ea: shr r8, cl
    r8 = t27;

    // 0x141cd11ed: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141cd120a: imul rdi, rcx
    rdi = t28;

    // 0x141cd1218: mov rbx, rdi
    rbx = v3243;

    // 0x141cd121b: mov r14, rdi
    r14 = v3243;

    // 0x141cd121e: xor rbx, r11
    rbx = t29;

    // 0x141cd1221: imul rbx, r11
    rbx = t30;

    // 0x141cd1225: mov rcx, rbx
    rcx = v3260;

    // 0x141cd1228: shr rcx, 0x3c
    rcx = t31;

    // 0x141cd122c: mov rdi, rbx
    rdi = v3260;

    // 0x141cd122f: shr rdi, 0x20
    rdi = t32;

    // 0x141cd1233: shr rdi, cl
    rdi = t33;

    // 0x141cd1236: xor r8, r9
    r8 = t34;

    // 0x141cd1239: imul r8, rsi
    r8 = t35;

    // 0x141cd123d: xor rdi, rbx
    rdi = t36;

    // 0x141cd1240: imul rdi, r11
    rdi = t37;

    // 0x141cd1244: mov rbx, rdi
    rbx = v3307;

    // 0x141cd1251: mov rsi, r14
    rsi = v3251;

    // 0x141cd1254: xor rsi, r9
    rsi = t38;

    // 0x141cd1257: imul rsi, r9
    rsi = t39;

    // 0x141cd125b: mov rcx, rsi
    rcx = v3324;

    // 0x141cd125e: shr rcx, 0x3c
    rcx = t40;

    // 0x141cd1262: mov r11, rsi
    r11 = v3324;

    // 0x141cd1265: shr r11, 0x20
    r11 = t41;

    // 0x141cd1269: shr r11, cl
    r11 = t42;

    // 0x141cd126c: xor r11, rsi
    r11 = t43;

    // 0x141cd1279: imul r10, qword ptr [r12 + 0x170]
    r10 = t44;

    // 0x141cd1282: imul r11, r9
    r11 = t45;

    // 0x141cd128a: xor rax, r13
    rax = t46;

    // 0x141cd128d: xor rdx, r13
    rdx = t47;

    // 0x141cd1290: xor r8, r13
    r8 = t48;

    // 0x141cd1293: xor r11, rdi
    r11 = t49;

    // 0x141cd12a5: sete sil
    rsi = t50;

    // 0x141cd12b0: setne r15b
    r15 = t51;

    // 0x141cd12c6: setne r9b
    r9 = t52;

    // 0x141cd12d1: sete sil
    rsi = t53;

    // 0x141cd12e2: xor rcx, rdx
    rcx = t54;

    // 0x141cd12e5: setne r8b
    r8 = t55;

    // 0x141cd12fd: xor rdx, rax
    rdx = t56;

    // 0x141cd1300: setne r8b
    r8 = t57;

    // 0x141cd130d: or rdx, rcx
    rdx = t58;

    // 0x141cd1310: sete al
    rax = t59;

    // 0x141cd1313: and esi, eax
    rsi = t60;

    // 0x141cd1323: mov r9, r14
    r9 = v3251;

    // 0x141cd132d: mov rdx, r14
    rdx = v3251;

    // 0x141cd1330: xor rdx, rax
    rdx = t61;

    // 0x141cd1333: imul rdx, rax
    rdx = t62;

    // 0x141cd1337: mov rcx, rdx
    rcx = v3597;

    // 0x141cd133a: shr rcx, 0x3c
    rcx = t63;

    // 0x141cd133e: mov r8, rdx
    r8 = v3597;

    // 0x141cd1341: shr r8, 0x20
    r8 = t64;

    // 0x141cd1345: shr r8, cl
    r8 = t65;

    // 0x141cd1348: xor r8, rdx
    r8 = t66;

    // 0x141cd134b: imul r8, rax
    r8 = t67;

    // 0x141cd134f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x141cd135b: xor r8, rbx
    r8 = t68;

    // 0x141cd1368: xor rcx, r8
    rcx = t69;

    // 0x141cd1380: xor r9, rdx
    r9 = t70;

    // 0x141cd1383: imul r9, rdx
    r9 = t71;

    // 0x141cd1387: mov rcx, r9
    rcx = v3699;

    // 0x141cd138a: shr rcx, 0x3c
    rcx = t72;

    // 0x141cd138e: mov r11, r9
    r11 = v3699;

    // 0x141cd1391: shr r11, 0x20
    r11 = t73;

    // 0x141cd1395: shr r11, cl
    r11 = t74;

    // 0x141cd1398: xor r11, r9
    r11 = t75;

    // 0x141cd139b: imul r11, rdx
    r11 = t76;

    // 0x141cd139f: xor r11, rbx
    r11 = t77;

    // 0x141cd13ac: xor rcx, r11
    rcx = t78;

    // 0x141cd13b6: setne r14b
    r14 = t79;

    // 0x141cd13ba: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141cd13cc: mov r11, rbx
    r11 = v3768;

    // 0x141cd13cf: xor r11, r9
    r11 = t80;

    // 0x141cd13d2: imul r11, r9
    r11 = t81;

    // 0x141cd13d6: mov rcx, r11
    rcx = v3781;

    // 0x141cd13d9: shr rcx, 0x3c
    rcx = t82;

    // 0x141cd13dd: mov rdx, r11
    rdx = v3781;

    // 0x141cd13e0: shr rdx, 0x20
    rdx = t83;

    // 0x141cd13e4: shr rdx, cl
    rdx = t84;

    // 0x141cd13e7: xor rdx, r11
    rdx = t85;

    // 0x141cd13ea: imul rdx, r9
    rdx = t86;

    // 0x141cd13f8: mov r11, rbx
    r11 = v3768;

    // 0x141cd13fb: xor r11, r9
    r11 = t87;

    // 0x141cd13fe: imul r11, r9
    r11 = t88;

    // 0x141cd1402: mov rcx, r11
    rcx = v3832;

    // 0x141cd1405: shr rcx, 0x3c
    rcx = t89;

    // 0x141cd1410: mov r12, r11
    r12 = v3832;

    // 0x141cd1413: shr r12, 0x20
    r12 = t90;

    // 0x141cd1417: shr r12, cl
    r12 = t91;

    // 0x141cd141a: xor r12, r11
    r12 = t92;

    // 0x141cd141d: imul r12, r9
    r12 = t93;

    // 0x141cd1421: mov r8, qword ptr [rbp - 0x50]
    r8 = v2881;

    // 0x141cd142b: xor r12, rdx
    r12 = t94;

    // 0x141cd143b: sete dil
    rdi = t95;

    // 0x141cd144d: mov r11, rbx
    r11 = v3768;

    // 0x141cd1457: xor r11, r9
    r11 = t96;

    // 0x141cd145a: imul r11, r9
    r11 = t97;

    // 0x141cd145e: mov rcx, r11
    rcx = v3939;

    // 0x141cd1461: shr rcx, 0x3c
    rcx = t98;

    // 0x141cd1465: mov r12, r11
    r12 = v3939;

    // 0x141cd1468: shr r12, 0x20
    r12 = t99;

    // 0x141cd146c: shr r12, cl
    r12 = t100;

    // 0x141cd146f: xor r12, r11
    r12 = t101;

    // 0x141cd1472: imul r12, r9
    r12 = t102;

    // 0x141cd1476: xor r12, rdx
    r12 = t103;

    // 0x141cd148d: sete sil
    rsi = t104;

    // 0x141cd149f: xor rbx, r9
    rbx = t105;

    // 0x141cd14a2: imul rbx, r9
    rbx = t106;

    // 0x141cd14a6: mov rcx, rbx
    rcx = v4022;

    // 0x141cd14a9: shr rcx, 0x3c
    rcx = t107;

    // 0x141cd14ad: mov r12, rbx
    r12 = v4022;

    // 0x141cd14b0: shr r12, 0x20
    r12 = t108;

    // 0x141cd14b4: shr r12, cl
    r12 = t109;

    // 0x141cd14b7: xor r12, rbx
    r12 = t110;

    // 0x141cd14ba: imul r12, r9
    r12 = t111;

    // 0x141cd14be: xor r12, rdx
    r12 = t112;

    // 0x141cd14ce: sete r9b
    r9 = t113;

    // 0x141cd14d6: or r14b, byte ptr [rbp - 0x28]
    r14 = t114;

    // 0x141cd14dd: or r15b, cl
    r15 = t51;

    // 0x141cd14e0: or r15b, r14b
    r15 = t115;

    // 0x141cd14e5: and al, r15b
    rax = t116;

    // 0x141cd14e8: and sil, dil
    rsi = t117;

    // 0x141cd14eb: and sil, r9b
    rsi = t118;

    // 0x141cd14ee: movzx ecx, sil
    rcx = t119;

    // 0x141cd14f2: and ecx, r8d
    rcx = t120;

    // 0x141cd1507: or rcx, rdx
    rcx = t121;

    // 0x141cd1511: movzx eax, al
    rax = t122;

    // 0x141cd1518: or rax, rcx
    rax = t123;

    // 0x141cd1525: imul rcx, rax
    rcx = t124;

    // 0x141cd1533: add rdx, rcx
    rdx = t125;

    // 0x141cd1536: mov rdi, rdx
    rdi = v4220;

    // 0x141cd1543: imul rdx, rax
    rdx = t126;

    // 0x141cd1547: mov r14, qword ptr [rbp - 0x80]
    r14 = v2807;

    // 0x141cd1554: mov eax, r10d
    rax = t127;

    // 0x141cd1557: shl eax, cl
    rax = t128;

    // 0x141cd1563: add rcx, rdx
    rcx = t129;

    // 0x141cd1566: mov r8, rcx
    r8 = v4268;

    // 0x141cd1569: xor eax, r10d
    rax = t130;

    // 0x141cd156f: mov rbx, r14
    rbx = v4236;

    // 0x141cd1578: mov edx, eax
    rdx = t130;

    // 0x141cd157a: shr edx, cl
    rdx = t131;

    // 0x141cd157c: xor edx, eax
    rdx = t132;

    // 0x141cd157e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x141cd1585: imul rdi, qword ptr [rsi + 0x120]
    rdi = t133;

    // 0x141cd15ab: mov edi, edx
    rdi = t132;

    // 0x141cd15ad: shl edi, cl
    rdi = t134;

    // 0x141cd15af: xor edi, edx
    rdi = t135;

    // 0x141cd15b1: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x141cd15bb: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x141cd15c9: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x141cd15d7: mov rax, qword ptr [rsi + 0xf0]
    rax = v2406;

    // 0x141cd15e5: mov rax, qword ptr [rsi + 0x100]
    rax = v2055;

    // 0x141cd160c: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x141cd161d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3043;

    // 0x141cd1625: not edi
    rdi = t136;

    // 0x141cd1638: imul rax, rdi
    rax = t137;

    // 0x141cd163c: mov rdx, r10
    rdx = v3362;

    // 0x141cd163f: add rdx, rax
    rdx = t138;

    // 0x141cd1642: imul rdx, qword ptr [rbp - 0x58]
    rdx = t139;

    // 0x141cd164e: sub rax, rdx
    rax = t140;

    // 0x141cd1658: add rcx, rax
    rcx = t141;

    // 0x141cd166c: imul r8, qword ptr [rbp - 0x48]
    r8 = t142;

    // 0x141cd1671: mov r13d, r8d
    r13 = t143;

    // 0x141cd1674: and r13d, 0xfffffc
    r13 = t144;

    // 0x141cd167b: lea edx, [rsi + r8]
    rdx = t145;

    // 0x141cd1684: and edx, eax
    rdx = t146;

    // 0x141cd1686: mov r11, rsi
    r11 = v4487;

    // 0x141cd168d: mov rdi, r8
    rdi = v4574;

    // 0x141cd1690: shr rdi, 0x18
    rdi = t147;

    // 0x141cd1694: mov r14d, edi
    r14 = t148;

    // 0x141cd1697: and r14d, eax
    r14 = t149;

    // 0x141cd16a0: seta r12b
    r12 = t150;

    // 0x141cd16a4: add r11d, r12d
    r11 = t151;

    // 0x141cd16a7: lea r9d, [r11 + rdi]
    r9 = t152;

    // 0x141cd16ab: mov ecx, r9d
    rcx = t152;

    // 0x141cd16ae: shl r9, 0x18
    r9 = t153;

    // 0x141cd16b2: or r9, rdx
    r9 = t154;

    // 0x141cd16b5: and ecx, eax
    rcx = t155;

    // 0x141cd16bb: mov rdx, r8
    rdx = v4574;

    // 0x141cd16be: shr rdx, 0x30
    rdx = t156;

    // 0x141cd16c2: add esi, edx
    rsi = t157;

    // 0x141cd16c9: seta al
    rax = t158;

    // 0x141cd16d5: sete cl
    rcx = t159;

    // 0x141cd16d8: and ecx, r12d
    rcx = t160;

    // 0x141cd16db: or ecx, eax
    rcx = t161;

    // 0x141cd16dd: add ecx, esi
    rcx = t162;

    // 0x141cd16df: shl rcx, 0x30
    rcx = t163;

    // 0x141cd16ed: and r9, rax
    r9 = t164;

    // 0x141cd16f0: or r9, rcx
    r9 = t165;

    // 0x141cd16fa: sub rax, r9
    rax = t166;

    // 0x141cd16fd: mov r11, qword ptr [rbp - 0x38]
    r11 = v2911;

    // 0x141cd1701: imul rax, r11
    rax = v4792;

    // 0x141cd1723: mov r12, rbx
    r12 = v4288;

    // 0x141cd1736: imul r9, r11
    r9 = v4838;

    // 0x141cd173d: mov rax, qword ptr [rbp - 0x18]
    rax = v2935;

    // 0x141cd1751: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4870;

    // 0x141cd1776: mov r15, qword ptr [rbp - 0x40]
    r15 = v2805;

    // 0x141cd1780: imul r11, qword ptr [rbp - 0x50]
    r11 = v4909;

    // 0x141cd1796: lea esi, [rax + r8]
    rsi = t167;

    // 0x141cd179f: and esi, ebx
    rsi = t168;

    // 0x141cd17a1: mov r9, rax
    r9 = v4949;

    // 0x141cd17a4: mov r11, rax
    r11 = v4949;

    // 0x141cd17b7: seta al
    rax = t169;

    // 0x141cd17ba: add r9d, eax
    r9 = t170;

    // 0x141cd17bd: add edi, r9d
    rdi = t171;

    // 0x141cd17c0: mov r8d, edi
    r8 = t171;

    // 0x141cd17c3: and r8d, ebx
    r8 = t172;

    // 0x141cd17c6: shl rdi, 0x18
    rdi = t173;

    // 0x141cd17ca: or rdi, rsi
    rdi = t174;

    // 0x141cd17cd: mov rsi, r11
    rsi = v4966;

    // 0x141cd17d4: add esi, edx
    rsi = t175;

    // 0x141cd17db: seta dl
    rdx = t176;

    // 0x141cd17e8: sete r8b
    r8 = t177;

    // 0x141cd17ec: and r8d, eax
    r8 = t178;

    // 0x141cd17ef: or r8d, edx
    r8 = t179;

    // 0x141cd17f2: add r8d, esi
    r8 = t180;

    // 0x141cd17ff: and rdi, rax
    rdi = t181;

    // 0x141cd1802: shl r8, 0x30
    r8 = t182;

    // 0x141cd1806: or rdi, r8
    rdi = t183;

    // 0x141cd180e: lea eax, [rcx + r10]
    rax = t184;

    // 0x141cd1812: mov ebx, eax
    rbx = t184;

    // 0x141cd1814: sub eax, edx
    rax = t184;

    // 0x141cd1816: sub eax, edx
    rax = t184;

    // 0x141cd1823: and ebx, esi
    rbx = t185;

    // 0x141cd1825: and eax, esi
    rax = t186;

    // 0x141cd182e: mov rsi, r14
    rsi = v5201;

    // 0x141cd1831: sub rsi, rdi
    rsi = t187;

    // 0x141cd1834: mov r11, qword ptr [rbp - 0x38]
    r11 = v2911;

    // 0x141cd1838: imul rsi, r11
    rsi = v5205;

    // 0x141cd183f: shr r10d, 0x12
    r10 = t188;

    // 0x141cd184f: adc r10w, cx
    r10 = t189;

    // 0x141cd1853: sub r10d, edx
    r10 = t190;

    // 0x141cd1856: shl r10d, 0x12
    r10 = t191;

    // 0x141cd185a: or r10d, eax
    r10 = t192;

    // 0x141cd186e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2935;

    // 0x141cd1872: mov rdx, rsi
    rdx = v5314;

    // 0x141cd188f: mov rdi, r15
    rdi = v4917;

    // 0x141cd1898: mov r10, rdx
    r10 = v5348;

    // 0x141cd189f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2881;

    // 0x141cd18ac: imul rax, rcx
    rax = v5328;

    // 0x141cd1913: imul rdx, rcx
    rdx = v5497;

    // 0x141cd194c: mov rax, rdi
    rax = v5338;

    // 0x141cd196f: mov r9, qword ptr [rbp - 0x58]
    r9 = v3555;

    // 0x141cd1973: imul rdi, r9
    rdi = t193;

    // 0x141cd197a: add rcx, rdi
    rcx = t194;

    // 0x141cd197d: sub r14, rdi
    r14 = t195;

    // 0x141cd1990: sub rsi, rdi
    rsi = t196;

    // 0x141cd1993: mov rdi, r14
    rdi = v5618;

    // 0x141cd1996: mov rdx, r11
    rdx = v5213;

    // 0x141cd1999: imul rdi, r11
    rdi = v5651;

    // 0x141cd199d: sub rsi, rdi
    rsi = t197;

    // 0x141cd19aa: add r8, rsi
    r8 = t198;

    // 0x141cd19ad: add rcx, rdi
    rcx = t199;

    // 0x141cd19b0: sub r14, rdi
    r14 = t200;

    // 0x141cd19b3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2837;

    // 0x141cd19b7: imul r8, rbx
    r8 = v5669;

    // 0x141cd19bb: add rcx, r8
    rcx = t201;

    // 0x141cd19be: sub r14, r8
    r14 = t202;

    // 0x141cd19ce: mov r11, qword ptr [rbp - 0x88]
    r11 = v4403;

    // 0x141cd19e9: mov r10, qword ptr [rbp - 0x98]
    r10 = v4429;

    // 0x141cd1a01: add rdi, rsi
    rdi = v5755;

    // 0x141cd1a12: imul rdi, rbx
    rdi = v5763;

    // 0x141cd1a16: add rdi, rsi
    rdi = v5777;

    // 0x141cd1a19: imul r14, r13
    r14 = v5707;

    // 0x141cd1a3e: imul rcx, r9
    rcx = t203;

    // 0x141cd1a42: mov r8, r9
    r8 = v5596;

    // 0x141cd1a55: sub rdi, rcx
    rdi = t204;

    // 0x141cd1a62: add rsi, rdi
    rsi = t205;

    // 0x141cd1a7f: imul rsi, rdx
    rsi = v5864;

    // 0x141cd1a83: mov r14, rdx
    r14 = v5653;

    // 0x141cd1a96: lea r10, [rcx + rsi]
    r10 = t206;

    // 0x141cd1a9a: sub rax, r10
    rax = t207;

    // 0x141cd1a9d: add r9, rax
    r9 = t208;

    // 0x141cd1aa0: sub rdi, rcx
    rdi = t209;

    // 0x141cd1aa3: sub rdi, rsi
    rdi = t210;

    // 0x141cd1aa6: lea rax, [r10 + rbp]
    rax = t211;

    // 0x141cd1aaa: add rax, -0x178
    rax = t212;

    // 0x141cd1ab0: imul r9, rbx
    r9 = v5924;

    // 0x141cd1ab4: add rax, r9
    rax = t213;

    // 0x141cd1ab7: sub rdi, r9
    rdi = t214;

    // 0x141cd1ac4: add rsi, rdi
    rsi = t215;

    // 0x141cd1ac7: mov rcx, r11
    rcx = v5724;

    // 0x141cd1aca: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4442;

    // 0x141cd1ace: sub rcx, rdx
    rcx = t216;

    // 0x141cd1ade: add rdi, rcx
    rdi = t217;

    // 0x141cd1aeb: add r9, rdi
    r9 = t218;

    // 0x141cd1afb: add rdi, rcx
    rdi = t219;

    // 0x141cd1afe: imul r9, r14
    r9 = v6019;

    // 0x141cd1b02: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5348;

    // 0x141cd1b06: sub rcx, rdx
    rcx = t220;

    // 0x141cd1b09: lea r10, [r9 + rdx]
    r10 = t221;

    // 0x141cd1b0d: sub rcx, r9
    rcx = t222;

    // 0x141cd1b10: sub rdi, r9
    rdi = t223;

    // 0x141cd1b13: imul rcx, rbx
    rcx = v6060;

    // 0x141cd1b17: add r10, rcx
    r10 = t224;

    // 0x141cd1b1a: sub rdi, rcx
    rdi = t225;

    // 0x141cd1b27: add r9, rdi
    r9 = t226;

    // 0x141cd1b2a: imul r9, r13
    r9 = v6098;

    // 0x141cd1b2e: add r9, r10
    r9 = t227;

    // 0x141cd1b3b: mov r10, qword ptr [rbp - 0x70]
    r10 = v2997;

    // 0x141cd1b3f: xor r10, rdi
    r10 = t228;

    // 0x141cd1b42: imul r10, rdi
    r10 = t229;

    // 0x141cd1b46: mov rcx, r10
    rcx = v6129;

    // 0x141cd1b49: shr rcx, 0x3c
    rcx = t230;

    // 0x141cd1b4d: mov r11, r10
    r11 = v6129;

    // 0x141cd1b50: shr r11, 0x20
    r11 = t231;

    // 0x141cd1b54: shr r11, cl
    r11 = t232;

    // 0x141cd1b57: imul rsi, r13
    rsi = v5980;

    // 0x141cd1b5f: xor r11, r10
    r11 = t233;

    // 0x141cd1b62: imul r11, rdi
    r11 = t234;

    // 0x141cd1b66: mov rdx, r11
    rdx = v6180;

    // 0x141cd1b73: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3768;

    // 0x141cd1b7a: mov rsi, r13
    rsi = v6188;

    // 0x141cd1b7d: xor rsi, rax
    rsi = t235;

    // 0x141cd1b80: imul rsi, rax
    rsi = t236;

    // 0x141cd1b84: mov rcx, rsi
    rcx = v6199;

    // 0x141cd1b87: shr rcx, 0x3c
    rcx = t237;

    // 0x141cd1b8b: mov rdi, rsi
    rdi = v6199;

    // 0x141cd1b8e: shr rdi, 0x20
    rdi = t238;

    // 0x141cd1b92: shr rdi, cl
    rdi = t239;

    // 0x141cd1b95: xor rdx, qword ptr [rbp - 0x68]
    rdx = t240;

    // 0x141cd1b9d: xor rdi, rsi
    rdi = t241;

    // 0x141cd1ba0: imul rdi, rax
    rdi = t242;

    // 0x141cd1bae: mov r9, r13
    r9 = v6188;

    // 0x141cd1bb1: xor r9, rsi
    r9 = t243;

    // 0x141cd1bb4: imul r9, rsi
    r9 = t244;

    // 0x141cd1bb8: mov rcx, r9
    rcx = v6268;

    // 0x141cd1bbb: shr rcx, 0x3c
    rcx = t245;

    // 0x141cd1bbf: mov rax, r9
    rax = v6268;

    // 0x141cd1bc2: shr rax, 0x20
    rax = t246;

    // 0x141cd1bc6: shr rax, cl
    rax = t247;

    // 0x141cd1bc9: xor rax, r9
    rax = t248;

    // 0x141cd1bcc: imul rax, rsi
    rax = t249;

    // 0x141cd1bd0: xor rdi, rax
    rdi = t250;

    // 0x141cd1bdd: xor rsi, rdi
    rsi = t251;

    // 0x141cd1bea: mov r10, r13
    r10 = v6188;

    // 0x141cd1bed: xor r10, r9
    r10 = t252;

    // 0x141cd1bf0: imul r10, r9
    r10 = t253;

    // 0x141cd1bf4: mov rcx, r10
    rcx = v6335;

    // 0x141cd1bf7: shr rcx, 0x3c
    rcx = t254;

    // 0x141cd1bfb: mov rdi, r10
    rdi = v6335;

    // 0x141cd1bfe: shr rdi, 0x20
    rdi = t255;

    // 0x141cd1c02: shr rdi, cl
    rdi = t256;

    // 0x141cd1c05: xor rdi, r10
    rdi = t257;

    // 0x141cd1c08: imul rdi, r9
    rdi = t258;

    // 0x141cd1c0c: xor rdi, rax
    rdi = t259;

    // 0x141cd1c19: mov r10, r13
    r10 = v6188;

    // 0x141cd1c1c: xor r10, r9
    r10 = t260;

    // 0x141cd1c1f: imul r10, r9
    r10 = t261;

    // 0x141cd1c23: mov rcx, r10
    rcx = v6393;

    // 0x141cd1c26: shr rcx, 0x3c
    rcx = t262;

    // 0x141cd1c2a: mov r11, r10
    r11 = v6393;

    // 0x141cd1c2d: shr r11, 0x20
    r11 = t263;

    // 0x141cd1c31: shr r11, cl
    r11 = t264;

    // 0x141cd1c3e: xor rcx, rdi
    rcx = t265;

    // 0x141cd1c41: or rcx, rsi
    rcx = t266;

    // 0x141cd1c44: xor r11, r10
    r11 = t267;

    // 0x141cd1c47: imul r11, r9
    r11 = t268;

    // 0x141cd1c4b: xor r11, rax
    r11 = t269;

    // 0x141cd1c58: xor r9, r11
    r9 = t270;

    // 0x141cd1c65: add rdi, rdx
    rdi = t271;

    // 0x141cd1c68: imul rdi, r8
    rdi = t272;

    // 0x141cd1c80: sub rsi, rdi
    rsi = t273;

    // 0x141cd1c83: imul rsi, rdx
    rsi = v6501;

    // 0x141cd1c87: or r9, rcx
    r9 = t274;

    // 0x141cd1c8f: sete cl
    rcx = t275;

    // 0x141cd1c92: and ecx, r14d
    rcx = t276;

    // 0x141cd1c95: mov r14, rcx
    r14 = v6525;

    // 0x141cd1ca2: mov r10, r13
    r10 = v6188;

    // 0x141cd1ca5: xor r10, r9
    r10 = t277;

    // 0x141cd1ca8: imul r10, r9
    r10 = t278;

    // 0x141cd1cac: mov rcx, r10
    rcx = v6545;

    // 0x141cd1caf: shr rcx, 0x3c
    rcx = t279;

    // 0x141cd1cb3: mov r11, r10
    r11 = v6545;

    // 0x141cd1cb6: shr r11, 0x20
    r11 = t280;

    // 0x141cd1cba: shr r11, cl
    r11 = t281;

    // 0x141cd1cbd: xor r11, r10
    r11 = t282;

    // 0x141cd1cc0: imul r11, r9
    r11 = t283;

    // 0x141cd1cc4: xor r11, rax
    r11 = t284;

    // 0x141cd1cc7: add rsi, rdi
    rsi = t285;

    // 0x141cd1cca: sub r11, rsi
    r11 = t286;

    // 0x141cd1cd7: add rax, r11
    rax = t287;

    // 0x141cd1cda: imul rax, r14
    rax = t288;

    // 0x141cd1ce2: add rax, rsi
    rax = t289;

    // 0x141cd1ce8: mov rdx, r12
    rdx = v4826;

    // 0x141cd1ceb: mov rdi, rbx
    rdi = v5693;

    // 0x141cd1cfb: sub rsi, rax
    rsi = t290;

    // 0x141cd1d01: imul rsi, rcx
    rsi = v6656;

    // 0x141cd1d05: mov r8, rcx
    r8 = v6664;

    // 0x141cd1d08: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3748;

    // 0x141cd1d0f: or rcx, qword ptr [rbp - 0x108]
    rcx = t291;

    // 0x141cd1d16: sete bl
    rbx = t292;

    // 0x141cd1d19: and bl, dil
    rbx = t293;

    // 0x141cd1d26: mov r9, qword ptr [rbp - 0x110]
    r9 = v3251;

    // 0x141cd1d2d: xor r9, rdi
    r9 = t294;

    // 0x141cd1d30: imul r9, rdi
    r9 = t295;

    // 0x141cd1d34: mov rcx, r9
    rcx = v6701;

    // 0x141cd1d37: shr rcx, 0x3c
    rcx = t296;

    // 0x141cd1d3b: mov r10, r9
    r10 = v6701;

    // 0x141cd1d3e: shr r10, 0x20
    r10 = t297;

    // 0x141cd1d42: shr r10, cl
    r10 = t298;

    // 0x141cd1d45: movzx ecx, bl
    rcx = t299;

    // 0x141cd1d48: mov r11, qword ptr [rbp - 0x90]
    r11 = v3426;

    // 0x141cd1d4f: and r11d, ecx
    r11 = t300;

    // 0x141cd1d52: xor r10, r9
    r10 = t301;

    // 0x141cd1d55: imul r10, rdi
    r10 = t302;

    // 0x141cd1d59: xor r10, qword ptr [rbp - 0x78]
    r10 = t303;

    // 0x141cd1d61: mov rdi, r10
    rdi = v6755;

    // 0x141cd1d64: sub rdi, rax
    rdi = t304;

    // 0x141cd1d67: sub rdi, rsi
    rdi = t305;

    // 0x141cd1d74: mov r10, r13
    r10 = v6188;

    // 0x141cd1d77: xor r10, r9
    r10 = t306;

    // 0x141cd1d7a: imul r10, r9
    r10 = t307;

    // 0x141cd1d7e: mov rcx, r10
    rcx = v6802;

    // 0x141cd1d81: shr rcx, 0x3c
    rcx = t308;

    // 0x141cd1d85: mov r12, r10
    r12 = v6802;

    // 0x141cd1d88: shr r12, 0x20
    r12 = t309;

    // 0x141cd1d8c: shr r12, cl
    r12 = t310;

    // 0x141cd1d99: add rcx, rdi
    rcx = t311;

    // 0x141cd1d9c: xor r12, r10
    r12 = t312;

    // 0x141cd1d9f: imul r12, r9
    r12 = t313;

    // 0x141cd1da3: xor r12, qword ptr [rbp - 0xf8]
    r12 = t314;

    // 0x141cd1daa: imul rcx, r11
    rcx = t315;

    // 0x141cd1dae: lea rdi, [rsi + rcx]
    rdi = t316;

    // 0x141cd1db2: add rdi, rax
    rdi = t317;

    // 0x141cd1db5: mov r9, r12
    r9 = v6852;

    // 0x141cd1db8: sub r9, rax
    r9 = t318;

    // 0x141cd1dbb: sub r9, rsi
    r9 = t319;

    // 0x141cd1dbe: sub r9, rcx
    r9 = t320;

    // 0x141cd1dcb: sub rax, rdi
    rax = t321;

    // 0x141cd1dce: add rdi, qword ptr [rbp - 0xb8]
    rdi = t322;

    // 0x141cd1dd5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4159;

    // 0x141cd1ddc: imul rax, r10
    rax = v6901;

    // 0x141cd1de0: add rdi, rax
    rdi = t323;

    // 0x141cd1de3: sub r9, rax
    r9 = t324;

    // 0x141cd1df0: add rax, r9
    rax = t325;

    // 0x141cd1df3: imul rax, qword ptr [rbp - 0xc0]
    rax = t326;

    // 0x141cd1dfb: add rax, rdi
    rax = t327;

    // 0x141cd1e0f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x141cd1e13: sub rax, rsi
    rax = t328;

    // 0x141cd1e20: add rcx, rax
    rcx = t329;

    // 0x141cd1e23: imul rcx, qword ptr [rbp - 0x58]
    rcx = t330;

    // 0x141cd1e28: add rcx, rsi
    rcx = t331;

    // 0x141cd1e2b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4949;

    // 0x141cd1e32: sub rsi, rcx
    rsi = t332;

    // 0x141cd1e3f: add rax, rsi
    rax = t333;

    // 0x141cd1e42: or r14, qword ptr [rbp - 0x18]
    r14 = t334;

    // 0x141cd1e46: mov rsi, rax
    rsi = v7025;

    // 0x141cd1e49: imul rsi, r14
    rsi = t335;

    // 0x141cd1e4d: mov rbx, r14
    rbx = v7033;

    // 0x141cd1e54: sub r15, rcx
    r15 = t336;

    // 0x141cd1e57: sub r15, rsi
    r15 = t337;

    // 0x141cd1e64: add rdi, r15
    rdi = t338;

    // 0x141cd1e67: sub rax, rsi
    rax = t339;

    // 0x141cd1e6a: add rsi, rcx
    rsi = t340;

    // 0x141cd1e6d: mov rdx, r11
    rdx = v6737;

    // 0x141cd1e70: mov r14, r11
    r14 = v6737;

    // 0x141cd1e73: or r14, r8
    r14 = t341;

    // 0x141cd1e76: imul rdi, r14
    rdi = t342;

    // 0x141cd1e7a: sub rax, rdi
    rax = t343;

    // 0x141cd1e7d: add rsi, rdi
    rsi = t344;

    // 0x141cd1e8a: add rcx, rsi
    rcx = t345;

    // 0x141cd1e8d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4172;

    // 0x141cd1e94: imul rax, r9
    rax = t346;

    // 0x141cd1e98: add rcx, rax
    rcx = t347;

    // 0x141cd1eae: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4416;

    // 0x141cd1eb5: sub rax, rsi
    rax = t348;

    // 0x141cd1ec2: add rcx, rax
    rcx = t349;

    // 0x141cd1ec5: imul rcx, r8
    rcx = v7185;

    // 0x141cd1ec9: mov rdi, r8
    rdi = v6670;

    // 0x141cd1ed0: mov rax, qword ptr [rbp - 0x10]
    rax = v5348;

    // 0x141cd1ed4: sub rax, rsi
    rax = t350;

    // 0x141cd1ed7: sub rax, rcx
    rax = t351;

    // 0x141cd1eda: imul rax, r11
    rax = t352;

    // 0x141cd1ede: mov r8, r11
    r8 = v6737;

    // 0x141cd1ee8: add rax, rcx
    rax = t353;

    // 0x141cd1eeb: add rsi, rax
    rsi = t354;

    // 0x141cd1eee: neg rax
    rax = t355;

    // 0x141cd1ef1: imul rax, r9
    rax = t356;

    // 0x141cd1ef5: add rax, rsi
    rax = t357;

    // 0x141cd1efc: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3525;

    // 0x141cd1f03: or rsi, qword ptr [rbp - 0x160]
    rsi = t358;

    // 0x141cd1f0a: or rsi, rbx
    rsi = t359;

    // 0x141cd1f0d: or rsi, qword ptr [rbp - 0x168]
    rsi = t360;

    // 0x141cd1f1e: mov r11, qword ptr [rbp - 0x98]
    r11 = v4429;

    // 0x141cd1f25: add rax, r11
    rax = v7315;

    // 0x141cd1f28: imul rsi, rax
    rsi = t361;

    // 0x141cd1f3e: sub rcx, rsi
    rcx = t362;

    // 0x141cd1f4b: add rdx, rcx
    rdx = t363;

    // 0x141cd1f4e: imul rdx, rdi
    rdx = v7347;

    // 0x141cd1f52: lea rcx, [rsi + rdx]
    rcx = t364;

    // 0x141cd1f56: mov rdi, rsi
    rdi = v7327;

    // 0x141cd1f59: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5726;

    // 0x141cd1f60: sub rbx, rcx
    rbx = t365;

    // 0x141cd1f6d: add rsi, rbx
    rsi = t366;

    // 0x141cd1f70: sub rax, rdi
    rax = t367;

    // 0x141cd1f73: sub rax, rdx
    rax = t368;

    // 0x141cd1f76: imul rsi, r8
    rsi = t369;

    // 0x141cd1f7a: sub rax, rsi
    rax = t370;

    // 0x141cd1f7d: add rsi, rcx
    rsi = t371;

    // 0x141cd1f8a: add rcx, rsi
    rcx = t372;

    // 0x141cd1f8d: mov rsi, r9
    rsi = v7142;

    // 0x141cd1f90: imul rax, r9
    rax = t373;

    // 0x141cd1f94: add rcx, rax
    rcx = t374;

    // 0x141cd1f9b: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3226;

    // 0x141cd1fa2: imul r14, rdx
    r14 = t375;

    // 0x141cd1fb0: imul rax, r14
    rax = t376;

    // 0x141cd1fb4: add rax, rdx
    rax = t377;

    // 0x141cd1fb7: mov rcx, rax
    rcx = v7466;

    // 0x141cd1fbd: sub rax, rdx
    rax = t378;

    // 0x141cd1fca: imul r9, r14
    r9 = t379;

    // 0x141cd1fce: add r9, rax
    r9 = t380;

    // 0x141cd1fd1: imul r9, rsi
    r9 = t381;

    // 0x141cd1fd5: add r9, rcx
    r9 = t382;

    // 0x141cd1fd8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4468;

    // 0x141cd1ff0: mov r15, qword ptr [rbp - 0x120]
    r15 = v4455;

    // 0x141cd200a: mov al, byte ptr [rbp - 1]
    rax = t383;

    // 0x141cd200d: and al, byte ptr [rbp - 2]
    rax = t384;

    // 0x141cd2010: and al, byte ptr [rbp - 3]
    rax = t385;

    // 0x141cd2013: movzx eax, al
    rax = t386;

    // 0x141cd2016: and eax, dword ptr [rbp - 0x50]
    rax = t387;

    // 0x141cd2019: or rax, r10
    rax = t388;

    // 0x141cd201c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4192;

    // 0x141cd2020: or rdx, rax
    rdx = t389;

    // 0x141cd2027: imul rdx, rcx
    rdx = t390;

    // 0x141cd202b: add rdx, qword ptr [rbp - 0xe8]
    rdx = t391;

    // 0x141cd2036: adc r15, qword ptr [rbp - 0x30]
    r15 = t392;

    // 0x141cd2044: imul r14, qword ptr [rbp - 0x130]
    r14 = t393;

    // 0x141cd204c: add r14, qword ptr [rbp - 0x128]
    r14 = t394;

    // 0x141cd2058: mov eax, r13d
    rax = t395;

    // 0x141cd205b: and eax, esi
    rax = t396;

    // 0x141cd205d: add eax, eax
    rax = t397;

    // 0x141cd205f: lea edi, [rsi + r13]
    rdi = t398;

    // 0x141cd2068: and edi, ebx
    rdi = t399;

    // 0x141cd206a: neg eax
    rax = t400;

    // 0x141cd206c: lea r11d, [rax + r13]
    r11 = t401;

    // 0x141cd2070: add r11d, 0x2274fdc2
    r11 = t402;

    // 0x141cd2077: and r11d, ebx
    r11 = t403;

    // 0x141cd207a: mov rdx, r13
    rdx = v6188;

    // 0x141cd207d: mov r10, r13
    r10 = v6188;

    // 0x141cd2080: shr rdx, 0x1f
    rdx = t404;

    // 0x141cd2084: mov rcx, r13
    rcx = v6188;

    // 0x141cd2087: shr rcx, 0x1e
    rcx = t405;

    // 0x141cd208b: and ecx, 0xa854f14
    rcx = t406;

    // 0x141cd2095: setb al
    rax = t407;

    // 0x141cd209d: seta sil
    rsi = t408;

    // 0x141cd20a1: add edx, eax
    rdx = t409;

    // 0x141cd20a9: lea r8d, [rdx + r13]
    r8 = t410;

    // 0x141cd20ad: mov edi, r8d
    rdi = t410;

    // 0x141cd20b0: and edi, ebx
    rdi = t411;

    // 0x141cd20b2: sub r8d, ecx
    r8 = t412;

    // 0x141cd20b5: sub r8d, esi
    r8 = t413;

    // 0x141cd20b8: and ebx, r8d
    rbx = t414;

    // 0x141cd20bb: shl r8, 0x1f
    r8 = t415;

    // 0x141cd20bf: or r11, r8
    r11 = t416;

    // 0x141cd20c2: mov r8, r10
    r8 = v7711;

    // 0x141cd20c5: shr r8, 0x3e
    r8 = t417;

    // 0x141cd20c9: shr r10, 0x3d
    r10 = t418;

    // 0x141cd20d0: setb r13b
    r13 = t419;

    // 0x141cd20da: sete dl
    rdx = t420;

    // 0x141cd20dd: and al, dl
    rax = t421;

    // 0x141cd20df: or al, r13b
    rax = t422;

    // 0x141cd20e2: or ecx, esi
    rcx = t423;

    // 0x141cd20e4: sete cl
    rcx = t424;

    // 0x141cd20e7: and sil, cl
    rsi = t425;

    // 0x141cd20ec: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x141cd20f3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6953;

    // 0x141cd20fb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7148;

    // 0x141cd2103: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7273;

    // 0x141cd210e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7435;

    // 0x141cd2119: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4325;

    // 0x141cd2127: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4340;

    // 0x141cd2143: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7604;

    // 0x141cd214e: seta cl
    rcx = t426;

    // 0x141cd2151: or cl, sil
    rcx = t427;

    // 0x141cd2154: add cl, r10b
    rcx = t428;

    // 0x141cd2157: add al, r8b
    rax = t429;

    // 0x141cd215a: not cl
    rcx = t430;

    // 0x141cd215c: add cl, al
    rcx = t431;

    // 0x141cd2168: and rax, r11
    rax = t432;

    // 0x141cd216b: movzx ecx, cl
    rcx = t433;

    // 0x141cd216e: shl rcx, 0x3e
    rcx = t434;

    // 0x141cd2172: or rax, rcx
    rax = t435;

    // 0x141cd2175: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4534;

    // 0x141cd217c: add rax, rdx
    rax = t436;

    // 0x141cd217f: imul rax, qword ptr [rbp - 0x78]
    rax = t437;

    // 0x141cd2192: add rcx, rdx
    rcx = t438;

    // 0x141cd2195: sub rdx, rax
    rdx = t439;

    // 0x141cd21a2: add rsi, rdx
    rsi = t440;

    // 0x141cd21a5: mov r8, qword ptr [rbp - 0x60]
    r8 = v6670;

    // 0x141cd21a9: imul rsi, r8
    rsi = v8127;

    // 0x141cd21ad: sub rcx, rax
    rcx = t441;

    // 0x141cd21b0: sub rcx, rsi
    rcx = t442;

    // 0x141cd21bd: add rdx, rcx
    rdx = t443;

    // 0x141cd21c0: add r14, rax
    r14 = t444;

    // 0x141cd21c3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4553;

    // 0x141cd21ca: sub rcx, rax
    rcx = t445;

    // 0x141cd21cd: add r14, rsi
    r14 = t446;

    // 0x141cd21d0: sub rcx, rsi
    rcx = t447;

    // 0x141cd21d3: mov r9, qword ptr [rbp - 0x90]
    r9 = v7101;

    // 0x141cd21da: imul rdx, r9
    rdx = t448;

    // 0x141cd21de: add r14, rdx
    r14 = t449;

    // 0x141cd21e1: sub rcx, rdx
    rcx = t450;

    // 0x141cd21e4: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t451;

    // 0x141cd21ec: add rcx, r14
    rcx = t452;

    // 0x141cd2200: add rcx, qword ptr [rbp - 0x70]
    rcx = t453;

    // 0x141cd2204: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3555;

    // 0x141cd2208: imul rcx, rsi
    rcx = t454;

    // 0x141cd2216: sub rax, rcx
    rax = t455;

    // 0x141cd2219: imul rax, r8
    rax = v8264;

    // 0x141cd221d: add rax, rcx
    rax = t456;

    // 0x141cd2220: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6755;

    // 0x141cd2224: sub rdx, rax
    rdx = t457;

    // 0x141cd2231: add rcx, rdx
    rcx = t458;

    // 0x141cd2234: imul rcx, r9
    rcx = t459;

    // 0x141cd2238: sub r12, rax
    r12 = t460;

    // 0x141cd223b: sub r12, rcx
    r12 = t461;

    // 0x141cd2248: add rdx, r12
    rdx = t462;

    // 0x141cd224b: add rax, qword ptr [rbp - 0xb8]
    rax = t463;

    // 0x141cd2252: add rax, rcx
    rax = t464;

    // 0x141cd225f: add rcx, rax
    rcx = t465;

    // 0x141cd2262: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4141;

    // 0x141cd2269: imul rdx, rbx
    rdx = t466;

    // 0x141cd226d: add rcx, rdx
    rcx = t467;

    // 0x141cd2281: imul rax, rsi
    rax = t468;

    // 0x141cd228f: imul rdx, rsi
    rdx = t469;

    // 0x141cd229d: add rcx, rdx
    rcx = t470;

    // 0x141cd22a0: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8399;

    // 0x141cd22a5: sub rdx, rcx
    rdx = t471;

    // 0x141cd22b2: add rsi, rdx
    rsi = t472;

    // 0x141cd22b5: imul rsi, qword ptr [rbp - 0x68]
    rsi = t473;

    // 0x141cd22ba: sub rdx, rsi
    rdx = t474;

    // 0x141cd22c7: add rdi, rdx
    rdi = t475;

    // 0x141cd22ca: imul rdi, r8
    rdi = v8443;

    // 0x141cd22ce: sub rdx, rdi
    rdx = t476;

    // 0x141cd22db: add r8, rdx
    r8 = t477;

    // 0x141cd22de: imul r8, r9
    r8 = t478;

    // 0x141cd22e2: sub rdx, r8
    rdx = t479;

    // 0x141cd22ef: add r9, rdx
    r9 = t480;

    // 0x141cd22f2: imul r9, qword ptr [rbp - 0xa0]
    r9 = v8487;

    // 0x141cd22fa: sub rdx, r9
    rdx = t481;

    // 0x141cd2307: add r10, rdx
    r10 = t482;

    // 0x141cd230a: imul r10, rbx
    r10 = t483;

    // 0x141cd230e: add rax, qword ptr [rbp - 0x88]
    rax = t484;

    // 0x141cd2315: add rax, rcx
    rax = t485;

    // 0x141cd2318: add rax, rsi
    rax = t486;

    // 0x141cd231b: add rax, rdi
    rax = t487;

    // 0x141cd231e: add rax, r8
    rax = t488;

    // 0x141cd2321: add rax, r9
    rax = t489;

    // 0x141cd2324: add rax, r10
    rax = t490;

    // 0x141cd2331: add rcx, rax
    rcx = t491;

    // 0x141cd2334: add rcx, qword ptr [rbp - 0x20]
    rcx = t492;

    // 0x141cd2338: mov r12, r13
    r12 = v7909;

    // 0x141cd2342: pop rbp
    rbp = v2057;

    // 0x1403ca464: mov rsp, r12
    rsp = v8595;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7924;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v7937;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7950;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7963;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7976;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7504;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t493;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8227;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v8623;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v8623;

    // 0x14008fb6e: imul r9, r8
    r9 = t494;

    // 0x14008fb72: mov r10, r9
    r10 = v8740;

    // 0x14008fb75: shr r10, 0x20
    r10 = t495;

    // 0x14008fb79: mov rcx, r9
    rcx = v8740;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t496;

    // 0x14008fb80: shr r10, cl
    r10 = t497;

    // 0x14008fb83: xor r10, r9
    r10 = t498;

    // 0x14008fb86: imul r10, r8
    r10 = t499;

    // 0x14008fb8a: xor r10, rax
    r10 = t500;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t501;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t502;

    // 0x14008fbb1: xor rcx, rax
    rcx = t503;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t504;

    // 0x14008fbc1: imul rax, r10
    rax = t505;

    // 0x14008fbcc: sub rdx, rax
    rdx = t506;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t507;
    *(uint8_t*)0x7fff001fee4e = t508;
    *(uint8_t*)0x7fff001fee4d = t509;
    *(uint8_t*)0x7fff001fee4c = t510;
    *(uint8_t*)0x7fff001fee4b = t511;
    *(uint8_t*)0x7fff001fee4a = t512;
    *(uint8_t*)0x7fff001fee49 = t513;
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
    *(uint8_t*)0x7fff001fee77 = t514;
    *(uint8_t*)0x7fff001fee76 = t515;
    *(uint8_t*)0x7fff001fee75 = t516;
    *(uint8_t*)0x7fff001fee74 = t517;
    *(uint8_t*)0x7fff001fee73 = t518;
    *(uint8_t*)0x7fff001fee72 = t519;
    *(uint8_t*)0x7fff001fee71 = t520;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t521;
    *(uint8_t*)0x7fff001fee96 = t522;
    *(uint8_t*)0x7fff001fee95 = t523;
    *(uint8_t*)0x7fff001fee94 = t524;
    *(uint8_t*)0x7fff001fee93 = t525;
    *(uint8_t*)0x7fff001fee92 = t526;
    *(uint8_t*)0x7fff001fee91 = t527;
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
    *(uint8_t*)0x7fff001feecf = t528;
    *(uint8_t*)0x7fff001feece = t529;
    *(uint8_t*)0x7fff001feecd = t530;
    *(uint8_t*)0x7fff001feecc = t531;
    *(uint8_t*)0x7fff001feecb = t532;
    *(uint8_t*)0x7fff001feeca = t533;
    *(uint8_t*)0x7fff001feec9 = t534;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t535;
    *(uint8_t*)0x7fff001fee26 = t536;
    *(uint8_t*)0x7fff001fee25 = t537;
    *(uint8_t*)0x7fff001fee24 = t538;
    *(uint8_t*)0x7fff001fee23 = t539;
    *(uint8_t*)0x7fff001fee22 = t540;
    *(uint8_t*)0x7fff001fee21 = t541;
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
    *(uint8_t*)0x7fff001fef2f = t542;
    *(uint8_t*)0x7fff001fef2e = t543;
    *(uint8_t*)0x7fff001fef2d = t544;
    *(uint8_t*)0x7fff001fef2c = t545;
    *(uint8_t*)0x7fff001fef2b = t546;
    *(uint8_t*)0x7fff001fef2a = t547;
    *(uint8_t*)0x7fff001fef29 = t548;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t549;
    *(uint8_t*)0x7fff001fef3e = t550;
    *(uint8_t*)0x7fff001fef3d = t551;
    *(uint8_t*)0x7fff001fef3c = t552;
    *(uint8_t*)0x7fff001fef3b = t553;
    *(uint8_t*)0x7fff001fef3a = t554;
    *(uint8_t*)0x7fff001fef39 = t555;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t556;
    *(uint8_t*)0x7fff001fef46 = t557;
    *(uint8_t*)0x7fff001fef45 = t558;
    *(uint8_t*)0x7fff001fef44 = t559;
    *(uint8_t*)0x7fff001fef43 = t560;
    *(uint8_t*)0x7fff001fef42 = t561;
    *(uint8_t*)0x7fff001fef41 = t562;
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
    *(uint8_t*)0x7fff001fef67 = t563;
    *(uint8_t*)0x7fff001fef66 = t564;
    *(uint8_t*)0x7fff001fef65 = t565;
    *(uint8_t*)0x7fff001fef64 = t566;
    *(uint8_t*)0x7fff001fef63 = t567;
    *(uint8_t*)0x7fff001fef62 = t568;
    *(uint8_t*)0x7fff001fef61 = t569;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t570;
    *(uint8_t*)0x7fff001fef96 = t571;
    *(uint8_t*)0x7fff001fef95 = t572;
    *(uint8_t*)0x7fff001fef94 = t573;
    *(uint8_t*)0x7fff001fef93 = t574;
    *(uint8_t*)0x7fff001fef92 = t575;
    *(uint8_t*)0x7fff001fef91 = t576;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t577;
    *(uint8_t*)0x7fff001fef9e = t578;
    *(uint8_t*)0x7fff001fef9d = t579;
    *(uint8_t*)0x7fff001fef9c = t580;
    *(uint8_t*)0x7fff001fef9b = t581;
    *(uint8_t*)0x7fff001fef9a = t582;
    *(uint8_t*)0x7fff001fef99 = t583;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t584;
    *(uint8_t*)0x7fff001fefb6 = t585;
    *(uint8_t*)0x7fff001fefb5 = t586;
    *(uint8_t*)0x7fff001fefb4 = t587;
    *(uint8_t*)0x7fff001fefb3 = t588;
    *(uint8_t*)0x7fff001fefb2 = t589;
    *(uint8_t*)0x7fff001fefb1 = t590;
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

    // 0x14046fbb7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ac0d0e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ac0d1f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd1077: push rbp
    *(uint8_t*)0x7fff001fee37 = t563;
    *(uint8_t*)0x7fff001fee36 = t564;
    *(uint8_t*)0x7fff001fee35 = t565;
    *(uint8_t*)0x7fff001fee34 = t566;
    *(uint8_t*)0x7fff001fee33 = t567;
    *(uint8_t*)0x7fff001fee32 = t568;
    *(uint8_t*)0x7fff001fee31 = t569;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd1087: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t591;
    *(uint8_t*)0x7fff001fedee = t592;
    *(uint8_t*)0x7fff001feded = t593;
    *(uint8_t*)0x7fff001fedec = t594;
    *(uint8_t*)0x7fff001fedeb = t595;
    *(uint8_t*)0x7fff001fedea = t596;
    *(uint8_t*)0x7fff001fede9 = t597;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141cd109b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xd5;
    *(uint8_t*)0x7fff001fedb6 = 0x7e;
    *(uint8_t*)0x7fff001fedb5 = 0x18;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0x18;
    *(uint8_t*)0x7fff001fedb2 = 0x69;
    *(uint8_t*)0x7fff001fedb1 = 0x2f;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x141cd10ab: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x68fcf375a3b0f894;

    // 0x141cd10b1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x141cd10bf: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x68fcf375a3b0f893;

    // 0x141cd10d2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3ba65e440ddd016c;

    // 0x141cd10d8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2881;

    // 0x141cd10e8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xacd4417e592da3c6;

    // 0x141cd10ee: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2911;

    // 0x141cd1109: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2935;

    // 0x141cd110d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141cd1161: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3043;

    // 0x141cd119e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t598;
    *(uint8_t*)0x7fff001fedc6 = t599;
    *(uint8_t*)0x7fff001fedc5 = t600;
    *(uint8_t*)0x7fff001fedc4 = t601;
    *(uint8_t*)0x7fff001fedc3 = t602;
    *(uint8_t*)0x7fff001fedc2 = t603;
    *(uint8_t*)0x7fff001fedc1 = t604;
    *(uint64_t*)0x7fff001fedc0 = v2997;

    // 0x141cd11f5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t605;
    *(uint8_t*)0x7fff001fecc6 = t606;
    *(uint8_t*)0x7fff001fecc5 = t607;
    *(uint8_t*)0x7fff001fecc4 = t608;
    *(uint8_t*)0x7fff001fecc3 = t609;
    *(uint8_t*)0x7fff001fecc2 = t610;
    *(uint8_t*)0x7fff001fecc1 = t611;
    *(uint64_t*)0x7fff001fecc0 = v3226;

    // 0x141cd1286: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t612;
    *(uint8_t*)0x7fff001fedce = t613;
    *(uint8_t*)0x7fff001fedcd = t614;
    *(uint8_t*)0x7fff001fedcc = t615;
    *(uint8_t*)0x7fff001fedcb = t616;
    *(uint8_t*)0x7fff001fedca = t617;
    *(uint8_t*)0x7fff001fedc9 = t618;
    *(uint64_t*)0x7fff001fedc8 = v3069;

    // 0x141cd12a2: cmp r11, rcx
    *(bytes<0>*)<sym> = t619;

    // 0x141cd12a9: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3426;

    // 0x141cd12c3: cmp r8, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x141cd12ca: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3465;

    // 0x141cd12e9: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3496;

    // 0x141cd1304: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3525;

    // 0x141cd1313: and esi, eax
    *(bytes<0>*)<sym> = t621;

    // 0x141cd1315: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t622;
    *(uint8_t*)0x7fff001fedde = t623;
    *(uint8_t*)0x7fff001feddd = t624;
    *(uint8_t*)0x7fff001feddc = t625;
    *(uint8_t*)0x7fff001feddb = t626;
    *(uint8_t*)0x7fff001fedda = t627;
    *(uint8_t*)0x7fff001fedd9 = t628;
    *(uint64_t*)0x7fff001fedd8 = v3555;

    // 0x141cd1326: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t629;
    *(uint8_t*)0x7fff001fed26 = t630;
    *(uint8_t*)0x7fff001fed25 = t631;
    *(uint8_t*)0x7fff001fed24 = t632;
    *(uint8_t*)0x7fff001fed23 = t633;
    *(uint8_t*)0x7fff001fed22 = t634;
    *(uint8_t*)0x7fff001fed21 = t635;
    *(uint64_t*)0x7fff001fed20 = v3251;

    // 0x141cd1357: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t636;
    *(uint8_t*)0x7fff001fedbe = t637;
    *(uint8_t*)0x7fff001fedbd = t638;
    *(uint8_t*)0x7fff001fedbc = t639;
    *(uint8_t*)0x7fff001fedbb = t640;
    *(uint8_t*)0x7fff001fedba = t641;
    *(uint8_t*)0x7fff001fedb9 = t642;
    *(uint64_t*)0x7fff001fedb8 = v3311;

    // 0x141cd136b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t643;
    *(uint8_t*)0x7fff001fed2e = t644;
    *(uint8_t*)0x7fff001fed2d = t645;
    *(uint8_t*)0x7fff001fed2c = t646;
    *(uint8_t*)0x7fff001fed2b = t647;
    *(uint8_t*)0x7fff001fed2a = t648;
    *(uint8_t*)0x7fff001fed29 = t649;
    *(uint64_t*)0x7fff001fed28 = v3668;

    // 0x141cd13af: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t650;
    *(uint8_t*)0x7fff001fed36 = t651;
    *(uint8_t*)0x7fff001fed35 = t652;
    *(uint8_t*)0x7fff001fed34 = t653;
    *(uint8_t*)0x7fff001fed33 = t654;
    *(uint8_t*)0x7fff001fed32 = t655;
    *(uint8_t*)0x7fff001fed31 = t656;
    *(uint64_t*)0x7fff001fed30 = v3748;

    // 0x141cd1409: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141cd1438: cmp r12, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x141cd143f: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t658;
    *(uint8_t*)0x7fff001fee2d = t658;

    // 0x141cd1450: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t659;
    *(uint8_t*)0x7fff001fed5e = t660;
    *(uint8_t*)0x7fff001fed5d = t661;
    *(uint8_t*)0x7fff001fed5c = t662;
    *(uint8_t*)0x7fff001fed5b = t663;
    *(uint8_t*)0x7fff001fed5a = t664;
    *(uint8_t*)0x7fff001fed59 = t665;
    *(uint64_t*)0x7fff001fed58 = v3768;

    // 0x141cd1479: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t666;
    *(uint8_t*)0x7fff001fed3e = t667;
    *(uint8_t*)0x7fff001fed3d = t668;
    *(uint8_t*)0x7fff001fed3c = t669;
    *(uint8_t*)0x7fff001fed3b = t670;
    *(uint8_t*)0x7fff001fed3a = t671;
    *(uint8_t*)0x7fff001fed39 = t672;
    *(uint64_t*)0x7fff001fed38 = v3817;

    // 0x141cd148a: cmp r12, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x141cd1491: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t674;
    *(uint8_t*)0x7fff001fee2e = t674;

    // 0x141cd14cb: cmp r12, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x141cd14d2: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t676;
    *(uint8_t*)0x7fff001fee2f = t676;

    // 0x141cd14ee: movzx ecx, sil
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x141cd14f2: and ecx, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x141cd14f5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t680;
    *(uint8_t*)0x7fff001fed76 = t681;
    *(uint8_t*)0x7fff001fed75 = t682;
    *(uint8_t*)0x7fff001fed74 = t683;
    *(uint8_t*)0x7fff001fed73 = t684;
    *(uint8_t*)0x7fff001fed72 = t685;
    *(uint8_t*)0x7fff001fed71 = t686;
    *(uint64_t*)0x7fff001fed70 = v4141;

    // 0x141cd1500: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4159;

    // 0x141cd150a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t687;
    *(uint8_t*)0x7fff001fed8e = t688;
    *(uint8_t*)0x7fff001fed8d = t689;
    *(uint8_t*)0x7fff001fed8c = t690;
    *(uint8_t*)0x7fff001fed8b = t691;
    *(uint8_t*)0x7fff001fed8a = t692;
    *(uint8_t*)0x7fff001fed89 = t693;
    *(uint64_t*)0x7fff001fed88 = v4172;

    // 0x141cd1511: movzx eax, al
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x141cd1514: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t696;
    *(uint8_t*)0x7fff001fee0e = t697;
    *(uint8_t*)0x7fff001fee0d = t698;
    *(uint8_t*)0x7fff001fee0c = t699;
    *(uint8_t*)0x7fff001fee0b = t700;
    *(uint8_t*)0x7fff001fee0a = t701;
    *(uint8_t*)0x7fff001fee09 = t702;
    *(uint64_t*)0x7fff001fee08 = v4192;

    // 0x141cd1554: mov eax, r10d
    *(bytes<0>*)<sym> = t703;

    // 0x141cd1557: shl eax, cl
    *(bytes<0>*)<sym> = t704;

    // 0x141cd1569: xor eax, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x141cd157a: shr edx, cl
    *(bytes<0>*)<sym> = t706;

    // 0x141cd157c: xor edx, eax
    *(bytes<0>*)<sym> = t707;

    // 0x141cd158d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t708;
    *(uint8_t*)0x7fff001fecee = t709;
    *(uint8_t*)0x7fff001feced = t710;
    *(uint8_t*)0x7fff001fecec = t711;
    *(uint8_t*)0x7fff001feceb = t712;
    *(uint8_t*)0x7fff001fecea = t713;
    *(uint8_t*)0x7fff001fece9 = t714;
    *(uint64_t*)0x7fff001fece8 = v4325;

    // 0x141cd159c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4340;

    // 0x141cd15ad: shl edi, cl
    *(bytes<0>*)<sym> = t715;

    // 0x141cd15af: xor edi, edx
    *(bytes<0>*)<sym> = t716;

    // 0x141cd15b4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0x51;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0xad;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0x6d;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v4390;

    // 0x141cd15c2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v4403;

    // 0x141cd15d0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t717;
    *(uint8_t*)0x7fff001fed46 = t718;
    *(uint8_t*)0x7fff001fed45 = t719;
    *(uint8_t*)0x7fff001fed44 = t720;
    *(uint8_t*)0x7fff001fed43 = t721;
    *(uint8_t*)0x7fff001fed42 = t722;
    *(uint8_t*)0x7fff001fed41 = t723;
    *(uint64_t*)0x7fff001fed40 = v4416;

    // 0x141cd15de: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4429;

    // 0x141cd15ec: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t724;
    *(uint8_t*)0x7fff001fedd6 = t725;
    *(uint8_t*)0x7fff001fedd5 = t726;
    *(uint8_t*)0x7fff001fedd4 = t727;
    *(uint8_t*)0x7fff001fedd3 = t728;
    *(uint8_t*)0x7fff001fedd2 = t729;
    *(uint8_t*)0x7fff001fedd1 = t730;
    *(uint64_t*)0x7fff001fedd0 = v4442;

    // 0x141cd15f7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4455;

    // 0x141cd1605: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4468;

    // 0x141cd1625: not edi
    *(bytes<0>*)<sym> = t731;

    // 0x141cd1627: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t732;
    *(uint8_t*)0x7fff001fed06 = t733;
    *(uint8_t*)0x7fff001fed05 = t734;
    *(uint8_t*)0x7fff001fed04 = t735;
    *(uint8_t*)0x7fff001fed03 = t736;
    *(uint8_t*)0x7fff001fed02 = t737;
    *(uint8_t*)0x7fff001fed01 = t738;
    *(uint64_t*)0x7fff001fed00 = v4490;

    // 0x141cd1647: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t739;
    *(uint8_t*)0x7fff001fed0e = t740;
    *(uint8_t*)0x7fff001fed0d = t741;
    *(uint8_t*)0x7fff001fed0c = t742;
    *(uint8_t*)0x7fff001fed0b = t743;
    *(uint8_t*)0x7fff001fed0a = t744;
    *(uint8_t*)0x7fff001fed09 = t745;
    *(uint64_t*)0x7fff001fed08 = v4519;

    // 0x141cd1651: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t746;
    *(uint8_t*)0x7fff001fecfe = t747;
    *(uint8_t*)0x7fff001fecfd = t748;
    *(uint8_t*)0x7fff001fecfc = t749;
    *(uint8_t*)0x7fff001fecfb = t750;
    *(uint8_t*)0x7fff001fecfa = t751;
    *(uint8_t*)0x7fff001fecf9 = t752;
    *(uint64_t*)0x7fff001fecf8 = v4534;

    // 0x141cd165b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t753;
    *(uint8_t*)0x7fff001fece6 = t754;
    *(uint8_t*)0x7fff001fece5 = t755;
    *(uint8_t*)0x7fff001fece4 = t756;
    *(uint8_t*)0x7fff001fece3 = t757;
    *(uint8_t*)0x7fff001fece2 = t758;
    *(uint8_t*)0x7fff001fece1 = t759;
    *(uint64_t*)0x7fff001fece0 = v4553;

    // 0x141cd1671: mov r13d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x141cd1674: and r13d, 0xfffffc
    *(bytes<0>*)<sym> = t761;

    // 0x141cd167b: lea edx, [rsi + r8]
    *(bytes<0>*)<sym> = t760;

    // 0x141cd1684: and edx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x141cd1694: mov r14d, edi
    *(bytes<0>*)<sym> = t763;

    // 0x141cd1697: and r14d, eax
    *(bytes<0>*)<sym> = t764;

    // 0x141cd169d: cmp r13d, edx
    *(bytes<0>*)<sym> = t765;

    // 0x141cd16a4: add r11d, r12d
    *(bytes<0>*)<sym> = t766;

    // 0x141cd16a7: lea r9d, [r11 + rdi]
    *(bytes<0>*)<sym> = t767;

    // 0x141cd16b5: and ecx, eax
    *(bytes<0>*)<sym> = t768;

    // 0x141cd16c2: add esi, edx
    *(bytes<0>*)<sym> = t769;

    // 0x141cd16c6: cmp r14d, ecx
    *(bytes<0>*)<sym> = t770;

    // 0x141cd16ce: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t771;

    // 0x141cd16d8: and ecx, r12d
    *(bytes<0>*)<sym> = t772;

    // 0x141cd16db: or ecx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x141cd16dd: add ecx, esi
    *(bytes<0>*)<sym> = t774;

    // 0x141cd1796: lea esi, [rax + r8]
    *(bytes<0>*)<sym> = t760;

    // 0x141cd179f: and esi, ebx
    *(bytes<0>*)<sym> = t775;

    // 0x141cd17a7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4949;

    // 0x141cd17b4: cmp r13d, esi
    *(bytes<0>*)<sym> = t776;

    // 0x141cd17ba: add r9d, eax
    *(bytes<0>*)<sym> = t777;

    // 0x141cd17bd: add edi, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x141cd17c3: and r8d, ebx
    *(bytes<0>*)<sym> = t779;

    // 0x141cd17d4: add esi, edx
    *(bytes<0>*)<sym> = t769;

    // 0x141cd17d8: cmp r14d, r8d
    *(bytes<0>*)<sym> = t780;

    // 0x141cd17e1: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t781;

    // 0x141cd17ec: and r8d, eax
    *(bytes<0>*)<sym> = t782;

    // 0x141cd17ef: or r8d, edx
    *(bytes<0>*)<sym> = t783;

    // 0x141cd17f2: add r8d, esi
    *(bytes<0>*)<sym> = t784;

    // 0x141cd180e: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t703;

    // 0x141cd1823: and ebx, esi
    *(bytes<0>*)<sym> = t785;

    // 0x141cd1825: and eax, esi
    *(bytes<0>*)<sym> = t785;

    // 0x141cd183f: shr r10d, 0x12
    *(bytes<0>*)<sym> = t786;

    // 0x141cd1846: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd184c: cmp ebx, r8d
    *(bytes<0>*)<sym> = v5185;

    // 0x141cd1853: sub r10d, edx
    *(bytes<0>*)<sym> = t787;

    // 0x141cd1856: shl r10d, 0x12
    *(bytes<0>*)<sym> = t788;

    // 0x141cd185a: or r10d, eax
    *(bytes<0>*)<sym> = t789;

    // 0x141cd185d: mov dword ptr [rsi + rdi], r10d
    *(uint8_t*)0x7fff001feca3 = t790;
    *(uint8_t*)0x7fff001feca2 = t791;
    *(uint8_t*)0x7fff001feca1 = t792;
    *(uint32_t*)0x7fff001feca0 = v5290;

    // 0x141cd189b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5348;

    // 0x141cd18bd: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xd;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0xc6;
    *(uint8_t*)0x7fff001fed54 = 0x32;
    *(uint8_t*)0x7fff001fed53 = 0xa8;
    *(uint8_t*)0x7fff001fed52 = 0xad;
    *(uint8_t*)0x7fff001fed51 = 0xe6;
    *(uint64_t*)0x7fff001fed50 = v5388;

    // 0x141cd18d3: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xb1;
    *(uint8_t*)0x7fff001fed4e = 0xcc;
    *(uint8_t*)0x7fff001fed4d = 0xc6;
    *(uint8_t*)0x7fff001fed4c = 0x9f;
    *(uint8_t*)0x7fff001fed4b = 0x6c;
    *(uint8_t*)0x7fff001fed4a = 0x71;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v5415;

    // 0x141cd18de: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v5434;

    // 0x141cd18f0: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint8_t*)0x7fff001feca8 = 0xff;
    *(uint128_t*)0x7fff001feca0 = 0xffffffffffffffffb1ccc69f6c71ca62;

    // 0x141cd1941: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001feca0 = v5536;

    // 0x141cd19d8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x25;
    *(uint8_t*)0x7fff001fed6e = 0x23;
    *(uint8_t*)0x7fff001fed6d = 0x88;
    *(uint8_t*)0x7fff001fed6c = 0x47;
    *(uint8_t*)0x7fff001fed6b = 0xb0;
    *(uint8_t*)0x7fff001fed6a = 0x9c;
    *(uint8_t*)0x7fff001fed69 = 0xf6;
    *(uint64_t*)0x7fff001fed68 = v5726;

    // 0x141cd1a1d: mov qword ptr [r14 + rcx], rdi
    *(uint8_t*)0x7fff001feca7 = 0xb1;
    *(uint8_t*)0x7fff001feca6 = 0xcc;
    *(uint8_t*)0x7fff001feca5 = 0xd6;
    *(uint8_t*)0x7fff001feca4 = 0x5f;
    *(uint8_t*)0x7fff001feca3 = 0xcc;
    *(uint8_t*)0x7fff001feca2 = 0xbf;
    *(uint8_t*)0x7fff001feca1 = 0x81;
    *(uint64_t*)0x7fff001feca0 = v5781;

    // 0x141cd1b5b: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001ff00f = t793;
    *(uint8_t*)0x7fff001ff00e = t794;
    *(uint8_t*)0x7fff001ff00d = t795;
    *(uint8_t*)0x7fff001ff00c = t796;
    *(uint8_t*)0x7fff001ff00b = t797;
    *(uint8_t*)0x7fff001ff00a = t798;
    *(uint8_t*)0x7fff001ff009 = t799;
    *(uint64_t*)0x7fff001ff008 = v6110;

    // 0x141cd1b99: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t800;
    *(uint8_t*)0x7fff001fedc6 = t801;
    *(uint8_t*)0x7fff001fedc5 = t802;
    *(uint8_t*)0x7fff001fedc4 = t803;
    *(uint8_t*)0x7fff001fedc3 = t804;
    *(uint8_t*)0x7fff001fedc2 = t805;
    *(uint8_t*)0x7fff001fedc1 = t806;
    *(uint64_t*)0x7fff001fedc0 = v6228;

    // 0x141cd1c72: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6481;

    // 0x141cd1c92: and ecx, r14d
    *(bytes<0>*)<sym> = t807;

    // 0x141cd1cde: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t808;
    *(uint8_t*)0x7fff001fedce = t809;
    *(uint8_t*)0x7fff001fedcd = t810;
    *(uint8_t*)0x7fff001fedcc = t811;
    *(uint8_t*)0x7fff001fedcb = t812;
    *(uint8_t*)0x7fff001fedca = t813;
    *(uint8_t*)0x7fff001fedc9 = t814;
    *(uint64_t*)0x7fff001fedc8 = v6532;

    // 0x141cd1d45: movzx ecx, bl
    *(bytes<0>*)<sym> = t815;
    *(bytes<0>*)<sym> = t816;

    // 0x141cd1d4f: and r11d, ecx
    *(bytes<0>*)<sym> = t817;

    // 0x141cd1d5d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t818;
    *(uint8_t*)0x7fff001fedfe = t819;
    *(uint8_t*)0x7fff001fedfd = t820;
    *(uint8_t*)0x7fff001fedfc = t821;
    *(uint8_t*)0x7fff001fedfb = t822;
    *(uint8_t*)0x7fff001fedfa = t823;
    *(uint8_t*)0x7fff001fedf9 = t824;
    *(uint64_t*)0x7fff001fedf8 = v6755;

    // 0x141cd1dfe: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t825;
    *(uint8_t*)0x7fff001fee16 = t826;
    *(uint8_t*)0x7fff001fee15 = t827;
    *(uint8_t*)0x7fff001fee14 = t828;
    *(uint8_t*)0x7fff001fee13 = t829;
    *(uint8_t*)0x7fff001fee12 = t830;
    *(uint8_t*)0x7fff001fee11 = t831;
    *(uint64_t*)0x7fff001fee10 = v6953;

    // 0x141cd1e50: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t832;
    *(uint8_t*)0x7fff001fedbe = t833;
    *(uint8_t*)0x7fff001fedbd = t834;
    *(uint8_t*)0x7fff001fedbc = t835;
    *(uint8_t*)0x7fff001fedbb = t836;
    *(uint8_t*)0x7fff001fedba = t837;
    *(uint8_t*)0x7fff001fedb9 = t838;
    *(uint64_t*)0x7fff001fedb8 = v7033;

    // 0x141cd1e9b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t839;
    *(uint8_t*)0x7fff001fedee = t840;
    *(uint8_t*)0x7fff001feded = t841;
    *(uint8_t*)0x7fff001fedec = t842;
    *(uint8_t*)0x7fff001fedeb = t843;
    *(uint8_t*)0x7fff001fedea = t844;
    *(uint8_t*)0x7fff001fede9 = t845;
    *(uint64_t*)0x7fff001fede8 = v7148;

    // 0x141cd1ecc: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6670;

    // 0x141cd1ee1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t846;
    *(uint8_t*)0x7fff001feda6 = t847;
    *(uint8_t*)0x7fff001feda5 = t848;
    *(uint8_t*)0x7fff001feda4 = t849;
    *(uint8_t*)0x7fff001feda3 = t850;
    *(uint8_t*)0x7fff001feda2 = t851;
    *(uint8_t*)0x7fff001feda1 = t852;
    *(uint64_t*)0x7fff001feda0 = v7101;

    // 0x141cd1ef8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t853;
    *(uint8_t*)0x7fff001fee26 = t854;
    *(uint8_t*)0x7fff001fee25 = t855;
    *(uint8_t*)0x7fff001fee24 = t856;
    *(uint8_t*)0x7fff001fee23 = t857;
    *(uint8_t*)0x7fff001fee22 = t858;
    *(uint8_t*)0x7fff001fee21 = t859;
    *(uint64_t*)0x7fff001fee20 = v7273;

    // 0x141cd1f97: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t860;
    *(uint8_t*)0x7fff001fedf6 = t861;
    *(uint8_t*)0x7fff001fedf5 = t862;
    *(uint8_t*)0x7fff001fedf4 = t863;
    *(uint8_t*)0x7fff001fedf3 = t864;
    *(uint8_t*)0x7fff001fedf2 = t865;
    *(uint8_t*)0x7fff001fedf1 = t866;
    *(uint64_t*)0x7fff001fedf0 = v7435;

    // 0x141cd2013: movzx eax, al
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x141cd2016: and eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t869;

    // 0x141cd2032: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t870;
    *(uint8_t*)0x7fff001fee0e = t871;
    *(uint8_t*)0x7fff001fee0d = t872;
    *(uint8_t*)0x7fff001fee0c = t873;
    *(uint8_t*)0x7fff001fee0b = t874;
    *(uint8_t*)0x7fff001fee0a = t875;
    *(uint8_t*)0x7fff001fee09 = t876;
    *(uint64_t*)0x7fff001fee08 = v7604;

    // 0x141cd2058: mov eax, r13d
    *(bytes<0>*)<sym> = t877;

    // 0x141cd205b: and eax, esi
    *(bytes<0>*)<sym> = t878;

    // 0x141cd205d: add eax, eax
    *(bytes<0>*)<sym> = t879;

    // 0x141cd205f: lea edi, [rsi + r13]
    *(bytes<0>*)<sym> = t880;

    // 0x141cd2068: and edi, ebx
    *(bytes<0>*)<sym> = t881;

    // 0x141cd206a: neg eax
    *(bytes<0>*)<sym> = t882;

    // 0x141cd206c: lea r11d, [rax + r13]
    *(bytes<0>*)<sym> = t883;

    // 0x141cd2070: add r11d, 0x2274fdc2
    *(bytes<0>*)<sym> = t884;

    // 0x141cd2077: and r11d, ebx
    *(bytes<0>*)<sym> = t885;

    // 0x141cd208b: and ecx, 0xa854f14
    *(bytes<0>*)<sym> = t886;

    // 0x141cd2093: cmp edi, esi
    *(bytes<0>*)<sym> = t887;

    // 0x141cd209a: cmp r11d, edi
    *(bytes<0>*)<sym> = t888;

    // 0x141cd20a1: add edx, eax
    *(bytes<0>*)<sym> = t889;

    // 0x141cd20a9: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t890;

    // 0x141cd20b0: and edi, ebx
    *(bytes<0>*)<sym> = t891;

    // 0x141cd20b2: sub r8d, ecx
    *(bytes<0>*)<sym> = t892;

    // 0x141cd20b5: sub r8d, esi
    *(bytes<0>*)<sym> = t893;

    // 0x141cd20b8: and ebx, r8d
    *(bytes<0>*)<sym> = t894;

    // 0x141cd20cd: cmp edi, r13d
    *(bytes<0>*)<sym> = t895;

    // 0x141cd20d4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t896;

    // 0x141cd20e2: or ecx, esi
    *(bytes<0>*)<sym> = t897;

    // 0x141cd20ea: cmp ebx, edi
    *(bytes<0>*)<sym> = t898;

    // 0x141cd20f7: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t899;
    *(uint8_t*)0x7fff001fee46 = t900;
    *(uint8_t*)0x7fff001fee45 = t901;
    *(uint8_t*)0x7fff001fee44 = t902;
    *(uint8_t*)0x7fff001fee43 = t903;
    *(uint8_t*)0x7fff001fee42 = t904;
    *(uint8_t*)0x7fff001fee41 = t905;
    *(uint64_t*)0x7fff001fee40 = v7911;

    // 0x141cd20ff: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t906;
    *(uint8_t*)0x7fff001fee4e = t907;
    *(uint8_t*)0x7fff001fee4d = t908;
    *(uint8_t*)0x7fff001fee4c = t909;
    *(uint8_t*)0x7fff001fee4b = t910;
    *(uint8_t*)0x7fff001fee4a = t911;
    *(uint8_t*)0x7fff001fee49 = t912;
    *(uint64_t*)0x7fff001fee48 = v7924;

    // 0x141cd2107: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t913;
    *(uint8_t*)0x7fff001fef2e = t914;
    *(uint8_t*)0x7fff001fef2d = t915;
    *(uint8_t*)0x7fff001fef2c = t916;
    *(uint8_t*)0x7fff001fef2b = t917;
    *(uint8_t*)0x7fff001fef2a = t918;
    *(uint8_t*)0x7fff001fef29 = t919;
    *(uint64_t*)0x7fff001fef28 = v7937;

    // 0x141cd2112: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t920;
    *(uint8_t*)0x7fff001fef36 = t921;
    *(uint8_t*)0x7fff001fef35 = t922;
    *(uint8_t*)0x7fff001fef34 = t923;
    *(uint8_t*)0x7fff001fef33 = t924;
    *(uint8_t*)0x7fff001fef32 = t925;
    *(uint8_t*)0x7fff001fef31 = t926;
    *(uint64_t*)0x7fff001fef30 = v7950;

    // 0x141cd2120: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t927;
    *(uint8_t*)0x7fff001fef66 = t928;
    *(uint8_t*)0x7fff001fef65 = t929;
    *(uint8_t*)0x7fff001fef64 = t930;
    *(uint8_t*)0x7fff001fef63 = t931;
    *(uint8_t*)0x7fff001fef62 = t932;
    *(uint8_t*)0x7fff001fef61 = t933;
    *(uint64_t*)0x7fff001fef60 = v7963;

    // 0x141cd212e: mov qword ptr [r13 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7976;

    // 0x141cd2135: mov qword ptr [r13 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t934;
    *(uint8_t*)0x7fff001fef9e = t935;
    *(uint8_t*)0x7fff001fef9d = t936;
    *(uint8_t*)0x7fff001fef9c = t937;
    *(uint8_t*)0x7fff001fef9b = t938;
    *(uint8_t*)0x7fff001fef9a = t939;
    *(uint8_t*)0x7fff001fef99 = t940;
    *(uint64_t*)0x7fff001fef98 = v7504;

    // 0x141cd213c: mov qword ptr [r13 + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = t941;
    *(uint8_t*)0x7fff001fefae = t942;
    *(uint8_t*)0x7fff001fefad = t943;
    *(uint8_t*)0x7fff001fefac = t944;
    *(uint8_t*)0x7fff001fefab = t945;
    *(uint8_t*)0x7fff001fefaa = t946;
    *(uint8_t*)0x7fff001fefa9 = t947;
    *(uint64_t*)0x7fff001fefa8 = v7623;

    // 0x141cd2147: mov qword ptr [r13 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = t948;
    *(uint8_t*)0x7fff001fefa6 = t949;
    *(uint8_t*)0x7fff001fefa5 = t950;
    *(uint8_t*)0x7fff001fefa4 = t951;
    *(uint8_t*)0x7fff001fefa3 = t952;
    *(uint8_t*)0x7fff001fefa2 = t953;
    *(uint8_t*)0x7fff001fefa1 = t954;
    *(uint64_t*)0x7fff001fefa0 = v8011;

    // 0x141cd216b: movzx ecx, cl
    *(bytes<0>*)<sym> = t955;
    *(bytes<0>*)<sym> = t956;

    // 0x141cd21ef: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t957;
    *(uint8_t*)0x7fff001fefb6 = t958;
    *(uint8_t*)0x7fff001fefb5 = t959;
    *(uint8_t*)0x7fff001fefb4 = t960;
    *(uint8_t*)0x7fff001fefb3 = t961;
    *(uint8_t*)0x7fff001fefb2 = t962;
    *(uint8_t*)0x7fff001fefb1 = t963;
    *(uint64_t*)0x7fff001fefb0 = v8227;

    // 0x141cd2270: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t964;
    *(uint8_t*)0x7fff001fefde = t965;
    *(uint8_t*)0x7fff001fefdd = t966;
    *(uint8_t*)0x7fff001fefdc = t967;
    *(uint8_t*)0x7fff001fefdb = t968;
    *(uint8_t*)0x7fff001fefda = t969;
    *(uint8_t*)0x7fff001fefd9 = t970;
    *(uint64_t*)0x7fff001fefd8 = v8366;

    // 0x1403ca467: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca46c;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t971;

    // 0x1403ca474: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca478;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t972;
    *(uint8_t*)0x7fff001feff6 = t973;
    *(uint8_t*)0x7fff001feff5 = t974;
    *(uint8_t*)0x7fff001feff4 = t975;
    *(uint8_t*)0x7fff001feff3 = t976;
    *(uint8_t*)0x7fff001feff2 = t977;
    *(uint8_t*)0x7fff001feff1 = t978;
    *(uint64_t*)0x7fff001feff0 = v8643;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t979;
    *(uint8_t*)0x7fff001fefee = t980;
    *(uint8_t*)0x7fff001fefed = t981;
    *(uint8_t*)0x7fff001fefec = t982;
    *(uint8_t*)0x7fff001fefeb = t983;
    *(uint8_t*)0x7fff001fefea = t984;
    *(uint8_t*)0x7fff001fefe9 = t985;
    *(uint64_t*)0x7fff001fefe8 = v8673;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0x3ac5c0532799ddc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x3ac5c0532799ddc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x3ac5c0532799ddc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x3ac5c0532799ddc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x3ac5c0532799ddca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x3ac5c0532799ddcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x3ac5c0532799ddce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x3ac5c0532799ddd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x3ac5c0532799ddd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x3ac5c0532799ddd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x3ac5c0532799ddd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x3ac5c0532799ddd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x3ac5c0532799ddda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x3ac5c0532799dddc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x3ac5c0532799ddde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x3ac5c0532799dde0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x3ac5c0532799dde2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x3ac5c0532799dde4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x3ac5c0532799dde6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x3ac5c0532799dde8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x3ac5c0532799ddea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x3ac5c0532799ddec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x3ac5c0532799ddee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x3ac5c0532799ddf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x3ac5c0532799ddf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x3ac5c0532799ddf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x3ac5c0532799ddf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x3ac5c0532799ddf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x3ac5c0532799ddfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x3ac5c0532799ddfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x3ac5c0532799ddfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x3ac5c0532799de00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x3ac5c0532799de02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x3ac5c0532799de04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x3ac5c0532799de06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x3ac5c0532799de08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x3ac5c0532799de0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x3ac5c0532799de0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x3ac5c0532799de0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x3ac5c0532799de10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x3ac5c0532799de12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x3ac5c0532799de14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x3ac5c0532799de16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;
```
