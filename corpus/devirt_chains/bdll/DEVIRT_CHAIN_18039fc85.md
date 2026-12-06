# Devirtualized pseudocode — chain bdll_18039fc85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039fc85` |
| seed | `0xdf30a976f974f2a7` |
| insns_emulated | `3509` |
| expected_insns | `1127` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xab9caf17ef6f5a3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1102 |
| raw mem_writes | 5894 |
| stmts after lifting | 2540 |
| constant-only writes before fold | 1110 |
| constant-only writes after fold  | 1110 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 612 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.05 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x895f3f7fbe3487e0
   rdx = 0x20
   r12 = 0x895f3f7fbe3487e0
   r13 = 0xab9caf17ef6f4880
   rsp = 0x7fff001fef58
   rip = 0xab9caf17ef6f5a3e
```

## CSE common sub-expressions

```
    t1 = (v2980 ^ v2976)
    t2 = (v2982 * v2976)
    t3 = (v2993 >> 0x3c)
    t4 = (v3002 >> 0x20)
    t5 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
    t6 = (v3011 ^ v2989)
    t7 = (v3026 * v2976)
    t8 = (v3039 ^ v3037)
    t9 = (v3041 * v3037)
   t10 = (v3052 >> 0x3c)
   t11 = (v3061 >> 0x20)
   t12 = (v3063 >> (zext<64>(extract<7:0>(v3054)) & 0x3f))
   t13 = (v3070 ^ v3048)
   t14 = (v3077 * v3037)
   t15 = (v3084 ^ v3033)
   t16 = (v3097 ^ v3088)
   t17 = (v3108 ^ v3106)
   t18 = (v3121 * v3106)
   t19 = (v3132 >> 0x3c)
   t20 = (v3141 >> 0x20)
   t21 = (v3143 >> (zext<64>(extract<7:0>(v3134)) & 0x3f))
   t22 = (v3150 ^ v3128)
   t23 = (v3157 * v3106)
   t24 = (v3164 ^ v3095)
   t25 = (v3188 ^ v3168)
   t26 = (v3190 | v3099)
   t27 = concat(0x0, ((v3209 == 1) ? 0x1 : 0x0))
   t28 = (v2978 ^ v3213)
   t29 = (v3215 * v3213)
   t30 = (v3226 >> 0x3c)
   t31 = (v3235 >> 0x20)
   t32 = (v3237 >> (zext<64>(extract<7:0>(v3228)) & 0x3f))
   t33 = (v3244 ^ v3222)
   t34 = (v3251 * v3213)
   t35 = (v3258 ^ v3175)
   t36 = concat(0x0, ((v3277 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3283)
   t38 = (v3302 * v3284)
   t39 = (v3304 + v2234)
   t40 = (v3657 - v3588)
   t41 = (v3954 & v3420)
   t42 = (v3965 & v3963)
   t43 = (v3944 & v3963)
   t44 = (v3911 >> 0x23)
   t45 = zext<?>(v3997)
   t46 = zext<?>(v4013)
   t47 = zext<?>(v4037)
   t48 = (v4038 << 0x23)
   t49 = -(v3956)
   t50 = (v4053 + v4046)
   t51 = zext<?>(v4274)
   t52 = zext<?>(v4282)
   t53 = zext<?>(v4291)
   t54 = (v4300 + v3956)
   t55 = zext<?>(v4323)
   t56 = zext<?>(v4331)
   t57 = (v4339 >> 0x18)
   t58 = zext<?>(v4381)
   t59 = zext<?>(v4384)
   t60 = concat(0x0, (((~(v4401) & ~(v4405)) == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, (((~(v4418) & ~(v4422)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4426)
   t63 = zext<?>(v4437)
   t64 = zext<?>(v4445)
   t65 = zext<?>(v4454)
   t66 = zext<?>(v4463)
   t67 = (v4455 << 0x18)
   t68 = (v4332 | v4471)
   t69 = (v4485 >> 0x30)
   t70 = zext<?>(v4503)
   t71 = concat(0x0, (((~(v4520) & ~(v4524)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4528)
   t73 = concat(0x0, ((v4549 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4553)
   t75 = zext<?>(v4561)
   t76 = concat(0x0, (((~(v4578) & ~(v4582)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4599)
   t78 = zext<?>(v4608)
   t79 = concat(0x0, ((v4629 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4633)
   t81 = zext<?>(v4641)
   t82 = zext<?>(v4649)
   t83 = zext<?>(v4658)
   t84 = zext<?>(v4667)
   t85 = zext<?>(v4676)
   t86 = (v4685 & v4478)
   t87 = (v4677 << 0x30)
   t88 = (v4687 | v4694)
   t89 = (v4759 | v4761)
   t90 = (v4740 + v4761)
   t91 = (v4770 - v4763)
   t92 = (v4772 & v4784)
   t93 = (v4800 >> 0x23)
   t94 = zext<?>(v4818)
   t95 = zext<?>(v4834)
   t96 = (v4774 & v4784)
   t97 = zext<?>(v4858)
   t98 = (v4859 << 0x23)
   t99 = (v4867 | v4843)
  t100 = (v4874 - v4701)
  t101 = (v4891 + v4701)
  t102 = (v4905 ^ v4903)
  t103 = (v4907 * v4903)
  t104 = (v4918 >> 0x3c)
  t105 = (v4927 >> 0x20)
  t106 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
  t107 = (v4936 ^ v4914)
  t108 = (v4954 ^ v4952)
  t109 = (v4956 * v4952)
  t110 = (v4967 >> 0x3c)
  t111 = (v4976 >> 0x20)
  t112 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
  t113 = (v4950 * v4903)
  t114 = (v4992 ^ v3095)
  t115 = (v4985 ^ v4963)
  t116 = (v5016 * v4952)
  t117 = (v5029 ^ v5027)
  t118 = (v5031 * v5027)
  t119 = (v5042 >> 0x3c)
  t120 = (v5051 >> 0x20)
  t121 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
  t122 = (v5060 ^ v5038)
  t123 = (v5067 * v5027)
  t124 = (v5023 ^ v5074)
  t125 = (v5087 ^ v5085)
  t126 = (v5089 * v5085)
  t127 = (v5100 >> 0x3c)
  t128 = (v5109 >> 0x20)
  t129 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t130 = (v5125 ^ v5078)
  t131 = (v5118 ^ v5096)
  t132 = (v5134 * v5085)
  t133 = (v5141 ^ v5074)
  t134 = (v5152 ^ v5145)
  t135 = (v5154 | v5127)
  t136 = (v5170 ^ v5168)
  t137 = (v5172 * v5168)
  t138 = (v5183 >> 0x3c)
  t139 = (v5192 >> 0x20)
  t140 = (v5194 >> (zext<64>(extract<7:0>(v5185)) & 0x3f))
  t141 = (v5201 ^ v5179)
  t142 = (v5208 * v5168)
  t143 = (v5215 ^ v5074)
  t144 = (v5226 ^ v5219)
  t145 = (v5235 + v5003)
  t146 = (v5237 * v3284)
  t147 = (v5273 - v5245)
  t148 = (v5228 | v5161)
  t149 = concat(0x0, ((v5292 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5298)
  t151 = (v4761 ^ v5319)
  t152 = (v5321 * v5319)
  t153 = (v5332 >> 0x3c)
  t154 = (v5341 >> 0x20)
  t155 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t156 = (v5350 ^ v5328)
  t157 = (v5357 * v5319)
  t158 = (v5364 ^ v5074)
  t159 = (v5283 + v5245)
  t160 = (v5368 - v5375)
  t161 = (v5391 + v5383)
  t162 = (v5393 * v5306)
  t163 = (v5401 + v5375)
  t164 = -(v5613)
  t165 = (v5623 - v5405)
  t166 = (v5830 - v5646)
  t167 = (v5822 + v5832)
  t168 = (v5615 - v5852)
  t169 = (v5921 + v5871)
  t170 = (v6271 + v5832)
  t171 = (v6302 + v6294)
  t172 = (v5405 + v3327)
  t173 = (v6312 + v5852)
  t174 = (v6336 + v6328)
  t175 = (v6399 * v6401)
  t176 = (v6403 - v6369)
  t177 = (v6417 + v6369)
  t178 = (v6401 - v6421)
  t179 = (v6462 * v6464)
  t180 = (v6455 - v6421)
  t181 = (v6470 - v6466)
  t182 = (v6466 + v6488)
  t183 = (v6429 - v6492)
  t184 = (v6492 + v6421)
  t185 = (v6512 - v6421)
  t186 = (v6514 - v6466)
  t187 = (v6522 - v6494)
  t188 = (v6630 * v6632)
  t189 = (v6634 - v6638)
  t190 = (v6638 + v6648)
  t191 = (v6632 - v6654)
  t192 = (v6672 * v6662)
  t193 = (v6648 + v6674)
  t194 = -(v6678)
  t195 = (v6674 + v6694)
  t196 = (v6662 - v6700)
  t197 = (v6700 + v6670)
  t198 = (v6718 - v6670)
  t199 = (v6720 + v6730)
  t200 = (v6748 - v6674)
  t201 = (v6756 - v6694)
  t202 = (v6788 + v6780)
  t203 = (v6859 - v6861)
  t204 = (v6871 | v6652)
  t205 = (v6873 * v6863)
  t206 = (v6895 ^ v6861)
  t207 = (v6861 + v6891)
  t208 = (v6897 - v6915)
  t209 = (v6891 + v6942)
  t210 = (v6863 - v6946)
  t211 = zext<?>(v6996)
  t212 = (v7022 >> 0x1b)
  t213 = zext<?>(v7055)
  t214 = zext<?>(v7063)
  t215 = (v7071 >> 0x1c)
  t216 = zext<?>(v7098)
  t217 = concat(0x0, (((~(v7116) & ~(v7120)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7141)
  t219 = (v7160 << 0x1c)
  t220 = (v7064 | v7170)
  t221 = (v7186 >> 0x37)
  t222 = zext<?>(v7215)
  t223 = zext<?>(v7223)
  t224 = (v7184 >> 0x38)
  t225 = concat(0x0, (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7257)
  t227 = concat(extract<63:8>(v7258), ((v7271 == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, ((((~(v7116) & ~(v7120)) == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)))
  t229 = concat(0x0, (((((~(v7116) & ~(v7120)) == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0)))
  t230 = concat(extract<63:8>(v7258), 0x0)
  t231 = concat(extract<63:8>(v7299), 0x1)
  t232 = concat(0x0, extract<7:0>(v7231))
  t233 = concat(0x0, (extract<7:0>(v7231) + (((((~(v7116) & ~(v7120)) == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0))))
  t234 = zext<?>(v7412)
  t235 = (v7413 << 0x38)
  t236 = (v7177 & v7422)
  t237 = (v7424 | v7415)
  t238 = (v6942 + v6915)
  t239 = (v7431 - v7457)
  t240 = (v7538 >> 0x1d)
  t241 = (v7560 - v7540)
  t242 = (v7570 * v7572)
  t243 = (v7540 + v7574)
  t244 = -(v7578)
  t245 = (v7578 + v7624)
  t246 = (v7624 + v7574)
  t247 = (v7562 - v7636)
  t248 = (v7754 - v7628)
  t249 = (v7851 - v3405)
  t250 = (v7853 - v7861)
  t251 = (v7871 + v7863)
  t252 = (v7881 | v7883)
  t253 = (v7885 * v7873)
  t254 = (v7861 + v7892)
  t255 = (v7915 - v7896)
  t256 = (v7925 + v7917)
  t257 = (v7935 * v7883)
  t258 = (v7941 + v7937)
  t259 = (v7937 - v7951)
  t260 = (v7963 + v7955)
  t261 = (v7965 * v5299)
  t262 = concat(extract<63:8>(v7973), 0x59)
  t263 = concat(extract<63:8>(v7973), 0xa6)
  t264 = (v7994 - v7996)
  t265 = (v7892 + v8017)
  t266 = (v7873 - v8032)
  t267 = (v7955 - v7977)
  t268 = (v8064 + v8056)
  t269 = (v8056 - v8074)
  t270 = (v8086 + v8078)
  t271 = (v8159 - v7896)
  t272 = (v8161 - v8017)
  t273 = (v8185 + v8177)
  t274 = (v8032 + v4314)
  t275 = -(v8266)
  t276 = (v8278 * v8270)
  t277 = (v8284 - v8280)
  t278 = (v8266 + v8280)
  t279 = (v8270 - v8280)
  t280 = (v8298 + v8294)
  t281 = (v8306 - v8294)
  t282 = (v8378 - v8380)
  t283 = (v8390 + v8380)
  t284 = (v8413 - v8415)
  t285 = (v8415 + v3327)
  t286 = (v8439 + v8437)
  t287 = (v8441 + v8425)
  t288 = (v8476 + v8468)
  t289 = (v8498 + v8490)
  t290 = (v7951 + v3308)
  t291 = (v8512 + v7973)
  t292 = (v8520 + v8074)
  t293 = (v8560 + v8552)
  t294 = (v8562 + v6380)
  t295 = (v8622 * v8792)
  t296 = (v8798 >> 0x20)
  t297 = (v8807 >> 0x3c)
  t298 = (v8800 >> (zext<64>(extract<7:0>(v8809)) & 0x3f))
  t299 = (v8816 ^ v8794)
  t300 = (v8834 * v8792)
  t301 = (v8841 ^ v8788)
  t302 = (v8634 << 0x33)
  t303 = (v8852 | v4304)
  t304 = concat(extract<63:8>(v8662), 0x1)
  t305 = (v8905 * v8845)
  t306 = (v8911 ^ v8788)
  t307 = (v8913 ^ v8907)
  t308 = zext<?>(v8927)
  t309 = (v8932 * v8845)
  t310 = (v8938 - v8934)
  t311 = (v8954 & v8903)
  t312 = (v8952 >> 0x27)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2247)
  t370 = extract<55:48>(v2247)
  t371 = extract<47:40>(v2247)
  t372 = extract<39:32>(v2247)
  t373 = extract<31:24>(v2247)
  t374 = extract<23:16>(v2247)
  t375 = extract<15:8>(v2247)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2792)
  t398 = extract<55:48>(v2792)
  t399 = extract<47:40>(v2792)
  t400 = extract<39:32>(v2792)
  t401 = extract<31:24>(v2792)
  t402 = extract<23:16>(v2792)
  t403 = extract<15:8>(v2792)
  t404 = extract<63:56>(v3095)
  t405 = extract<55:48>(v3095)
  t406 = extract<47:40>(v3095)
  t407 = extract<39:32>(v3095)
  t408 = extract<31:24>(v3095)
  t409 = extract<23:16>(v3095)
  t410 = extract<15:8>(v3095)
  t411 = (v3262 - v3269)
  t412 = (extract<31:0>(v3281) & extract<31:0>(v3211))
  t413 = extract<63:56>(v3284)
  t414 = extract<55:48>(v3284)
  t415 = extract<47:40>(v3284)
  t416 = extract<39:32>(v3284)
  t417 = extract<31:24>(v3283)
  t418 = extract<23:16>(v3283)
  t419 = extract<15:8>(v3283)
  t420 = extract<63:56>(v3308)
  t421 = extract<55:48>(v3308)
  t422 = extract<47:40>(v3308)
  t423 = extract<39:32>(v3308)
  t424 = extract<31:24>(v3308)
  t425 = extract<23:16>(v3308)
  t426 = extract<15:8>(v3308)
  t427 = extract<63:56>(v3340)
  t428 = extract<55:48>(v3340)
  t429 = extract<47:40>(v3340)
  t430 = extract<39:32>(v3340)
  t431 = extract<31:24>(v3340)
  t432 = extract<23:16>(v3340)
  t433 = extract<15:8>(v3340)
  t434 = extract<63:56>(v3353)
  t435 = extract<55:48>(v3353)
  t436 = extract<47:40>(v3353)
  t437 = extract<39:32>(v3353)
  t438 = extract<31:24>(v3353)
  t439 = extract<23:16>(v3353)
  t440 = extract<15:8>(v3353)
  t441 = extract<63:56>(v3366)
  t442 = extract<55:48>(v3366)
  t443 = extract<47:40>(v3366)
  t444 = extract<39:32>(v3366)
  t445 = extract<31:24>(v3366)
  t446 = extract<23:16>(v3366)
  t447 = extract<15:8>(v3366)
  t448 = extract<63:56>(v3379)
  t449 = extract<55:48>(v3379)
  t450 = extract<47:40>(v3379)
  t451 = extract<39:32>(v3379)
  t452 = extract<31:24>(v3379)
  t453 = extract<23:16>(v3379)
  t454 = extract<15:8>(v3379)
  t455 = extract<63:56>(v3392)
  t456 = extract<55:48>(v3392)
  t457 = extract<47:40>(v3392)
  t458 = extract<39:32>(v3392)
  t459 = extract<31:24>(v3392)
  t460 = extract<23:16>(v3392)
  t461 = extract<15:8>(v3392)
  t462 = extract<63:56>(v3407)
  t463 = extract<55:48>(v3407)
  t464 = extract<47:40>(v3407)
  t465 = extract<39:32>(v3407)
  t466 = extract<31:24>(v3407)
  t467 = extract<23:16>(v3407)
  t468 = extract<15:8>(v3407)
  t469 = extract<63:56>(v3420)
  t470 = extract<55:48>(v3420)
  t471 = extract<47:40>(v3420)
  t472 = extract<39:32>(v3420)
  t473 = extract<31:24>(v3420)
  t474 = extract<23:16>(v3420)
  t475 = extract<15:8>(v3420)
  t476 = extract<63:56>(v3435)
  t477 = extract<55:48>(v3435)
  t478 = extract<47:40>(v3435)
  t479 = extract<39:32>(v3435)
  t480 = extract<31:24>(v3435)
  t481 = extract<23:16>(v3435)
  t482 = extract<15:8>(v3435)
  t483 = extract<63:56>(v3461)
  t484 = extract<55:48>(v3461)
  t485 = extract<47:40>(v3461)
  t486 = extract<39:32>(v3461)
  t487 = extract<31:24>(v3461)
  t488 = extract<23:16>(v3461)
  t489 = extract<15:8>(v3461)
  t490 = extract<63:56>(v3659)
  t491 = extract<55:48>(v3659)
  t492 = extract<47:40>(v3659)
  t493 = extract<39:32>(v3659)
  t494 = extract<31:24>(v3659)
  t495 = extract<23:16>(v3659)
  t496 = extract<15:8>(v3659)
  t497 = extract<31:0>(v3988)
  t498 = (v4013 - (v3997 + zext<?>(v4031)))
  t499 = extract<63:56>(v3956)
  t500 = extract<55:48>(v3956)
  t501 = extract<47:40>(v3956)
  t502 = extract<39:32>(v3956)
  t503 = extract<31:24>(v3956)
  t504 = extract<23:16>(v3956)
  t505 = extract<15:8>(v3956)
  t506 = extract<63:56>(v4072)
  t507 = extract<55:48>(v4072)
  t508 = extract<47:40>(v4072)
  t509 = extract<39:32>(v4072)
  t510 = extract<31:24>(v4072)
  t511 = extract<23:16>(v4072)
  t512 = extract<15:8>(v4072)
  t513 = (0x5cfacb9a | extract<31:0>(v4272))
  t514 = extract<31:0>((v4262 + v4272))
  t515 = (v4282 - v4274)
  t516 = (v4282 & 0xffffff)
  t517 = (v4291 & 0xffffff)
  t518 = extract<31:0>((v4365 + v4343))
  t519 = (0xc9e1005c | extract<31:0>(v4343))
  t520 = (0xfacb9a - v4323)
  t521 = (v4331 - v4323)
  t522 = (v4381 + extract<31:0>(v4407))
  t523 = (v4426 & 0xffffff)
  t524 = (v4426 - v4384)
  t525 = (v4445 - extract<31:0>(v4424))
  t526 = (0xffffff & v4454)
  t527 = (0x48c9 | extract<31:0>(v4487))
  t528 = (0xe1005c - v4437)
  t529 = (extract<31:0>(v4343) + extract<31:0>(v4407))
  t530 = (v4528 & 0xffffff)
  t531 = (extract<31:0>(v4551) & extract<31:0>(v4407))
  t532 = (v4553 | extract<31:0>(v4526))
  t533 = (v4463 - v4437)
  t534 = extract<63:56>(v4304)
  t535 = extract<55:48>(v4304)
  t536 = extract<47:40>(v4304)
  t537 = extract<39:32>(v4304)
  t538 = extract<31:24>(v4304)
  t539 = extract<23:16>(v4304)
  t540 = extract<15:8>(v4304)
  t541 = (v4384 + extract<31:0>(v4424))
  t542 = -(v4599)
  t543 = (v4608 & 0xffffff)
  t544 = (extract<31:0>(v4631) & extract<31:0>(v4424))
  t545 = (v4633 | extract<31:0>(v4584))
  t546 = (v4641 + v4503)
  t547 = (0x48c9 + extract<31:0>(v4487))
  t548 = (v4658 + v4561)
  t549 = (v4667 - v4649)
  t550 = (0xfff | extract<31:0>(v4802))
  t551 = (v4793 - v4786)
  t552 = ((0xfff + extract<31:0>(v4802)) + zext<?>(v4828))
  t553 = (v4793 - v4843)
  t554 = (v4834 - (v4818 + zext<?>(v4852)))
  t555 = extract<63:56>(v4996)
  t556 = extract<55:48>(v4996)
  t557 = extract<47:40>(v4996)
  t558 = extract<39:32>(v4996)
  t559 = extract<31:24>(v4996)
  t560 = extract<23:16>(v4996)
  t561 = extract<15:8>(v4996)
  t562 = (extract<31:0>(v5296) & 0x1)
  t563 = extract<63:56>(v5299)
  t564 = extract<55:48>(v5299)
  t565 = extract<47:40>(v5299)
  t566 = extract<39:32>(v5299)
  t567 = extract<31:24>(v5298)
  t568 = extract<23:16>(v5298)
  t569 = extract<15:8>(v5298)
  t570 = extract<63:56>(v5852)
  t571 = extract<55:48>(v5852)
  t572 = extract<47:40>(v5852)
  t573 = extract<39:32>(v5852)
  t574 = extract<31:24>(v5852)
  t575 = extract<23:16>(v5852)
  t576 = extract<15:8>(v5852)
  t577 = extract<63:56>(v4895)
  t578 = extract<55:48>(v4895)
  t579 = extract<47:40>(v4895)
  t580 = extract<39:32>(v4895)
  t581 = extract<31:24>(v4895)
  t582 = extract<23:16>(v4895)
  t583 = extract<15:8>(v4895)
  t584 = extract<63:56>(v6380)
  t585 = extract<55:48>(v6380)
  t586 = extract<47:40>(v6380)
  t587 = extract<39:32>(v6380)
  t588 = extract<31:24>(v6380)
  t589 = extract<23:16>(v6380)
  t590 = extract<15:8>(v6380)
  t591 = extract<63:56>(v6611)
  t592 = extract<55:48>(v6611)
  t593 = extract<47:40>(v6611)
  t594 = extract<39:32>(v6611)
  t595 = extract<31:24>(v6611)
  t596 = extract<23:16>(v6611)
  t597 = extract<15:8>(v6611)
  t598 = extract<63:56>(v6840)
  t599 = extract<55:48>(v6840)
  t600 = extract<47:40>(v6840)
  t601 = extract<39:32>(v6840)
  t602 = extract<31:24>(v6840)
  t603 = extract<23:16>(v6840)
  t604 = extract<15:8>(v6840)
  t605 = extract<63:56>(v6873)
  t606 = extract<55:48>(v6873)
  t607 = extract<47:40>(v6873)
  t608 = extract<39:32>(v6873)
  t609 = extract<31:24>(v6873)
  t610 = extract<23:16>(v6873)
  t611 = extract<15:8>(v6873)
  t612 = extract<63:56>(v6897)
  t613 = extract<55:48>(v6897)
  t614 = extract<47:40>(v6897)
  t615 = extract<39:32>(v6897)
  t616 = extract<31:24>(v6897)
  t617 = extract<23:16>(v6897)
  t618 = extract<15:8>(v6897)
  t619 = extract<63:56>(v6915)
  t620 = extract<55:48>(v6915)
  t621 = extract<47:40>(v6915)
  t622 = extract<39:32>(v6915)
  t623 = extract<31:24>(v6915)
  t624 = extract<23:16>(v6915)
  t625 = extract<15:8>(v6915)
  t626 = extract<63:56>(v6954)
  t627 = extract<55:48>(v6954)
  t628 = extract<47:40>(v6954)
  t629 = extract<39:32>(v6954)
  t630 = extract<31:24>(v6954)
  t631 = extract<23:16>(v6954)
  t632 = extract<15:8>(v6954)
  t633 = extract<31:0>(v6979)
  t634 = (v6996 & 0xfffffff)
  t635 = extract<31:0>(v7073)
  t636 = -(v7055)
  t637 = (v7098 + extract<31:0>(v7122))
  t638 = (v7141 & 0xfffffff)
  t639 = -(v7215)
  t640 = (extract<31:0>(v7073) + extract<31:0>(v7122))
  t641 = (v7257 & 0xfffffff)
  t642 = extract<63:56>(v7299)
  t643 = extract<55:48>(v7299)
  t644 = extract<47:40>(v7299)
  t645 = extract<39:32>(v7299)
  t646 = extract<31:24>(v7299)
  t647 = extract<23:16>(v7299)
  t648 = extract<15:8>(v7299)
  t649 = extract<63:56>(v7312)
  t650 = extract<55:48>(v7312)
  t651 = extract<47:40>(v7312)
  t652 = extract<39:32>(v7312)
  t653 = extract<31:24>(v7312)
  t654 = extract<23:16>(v7312)
  t655 = extract<15:8>(v7312)
  t656 = extract<63:56>(v7325)
  t657 = extract<55:48>(v7325)
  t658 = extract<47:40>(v7325)
  t659 = extract<39:32>(v7325)
  t660 = extract<31:24>(v7325)
  t661 = extract<23:16>(v7325)
  t662 = extract<15:8>(v7325)
  t663 = (extract<7:0>(v7231) + (((((~(v7116) & ~(v7120)) == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0)))
  t664 = zext<?>(v7411)
  t665 = extract<63:56>(v7431)
  t666 = extract<55:48>(v7431)
  t667 = extract<47:40>(v7431)
  t668 = extract<39:32>(v7431)
  t669 = extract<31:24>(v7431)
  t670 = extract<23:16>(v7431)
  t671 = extract<15:8>(v7431)
  t672 = extract<63:56>(v7511)
  t673 = extract<55:48>(v7511)
  t674 = extract<47:40>(v7511)
  t675 = extract<39:32>(v7511)
  t676 = extract<31:24>(v7511)
  t677 = extract<23:16>(v7511)
  t678 = extract<15:8>(v7511)
  t679 = extract<63:56>(v7832)
  t680 = extract<55:48>(v7832)
  t681 = extract<47:40>(v7832)
  t682 = extract<39:32>(v7832)
  t683 = extract<31:24>(v7832)
  t684 = extract<23:16>(v7832)
  t685 = extract<15:8>(v7832)
  t686 = extract<63:56>(v7896)
  t687 = extract<55:48>(v7896)
  t688 = extract<47:40>(v7896)
  t689 = extract<39:32>(v7896)
  t690 = extract<31:24>(v7896)
  t691 = extract<23:16>(v7896)
  t692 = extract<15:8>(v7896)
  t693 = extract<63:56>(v7973)
  t694 = extract<55:48>(v7973)
  t695 = extract<47:40>(v7973)
  t696 = extract<39:32>(v7973)
  t697 = extract<31:24>(v7973)
  t698 = extract<23:16>(v7973)
  t699 = extract<15:8>(v7973)
  t700 = extract<63:56>(v8017)
  t701 = extract<55:48>(v8017)
  t702 = extract<47:40>(v8017)
  t703 = extract<39:32>(v8017)
  t704 = extract<31:24>(v8017)
  t705 = extract<23:16>(v8017)
  t706 = extract<15:8>(v8017)
  t707 = extract<63:56>(v8138)
  t708 = extract<55:48>(v8138)
  t709 = extract<47:40>(v8138)
  t710 = extract<39:32>(v8138)
  t711 = extract<31:24>(v8138)
  t712 = extract<23:16>(v8138)
  t713 = extract<15:8>(v8138)
  t714 = extract<63:56>(v8247)
  t715 = extract<55:48>(v8247)
  t716 = extract<47:40>(v8247)
  t717 = extract<39:32>(v8247)
  t718 = extract<31:24>(v8247)
  t719 = extract<23:16>(v8247)
  t720 = extract<15:8>(v8247)
  t721 = extract<63:56>(v8341)
  t722 = extract<55:48>(v8341)
  t723 = extract<47:40>(v8341)
  t724 = extract<39:32>(v8341)
  t725 = extract<31:24>(v8341)
  t726 = extract<23:16>(v8341)
  t727 = extract<15:8>(v8341)
  t728 = extract<63:56>(v8394)
  t729 = extract<55:48>(v8394)
  t730 = extract<47:40>(v8394)
  t731 = extract<39:32>(v8394)
  t732 = extract<31:24>(v8394)
  t733 = extract<23:16>(v8394)
  t734 = extract<15:8>(v8394)
  t735 = extract<63:56>(v8449)
  t736 = extract<55:48>(v8449)
  t737 = extract<47:40>(v8449)
  t738 = extract<39:32>(v8449)
  t739 = extract<31:24>(v8449)
  t740 = extract<23:16>(v8449)
  t741 = extract<15:8>(v8449)
  t742 = extract<63:56>(v8628)
  t743 = extract<55:48>(v8628)
  t744 = extract<47:40>(v8628)
  t745 = extract<39:32>(v8628)
  t746 = extract<31:24>(v8628)
  t747 = extract<23:16>(v8628)
  t748 = extract<15:8>(v8628)
  t749 = extract<63:56>(v8632)
  t750 = extract<55:48>(v8632)
  t751 = extract<47:40>(v8632)
  t752 = extract<39:32>(v8632)
  t753 = extract<31:24>(v8632)
  t754 = extract<23:16>(v8632)
  t755 = extract<15:8>(v8632)
  t756 = extract<63:56>(v8652)
  t757 = extract<55:48>(v8652)
  t758 = extract<47:40>(v8652)
  t759 = extract<39:32>(v8652)
  t760 = extract<31:24>(v8652)
  t761 = extract<23:16>(v8652)
  t762 = extract<15:8>(v8652)
  t763 = extract<63:56>(v8648)
  t764 = extract<55:48>(v8648)
  t765 = extract<47:40>(v8648)
  t766 = extract<39:32>(v8648)
  t767 = extract<31:24>(v8648)
  t768 = extract<23:16>(v8648)
  t769 = extract<15:8>(v8648)
  t770 = extract<63:56>(v8606)
  t771 = extract<55:48>(v8606)
  t772 = extract<47:40>(v8606)
  t773 = extract<39:32>(v8606)
  t774 = extract<31:24>(v8606)
  t775 = extract<23:16>(v8606)
  t776 = extract<15:8>(v8606)
  t777 = extract<63:56>(v8662)
  t778 = extract<55:48>(v8662)
  t779 = extract<47:40>(v8662)
  t780 = extract<39:32>(v8662)
  t781 = extract<31:24>(v8662)
  t782 = extract<23:16>(v8662)
  t783 = extract<15:8>(v8662)
  t784 = extract<63:56>(v8640)
  t785 = extract<55:48>(v8640)
  t786 = extract<47:40>(v8640)
  t787 = extract<39:32>(v8640)
  t788 = extract<31:24>(v8640)
  t789 = extract<23:16>(v8640)
  t790 = extract<15:8>(v8640)
  t791 = extract<63:56>(v8612)
  t792 = extract<55:48>(v8612)
  t793 = extract<47:40>(v8612)
  t794 = extract<39:32>(v8612)
  t795 = extract<31:24>(v8612)
  t796 = extract<23:16>(v8612)
  t797 = extract<15:8>(v8612)
  t798 = extract<63:56>(v8859)
  t799 = extract<55:48>(v8859)
  t800 = extract<47:40>(v8859)
  t801 = extract<39:32>(v8859)
  t802 = extract<31:24>(v8859)
  t803 = extract<23:16>(v8859)
  t804 = extract<15:8>(v8859)
  t805 = extract<63:56>(v8788)
  t806 = extract<55:48>(v8788)
  t807 = extract<47:40>(v8788)
  t808 = extract<39:32>(v8788)
  t809 = extract<31:24>(v8788)
  t810 = extract<23:16>(v8788)
  t811 = extract<15:8>(v8788)
  t812 = (extract<31:0>(v8845) * 0xb7752ab)
  t813 = extract<7:0>(v8934)
  t814 = (0x2 * extract<7:0>(v8934))
  t815 = (0x3 * extract<7:0>(v8934))
  t816 = (0x4 * extract<7:0>(v8934))
  t817 = (0x5 * extract<7:0>(v8934))
  t818 = (0x6 * extract<7:0>(v8934))
  t819 = (0x7 * extract<7:0>(v8934))
  t820 = (0x8 * extract<7:0>(v8934))
  t821 = (0x9 * extract<7:0>(v8934))
  t822 = (0xa * extract<7:0>(v8934))
  t823 = (0xb * extract<7:0>(v8934))
  t824 = (0xc * extract<7:0>(v8934))
  t825 = (0xd * extract<7:0>(v8934))
  t826 = (0xe * extract<7:0>(v8934))
  t827 = (0xf * extract<7:0>(v8934))
  t828 = (0x10 * extract<7:0>(v8934))
  t829 = (0x11 * extract<7:0>(v8934))
  t830 = (0x12 * extract<7:0>(v8934))
  t831 = (0x13 * extract<7:0>(v8934))
  t832 = (0x14 * extract<7:0>(v8934))
  t833 = (0x15 * extract<7:0>(v8934))
  t834 = (0x16 * extract<7:0>(v8934))
  t835 = (0x17 * extract<7:0>(v8934))
  t836 = (0x18 * extract<7:0>(v8934))
  t837 = (0x19 * extract<7:0>(v8934))
  t838 = (0x1a * extract<7:0>(v8934))
  t839 = (0x1b * extract<7:0>(v8934))
  t840 = (0x1c * extract<7:0>(v8934))
  t841 = (0x1d * extract<7:0>(v8934))
  t842 = (0x1e * extract<7:0>(v8934))
  t843 = (0x1f * extract<7:0>(v8934))
  t844 = (0x20 * extract<7:0>(v8934))
  t845 = (0x21 * extract<7:0>(v8934))
  t846 = (0x22 * extract<7:0>(v8934))
  t847 = (0x23 * extract<7:0>(v8934))
  t848 = (0x24 * extract<7:0>(v8934))
  t849 = (0x25 * extract<7:0>(v8934))
  t850 = (0x26 * extract<7:0>(v8934))
  t851 = (0x27 * extract<7:0>(v8934))
  t852 = (0x28 * extract<7:0>(v8934))
  t853 = (0x29 * extract<7:0>(v8934))
  t854 = (0x2a * extract<7:0>(v8934))
  t855 = (0x2b * extract<7:0>(v8934))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809c8b5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816a7eda: mov rbp, rsp
    rbp = v2770;

    // 0x1816a7ee4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816a7ef1: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1816a7f14: mov rcx, r15
    rcx = v2820;

    // 0x1816a7f86: or rdi, r13
    rdi = v2895;

    // 0x1816a7f9a: mov rdx, rax
    rdx = v2792;

    // 0x1816a7f9d: mov r10, rax
    r10 = v2792;

    // 0x1816a7fa0: xor r10, r9
    r10 = t1;

    // 0x1816a7fa3: imul r10, r9
    r10 = t2;

    // 0x1816a7fa7: mov rcx, r10
    rcx = v2989;

    // 0x1816a7faa: shr rcx, 0x3c
    rcx = t3;

    // 0x1816a7fae: mov r11, r10
    r11 = v2989;

    // 0x1816a7fb1: shr r11, 0x20
    r11 = t4;

    // 0x1816a7fb5: shr r11, cl
    r11 = t5;

    // 0x1816a7fb8: add rsi, r8
    rsi = v2968;

    // 0x1816a7fbb: xor r11, r10
    r11 = t6;

    // 0x1816a7fbe: imul r11, r9
    r11 = t7;

    // 0x1816a7fcc: mov r9, rax
    r9 = v2792;

    // 0x1816a7fcf: xor r9, r8
    r9 = t8;

    // 0x1816a7fd2: imul r9, r8
    r9 = t9;

    // 0x1816a7fd6: mov rcx, r9
    rcx = v3048;

    // 0x1816a7fd9: shr rcx, 0x3c
    rcx = t10;

    // 0x1816a7fdd: mov r10, r9
    r10 = v3048;

    // 0x1816a7fe0: shr r10, 0x20
    r10 = t11;

    // 0x1816a7fe4: shr r10, cl
    r10 = t12;

    // 0x1816a7fe7: xor r10, r9
    r10 = t13;

    // 0x1816a7fea: imul r10, r8
    r10 = t14;

    // 0x1816a7fee: xor r10, r11
    r10 = t15;

    // 0x1816a7ff1: mov rbx, r11
    rbx = v3033;

    // 0x1816a7ffe: xor r8, r10
    r8 = t16;

    // 0x1816a800b: mov r10, rax
    r10 = v2792;

    // 0x1816a8012: xor r10, r9
    r10 = t17;

    // 0x1816a8015: imul r10, r9
    r10 = t18;

    // 0x1816a8019: mov rcx, r10
    rcx = v3128;

    // 0x1816a801c: shr rcx, 0x3c
    rcx = t19;

    // 0x1816a8020: mov r11, r10
    r11 = v3128;

    // 0x1816a8023: shr r11, 0x20
    r11 = t20;

    // 0x1816a8027: shr r11, cl
    r11 = t21;

    // 0x1816a802a: xor r11, r10
    r11 = t22;

    // 0x1816a802d: imul r11, r9
    r11 = t23;

    // 0x1816a8031: xor r11, rbx
    r11 = t24;

    // 0x1816a8034: mov rax, rbx
    rax = v3095;

    // 0x1816a8045: xor rcx, r11
    rcx = t25;

    // 0x1816a804a: or rcx, r8
    rcx = t26;

    // 0x1816a804d: sete bl
    rbx = t27;

    // 0x1816a805a: xor rdx, r8
    rdx = t28;

    // 0x1816a805d: imul rdx, r8
    rdx = t29;

    // 0x1816a8061: mov rcx, rdx
    rcx = v3222;

    // 0x1816a8064: shr rcx, 0x3c
    rcx = t30;

    // 0x1816a8068: mov r10, rdx
    r10 = v3222;

    // 0x1816a806b: shr r10, 0x20
    r10 = t31;

    // 0x1816a806f: shr r10, cl
    r10 = t32;

    // 0x1816a8072: xor r10, rdx
    r10 = t33;

    // 0x1816a8075: imul r10, r8
    r10 = t34;

    // 0x1816a8079: xor r10, rax
    r10 = t35;

    // 0x1816a808f: sete r8b
    r8 = t36;

    // 0x1816a8093: and r8d, ebx
    r8 = t37;

    // 0x1816a80a7: imul rcx, r8
    rcx = t38;

    // 0x1816a80ab: add rcx, qword ptr [r12 + 0x50]
    rcx = t39;

    // 0x1816a80b7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1816a80c2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1816a80cb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1816a80d4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816a80e0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1816a80ef: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816a80fb: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1816a8103: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816a8112: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1816a811e: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1816a8126: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1816a8132: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816a8141: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1816a815e: mov rcx, rdi
    rcx = v2957;

    // 0x1816a817a: mov rax, qword ptr [rbp - 8]
    rax = v2796;

    // 0x1816a8198: add rcx, rsi
    rcx = v3548;

    // 0x1816a81b6: mov rdx, r10
    rdx = v3405;

    // 0x1816a81e3: mov r8, qword ptr [rbp - 0x10]
    r8 = v2914;

    // 0x1816a81e7: imul rsi, r8
    rsi = v3608;

    // 0x1816a81fb: mov rcx, r9
    rcx = v3433;

    // 0x1816a81fe: mov r14, r9
    r14 = v3433;

    // 0x1816a8201: sub rcx, rdi
    rcx = t40;

    // 0x1816a821a: mov rbx, r13
    rbx = v2895;

    // 0x1816a8245: mov r13, rax
    r13 = v3517;

    // 0x1816a824c: mov rcx, rdi
    rcx = v3588;

    // 0x1816a824f: mov r15, r10
    r15 = v3405;

    // 0x1816a8259: mov rdx, rcx
    rdx = v3758;

    // 0x1816a825c: mov r10, rcx
    r10 = v3758;

    // 0x1816a826f: mov rdx, rcx
    rdx = v3780;

    // 0x1816a8272: imul rdx, r11
    rdx = v3788;

    // 0x1816a82a3: imul rdi, r8
    rdi = v3832;

    // 0x1816a82b1: mov r8, rbx
    r8 = v3698;

    // 0x1816a82b8: add r12, rcx
    r12 = v3876;

    // 0x1816a82bb: mov rcx, r9
    rcx = v3700;

    // 0x1816a82be: mov rdi, r14
    rdi = v3659;

    // 0x1816a82c8: or rcx, r14
    rcx = v3659;

    // 0x1816a82cb: lea r15, [r9 + r14]
    r15 = v3659;

    // 0x1816a82d3: mov rdx, r15
    rdx = v3931;

    // 0x1816a82d9: mov r14, qword ptr [rbp - 0x98]
    r14 = v2794;

    // 0x1816a82e0: and r14, qword ptr [rbp - 0x20]
    r14 = t41;

    // 0x1816a82ee: mov rcx, rdi
    rcx = v3911;

    // 0x1816a82f1: and rcx, rax
    rcx = t42;

    // 0x1816a82f4: and rdx, rax
    rdx = t43;

    // 0x1816a82fb: shr rdi, 0x23
    rdi = t44;

    // 0x1816a8302: or ebx, edi
    rbx = t45;

    // 0x1816a8307: adc r9d, edi
    r9 = t46;

    // 0x1816a8310: sbb r9d, ebx
    r9 = t47;

    // 0x1816a8313: shl r9, 0x23
    r9 = t48;

    // 0x1816a8317: sub r15, r14
    r15 = t49;

    // 0x1816a8321: add r15, r9
    r15 = t50;

    // 0x1816a8348: mov rax, rcx
    rax = v4110;

    // 0x1816a834b: imul rax, r11
    rax = v4118;

    // 0x1816a8372: mov r9, qword ptr [rbp - 0x68]
    r9 = v3405;

    // 0x1816a8376: mov rdx, rdi
    rdx = v4093;

    // 0x1816a837f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2914;

    // 0x1816a8383: imul rsi, rdi
    rsi = v4151;

    // 0x1816a8391: add rdx, rcx
    rdx = v4201;

    // 0x1816a83be: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x1816a83c2: or eax, edx
    rax = t51;

    // 0x1816a83c4: lea r9d, [rcx + rdx]
    r9 = t52;

    // 0x1816a83c8: mov rsi, rdx
    rsi = v4272;

    // 0x1816a83cb: mov rdx, rcx
    rdx = v4262;

    // 0x1816a83ce: mov ecx, r9d
    rcx = t52;

    // 0x1816a83d1: sub r9d, eax
    r9 = t53;

    // 0x1816a83d4: imul r15, rdi
    r15 = v4072;

    // 0x1816a83d8: add r15, r14
    r15 = t54;

    // 0x1816a83e1: mov rax, rdx
    rax = v4287;

    // 0x1816a83e7: and ecx, r8d
    rcx = t55;

    // 0x1816a83ea: and r9d, r8d
    r9 = t56;

    // 0x1816a83ed: mov rbx, rsi
    rbx = v4285;

    // 0x1816a83f0: mov r11, rsi
    r11 = v4285;

    // 0x1816a83f3: shr rbx, 0x18
    rbx = t57;

    // 0x1816a83f7: mov rdi, rax
    rdi = v4314;

    // 0x1816a83fa: mov r13, rax
    r13 = v4314;

    // 0x1816a840e: lea r10d, [rdi + rbx]
    r10 = t58;

    // 0x1816a8412: or edi, ebx
    rdi = t59;

    // 0x1816a8418: seta sil
    rsi = t60;

    // 0x1816a8421: seta dl
    rdx = t61;

    // 0x1816a8424: add r10d, esi
    r10 = t62;

    // 0x1816a8427: mov ecx, r10d
    rcx = t62;

    // 0x1816a842a: and ecx, r8d
    rcx = t63;

    // 0x1816a842d: sub r10d, edi
    r10 = t64;

    // 0x1816a8430: sub r10d, edx
    r10 = t65;

    // 0x1816a8433: and r8d, r10d
    r8 = t66;

    // 0x1816a8436: shl r10, 0x18
    r10 = t67;

    // 0x1816a843a: or r9, r10
    r9 = t68;

    // 0x1816a843d: mov r10, r11
    r10 = v4341;

    // 0x1816a8440: shr r10, 0x30
    r10 = t69;

    // 0x1816a844b: or r11d, r10d
    r11 = t70;

    // 0x1816a8453: seta al
    rax = t71;

    // 0x1816a8456: add ebx, esi
    rbx = t72;

    // 0x1816a8461: sete r14b
    r14 = t73;

    // 0x1816a8465: and r14d, esi
    r14 = t74;

    // 0x1816a8468: or r14d, eax
    r14 = t75;

    // 0x1816a8470: seta al
    rax = t76;

    // 0x1816a8481: add edi, edx
    rdi = t77;

    // 0x1816a8483: neg edi
    rdi = t78;

    // 0x1816a848d: sete cl
    rcx = t79;

    // 0x1816a8490: and ecx, edx
    rcx = t80;

    // 0x1816a8492: or ecx, eax
    rcx = t81;

    // 0x1816a8494: add ecx, r11d
    rcx = t82;

    // 0x1816a8497: add r13d, r10d
    r13 = t83;

    // 0x1816a849a: add r13d, r14d
    r13 = t84;

    // 0x1816a849d: sub r13d, ecx
    r13 = t85;

    // 0x1816a84aa: and rdx, r9
    rdx = t86;

    // 0x1816a84ad: shl r13, 0x30
    r13 = t87;

    // 0x1816a84b1: or rdx, r13
    rdx = t88;

    // 0x1816a84be: mov r14, qword ptr [rbp - 8]
    r14 = v2796;

    // 0x1816a84e1: mov rax, rdi
    rax = v4740;

    // 0x1816a84e4: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x1816a84e8: or rax, r8
    rax = t89;

    // 0x1816a84eb: lea rcx, [rdi + r8]
    rcx = t90;

    // 0x1816a84ef: mov rsi, rcx
    rsi = v4770;

    // 0x1816a84f2: sub rcx, rax
    rcx = t91;

    // 0x1816a84f5: mov rax, rdi
    rax = v4740;

    // 0x1816a8505: and rsi, r10
    rsi = t92;

    // 0x1816a8508: mov r9, r8
    r9 = v4761;

    // 0x1816a850b: shr r9, 0x23
    r9 = t93;

    // 0x1816a8515: or ebx, r9d
    rbx = t94;

    // 0x1816a851b: adc edi, r9d
    rdi = t95;

    // 0x1816a851e: and rcx, r10
    rcx = t96;

    // 0x1816a8524: sbb edi, ebx
    rdi = t97;

    // 0x1816a8526: shl rdi, 0x23
    rdi = t98;

    // 0x1816a852a: or rdi, rcx
    rdi = t99;

    // 0x1816a852d: sub rdi, rdx
    rdi = t100;

    // 0x1816a8530: mov r15, qword ptr [rbp - 0x10]
    r15 = v2914;

    // 0x1816a8534: imul rdi, r15
    rdi = v4881;

    // 0x1816a8538: add rdi, rdx
    rdi = t101;

    // 0x1816a8545: mov rdx, r8
    rdx = v4761;

    // 0x1816a8548: xor rdx, rax
    rdx = t102;

    // 0x1816a854b: imul rdx, rax
    rdx = t103;

    // 0x1816a854f: mov rcx, rdx
    rcx = v4914;

    // 0x1816a8552: shr rcx, 0x3c
    rcx = t104;

    // 0x1816a8556: mov rsi, rdx
    rsi = v4914;

    // 0x1816a8559: shr rsi, 0x20
    rsi = t105;

    // 0x1816a855d: shr rsi, cl
    rsi = t106;

    // 0x1816a8560: xor rsi, rdx
    rsi = t107;

    // 0x1816a8563: mov r10, rsi
    r10 = v4943;

    // 0x1816a8570: mov r9, r8
    r9 = v4761;

    // 0x1816a8573: xor r9, rsi
    r9 = t108;

    // 0x1816a8576: imul r9, rsi
    r9 = t109;

    // 0x1816a857a: mov rcx, r9
    rcx = v4963;

    // 0x1816a857d: shr rcx, 0x3c
    rcx = t110;

    // 0x1816a8581: mov rdx, r9
    rdx = v4963;

    // 0x1816a8584: shr rdx, 0x20
    rdx = t111;

    // 0x1816a8588: shr rdx, cl
    rdx = t112;

    // 0x1816a858b: imul r10, rax
    r10 = t113;

    // 0x1816a858f: xor r10, qword ptr [rbp - 0x28]
    r10 = t114;

    // 0x1816a8593: mov r11, r10
    r11 = v4996;

    // 0x1816a859d: xor rdx, r9
    rdx = t115;

    // 0x1816a85a0: imul rdx, rsi
    rdx = t116;

    // 0x1816a85ae: mov r9, r8
    r9 = v4761;

    // 0x1816a85b1: xor r9, rsi
    r9 = t117;

    // 0x1816a85b4: imul r9, rsi
    r9 = t118;

    // 0x1816a85b8: mov rcx, r9
    rcx = v5038;

    // 0x1816a85bb: shr rcx, 0x3c
    rcx = t119;

    // 0x1816a85bf: mov rax, r9
    rax = v5038;

    // 0x1816a85c2: shr rax, 0x20
    rax = t120;

    // 0x1816a85c6: shr rax, cl
    rax = t121;

    // 0x1816a85c9: xor rax, r9
    rax = t122;

    // 0x1816a85cc: imul rax, rsi
    rax = t123;

    // 0x1816a85d0: xor rdx, rax
    rdx = t124;

    // 0x1816a85dd: mov r9, r8
    r9 = v4761;

    // 0x1816a85e0: xor r9, rsi
    r9 = t125;

    // 0x1816a85e3: imul r9, rsi
    r9 = t126;

    // 0x1816a85e7: mov rcx, r9
    rcx = v5096;

    // 0x1816a85ea: shr rcx, 0x3c
    rcx = t127;

    // 0x1816a85ee: mov r10, r9
    r10 = v5096;

    // 0x1816a85f1: shr r10, 0x20
    r10 = t128;

    // 0x1816a85f5: shr r10, cl
    r10 = t129;

    // 0x1816a8602: xor rcx, rdx
    rcx = t130;

    // 0x1816a8605: xor r10, r9
    r10 = t131;

    // 0x1816a8608: imul r10, rsi
    r10 = t132;

    // 0x1816a860c: xor r10, rax
    r10 = t133;

    // 0x1816a8619: xor r9, r10
    r9 = t134;

    // 0x1816a861c: or r9, rcx
    r9 = t135;

    // 0x1816a8629: mov rsi, r8
    rsi = v4761;

    // 0x1816a862c: xor rsi, rdx
    rsi = t136;

    // 0x1816a862f: imul rsi, rdx
    rsi = t137;

    // 0x1816a8633: mov rcx, rsi
    rcx = v5179;

    // 0x1816a8636: shr rcx, 0x3c
    rcx = t138;

    // 0x1816a863a: mov r10, rsi
    r10 = v5179;

    // 0x1816a863d: shr r10, 0x20
    r10 = t139;

    // 0x1816a8641: shr r10, cl
    r10 = t140;

    // 0x1816a8644: xor r10, rsi
    r10 = t141;

    // 0x1816a8647: imul r10, rdx
    r10 = t142;

    // 0x1816a864b: xor r10, rax
    r10 = t143;

    // 0x1816a8658: xor rcx, r10
    rcx = t144;

    // 0x1816a8665: add rsi, r11
    rsi = t145;

    // 0x1816a8668: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t146;

    // 0x1816a8673: mov r12, r14
    r12 = v4710;

    // 0x1816a8676: mov r11, qword ptr [rbp - 0x50]
    r11 = v3741;

    // 0x1816a868b: sub rdx, rsi
    rdx = t147;

    // 0x1816a868e: imul rdx, r10
    rdx = v5275;

    // 0x1816a8692: or rcx, r9
    rcx = t148;

    // 0x1816a869a: sete cl
    rcx = t149;

    // 0x1816a869d: and ecx, r11d
    rcx = t150;

    // 0x1816a86a0: mov rbx, rcx
    rbx = v5299;

    // 0x1816a86b1: xor r8, r9
    r8 = t151;

    // 0x1816a86b4: imul r8, r9
    r8 = t152;

    // 0x1816a86b8: mov rcx, r8
    rcx = v5328;

    // 0x1816a86bb: shr rcx, 0x3c
    rcx = t153;

    // 0x1816a86bf: mov r10, r8
    r10 = v5328;

    // 0x1816a86c2: shr r10, 0x20
    r10 = t154;

    // 0x1816a86c6: shr r10, cl
    r10 = t155;

    // 0x1816a86c9: xor r10, r8
    r10 = t156;

    // 0x1816a86cc: imul r10, r9
    r10 = t157;

    // 0x1816a86d0: xor r10, rax
    r10 = t158;

    // 0x1816a86d3: add rdx, rsi
    rdx = t159;

    // 0x1816a86d6: sub r10, rdx
    r10 = t160;

    // 0x1816a86e3: add r11, r10
    r11 = t161;

    // 0x1816a86e6: imul r11, rbx
    r11 = t162;

    // 0x1816a86ea: add r11, rdx
    r11 = t163;

    // 0x1816a86f7: mov rax, qword ptr [rbp - 0xa8]
    rax = v3448;

    // 0x1816a86fe: mov r9, rax
    r9 = v5415;

    // 0x1816a8701: xor r9, rdx
    r9 = v5413;

    // 0x1816a8708: mov rcx, r9
    rcx = v5426;

    // 0x1816a870f: mov rsi, r9
    rsi = v5426;

    // 0x1816a8723: mov rbx, rax
    rbx = v5415;

    // 0x1816a8726: mov r14, rax
    r14 = v5415;

    // 0x1816a8729: xor rbx, r10
    rbx = v5455;

    // 0x1816a8730: mov rcx, rbx
    rcx = v5468;

    // 0x1816a8737: mov rax, rbx
    rax = v5468;

    // 0x1816a8769: mov r9, r14
    r9 = v5459;

    // 0x1816a876c: xor r9, rsi
    r9 = v5535;

    // 0x1816a8773: mov rcx, r9
    rcx = v5546;

    // 0x1816a877a: mov r10, r9
    r10 = v5546;

    // 0x1816a879e: mov r10, r15
    r10 = v4889;

    // 0x1816a87a4: mov rbx, r11
    rbx = v5405;

    // 0x1816a87a7: neg rbx
    rbx = t164;

    // 0x1816a87b4: sub r8, r11
    r8 = t165;

    // 0x1816a87bf: imul r8, rsi
    r8 = v5625;

    // 0x1816a87d6: mov r10, r14
    r10 = v5459;

    // 0x1816a87d9: mov r15, r14
    r15 = v5459;

    // 0x1816a87dc: xor r10, r9
    r10 = v5666;

    // 0x1816a87e3: mov rcx, r10
    rcx = v5679;

    // 0x1816a87ea: mov r14, r10
    r14 = v5679;

    // 0x1816a881b: mov r14, r9
    r14 = v5742;

    // 0x1816a882c: mov r9, r15
    r9 = v5670;

    // 0x1816a882f: xor r9, rdx
    r9 = v5762;

    // 0x1816a8836: mov rcx, r9
    rcx = v5773;

    // 0x1816a883d: mov r10, r9
    r10 = v5773;

    // 0x1816a885e: mov r9, rbx
    r9 = v5615;

    // 0x1816a8861: sub r9, r8
    r9 = t166;

    // 0x1816a8864: add rsi, r9
    rsi = t167;

    // 0x1816a886b: add r8, rsi
    r8 = v5646;

    // 0x1816a8875: sub rbx, r8
    rbx = t168;

    // 0x1816a8882: mov r12, qword ptr [rbp - 0x60]
    r12 = v3700;

    // 0x1816a8886: mov r14, r12
    r14 = v5881;

    // 0x1816a8889: xor r14, r10
    r14 = v5879;

    // 0x1816a8890: mov rcx, r14
    rcx = v5892;

    // 0x1816a8897: mov r13, r14
    r13 = v5892;

    // 0x1816a88ab: add r8, rbx
    r8 = t169;

    // 0x1816a88bf: mov rbx, r12
    rbx = v5881;

    // 0x1816a88c2: xor rbx, r10
    rbx = v5942;

    // 0x1816a88c9: mov rcx, rbx
    rcx = v5953;

    // 0x1816a88d0: mov r14, rbx
    r14 = v5953;

    // 0x1816a88fb: mov r14, r12
    r14 = v5881;

    // 0x1816a88fe: xor r14, rbx
    r14 = v6009;

    // 0x1816a8905: mov rcx, r14
    rcx = v6020;

    // 0x1816a890c: mov r15, r14
    r15 = v6020;

    // 0x1816a892d: mov rax, qword ptr [rbp - 8]
    rax = v2796;

    // 0x1816a8933: mov rax, qword ptr [rbp - 0x40]
    rax = v3698;

    // 0x1816a8957: mov r14, r12
    r14 = v5881;

    // 0x1816a895a: mov rdx, r12
    rdx = v5881;

    // 0x1816a895d: xor r14, r10
    r14 = v6115;

    // 0x1816a8964: mov rcx, r14
    rcx = v6128;

    // 0x1816a896b: mov r15, r14
    r15 = v6128;

    // 0x1816a897f: mov r12, qword ptr [rbp - 0x58]
    r12 = v4213;

    // 0x1816a89ad: mov r14, rax
    r14 = v6213;

    // 0x1816a89ba: xor rdx, rdi
    rdx = v6222;

    // 0x1816a89c1: mov rcx, rdx
    rcx = v6231;

    // 0x1816a89c8: mov rbx, rdx
    rbx = v6231;

    // 0x1816a89dc: add rbx, r9
    rbx = t170;

    // 0x1816a89df: sub rbx, rsi
    rbx = v6278;

    // 0x1816a89e2: sub rbx, r8
    rbx = v6286;

    // 0x1816a89ef: add rax, rbx
    rax = t171;

    // 0x1816a89f2: add r11, qword ptr [rbp - 0xd0]
    r11 = t172;

    // 0x1816a89f9: add r11, qword ptr [rbp - 0xd8]
    r11 = t173;

    // 0x1816a8a00: add r11, r8
    r11 = v6320;

    // 0x1816a8a0d: add rcx, r11
    rcx = t174;

    // 0x1816a8a10: mov rdi, rcx
    rdi = v6338;

    // 0x1816a8a13: mov rsi, qword ptr [rbp - 8]
    rsi = v2796;

    // 0x1816a8a1f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4314;

    // 0x1816a8a2d: add rdi, rax
    rdi = v6346;

    // 0x1816a8a3e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3340;

    // 0x1816a8a42: imul rax, rdi
    rax = t175;

    // 0x1816a8a46: sub rax, rdx
    rax = t176;

    // 0x1816a8a49: mov r9, qword ptr [rbp - 0x28]
    r9 = v5255;

    // 0x1816a8a4d: imul rax, r9
    rax = v6407;

    // 0x1816a8a51: add rax, rdx
    rax = t177;

    // 0x1816a8a54: sub rdi, rax
    rdi = t178;

    // 0x1816a8a5e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4740;

    // 0x1816a8a65: mov rdx, rdi
    rdx = v6429;

    // 0x1816a8a68: mov r10, qword ptr [rbp - 0x50]
    r10 = v5299;

    // 0x1816a8a6c: imul rdx, r10
    rdx = t179;

    // 0x1816a8a70: sub rsi, rax
    rsi = t180;

    // 0x1816a8a73: sub rsi, rdx
    rsi = t181;

    // 0x1816a8a76: mov r15, qword ptr [rbp - 0x18]
    r15 = v5633;

    // 0x1816a8a7a: imul rsi, r15
    rsi = v6478;

    // 0x1816a8a7e: lea rcx, [rdx + rsi]
    rcx = t182;

    // 0x1816a8a82: mov r8, rsi
    r8 = v6488;

    // 0x1816a8a85: sub rdi, rcx
    rdi = t183;

    // 0x1816a8a88: add rcx, rax
    rcx = t184;

    // 0x1816a8a8b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3435;

    // 0x1816a8a8f: sub rsi, rax
    rsi = t185;

    // 0x1816a8a92: sub rsi, rdx
    rsi = t186;

    // 0x1816a8a95: sub rsi, r8
    rsi = t187;

    // 0x1816a8a98: mov rax, rdi
    rax = v6496;

    // 0x1816a8a9b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5742;

    // 0x1816a8aa3: add rcx, rax
    rcx = v6504;

    // 0x1816a8aa6: sub rsi, rax
    rsi = v6530;

    // 0x1816a8aa9: sub rdi, rax
    rdi = v6496;

    // 0x1816a8aac: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6089;

    // 0x1816a8ab7: add rcx, rsi
    rcx = v6546;

    // 0x1816a8aba: mov rax, rdi
    rax = v6562;

    // 0x1816a8abd: sub rax, rsi
    rax = v6584;

    // 0x1816a8ac4: mov r12, r14
    r12 = v6220;

    // 0x1816a8acb: add rax, rcx
    rax = v6576;

    // 0x1816a8adc: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3353;

    // 0x1816a8ae0: imul rcx, rdi
    rcx = t188;

    // 0x1816a8ae4: mov rax, qword ptr [rbp - 0x48]
    rax = v3392;

    // 0x1816a8ae8: sub rcx, rax
    rcx = t189;

    // 0x1816a8aeb: imul rcx, r9
    rcx = v6640;

    // 0x1816a8aef: mov r14, r9
    r14 = v6415;

    // 0x1816a8af2: add rax, rcx
    rax = t190;

    // 0x1816a8af5: sub rdi, rax
    rdi = t191;

    // 0x1816a8af8: mov r8, rax
    r8 = v6654;

    // 0x1816a8afb: mov rdx, r10
    rdx = v6464;

    // 0x1816a8afe: imul rdx, rdi
    rdx = t192;

    // 0x1816a8b02: add rcx, rdx
    rcx = t193;

    // 0x1816a8b05: neg rcx
    rcx = t194;

    // 0x1816a8b08: imul rcx, r15
    rcx = v6686;

    // 0x1816a8b0c: mov r9, r15
    r9 = v6486;

    // 0x1816a8b0f: lea rax, [rdx + rcx]
    rax = t195;

    // 0x1816a8b13: sub rdi, rax
    rdi = t196;

    // 0x1816a8b16: add rax, r8
    rax = t197;

    // 0x1816a8b19: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3405;

    // 0x1816a8b1d: sub rsi, r8
    rsi = t198;

    // 0x1816a8b32: add rsi, r8
    rsi = t199;

    // 0x1816a8b35: sub rsi, rdx
    rsi = t200;

    // 0x1816a8b38: sub rsi, rcx
    rsi = t201;

    // 0x1816a8b3b: mov rcx, r11
    rcx = v6540;

    // 0x1816a8b3e: mov r8, r11
    r8 = v6540;

    // 0x1816a8b45: sub rsi, rcx
    rsi = v6764;

    // 0x1816a8b52: add rdx, rsi
    rdx = t202;

    // 0x1816a8b55: add rax, rcx
    rax = v6710;

    // 0x1816a8b58: mov rsi, rdi
    rsi = v6702;

    // 0x1816a8b5b: sub rsi, rcx
    rsi = v6806;

    // 0x1816a8b62: add rax, rdx
    rax = v6798;

    // 0x1816a8b65: sub rsi, rdx
    rsi = v6808;

    // 0x1816a8b6c: add rsi, rax
    rsi = v6820;

    // 0x1816a8b73: mov r11, qword ptr [rbp - 0x38]
    r11 = v3366;

    // 0x1816a8b77: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3379;

    // 0x1816a8b7e: sub r11, rcx
    r11 = t203;

    // 0x1816a8b81: mov rax, r10
    rax = v6464;

    // 0x1816a8b84: or rax, r14
    rax = t204;

    // 0x1816a8b8b: imul rax, r11
    rax = t205;

    // 0x1816a8b8f: mov r15, qword ptr [rbp - 0x20]
    r15 = v3420;

    // 0x1816a8b93: xor r15, rcx
    r15 = t206;

    // 0x1816a8b9a: add rcx, rax
    rcx = t207;

    // 0x1816a8ba4: sub r15, rcx
    r15 = t208;

    // 0x1816a8ba7: imul r15, r9
    r15 = v6934;

    // 0x1816a8bab: add rax, r15
    rax = t209;

    // 0x1816a8bae: sub r11, rax
    r11 = t210;

    // 0x1816a8bb1: mov rdx, r11
    rdx = v6954;

    // 0x1816a8bb8: mov r11, qword ptr [rbp - 0x60]
    r11 = v3700;

    // 0x1816a8bbf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3461;

    // 0x1816a8bca: lea r10d, [r11 + rcx]
    r10 = t211;

    // 0x1816a8bce: mov r9, r11
    r9 = v6975;

    // 0x1816a8bd1: mov rsi, rcx
    rsi = v6979;

    // 0x1816a8bd4: mov r14d, r10d
    r14 = t211;

    // 0x1816a8bd7: sub r10d, eax
    r10 = t211;

    // 0x1816a8bda: mov rax, r11
    rax = v6975;

    // 0x1816a8be1: mov rdi, rcx
    rdi = v6979;

    // 0x1816a8be4: shr rdi, 0x1b
    rdi = t212;

    // 0x1816a8bea: mov r11, rdx
    r11 = v6962;

    // 0x1816a8bfd: and r14d, r8d
    r14 = t213;

    // 0x1816a8c00: and r10d, r8d
    r10 = t214;

    // 0x1816a8c03: mov rdx, rsi
    rdx = v7001;

    // 0x1816a8c06: shr rdx, 0x1c
    rdx = t215;

    // 0x1816a8c0a: mov rax, r9
    rax = v6999;

    // 0x1816a8c16: add eax, edx
    rax = t216;

    // 0x1816a8c1e: seta r9b
    r9 = t217;

    // 0x1816a8c2c: add eax, r9d
    rax = t218;

    // 0x1816a8c2f: mov r14d, eax
    r14 = t218;

    // 0x1816a8c32: sub eax, edi
    rax = t218;

    // 0x1816a8c34: sub eax, r13d
    rax = t218;

    // 0x1816a8c37: mov r12d, eax
    r12 = t218;

    // 0x1816a8c3a: shl rax, 0x1c
    rax = t219;

    // 0x1816a8c3e: or r10, rax
    r10 = t220;

    // 0x1816a8c41: mov r8, rsi
    r8 = v7001;

    // 0x1816a8c44: mov rcx, rsi
    rcx = v7001;

    // 0x1816a8c47: shr rcx, 0x37
    rcx = t221;

    // 0x1816a8c4b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3700;

    // 0x1816a8c4f: mov rax, rsi
    rax = v7195;

    // 0x1816a8c5d: and r14d, eax
    r14 = t222;

    // 0x1816a8c60: and r12d, eax
    r12 = t223;

    // 0x1816a8c63: shr r8, 0x38
    r8 = t224;

    // 0x1816a8c67: mov rax, rsi
    rax = v7195;

    // 0x1816a8c71: seta bl
    rbx = t225;

    // 0x1816a8c74: add edx, r9d
    rdx = t226;

    // 0x1816a8c7d: sete dl
    rdx = t227;

    // 0x1816a8c80: and r9b, dl
    r9 = t228;

    // 0x1816a8c83: or r9b, bl
    r9 = t229;

    // 0x1816a8c89: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x1816a8c90: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6380;

    // 0x1816a8c97: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6611;

    // 0x1816a8c9f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6840;

    // 0x1816a8ca7: seta dl
    rdx = t230;

    // 0x1816a8cb5: sete bl
    rbx = t231;

    // 0x1816a8cc1: add al, r8b
    rax = t232;

    // 0x1816a8cc4: add al, r9b
    rax = t233;

    // 0x1816a8cc7: sub al, r13b
    rax = t233;

    // 0x1816a8cca: movzx eax, al
    rax = t234;

    // 0x1816a8ccd: shl rax, 0x38
    rax = t235;

    // 0x1816a8cdb: and r10, rdi
    r10 = t236;

    // 0x1816a8cde: or r10, rax
    r10 = t237;

    // 0x1816a8ce5: add r15, qword ptr [rbp - 0x88]
    r15 = t238;

    // 0x1816a8cec: add r15, r11
    r15 = v7449;

    // 0x1816a8cef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6954;

    // 0x1816a8cf3: sub rcx, r11
    rcx = v7465;

    // 0x1816a8cf6: sub r10, r15
    r10 = t239;

    // 0x1816a8cf9: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6089;

    // 0x1816a8d04: sub rcx, r10
    rcx = v7467;

    // 0x1816a8d07: add r10, r15
    r10 = v7457;

    // 0x1816a8d0a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6220;

    // 0x1816a8d12: add r10, rcx
    r10 = v7497;

    // 0x1816a8d15: mov rdx, qword ptr [rbp - 8]
    rdx = v2796;

    // 0x1816a8d21: mov r9, qword ptr [rbp - 0x20]
    r9 = v3420;

    // 0x1816a8d25: shr r9, cl
    r9 = t240;

    // 0x1816a8d2f: mov r15, r14
    r15 = v7297;

    // 0x1816a8d32: mov r14, qword ptr [rbp - 0x100]
    r14 = v3407;

    // 0x1816a8d39: sub r14, r9
    r14 = t241;

    // 0x1816a8d3c: mov rax, r14
    rax = v7562;

    // 0x1816a8d3f: mov r13, qword ptr [rbp - 0x48]
    r13 = v6873;

    // 0x1816a8d43: imul rax, r13
    rax = t242;

    // 0x1816a8d47: add r9, rax
    r9 = t243;

    // 0x1816a8d4a: mov rcx, rdx
    rcx = v7519;

    // 0x1816a8d56: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3700;

    // 0x1816a8d5d: sub rdx, r9
    rdx = t244;

    // 0x1816a8d60: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7616;

    // 0x1816a8d65: add r9, rdx
    r9 = t245;

    // 0x1816a8d68: add rdx, rax
    rdx = t246;

    // 0x1816a8d6b: sub r14, rdx
    r14 = t247;

    // 0x1816a8d6e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3673;

    // 0x1816a8d7f: mov rcx, r14
    rcx = v7644;

    // 0x1816a8d87: mov r8, rdx
    r8 = v7652;

    // 0x1816a8d8a: mov r11, rdx
    r11 = v7652;

    // 0x1816a8d9c: mov r10, r8
    r10 = v7699;

    // 0x1816a8da3: or rax, r10
    rax = v7658;

    // 0x1816a8db1: sete bl
    rbx = t231;

    // 0x1816a8dc3: sub rax, r9
    rax = t248;

    // 0x1816a8dc6: sub rax, rcx
    rax = v7770;

    // 0x1816a8dc9: add rax, rdx
    rax = v7778;

    // 0x1816a8dcc: lea rdx, [r9 + rcx]
    rdx = v7628;

    // 0x1816a8dd0: mov rdi, r14
    rdi = v7644;

    // 0x1816a8dd3: sub rdi, rcx
    rdi = v7796;

    // 0x1816a8dda: mov r10, r12
    r10 = v7483;

    // 0x1816a8ddd: add rdx, rax
    rdx = v7794;

    // 0x1816a8de0: sub rdi, rax
    rdi = v7798;

    // 0x1816a8de7: add rdi, rdx
    rdi = v7812;

    // 0x1816a8df1: mov rax, qword ptr [rbp - 0xf8]
    rax = v3659;

    // 0x1816a8df8: sub rax, qword ptr [rbp - 0x68]
    rax = t249;

    // 0x1816a8dfc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4234;

    // 0x1816a8e03: sub rax, rdx
    rax = t250;

    // 0x1816a8e10: add rcx, rax
    rcx = t251;

    // 0x1816a8e13: mov rdi, r13
    rdi = v7572;

    // 0x1816a8e16: mov rax, qword ptr [rbp - 0xc8]
    rax = v3284;

    // 0x1816a8e1d: or rdi, rax
    rdi = t252;

    // 0x1816a8e20: imul rdi, rcx
    rdi = t253;

    // 0x1816a8e24: add rdx, rdi
    rdx = t254;

    // 0x1816a8e2e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4712;

    // 0x1816a8e35: sub r8, rdx
    r8 = t255;

    // 0x1816a8e42: add rdx, r8
    rdx = t256;

    // 0x1816a8e4f: imul r14, rax
    r14 = t257;

    // 0x1816a8e5d: add r11, r14
    r11 = t258;

    // 0x1816a8e60: imul r11, qword ptr [rbp - 0x28]
    r11 = v7943;

    // 0x1816a8e65: sub r14, r11
    r14 = t259;

    // 0x1816a8e72: add rax, r14
    rax = t260;

    // 0x1816a8e75: imul rax, qword ptr [rbp - 0x50]
    rax = t261;

    // 0x1816a8e7a: mov r12, rax
    r12 = v7973;

    // 0x1816a8e81: mov al, byte ptr [rbp - 0x38]
    rax = t262;

    // 0x1816a8e84: not al
    rax = t263;

    // 0x1816a8e86: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3420;

    // 0x1816a8e8a: mov r9, qword ptr [rbp - 0x70]
    r9 = v6897;

    // 0x1816a8e8e: sub rbx, r9
    rbx = t264;

    // 0x1816a8e99: mov rax, qword ptr [rbp - 0x18]
    rax = v5633;

    // 0x1816a8e9d: imul rdx, rax
    rdx = v7927;

    // 0x1816a8ea5: add rdi, rdx
    rdi = t265;

    // 0x1816a8ea8: sub rcx, rdi
    rcx = t266;

    // 0x1816a8eab: mov rdx, rcx
    rdx = v8040;

    // 0x1816a8eae: mov r8, qword ptr [rbp - 0x10]
    r8 = v5742;

    // 0x1816a8eb6: sub r14, r12
    r14 = t267;

    // 0x1816a8ec3: add r12, r14
    r12 = t268;

    // 0x1816a8ec6: imul r12, rax
    r12 = v8066;

    // 0x1816a8eca: sub r14, r12
    r14 = t269;

    // 0x1816a8ed7: add r13, r14
    r13 = t270;

    // 0x1816a8ede: mov rax, r10
    rax = v7810;

    // 0x1816a8ee1: or r8, r10
    r8 = v7810;

    // 0x1816a8ee4: mov r10, qword ptr [rbp - 0x118]
    r10 = v2944;

    // 0x1816a8eeb: or r10, r15
    r10 = v8008;

    // 0x1816a8eee: or r10, r8
    r10 = v8102;

    // 0x1816a8ef1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6220;

    // 0x1816a8ef5: or r10, rsi
    r10 = v8125;

    // 0x1816a8efc: add r10, r9
    r10 = v7996;

    // 0x1816a8eff: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x1816a8f0d: mov r10, qword ptr [rbp - 0x78]
    r10 = v6730;

    // 0x1816a8f11: sub r10, qword ptr [rbp - 0x90]
    r10 = t271;

    // 0x1816a8f18: sub r10, qword ptr [rbp - 0x20]
    r10 = t272;

    // 0x1816a8f1c: sub r10, rdx
    r10 = v8169;

    // 0x1816a8f29: add r9, r10
    r9 = t273;

    // 0x1816a8f2c: add rdi, qword ptr [rbp - 0xc0]
    rdi = t274;

    // 0x1816a8f33: sub rcx, rdx
    rcx = v8040;

    // 0x1816a8f36: add rdi, rdx
    rdi = v8195;

    // 0x1816a8f3d: mov r10, rax
    r10 = v8100;

    // 0x1816a8f40: sub rcx, r9
    rcx = v8203;

    // 0x1816a8f43: add rdi, r9
    rdi = v8211;

    // 0x1816a8f46: mov rax, rsi
    rax = v8125;

    // 0x1816a8f4d: add rdi, rcx
    rdi = v8233;

    // 0x1816a8f57: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3956;

    // 0x1816a8f5e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3448;

    // 0x1816a8f65: sub rdx, rcx
    rdx = t275;

    // 0x1816a8f68: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6873;

    // 0x1816a8f6c: imul rsi, rdx
    rsi = t276;

    // 0x1816a8f70: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4072;

    // 0x1816a8f77: sub rdi, rsi
    rdi = t277;

    // 0x1816a8f7a: imul rdi, qword ptr [rbp - 0x18]
    rdi = v8286;

    // 0x1816a8f7f: add rcx, rsi
    rcx = t278;

    // 0x1816a8f82: sub rdx, rsi
    rdx = t279;

    // 0x1816a8f85: add rcx, rdi
    rcx = t280;

    // 0x1816a8f88: sub rdx, rdi
    rdx = t281;

    // 0x1816a8f8b: or r8, rax
    r8 = v8241;

    // 0x1816a8f92: add rdx, rcx
    rdx = v8314;

    // 0x1816a8f9c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2865;

    // 0x1816a8fa3: or rcx, r15
    rcx = v8360;

    // 0x1816a8fa6: or rcx, rax
    rcx = v8362;

    // 0x1816a8fa9: mov rdi, rax
    rdi = v8241;

    // 0x1816a8fac: mov rax, qword ptr [rbp - 0xb0]
    rax = v3461;

    // 0x1816a8fb3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7431;

    // 0x1816a8fb7: sub rax, rdx
    rax = t282;

    // 0x1816a8fba: imul rax, rcx
    rax = v8382;

    // 0x1816a8fbe: add rax, rdx
    rax = t283;

    // 0x1816a8fd2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4996;

    // 0x1816a8fd9: sub rax, rcx
    rax = t284;

    // 0x1816a8fdc: imul rax, qword ptr [rbp - 0x28]
    rax = v8417;

    // 0x1816a8fe1: add rcx, qword ptr [rbp - 0xd0]
    rcx = t285;

    // 0x1816a8fe8: mov rdx, rcx
    rdx = v8429;

    // 0x1816a8ff5: add rcx, rdx
    rcx = t286;

    // 0x1816a8ff8: add rcx, rax
    rcx = t287;

    // 0x1816a9002: sub r14, r13
    r14 = v8078;

    // 0x1816a900f: add rax, r14
    rax = t288;

    // 0x1816a9016: sub r14, rax
    r14 = v8468;

    // 0x1816a9023: add rcx, r14
    rcx = t289;

    // 0x1816a902a: add r11, qword ptr [rbp - 0x110]
    r11 = t290;

    // 0x1816a9031: add r11, qword ptr [rbp - 8]
    r11 = t291;

    // 0x1816a9035: add r11, r12
    r11 = t292;

    // 0x1816a9038: add r11, r13
    r11 = v8528;

    // 0x1816a903b: add r11, rax
    r11 = v8536;

    // 0x1816a903e: add r11, rcx
    r11 = v8544;

    // 0x1816a904b: add rax, r11
    rax = t293;

    // 0x1816a904e: add rax, qword ptr [rbp - 0x58]
    rax = t294;

    // 0x1816a9052: mov r12, rbx
    r12 = v8146;

    // 0x1816a905c: pop rbp
    rbp = v2057;

    // 0x1803c7f12: mov rsp, r12
    rsp = v8578;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7312;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7325;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7511;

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
    r9 = v7832;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8138;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8247;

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
    rax = v8341;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8394;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005d0ce: mov r13, rdx
    r13 = v8622;

    // 0x18005d0d1: mov r15, rcx
    r15 = v8620;

    // 0x18005d0de: imul rdx, rax
    rdx = t295;

    // 0x18005d0e2: mov rsi, rdx
    rsi = v8794;

    // 0x18005d0e5: shr rsi, 0x20
    rsi = t296;

    // 0x18005d0e9: mov rcx, rdx
    rcx = v8794;

    // 0x18005d0ec: shr rcx, 0x3c
    rcx = t297;

    // 0x18005d0f0: shr rsi, cl
    rsi = t298;

    // 0x18005d0f8: xor rsi, rdx
    rsi = t299;

    // 0x18005d0fb: imul rsi, rax
    rsi = t300;

    // 0x18005d0ff: xor rsi, r13
    rsi = t301;

    // 0x18005d102: shl r9, 0x33
    r9 = t302;

    // 0x18005d106: or r9, qword ptr [rsp + 0xc8]
    r9 = t303;

    // 0x18005d113: mov rbx, qword ptr [r9]
    rbx = 0x0;

    // 0x18005d11a: mov bpl, 1
    rbp = t304;

    // 0x18005d130: movabs rdi, 0x7fffffffff
    rdi = 0x7fffffffff;

    // 0x18005d144: imul rax, rsi
    rax = t305;

    // 0x18005d152: xor r12, r13
    r12 = t306;

    // 0x18005d155: xor r12, rax
    r12 = t307;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    rbp = t308;

    // 0x18005d168: imul rax, rsi
    rax = t309;

    // 0x18005d173: sub r13, rax
    r13 = t310;

    // 0x18005d176: mov r14, rcx
    r14 = v8879;

    // 0x18005d179: lea rdx, [rcx + 0x20]
    rdx = 0x20;

    // 0x18005d17d: mov r8, r15
    r8 = v8790;

    // 0x18005d180: mov r9, r8
    r9 = v8952;

    // 0x18005d183: and r9, rdi
    r9 = t311;

    // 0x18005d186: shr r8, 0x27
    r8 = t312;

    // 0x18005d18a: mov rcx, r12
    rcx = v8920;

    // 0x18005d18d: call r13
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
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
    *(uint8_t*)0x7fff001fee7f = t320;
    *(uint8_t*)0x7fff001fee7e = t321;
    *(uint8_t*)0x7fff001fee7d = t322;
    *(uint8_t*)0x7fff001fee7c = t323;
    *(uint8_t*)0x7fff001fee7b = t324;
    *(uint8_t*)0x7fff001fee7a = t325;
    *(uint8_t*)0x7fff001fee79 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001feebf = t334;
    *(uint8_t*)0x7fff001feebe = t335;
    *(uint8_t*)0x7fff001feebd = t336;
    *(uint8_t*)0x7fff001feebc = t337;
    *(uint8_t*)0x7fff001feebb = t338;
    *(uint8_t*)0x7fff001feeba = t339;
    *(uint8_t*)0x7fff001feeb9 = t340;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t341;
    *(uint8_t*)0x7fff001feec6 = t342;
    *(uint8_t*)0x7fff001feec5 = t343;
    *(uint8_t*)0x7fff001feec4 = t344;
    *(uint8_t*)0x7fff001feec3 = t345;
    *(uint8_t*)0x7fff001feec2 = t346;
    *(uint8_t*)0x7fff001feec1 = t347;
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
    *(uint8_t*)0x7fff001feee7 = t348;
    *(uint8_t*)0x7fff001feee6 = t349;
    *(uint8_t*)0x7fff001feee5 = t350;
    *(uint8_t*)0x7fff001feee4 = t351;
    *(uint8_t*)0x7fff001feee3 = t352;
    *(uint8_t*)0x7fff001feee2 = t353;
    *(uint8_t*)0x7fff001feee1 = t354;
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
    *(uint8_t*)0x7fff001feeff = t355;
    *(uint8_t*)0x7fff001feefe = t356;
    *(uint8_t*)0x7fff001feefd = t357;
    *(uint8_t*)0x7fff001feefc = t358;
    *(uint8_t*)0x7fff001feefb = t359;
    *(uint8_t*)0x7fff001feefa = t360;
    *(uint8_t*)0x7fff001feef9 = t361;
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
    *(uint8_t*)0x7fff001fef0f = t362;
    *(uint8_t*)0x7fff001fef0e = t363;
    *(uint8_t*)0x7fff001fef0d = t364;
    *(uint8_t*)0x7fff001fef0c = t365;
    *(uint8_t*)0x7fff001fef0b = t366;
    *(uint8_t*)0x7fff001fef0a = t367;
    *(uint8_t*)0x7fff001fef09 = t368;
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
    *(uint8_t*)0x7fff001fef37 = t369;
    *(uint8_t*)0x7fff001fef36 = t370;
    *(uint8_t*)0x7fff001fef35 = t371;
    *(uint8_t*)0x7fff001fef34 = t372;
    *(uint8_t*)0x7fff001fef33 = t373;
    *(uint8_t*)0x7fff001fef32 = t374;
    *(uint8_t*)0x7fff001fef31 = t375;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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
    *(uint8_t*)0x7fff001fef7f = t383;
    *(uint8_t*)0x7fff001fef7e = t384;
    *(uint8_t*)0x7fff001fef7d = t385;
    *(uint8_t*)0x7fff001fef7c = t386;
    *(uint8_t*)0x7fff001fef7b = t387;
    *(uint8_t*)0x7fff001fef7a = t388;
    *(uint8_t*)0x7fff001fef79 = t389;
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
    *(uint8_t*)0x7fff001fefbf = t390;
    *(uint8_t*)0x7fff001fefbe = t391;
    *(uint8_t*)0x7fff001fefbd = t392;
    *(uint8_t*)0x7fff001fefbc = t393;
    *(uint8_t*)0x7fff001fefbb = t394;
    *(uint8_t*)0x7fff001fefba = t395;
    *(uint8_t*)0x7fff001fefb9 = t396;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039fc9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809c8b6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809c8b7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816a7ed9: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816a7ef9: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2796;

    // 0x1816a7f33: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd5c20b299c3a222d;

    // 0x1816a7f3a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2865;

    // 0x1816a7f4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd5c20b299c3a222e;

    // 0x1816a7f61: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9fa16423efd157c;

    // 0x1816a7f68: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2914;

    // 0x1816a7f78: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9fa16423efd157b;

    // 0x1816a7f7f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2944;

    // 0x1816a800e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t397;
    *(uint8_t*)0x7fff001fee1e = t398;
    *(uint8_t*)0x7fff001fee1d = t399;
    *(uint8_t*)0x7fff001fee1c = t400;
    *(uint8_t*)0x7fff001fee1b = t401;
    *(uint8_t*)0x7fff001fee1a = t402;
    *(uint8_t*)0x7fff001fee19 = t403;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1816a8037: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t404;
    *(uint8_t*)0x7fff001fee0e = t405;
    *(uint8_t*)0x7fff001fee0d = t406;
    *(uint8_t*)0x7fff001fee0c = t407;
    *(uint8_t*)0x7fff001fee0b = t408;
    *(uint8_t*)0x7fff001fee0a = t409;
    *(uint8_t*)0x7fff001fee09 = t410;
    *(uint64_t*)0x7fff001fee08 = v3095;

    // 0x1816a8086: cmp r10, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x1816a8093: and r8d, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1816a8096: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t413;
    *(uint8_t*)0x7fff001fed6e = t414;
    *(uint8_t*)0x7fff001fed6d = t415;
    *(uint8_t*)0x7fff001fed6c = t416;
    *(uint8_t*)0x7fff001fed6b = t417;
    *(uint8_t*)0x7fff001fed6a = t418;
    *(uint8_t*)0x7fff001fed69 = t419;
    *(uint64_t*)0x7fff001fed68 = v3284;

    // 0x1816a80b0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t420;
    *(uint8_t*)0x7fff001fed26 = t421;
    *(uint8_t*)0x7fff001fed25 = t422;
    *(uint8_t*)0x7fff001fed24 = t423;
    *(uint8_t*)0x7fff001fed23 = t424;
    *(uint8_t*)0x7fff001fed22 = t425;
    *(uint8_t*)0x7fff001fed21 = t426;
    *(uint64_t*)0x7fff001fed20 = v3308;

    // 0x1816a80bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xd0;
    *(uint8_t*)0x7fff001fed66 = 0x92;
    *(uint8_t*)0x7fff001fed65 = 0xa8;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x45;
    *(uint8_t*)0x7fff001fed62 = 0x83;
    *(uint8_t*)0x7fff001fed61 = 0xca;
    *(uint64_t*)0x7fff001fed60 = v3327;

    // 0x1816a80c7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v3340;

    // 0x1816a80d0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t434;
    *(uint8_t*)0x7fff001fee06 = t435;
    *(uint8_t*)0x7fff001fee05 = t436;
    *(uint8_t*)0x7fff001fee04 = t437;
    *(uint8_t*)0x7fff001fee03 = t438;
    *(uint8_t*)0x7fff001fee02 = t439;
    *(uint8_t*)0x7fff001fee01 = t440;
    *(uint64_t*)0x7fff001fee00 = v3353;

    // 0x1816a80dc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t441;
    *(uint8_t*)0x7fff001fedfe = t442;
    *(uint8_t*)0x7fff001fedfd = t443;
    *(uint8_t*)0x7fff001fedfc = t444;
    *(uint8_t*)0x7fff001fedfb = t445;
    *(uint8_t*)0x7fff001fedfa = t446;
    *(uint8_t*)0x7fff001fedf9 = t447;
    *(uint64_t*)0x7fff001fedf8 = v3366;

    // 0x1816a80e8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t448;
    *(uint8_t*)0x7fff001fedae = t449;
    *(uint8_t*)0x7fff001fedad = t450;
    *(uint8_t*)0x7fff001fedac = t451;
    *(uint8_t*)0x7fff001fedab = t452;
    *(uint8_t*)0x7fff001fedaa = t453;
    *(uint8_t*)0x7fff001feda9 = t454;
    *(uint64_t*)0x7fff001feda8 = v3379;

    // 0x1816a80f7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t455;
    *(uint8_t*)0x7fff001fedee = t456;
    *(uint8_t*)0x7fff001feded = t457;
    *(uint8_t*)0x7fff001fedec = t458;
    *(uint8_t*)0x7fff001fedeb = t459;
    *(uint8_t*)0x7fff001fedea = t460;
    *(uint8_t*)0x7fff001fede9 = t461;
    *(uint64_t*)0x7fff001fede8 = v3392;

    // 0x1816a810b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t462;
    *(uint8_t*)0x7fff001fed36 = t463;
    *(uint8_t*)0x7fff001fed35 = t464;
    *(uint8_t*)0x7fff001fed34 = t465;
    *(uint8_t*)0x7fff001fed33 = t466;
    *(uint8_t*)0x7fff001fed32 = t467;
    *(uint8_t*)0x7fff001fed31 = t468;
    *(uint64_t*)0x7fff001fed30 = v3407;

    // 0x1816a811a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t469;
    *(uint8_t*)0x7fff001fee16 = t470;
    *(uint8_t*)0x7fff001fee15 = t471;
    *(uint8_t*)0x7fff001fee14 = t472;
    *(uint8_t*)0x7fff001fee13 = t473;
    *(uint8_t*)0x7fff001fee12 = t474;
    *(uint8_t*)0x7fff001fee11 = t475;
    *(uint64_t*)0x7fff001fee10 = v3420;

    // 0x1816a812e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t476;
    *(uint8_t*)0x7fff001fedbe = t477;
    *(uint8_t*)0x7fff001fedbd = t478;
    *(uint8_t*)0x7fff001fedbc = t479;
    *(uint8_t*)0x7fff001fedbb = t480;
    *(uint8_t*)0x7fff001fedba = t481;
    *(uint8_t*)0x7fff001fedb9 = t482;
    *(uint64_t*)0x7fff001fedb8 = v3435;

    // 0x1816a813a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3448;

    // 0x1816a8149: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t483;
    *(uint8_t*)0x7fff001fed86 = t484;
    *(uint8_t*)0x7fff001fed85 = t485;
    *(uint8_t*)0x7fff001fed84 = t486;
    *(uint8_t*)0x7fff001fed83 = t487;
    *(uint8_t*)0x7fff001fed82 = t488;
    *(uint8_t*)0x7fff001fed81 = t489;
    *(uint64_t*)0x7fff001fed80 = v3461;

    // 0x1816a815a: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x60;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x4;
    *(uint64_t*)0x600000000408 = v2794;

    // 0x1816a8165: mov qword ptr [rcx + r14], r14
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x60;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x4;
    *(uint64_t*)0x600000000400 = v2794;

    // 0x1816a8169: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1816a81a5: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x60;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x4;
    *(uint64_t*)0x600000000410 = v2794;

    // 0x1816a820c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3673;

    // 0x1816a8221: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1816a8242: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfeb5abb29f204dc;

    // 0x1816a8252: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3405;

    // 0x1816a8276: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3741;

    // 0x1816a82b4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3698;

    // 0x1816a82c1: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t490;
    *(uint8_t*)0x7fff001fed3e = t491;
    *(uint8_t*)0x7fff001fed3d = t492;
    *(uint8_t*)0x7fff001fed3c = t493;
    *(uint8_t*)0x7fff001fed3b = t494;
    *(uint8_t*)0x7fff001fed3a = t495;
    *(uint8_t*)0x7fff001fed39 = t496;
    *(uint64_t*)0x7fff001fed38 = v3659;

    // 0x1816a82cf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3700;

    // 0x1816a8302: or ebx, edi
    *(bytes<0>*)<sym> = t497;

    // 0x1816a8304: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a8307: adc r9d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x1816a830d: cmp rdx, r15
    *(bytes<0>*)<sym> = v3974;

    // 0x1816a8310: sbb r9d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1816a831a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t499;
    *(uint8_t*)0x7fff001fed9e = t500;
    *(uint8_t*)0x7fff001fed9d = t501;
    *(uint8_t*)0x7fff001fed9c = t502;
    *(uint8_t*)0x7fff001fed9b = t503;
    *(uint8_t*)0x7fff001fed9a = t504;
    *(uint8_t*)0x7fff001fed99 = t505;
    *(uint64_t*)0x7fff001fed98 = v3956;

    // 0x1816a8324: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t506;
    *(uint8_t*)0x7fff001fed2e = t507;
    *(uint8_t*)0x7fff001fed2d = t508;
    *(uint8_t*)0x7fff001fed2c = t509;
    *(uint8_t*)0x7fff001fed2b = t510;
    *(uint8_t*)0x7fff001fed2a = t511;
    *(uint8_t*)0x7fff001fed29 = t512;
    *(uint64_t*)0x7fff001fed28 = v4072;

    // 0x1816a8394: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4213;

    // 0x1816a83a5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4234;

    // 0x1816a83c2: or eax, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1816a83c4: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t514;

    // 0x1816a83d1: sub r9d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1816a83e7: and ecx, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x1816a83ea: and r9d, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x1816a83fd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x48;
    *(uint8_t*)0x7fff001fed76 = 0xc9;
    *(uint8_t*)0x7fff001fed75 = 0xe1;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x5c;
    *(uint8_t*)0x7fff001fed72 = 0xfa;
    *(uint8_t*)0x7fff001fed71 = 0xcb;
    *(uint64_t*)0x7fff001fed70 = v4314;

    // 0x1816a840e: lea r10d, [rdi + rbx]
    *(bytes<0>*)<sym> = t518;

    // 0x1816a8412: or edi, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1816a8416: cmp edx, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1816a841e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1816a8424: add r10d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1816a842a: and ecx, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x1816a842d: sub r10d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x1816a8430: sub r10d, edx
    *(bytes<0>*)<sym> = t525;

    // 0x1816a8433: and r8d, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x1816a844b: or r11d, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x1816a8450: cmp r14d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x1816a8456: add ebx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x1816a845b: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t530;

    // 0x1816a8465: and r14d, esi
    *(bytes<0>*)<sym> = t531;

    // 0x1816a8468: or r14d, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1816a846d: cmp r8d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1816a847d: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff02f = t534;
    *(uint8_t*)0x7fff001ff02e = t535;
    *(uint8_t*)0x7fff001ff02d = t536;
    *(uint8_t*)0x7fff001ff02c = t537;
    *(uint8_t*)0x7fff001ff02b = t538;
    *(uint8_t*)0x7fff001ff02a = t539;
    *(uint8_t*)0x7fff001ff029 = t540;
    *(uint64_t*)0x7fff001ff028 = v4304;

    // 0x1816a8481: add edi, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1816a8483: neg edi
    *(bytes<0>*)<sym> = t542;

    // 0x1816a8487: test edi, 0xffffff
    *(bytes<0>*)<sym> = t543;

    // 0x1816a8490: and ecx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x1816a8492: or ecx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1816a8494: add ecx, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x1816a8497: add r13d, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x1816a849a: add r13d, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x1816a849d: sub r13d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1816a84c5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc;
    *(uint8_t*)0x7fff001fed4e = 0xdd;
    *(uint8_t*)0x7fff001fed4d = 0x2f;
    *(uint8_t*)0x7fff001fed4c = 0x5a;
    *(uint8_t*)0x7fff001fed4b = 0xc5;
    *(uint8_t*)0x7fff001fed4a = 0xf6;
    *(uint8_t*)0x7fff001fed49 = 0x82;
    *(uint64_t*)0x7fff001fed48 = v4712;

    // 0x1816a84dd: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4740;

    // 0x1816a8515: or ebx, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x1816a8518: cmp rsi, rax
    *(bytes<0>*)<sym> = t551;

    // 0x1816a851b: adc edi, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x1816a8521: cmp rsi, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x1816a8524: sbb edi, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x1816a8596: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t555;
    *(uint8_t*)0x7fff001fed56 = t556;
    *(uint8_t*)0x7fff001fed55 = t557;
    *(uint8_t*)0x7fff001fed54 = t558;
    *(uint8_t*)0x7fff001fed53 = t559;
    *(uint8_t*)0x7fff001fed52 = t560;
    *(uint8_t*)0x7fff001fed51 = t561;
    *(uint64_t*)0x7fff001fed50 = v4996;

    // 0x1816a867d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5255;

    // 0x1816a869d: and ecx, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x1816a86a3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t563;
    *(uint8_t*)0x7fff001fede6 = t564;
    *(uint8_t*)0x7fff001fede5 = t565;
    *(uint8_t*)0x7fff001fede4 = t566;
    *(uint8_t*)0x7fff001fede3 = t567;
    *(uint8_t*)0x7fff001fede2 = t568;
    *(uint8_t*)0x7fff001fede1 = t569;
    *(uint64_t*)0x7fff001fede0 = v5299;

    // 0x1816a87bb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5633;

    // 0x1816a8808: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x86f736d5f26876bc;

    // 0x1816a881e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5742;

    // 0x1816a886e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t570;
    *(uint8_t*)0x7fff001fed5e = t571;
    *(uint8_t*)0x7fff001fed5d = t572;
    *(uint8_t*)0x7fff001fed5c = t573;
    *(uint8_t*)0x7fff001fed5b = t574;
    *(uint8_t*)0x7fff001fed5a = t575;
    *(uint8_t*)0x7fff001fed59 = t576;
    *(uint64_t*)0x7fff001fed58 = v5852;

    // 0x1816a893c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6089;

    // 0x1816a8983: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff027 = t577;
    *(uint8_t*)0x7fff001ff026 = t578;
    *(uint8_t*)0x7fff001ff025 = t579;
    *(uint8_t*)0x7fff001ff024 = t580;
    *(uint8_t*)0x7fff001ff023 = t581;
    *(uint8_t*)0x7fff001ff022 = t582;
    *(uint8_t*)0x7fff001ff021 = t583;
    *(uint64_t*)0x7fff001ff020 = v4895;

    // 0x1816a899d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd270e1ae2f15d0b2;

    // 0x1816a8a30: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t584;
    *(uint8_t*)0x7fff001fedde = t585;
    *(uint8_t*)0x7fff001feddd = t586;
    *(uint8_t*)0x7fff001feddc = t587;
    *(uint8_t*)0x7fff001feddb = t588;
    *(uint8_t*)0x7fff001fedda = t589;
    *(uint8_t*)0x7fff001fedd9 = t590;
    *(uint64_t*)0x7fff001fedd8 = v6380;

    // 0x1816a8ac7: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6220;

    // 0x1816a8ace: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t591;
    *(uint8_t*)0x7fff001fedb6 = t592;
    *(uint8_t*)0x7fff001fedb5 = t593;
    *(uint8_t*)0x7fff001fedb4 = t594;
    *(uint8_t*)0x7fff001fedb3 = t595;
    *(uint8_t*)0x7fff001fedb2 = t596;
    *(uint8_t*)0x7fff001fedb1 = t597;
    *(uint64_t*)0x7fff001fedb0 = v6611;

    // 0x1816a8b2e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xce;
    *(uint8_t*)0x7fff001fedbe = 0xea;
    *(uint8_t*)0x7fff001fedbd = 0x56;
    *(uint8_t*)0x7fff001fedbc = 0x51;
    *(uint8_t*)0x7fff001fedbb = 0xa6;
    *(uint8_t*)0x7fff001fedba = 0xa4;
    *(uint8_t*)0x7fff001fedb9 = 0xa1;
    *(uint64_t*)0x7fff001fedb8 = v6730;

    // 0x1816a8b6f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t598;
    *(uint8_t*)0x7fff001fee06 = t599;
    *(uint8_t*)0x7fff001fee05 = t600;
    *(uint8_t*)0x7fff001fee04 = t601;
    *(uint8_t*)0x7fff001fee03 = t602;
    *(uint8_t*)0x7fff001fee02 = t603;
    *(uint8_t*)0x7fff001fee01 = t604;
    *(uint64_t*)0x7fff001fee00 = v6840;

    // 0x1816a8b87: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t605;
    *(uint8_t*)0x7fff001fedee = t606;
    *(uint8_t*)0x7fff001feded = t607;
    *(uint8_t*)0x7fff001fedec = t608;
    *(uint8_t*)0x7fff001fedeb = t609;
    *(uint8_t*)0x7fff001fedea = t610;
    *(uint8_t*)0x7fff001fede9 = t611;
    *(uint64_t*)0x7fff001fede8 = v6873;

    // 0x1816a8b96: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t612;
    *(uint8_t*)0x7fff001fedc6 = t613;
    *(uint8_t*)0x7fff001fedc5 = t614;
    *(uint8_t*)0x7fff001fedc4 = t615;
    *(uint8_t*)0x7fff001fedc3 = t616;
    *(uint8_t*)0x7fff001fedc2 = t617;
    *(uint8_t*)0x7fff001fedc1 = t618;
    *(uint64_t*)0x7fff001fedc0 = v6897;

    // 0x1816a8b9d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t619;
    *(uint8_t*)0x7fff001fedae = t620;
    *(uint8_t*)0x7fff001fedad = t621;
    *(uint8_t*)0x7fff001fedac = t622;
    *(uint8_t*)0x7fff001fedab = t623;
    *(uint8_t*)0x7fff001fedaa = t624;
    *(uint8_t*)0x7fff001feda9 = t625;
    *(uint64_t*)0x7fff001feda8 = v6915;

    // 0x1816a8bb4: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t626;
    *(uint8_t*)0x7fff001fedfe = t627;
    *(uint8_t*)0x7fff001fedfd = t628;
    *(uint8_t*)0x7fff001fedfc = t629;
    *(uint8_t*)0x7fff001fedfb = t630;
    *(uint8_t*)0x7fff001fedfa = t631;
    *(uint8_t*)0x7fff001fedf9 = t632;
    *(uint64_t*)0x7fff001fedf8 = v6954;

    // 0x1816a8bca: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t633;

    // 0x1816a8bfd: and r14d, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x1816a8c00: and r10d, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x1816a8c16: add eax, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1816a8c1b: cmp ecx, r14d
    *(bytes<0>*)<sym> = t636;

    // 0x1816a8c25: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a8c2c: add eax, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x1816a8c5d: and r14d, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1816a8c60: and r12d, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1816a8c6e: cmp ebx, r14d
    *(bytes<0>*)<sym> = t639;

    // 0x1816a8c74: add edx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x1816a8c77: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t641;

    // 0x1816a8c86: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a8c94: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = t642;
    *(uint8_t*)0x7fff001fee46 = t643;
    *(uint8_t*)0x7fff001fee45 = t644;
    *(uint8_t*)0x7fff001fee44 = t645;
    *(uint8_t*)0x7fff001fee43 = t646;
    *(uint8_t*)0x7fff001fee42 = t647;
    *(uint8_t*)0x7fff001fee41 = t648;
    *(uint64_t*)0x7fff001fee40 = v7299;

    // 0x1816a8c9b: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t649;
    *(uint8_t*)0x7fff001fee7e = t650;
    *(uint8_t*)0x7fff001fee7d = t651;
    *(uint8_t*)0x7fff001fee7c = t652;
    *(uint8_t*)0x7fff001fee7b = t653;
    *(uint8_t*)0x7fff001fee7a = t654;
    *(uint8_t*)0x7fff001fee79 = t655;
    *(uint64_t*)0x7fff001fee78 = v7312;

    // 0x1816a8ca3: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t656;
    *(uint8_t*)0x7fff001feebe = t657;
    *(uint8_t*)0x7fff001feebd = t658;
    *(uint8_t*)0x7fff001feebc = t659;
    *(uint8_t*)0x7fff001feebb = t660;
    *(uint8_t*)0x7fff001feeba = t661;
    *(uint8_t*)0x7fff001feeb9 = t662;
    *(uint64_t*)0x7fff001feeb8 = v7325;

    // 0x1816a8caf: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a8cca: movzx eax, al
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x1816a8ce1: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t665;
    *(uint8_t*)0x7fff001fee06 = t666;
    *(uint8_t*)0x7fff001fee05 = t667;
    *(uint8_t*)0x7fff001fee04 = t668;
    *(uint8_t*)0x7fff001fee03 = t669;
    *(uint8_t*)0x7fff001fee02 = t670;
    *(uint8_t*)0x7fff001fee01 = t671;
    *(uint64_t*)0x7fff001fee00 = v7431;

    // 0x1816a8d28: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t672;
    *(uint8_t*)0x7fff001feec6 = t673;
    *(uint8_t*)0x7fff001feec5 = t674;
    *(uint8_t*)0x7fff001feec4 = t675;
    *(uint8_t*)0x7fff001feec3 = t676;
    *(uint8_t*)0x7fff001feec2 = t677;
    *(uint8_t*)0x7fff001feec1 = t678;
    *(uint64_t*)0x7fff001feec0 = v7511;

    // 0x1816a8d93: cmp eax, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a8daa: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a8dea: mov qword ptr [r15 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t679;
    *(uint8_t*)0x7fff001fef0e = t680;
    *(uint8_t*)0x7fff001fef0d = t681;
    *(uint8_t*)0x7fff001fef0c = t682;
    *(uint8_t*)0x7fff001fef0b = t683;
    *(uint8_t*)0x7fff001fef0a = t684;
    *(uint8_t*)0x7fff001fef09 = t685;
    *(uint64_t*)0x7fff001fef08 = v7832;

    // 0x1816a8e27: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t686;
    *(uint8_t*)0x7fff001feda6 = t687;
    *(uint8_t*)0x7fff001feda5 = t688;
    *(uint8_t*)0x7fff001feda4 = t689;
    *(uint8_t*)0x7fff001feda3 = t690;
    *(uint8_t*)0x7fff001feda2 = t691;
    *(uint8_t*)0x7fff001feda1 = t692;
    *(uint64_t*)0x7fff001feda0 = v7896;

    // 0x1816a8e7d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t693;
    *(uint8_t*)0x7fff001fee2e = t694;
    *(uint8_t*)0x7fff001fee2d = t695;
    *(uint8_t*)0x7fff001fee2c = t696;
    *(uint8_t*)0x7fff001fee2b = t697;
    *(uint8_t*)0x7fff001fee2a = t698;
    *(uint8_t*)0x7fff001fee29 = t699;
    *(uint64_t*)0x7fff001fee28 = v7973;

    // 0x1816a8ea1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t700;
    *(uint8_t*)0x7fff001fee16 = t701;
    *(uint8_t*)0x7fff001fee15 = t702;
    *(uint8_t*)0x7fff001fee14 = t703;
    *(uint8_t*)0x7fff001fee13 = t704;
    *(uint8_t*)0x7fff001fee12 = t705;
    *(uint8_t*)0x7fff001fee11 = t706;
    *(uint64_t*)0x7fff001fee10 = v8017;

    // 0x1816a8f06: mov qword ptr [rbx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t707;
    *(uint8_t*)0x7fff001fef36 = t708;
    *(uint8_t*)0x7fff001fef35 = t709;
    *(uint8_t*)0x7fff001fef34 = t710;
    *(uint8_t*)0x7fff001fef33 = t711;
    *(uint8_t*)0x7fff001fef32 = t712;
    *(uint8_t*)0x7fff001fef31 = t713;
    *(uint64_t*)0x7fff001fef30 = v8138;

    // 0x1816a8f50: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t714;
    *(uint8_t*)0x7fff001fef66 = t715;
    *(uint8_t*)0x7fff001fef65 = t716;
    *(uint8_t*)0x7fff001fef64 = t717;
    *(uint8_t*)0x7fff001fef63 = t718;
    *(uint8_t*)0x7fff001fef62 = t719;
    *(uint8_t*)0x7fff001fef61 = t720;
    *(uint64_t*)0x7fff001fef60 = v8247;

    // 0x1816a8f95: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v8341;

    // 0x1816a8fc1: mov qword ptr [rbx + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t728;
    *(uint8_t*)0x7fff001fefbe = t729;
    *(uint8_t*)0x7fff001fefbd = t730;
    *(uint8_t*)0x7fff001fefbc = t731;
    *(uint8_t*)0x7fff001fefbb = t732;
    *(uint8_t*)0x7fff001fefba = t733;
    *(uint8_t*)0x7fff001fefb9 = t734;
    *(uint64_t*)0x7fff001fefb8 = v8394;

    // 0x1816a8ffb: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t735;
    *(uint8_t*)0x7fff001fefde = t736;
    *(uint8_t*)0x7fff001fefdd = t737;
    *(uint8_t*)0x7fff001fefdc = t738;
    *(uint8_t*)0x7fff001fefdb = t739;
    *(uint8_t*)0x7fff001fefda = t740;
    *(uint8_t*)0x7fff001fefd9 = t741;
    *(uint64_t*)0x7fff001fefd8 = v8449;

    // 0x1803c7f15: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7f1a;

    // 0x1803c7f22: call 0x18005d0be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x1803c7f27;

    // 0x18005d0be: push r15
    *(uint8_t*)0x7fff001feff7 = t742;
    *(uint8_t*)0x7fff001feff6 = t743;
    *(uint8_t*)0x7fff001feff5 = t744;
    *(uint8_t*)0x7fff001feff4 = t745;
    *(uint8_t*)0x7fff001feff3 = t746;
    *(uint8_t*)0x7fff001feff2 = t747;
    *(uint8_t*)0x7fff001feff1 = t748;
    *(uint64_t*)0x7fff001feff0 = v8628;

    // 0x18005d0c0: push r14
    *(uint8_t*)0x7fff001fefef = t749;
    *(uint8_t*)0x7fff001fefee = t750;
    *(uint8_t*)0x7fff001fefed = t751;
    *(uint8_t*)0x7fff001fefec = t752;
    *(uint8_t*)0x7fff001fefeb = t753;
    *(uint8_t*)0x7fff001fefea = t754;
    *(uint8_t*)0x7fff001fefe9 = t755;
    *(uint64_t*)0x7fff001fefe8 = v8632;

    // 0x18005d0c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t756;
    *(uint8_t*)0x7fff001fefe6 = t757;
    *(uint8_t*)0x7fff001fefe5 = t758;
    *(uint8_t*)0x7fff001fefe4 = t759;
    *(uint8_t*)0x7fff001fefe3 = t760;
    *(uint8_t*)0x7fff001fefe2 = t761;
    *(uint8_t*)0x7fff001fefe1 = t762;
    *(uint64_t*)0x7fff001fefe0 = v8652;

    // 0x18005d0c4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8642;

    // 0x18005d0c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t763;
    *(uint8_t*)0x7fff001fefd6 = t764;
    *(uint8_t*)0x7fff001fefd5 = t765;
    *(uint8_t*)0x7fff001fefd4 = t766;
    *(uint8_t*)0x7fff001fefd3 = t767;
    *(uint8_t*)0x7fff001fefd2 = t768;
    *(uint8_t*)0x7fff001fefd1 = t769;
    *(uint64_t*)0x7fff001fefd0 = v8648;

    // 0x18005d0c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t770;
    *(uint8_t*)0x7fff001fefce = t771;
    *(uint8_t*)0x7fff001fefcd = t772;
    *(uint8_t*)0x7fff001fefcc = t773;
    *(uint8_t*)0x7fff001fefcb = t774;
    *(uint8_t*)0x7fff001fefca = t775;
    *(uint8_t*)0x7fff001fefc9 = t776;
    *(uint64_t*)0x7fff001fefc8 = v8606;

    // 0x18005d0c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t777;
    *(uint8_t*)0x7fff001fefc6 = t778;
    *(uint8_t*)0x7fff001fefc5 = t779;
    *(uint8_t*)0x7fff001fefc4 = t780;
    *(uint8_t*)0x7fff001fefc3 = t781;
    *(uint8_t*)0x7fff001fefc2 = t782;
    *(uint8_t*)0x7fff001fefc1 = t783;
    *(uint64_t*)0x7fff001fefc0 = v8662;

    // 0x18005d0c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t784;
    *(uint8_t*)0x7fff001fefbe = t785;
    *(uint8_t*)0x7fff001fefbd = t786;
    *(uint8_t*)0x7fff001fefbc = t787;
    *(uint8_t*)0x7fff001fefbb = t788;
    *(uint8_t*)0x7fff001fefba = t789;
    *(uint8_t*)0x7fff001fefb9 = t790;
    *(uint64_t*)0x7fff001fefb8 = v8640;

    // 0x18005d0f3: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fefb7 = t791;
    *(uint8_t*)0x7fff001fefb6 = t792;
    *(uint8_t*)0x7fff001fefb5 = t793;
    *(uint8_t*)0x7fff001fefb4 = t794;
    *(uint8_t*)0x7fff001fefb3 = t795;
    *(uint8_t*)0x7fff001fefb2 = t796;
    *(uint8_t*)0x7fff001fefb1 = t797;
    *(uint64_t*)0x7fff001fefb0 = v8612;

    // 0x18005d10e: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fef97 = t798;
    *(uint8_t*)0x7fff001fef96 = t799;
    *(uint8_t*)0x7fff001fef95 = t800;
    *(uint8_t*)0x7fff001fef94 = t801;
    *(uint8_t*)0x7fff001fef93 = t802;
    *(uint8_t*)0x7fff001fef92 = t803;
    *(uint8_t*)0x7fff001fef91 = t804;
    *(uint64_t*)0x7fff001fef90 = v8859;

    // 0x18005d11d: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005d121: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = t805;
    *(uint8_t*)0x7fff001fef9e = t806;
    *(uint8_t*)0x7fff001fef9d = t807;
    *(uint8_t*)0x7fff001fef9c = t808;
    *(uint8_t*)0x7fff001fef9b = t809;
    *(uint8_t*)0x7fff001fef9a = t810;
    *(uint8_t*)0x7fff001fef99 = t811;
    *(uint64_t*)0x7fff001fef98 = v8788;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    *(bytes<0>*)<sym> = t812;

    // 0x18005d18d: call r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xd1;
    *(uint64_t*)0x7fff001fef58 = 0x18005d190;

    // 0xab9caf17ef6f4880: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xab9caf17ef6f4882: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xab9caf17ef6f4884: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xab9caf17ef6f4886: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xab9caf17ef6f4888: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xab9caf17ef6f488a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xab9caf17ef6f488c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xab9caf17ef6f488e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xab9caf17ef6f4890: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xab9caf17ef6f4892: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xab9caf17ef6f4894: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xab9caf17ef6f4896: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xab9caf17ef6f4898: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xab9caf17ef6f489a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xab9caf17ef6f489c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xab9caf17ef6f489e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xab9caf17ef6f48a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xab9caf17ef6f48a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xab9caf17ef6f48a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xab9caf17ef6f48a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xab9caf17ef6f48a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xab9caf17ef6f48aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xab9caf17ef6f48ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xab9caf17ef6f48ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xab9caf17ef6f48b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xab9caf17ef6f48b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xab9caf17ef6f48b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xab9caf17ef6f48b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xab9caf17ef6f48b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xab9caf17ef6f48ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xab9caf17ef6f48bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xab9caf17ef6f48be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0xab9caf17ef6f48c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xab9caf17ef6f48c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xab9caf17ef6f48c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xab9caf17ef6f48c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xab9caf17ef6f48c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0xab9caf17ef6f48ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0xab9caf17ef6f48cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0xab9caf17ef6f48ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xab9caf17ef6f48d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0xab9caf17ef6f48d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xab9caf17ef6f48d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;
```
