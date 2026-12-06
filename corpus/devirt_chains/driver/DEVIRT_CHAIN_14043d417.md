# Devirtualized pseudocode — chain driver_14043d417

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043d417` |
| seed | `0x3b2ef86aefd3e7bd` |
| insns_emulated | `3754` |
| expected_insns | `1071` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a42` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 6382 |
| stmts after lifting | 2342 |
| constant-only writes before fold | 1202 |
| constant-only writes after fold  | 1202 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 593 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a44
```

## CSE common sub-expressions

```
    t1 = (v2971 + v2055)
    t2 = (v3129 & v3127)
    t3 = (0x28 + v3000)
    t4 = (v3149 & v3127)
    t5 = (v3158 >> 0x26)
    t6 = zext<?>(v3175)
    t7 = zext<?>(v3180)
    t8 = (v3181 << 0x26)
    t9 = (v3151 - v2907)
   t10 = (v3196 + v3189)
   t11 = (0x30 + v3000)
   t12 = (v3309 & v3127)
   t13 = zext<?>(v3328)
   t14 = (v3329 << 0x26)
   t15 = (v3311 - v2907)
   t16 = (v3344 + v3337)
   t17 = (v3371 - v3410)
   t18 = (0x38 + v3000)
   t19 = (v3443 & v3318)
   t20 = zext<?>(v3460)
   t21 = zext<?>(v3474)
   t22 = (v3475 << 0x26)
   t23 = (v3445 - v2907)
   t24 = (v3490 + v3483)
   t25 = zext<?>(v3534)
   t26 = zext<?>(v3539)
   t27 = (v3547 >> 0x1e)
   t28 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3573)
   t30 = (v3582 << 0x1e)
   t31 = (v3540 | v3584)
   t32 = (v3598 >> 0x3c)
   t33 = concat(extract<63:8>(v3574), ((v3623 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, (((v3565 == 1) ? 0x1 : 0x0) & ((v3623 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, ((((v3565 == 1) ? 0x1 : 0x0) & ((v3623 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3611)))
   t36 = zext<?>(v3643)
   t37 = (v3644 << 0x3c)
   t38 = (v3591 & v3653)
   t39 = (v3655 | v3646)
   t40 = (v3669 - v3662)
   t41 = (v3710 - v3683)
   t42 = (v3702 + v3712)
   t43 = (0x40 + v3000)
   t44 = (v3734 & v3318)
   t45 = zext<?>(v3751)
   t46 = zext<?>(v3754)
   t47 = (v3755 << 0x26)
   t48 = (v3736 - v3683)
   t49 = (v3770 + v3763)
   t50 = concat(v3433, v3434, v3435, v3436, v3528, v3529, v3530, v3531)
   t51 = (v4724 ^ v4720)
   t52 = (v4726 * v4720)
   t53 = (v4737 >> 0x3c)
   t54 = (v4746 >> 0x20)
   t55 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t56 = (v4755 ^ v4733)
   t57 = (v4785 * v4720)
   t58 = (v4798 ^ v4796)
   t59 = (v4800 * v4796)
   t60 = (v4811 >> 0x3c)
   t61 = (v4820 >> 0x20)
   t62 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t63 = (v4838 ^ v4836)
   t64 = (v4840 * v4836)
   t65 = (v4851 >> 0x3c)
   t66 = (v4860 >> 0x20)
   t67 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t68 = (v4829 ^ v4807)
   t69 = (v4876 * v4796)
   t70 = (v4869 ^ v4847)
   t71 = (v4887 * v4836)
   t72 = (v4883 ^ v4792)
   t73 = (v4916 + v4898)
   t74 = (v4894 ^ v4792)
   t75 = (v4933 ^ v4926)
   t76 = concat(0x0, ((v4947 == 0) ? 0x1 : 0x0))
   t77 = (v4964 ^ v4962)
   t78 = (v4966 * v4962)
   t79 = (v4977 >> 0x3c)
   t80 = (v4986 >> 0x20)
   t81 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t82 = (v4995 ^ v4973)
   t83 = (v5002 * v4962)
   t84 = (v5009 ^ v4792)
   t85 = (v5020 ^ v5013)
   t86 = concat(0x0, ((v5034 == 0) ? 0x1 : 0x0))
   t87 = (v5029 | v4942)
   t88 = concat(0x0, ((v5061 == 1) ? 0x1 : 0x0))
   t89 = (v5067 ^ v5065)
   t90 = (v5069 * v5065)
   t91 = (v5080 >> 0x3c)
   t92 = (v5089 >> 0x20)
   t93 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t94 = (v5098 ^ v5076)
   t95 = (v5105 * v5065)
   t96 = (v5112 ^ v4792)
   t97 = concat(0x0, ((v5145 == 0) ? 0x1 : 0x0))
   t98 = concat(0x0, ((v5145 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5206)
  t100 = (v4918 * v5207)
  t101 = (v5418 - v5394)
  t102 = (v5638 - v5630)
  t103 = (v5648 + v5640)
  t104 = (v5672 ^ v5670)
  t105 = (v5674 * v5670)
  t106 = (v5685 >> 0x3c)
  t107 = (v5694 >> 0x20)
  t108 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
  t109 = (v5703 ^ v5681)
  t110 = (v5719 ^ v5717)
  t111 = (v5721 * v5717)
  t112 = (v5732 >> 0x3c)
  t113 = (v5741 >> 0x20)
  t114 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
  t115 = (v5710 * v5670)
  t116 = (v5750 ^ v5728)
  t117 = (v5761 * v5717)
  t118 = (v5768 ^ v5757)
  t119 = (v5781 ^ v5779)
  t120 = (v5783 * v5779)
  t121 = (v5794 >> 0x3c)
  t122 = (v5803 >> 0x20)
  t123 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
  t124 = (v5819 ^ v5772)
  t125 = (v5812 ^ v5790)
  t126 = (v5828 * v5779)
  t127 = (v5835 ^ v5757)
  t128 = (v5846 ^ v5839)
  t129 = (v5848 | v5821)
  t130 = (v5864 ^ v5862)
  t131 = (v5866 * v5862)
  t132 = (v5877 >> 0x3c)
  t133 = (v5886 >> 0x20)
  t134 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
  t135 = (v5895 ^ v5873)
  t136 = (v5902 * v5862)
  t137 = (v5909 ^ v5757)
  t138 = (v5920 ^ v5913)
  t139 = (v5953 - v5662)
  t140 = (v5922 | v5855)
  t141 = concat(0x0, ((v5985 == 1) ? 0x1 : 0x0))
  t142 = (v4722 ^ v5998)
  t143 = (v6000 * v5998)
  t144 = (v6011 >> 0x3c)
  t145 = (v6020 >> 0x20)
  t146 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
  t147 = (v6029 ^ v6007)
  t148 = (v6036 * v5998)
  t149 = (v6043 ^ v5757)
  t150 = (v6047 - v5662)
  t151 = (v6110 + v6062)
  t152 = (v6209 - v6201)
  t153 = (v6485 - v5662)
  t154 = (v6524 + v6516)
  t155 = (v6201 + v2792)
  t156 = (v6550 + v6542)
  t157 = (v6626 * v5207)
  t158 = -(v6638)
  t159 = (v6711 - v6638)
  t160 = (v6734 + v6726)
  t161 = (v6748 & v6744)
  t162 = (v6750 + v6750)
  t163 = (v6746 + v6744)
  t164 = (v6765 - v6757)
  t165 = (v6767 & v6800)
  t166 = (v6809 >> 0x26)
  t167 = (v6746 >> 0x25)
  t168 = zext<?>(v6825)
  t169 = (v6769 & v6800)
  t170 = concat(0x0, (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6859)
  t172 = zext<?>(v6875)
  t173 = zext<?>(v6884)
  t174 = (v6835 - v6638)
  t175 = zext<?>(v6901)
  t176 = (v6902 << 0x26)
  t177 = (v6893 + v6910)
  t178 = (v6955 - v6962)
  t179 = (v6972 + v6964)
  t180 = (v6997 - v6962)
  t181 = (v7070 - v7072)
  t182 = concat(extract<63:8>(v6860), 0x1)
  t183 = (v7132 + v7072)
  t184 = zext<?>(v7150)
  t185 = zext<?>(v7158)
  t186 = zext<?>(v7182)
  t187 = (v7199 >> 0x1e)
  t188 = zext<?>(v7230)
  t189 = zext<?>(v7233)
  t190 = concat(0x0, (((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, (((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7275)
  t193 = zext<?>(v7286)
  t194 = zext<?>(v7294)
  t195 = zext<?>(v7303)
  t196 = zext<?>(v7312)
  t197 = (v7304 << 0x1e)
  t198 = (v7341 >> 0x3c)
  t199 = concat(0x0, extract<7:0>(v7343))
  t200 = zext<?>(v7392)
  t201 = concat(extract<63:8>(v7393), ((v7406 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)))
  t203 = concat(0x0, (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0)))
  t204 = concat(extract<63:8>(v7458), (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7484)
  t206 = zext<?>(v7493)
  t207 = concat(extract<63:8>(v6945), ((v7507 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (extract<7:0>(v7343) + (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0))))
  t209 = concat(0x0, ((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, (((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7343)))
  t212 = concat(0x0, ((extract<7:0>(v7343) + (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0))) - ((((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7343))))
  t213 = (v7327 & v7557)
  t214 = zext<?>(v7567)
  t215 = (v7568 << 0x3c)
  t216 = (v7559 | v7570)
  t217 = (v7599 & v7611)
  t218 = (v7588 >> 0x25)
  t219 = zext<?>(v7643)
  t220 = zext<?>(v7659)
  t221 = zext<?>(v7683)
  t222 = (v7684 << 0x25)
  t223 = (v7699 - v7577)
  t224 = (v7730 - v7720)
  t225 = (v7746 - v7720)
  t226 = (0x90 + v7728)
  t227 = (v7885 & v7887)
  t228 = zext<?>(v7906)
  t229 = (v7907 << 0x26)
  t230 = (v7926 | v7889)
  t231 = (v7940 - v7942)
  t232 = (v7975 | v5147)
  t233 = (v7984 | v7977)
  t234 = -(v8000)
  t235 = (v7993 * v8004)
  t236 = (v8012 + v8000)
  t237 = (v8024 - v8016)
  t238 = (v7933 - v8016)
  t239 = (v8087 - v8085)
  t240 = (v8097 + v8089)
  t241 = (v8085 + v2792)
  t242 = (v8117 + v8115)
  t243 = (v8152 * v8154)
  t244 = (v8160 * v8154)
  t245 = (v8166 + v8162)
  t246 = (v8188 + v8180)
  t247 = (v8210 + v8202)
  t248 = (v8232 + v8224)
  t249 = (v8254 + v8246)
  t250 = (v8156 + v2820)
  t251 = (v8316 + v8308)
  t252 = (v8318 + v7434)
  t253 = (v8500 * v8498)
  t254 = (v8506 >> 0x20)
  t255 = (v8515 >> 0x3c)
  t256 = (v8508 >> (zext<64>(extract<7:0>(v8517)) & 0x3f))
  t257 = (v8524 ^ v8502)
  t258 = (v8533 * v8498)
  t259 = (v8540 ^ v8494)
  t260 = (v8496 << 0x30)
  t261 = (v8551 | v8390)
  t262 = (v8565 * v8544)
  t263 = -(v8567)
  t264 = (v8583 * v8544)
  t265 = (v8589 ^ v8494)
  t266 = (v8591 ^ v8585)
  t267 = (v8605 * v8544)
  t268 = (v8611 - v8607)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v2805)
  t354 = extract<55:48>(v2805)
  t355 = extract<47:40>(v2805)
  t356 = extract<39:32>(v2805)
  t357 = extract<31:24>(v2805)
  t358 = extract<23:16>(v2805)
  t359 = extract<15:8>(v2805)
  t360 = extract<63:56>(v2987)
  t361 = extract<55:48>(v2987)
  t362 = extract<47:40>(v2987)
  t363 = extract<39:32>(v2987)
  t364 = extract<31:24>(v2987)
  t365 = extract<23:16>(v2987)
  t366 = extract<15:8>(v2987)
  t367 = extract<63:56>(v3002)
  t368 = extract<55:48>(v3002)
  t369 = extract<47:40>(v3002)
  t370 = extract<39:32>(v3002)
  t371 = extract<31:24>(v3002)
  t372 = extract<23:16>(v3002)
  t373 = extract<15:8>(v3002)
  t374 = extract<63:56>(v3015)
  t375 = extract<55:48>(v3015)
  t376 = extract<47:40>(v3015)
  t377 = extract<39:32>(v3015)
  t378 = extract<31:24>(v3015)
  t379 = extract<23:16>(v3015)
  t380 = extract<15:8>(v3015)
  t381 = extract<63:56>(v3041)
  t382 = extract<55:48>(v3041)
  t383 = extract<47:40>(v3041)
  t384 = extract<39:32>(v3041)
  t385 = extract<31:24>(v3041)
  t386 = extract<23:16>(v3041)
  t387 = extract<15:8>(v3041)
  t388 = extract<63:56>(v3054)
  t389 = extract<55:48>(v3054)
  t390 = extract<47:40>(v3054)
  t391 = extract<39:32>(v3054)
  t392 = extract<31:24>(v3054)
  t393 = extract<23:16>(v3054)
  t394 = extract<15:8>(v3054)
  t395 = extract<63:56>(v3067)
  t396 = extract<55:48>(v3067)
  t397 = extract<47:40>(v3067)
  t398 = extract<39:32>(v3067)
  t399 = extract<31:24>(v3067)
  t400 = extract<23:16>(v3067)
  t401 = extract<15:8>(v3067)
  t402 = extract<63:56>(v3080)
  t403 = extract<55:48>(v3080)
  t404 = extract<47:40>(v3080)
  t405 = extract<39:32>(v3080)
  t406 = extract<31:24>(v3080)
  t407 = extract<23:16>(v3080)
  t408 = extract<15:8>(v3080)
  t409 = extract<63:56>(v3131)
  t410 = extract<55:48>(v3131)
  t411 = extract<47:40>(v3131)
  t412 = extract<39:32>(v3131)
  t413 = extract<31:24>(v3131)
  t414 = extract<23:16>(v3131)
  t415 = extract<15:8>(v3131)
  t416 = (v3151 - v3131)
  t417 = extract<31:0>(v3160)
  t418 = (v3175 + zext<?>(v3169))
  t419 = (v3311 - 0x30)
  t420 = (extract<31:0>(v3160) + zext<?>(v3322))
  t421 = extract<63:56>(v3424)
  t422 = extract<55:48>(v3424)
  t423 = extract<47:40>(v3424)
  t424 = extract<39:32>(v3424)
  t425 = extract<31:24>(v3424)
  t426 = extract<23:16>(v3424)
  t427 = extract<15:8>(v3424)
  t428 = (v3445 - 0x38)
  t429 = extract<31:0>(v3178)
  t430 = extract<63:56>(v3178)
  t431 = extract<55:48>(v3178)
  t432 = extract<47:40>(v3178)
  t433 = extract<39:32>(v3178)
  t434 = extract<31:24>(v3178)
  t435 = extract<23:16>(v3178)
  t436 = extract<15:8>(v3178)
  t437 = (v3460 + zext<?>(v3454))
  t438 = extract<31:0>((0x48 + v3000))
  t439 = (v3534 & 0x3fffffff)
  t440 = (v3539 - 0x48)
  t441 = (extract<31:0>(v3549) + extract<31:0>(v3571))
  t442 = extract<63:56>(v3000)
  t443 = extract<55:48>(v3000)
  t444 = extract<47:40>(v3000)
  t445 = extract<39:32>(v3000)
  t446 = extract<31:24>(v3000)
  t447 = extract<23:16>(v3000)
  t448 = extract<15:8>(v3000)
  t449 = (v3573 & 0x3fffffff)
  t450 = ((((v3565 == 1) ? 0x1 : 0x0) & ((v3623 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3611))
  t451 = zext<?>(v3642)
  t452 = (v3736 - v3131)
  t453 = (v3751 + zext<?>(v3745))
  t454 = extract<63:56>(v4898)
  t455 = extract<55:48>(v4898)
  t456 = extract<47:40>(v4898)
  t457 = extract<39:32>(v4898)
  t458 = extract<31:24>(v4898)
  t459 = extract<23:16>(v4898)
  t460 = extract<15:8>(v4898)
  t461 = (v5116 - v5123)
  t462 = (extract<31:0>(v5162) & extract<31:0>(v5063))
  t463 = extract<63:56>(v5207)
  t464 = extract<55:48>(v5207)
  t465 = extract<47:40>(v5207)
  t466 = extract<39:32>(v5207)
  t467 = extract<31:24>(v5206)
  t468 = extract<23:16>(v5206)
  t469 = extract<15:8>(v5206)
  t470 = extract<63:56>(v6575)
  t471 = extract<55:48>(v6575)
  t472 = extract<47:40>(v6575)
  t473 = extract<39:32>(v6575)
  t474 = extract<31:24>(v6575)
  t475 = extract<23:16>(v6575)
  t476 = extract<15:8>(v6575)
  t477 = (extract<31:0>(v6818) & 0x11d7ae4)
  t478 = (v6835 - v6802)
  t479 = (extract<31:0>(v6857) | v6825)
  t480 = (v6802 - v6744)
  t481 = (extract<31:0>(v6811) + zext<?>(v6869))
  t482 = (v6875 - v6859)
  t483 = (v6884 + 0x28ebd72)
  t484 = extract<63:56>(v7038)
  t485 = extract<55:48>(v7038)
  t486 = extract<47:40>(v7038)
  t487 = extract<39:32>(v7038)
  t488 = extract<31:24>(v7038)
  t489 = extract<23:16>(v7038)
  t490 = extract<15:8>(v7038)
  t491 = extract<31:0>(v7148)
  t492 = (v7158 & 0x3fffffff)
  t493 = extract<31:0>(v7203)
  t494 = -(v7182)
  t495 = (v7230 + extract<31:0>(v7256))
  t496 = (v7275 & 0x3fffffff)
  t497 = (v7275 - v7233)
  t498 = (v7294 - extract<31:0>(v7273))
  t499 = (0x3fffffff & v7303)
  t500 = extract<7:0>(v7343)
  t501 = -(v7286)
  t502 = (extract<31:0>(v7203) + extract<31:0>(v7256))
  t503 = (v7392 & 0x3fffffff)
  t504 = (v7312 - v7286)
  t505 = extract<63:56>(v7434)
  t506 = extract<55:48>(v7434)
  t507 = extract<47:40>(v7434)
  t508 = extract<39:32>(v7434)
  t509 = extract<31:24>(v7434)
  t510 = extract<23:16>(v7434)
  t511 = extract<15:8>(v7434)
  t512 = extract<63:56>(v6945)
  t513 = extract<55:48>(v6945)
  t514 = extract<47:40>(v6945)
  t515 = extract<39:32>(v6945)
  t516 = extract<31:24>(v6945)
  t517 = extract<23:16>(v6945)
  t518 = extract<15:8>(v6945)
  t519 = extract<63:56>(v7458)
  t520 = extract<55:48>(v7458)
  t521 = extract<47:40>(v7458)
  t522 = extract<39:32>(v7458)
  t523 = extract<31:24>(v7458)
  t524 = extract<23:16>(v7458)
  t525 = extract<15:8>(v7458)
  t526 = extract<63:56>(v7136)
  t527 = extract<55:48>(v7136)
  t528 = extract<47:40>(v7136)
  t529 = extract<39:32>(v7136)
  t530 = extract<31:24>(v7136)
  t531 = extract<23:16>(v7136)
  t532 = extract<15:8>(v7136)
  t533 = (v7233 + extract<31:0>(v7273))
  t534 = -(v7484)
  t535 = (v7493 & 0x3fffffff)
  t536 = ((extract<7:0>(v7343) + (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0))) - ((((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7343)))
  t537 = zext<?>(v7566)
  t538 = extract<31:0>(v7634)
  t539 = (extract<31:0>(v7634) + zext<?>(v7653))
  t540 = (v7659 - (v7643 + zext<?>(v7677)))
  t541 = extract<63:56>(v7778)
  t542 = extract<55:48>(v7778)
  t543 = extract<47:40>(v7778)
  t544 = extract<39:32>(v7778)
  t545 = extract<31:24>(v7778)
  t546 = extract<23:16>(v7778)
  t547 = extract<15:8>(v7778)
  t548 = (v7889 - v3131)
  t549 = (extract<31:0>(v7904) + zext<?>(v7898))
  t550 = extract<63:56>(v7956)
  t551 = extract<55:48>(v7956)
  t552 = extract<47:40>(v7956)
  t553 = extract<39:32>(v7956)
  t554 = extract<31:24>(v7956)
  t555 = extract<23:16>(v7956)
  t556 = extract<15:8>(v7956)
  t557 = extract<63:56>(v8066)
  t558 = extract<55:48>(v8066)
  t559 = extract<47:40>(v8066)
  t560 = extract<39:32>(v8066)
  t561 = extract<31:24>(v8066)
  t562 = extract<23:16>(v8066)
  t563 = extract<15:8>(v8066)
  t564 = extract<63:56>(v8133)
  t565 = extract<55:48>(v8133)
  t566 = extract<47:40>(v8133)
  t567 = extract<39:32>(v8133)
  t568 = extract<31:24>(v8133)
  t569 = extract<23:16>(v8133)
  t570 = extract<15:8>(v8133)
  t571 = extract<63:56>(v8372)
  t572 = extract<55:48>(v8372)
  t573 = extract<47:40>(v8372)
  t574 = extract<39:32>(v8372)
  t575 = extract<31:24>(v8372)
  t576 = extract<23:16>(v8372)
  t577 = extract<15:8>(v8372)
  t578 = extract<63:56>(v8380)
  t579 = extract<55:48>(v8380)
  t580 = extract<47:40>(v8380)
  t581 = extract<39:32>(v8380)
  t582 = extract<31:24>(v8380)
  t583 = extract<23:16>(v8380)
  t584 = extract<15:8>(v8380)
  t585 = extract<63:56>(v8412)
  t586 = extract<55:48>(v8412)
  t587 = extract<47:40>(v8412)
  t588 = extract<39:32>(v8412)
  t589 = extract<31:24>(v8412)
  t590 = extract<23:16>(v8412)
  t591 = extract<15:8>(v8412)
  t592 = extract<63:56>(v8410)
  t593 = extract<55:48>(v8410)
  t594 = extract<47:40>(v8410)
  t595 = extract<39:32>(v8410)
  t596 = extract<31:24>(v8410)
  t597 = extract<23:16>(v8410)
  t598 = extract<15:8>(v8410)
  t599 = extract<7:0>(v8558)
  t600 = (0x2 * extract<7:0>(v8558))
  t601 = (0x3 * extract<7:0>(v8558))
  t602 = (0x4 * extract<7:0>(v8558))
  t603 = (0x5 * extract<7:0>(v8558))
  t604 = (0x6 * extract<7:0>(v8558))
  t605 = (0x7 * extract<7:0>(v8558))
  t606 = (0x8 * extract<7:0>(v8558))
  t607 = (0x9 * extract<7:0>(v8558))
  t608 = (0xa * extract<7:0>(v8558))
  t609 = (0xb * extract<7:0>(v8558))
  t610 = (0xc * extract<7:0>(v8558))
  t611 = (0xd * extract<7:0>(v8558))
  t612 = (0xe * extract<7:0>(v8558))
  t613 = (0xf * extract<7:0>(v8558))
  t614 = (0x10 * extract<7:0>(v8558))
  t615 = (0x11 * extract<7:0>(v8558))
  t616 = (0x12 * extract<7:0>(v8558))
  t617 = (0x13 * extract<7:0>(v8558))
  t618 = (0x14 * extract<7:0>(v8558))
  t619 = (0x15 * extract<7:0>(v8558))
  t620 = (0x16 * extract<7:0>(v8558))
  t621 = (0x17 * extract<7:0>(v8558))
  t622 = (0x18 * extract<7:0>(v8558))
  t623 = (0x19 * extract<7:0>(v8558))
  t624 = (0x1a * extract<7:0>(v8558))
  t625 = (0x1b * extract<7:0>(v8558))
  t626 = (0x1c * extract<7:0>(v8558))
  t627 = (0x1d * extract<7:0>(v8558))
  t628 = (0x1e * extract<7:0>(v8558))
  t629 = (0x1f * extract<7:0>(v8558))
  t630 = (0x20 * extract<7:0>(v8558))
  t631 = (0x21 * extract<7:0>(v8558))
  t632 = (0x22 * extract<7:0>(v8558))
  t633 = (0x23 * extract<7:0>(v8558))
  t634 = (0x24 * extract<7:0>(v8558))
  t635 = (0x25 * extract<7:0>(v8558))
  t636 = (0x26 * extract<7:0>(v8558))
  t637 = (0x27 * extract<7:0>(v8558))
  t638 = (0x28 * extract<7:0>(v8558))
  t639 = (0x29 * extract<7:0>(v8558))
  t640 = (0x2a * extract<7:0>(v8558))
  t641 = (0x2b * extract<7:0>(v8558))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142139d7f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ff5b54: mov rbp, rsp
    rbp = v2770;

    // 0x140ff5b5e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ff5b69: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ff5b72: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140ff5b7a: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140ff5b86: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140ff5bd1: mov rcx, r11
    rcx = v2907;

    // 0x140ff5be8: add rdx, rax
    rdx = v2888;

    // 0x140ff5c0c: add r13, qword ptr [r12 + 0x100]
    r13 = t1;

    // 0x140ff5c14: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ff5c1d: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140ff5c22: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ff5c31: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140ff5c40: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ff5c4c: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140ff5c5b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140ff5c67: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140ff5c73: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140ff5cb1: mov rsi, rdi
    rsi = v3000;

    // 0x140ff5cb4: and rsi, rbx
    rsi = t2;

    // 0x140ff5cbe: lea rax, [rdi + 0x28]
    rax = t3;

    // 0x140ff5cc2: and rax, rbx
    rax = t4;

    // 0x140ff5cc5: mov rdx, rdi
    rdx = v3000;

    // 0x140ff5cc8: shr rdx, 0x26
    rdx = t5;

    // 0x140ff5ccf: mov ecx, edx
    rcx = t6;

    // 0x140ff5cd1: mov r14, rdx
    r14 = v3160;

    // 0x140ff5cd4: adc ecx, 0
    rcx = t7;

    // 0x140ff5cd7: shl rcx, 0x26
    rcx = t8;

    // 0x140ff5cdb: sub rax, r11
    rax = t9;

    // 0x140ff5cde: add rax, rcx
    rax = t10;

    // 0x140ff5d32: lea rax, [rdi + 0x30]
    rax = t11;

    // 0x140ff5d36: and rax, rbx
    rax = t12;

    // 0x140ff5d39: mov r10, rbx
    r10 = v3127;

    // 0x140ff5d40: adc edx, 0
    rdx = t13;

    // 0x140ff5d43: shl rdx, 0x26
    rdx = t14;

    // 0x140ff5d47: sub rax, r11
    rax = t15;

    // 0x140ff5d4a: add rax, rdx
    rax = t16;

    // 0x140ff5d6e: sub rax, rsi
    rax = v3352;

    // 0x140ff5d71: add rsi, r11
    rsi = v2907;

    // 0x140ff5d78: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3041;

    // 0x140ff5d7f: sub rcx, rbx
    rcx = t17;

    // 0x140ff5d86: add rcx, rbx
    rcx = v3410;

    // 0x140ff5d8d: lea rax, [rdi + 0x38]
    rax = t18;

    // 0x140ff5d91: and rax, r10
    rax = t19;

    // 0x140ff5d98: mov ecx, r14d
    rcx = t20;

    // 0x140ff5da2: adc ecx, 0
    rcx = t21;

    // 0x140ff5da5: shl rcx, 0x26
    rcx = t22;

    // 0x140ff5da9: sub rax, r11
    rax = t23;

    // 0x140ff5dac: add rax, rcx
    rax = t24;

    // 0x140ff5dc6: lea eax, [rdi + 0x48]
    rax = t25;

    // 0x140ff5dce: and eax, ecx
    rax = t26;

    // 0x140ff5dd0: mov rcx, rdi
    rcx = v3000;

    // 0x140ff5dd3: shr rcx, 0x1e
    rcx = t27;

    // 0x140ff5ddc: setb dl
    rdx = t28;

    // 0x140ff5ddf: add ecx, edx
    rcx = t29;

    // 0x140ff5de1: mov rsi, rcx
    rsi = v3574;

    // 0x140ff5de4: shl rsi, 0x1e
    rsi = t30;

    // 0x140ff5de8: or rax, rsi
    rax = t31;

    // 0x140ff5deb: mov rsi, rdi
    rsi = v3000;

    // 0x140ff5df2: shr rsi, 0x3c
    rsi = t32;

    // 0x140ff5dfc: sete cl
    rcx = t33;

    // 0x140ff5dff: and dl, cl
    rdx = t34;

    // 0x140ff5e01: add dl, sil
    rdx = t35;

    // 0x140ff5e04: movzx ecx, dl
    rcx = t36;

    // 0x140ff5e07: shl rcx, 0x3c
    rcx = t37;

    // 0x140ff5e15: and rax, rdx
    rax = t38;

    // 0x140ff5e18: or rax, rcx
    rax = t39;

    // 0x140ff5e1b: mov rcx, r11
    rcx = v2907;

    // 0x140ff5e1e: sub rcx, rax
    rcx = t40;

    // 0x140ff5e26: add rcx, rax
    rcx = v3662;

    // 0x140ff5e43: mov rax, qword ptr [rbp - 0x20]
    rax = v2818;

    // 0x140ff5e47: sub rax, rcx
    rax = t41;

    // 0x140ff5e4a: add rdx, rax
    rdx = t42;

    // 0x140ff5e4d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3257;

    // 0x140ff5e55: lea rbx, [rdi + 0x40]
    rbx = t43;

    // 0x140ff5e59: and rbx, r10
    rbx = t44;

    // 0x140ff5e63: mov eax, r14d
    rax = t45;

    // 0x140ff5e66: adc eax, 0
    rax = t46;

    // 0x140ff5e69: shl rax, 0x26
    rax = t47;

    // 0x140ff5e6d: sub rbx, rcx
    rbx = t48;

    // 0x140ff5e70: add rbx, rax
    rbx = t49;

    // 0x140ff5e73: lea r14, [rcx + rdx]
    r14 = v3683;

    // 0x140ff5e77: sub rbx, rdx
    rbx = v3778;

    // 0x140ff5e82: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3095;

    // 0x140ff5eb7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3028;

    // 0x140ff5ebb: mov rcx, rdi
    rcx = v3891;

    // 0x140ff5ecc: mov rax, rcx
    rax = v3895;

    // 0x140ff5ed2: mov rsi, rax
    rsi = v3906;

    // 0x140ff5ef8: add rax, rsi
    rax = v3911;

    // 0x140ff5f0b: lea rcx, [rax + rdi]
    rcx = v3968;

    // 0x140ff5f12: add rdi, rdi
    rdi = v3972;

    // 0x140ff5f15: mov rsi, rcx
    rsi = v3970;

    // 0x140ff5f18: sub rcx, rdi
    rcx = v3970;

    // 0x140ff5f1b: mov rdi, rax
    rdi = v3945;

    // 0x140ff5f3d: mov rdi, rsi
    rdi = v4022;

    // 0x140ff5f6d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3257;

    // 0x140ff5f74: mov rax, r11
    rax = v2907;

    // 0x140ff5f7a: mov rdi, rdx
    rdi = v4122;

    // 0x140ff5f87: imul rax, rcx
    rax = v4142;

    // 0x140ff5fb5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2875;

    // 0x140ff5fbd: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2820;

    // 0x140ff5fc4: mov rdx, r11
    rdx = v4213;

    // 0x140ff5fca: sub rdx, rsi
    rdx = v4223;

    // 0x140ff5fdd: add rcx, rsi
    rcx = v4249;

    // 0x140ff5fe4: add rcx, r10
    rcx = v4257;

    // 0x140ff5fe7: mov rax, qword ptr [rax + rdi]
    rax = t50;

    // 0x140ff6029: sub r13, rcx
    r13 = v2979;

    // 0x140ff602c: sub r11, rcx
    r11 = v4332;

    // 0x140ff6032: add r15, rcx
    r15 = v4360;

    // 0x140ff6039: sub r11, r13
    r11 = v4352;

    // 0x140ff603c: add r15, r13
    r15 = v4368;

    // 0x140ff6043: add r15, r11
    r15 = v4388;

    // 0x140ff6089: add rdi, rax
    rdi = v4425;

    // 0x140ff60bd: sub rax, rcx
    rax = v4511;

    // 0x140ff60d1: add rdi, rcx
    rdi = v4537;

    // 0x140ff60d8: mov r10, r8
    r10 = v3125;

    // 0x140ff60df: add rdi, rdx
    rdi = v4545;

    // 0x140ff60f3: mov r13, r9
    r13 = v2833;

    // 0x140ff611a: add rdx, rax
    rdx = v4593;

    // 0x140ff6121: mov rcx, rsi
    rcx = v4410;

    // 0x140ff6148: sub rcx, rsi
    rcx = v4670;

    // 0x140ff6158: add rsi, rax
    rsi = v4639;

    // 0x140ff6168: mov r8, rax
    r8 = v4710;

    // 0x140ff6175: mov r14, qword ptr [rbp - 0x58]
    r14 = v3000;

    // 0x140ff6179: mov rdi, r14
    rdi = v4722;

    // 0x140ff617c: xor rdi, rax
    rdi = t51;

    // 0x140ff617f: imul rdi, rax
    rdi = t52;

    // 0x140ff6183: mov rcx, rdi
    rcx = v4733;

    // 0x140ff6186: shr rcx, 0x3c
    rcx = t53;

    // 0x140ff618a: mov rsi, rdi
    rsi = v4733;

    // 0x140ff618d: shr rsi, 0x20
    rsi = t54;

    // 0x140ff6191: shr rsi, cl
    rsi = t55;

    // 0x140ff6198: add r8, rdx
    r8 = v4718;

    // 0x140ff61a2: xor rsi, rdi
    rsi = t56;

    // 0x140ff61a5: imul rsi, rax
    rsi = t57;

    // 0x140ff61b3: mov rdx, r14
    rdx = v4722;

    // 0x140ff61b6: xor rdx, rax
    rdx = t58;

    // 0x140ff61b9: imul rdx, rax
    rdx = t59;

    // 0x140ff61bd: mov rcx, rdx
    rcx = v4807;

    // 0x140ff61c0: shr rcx, 0x3c
    rcx = t60;

    // 0x140ff61c4: mov r8, rdx
    r8 = v4807;

    // 0x140ff61c7: shr r8, 0x20
    r8 = t61;

    // 0x140ff61cb: shr r8, cl
    r8 = t62;

    // 0x140ff61d8: mov r10, r14
    r10 = v4722;

    // 0x140ff61db: xor r10, rdi
    r10 = t63;

    // 0x140ff61de: imul r10, rdi
    r10 = t64;

    // 0x140ff61e2: mov rcx, r10
    rcx = v4847;

    // 0x140ff61e5: shr rcx, 0x3c
    rcx = t65;

    // 0x140ff61e9: mov r11, r10
    r11 = v4847;

    // 0x140ff61ec: shr r11, 0x20
    r11 = t66;

    // 0x140ff61f0: shr r11, cl
    r11 = t67;

    // 0x140ff61f3: xor r8, rdx
    r8 = t68;

    // 0x140ff61f6: imul r8, rax
    r8 = t69;

    // 0x140ff61fa: xor r11, r10
    r11 = t70;

    // 0x140ff61fd: imul r11, rdi
    r11 = t71;

    // 0x140ff6201: xor r8, rsi
    r8 = t72;

    // 0x140ff6215: add rax, r8
    rax = t73;

    // 0x140ff6218: xor r11, rsi
    r11 = t74;

    // 0x140ff6227: xor rdi, r11
    rdi = t75;

    // 0x140ff622a: setne cl
    rcx = t76;

    // 0x140ff623e: mov r10, r14
    r10 = v4722;

    // 0x140ff6241: xor r10, rdx
    r10 = t77;

    // 0x140ff6244: imul r10, rdx
    r10 = t78;

    // 0x140ff6248: mov rcx, r10
    rcx = v4973;

    // 0x140ff624b: shr rcx, 0x3c
    rcx = t79;

    // 0x140ff624f: mov r11, r10
    r11 = v4973;

    // 0x140ff6252: shr r11, 0x20
    r11 = t80;

    // 0x140ff6256: shr r11, cl
    r11 = t81;

    // 0x140ff6259: xor r11, r10
    r11 = t82;

    // 0x140ff625c: imul r11, rdx
    r11 = t83;

    // 0x140ff6260: xor r11, rsi
    r11 = t84;

    // 0x140ff626f: xor rcx, r11
    rcx = t85;

    // 0x140ff6272: setne dl
    rdx = t86;

    // 0x140ff627e: or rcx, rdi
    rcx = t87;

    // 0x140ff6281: sete dl
    rdx = t88;

    // 0x140ff628e: mov r10, r14
    r10 = v4722;

    // 0x140ff6291: xor r10, rdi
    r10 = t89;

    // 0x140ff6294: imul r10, rdi
    r10 = t90;

    // 0x140ff6298: mov rcx, r10
    rcx = v5076;

    // 0x140ff629b: shr rcx, 0x3c
    rcx = t91;

    // 0x140ff629f: mov r11, r10
    r11 = v5076;

    // 0x140ff62a2: shr r11, 0x20
    r11 = t92;

    // 0x140ff62a6: shr r11, cl
    r11 = t93;

    // 0x140ff62a9: xor r11, r10
    r11 = t94;

    // 0x140ff62ac: imul r11, rdi
    r11 = t95;

    // 0x140ff62b0: xor r11, rsi
    r11 = t96;

    // 0x140ff62c4: setne dil
    rdi = t97;

    // 0x140ff62cf: sete sil
    rsi = t98;

    // 0x140ff62d3: mov r8, rsi
    r8 = v5160;

    // 0x140ff62e0: mov r15, qword ptr [rbp - 0x50]
    r15 = v3028;

    // 0x140ff62e4: mov r10, r15
    r10 = v5166;

    // 0x140ff62e7: xor r10, rdi
    r10 = v5164;

    // 0x140ff62ee: mov rcx, r10
    rcx = v5177;

    // 0x140ff62f5: mov rsi, r10
    rsi = v5177;

    // 0x140ff62ff: and r8d, edx
    r8 = t99;

    // 0x140ff6317: mov r10, r15
    r10 = v5166;

    // 0x140ff631a: xor r10, rdi
    r10 = v5236;

    // 0x140ff6321: mov rcx, r10
    rcx = v5247;

    // 0x140ff6328: mov rdx, r10
    rdx = v5247;

    // 0x140ff6346: mov r10, r15
    r10 = v5166;

    // 0x140ff6349: xor r10, rdi
    r10 = v5294;

    // 0x140ff6350: mov rcx, r10
    rcx = v5305;

    // 0x140ff6357: mov r11, r10
    r11 = v5305;

    // 0x140ff636e: mov rbx, rcx
    rbx = v5336;

    // 0x140ff6396: imul rax, r8
    rax = t100;

    // 0x140ff63ae: sub rdi, rax
    rdi = t101;

    // 0x140ff63b5: mov rcx, rbx
    rcx = v5343;

    // 0x140ff63c8: mov r10, r15
    r10 = v5166;

    // 0x140ff63cb: xor r10, rsi
    r10 = v5443;

    // 0x140ff63d2: mov rcx, r10
    rcx = v5454;

    // 0x140ff63d9: mov r11, r10
    r11 = v5454;

    // 0x140ff63ea: mov rsi, r12
    rsi = v4205;

    // 0x140ff640c: mov r11, rcx
    r11 = v5537;

    // 0x140ff641d: mov r10, r15
    r10 = v5166;

    // 0x140ff6420: xor r10, r8
    r10 = v5543;

    // 0x140ff6427: mov rcx, r10
    rcx = v5554;

    // 0x140ff642e: mov rbx, r10
    rbx = v5554;

    // 0x140ff6435: shr rbx, cl
    rbx = v5569;

    // 0x140ff6450: add rdi, rax
    rdi = v5394;

    // 0x140ff6453: mov rax, rbx
    rax = v5612;

    // 0x140ff6456: sub rax, rdi
    rax = t102;

    // 0x140ff6463: add r9, rax
    r9 = t103;

    // 0x140ff646a: add r9, rdi
    r9 = v5630;

    // 0x140ff6477: mov rdx, r14
    rdx = v4722;

    // 0x140ff647a: xor rdx, rax
    rdx = t104;

    // 0x140ff647d: imul rdx, rax
    rdx = t105;

    // 0x140ff6481: mov rcx, rdx
    rcx = v5681;

    // 0x140ff6484: shr rcx, 0x3c
    rcx = t106;

    // 0x140ff6488: mov rdi, rdx
    rdi = v5681;

    // 0x140ff648b: shr rdi, 0x20
    rdi = t107;

    // 0x140ff648f: shr rdi, cl
    rdi = t108;

    // 0x140ff6492: xor rdi, rdx
    rdi = t109;

    // 0x140ff649f: mov r10, r14
    r10 = v4722;

    // 0x140ff64a2: xor r10, rsi
    r10 = t110;

    // 0x140ff64a5: imul r10, rsi
    r10 = t111;

    // 0x140ff64a9: mov rcx, r10
    rcx = v5728;

    // 0x140ff64ac: shr rcx, 0x3c
    rcx = t112;

    // 0x140ff64b0: mov rdx, r10
    rdx = v5728;

    // 0x140ff64b3: shr rdx, 0x20
    rdx = t113;

    // 0x140ff64b7: shr rdx, cl
    rdx = t114;

    // 0x140ff64ba: imul rdi, rax
    rdi = t115;

    // 0x140ff64be: xor rdx, r10
    rdx = t116;

    // 0x140ff64c1: imul rdx, rsi
    rdx = t117;

    // 0x140ff64c5: xor rdx, rdi
    rdx = t118;

    // 0x140ff64d2: mov rsi, r14
    rsi = v4722;

    // 0x140ff64d5: xor rsi, rax
    rsi = t119;

    // 0x140ff64d8: imul rsi, rax
    rsi = t120;

    // 0x140ff64dc: mov rcx, rsi
    rcx = v5790;

    // 0x140ff64df: shr rcx, 0x3c
    rcx = t121;

    // 0x140ff64e3: mov r10, rsi
    r10 = v5790;

    // 0x140ff64e6: shr r10, 0x20
    r10 = t122;

    // 0x140ff64ea: shr r10, cl
    r10 = t123;

    // 0x140ff64f7: xor rcx, rdx
    rcx = t124;

    // 0x140ff64fa: xor r10, rsi
    r10 = t125;

    // 0x140ff64fd: imul r10, rax
    r10 = t126;

    // 0x140ff6501: xor r10, rdi
    r10 = t127;

    // 0x140ff650e: xor rax, r10
    rax = t128;

    // 0x140ff6511: or rax, rcx
    rax = t129;

    // 0x140ff651e: mov rsi, r14
    rsi = v4722;

    // 0x140ff6521: xor rsi, rdx
    rsi = t130;

    // 0x140ff6524: imul rsi, rdx
    rsi = t131;

    // 0x140ff6528: mov rcx, rsi
    rcx = v5873;

    // 0x140ff652b: shr rcx, 0x3c
    rcx = t132;

    // 0x140ff652f: mov r10, rsi
    r10 = v5873;

    // 0x140ff6532: shr r10, 0x20
    r10 = t133;

    // 0x140ff6536: shr r10, cl
    r10 = t134;

    // 0x140ff6539: xor r10, rsi
    r10 = t135;

    // 0x140ff653c: imul r10, rdx
    r10 = t136;

    // 0x140ff6540: xor r10, rdi
    r10 = t137;

    // 0x140ff654d: xor rcx, r10
    rcx = t138;

    // 0x140ff6550: mov r8, r13
    r8 = v4591;

    // 0x140ff655d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3257;

    // 0x140ff656e: sub rbx, r9
    rbx = t139;

    // 0x140ff657c: or rcx, rax
    rcx = t140;

    // 0x140ff6585: sete r12b
    r12 = t141;

    // 0x140ff6596: xor r14, rdx
    r14 = t142;

    // 0x140ff6599: imul r14, rdx
    r14 = t143;

    // 0x140ff659d: mov rcx, r14
    rcx = v6007;

    // 0x140ff65a0: shr rcx, 0x3c
    rcx = t144;

    // 0x140ff65a4: mov rax, r14
    rax = v6007;

    // 0x140ff65a7: shr rax, 0x20
    rax = t145;

    // 0x140ff65ab: shr rax, cl
    rax = t146;

    // 0x140ff65ae: xor rax, r14
    rax = t147;

    // 0x140ff65b1: imul rax, rdx
    rax = t148;

    // 0x140ff65b5: xor rax, rdi
    rax = t149;

    // 0x140ff65b8: sub rax, r9
    rax = t150;

    // 0x140ff65bb: sub rax, rbx
    rax = v6054;

    // 0x140ff65c8: mov rsi, r15
    rsi = v5166;

    // 0x140ff65cb: xor rsi, rdx
    rsi = v6070;

    // 0x140ff65d2: mov rcx, rsi
    rcx = v6081;

    // 0x140ff65d9: mov rdi, rsi
    rdi = v6081;

    // 0x140ff65ed: add r13, rax
    r13 = t151;

    // 0x140ff6601: mov rsi, r15
    rsi = v5166;

    // 0x140ff6604: mov r11, r15
    r11 = v5166;

    // 0x140ff6607: xor rsi, rdx
    rsi = v6131;

    // 0x140ff660e: mov rcx, rsi
    rcx = v6144;

    // 0x140ff6615: mov rax, rsi
    rax = v6144;

    // 0x140ff662a: mov r15, qword ptr [rbp - 0x38]
    r15 = v3125;

    // 0x140ff6638: add r14, r9
    r14 = v5662;

    // 0x140ff6645: sub r8, r14
    r8 = t152;

    // 0x140ff6673: mov r10, r11
    r10 = v6135;

    // 0x140ff6676: mov rdx, r11
    rdx = v6135;

    // 0x140ff6679: xor r10, rdi
    r10 = v6262;

    // 0x140ff6680: mov rcx, r10
    rcx = v6275;

    // 0x140ff6687: mov r11, r10
    r11 = v6275;

    // 0x140ff66bb: mov r11, rdx
    r11 = v6266;

    // 0x140ff66be: xor r11, r10
    r11 = v6348;

    // 0x140ff66c5: mov rcx, r11
    rcx = v6359;

    // 0x140ff66cc: mov r15, r11
    r15 = v6359;

    // 0x140ff66f7: mov r15, rcx
    r15 = v6420;

    // 0x140ff6704: xor rdx, rdi
    rdx = v6429;

    // 0x140ff670b: mov rcx, rdx
    rcx = v6438;

    // 0x140ff6712: mov r11, rdx
    r11 = v6438;

    // 0x140ff6729: sub r11, r9
    r11 = t153;

    // 0x140ff672c: sub r11, rbx
    r11 = v6492;

    // 0x140ff672f: sub r11, r13
    r11 = v6500;

    // 0x140ff6732: sub r11, r8
    r11 = v6508;

    // 0x140ff673f: add rax, r11
    rax = t154;

    // 0x140ff6742: add r14, qword ptr [rbp - 0x98]
    r14 = t155;

    // 0x140ff6749: add r14, r8
    r14 = v6534;

    // 0x140ff6756: add rcx, r14
    rcx = t156;

    // 0x140ff6761: add rcx, rax
    rcx = v6552;

    // 0x140ff676b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4591;

    // 0x140ff677b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4292;

    // 0x140ff677f: mov rax, rdx
    rax = v6613;

    // 0x140ff6785: mov r14, qword ptr [rbp - 0x40]
    r14 = v2805;

    // 0x140ff6789: sub r14, rax
    r14 = v6624;

    // 0x140ff678c: imul r14, qword ptr [rbp - 0x28]
    r14 = t157;

    // 0x140ff6791: add r14, rax
    r14 = v6634;

    // 0x140ff6794: or r12, qword ptr [rbp - 0x30]
    r12 = v5963;

    // 0x140ff67a4: mov rax, qword ptr [rbp - 0x18]
    rax = v5583;

    // 0x140ff67a8: or rax, qword ptr [rbp - 0x20]
    rax = v5400;

    // 0x140ff67b0: sub rdx, r14
    rdx = t158;

    // 0x140ff67c4: sub rax, r14
    rax = t159;

    // 0x140ff67c7: sub rax, rdx
    rax = v6718;

    // 0x140ff67d4: add rsi, rax
    rsi = t160;

    // 0x140ff67e1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3002;

    // 0x140ff67e8: mov rax, rbx
    rax = v6746;

    // 0x140ff67eb: and rax, rdi
    rax = t161;

    // 0x140ff67ee: add rax, rax
    rax = t162;

    // 0x140ff67f1: lea rcx, [rbx + rdi]
    rcx = t163;

    // 0x140ff67f5: mov r10, rcx
    r10 = v6765;

    // 0x140ff67f8: sub rcx, rax
    rcx = t164;

    // 0x140ff67ff: lea rax, [r14 + rdx]
    rax = v6638;

    // 0x140ff6803: add rax, rsi
    rax = v6781;

    // 0x140ff6806: mov r9, r15
    r9 = v6467;

    // 0x140ff6809: or r9, qword ptr [rbp - 0x10]
    r9 = v6219;

    // 0x140ff6817: and r10, r11
    r10 = t165;

    // 0x140ff681a: mov r8, rbx
    r8 = v6746;

    // 0x140ff681d: shr r8, 0x26
    r8 = t166;

    // 0x140ff6821: shr rbx, 0x25
    rbx = t167;

    // 0x140ff6825: and ebx, 0x11d7ae4
    rbx = t168;

    // 0x140ff682b: mov r15, rbx
    r15 = v6826;

    // 0x140ff682e: and rcx, r11
    rcx = t169;

    // 0x140ff6836: seta bl
    rbx = t170;

    // 0x140ff6839: or ebx, r15d
    rbx = t171;

    // 0x140ff683f: adc r8d, 0
    r8 = t172;

    // 0x140ff6843: sub r8d, ebx
    r8 = t173;

    // 0x140ff6846: sub rcx, r14
    rcx = t174;

    // 0x140ff6849: add r8d, 0x28ebd72
    r8 = t175;

    // 0x140ff6850: shl r8, 0x26
    r8 = t176;

    // 0x140ff6854: add rcx, r8
    rcx = t177;

    // 0x140ff6857: sub rcx, rdx
    rcx = v6917;

    // 0x140ff685a: sub rcx, rsi
    rcx = v6925;

    // 0x140ff6861: add rcx, rax
    rcx = v6783;

    // 0x140ff6871: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3054;

    // 0x140ff6875: sub rax, rdi
    rax = t178;

    // 0x140ff6882: add rdx, rax
    rdx = t179;

    // 0x140ff6890: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2987;

    // 0x140ff6894: sub rsi, rdi
    rsi = t180;

    // 0x140ff6897: sub rsi, rdx
    rsi = v6999;

    // 0x140ff68a2: add rsi, rdx
    rsi = v6993;

    // 0x140ff68a5: add rsi, rdi
    rsi = v6962;

    // 0x140ff68ac: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5519;

    // 0x140ff68bf: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3000;

    // 0x140ff68c3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4277;

    // 0x140ff68ca: sub rsi, rdi
    rsi = t181;

    // 0x140ff68d9: setne bl
    rbx = t182;

    // 0x140ff68dc: or bl, dl
    rbx = t182;

    // 0x140ff68de: and bl, al
    rbx = t182;

    // 0x140ff68e0: mov rdx, r12
    rdx = v6646;

    // 0x140ff68e3: or rdx, r9
    rdx = v6793;

    // 0x140ff68e9: or rdx, rax
    rdx = v7123;

    // 0x140ff68ec: imul rdx, rsi
    rdx = v7074;

    // 0x140ff68f0: add rdx, rdi
    rdx = t183;

    // 0x140ff68f3: mov r12, qword ptr [rbp - 0x60]
    r12 = v4292;

    // 0x140ff68fa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3067;

    // 0x140ff68fe: or eax, esi
    rax = t184;

    // 0x140ff6900: lea r8d, [r12 + rsi]
    r8 = t185;

    // 0x140ff6904: mov edi, r8d
    rdi = t185;

    // 0x140ff6914: and edi, eax
    rdi = t186;

    // 0x140ff691f: mov rax, rsi
    rax = v7148;

    // 0x140ff6922: mov r13, rsi
    r13 = v7148;

    // 0x140ff6925: shr rax, 0x1e
    rax = t187;

    // 0x140ff6929: mov r9, r12
    r9 = v7144;

    // 0x140ff692c: mov r14, r12
    r14 = v7144;

    // 0x140ff6939: lea r10d, [r9 + rax]
    r10 = t188;

    // 0x140ff693d: or r9d, eax
    r9 = t189;

    // 0x140ff6944: seta sil
    rsi = t190;

    // 0x140ff694d: seta bl
    rbx = t191;

    // 0x140ff6950: add r10d, esi
    r10 = t192;

    // 0x140ff6953: mov edi, r10d
    rdi = t192;

    // 0x140ff6956: and edi, r11d
    rdi = t193;

    // 0x140ff6959: sub r10d, r9d
    r10 = t194;

    // 0x140ff695c: sub r10d, ebx
    r10 = t195;

    // 0x140ff695f: and r11d, r10d
    r11 = t196;

    // 0x140ff6962: shl r10, 0x1e
    r10 = t197;

    // 0x140ff6966: or r8, r10
    r8 = v7320;

    // 0x140ff696d: mov r10, r13
    r10 = v7201;

    // 0x140ff6970: shr r10, 0x3c
    r10 = t198;

    // 0x140ff6977: or r12b, r10b
    r12 = t199;

    // 0x140ff698f: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4570;

    // 0x140ff6996: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4766;

    // 0x140ff69a2: add eax, esi
    rax = t200;

    // 0x140ff69a9: sete al
    rax = t201;

    // 0x140ff69ac: and sil, al
    rsi = t202;

    // 0x140ff69af: or sil, byte ptr [rbp - 0x48]
    rsi = t203;

    // 0x140ff69b6: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x140ff69bd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6575;

    // 0x140ff69cd: mov rax, qword ptr [rbp - 0x68]
    rax = v7038;

    // 0x140ff69d6: seta al
    rax = t204;

    // 0x140ff69de: add r9d, ebx
    r9 = t205;

    // 0x140ff69e1: neg r9d
    r9 = t206;

    // 0x140ff69eb: sete cl
    rcx = t207;

    // 0x140ff69ee: add r14b, r10b
    r14 = t199;

    // 0x140ff69f1: add r14b, sil
    r14 = t208;

    // 0x140ff69f4: and bl, cl
    rbx = t209;

    // 0x140ff69f6: or bl, al
    rbx = t210;

    // 0x140ff69f8: add bl, byte ptr [rbp - 1]
    rbx = t211;

    // 0x140ff69fb: sub r14b, bl
    r14 = t212;

    // 0x140ff6a08: and r8, rax
    r8 = t213;

    // 0x140ff6a0b: movzx eax, r14b
    rax = t214;

    // 0x140ff6a0f: shl rax, 0x3c
    rax = t215;

    // 0x140ff6a13: or r8, rax
    r8 = t216;

    // 0x140ff6a16: mov r10, qword ptr [rbp - 0x60]
    r10 = v4292;

    // 0x140ff6a1a: mov rax, r10
    rax = v7584;

    // 0x140ff6a1d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3067;

    // 0x140ff6a21: or rax, rdi
    rax = v7588;

    // 0x140ff6a24: lea rcx, [r10 + rdi]
    rcx = v7588;

    // 0x140ff6a28: mov rdx, rcx
    rdx = v7597;

    // 0x140ff6a2e: mov rax, r10
    rax = v7584;

    // 0x140ff6a3e: and rdx, r9
    rdx = t217;

    // 0x140ff6a45: shr rdi, 0x25
    rdi = t218;

    // 0x140ff6a4c: or esi, edi
    rsi = t219;

    // 0x140ff6a51: adc r10d, edi
    r10 = t220;

    // 0x140ff6a5a: sbb r10d, esi
    r10 = t221;

    // 0x140ff6a5d: shl r10, 0x25
    r10 = t222;

    // 0x140ff6a61: or r10, rcx
    r10 = v7692;

    // 0x140ff6a64: sub r10, r8
    r10 = t223;

    // 0x140ff6a67: mov r9, qword ptr [rbp - 0x40]
    r9 = v6679;

    // 0x140ff6a6f: add r10, r8
    r10 = v7577;

    // 0x140ff6a72: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3000;

    // 0x140ff6a76: mov rax, rdi
    rax = v7728;

    // 0x140ff6a79: sub rax, r10
    rax = t224;

    // 0x140ff6a7c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6646;

    // 0x140ff6a87: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3015;

    // 0x140ff6a8e: sub rcx, r10
    rcx = t225;

    // 0x140ff6a91: add r10, rax
    r10 = v7720;

    // 0x140ff6a94: sub rcx, rax
    rcx = v7748;

    // 0x140ff6a97: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6793;

    // 0x140ff6a9f: add rcx, r10
    rcx = v7756;

    // 0x140ff6aaa: mov rax, qword ptr [rbp - 0x78]
    rax = v3095;

    // 0x140ff6aae: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4122;

    // 0x140ff6ab5: sub rcx, rax
    rcx = v7799;

    // 0x140ff6abc: mov rsi, rcx
    rsi = v7809;

    // 0x140ff6abf: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3371;

    // 0x140ff6ac6: sub rdx, rax
    rdx = v7815;

    // 0x140ff6ac9: add rax, rcx
    rax = v7809;

    // 0x140ff6acc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3028;

    // 0x140ff6ad0: sub rcx, rax
    rcx = v7833;

    // 0x140ff6ad7: sub rdx, rcx
    rdx = v7817;

    // 0x140ff6ada: sub rdx, rsi
    rdx = v7847;

    // 0x140ff6add: add rcx, rax
    rcx = v7825;

    // 0x140ff6ae4: add rcx, rdx
    rcx = v7871;

    // 0x140ff6ae7: mov rdx, rcx
    rdx = v7875;

    // 0x140ff6aea: lea rax, [rdi + 0x90]
    rax = t226;

    // 0x140ff6afb: and rax, rcx
    rax = t227;

    // 0x140ff6b05: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3178;

    // 0x140ff6b0c: adc ecx, 0
    rcx = t228;

    // 0x140ff6b17: shl rcx, 0x26
    rcx = t229;

    // 0x140ff6b1b: or rcx, rax
    rcx = t230;

    // 0x140ff6b1e: mov rax, rcx
    rax = v7933;

    // 0x140ff6b21: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3041;

    // 0x140ff6b28: sub rax, rdx
    rax = t231;

    // 0x140ff6b2f: add rax, rdx
    rax = v7942;

    // 0x140ff6b3a: mov rax, qword ptr [rbp - 0xf8]
    rax = v5036;

    // 0x140ff6b41: or rax, qword ptr [rbp - 0xe0]
    rax = t232;

    // 0x140ff6b48: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4949;

    // 0x140ff6b4f: or rsi, rax
    rsi = t233;

    // 0x140ff6b52: or rsi, r9
    rsi = v7986;

    // 0x140ff6b55: mov rax, qword ptr [rbp - 0x148]
    rax = v3080;

    // 0x140ff6b5c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4410;

    // 0x140ff6b63: sub rdx, rax
    rdx = t234;

    // 0x140ff6b66: imul rsi, rdx
    rsi = t235;

    // 0x140ff6b6a: add rsi, rax
    rsi = t236;

    // 0x140ff6b6d: mov rax, rdi
    rax = v7728;

    // 0x140ff6b70: sub rax, rsi
    rax = t237;

    // 0x140ff6b77: sub rcx, rsi
    rcx = t238;

    // 0x140ff6b7a: sub rcx, rax
    rcx = v8038;

    // 0x140ff6b81: add rax, rsi
    rax = v8016;

    // 0x140ff6b84: add rax, rcx
    rax = v8058;

    // 0x140ff6b8f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4898;

    // 0x140ff6b96: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5612;

    // 0x140ff6b9d: sub rdx, rcx
    rdx = t239;

    // 0x140ff6baa: add rax, rdx
    rax = t240;

    // 0x140ff6bad: add rcx, qword ptr [rbp - 0x98]
    rcx = t241;

    // 0x140ff6bb4: mov rdx, rcx
    rdx = v8107;

    // 0x140ff6bc1: add rcx, rdx
    rcx = t242;

    // 0x140ff6bc4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5583;

    // 0x140ff6bcc: add rcx, rax
    rcx = v8119;

    // 0x140ff6be1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5207;

    // 0x140ff6be5: imul rax, rcx
    rax = t243;

    // 0x140ff6bf3: imul rdx, rcx
    rdx = t244;

    // 0x140ff6c01: add rcx, rdx
    rcx = t245;

    // 0x140ff6c09: sub rdx, rcx
    rdx = v8162;

    // 0x140ff6c16: add rsi, rdx
    rsi = t246;

    // 0x140ff6c1d: sub rdx, rsi
    rdx = v8180;

    // 0x140ff6c2a: add rdi, rdx
    rdi = t247;

    // 0x140ff6c31: sub rdx, rdi
    rdx = v8202;

    // 0x140ff6c3e: add r8, rdx
    r8 = t248;

    // 0x140ff6c46: sub rdx, r8
    rdx = v8224;

    // 0x140ff6c53: add r9, rdx
    r9 = t249;

    // 0x140ff6c5b: add rax, qword ptr [rbp - 0x70]
    rax = t250;

    // 0x140ff6c5f: add rax, rcx
    rax = v8268;

    // 0x140ff6c62: add rax, rsi
    rax = v8276;

    // 0x140ff6c65: add rax, rdi
    rax = v8284;

    // 0x140ff6c68: add rax, r8
    rax = v8292;

    // 0x140ff6c6b: add rax, r9
    rax = v8300;

    // 0x140ff6c78: add rcx, rax
    rcx = t251;

    // 0x140ff6c7b: add rcx, r11
    rcx = t252;

    // 0x140ff6c85: pop rbp
    rbp = v2057;

    // 0x14042dcff: mov rsp, r12
    rsp = v7432;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6945;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7458;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7136;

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
    r9 = v7778;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7883;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7956;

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
    rdx = v8066;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8366;

    // 0x14014ff7b: mov rax, rcx
    rax = v8360;

    // 0x14014ff88: mov r10, rsi
    r10 = v8494;

    // 0x14014ff8b: imul r10, r8
    r10 = t253;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8502;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t254;

    // 0x14014ff96: mov rcx, r10
    rcx = v8502;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t255;

    // 0x14014ff9d: shr rbx, cl
    rbx = t256;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8416;

    // 0x14014ffa3: xor rbx, r10
    rbx = t257;

    // 0x14014ffa6: imul rbx, r8
    rbx = t258;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t259;

    // 0x14014ffad: shl rax, 0x30
    rax = t260;

    // 0x14014ffb1: or rax, r9
    rax = t261;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t262;

    // 0x14014ffc9: neg rcx
    rcx = t263;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t264;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t265;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t266;

    // 0x14014fff8: imul rdx, rbx
    rdx = t267;

    // 0x140150003: sub r9, rdx
    r9 = t268;

    // 0x140150006: mov rdx, rax
    rdx = v8558;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x14043d42e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142139d90: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142139da1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ff5b53: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ff5b62: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0x46;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0x8b;
    *(uint8_t*)0x7fff001fed9b = 0x1e;
    *(uint8_t*)0x7fff001fed9a = 0x2c;
    *(uint8_t*)0x7fff001fed99 = 0x28;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x140ff5b6e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t353;
    *(uint8_t*)0x7fff001fedf6 = t354;
    *(uint8_t*)0x7fff001fedf5 = t355;
    *(uint8_t*)0x7fff001fedf4 = t356;
    *(uint8_t*)0x7fff001fedf3 = t357;
    *(uint8_t*)0x7fff001fedf2 = t358;
    *(uint8_t*)0x7fff001fedf1 = t359;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140ff5b82: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x140ff5ba5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc90c897c9b4f12e9;

    // 0x140ff5bb8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc90c897c9b4f12ea;

    // 0x140ff5bbf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x140ff5bc6: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x140ff5c05: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2952;

    // 0x140ff5c19: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t360;
    *(uint8_t*)0x7fff001fedce = t361;
    *(uint8_t*)0x7fff001fedcd = t362;
    *(uint8_t*)0x7fff001fedcc = t363;
    *(uint8_t*)0x7fff001fedcb = t364;
    *(uint8_t*)0x7fff001fedca = t365;
    *(uint8_t*)0x7fff001fedc9 = t366;
    *(uint64_t*)0x7fff001fedc8 = v2987;

    // 0x140ff5c2a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t367;
    *(uint8_t*)0x7fff001fed0e = t368;
    *(uint8_t*)0x7fff001fed0d = t369;
    *(uint8_t*)0x7fff001fed0c = t370;
    *(uint8_t*)0x7fff001fed0b = t371;
    *(uint8_t*)0x7fff001fed0a = t372;
    *(uint8_t*)0x7fff001fed09 = t373;
    *(uint64_t*)0x7fff001fed08 = v3002;

    // 0x140ff5c39: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t374;
    *(uint8_t*)0x7fff001fecf6 = t375;
    *(uint8_t*)0x7fff001fecf5 = t376;
    *(uint8_t*)0x7fff001fecf4 = t377;
    *(uint8_t*)0x7fff001fecf3 = t378;
    *(uint8_t*)0x7fff001fecf2 = t379;
    *(uint8_t*)0x7fff001fecf1 = t380;
    *(uint64_t*)0x7fff001fecf0 = v3015;

    // 0x140ff5c48: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3028;

    // 0x140ff5c54: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t381;
    *(uint8_t*)0x7fff001feda6 = t382;
    *(uint8_t*)0x7fff001feda5 = t383;
    *(uint8_t*)0x7fff001feda4 = t384;
    *(uint8_t*)0x7fff001feda3 = t385;
    *(uint8_t*)0x7fff001feda2 = t386;
    *(uint8_t*)0x7fff001feda1 = t387;
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x140ff5c63: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t388;
    *(uint8_t*)0x7fff001fedee = t389;
    *(uint8_t*)0x7fff001feded = t390;
    *(uint8_t*)0x7fff001fedec = t391;
    *(uint8_t*)0x7fff001fedeb = t392;
    *(uint8_t*)0x7fff001fedea = t393;
    *(uint8_t*)0x7fff001fede9 = t394;
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x140ff5c6f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t395;
    *(uint8_t*)0x7fff001fedb6 = t396;
    *(uint8_t*)0x7fff001fedb5 = t397;
    *(uint8_t*)0x7fff001fedb4 = t398;
    *(uint8_t*)0x7fff001fedb3 = t399;
    *(uint8_t*)0x7fff001fedb2 = t400;
    *(uint8_t*)0x7fff001fedb1 = t401;
    *(uint64_t*)0x7fff001fedb0 = v3067;

    // 0x140ff5c7b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t402;
    *(uint8_t*)0x7fff001fecee = t403;
    *(uint8_t*)0x7fff001feced = t404;
    *(uint8_t*)0x7fff001fecec = t405;
    *(uint8_t*)0x7fff001feceb = t406;
    *(uint8_t*)0x7fff001fecea = t407;
    *(uint8_t*)0x7fff001fece9 = t408;
    *(uint64_t*)0x7fff001fece8 = v3080;

    // 0x140ff5c8f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3095;

    // 0x140ff5ca0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x38e52bd9f2e0f1b6;

    // 0x140ff5cb7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t409;
    *(uint8_t*)0x7fff001fedae = t410;
    *(uint8_t*)0x7fff001fedad = t411;
    *(uint8_t*)0x7fff001fedac = t412;
    *(uint8_t*)0x7fff001fedab = t413;
    *(uint8_t*)0x7fff001fedaa = t414;
    *(uint8_t*)0x7fff001feda9 = t415;
    *(uint64_t*)0x7fff001feda8 = v3131;

    // 0x140ff5ccc: cmp rax, rsi
    *(bytes<0>*)<sym> = t416;

    // 0x140ff5ccf: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x140ff5cd4: adc ecx, 0
    *(bytes<0>*)<sym> = t418;

    // 0x140ff5d04: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa80136e90adf47c6;

    // 0x140ff5d0a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x140ff5d3c: cmp rax, 0x30
    *(bytes<0>*)<sym> = t419;

    // 0x140ff5d40: adc edx, 0
    *(bytes<0>*)<sym> = t420;

    // 0x140ff5d67: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xc4;
    *(uint8_t*)0x7fff001fecfe = 0x11;
    *(uint8_t*)0x7fff001fecfd = 0xdc;
    *(uint8_t*)0x7fff001fecfc = 0x7a;
    *(uint8_t*)0x7fff001fecfb = 0x6b;
    *(uint8_t*)0x7fff001fecfa = 0x5b;
    *(uint8_t*)0x7fff001fecf9 = 0xad;
    *(uint64_t*)0x7fff001fecf8 = v3371;

    // 0x140ff5d89: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fece7 = t421;
    *(uint8_t*)0x7fff001fece6 = t422;
    *(uint8_t*)0x7fff001fece5 = t423;
    *(uint8_t*)0x7fff001fece4 = t424;
    *(uint8_t*)0x7fff001fece3 = t425;
    *(uint8_t*)0x7fff001fece2 = t426;
    *(uint8_t*)0x7fff001fece1 = t427;
    *(uint64_t*)0x7fff001fece0 = v3424;

    // 0x140ff5d94: cmp rax, 0x38
    *(bytes<0>*)<sym> = t428;

    // 0x140ff5d98: mov ecx, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x140ff5d9b: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t430;
    *(uint8_t*)0x7fff001fed06 = t431;
    *(uint8_t*)0x7fff001fed05 = t432;
    *(uint8_t*)0x7fff001fed04 = t433;
    *(uint8_t*)0x7fff001fed03 = t434;
    *(uint8_t*)0x7fff001fed02 = t435;
    *(uint8_t*)0x7fff001fed01 = t436;
    *(uint64_t*)0x7fff001fed00 = v3178;

    // 0x140ff5da2: adc ecx, 0
    *(bytes<0>*)<sym> = t437;

    // 0x140ff5dc2: mov dword ptr [rax + r11], ecx
    *(uint8_t*)0x7fff001fece3 = 0xd9;
    *(uint8_t*)0x7fff001fece2 = 0x5c;
    *(uint8_t*)0x7fff001fece1 = 0xd0;
    *(uint32_t*)0x7fff001fece0 = 0xd95cd0f8;

    // 0x140ff5dc6: lea eax, [rdi + 0x48]
    *(bytes<0>*)<sym> = t438;

    // 0x140ff5dce: and eax, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x140ff5dd9: cmp eax, 0x48
    *(bytes<0>*)<sym> = t440;

    // 0x140ff5ddf: add ecx, edx
    *(bytes<0>*)<sym> = t441;

    // 0x140ff5dee: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t442;
    *(uint8_t*)0x7fff001fedde = t443;
    *(uint8_t*)0x7fff001feddd = t444;
    *(uint8_t*)0x7fff001feddc = t445;
    *(uint8_t*)0x7fff001feddb = t446;
    *(uint8_t*)0x7fff001fedda = t447;
    *(uint8_t*)0x7fff001fedd9 = t448;
    *(uint64_t*)0x7fff001fedd8 = v3000;

    // 0x140ff5df6: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t449;

    // 0x140ff5e04: movzx ecx, dl
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x140ff5e5c: cmp rbx, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t452;

    // 0x140ff5e63: mov eax, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x140ff5e66: adc eax, 0
    *(bytes<0>*)<sym> = t453;

    // 0x140ff5e90: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140ff5efd: mov dword ptr [rbx + r14], r12d
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint32_t*)0x48 = 0x0;

    // 0x140ff5f49: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ff5f51: cmp rdi, 0x7a982c1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ff5f7d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x14;
    *(uint8_t*)0x7fff001fed1e = 0xa;
    *(uint8_t*)0x7fff001fed1d = 0x4b;
    *(uint8_t*)0x7fff001fed1c = 0x7;
    *(uint8_t*)0x7fff001fed1b = 0xa9;
    *(uint8_t*)0x7fff001fed1a = 0x82;
    *(uint8_t*)0x7fff001fed19 = 0xc1;
    *(uint64_t*)0x7fff001fed18 = v4122;

    // 0x140ff5feb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = v3433;
    *(uint8_t*)0x7fff001fed4e = v3434;
    *(uint8_t*)0x7fff001fed4d = v3435;
    *(uint8_t*)0x7fff001fed4c = v3436;
    *(uint8_t*)0x7fff001fed4b = v3528;
    *(uint8_t*)0x7fff001fed4a = v3529;
    *(uint8_t*)0x7fff001fed49 = v3530;
    *(uint64_t*)0x7fff001fed48 = v4277;

    // 0x140ff6000: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4292;

    // 0x140ff6054: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4410;

    // 0x140ff60db: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3125;

    // 0x140ff60e2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x62;
    *(uint8_t*)0x7fff001fed46 = 0xbd;
    *(uint8_t*)0x7fff001fed45 = 0xf4;
    *(uint8_t*)0x7fff001fed44 = 0x31;
    *(uint8_t*)0x7fff001fed43 = 0xa8;
    *(uint8_t*)0x7fff001fed42 = 0x76;
    *(uint8_t*)0x7fff001fed41 = 0xf8;
    *(uint64_t*)0x7fff001fed40 = v4570;

    // 0x140ff619b: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4766;

    // 0x140ff6204: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t454;
    *(uint8_t*)0x7fff001fed2e = t455;
    *(uint8_t*)0x7fff001fed2d = t456;
    *(uint8_t*)0x7fff001fed2c = t457;
    *(uint8_t*)0x7fff001fed2b = t458;
    *(uint8_t*)0x7fff001fed2a = t459;
    *(uint8_t*)0x7fff001fed29 = t460;
    *(uint64_t*)0x7fff001fed28 = v4898;

    // 0x140ff622d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4949;

    // 0x140ff6275: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5036;

    // 0x140ff62c1: cmp r11, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x140ff62c8: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5147;

    // 0x140ff62ff: and r8d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x140ff6302: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t463;
    *(uint8_t*)0x7fff001fee0e = t464;
    *(uint8_t*)0x7fff001fee0d = t465;
    *(uint8_t*)0x7fff001fee0c = t466;
    *(uint8_t*)0x7fff001fee0b = t467;
    *(uint8_t*)0x7fff001fee0a = t468;
    *(uint8_t*)0x7fff001fee09 = t469;
    *(uint64_t*)0x7fff001fee08 = v5207;

    // 0x140ff6371: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe1;
    *(uint8_t*)0x7fff001fed76 = 0x5f;
    *(uint8_t*)0x7fff001fed75 = 0x1a;
    *(uint8_t*)0x7fff001fed74 = 0xb2;
    *(uint8_t*)0x7fff001fed73 = 0xc5;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0x28;
    *(uint64_t*)0x7fff001fed70 = v5336;

    // 0x140ff638f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x87;
    *(uint8_t*)0x7fff001fed6e = 0xeb;
    *(uint8_t*)0x7fff001fed6d = 0xac;
    *(uint8_t*)0x7fff001fed6c = 0xfd;
    *(uint8_t*)0x7fff001fed6b = 0x62;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0xc8;
    *(uint64_t*)0x7fff001fed68 = v5376;

    // 0x140ff63a0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5400;

    // 0x140ff6402: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xa1;
    *(uint8_t*)0x7fff001fed7e = 0x68;
    *(uint8_t*)0x7fff001fed7d = 0xf0;
    *(uint8_t*)0x7fff001fed7c = 0x3a;
    *(uint8_t*)0x7fff001fed7b = 0xa1;
    *(uint8_t*)0x7fff001fed7a = 0xc7;
    *(uint8_t*)0x7fff001fed79 = 0x8e;
    *(uint64_t*)0x7fff001fed78 = v5519;

    // 0x140ff643b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5583;

    // 0x140ff6449: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xc6;
    *(uint8_t*)0x7fff001fed66 = 0xe6;
    *(uint8_t*)0x7fff001fed65 = 0x61;
    *(uint8_t*)0x7fff001fed64 = 0xd8;
    *(uint8_t*)0x7fff001fed63 = 0xde;
    *(uint8_t*)0x7fff001fed62 = 0x5e;
    *(uint8_t*)0x7fff001fed61 = 0x35;
    *(uint64_t*)0x7fff001fed60 = v5612;

    // 0x140ff6553: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x13;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x2c;
    *(uint8_t*)0x7fff001fed94 = 0x1f;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xf0;
    *(uint8_t*)0x7fff001fed91 = 0x69;
    *(uint64_t*)0x7fff001fed90 = v4591;

    // 0x140ff6574: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5963;

    // 0x140ff664b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6219;

    // 0x140ff6662: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdb265d20171c1ddc;

    // 0x140ff66aa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xef6f55d4035269b5;

    // 0x140ff66ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x946d7496c5134cb1;

    // 0x140ff675d: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6467;

    // 0x140ff6764: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t470;
    *(uint8_t*)0x7fff001fed86 = t471;
    *(uint8_t*)0x7fff001fed85 = t472;
    *(uint8_t*)0x7fff001fed84 = t473;
    *(uint8_t*)0x7fff001fed83 = t474;
    *(uint8_t*)0x7fff001fed82 = t475;
    *(uint8_t*)0x7fff001fed81 = t476;
    *(uint64_t*)0x7fff001fed80 = v6575;

    // 0x140ff67ac: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6679;

    // 0x140ff6825: and ebx, 0x11d7ae4
    *(bytes<0>*)<sym> = t477;

    // 0x140ff6833: cmp rcx, r10
    *(bytes<0>*)<sym> = t478;

    // 0x140ff6839: or ebx, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x140ff683c: cmp r10, rdi
    *(bytes<0>*)<sym> = t480;

    // 0x140ff683f: adc r8d, 0
    *(bytes<0>*)<sym> = t481;

    // 0x140ff6843: sub r8d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140ff6849: add r8d, 0x28ebd72
    *(bytes<0>*)<sym> = t483;

    // 0x140ff6885: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6646;

    // 0x140ff689e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6793;

    // 0x140ff68a8: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v7038;

    // 0x140ff68fe: or eax, esi
    *(bytes<0>*)<sym> = t491;

    // 0x140ff6900: lea r8d, [r12 + rsi]
    *(bytes<0>*)<sym> = t491;

    // 0x140ff6914: and edi, eax
    *(bytes<0>*)<sym> = t492;

    // 0x140ff6939: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t493;

    // 0x140ff693d: or r9d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x140ff6942: cmp ebx, edi
    *(bytes<0>*)<sym> = t494;

    // 0x140ff694a: cmp r8d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x140ff6950: add r10d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x140ff6956: and edi, r11d
    *(bytes<0>*)<sym> = t496;

    // 0x140ff6959: sub r10d, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x140ff695c: sub r10d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x140ff695f: and r11d, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x140ff697a: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t500;
    *(uint8_t*)0x7fff001fee2f = t500;

    // 0x140ff697e: cmp r15d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x140ff699d: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7379;

    // 0x140ff69a2: add eax, esi
    *(bytes<0>*)<sym> = t502;

    // 0x140ff69a4: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t503;

    // 0x140ff69b3: cmp r11d, edi
    *(bytes<0>*)<sym> = t504;

    // 0x140ff69c4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t505;
    *(uint8_t*)0x7fff001fee46 = t506;
    *(uint8_t*)0x7fff001fee45 = t507;
    *(uint8_t*)0x7fff001fee44 = t508;
    *(uint8_t*)0x7fff001fee43 = t509;
    *(uint8_t*)0x7fff001fee42 = t510;
    *(uint8_t*)0x7fff001fee41 = t511;
    *(uint64_t*)0x7fff001fee40 = v7434;

    // 0x140ff69c8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v6945;

    // 0x140ff69d1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v7458;

    // 0x140ff69d9: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t526;
    *(uint8_t*)0x7fff001fee96 = t527;
    *(uint8_t*)0x7fff001fee95 = t528;
    *(uint8_t*)0x7fff001fee94 = t529;
    *(uint8_t*)0x7fff001fee93 = t530;
    *(uint8_t*)0x7fff001fee92 = t531;
    *(uint8_t*)0x7fff001fee91 = t532;
    *(uint64_t*)0x7fff001fee90 = v7136;

    // 0x140ff69de: add r9d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x140ff69e1: neg r9d
    *(bytes<0>*)<sym> = t534;

    // 0x140ff69e4: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t535;

    // 0x140ff6a0b: movzx eax, r14b
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x140ff6a4c: or esi, edi
    *(bytes<0>*)<sym> = t538;

    // 0x140ff6a4e: cmp rdx, rax
    *(bytes<0>*)<sym> = v7620;

    // 0x140ff6a51: adc r10d, edi
    *(bytes<0>*)<sym> = t539;

    // 0x140ff6a57: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7620;

    // 0x140ff6a5a: sbb r10d, esi
    *(bytes<0>*)<sym> = t540;

    // 0x140ff6aa2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t541;
    *(uint8_t*)0x7fff001fef2e = t542;
    *(uint8_t*)0x7fff001fef2d = t543;
    *(uint8_t*)0x7fff001fef2c = t544;
    *(uint8_t*)0x7fff001fef2b = t545;
    *(uint8_t*)0x7fff001fef2a = t546;
    *(uint8_t*)0x7fff001fef29 = t547;
    *(uint64_t*)0x7fff001fef28 = v7778;

    // 0x140ff6afe: cmp rax, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t548;

    // 0x140ff6b0c: adc ecx, 0
    *(bytes<0>*)<sym> = t549;

    // 0x140ff6b0f: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7883;

    // 0x140ff6b32: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t550;
    *(uint8_t*)0x7fff001fef66 = t551;
    *(uint8_t*)0x7fff001fef65 = t552;
    *(uint8_t*)0x7fff001fef64 = t553;
    *(uint8_t*)0x7fff001fef63 = t554;
    *(uint8_t*)0x7fff001fef62 = t555;
    *(uint8_t*)0x7fff001fef61 = t556;
    *(uint64_t*)0x7fff001fef60 = v7956;

    // 0x140ff6b87: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v8066;

    // 0x140ff6bcf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v8133;

    // 0x14042dd02: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14042dd07;

    // 0x14042dd0f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14042dd13;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t571;
    *(uint8_t*)0x7fff001feff6 = t572;
    *(uint8_t*)0x7fff001feff5 = t573;
    *(uint8_t*)0x7fff001feff4 = t574;
    *(uint8_t*)0x7fff001feff3 = t575;
    *(uint8_t*)0x7fff001feff2 = t576;
    *(uint8_t*)0x7fff001feff1 = t577;
    *(uint64_t*)0x7fff001feff0 = v8372;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t578;
    *(uint8_t*)0x7fff001fefee = t579;
    *(uint8_t*)0x7fff001fefed = t580;
    *(uint8_t*)0x7fff001fefec = t581;
    *(uint8_t*)0x7fff001fefeb = t582;
    *(uint8_t*)0x7fff001fefea = t583;
    *(uint8_t*)0x7fff001fefe9 = t584;
    *(uint64_t*)0x7fff001fefe8 = v8380;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t585;
    *(uint8_t*)0x7fff001fefe6 = t586;
    *(uint8_t*)0x7fff001fefe5 = t587;
    *(uint8_t*)0x7fff001fefe4 = t588;
    *(uint8_t*)0x7fff001fefe3 = t589;
    *(uint8_t*)0x7fff001fefe2 = t590;
    *(uint8_t*)0x7fff001fefe1 = t591;
    *(uint64_t*)0x7fff001fefe0 = v8412;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v8410;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;
```
