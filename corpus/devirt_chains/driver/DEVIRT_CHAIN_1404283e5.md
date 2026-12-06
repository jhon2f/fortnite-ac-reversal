# Devirtualized pseudocode — chain driver_1404283e5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404283e5` |
| seed | `0xfeb841619d350472` |
| insns_emulated | `4000` |
| expected_insns | `1018` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16d0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 954 |
| raw mem_writes | 7112 |
| stmts after lifting | 8066 |
| constant-only writes before fold | 7116 |
| constant-only writes after fold  | 7116 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 6478 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16d2
```

## CSE common sub-expressions

```
    t1 = (v3004 + v2985)
    t2 = (v3120 ^ v3118)
    t3 = (v3122 * v3118)
    t4 = (v3133 >> 0x3c)
    t5 = (v3142 >> 0x20)
    t6 = (v3144 >> (zext<64>(extract<7:0>(v3135)) & 0x3f))
    t7 = (v3160 ^ v3158)
    t8 = (v3162 * v3158)
    t9 = (v3173 >> 0x3c)
   t10 = (v3182 >> 0x20)
   t11 = (v3184 >> (zext<64>(extract<7:0>(v3175)) & 0x3f))
   t12 = (v3151 ^ v3129)
   t13 = (v3198 * v3118)
   t14 = (v3191 ^ v3169)
   t15 = (v3209 * v3158)
   t16 = (v3216 ^ v3205)
   t17 = (v3227 ^ v3220)
   t18 = (v3249 ^ v3236)
   t19 = (v3251 * v3236)
   t20 = (v3262 >> 0x3c)
   t21 = (v3271 >> 0x20)
   t22 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
   t23 = (v3280 ^ v3258)
   t24 = (v3287 * v3236)
   t25 = (v3294 ^ v3205)
   t26 = (v3316 ^ v3309)
   t27 = (v3318 | v3229)
   t28 = concat(0x0, ((v3337 == 1) ? 0x1 : 0x0))
   t29 = (v3116 ^ v3348)
   t30 = (v3350 * v3348)
   t31 = (v3361 >> 0x3c)
   t32 = (v3370 >> 0x20)
   t33 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t34 = (v3379 ^ v3357)
   t35 = (v3386 * v3348)
   t36 = (v3393 ^ v3205)
   t37 = concat(0x0, ((v3412 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3654)
   t39 = zext<?>(v3657)
   t40 = (v3108 * v3658)
   t41 = (v3646 + v3665)
   t42 = (v3718 * v3658)
   t43 = (v3746 + v3754)
   t44 = (v3810 * v3658)
   t45 = (v3828 + v3836)
   t46 = (v3692 - v3479)
   t47 = (v3696 - v3479)
   t48 = (v3892 - v3626)
   t49 = (v3904 * v3876)
   t50 = (v3906 + v3896)
   t51 = (v3941 + v3876)
   t52 = (v3943 * v3658)
   t53 = (v3957 + v3896)
   t54 = (v3959 + v3967)
   t55 = (v3969 + v3951)
   t56 = (v4021 + v3876)
   t57 = (v4029 * v3955)
   t58 = (v3896 + v4012)
   t59 = (v4035 + v4037)
   t60 = (v4039 + v4031)
   t61 = (v3876 - v4080)
   t62 = (v4095 + v4087)
   t63 = (v4080 + v3896)
   t64 = (v4113 + v4105)
   t65 = (v4097 * v3955)
   t66 = (v4115 + v4123)
   t67 = (v3884 + v4160)
   t68 = (v4167 - v4177)
   t69 = (v4194 + v4186)
   t70 = (v4177 + v3896)
   t71 = (v4212 + v4204)
   t72 = (v4196 * v3955)
   t73 = (v4214 + v4222)
   t74 = (v4275 * v3955)
   t75 = (v4267 + v4283)
   t76 = (v4410 * v3955)
   t77 = (v4418 + v4426)
   t78 = (v4430 - v4352)
   t79 = (v4487 + v4479)
   t80 = (v4861 ^ v4857)
   t81 = (v4863 * v4857)
   t82 = (v4874 >> 0x3c)
   t83 = (v4883 >> 0x20)
   t84 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t85 = (v4901 ^ v4899)
   t86 = (v4905 * v4899)
   t87 = (v4916 >> 0x3c)
   t88 = (v4925 >> 0x20)
   t89 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t90 = (v4892 ^ v4870)
   t91 = (v4941 * v4857)
   t92 = (v4934 ^ v4912)
   t93 = (v4952 * v4899)
   t94 = (v4948 ^ v4959)
   t95 = (v4970 + v4963)
   t96 = (v4982 ^ v4980)
   t97 = (v4984 * v4980)
   t98 = (v4995 >> 0x3c)
   t99 = (v5004 >> 0x20)
  t100 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
  t101 = (v5013 ^ v4991)
  t102 = (v5020 * v4980)
  t103 = (v5027 ^ v4959)
  t104 = (v5038 ^ v5031)
  t105 = (v5049 ^ v5047)
  t106 = (v5051 * v5047)
  t107 = (v5062 >> 0x3c)
  t108 = (v5071 >> 0x20)
  t109 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
  t110 = (v5080 ^ v5058)
  t111 = (v5087 * v5047)
  t112 = (v5094 ^ v4959)
  t113 = (v5105 ^ v5098)
  t114 = (v5107 | v5040)
  t115 = concat(0x0, ((v5126 == 1) ? 0x1 : 0x0))
  t116 = (v5132 ^ v5130)
  t117 = (v5134 * v5130)
  t118 = (v5145 >> 0x3c)
  t119 = (v5154 >> 0x20)
  t120 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t121 = (v5163 ^ v5141)
  t122 = (v5170 * v5130)
  t123 = (v5177 ^ v4959)
  t124 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5249)
  t126 = (v5250 * v4972)
  t127 = (v5558 - v5257)
  t128 = (v5560 + 0x45cd3)
  t129 = (v5683 + v5257)
  t130 = (v5257 + v5576)
  t131 = (v5676 - v5704)
  t132 = (v5724 ^ v5720)
  t133 = (v5726 * v5720)
  t134 = (v5737 >> 0x3c)
  t135 = (v5746 >> 0x20)
  t136 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
  t137 = (v5762 + v5712)
  t138 = (v5755 ^ v5733)
  t139 = (v5772 * v5720)
  t140 = (v5785 ^ v5783)
  t141 = (v5787 * v5783)
  t142 = (v5798 >> 0x3c)
  t143 = (v5807 >> 0x20)
  t144 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
  t145 = (v5816 ^ v5794)
  t146 = (v5823 * v5783)
  t147 = (v5830 ^ v5779)
  t148 = (v5843 ^ v5841)
  t149 = (v5847 * v5841)
  t150 = (v5858 >> 0x3c)
  t151 = (v5867 >> 0x20)
  t152 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
  t153 = (v5883 ^ v5834)
  t154 = (v5876 ^ v5854)
  t155 = (v5892 * v5841)
  t156 = (v5899 ^ v5779)
  t157 = (v5910 ^ v5903)
  t158 = (v5953 - v5945)
  t159 = (v5912 | v5885)
  t160 = concat(0x19a794, ((v5985 == 1) ? 0x1 : 0x0))
  t161 = (v5991 ^ v5989)
  t162 = (v5993 * v5989)
  t163 = (v6004 >> 0x3c)
  t164 = (v6013 >> 0x20)
  t165 = (v6015 >> (zext<64>(extract<7:0>(v6006)) & 0x3f))
  t166 = (v6022 ^ v6000)
  t167 = (v6036 * v5989)
  t168 = (v6043 ^ v5779)
  t169 = concat(0x0, ((v6069 == 1) ? 0x1 : 0x0))
  t170 = (v6077 ^ v6075)
  t171 = (v6079 * v6075)
  t172 = (v6090 >> 0x3c)
  t173 = (v6099 >> 0x20)
  t174 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
  t175 = (v6108 ^ v6086)
  t176 = (v6135 * v6075)
  t177 = (v6142 ^ v5779)
  t178 = (v6164 - v5945)
  t179 = (v6182 + v6174)
  t180 = (v6217 - v6209)
  t181 = (v6231 ^ v6227)
  t182 = (v6233 * v6227)
  t183 = (v6244 >> 0x3c)
  t184 = (v6253 >> 0x20)
  t185 = (v6255 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t186 = (v6262 ^ v6240)
  t187 = (v6278 ^ v6276)
  t188 = (v6280 * v6276)
  t189 = (v6291 >> 0x3c)
  t190 = (v6300 >> 0x20)
  t191 = (v6302 >> (zext<64>(extract<7:0>(v6293)) & 0x3f))
  t192 = (v6269 * v6227)
  t193 = (v6309 ^ v6287)
  t194 = (v6320 * v6276)
  t195 = (v6316 ^ v6327)
  t196 = (v6340 ^ v6338)
  t197 = (v6342 * v6338)
  t198 = (v6353 >> 0x3c)
  t199 = (v6362 >> 0x20)
  t200 = (v6364 >> (zext<64>(extract<7:0>(v6355)) & 0x3f))
  t201 = (v6378 ^ v6331)
  t202 = (v6371 ^ v6349)
  t203 = (v6387 * v6338)
  t204 = (v6394 ^ v6327)
  t205 = (v6405 ^ v6398)
  t206 = (v6407 | v6380)
  t207 = (v6423 ^ v6421)
  t208 = (v6425 * v6421)
  t209 = (v6436 >> 0x3c)
  t210 = (v6445 >> 0x20)
  t211 = (v6447 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t212 = (v6454 ^ v6432)
  t213 = (v6461 * v6421)
  t214 = (v6468 ^ v6327)
  t215 = (v6479 ^ v6472)
  t216 = (v6481 | v6414)
  t217 = concat(0x0, ((v6517 == 0) ? 0x1 : 0x0))
  t218 = (v6530 ^ v6528)
  t219 = (v6532 * v6528)
  t220 = (v6543 >> 0x3c)
  t221 = (v6552 >> 0x20)
  t222 = (v6554 >> (zext<64>(extract<7:0>(v6545)) & 0x3f))
  t223 = (v6561 ^ v6539)
  t224 = (v6568 * v6528)
  t225 = (v6575 ^ v3205)
  t226 = (v6597 - v5945)
  t227 = (v6631 + v6623)
  t228 = (v5576 + v5685)
  t229 = (v6673 + v6665)
  t230 = zext<?>(v6685)
  t231 = (v6729 & v6725)
  t232 = (v6740 * v3494)
  t233 = (v6742 + v6727)
  t234 = (v6746 & v6725)
  t235 = (v6755 - v6759)
  t236 = (v6757 >> 0x26)
  t237 = (v6742 >> 0x26)
  t238 = zext<?>(v6833)
  t239 = (v6834 << 0x26)
  t240 = (v6794 + v6759)
  t241 = (v6748 - v6866)
  t242 = (v6874 + v6859)
  t243 = (v6896 - v6866)
  t244 = (v6919 + v6911)
  t245 = (v6949 - v6951)
  t246 = (v6969 * v6971)
  t247 = (v6973 - v6951)
  t248 = (v6963 + v6951)
  t249 = (v6977 - v6963)
  t250 = (v6953 - v6963)
  t251 = concat(extract<63:8>(v6951), 0x1)
  t252 = concat(extract<63:8>(v7038), 0xd8)
  t253 = concat(extract<63:8>(v6951), 0xd9)
  t254 = (v7096 + v7088)
  t255 = (v6967 * v6971)
  t256 = concat(extract<63:8>(v7104), 0x0)
  t257 = concat(extract<63:8>(v6941), 0x1)
  t258 = concat(extract<63:8>(v6941), 0x0)
  t259 = (v6738 * v7332)
  t260 = (v7361 * v7363)
  t261 = (v7392 * v7394)
  t262 = zext<?>(v7449)
  t263 = concat(extract<63:8>(v7450), (((v3412 == 1) ? 0x1 : 0x0) & v3345))
  t264 = zext<?>(v7459)
  t265 = concat(extract<63:8>(v7460), (((v6517 == 0) ? 0x1 : 0x0) & (((v3412 == 1) ? 0x1 : 0x0) & v3345)))
  t266 = zext<?>(v7470)
  t267 = (v7533 * v7535)
  t268 = (v7535 - v6971)
  t269 = (v7549 + v6971)
  t270 = (v7561 - v7553)
  t271 = (v7537 - v7553)
  t272 = (v7647 + v6146)
  t273 = (v7637 + v6579)
  t274 = (v7687 + v7685)
  t275 = (v7742 + v5685)
  t276 = (v7935 + v6706)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v3006)
  t362 = extract<55:48>(v3006)
  t363 = extract<47:40>(v3006)
  t364 = extract<39:32>(v3006)
  t365 = extract<31:24>(v3006)
  t366 = extract<23:16>(v3006)
  t367 = extract<15:8>(v3006)
  t368 = extract<63:56>(v3116)
  t369 = extract<55:48>(v3116)
  t370 = extract<47:40>(v3116)
  t371 = extract<39:32>(v3116)
  t372 = extract<31:24>(v3116)
  t373 = extract<23:16>(v3116)
  t374 = extract<15:8>(v3116)
  t375 = extract<63:56>(v3205)
  t376 = extract<55:48>(v3205)
  t377 = extract<47:40>(v3205)
  t378 = extract<39:32>(v3205)
  t379 = extract<31:24>(v3205)
  t380 = extract<23:16>(v3205)
  t381 = extract<15:8>(v3205)
  t382 = ((v3337 == 1) ? 0x1 : 0x0)
  t383 = extract<31:0>(v3339)
  t384 = (v3397 - v3404)
  t385 = extract<63:56>(v3440)
  t386 = extract<55:48>(v3440)
  t387 = extract<47:40>(v3440)
  t388 = extract<39:32>(v3440)
  t389 = extract<31:24>(v3440)
  t390 = extract<23:16>(v3440)
  t391 = extract<15:8>(v3440)
  t392 = extract<63:56>(v3466)
  t393 = extract<55:48>(v3466)
  t394 = extract<47:40>(v3466)
  t395 = extract<39:32>(v3466)
  t396 = extract<31:24>(v3466)
  t397 = extract<23:16>(v3466)
  t398 = extract<15:8>(v3466)
  t399 = extract<63:56>(v3494)
  t400 = extract<55:48>(v3494)
  t401 = extract<47:40>(v3494)
  t402 = extract<39:32>(v3494)
  t403 = extract<31:24>(v3494)
  t404 = extract<23:16>(v3494)
  t405 = extract<15:8>(v3494)
  t406 = extract<63:56>(v3507)
  t407 = extract<55:48>(v3507)
  t408 = extract<47:40>(v3507)
  t409 = extract<39:32>(v3507)
  t410 = extract<31:24>(v3507)
  t411 = extract<23:16>(v3507)
  t412 = extract<15:8>(v3507)
  t413 = extract<63:56>(v3520)
  t414 = extract<55:48>(v3520)
  t415 = extract<47:40>(v3520)
  t416 = extract<39:32>(v3520)
  t417 = extract<31:24>(v3520)
  t418 = extract<23:16>(v3520)
  t419 = extract<15:8>(v3520)
  t420 = extract<63:56>(v3533)
  t421 = extract<55:48>(v3533)
  t422 = extract<47:40>(v3533)
  t423 = extract<39:32>(v3533)
  t424 = extract<31:24>(v3533)
  t425 = extract<23:16>(v3533)
  t426 = extract<15:8>(v3533)
  t427 = extract<63:56>(v3546)
  t428 = extract<55:48>(v3546)
  t429 = extract<47:40>(v3546)
  t430 = extract<39:32>(v3546)
  t431 = extract<31:24>(v3546)
  t432 = extract<23:16>(v3546)
  t433 = extract<15:8>(v3546)
  t434 = extract<63:56>(v3585)
  t435 = extract<55:48>(v3585)
  t436 = extract<47:40>(v3585)
  t437 = extract<39:32>(v3585)
  t438 = extract<31:24>(v3585)
  t439 = extract<23:16>(v3585)
  t440 = extract<15:8>(v3585)
  t441 = ((v3412 == 1) ? 0x1 : 0x0)
  t442 = extract<31:0>(v3615)
  t443 = (v3654 & extract<31:0>(v3615))
  t444 = extract<63:56>(v3955)
  t445 = extract<55:48>(v3955)
  t446 = extract<47:40>(v3955)
  t447 = extract<39:32>(v3955)
  t448 = extract<31:24>(v3657)
  t449 = extract<23:16>(v3657)
  t450 = extract<15:8>(v3657)
  t451 = (v5181 - v5188)
  t452 = (extract<31:0>(v5205) & extract<31:0>(v5128))
  t453 = extract<63:56>(v5685)
  t454 = extract<55:48>(v5685)
  t455 = extract<47:40>(v5685)
  t456 = extract<39:32>(v5685)
  t457 = extract<31:24>(v5685)
  t458 = extract<23:16>(v5685)
  t459 = extract<15:8>(v5685)
  t460 = (v6047 - v6054)
  t461 = extract<63:56>(v6146)
  t462 = extract<55:48>(v6146)
  t463 = extract<47:40>(v6146)
  t464 = extract<39:32>(v6146)
  t465 = extract<31:24>(v6146)
  t466 = extract<23:16>(v6146)
  t467 = extract<15:8>(v6146)
  t468 = ((v6517 == 0) ? 0x1 : 0x0)
  t469 = extract<31:0>(v6519)
  t470 = extract<63:56>(v6579)
  t471 = extract<55:48>(v6579)
  t472 = extract<47:40>(v6579)
  t473 = extract<39:32>(v6579)
  t474 = extract<31:24>(v6579)
  t475 = extract<23:16>(v6579)
  t476 = extract<15:8>(v6579)
  t477 = (v3657 & extract<31:0>(v6519))
  t478 = extract<63:56>(v6706)
  t479 = extract<55:48>(v6706)
  t480 = extract<47:40>(v6706)
  t481 = extract<39:32>(v6706)
  t482 = extract<31:24>(v6706)
  t483 = extract<23:16>(v6706)
  t484 = extract<15:8>(v6706)
  t485 = (v6748 - v6731)
  t486 = ((extract<31:0>(v6818) + extract<31:0>(v6811)) + zext<?>(v6827))
  t487 = extract<63:56>(v7166)
  t488 = extract<55:48>(v7166)
  t489 = extract<47:40>(v7166)
  t490 = extract<39:32>(v7166)
  t491 = extract<31:24>(v7166)
  t492 = extract<23:16>(v7166)
  t493 = extract<15:8>(v7166)
  t494 = extract<63:56>(v6941)
  t495 = extract<55:48>(v6941)
  t496 = extract<47:40>(v6941)
  t497 = extract<39:32>(v6941)
  t498 = extract<31:24>(v6941)
  t499 = extract<23:16>(v6941)
  t500 = extract<15:8>(v6941)
  t501 = extract<63:56>(v7046)
  t502 = extract<55:48>(v7046)
  t503 = extract<47:40>(v7046)
  t504 = extract<39:32>(v7046)
  t505 = extract<31:24>(v7046)
  t506 = extract<23:16>(v7046)
  t507 = extract<15:8>(v7046)
  t508 = extract<63:56>(v7140)
  t509 = extract<55:48>(v7140)
  t510 = extract<47:40>(v7140)
  t511 = extract<39:32>(v7140)
  t512 = extract<31:24>(v7140)
  t513 = extract<23:16>(v7140)
  t514 = extract<15:8>(v7140)
  t515 = extract<63:56>(v7112)
  t516 = extract<55:48>(v7112)
  t517 = extract<47:40>(v7112)
  t518 = extract<39:32>(v7112)
  t519 = extract<31:24>(v7112)
  t520 = extract<23:16>(v7112)
  t521 = extract<15:8>(v7112)
  t522 = extract<63:56>(v7342)
  t523 = extract<55:48>(v7342)
  t524 = extract<47:40>(v7342)
  t525 = extract<39:32>(v7342)
  t526 = extract<31:24>(v7342)
  t527 = extract<23:16>(v7342)
  t528 = extract<15:8>(v7342)
  t529 = extract<63:56>(v7373)
  t530 = extract<55:48>(v7373)
  t531 = extract<47:40>(v7373)
  t532 = extract<39:32>(v7373)
  t533 = extract<31:24>(v7373)
  t534 = extract<23:16>(v7373)
  t535 = extract<15:8>(v7373)
  t536 = extract<63:56>(v7404)
  t537 = extract<55:48>(v7404)
  t538 = extract<47:40>(v7404)
  t539 = extract<39:32>(v7404)
  t540 = extract<31:24>(v7404)
  t541 = extract<23:16>(v7404)
  t542 = extract<15:8>(v7404)
  t543 = (((v6517 == 0) ? 0x1 : 0x0) & (((v3412 == 1) ? 0x1 : 0x0) & v3345))
  t544 = zext<?>(v7469)
  t545 = extract<63:56>(v7607)
  t546 = extract<55:48>(v7607)
  t547 = extract<47:40>(v7607)
  t548 = extract<39:32>(v7607)
  t549 = extract<31:24>(v7607)
  t550 = extract<23:16>(v7607)
  t551 = extract<15:8>(v7607)
  t552 = extract<63:56>(v7750)
  t553 = extract<55:48>(v7750)
  t554 = extract<47:40>(v7750)
  t555 = extract<39:32>(v7750)
  t556 = extract<31:24>(v7750)
  t557 = extract<23:16>(v7750)
  t558 = extract<15:8>(v7750)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020ccbc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417a4e65: mov rbp, rsp
    rbp = v2770;

    // 0x1417a4e6f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1417a4e77: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1417a4f07: add rdi, rcx
    rdi = v2947;

    // 0x1417a4f2f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1417a4f37: add rcx, rax
    rcx = t1;

    // 0x1417a4f73: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1417a4f9d: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1417a4fac: mov r9, rsi
    r9 = v3116;

    // 0x1417a4faf: xor r9, rdx
    r9 = t2;

    // 0x1417a4fb2: imul r9, rdx
    r9 = t3;

    // 0x1417a4fb6: mov rcx, r9
    rcx = v3129;

    // 0x1417a4fb9: shr rcx, 0x3c
    rcx = t4;

    // 0x1417a4fbd: mov rax, r9
    rax = v3129;

    // 0x1417a4fc0: shr rax, 0x20
    rax = t5;

    // 0x1417a4fc4: shr rax, cl
    rax = t6;

    // 0x1417a4fd1: mov rbx, rsi
    rbx = v3116;

    // 0x1417a4fd4: xor rbx, r11
    rbx = t7;

    // 0x1417a4fd7: imul rbx, r11
    rbx = t8;

    // 0x1417a4fdb: mov rcx, rbx
    rcx = v3169;

    // 0x1417a4fde: shr rcx, 0x3c
    rcx = t9;

    // 0x1417a4fe2: mov r14, rbx
    r14 = v3169;

    // 0x1417a4fe5: shr r14, 0x20
    r14 = t10;

    // 0x1417a4fe9: shr r14, cl
    r14 = t11;

    // 0x1417a4fec: xor rax, r9
    rax = t12;

    // 0x1417a4fef: imul rax, rdx
    rax = t13;

    // 0x1417a4ff3: xor r14, rbx
    r14 = t14;

    // 0x1417a4ff6: imul r14, r11
    r14 = t15;

    // 0x1417a4ffa: xor r14, rax
    r14 = t16;

    // 0x1417a5007: xor rdx, r14
    rdx = t17;

    // 0x1417a501b: mov r11, rsi
    r11 = v3116;

    // 0x1417a501e: xor r11, r9
    r11 = t18;

    // 0x1417a5021: imul r11, r9
    r11 = t19;

    // 0x1417a5025: mov rcx, r11
    rcx = v3258;

    // 0x1417a5028: shr rcx, 0x3c
    rcx = t20;

    // 0x1417a502c: mov rbx, r11
    rbx = v3258;

    // 0x1417a502f: shr rbx, 0x20
    rbx = t21;

    // 0x1417a5033: shr rbx, cl
    rbx = t22;

    // 0x1417a5036: xor rbx, r11
    rbx = t23;

    // 0x1417a5039: imul rbx, r9
    rbx = t24;

    // 0x1417a5041: xor rbx, rax
    rbx = t25;

    // 0x1417a504e: xor rcx, rbx
    rcx = t26;

    // 0x1417a5053: or rcx, rdx
    rcx = t27;

    // 0x1417a5056: sete bl
    rbx = t28;

    // 0x1417a5066: xor rsi, rdx
    rsi = t29;

    // 0x1417a5069: imul rsi, rdx
    rsi = t30;

    // 0x1417a506d: mov rcx, rsi
    rcx = v3357;

    // 0x1417a5070: shr rcx, 0x3c
    rcx = t31;

    // 0x1417a5074: mov r11, rsi
    r11 = v3357;

    // 0x1417a5077: shr r11, 0x20
    r11 = t32;

    // 0x1417a507b: shr r11, cl
    r11 = t33;

    // 0x1417a507e: xor r11, rsi
    r11 = t34;

    // 0x1417a5081: imul r11, rdx
    r11 = t35;

    // 0x1417a5085: xor r11, rax
    r11 = t36;

    // 0x1417a50a5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1417a50b0: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1417a50c5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1417a50d1: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1417a50d9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1417a50e8: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1417a50f7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1417a5106: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1417a5115: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1417a5121: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1417a514e: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1417a5175: sete r11b
    r11 = t37;

    // 0x1417a517d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3067;

    // 0x1417a519b: mov eax, ebx
    rax = t38;

    // 0x1417a519d: and eax, r11d
    rax = t39;

    // 0x1417a51a0: imul r10, rax
    r10 = t40;

    // 0x1417a51a4: add r8, r10
    r8 = t41;

    // 0x1417a51c5: mov rdi, r10
    rdi = v3692;

    // 0x1417a51c8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2792;

    // 0x1417a51cf: mov r8, rdi
    r8 = v3698;

    // 0x1417a51e2: mov r8, rdx
    r8 = v3696;

    // 0x1417a51f8: imul rbx, rax
    rbx = t42;

    // 0x1417a51fc: add r14, rbx
    r14 = t43;

    // 0x1417a5216: mov rbx, rdi
    rbx = v3698;

    // 0x1417a5239: imul r14, rax
    r14 = t44;

    // 0x1417a523d: add rbx, r14
    rbx = t45;

    // 0x1417a5259: sub r10, r9
    r10 = t46;

    // 0x1417a525c: sub rdx, r9
    rdx = t47;

    // 0x1417a525f: mov r11, r9
    r11 = v3479;

    // 0x1417a5262: mov rbx, rcx
    rbx = v3626;

    // 0x1417a5265: sub r11, rcx
    r11 = t48;

    // 0x1417a5268: mov r9, rax
    r9 = v3658;

    // 0x1417a526b: imul r9, r10
    r9 = t49;

    // 0x1417a526f: add r9, r11
    r9 = t50;

    // 0x1417a527b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2985;

    // 0x1417a527f: add rcx, r10
    rcx = t51;

    // 0x1417a5282: imul rcx, rax
    rcx = t52;

    // 0x1417a5286: mov r12, rax
    r12 = v3658;

    // 0x1417a5289: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2965;

    // 0x1417a5290: add r9, r11
    r9 = t53;

    // 0x1417a529d: add r9, rax
    r9 = t54;

    // 0x1417a52a0: add r9, rcx
    r9 = t55;

    // 0x1417a52a7: mov rcx, r15
    rcx = v3056;

    // 0x1417a52c9: lea r14, [r9 + r10]
    r14 = t56;

    // 0x1417a52cd: imul r14, r12
    r14 = t57;

    // 0x1417a52d1: lea r15, [r11 + rsi]
    r15 = t58;

    // 0x1417a52df: add r15, rax
    r15 = t59;

    // 0x1417a52e2: add r15, r14
    r15 = t60;

    // 0x1417a52fb: sub r10, r14
    r10 = t61;

    // 0x1417a5308: add r15, r10
    r15 = t62;

    // 0x1417a530b: add r14, r11
    r14 = t63;

    // 0x1417a5318: add r10, r14
    r10 = t64;

    // 0x1417a531b: imul r15, r12
    r15 = t65;

    // 0x1417a531f: add r10, r15
    r10 = t66;

    // 0x1417a5338: add rdx, r10
    rdx = t67;

    // 0x1417a5348: mov r15, r13
    r15 = v2794;

    // 0x1417a534b: sub rdx, r10
    rdx = t68;

    // 0x1417a5358: add r14, rdx
    r14 = t69;

    // 0x1417a535b: add r10, r11
    r10 = t70;

    // 0x1417a5368: add rax, r10
    rax = t71;

    // 0x1417a536b: imul r14, r12
    r14 = t72;

    // 0x1417a536f: add rax, r14
    rax = t73;

    // 0x1417a538d: imul r9, r12
    r9 = t74;

    // 0x1417a5395: add rsi, r9
    rsi = t75;

    // 0x1417a539c: mov r13, qword ptr [rbp - 0x30]
    r13 = v3453;

    // 0x1417a53c1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2905;

    // 0x1417a53c5: imul rax, r14
    rax = v4342;

    // 0x1417a5409: imul r10, r12
    r10 = t76;

    // 0x1417a540d: add rsi, r10
    rsi = t77;

    // 0x1417a5413: sub rsi, rax
    rsi = t78;

    // 0x1417a5416: mov r12, qword ptr [rbp - 0x10]
    r12 = v2875;

    // 0x1417a541e: add rbx, r9
    rbx = v4438;

    // 0x1417a5428: sub rsi, r9
    rsi = v4446;

    // 0x1417a5435: add rax, rsi
    rax = t79;

    // 0x1417a5438: mov r8, rax
    r8 = v4489;

    // 0x1417a5440: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3600;

    // 0x1417a545d: mov r10, rcx
    r10 = v3989;

    // 0x1417a5485: mov r9, r8
    r9 = v4618;

    // 0x1417a548c: or rax, r9
    rax = v4628;

    // 0x1417a548f: mov rcx, rdx
    rcx = v4501;

    // 0x1417a54c9: or rcx, rax
    rcx = v4723;

    // 0x1417a54cc: mov rdx, rcx
    rdx = v4730;

    // 0x1417a54e9: mov rax, qword ptr [rbp - 0x60]
    rax = v3067;

    // 0x1417a54ed: sub rax, rdx
    rax = v4758;

    // 0x1417a550b: sub rsi, rcx
    rsi = v4796;

    // 0x1417a551f: add rdi, rdx
    rdi = v4737;

    // 0x1417a5522: add rdi, rcx
    rdi = v4804;

    // 0x1417a5536: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3585;

    // 0x1417a553d: mov r8, rsi
    r8 = v4859;

    // 0x1417a5540: xor r8, rax
    r8 = t80;

    // 0x1417a5543: imul r8, rax
    r8 = t81;

    // 0x1417a5547: mov rcx, r8
    rcx = v4870;

    // 0x1417a554a: shr rcx, 0x3c
    rcx = t82;

    // 0x1417a554e: mov rdi, r8
    rdi = v4870;

    // 0x1417a5551: shr rdi, 0x20
    rdi = t83;

    // 0x1417a5555: shr rdi, cl
    rdi = t84;

    // 0x1417a5562: mov r10, rsi
    r10 = v4859;

    // 0x1417a5565: mov rdx, rsi
    rdx = v4859;

    // 0x1417a5568: xor r10, r9
    r10 = t85;

    // 0x1417a556b: imul r10, r9
    r10 = t86;

    // 0x1417a556f: mov rcx, r10
    rcx = v4912;

    // 0x1417a5572: shr rcx, 0x3c
    rcx = t87;

    // 0x1417a5576: mov rsi, r10
    rsi = v4912;

    // 0x1417a5579: shr rsi, 0x20
    rsi = t88;

    // 0x1417a557d: shr rsi, cl
    rsi = t89;

    // 0x1417a5580: xor rdi, r8
    rdi = t90;

    // 0x1417a5583: imul rdi, rax
    rdi = t91;

    // 0x1417a5587: xor rsi, r10
    rsi = t92;

    // 0x1417a558a: imul rsi, r9
    rsi = t93;

    // 0x1417a558e: xor rdi, rsi
    rdi = t94;

    // 0x1417a559b: add rax, rdi
    rax = t95;

    // 0x1417a55a8: mov r8, rdx
    r8 = v4903;

    // 0x1417a55ab: xor r8, rdi
    r8 = t96;

    // 0x1417a55ae: imul r8, rdi
    r8 = t97;

    // 0x1417a55b2: mov rcx, r8
    rcx = v4991;

    // 0x1417a55b5: shr rcx, 0x3c
    rcx = t98;

    // 0x1417a55b9: mov r9, r8
    r9 = v4991;

    // 0x1417a55bc: shr r9, 0x20
    r9 = t99;

    // 0x1417a55c0: shr r9, cl
    r9 = t100;

    // 0x1417a55c3: xor r9, r8
    r9 = t101;

    // 0x1417a55c6: imul r9, rdi
    r9 = t102;

    // 0x1417a55ca: xor r9, rsi
    r9 = t103;

    // 0x1417a55d7: xor r8, r9
    r8 = t104;

    // 0x1417a55e4: mov r9, rdx
    r9 = v4903;

    // 0x1417a55e7: xor r9, rdi
    r9 = t105;

    // 0x1417a55ea: imul r9, rdi
    r9 = t106;

    // 0x1417a55ee: mov rcx, r9
    rcx = v5058;

    // 0x1417a55f1: shr rcx, 0x3c
    rcx = t107;

    // 0x1417a55f5: mov r10, r9
    r10 = v5058;

    // 0x1417a55f8: shr r10, 0x20
    r10 = t108;

    // 0x1417a55fc: shr r10, cl
    r10 = t109;

    // 0x1417a55ff: xor r10, r9
    r10 = t110;

    // 0x1417a5602: imul r10, rdi
    r10 = t111;

    // 0x1417a5606: xor r10, rsi
    r10 = t112;

    // 0x1417a5613: xor rcx, r10
    rcx = t113;

    // 0x1417a5618: or rcx, r8
    rcx = t114;

    // 0x1417a561b: sete dil
    rdi = t115;

    // 0x1417a5629: mov r9, rdx
    r9 = v4903;

    // 0x1417a562c: xor r9, r8
    r9 = t116;

    // 0x1417a562f: imul r9, r8
    r9 = t117;

    // 0x1417a5633: mov rcx, r9
    rcx = v5141;

    // 0x1417a5636: shr rcx, 0x3c
    rcx = t118;

    // 0x1417a563a: mov r10, r9
    r10 = v5141;

    // 0x1417a563d: shr r10, 0x20
    r10 = t119;

    // 0x1417a5641: shr r10, cl
    r10 = t120;

    // 0x1417a5644: xor r10, r9
    r10 = t121;

    // 0x1417a5647: imul r10, r8
    r10 = t122;

    // 0x1417a564b: xor r10, rsi
    r10 = t123;

    // 0x1417a565e: sete r11b
    r11 = t124;

    // 0x1417a566c: mov r9, r13
    r9 = v4310;

    // 0x1417a566f: mov r10, r13
    r10 = v4310;

    // 0x1417a5679: mov rcx, r10
    rcx = v5220;

    // 0x1417a5680: mov rsi, r10
    rsi = v5220;

    // 0x1417a568a: and r11d, edi
    r11 = t125;

    // 0x1417a568d: imul r11, rax
    r11 = t126;

    // 0x1417a56a2: mov r8, r13
    r8 = v4310;

    // 0x1417a56ac: mov rcx, r8
    rcx = v5283;

    // 0x1417a56b3: mov rdi, r8
    rdi = v5283;

    // 0x1417a56d1: mov r10, r13
    r10 = v4310;

    // 0x1417a56db: mov rcx, r10
    rcx = v5341;

    // 0x1417a56e2: mov rax, r10
    rax = v5341;

    // 0x1417a56f9: mov rbx, rcx
    rbx = v5372;

    // 0x1417a5717: mov r8, r13
    r8 = v4310;

    // 0x1417a5721: mov rcx, r8
    rcx = v5421;

    // 0x1417a5728: mov r10, r8
    r10 = v5421;

    // 0x1417a573f: mov r13, rcx
    r13 = v5452;

    // 0x1417a5760: mov rdi, rax
    rdi = v5492;

    // 0x1417a577a: mov rdx, r14
    rdx = v4350;

    // 0x1417a578d: sub r8, r11
    r8 = t127;

    // 0x1417a5790: add r8, 0x45cd3
    r8 = t128;

    // 0x1417a5797: imul r8, rcx
    r8 = v5568;

    // 0x1417a579b: mov rax, r13
    rax = v5459;

    // 0x1417a57a9: mov r10, rcx
    r10 = v5603;

    // 0x1417a57bd: mov rcx, r9
    rcx = v5616;

    // 0x1417a57c4: mov rdi, r9
    rdi = v5616;

    // 0x1417a57d1: mov rbx, r10
    rbx = v5645;

    // 0x1417a57e2: mov rax, qword ptr [rbp - 0xa8]
    rax = v3427;

    // 0x1417a57e9: add rax, r11
    rax = t129;

    // 0x1417a57f0: add r11, r8
    r11 = t130;

    // 0x1417a57f3: sub rdi, r11
    rdi = t131;

    // 0x1417a5800: mov r10, qword ptr [rbp - 0x80]
    r10 = v3533;

    // 0x1417a5804: mov rsi, r10
    rsi = v5722;

    // 0x1417a5807: xor rsi, rax
    rsi = t132;

    // 0x1417a580a: imul rsi, rax
    rsi = t133;

    // 0x1417a580e: mov rcx, rsi
    rcx = v5733;

    // 0x1417a5811: shr rcx, 0x3c
    rcx = t134;

    // 0x1417a5815: mov rdx, rsi
    rdx = v5733;

    // 0x1417a5818: shr rdx, 0x20
    rdx = t135;

    // 0x1417a581c: shr rdx, cl
    rdx = t136;

    // 0x1417a5829: add r14, rdi
    r14 = t137;

    // 0x1417a582c: xor rdx, rsi
    rdx = t138;

    // 0x1417a582f: imul rdx, rax
    rdx = t139;

    // 0x1417a583d: mov rdi, r10
    rdi = v5722;

    // 0x1417a5840: xor rdi, rsi
    rdi = t140;

    // 0x1417a5843: imul rdi, rsi
    rdi = t141;

    // 0x1417a5847: mov rcx, rdi
    rcx = v5794;

    // 0x1417a584a: shr rcx, 0x3c
    rcx = t142;

    // 0x1417a584e: mov rax, rdi
    rax = v5794;

    // 0x1417a5851: shr rax, 0x20
    rax = t143;

    // 0x1417a5855: shr rax, cl
    rax = t144;

    // 0x1417a5858: xor rax, rdi
    rax = t145;

    // 0x1417a585b: imul rax, rsi
    rax = t146;

    // 0x1417a585f: xor rax, rdx
    rax = t147;

    // 0x1417a586c: mov rdi, r10
    rdi = v5722;

    // 0x1417a586f: mov r9, r10
    r9 = v5722;

    // 0x1417a5872: xor rdi, rsi
    rdi = t148;

    // 0x1417a5875: imul rdi, rsi
    rdi = t149;

    // 0x1417a5879: mov rcx, rdi
    rcx = v5854;

    // 0x1417a587c: shr rcx, 0x3c
    rcx = t150;

    // 0x1417a5880: mov r10, rdi
    r10 = v5854;

    // 0x1417a5883: shr r10, 0x20
    r10 = t151;

    // 0x1417a5887: shr r10, cl
    r10 = t152;

    // 0x1417a5894: xor rcx, rax
    rcx = t153;

    // 0x1417a5897: xor r10, rdi
    r10 = t154;

    // 0x1417a589a: imul r10, rsi
    r10 = t155;

    // 0x1417a589e: xor r10, rdx
    r10 = t156;

    // 0x1417a58ab: xor rax, r10
    rax = t157;

    // 0x1417a58bc: mov r10, r12
    r10 = v4454;

    // 0x1417a58c2: add r11, r14
    r11 = v5704;

    // 0x1417a58cf: sub r14, r11
    r14 = t158;

    // 0x1417a58e0: or rax, rcx
    rax = t159;

    // 0x1417a58e3: sete bl
    rbx = t160;

    // 0x1417a58f0: mov rsi, r9
    rsi = v5845;

    // 0x1417a58f3: xor rsi, rax
    rsi = t161;

    // 0x1417a58f6: imul rsi, rax
    rsi = t162;

    // 0x1417a58fa: mov rcx, rsi
    rcx = v6000;

    // 0x1417a58fd: shr rcx, 0x3c
    rcx = t163;

    // 0x1417a5901: mov rdi, rsi
    rdi = v6000;

    // 0x1417a5904: shr rdi, 0x20
    rdi = t164;

    // 0x1417a5908: shr rdi, cl
    rdi = t165;

    // 0x1417a590e: xor rdi, rsi
    rdi = t166;

    // 0x1417a5911: imul rdi, rax
    rdi = t167;

    // 0x1417a5915: xor rdi, rdx
    rdi = t168;

    // 0x1417a5927: sete cl
    rcx = t169;

    // 0x1417a592a: mov rdi, rcx
    rdi = v6071;

    // 0x1417a5937: mov rsi, r9
    rsi = v5845;

    // 0x1417a593a: xor rsi, rax
    rsi = t170;

    // 0x1417a593d: imul rsi, rax
    rsi = t171;

    // 0x1417a5941: mov rcx, rsi
    rcx = v6086;

    // 0x1417a5944: shr rcx, 0x3c
    rcx = t172;

    // 0x1417a5948: mov r9, rsi
    r9 = v6086;

    // 0x1417a594b: shr r9, 0x20
    r9 = t173;

    // 0x1417a594f: shr r9, cl
    r9 = t174;

    // 0x1417a595b: xor r9, rsi
    r9 = t175;

    // 0x1417a595e: imul r9, rax
    r9 = t176;

    // 0x1417a5962: xor r9, rdx
    r9 = t177;

    // 0x1417a596c: mov rax, r9
    rax = v6146;

    // 0x1417a596f: sub rax, r11
    rax = t178;

    // 0x1417a5972: sub rax, r14
    rax = v6166;

    // 0x1417a597f: add rdx, rax
    rdx = t179;

    // 0x1417a5991: add rax, r11
    rax = v5945;

    // 0x1417a599e: sub r9, rax
    r9 = t180;

    // 0x1417a59ab: mov r15, qword ptr [rbp - 0x118]
    r15 = v3116;

    // 0x1417a59b2: mov rdi, r15
    rdi = v6229;

    // 0x1417a59b5: xor rdi, r10
    rdi = t181;

    // 0x1417a59b8: imul rdi, r10
    rdi = t182;

    // 0x1417a59bc: mov rcx, rdi
    rcx = v6240;

    // 0x1417a59bf: shr rcx, 0x3c
    rcx = t183;

    // 0x1417a59c3: mov rbx, rdi
    rbx = v6240;

    // 0x1417a59c6: shr rbx, 0x20
    rbx = t184;

    // 0x1417a59ca: shr rbx, cl
    rbx = t185;

    // 0x1417a59cd: xor rbx, rdi
    rbx = t186;

    // 0x1417a59da: mov rdi, r15
    rdi = v6229;

    // 0x1417a59dd: xor rdi, rax
    rdi = t187;

    // 0x1417a59e0: imul rdi, rax
    rdi = t188;

    // 0x1417a59e4: mov rcx, rdi
    rcx = v6287;

    // 0x1417a59e7: shr rcx, 0x3c
    rcx = t189;

    // 0x1417a59eb: mov r13, rdi
    r13 = v6287;

    // 0x1417a59ee: shr r13, 0x20
    r13 = t190;

    // 0x1417a59f2: shr r13, cl
    r13 = t191;

    // 0x1417a59f5: imul rbx, r10
    rbx = t192;

    // 0x1417a59f9: xor r13, rdi
    r13 = t193;

    // 0x1417a59fc: imul r13, rax
    r13 = t194;

    // 0x1417a5a00: xor rbx, r13
    rbx = t195;

    // 0x1417a5a0d: mov rdi, r15
    rdi = v6229;

    // 0x1417a5a10: xor rdi, rax
    rdi = t196;

    // 0x1417a5a13: imul rdi, rax
    rdi = t197;

    // 0x1417a5a17: mov rcx, rdi
    rcx = v6349;

    // 0x1417a5a1a: shr rcx, 0x3c
    rcx = t198;

    // 0x1417a5a1e: mov r10, rdi
    r10 = v6349;

    // 0x1417a5a21: shr r10, 0x20
    r10 = t199;

    // 0x1417a5a25: shr r10, cl
    r10 = t200;

    // 0x1417a5a32: xor rcx, rbx
    rcx = t201;

    // 0x1417a5a35: xor r10, rdi
    r10 = t202;

    // 0x1417a5a38: imul r10, rax
    r10 = t203;

    // 0x1417a5a3c: xor r10, r13
    r10 = t204;

    // 0x1417a5a49: xor rax, r10
    rax = t205;

    // 0x1417a5a4c: or rax, rcx
    rax = t206;

    // 0x1417a5a59: mov r10, r15
    r10 = v6229;

    // 0x1417a5a5c: xor r10, rdi
    r10 = t207;

    // 0x1417a5a5f: imul r10, rdi
    r10 = t208;

    // 0x1417a5a63: mov rcx, r10
    rcx = v6432;

    // 0x1417a5a66: shr rcx, 0x3c
    rcx = t209;

    // 0x1417a5a6a: mov rbx, r10
    rbx = v6432;

    // 0x1417a5a6d: shr rbx, 0x20
    rbx = t210;

    // 0x1417a5a71: shr rbx, cl
    rbx = t211;

    // 0x1417a5a74: xor rbx, r10
    rbx = t212;

    // 0x1417a5a77: imul rbx, rdi
    rbx = t213;

    // 0x1417a5a7b: xor rbx, r13
    rbx = t214;

    // 0x1417a5a88: xor rcx, rbx
    rcx = t215;

    // 0x1417a5a8b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3989;

    // 0x1417a5a9d: or rcx, rax
    rcx = t216;

    // 0x1417a5aa0: setne bl
    rbx = t217;

    // 0x1417a5ab0: mov r10, r15
    r10 = v6229;

    // 0x1417a5ab3: xor r10, rax
    r10 = t218;

    // 0x1417a5ab6: imul r10, rax
    r10 = t219;

    // 0x1417a5aba: mov rcx, r10
    rcx = v6539;

    // 0x1417a5abd: shr rcx, 0x3c
    rcx = t220;

    // 0x1417a5ac1: mov r12, r10
    r12 = v6539;

    // 0x1417a5ac4: shr r12, 0x20
    r12 = t221;

    // 0x1417a5ac8: shr r12, cl
    r12 = t222;

    // 0x1417a5acb: xor r12, r10
    r12 = t223;

    // 0x1417a5ace: imul r12, rax
    r12 = t224;

    // 0x1417a5ad2: xor r12, qword ptr [rbp - 0x18]
    r12 = t225;

    // 0x1417a5add: mov rax, r12
    rax = v6579;

    // 0x1417a5ae0: sub rax, r11
    rax = t226;

    // 0x1417a5ae3: sub rax, r14
    rax = v6599;

    // 0x1417a5ae6: sub rax, rdx
    rax = v6607;

    // 0x1417a5ae9: sub rax, r9
    rax = v6615;

    // 0x1417a5af6: add rdx, rax
    rdx = t227;

    // 0x1417a5af9: add r8, qword ptr [rbp - 0x28]
    r8 = t228;

    // 0x1417a5afd: add r8, qword ptr [rbp - 0xc8]
    r8 = v6641;

    // 0x1417a5b04: add r8, qword ptr [rbp - 0xc0]
    r8 = v6649;

    // 0x1417a5b0b: add r8, r9
    r8 = v6657;

    // 0x1417a5b18: add rax, r8
    rax = t229;

    // 0x1417a5b1b: mov r13, qword ptr [rbp - 0x58]
    r13 = v3955;

    // 0x1417a5b1f: and r13d, ebx
    r13 = t230;

    // 0x1417a5b29: mov rsi, r13
    rsi = v6693;

    // 0x1417a5b2c: add rax, rdx
    rax = v6675;

    // 0x1417a5b3d: mov rcx, r15
    rcx = v6229;

    // 0x1417a5b40: mov r10, r15
    r10 = v6229;

    // 0x1417a5b43: and r10, rax
    r10 = t231;

    // 0x1417a5b54: imul r9, qword ptr [rbp - 0x98]
    r9 = t232;

    // 0x1417a5b5c: lea rdx, [r9 + rcx]
    rdx = t233;

    // 0x1417a5b60: and rdx, rax
    rdx = t234;

    // 0x1417a5b63: mov r8, rcx
    r8 = v6727;

    // 0x1417a5b66: mov r11, rcx
    r11 = v6727;

    // 0x1417a5b69: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3507;

    // 0x1417a5b70: sub r8, rcx
    r8 = t235;

    // 0x1417a5b7f: or rax, qword ptr [rbp - 0x10]
    rax = v6780;

    // 0x1417a5b83: imul r8, rax
    r8 = v6761;

    // 0x1417a5b87: mov r14, rax
    r14 = v6787;

    // 0x1417a5b8e: shr r11, 0x26
    r11 = t236;

    // 0x1417a5b92: shr r9, 0x26
    r9 = t237;

    // 0x1417a5b99: adc r9d, r11d
    r9 = t238;

    // 0x1417a5b9c: mov rax, qword ptr [rbp - 0x108]
    rax = v4460;

    // 0x1417a5ba3: mov r10, qword ptr [rbp - 0x100]
    r10 = v4567;

    // 0x1417a5baa: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4838;

    // 0x1417a5bb5: shl r9, 0x26
    r9 = t239;

    // 0x1417a5bb9: add r8, rcx
    r8 = t240;

    // 0x1417a5bbc: sub rdx, r8
    rdx = t241;

    // 0x1417a5bbf: add rdx, r9
    rdx = t242;

    // 0x1417a5bd4: sub r9, r8
    r9 = t243;

    // 0x1417a5bd7: sub r9, rdx
    r9 = v6903;

    // 0x1417a5be4: add r10, r9
    r10 = t244;

    // 0x1417a5be7: add rdx, r8
    rdx = v6866;

    // 0x1417a5bee: add rdx, r10
    rdx = v6929;

    // 0x1417a5bf1: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3440;

    // 0x1417a5bf8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3533;

    // 0x1417a5bfc: sub rbx, rcx
    rbx = t245;

    // 0x1417a5bff: mov r8, r14
    r8 = v6798;

    // 0x1417a5c02: imul r8, rbx
    r8 = v6953;

    // 0x1417a5c14: mov r12, qword ptr [rbp - 0x128]
    r12 = v3466;

    // 0x1417a5c1b: imul r9, r12
    r9 = t246;

    // 0x1417a5c1f: sub r9, rcx
    r9 = t247;

    // 0x1417a5c22: lea r10, [r8 + rcx]
    r10 = t248;

    // 0x1417a5c26: sub r9, r8
    r9 = t249;

    // 0x1417a5c29: sub rbx, r8
    rbx = t250;

    // 0x1417a5c37: add r10, r9
    r10 = v6985;

    // 0x1417a5c3a: sub rbx, r9
    rbx = v6995;

    // 0x1417a5c41: add rbx, r10
    rbx = v7018;

    // 0x1417a5c44: mov r13, rbx
    r13 = v7038;

    // 0x1417a5c47: mov cl, byte ptr [rbp - 1]
    rcx = t251;

    // 0x1417a5c4a: mov bl, byte ptr [rbp - 0x20]
    rbx = t252;

    // 0x1417a5c4d: or cl, bl
    rcx = t253;

    // 0x1417a5c57: mov r9, r8
    r9 = v7061;

    // 0x1417a5c5a: or r9, rsi
    r9 = v7068;

    // 0x1417a5c61: imul r9, qword ptr [rbp - 0x150]
    r9 = v3006;

    // 0x1417a5c69: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2965;

    // 0x1417a5c7d: add r10, r9
    r10 = t254;

    // 0x1417a5c80: mov r11, r10
    r11 = v7104;

    // 0x1417a5c83: mov rax, qword ptr [rbp - 0xe0]
    rax = v5492;

    // 0x1417a5c91: mov r9, rsi
    r9 = v6704;

    // 0x1417a5c94: or r9, rdi
    r9 = v6499;

    // 0x1417a5c97: imul r14, r12
    r14 = t255;

    // 0x1417a5c9f: add r14, r12
    r14 = v6971;

    // 0x1417a5ca2: mov r10b, byte ptr [rbp - 2]
    r10 = t256;

    // 0x1417a5ca6: or bl, r10b
    rbx = t252;

    // 0x1417a5cb0: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2673;

    // 0x1417a5cb7: mov rax, qword ptr [rbp - 0x18]
    rax = v6706;

    // 0x1417a5cd1: mov r14, rdi
    r14 = v7164;

    // 0x1417a5cd4: setne dl
    rdx = t257;

    // 0x1417a5cd7: or dl, r10b
    rdx = t257;

    // 0x1417a5cda: and dl, bl
    rdx = t258;

    // 0x1417a5cdc: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5963;

    // 0x1417a5ced: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6117;

    // 0x1417a5cf1: or rdx, rdi
    rdx = v7254;

    // 0x1417a5cfe: mov r11, qword ptr [rbp - 0x130]
    r11 = v3481;

    // 0x1417a5d09: mov rax, qword ptr [rbp - 0x40]
    rax = v4737;

    // 0x1417a5d0d: sub r11, rax
    r11 = v7265;

    // 0x1417a5d14: sub r10, rax
    r10 = v7267;

    // 0x1417a5d17: sub r10, r11
    r10 = v7285;

    // 0x1417a5d1e: add r10, r11
    r10 = v7281;

    // 0x1417a5d21: add r10, rax
    r10 = v7271;

    // 0x1417a5d2b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3494;

    // 0x1417a5d32: imul r15, rdx
    r15 = t259;

    // 0x1417a5d3a: add r15, rdx
    r15 = v7332;

    // 0x1417a5d4e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3507;

    // 0x1417a5d55: imul rdx, rsi
    rdx = t260;

    // 0x1417a5d5d: add rdx, rsi
    rdx = v7363;

    // 0x1417a5d71: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3520;

    // 0x1417a5d78: imul rdx, rsi
    rdx = t261;

    // 0x1417a5d80: add rdx, rsi
    rdx = v7394;

    // 0x1417a5d8d: mov r11, qword ptr [rbp - 0x140]
    r11 = v3572;

    // 0x1417a5d94: sub r11, rsi
    r11 = v7416;

    // 0x1417a5d9c: mov r10, qword ptr [rbp - 0x148]
    r10 = v3559;

    // 0x1417a5da3: sbb r10, r9
    r10 = v7428;

    // 0x1417a5dad: mov edx, dword ptr [rbp - 0x68]
    rdx = t262;

    // 0x1417a5db0: and dl, byte ptr [rbp - 0x6c]
    rdx = t263;

    // 0x1417a5db3: mov eax, dword ptr [rbp - 0x64]
    rax = t264;

    // 0x1417a5db6: and al, dl
    rax = t265;

    // 0x1417a5db8: movzx edx, al
    rdx = t266;

    // 0x1417a5dbe: or rdx, r8
    rdx = v7061;

    // 0x1417a5dc9: add rdx, rsi
    rdx = v7414;

    // 0x1417a5de7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3585;

    // 0x1417a5dee: imul rdx, rsi
    rdx = t267;

    // 0x1417a5df2: sub rsi, r12
    rsi = t268;

    // 0x1417a5df5: imul rsi, qword ptr [rbp - 0x48]
    rsi = v7541;

    // 0x1417a5dfa: add rsi, r12
    rsi = t269;

    // 0x1417a5dfd: mov rax, qword ptr [rbp - 0x158]
    rax = v3546;

    // 0x1417a5e04: sub rax, rsi
    rax = t270;

    // 0x1417a5e07: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6499;

    // 0x1417a5e12: sub rdx, rsi
    rdx = t271;

    // 0x1417a5e15: sub rdx, rax
    rdx = v7577;

    // 0x1417a5e18: add rax, rsi
    rax = v7553;

    // 0x1417a5e1b: mov r11, qword ptr [rbp - 0x58]
    r11 = v6704;

    // 0x1417a5e23: add rax, rdx
    rax = v7593;

    // 0x1417a5e3b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3427;

    // 0x1417a5e52: add rdx, qword ptr [rbp - 0xd8]
    rdx = t272;

    // 0x1417a5e59: add rsi, qword ptr [rbp - 0xb8]
    rsi = t273;

    // 0x1417a5e60: mov r8, rdi
    r8 = v7254;

    // 0x1417a5e67: sub rsi, rdx
    rsi = v7663;

    // 0x1417a5e6a: mov rdi, rsi
    rdi = v7677;

    // 0x1417a5e77: add rsi, rdi
    rsi = t274;

    // 0x1417a5e7a: add rdx, rax
    rdx = v7628;

    // 0x1417a5e8e: add rax, rsi
    rax = v7707;

    // 0x1417a5ea2: mov r10, qword ptr [rbp - 0x60]
    r10 = v3067;

    // 0x1417a5ea9: add rax, qword ptr [rbp - 0x28]
    rax = t275;

    // 0x1417a5ebe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5540;

    // 0x1417a5ec2: imul rax, rcx
    rax = v7769;

    // 0x1417a5ed0: imul rcx, rdx
    rcx = v7777;

    // 0x1417a5ee6: sub rcx, rdx
    rcx = v7779;

    // 0x1417a5efa: sub rcx, rsi
    rcx = v7797;

    // 0x1417a5f0e: sub rcx, rdi
    rcx = v7819;

    // 0x1417a5f22: sub rcx, r8
    rcx = v7841;

    // 0x1417a5f39: add rax, rdx
    rax = v7885;

    // 0x1417a5f3c: add rax, rsi
    rax = v7893;

    // 0x1417a5f3f: add rax, rdi
    rax = v7901;

    // 0x1417a5f42: add rax, r8
    rax = v7909;

    // 0x1417a5f45: add rax, r9
    rax = v7917;

    // 0x1417a5f55: add rdx, qword ptr [rbp - 0x18]
    rdx = t276;

    // 0x1417a5f59: mov r12, r14
    r12 = v7223;

    // 0x1417a5f63: pop rbp
    rbp = v2057;

    // 0x1403d31f0: mov rsp, r12
    rsp = v7951;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6941;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7046;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7140;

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
    r9 = v7112;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7313;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7342;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7373;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7404;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7607;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d3200: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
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

    // 0x1404283fc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020cccd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020ccde: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417a4e64: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417a4e96: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1417a4eb4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd6e0dd22109e88a3;

    // 0x1417a4ec7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd6e0dd22109e88a4;

    // 0x1417a4ecd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x1417a4edd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8fc1e6099ac4fea;

    // 0x1417a4ee4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2905;

    // 0x1417a4ef2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8fc1e6099ac4fe9;

    // 0x1417a4ef8: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1417a4f17: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb4;
    *(uint8_t*)0x7fff001fed96 = 0x87;
    *(uint8_t*)0x7fff001fed95 = 0x27;
    *(uint8_t*)0x7fff001fed94 = 0xc2;
    *(uint8_t*)0x7fff001fed93 = 0xc5;
    *(uint8_t*)0x7fff001fed92 = 0x83;
    *(uint8_t*)0x7fff001fed91 = 0x10;
    *(uint64_t*)0x7fff001fed90 = v2965;

    // 0x1417a4f2b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x54;
    *(uint8_t*)0x7fff001fee16 = 0x70;
    *(uint8_t*)0x7fff001fee15 = 0xdd;
    *(uint8_t*)0x7fff001fee14 = 0xe5;
    *(uint8_t*)0x7fff001fee13 = 0xd9;
    *(uint8_t*)0x7fff001fee12 = 0x92;
    *(uint8_t*)0x7fff001fee11 = 0xd9;
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x1417a4f3a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t361;
    *(uint8_t*)0x7fff001fece6 = t362;
    *(uint8_t*)0x7fff001fece5 = t363;
    *(uint8_t*)0x7fff001fece4 = t364;
    *(uint8_t*)0x7fff001fece3 = t365;
    *(uint8_t*)0x7fff001fece2 = t366;
    *(uint8_t*)0x7fff001fece1 = t367;
    *(uint64_t*)0x7fff001fece0 = v3006;

    // 0x1417a4f4b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaf813574e5ab7c97;

    // 0x1417a4f4e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1417a4f5f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaf813574e5ab7c98;

    // 0x1417a4f7b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3067;

    // 0x1417a5014: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t368;
    *(uint8_t*)0x7fff001fed1e = t369;
    *(uint8_t*)0x7fff001fed1d = t370;
    *(uint8_t*)0x7fff001fed1c = t371;
    *(uint8_t*)0x7fff001fed1b = t372;
    *(uint8_t*)0x7fff001fed1a = t373;
    *(uint8_t*)0x7fff001fed19 = t374;
    *(uint64_t*)0x7fff001fed18 = v3116;

    // 0x1417a503d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t375;
    *(uint8_t*)0x7fff001fee1e = t376;
    *(uint8_t*)0x7fff001fee1d = t377;
    *(uint8_t*)0x7fff001fee1c = t378;
    *(uint8_t*)0x7fff001fee1b = t379;
    *(uint8_t*)0x7fff001fee1a = t380;
    *(uint8_t*)0x7fff001fee19 = t381;
    *(uint64_t*)0x7fff001fee18 = v3205;

    // 0x1417a5059: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t382;
    *(uint32_t*)0x7fff001fedc4 = t383;

    // 0x1417a5092: cmp r11, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x1417a5095: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1417a50a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x53;
    *(uint8_t*)0x7fff001fed8e = 0xc7;
    *(uint8_t*)0x7fff001fed8d = 0xe6;
    *(uint8_t*)0x7fff001fed8c = 0x56;
    *(uint8_t*)0x7fff001fed8b = 0xbc;
    *(uint8_t*)0x7fff001fed8a = 0x74;
    *(uint8_t*)0x7fff001fed89 = 0x8d;
    *(uint64_t*)0x7fff001fed88 = v3427;

    // 0x1417a50b5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t385;
    *(uint8_t*)0x7fff001fed16 = t386;
    *(uint8_t*)0x7fff001fed15 = t387;
    *(uint8_t*)0x7fff001fed14 = t388;
    *(uint8_t*)0x7fff001fed13 = t389;
    *(uint8_t*)0x7fff001fed12 = t390;
    *(uint8_t*)0x7fff001fed11 = t391;
    *(uint64_t*)0x7fff001fed10 = v3440;

    // 0x1417a50c1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3453;

    // 0x1417a50ca: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t392;
    *(uint8_t*)0x7fff001fed0e = t393;
    *(uint8_t*)0x7fff001fed0d = t394;
    *(uint8_t*)0x7fff001fed0c = t395;
    *(uint8_t*)0x7fff001fed0b = t396;
    *(uint8_t*)0x7fff001fed0a = t397;
    *(uint8_t*)0x7fff001fed09 = t398;
    *(uint64_t*)0x7fff001fed08 = v3466;

    // 0x1417a50e1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3481;

    // 0x1417a50f0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v3494;

    // 0x1417a50ff: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t406;
    *(uint8_t*)0x7fff001feda6 = t407;
    *(uint8_t*)0x7fff001feda5 = t408;
    *(uint8_t*)0x7fff001feda4 = t409;
    *(uint8_t*)0x7fff001feda3 = t410;
    *(uint8_t*)0x7fff001feda2 = t411;
    *(uint8_t*)0x7fff001feda1 = t412;
    *(uint64_t*)0x7fff001feda0 = v3507;

    // 0x1417a510e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t413;
    *(uint8_t*)0x7fff001fecfe = t414;
    *(uint8_t*)0x7fff001fecfd = t415;
    *(uint8_t*)0x7fff001fecfc = t416;
    *(uint8_t*)0x7fff001fecfb = t417;
    *(uint8_t*)0x7fff001fecfa = t418;
    *(uint8_t*)0x7fff001fecf9 = t419;
    *(uint64_t*)0x7fff001fecf8 = v3520;

    // 0x1417a511d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t420;
    *(uint8_t*)0x7fff001fedb6 = t421;
    *(uint8_t*)0x7fff001fedb5 = t422;
    *(uint8_t*)0x7fff001fedb4 = t423;
    *(uint8_t*)0x7fff001fedb3 = t424;
    *(uint8_t*)0x7fff001fedb2 = t425;
    *(uint8_t*)0x7fff001fedb1 = t426;
    *(uint64_t*)0x7fff001fedb0 = v3533;

    // 0x1417a5129: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t427;
    *(uint8_t*)0x7fff001fecde = t428;
    *(uint8_t*)0x7fff001fecdd = t429;
    *(uint8_t*)0x7fff001fecdc = t430;
    *(uint8_t*)0x7fff001fecdb = t431;
    *(uint8_t*)0x7fff001fecda = t432;
    *(uint8_t*)0x7fff001fecd9 = t433;
    *(uint64_t*)0x7fff001fecd8 = v3546;

    // 0x1417a5138: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3559;

    // 0x1417a5147: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3572;

    // 0x1417a5156: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t434;
    *(uint8_t*)0x7fff001fedae = t435;
    *(uint8_t*)0x7fff001fedad = t436;
    *(uint8_t*)0x7fff001fedac = t437;
    *(uint8_t*)0x7fff001fedab = t438;
    *(uint8_t*)0x7fff001fedaa = t439;
    *(uint8_t*)0x7fff001feda9 = t440;
    *(uint64_t*)0x7fff001feda8 = v3585;

    // 0x1417a516b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3600;

    // 0x1417a5179: mov dword ptr [rbp - 0x68], r11d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t441;
    *(uint32_t*)0x7fff001fedc8 = t442;

    // 0x1417a519b: mov eax, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x1417a519d: and eax, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x1417a5255: mov dword ptr [rbx + rcx], r11d
    *(uint32_t*)0x7fff001fecb0 = 0x195c380a;

    // 0x1417a5376: movups xmmword ptr [rax + rbx], xmm1
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x1417a5391: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t444;
    *(uint8_t*)0x7fff001fedde = t445;
    *(uint8_t*)0x7fff001feddd = t446;
    *(uint8_t*)0x7fff001feddc = t447;
    *(uint8_t*)0x7fff001feddb = t448;
    *(uint8_t*)0x7fff001fedda = t449;
    *(uint8_t*)0x7fff001fedd9 = t450;
    *(uint64_t*)0x7fff001fedd8 = v3955;

    // 0x1417a53a0: mov qword ptr [rsi + rbx], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v4310;

    // 0x1417a5421: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v4460;

    // 0x1417a5460: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3989;

    // 0x1417a5468: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4567;

    // 0x1417a5471: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a5479: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1417a54a0: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a54f0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4737;

    // 0x1417a5525: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4838;

    // 0x1417a565b: cmp r10, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x1417a568a: and r11d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x1417a56fc: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x83;
    *(uint8_t*)0x7fff001fed46 = 0x73;
    *(uint8_t*)0x7fff001fed45 = 0x36;
    *(uint8_t*)0x7fff001fed44 = 0x34;
    *(uint8_t*)0x7fff001fed43 = 0x6;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0xb4;
    *(uint64_t*)0x7fff001fed40 = v5372;

    // 0x1417a5742: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x3;
    *(uint8_t*)0x7fff001fed4e = 0xd2;
    *(uint8_t*)0x7fff001fed4d = 0x83;
    *(uint8_t*)0x7fff001fed4c = 0xe1;
    *(uint8_t*)0x7fff001fed4b = 0x3d;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xcd;
    *(uint64_t*)0x7fff001fed48 = v5452;

    // 0x1417a5763: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x53;
    *(uint8_t*)0x7fff001fed56 = 0xfe;
    *(uint8_t*)0x7fff001fed55 = 0x56;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x90;
    *(uint8_t*)0x7fff001fed52 = 0x86;
    *(uint8_t*)0x7fff001fed51 = 0xdf;
    *(uint64_t*)0x7fff001fed50 = v5492;

    // 0x1417a5776: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x52;
    *(uint8_t*)0x7fff001fede6 = 0xc2;
    *(uint8_t*)0x7fff001fede5 = 0x98;
    *(uint8_t*)0x7fff001fede4 = 0x10;
    *(uint8_t*)0x7fff001fede3 = 0x19;
    *(uint8_t*)0x7fff001fede2 = 0xa7;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v4184;

    // 0x1417a577f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5540;

    // 0x1417a57d4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5645;

    // 0x1417a57ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t453;
    *(uint8_t*)0x7fff001fee0e = t454;
    *(uint8_t*)0x7fff001fee0d = t455;
    *(uint8_t*)0x7fff001fee0c = t456;
    *(uint8_t*)0x7fff001fee0b = t457;
    *(uint8_t*)0x7fff001fee0a = t458;
    *(uint8_t*)0x7fff001fee09 = t459;
    *(uint64_t*)0x7fff001fee08 = v5685;

    // 0x1417a58b2: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5919;

    // 0x1417a58d5: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5963;

    // 0x1417a5924: cmp rdi, rax
    *(bytes<0>*)<sym> = t460;

    // 0x1417a5957: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6117;

    // 0x1417a5965: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t461;
    *(uint8_t*)0x7fff001fed5e = t462;
    *(uint8_t*)0x7fff001fed5d = t463;
    *(uint8_t*)0x7fff001fed5c = t464;
    *(uint8_t*)0x7fff001fed5b = t465;
    *(uint8_t*)0x7fff001fed5a = t466;
    *(uint8_t*)0x7fff001fed59 = t467;
    *(uint64_t*)0x7fff001fed58 = v6146;

    // 0x1417a598a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6196;

    // 0x1417a5aa3: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t468;
    *(uint32_t*)0x7fff001fedcc = t469;

    // 0x1417a5ad6: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t470;
    *(uint8_t*)0x7fff001fed7e = t471;
    *(uint8_t*)0x7fff001fed7d = t472;
    *(uint8_t*)0x7fff001fed7c = t473;
    *(uint8_t*)0x7fff001fed7b = t474;
    *(uint8_t*)0x7fff001fed7a = t475;
    *(uint8_t*)0x7fff001fed79 = t476;
    *(uint64_t*)0x7fff001fed78 = v6579;

    // 0x1417a5b1f: and r13d, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1417a5b2f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t478;
    *(uint8_t*)0x7fff001fee1e = t479;
    *(uint8_t*)0x7fff001fee1d = t480;
    *(uint8_t*)0x7fff001fee1c = t481;
    *(uint8_t*)0x7fff001fee1b = t482;
    *(uint8_t*)0x7fff001fee1a = t483;
    *(uint8_t*)0x7fff001fee19 = t484;
    *(uint64_t*)0x7fff001fee18 = v6706;

    // 0x1417a5b8a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6787;

    // 0x1417a5b96: cmp rdx, r10
    *(bytes<0>*)<sym> = t485;

    // 0x1417a5b99: adc r9d, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x1417a5bb1: mov qword ptr [r10 + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6846;

    // 0x1417a5c30: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6499;

    // 0x1417a5c5d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6704;

    // 0x1417a5cbb: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v7166;

    // 0x1417a5cbe: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v6941;

    // 0x1417a5cc2: mov qword ptr [rdi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v7046;

    // 0x1417a5cc6: mov qword ptr [rdi + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t508;
    *(uint8_t*)0x7fff001fee96 = t509;
    *(uint8_t*)0x7fff001fee95 = t510;
    *(uint8_t*)0x7fff001fee94 = t511;
    *(uint8_t*)0x7fff001fee93 = t512;
    *(uint8_t*)0x7fff001fee92 = t513;
    *(uint8_t*)0x7fff001fee91 = t514;
    *(uint64_t*)0x7fff001fee90 = v7140;

    // 0x1417a5cca: mov qword ptr [rdi + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t515;
    *(uint8_t*)0x7fff001fef2e = t516;
    *(uint8_t*)0x7fff001fef2d = t517;
    *(uint8_t*)0x7fff001fef2c = t518;
    *(uint8_t*)0x7fff001fef2b = t519;
    *(uint8_t*)0x7fff001fef2a = t520;
    *(uint8_t*)0x7fff001fef29 = t521;
    *(uint64_t*)0x7fff001fef28 = v7112;

    // 0x1417a5d24: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7313;

    // 0x1417a5d3d: mov qword ptr [r14 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t522;
    *(uint8_t*)0x7fff001fef3e = t523;
    *(uint8_t*)0x7fff001fef3d = t524;
    *(uint8_t*)0x7fff001fef3c = t525;
    *(uint8_t*)0x7fff001fef3b = t526;
    *(uint8_t*)0x7fff001fef3a = t527;
    *(uint8_t*)0x7fff001fef39 = t528;
    *(uint64_t*)0x7fff001fef38 = v7342;

    // 0x1417a5d60: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t529;
    *(uint8_t*)0x7fff001fef46 = t530;
    *(uint8_t*)0x7fff001fef45 = t531;
    *(uint8_t*)0x7fff001fef44 = t532;
    *(uint8_t*)0x7fff001fef43 = t533;
    *(uint8_t*)0x7fff001fef42 = t534;
    *(uint8_t*)0x7fff001fef41 = t535;
    *(uint64_t*)0x7fff001fef40 = v7373;

    // 0x1417a5da6: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v7404;

    // 0x1417a5dad: mov edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t442;

    // 0x1417a5db3: mov eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t469;

    // 0x1417a5db8: movzx edx, al
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x1417a5dcf: mov qword ptr [r14 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7503;

    // 0x1417a5dd6: mov qword ptr [r14 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7495;

    // 0x1417a5e26: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v7607;

    // 0x1417a5e91: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa7;
    *(uint8_t*)0x7fff001fefde = 0xb5;
    *(uint8_t*)0x7fff001fefdd = 0x33;
    *(uint8_t*)0x7fff001fefdc = 0x59;
    *(uint8_t*)0x7fff001fefdb = 0xa3;
    *(uint8_t*)0x7fff001fefda = 0x85;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v7719;

    // 0x1417a5ead: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t552;
    *(uint8_t*)0x7fff001fefe6 = t553;
    *(uint8_t*)0x7fff001fefe5 = t554;
    *(uint8_t*)0x7fff001fefe4 = t555;
    *(uint8_t*)0x7fff001fefe3 = t556;
    *(uint8_t*)0x7fff001fefe2 = t557;
    *(uint8_t*)0x7fff001fefe1 = t558;
    *(uint64_t*)0x7fff001fefe0 = v7750;

    // 0x1403d31f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1403d31f8;

    // 0x1403d3200: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3204;

    // 0x16d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
