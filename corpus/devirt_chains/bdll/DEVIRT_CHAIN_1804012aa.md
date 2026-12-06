# Devirtualized pseudocode — chain bdll_1804012aa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804012aa` |
| seed | `0x200f8c21632db93b` |
| insns_emulated | `3362` |
| expected_insns | `644` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x50ab8a1ddaf711f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 647 |
| raw mem_writes | 6375 |
| stmts after lifting | 1882 |
| constant-only writes before fold | 886 |
| constant-only writes after fold  | 886 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 394 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x2f965d4f2641098
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x50ab8a1ddaf711f8
```

## CSE common sub-expressions

```
    t1 = (v3041 ^ v3039)
    t2 = (v3045 * v3039)
    t3 = (v3056 >> 0x3c)
    t4 = (v3065 >> 0x20)
    t5 = (v3067 >> (zext<64>(extract<7:0>(v3058)) & 0x3f))
    t6 = (v3074 ^ v3052)
    t7 = (v3092 ^ v3090)
    t8 = (v3096 * v3090)
    t9 = (v3107 >> 0x3c)
   t10 = (v3116 >> 0x20)
   t11 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
   t12 = (v3088 * v3039)
   t13 = (v3125 ^ v3103)
   t14 = (v3136 * v3090)
   t15 = (v3143 ^ v3132)
   t16 = (v3154 ^ v3147)
   t17 = concat(0x0, ((v3168 == 0) ? 0x1 : 0x0))
   t18 = (v3185 ^ v3183)
   t19 = (v3187 * v3183)
   t20 = (v3198 >> 0x3c)
   t21 = (v3207 >> 0x20)
   t22 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t23 = (v3216 ^ v3194)
   t24 = (v3223 * v3183)
   t25 = (v3230 ^ v3132)
   t26 = (v3252 ^ v3234)
   t27 = concat(0x0, ((v3279 == 0) ? 0x1 : 0x0))
   t28 = (v3274 | v3163)
   t29 = concat(0x0, ((v3295 == 1) ? 0x1 : 0x0))
   t30 = (v3301 ^ v3299)
   t31 = (v3303 * v3299)
   t32 = (v3314 >> 0x3c)
   t33 = (v3323 >> 0x20)
   t34 = (v3325 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
   t35 = (v3332 ^ v3310)
   t36 = (v3339 * v3299)
   t37 = (v3346 ^ v3132)
   t38 = concat(0x0, ((v3379 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3379 == 1) ? 0x1 : 0x0))
   t40 = (v3389 ^ v3387)
   t41 = (v3391 * v3387)
   t42 = (v3402 >> 0x3c)
   t43 = (v3411 >> 0x20)
   t44 = (v3413 >> (zext<64>(extract<7:0>(v3404)) & 0x3f))
   t45 = zext<?>(v3427)
   t46 = (v3420 ^ v3398)
   t47 = (v3446 * v3387)
   t48 = (v3459 ^ v3457)
   t49 = (v3461 * v3457)
   t50 = (v3472 >> 0x3c)
   t51 = (v3481 >> 0x20)
   t52 = (v3483 >> (zext<64>(extract<7:0>(v3474)) & 0x3f))
   t53 = (v3490 ^ v3468)
   t54 = (v3497 * v3457)
   t55 = (v3453 ^ v3504)
   t56 = (v3517 ^ v3515)
   t57 = (v3532 * v3515)
   t58 = (v3543 >> 0x3c)
   t59 = (v3552 >> 0x20)
   t60 = (v3554 >> (zext<64>(extract<7:0>(v3545)) & 0x3f))
   t61 = (v3568 ^ v3508)
   t62 = (v3561 ^ v3539)
   t63 = (v3577 * v3515)
   t64 = (v3584 ^ v3504)
   t65 = (v3595 ^ v3588)
   t66 = (v3597 | v3570)
   t67 = (v3613 ^ v3611)
   t68 = (v3615 * v3611)
   t69 = (v3626 >> 0x3c)
   t70 = (v3635 >> 0x20)
   t71 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t72 = (v3644 ^ v3622)
   t73 = (v3651 * v3611)
   t74 = (v3658 ^ v3504)
   t75 = (v3669 ^ v3662)
   t76 = (v3671 | v3604)
   t77 = concat(0x0, ((v3714 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v3720)
   t79 = (v3777 ^ v3775)
   t80 = (v3779 * v3775)
   t81 = (v3790 >> 0x3c)
   t82 = (v3799 >> 0x20)
   t83 = (v3801 >> (zext<64>(extract<7:0>(v3792)) & 0x3f))
   t84 = (v3817 ^ v3815)
   t85 = (v3819 * v3815)
   t86 = (v3830 >> 0x3c)
   t87 = (v3839 >> 0x20)
   t88 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t89 = (v3808 ^ v3786)
   t90 = (v3855 * v3775)
   t91 = (v3848 ^ v3826)
   t92 = (v3866 * v3815)
   t93 = (v3862 ^ v3873)
   t94 = concat(0x0, ((v3935 == 1) ? 0x1 : 0x0))
   t95 = (v3956 ^ v3943)
   t96 = (v3958 * v3943)
   t97 = (v3969 >> 0x3c)
   t98 = (v3978 >> 0x20)
   t99 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
  t100 = (v3987 ^ v3965)
  t101 = (v3994 * v3943)
  t102 = (v4001 ^ v3873)
  t103 = concat(extract<63:8>(v3826), ((v4020 == 1) ? 0x1 : 0x0))
  t104 = (v3773 ^ v4028)
  t105 = (v4030 * v4028)
  t106 = (v4041 >> 0x3c)
  t107 = (v4050 >> 0x20)
  t108 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
  t109 = (v4059 ^ v4037)
  t110 = (v4066 * v4028)
  t111 = (v4073 ^ v3873)
  t112 = concat(extract<63:8>(v4037), ((v4092 == 1) ? 0x1 : 0x0))
  t113 = (v3381 | v3170)
  t114 = (v3281 | v4100)
  t115 = zext<?>(v4114)
  t116 = concat(extract<63:8>(v4115), (((v4020 == 1) ? 0x1 : 0x0) & ((v3935 == 1) ? 0x1 : 0x0)))
  t117 = concat(extract<63:8>(v4115), ((((v4020 == 1) ? 0x1 : 0x0) & ((v3935 == 1) ? 0x1 : 0x0)) & ((v4092 == 1) ? 0x1 : 0x0)))
  t118 = zext<?>(v4132)
  t119 = (v4107 | v4155)
  t120 = (v4180 | v4162)
  t121 = (v4205 * v4187)
  t122 = (v4211 + v4207)
  t123 = (v4241 + v4231)
  t124 = (v4213 * v2247)
  t125 = (v4610 ^ v4606)
  t126 = (v4612 * v4606)
  t127 = (v4623 >> 0x3c)
  t128 = (v4632 >> 0x20)
  t129 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
  t130 = (v4641 ^ v4619)
  t131 = (v4657 ^ v4655)
  t132 = (v4659 * v4655)
  t133 = (v4670 >> 0x3c)
  t134 = (v4679 >> 0x20)
  t135 = (v4681 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
  t136 = (v4648 * v4606)
  t137 = (v4695 ^ v3132)
  t138 = (v4688 ^ v4666)
  t139 = (v4706 * v4655)
  t140 = (v4713 ^ v3504)
  t141 = (v4724 + v4699)
  t142 = (v4726 * v3428)
  t143 = (v4738 - v4734)
  t144 = (v4748 + v4734)
  t145 = (v4760 - v4752)
  t146 = (v4770 + v4762)
  t147 = (v4772 * v3721)
  t148 = (v4784 - v4752)
  t149 = (v4786 - v4780)
  t150 = (v4804 ^ v4802)
  t151 = (v4806 * v4802)
  t152 = (v4817 >> 0x3c)
  t153 = (v4826 >> 0x20)
  t154 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
  t155 = (v4835 ^ v4813)
  t156 = (v4842 * v4802)
  t157 = (v4849 ^ v3873)
  t158 = (v4875 - v4752)
  t159 = (v4877 - v4780)
  t160 = (v4901 + v4893)
  t161 = (v4752 + v4285)
  t162 = (v4911 + v4780)
  t163 = (v4935 + v4927)
  t164 = (v4986 * v4994)
  t165 = (v4155 | v4162)
  t166 = (v4243 - v4996)
  t167 = (v5018 * v5000)
  t168 = (v4996 + v5030)
  t169 = (v5032 + v5026)
  t170 = (v4598 ^ v5072)
  t171 = (v5081 * v4994)
  t172 = (v5087 * v5083)
  t173 = (v5093 * v5083)
  t174 = (v5089 - v5074)
  t175 = (v5095 + v5074)
  t176 = (v5176 + v5099)
  t177 = (v5168 * v5197)
  t178 = (v5204 + v5148)
  t179 = (v5216 ^ v5072)
  t180 = (v5099 + v5218)
  t181 = (v5107 + v5235)
  t182 = (v5178 - v5235)
  t183 = (v5247 * v5257)
  t184 = (v5264 + v5239)
  t185 = (v5287 - v5289)
  t186 = (v5303 - v5289)
  t187 = (v5289 + v5299)
  t188 = (v5305 - v5299)
  t189 = (v5321 * v5257)
  t190 = (v5329 + v5313)
  t191 = (v5352 * v4187)
  t192 = (v5358 + v5354)
  t193 = (v5360 * v2792)
  t194 = (v5385 - v5383)
  t195 = (v5387 * v5395)
  t196 = (v5397 + v5383)
  t197 = (v5395 | v5433)
  t198 = (v5435 * v4266)
  t199 = (v5442 + v2951)
  t200 = (v5072 - v5218)
  t201 = (v5465 * v5197)
  t202 = (v5473 + v5218)
  t203 = concat(0xb1335adaaece2a, ((v4020 == 1) ? 0x1 : 0x0))
  t204 = concat(0xb1335adaaece2a, (((v4020 == 1) ? 0x1 : 0x0) & ((v4092 == 1) ? 0x1 : 0x0)))
  t205 = concat(0xb1335adaaece2a, ((((v4020 == 1) ? 0x1 : 0x0) & ((v4092 == 1) ? 0x1 : 0x0)) & ((v3935 == 1) ? 0x1 : 0x0)))
  t206 = zext<?>(v5566)
  t207 = zext<?>(v5585)
  t208 = (v5593 * v5522)
  t209 = extract<127:64>((zext<?>(v5593) * 0xc92320d2fa258f4e))
  t210 = (v5604 + v2999)
  t211 = ((v5609 + v3018) + zext<?>(v5618))
  t212 = (v5665 * v5433)
  t213 = (v5669 + v5673)
  t214 = (v5673 - v4717)
  t215 = (v5691 + v5683)
  t216 = (v5683 + v4853)
  t217 = (v5721 + v5713)
  t218 = (v4699 + v5753)
  t219 = (v5763 - v5755)
  t220 = (v5765 * v5583)
  t221 = (v5746 - v5755)
  t222 = (v5777 - v5773)
  t223 = (v5793 + v5785)
  t224 = (v5773 + v5755)
  t225 = (v5811 + v5803)
  t226 = (v4717 + v5753)
  t227 = (v5860 + v5852)
  t228 = (v5889 * v5667)
  t229 = (v5895 + v5891)
  t230 = (v5891 - v5905)
  t231 = (v5917 + v5909)
  t232 = (v5919 * v5583)
  t233 = (v5909 - v5927)
  t234 = (v5939 + v5931)
  t235 = (v5675 + v5905)
  t236 = (v5953 + v5927)
  t237 = (v5977 + v5969)
  t238 = (v5979 + v4949)
  t239 = zext<?>(v6081)
  t240 = (v6174 * v6172)
  t241 = (v6180 >> 0x20)
  t242 = (v6189 >> 0x3c)
  t243 = (v6182 >> (zext<64>(extract<7:0>(v6191)) & 0x3f))
  t244 = (v6198 ^ v6176)
  t245 = (v6207 * v6172)
  t246 = (v6214 ^ v6170)
  t247 = (v6225 * v6218)
  t248 = -(v6227)
  t249 = (v6243 * v6218)
  t250 = -(v6245)
  t251 = (v6261 * v6218)
  t252 = -(v6263)
  t253 = (v6279 * v6218)
  t254 = (v6285 ^ v6170)
  t255 = (v6287 ^ v6281)
  t256 = (v6301 * v6218)
  t257 = (v6307 - v6303)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2247)
  t315 = extract<55:48>(v2247)
  t316 = extract<47:40>(v2247)
  t317 = extract<39:32>(v2247)
  t318 = extract<31:24>(v2247)
  t319 = extract<23:16>(v2247)
  t320 = extract<15:8>(v2247)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v3132)
  t343 = extract<55:48>(v3132)
  t344 = extract<47:40>(v3132)
  t345 = extract<39:32>(v3132)
  t346 = extract<31:24>(v3132)
  t347 = extract<23:16>(v3132)
  t348 = extract<15:8>(v3132)
  t349 = (v3350 - v3357)
  t350 = (extract<31:0>(v3385) & extract<31:0>(v3297))
  t351 = extract<63:56>(v3428)
  t352 = extract<55:48>(v3428)
  t353 = extract<47:40>(v3428)
  t354 = extract<39:32>(v3428)
  t355 = extract<31:24>(v3427)
  t356 = extract<23:16>(v3427)
  t357 = extract<15:8>(v3427)
  t358 = extract<63:56>(v3094)
  t359 = extract<55:48>(v3094)
  t360 = extract<47:40>(v3094)
  t361 = extract<39:32>(v3094)
  t362 = extract<31:24>(v3094)
  t363 = extract<23:16>(v3094)
  t364 = extract<15:8>(v3094)
  t365 = (extract<31:0>(v3718) & 0x1)
  t366 = extract<63:56>(v3721)
  t367 = extract<55:48>(v3721)
  t368 = extract<47:40>(v3721)
  t369 = extract<39:32>(v3721)
  t370 = extract<31:24>(v3720)
  t371 = extract<23:16>(v3720)
  t372 = extract<15:8>(v3720)
  t373 = (v3920 - v3927)
  t374 = ((v3935 == 1) ? 0x1 : 0x0)
  t375 = extract<63:56>(v3773)
  t376 = extract<55:48>(v3773)
  t377 = extract<47:40>(v3773)
  t378 = extract<39:32>(v3773)
  t379 = extract<31:24>(v3773)
  t380 = extract<23:16>(v3773)
  t381 = extract<15:8>(v3773)
  t382 = (v4005 - v4012)
  t383 = ((v4020 == 1) ? 0x1 : 0x0)
  t384 = (v4077 - v4084)
  t385 = ((v4092 == 1) ? 0x1 : 0x0)
  t386 = extract<31:0>(v4022)
  t387 = ((((v4020 == 1) ? 0x1 : 0x0) & ((v3935 == 1) ? 0x1 : 0x0)) & ((v4092 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v4131)
  t389 = extract<63:56>(v4162)
  t390 = extract<55:48>(v4162)
  t391 = extract<47:40>(v4162)
  t392 = extract<39:32>(v4162)
  t393 = extract<63:56>(v4187)
  t394 = extract<55:48>(v4187)
  t395 = extract<47:40>(v4187)
  t396 = extract<39:32>(v4187)
  t397 = extract<31:24>(v4187)
  t398 = extract<23:16>(v4187)
  t399 = extract<15:8>(v4187)
  t400 = extract<63:56>(v4251)
  t401 = extract<55:48>(v4251)
  t402 = extract<47:40>(v4251)
  t403 = extract<39:32>(v4251)
  t404 = extract<31:24>(v4251)
  t405 = extract<23:16>(v4251)
  t406 = extract<15:8>(v4251)
  t407 = extract<63:56>(v4311)
  t408 = extract<55:48>(v4311)
  t409 = extract<47:40>(v4311)
  t410 = extract<39:32>(v4311)
  t411 = extract<31:24>(v4311)
  t412 = extract<23:16>(v4311)
  t413 = extract<15:8>(v4311)
  t414 = extract<63:56>(v4324)
  t415 = extract<55:48>(v4324)
  t416 = extract<47:40>(v4324)
  t417 = extract<39:32>(v4324)
  t418 = extract<31:24>(v4324)
  t419 = extract<23:16>(v4324)
  t420 = extract<15:8>(v4324)
  t421 = extract<63:56>(v4337)
  t422 = extract<55:48>(v4337)
  t423 = extract<47:40>(v4337)
  t424 = extract<39:32>(v4337)
  t425 = extract<31:24>(v4337)
  t426 = extract<23:16>(v4337)
  t427 = extract<15:8>(v4337)
  t428 = extract<63:56>(v4350)
  t429 = extract<55:48>(v4350)
  t430 = extract<47:40>(v4350)
  t431 = extract<39:32>(v4350)
  t432 = extract<31:24>(v4350)
  t433 = extract<23:16>(v4350)
  t434 = extract<15:8>(v4350)
  t435 = extract<63:56>(v4404)
  t436 = extract<55:48>(v4404)
  t437 = extract<47:40>(v4404)
  t438 = extract<39:32>(v4404)
  t439 = extract<31:24>(v4404)
  t440 = extract<23:16>(v4404)
  t441 = extract<15:8>(v4404)
  t442 = extract<63:56>(v4363)
  t443 = extract<55:48>(v4363)
  t444 = extract<47:40>(v4363)
  t445 = extract<39:32>(v4363)
  t446 = extract<31:24>(v4363)
  t447 = extract<23:16>(v4363)
  t448 = extract<15:8>(v4363)
  t449 = extract<63:56>(v4853)
  t450 = extract<55:48>(v4853)
  t451 = extract<47:40>(v4853)
  t452 = extract<39:32>(v4853)
  t453 = extract<31:24>(v4853)
  t454 = extract<23:16>(v4853)
  t455 = extract<15:8>(v4853)
  t456 = extract<63:56>(v4949)
  t457 = extract<55:48>(v4949)
  t458 = extract<47:40>(v4949)
  t459 = extract<39:32>(v4949)
  t460 = extract<31:24>(v4949)
  t461 = extract<23:16>(v4949)
  t462 = extract<15:8>(v4949)
  t463 = extract<63:56>(v5000)
  t464 = extract<55:48>(v5000)
  t465 = extract<47:40>(v5000)
  t466 = extract<39:32>(v5000)
  t467 = extract<31:24>(v5000)
  t468 = extract<23:16>(v5000)
  t469 = extract<15:8>(v5000)
  t470 = extract<63:56>(v4957)
  t471 = extract<55:48>(v4957)
  t472 = extract<47:40>(v4957)
  t473 = extract<39:32>(v4957)
  t474 = extract<31:24>(v4957)
  t475 = extract<23:16>(v4957)
  t476 = extract<15:8>(v4957)
  t477 = extract<63:56>(v5040)
  t478 = extract<55:48>(v5040)
  t479 = extract<47:40>(v5040)
  t480 = extract<39:32>(v5040)
  t481 = extract<31:24>(v5040)
  t482 = extract<23:16>(v5040)
  t483 = extract<15:8>(v5040)
  t484 = extract<63:56>(v5268)
  t485 = extract<55:48>(v5268)
  t486 = extract<47:40>(v5268)
  t487 = extract<39:32>(v5268)
  t488 = extract<31:24>(v5268)
  t489 = extract<23:16>(v5268)
  t490 = extract<15:8>(v5268)
  t491 = extract<63:56>(v5333)
  t492 = extract<55:48>(v5333)
  t493 = extract<47:40>(v5333)
  t494 = extract<39:32>(v5333)
  t495 = extract<31:24>(v5333)
  t496 = extract<23:16>(v5333)
  t497 = extract<15:8>(v5333)
  t498 = extract<63:56>(v5368)
  t499 = extract<55:48>(v5368)
  t500 = extract<47:40>(v5368)
  t501 = extract<39:32>(v5368)
  t502 = extract<31:24>(v5368)
  t503 = extract<23:16>(v5368)
  t504 = extract<15:8>(v5368)
  t505 = extract<63:56>(v5401)
  t506 = extract<55:48>(v5401)
  t507 = extract<47:40>(v5401)
  t508 = extract<39:32>(v5401)
  t509 = extract<31:24>(v5401)
  t510 = extract<23:16>(v5401)
  t511 = extract<15:8>(v5401)
  t512 = extract<63:56>(v5420)
  t513 = extract<55:48>(v5420)
  t514 = extract<47:40>(v5420)
  t515 = extract<39:32>(v5420)
  t516 = extract<31:24>(v5420)
  t517 = extract<23:16>(v5420)
  t518 = extract<15:8>(v5420)
  t519 = extract<63:56>(v5446)
  t520 = extract<55:48>(v5446)
  t521 = extract<47:40>(v5446)
  t522 = extract<39:32>(v5446)
  t523 = extract<31:24>(v5446)
  t524 = extract<23:16>(v5446)
  t525 = extract<15:8>(v5446)
  t526 = extract<63:56>(v5477)
  t527 = extract<55:48>(v5477)
  t528 = extract<47:40>(v5477)
  t529 = extract<39:32>(v5477)
  t530 = extract<31:24>(v5477)
  t531 = extract<23:16>(v5477)
  t532 = extract<15:8>(v5477)
  t533 = ((((v4020 == 1) ? 0x1 : 0x0) & ((v4092 == 1) ? 0x1 : 0x0)) & ((v3935 == 1) ? 0x1 : 0x0))
  t534 = zext<?>(v5565)
  t535 = (0x1 | v3720)
  t536 = extract<63:56>(v5208)
  t537 = extract<55:48>(v5208)
  t538 = extract<47:40>(v5208)
  t539 = extract<39:32>(v5208)
  t540 = extract<31:24>(v5208)
  t541 = extract<23:16>(v5208)
  t542 = extract<15:8>(v5208)
  t543 = extract<63:56>(v5624)
  t544 = extract<55:48>(v5624)
  t545 = extract<47:40>(v5624)
  t546 = extract<39:32>(v5624)
  t547 = extract<31:24>(v5624)
  t548 = extract<23:16>(v5624)
  t549 = extract<15:8>(v5624)
  t550 = extract<63:56>(v5616)
  t551 = extract<55:48>(v5616)
  t552 = extract<47:40>(v5616)
  t553 = extract<39:32>(v5616)
  t554 = extract<31:24>(v5616)
  t555 = extract<23:16>(v5616)
  t556 = extract<15:8>(v5616)
  t557 = extract<63:56>(v5825)
  t558 = extract<55:48>(v5825)
  t559 = extract<47:40>(v5825)
  t560 = extract<39:32>(v5825)
  t561 = extract<31:24>(v5825)
  t562 = extract<23:16>(v5825)
  t563 = extract<15:8>(v5825)
  t564 = extract<63:56>(v5870)
  t565 = extract<55:48>(v5870)
  t566 = extract<47:40>(v5870)
  t567 = extract<39:32>(v5870)
  t568 = extract<31:24>(v5870)
  t569 = extract<23:16>(v5870)
  t570 = extract<15:8>(v5870)
  t571 = concat(v5644, v5645, v5646, v5647, v5648, v5649, v5650, v5651, v5655, v5656, v5657, v5658, v5659, v5660, v5661, v5662)
  t572 = extract<63:56>(v6045)
  t573 = extract<55:48>(v6045)
  t574 = extract<47:40>(v6045)
  t575 = extract<39:32>(v6045)
  t576 = extract<31:24>(v6045)
  t577 = extract<23:16>(v6045)
  t578 = extract<15:8>(v6045)
  t579 = extract<63:56>(v6049)
  t580 = extract<55:48>(v6049)
  t581 = extract<47:40>(v6049)
  t582 = extract<39:32>(v6049)
  t583 = extract<31:24>(v6049)
  t584 = extract<23:16>(v6049)
  t585 = extract<15:8>(v6049)
  t586 = extract<63:56>(v6065)
  t587 = extract<55:48>(v6065)
  t588 = extract<47:40>(v6065)
  t589 = extract<39:32>(v6065)
  t590 = extract<31:24>(v6065)
  t591 = extract<23:16>(v6065)
  t592 = extract<15:8>(v6065)
  t593 = extract<63:56>(v6023)
  t594 = extract<55:48>(v6023)
  t595 = extract<47:40>(v6023)
  t596 = extract<39:32>(v6023)
  t597 = extract<31:24>(v6023)
  t598 = extract<23:16>(v6023)
  t599 = extract<15:8>(v6023)
  t600 = extract<63:56>(v6057)
  t601 = extract<55:48>(v6057)
  t602 = extract<47:40>(v6057)
  t603 = extract<39:32>(v6057)
  t604 = extract<31:24>(v6057)
  t605 = extract<23:16>(v6057)
  t606 = extract<15:8>(v6057)
  t607 = extract<7:0>(v6303)
  t608 = (0x2 * extract<7:0>(v6303))
  t609 = (0x3 * extract<7:0>(v6303))
  t610 = (0x4 * extract<7:0>(v6303))
  t611 = (0x5 * extract<7:0>(v6303))
  t612 = (0x6 * extract<7:0>(v6303))
  t613 = (0x7 * extract<7:0>(v6303))
  t614 = (0x8 * extract<7:0>(v6303))
  t615 = (0x9 * extract<7:0>(v6303))
  t616 = (0xa * extract<7:0>(v6303))
  t617 = (0xb * extract<7:0>(v6303))
  t618 = (0xc * extract<7:0>(v6303))
  t619 = (0xd * extract<7:0>(v6303))
  t620 = (0xe * extract<7:0>(v6303))
  t621 = (0xf * extract<7:0>(v6303))
  t622 = (0x10 * extract<7:0>(v6303))
  t623 = (0x11 * extract<7:0>(v6303))
  t624 = (0x12 * extract<7:0>(v6303))
  t625 = (0x13 * extract<7:0>(v6303))
  t626 = (0x14 * extract<7:0>(v6303))
  t627 = (0x15 * extract<7:0>(v6303))
  t628 = (0x16 * extract<7:0>(v6303))
  t629 = (0x17 * extract<7:0>(v6303))
  t630 = (0x18 * extract<7:0>(v6303))
  t631 = (0x19 * extract<7:0>(v6303))
  t632 = (0x1a * extract<7:0>(v6303))
  t633 = (0x1b * extract<7:0>(v6303))
  t634 = (0x1c * extract<7:0>(v6303))
  t635 = (0x1d * extract<7:0>(v6303))
  t636 = (0x1e * extract<7:0>(v6303))
  t637 = (0x1f * extract<7:0>(v6303))
  t638 = (0x20 * extract<7:0>(v6303))
  t639 = (0x21 * extract<7:0>(v6303))
  t640 = (0x22 * extract<7:0>(v6303))
  t641 = (0x23 * extract<7:0>(v6303))
  t642 = (0x24 * extract<7:0>(v6303))
  t643 = (0x25 * extract<7:0>(v6303))
  t644 = (0x26 * extract<7:0>(v6303))
  t645 = (0x27 * extract<7:0>(v6303))
  t646 = (0x28 * extract<7:0>(v6303))
  t647 = (0x29 * extract<7:0>(v6303))
  t648 = (0x2a * extract<7:0>(v6303))
  t649 = (0x2b * extract<7:0>(v6303))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a55b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18088ca2f: mov rbp, rsp
    rbp = v2770;

    // 0x18088ca39: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18088ca41: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18088caaf: imul rax, rbx
    rax = v2918;

    // 0x18088cb00: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18088cb0f: mov rdx, rcx
    rdx = v3037;

    // 0x18088cb12: mov rdi, rcx
    rdi = v3037;

    // 0x18088cb15: xor rdx, rax
    rdx = t1;

    // 0x18088cb18: imul rdx, rax
    rdx = t2;

    // 0x18088cb1c: mov rcx, rdx
    rcx = v3052;

    // 0x18088cb1f: shr rcx, 0x3c
    rcx = t3;

    // 0x18088cb23: mov rsi, rdx
    rsi = v3052;

    // 0x18088cb26: shr rsi, 0x20
    rsi = t4;

    // 0x18088cb2a: shr rsi, cl
    rsi = t5;

    // 0x18088cb2d: xor rsi, rdx
    rsi = t6;

    // 0x18088cb30: mov r9, rsi
    r9 = v3081;

    // 0x18088cb3d: mov rsi, rdi
    rsi = v3043;

    // 0x18088cb40: mov r11, rdi
    r11 = v3043;

    // 0x18088cb43: xor rsi, rdx
    rsi = t7;

    // 0x18088cb46: imul rsi, rdx
    rsi = t8;

    // 0x18088cb4a: mov rcx, rsi
    rcx = v3103;

    // 0x18088cb4d: shr rcx, 0x3c
    rcx = t9;

    // 0x18088cb51: mov r8, rsi
    r8 = v3103;

    // 0x18088cb54: shr r8, 0x20
    r8 = t10;

    // 0x18088cb58: shr r8, cl
    r8 = t11;

    // 0x18088cb5b: imul r9, rax
    r9 = t12;

    // 0x18088cb5f: xor r8, rsi
    r8 = t13;

    // 0x18088cb62: imul r8, rdx
    r8 = t14;

    // 0x18088cb66: xor r8, r9
    r8 = t15;

    // 0x18088cb75: xor rax, r8
    rax = t16;

    // 0x18088cb78: setne cl
    rcx = t17;

    // 0x18088cb89: mov rsi, rdi
    rsi = v3043;

    // 0x18088cb8c: xor rsi, rdx
    rsi = t18;

    // 0x18088cb8f: imul rsi, rdx
    rsi = t19;

    // 0x18088cb93: mov rcx, rsi
    rcx = v3194;

    // 0x18088cb96: shr rcx, 0x3c
    rcx = t20;

    // 0x18088cb9a: mov r8, rsi
    r8 = v3194;

    // 0x18088cb9d: shr r8, 0x20
    r8 = t21;

    // 0x18088cba1: shr r8, cl
    r8 = t22;

    // 0x18088cba4: xor r8, rsi
    r8 = t23;

    // 0x18088cba7: imul r8, rdx
    r8 = t24;

    // 0x18088cbab: xor r8, r9
    r8 = t25;

    // 0x18088cbbf: mov r14, r12
    r14 = v2673;

    // 0x18088cbc9: xor rcx, r8
    rcx = t26;

    // 0x18088cbcc: setne r12b
    r12 = t27;

    // 0x18088cbd2: or rcx, rax
    rcx = t28;

    // 0x18088cbd5: sete dl
    rdx = t29;

    // 0x18088cbe2: mov rsi, rdi
    rsi = v3043;

    // 0x18088cbe5: xor rsi, rax
    rsi = t30;

    // 0x18088cbe8: imul rsi, rax
    rsi = t31;

    // 0x18088cbec: mov rcx, rsi
    rcx = v3310;

    // 0x18088cbef: shr rcx, 0x3c
    rcx = t32;

    // 0x18088cbf3: mov r8, rsi
    r8 = v3310;

    // 0x18088cbf6: shr r8, 0x20
    r8 = t33;

    // 0x18088cbfa: shr r8, cl
    r8 = t34;

    // 0x18088cbfd: xor r8, rsi
    r8 = t35;

    // 0x18088cc00: imul r8, rax
    r8 = t36;

    // 0x18088cc04: xor r8, r9
    r8 = t37;

    // 0x18088cc19: setne r13b
    r13 = t38;

    // 0x18088cc1d: sete cl
    rcx = t39;

    // 0x18088cc20: mov rdi, rcx
    rdi = v3383;

    // 0x18088cc2d: mov r9, r11
    r9 = v3094;

    // 0x18088cc30: xor r9, rax
    r9 = t40;

    // 0x18088cc33: imul r9, rax
    r9 = t41;

    // 0x18088cc37: mov rcx, r9
    rcx = v3398;

    // 0x18088cc3a: shr rcx, 0x3c
    rcx = t42;

    // 0x18088cc3e: mov r8, r9
    r8 = v3398;

    // 0x18088cc41: shr r8, 0x20
    r8 = t43;

    // 0x18088cc45: shr r8, cl
    r8 = t44;

    // 0x18088cc48: and edi, edx
    rdi = t45;

    // 0x18088cc4e: xor r8, r9
    r8 = t46;

    // 0x18088cc51: imul r8, rax
    r8 = t47;

    // 0x18088cc5f: mov r9, r11
    r9 = v3094;

    // 0x18088cc62: xor r9, rdx
    r9 = t48;

    // 0x18088cc65: imul r9, rdx
    r9 = t49;

    // 0x18088cc69: mov rcx, r9
    rcx = v3468;

    // 0x18088cc6c: shr rcx, 0x3c
    rcx = t50;

    // 0x18088cc70: mov r15, r9
    r15 = v3468;

    // 0x18088cc73: shr r15, 0x20
    r15 = t51;

    // 0x18088cc77: shr r15, cl
    r15 = t52;

    // 0x18088cc7a: xor r15, r9
    r15 = t53;

    // 0x18088cc7d: imul r15, rdx
    r15 = t54;

    // 0x18088cc81: xor r8, r15
    r8 = t55;

    // 0x18088cc8e: mov r9, r11
    r9 = v3094;

    // 0x18088cc91: mov rax, r11
    rax = v3094;

    // 0x18088cc98: xor r9, rdx
    r9 = t56;

    // 0x18088cc9b: imul r9, rdx
    r9 = t57;

    // 0x18088cc9f: mov rcx, r9
    rcx = v3539;

    // 0x18088cca2: shr rcx, 0x3c
    rcx = t58;

    // 0x18088cca6: mov r11, r9
    r11 = v3539;

    // 0x18088cca9: shr r11, 0x20
    r11 = t59;

    // 0x18088ccad: shr r11, cl
    r11 = t60;

    // 0x18088ccba: xor rcx, r8
    rcx = t61;

    // 0x18088ccbd: xor r11, r9
    r11 = t62;

    // 0x18088ccc0: imul r11, rdx
    r11 = t63;

    // 0x18088ccc4: xor r11, r15
    r11 = t64;

    // 0x18088ccd1: xor rdx, r11
    rdx = t65;

    // 0x18088ccd4: or rdx, rcx
    rdx = t66;

    // 0x18088cce1: mov r9, rax
    r9 = v3519;

    // 0x18088cce4: xor r9, r8
    r9 = t67;

    // 0x18088cce7: imul r9, r8
    r9 = t68;

    // 0x18088cceb: mov rcx, r9
    rcx = v3622;

    // 0x18088ccee: shr rcx, 0x3c
    rcx = t69;

    // 0x18088ccf2: mov r11, r9
    r11 = v3622;

    // 0x18088ccf5: shr r11, 0x20
    r11 = t70;

    // 0x18088ccf9: shr r11, cl
    r11 = t71;

    // 0x18088ccfc: xor r11, r9
    r11 = t72;

    // 0x18088ccff: imul r11, r8
    r11 = t73;

    // 0x18088cd03: xor r11, r15
    r11 = t74;

    // 0x18088cd10: xor rcx, r11
    rcx = t75;

    // 0x18088cd20: or rcx, rdx
    rcx = t76;

    // 0x18088cd28: sete dil
    rdi = t77;

    // 0x18088cd2c: and edi, ebx
    rdi = t78;

    // 0x18088cd44: mov rsi, r10
    rsi = v2794;

    // 0x18088cd51: mov rax, qword ptr [r14 + 0x80]
    rax = v2049;

    // 0x18088cd62: mov r11, rax
    r11 = v3773;

    // 0x18088cd65: xor r11, r9
    r11 = t79;

    // 0x18088cd68: imul r11, r9
    r11 = t80;

    // 0x18088cd6c: mov rcx, r11
    rcx = v3786;

    // 0x18088cd6f: shr rcx, 0x3c
    rcx = t81;

    // 0x18088cd73: mov r8, r11
    r8 = v3786;

    // 0x18088cd76: shr r8, 0x20
    r8 = t82;

    // 0x18088cd7a: shr r8, cl
    r8 = t83;

    // 0x18088cd87: mov r14, rax
    r14 = v3773;

    // 0x18088cd8a: xor r14, rbx
    r14 = t84;

    // 0x18088cd8d: imul r14, rbx
    r14 = t85;

    // 0x18088cd91: mov rcx, r14
    rcx = v3826;

    // 0x18088cd94: shr rcx, 0x3c
    rcx = t86;

    // 0x18088cd98: mov rdx, r14
    rdx = v3826;

    // 0x18088cd9b: shr rdx, 0x20
    rdx = t87;

    // 0x18088cd9f: shr rdx, cl
    rdx = t88;

    // 0x18088cda2: xor r8, r11
    r8 = t89;

    // 0x18088cda5: imul r8, r9
    r8 = t90;

    // 0x18088cda9: xor rdx, r14
    rdx = t91;

    // 0x18088cdac: imul rdx, rbx
    rdx = t92;

    // 0x18088cdc5: xor r8, rdx
    r8 = t93;

    // 0x18088cdd5: sete bl
    rbx = t94;

    // 0x18088cdec: mov r9, rax
    r9 = v3773;

    // 0x18088cdef: xor r9, r8
    r9 = t95;

    // 0x18088cdf2: imul r9, r8
    r9 = t96;

    // 0x18088cdf6: mov rcx, r9
    rcx = v3965;

    // 0x18088cdf9: shr rcx, 0x3c
    rcx = t97;

    // 0x18088cdfd: mov r11, r9
    r11 = v3965;

    // 0x18088ce00: shr r11, 0x20
    r11 = t98;

    // 0x18088ce04: shr r11, cl
    r11 = t99;

    // 0x18088ce07: xor r11, r9
    r11 = t100;

    // 0x18088ce0a: imul r11, r8
    r11 = t101;

    // 0x18088ce0e: xor r11, rdx
    r11 = t102;

    // 0x18088ce1e: sete r14b
    r14 = t103;

    // 0x18088ce30: xor rax, r8
    rax = t104;

    // 0x18088ce33: imul rax, r8
    rax = t105;

    // 0x18088ce37: mov rcx, rax
    rcx = v4037;

    // 0x18088ce3a: shr rcx, 0x3c
    rcx = t106;

    // 0x18088ce3e: mov r11, rax
    r11 = v4037;

    // 0x18088ce41: shr r11, 0x20
    r11 = t107;

    // 0x18088ce45: shr r11, cl
    r11 = t108;

    // 0x18088ce48: xor r11, rax
    r11 = t109;

    // 0x18088ce4b: imul r11, r8
    r11 = t110;

    // 0x18088ce4f: xor r11, rdx
    r11 = t111;

    // 0x18088ce5f: sete al
    rax = t112;

    // 0x18088ce65: or r13, qword ptr [rbp - 0x10]
    r13 = t113;

    // 0x18088ce69: or r12, r13
    r12 = t114;

    // 0x18088ce6c: mov ecx, r14d
    rcx = t115;

    // 0x18088ce6f: and cl, bl
    rcx = t116;

    // 0x18088ce71: and cl, al
    rcx = t117;

    // 0x18088ce73: movzx ecx, cl
    rcx = t118;

    // 0x18088ce7d: mov r10, qword ptr [rbp - 0x18]
    r10 = v3691;

    // 0x18088ce81: or r10, rsi
    r10 = v4153;

    // 0x18088ce84: or rcx, rdi
    rcx = v3721;

    // 0x18088ce8b: or r12, r10
    r12 = t119;

    // 0x18088ce8e: or r12, rcx
    r12 = t120;

    // 0x18088cea2: imul rcx, r12
    rcx = t121;

    // 0x18088ceb0: add rax, rcx
    rax = t122;

    // 0x18088cec6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2899;

    // 0x18088ceca: mov r13, qword ptr [rbp - 0x90]
    r13 = v2792;

    // 0x18088ced4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x18088ced8: mov r9, qword ptr [rsi + 0x38]
    r9 = v2050;

    // 0x18088cedc: add r9, rcx
    r9 = t123;

    // 0x18088cedf: imul rax, qword ptr [rsi + 0xf0]
    rax = t124;

    // 0x18088cef9: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x18088cf03: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x18088cf0e: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x18088cf1c: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x18088cf2a: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x18088cf38: mov rax, qword ptr [rsi + 0x120]
    rax = v2058;

    // 0x18088cf46: mov rcx, qword ptr [rsi + 0x138]
    rcx = v2053;

    // 0x18088cf4d: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x18088cf77: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x18088cf82: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2951;

    // 0x18088cf86: mov rax, qword ptr [rbp - 0x20]
    rax = v2926;

    // 0x18088cf98: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x18088cf9f: mov rax, qword ptr [rbp - 0x28]
    rax = v2867;

    // 0x18088cfa3: mov rdi, rax
    rdi = v4451;

    // 0x18088cfb6: mov r14, qword ptr [rbp - 0x80]
    r14 = v2852;

    // 0x18088cfba: imul r11, r14
    r11 = v4465;

    // 0x18088d009: imul rdi, r14
    rdi = v4546;

    // 0x18088d045: mov rax, qword ptr [rbp - 0x68]
    rax = v3094;

    // 0x18088d049: mov rdi, rax
    rdi = v4608;

    // 0x18088d04c: xor rdi, r14
    rdi = t125;

    // 0x18088d04f: imul rdi, r14
    rdi = t126;

    // 0x18088d053: mov rcx, rdi
    rcx = v4619;

    // 0x18088d056: shr rcx, 0x3c
    rcx = t127;

    // 0x18088d05a: mov r12, rdi
    r12 = v4619;

    // 0x18088d05d: shr r12, 0x20
    r12 = t128;

    // 0x18088d061: shr r12, cl
    r12 = t129;

    // 0x18088d064: xor r12, rdi
    r12 = t130;

    // 0x18088d071: mov rdi, rax
    rdi = v4608;

    // 0x18088d074: xor rdi, r11
    rdi = t131;

    // 0x18088d077: imul rdi, r11
    rdi = t132;

    // 0x18088d07b: mov rcx, rdi
    rcx = v4666;

    // 0x18088d07e: shr rcx, 0x3c
    rcx = t133;

    // 0x18088d082: mov rbx, rdi
    rbx = v4666;

    // 0x18088d085: shr rbx, 0x20
    rbx = t134;

    // 0x18088d089: shr rbx, cl
    rbx = t135;

    // 0x18088d08c: imul r12, r14
    r12 = t136;

    // 0x18088d090: xor r12, qword ptr [rbp - 0x108]
    r12 = t137;

    // 0x18088d097: xor rbx, rdi
    rbx = t138;

    // 0x18088d09a: imul rbx, r11
    rbx = t139;

    // 0x18088d09e: xor rbx, r15
    rbx = t140;

    // 0x18088d0ab: add rax, r12
    rax = t141;

    // 0x18088d0ae: imul rax, qword ptr [rbp - 0x48]
    rax = t142;

    // 0x18088d0bd: sub r15, rax
    r15 = t143;

    // 0x18088d0c0: imul r15, qword ptr [rbp - 0x18]
    r15 = v4740;

    // 0x18088d0c5: add r15, rax
    r15 = t144;

    // 0x18088d0c8: mov rax, rbx
    rax = v4717;

    // 0x18088d0cb: sub rax, r15
    rax = t145;

    // 0x18088d0d8: add r14, rax
    r14 = t146;

    // 0x18088d0db: imul r14, qword ptr [rbp - 0x88]
    r14 = t147;

    // 0x18088d0ed: sub rax, r15
    rax = t148;

    // 0x18088d0f0: sub rax, r14
    rax = t149;

    // 0x18088d0fd: mov r11, qword ptr [rbp - 0x98]
    r11 = v3773;

    // 0x18088d104: xor r11, rdi
    r11 = t150;

    // 0x18088d107: imul r11, rdi
    r11 = t151;

    // 0x18088d10b: mov rcx, r11
    rcx = v4813;

    // 0x18088d10e: shr rcx, 0x3c
    rcx = t152;

    // 0x18088d112: mov r8, r11
    r8 = v4813;

    // 0x18088d115: shr r8, 0x20
    r8 = t153;

    // 0x18088d119: shr r8, cl
    r8 = t154;

    // 0x18088d11c: xor r8, r11
    r8 = t155;

    // 0x18088d11f: imul r8, rdi
    r8 = t156;

    // 0x18088d123: xor r8, rdx
    r8 = t157;

    // 0x18088d12f: mov rcx, r8
    rcx = v4853;

    // 0x18088d132: sub rcx, r15
    rcx = t158;

    // 0x18088d135: sub rcx, r14
    rcx = t159;

    // 0x18088d138: sub rcx, rax
    rcx = v4885;

    // 0x18088d145: add rdx, rcx
    rdx = t160;

    // 0x18088d148: add r15, qword ptr [rbp - 0xa0]
    r15 = t161;

    // 0x18088d14f: add r15, r14
    r15 = t162;

    // 0x18088d152: add r15, rax
    r15 = v4919;

    // 0x18088d15f: add rax, r15
    rax = t163;

    // 0x18088d167: add rax, rdx
    rax = v4937;

    // 0x18088d16a: mov rcx, rax
    rcx = v4949;

    // 0x18088d190: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3428;

    // 0x18088d194: imul rdx, rdi
    rdx = t164;

    // 0x18088d198: or r10, qword ptr [rbp - 0x78]
    r10 = t165;

    // 0x18088d1a0: sub r9, rdx
    r9 = t166;

    // 0x18088d1a3: imul r9, r10
    r9 = t167;

    // 0x18088d1a7: mov r11, qword ptr [rbp - 0x50]
    r11 = v2951;

    // 0x18088d1ab: add rdx, r11
    rdx = t168;

    // 0x18088d1ae: add rdx, r9
    rdx = t169;

    // 0x18088d1b1: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x18088d1bc: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4350;

    // 0x18088d1c3: xor rsi, r13
    rsi = t170;

    // 0x18088d1c6: mov rax, rsi
    rax = v5074;

    // 0x18088d1c9: imul rax, rdi
    rax = t171;

    // 0x18088d1d7: imul r9, rax
    r9 = t172;

    // 0x18088d1e5: imul r10, rax
    r10 = t173;

    // 0x18088d1e9: sub r9, rsi
    r9 = t174;

    // 0x18088d1ec: add r10, rsi
    r10 = t175;

    // 0x18088d1ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2794;

    // 0x18088d1ff: or r8, qword ptr [rbp - 0x118]
    r8 = v2822;

    // 0x18088d220: mov rax, qword ptr [rbp - 0xc0]
    rax = v4365;

    // 0x18088d237: mov rax, qword ptr [rbp - 0xc8]
    rax = v4404;

    // 0x18088d23e: add rax, r9
    rax = t176;

    // 0x18088d241: mov r14, qword ptr [rbp - 0x70]
    r14 = v3902;

    // 0x18088d245: or r8, r14
    r8 = v5186;

    // 0x18088d248: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4162;

    // 0x18088d24c: or r8, rdx
    r8 = v5195;

    // 0x18088d24f: imul r15, r8
    r15 = t177;

    // 0x18088d253: add r15, rdi
    r15 = t178;

    // 0x18088d256: mov rsi, rdi
    rsi = v5148;

    // 0x18088d259: xor rsi, r13
    rsi = t179;

    // 0x18088d25c: add r9, rsi
    r9 = t180;

    // 0x18088d25f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3691;

    // 0x18088d263: imul r9, rcx
    r9 = v5225;

    // 0x18088d267: add r10, r9
    r10 = t181;

    // 0x18088d26a: sub rax, r9
    rax = t182;

    // 0x18088d26d: mov rdi, rdx
    rdi = v5195;

    // 0x18088d270: or rdi, r14
    rdi = v5255;

    // 0x18088d273: imul rax, rdi
    rax = t183;

    // 0x18088d277: add rax, r10
    rax = t184;

    // 0x18088d27e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3094;

    // 0x18088d282: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4324;

    // 0x18088d289: sub r9, rdx
    r9 = t185;

    // 0x18088d28c: imul r9, rcx
    r9 = v5291;

    // 0x18088d290: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3773;

    // 0x18088d297: sub rcx, rdx
    rcx = t186;

    // 0x18088d29a: add rdx, r9
    rdx = t187;

    // 0x18088d29d: sub rcx, r9
    rcx = t188;

    // 0x18088d2a0: imul rcx, rdi
    rcx = t189;

    // 0x18088d2a4: add rcx, rdx
    rcx = t190;

    // 0x18088d2b8: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t191;

    // 0x18088d2ca: add rdi, rdx
    rdi = t192;

    // 0x18088d2cd: imul rdi, qword ptr [rbp - 0x90]
    rdi = t193;

    // 0x18088d2dc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4311;

    // 0x18088d2e3: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4337;

    // 0x18088d2ea: sub rdx, rcx
    rdx = t194;

    // 0x18088d2ed: mov rax, qword ptr [rbp - 0x30]
    rax = v5000;

    // 0x18088d2f1: imul rdx, rax
    rdx = t195;

    // 0x18088d2f5: add rdx, rcx
    rdx = t196;

    // 0x18088d2ff: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4251;

    // 0x18088d30d: mov r10, qword ptr [rbp - 0x48]
    r10 = v3428;

    // 0x18088d311: or rax, r10
    rax = t197;

    // 0x18088d314: imul rax, qword ptr [rbp - 0x40]
    rax = t198;

    // 0x18088d319: add rax, qword ptr [rbp - 0x50]
    rax = t199;

    // 0x18088d324: sub r13, rsi
    r13 = t200;

    // 0x18088d327: imul r13, r8
    r13 = t201;

    // 0x18088d32b: add r13, rsi
    r13 = t202;

    // 0x18088d335: mov r13, r11
    r13 = v5048;

    // 0x18088d338: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4391;

    // 0x18088d350: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4378;

    // 0x18088d36a: mov rdi, rcx
    rdi = v5530;

    // 0x18088d373: mov al, byte ptr [rbp - 2]
    rax = t203;

    // 0x18088d376: and al, byte ptr [rbp - 1]
    rax = t204;

    // 0x18088d379: and al, byte ptr [rbp - 3]
    rax = t205;

    // 0x18088d37c: movzx eax, al
    rax = t206;

    // 0x18088d385: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3721;

    // 0x18088d38c: or esi, ecx
    rsi = t207;

    // 0x18088d38e: or eax, esi
    rax = t207;

    // 0x18088d394: mul rdx
    rax = t208;
    rdx = t209;

    // 0x18088d397: or rdx, rdi
    rdx = v5605;

    // 0x18088d39a: add rax, qword ptr [rbp - 0xa8]
    rax = t210;

    // 0x18088d3a1: adc rdx, qword ptr [rbp - 0xb0]
    rdx = t211;

    // 0x18088d3c7: mov r8, r10
    r8 = v5433;

    // 0x18088d3ca: imul rax, r10
    rax = t212;

    // 0x18088d3ce: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4298;

    // 0x18088d3d5: add rax, rdx
    rax = t213;

    // 0x18088d3d8: sub rdx, rbx
    rdx = t214;

    // 0x18088d3e5: add rsi, rdx
    rsi = t215;

    // 0x18088d3e8: add rdx, qword ptr [rbp - 0x20]
    rdx = t216;

    // 0x18088d3f0: sub rdx, rsi
    rdx = v5701;

    // 0x18088d3fd: add rdi, rdx
    rdi = t217;

    // 0x18088d400: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4135;

    // 0x18088d408: or rdx, r14
    rdx = v5186;

    // 0x18088d419: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4285;

    // 0x18088d420: add r12, r14
    r12 = t218;

    // 0x18088d42d: sub r10, r12
    r10 = t219;

    // 0x18088d430: imul r10, rcx
    r10 = t220;

    // 0x18088d434: sub r9, r12
    r9 = t221;

    // 0x18088d437: sub r9, r10
    r9 = t222;

    // 0x18088d444: add r11, r9
    r11 = t223;

    // 0x18088d447: add r10, r12
    r10 = t224;

    // 0x18088d454: add r9, r10
    r9 = t225;

    // 0x18088d45b: add r9, r11
    r9 = v5813;

    // 0x18088d465: add rbx, r14
    rbx = t226;

    // 0x18088d468: add rbx, rsi
    rbx = v5844;

    // 0x18088d475: add rsi, rbx
    rsi = t227;

    // 0x18088d478: add rsi, rdi
    rsi = v5862;

    // 0x18088d48c: imul rsi, r8
    rsi = t228;

    // 0x18088d49a: add rdi, rsi
    rdi = t229;

    // 0x18088d49d: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5897;

    // 0x18088d4a2: sub rsi, rdi
    rsi = t230;

    // 0x18088d4af: add r8, rsi
    r8 = t231;

    // 0x18088d4b2: imul r8, rcx
    r8 = t232;

    // 0x18088d4b6: sub rsi, r8
    rsi = t233;

    // 0x18088d4c3: add r9, rsi
    r9 = t234;

    // 0x18088d4ca: add rax, rdi
    rax = t235;

    // 0x18088d4cd: add rax, r8
    rax = t236;

    // 0x18088d4d0: add rax, r9
    rax = v5961;

    // 0x18088d4dd: add rdx, rax
    rdx = t237;

    // 0x18088d4e0: add rdx, qword ptr [rbp - 0x28]
    rdx = t238;

    // 0x18088d4e4: mov r12, r13
    r12 = v5496;

    // 0x18088d4ee: pop rbp
    rbp = v2057;

    // 0x1803b4b7f: mov rsp, r12
    rsp = v5995;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5040;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5268;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5333;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5401;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5420;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5446;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5477;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5208;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t239;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v6037;

    // 0x180198970: mov r8, rcx
    r8 = v6037;

    // 0x180198973: imul r8, rax
    r8 = t240;

    // 0x180198977: mov r14, r8
    r14 = v6176;

    // 0x18019897a: shr r14, 0x20
    r14 = t241;

    // 0x18019897e: mov rcx, r8
    rcx = v6176;

    // 0x180198981: shr rcx, 0x3c
    rcx = t242;

    // 0x180198985: shr r14, cl
    r14 = t243;

    // 0x180198988: mov rsi, rdx
    rsi = v6039;

    // 0x18019898b: xor r14, r8
    r14 = t244;

    // 0x18019898e: imul r14, rax
    r14 = t245;

    // 0x180198992: xor r14, rdi
    r14 = t246;

    // 0x18019899f: imul rax, r14
    rax = t247;

    // 0x1801989aa: neg rax
    rax = t248;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t249;

    // 0x1801989c6: neg rax
    rax = t250;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t251;

    // 0x1801989e2: neg rax
    rax = t252;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t253;

    // 0x180198a01: xor r8, rdi
    r8 = t254;

    // 0x180198a04: xor r8, rax
    r8 = t255;

    // 0x180198a11: imul rax, r14
    rax = t256;

    // 0x180198a1c: sub r9, rax
    r9 = t257;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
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
    *(uint8_t*)0x7fff001fee7f = t265;
    *(uint8_t*)0x7fff001fee7e = t266;
    *(uint8_t*)0x7fff001fee7d = t267;
    *(uint8_t*)0x7fff001fee7c = t268;
    *(uint8_t*)0x7fff001fee7b = t269;
    *(uint8_t*)0x7fff001fee7a = t270;
    *(uint8_t*)0x7fff001fee79 = t271;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001feebf = t279;
    *(uint8_t*)0x7fff001feebe = t280;
    *(uint8_t*)0x7fff001feebd = t281;
    *(uint8_t*)0x7fff001feebc = t282;
    *(uint8_t*)0x7fff001feebb = t283;
    *(uint8_t*)0x7fff001feeba = t284;
    *(uint8_t*)0x7fff001feeb9 = t285;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t286;
    *(uint8_t*)0x7fff001feec6 = t287;
    *(uint8_t*)0x7fff001feec5 = t288;
    *(uint8_t*)0x7fff001feec4 = t289;
    *(uint8_t*)0x7fff001feec3 = t290;
    *(uint8_t*)0x7fff001feec2 = t291;
    *(uint8_t*)0x7fff001feec1 = t292;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t293;
    *(uint8_t*)0x7fff001feee6 = t294;
    *(uint8_t*)0x7fff001feee5 = t295;
    *(uint8_t*)0x7fff001feee4 = t296;
    *(uint8_t*)0x7fff001feee3 = t297;
    *(uint8_t*)0x7fff001feee2 = t298;
    *(uint8_t*)0x7fff001feee1 = t299;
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
    *(uint8_t*)0x7fff001feeff = t300;
    *(uint8_t*)0x7fff001feefe = t301;
    *(uint8_t*)0x7fff001feefd = t302;
    *(uint8_t*)0x7fff001feefc = t303;
    *(uint8_t*)0x7fff001feefb = t304;
    *(uint8_t*)0x7fff001feefa = t305;
    *(uint8_t*)0x7fff001feef9 = t306;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t307;
    *(uint8_t*)0x7fff001fef0e = t308;
    *(uint8_t*)0x7fff001fef0d = t309;
    *(uint8_t*)0x7fff001fef0c = t310;
    *(uint8_t*)0x7fff001fef0b = t311;
    *(uint8_t*)0x7fff001fef0a = t312;
    *(uint8_t*)0x7fff001fef09 = t313;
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
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef7f = t328;
    *(uint8_t*)0x7fff001fef7e = t329;
    *(uint8_t*)0x7fff001fef7d = t330;
    *(uint8_t*)0x7fff001fef7c = t331;
    *(uint8_t*)0x7fff001fef7b = t332;
    *(uint8_t*)0x7fff001fef7a = t333;
    *(uint8_t*)0x7fff001fef79 = t334;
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
    *(uint8_t*)0x7fff001fefbf = t335;
    *(uint8_t*)0x7fff001fefbe = t336;
    *(uint8_t*)0x7fff001fefbd = t337;
    *(uint8_t*)0x7fff001fefbc = t338;
    *(uint8_t*)0x7fff001fefbb = t339;
    *(uint8_t*)0x7fff001fefba = t340;
    *(uint8_t*)0x7fff001fefb9 = t341;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804012c1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a55c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a55d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18088ca2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18088ca62: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1bc333d10ac08517;

    // 0x18088ca69: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2822;

    // 0x18088ca7c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1bc333d10ac08518;

    // 0x18088ca89: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x18088ca93: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2867;

    // 0x18088caa1: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2798;

    // 0x18088caa8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2899;

    // 0x18088cab3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2926;

    // 0x18088cac7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xf5;
    *(uint8_t*)0x7fff001fede6 = 0x5b;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0xd4;
    *(uint8_t*)0x7fff001fede3 = 0x2;
    *(uint8_t*)0x7fff001fede2 = 0xb;
    *(uint8_t*)0x7fff001fede1 = 0x5f;
    *(uint64_t*)0x7fff001fede0 = v2951;

    // 0x18088cad8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x1f;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0x94;
    *(uint8_t*)0x7fff001fed14 = 0x57;
    *(uint8_t*)0x7fff001fed13 = 0x9b;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0x26;
    *(uint64_t*)0x7fff001fed10 = v2972;

    // 0x18088caee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x36;
    *(uint8_t*)0x7fff001fed8e = 0xdc;
    *(uint8_t*)0x7fff001fed8d = 0xdf;
    *(uint8_t*)0x7fff001fed8c = 0x2d;
    *(uint8_t*)0x7fff001fed8b = 0x5;
    *(uint8_t*)0x7fff001fed8a = 0xda;
    *(uint8_t*)0x7fff001fed89 = 0x70;
    *(uint64_t*)0x7fff001fed88 = v2999;

    // 0x18088caf9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x18088cb7b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3170;

    // 0x18088cbae: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t342;
    *(uint8_t*)0x7fff001fed2e = t343;
    *(uint8_t*)0x7fff001fed2d = t344;
    *(uint8_t*)0x7fff001fed2c = t345;
    *(uint8_t*)0x7fff001fed2b = t346;
    *(uint8_t*)0x7fff001fed2a = t347;
    *(uint8_t*)0x7fff001fed29 = t348;
    *(uint64_t*)0x7fff001fed28 = v3132;

    // 0x18088cbc2: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x18088cc16: cmp r8, rax
    *(bytes<0>*)<sym> = t349;

    // 0x18088cc48: and edi, edx
    *(bytes<0>*)<sym> = t350;

    // 0x18088cc4a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t351;
    *(uint8_t*)0x7fff001fedee = t352;
    *(uint8_t*)0x7fff001feded = t353;
    *(uint8_t*)0x7fff001fedec = t354;
    *(uint8_t*)0x7fff001fedeb = t355;
    *(uint8_t*)0x7fff001fedea = t356;
    *(uint8_t*)0x7fff001fede9 = t357;
    *(uint64_t*)0x7fff001fede8 = v3428;

    // 0x18088cc94: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t358;
    *(uint8_t*)0x7fff001fedce = t359;
    *(uint8_t*)0x7fff001fedcd = t360;
    *(uint8_t*)0x7fff001fedcc = t361;
    *(uint8_t*)0x7fff001fedcb = t362;
    *(uint8_t*)0x7fff001fedca = t363;
    *(uint8_t*)0x7fff001fedc9 = t364;
    *(uint64_t*)0x7fff001fedc8 = v3094;

    // 0x18088cd16: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2852;

    // 0x18088cd1c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3691;

    // 0x18088cd2c: and edi, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x18088cd2e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t366;
    *(uint8_t*)0x7fff001fedae = t367;
    *(uint8_t*)0x7fff001fedad = t368;
    *(uint8_t*)0x7fff001fedac = t369;
    *(uint8_t*)0x7fff001fedab = t370;
    *(uint8_t*)0x7fff001fedaa = t371;
    *(uint8_t*)0x7fff001feda9 = t372;
    *(uint64_t*)0x7fff001feda8 = v3721;

    // 0x18088cd41: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe5d210191a073638;

    // 0x18088cd47: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xa1;
    *(uint8_t*)0x7fff001fedfe = 0xb6;
    *(uint8_t*)0x7fff001fedfd = 0x63;
    *(uint8_t*)0x7fff001fedfc = 0x80;
    *(uint8_t*)0x7fff001fedfb = 0xaa;
    *(uint8_t*)0x7fff001fedfa = 0xca;
    *(uint8_t*)0x7fff001fedf9 = 0xdc;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x18088cdb5: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x18088cdbb: mov dword ptr [rbp - 0x54], r10d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x18088cdc1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3902;

    // 0x18088cdd2: cmp r8, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x18088cdd8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t374;
    *(uint8_t*)0x7fff001fee2d = t374;

    // 0x18088cde5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t375;
    *(uint8_t*)0x7fff001fed9e = t376;
    *(uint8_t*)0x7fff001fed9d = t377;
    *(uint8_t*)0x7fff001fed9c = t378;
    *(uint8_t*)0x7fff001fed9b = t379;
    *(uint8_t*)0x7fff001fed9a = t380;
    *(uint8_t*)0x7fff001fed99 = t381;
    *(uint64_t*)0x7fff001fed98 = v3773;

    // 0x18088ce1b: cmp r11, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x18088ce22: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t383;
    *(uint8_t*)0x7fff001fee2e = t383;

    // 0x18088ce5c: cmp r11, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x18088ce62: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t385;
    *(uint8_t*)0x7fff001fee2f = t385;

    // 0x18088ce6c: mov ecx, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x18088ce73: movzx ecx, cl
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

    // 0x18088ce79: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4135;

    // 0x18088ce87: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t389;
    *(uint8_t*)0x7fff001fedbe = t390;
    *(uint8_t*)0x7fff001fedbd = t391;
    *(uint8_t*)0x7fff001fedbc = t392;
    *(uint8_t*)0x7fff001fedbb = t370;
    *(uint8_t*)0x7fff001fedba = t371;
    *(uint8_t*)0x7fff001fedb9 = t372;
    *(uint64_t*)0x7fff001fedb8 = v4162;

    // 0x18088ce91: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t393;
    *(uint8_t*)0x7fff001fed3e = t394;
    *(uint8_t*)0x7fff001fed3d = t395;
    *(uint8_t*)0x7fff001fed3c = t396;
    *(uint8_t*)0x7fff001fed3b = t397;
    *(uint8_t*)0x7fff001fed3a = t398;
    *(uint8_t*)0x7fff001fed39 = t399;
    *(uint64_t*)0x7fff001fed38 = v4187;

    // 0x18088cee7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t400;
    *(uint8_t*)0x7fff001fed46 = t401;
    *(uint8_t*)0x7fff001fed45 = t402;
    *(uint8_t*)0x7fff001fed44 = t403;
    *(uint8_t*)0x7fff001fed43 = t404;
    *(uint8_t*)0x7fff001fed42 = t405;
    *(uint8_t*)0x7fff001fed41 = t406;
    *(uint64_t*)0x7fff001fed40 = v4251;

    // 0x18088cef5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xa;
    *(uint8_t*)0x7fff001fedf6 = 0xa4;
    *(uint8_t*)0x7fff001fedf5 = 0xff;
    *(uint8_t*)0x7fff001fedf4 = 0x2b;
    *(uint8_t*)0x7fff001fedf3 = 0xfd;
    *(uint8_t*)0x7fff001fedf2 = 0xf4;
    *(uint8_t*)0x7fff001fedf1 = 0xa4;
    *(uint64_t*)0x7fff001fedf0 = v4266;

    // 0x18088cefc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0x2e;
    *(uint8_t*)0x7fff001fed95 = 0x24;
    *(uint8_t*)0x7fff001fed94 = 0x43;
    *(uint8_t*)0x7fff001fed93 = 0x8a;
    *(uint8_t*)0x7fff001fed92 = 0xa4;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4285;

    // 0x18088cf07: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v4298;

    // 0x18088cf15: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t407;
    *(uint8_t*)0x7fff001fed56 = t408;
    *(uint8_t*)0x7fff001fed55 = t409;
    *(uint8_t*)0x7fff001fed54 = t410;
    *(uint8_t*)0x7fff001fed53 = t411;
    *(uint8_t*)0x7fff001fed52 = t412;
    *(uint8_t*)0x7fff001fed51 = t413;
    *(uint64_t*)0x7fff001fed50 = v4311;

    // 0x18088cf23: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t414;
    *(uint8_t*)0x7fff001fed66 = t415;
    *(uint8_t*)0x7fff001fed65 = t416;
    *(uint8_t*)0x7fff001fed64 = t417;
    *(uint8_t*)0x7fff001fed63 = t418;
    *(uint8_t*)0x7fff001fed62 = t419;
    *(uint8_t*)0x7fff001fed61 = t420;
    *(uint64_t*)0x7fff001fed60 = v4324;

    // 0x18088cf31: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t421;
    *(uint8_t*)0x7fff001fed5e = t422;
    *(uint8_t*)0x7fff001fed5d = t423;
    *(uint8_t*)0x7fff001fed5c = t424;
    *(uint8_t*)0x7fff001fed5b = t425;
    *(uint8_t*)0x7fff001fed5a = t426;
    *(uint8_t*)0x7fff001fed59 = t427;
    *(uint64_t*)0x7fff001fed58 = v4337;

    // 0x18088cf3f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t428;
    *(uint8_t*)0x7fff001fed7e = t429;
    *(uint8_t*)0x7fff001fed7d = t430;
    *(uint8_t*)0x7fff001fed7c = t431;
    *(uint8_t*)0x7fff001fed7b = t432;
    *(uint8_t*)0x7fff001fed7a = t433;
    *(uint8_t*)0x7fff001fed79 = t434;
    *(uint64_t*)0x7fff001fed78 = v4350;

    // 0x18088cf54: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4365;

    // 0x18088cf62: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4378;

    // 0x18088cf70: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4391;

    // 0x18088cf7b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t435;
    *(uint8_t*)0x7fff001fed6e = t436;
    *(uint8_t*)0x7fff001fed6d = t437;
    *(uint8_t*)0x7fff001fed6c = t438;
    *(uint8_t*)0x7fff001fed6b = t439;
    *(uint8_t*)0x7fff001fed6a = t440;
    *(uint8_t*)0x7fff001fed69 = t441;
    *(uint64_t*)0x7fff001fed68 = v4404;

    // 0x18088cf8a: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffff36dcdf2d05da70b2;

    // 0x18088cfe8: mov qword ptr [rdi + rsi], r11
    *(uint64_t*)0x7fff001fed00 = v4506;

    // 0x18088d01d: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fed07 = t442;
    *(uint8_t*)0x7fff001fed06 = t443;
    *(uint8_t*)0x7fff001fed05 = t444;
    *(uint8_t*)0x7fff001fed04 = t445;
    *(uint8_t*)0x7fff001fed03 = t446;
    *(uint8_t*)0x7fff001fed02 = t447;
    *(uint8_t*)0x7fff001fed01 = t448;
    *(uint64_t*)0x7fff001fed00 = v4363;

    // 0x18088d126: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t449;
    *(uint8_t*)0x7fff001fee16 = t450;
    *(uint8_t*)0x7fff001fee15 = t451;
    *(uint8_t*)0x7fff001fee14 = t452;
    *(uint8_t*)0x7fff001fee13 = t453;
    *(uint8_t*)0x7fff001fee12 = t454;
    *(uint8_t*)0x7fff001fee11 = t455;
    *(uint64_t*)0x7fff001fee10 = v4853;

    // 0x18088d16d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t456;
    *(uint8_t*)0x7fff001fee0e = t457;
    *(uint8_t*)0x7fff001fee0d = t458;
    *(uint8_t*)0x7fff001fee0c = t459;
    *(uint8_t*)0x7fff001fee0b = t460;
    *(uint8_t*)0x7fff001fee0a = t461;
    *(uint8_t*)0x7fff001fee09 = t462;
    *(uint64_t*)0x7fff001fee08 = v4949;

    // 0x18088d19c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t463;
    *(uint8_t*)0x7fff001fee06 = t464;
    *(uint8_t*)0x7fff001fee05 = t465;
    *(uint8_t*)0x7fff001fee04 = t466;
    *(uint8_t*)0x7fff001fee03 = t467;
    *(uint8_t*)0x7fff001fee02 = t468;
    *(uint8_t*)0x7fff001fee01 = t469;
    *(uint64_t*)0x7fff001fee00 = v5000;

    // 0x18088d1b5: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t470;
    *(uint8_t*)0x7fff001fee46 = t471;
    *(uint8_t*)0x7fff001fee45 = t472;
    *(uint8_t*)0x7fff001fee44 = t473;
    *(uint8_t*)0x7fff001fee43 = t474;
    *(uint8_t*)0x7fff001fee42 = t475;
    *(uint8_t*)0x7fff001fee41 = t476;
    *(uint64_t*)0x7fff001fee40 = v4957;

    // 0x18088d1b8: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t477;
    *(uint8_t*)0x7fff001fee7e = t478;
    *(uint8_t*)0x7fff001fee7d = t479;
    *(uint8_t*)0x7fff001fee7c = t480;
    *(uint8_t*)0x7fff001fee7b = t481;
    *(uint8_t*)0x7fff001fee7a = t482;
    *(uint8_t*)0x7fff001fee79 = t483;
    *(uint64_t*)0x7fff001fee78 = v5040;

    // 0x18088d27a: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t484;
    *(uint8_t*)0x7fff001feebe = t485;
    *(uint8_t*)0x7fff001feebd = t486;
    *(uint8_t*)0x7fff001feebc = t487;
    *(uint8_t*)0x7fff001feebb = t488;
    *(uint8_t*)0x7fff001feeba = t489;
    *(uint8_t*)0x7fff001feeb9 = t490;
    *(uint64_t*)0x7fff001feeb8 = v5268;

    // 0x18088d2a7: mov qword ptr [r11 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t491;
    *(uint8_t*)0x7fff001feec6 = t492;
    *(uint8_t*)0x7fff001feec5 = t493;
    *(uint8_t*)0x7fff001feec4 = t494;
    *(uint8_t*)0x7fff001feec3 = t495;
    *(uint8_t*)0x7fff001feec2 = t496;
    *(uint8_t*)0x7fff001feec1 = t497;
    *(uint64_t*)0x7fff001feec0 = v5333;

    // 0x18088d2d5: mov qword ptr [r11 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = t498;
    *(uint8_t*)0x7fff001fef06 = t499;
    *(uint8_t*)0x7fff001fef05 = t500;
    *(uint8_t*)0x7fff001fef04 = t501;
    *(uint8_t*)0x7fff001fef03 = t502;
    *(uint8_t*)0x7fff001fef02 = t503;
    *(uint8_t*)0x7fff001fef01 = t504;
    *(uint64_t*)0x7fff001fef00 = v5368;

    // 0x18088d2f8: mov qword ptr [r11 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t505;
    *(uint8_t*)0x7fff001fef0e = t506;
    *(uint8_t*)0x7fff001fef0d = t507;
    *(uint8_t*)0x7fff001fef0c = t508;
    *(uint8_t*)0x7fff001fef0b = t509;
    *(uint8_t*)0x7fff001fef0a = t510;
    *(uint8_t*)0x7fff001fef09 = t511;
    *(uint64_t*)0x7fff001fef08 = v5401;

    // 0x18088d306: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t512;
    *(uint8_t*)0x7fff001fef36 = t513;
    *(uint8_t*)0x7fff001fef35 = t514;
    *(uint8_t*)0x7fff001fef34 = t515;
    *(uint8_t*)0x7fff001fef33 = t516;
    *(uint8_t*)0x7fff001fef32 = t517;
    *(uint8_t*)0x7fff001fef31 = t518;
    *(uint64_t*)0x7fff001fef30 = v5420;

    // 0x18088d31d: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t519;
    *(uint8_t*)0x7fff001fef3e = t520;
    *(uint8_t*)0x7fff001fef3d = t521;
    *(uint8_t*)0x7fff001fef3c = t522;
    *(uint8_t*)0x7fff001fef3b = t523;
    *(uint8_t*)0x7fff001fef3a = t524;
    *(uint8_t*)0x7fff001fef39 = t525;
    *(uint64_t*)0x7fff001fef38 = v5446;

    // 0x18088d32e: mov qword ptr [r11 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t526;
    *(uint8_t*)0x7fff001fef66 = t527;
    *(uint8_t*)0x7fff001fef65 = t528;
    *(uint8_t*)0x7fff001fef64 = t529;
    *(uint8_t*)0x7fff001fef63 = t530;
    *(uint8_t*)0x7fff001fef62 = t531;
    *(uint8_t*)0x7fff001fef61 = t532;
    *(uint64_t*)0x7fff001fef60 = v5477;

    // 0x18088d37c: movzx eax, al
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x18088d38c: or esi, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x18088d3a8: mov qword ptr [r11 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t536;
    *(uint8_t*)0x7fff001fefb6 = t537;
    *(uint8_t*)0x7fff001fefb5 = t538;
    *(uint8_t*)0x7fff001fefb4 = t539;
    *(uint8_t*)0x7fff001fefb3 = t540;
    *(uint8_t*)0x7fff001fefb2 = t541;
    *(uint8_t*)0x7fff001fefb1 = t542;
    *(uint64_t*)0x7fff001fefb0 = v5208;

    // 0x18088d3af: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t543;
    *(uint8_t*)0x7fff001fefce = t544;
    *(uint8_t*)0x7fff001fefcd = t545;
    *(uint8_t*)0x7fff001fefcc = t546;
    *(uint8_t*)0x7fff001fefcb = t547;
    *(uint8_t*)0x7fff001fefca = t548;
    *(uint8_t*)0x7fff001fefc9 = t549;
    *(uint64_t*)0x7fff001fefc8 = v5624;

    // 0x18088d3b6: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t550;
    *(uint8_t*)0x7fff001fefc6 = t551;
    *(uint8_t*)0x7fff001fefc5 = t552;
    *(uint8_t*)0x7fff001fefc4 = t553;
    *(uint8_t*)0x7fff001fefc3 = t554;
    *(uint8_t*)0x7fff001fefc2 = t555;
    *(uint8_t*)0x7fff001fefc1 = t556;
    *(uint64_t*)0x7fff001fefc0 = v5616;

    // 0x18088d45e: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t557;
    *(uint8_t*)0x7fff001fefde = t558;
    *(uint8_t*)0x7fff001fefdd = t559;
    *(uint8_t*)0x7fff001fefdc = t560;
    *(uint8_t*)0x7fff001fefdb = t561;
    *(uint8_t*)0x7fff001fefda = t562;
    *(uint8_t*)0x7fff001fefd9 = t563;
    *(uint64_t*)0x7fff001fefd8 = v5825;

    // 0x18088d47b: mov qword ptr [r13 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t564;
    *(uint8_t*)0x7fff001fefe6 = t565;
    *(uint8_t*)0x7fff001fefe5 = t566;
    *(uint8_t*)0x7fff001fefe4 = t567;
    *(uint8_t*)0x7fff001fefe3 = t568;
    *(uint8_t*)0x7fff001fefe2 = t569;
    *(uint8_t*)0x7fff001fefe1 = t570;
    *(uint64_t*)0x7fff001fefe0 = v5870;

    // 0x1803b4b82: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1803b4b87;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t571;

    // 0x1803b4b8f: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1803b4b94;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t572;
    *(uint8_t*)0x7fff001feff6 = t573;
    *(uint8_t*)0x7fff001feff5 = t574;
    *(uint8_t*)0x7fff001feff4 = t575;
    *(uint8_t*)0x7fff001feff3 = t576;
    *(uint8_t*)0x7fff001feff2 = t577;
    *(uint8_t*)0x7fff001feff1 = t578;
    *(uint64_t*)0x7fff001feff0 = v6045;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t579;
    *(uint8_t*)0x7fff001fefee = t580;
    *(uint8_t*)0x7fff001fefed = t581;
    *(uint8_t*)0x7fff001fefec = t582;
    *(uint8_t*)0x7fff001fefeb = t583;
    *(uint8_t*)0x7fff001fefea = t584;
    *(uint8_t*)0x7fff001fefe9 = t585;
    *(uint64_t*)0x7fff001fefe8 = v6049;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t586;
    *(uint8_t*)0x7fff001fefe6 = t587;
    *(uint8_t*)0x7fff001fefe5 = t588;
    *(uint8_t*)0x7fff001fefe4 = t589;
    *(uint8_t*)0x7fff001fefe3 = t590;
    *(uint8_t*)0x7fff001fefe2 = t591;
    *(uint8_t*)0x7fff001fefe1 = t592;
    *(uint64_t*)0x7fff001fefe0 = v6065;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t593;
    *(uint8_t*)0x7fff001fefde = t594;
    *(uint8_t*)0x7fff001fefdd = t595;
    *(uint8_t*)0x7fff001fefdc = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v6023;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t600;
    *(uint8_t*)0x7fff001fefd6 = t601;
    *(uint8_t*)0x7fff001fefd5 = t602;
    *(uint8_t*)0x7fff001fefd4 = t603;
    *(uint8_t*)0x7fff001fefd3 = t604;
    *(uint8_t*)0x7fff001fefd2 = t605;
    *(uint8_t*)0x7fff001fefd1 = t606;
    *(uint64_t*)0x7fff001fefd0 = v6057;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x50ab8a1ddaf6fd8e: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t607;
    *(uint8_t*)0x2f965d4f2641098 = t607;

    // 0x50ab8a1ddaf6fd90: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t608;
    *(uint8_t*)0x2f965d4f2641098 = t608;

    // 0x50ab8a1ddaf6fd92: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t609;
    *(uint8_t*)0x2f965d4f2641098 = t609;

    // 0x50ab8a1ddaf6fd94: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t610;
    *(uint8_t*)0x2f965d4f2641098 = t610;

    // 0x50ab8a1ddaf6fd96: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t611;
    *(uint8_t*)0x2f965d4f2641098 = t611;

    // 0x50ab8a1ddaf6fd98: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t612;
    *(uint8_t*)0x2f965d4f2641098 = t612;

    // 0x50ab8a1ddaf6fd9a: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t613;
    *(uint8_t*)0x2f965d4f2641098 = t613;

    // 0x50ab8a1ddaf6fd9c: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t614;
    *(uint8_t*)0x2f965d4f2641098 = t614;

    // 0x50ab8a1ddaf6fd9e: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t615;
    *(uint8_t*)0x2f965d4f2641098 = t615;

    // 0x50ab8a1ddaf6fda0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t616;
    *(uint8_t*)0x2f965d4f2641098 = t616;

    // 0x50ab8a1ddaf6fda2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t617;
    *(uint8_t*)0x2f965d4f2641098 = t617;

    // 0x50ab8a1ddaf6fda4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t618;
    *(uint8_t*)0x2f965d4f2641098 = t618;

    // 0x50ab8a1ddaf6fda6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t619;
    *(uint8_t*)0x2f965d4f2641098 = t619;

    // 0x50ab8a1ddaf6fda8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t620;
    *(uint8_t*)0x2f965d4f2641098 = t620;

    // 0x50ab8a1ddaf6fdaa: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t621;
    *(uint8_t*)0x2f965d4f2641098 = t621;

    // 0x50ab8a1ddaf6fdac: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t622;
    *(uint8_t*)0x2f965d4f2641098 = t622;

    // 0x50ab8a1ddaf6fdae: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t623;
    *(uint8_t*)0x2f965d4f2641098 = t623;

    // 0x50ab8a1ddaf6fdb0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t624;
    *(uint8_t*)0x2f965d4f2641098 = t624;

    // 0x50ab8a1ddaf6fdb2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t625;
    *(uint8_t*)0x2f965d4f2641098 = t625;

    // 0x50ab8a1ddaf6fdb4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t626;
    *(uint8_t*)0x2f965d4f2641098 = t626;

    // 0x50ab8a1ddaf6fdb6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t627;
    *(uint8_t*)0x2f965d4f2641098 = t627;

    // 0x50ab8a1ddaf6fdb8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t628;
    *(uint8_t*)0x2f965d4f2641098 = t628;

    // 0x50ab8a1ddaf6fdba: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t629;
    *(uint8_t*)0x2f965d4f2641098 = t629;

    // 0x50ab8a1ddaf6fdbc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t630;
    *(uint8_t*)0x2f965d4f2641098 = t630;

    // 0x50ab8a1ddaf6fdbe: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t631;
    *(uint8_t*)0x2f965d4f2641098 = t631;

    // 0x50ab8a1ddaf6fdc0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t632;
    *(uint8_t*)0x2f965d4f2641098 = t632;

    // 0x50ab8a1ddaf6fdc2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t633;
    *(uint8_t*)0x2f965d4f2641098 = t633;

    // 0x50ab8a1ddaf6fdc4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t634;
    *(uint8_t*)0x2f965d4f2641098 = t634;

    // 0x50ab8a1ddaf6fdc6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t635;
    *(uint8_t*)0x2f965d4f2641098 = t635;

    // 0x50ab8a1ddaf6fdc8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t636;
    *(uint8_t*)0x2f965d4f2641098 = t636;

    // 0x50ab8a1ddaf6fdca: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t637;
    *(uint8_t*)0x2f965d4f2641098 = t637;

    // 0x50ab8a1ddaf6fdcc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t638;
    *(uint8_t*)0x2f965d4f2641098 = t638;

    // 0x50ab8a1ddaf6fdce: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t639;
    *(uint8_t*)0x2f965d4f2641098 = t639;

    // 0x50ab8a1ddaf6fdd0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t640;
    *(uint8_t*)0x2f965d4f2641098 = t640;

    // 0x50ab8a1ddaf6fdd2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t641;
    *(uint8_t*)0x2f965d4f2641098 = t641;

    // 0x50ab8a1ddaf6fdd4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t642;
    *(uint8_t*)0x2f965d4f2641098 = t642;

    // 0x50ab8a1ddaf6fdd6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t643;
    *(uint8_t*)0x2f965d4f2641098 = t643;

    // 0x50ab8a1ddaf6fdd8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t644;
    *(uint8_t*)0x2f965d4f2641098 = t644;

    // 0x50ab8a1ddaf6fdda: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t645;
    *(uint8_t*)0x2f965d4f2641098 = t645;

    // 0x50ab8a1ddaf6fddc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t646;
    *(uint8_t*)0x2f965d4f2641098 = t646;

    // 0x50ab8a1ddaf6fdde: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t647;
    *(uint8_t*)0x2f965d4f2641098 = t647;

    // 0x50ab8a1ddaf6fde0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t648;
    *(uint8_t*)0x2f965d4f2641098 = t648;

    // 0x50ab8a1ddaf6fde2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t649;
    *(uint8_t*)0x2f965d4f2641098 = t649;
```
