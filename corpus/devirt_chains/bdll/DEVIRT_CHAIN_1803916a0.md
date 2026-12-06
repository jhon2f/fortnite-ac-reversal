# Devirtualized pseudocode — chain bdll_1803916a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803916a0` |
| seed | `0x9c298411e0fcc142` |
| insns_emulated | `738` |
| expected_insns | `4864` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803dc7c1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803dc7c1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 643 |
| raw mem_writes | 963 |
| stmts after lifting | 1606 |
| constant-only writes before fold | 882 |
| constant-only writes after fold  | 882 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 391 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x1803dc7b0
   rcx = 0x61662475577e6207
   rdx = 0x5611cc7ff94fe632
   r12 = 0x7fff001fee40
   r13 = 0x3ef76ed4
   rsp = 0x7fff001fee38
   rip = 0x1803dc7c1
```

## CSE common sub-expressions

```
    t1 = (v2915 ^ v2913)
    t2 = (v2917 * v2913)
    t3 = (v2928 >> 0x3c)
    t4 = (v2937 >> 0x20)
    t5 = (v2939 >> (zext<64>(extract<7:0>(v2930)) & 0x3f))
    t6 = (v2946 ^ v2924)
    t7 = (v2953 * v2913)
    t8 = (v2968 ^ v2966)
    t9 = (v2970 * v2966)
   t10 = (v2981 >> 0x3c)
   t11 = (v2990 >> 0x20)
   t12 = (v2992 >> (zext<64>(extract<7:0>(v2983)) & 0x3f))
   t13 = (v2999 ^ v2977)
   t14 = (v3006 * v2966)
   t15 = (v3013 ^ v2964)
   t16 = (v3024 ^ v3017)
   t17 = (v3046 ^ v3044)
   t18 = (v3048 * v3044)
   t19 = (v3059 >> 0x3c)
   t20 = (v3068 >> 0x20)
   t21 = (v3070 >> (zext<64>(extract<7:0>(v3061)) & 0x3f))
   t22 = (v3077 ^ v3055)
   t23 = (v3084 * v3044)
   t24 = (v3091 ^ v2964)
   t25 = (v3115 ^ v3113)
   t26 = (v3117 * v3113)
   t27 = (v3128 >> 0x3c)
   t28 = (v3137 >> 0x20)
   t29 = (v3139 >> (zext<64>(extract<7:0>(v3130)) & 0x3f))
   t30 = (v3153 ^ v3095)
   t31 = (v3146 ^ v3124)
   t32 = (v3162 * v3113)
   t33 = (v3169 ^ v2964)
   t34 = (v3182 ^ v3180)
   t35 = (v3184 * v3180)
   t36 = (v3195 >> 0x3c)
   t37 = (v3204 >> 0x20)
   t38 = (v3206 >> (zext<64>(extract<7:0>(v3197)) & 0x3f))
   t39 = (v3220 ^ v3173)
   t40 = (v3213 ^ v3191)
   t41 = (v3240 * v3180)
   t42 = (v3255 ^ v3251)
   t43 = (v3257 * v3251)
   t44 = (v3268 >> 0x3c)
   t45 = (v3277 >> 0x20)
   t46 = (v3279 >> (zext<64>(extract<7:0>(v3270)) & 0x3f))
   t47 = (v3286 ^ v3264)
   t48 = (v3293 * v3251)
   t49 = (v3247 ^ v3300)
   t50 = concat(0xc14ccfc99d522a, ((v3345 == 1) ? 0x1 : 0x0))
   t51 = (v3355 ^ v3353)
   t52 = (v3368 * v3353)
   t53 = (v3379 >> 0x3c)
   t54 = (v3388 >> 0x20)
   t55 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
   t56 = (v3397 ^ v3375)
   t57 = (v3404 * v3353)
   t58 = (v3411 ^ v3300)
   t59 = concat(extract<63:8>(v2247), ((v3441 == 1) ? 0x1 : 0x0))
   t60 = (v3253 ^ v3449)
   t61 = (v3451 * v3449)
   t62 = (v3462 >> 0x3c)
   t63 = (v3471 >> 0x20)
   t64 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t65 = (v3480 ^ v3458)
   t66 = (v3487 * v3449)
   t67 = (v3494 ^ v3300)
   t68 = concat(extract<63:8>(v3464), ((v3513 == 1) ? 0x1 : 0x0))
   t69 = concat(extract<63:8>(v2247), (((v3441 == 1) ? 0x1 : 0x0) & ((v3345 == 1) ? 0x1 : 0x0)))
   t70 = concat(extract<63:8>(v2247), ((((v3441 == 1) ? 0x1 : 0x0) & ((v3345 == 1) ? 0x1 : 0x0)) & ((v3513 == 1) ? 0x1 : 0x0)))
   t71 = (v3535 + v2050)
   t72 = (v3556 * v2058)
   t73 = zext<?>(v3574)
   t74 = (v3222 | v3026)
   t75 = (v3597 | v3155)
   t76 = concat(0x0, ((v3609 == 0) ? 0x1 : 0x0))
   t77 = zext<?>(v3630)
   t78 = (v3640 * v3633)
   t79 = (v3650 ^ v3648)
   t80 = (v3652 * v3648)
   t81 = (v3663 >> 0x3c)
   t82 = (v3672 >> 0x20)
   t83 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t84 = (v3688 + v3642)
   t85 = (v3681 ^ v3659)
   t86 = (v3700 * v3648)
   t87 = (v3713 ^ v3711)
   t88 = (v3715 * v3711)
   t89 = (v3726 >> 0x3c)
   t90 = (v3735 >> 0x20)
   t91 = (v3737 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
   t92 = (v3753 ^ v3751)
   t93 = (v3755 * v3751)
   t94 = (v3766 >> 0x3c)
   t95 = (v3775 >> 0x20)
   t96 = (v3777 >> (zext<64>(extract<7:0>(v3768)) & 0x3f))
   t97 = (v3744 ^ v3722)
   t98 = (v3791 * v3711)
   t99 = (v3784 ^ v3762)
  t100 = (v3802 * v3751)
  t101 = (v3809 ^ v3798)
  t102 = (v3820 ^ v3813)
  t103 = (v3831 ^ v3829)
  t104 = (v3833 * v3829)
  t105 = (v3844 >> 0x3c)
  t106 = (v3853 >> 0x20)
  t107 = (v3855 >> (zext<64>(extract<7:0>(v3846)) & 0x3f))
  t108 = (v3862 ^ v3840)
  t109 = (v3869 * v3829)
  t110 = (v3876 ^ v3798)
  t111 = (v3887 ^ v3880)
  t112 = (v3707 ^ v3798)
  t113 = (v3929 + v3911)
  t114 = (v3889 | v3822)
  t115 = concat(0x0, ((v3951 == 1) ? 0x1 : 0x0))
  t116 = (v3646 ^ v3955)
  t117 = (v3957 * v3955)
  t118 = (v3968 >> 0x3c)
  t119 = (v3977 >> 0x20)
  t120 = (v3979 >> (zext<64>(extract<7:0>(v3970)) & 0x3f))
  t121 = (v3986 ^ v3964)
  t122 = (v3993 * v3955)
  t123 = (v4000 ^ v3798)
  t124 = concat(0x0, ((v4019 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4025)
  t126 = (v3931 * v4026)
  t127 = (v4209 - v4044)
  t128 = (v4219 + v4044)
  t129 = (v4510 - v4502)
  t130 = (v4520 + v4512)
  t131 = (v4570 | v3026)
  t132 = (v4597 - v4562)
  t133 = (v4572 | v3222)
  t134 = concat(0x0, ((v4636 == 1) ? 0x1 : 0x0))
  t135 = (v4719 ^ v4715)
  t136 = (v4721 * v4715)
  t137 = (v4732 >> 0x3c)
  t138 = (v4741 >> 0x20)
  t139 = (v4743 >> (zext<64>(extract<7:0>(v4734)) & 0x3f))
  t140 = (v4750 ^ v4728)
  t141 = (v4757 * v4715)
  t142 = (v4764 ^ v2964)
  t143 = (v4775 - v4562)
  t144 = (v4777 - v4620)
  t145 = (v4793 + v4785)
  t146 = (v4717 ^ v4803)
  t147 = (v4805 * v4803)
  t148 = (v4816 >> 0x3c)
  t149 = (v4825 >> 0x20)
  t150 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
  t151 = (v4834 ^ v4812)
  t152 = (v4841 * v4803)
  t153 = (v4848 ^ v3300)
  t154 = zext<?>(v4859)
  t155 = (v4795 * v4860)
  t156 = (v4620 + v4867)
  t157 = (v4871 + v4562)
  t158 = (v4881 - v4562)
  t159 = (v4883 - v4620)
  t160 = (v4891 - v4867)
  t161 = (v4907 - v4873)
  t162 = (v4931 + v4923)
  t163 = (v4873 + v4638)
  t164 = (v4957 + v4949)
  t165 = concat(extract<63:8>(v4973), 0x1)
  t166 = concat(extract<63:8>(v4973), 0x4d)
  t167 = (v5025 + v5021)
  t168 = (v5090 * v4666)
  t169 = (v5107 * v5103)
  t170 = (v5113 * v5103)
  t171 = (v5109 + v4666)
  t172 = (v5127 - v4666)
  t173 = (v5137 * v4666)
  t174 = (v5129 + v5115)
  t175 = (v5139 + v5115)
  t176 = concat(0x8ca7a, ((v3513 == 1) ? 0x1 : 0x0))
  t177 = concat(0x8ca7a, (((v3513 == 1) ? 0x1 : 0x0) & ((v3441 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x8ca7a, ((((v3513 == 1) ? 0x1 : 0x0) & ((v3441 == 1) ? 0x1 : 0x0)) & ((v3345 == 1) ? 0x1 : 0x0)))
  t179 = zext<?>(v5441)
  t180 = zext<?>(v5451)
  t181 = concat(extract<63:8>(v5452), 0x0)
  t182 = (v5518 * v5388)
  t183 = extract<127:64>((zext<?>(v5518) * 0xefaee85b23a9fe0c))
  t184 = (v5396 * v5511)
  t185 = (v5521 + v5525)
  t186 = (v5520 + v5307)
  t187 = ((v5529 + v5343) + zext<?>(v5539))
  t188 = (v5642 + v4768)
  t189 = (v5644 + v5692)
  t190 = (v5700 * v4860)
  t191 = (v5692 - v5708)
  t192 = (v5720 + v5712)
  t193 = (v5758 - v5750)
  t194 = (v4852 + v5817)
  t195 = (v5827 + v5819)
  t196 = (v5829 + v5856)
  t197 = (v5984 + v3911)
  t198 = (v5986 * v6013)
  t199 = (v5994 + v6015)
  t200 = (v6038 * v6013)
  t201 = (v6046 * v6044)
  t202 = (v6052 + v6048)
  t203 = (v6048 - v6062)
  t204 = (v6074 + v6066)
  t205 = (v6066 - v6084)
  t206 = (v6096 + v6088)
  t207 = (v6098 * v4860)
  t208 = (v6088 - v6106)
  t209 = (v6118 + v6110)
  t210 = (v6140 + v6132)
  t211 = (v6040 + v5899)
  t212 = (v6154 + v6062)
  t213 = (v6162 + v6084)
  t214 = (v6170 + v6106)
  t215 = (v6202 + v6194)
  t216 = (v6204 + v4973)
  t217 = zext<?>(v6234)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2247)
  t275 = extract<55:48>(v2247)
  t276 = extract<47:40>(v2247)
  t277 = extract<39:32>(v2247)
  t278 = extract<31:24>(v2247)
  t279 = extract<23:16>(v2247)
  t280 = extract<15:8>(v2247)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v3026)
  t303 = extract<55:48>(v3026)
  t304 = extract<47:40>(v3026)
  t305 = extract<39:32>(v3026)
  t306 = extract<31:24>(v3026)
  t307 = extract<23:16>(v3026)
  t308 = extract<15:8>(v3026)
  t309 = extract<63:56>(v2964)
  t310 = extract<55:48>(v2964)
  t311 = extract<47:40>(v2964)
  t312 = extract<39:32>(v2964)
  t313 = extract<31:24>(v2964)
  t314 = extract<23:16>(v2964)
  t315 = extract<15:8>(v2964)
  t316 = extract<63:56>(v3222)
  t317 = extract<55:48>(v3222)
  t318 = extract<47:40>(v3222)
  t319 = extract<39:32>(v3222)
  t320 = extract<31:24>(v3222)
  t321 = extract<23:16>(v3222)
  t322 = extract<15:8>(v3222)
  t323 = (v3330 - v3337)
  t324 = extract<63:56>(v3253)
  t325 = extract<55:48>(v3253)
  t326 = extract<47:40>(v3253)
  t327 = extract<39:32>(v3253)
  t328 = extract<31:24>(v3253)
  t329 = extract<23:16>(v3253)
  t330 = extract<15:8>(v3253)
  t331 = extract<63:56>(v3300)
  t332 = extract<55:48>(v3300)
  t333 = extract<47:40>(v3300)
  t334 = extract<39:32>(v3300)
  t335 = extract<31:24>(v3300)
  t336 = extract<23:16>(v3300)
  t337 = extract<15:8>(v3300)
  t338 = (v3415 - v3433)
  t339 = ((v3441 == 1) ? 0x1 : 0x0)
  t340 = (v3498 - v3505)
  t341 = ((v3513 == 1) ? 0x1 : 0x0)
  t342 = extract<63:56>(v3537)
  t343 = extract<55:48>(v3537)
  t344 = extract<47:40>(v3537)
  t345 = extract<39:32>(v3537)
  t346 = extract<31:24>(v3537)
  t347 = extract<23:16>(v3537)
  t348 = extract<15:8>(v3537)
  t349 = extract<63:56>(v3558)
  t350 = extract<55:48>(v3558)
  t351 = extract<47:40>(v3558)
  t352 = extract<39:32>(v3558)
  t353 = extract<31:24>(v3558)
  t354 = extract<23:16>(v3558)
  t355 = extract<15:8>(v3558)
  t356 = ((((v3441 == 1) ? 0x1 : 0x0) & ((v3345 == 1) ? 0x1 : 0x0)) & ((v3513 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v3573)
  t358 = ((v3609 == 0) ? 0x1 : 0x0)
  t359 = zext<?>(v3629)
  t360 = extract<63:56>(v3911)
  t361 = extract<55:48>(v3911)
  t362 = extract<47:40>(v3911)
  t363 = extract<39:32>(v3911)
  t364 = extract<31:24>(v3911)
  t365 = extract<23:16>(v3911)
  t366 = extract<15:8>(v3911)
  t367 = (v4004 - v4011)
  t368 = (extract<31:0>(v4023) & extract<31:0>(v3953))
  t369 = extract<63:56>(v4026)
  t370 = extract<55:48>(v4026)
  t371 = extract<47:40>(v4026)
  t372 = extract<39:32>(v4026)
  t373 = extract<31:24>(v4025)
  t374 = extract<23:16>(v4025)
  t375 = extract<15:8>(v4025)
  t376 = (extract<31:0>(v4713) & 0x1)
  t377 = extract<63:56>(v4973)
  t378 = extract<55:48>(v4973)
  t379 = extract<47:40>(v4973)
  t380 = extract<39:32>(v4973)
  t381 = extract<31:24>(v4973)
  t382 = extract<23:16>(v4973)
  t383 = extract<15:8>(v4973)
  t384 = extract<63:56>(v4981)
  t385 = extract<55:48>(v4981)
  t386 = extract<47:40>(v4981)
  t387 = extract<39:32>(v4981)
  t388 = extract<31:24>(v4981)
  t389 = extract<23:16>(v4981)
  t390 = extract<15:8>(v4981)
  t391 = extract<63:56>(v5027)
  t392 = extract<55:48>(v5027)
  t393 = extract<47:40>(v5027)
  t394 = extract<39:32>(v5027)
  t395 = extract<31:24>(v5027)
  t396 = extract<23:16>(v5027)
  t397 = extract<15:8>(v5027)
  t398 = extract<63:56>(v5071)
  t399 = extract<55:48>(v5071)
  t400 = extract<47:40>(v5071)
  t401 = extract<39:32>(v5071)
  t402 = extract<31:24>(v5071)
  t403 = extract<23:16>(v5071)
  t404 = extract<15:8>(v5071)
  t405 = extract<63:56>(v4860)
  t406 = extract<55:48>(v4860)
  t407 = extract<47:40>(v4860)
  t408 = extract<39:32>(v4860)
  t409 = extract<31:24>(v4859)
  t410 = extract<23:16>(v4859)
  t411 = extract<15:8>(v4859)
  t412 = extract<63:56>(v5194)
  t413 = extract<55:48>(v5194)
  t414 = extract<47:40>(v5194)
  t415 = extract<39:32>(v5194)
  t416 = extract<31:24>(v5194)
  t417 = extract<23:16>(v5194)
  t418 = extract<15:8>(v5194)
  t419 = ((((v3513 == 1) ? 0x1 : 0x0) & ((v3441 == 1) ? 0x1 : 0x0)) & ((v3345 == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v5440)
  t421 = (0x1 | v4859)
  t422 = extract<63:56>(v5537)
  t423 = extract<55:48>(v5537)
  t424 = extract<47:40>(v5537)
  t425 = extract<39:32>(v5537)
  t426 = extract<31:24>(v5537)
  t427 = extract<23:16>(v5537)
  t428 = extract<15:8>(v5537)
  t429 = extract<63:56>(v5545)
  t430 = extract<55:48>(v5545)
  t431 = extract<47:40>(v5545)
  t432 = extract<39:32>(v5545)
  t433 = extract<31:24>(v5545)
  t434 = extract<23:16>(v5545)
  t435 = extract<15:8>(v5545)
  t436 = extract<63:56>(v5798)
  t437 = extract<55:48>(v5798)
  t438 = extract<47:40>(v5798)
  t439 = extract<39:32>(v5798)
  t440 = extract<31:24>(v5798)
  t441 = extract<23:16>(v5798)
  t442 = extract<15:8>(v5798)
  t443 = extract<63:56>(v6019)
  t444 = extract<55:48>(v6019)
  t445 = extract<47:40>(v6019)
  t446 = extract<39:32>(v6019)
  t447 = extract<31:24>(v6019)
  t448 = extract<23:16>(v6019)
  t449 = extract<15:8>(v6019)
  t450 = concat(v5889, v5890, v5891, v5892, v5893, v5894, v5895, v5896, v5807, v5808, v5809, v5810, v5811, v5812, v5813, v5814)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x180b84b70: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18122cc9d: mov rbp, rsp
    rbp = v2791;

    // 0x18122cca7: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18122ccac: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2752;

    // 0x18122ccd7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18122ccf5: mov r14, rcx
    r14 = v2848;

    // 0x18122cd17: mov rdx, rsi
    rdx = v2813;

    // 0x18122cd1a: xor rdx, rax
    rdx = t1;

    // 0x18122cd1d: imul rdx, rax
    rdx = t2;

    // 0x18122cd21: mov rcx, rdx
    rcx = v2924;

    // 0x18122cd24: shr rcx, 0x3c
    rcx = t3;

    // 0x18122cd28: mov rdi, rdx
    rdi = v2924;

    // 0x18122cd2b: shr rdi, 0x20
    rdi = t4;

    // 0x18122cd2f: shr rdi, cl
    rdi = t5;

    // 0x18122cd32: xor rdi, rdx
    rdi = t6;

    // 0x18122cd35: imul rdi, rax
    rdi = t7;

    // 0x18122cd39: mov r9, rdi
    r9 = v2960;

    // 0x18122cd46: mov rdx, rsi
    rdx = v2813;

    // 0x18122cd49: xor rdx, rax
    rdx = t8;

    // 0x18122cd4c: imul rdx, rax
    rdx = t9;

    // 0x18122cd50: mov rcx, rdx
    rcx = v2977;

    // 0x18122cd53: shr rcx, 0x3c
    rcx = t10;

    // 0x18122cd57: mov rdi, rdx
    rdi = v2977;

    // 0x18122cd5a: shr rdi, 0x20
    rdi = t11;

    // 0x18122cd5e: shr rdi, cl
    rdi = t12;

    // 0x18122cd61: xor rdi, rdx
    rdi = t13;

    // 0x18122cd64: imul rdi, rax
    rdi = t14;

    // 0x18122cd68: xor rdi, r9
    rdi = t15;

    // 0x18122cd75: xor rax, rdi
    rax = t16;

    // 0x18122cd86: mov rdi, rsi
    rdi = v2813;

    // 0x18122cd89: xor rdi, rax
    rdi = t17;

    // 0x18122cd8c: imul rdi, rax
    rdi = t18;

    // 0x18122cd90: mov rcx, rdi
    rcx = v3055;

    // 0x18122cd93: shr rcx, 0x3c
    rcx = t19;

    // 0x18122cd97: mov rdx, rdi
    rdx = v3055;

    // 0x18122cd9a: shr rdx, 0x20
    rdx = t20;

    // 0x18122cd9e: shr rdx, cl
    rdx = t21;

    // 0x18122cda1: xor rdx, rdi
    rdx = t22;

    // 0x18122cda4: imul rdx, rax
    rdx = t23;

    // 0x18122cda8: xor rdx, r9
    rdx = t24;

    // 0x18122cdb9: mov r10, rsi
    r10 = v2813;

    // 0x18122cdbc: xor r10, rdi
    r10 = t25;

    // 0x18122cdbf: imul r10, rdi
    r10 = t26;

    // 0x18122cdc3: mov rcx, r10
    rcx = v3124;

    // 0x18122cdc6: shr rcx, 0x3c
    rcx = t27;

    // 0x18122cdca: mov rax, r10
    rax = v3124;

    // 0x18122cdcd: shr rax, 0x20
    rax = t28;

    // 0x18122cdd1: shr rax, cl
    rax = t29;

    // 0x18122cdde: xor r13, rdx
    r13 = t30;

    // 0x18122cde1: xor rax, r10
    rax = t31;

    // 0x18122cde4: imul rax, rdi
    rax = t32;

    // 0x18122cde8: xor rax, r9
    rax = t33;

    // 0x18122cdf5: mov r10, rsi
    r10 = v2813;

    // 0x18122cdf8: xor r10, rdi
    r10 = t34;

    // 0x18122cdfb: imul r10, rdi
    r10 = t35;

    // 0x18122cdff: mov rcx, r10
    rcx = v3191;

    // 0x18122ce02: shr rcx, 0x3c
    rcx = t36;

    // 0x18122ce06: mov rdx, r10
    rdx = v3191;

    // 0x18122ce09: shr rdx, 0x20
    rdx = t37;

    // 0x18122ce0d: shr rdx, cl
    rdx = t38;

    // 0x18122ce1a: xor r9, rax
    r9 = t39;

    // 0x18122ce21: xor rdx, r10
    rdx = t40;

    // 0x18122ce24: imul rdx, rdi
    rdx = t41;

    // 0x18122ce32: mov r10, rsi
    r10 = v2813;

    // 0x18122ce35: mov rdi, rsi
    rdi = v2813;

    // 0x18122ce38: xor rdi, rax
    rdi = t42;

    // 0x18122ce3b: imul rdi, rax
    rdi = t43;

    // 0x18122ce3f: mov rcx, rdi
    rcx = v3264;

    // 0x18122ce42: shr rcx, 0x3c
    rcx = t44;

    // 0x18122ce46: mov rsi, rdi
    rsi = v3264;

    // 0x18122ce49: shr rsi, 0x20
    rsi = t45;

    // 0x18122ce4d: shr rsi, cl
    rsi = t46;

    // 0x18122ce50: xor rsi, rdi
    rsi = t47;

    // 0x18122ce53: imul rsi, rax
    rsi = t48;

    // 0x18122ce6a: xor rdx, rsi
    rdx = t49;

    // 0x18122ce7a: sete r8b
    r8 = t50;

    // 0x18122ce8c: mov rdx, r10
    rdx = v3253;

    // 0x18122ce96: xor rdx, rax
    rdx = t51;

    // 0x18122ce99: imul rdx, rax
    rdx = t52;

    // 0x18122ce9d: mov rcx, rdx
    rcx = v3375;

    // 0x18122cea0: shr rcx, 0x3c
    rcx = t53;

    // 0x18122cea4: mov rdi, rdx
    rdi = v3375;

    // 0x18122cea7: shr rdi, 0x20
    rdi = t54;

    // 0x18122ceab: shr rdi, cl
    rdi = t55;

    // 0x18122ceae: xor rdi, rdx
    rdi = t56;

    // 0x18122ceb1: imul rdi, rax
    rdi = t57;

    // 0x18122ceb5: xor rdi, rsi
    rdi = t58;

    // 0x18122cec9: sete bl
    rbx = t59;

    // 0x18122ced9: xor r10, rax
    r10 = t60;

    // 0x18122cedc: imul r10, rax
    r10 = t61;

    // 0x18122cee0: mov rcx, r10
    rcx = v3458;

    // 0x18122cee3: shr rcx, 0x3c
    rcx = t62;

    // 0x18122cee7: mov rdi, r10
    rdi = v3458;

    // 0x18122ceea: shr rdi, 0x20
    rdi = t63;

    // 0x18122ceee: shr rdi, cl
    rdi = t64;

    // 0x18122cef1: xor rdi, r10
    rdi = t65;

    // 0x18122cef4: imul rdi, rax
    rdi = t66;

    // 0x18122cef8: xor rdi, rsi
    rdi = t67;

    // 0x18122cf08: sete cl
    rcx = t68;

    // 0x18122cf0e: and bl, r8b
    rbx = t69;

    // 0x18122cf11: and bl, cl
    rbx = t70;

    // 0x18122cf1d: add rcx, qword ptr [r12 + 0x38]
    rcx = t71;

    // 0x18122cf33: imul rcx, qword ptr [r12 + 0x120]
    rcx = t72;

    // 0x18122cf43: movzx eax, bl
    rax = t73;

    // 0x18122cf49: mov rcx, rax
    rcx = v3577;

    // 0x18122cf50: or r9, qword ptr [rbp - 0x18]
    r9 = t74;

    // 0x18122cf54: or r9, r13
    r9 = t75;

    // 0x18122cf57: mov r9, r13
    r9 = v3155;

    // 0x18122cf5a: setne al
    rax = t76;

    // 0x18122cf60: or r11b, al
    r11 = t76;

    // 0x18122cf63: movzx eax, r11b
    rax = t77;

    // 0x18122cf67: or rax, rcx
    rax = v3631;

    // 0x18122cf74: imul rdi, rax
    rdi = t78;

    // 0x18122cf78: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18122cf8a: mov r10, rdx
    r10 = v3646;

    // 0x18122cf8d: xor r10, rax
    r10 = t79;

    // 0x18122cf90: imul r10, rax
    r10 = t80;

    // 0x18122cf94: mov rcx, r10
    rcx = v3659;

    // 0x18122cf97: shr rcx, 0x3c
    rcx = t81;

    // 0x18122cf9b: mov rsi, r10
    rsi = v3659;

    // 0x18122cf9e: shr rsi, 0x20
    rsi = t82;

    // 0x18122cfa2: shr rsi, cl
    rsi = t83;

    // 0x18122cfaf: add rcx, rdi
    rcx = t84;

    // 0x18122cfb2: mov r8, rcx
    r8 = v3690;

    // 0x18122cfb5: xor rsi, r10
    rsi = t85;

    // 0x18122cfb8: imul rsi, rax
    rsi = t86;

    // 0x18122cfc6: mov r10, rdx
    r10 = v3646;

    // 0x18122cfc9: xor r10, rdi
    r10 = t87;

    // 0x18122cfcc: imul r10, rdi
    r10 = t88;

    // 0x18122cfd0: mov rcx, r10
    rcx = v3722;

    // 0x18122cfd3: shr rcx, 0x3c
    rcx = t89;

    // 0x18122cfd7: mov rax, r10
    rax = v3722;

    // 0x18122cfda: shr rax, 0x20
    rax = t90;

    // 0x18122cfde: shr rax, cl
    rax = t91;

    // 0x18122cfeb: mov r14, rdx
    r14 = v3646;

    // 0x18122cfee: xor r14, rbx
    r14 = t92;

    // 0x18122cff1: imul r14, rbx
    r14 = t93;

    // 0x18122cff5: mov rcx, r14
    rcx = v3762;

    // 0x18122cff8: shr rcx, 0x3c
    rcx = t94;

    // 0x18122cffc: mov r15, r14
    r15 = v3762;

    // 0x18122cfff: shr r15, 0x20
    r15 = t95;

    // 0x18122d003: shr r15, cl
    r15 = t96;

    // 0x18122d006: xor rax, r10
    rax = t97;

    // 0x18122d009: imul rax, rdi
    rax = t98;

    // 0x18122d00d: xor r15, r14
    r15 = t99;

    // 0x18122d010: imul r15, rbx
    r15 = t100;

    // 0x18122d014: xor r15, rax
    r15 = t101;

    // 0x18122d021: xor r10, r15
    r10 = t102;

    // 0x18122d02e: mov rbx, rdx
    rbx = v3646;

    // 0x18122d031: xor rbx, rdi
    rbx = t103;

    // 0x18122d034: imul rbx, rdi
    rbx = t104;

    // 0x18122d038: mov rcx, rbx
    rcx = v3840;

    // 0x18122d03b: shr rcx, 0x3c
    rcx = t105;

    // 0x18122d03f: mov r14, rbx
    r14 = v3840;

    // 0x18122d042: shr r14, 0x20
    r14 = t106;

    // 0x18122d046: shr r14, cl
    r14 = t107;

    // 0x18122d049: xor r14, rbx
    r14 = t108;

    // 0x18122d04c: imul r14, rdi
    r14 = t109;

    // 0x18122d050: xor r14, rax
    r14 = t110;

    // 0x18122d05d: xor rcx, r14
    rcx = t111;

    // 0x18122d06d: xor rsi, rax
    rsi = t112;

    // 0x18122d081: add rdi, rsi
    rdi = t113;

    // 0x18122d086: or rcx, r10
    rcx = t114;

    // 0x18122d089: sete bl
    rbx = t115;

    // 0x18122d096: xor rdx, r10
    rdx = t116;

    // 0x18122d099: imul rdx, r10
    rdx = t117;

    // 0x18122d09d: mov rcx, rdx
    rcx = v3964;

    // 0x18122d0a0: shr rcx, 0x3c
    rcx = t118;

    // 0x18122d0a4: mov r14, rdx
    r14 = v3964;

    // 0x18122d0a7: shr r14, 0x20
    r14 = t119;

    // 0x18122d0ab: shr r14, cl
    r14 = t120;

    // 0x18122d0ae: xor r14, rdx
    r14 = t121;

    // 0x18122d0b1: imul r14, r10
    r14 = t122;

    // 0x18122d0b5: xor r14, rax
    r14 = t123;

    // 0x18122d0ca: sete al
    rax = t124;

    // 0x18122d0cd: and eax, ebx
    rax = t125;

    // 0x18122d0d6: imul rdi, rax
    rdi = t126;

    // 0x18122d0e4: mov r11, qword ptr [rbp - 0x50]
    r11 = v2815;

    // 0x18122d10b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2850;

    // 0x18122d10f: mov rbx, rsi
    rbx = v4085;

    // 0x18122d112: xor rbx, rax
    rbx = v4083;

    // 0x18122d119: mov rcx, rbx
    rcx = v4096;

    // 0x18122d120: mov r10, rbx
    r10 = v4096;

    // 0x18122d13b: mov r14, rsi
    r14 = v4085;

    // 0x18122d13e: xor r14, rbx
    r14 = v4136;

    // 0x18122d145: mov rcx, r14
    rcx = v4147;

    // 0x18122d14c: mov rax, r14
    rax = v4147;

    // 0x18122d176: sub r13, rdi
    r13 = t127;

    // 0x18122d179: imul r13, rcx
    r13 = v4211;

    // 0x18122d19b: mov r14, rsi
    r14 = v4085;

    // 0x18122d19e: xor r14, r10
    r14 = v4243;

    // 0x18122d1a5: mov rcx, r14
    rcx = v4254;

    // 0x18122d1ac: mov r15, r14
    r15 = v4254;

    // 0x18122d1e1: mov r14, rsi
    r14 = v4085;

    // 0x18122d1e4: mov r8, rsi
    r8 = v4085;

    // 0x18122d1e7: xor r14, r10
    r14 = v4323;

    // 0x18122d1ee: mov rcx, r14
    rcx = v4336;

    // 0x18122d1f5: mov r15, r14
    r15 = v4336;

    // 0x18122d22f: mov rbx, r8
    rbx = v4327;

    // 0x18122d232: xor rbx, r10
    rbx = v4415;

    // 0x18122d239: mov rcx, rbx
    rcx = v4426;

    // 0x18122d240: mov r8, rbx
    r8 = v4426;

    // 0x18122d264: add r13, rdi
    r13 = t128;

    // 0x18122d267: mov rax, r8
    rax = v4484;

    // 0x18122d26a: sub rax, r13
    rax = t129;

    // 0x18122d277: add rdx, rax
    rdx = t130;

    // 0x18122d295: add rdx, r13
    rdx = v4502;

    // 0x18122d298: mov rcx, r9
    rcx = v3611;

    // 0x18122d29b: or rcx, qword ptr [rbp - 0x18]
    rcx = t131;

    // 0x18122d2b6: sub rsi, rdx
    rsi = t132;

    // 0x18122d2c0: imul rsi, rax
    rsi = v4599;

    // 0x18122d2c7: or rcx, qword ptr [rbp - 0x40]
    rcx = t133;

    // 0x18122d2cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18122d2d3: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18122d2dc: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18122d2e1: mov r13, qword ptr [r12 + 0x80]
    r13 = v2049;

    // 0x18122d314: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2873;

    // 0x18122d31c: sete r9b
    r9 = t134;

    // 0x18122d32a: mov r8, qword ptr [rbp - 0x88]
    r8 = v3253;

    // 0x18122d331: mov r10, r8
    r10 = v4717;

    // 0x18122d334: xor r10, rax
    r10 = t135;

    // 0x18122d337: imul r10, rax
    r10 = t136;

    // 0x18122d33b: mov rcx, r10
    rcx = v4728;

    // 0x18122d33e: shr rcx, 0x3c
    rcx = t137;

    // 0x18122d342: mov rbx, r10
    rbx = v4728;

    // 0x18122d345: shr rbx, 0x20
    rbx = t138;

    // 0x18122d349: shr rbx, cl
    rbx = t139;

    // 0x18122d34c: xor rbx, r10
    rbx = t140;

    // 0x18122d34f: imul rbx, rax
    rbx = t141;

    // 0x18122d353: xor rbx, qword ptr [rbp - 0x28]
    rbx = t142;

    // 0x18122d357: mov rcx, rbx
    rcx = v4768;

    // 0x18122d35a: sub rcx, rdx
    rcx = t143;

    // 0x18122d35d: sub rcx, rsi
    rcx = t144;

    // 0x18122d36a: add rax, rcx
    rax = t145;

    // 0x18122d377: xor r8, r10
    r8 = t146;

    // 0x18122d37a: imul r8, r10
    r8 = t147;

    // 0x18122d37e: mov rcx, r8
    rcx = v4812;

    // 0x18122d381: shr rcx, 0x3c
    rcx = t148;

    // 0x18122d385: mov r15, r8
    r15 = v4812;

    // 0x18122d388: shr r15, 0x20
    r15 = t149;

    // 0x18122d38c: shr r15, cl
    r15 = t150;

    // 0x18122d38f: xor r15, r8
    r15 = t151;

    // 0x18122d392: imul r15, r10
    r15 = t152;

    // 0x18122d396: xor r15, qword ptr [rbp - 0x48]
    r15 = t153;

    // 0x18122d39a: and r9d, dword ptr [rbp - 0x1c]
    r9 = t154;

    // 0x18122d39e: imul rax, r9
    rax = t155;

    // 0x18122d3a2: lea rcx, [rsi + rax]
    rcx = t156;

    // 0x18122d3a6: add rcx, rdx
    rcx = t157;

    // 0x18122d3a9: mov r10, r15
    r10 = v4852;

    // 0x18122d3ac: sub r10, rdx
    r10 = t158;

    // 0x18122d3af: sub r10, rsi
    r10 = t159;

    // 0x18122d3b2: sub r10, rax
    r10 = t160;

    // 0x18122d3bf: sub rax, rcx
    rax = t161;

    // 0x18122d3cb: sub r10, rax
    r10 = v4899;

    // 0x18122d3d8: add rdx, r10
    rdx = t162;

    // 0x18122d3db: add rcx, qword ptr [rbp - 0x18]
    rcx = t163;

    // 0x18122d3df: add rcx, rax
    rcx = v4941;

    // 0x18122d3ec: add rax, rcx
    rax = t164;

    // 0x18122d3ef: mov r10, qword ptr [rbp - 0x58]
    r10 = v3577;

    // 0x18122d3f7: add rax, rdx
    rax = v4959;

    // 0x18122d3fa: mov rsi, rax
    rsi = v4973;

    // 0x18122d401: mov al, byte ptr [rbp - 9]
    rax = t165;

    // 0x18122d404: or al, r14b
    rax = t166;

    // 0x18122d40d: or rax, r10
    rax = v5005;

    // 0x18122d410: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3537;

    // 0x18122d417: imul rdx, rax
    rdx = v5019;

    // 0x18122d425: add rcx, rdx
    rcx = t167;

    // 0x18122d431: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2850;

    // 0x18122d435: sub rdi, rsi
    rdi = v4664;

    // 0x18122d438: imul rdi, rax
    rdi = v5059;

    // 0x18122d43c: add rdi, rsi
    rdi = v5067;

    // 0x18122d444: mov rcx, r9
    rcx = v4860;

    // 0x18122d44b: imul rcx, r13
    rcx = t168;

    // 0x18122d459: imul rax, rcx
    rax = t169;

    // 0x18122d467: imul rdx, rcx
    rdx = t170;

    // 0x18122d46b: add rax, r13
    rax = t171;

    // 0x18122d46e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3558;

    // 0x18122d475: sub rdi, r13
    rdi = t172;

    // 0x18122d482: imul rcx, r13
    rcx = t173;

    // 0x18122d486: add rdi, rdx
    rdi = t174;

    // 0x18122d489: add rcx, rdx
    rcx = t175;

    // 0x18122d494: add rax, rdi
    rax = v5119;

    // 0x18122d497: sub rcx, rdi
    rcx = v5151;

    // 0x18122d49e: add rcx, rax
    rcx = v5174;

    // 0x18122d4a9: mov rax, qword ptr [rbp - 0x78]
    rax = v3896;

    // 0x18122d4b5: sub r11, rsi
    r11 = v4711;

    // 0x18122d4ca: sub rax, r11
    rax = v5240;

    // 0x18122d4d1: add rax, r11
    rax = v5234;

    // 0x18122d4d4: add rax, rsi
    rax = v5057;

    // 0x18122d4e9: mov r8, qword ptr [rbp - 0x60]
    r8 = v4694;

    // 0x18122d4f0: mov r13, qword ptr [rbp - 0x68]
    r13 = v4681;

    // 0x18122d4f4: or rsi, r13
    rsi = v5294;

    // 0x18122d501: mov rax, rsi
    rax = v5296;

    // 0x18122d50b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4668;

    // 0x18122d513: add r11, rdx
    r11 = v5308;

    // 0x18122d53f: mov rax, rsi
    rax = v5296;

    // 0x18122d545: mov rsi, rax
    rsi = v5361;

    // 0x18122d54c: add rcx, rdx
    rcx = v5362;

    // 0x18122d552: add rsi, r8
    rsi = v5366;

    // 0x18122d555: adc rcx, r10
    rcx = v5380;

    // 0x18122d558: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2888;

    // 0x18122d56b: mov dl, byte ptr [rbp - 6]
    rdx = t176;

    // 0x18122d56e: and dl, byte ptr [rbp - 7]
    rdx = t177;

    // 0x18122d571: and dl, byte ptr [rbp - 8]
    rdx = t178;

    // 0x18122d574: movzx edx, dl
    rdx = t179;

    // 0x18122d579: or eax, r9d
    rax = t180;

    // 0x18122d57c: or edx, eax
    rdx = t180;

    // 0x18122d586: mov al, byte ptr [rbp - 5]
    rax = t181;

    // 0x18122d59d: mov rdi, r10
    rdi = v5507;

    // 0x18122d5a0: or rdi, rdx
    rdi = v5459;

    // 0x18122d5a3: mov rax, rdi
    rax = v5511;

    // 0x18122d5a6: mul rsi
    rax = t182;
    rdx = t183;

    // 0x18122d5a9: imul rcx, rdi
    rcx = t184;

    // 0x18122d5ad: add rdx, rcx
    rdx = t185;

    // 0x18122d5b0: add rax, qword ptr [rbp - 0x38]
    rax = t186;

    // 0x18122d5b4: adc rdx, r11
    rdx = t187;

    // 0x18122d5c7: mov rax, qword ptr [rbp - 0x18]
    rax = v4638;

    // 0x18122d5db: mov rsi, rax
    rsi = v5577;

    // 0x18122d5e5: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4196;

    // 0x18122d5ec: imul rcx, rdi
    rcx = v5587;

    // 0x18122d600: mov rax, qword ptr [rbp - 0x98]
    rax = v4455;

    // 0x18122d60b: or rax, rdi
    rax = v5605;

    // 0x18122d618: add rdi, rbx
    rdi = t188;

    // 0x18122d628: imul r9, rax
    r9 = v5654;

    // 0x18122d636: mov r8, qword ptr [rbp - 0x80]
    r8 = v4607;

    // 0x18122d63a: imul r11, r8
    r11 = v5670;

    // 0x18122d644: add rdi, rsi
    rdi = t189;

    // 0x18122d647: imul rdi, qword ptr [rbp - 0x28]
    rdi = t190;

    // 0x18122d64c: sub rsi, rdi
    rsi = t191;

    // 0x18122d659: add r14, rsi
    r14 = t192;

    // 0x18122d664: add r9, rdi
    r9 = v5708;

    // 0x18122d667: add r9, r14
    r9 = v5742;

    // 0x18122d674: sub rsi, r9
    rsi = t193;

    // 0x18122d67a: add r11, rdi
    r11 = v5708;

    // 0x18122d67d: add r11, r14
    r11 = v5776;

    // 0x18122d680: mov r14, qword ptr [rbp - 0x58]
    r14 = v3577;

    // 0x18122d688: add r11, rsi
    r11 = v5784;

    // 0x18122d693: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4638;

    // 0x18122d697: add r15, rbx
    r15 = t194;

    // 0x18122d6a4: add rsi, r15
    rsi = t195;

    // 0x18122d6aa: mov r11, r8
    r11 = v5678;

    // 0x18122d6bb: imul r8, rdi
    r8 = v5848;

    // 0x18122d6c9: imul rdi, r9
    rdi = v5854;

    // 0x18122d6cd: add rsi, rdi
    rsi = t196;

    // 0x18122d6d7: add r8, rsi
    r8 = v5876;

    // 0x18122d6e2: mov r10, qword ptr [rbp - 0x40]
    r10 = v4651;

    // 0x18122d6e6: mov rdi, rbx
    rdi = v5817;

    // 0x18122d6ec: mov rsi, rdi
    rsi = v5903;

    // 0x18122d6ef: mov r8, rdi
    r8 = v5903;

    // 0x18122d6fc: add rdi, rdx
    rdi = v5923;

    // 0x18122d6ff: sub rsi, rdx
    rsi = v5925;

    // 0x18122d717: imul rdx, r11
    rdx = v5953;

    // 0x18122d730: add rdx, qword ptr [rbp - 0xc8]
    rdx = t197;

    // 0x18122d746: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4026;

    // 0x18122d74d: imul rdx, rsi
    rdx = t198;

    // 0x18122d751: add r8, rdx
    r8 = t199;

    // 0x18122d766: imul rcx, rsi
    rcx = t200;

    // 0x18122d76a: mov rdx, rsi
    rdx = v6013;

    // 0x18122d777: imul rsi, rdx
    rsi = t201;

    // 0x18122d785: add rdx, rsi
    rdx = t202;

    // 0x18122d788: imul rdx, rax
    rdx = v6054;

    // 0x18122d78c: sub rsi, rdx
    rsi = t203;

    // 0x18122d799: add rax, rsi
    rax = t204;

    // 0x18122d79c: imul rax, r11
    rax = v6076;

    // 0x18122d7a0: sub rsi, rax
    rsi = t205;

    // 0x18122d7ad: add rdi, rsi
    rdi = t206;

    // 0x18122d7b0: imul rdi, qword ptr [rbp - 0x28]
    rdi = t207;

    // 0x18122d7b5: sub rsi, rdi
    rsi = t208;

    // 0x18122d7c2: add r8, rsi
    r8 = t209;

    // 0x18122d7c5: imul r8, qword ptr [rbp - 0x30]
    r8 = 0x0;

    // 0x18122d7ca: sub rsi, r8
    rsi = v6110;

    // 0x18122d7d7: add r9, rsi
    r9 = t210;

    // 0x18122d7da: imul r9, r14
    r9 = 0x0;

    // 0x18122d7de: add rcx, r10
    rcx = t211;

    // 0x18122d7e1: add rcx, rdx
    rcx = t212;

    // 0x18122d7e4: add rcx, rax
    rcx = t213;

    // 0x18122d7e7: add rcx, rdi
    rcx = t214;

    // 0x18122d7ea: add rcx, r8
    rcx = v6178;

    // 0x18122d7ed: add rcx, r9
    rcx = v6186;

    // 0x18122d7fa: add rax, rcx
    rax = t215;

    // 0x18122d7fd: add rax, qword ptr [rbp - 0x48]
    rax = t216;

    // 0x18122d808: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803dc7b0: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v5965;

    // 0x1803dc7b8: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t217;

    // 0x1803916a8: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1803916ad;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t225;
    *(uint8_t*)0x7fff001fee7e = t226;
    *(uint8_t*)0x7fff001fee7d = t227;
    *(uint8_t*)0x7fff001fee7c = t228;
    *(uint8_t*)0x7fff001fee7b = t229;
    *(uint8_t*)0x7fff001fee7a = t230;
    *(uint8_t*)0x7fff001fee79 = t231;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t239;
    *(uint8_t*)0x7fff001feebe = t240;
    *(uint8_t*)0x7fff001feebd = t241;
    *(uint8_t*)0x7fff001feebc = t242;
    *(uint8_t*)0x7fff001feebb = t243;
    *(uint8_t*)0x7fff001feeba = t244;
    *(uint8_t*)0x7fff001feeb9 = t245;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t246;
    *(uint8_t*)0x7fff001feec6 = t247;
    *(uint8_t*)0x7fff001feec5 = t248;
    *(uint8_t*)0x7fff001feec4 = t249;
    *(uint8_t*)0x7fff001feec3 = t250;
    *(uint8_t*)0x7fff001feec2 = t251;
    *(uint8_t*)0x7fff001feec1 = t252;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t253;
    *(uint8_t*)0x7fff001feee6 = t254;
    *(uint8_t*)0x7fff001feee5 = t255;
    *(uint8_t*)0x7fff001feee4 = t256;
    *(uint8_t*)0x7fff001feee3 = t257;
    *(uint8_t*)0x7fff001feee2 = t258;
    *(uint8_t*)0x7fff001feee1 = t259;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t260;
    *(uint8_t*)0x7fff001feefe = t261;
    *(uint8_t*)0x7fff001feefd = t262;
    *(uint8_t*)0x7fff001feefc = t263;
    *(uint8_t*)0x7fff001feefb = t264;
    *(uint8_t*)0x7fff001feefa = t265;
    *(uint8_t*)0x7fff001feef9 = t266;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t267;
    *(uint8_t*)0x7fff001fef0e = t268;
    *(uint8_t*)0x7fff001fef0d = t269;
    *(uint8_t*)0x7fff001fef0c = t270;
    *(uint8_t*)0x7fff001fef0b = t271;
    *(uint8_t*)0x7fff001fef0a = t272;
    *(uint8_t*)0x7fff001fef09 = t273;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t274;
    *(uint8_t*)0x7fff001fef36 = t275;
    *(uint8_t*)0x7fff001fef35 = t276;
    *(uint8_t*)0x7fff001fef34 = t277;
    *(uint8_t*)0x7fff001fef33 = t278;
    *(uint8_t*)0x7fff001fef32 = t279;
    *(uint8_t*)0x7fff001fef31 = t280;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t288;
    *(uint8_t*)0x7fff001fef7e = t289;
    *(uint8_t*)0x7fff001fef7d = t290;
    *(uint8_t*)0x7fff001fef7c = t291;
    *(uint8_t*)0x7fff001fef7b = t292;
    *(uint8_t*)0x7fff001fef7a = t293;
    *(uint8_t*)0x7fff001fef79 = t294;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t295;
    *(uint8_t*)0x7fff001fefbe = t296;
    *(uint8_t*)0x7fff001fefbd = t297;
    *(uint8_t*)0x7fff001fefbc = t298;
    *(uint8_t*)0x7fff001fefbb = t299;
    *(uint8_t*)0x7fff001fefba = t300;
    *(uint8_t*)0x7fff001fefb9 = t301;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803916b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b84b81: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b84b8c: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xa63c96c4e97266c9c9df79113ef76ed4;

    // 0x180b84ba2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x18122cc9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18122ccbe: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdc62571360164903;

    // 0x18122ccc1: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x18122ccd1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdc62571360164904;

    // 0x18122ccdf: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2850;

    // 0x18122ccf1: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2873;

    // 0x18122cd02: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5110eaf8b2de4cb;

    // 0x18122cd05: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xc1;
    *(uint8_t*)0x7fff001fede6 = 0x4c;
    *(uint8_t*)0x7fff001fede5 = 0xcf;
    *(uint8_t*)0x7fff001fede4 = 0xc9;
    *(uint8_t*)0x7fff001fede3 = 0x9d;
    *(uint8_t*)0x7fff001fede2 = 0x52;
    *(uint8_t*)0x7fff001fede1 = 0x2a;
    *(uint64_t*)0x7fff001fede0 = v2815;

    // 0x18122cd78: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t302;
    *(uint8_t*)0x7fff001fee1e = t303;
    *(uint8_t*)0x7fff001fee1d = t304;
    *(uint8_t*)0x7fff001fee1c = t305;
    *(uint8_t*)0x7fff001fee1b = t306;
    *(uint8_t*)0x7fff001fee1a = t307;
    *(uint8_t*)0x7fff001fee19 = t308;
    *(uint64_t*)0x7fff001fee18 = v3026;

    // 0x18122cdab: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t309;
    *(uint8_t*)0x7fff001fee0e = t310;
    *(uint8_t*)0x7fff001fee0d = t311;
    *(uint8_t*)0x7fff001fee0c = t312;
    *(uint8_t*)0x7fff001fee0b = t313;
    *(uint8_t*)0x7fff001fee0a = t314;
    *(uint8_t*)0x7fff001fee09 = t315;
    *(uint64_t*)0x7fff001fee08 = v2964;

    // 0x18122ce1d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t316;
    *(uint8_t*)0x7fff001fedf6 = t317;
    *(uint8_t*)0x7fff001fedf5 = t318;
    *(uint8_t*)0x7fff001fedf4 = t319;
    *(uint8_t*)0x7fff001fedf3 = t320;
    *(uint8_t*)0x7fff001fedf2 = t321;
    *(uint8_t*)0x7fff001fedf1 = t322;
    *(uint64_t*)0x7fff001fedf0 = v3222;

    // 0x18122ce57: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2888;

    // 0x18122ce67: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18122ce77: cmp rdx, rax
    *(bytes<0>*)<sym> = t323;

    // 0x18122ce8f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v3253;

    // 0x18122ceb8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t331;
    *(uint8_t*)0x7fff001fedee = t332;
    *(uint8_t*)0x7fff001feded = t333;
    *(uint8_t*)0x7fff001fedec = t334;
    *(uint8_t*)0x7fff001fedeb = t335;
    *(uint8_t*)0x7fff001fedea = t336;
    *(uint8_t*)0x7fff001fede9 = t337;
    *(uint64_t*)0x7fff001fede8 = v3300;

    // 0x18122cec6: cmp rdi, rax
    *(bytes<0>*)<sym> = t338;

    // 0x18122cecc: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = t339;
    *(uint8_t*)0x7fff001fee29 = t339;

    // 0x18122cf05: cmp rdi, rax
    *(bytes<0>*)<sym> = t340;

    // 0x18122cf0b: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = t341;
    *(uint8_t*)0x7fff001fee2a = t341;

    // 0x18122cf22: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t342;
    *(uint8_t*)0x7fff001fed96 = t343;
    *(uint8_t*)0x7fff001fed95 = t344;
    *(uint8_t*)0x7fff001fed94 = t345;
    *(uint8_t*)0x7fff001fed93 = t346;
    *(uint8_t*)0x7fff001fed92 = t347;
    *(uint8_t*)0x7fff001fed91 = t348;
    *(uint64_t*)0x7fff001fed90 = v3537;

    // 0x18122cf3c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t349;
    *(uint8_t*)0x7fff001fed8e = t350;
    *(uint8_t*)0x7fff001fed8d = t351;
    *(uint8_t*)0x7fff001fed8c = t352;
    *(uint8_t*)0x7fff001fed8b = t353;
    *(uint8_t*)0x7fff001fed8a = t354;
    *(uint8_t*)0x7fff001fed89 = t355;
    *(uint64_t*)0x7fff001fed88 = v3558;

    // 0x18122cf43: movzx eax, bl
    *(bytes<0>*)<sym> = t356;
    *(bytes<0>*)<sym> = t357;

    // 0x18122cf4c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3577;

    // 0x18122cf63: movzx eax, r11b
    *(bytes<0>*)<sym> = t358;
    *(bytes<0>*)<sym> = t359;

    // 0x18122d069: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3896;

    // 0x18122d070: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t360;
    *(uint8_t*)0x7fff001fed6e = t361;
    *(uint8_t*)0x7fff001fed6d = t362;
    *(uint8_t*)0x7fff001fed6c = t363;
    *(uint8_t*)0x7fff001fed6b = t364;
    *(uint8_t*)0x7fff001fed6a = t365;
    *(uint8_t*)0x7fff001fed69 = t366;
    *(uint64_t*)0x7fff001fed68 = v3911;

    // 0x18122d0c2: cmp r14, rax
    *(bytes<0>*)<sym> = t367;

    // 0x18122d0cd: and eax, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x18122d0cf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t369;
    *(uint8_t*)0x7fff001fed76 = t370;
    *(uint8_t*)0x7fff001fed75 = t371;
    *(uint8_t*)0x7fff001fed74 = t372;
    *(uint8_t*)0x7fff001fed73 = t373;
    *(uint8_t*)0x7fff001fed72 = t374;
    *(uint8_t*)0x7fff001fed71 = t375;
    *(uint64_t*)0x7fff001fed70 = v4026;

    // 0x18122d0e8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4f19d6666e0574fb;

    // 0x18122d0eb: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18122d0fb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4f19d6666e0574fc;

    // 0x18122d165: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4196;

    // 0x18122d18d: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18122d1cd: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18122d217: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7c33cf23a023c738;

    // 0x18122d221: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18122d24c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4455;

    // 0x18122d25d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xc6;
    *(uint8_t*)0x7fff001feda6 = 0x71;
    *(uint8_t*)0x7fff001feda5 = 0x65;
    *(uint8_t*)0x7fff001feda4 = 0x27;
    *(uint8_t*)0x7fff001feda3 = 0x53;
    *(uint8_t*)0x7fff001feda2 = 0xca;
    *(uint8_t*)0x7fff001feda1 = 0x66;
    *(uint64_t*)0x7fff001feda0 = v4484;

    // 0x18122d28a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5110eaf8b2de4cc;

    // 0x18122d292: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x18122d2bc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4607;

    // 0x18122d2cf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x1a;
    *(uint8_t*)0x7fff001fee1e = 0xba;
    *(uint8_t*)0x7fff001fee1d = 0x2a;
    *(uint8_t*)0x7fff001fee1c = 0xa7;
    *(uint8_t*)0x7fff001fee1b = 0x4;
    *(uint8_t*)0x7fff001fee1a = 0x54;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v4638;

    // 0x18122d2d8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v4651;

    // 0x18122d2f1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4668;

    // 0x18122d2fd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x3e;
    *(uint8_t*)0x7fff001fedca = 0xf7;
    *(uint8_t*)0x7fff001fedc9 = 0x6e;
    *(uint64_t*)0x7fff001fedc8 = v4681;

    // 0x18122d309: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4694;

    // 0x18122d39a: and r9d, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t376;

    // 0x18122d3fd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t377;
    *(uint8_t*)0x7fff001fedee = t378;
    *(uint8_t*)0x7fff001feded = t379;
    *(uint8_t*)0x7fff001fedec = t380;
    *(uint8_t*)0x7fff001fedeb = t381;
    *(uint8_t*)0x7fff001fedea = t382;
    *(uint8_t*)0x7fff001fede9 = t383;
    *(uint64_t*)0x7fff001fede8 = v4973;

    // 0x18122d428: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t384;
    *(uint8_t*)0x7fff001fee46 = t385;
    *(uint8_t*)0x7fff001fee45 = t386;
    *(uint8_t*)0x7fff001fee44 = t387;
    *(uint8_t*)0x7fff001fee43 = t388;
    *(uint8_t*)0x7fff001fee42 = t389;
    *(uint8_t*)0x7fff001fee41 = t390;
    *(uint64_t*)0x7fff001fee40 = v4981;

    // 0x18122d42c: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
    *(uint64_t*)0x7fff001fee78 = v5027;

    // 0x18122d43f: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v5071;

    // 0x18122d447: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t405;
    *(uint8_t*)0x7fff001fee0e = t406;
    *(uint8_t*)0x7fff001fee0d = t407;
    *(uint8_t*)0x7fff001fee0c = t408;
    *(uint8_t*)0x7fff001fee0b = t409;
    *(uint8_t*)0x7fff001fee0a = t410;
    *(uint8_t*)0x7fff001fee09 = t411;
    *(uint64_t*)0x7fff001fee08 = v4860;

    // 0x18122d48c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4917;

    // 0x18122d4a1: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t412;
    *(uint8_t*)0x7fff001feec6 = t413;
    *(uint8_t*)0x7fff001feec5 = t414;
    *(uint8_t*)0x7fff001feec4 = t415;
    *(uint8_t*)0x7fff001feec3 = t416;
    *(uint8_t*)0x7fff001feec2 = t417;
    *(uint8_t*)0x7fff001feec1 = t418;
    *(uint64_t*)0x7fff001feec0 = v5194;

    // 0x18122d4ad: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5213;

    // 0x18122d4d7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5264;

    // 0x18122d507: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x10;
    *(uint8_t*)0x7fff001fedfe = 0x51;
    *(uint8_t*)0x7fff001fedfd = 0x17;
    *(uint8_t*)0x7fff001fedfc = 0xa4;
    *(uint8_t*)0x7fff001fedfb = 0xdc;
    *(uint8_t*)0x7fff001fedfa = 0x56;
    *(uint8_t*)0x7fff001fedf9 = 0x1;
    *(uint64_t*)0x7fff001fedf8 = v5307;

    // 0x18122d574: movzx edx, dl
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x18122d579: or eax, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x18122d5b7: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t422;
    *(uint8_t*)0x7fff001fefc6 = t423;
    *(uint8_t*)0x7fff001fefc5 = t424;
    *(uint8_t*)0x7fff001fefc4 = t425;
    *(uint8_t*)0x7fff001fefc3 = t426;
    *(uint8_t*)0x7fff001fefc2 = t427;
    *(uint8_t*)0x7fff001fefc1 = t428;
    *(uint64_t*)0x7fff001fefc0 = v5537;

    // 0x18122d5bf: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t429;
    *(uint8_t*)0x7fff001fefce = t430;
    *(uint8_t*)0x7fff001fefcd = t431;
    *(uint8_t*)0x7fff001fefcc = t432;
    *(uint8_t*)0x7fff001fefcb = t433;
    *(uint8_t*)0x7fff001fefca = t434;
    *(uint8_t*)0x7fff001fefc9 = t435;
    *(uint64_t*)0x7fff001fefc8 = v5545;

    // 0x18122d68b: mov qword ptr [r12 + 0x198], r11
    *(uint8_t*)0x7fff001fefdf = t436;
    *(uint8_t*)0x7fff001fefde = t437;
    *(uint8_t*)0x7fff001fefdd = t438;
    *(uint8_t*)0x7fff001fefdc = t439;
    *(uint8_t*)0x7fff001fefdb = t440;
    *(uint8_t*)0x7fff001fefda = t441;
    *(uint8_t*)0x7fff001fefd9 = t442;
    *(uint64_t*)0x7fff001fefd8 = v5798;

    // 0x18122d6da: mov qword ptr [r12 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v5880;

    // 0x18122d71e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0xb4;
    *(uint64_t*)0x7fff001fefe8 = v5965;

    // 0x18122d73a: mov qword ptr [r12 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x18122d754: mov qword ptr [r12 + 0x1b8], r8
    *(uint8_t*)0x7fff001fefff = t443;
    *(uint8_t*)0x7fff001feffe = t444;
    *(uint8_t*)0x7fff001feffd = t445;
    *(uint8_t*)0x7fff001feffc = t446;
    *(uint8_t*)0x7fff001feffb = t447;
    *(uint8_t*)0x7fff001feffa = t448;
    *(uint8_t*)0x7fff001feff9 = t449;
    *(uint64_t*)0x7fff001feff8 = v6019;

    // 0x1803dc7b8: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t450;
```
