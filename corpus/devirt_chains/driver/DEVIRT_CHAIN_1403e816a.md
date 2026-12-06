# Devirtualized pseudocode — chain driver_1403e816a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e816a` |
| seed | `0xfc674f233ddc2917` |
| insns_emulated | `3865` |
| expected_insns | `1279` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x540a93c084095e10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1210 |
| raw mem_writes | 6434 |
| stmts after lifting | 2746 |
| constant-only writes before fold | 1474 |
| constant-only writes after fold  | 1474 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 787 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x540a93c084094a9a
   rcx = 0x86bfd8adfb17d631
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x540a93c084095e12
```

## CSE common sub-expressions

```
    t1 = (v2796 * v2792)
    t2 = (v2884 * v2792)
    t3 = (v2886 + v2901)
    t4 = (v2905 - v2824)
    t5 = (v2915 + v2907)
    t6 = (v2824 + v2807)
    t7 = (v2929 + v2925)
    t8 = (v2969 * v2956)
    t9 = zext<?>(v3262)
   t10 = (v2903 - v3267)
   t11 = (v3282 + v3274)
   t12 = (v3267 + v2807)
   t13 = (v3296 + v3292)
   t14 = zext<?>(v3312)
   t15 = zext<?>(v3319)
   t16 = extract<63:0>(v3262)
   t17 = zext<?>(v3336)
   t18 = zext<?>(v3339)
   t19 = zext<?>(v3347)
   t20 = zext<?>(v3363)
   t21 = extract<63:0>(v3312)
   t22 = (v3373 >> 0x1b)
   t23 = (v3382 >> 0x1b)
   t24 = zext<?>(v3402)
   t25 = zext<?>(v3405)
   t26 = (v3350 >> 0x1b)
   t27 = zext<?>(v3420)
   t28 = zext<?>(v3423)
   t29 = concat(0x0, (((~(v3447) & ~(v3451)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3455)
   t31 = zext<?>(v3458)
   t32 = (v3459 << 0x1b)
   t33 = (v3364 | v3469)
   t34 = (v3334 >> 0x36)
   t35 = zext<?>(v3490)
   t36 = zext<?>(v3493)
   t37 = zext<?>(v3501)
   t38 = zext<?>(v3509)
   t39 = (v3517 >> 0x36)
   t40 = (v3528 >> 0x36)
   t41 = zext<?>(v3537)
   t42 = concat(0x0, (((~(v3555) & ~(v3559)) == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v3575 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3579)
   t45 = zext<?>(v3587)
   t46 = zext<?>(v3595)
   t47 = (v3596 << 0x36)
   t48 = (v3476 & v3611)
   t49 = (v3613 | v3604)
   t50 = zext<?>(v3640)
   t51 = zext<?>(v3645)
   t52 = concat(0x0, (((~(v3662) & ~(v3666)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3670)
   t54 = zext<?>(v3679)
   t55 = (v3680 << 0x1b)
   t56 = (v3646 | v3690)
   t57 = zext<?>(v3704)
   t58 = zext<?>(v3713)
   t59 = concat(0x0, (((~(v3730) & ~(v3734)) == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, ((v3750 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3754)
   t62 = zext<?>(v3762)
   t63 = zext<?>(v3770)
   t64 = (v3771 << 0x36)
   t65 = (v3697 & v3611)
   t66 = (v3786 | v3779)
   t67 = zext<?>(v3811)
   t68 = zext<?>(v3814)
   t69 = zext<?>(v3817)
   t70 = (v4014 - v4016)
   t71 = (v4018 - v3951)
   t72 = (v4026 - v3985)
   t73 = (v4042 + v4034)
   t74 = (v3951 + v4016)
   t75 = (v4052 + v3985)
   t76 = (v5724 ^ v5720)
   t77 = (v5726 * v5720)
   t78 = (v5737 >> 0x3c)
   t79 = (v5746 >> 0x20)
   t80 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t81 = (v5755 ^ v5733)
   t82 = (v5772 * v5720)
   t83 = (v5785 ^ v5783)
   t84 = (v5787 * v5783)
   t85 = (v5798 >> 0x3c)
   t86 = (v5807 >> 0x20)
   t87 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
   t88 = (v5816 ^ v5794)
   t89 = (v5823 * v5783)
   t90 = (v5830 ^ v5779)
   t91 = concat(0x0, ((v5935 == 1) ? 0x1 : 0x0))
   t92 = (v5945 ^ v5943)
   t93 = (v5947 * v5943)
   t94 = (v5958 >> 0x3c)
   t95 = (v5967 >> 0x20)
   t96 = (v5969 >> (zext<64>(extract<7:0>(v5960)) & 0x3f))
   t97 = (v5976 ^ v5954)
   t98 = (v5983 * v5943)
   t99 = (v5990 ^ v5779)
  t100 = concat(0x0, ((v6009 == 1) ? 0x1 : 0x0))
  t101 = (v6019 ^ v6017)
  t102 = (v6021 * v6017)
  t103 = (v6032 >> 0x3c)
  t104 = (v6041 >> 0x20)
  t105 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t106 = (v6050 ^ v6028)
  t107 = (v6057 * v6017)
  t108 = (v6064 ^ v5779)
  t109 = concat(0x2f8ad2c332ba45, ((v6083 == 1) ? 0x1 : 0x0))
  t110 = (v6093 ^ v6091)
  t111 = (v6095 * v6091)
  t112 = (v6106 >> 0x3c)
  t113 = (v6115 >> 0x20)
  t114 = (v6117 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
  t115 = (v6124 ^ v6102)
  t116 = (v6131 * v6091)
  t117 = (v6138 ^ v5779)
  t118 = (v6160 - v5363)
  t119 = (v6194 + v6186)
  t120 = zext<?>(v6230)
  t121 = concat(extract<63:8>(v6231), (((v6009 == 1) ? 0x1 : 0x0) & ((v5935 == 1) ? 0x1 : 0x0)))
  t122 = concat(extract<63:8>(v6231), ((((v6009 == 1) ? 0x1 : 0x0) & ((v5935 == 1) ? 0x1 : 0x0)) & ((v6083 == 1) ? 0x1 : 0x0)))
  t123 = zext<?>(v6248)
  t124 = (v6417 >> 0x3c)
  t125 = (v6426 - v6419)
  t126 = (v7097 - v7115)
  t127 = (v6440 - v7133)
  t128 = (v7159 - v7115)
  t129 = (v7169 - v7141)
  t130 = (v7141 + v7115)
  t131 = (v7302 + v7304)
  t132 = (v7314 - v7304)
  t133 = (v7306 + v7328)
  t134 = (v7316 - v7328)
  t135 = (v7351 + v7343)
  t136 = (v7502 - v7496)
  t137 = zext<?>(v7576)
  t138 = zext<?>(v7581)
  t139 = zext<?>(v7589)
  t140 = zext<?>(v7594)
  t141 = zext<?>(v7603)
  t142 = zext<?>(v7608)
  t143 = zext<?>(v7616)
  t144 = zext<?>(v7624)
  t145 = (v7634 >> 0x1b)
  t146 = (v7643 >> 0x1b)
  t147 = zext<?>(v7652)
  t148 = zext<?>(v7655)
  t149 = zext<?>(v7663)
  t150 = zext<?>(v7666)
  t151 = concat(0x0, (((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7708)
  t154 = zext<?>(v7719)
  t155 = zext<?>(v7727)
  t156 = zext<?>(v7736)
  t157 = zext<?>(v7745)
  t158 = (v7737 << 0x1b)
  t159 = (v7625 | v7753)
  t160 = (v7579 >> 0x36)
  t161 = (v7574 >> 0x36)
  t162 = zext<?>(v7781)
  t163 = zext<?>(v7784)
  t164 = concat(0x0, (((~(v7801) & ~(v7805)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7826)
  t166 = concat(0x0, ((v7847 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7851)
  t168 = zext<?>(v7859)
  t169 = concat(0x0, (((~(v7876) & ~(v7880)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7884)
  t171 = zext<?>(v7893)
  t172 = concat(0x0, ((v7914 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7918)
  t174 = zext<?>(v7926)
  t175 = zext<?>(v7934)
  t176 = zext<?>(v7943)
  t177 = zext<?>(v7952)
  t178 = zext<?>(v7961)
  t179 = (v7760 & v7970)
  t180 = (v7962 << 0x36)
  t181 = (v7972 | v7979)
  t182 = (v8055 - v7986)
  t183 = (v8406 - v7986)
  t184 = (v8421 + v8443)
  t185 = (v8433 - v8443)
  t186 = (v8583 * v8585)
  t187 = (v8587 + v2807)
  t188 = (v8579 * v8609)
  t189 = (v8577 * v8585)
  t190 = (v8601 + v8611)
  t191 = (v8615 + v8611)
  t192 = concat(extract<63:8>(v8643), ((v6009 == 1) ? 0x1 : 0x0))
  t193 = concat(extract<63:8>(v8643), (((v6009 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v8643), ((((v6009 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5935 == 1) ? 0x1 : 0x0)))
  t195 = zext<?>(v8714)
  t196 = -(v8835)
  t197 = -((v8847 + zext<?>(v8839)))
  t198 = extract<127:64>(zext<?>(v8837))
  t199 = (v8862 + v8857)
  t200 = (v8861 + v8835)
  t201 = ((v8866 + v8847) + zext<?>(v8876))
  t202 = (v8912 - v8914)
  t203 = -(v8930)
  t204 = (v8916 - v8952)
  t205 = (v8968 - v8930)
  t206 = (v8930 + v8948)
  t207 = (v8970 - v8948)
  t208 = (v9209 + v6142)
  t209 = (v9247 + v9239)
  t210 = zext<?>(v9484)
  t211 = (v9571 * v9569)
  t212 = (v9577 >> 0x20)
  t213 = (v9586 >> 0x3c)
  t214 = (v9579 >> (zext<64>(extract<7:0>(v9588)) & 0x3f))
  t215 = (v9595 ^ v9573)
  t216 = (v9604 * v9569)
  t217 = (v9611 ^ v9487)
  t218 = (v9567 << 0x1a)
  t219 = (v9622 | v9460)
  t220 = (v9649 * v9615)
  t221 = (v9655 ^ v9487)
  t222 = (v9657 ^ v9651)
  t223 = (v9615 * v9602)
  t224 = (v9675 - v9671)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2403)
  t289 = extract<55:48>(v2403)
  t290 = extract<47:40>(v2403)
  t291 = extract<39:32>(v2403)
  t292 = extract<31:24>(v2403)
  t293 = extract<23:16>(v2403)
  t294 = extract<15:8>(v2403)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<63:56>(v2792)
  t310 = extract<55:48>(v2792)
  t311 = extract<47:40>(v2792)
  t312 = extract<39:32>(v2792)
  t313 = extract<31:24>(v2792)
  t314 = extract<23:16>(v2792)
  t315 = extract<15:8>(v2792)
  t316 = extract<63:56>(v2886)
  t317 = extract<55:48>(v2886)
  t318 = extract<47:40>(v2886)
  t319 = extract<39:32>(v2886)
  t320 = extract<31:24>(v2886)
  t321 = extract<23:16>(v2886)
  t322 = extract<15:8>(v2886)
  t323 = extract<63:56>(v2807)
  t324 = extract<55:48>(v2807)
  t325 = extract<47:40>(v2807)
  t326 = extract<39:32>(v2807)
  t327 = extract<31:24>(v2807)
  t328 = extract<23:16>(v2807)
  t329 = extract<15:8>(v2807)
  t330 = extract<63:56>(v2956)
  t331 = extract<55:48>(v2956)
  t332 = extract<47:40>(v2956)
  t333 = extract<39:32>(v2956)
  t334 = extract<31:24>(v2956)
  t335 = extract<23:16>(v2956)
  t336 = extract<15:8>(v2956)
  t337 = extract<63:56>(v2971)
  t338 = extract<55:48>(v2971)
  t339 = extract<47:40>(v2971)
  t340 = extract<39:32>(v2971)
  t341 = extract<31:24>(v2971)
  t342 = extract<23:16>(v2971)
  t343 = extract<15:8>(v2971)
  t344 = extract<63:56>(v2999)
  t345 = extract<55:48>(v2999)
  t346 = extract<47:40>(v2999)
  t347 = extract<39:32>(v2999)
  t348 = extract<31:24>(v2999)
  t349 = extract<23:16>(v2999)
  t350 = extract<15:8>(v2999)
  t351 = extract<63:56>(v3025)
  t352 = extract<55:48>(v3025)
  t353 = extract<47:40>(v3025)
  t354 = extract<39:32>(v3025)
  t355 = extract<31:24>(v3025)
  t356 = extract<23:16>(v3025)
  t357 = extract<15:8>(v3025)
  t358 = extract<63:56>(v3053)
  t359 = extract<55:48>(v3053)
  t360 = extract<47:40>(v3053)
  t361 = extract<39:32>(v3053)
  t362 = extract<31:24>(v3053)
  t363 = extract<23:16>(v3053)
  t364 = extract<15:8>(v3053)
  t365 = extract<63:56>(v3079)
  t366 = extract<55:48>(v3079)
  t367 = extract<47:40>(v3079)
  t368 = extract<39:32>(v3079)
  t369 = extract<31:24>(v3079)
  t370 = extract<23:16>(v3079)
  t371 = extract<15:8>(v3079)
  t372 = extract<63:56>(v3092)
  t373 = extract<55:48>(v3092)
  t374 = extract<47:40>(v3092)
  t375 = extract<39:32>(v3092)
  t376 = extract<31:24>(v3092)
  t377 = extract<23:16>(v3092)
  t378 = extract<15:8>(v3092)
  t379 = extract<63:56>(v3105)
  t380 = extract<55:48>(v3105)
  t381 = extract<47:40>(v3105)
  t382 = extract<39:32>(v3105)
  t383 = extract<31:24>(v3105)
  t384 = extract<23:16>(v3105)
  t385 = extract<15:8>(v3105)
  t386 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3149, v3150, v3151, v3152, v3153, v3154, v3155, v3156)
  t387 = concat(extract<31:0>((v3262 >> 0x60)), extract<31:0>((v3262 >> 0x40)), extract<31:0>((v3262 >> 0x60)), extract<31:0>((v3262 >> 0x40)))
  t388 = (extract<31:0>(v3144) & 0x7ffffff)
  t389 = extract<31:24>(v3319)
  t390 = extract<23:16>(v3319)
  t391 = extract<15:8>(v3319)
  t392 = extract<31:0>(v3262)
  t393 = (v3336 & 0x7ffffff)
  t394 = extract<31:0>((v3334 + v3317))
  t395 = extract<63:56>(v3317)
  t396 = extract<55:48>(v3317)
  t397 = extract<47:40>(v3317)
  t398 = extract<39:32>(v3317)
  t399 = extract<31:24>(v3317)
  t400 = extract<23:16>(v3317)
  t401 = extract<15:8>(v3317)
  t402 = (v3347 & 0x7ffffff)
  t403 = extract<31:0>(v3384)
  t404 = (v3402 & 0x7ffffff)
  t405 = extract<31:0>(v3413)
  t406 = (v3420 & 0x7ffffff)
  t407 = extract<31:24>(v3423)
  t408 = extract<23:16>(v3423)
  t409 = extract<15:8>(v3423)
  t410 = (v3339 - v3363)
  t411 = extract<31:0>((v3453 + v3413))
  t412 = (extract<31:0>(v3384) + v3455)
  t413 = extract<31:0>((v3262 >> 0x40))
  t414 = (v3490 << 0xa)
  t415 = (v3493 | extract<31:0>(v3483))
  t416 = (v3458 & 0x7ffffff)
  t417 = (v3501 + extract<31:0>(v3530))
  t418 = (v3405 - v3509)
  t419 = (v3455 & 0x7ffffff)
  t420 = (extract<31:0>(v3577) & extract<31:0>(v3453))
  t421 = (v3579 | extract<31:0>(v3561))
  t422 = (v3587 + v3537)
  t423 = extract<63:56>(v3620)
  t424 = extract<55:48>(v3620)
  t425 = extract<47:40>(v3620)
  t426 = extract<39:32>(v3620)
  t427 = extract<31:24>(v3620)
  t428 = extract<23:16>(v3620)
  t429 = extract<15:8>(v3620)
  t430 = extract<31:0>((v3371 + v3526))
  t431 = (v3640 & 0x7ffffff)
  t432 = (v3319 - v3645)
  t433 = (extract<31:0>(v3375) + extract<31:0>(v3668))
  t434 = (extract<31:0>(v3413) + v3670)
  t435 = (extract<31:0>(v3519) + extract<31:0>(v3530))
  t436 = (v3679 & 0x7ffffff)
  t437 = (v3423 - v3713)
  t438 = (v3670 & 0x7ffffff)
  t439 = (extract<31:0>(v3752) & extract<31:0>(v3668))
  t440 = (v3754 | extract<31:0>(v3736))
  t441 = (v3762 + v3704)
  t442 = extract<63:56>(v3793)
  t443 = extract<55:48>(v3793)
  t444 = extract<47:40>(v3793)
  t445 = extract<39:32>(v3793)
  t446 = extract<31:24>(v3793)
  t447 = extract<23:16>(v3793)
  t448 = extract<15:8>(v3793)
  t449 = zext<?>(v3627)
  t450 = zext<?>(v3793)
  t451 = concat(v3793, v3627)
  t452 = extract<7:0>(v3793)
  t453 = extract<63:56>(v3627)
  t454 = extract<55:48>(v3627)
  t455 = extract<47:40>(v3627)
  t456 = extract<39:32>(v3627)
  t457 = extract<31:24>(v3627)
  t458 = extract<23:16>(v3627)
  t459 = extract<15:8>(v3627)
  t460 = extract<63:56>(v4768)
  t461 = extract<55:48>(v4768)
  t462 = extract<47:40>(v4768)
  t463 = extract<39:32>(v4768)
  t464 = extract<31:24>(v4768)
  t465 = extract<23:16>(v4768)
  t466 = extract<15:8>(v4768)
  t467 = extract<63:56>(v4783)
  t468 = extract<55:48>(v4783)
  t469 = extract<47:40>(v4783)
  t470 = extract<39:32>(v4783)
  t471 = extract<31:24>(v4783)
  t472 = extract<23:16>(v4783)
  t473 = extract<15:8>(v4783)
  t474 = (v5920 - v5927)
  t475 = ((v5935 == 1) ? 0x1 : 0x0)
  t476 = (v5994 - v6001)
  t477 = ((v6009 == 1) ? 0x1 : 0x0)
  t478 = (v6068 - v6075)
  t479 = ((v6083 == 1) ? 0x1 : 0x0)
  t480 = extract<63:56>(v6142)
  t481 = extract<55:48>(v6142)
  t482 = extract<47:40>(v6142)
  t483 = extract<39:32>(v6142)
  t484 = extract<31:24>(v6142)
  t485 = extract<23:16>(v6142)
  t486 = extract<15:8>(v6142)
  t487 = extract<31:0>(v6011)
  t488 = ((((v6009 == 1) ? 0x1 : 0x0) & ((v5935 == 1) ? 0x1 : 0x0)) & ((v6083 == 1) ? 0x1 : 0x0))
  t489 = zext<?>(v6247)
  t490 = extract<63:56>(v6457)
  t491 = extract<55:48>(v6457)
  t492 = extract<47:40>(v6457)
  t493 = extract<39:32>(v6457)
  t494 = extract<31:24>(v6457)
  t495 = extract<23:16>(v6457)
  t496 = extract<15:8>(v6457)
  t497 = extract<63:56>(v7283)
  t498 = extract<55:48>(v7283)
  t499 = extract<47:40>(v7283)
  t500 = extract<39:32>(v7283)
  t501 = extract<31:24>(v7283)
  t502 = extract<23:16>(v7283)
  t503 = extract<15:8>(v7283)
  t504 = extract<63:56>(v7453)
  t505 = extract<55:48>(v7453)
  t506 = extract<47:40>(v7453)
  t507 = extract<39:32>(v7453)
  t508 = extract<31:24>(v7453)
  t509 = extract<23:16>(v7453)
  t510 = extract<15:8>(v7453)
  t511 = extract<63:56>(v7555)
  t512 = extract<55:48>(v7555)
  t513 = extract<47:40>(v7555)
  t514 = extract<39:32>(v7555)
  t515 = extract<31:24>(v7555)
  t516 = extract<23:16>(v7555)
  t517 = extract<15:8>(v7555)
  t518 = extract<31:0>(v7574)
  t519 = (v7576 | extract<31:0>(v7579))
  t520 = extract<31:0>((v7574 + v7579))
  t521 = (v7589 - v7581)
  t522 = extract<31:0>(v7579)
  t523 = (v7603 & 0x7ffffff)
  t524 = (v7589 & 0x7ffffff)
  t525 = (v7594 & 0x7ffffff)
  t526 = extract<31:0>(v7645)
  t527 = (v7652 & 0x7ffffff)
  t528 = extract<31:0>((v7636 + v7645))
  t529 = (extract<31:0>(v7645) | extract<31:0>(v7636))
  t530 = (v7608 - v7616)
  t531 = (v7624 - v7616)
  t532 = (v7663 + extract<31:0>(v7689))
  t533 = (v7708 & 0x7ffffff)
  t534 = (v7708 - v7666)
  t535 = (v7727 - extract<31:0>(v7706))
  t536 = (0x7ffffff & v7736)
  t537 = extract<31:0>(v7774)
  t538 = (v7781 | extract<31:0>(v7767))
  t539 = (v7655 - v7719)
  t540 = (extract<31:0>(v7636) + extract<31:0>(v7689))
  t541 = (v7826 & 0x7ffffff)
  t542 = (extract<31:0>(v7849) & extract<31:0>(v7689))
  t543 = (v7851 | extract<31:0>(v7807))
  t544 = (v7745 - v7719)
  t545 = (v7666 + extract<31:0>(v7706))
  t546 = -(v7884)
  t547 = (v7893 & 0x7ffffff)
  t548 = (extract<31:0>(v7916) & extract<31:0>(v7706))
  t549 = (v7918 | extract<31:0>(v7882))
  t550 = (v7926 + v7784)
  t551 = (extract<31:0>(v7774) + extract<31:0>(v7767))
  t552 = (v7943 + v7859)
  t553 = (v7952 - v7934)
  t554 = extract<63:56>(v8334)
  t555 = extract<55:48>(v8334)
  t556 = extract<47:40>(v8334)
  t557 = extract<39:32>(v8334)
  t558 = extract<31:24>(v8334)
  t559 = extract<23:16>(v8334)
  t560 = extract<15:8>(v8334)
  t561 = extract<63:56>(v8347)
  t562 = extract<55:48>(v8347)
  t563 = extract<47:40>(v8347)
  t564 = extract<39:32>(v8347)
  t565 = extract<31:24>(v8347)
  t566 = extract<23:16>(v8347)
  t567 = extract<15:8>(v8347)
  t568 = extract<63:56>(v8360)
  t569 = extract<55:48>(v8360)
  t570 = extract<47:40>(v8360)
  t571 = extract<39:32>(v8360)
  t572 = extract<31:24>(v8360)
  t573 = extract<23:16>(v8360)
  t574 = extract<15:8>(v8360)
  t575 = extract<63:56>(v8469)
  t576 = extract<55:48>(v8469)
  t577 = extract<47:40>(v8469)
  t578 = extract<39:32>(v8469)
  t579 = extract<31:24>(v8469)
  t580 = extract<23:16>(v8469)
  t581 = extract<15:8>(v8469)
  t582 = extract<63:56>(v8665)
  t583 = extract<55:48>(v8665)
  t584 = extract<47:40>(v8665)
  t585 = extract<39:32>(v8665)
  t586 = extract<31:24>(v8665)
  t587 = extract<23:16>(v8665)
  t588 = extract<15:8>(v8665)
  t589 = ((((v6009 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5935 == 1) ? 0x1 : 0x0))
  t590 = zext<?>(v8713)
  t591 = extract<63:56>(v8874)
  t592 = extract<55:48>(v8874)
  t593 = extract<47:40>(v8874)
  t594 = extract<39:32>(v8874)
  t595 = extract<31:24>(v8874)
  t596 = extract<23:16>(v8874)
  t597 = extract<15:8>(v8874)
  t598 = extract<63:56>(v8882)
  t599 = extract<55:48>(v8882)
  t600 = extract<47:40>(v8882)
  t601 = extract<39:32>(v8882)
  t602 = extract<31:24>(v8882)
  t603 = extract<23:16>(v8882)
  t604 = extract<15:8>(v8882)
  t605 = extract<63:56>(v9110)
  t606 = extract<55:48>(v9110)
  t607 = extract<47:40>(v9110)
  t608 = extract<39:32>(v9110)
  t609 = extract<31:24>(v9110)
  t610 = extract<23:16>(v9110)
  t611 = extract<15:8>(v9110)
  t612 = concat(v8902, v8903, v8904, v8905, v8906, v8907, v8908, v8909, v8891, v8892, v8893, v8894, v8895, v8896, v8897, v8898)
  t613 = extract<63:56>(v9442)
  t614 = extract<55:48>(v9442)
  t615 = extract<47:40>(v9442)
  t616 = extract<39:32>(v9442)
  t617 = extract<31:24>(v9442)
  t618 = extract<23:16>(v9442)
  t619 = extract<15:8>(v9442)
  t620 = extract<63:56>(v9450)
  t621 = extract<55:48>(v9450)
  t622 = extract<47:40>(v9450)
  t623 = extract<39:32>(v9450)
  t624 = extract<31:24>(v9450)
  t625 = extract<23:16>(v9450)
  t626 = extract<15:8>(v9450)
  t627 = extract<63:56>(v9482)
  t628 = extract<55:48>(v9482)
  t629 = extract<47:40>(v9482)
  t630 = extract<39:32>(v9482)
  t631 = extract<31:24>(v9482)
  t632 = extract<23:16>(v9482)
  t633 = extract<15:8>(v9482)
  t634 = extract<63:56>(v9480)
  t635 = extract<55:48>(v9480)
  t636 = extract<47:40>(v9480)
  t637 = extract<39:32>(v9480)
  t638 = extract<31:24>(v9480)
  t639 = extract<23:16>(v9480)
  t640 = extract<15:8>(v9480)
  t641 = extract<63:56>(v9629)
  t642 = extract<55:48>(v9629)
  t643 = extract<47:40>(v9629)
  t644 = extract<39:32>(v9629)
  t645 = extract<31:24>(v9629)
  t646 = extract<23:16>(v9629)
  t647 = extract<15:8>(v9629)
  t648 = extract<7:0>(v9677)
  t649 = (0x2 * extract<7:0>(v9677))
  t650 = (0x3 * extract<7:0>(v9677))
  t651 = (0x4 * extract<7:0>(v9677))
  t652 = (0x5 * extract<7:0>(v9677))
  t653 = (0x6 * extract<7:0>(v9677))
  t654 = (0x7 * extract<7:0>(v9677))
  t655 = (0x8 * extract<7:0>(v9677))
  t656 = (0x9 * extract<7:0>(v9677))
  t657 = (0xa * extract<7:0>(v9677))
  t658 = (0xb * extract<7:0>(v9677))
  t659 = (0xc * extract<7:0>(v9677))
  t660 = (0xd * extract<7:0>(v9677))
  t661 = (0xe * extract<7:0>(v9677))
  t662 = (0xf * extract<7:0>(v9677))
  t663 = (0x10 * extract<7:0>(v9677))
  t664 = (0x11 * extract<7:0>(v9677))
  t665 = (0x12 * extract<7:0>(v9677))
  t666 = (0x13 * extract<7:0>(v9677))
  t667 = (0x14 * extract<7:0>(v9677))
  t668 = (0x15 * extract<7:0>(v9677))
  t669 = (0x16 * extract<7:0>(v9677))
  t670 = (0x17 * extract<7:0>(v9677))
  t671 = (0x18 * extract<7:0>(v9677))
  t672 = (0x19 * extract<7:0>(v9677))
  t673 = (0x1a * extract<7:0>(v9677))
  t674 = (0x1b * extract<7:0>(v9677))
  t675 = (0x1c * extract<7:0>(v9677))
  t676 = (0x1d * extract<7:0>(v9677))
  t677 = (0x1e * extract<7:0>(v9677))
  t678 = (0x1f * extract<7:0>(v9677))
  t679 = (0x20 * extract<7:0>(v9677))
  t680 = (0x21 * extract<7:0>(v9677))
  t681 = (0x22 * extract<7:0>(v9677))
  t682 = (0x23 * extract<7:0>(v9677))
  t683 = (0x24 * extract<7:0>(v9677))
  t684 = (0x25 * extract<7:0>(v9677))
  t685 = (0x26 * extract<7:0>(v9677))
  t686 = (0x27 * extract<7:0>(v9677))
  t687 = (0x28 * extract<7:0>(v9677))
  t688 = (0x29 * extract<7:0>(v9677))
  t689 = (0x2a * extract<7:0>(v9677))
  t690 = (0x2b * extract<7:0>(v9677))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008b05c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14186e174: mov rbp, rsp
    rbp = v2770;

    // 0x14186e17e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14186e193: imul rax, rdi
    rax = t1;

    // 0x14186e197: mov r8, rax
    r8 = v2803;

    // 0x14186e1a1: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14186e1e0: mov r10, rsi
    r10 = v2878;

    // 0x14186e1f1: imul rcx, rdi
    rcx = t2;

    // 0x14186e203: lea rsi, [rcx + r9]
    rsi = t3;

    // 0x14186e207: mov rcx, rsi
    rcx = v2903;

    // 0x14186e20a: sub rcx, rdx
    rcx = t4;

    // 0x14186e217: add rdi, rcx
    rdi = t5;

    // 0x14186e21a: imul rdi, r10
    rdi = v2917;

    // 0x14186e21e: add rdx, r8
    rdx = t6;

    // 0x14186e228: add rdx, rdi
    rdx = t7;

    // 0x14186e22b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14186e23e: imul rcx, rax
    rcx = t8;

    // 0x14186e249: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14186e254: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14186e266: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14186e272: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14186e27e: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14186e286: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14186e295: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14186e2a1: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14186e2ad: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14186e2bc: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14186e2e6: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14186e30d: mov rdi, r9
    rdi = v2901;

    // 0x14186e335: imul r9, r10
    r9 = v3221;

    // 0x14186e349: movdqu xmm0, xmmword ptr [rdi + rdx]
    zmm0 = t9;

    // 0x14186e35b: sub rsi, rbx
    rsi = t10;

    // 0x14186e368: add rdi, rsi
    rdi = t11;

    // 0x14186e36b: imul rdi, r10
    rdi = v3284;

    // 0x14186e36f: add rbx, r8
    rbx = t12;

    // 0x14186e372: add rbx, rdi
    rbx = t13;

    // 0x14186e375: pshufd xmm1, xmm0, 0xee
    zmm1 = t14;

    // 0x14186e37f: mov rcx, rax
    rcx = v3144;

    // 0x14186e382: and eax, esi
    rax = t15;

    // 0x14186e387: movq rax, xmm0
    rax = t16;

    // 0x14186e38c: mov r14d, eax
    r14 = t17;

    // 0x14186e38f: and r14d, esi
    r14 = t18;

    // 0x14186e392: lea edx, [rax + rcx]
    rdx = t19;

    // 0x14186e395: mov r9, rcx
    r9 = v3317;

    // 0x14186e39f: and edx, esi
    rdx = t20;

    // 0x14186e3a1: movq r11, xmm1
    r11 = t21;

    // 0x14186e3a6: mov r8, r11
    r8 = v3371;

    // 0x14186e3a9: shr r8, 0x1b
    r8 = t22;

    // 0x14186e3ad: mov r10, rax
    r10 = v3334;

    // 0x14186e3b0: shr r10, 0x1b
    r10 = t23;

    // 0x14186e3bb: mov r12d, r10d
    r12 = t24;

    // 0x14186e3be: and r12d, esi
    r12 = t25;

    // 0x14186e3c1: shr r9, 0x1b
    r9 = t26;

    // 0x14186e3c5: mov ecx, r9d
    rcx = t27;

    // 0x14186e3c8: and ecx, esi
    rcx = t28;

    // 0x14186e3d3: seta r15b
    r15 = t29;

    // 0x14186e3d7: lea r13d, [r15 + r9]
    r13 = t30;

    // 0x14186e3db: add r10d, r13d
    r10 = t31;

    // 0x14186e3de: mov ecx, r10d
    rcx = t31;

    // 0x14186e3e1: shl r10, 0x1b
    r10 = t32;

    // 0x14186e3e5: or rdx, r10
    rdx = t33;

    // 0x14186e3e8: shr rax, 0x36
    rax = t34;

    // 0x14186e3ec: mov r10d, r11d
    r10 = t35;

    // 0x14186e3ef: shl r10d, 0xa
    r10 = t36;

    // 0x14186e3f3: or r10d, eax
    r10 = t37;

    // 0x14186e3f6: and ecx, esi
    rcx = t38;

    // 0x14186e3f8: mov rdi, r11
    rdi = v3371;

    // 0x14186e3fb: shr rdi, 0x36
    rdi = t39;

    // 0x14186e3ff: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3317;

    // 0x14186e406: mov rsi, r14
    rsi = v3526;

    // 0x14186e409: shr rsi, 0x36
    rsi = t40;

    // 0x14186e40d: add r10d, esi
    r10 = t41;

    // 0x14186e415: seta al
    rax = t42;

    // 0x14186e421: sete cl
    rcx = t43;

    // 0x14186e424: and ecx, r15d
    rcx = t44;

    // 0x14186e427: or ecx, eax
    rcx = t45;

    // 0x14186e429: add ecx, r10d
    rcx = t46;

    // 0x14186e42c: shl rcx, 0x36
    rcx = t47;

    // 0x14186e43a: and rdx, r15
    rdx = t48;

    // 0x14186e43d: or rdx, rcx
    rdx = t49;

    // 0x14186e440: mov r10, rdx
    r10 = v3620;

    // 0x14186e44a: lea edx, [r11 + r14]
    rdx = t50;

    // 0x14186e453: and edx, ecx
    rdx = t51;

    // 0x14186e45b: seta r11b
    r11 = t52;

    // 0x14186e45f: add r8d, r11d
    r8 = t53;

    // 0x14186e462: add r9d, r8d
    r9 = t54;

    // 0x14186e465: mov eax, r9d
    rax = t54;

    // 0x14186e468: shl r9, 0x1b
    r9 = t55;

    // 0x14186e46c: or rdx, r9
    rdx = t56;

    // 0x14186e46f: add edi, esi
    rdi = t57;

    // 0x14186e471: and eax, ecx
    rax = t58;

    // 0x14186e478: seta cl
    rcx = t59;

    // 0x14186e484: sete al
    rax = t60;

    // 0x14186e487: and eax, r11d
    rax = t61;

    // 0x14186e48a: or eax, ecx
    rax = t62;

    // 0x14186e48c: add eax, edi
    rax = t63;

    // 0x14186e48e: shl rax, 0x36
    rax = t64;

    // 0x14186e492: and rdx, r15
    rdx = t65;

    // 0x14186e495: or rdx, rax
    rdx = t66;

    // 0x14186e49f: movq xmm0, r10
    zmm0 = t67;

    // 0x14186e4a4: movq xmm1, rdx
    zmm1 = t68;

    // 0x14186e4a9: punpcklqdq xmm0, xmm1
    zmm0 = t69;

    // 0x14186e4c6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2820;

    // 0x14186e4cd: mov r9, qword ptr [rbp - 0x40]
    r9 = v3192;

    // 0x14186e4d1: mov rax, r9
    rax = v3852;

    // 0x14186e4e4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2880;

    // 0x14186e4eb: imul rcx, r8
    rcx = v3866;

    // 0x14186e4ef: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3051;

    // 0x14186e509: mov rcx, r9
    rcx = v3852;

    // 0x14186e51c: imul rax, r8
    rax = v3919;

    // 0x14186e520: mov r9, r8
    r9 = v3874;

    // 0x14186e553: imul rcx, r9
    rcx = v3977;

    // 0x14186e557: mov r11, r9
    r11 = v3931;

    // 0x14186e56d: mov r9, rsi
    r9 = v4008;

    // 0x14186e577: mov rax, r12
    rax = v4012;

    // 0x14186e57a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3105;

    // 0x14186e57e: sub rax, rbx
    rax = t70;

    // 0x14186e581: sub rax, r8
    rax = t71;

    // 0x14186e584: sub rax, rcx
    rax = t72;

    // 0x14186e591: add rsi, rax
    rsi = t73;

    // 0x14186e594: add r8, rbx
    r8 = t74;

    // 0x14186e597: add r8, rcx
    r8 = t75;

    // 0x14186e59e: add r8, rsi
    r8 = v4060;

    // 0x14186e5cb: imul rsi, r11
    rsi = v4108;

    // 0x14186e5e2: mov r15, rsi
    r15 = v4120;

    // 0x14186e5f6: mov rbx, r9
    rbx = v4010;

    // 0x14186e617: mov r9, r12
    r9 = v4012;

    // 0x14186e61d: mov r12, qword ptr [rbp - 0x10]
    r12 = v3038;

    // 0x14186e621: sub r9, rcx
    r9 = v4206;

    // 0x14186e637: add r15, rcx
    r15 = v4242;

    // 0x14186e63e: add r15, rax
    r15 = v4250;

    // 0x14186e672: imul rsi, r11
    rsi = v4309;

    // 0x14186e676: mov r15, r11
    r15 = v3989;

    // 0x14186e6b0: add rcx, r9
    rcx = v4376;

    // 0x14186e6c4: mov r12, qword ptr [rbp - 0x28]
    r12 = v3012;

    // 0x14186e6c8: mov rsi, r12
    rsi = v4409;

    // 0x14186e6d2: mov rcx, rsi
    rcx = v4420;

    // 0x14186e6d9: mov r9, rsi
    r9 = v4420;

    // 0x14186e6e6: mov rbx, r9
    rbx = v4449;

    // 0x14186e6f3: mov r10, r12
    r10 = v4409;

    // 0x14186e6fd: mov rcx, r10
    rcx = v4469;

    // 0x14186e704: mov rsi, r10
    rsi = v4469;

    // 0x14186e723: mov r9, r12
    r9 = v4409;

    // 0x14186e72d: mov rcx, r9
    rcx = v4524;

    // 0x14186e734: mov r10, r9
    r10 = v4524;

    // 0x14186e75f: mov r10, r12
    r10 = v4409;

    // 0x14186e769: mov rcx, r10
    rcx = v4591;

    // 0x14186e770: mov r11, r10
    r11 = v4591;

    // 0x14186e7ba: mov r10, r12
    r10 = v4409;

    // 0x14186e7c4: mov rcx, r10
    rcx = v4702;

    // 0x14186e7cb: mov r11, r10
    r11 = v4702;

    // 0x14186e7f8: mov rcx, qword ptr [rcx + rdx]
    rcx = v3627;

    // 0x14186e80d: mov rcx, qword ptr [rcx + rdi]
    rcx = v3627;

    // 0x14186e82a: mov r8, rsi
    r8 = v4800;

    // 0x14186e837: mov rsi, rcx
    rsi = v4798;

    // 0x14186e83a: mov r10, rcx
    r10 = v4798;

    // 0x14186e83d: xor rsi, rdx
    rsi = v4804;

    // 0x14186e844: mov rcx, rsi
    rcx = v4817;

    // 0x14186e84b: mov rdi, rsi
    rdi = v4817;

    // 0x14186e858: mov r9, r8
    r9 = v4846;

    // 0x14186e870: mov rsi, r10
    rsi = v4808;

    // 0x14186e873: mov r11, r10
    r11 = v4808;

    // 0x14186e876: xor rsi, rdx
    rsi = v4877;

    // 0x14186e87d: mov rcx, rsi
    rcx = v4890;

    // 0x14186e884: mov r8, rsi
    r8 = v4890;

    // 0x14186e899: mov r13, r14
    r13 = v3843;

    // 0x14186e8b3: sub rdx, rax
    rdx = v4956;

    // 0x14186e8b6: imul rdx, rcx
    rdx = v4958;

    // 0x14186e8d0: mov r10, rsi
    r10 = v4994;

    // 0x14186e8e4: mov r8, r11
    r8 = v4881;

    // 0x14186e8e7: mov rbx, r11
    rbx = v4881;

    // 0x14186e8ea: xor r8, rsi
    r8 = v5009;

    // 0x14186e8f1: mov rcx, r8
    rcx = v5022;

    // 0x14186e8f8: mov r9, r8
    r9 = v5022;

    // 0x14186e92b: mov r8, rbx
    r8 = v5013;

    // 0x14186e92e: mov r14, rbx
    r14 = v5013;

    // 0x14186e938: xor r8, rsi
    r8 = v5085;

    // 0x14186e93f: mov rcx, r8
    rcx = v5109;

    // 0x14186e946: mov r9, r8
    r9 = v5109;

    // 0x14186e986: mov r8, r14
    r8 = v5089;

    // 0x14186e989: xor r8, rsi
    r8 = v5200;

    // 0x14186e990: mov rcx, r8
    rcx = v5211;

    // 0x14186e997: mov r9, r8
    r9 = v5211;

    // 0x14186e9b2: add rdx, rax
    rdx = v4966;

    // 0x14186e9b5: mov rcx, r9
    rcx = v5251;

    // 0x14186e9ce: mov r9, rcx
    r9 = v5299;

    // 0x14186e9df: mov r8, r12
    r8 = v4409;

    // 0x14186e9e9: mov rcx, r8
    rcx = v5330;

    // 0x14186e9f0: mov rdi, r8
    rdi = v5330;

    // 0x14186e9fe: add rax, rdx
    rax = v5269;

    // 0x14186ea12: mov rsi, r12
    rsi = v4409;

    // 0x14186ea15: mov r9, r12
    r9 = v4409;

    // 0x14186ea1f: mov rcx, rsi
    rcx = v5395;

    // 0x14186ea26: mov r8, rsi
    r8 = v5395;

    // 0x14186ea37: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4010;

    // 0x14186ea81: mov r8, r9
    r8 = v5386;

    // 0x14186ea84: mov r10, r9
    r10 = v5386;

    // 0x14186ea8e: mov rcx, r8
    rcx = v5509;

    // 0x14186ea95: mov r9, r8
    r9 = v5509;

    // 0x14186eac8: mov r8, r10
    r8 = v5500;

    // 0x14186ead2: mov rcx, r8
    rcx = v5583;

    // 0x14186ead9: mov r9, r8
    r9 = v5583;

    // 0x14186eb0a: mov r9, r10
    r9 = v5500;

    // 0x14186eb14: mov rcx, r9
    rcx = v5657;

    // 0x14186eb1b: mov rsi, r9
    rsi = v5657;

    // 0x14186eb32: sub rsi, rdx
    rsi = v5704;

    // 0x14186eb3f: mov r14, qword ptr [rbp - 0x20]
    r14 = v2999;

    // 0x14186eb43: mov r10, r14
    r10 = v5722;

    // 0x14186eb46: xor r10, r9
    r10 = t76;

    // 0x14186eb49: imul r10, r9
    r10 = t77;

    // 0x14186eb4d: mov rcx, r10
    rcx = v5733;

    // 0x14186eb50: shr rcx, 0x3c
    rcx = t78;

    // 0x14186eb54: mov r8, r10
    r8 = v5733;

    // 0x14186eb57: shr r8, 0x20
    r8 = t79;

    // 0x14186eb5b: shr r8, cl
    r8 = t80;

    // 0x14186eb6b: xor r8, r10
    r8 = t81;

    // 0x14186eb6e: imul r8, r9
    r8 = t82;

    // 0x14186eb7c: mov r9, r14
    r9 = v5722;

    // 0x14186eb7f: xor r9, rsi
    r9 = t83;

    // 0x14186eb82: imul r9, rsi
    r9 = t84;

    // 0x14186eb86: mov rcx, r9
    rcx = v5794;

    // 0x14186eb89: shr rcx, 0x3c
    rcx = t85;

    // 0x14186eb8d: mov r11, r9
    r11 = v5794;

    // 0x14186eb90: shr r11, 0x20
    r11 = t86;

    // 0x14186eb94: shr r11, cl
    r11 = t87;

    // 0x14186eb97: xor r11, r9
    r11 = t88;

    // 0x14186eb9a: imul r11, rsi
    r11 = t89;

    // 0x14186ebb4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4191;

    // 0x14186ebbf: add r9, rax
    r9 = v5363;

    // 0x14186ebdd: xor r11, r8
    r11 = t90;

    // 0x14186ebed: sete r15b
    r15 = t91;

    // 0x14186ebff: mov r11, r14
    r11 = v5722;

    // 0x14186ec02: xor r11, rsi
    r11 = t92;

    // 0x14186ec05: imul r11, rsi
    r11 = t93;

    // 0x14186ec09: mov rcx, r11
    rcx = v5954;

    // 0x14186ec0c: shr rcx, 0x3c
    rcx = t94;

    // 0x14186ec10: mov rbx, r11
    rbx = v5954;

    // 0x14186ec13: shr rbx, 0x20
    rbx = t95;

    // 0x14186ec17: shr rbx, cl
    rbx = t96;

    // 0x14186ec1a: xor rbx, r11
    rbx = t97;

    // 0x14186ec1d: imul rbx, rsi
    rbx = t98;

    // 0x14186ec21: xor rbx, r8
    rbx = t99;

    // 0x14186ec31: sete r12b
    r12 = t100;

    // 0x14186ec43: mov r11, r14
    r11 = v5722;

    // 0x14186ec46: xor r11, rsi
    r11 = t101;

    // 0x14186ec49: imul r11, rsi
    r11 = t102;

    // 0x14186ec4d: mov rcx, r11
    rcx = v6028;

    // 0x14186ec50: shr rcx, 0x3c
    rcx = t103;

    // 0x14186ec54: mov rbx, r11
    rbx = v6028;

    // 0x14186ec57: shr rbx, 0x20
    rbx = t104;

    // 0x14186ec5b: shr rbx, cl
    rbx = t105;

    // 0x14186ec5e: xor rbx, r11
    rbx = t106;

    // 0x14186ec61: imul rbx, rsi
    rbx = t107;

    // 0x14186ec65: xor rbx, r8
    rbx = t108;

    // 0x14186ec75: sete r13b
    r13 = t109;

    // 0x14186ec87: mov r11, r14
    r11 = v5722;

    // 0x14186ec8a: xor r11, rsi
    r11 = t110;

    // 0x14186ec8d: imul r11, rsi
    r11 = t111;

    // 0x14186ec91: mov rcx, r11
    rcx = v6102;

    // 0x14186ec94: shr rcx, 0x3c
    rcx = t112;

    // 0x14186ec98: mov rbx, r11
    rbx = v6102;

    // 0x14186ec9b: shr rbx, 0x20
    rbx = t113;

    // 0x14186ec9f: shr rbx, cl
    rbx = t114;

    // 0x14186eca2: xor rbx, r11
    rbx = t115;

    // 0x14186eca5: imul rbx, rsi
    rbx = t116;

    // 0x14186eca9: xor rbx, r8
    rbx = t117;

    // 0x14186ecb3: mov rcx, rbx
    rcx = v6142;

    // 0x14186ecb6: sub rcx, rax
    rcx = t118;

    // 0x14186ecb9: sub rcx, rdx
    rcx = v6162;

    // 0x14186ecbc: sub rcx, rdi
    rcx = v6170;

    // 0x14186ecbf: sub rcx, r10
    rcx = v6178;

    // 0x14186eccc: add rax, rcx
    rax = t119;

    // 0x14186ecd6: add r9, r10
    r9 = v6204;

    // 0x14186ece6: mov ecx, r12d
    rcx = t120;

    // 0x14186ece9: and cl, r15b
    rcx = t121;

    // 0x14186ecec: and cl, r13b
    rcx = t122;

    // 0x14186ecef: movzx ecx, cl
    rcx = t123;

    // 0x14186ed00: add rdx, rax
    rdx = v6222;

    // 0x14186ed0f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3012;

    // 0x14186ed13: mov r11, rsi
    r11 = v6294;

    // 0x14186ed19: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x14186ed1d: mov r9, rdi
    r9 = v6305;

    // 0x14186ed31: mov r12, r9
    r12 = v6309;

    // 0x14186ed38: mov r13, rdi
    r13 = v6323;

    // 0x14186ed3f: mov rcx, r13
    rcx = v6352;

    // 0x14186ed46: mov r8, r9
    r8 = v6309;

    // 0x14186ed4d: mov r10, r8
    r10 = v6367;

    // 0x14186ed54: add r10, r12
    r10 = v6346;

    // 0x14186ed57: mov r15, r10
    r15 = v6380;

    // 0x14186ed5a: add r10, rcx
    r10 = v6358;

    // 0x14186ed5d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2820;

    // 0x14186ed69: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4768;

    // 0x14186ed70: shr rbx, cl
    rbx = t124;

    // 0x14186ed73: mov rax, r14
    rax = v5722;

    // 0x14186ed76: sub rax, rbx
    rax = t125;

    // 0x14186ed79: mov r14, rbx
    r14 = v6419;

    // 0x14186ed7c: mov rcx, rax
    rcx = v6428;

    // 0x14186ed7f: mov rbx, rax
    rbx = v6428;

    // 0x14186ed8b: add r14, rcx
    r14 = v6436;

    // 0x14186edf8: mov r10, rdx
    r10 = v6642;

    // 0x14186ee0f: mov rax, qword ptr [rbp - 0x28]
    rax = v3012;

    // 0x14186ee1b: mov r9, rax
    r9 = v6689;

    // 0x14186ee1e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3066;

    // 0x14186ee2a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6506;

    // 0x14186ee2e: mov rax, rcx
    rax = v6708;

    // 0x14186ee35: mov r11, rax
    r11 = v6712;

    // 0x14186ef01: mov rax, rcx
    rax = v6937;

    // 0x14186ef14: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6457;

    // 0x14186ef1b: sub rax, rsi
    rax = t126;

    // 0x14186ef1e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4938;

    // 0x14186ef25: imul rax, r9
    rax = v7117;

    // 0x14186ef29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6442;

    // 0x14186ef2d: add rcx, rax
    rcx = v7127;

    // 0x14186ef30: mov rdx, rax
    rdx = v7127;

    // 0x14186ef33: sub rbx, rcx
    rbx = t127;

    // 0x14186ef36: mov r15, qword ptr [rbp - 0x30]
    r15 = v5299;

    // 0x14186ef3a: mov rax, r15
    rax = v7151;

    // 0x14186ef41: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3079;

    // 0x14186ef45: sub rcx, rsi
    rcx = t128;

    // 0x14186ef48: sub rcx, rax
    rcx = v7161;

    // 0x14186ef4b: sub rcx, rdx
    rcx = t129;

    // 0x14186ef4e: add rdx, rsi
    rdx = t130;

    // 0x14186ef51: sub rbx, rax
    rbx = v7143;

    // 0x14186ef54: add rdx, rax
    rdx = v7185;

    // 0x14186ef57: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5456;

    // 0x14186ef62: sub rbx, rcx
    rbx = v7193;

    // 0x14186ef65: add rdx, rcx
    rdx = v7201;

    // 0x14186ef68: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6251;

    // 0x14186ef6f: mov rax, rdi
    rax = v7231;

    // 0x14186ef72: mov r10, qword ptr [rbp - 0x98]
    r10 = v5903;

    // 0x14186ef79: or rax, r10
    rax = v7235;

    // 0x14186ef7c: mov rcx, rax
    rcx = v7237;

    // 0x14186ef7f: mov r11, rax
    r11 = v7237;

    // 0x14186ef86: mov r14, qword ptr [rbp - 0x38]
    r14 = v5852;

    // 0x14186ef8a: or rcx, r14
    rcx = v7259;

    // 0x14186ef95: add rdx, rbx
    rdx = v7223;

    // 0x14186efa6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3105;

    // 0x14186efaa: add rax, rdx
    rax = t131;

    // 0x14186efad: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3025;

    // 0x14186efb4: sub rcx, rdx
    rcx = t132;

    // 0x14186efc1: mov r8, qword ptr [rbp - 0x18]
    r8 = v2820;

    // 0x14186efc8: add rax, rdx
    rax = t133;

    // 0x14186efcb: sub rcx, rdx
    rcx = t134;

    // 0x14186efd8: add rdx, rcx
    rdx = t135;

    // 0x14186efe6: mov r8, qword ptr [rbp - 0x78]
    r8 = v2848;

    // 0x14186efea: or r8, rcx
    r8 = v7367;

    // 0x14186efed: mov rcx, r14
    rcx = v7259;

    // 0x14186eff0: or rcx, rsi
    rcx = v7209;

    // 0x14186eff3: or r8, r10
    r8 = v7235;

    // 0x14186eff6: or r8, rdi
    r8 = v7231;

    // 0x14186eff9: or r8, rcx
    r8 = v7385;

    // 0x14186effc: mov rsi, rcx
    rsi = v7385;

    // 0x14186f003: or r8, r15
    r8 = v7151;

    // 0x14186f00a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2971;

    // 0x14186f011: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5013;

    // 0x14186f018: sub rdx, rcx
    rdx = v7437;

    // 0x14186f020: add r8, rax
    r8 = v7335;

    // 0x14186f027: sub rax, rcx
    rax = v7335;

    // 0x14186f02a: sub rax, rdx
    rax = v7472;

    // 0x14186f02d: add rdx, rcx
    rdx = v7439;

    // 0x14186f030: imul rax, r9
    rax = v7480;

    // 0x14186f034: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2956;

    // 0x14186f038: sub rcx, rdx
    rcx = v7500;

    // 0x14186f03b: add rdx, rax
    rdx = v7496;

    // 0x14186f03e: sub rcx, rax
    rcx = t136;

    // 0x14186f041: or rsi, r11
    rsi = v7246;

    // 0x14186f044: or rsi, r15
    rsi = v7151;

    // 0x14186f04f: add rcx, rdx
    rcx = v7510;

    // 0x14186f056: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4768;

    // 0x14186f05d: mov eax, edi
    rax = t137;

    // 0x14186f05f: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3092;

    // 0x14186f066: or eax, esi
    rax = t138;

    // 0x14186f068: lea ecx, [rdi + rsi]
    rcx = t139;

    // 0x14186f06b: mov edx, ecx
    rdx = t139;

    // 0x14186f06d: sub ecx, eax
    rcx = t140;

    // 0x14186f06f: mov eax, esi
    rax = t141;

    // 0x14186f076: and eax, ebx
    rax = t142;

    // 0x14186f078: and edx, ebx
    rdx = t143;

    // 0x14186f07a: and ecx, ebx
    rcx = t144;

    // 0x14186f082: mov r10, rdi
    r10 = v7574;

    // 0x14186f085: shr r10, 0x1b
    r10 = t145;

    // 0x14186f089: mov r8, rsi
    r8 = v7579;

    // 0x14186f08c: shr r8, 0x1b
    r8 = t146;

    // 0x14186f090: mov r13d, r8d
    r13 = t147;

    // 0x14186f093: and r13d, r12d
    r13 = t148;

    // 0x14186f096: lea ebx, [r10 + r8]
    rbx = t149;

    // 0x14186f09a: or r8d, r10d
    r8 = t150;

    // 0x14186f0a2: seta r11b
    r11 = t151;

    // 0x14186f0ab: seta r9b
    r9 = t152;

    // 0x14186f0af: add ebx, r11d
    rbx = t153;

    // 0x14186f0b2: mov eax, ebx
    rax = t153;

    // 0x14186f0b4: and eax, r12d
    rax = t154;

    // 0x14186f0b7: sub ebx, r8d
    rbx = t155;

    // 0x14186f0ba: sub ebx, r9d
    rbx = t156;

    // 0x14186f0bd: and r12d, ebx
    r12 = t157;

    // 0x14186f0c0: shl rbx, 0x1b
    rbx = t158;

    // 0x14186f0c4: or rcx, rbx
    rcx = t159;

    // 0x14186f0c7: shr rsi, 0x36
    rsi = t160;

    // 0x14186f0cb: shr rdi, 0x36
    rdi = t161;

    // 0x14186f0cf: mov edx, edi
    rdx = t162;

    // 0x14186f0d1: or edx, esi
    rdx = t163;

    // 0x14186f0d8: seta bl
    rbx = t164;

    // 0x14186f0e5: mov r15, qword ptr [rbp - 0x138]
    r15 = v4262;

    // 0x14186f0ec: mov r14, qword ptr [rbp - 0x128]
    r14 = v4388;

    // 0x14186f0f8: add r10d, r11d
    r10 = t165;

    // 0x14186f105: sete r13b
    r13 = t166;

    // 0x14186f109: and r13d, r11d
    r13 = t167;

    // 0x14186f10c: or r13d, ebx
    r13 = t168;

    // 0x14186f114: seta bl
    rbx = t169;

    // 0x14186f117: add r8d, r9d
    r8 = t170;

    // 0x14186f11a: neg r8d
    r8 = t171;

    // 0x14186f126: sete al
    rax = t172;

    // 0x14186f129: and eax, r9d
    rax = t173;

    // 0x14186f12c: or eax, ebx
    rax = t174;

    // 0x14186f12e: add eax, edx
    rax = t175;

    // 0x14186f130: add edi, esi
    rdi = t176;

    // 0x14186f132: add edi, r13d
    rdi = t177;

    // 0x14186f135: sub edi, eax
    rdi = t178;

    // 0x14186f141: and rcx, rax
    rcx = t179;

    // 0x14186f144: shl rdi, 0x36
    rdi = t180;

    // 0x14186f148: or rcx, rdi
    rcx = t181;

    // 0x14186f14b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6712;

    // 0x14186f15b: mov rax, qword ptr [rbp - 0x20]
    rax = v6827;

    // 0x14186f166: mov rax, qword ptr [rbp - 0x118]
    rax = v6544;

    // 0x14186f16f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6390;

    // 0x14186f17d: mov r13, qword ptr [rbp - 0x168]
    r13 = v3053;

    // 0x14186f184: sub r13, rcx
    r13 = t182;

    // 0x14186f187: mov r8, r13
    r8 = v8057;

    // 0x14186f1a7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6594;

    // 0x14186f219: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x14186f220: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6273;

    // 0x14186f22b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7283;

    // 0x14186f234: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7555;

    // 0x14186f23d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7453;

    // 0x14186f260: or r9, rax
    r9 = v8392;

    // 0x14186f263: sub r9, rcx
    r9 = t183;

    // 0x14186f266: lea rax, [r8 + rcx]
    rax = v7986;

    // 0x14186f26a: sub r9, r8
    r9 = v8413;

    // 0x14186f26d: mov rcx, r13
    rcx = v8057;

    // 0x14186f270: sub rcx, r8
    rcx = v8431;

    // 0x14186f273: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4938;

    // 0x14186f27a: imul r9, r14
    r9 = v8423;

    // 0x14186f27e: add rax, r9
    rax = t184;

    // 0x14186f281: sub rcx, r9
    rcx = t185;

    // 0x14186f284: mov r8, qword ptr [rbp - 0x48]
    r8 = v7533;

    // 0x14186f28c: add rcx, rax
    rcx = v8447;

    // 0x14186f2a1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3066;

    // 0x14186f2a5: mov rcx, rsi
    rcx = v8490;

    // 0x14186f2ac: add rcx, qword ptr [rbp - 0x58]
    rcx = v7097;

    // 0x14186f2be: imul rcx, r14
    rcx = v8498;

    // 0x14186f2c2: add rdx, rcx
    rdx = v8512;

    // 0x14186f2cc: mov rdi, rsi
    rdi = v8490;

    // 0x14186f2d6: add rax, rdx
    rax = v8516;

    // 0x14186f2e1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5299;

    // 0x14186f2e5: or rcx, r14
    rcx = v8441;

    // 0x14186f2e8: mov rsi, qword ptr [rbp - 0x190]
    rsi = v2792;

    // 0x14186f2ef: imul rcx, rsi
    rcx = v8577;

    // 0x14186f2f3: mov rax, rcx
    rax = v8579;

    // 0x14186f300: imul rax, r8
    rax = t186;

    // 0x14186f304: add rax, qword ptr [rbp - 0x188]
    rax = t187;

    // 0x14186f30d: add rdx, qword ptr [rbp - 0x198]
    rdx = v2886;

    // 0x14186f31e: imul rcx, rdi
    rcx = t188;

    // 0x14186f322: imul rsi, r8
    rsi = t189;

    // 0x14186f326: add rdx, rcx
    rdx = t190;

    // 0x14186f329: add rsi, rcx
    rsi = t191;

    // 0x14186f32c: mov rcx, rsi
    rcx = v8627;

    // 0x14186f32f: mov r15, qword ptr [rbp - 0x90]
    r15 = v5456;

    // 0x14186f33a: add rax, rdx
    rax = v8591;

    // 0x14186f33d: sub rcx, rdx
    rcx = v8635;

    // 0x14186f340: mov r13, qword ptr [rbp - 0x60]
    r13 = v7261;

    // 0x14186f348: add rcx, rax
    rcx = v8643;

    // 0x14186f353: mov al, byte ptr [rbp - 2]
    rax = t192;

    // 0x14186f356: and al, byte ptr [rbp - 1]
    rax = t193;

    // 0x14186f359: and al, byte ptr [rbp - 3]
    rax = t194;

    // 0x14186f35c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2820;

    // 0x14186f362: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4191;

    // 0x14186f368: movzx eax, al
    rax = t195;

    // 0x14186f37c: mov r8, qword ptr [rbp - 0x130]
    r8 = v4994;

    // 0x14186f393: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4010;

    // 0x14186f3a1: or rdx, r14
    rdx = v8441;

    // 0x14186f3a4: or rdx, rcx
    rdx = v8789;

    // 0x14186f3a7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4846;

    // 0x14186f3ab: or rdx, rbx
    rdx = v8796;

    // 0x14186f3ae: or rdx, rax
    rdx = v8805;

    // 0x14186f3b1: or rdx, rsi
    rdx = v8812;

    // 0x14186f3b4: or rdx, r8
    rdx = v8819;

    // 0x14186f3b7: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3131;

    // 0x14186f3be: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3620;

    // 0x14186f3c5: sub rax, rsi
    rax = t196;

    // 0x14186f3c8: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3118;

    // 0x14186f3cf: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3793;

    // 0x14186f3d6: sbb rcx, rdi
    rcx = t197;

    // 0x14186f3d9: imul rcx, rdx
    rcx = v8849;

    // 0x14186f3dd: mul rdx
    rax = v8837;
    rdx = t198;

    // 0x14186f3e0: add rdx, rcx
    rdx = t199;

    // 0x14186f3e3: add rax, rsi
    rax = t200;

    // 0x14186f3e6: adc rdx, rdi
    rdx = t201;

    // 0x14186f3f9: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3317;

    // 0x14186f400: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4783;

    // 0x14186f407: sub r11, rcx
    r11 = t202;

    // 0x14186f40a: mov rax, r11
    rax = v8916;

    // 0x14186f411: add rcx, rax
    rcx = v8914;

    // 0x14186f414: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5013;

    // 0x14186f41b: sub rdx, rcx
    rdx = t203;

    // 0x14186f41e: imul rdx, r14
    rdx = v8940;

    // 0x14186f422: add rax, rdx
    rax = v8948;

    // 0x14186f425: sub r11, rax
    r11 = t204;

    // 0x14186f428: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3025;

    // 0x14186f42f: sub r9, rcx
    r9 = t205;

    // 0x14186f432: lea rax, [rcx + rdx]
    rax = t206;

    // 0x14186f436: sub r9, rdx
    r9 = t207;

    // 0x14186f443: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2986;

    // 0x14186f46c: add rsi, rdi
    rsi = v9014;

    // 0x14186f46f: imul rsi, r14
    rsi = v9016;

    // 0x14186f473: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5299;

    // 0x14186f493: sub r9, rcx
    r9 = v8980;

    // 0x14186f49a: add rax, rcx
    rax = v8978;

    // 0x14186f49d: sub r11, rcx
    r11 = v8960;

    // 0x14186f4a0: add rax, r9
    rax = v9072;

    // 0x14186f4a3: mov rcx, r11
    rcx = v9080;

    // 0x14186f4a6: sub rcx, r9
    rcx = v9096;

    // 0x14186f4ad: add rcx, rax
    rcx = v9088;

    // 0x14186f4c6: sub rax, rdx
    rax = v9131;

    // 0x14186f4e0: add rax, rdx
    rax = v9156;

    // 0x14186f4e3: mov r14, qword ptr [rbp - 0x28]
    r14 = v7237;

    // 0x14186f4eb: add rax, rcx
    rax = v9158;

    // 0x14186f504: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3051;

    // 0x14186f50b: add rax, rcx
    rax = v9197;

    // 0x14186f50e: mov r11, qword ptr [rbp - 0x160]
    r11 = v4647;

    // 0x14186f52d: add rcx, qword ptr [rbp - 0x120]
    rcx = t208;

    // 0x14186f534: sub rcx, rdx
    rcx = v9231;

    // 0x14186f541: add r9, rcx
    r9 = t209;

    // 0x14186f54c: mov rcx, r11
    rcx = v9207;

    // 0x14186f552: add rcx, rdx
    rcx = v9263;

    // 0x14186f555: mov rdx, rcx
    rdx = v9271;

    // 0x14186f565: add rcx, r9
    rcx = v9283;

    // 0x14186f570: sub rdi, r8
    rdi = v9034;

    // 0x14186f585: sub rdi, rcx
    rdi = v9310;

    // 0x14186f59c: add rax, r8
    rax = v9354;

    // 0x14186f59f: add rax, rcx
    rax = v9362;

    // 0x14186f5a2: add rax, rdx
    rax = v9370;

    // 0x14186f5c0: pop rbp
    rbp = v2057;

    // 0x14046270e: mov rsp, r12
    rsp = v8319;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8334;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8347;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8360;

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
    r9 = v8469;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8549;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8665;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t210;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9110;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v9436;

    // 0x14000b5b6: mov rax, rcx
    rax = v9430;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v9487;

    // 0x14000b5c6: imul r10, r8
    r10 = t211;

    // 0x14000b5ca: mov rbx, r10
    rbx = v9573;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t212;

    // 0x14000b5d1: mov rcx, r10
    rcx = v9573;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t213;

    // 0x14000b5d8: shr rbx, cl
    rbx = t214;

    // 0x14000b5e5: xor rbx, r10
    rbx = t215;

    // 0x14000b5e8: imul rbx, r8
    rbx = t216;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t217;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t218;

    // 0x14000b5f3: or rax, r9
    rax = t219;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t220;

    // 0x14000b61a: xor rdi, rdx
    rdi = t221;

    // 0x14000b61d: xor rdi, rax
    rdi = t222;

    // 0x14000b620: imul rbx, rcx
    rbx = t223;

    // 0x14000b62b: sub rax, rbx
    rax = t224;

    // 0x14000b62e: mov rcx, rdi
    rcx = v9664;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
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
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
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
    *(uint8_t*)0x7fff001feecf = t246;
    *(uint8_t*)0x7fff001feece = t247;
    *(uint8_t*)0x7fff001feecd = t248;
    *(uint8_t*)0x7fff001feecc = t249;
    *(uint8_t*)0x7fff001feecb = t250;
    *(uint8_t*)0x7fff001feeca = t251;
    *(uint8_t*)0x7fff001feec9 = t252;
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
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001fef2f = t260;
    *(uint8_t*)0x7fff001fef2e = t261;
    *(uint8_t*)0x7fff001fef2d = t262;
    *(uint8_t*)0x7fff001fef2c = t263;
    *(uint8_t*)0x7fff001fef2b = t264;
    *(uint8_t*)0x7fff001fef2a = t265;
    *(uint8_t*)0x7fff001fef29 = t266;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t267;
    *(uint8_t*)0x7fff001fef3e = t268;
    *(uint8_t*)0x7fff001fef3d = t269;
    *(uint8_t*)0x7fff001fef3c = t270;
    *(uint8_t*)0x7fff001fef3b = t271;
    *(uint8_t*)0x7fff001fef3a = t272;
    *(uint8_t*)0x7fff001fef39 = t273;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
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

    // 0x1403e8181: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008b06d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008b07e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14186e173: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14186e19a: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t309;
    *(uint8_t*)0x7fff001feca6 = t310;
    *(uint8_t*)0x7fff001feca5 = t311;
    *(uint8_t*)0x7fff001feca4 = t312;
    *(uint8_t*)0x7fff001feca3 = t313;
    *(uint8_t*)0x7fff001feca2 = t314;
    *(uint8_t*)0x7fff001feca1 = t315;
    *(uint64_t*)0x7fff001feca0 = v2792;

    // 0x14186e1c2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd308893160e1a35;

    // 0x14186e1c9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2848;

    // 0x14186e1d9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd308893160e1a36;

    // 0x14186e1f5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t316;
    *(uint8_t*)0x7fff001fec9e = t317;
    *(uint8_t*)0x7fff001fec9d = t318;
    *(uint8_t*)0x7fff001fec9c = t319;
    *(uint8_t*)0x7fff001fec9b = t320;
    *(uint8_t*)0x7fff001fec9a = t321;
    *(uint8_t*)0x7fff001fec99 = t322;
    *(uint64_t*)0x7fff001fec98 = v2886;

    // 0x14186e221: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t323;
    *(uint8_t*)0x7fff001fecae = t324;
    *(uint8_t*)0x7fff001fecad = t325;
    *(uint8_t*)0x7fff001fecac = t326;
    *(uint8_t*)0x7fff001fecab = t327;
    *(uint8_t*)0x7fff001fecaa = t328;
    *(uint8_t*)0x7fff001feca9 = t329;
    *(uint64_t*)0x7fff001feca8 = v2807;

    // 0x14186e230: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t330;
    *(uint8_t*)0x7fff001fedc6 = t331;
    *(uint8_t*)0x7fff001fedc5 = t332;
    *(uint8_t*)0x7fff001fedc4 = t333;
    *(uint8_t*)0x7fff001fedc3 = t334;
    *(uint8_t*)0x7fff001fedc2 = t335;
    *(uint8_t*)0x7fff001fedc1 = t336;
    *(uint64_t*)0x7fff001fedc0 = v2956;

    // 0x14186e242: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t337;
    *(uint8_t*)0x7fff001fece6 = t338;
    *(uint8_t*)0x7fff001fece5 = t339;
    *(uint8_t*)0x7fff001fece4 = t340;
    *(uint8_t*)0x7fff001fece3 = t341;
    *(uint8_t*)0x7fff001fece2 = t342;
    *(uint8_t*)0x7fff001fece1 = t343;
    *(uint64_t*)0x7fff001fece0 = v2971;

    // 0x14186e24d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa7;
    *(uint8_t*)0x7fff001fed46 = 0xbb;
    *(uint8_t*)0x7fff001fed45 = 0x4d;
    *(uint8_t*)0x7fff001fed44 = 0xaa;
    *(uint8_t*)0x7fff001fed43 = 0x69;
    *(uint8_t*)0x7fff001fed42 = 0xc6;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v2986;

    // 0x14186e259: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t344;
    *(uint8_t*)0x7fff001fee16 = t345;
    *(uint8_t*)0x7fff001fee15 = t346;
    *(uint8_t*)0x7fff001fee14 = t347;
    *(uint8_t*)0x7fff001fee13 = t348;
    *(uint8_t*)0x7fff001fee12 = t349;
    *(uint8_t*)0x7fff001fee11 = t350;
    *(uint64_t*)0x7fff001fee10 = v2999;

    // 0x14186e262: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3012;

    // 0x14186e26b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t351;
    *(uint8_t*)0x7fff001fed4e = t352;
    *(uint8_t*)0x7fff001fed4d = t353;
    *(uint8_t*)0x7fff001fed4c = t354;
    *(uint8_t*)0x7fff001fed4b = t355;
    *(uint8_t*)0x7fff001fed4a = t356;
    *(uint8_t*)0x7fff001fed49 = t357;
    *(uint64_t*)0x7fff001fed48 = v3025;

    // 0x14186e27a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x14186e28e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t358;
    *(uint8_t*)0x7fff001fecce = t359;
    *(uint8_t*)0x7fff001feccd = t360;
    *(uint8_t*)0x7fff001feccc = t361;
    *(uint8_t*)0x7fff001feccb = t362;
    *(uint8_t*)0x7fff001fecca = t363;
    *(uint8_t*)0x7fff001fecc9 = t364;
    *(uint64_t*)0x7fff001fecc8 = v3053;

    // 0x14186e29d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3066;

    // 0x14186e2a9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v3079;

    // 0x14186e2b5: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t372;
    *(uint8_t*)0x7fff001fecde = t373;
    *(uint8_t*)0x7fff001fecdd = t374;
    *(uint8_t*)0x7fff001fecdc = t375;
    *(uint8_t*)0x7fff001fecdb = t376;
    *(uint8_t*)0x7fff001fecda = t377;
    *(uint8_t*)0x7fff001fecd9 = t378;
    *(uint64_t*)0x7fff001fecd8 = v3092;

    // 0x14186e2c4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t379;
    *(uint8_t*)0x7fff001fedee = t380;
    *(uint8_t*)0x7fff001feded = t381;
    *(uint8_t*)0x7fff001fedec = t382;
    *(uint8_t*)0x7fff001fedeb = t383;
    *(uint8_t*)0x7fff001fedea = t384;
    *(uint8_t*)0x7fff001fede9 = t385;
    *(uint64_t*)0x7fff001fede8 = v3105;

    // 0x14186e2d0: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3118;

    // 0x14186e2df: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3131;

    // 0x14186e2f8: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fec77 = t337;
    *(uint8_t*)0x7fff001fec76 = t338;
    *(uint8_t*)0x7fff001fec75 = t339;
    *(uint8_t*)0x7fff001fec74 = t340;
    *(uint8_t*)0x7fff001fec73 = t341;
    *(uint8_t*)0x7fff001fec72 = t342;
    *(uint8_t*)0x7fff001fec71 = t343;
    *(uint64_t*)0x7fff001fec70 = v2971;

    // 0x14186e306: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x2f;
    *(uint8_t*)0x7fff001fee1e = 0x8a;
    *(uint8_t*)0x7fff001fee1d = 0xd2;
    *(uint8_t*)0x7fff001fee1c = 0xc3;
    *(uint8_t*)0x7fff001fee1b = 0x32;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0x45;
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x14186e310: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3051;

    // 0x14186e31a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3192;

    // 0x14186e32e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2880;

    // 0x14186e349: movdqu xmm0, xmmword ptr [rdi + rdx]
    *(bytes<0>*)<sym> = t386;

    // 0x14186e375: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t387;

    // 0x14186e382: and eax, esi
    *(bytes<0>*)<sym> = t388;

    // 0x14186e384: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint32_t*)0x7fff001fedf8 = v3319;

    // 0x14186e38c: mov r14d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x14186e38f: and r14d, esi
    *(bytes<0>*)<sym> = t393;

    // 0x14186e392: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t394;

    // 0x14186e398: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t395;
    *(uint8_t*)0x7fff001fed56 = t396;
    *(uint8_t*)0x7fff001fed55 = t397;
    *(uint8_t*)0x7fff001fed54 = t398;
    *(uint8_t*)0x7fff001fed53 = t399;
    *(uint8_t*)0x7fff001fed52 = t400;
    *(uint8_t*)0x7fff001fed51 = t401;
    *(uint64_t*)0x7fff001fed50 = v3317;

    // 0x14186e39f: and edx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x14186e3b4: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x14186e3bb: mov r12d, r10d
    *(bytes<0>*)<sym> = t403;

    // 0x14186e3be: and r12d, esi
    *(bytes<0>*)<sym> = t404;

    // 0x14186e3c5: mov ecx, r9d
    *(bytes<0>*)<sym> = t405;

    // 0x14186e3c8: and ecx, esi
    *(bytes<0>*)<sym> = t406;

    // 0x14186e3ca: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t407;
    *(uint8_t*)0x7fff001fee02 = t408;
    *(uint8_t*)0x7fff001fee01 = t409;
    *(uint32_t*)0x7fff001fee00 = v3423;

    // 0x14186e3d0: cmp r14d, edx
    *(bytes<0>*)<sym> = t410;

    // 0x14186e3d7: lea r13d, [r15 + r9]
    *(bytes<0>*)<sym> = t411;

    // 0x14186e3db: add r10d, r13d
    *(bytes<0>*)<sym> = t412;

    // 0x14186e3ec: mov r10d, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x14186e3ef: shl r10d, 0xa
    *(bytes<0>*)<sym> = t414;

    // 0x14186e3f3: or r10d, eax
    *(bytes<0>*)<sym> = t415;

    // 0x14186e3f6: and ecx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x14186e40d: add r10d, esi
    *(bytes<0>*)<sym> = t417;

    // 0x14186e412: cmp r12d, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x14186e41a: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t419;

    // 0x14186e424: and ecx, r15d
    *(bytes<0>*)<sym> = t420;

    // 0x14186e427: or ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x14186e429: add ecx, r10d
    *(bytes<0>*)<sym> = t422;

    // 0x14186e443: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t423;
    *(uint8_t*)0x7fff001fecbe = t424;
    *(uint8_t*)0x7fff001fecbd = t425;
    *(uint8_t*)0x7fff001fecbc = t426;
    *(uint8_t*)0x7fff001fecbb = t427;
    *(uint8_t*)0x7fff001fecba = t428;
    *(uint8_t*)0x7fff001fecb9 = t429;
    *(uint64_t*)0x7fff001fecb8 = v3620;

    // 0x14186e44a: lea edx, [r11 + r14]
    *(bytes<0>*)<sym> = t430;

    // 0x14186e453: and edx, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x14186e458: cmp dword ptr [rbp - 0x38], edx
    *(bytes<0>*)<sym> = t432;

    // 0x14186e45f: add r8d, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x14186e462: add r9d, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x14186e46f: add edi, esi
    *(bytes<0>*)<sym> = t435;

    // 0x14186e471: and eax, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x14186e475: cmp dword ptr [rbp - 0x30], eax
    *(bytes<0>*)<sym> = t437;

    // 0x14186e47d: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t438;

    // 0x14186e487: and eax, r11d
    *(bytes<0>*)<sym> = t439;

    // 0x14186e48a: or eax, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x14186e48c: add eax, edi
    *(bytes<0>*)<sym> = t441;

    // 0x14186e498: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t442;
    *(uint8_t*)0x7fff001fecb6 = t443;
    *(uint8_t*)0x7fff001fecb5 = t444;
    *(uint8_t*)0x7fff001fecb4 = t445;
    *(uint8_t*)0x7fff001fecb3 = t446;
    *(uint8_t*)0x7fff001fecb2 = t447;
    *(uint8_t*)0x7fff001fecb1 = t448;
    *(uint64_t*)0x7fff001fecb0 = v3793;

    // 0x14186e49f: movq xmm0, r10
    *(bytes<0>*)<sym> = t449;

    // 0x14186e4a4: movq xmm1, rdx
    *(bytes<0>*)<sym> = t450;

    // 0x14186e4a9: punpcklqdq xmm0, xmm1
    *(bytes<0>*)<sym> = t451;

    // 0x14186e4b7: movdqu xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001fec7f = t442;
    *(uint8_t*)0x7fff001fec7e = t443;
    *(uint8_t*)0x7fff001fec7d = t444;
    *(uint8_t*)0x7fff001fec7c = t445;
    *(uint8_t*)0x7fff001fec7b = t446;
    *(uint8_t*)0x7fff001fec7a = t447;
    *(uint8_t*)0x7fff001fec79 = t448;
    *(uint8_t*)0x7fff001fec78 = t452;
    *(uint8_t*)0x7fff001fec77 = t453;
    *(uint8_t*)0x7fff001fec76 = t454;
    *(uint8_t*)0x7fff001fec75 = t455;
    *(uint8_t*)0x7fff001fec74 = t456;
    *(uint8_t*)0x7fff001fec73 = t457;
    *(uint8_t*)0x7fff001fec72 = t458;
    *(uint8_t*)0x7fff001fec71 = t459;
    *(uint128_t*)0x7fff001fec70 = v3817;

    // 0x14186e566: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdd599889bbe04d90;

    // 0x14186e5f9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4010;

    // 0x14186e60c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7f3394b0a688aa3a;

    // 0x14186e613: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4191;

    // 0x14186e641: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0xc3;
    *(uint8_t*)0x7fff001fecfe = 0x3e;
    *(uint8_t*)0x7fff001fecfd = 0xc1;
    *(uint8_t*)0x7fff001fecfc = 0xb6;
    *(uint8_t*)0x7fff001fecfb = 0xc5;
    *(uint8_t*)0x7fff001fecfa = 0xf4;
    *(uint8_t*)0x7fff001fecf9 = 0xe1;
    *(uint64_t*)0x7fff001fecf8 = v4262;

    // 0x14186e6b3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0xb5;
    *(uint64_t*)0x7fff001fed08 = v4388;

    // 0x14186e794: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x63;
    *(uint8_t*)0x7fff001fecd6 = 0x3c;
    *(uint8_t*)0x7fff001fecd5 = 0x48;
    *(uint8_t*)0x7fff001fecd4 = 0x3b;
    *(uint8_t*)0x7fff001fecd3 = 0x73;
    *(uint8_t*)0x7fff001fecd2 = 0xbb;
    *(uint8_t*)0x7fff001fecd1 = 0xc9;
    *(uint64_t*)0x7fff001fecd0 = v4647;

    // 0x14186e7eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x40f08ccc94f16fd2;

    // 0x14186e7fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t460;
    *(uint8_t*)0x7fff001fed76 = t461;
    *(uint8_t*)0x7fff001fed75 = t462;
    *(uint8_t*)0x7fff001fed74 = t463;
    *(uint8_t*)0x7fff001fed73 = t464;
    *(uint8_t*)0x7fff001fed72 = t465;
    *(uint8_t*)0x7fff001fed71 = t466;
    *(uint64_t*)0x7fff001fed70 = v4768;

    // 0x14186e811: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t467;
    *(uint8_t*)0x7fff001fecee = t468;
    *(uint8_t*)0x7fff001feced = t469;
    *(uint8_t*)0x7fff001fecec = t470;
    *(uint8_t*)0x7fff001feceb = t471;
    *(uint8_t*)0x7fff001fecea = t472;
    *(uint8_t*)0x7fff001fece9 = t473;
    *(uint64_t*)0x7fff001fece8 = v4783;

    // 0x14186e85b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4846;

    // 0x14186e8a2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4938;

    // 0x14186e8c9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcb3feff008c698da;

    // 0x14186e8d3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4994;

    // 0x14186e916: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf027822e8b90b00f;

    // 0x14186e91d: mov byte ptr [rbp - 7], r11b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14186e931: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5013;

    // 0x14186e96f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe9bc7f6b0aca6fc3;

    // 0x14186e979: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14186e9ab: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xe1;
    *(uint8_t*)0x7fff001fecf6 = 0xa;
    *(uint8_t*)0x7fff001fecf5 = 0xbb;
    *(uint8_t*)0x7fff001fecf4 = 0xf1;
    *(uint8_t*)0x7fff001fecf3 = 0x66;
    *(uint8_t*)0x7fff001fecf2 = 0x5e;
    *(uint8_t*)0x7fff001fecf1 = 0xd9;
    *(uint64_t*)0x7fff001fecf0 = v5251;

    // 0x14186e9d1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5299;

    // 0x14186ea54: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5456;

    // 0x14186ea6c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x51461532193351c4;

    // 0x14186ea73: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14186eab3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x97e570e6dfe80217;

    // 0x14186eaba: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14186eaf7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f358fa0575a8d17;

    // 0x14186eafd: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14186ebac: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5852;

    // 0x14186ebd2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5903;

    // 0x14186ebea: cmp r11, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x14186ebf1: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t475;
    *(uint8_t*)0x7fff001fee2d = t475;

    // 0x14186ec2e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x14186ec35: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t477;
    *(uint8_t*)0x7fff001fee2e = t477;

    // 0x14186ec72: cmp rbx, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x14186ec79: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t479;
    *(uint8_t*)0x7fff001fee2f = t479;

    // 0x14186ecac: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t480;
    *(uint8_t*)0x7fff001fed16 = t481;
    *(uint8_t*)0x7fff001fed15 = t482;
    *(uint8_t*)0x7fff001fed14 = t483;
    *(uint8_t*)0x7fff001fed13 = t484;
    *(uint8_t*)0x7fff001fed12 = t485;
    *(uint8_t*)0x7fff001fed11 = t486;
    *(uint64_t*)0x7fff001fed10 = v6142;

    // 0x14186ece6: mov ecx, r12d
    *(bytes<0>*)<sym> = t487;

    // 0x14186ecef: movzx ecx, cl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x14186ecf5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6251;

    // 0x14186ed03: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x19;
    *(uint8_t*)0x7fff001fed6e = 0x11;
    *(uint8_t*)0x7fff001fed6d = 0x14;
    *(uint8_t*)0x7fff001fed6c = 0x30;
    *(uint8_t*)0x7fff001fed6b = 0xef;
    *(uint8_t*)0x7fff001fed6a = 0xa5;
    *(uint8_t*)0x7fff001fed69 = 0x8;
    *(uint64_t*)0x7fff001fed68 = v6273;

    // 0x14186ed87: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6442;

    // 0x14186ed8e: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t490;
    *(uint8_t*)0x7fff001fed3e = t491;
    *(uint8_t*)0x7fff001fed3d = t492;
    *(uint8_t*)0x7fff001fed3c = t493;
    *(uint8_t*)0x7fff001fed3b = t494;
    *(uint8_t*)0x7fff001fed3a = t495;
    *(uint8_t*)0x7fff001fed39 = t496;
    *(uint64_t*)0x7fff001fed38 = v6457;

    // 0x14186edae: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6506;

    // 0x14186edc8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6544;

    // 0x14186edd2: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6390;

    // 0x14186ede4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x8c;
    *(uint8_t*)0x7fff001feda9 = 0x87;
    *(uint64_t*)0x7fff001feda8 = v6594;

    // 0x14186edf2: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfe73785e;

    // 0x14186edfb: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6642;

    // 0x14186ee04: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186ee38: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6712;

    // 0x14186ee49: cmp r12, r15
    *(bytes<0>*)<sym> = v6346;

    // 0x14186ee5b: cmp rcx, r15
    *(bytes<0>*)<sym> = v6708;

    // 0x14186ee6d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6827;

    // 0x14186ee99: mov dword ptr [rbp - 0x7c], r14d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x14186eec2: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186eed0: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186eee1: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xde41cb;

    // 0x14186ef10: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1f;
    *(uint8_t*)0x7fff001feddb = 0x80;
    *(uint8_t*)0x7fff001fedda = 0x6f;
    *(uint8_t*)0x7fff001fedd9 = 0x20;
    *(uint64_t*)0x7fff001fedd8 = v7097;

    // 0x14186ef82: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7237;

    // 0x14186ef8d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7261;

    // 0x14186ef98: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t497;
    *(uint8_t*)0x7fff001fede6 = t498;
    *(uint8_t*)0x7fff001fede5 = t499;
    *(uint8_t*)0x7fff001fede4 = t500;
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint64_t*)0x7fff001fede0 = v7283;

    // 0x14186efff: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7385;

    // 0x14186f023: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t504;
    *(uint8_t*)0x7fff001fedbe = t505;
    *(uint8_t*)0x7fff001fedbd = t506;
    *(uint8_t*)0x7fff001fedbc = t507;
    *(uint8_t*)0x7fff001fedbb = t508;
    *(uint8_t*)0x7fff001fedba = t509;
    *(uint8_t*)0x7fff001fedb9 = t510;
    *(uint64_t*)0x7fff001fedb8 = v7453;

    // 0x14186f047: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7533;

    // 0x14186f052: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t511;
    *(uint8_t*)0x7fff001fedc6 = t512;
    *(uint8_t*)0x7fff001fedc5 = t513;
    *(uint8_t*)0x7fff001fedc4 = t514;
    *(uint8_t*)0x7fff001fedc3 = t515;
    *(uint8_t*)0x7fff001fedc2 = t516;
    *(uint8_t*)0x7fff001fedc1 = t517;
    *(uint64_t*)0x7fff001fedc0 = v7555;

    // 0x14186f05d: mov eax, edi
    *(bytes<0>*)<sym> = t518;

    // 0x14186f066: or eax, esi
    *(bytes<0>*)<sym> = t519;

    // 0x14186f068: lea ecx, [rdi + rsi]
    *(bytes<0>*)<sym> = t520;

    // 0x14186f06d: sub ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x14186f06f: mov eax, esi
    *(bytes<0>*)<sym> = t522;

    // 0x14186f076: and eax, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x14186f078: and edx, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x14186f07a: and ecx, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x14186f090: mov r13d, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x14186f093: and r13d, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x14186f096: lea ebx, [r10 + r8]
    *(bytes<0>*)<sym> = t528;

    // 0x14186f09a: or r8d, r10d
    *(bytes<0>*)<sym> = t529;

    // 0x14186f0a0: cmp eax, edx
    *(bytes<0>*)<sym> = t530;

    // 0x14186f0a9: cmp ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x14186f0af: add ebx, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x14186f0b4: and eax, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x14186f0b7: sub ebx, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x14186f0ba: sub ebx, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x14186f0bd: and r12d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x14186f0cf: mov edx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x14186f0d1: or edx, esi
    *(bytes<0>*)<sym> = t538;

    // 0x14186f0d5: cmp r13d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x14186f0f3: mov qword ptr [r13 + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v7813;

    // 0x14186f0f8: add r10d, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14186f0fe: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t541;

    // 0x14186f109: and r13d, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x14186f10c: or r13d, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x14186f111: cmp r12d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x14186f117: add r8d, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x14186f11a: neg r8d
    *(bytes<0>*)<sym> = t546;

    // 0x14186f11f: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t547;

    // 0x14186f129: and eax, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x14186f12c: or eax, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x14186f12e: add eax, edx
    *(bytes<0>*)<sym> = t550;

    // 0x14186f130: add edi, esi
    *(bytes<0>*)<sym> = t551;

    // 0x14186f132: add edi, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x14186f135: sub edi, eax
    *(bytes<0>*)<sym> = t553;

    // 0x14186f199: cmp eax, edx
    *(bytes<0>*)<sym> = 0xff8c87a2;

    // 0x14186f1ae: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x14186f1e8: test eax, eax
    *(bytes<0>*)<sym> = 0x4d;

    // 0x14186f1f0: cmp r11d, 0x1ffffb5
    *(bytes<0>*)<sym> = 0xfe00004c;

    // 0x14186f207: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1ffffb4;

    // 0x14186f216: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffffffb4;

    // 0x14186f227: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x19;
    *(uint8_t*)0x7fff001fee46 = 0x11;
    *(uint8_t*)0x7fff001fee45 = 0x14;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0xa5;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v8321;

    // 0x14186f22f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
    *(uint64_t*)0x7fff001fee48 = v8334;

    // 0x14186f238: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t561;
    *(uint8_t*)0x7fff001fee76 = t562;
    *(uint8_t*)0x7fff001fee75 = t563;
    *(uint8_t*)0x7fff001fee74 = t564;
    *(uint8_t*)0x7fff001fee73 = t565;
    *(uint8_t*)0x7fff001fee72 = t566;
    *(uint8_t*)0x7fff001fee71 = t567;
    *(uint64_t*)0x7fff001fee70 = v8347;

    // 0x14186f241: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t568;
    *(uint8_t*)0x7fff001fee96 = t569;
    *(uint8_t*)0x7fff001fee95 = t570;
    *(uint8_t*)0x7fff001fee94 = t571;
    *(uint8_t*)0x7fff001fee93 = t572;
    *(uint8_t*)0x7fff001fee92 = t573;
    *(uint8_t*)0x7fff001fee91 = t574;
    *(uint64_t*)0x7fff001fee90 = v8360;

    // 0x14186f28f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v8469;

    // 0x14186f2d9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1f;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0x6f;
    *(uint8_t*)0x7fff001fef31 = 0x20;
    *(uint64_t*)0x7fff001fef30 = v8549;

    // 0x14186f34b: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t582;
    *(uint8_t*)0x7fff001fef9e = t583;
    *(uint8_t*)0x7fff001fef9d = t584;
    *(uint8_t*)0x7fff001fef9c = t585;
    *(uint8_t*)0x7fff001fef9b = t586;
    *(uint8_t*)0x7fff001fef9a = t587;
    *(uint8_t*)0x7fff001fef99 = t588;
    *(uint64_t*)0x7fff001fef98 = v8665;

    // 0x14186f368: movzx eax, al
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x14186f3e9: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t591;
    *(uint8_t*)0x7fff001fefa6 = t592;
    *(uint8_t*)0x7fff001fefa5 = t593;
    *(uint8_t*)0x7fff001fefa4 = t594;
    *(uint8_t*)0x7fff001fefa3 = t595;
    *(uint8_t*)0x7fff001fefa2 = t596;
    *(uint8_t*)0x7fff001fefa1 = t597;
    *(uint64_t*)0x7fff001fefa0 = v8874;

    // 0x14186f3f1: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t598;
    *(uint8_t*)0x7fff001fefae = t599;
    *(uint8_t*)0x7fff001fefad = t600;
    *(uint8_t*)0x7fff001fefac = t601;
    *(uint8_t*)0x7fff001fefab = t602;
    *(uint8_t*)0x7fff001fefaa = t603;
    *(uint8_t*)0x7fff001fefa9 = t604;
    *(uint64_t*)0x7fff001fefa8 = v8882;

    // 0x14186f4b0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v9110;

    // 0x14186f4ee: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9172;

    // 0x14186f568: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9291;

    // 0x140462711: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x140462716;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t612;

    // 0x14046271e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x140462722;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t613;
    *(uint8_t*)0x7fff001feff6 = t614;
    *(uint8_t*)0x7fff001feff5 = t615;
    *(uint8_t*)0x7fff001feff4 = t616;
    *(uint8_t*)0x7fff001feff3 = t617;
    *(uint8_t*)0x7fff001feff2 = t618;
    *(uint8_t*)0x7fff001feff1 = t619;
    *(uint64_t*)0x7fff001feff0 = v9442;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t620;
    *(uint8_t*)0x7fff001fefee = t621;
    *(uint8_t*)0x7fff001fefed = t622;
    *(uint8_t*)0x7fff001fefec = t623;
    *(uint8_t*)0x7fff001fefeb = t624;
    *(uint8_t*)0x7fff001fefea = t625;
    *(uint8_t*)0x7fff001fefe9 = t626;
    *(uint64_t*)0x7fff001fefe8 = v9450;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t627;
    *(uint8_t*)0x7fff001fefe6 = t628;
    *(uint8_t*)0x7fff001fefe5 = t629;
    *(uint8_t*)0x7fff001fefe4 = t630;
    *(uint8_t*)0x7fff001fefe3 = t631;
    *(uint8_t*)0x7fff001fefe2 = t632;
    *(uint8_t*)0x7fff001fefe1 = t633;
    *(uint64_t*)0x7fff001fefe0 = v9482;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t634;
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint64_t*)0x7fff001fefd8 = v9480;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x9f = t641;
    *(uint8_t*)0x9e = t642;
    *(uint8_t*)0x9d = t643;
    *(uint8_t*)0x9c = t644;
    *(uint8_t*)0x9b = t645;
    *(uint8_t*)0x9a = t646;
    *(uint8_t*)0x99 = t647;
    *(uint64_t*)0x98 = v9629;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x540a93c084094a9a: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t648;
    *(uint8_t*)0x540a93c084094a9a = t648;

    // 0x540a93c084094a9c: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t649;
    *(uint8_t*)0x540a93c084094a9a = t649;

    // 0x540a93c084094a9e: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t650;
    *(uint8_t*)0x540a93c084094a9a = t650;

    // 0x540a93c084094aa0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t651;
    *(uint8_t*)0x540a93c084094a9a = t651;

    // 0x540a93c084094aa2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t652;
    *(uint8_t*)0x540a93c084094a9a = t652;

    // 0x540a93c084094aa4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t653;
    *(uint8_t*)0x540a93c084094a9a = t653;

    // 0x540a93c084094aa6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t654;
    *(uint8_t*)0x540a93c084094a9a = t654;

    // 0x540a93c084094aa8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t655;
    *(uint8_t*)0x540a93c084094a9a = t655;

    // 0x540a93c084094aaa: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t656;
    *(uint8_t*)0x540a93c084094a9a = t656;

    // 0x540a93c084094aac: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t657;
    *(uint8_t*)0x540a93c084094a9a = t657;

    // 0x540a93c084094aae: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t658;
    *(uint8_t*)0x540a93c084094a9a = t658;

    // 0x540a93c084094ab0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t659;
    *(uint8_t*)0x540a93c084094a9a = t659;

    // 0x540a93c084094ab2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t660;
    *(uint8_t*)0x540a93c084094a9a = t660;

    // 0x540a93c084094ab4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t661;
    *(uint8_t*)0x540a93c084094a9a = t661;

    // 0x540a93c084094ab6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t662;
    *(uint8_t*)0x540a93c084094a9a = t662;

    // 0x540a93c084094ab8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t663;
    *(uint8_t*)0x540a93c084094a9a = t663;

    // 0x540a93c084094aba: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t664;
    *(uint8_t*)0x540a93c084094a9a = t664;

    // 0x540a93c084094abc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t665;
    *(uint8_t*)0x540a93c084094a9a = t665;

    // 0x540a93c084094abe: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t666;
    *(uint8_t*)0x540a93c084094a9a = t666;

    // 0x540a93c084094ac0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t667;
    *(uint8_t*)0x540a93c084094a9a = t667;

    // 0x540a93c084094ac2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t668;
    *(uint8_t*)0x540a93c084094a9a = t668;

    // 0x540a93c084094ac4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t669;
    *(uint8_t*)0x540a93c084094a9a = t669;

    // 0x540a93c084094ac6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t670;
    *(uint8_t*)0x540a93c084094a9a = t670;

    // 0x540a93c084094ac8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t671;
    *(uint8_t*)0x540a93c084094a9a = t671;

    // 0x540a93c084094aca: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t672;
    *(uint8_t*)0x540a93c084094a9a = t672;

    // 0x540a93c084094acc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t673;
    *(uint8_t*)0x540a93c084094a9a = t673;

    // 0x540a93c084094ace: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t674;
    *(uint8_t*)0x540a93c084094a9a = t674;

    // 0x540a93c084094ad0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t675;
    *(uint8_t*)0x540a93c084094a9a = t675;

    // 0x540a93c084094ad2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t676;
    *(uint8_t*)0x540a93c084094a9a = t676;

    // 0x540a93c084094ad4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t677;
    *(uint8_t*)0x540a93c084094a9a = t677;

    // 0x540a93c084094ad6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t678;
    *(uint8_t*)0x540a93c084094a9a = t678;

    // 0x540a93c084094ad8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t679;
    *(uint8_t*)0x540a93c084094a9a = t679;

    // 0x540a93c084094ada: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t680;
    *(uint8_t*)0x540a93c084094a9a = t680;

    // 0x540a93c084094adc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t681;
    *(uint8_t*)0x540a93c084094a9a = t681;

    // 0x540a93c084094ade: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t682;
    *(uint8_t*)0x540a93c084094a9a = t682;

    // 0x540a93c084094ae0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t683;
    *(uint8_t*)0x540a93c084094a9a = t683;

    // 0x540a93c084094ae2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t684;
    *(uint8_t*)0x540a93c084094a9a = t684;

    // 0x540a93c084094ae4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t685;
    *(uint8_t*)0x540a93c084094a9a = t685;

    // 0x540a93c084094ae6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t686;
    *(uint8_t*)0x540a93c084094a9a = t686;

    // 0x540a93c084094ae8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t687;
    *(uint8_t*)0x540a93c084094a9a = t687;

    // 0x540a93c084094aea: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t688;
    *(uint8_t*)0x540a93c084094a9a = t688;

    // 0x540a93c084094aec: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t689;
    *(uint8_t*)0x540a93c084094a9a = t689;

    // 0x540a93c084094aee: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t690;
    *(uint8_t*)0x540a93c084094a9a = t690;
```
