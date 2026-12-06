# Devirtualized pseudocode — chain driver_140423420

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140423420` |
| seed | `0xb61da4d5629f1974` |
| insns_emulated | `1160` |
| expected_insns | `1018` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 1543 |
| stmts after lifting | 2560 |
| constant-only writes before fold | 1467 |
| constant-only writes after fold  | 1467 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 813 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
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
   t79 = (v4446 - v4456)
   t80 = (v4487 + v4479)
   t81 = (v4861 ^ v4857)
   t82 = (v4863 * v4857)
   t83 = (v4874 >> 0x3c)
   t84 = (v4883 >> 0x20)
   t85 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t86 = (v4901 ^ v4899)
   t87 = (v4905 * v4899)
   t88 = (v4916 >> 0x3c)
   t89 = (v4925 >> 0x20)
   t90 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t91 = (v4892 ^ v4870)
   t92 = (v4941 * v4857)
   t93 = (v4934 ^ v4912)
   t94 = (v4952 * v4899)
   t95 = (v4948 ^ v4959)
   t96 = (v4970 + v4963)
   t97 = (v4982 ^ v4980)
   t98 = (v4984 * v4980)
   t99 = (v4995 >> 0x3c)
  t100 = (v5004 >> 0x20)
  t101 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
  t102 = (v5013 ^ v4991)
  t103 = (v5020 * v4980)
  t104 = (v5027 ^ v4959)
  t105 = (v5038 ^ v5031)
  t106 = (v5049 ^ v5047)
  t107 = (v5051 * v5047)
  t108 = (v5062 >> 0x3c)
  t109 = (v5071 >> 0x20)
  t110 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
  t111 = (v5080 ^ v5058)
  t112 = (v5087 * v5047)
  t113 = (v5094 ^ v4959)
  t114 = (v5105 ^ v5098)
  t115 = (v5107 | v5040)
  t116 = concat(0x0, ((v5126 == 1) ? 0x1 : 0x0))
  t117 = (v5132 ^ v5130)
  t118 = (v5134 * v5130)
  t119 = (v5145 >> 0x3c)
  t120 = (v5154 >> 0x20)
  t121 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t122 = (v5163 ^ v5141)
  t123 = (v5170 * v5130)
  t124 = (v5177 ^ v4959)
  t125 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5249)
  t127 = (v5250 * v4972)
  t128 = (v5558 - v5257)
  t129 = (v5560 + 0x45cd3)
  t130 = (v5683 + v5257)
  t131 = (v5257 + v5576)
  t132 = (v5676 - v5704)
  t133 = (v5724 ^ v5720)
  t134 = (v5726 * v5720)
  t135 = (v5737 >> 0x3c)
  t136 = (v5746 >> 0x20)
  t137 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
  t138 = (v5762 + v5712)
  t139 = (v5755 ^ v5733)
  t140 = (v5772 * v5720)
  t141 = (v5785 ^ v5783)
  t142 = (v5787 * v5783)
  t143 = (v5798 >> 0x3c)
  t144 = (v5807 >> 0x20)
  t145 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
  t146 = (v5816 ^ v5794)
  t147 = (v5823 * v5783)
  t148 = (v5830 ^ v5779)
  t149 = (v5843 ^ v5841)
  t150 = (v5847 * v5841)
  t151 = (v5858 >> 0x3c)
  t152 = (v5867 >> 0x20)
  t153 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
  t154 = (v5883 ^ v5834)
  t155 = (v5876 ^ v5854)
  t156 = (v5892 * v5841)
  t157 = (v5899 ^ v5779)
  t158 = (v5910 ^ v5903)
  t159 = (v5953 - v5945)
  t160 = (v5912 | v5885)
  t161 = concat(0x230ed1, ((v5985 == 1) ? 0x1 : 0x0))
  t162 = (v5991 ^ v5989)
  t163 = (v5993 * v5989)
  t164 = (v6004 >> 0x3c)
  t165 = (v6013 >> 0x20)
  t166 = (v6015 >> (zext<64>(extract<7:0>(v6006)) & 0x3f))
  t167 = concat(0x230ed1, (((v5985 == 1) ? 0x1 : 0x0) & 0x1))
  t168 = (v6022 ^ v6000)
  t169 = (v6036 * v5989)
  t170 = (v6043 ^ v5779)
  t171 = concat(0x0, ((v6069 == 1) ? 0x1 : 0x0))
  t172 = (v6077 ^ v6075)
  t173 = (v6079 * v6075)
  t174 = (v6090 >> 0x3c)
  t175 = (v6099 >> 0x20)
  t176 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
  t177 = zext<?>(v6116)
  t178 = zext<?>(v6119)
  t179 = (v6108 ^ v6086)
  t180 = (v6138 * v6075)
  t181 = (v6145 ^ v5779)
  t182 = (v6167 - v5945)
  t183 = (v6169 - v5976)
  t184 = (v6185 + v6177)
  t185 = (v6187 * v6120)
  t186 = (v5976 + v6195)
  t187 = (v6199 + v5945)
  t188 = (v6220 - v6212)
  t189 = (v6234 ^ v6230)
  t190 = (v6236 * v6230)
  t191 = (v6247 >> 0x3c)
  t192 = (v6256 >> 0x20)
  t193 = (v6258 >> (zext<64>(extract<7:0>(v6249)) & 0x3f))
  t194 = (v6265 ^ v6243)
  t195 = (v6281 ^ v6279)
  t196 = (v6283 * v6279)
  t197 = (v6294 >> 0x3c)
  t198 = (v6303 >> 0x20)
  t199 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
  t200 = (v6272 * v6230)
  t201 = (v6312 ^ v6290)
  t202 = (v6323 * v6279)
  t203 = (v6319 ^ v6330)
  t204 = (v6343 ^ v6341)
  t205 = (v6345 * v6341)
  t206 = (v6356 >> 0x3c)
  t207 = (v6365 >> 0x20)
  t208 = (v6367 >> (zext<64>(extract<7:0>(v6358)) & 0x3f))
  t209 = (v6381 ^ v6334)
  t210 = (v6374 ^ v6352)
  t211 = (v6390 * v6341)
  t212 = (v6397 ^ v6330)
  t213 = (v6408 ^ v6401)
  t214 = (v6410 | v6383)
  t215 = (v6426 ^ v6424)
  t216 = (v6428 * v6424)
  t217 = (v6439 >> 0x3c)
  t218 = (v6448 >> 0x20)
  t219 = (v6450 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
  t220 = (v6457 ^ v6435)
  t221 = (v6464 * v6424)
  t222 = (v6471 ^ v6330)
  t223 = (v6482 ^ v6475)
  t224 = (v6484 | v6417)
  t225 = concat(0x0, ((v6520 == 0) ? 0x1 : 0x0))
  t226 = (v6533 ^ v6531)
  t227 = (v6535 * v6531)
  t228 = (v6546 >> 0x3c)
  t229 = (v6555 >> 0x20)
  t230 = (v6557 >> (zext<64>(extract<7:0>(v6548)) & 0x3f))
  t231 = (v6564 ^ v6542)
  t232 = (v6571 * v6531)
  t233 = (v6578 ^ v3205)
  t234 = (v6600 - v5945)
  t235 = (v6602 - v5976)
  t236 = (v6610 - v6195)
  t237 = (v6634 + v6626)
  t238 = (v5576 + v5685)
  t239 = (v6652 + v6199)
  t240 = (v6676 + v6668)
  t241 = zext<?>(v6688)
  t242 = (v6732 & v6728)
  t243 = (v6743 * v3494)
  t244 = (v6745 + v6730)
  t245 = (v6749 & v6728)
  t246 = (v6758 - v6762)
  t247 = (v6764 * v6790)
  t248 = (v6760 >> 0x26)
  t249 = (v6745 >> 0x26)
  t250 = zext<?>(v6836)
  t251 = (v6837 << 0x26)
  t252 = (v6797 + v6762)
  t253 = (v6751 - v6869)
  t254 = (v6877 + v6862)
  t255 = (v6899 - v6869)
  t256 = (v6922 + v6914)
  t257 = (v6952 - v6954)
  t258 = (v6964 * v6956)
  t259 = (v6972 * v6974)
  t260 = (v6976 - v6954)
  t261 = (v6966 + v6954)
  t262 = (v6980 - v6966)
  t263 = (v6956 - v6966)
  t264 = concat(extract<63:8>(v6954), 0x1)
  t265 = concat(extract<63:8>(v7041), 0x16)
  t266 = concat(extract<63:8>(v6954), 0x17)
  t267 = (v7099 + v7091)
  t268 = (v6970 * v6974)
  t269 = concat(extract<63:8>(v7107), 0x0)
  t270 = concat(extract<63:8>(v6944), 0x1)
  t271 = concat(extract<63:8>(v6944), 0x0)
  t272 = (v7255 | v7257)
  t273 = (v6741 * v7335)
  t274 = (v7364 * v7366)
  t275 = (v7395 * v7397)
  t276 = zext<?>(v7452)
  t277 = concat(extract<63:8>(v7453), (((v3412 == 1) ? 0x1 : 0x0) & v3345))
  t278 = zext<?>(v7462)
  t279 = concat(extract<63:8>(v7463), (((v6520 == 0) ? 0x1 : 0x0) & (((v3412 == 1) ? 0x1 : 0x0) & v3345)))
  t280 = zext<?>(v7473)
  t281 = (v7536 * v7538)
  t282 = (v7538 - v6974)
  t283 = (v7544 * v6790)
  t284 = (v7552 + v6974)
  t285 = (v7564 - v7556)
  t286 = (v7540 - v7556)
  t287 = (v7650 + v6149)
  t288 = (v7640 + v6582)
  t289 = (v7658 * v7257)
  t290 = (v7666 - v7676)
  t291 = (v7690 + v7688)
  t292 = (v7676 + v7631)
  t293 = (v7708 + v7700)
  t294 = (v7745 + v5685)
  t295 = (v7832 * v7674)
  t296 = (v7822 - v7840)
  t297 = (v7852 + v7844)
  t298 = (v7874 + v7866)
  t299 = (v7904 + v7840)
  t300 = (v7936 + v7928)
  t301 = (v7938 + v6709)
  t302 = (v7988 * v8239)
  t303 = (v8245 >> 0x20)
  t304 = (v8254 >> 0x3c)
  t305 = (v8247 >> (zext<64>(extract<7:0>(v8256)) & 0x3f))
  t306 = (v8263 ^ v8241)
  t307 = (v8272 * v8239)
  t308 = (v8279 ^ v8235)
  t309 = (v8290 * v8283)
  t310 = (v8296 ^ v8292)
  t311 = concat(extract<63:8>(v8298), 0x0)
  t312 = concat(extract<63:8>(v8298), 0x8)
  t313 = extract<63:56>(v2048)
  t314 = extract<55:48>(v2048)
  t315 = extract<47:40>(v2048)
  t316 = extract<39:32>(v2048)
  t317 = extract<31:24>(v2048)
  t318 = extract<23:16>(v2048)
  t319 = extract<15:8>(v2048)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2056)
  t342 = extract<55:48>(v2056)
  t343 = extract<47:40>(v2056)
  t344 = extract<39:32>(v2056)
  t345 = extract<31:24>(v2056)
  t346 = extract<23:16>(v2056)
  t347 = extract<15:8>(v2056)
  t348 = extract<63:56>(v2051)
  t349 = extract<55:48>(v2051)
  t350 = extract<47:40>(v2051)
  t351 = extract<39:32>(v2051)
  t352 = extract<31:24>(v2051)
  t353 = extract<23:16>(v2051)
  t354 = extract<15:8>(v2051)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2055)
  t363 = extract<55:48>(v2055)
  t364 = extract<47:40>(v2055)
  t365 = extract<39:32>(v2055)
  t366 = extract<31:24>(v2055)
  t367 = extract<23:16>(v2055)
  t368 = extract<15:8>(v2055)
  t369 = extract<63:56>(v2057)
  t370 = extract<55:48>(v2057)
  t371 = extract<47:40>(v2057)
  t372 = extract<39:32>(v2057)
  t373 = extract<31:24>(v2057)
  t374 = extract<23:16>(v2057)
  t375 = extract<15:8>(v2057)
  t376 = extract<63:56>(v2403)
  t377 = extract<55:48>(v2403)
  t378 = extract<47:40>(v2403)
  t379 = extract<39:32>(v2403)
  t380 = extract<31:24>(v2403)
  t381 = extract<23:16>(v2403)
  t382 = extract<15:8>(v2403)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v3006)
  t398 = extract<55:48>(v3006)
  t399 = extract<47:40>(v3006)
  t400 = extract<39:32>(v3006)
  t401 = extract<31:24>(v3006)
  t402 = extract<23:16>(v3006)
  t403 = extract<15:8>(v3006)
  t404 = extract<63:56>(v3116)
  t405 = extract<55:48>(v3116)
  t406 = extract<47:40>(v3116)
  t407 = extract<39:32>(v3116)
  t408 = extract<31:24>(v3116)
  t409 = extract<23:16>(v3116)
  t410 = extract<15:8>(v3116)
  t411 = extract<63:56>(v3205)
  t412 = extract<55:48>(v3205)
  t413 = extract<47:40>(v3205)
  t414 = extract<39:32>(v3205)
  t415 = extract<31:24>(v3205)
  t416 = extract<23:16>(v3205)
  t417 = extract<15:8>(v3205)
  t418 = ((v3337 == 1) ? 0x1 : 0x0)
  t419 = extract<31:0>(v3339)
  t420 = (v3397 - v3404)
  t421 = extract<63:56>(v3440)
  t422 = extract<55:48>(v3440)
  t423 = extract<47:40>(v3440)
  t424 = extract<39:32>(v3440)
  t425 = extract<31:24>(v3440)
  t426 = extract<23:16>(v3440)
  t427 = extract<15:8>(v3440)
  t428 = extract<63:56>(v3466)
  t429 = extract<55:48>(v3466)
  t430 = extract<47:40>(v3466)
  t431 = extract<39:32>(v3466)
  t432 = extract<31:24>(v3466)
  t433 = extract<23:16>(v3466)
  t434 = extract<15:8>(v3466)
  t435 = extract<63:56>(v3494)
  t436 = extract<55:48>(v3494)
  t437 = extract<47:40>(v3494)
  t438 = extract<39:32>(v3494)
  t439 = extract<31:24>(v3494)
  t440 = extract<23:16>(v3494)
  t441 = extract<15:8>(v3494)
  t442 = extract<63:56>(v3507)
  t443 = extract<55:48>(v3507)
  t444 = extract<47:40>(v3507)
  t445 = extract<39:32>(v3507)
  t446 = extract<31:24>(v3507)
  t447 = extract<23:16>(v3507)
  t448 = extract<15:8>(v3507)
  t449 = extract<63:56>(v3520)
  t450 = extract<55:48>(v3520)
  t451 = extract<47:40>(v3520)
  t452 = extract<39:32>(v3520)
  t453 = extract<31:24>(v3520)
  t454 = extract<23:16>(v3520)
  t455 = extract<15:8>(v3520)
  t456 = extract<63:56>(v3533)
  t457 = extract<55:48>(v3533)
  t458 = extract<47:40>(v3533)
  t459 = extract<39:32>(v3533)
  t460 = extract<31:24>(v3533)
  t461 = extract<23:16>(v3533)
  t462 = extract<15:8>(v3533)
  t463 = extract<63:56>(v3546)
  t464 = extract<55:48>(v3546)
  t465 = extract<47:40>(v3546)
  t466 = extract<39:32>(v3546)
  t467 = extract<31:24>(v3546)
  t468 = extract<23:16>(v3546)
  t469 = extract<15:8>(v3546)
  t470 = extract<63:56>(v3585)
  t471 = extract<55:48>(v3585)
  t472 = extract<47:40>(v3585)
  t473 = extract<39:32>(v3585)
  t474 = extract<31:24>(v3585)
  t475 = extract<23:16>(v3585)
  t476 = extract<15:8>(v3585)
  t477 = ((v3412 == 1) ? 0x1 : 0x0)
  t478 = extract<31:0>(v3615)
  t479 = (v3654 & extract<31:0>(v3615))
  t480 = extract<63:56>(v3955)
  t481 = extract<55:48>(v3955)
  t482 = extract<47:40>(v3955)
  t483 = extract<39:32>(v3955)
  t484 = extract<31:24>(v3657)
  t485 = extract<23:16>(v3657)
  t486 = extract<15:8>(v3657)
  t487 = (v5181 - v5188)
  t488 = (extract<31:0>(v5205) & extract<31:0>(v5128))
  t489 = extract<63:56>(v5685)
  t490 = extract<55:48>(v5685)
  t491 = extract<47:40>(v5685)
  t492 = extract<39:32>(v5685)
  t493 = extract<31:24>(v5685)
  t494 = extract<23:16>(v5685)
  t495 = extract<15:8>(v5685)
  t496 = (v6047 - v6054)
  t497 = (((v5985 == 1) ? 0x1 : 0x0) & 0x1)
  t498 = zext<?>(v6115)
  t499 = (extract<31:0>(v6073) & v6116)
  t500 = extract<63:56>(v6120)
  t501 = extract<55:48>(v6120)
  t502 = extract<47:40>(v6120)
  t503 = extract<39:32>(v6120)
  t504 = extract<31:24>(v6119)
  t505 = extract<23:16>(v6119)
  t506 = extract<15:8>(v6119)
  t507 = extract<63:56>(v6149)
  t508 = extract<55:48>(v6149)
  t509 = extract<47:40>(v6149)
  t510 = extract<39:32>(v6149)
  t511 = extract<31:24>(v6149)
  t512 = extract<23:16>(v6149)
  t513 = extract<15:8>(v6149)
  t514 = extract<63:56>(v6199)
  t515 = extract<55:48>(v6199)
  t516 = extract<47:40>(v6199)
  t517 = extract<39:32>(v6199)
  t518 = extract<31:24>(v6199)
  t519 = extract<23:16>(v6199)
  t520 = extract<15:8>(v6199)
  t521 = ((v6520 == 0) ? 0x1 : 0x0)
  t522 = extract<31:0>(v6522)
  t523 = extract<63:56>(v6582)
  t524 = extract<55:48>(v6582)
  t525 = extract<47:40>(v6582)
  t526 = extract<39:32>(v6582)
  t527 = extract<31:24>(v6582)
  t528 = extract<23:16>(v6582)
  t529 = extract<15:8>(v6582)
  t530 = (v3657 & extract<31:0>(v6522))
  t531 = extract<63:56>(v6709)
  t532 = extract<55:48>(v6709)
  t533 = extract<47:40>(v6709)
  t534 = extract<39:32>(v6709)
  t535 = extract<31:24>(v6709)
  t536 = extract<23:16>(v6709)
  t537 = extract<15:8>(v6709)
  t538 = extract<63:56>(v6790)
  t539 = extract<55:48>(v6790)
  t540 = extract<47:40>(v6790)
  t541 = extract<39:32>(v6790)
  t542 = (v6751 - v6734)
  t543 = ((extract<31:0>(v6821) + extract<31:0>(v6814)) + zext<?>(v6830))
  t544 = extract<63:56>(v7169)
  t545 = extract<55:48>(v7169)
  t546 = extract<47:40>(v7169)
  t547 = extract<39:32>(v7169)
  t548 = extract<31:24>(v7169)
  t549 = extract<23:16>(v7169)
  t550 = extract<15:8>(v7169)
  t551 = extract<63:56>(v6944)
  t552 = extract<55:48>(v6944)
  t553 = extract<47:40>(v6944)
  t554 = extract<39:32>(v6944)
  t555 = extract<31:24>(v6944)
  t556 = extract<23:16>(v6944)
  t557 = extract<15:8>(v6944)
  t558 = extract<63:56>(v7049)
  t559 = extract<55:48>(v7049)
  t560 = extract<47:40>(v7049)
  t561 = extract<39:32>(v7049)
  t562 = extract<31:24>(v7049)
  t563 = extract<23:16>(v7049)
  t564 = extract<15:8>(v7049)
  t565 = extract<63:56>(v7143)
  t566 = extract<55:48>(v7143)
  t567 = extract<47:40>(v7143)
  t568 = extract<39:32>(v7143)
  t569 = extract<31:24>(v7143)
  t570 = extract<23:16>(v7143)
  t571 = extract<15:8>(v7143)
  t572 = extract<63:56>(v7115)
  t573 = extract<55:48>(v7115)
  t574 = extract<47:40>(v7115)
  t575 = extract<39:32>(v7115)
  t576 = extract<31:24>(v7115)
  t577 = extract<23:16>(v7115)
  t578 = extract<15:8>(v7115)
  t579 = extract<63:56>(v7345)
  t580 = extract<55:48>(v7345)
  t581 = extract<47:40>(v7345)
  t582 = extract<39:32>(v7345)
  t583 = extract<31:24>(v7345)
  t584 = extract<23:16>(v7345)
  t585 = extract<15:8>(v7345)
  t586 = extract<63:56>(v7376)
  t587 = extract<55:48>(v7376)
  t588 = extract<47:40>(v7376)
  t589 = extract<39:32>(v7376)
  t590 = extract<31:24>(v7376)
  t591 = extract<23:16>(v7376)
  t592 = extract<15:8>(v7376)
  t593 = extract<63:56>(v7407)
  t594 = extract<55:48>(v7407)
  t595 = extract<47:40>(v7407)
  t596 = extract<39:32>(v7407)
  t597 = extract<31:24>(v7407)
  t598 = extract<23:16>(v7407)
  t599 = extract<15:8>(v7407)
  t600 = (((v6520 == 0) ? 0x1 : 0x0) & (((v3412 == 1) ? 0x1 : 0x0) & v3345))
  t601 = zext<?>(v7472)
  t602 = extract<63:56>(v7610)
  t603 = extract<55:48>(v7610)
  t604 = extract<47:40>(v7610)
  t605 = extract<39:32>(v7610)
  t606 = extract<31:24>(v7610)
  t607 = extract<23:16>(v7610)
  t608 = extract<15:8>(v7610)
  t609 = extract<63:56>(v7722)
  t610 = extract<55:48>(v7722)
  t611 = extract<47:40>(v7722)
  t612 = extract<39:32>(v7722)
  t613 = extract<31:24>(v7722)
  t614 = extract<23:16>(v7722)
  t615 = extract<15:8>(v7722)
  t616 = extract<63:56>(v7753)
  t617 = extract<55:48>(v7753)
  t618 = extract<47:40>(v7753)
  t619 = extract<39:32>(v7753)
  t620 = extract<31:24>(v7753)
  t621 = extract<23:16>(v7753)
  t622 = extract<15:8>(v7753)
  t623 = extract<63:56>(v8018)
  t624 = extract<55:48>(v8018)
  t625 = extract<47:40>(v8018)
  t626 = extract<39:32>(v8018)
  t627 = extract<31:24>(v8018)
  t628 = extract<23:16>(v8018)
  t629 = extract<15:8>(v8018)
  t630 = extract<63:56>(v7994)
  t631 = extract<55:48>(v7994)
  t632 = extract<47:40>(v7994)
  t633 = extract<39:32>(v7994)
  t634 = extract<31:24>(v7994)
  t635 = extract<23:16>(v7994)
  t636 = extract<15:8>(v7994)
  t637 = extract<63:56>(v8002)
  t638 = extract<55:48>(v8002)
  t639 = extract<47:40>(v8002)
  t640 = extract<39:32>(v8002)
  t641 = extract<31:24>(v8002)
  t642 = extract<23:16>(v8002)
  t643 = extract<15:8>(v8002)
  t644 = extract<63:56>(v8034)
  t645 = extract<55:48>(v8034)
  t646 = extract<47:40>(v8034)
  t647 = extract<39:32>(v8034)
  t648 = extract<31:24>(v8034)
  t649 = extract<23:16>(v8034)
  t650 = extract<15:8>(v8034)
  t651 = extract<63:56>(v8032)
  t652 = extract<55:48>(v8032)
  t653 = extract<47:40>(v8032)
  t654 = extract<39:32>(v8032)
  t655 = extract<31:24>(v8032)
  t656 = extract<23:16>(v8032)
  t657 = extract<15:8>(v8032)
  t658 = (v8298 - 0x40)
  t659 = (v8298 - 0x320)
  t660 = extract<63:56>(v8237)
  t661 = extract<55:48>(v8237)
  t662 = extract<47:40>(v8237)
  t663 = extract<39:32>(v8237)
  t664 = extract<31:24>(v8237)
  t665 = extract<23:16>(v8237)
  t666 = extract<15:8>(v8237)
  t667 = extract<63:56>(v8298)
  t668 = extract<55:48>(v8298)
  t669 = extract<47:40>(v8298)
  t670 = extract<39:32>(v8298)
  t671 = extract<31:24>(v8298)
  t672 = extract<23:16>(v8298)
  t673 = extract<15:8>(v8298)
  t674 = extract<63:56>(v8235)
  t675 = extract<55:48>(v8235)
  t676 = extract<47:40>(v8235)
  t677 = extract<39:32>(v8235)
  t678 = extract<31:24>(v8235)
  t679 = extract<23:16>(v8235)
  t680 = extract<15:8>(v8235)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425e8960: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417a4e65: mov rbp, rsp
    rbp = v2770;

    // 0x1417a4e6f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1417a4e77: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1417a4f00: imul rcx, rdx
    rcx = v2836;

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

    // 0x1417a541a: imul r9, r12
    r9 = v4383;

    // 0x1417a5428: sub rsi, r9
    rsi = t79;

    // 0x1417a5435: add rax, rsi
    rax = t80;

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

    // 0x1417a5507: imul rcx, r12
    rcx = v4779;

    // 0x1417a551f: add rdi, rdx
    rdi = v4737;

    // 0x1417a5522: add rdi, rcx
    rdi = v4804;

    // 0x1417a5536: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3585;

    // 0x1417a553d: mov r8, rsi
    r8 = v4859;

    // 0x1417a5540: xor r8, rax
    r8 = t81;

    // 0x1417a5543: imul r8, rax
    r8 = t82;

    // 0x1417a5547: mov rcx, r8
    rcx = v4870;

    // 0x1417a554a: shr rcx, 0x3c
    rcx = t83;

    // 0x1417a554e: mov rdi, r8
    rdi = v4870;

    // 0x1417a5551: shr rdi, 0x20
    rdi = t84;

    // 0x1417a5555: shr rdi, cl
    rdi = t85;

    // 0x1417a5562: mov r10, rsi
    r10 = v4859;

    // 0x1417a5565: mov rdx, rsi
    rdx = v4859;

    // 0x1417a5568: xor r10, r9
    r10 = t86;

    // 0x1417a556b: imul r10, r9
    r10 = t87;

    // 0x1417a556f: mov rcx, r10
    rcx = v4912;

    // 0x1417a5572: shr rcx, 0x3c
    rcx = t88;

    // 0x1417a5576: mov rsi, r10
    rsi = v4912;

    // 0x1417a5579: shr rsi, 0x20
    rsi = t89;

    // 0x1417a557d: shr rsi, cl
    rsi = t90;

    // 0x1417a5580: xor rdi, r8
    rdi = t91;

    // 0x1417a5583: imul rdi, rax
    rdi = t92;

    // 0x1417a5587: xor rsi, r10
    rsi = t93;

    // 0x1417a558a: imul rsi, r9
    rsi = t94;

    // 0x1417a558e: xor rdi, rsi
    rdi = t95;

    // 0x1417a559b: add rax, rdi
    rax = t96;

    // 0x1417a55a8: mov r8, rdx
    r8 = v4903;

    // 0x1417a55ab: xor r8, rdi
    r8 = t97;

    // 0x1417a55ae: imul r8, rdi
    r8 = t98;

    // 0x1417a55b2: mov rcx, r8
    rcx = v4991;

    // 0x1417a55b5: shr rcx, 0x3c
    rcx = t99;

    // 0x1417a55b9: mov r9, r8
    r9 = v4991;

    // 0x1417a55bc: shr r9, 0x20
    r9 = t100;

    // 0x1417a55c0: shr r9, cl
    r9 = t101;

    // 0x1417a55c3: xor r9, r8
    r9 = t102;

    // 0x1417a55c6: imul r9, rdi
    r9 = t103;

    // 0x1417a55ca: xor r9, rsi
    r9 = t104;

    // 0x1417a55d7: xor r8, r9
    r8 = t105;

    // 0x1417a55e4: mov r9, rdx
    r9 = v4903;

    // 0x1417a55e7: xor r9, rdi
    r9 = t106;

    // 0x1417a55ea: imul r9, rdi
    r9 = t107;

    // 0x1417a55ee: mov rcx, r9
    rcx = v5058;

    // 0x1417a55f1: shr rcx, 0x3c
    rcx = t108;

    // 0x1417a55f5: mov r10, r9
    r10 = v5058;

    // 0x1417a55f8: shr r10, 0x20
    r10 = t109;

    // 0x1417a55fc: shr r10, cl
    r10 = t110;

    // 0x1417a55ff: xor r10, r9
    r10 = t111;

    // 0x1417a5602: imul r10, rdi
    r10 = t112;

    // 0x1417a5606: xor r10, rsi
    r10 = t113;

    // 0x1417a5613: xor rcx, r10
    rcx = t114;

    // 0x1417a5618: or rcx, r8
    rcx = t115;

    // 0x1417a561b: sete dil
    rdi = t116;

    // 0x1417a5629: mov r9, rdx
    r9 = v4903;

    // 0x1417a562c: xor r9, r8
    r9 = t117;

    // 0x1417a562f: imul r9, r8
    r9 = t118;

    // 0x1417a5633: mov rcx, r9
    rcx = v5141;

    // 0x1417a5636: shr rcx, 0x3c
    rcx = t119;

    // 0x1417a563a: mov r10, r9
    r10 = v5141;

    // 0x1417a563d: shr r10, 0x20
    r10 = t120;

    // 0x1417a5641: shr r10, cl
    r10 = t121;

    // 0x1417a5644: xor r10, r9
    r10 = t122;

    // 0x1417a5647: imul r10, r8
    r10 = t123;

    // 0x1417a564b: xor r10, rsi
    r10 = t124;

    // 0x1417a565e: sete r11b
    r11 = t125;

    // 0x1417a566c: mov r9, r13
    r9 = v4310;

    // 0x1417a566f: mov r10, r13
    r10 = v4310;

    // 0x1417a5679: mov rcx, r10
    rcx = v5220;

    // 0x1417a5680: mov rsi, r10
    rsi = v5220;

    // 0x1417a568a: and r11d, edi
    r11 = t126;

    // 0x1417a568d: imul r11, rax
    r11 = t127;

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
    r8 = t128;

    // 0x1417a5790: add r8, 0x45cd3
    r8 = t129;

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
    rax = t130;

    // 0x1417a57f0: add r11, r8
    r11 = t131;

    // 0x1417a57f3: sub rdi, r11
    rdi = t132;

    // 0x1417a5800: mov r10, qword ptr [rbp - 0x80]
    r10 = v3533;

    // 0x1417a5804: mov rsi, r10
    rsi = v5722;

    // 0x1417a5807: xor rsi, rax
    rsi = t133;

    // 0x1417a580a: imul rsi, rax
    rsi = t134;

    // 0x1417a580e: mov rcx, rsi
    rcx = v5733;

    // 0x1417a5811: shr rcx, 0x3c
    rcx = t135;

    // 0x1417a5815: mov rdx, rsi
    rdx = v5733;

    // 0x1417a5818: shr rdx, 0x20
    rdx = t136;

    // 0x1417a581c: shr rdx, cl
    rdx = t137;

    // 0x1417a5829: add r14, rdi
    r14 = t138;

    // 0x1417a582c: xor rdx, rsi
    rdx = t139;

    // 0x1417a582f: imul rdx, rax
    rdx = t140;

    // 0x1417a583d: mov rdi, r10
    rdi = v5722;

    // 0x1417a5840: xor rdi, rsi
    rdi = t141;

    // 0x1417a5843: imul rdi, rsi
    rdi = t142;

    // 0x1417a5847: mov rcx, rdi
    rcx = v5794;

    // 0x1417a584a: shr rcx, 0x3c
    rcx = t143;

    // 0x1417a584e: mov rax, rdi
    rax = v5794;

    // 0x1417a5851: shr rax, 0x20
    rax = t144;

    // 0x1417a5855: shr rax, cl
    rax = t145;

    // 0x1417a5858: xor rax, rdi
    rax = t146;

    // 0x1417a585b: imul rax, rsi
    rax = t147;

    // 0x1417a585f: xor rax, rdx
    rax = t148;

    // 0x1417a586c: mov rdi, r10
    rdi = v5722;

    // 0x1417a586f: mov r9, r10
    r9 = v5722;

    // 0x1417a5872: xor rdi, rsi
    rdi = t149;

    // 0x1417a5875: imul rdi, rsi
    rdi = t150;

    // 0x1417a5879: mov rcx, rdi
    rcx = v5854;

    // 0x1417a587c: shr rcx, 0x3c
    rcx = t151;

    // 0x1417a5880: mov r10, rdi
    r10 = v5854;

    // 0x1417a5883: shr r10, 0x20
    r10 = t152;

    // 0x1417a5887: shr r10, cl
    r10 = t153;

    // 0x1417a5894: xor rcx, rax
    rcx = t154;

    // 0x1417a5897: xor r10, rdi
    r10 = t155;

    // 0x1417a589a: imul r10, rsi
    r10 = t156;

    // 0x1417a589e: xor r10, rdx
    r10 = t157;

    // 0x1417a58ab: xor rax, r10
    rax = t158;

    // 0x1417a58bc: mov r10, r12
    r10 = v4454;

    // 0x1417a58c2: add r11, r14
    r11 = v5704;

    // 0x1417a58cf: sub r14, r11
    r14 = t159;

    // 0x1417a58dc: imul r14, rsi
    r14 = v5955;

    // 0x1417a58e0: or rax, rcx
    rax = t160;

    // 0x1417a58e3: sete bl
    rbx = t161;

    // 0x1417a58f0: mov rsi, r9
    rsi = v5845;

    // 0x1417a58f3: xor rsi, rax
    rsi = t162;

    // 0x1417a58f6: imul rsi, rax
    rsi = t163;

    // 0x1417a58fa: mov rcx, rsi
    rcx = v6000;

    // 0x1417a58fd: shr rcx, 0x3c
    rcx = t164;

    // 0x1417a5901: mov rdi, rsi
    rdi = v6000;

    // 0x1417a5904: shr rdi, 0x20
    rdi = t165;

    // 0x1417a5908: shr rdi, cl
    rdi = t166;

    // 0x1417a590b: and bl, r10b
    rbx = t167;

    // 0x1417a590e: xor rdi, rsi
    rdi = t168;

    // 0x1417a5911: imul rdi, rax
    rdi = t169;

    // 0x1417a5915: xor rdi, rdx
    rdi = t170;

    // 0x1417a5927: sete cl
    rcx = t171;

    // 0x1417a592a: mov rdi, rcx
    rdi = v6071;

    // 0x1417a5937: mov rsi, r9
    rsi = v5845;

    // 0x1417a593a: xor rsi, rax
    rsi = t172;

    // 0x1417a593d: imul rsi, rax
    rsi = t173;

    // 0x1417a5941: mov rcx, rsi
    rcx = v6086;

    // 0x1417a5944: shr rcx, 0x3c
    rcx = t174;

    // 0x1417a5948: mov r9, rsi
    r9 = v6086;

    // 0x1417a594b: shr r9, 0x20
    r9 = t175;

    // 0x1417a594f: shr r9, cl
    r9 = t176;

    // 0x1417a5952: movzx ecx, bl
    rcx = t177;

    // 0x1417a5955: and edi, ecx
    rdi = t178;

    // 0x1417a595b: xor r9, rsi
    r9 = t179;

    // 0x1417a595e: imul r9, rax
    r9 = t180;

    // 0x1417a5962: xor r9, rdx
    r9 = t181;

    // 0x1417a596c: mov rax, r9
    rax = v6149;

    // 0x1417a596f: sub rax, r11
    rax = t182;

    // 0x1417a5972: sub rax, r14
    rax = t183;

    // 0x1417a597f: add rdx, rax
    rdx = t184;

    // 0x1417a5982: imul rdx, rdi
    rdx = t185;

    // 0x1417a5986: lea rax, [r14 + rdx]
    rax = t186;

    // 0x1417a5991: add rax, r11
    rax = t187;

    // 0x1417a599e: sub r9, rax
    r9 = t188;

    // 0x1417a59ab: mov r15, qword ptr [rbp - 0x118]
    r15 = v3116;

    // 0x1417a59b2: mov rdi, r15
    rdi = v6232;

    // 0x1417a59b5: xor rdi, r10
    rdi = t189;

    // 0x1417a59b8: imul rdi, r10
    rdi = t190;

    // 0x1417a59bc: mov rcx, rdi
    rcx = v6243;

    // 0x1417a59bf: shr rcx, 0x3c
    rcx = t191;

    // 0x1417a59c3: mov rbx, rdi
    rbx = v6243;

    // 0x1417a59c6: shr rbx, 0x20
    rbx = t192;

    // 0x1417a59ca: shr rbx, cl
    rbx = t193;

    // 0x1417a59cd: xor rbx, rdi
    rbx = t194;

    // 0x1417a59da: mov rdi, r15
    rdi = v6232;

    // 0x1417a59dd: xor rdi, rax
    rdi = t195;

    // 0x1417a59e0: imul rdi, rax
    rdi = t196;

    // 0x1417a59e4: mov rcx, rdi
    rcx = v6290;

    // 0x1417a59e7: shr rcx, 0x3c
    rcx = t197;

    // 0x1417a59eb: mov r13, rdi
    r13 = v6290;

    // 0x1417a59ee: shr r13, 0x20
    r13 = t198;

    // 0x1417a59f2: shr r13, cl
    r13 = t199;

    // 0x1417a59f5: imul rbx, r10
    rbx = t200;

    // 0x1417a59f9: xor r13, rdi
    r13 = t201;

    // 0x1417a59fc: imul r13, rax
    r13 = t202;

    // 0x1417a5a00: xor rbx, r13
    rbx = t203;

    // 0x1417a5a0d: mov rdi, r15
    rdi = v6232;

    // 0x1417a5a10: xor rdi, rax
    rdi = t204;

    // 0x1417a5a13: imul rdi, rax
    rdi = t205;

    // 0x1417a5a17: mov rcx, rdi
    rcx = v6352;

    // 0x1417a5a1a: shr rcx, 0x3c
    rcx = t206;

    // 0x1417a5a1e: mov r10, rdi
    r10 = v6352;

    // 0x1417a5a21: shr r10, 0x20
    r10 = t207;

    // 0x1417a5a25: shr r10, cl
    r10 = t208;

    // 0x1417a5a32: xor rcx, rbx
    rcx = t209;

    // 0x1417a5a35: xor r10, rdi
    r10 = t210;

    // 0x1417a5a38: imul r10, rax
    r10 = t211;

    // 0x1417a5a3c: xor r10, r13
    r10 = t212;

    // 0x1417a5a49: xor rax, r10
    rax = t213;

    // 0x1417a5a4c: or rax, rcx
    rax = t214;

    // 0x1417a5a59: mov r10, r15
    r10 = v6232;

    // 0x1417a5a5c: xor r10, rdi
    r10 = t215;

    // 0x1417a5a5f: imul r10, rdi
    r10 = t216;

    // 0x1417a5a63: mov rcx, r10
    rcx = v6435;

    // 0x1417a5a66: shr rcx, 0x3c
    rcx = t217;

    // 0x1417a5a6a: mov rbx, r10
    rbx = v6435;

    // 0x1417a5a6d: shr rbx, 0x20
    rbx = t218;

    // 0x1417a5a71: shr rbx, cl
    rbx = t219;

    // 0x1417a5a74: xor rbx, r10
    rbx = t220;

    // 0x1417a5a77: imul rbx, rdi
    rbx = t221;

    // 0x1417a5a7b: xor rbx, r13
    rbx = t222;

    // 0x1417a5a88: xor rcx, rbx
    rcx = t223;

    // 0x1417a5a8b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3989;

    // 0x1417a5a9d: or rcx, rax
    rcx = t224;

    // 0x1417a5aa0: setne bl
    rbx = t225;

    // 0x1417a5ab0: mov r10, r15
    r10 = v6232;

    // 0x1417a5ab3: xor r10, rax
    r10 = t226;

    // 0x1417a5ab6: imul r10, rax
    r10 = t227;

    // 0x1417a5aba: mov rcx, r10
    rcx = v6542;

    // 0x1417a5abd: shr rcx, 0x3c
    rcx = t228;

    // 0x1417a5ac1: mov r12, r10
    r12 = v6542;

    // 0x1417a5ac4: shr r12, 0x20
    r12 = t229;

    // 0x1417a5ac8: shr r12, cl
    r12 = t230;

    // 0x1417a5acb: xor r12, r10
    r12 = t231;

    // 0x1417a5ace: imul r12, rax
    r12 = t232;

    // 0x1417a5ad2: xor r12, qword ptr [rbp - 0x18]
    r12 = t233;

    // 0x1417a5add: mov rax, r12
    rax = v6582;

    // 0x1417a5ae0: sub rax, r11
    rax = t234;

    // 0x1417a5ae3: sub rax, r14
    rax = t235;

    // 0x1417a5ae6: sub rax, rdx
    rax = t236;

    // 0x1417a5ae9: sub rax, r9
    rax = v6618;

    // 0x1417a5af6: add rdx, rax
    rdx = t237;

    // 0x1417a5af9: add r8, qword ptr [rbp - 0x28]
    r8 = t238;

    // 0x1417a5afd: add r8, qword ptr [rbp - 0xc8]
    r8 = v6644;

    // 0x1417a5b04: add r8, qword ptr [rbp - 0xc0]
    r8 = t239;

    // 0x1417a5b0b: add r8, r9
    r8 = v6660;

    // 0x1417a5b18: add rax, r8
    rax = t240;

    // 0x1417a5b1b: mov r13, qword ptr [rbp - 0x58]
    r13 = v3955;

    // 0x1417a5b1f: and r13d, ebx
    r13 = t241;

    // 0x1417a5b29: mov rsi, r13
    rsi = v6696;

    // 0x1417a5b2c: add rax, rdx
    rax = v6678;

    // 0x1417a5b3d: mov rcx, r15
    rcx = v6232;

    // 0x1417a5b40: mov r10, r15
    r10 = v6232;

    // 0x1417a5b43: and r10, rax
    r10 = t242;

    // 0x1417a5b54: imul r9, qword ptr [rbp - 0x98]
    r9 = t243;

    // 0x1417a5b5c: lea rdx, [r9 + rcx]
    rdx = t244;

    // 0x1417a5b60: and rdx, rax
    rdx = t245;

    // 0x1417a5b63: mov r8, rcx
    r8 = v6730;

    // 0x1417a5b66: mov r11, rcx
    r11 = v6730;

    // 0x1417a5b69: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3507;

    // 0x1417a5b70: sub r8, rcx
    r8 = t246;

    // 0x1417a5b7f: or rax, qword ptr [rbp - 0x10]
    rax = v6120;

    // 0x1417a5b83: imul r8, rax
    r8 = t247;

    // 0x1417a5b87: mov r14, rax
    r14 = v6790;

    // 0x1417a5b8e: shr r11, 0x26
    r11 = t248;

    // 0x1417a5b92: shr r9, 0x26
    r9 = t249;

    // 0x1417a5b99: adc r9d, r11d
    r9 = t250;

    // 0x1417a5b9c: mov rax, qword ptr [rbp - 0x108]
    rax = v4460;

    // 0x1417a5ba3: mov r10, qword ptr [rbp - 0x100]
    r10 = v4567;

    // 0x1417a5baa: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4838;

    // 0x1417a5bb5: shl r9, 0x26
    r9 = t251;

    // 0x1417a5bb9: add r8, rcx
    r8 = t252;

    // 0x1417a5bbc: sub rdx, r8
    rdx = t253;

    // 0x1417a5bbf: add rdx, r9
    rdx = t254;

    // 0x1417a5bd4: sub r9, r8
    r9 = t255;

    // 0x1417a5bd7: sub r9, rdx
    r9 = v6906;

    // 0x1417a5be4: add r10, r9
    r10 = t256;

    // 0x1417a5be7: add rdx, r8
    rdx = v6869;

    // 0x1417a5bee: add rdx, r10
    rdx = v6932;

    // 0x1417a5bf1: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3440;

    // 0x1417a5bf8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3533;

    // 0x1417a5bfc: sub rbx, rcx
    rbx = t257;

    // 0x1417a5bff: mov r8, r14
    r8 = v6801;

    // 0x1417a5c02: imul r8, rbx
    r8 = t258;

    // 0x1417a5c14: mov r12, qword ptr [rbp - 0x128]
    r12 = v3466;

    // 0x1417a5c1b: imul r9, r12
    r9 = t259;

    // 0x1417a5c1f: sub r9, rcx
    r9 = t260;

    // 0x1417a5c22: lea r10, [r8 + rcx]
    r10 = t261;

    // 0x1417a5c26: sub r9, r8
    r9 = t262;

    // 0x1417a5c29: sub rbx, r8
    rbx = t263;

    // 0x1417a5c37: add r10, r9
    r10 = v6988;

    // 0x1417a5c3a: sub rbx, r9
    rbx = v6998;

    // 0x1417a5c41: add rbx, r10
    rbx = v7021;

    // 0x1417a5c44: mov r13, rbx
    r13 = v7041;

    // 0x1417a5c47: mov cl, byte ptr [rbp - 1]
    rcx = t264;

    // 0x1417a5c4a: mov bl, byte ptr [rbp - 0x20]
    rbx = t265;

    // 0x1417a5c4d: or cl, bl
    rcx = t266;

    // 0x1417a5c57: mov r9, r8
    r9 = v7064;

    // 0x1417a5c5a: or r9, rsi
    r9 = v7071;

    // 0x1417a5c61: imul r9, qword ptr [rbp - 0x150]
    r9 = v3006;

    // 0x1417a5c69: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2965;

    // 0x1417a5c7d: add r10, r9
    r10 = t267;

    // 0x1417a5c80: mov r11, r10
    r11 = v7107;

    // 0x1417a5c83: mov rax, qword ptr [rbp - 0xe0]
    rax = v5492;

    // 0x1417a5c91: mov r9, rsi
    r9 = v6707;

    // 0x1417a5c94: or r9, rdi
    r9 = v6502;

    // 0x1417a5c97: imul r14, r12
    r14 = t268;

    // 0x1417a5c9f: add r14, r12
    r14 = v6974;

    // 0x1417a5ca2: mov r10b, byte ptr [rbp - 2]
    r10 = t269;

    // 0x1417a5ca6: or bl, r10b
    rbx = t265;

    // 0x1417a5cb0: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2673;

    // 0x1417a5cb7: mov rax, qword ptr [rbp - 0x18]
    rax = v6709;

    // 0x1417a5cd1: mov r14, rdi
    r14 = v7167;

    // 0x1417a5cd4: setne dl
    rdx = t270;

    // 0x1417a5cd7: or dl, r10b
    rdx = t270;

    // 0x1417a5cda: and dl, bl
    rdx = t271;

    // 0x1417a5cdc: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5963;

    // 0x1417a5ced: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6120;

    // 0x1417a5cf1: or rdx, rdi
    rdx = t272;

    // 0x1417a5cfe: mov r11, qword ptr [rbp - 0x130]
    r11 = v3481;

    // 0x1417a5d09: mov rax, qword ptr [rbp - 0x40]
    rax = v4737;

    // 0x1417a5d0d: sub r11, rax
    r11 = v7268;

    // 0x1417a5d14: sub r10, rax
    r10 = v7270;

    // 0x1417a5d17: sub r10, r11
    r10 = v7288;

    // 0x1417a5d1e: add r10, r11
    r10 = v7284;

    // 0x1417a5d21: add r10, rax
    r10 = v7274;

    // 0x1417a5d2b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3494;

    // 0x1417a5d32: imul r15, rdx
    r15 = t273;

    // 0x1417a5d3a: add r15, rdx
    r15 = v7335;

    // 0x1417a5d4e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3507;

    // 0x1417a5d55: imul rdx, rsi
    rdx = t274;

    // 0x1417a5d5d: add rdx, rsi
    rdx = v7366;

    // 0x1417a5d71: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3520;

    // 0x1417a5d78: imul rdx, rsi
    rdx = t275;

    // 0x1417a5d80: add rdx, rsi
    rdx = v7397;

    // 0x1417a5d8d: mov r11, qword ptr [rbp - 0x140]
    r11 = v3572;

    // 0x1417a5d94: sub r11, rsi
    r11 = v7419;

    // 0x1417a5d9c: mov r10, qword ptr [rbp - 0x148]
    r10 = v3559;

    // 0x1417a5da3: sbb r10, r9
    r10 = v7431;

    // 0x1417a5dad: mov edx, dword ptr [rbp - 0x68]
    rdx = t276;

    // 0x1417a5db0: and dl, byte ptr [rbp - 0x6c]
    rdx = t277;

    // 0x1417a5db3: mov eax, dword ptr [rbp - 0x64]
    rax = t278;

    // 0x1417a5db6: and al, dl
    rax = t279;

    // 0x1417a5db8: movzx edx, al
    rdx = t280;

    // 0x1417a5dbe: or rdx, r8
    rdx = v7064;

    // 0x1417a5dc9: add rdx, rsi
    rdx = v7417;

    // 0x1417a5de7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3585;

    // 0x1417a5dee: imul rdx, rsi
    rdx = t281;

    // 0x1417a5df2: sub rsi, r12
    rsi = t282;

    // 0x1417a5df5: imul rsi, qword ptr [rbp - 0x48]
    rsi = t283;

    // 0x1417a5dfa: add rsi, r12
    rsi = t284;

    // 0x1417a5dfd: mov rax, qword ptr [rbp - 0x158]
    rax = v3546;

    // 0x1417a5e04: sub rax, rsi
    rax = t285;

    // 0x1417a5e07: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6502;

    // 0x1417a5e12: sub rdx, rsi
    rdx = t286;

    // 0x1417a5e15: sub rdx, rax
    rdx = v7580;

    // 0x1417a5e18: add rax, rsi
    rax = v7556;

    // 0x1417a5e1b: mov r11, qword ptr [rbp - 0x58]
    r11 = v6707;

    // 0x1417a5e23: add rax, rdx
    rax = v7596;

    // 0x1417a5e3b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3427;

    // 0x1417a5e52: add rdx, qword ptr [rbp - 0xd8]
    rdx = t287;

    // 0x1417a5e59: add rsi, qword ptr [rbp - 0xb8]
    rsi = t288;

    // 0x1417a5e60: mov r8, rdi
    r8 = v7257;

    // 0x1417a5e63: imul rdx, rdi
    rdx = t289;

    // 0x1417a5e67: sub rsi, rdx
    rsi = t290;

    // 0x1417a5e6a: mov rdi, rsi
    rdi = v7680;

    // 0x1417a5e77: add rsi, rdi
    rsi = t291;

    // 0x1417a5e7a: add rdx, rax
    rdx = t292;

    // 0x1417a5e87: add rax, rdx
    rax = t293;

    // 0x1417a5e8e: add rax, rsi
    rax = v7710;

    // 0x1417a5ea2: mov r10, qword ptr [rbp - 0x60]
    r10 = v3067;

    // 0x1417a5ea9: add rax, qword ptr [rbp - 0x28]
    rax = t294;

    // 0x1417a5ebe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5540;

    // 0x1417a5ec2: imul rax, rcx
    rax = v7772;

    // 0x1417a5ed0: imul rcx, rdx
    rcx = v7780;

    // 0x1417a5ee6: sub rcx, rdx
    rcx = v7782;

    // 0x1417a5ef6: imul rsi, rbx
    rsi = v7810;

    // 0x1417a5f0a: imul rdi, r8
    rdi = t295;

    // 0x1417a5f0e: sub rcx, rdi
    rcx = t296;

    // 0x1417a5f1b: add r8, rcx
    r8 = t297;

    // 0x1417a5f22: sub rcx, r8
    rcx = v7844;

    // 0x1417a5f2f: add r9, rcx
    r9 = t298;

    // 0x1417a5f39: add rax, rdx
    rax = v7888;

    // 0x1417a5f3f: add rax, rdi
    rax = t299;

    // 0x1417a5f42: add rax, r8
    rax = v7912;

    // 0x1417a5f45: add rax, r9
    rax = v7920;

    // 0x1417a5f52: add rdx, rax
    rdx = t300;

    // 0x1417a5f55: add rdx, qword ptr [rbp - 0x18]
    rdx = t301;

    // 0x1417a5f59: mov r12, r14
    r12 = v7226;

    // 0x1417a5f63: pop rbp
    rbp = v2057;

    // 0x1403d8e5c: mov rsp, r12
    rsp = v7954;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6944;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7049;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7143;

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
    r9 = v7115;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7316;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7345;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7376;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7407;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7610;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fd80: mov rbx, r8
    rbx = v7988;

    // 0x14008fd83: mov rdi, rcx
    rdi = v7982;

    // 0x14008fd90: imul r8, rax
    r8 = t302;

    // 0x14008fd94: mov r15, r8
    r15 = v8241;

    // 0x14008fd97: shr r15, 0x20
    r15 = t303;

    // 0x14008fd9b: mov rcx, r8
    rcx = v8241;

    // 0x14008fd9e: shr rcx, 0x3c
    rcx = t304;

    // 0x14008fda2: shr r15, cl
    r15 = t305;

    // 0x14008fda5: mov rsi, rdx
    rsi = v8038;

    // 0x14008fda8: xor r15, r8
    r15 = t306;

    // 0x14008fdab: imul r15, rax
    r15 = t307;

    // 0x14008fdaf: xor r15, rbx
    r15 = t308;

    // 0x14008fdbc: imul rax, r15
    rax = t309;

    // 0x14008fdca: xor r8, rax
    r8 = t310;

    // 0x14008fdcd: xor r12d, r12d
    r12 = 0x0;

    // 0x14008fdd0: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x14008fdd5: mov rcx, r14
    rcx = v8312;

    // 0x14027c200: mov rax, rcx
    rax = v8314;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t311;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t312;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t320;
    *(uint8_t*)0x7fff001fee76 = t321;
    *(uint8_t*)0x7fff001fee75 = t322;
    *(uint8_t*)0x7fff001fee74 = t323;
    *(uint8_t*)0x7fff001fee73 = t324;
    *(uint8_t*)0x7fff001fee72 = t325;
    *(uint8_t*)0x7fff001fee71 = t326;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t327;
    *(uint8_t*)0x7fff001fee96 = t328;
    *(uint8_t*)0x7fff001fee95 = t329;
    *(uint8_t*)0x7fff001fee94 = t330;
    *(uint8_t*)0x7fff001fee93 = t331;
    *(uint8_t*)0x7fff001fee92 = t332;
    *(uint8_t*)0x7fff001fee91 = t333;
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
    *(uint8_t*)0x7fff001feecf = t334;
    *(uint8_t*)0x7fff001feece = t335;
    *(uint8_t*)0x7fff001feecd = t336;
    *(uint8_t*)0x7fff001feecc = t337;
    *(uint8_t*)0x7fff001feecb = t338;
    *(uint8_t*)0x7fff001feeca = t339;
    *(uint8_t*)0x7fff001feec9 = t340;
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
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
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
    *(uint8_t*)0x7fff001fef2f = t348;
    *(uint8_t*)0x7fff001fef2e = t349;
    *(uint8_t*)0x7fff001fef2d = t350;
    *(uint8_t*)0x7fff001fef2c = t351;
    *(uint8_t*)0x7fff001fef2b = t352;
    *(uint8_t*)0x7fff001fef2a = t353;
    *(uint8_t*)0x7fff001fef29 = t354;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t355;
    *(uint8_t*)0x7fff001fef3e = t356;
    *(uint8_t*)0x7fff001fef3d = t357;
    *(uint8_t*)0x7fff001fef3c = t358;
    *(uint8_t*)0x7fff001fef3b = t359;
    *(uint8_t*)0x7fff001fef3a = t360;
    *(uint8_t*)0x7fff001fef39 = t361;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t362;
    *(uint8_t*)0x7fff001fef46 = t363;
    *(uint8_t*)0x7fff001fef45 = t364;
    *(uint8_t*)0x7fff001fef44 = t365;
    *(uint8_t*)0x7fff001fef43 = t366;
    *(uint8_t*)0x7fff001fef42 = t367;
    *(uint8_t*)0x7fff001fef41 = t368;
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
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t376;
    *(uint8_t*)0x7fff001fef96 = t377;
    *(uint8_t*)0x7fff001fef95 = t378;
    *(uint8_t*)0x7fff001fef94 = t379;
    *(uint8_t*)0x7fff001fef93 = t380;
    *(uint8_t*)0x7fff001fef92 = t381;
    *(uint8_t*)0x7fff001fef91 = t382;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t383;
    *(uint8_t*)0x7fff001fef9e = t384;
    *(uint8_t*)0x7fff001fef9d = t385;
    *(uint8_t*)0x7fff001fef9c = t386;
    *(uint8_t*)0x7fff001fef9b = t387;
    *(uint8_t*)0x7fff001fef9a = t388;
    *(uint8_t*)0x7fff001fef99 = t389;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140423437: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425e8971: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425e8982: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417a4e64: push rbp
    *(uint8_t*)0x7fff001fee37 = t369;
    *(uint8_t*)0x7fff001fee36 = t370;
    *(uint8_t*)0x7fff001fee35 = t371;
    *(uint8_t*)0x7fff001fee34 = t372;
    *(uint8_t*)0x7fff001fee33 = t373;
    *(uint8_t*)0x7fff001fee32 = t374;
    *(uint8_t*)0x7fff001fee31 = t375;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417a4e96: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1417a4eb4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x155447fd1a05c4e1;

    // 0x1417a4ec7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x155447fd1a05c4e2;

    // 0x1417a4ecd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x1417a4edd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x476f893ba3138c28;

    // 0x1417a4ee4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2905;

    // 0x1417a4ef2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x476f893ba3138c27;

    // 0x1417a4ef8: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1417a4f17: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x77;
    *(uint8_t*)0x7fff001fed96 = 0x73;
    *(uint8_t*)0x7fff001fed95 = 0xbd;
    *(uint8_t*)0x7fff001fed94 = 0x39;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0x2a;
    *(uint8_t*)0x7fff001fed91 = 0x55;
    *(uint64_t*)0x7fff001fed90 = v2965;

    // 0x1417a4f2b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x1417a4f3a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t397;
    *(uint8_t*)0x7fff001fece6 = t398;
    *(uint8_t*)0x7fff001fece5 = t399;
    *(uint8_t*)0x7fff001fece4 = t400;
    *(uint8_t*)0x7fff001fece3 = t401;
    *(uint8_t*)0x7fff001fece2 = t402;
    *(uint8_t*)0x7fff001fece1 = t403;
    *(uint64_t*)0x7fff001fece0 = v3006;

    // 0x1417a4f4b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xedf4a04fef12b8d5;

    // 0x1417a4f4e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1417a4f5f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xedf4a04fef12b8d6;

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
    *(uint8_t*)0x7fff001fed1f = t404;
    *(uint8_t*)0x7fff001fed1e = t405;
    *(uint8_t*)0x7fff001fed1d = t406;
    *(uint8_t*)0x7fff001fed1c = t407;
    *(uint8_t*)0x7fff001fed1b = t408;
    *(uint8_t*)0x7fff001fed1a = t409;
    *(uint8_t*)0x7fff001fed19 = t410;
    *(uint64_t*)0x7fff001fed18 = v3116;

    // 0x1417a503d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t411;
    *(uint8_t*)0x7fff001fee1e = t412;
    *(uint8_t*)0x7fff001fee1d = t413;
    *(uint8_t*)0x7fff001fee1c = t414;
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint64_t*)0x7fff001fee18 = v3205;

    // 0x1417a5059: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t418;
    *(uint32_t*)0x7fff001fedc4 = t419;

    // 0x1417a5092: cmp r11, rcx
    *(bytes<0>*)<sym> = t420;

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
    *(uint8_t*)0x7fff001fed17 = t421;
    *(uint8_t*)0x7fff001fed16 = t422;
    *(uint8_t*)0x7fff001fed15 = t423;
    *(uint8_t*)0x7fff001fed14 = t424;
    *(uint8_t*)0x7fff001fed13 = t425;
    *(uint8_t*)0x7fff001fed12 = t426;
    *(uint8_t*)0x7fff001fed11 = t427;
    *(uint64_t*)0x7fff001fed10 = v3440;

    // 0x1417a50c1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3453;

    // 0x1417a50ca: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t428;
    *(uint8_t*)0x7fff001fed0e = t429;
    *(uint8_t*)0x7fff001fed0d = t430;
    *(uint8_t*)0x7fff001fed0c = t431;
    *(uint8_t*)0x7fff001fed0b = t432;
    *(uint8_t*)0x7fff001fed0a = t433;
    *(uint8_t*)0x7fff001fed09 = t434;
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
    *(uint8_t*)0x7fff001fed9f = t435;
    *(uint8_t*)0x7fff001fed9e = t436;
    *(uint8_t*)0x7fff001fed9d = t437;
    *(uint8_t*)0x7fff001fed9c = t438;
    *(uint8_t*)0x7fff001fed9b = t439;
    *(uint8_t*)0x7fff001fed9a = t440;
    *(uint8_t*)0x7fff001fed99 = t441;
    *(uint64_t*)0x7fff001fed98 = v3494;

    // 0x1417a50ff: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v3507;

    // 0x1417a510e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t449;
    *(uint8_t*)0x7fff001fecfe = t450;
    *(uint8_t*)0x7fff001fecfd = t451;
    *(uint8_t*)0x7fff001fecfc = t452;
    *(uint8_t*)0x7fff001fecfb = t453;
    *(uint8_t*)0x7fff001fecfa = t454;
    *(uint8_t*)0x7fff001fecf9 = t455;
    *(uint64_t*)0x7fff001fecf8 = v3520;

    // 0x1417a511d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t456;
    *(uint8_t*)0x7fff001fedb6 = t457;
    *(uint8_t*)0x7fff001fedb5 = t458;
    *(uint8_t*)0x7fff001fedb4 = t459;
    *(uint8_t*)0x7fff001fedb3 = t460;
    *(uint8_t*)0x7fff001fedb2 = t461;
    *(uint8_t*)0x7fff001fedb1 = t462;
    *(uint64_t*)0x7fff001fedb0 = v3533;

    // 0x1417a5129: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t463;
    *(uint8_t*)0x7fff001fecde = t464;
    *(uint8_t*)0x7fff001fecdd = t465;
    *(uint8_t*)0x7fff001fecdc = t466;
    *(uint8_t*)0x7fff001fecdb = t467;
    *(uint8_t*)0x7fff001fecda = t468;
    *(uint8_t*)0x7fff001fecd9 = t469;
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
    *(uint8_t*)0x7fff001fedaf = t470;
    *(uint8_t*)0x7fff001fedae = t471;
    *(uint8_t*)0x7fff001fedad = t472;
    *(uint8_t*)0x7fff001fedac = t473;
    *(uint8_t*)0x7fff001fedab = t474;
    *(uint8_t*)0x7fff001fedaa = t475;
    *(uint8_t*)0x7fff001feda9 = t476;
    *(uint64_t*)0x7fff001feda8 = v3585;

    // 0x1417a516b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3600;

    // 0x1417a5179: mov dword ptr [rbp - 0x68], r11d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t477;
    *(uint32_t*)0x7fff001fedc8 = t478;

    // 0x1417a519b: mov eax, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x1417a519d: and eax, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x1417a5255: mov dword ptr [rbx + rcx], r11d
    *(uint32_t*)0x7fff001fecb0 = 0xe3c57448;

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
    *(uint8_t*)0x7fff001feddf = t480;
    *(uint8_t*)0x7fff001fedde = t481;
    *(uint8_t*)0x7fff001feddd = t482;
    *(uint8_t*)0x7fff001feddc = t483;
    *(uint8_t*)0x7fff001feddb = t484;
    *(uint8_t*)0x7fff001fedda = t485;
    *(uint8_t*)0x7fff001fedd9 = t486;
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
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x8;
    *(uint8_t*)0x7fff001fed39 = 0xfd;
    *(uint64_t*)0x7fff001fed38 = v4838;

    // 0x1417a565b: cmp r10, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1417a568a: and r11d, edi
    *(bytes<0>*)<sym> = t488;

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
    *(uint8_t*)0x7fff001fede7 = 0x91;
    *(uint8_t*)0x7fff001fede6 = 0x36;
    *(uint8_t*)0x7fff001fede5 = 0x2;
    *(uint8_t*)0x7fff001fede4 = 0xeb;
    *(uint8_t*)0x7fff001fede3 = 0x23;
    *(uint8_t*)0x7fff001fede2 = 0xe;
    *(uint8_t*)0x7fff001fede1 = 0xd1;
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
    *(uint64_t*)0x7fff001fee00 = v5645;

    // 0x1417a57ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t489;
    *(uint8_t*)0x7fff001fee0e = t490;
    *(uint8_t*)0x7fff001fee0d = t491;
    *(uint8_t*)0x7fff001fee0c = t492;
    *(uint8_t*)0x7fff001fee0b = t493;
    *(uint8_t*)0x7fff001fee0a = t494;
    *(uint8_t*)0x7fff001fee09 = t495;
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
    *(bytes<0>*)<sym> = t496;

    // 0x1417a5952: movzx ecx, bl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x1417a5955: and edi, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x1417a5957: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v6120;

    // 0x1417a5965: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t507;
    *(uint8_t*)0x7fff001fed5e = t508;
    *(uint8_t*)0x7fff001fed5d = t509;
    *(uint8_t*)0x7fff001fed5c = t510;
    *(uint8_t*)0x7fff001fed5b = t511;
    *(uint8_t*)0x7fff001fed5a = t512;
    *(uint8_t*)0x7fff001fed59 = t513;
    *(uint64_t*)0x7fff001fed58 = v6149;

    // 0x1417a598a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t514;
    *(uint8_t*)0x7fff001fed76 = t515;
    *(uint8_t*)0x7fff001fed75 = t516;
    *(uint8_t*)0x7fff001fed74 = t517;
    *(uint8_t*)0x7fff001fed73 = t518;
    *(uint8_t*)0x7fff001fed72 = t519;
    *(uint8_t*)0x7fff001fed71 = t520;
    *(uint64_t*)0x7fff001fed70 = v6199;

    // 0x1417a5aa3: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t521;
    *(uint32_t*)0x7fff001fedcc = t522;

    // 0x1417a5ad6: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t523;
    *(uint8_t*)0x7fff001fed7e = t524;
    *(uint8_t*)0x7fff001fed7d = t525;
    *(uint8_t*)0x7fff001fed7c = t526;
    *(uint8_t*)0x7fff001fed7b = t527;
    *(uint8_t*)0x7fff001fed7a = t528;
    *(uint8_t*)0x7fff001fed79 = t529;
    *(uint64_t*)0x7fff001fed78 = v6582;

    // 0x1417a5b1f: and r13d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1417a5b2f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t531;
    *(uint8_t*)0x7fff001fee1e = t532;
    *(uint8_t*)0x7fff001fee1d = t533;
    *(uint8_t*)0x7fff001fee1c = t534;
    *(uint8_t*)0x7fff001fee1b = t535;
    *(uint8_t*)0x7fff001fee1a = t536;
    *(uint8_t*)0x7fff001fee19 = t537;
    *(uint64_t*)0x7fff001fee18 = v6709;

    // 0x1417a5b8a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t538;
    *(uint8_t*)0x7fff001fedee = t539;
    *(uint8_t*)0x7fff001feded = t540;
    *(uint8_t*)0x7fff001fedec = t541;
    *(uint8_t*)0x7fff001fedeb = t504;
    *(uint8_t*)0x7fff001fedea = t505;
    *(uint8_t*)0x7fff001fede9 = t506;
    *(uint64_t*)0x7fff001fede8 = v6790;

    // 0x1417a5b96: cmp rdx, r10
    *(bytes<0>*)<sym> = t542;

    // 0x1417a5b99: adc r9d, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x1417a5bb1: mov qword ptr [r10 + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v6849;

    // 0x1417a5c30: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6502;

    // 0x1417a5c5d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6707;

    // 0x1417a5cbb: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t544;
    *(uint8_t*)0x7fff001fee46 = t545;
    *(uint8_t*)0x7fff001fee45 = t546;
    *(uint8_t*)0x7fff001fee44 = t547;
    *(uint8_t*)0x7fff001fee43 = t548;
    *(uint8_t*)0x7fff001fee42 = t549;
    *(uint8_t*)0x7fff001fee41 = t550;
    *(uint64_t*)0x7fff001fee40 = v7169;

    // 0x1417a5cbe: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t551;
    *(uint8_t*)0x7fff001fee4e = t552;
    *(uint8_t*)0x7fff001fee4d = t553;
    *(uint8_t*)0x7fff001fee4c = t554;
    *(uint8_t*)0x7fff001fee4b = t555;
    *(uint8_t*)0x7fff001fee4a = t556;
    *(uint8_t*)0x7fff001fee49 = t557;
    *(uint64_t*)0x7fff001fee48 = v6944;

    // 0x1417a5cc2: mov qword ptr [rdi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t558;
    *(uint8_t*)0x7fff001fee76 = t559;
    *(uint8_t*)0x7fff001fee75 = t560;
    *(uint8_t*)0x7fff001fee74 = t561;
    *(uint8_t*)0x7fff001fee73 = t562;
    *(uint8_t*)0x7fff001fee72 = t563;
    *(uint8_t*)0x7fff001fee71 = t564;
    *(uint64_t*)0x7fff001fee70 = v7049;

    // 0x1417a5cc6: mov qword ptr [rdi + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t565;
    *(uint8_t*)0x7fff001fee96 = t566;
    *(uint8_t*)0x7fff001fee95 = t567;
    *(uint8_t*)0x7fff001fee94 = t568;
    *(uint8_t*)0x7fff001fee93 = t569;
    *(uint8_t*)0x7fff001fee92 = t570;
    *(uint8_t*)0x7fff001fee91 = t571;
    *(uint64_t*)0x7fff001fee90 = v7143;

    // 0x1417a5cca: mov qword ptr [rdi + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v7115;

    // 0x1417a5d24: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7316;

    // 0x1417a5d3d: mov qword ptr [r14 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t579;
    *(uint8_t*)0x7fff001fef3e = t580;
    *(uint8_t*)0x7fff001fef3d = t581;
    *(uint8_t*)0x7fff001fef3c = t582;
    *(uint8_t*)0x7fff001fef3b = t583;
    *(uint8_t*)0x7fff001fef3a = t584;
    *(uint8_t*)0x7fff001fef39 = t585;
    *(uint64_t*)0x7fff001fef38 = v7345;

    // 0x1417a5d60: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t586;
    *(uint8_t*)0x7fff001fef46 = t587;
    *(uint8_t*)0x7fff001fef45 = t588;
    *(uint8_t*)0x7fff001fef44 = t589;
    *(uint8_t*)0x7fff001fef43 = t590;
    *(uint8_t*)0x7fff001fef42 = t591;
    *(uint8_t*)0x7fff001fef41 = t592;
    *(uint64_t*)0x7fff001fef40 = v7376;

    // 0x1417a5da6: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v7407;

    // 0x1417a5dad: mov edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t478;

    // 0x1417a5db3: mov eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t522;

    // 0x1417a5db8: movzx edx, al
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x1417a5dcf: mov qword ptr [r14 + 0x168], r10
    *(uint64_t*)0x7fff001fefa8 = v7506;

    // 0x1417a5dd6: mov qword ptr [r14 + 0x160], rdx
    *(uint64_t*)0x7fff001fefa0 = v7498;

    // 0x1417a5e26: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t602;
    *(uint8_t*)0x7fff001fefb6 = t603;
    *(uint8_t*)0x7fff001fefb5 = t604;
    *(uint8_t*)0x7fff001fefb4 = t605;
    *(uint8_t*)0x7fff001fefb3 = t606;
    *(uint8_t*)0x7fff001fefb2 = t607;
    *(uint8_t*)0x7fff001fefb1 = t608;
    *(uint64_t*)0x7fff001fefb0 = v7610;

    // 0x1417a5e91: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t609;
    *(uint8_t*)0x7fff001fefde = t610;
    *(uint8_t*)0x7fff001fefdd = t611;
    *(uint8_t*)0x7fff001fefdc = t612;
    *(uint8_t*)0x7fff001fefdb = t613;
    *(uint8_t*)0x7fff001fefda = t614;
    *(uint8_t*)0x7fff001fefd9 = t615;
    *(uint64_t*)0x7fff001fefd8 = v7722;

    // 0x1417a5ead: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t616;
    *(uint8_t*)0x7fff001fefe6 = t617;
    *(uint8_t*)0x7fff001fefe5 = t618;
    *(uint8_t*)0x7fff001fefe4 = t619;
    *(uint8_t*)0x7fff001fefe3 = t620;
    *(uint8_t*)0x7fff001fefe2 = t621;
    *(uint8_t*)0x7fff001fefe1 = t622;
    *(uint64_t*)0x7fff001fefe0 = v7753;

    // 0x1403d8e5f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d8e64;

    // 0x1403d8e6c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x1403d8e70;

    // 0x14008fd40: push r15
    *(uint8_t*)0x7fff001feff7 = t623;
    *(uint8_t*)0x7fff001feff6 = t624;
    *(uint8_t*)0x7fff001feff5 = t625;
    *(uint8_t*)0x7fff001feff4 = t626;
    *(uint8_t*)0x7fff001feff3 = t627;
    *(uint8_t*)0x7fff001feff2 = t628;
    *(uint8_t*)0x7fff001feff1 = t629;
    *(uint64_t*)0x7fff001feff0 = v8018;

    // 0x14008fd42: push r14
    *(uint8_t*)0x7fff001fefef = t630;
    *(uint8_t*)0x7fff001fefee = t631;
    *(uint8_t*)0x7fff001fefed = t632;
    *(uint8_t*)0x7fff001fefec = t633;
    *(uint8_t*)0x7fff001fefeb = t634;
    *(uint8_t*)0x7fff001fefea = t635;
    *(uint8_t*)0x7fff001fefe9 = t636;
    *(uint64_t*)0x7fff001fefe8 = v7994;

    // 0x14008fd44: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7992;

    // 0x14008fd46: push rsi
    *(uint8_t*)0x7fff001fefdf = t637;
    *(uint8_t*)0x7fff001fefde = t638;
    *(uint8_t*)0x7fff001fefdd = t639;
    *(uint8_t*)0x7fff001fefdc = t640;
    *(uint8_t*)0x7fff001fefdb = t641;
    *(uint8_t*)0x7fff001fefda = t642;
    *(uint8_t*)0x7fff001fefd9 = t643;
    *(uint64_t*)0x7fff001fefd8 = v8002;

    // 0x14008fd47: push rdi
    *(uint8_t*)0x7fff001fefd7 = t644;
    *(uint8_t*)0x7fff001fefd6 = t645;
    *(uint8_t*)0x7fff001fefd5 = t646;
    *(uint8_t*)0x7fff001fefd4 = t647;
    *(uint8_t*)0x7fff001fefd3 = t648;
    *(uint8_t*)0x7fff001fefd2 = t649;
    *(uint8_t*)0x7fff001fefd1 = t650;
    *(uint64_t*)0x7fff001fefd0 = v8034;

    // 0x14008fd48: push rbx
    *(uint8_t*)0x7fff001fefcf = t651;
    *(uint8_t*)0x7fff001fefce = t652;
    *(uint8_t*)0x7fff001fefcd = t653;
    *(uint8_t*)0x7fff001fefcc = t654;
    *(uint8_t*)0x7fff001fefcb = t655;
    *(uint8_t*)0x7fff001fefca = t656;
    *(uint8_t*)0x7fff001fefc9 = t657;
    *(uint64_t*)0x7fff001fefc8 = v8032;

    // 0x14008fd50: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14008fd5a: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14008fd64: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14008fd6e: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x14008fd77: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x14008fdda: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x8;
    *(uint8_t*)0x7fff001fee89 = 0xfd;
    *(uint64_t*)0x7fff001fee88 = 0x14008fddf;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t658;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t659;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t660;
    *(uint8_t*)0x7fff001fee86 = t661;
    *(uint8_t*)0x7fff001fee85 = t662;
    *(uint8_t*)0x7fff001fee84 = t663;
    *(uint8_t*)0x7fff001fee83 = t664;
    *(uint8_t*)0x7fff001fee82 = t665;
    *(uint8_t*)0x7fff001fee81 = t666;
    *(uint64_t*)0x7fff001fee80 = v8237;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v8339;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t667;
    *(uint8_t*)0x7fff001fee6e = t668;
    *(uint8_t*)0x7fff001fee6d = t669;
    *(uint8_t*)0x7fff001fee6c = t670;
    *(uint8_t*)0x7fff001fee6b = t671;
    *(uint8_t*)0x7fff001fee6a = t672;
    *(uint8_t*)0x7fff001fee69 = t673;
    *(uint64_t*)0x7fff001fee68 = v8298;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8341;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v8314;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v8335;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t674;
    *(uint8_t*)0x7fff001fee16 = t675;
    *(uint8_t*)0x7fff001fee15 = t676;
    *(uint8_t*)0x7fff001fee14 = t677;
    *(uint8_t*)0x7fff001fee13 = t678;
    *(uint8_t*)0x7fff001fee12 = t679;
    *(uint8_t*)0x7fff001fee11 = t680;
    *(uint64_t*)0x7fff001fee10 = v8235;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
