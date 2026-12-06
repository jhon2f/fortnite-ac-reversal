# Devirtualized pseudocode — chain driver_1404180f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404180f7` |
| seed | `0x14bfc8a5ff5a8fa0` |
| insns_emulated | `3771` |
| expected_insns | `1071` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a64` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 6416 |
| stmts after lifting | 2342 |
| constant-only writes before fold | 1227 |
| constant-only writes after fold  | 1227 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 599 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a66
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
   t41 = (v3679 + v3662)
   t42 = (v3710 - v3683)
   t43 = (v3702 + v3712)
   t44 = (0x40 + v3000)
   t45 = (v3734 & v3318)
   t46 = zext<?>(v3751)
   t47 = zext<?>(v3754)
   t48 = (v3755 << 0x26)
   t49 = (v3736 - v3683)
   t50 = (v3770 + v3763)
   t51 = (v2979 - v4340)
   t52 = (v4724 ^ v4720)
   t53 = (v4726 * v4720)
   t54 = (v4737 >> 0x3c)
   t55 = (v4746 >> 0x20)
   t56 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t57 = (v4755 ^ v4733)
   t58 = (v4785 * v4720)
   t59 = (v4798 ^ v4796)
   t60 = (v4800 * v4796)
   t61 = (v4811 >> 0x3c)
   t62 = (v4820 >> 0x20)
   t63 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t64 = (v4838 ^ v4836)
   t65 = (v4840 * v4836)
   t66 = (v4851 >> 0x3c)
   t67 = (v4860 >> 0x20)
   t68 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t69 = (v4829 ^ v4807)
   t70 = (v4876 * v4796)
   t71 = (v4869 ^ v4847)
   t72 = (v4887 * v4836)
   t73 = (v4883 ^ v4792)
   t74 = (v4916 + v4898)
   t75 = (v4894 ^ v4792)
   t76 = (v4933 ^ v4926)
   t77 = concat(0x0, ((v4947 == 0) ? 0x1 : 0x0))
   t78 = (v4964 ^ v4962)
   t79 = (v4966 * v4962)
   t80 = (v4977 >> 0x3c)
   t81 = (v4986 >> 0x20)
   t82 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t83 = (v4995 ^ v4973)
   t84 = (v5002 * v4962)
   t85 = (v5009 ^ v4792)
   t86 = (v5020 ^ v5013)
   t87 = concat(0x0, ((v5034 == 0) ? 0x1 : 0x0))
   t88 = (v5029 | v4942)
   t89 = concat(0x0, ((v5061 == 1) ? 0x1 : 0x0))
   t90 = (v5067 ^ v5065)
   t91 = (v5069 * v5065)
   t92 = (v5080 >> 0x3c)
   t93 = (v5089 >> 0x20)
   t94 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t95 = (v5098 ^ v5076)
   t96 = (v5105 * v5065)
   t97 = (v5112 ^ v4792)
   t98 = concat(0x0, ((v5145 == 0) ? 0x1 : 0x0))
   t99 = concat(0x0, ((v5145 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5206)
  t101 = (v4918 * v5207)
  t102 = (v5418 - v5394)
  t103 = (v5428 + v5394)
  t104 = (v5638 - v5630)
  t105 = (v5648 + v5640)
  t106 = (v5672 ^ v5670)
  t107 = (v5674 * v5670)
  t108 = (v5685 >> 0x3c)
  t109 = (v5694 >> 0x20)
  t110 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
  t111 = (v5703 ^ v5681)
  t112 = (v5719 ^ v5717)
  t113 = (v5721 * v5717)
  t114 = (v5732 >> 0x3c)
  t115 = (v5741 >> 0x20)
  t116 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
  t117 = (v5710 * v5670)
  t118 = (v5750 ^ v5728)
  t119 = (v5761 * v5717)
  t120 = (v5768 ^ v5757)
  t121 = (v5781 ^ v5779)
  t122 = (v5783 * v5779)
  t123 = (v5794 >> 0x3c)
  t124 = (v5803 >> 0x20)
  t125 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
  t126 = (v5819 ^ v5772)
  t127 = (v5812 ^ v5790)
  t128 = (v5828 * v5779)
  t129 = (v5835 ^ v5757)
  t130 = (v5846 ^ v5839)
  t131 = (v5848 | v5821)
  t132 = (v5864 ^ v5862)
  t133 = (v5866 * v5862)
  t134 = (v5877 >> 0x3c)
  t135 = (v5886 >> 0x20)
  t136 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
  t137 = (v5895 ^ v5873)
  t138 = (v5902 * v5862)
  t139 = (v5909 ^ v5757)
  t140 = (v5920 ^ v5913)
  t141 = (v5953 - v5662)
  t142 = (v5922 | v5855)
  t143 = concat(0x0, ((v5985 == 1) ? 0x1 : 0x0))
  t144 = (v4722 ^ v5998)
  t145 = (v6000 * v5998)
  t146 = (v6011 >> 0x3c)
  t147 = (v6020 >> 0x20)
  t148 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
  t149 = (v6029 ^ v6007)
  t150 = (v6036 * v5998)
  t151 = (v6043 ^ v5757)
  t152 = (v6047 - v5662)
  t153 = (v6110 + v6062)
  t154 = (v6209 - v6201)
  t155 = (v6485 - v5662)
  t156 = (v6524 + v6516)
  t157 = (v6201 + v2792)
  t158 = (v6550 + v6542)
  t159 = (v6626 * v5207)
  t160 = -(v6638)
  t161 = (v6711 - v6638)
  t162 = (v6718 - v6705)
  t163 = (v6734 + v6726)
  t164 = (v6748 & v6744)
  t165 = (v6750 + v6750)
  t166 = (v6746 + v6744)
  t167 = (v6765 - v6757)
  t168 = (v6638 + v6705)
  t169 = (v6767 & v6800)
  t170 = (v6809 >> 0x26)
  t171 = (v6746 >> 0x25)
  t172 = zext<?>(v6825)
  t173 = (v6769 & v6800)
  t174 = concat(0x0, (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6859)
  t176 = zext<?>(v6875)
  t177 = zext<?>(v6884)
  t178 = (v6835 - v6638)
  t179 = zext<?>(v6901)
  t180 = (v6902 << 0x26)
  t181 = (v6893 + v6910)
  t182 = (v6917 - v6705)
  t183 = (v6955 - v6962)
  t184 = (v6972 + v6964)
  t185 = (v6997 - v6962)
  t186 = concat(extract<63:8>(v6860), 0x1)
  t187 = concat(extract<63:8>(v6860), 0x0)
  t188 = zext<?>(v7150)
  t189 = zext<?>(v7158)
  t190 = zext<?>(v7182)
  t191 = (v7199 >> 0x1e)
  t192 = zext<?>(v7230)
  t193 = zext<?>(v7233)
  t194 = concat(0x0, (((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7275)
  t197 = zext<?>(v7286)
  t198 = zext<?>(v7294)
  t199 = zext<?>(v7303)
  t200 = zext<?>(v7312)
  t201 = (v7304 << 0x1e)
  t202 = (v7341 >> 0x3c)
  t203 = concat(0x0, extract<7:0>(v7343))
  t204 = zext<?>(v7392)
  t205 = concat(extract<63:8>(v7393), ((v7406 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, ((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0)))
  t208 = concat(extract<63:8>(v7458), (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7484)
  t210 = zext<?>(v7493)
  t211 = concat(extract<63:8>(v6945), ((v7507 == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, (extract<7:0>(v7343) + (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0))))
  t213 = concat(0x0, ((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, (((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, ((((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7343)))
  t216 = concat(0x0, ((extract<7:0>(v7343) + (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0))) - ((((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7343))))
  t217 = (v7327 & v7557)
  t218 = zext<?>(v7567)
  t219 = (v7568 << 0x3c)
  t220 = (v7559 | v7570)
  t221 = (v7599 & v7611)
  t222 = (v7588 >> 0x25)
  t223 = zext<?>(v7643)
  t224 = zext<?>(v7659)
  t225 = zext<?>(v7683)
  t226 = (v7684 << 0x25)
  t227 = (v7699 - v7577)
  t228 = (v7716 + v7577)
  t229 = (v7730 - v7720)
  t230 = (v7746 - v7720)
  t231 = (0x90 + v7728)
  t232 = (v7885 & v7887)
  t233 = zext<?>(v7906)
  t234 = (v7907 << 0x26)
  t235 = (v7926 | v7889)
  t236 = (v7940 - v7942)
  t237 = (v7975 | v5147)
  t238 = (v7984 | v7977)
  t239 = (v7986 | v7714)
  t240 = -(v8000)
  t241 = (v7993 * v8004)
  t242 = (v8012 + v8000)
  t243 = (v8024 - v8016)
  t244 = (v7933 - v8016)
  t245 = (v8087 - v8085)
  t246 = (v8097 + v8089)
  t247 = (v8085 + v2792)
  t248 = (v8117 + v8115)
  t249 = (v8152 * v8154)
  t250 = (v8160 * v8154)
  t251 = (v8166 + v8162)
  t252 = (v8162 - v8176)
  t253 = (v8188 + v8180)
  t254 = (v8210 + v8202)
  t255 = (v8232 + v8224)
  t256 = (v8254 + v8246)
  t257 = (v8156 + v2820)
  t258 = (v8268 + v8176)
  t259 = (v8316 + v8308)
  t260 = (v8318 + v7434)
  t261 = (v8500 * v8498)
  t262 = (v8506 >> 0x20)
  t263 = (v8515 >> 0x3c)
  t264 = (v8508 >> (zext<64>(extract<7:0>(v8517)) & 0x3f))
  t265 = (v8524 ^ v8502)
  t266 = (v8533 * v8498)
  t267 = (v8540 ^ v8494)
  t268 = (v8496 << 0x30)
  t269 = (v8551 | v8390)
  t270 = (v8565 * v8544)
  t271 = -(v8567)
  t272 = (v8583 * v8544)
  t273 = (v8589 ^ v8494)
  t274 = (v8591 ^ v8585)
  t275 = (v8605 * v8544)
  t276 = (v8611 - v8607)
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
  t361 = extract<63:56>(v2805)
  t362 = extract<55:48>(v2805)
  t363 = extract<47:40>(v2805)
  t364 = extract<39:32>(v2805)
  t365 = extract<31:24>(v2805)
  t366 = extract<23:16>(v2805)
  t367 = extract<15:8>(v2805)
  t368 = extract<63:56>(v2987)
  t369 = extract<55:48>(v2987)
  t370 = extract<47:40>(v2987)
  t371 = extract<39:32>(v2987)
  t372 = extract<31:24>(v2987)
  t373 = extract<23:16>(v2987)
  t374 = extract<15:8>(v2987)
  t375 = extract<63:56>(v3002)
  t376 = extract<55:48>(v3002)
  t377 = extract<47:40>(v3002)
  t378 = extract<39:32>(v3002)
  t379 = extract<31:24>(v3002)
  t380 = extract<23:16>(v3002)
  t381 = extract<15:8>(v3002)
  t382 = extract<63:56>(v3015)
  t383 = extract<55:48>(v3015)
  t384 = extract<47:40>(v3015)
  t385 = extract<39:32>(v3015)
  t386 = extract<31:24>(v3015)
  t387 = extract<23:16>(v3015)
  t388 = extract<15:8>(v3015)
  t389 = extract<63:56>(v3041)
  t390 = extract<55:48>(v3041)
  t391 = extract<47:40>(v3041)
  t392 = extract<39:32>(v3041)
  t393 = extract<31:24>(v3041)
  t394 = extract<23:16>(v3041)
  t395 = extract<15:8>(v3041)
  t396 = extract<63:56>(v3054)
  t397 = extract<55:48>(v3054)
  t398 = extract<47:40>(v3054)
  t399 = extract<39:32>(v3054)
  t400 = extract<31:24>(v3054)
  t401 = extract<23:16>(v3054)
  t402 = extract<15:8>(v3054)
  t403 = extract<63:56>(v3067)
  t404 = extract<55:48>(v3067)
  t405 = extract<47:40>(v3067)
  t406 = extract<39:32>(v3067)
  t407 = extract<31:24>(v3067)
  t408 = extract<23:16>(v3067)
  t409 = extract<15:8>(v3067)
  t410 = extract<63:56>(v3080)
  t411 = extract<55:48>(v3080)
  t412 = extract<47:40>(v3080)
  t413 = extract<39:32>(v3080)
  t414 = extract<31:24>(v3080)
  t415 = extract<23:16>(v3080)
  t416 = extract<15:8>(v3080)
  t417 = extract<63:56>(v3131)
  t418 = extract<55:48>(v3131)
  t419 = extract<47:40>(v3131)
  t420 = extract<39:32>(v3131)
  t421 = extract<31:24>(v3131)
  t422 = extract<23:16>(v3131)
  t423 = extract<15:8>(v3131)
  t424 = (v3151 - v3131)
  t425 = extract<31:0>(v3160)
  t426 = (v3175 + zext<?>(v3169))
  t427 = (v3311 - 0x30)
  t428 = (extract<31:0>(v3160) + zext<?>(v3322))
  t429 = extract<63:56>(v3424)
  t430 = extract<55:48>(v3424)
  t431 = extract<47:40>(v3424)
  t432 = extract<39:32>(v3424)
  t433 = extract<31:24>(v3424)
  t434 = extract<23:16>(v3424)
  t435 = extract<15:8>(v3424)
  t436 = (v3445 - 0x38)
  t437 = extract<31:0>(v3178)
  t438 = extract<63:56>(v3178)
  t439 = extract<55:48>(v3178)
  t440 = extract<47:40>(v3178)
  t441 = extract<39:32>(v3178)
  t442 = extract<31:24>(v3178)
  t443 = extract<23:16>(v3178)
  t444 = extract<15:8>(v3178)
  t445 = (v3460 + zext<?>(v3454))
  t446 = extract<31:0>((0x48 + v3000))
  t447 = (v3534 & 0x3fffffff)
  t448 = (v3539 - 0x48)
  t449 = (extract<31:0>(v3549) + extract<31:0>(v3571))
  t450 = extract<63:56>(v3000)
  t451 = extract<55:48>(v3000)
  t452 = extract<47:40>(v3000)
  t453 = extract<39:32>(v3000)
  t454 = extract<31:24>(v3000)
  t455 = extract<23:16>(v3000)
  t456 = extract<15:8>(v3000)
  t457 = (v3573 & 0x3fffffff)
  t458 = ((((v3565 == 1) ? 0x1 : 0x0) & ((v3623 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3611))
  t459 = zext<?>(v3642)
  t460 = (v3736 - v3131)
  t461 = (v3751 + zext<?>(v3745))
  t462 = extract<63:56>(v4898)
  t463 = extract<55:48>(v4898)
  t464 = extract<47:40>(v4898)
  t465 = extract<39:32>(v4898)
  t466 = extract<31:24>(v4898)
  t467 = extract<23:16>(v4898)
  t468 = extract<15:8>(v4898)
  t469 = (v5116 - v5123)
  t470 = (extract<31:0>(v5162) & extract<31:0>(v5063))
  t471 = extract<63:56>(v5207)
  t472 = extract<55:48>(v5207)
  t473 = extract<47:40>(v5207)
  t474 = extract<39:32>(v5207)
  t475 = extract<31:24>(v5206)
  t476 = extract<23:16>(v5206)
  t477 = extract<15:8>(v5206)
  t478 = extract<63:56>(v6575)
  t479 = extract<55:48>(v6575)
  t480 = extract<47:40>(v6575)
  t481 = extract<39:32>(v6575)
  t482 = extract<31:24>(v6575)
  t483 = extract<23:16>(v6575)
  t484 = extract<15:8>(v6575)
  t485 = (extract<31:0>(v6818) & 0x11d7ae4)
  t486 = (v6835 - v6802)
  t487 = (extract<31:0>(v6857) | v6825)
  t488 = (v6802 - v6744)
  t489 = (extract<31:0>(v6811) + zext<?>(v6869))
  t490 = (v6875 - v6859)
  t491 = (v6884 + 0x28ebd72)
  t492 = extract<63:56>(v7038)
  t493 = extract<55:48>(v7038)
  t494 = extract<47:40>(v7038)
  t495 = extract<39:32>(v7038)
  t496 = extract<31:24>(v7038)
  t497 = extract<23:16>(v7038)
  t498 = extract<15:8>(v7038)
  t499 = extract<31:0>(v7148)
  t500 = (v7158 & 0x3fffffff)
  t501 = extract<31:0>(v7203)
  t502 = -(v7182)
  t503 = (v7230 + extract<31:0>(v7256))
  t504 = (v7275 & 0x3fffffff)
  t505 = (v7275 - v7233)
  t506 = (v7294 - extract<31:0>(v7273))
  t507 = (0x3fffffff & v7303)
  t508 = extract<7:0>(v7343)
  t509 = -(v7286)
  t510 = (extract<31:0>(v7203) + extract<31:0>(v7256))
  t511 = (v7392 & 0x3fffffff)
  t512 = (v7312 - v7286)
  t513 = extract<63:56>(v7434)
  t514 = extract<55:48>(v7434)
  t515 = extract<47:40>(v7434)
  t516 = extract<39:32>(v7434)
  t517 = extract<31:24>(v7434)
  t518 = extract<23:16>(v7434)
  t519 = extract<15:8>(v7434)
  t520 = extract<63:56>(v6945)
  t521 = extract<55:48>(v6945)
  t522 = extract<47:40>(v6945)
  t523 = extract<39:32>(v6945)
  t524 = extract<31:24>(v6945)
  t525 = extract<23:16>(v6945)
  t526 = extract<15:8>(v6945)
  t527 = extract<63:56>(v7458)
  t528 = extract<55:48>(v7458)
  t529 = extract<47:40>(v7458)
  t530 = extract<39:32>(v7458)
  t531 = extract<31:24>(v7458)
  t532 = extract<23:16>(v7458)
  t533 = extract<15:8>(v7458)
  t534 = (v7233 + extract<31:0>(v7273))
  t535 = -(v7484)
  t536 = (v7493 & 0x3fffffff)
  t537 = ((extract<7:0>(v7343) + (((((~(v7250) & ~(v7254)) == 1) ? 0x1 : 0x0) & ((v7406 == 1) ? 0x1 : 0x0)) | (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0))) - ((((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)) | (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7343)))
  t538 = zext<?>(v7566)
  t539 = extract<31:0>(v7634)
  t540 = (extract<31:0>(v7634) + zext<?>(v7653))
  t541 = (v7659 - (v7643 + zext<?>(v7677)))
  t542 = extract<63:56>(v7778)
  t543 = extract<55:48>(v7778)
  t544 = extract<47:40>(v7778)
  t545 = extract<39:32>(v7778)
  t546 = extract<31:24>(v7778)
  t547 = extract<23:16>(v7778)
  t548 = extract<15:8>(v7778)
  t549 = (v7889 - v3131)
  t550 = (extract<31:0>(v7904) + zext<?>(v7898))
  t551 = extract<63:56>(v7956)
  t552 = extract<55:48>(v7956)
  t553 = extract<47:40>(v7956)
  t554 = extract<39:32>(v7956)
  t555 = extract<31:24>(v7956)
  t556 = extract<23:16>(v7956)
  t557 = extract<15:8>(v7956)
  t558 = extract<63:56>(v8066)
  t559 = extract<55:48>(v8066)
  t560 = extract<47:40>(v8066)
  t561 = extract<39:32>(v8066)
  t562 = extract<31:24>(v8066)
  t563 = extract<23:16>(v8066)
  t564 = extract<15:8>(v8066)
  t565 = extract<63:56>(v8133)
  t566 = extract<55:48>(v8133)
  t567 = extract<47:40>(v8133)
  t568 = extract<39:32>(v8133)
  t569 = extract<31:24>(v8133)
  t570 = extract<23:16>(v8133)
  t571 = extract<15:8>(v8133)
  t572 = extract<63:56>(v8380)
  t573 = extract<55:48>(v8380)
  t574 = extract<47:40>(v8380)
  t575 = extract<39:32>(v8380)
  t576 = extract<31:24>(v8380)
  t577 = extract<23:16>(v8380)
  t578 = extract<15:8>(v8380)
  t579 = extract<63:56>(v8412)
  t580 = extract<55:48>(v8412)
  t581 = extract<47:40>(v8412)
  t582 = extract<39:32>(v8412)
  t583 = extract<31:24>(v8412)
  t584 = extract<23:16>(v8412)
  t585 = extract<15:8>(v8412)
  t586 = extract<63:56>(v8410)
  t587 = extract<55:48>(v8410)
  t588 = extract<47:40>(v8410)
  t589 = extract<39:32>(v8410)
  t590 = extract<31:24>(v8410)
  t591 = extract<23:16>(v8410)
  t592 = extract<15:8>(v8410)
  t593 = extract<7:0>(v8558)
  t594 = (0x2 * extract<7:0>(v8558))
  t595 = (0x3 * extract<7:0>(v8558))
  t596 = (0x4 * extract<7:0>(v8558))
  t597 = (0x5 * extract<7:0>(v8558))
  t598 = (0x6 * extract<7:0>(v8558))
  t599 = (0x7 * extract<7:0>(v8558))
  t600 = (0x8 * extract<7:0>(v8558))
  t601 = (0x9 * extract<7:0>(v8558))
  t602 = (0xa * extract<7:0>(v8558))
  t603 = (0xb * extract<7:0>(v8558))
  t604 = (0xc * extract<7:0>(v8558))
  t605 = (0xd * extract<7:0>(v8558))
  t606 = (0xe * extract<7:0>(v8558))
  t607 = (0xf * extract<7:0>(v8558))
  t608 = (0x10 * extract<7:0>(v8558))
  t609 = (0x11 * extract<7:0>(v8558))
  t610 = (0x12 * extract<7:0>(v8558))
  t611 = (0x13 * extract<7:0>(v8558))
  t612 = (0x14 * extract<7:0>(v8558))
  t613 = (0x15 * extract<7:0>(v8558))
  t614 = (0x16 * extract<7:0>(v8558))
  t615 = (0x17 * extract<7:0>(v8558))
  t616 = (0x18 * extract<7:0>(v8558))
  t617 = (0x19 * extract<7:0>(v8558))
  t618 = (0x1a * extract<7:0>(v8558))
  t619 = (0x1b * extract<7:0>(v8558))
  t620 = (0x1c * extract<7:0>(v8558))
  t621 = (0x1d * extract<7:0>(v8558))
  t622 = (0x1e * extract<7:0>(v8558))
  t623 = (0x1f * extract<7:0>(v8558))
  t624 = (0x20 * extract<7:0>(v8558))
  t625 = (0x21 * extract<7:0>(v8558))
  t626 = (0x22 * extract<7:0>(v8558))
  t627 = (0x23 * extract<7:0>(v8558))
  t628 = (0x24 * extract<7:0>(v8558))
  t629 = (0x25 * extract<7:0>(v8558))
  t630 = (0x26 * extract<7:0>(v8558))
  t631 = (0x27 * extract<7:0>(v8558))
  t632 = (0x28 * extract<7:0>(v8558))
  t633 = (0x29 * extract<7:0>(v8558))
  t634 = (0x2a * extract<7:0>(v8558))
  t635 = (0x2b * extract<7:0>(v8558))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14167aaaa: mov rax, qword ptr [r12]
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

    // 0x140ff5be4: imul rdx, rsi
    rdx = v2921;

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

    // 0x140ff5e21: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3671;

    // 0x140ff5e26: add rcx, rax
    rcx = t41;

    // 0x140ff5e43: mov rax, qword ptr [rbp - 0x20]
    rax = v2818;

    // 0x140ff5e47: sub rax, rcx
    rax = t42;

    // 0x140ff5e4a: add rdx, rax
    rdx = t43;

    // 0x140ff5e4d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3257;

    // 0x140ff5e55: lea rbx, [rdi + 0x40]
    rbx = t44;

    // 0x140ff5e59: and rbx, r10
    rbx = t45;

    // 0x140ff5e63: mov eax, r14d
    rax = t46;

    // 0x140ff5e66: adc eax, 0
    rax = t47;

    // 0x140ff5e69: shl rax, 0x26
    rax = t48;

    // 0x140ff5e6d: sub rbx, rcx
    rbx = t49;

    // 0x140ff5e70: add rbx, rax
    rbx = t50;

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

    // 0x140ff5fb5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2875;

    // 0x140ff5fb9: imul rsi, r12
    rsi = v4197;

    // 0x140ff5fbd: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2820;

    // 0x140ff5fc4: mov rdx, r11
    rdx = v4213;

    // 0x140ff5fe4: add rcx, r10
    rcx = v4257;

    // 0x140ff6025: imul rcx, r12
    rcx = v4324;

    // 0x140ff6029: sub r13, rcx
    r13 = t51;

    // 0x140ff6039: sub r11, r13
    r11 = v4352;

    // 0x140ff603c: add r15, r13
    r15 = v4368;

    // 0x140ff6043: add r15, r11
    r15 = v4388;

    // 0x140ff6085: imul rdi, r12
    rdi = v4451;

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

    // 0x140ff6116: imul rdx, r12
    rdx = v4619;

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
    rdi = t52;

    // 0x140ff617f: imul rdi, rax
    rdi = t53;

    // 0x140ff6183: mov rcx, rdi
    rcx = v4733;

    // 0x140ff6186: shr rcx, 0x3c
    rcx = t54;

    // 0x140ff618a: mov rsi, rdi
    rsi = v4733;

    // 0x140ff618d: shr rsi, 0x20
    rsi = t55;

    // 0x140ff6191: shr rsi, cl
    rsi = t56;

    // 0x140ff6198: add r8, rdx
    r8 = v4718;

    // 0x140ff61a2: xor rsi, rdi
    rsi = t57;

    // 0x140ff61a5: imul rsi, rax
    rsi = t58;

    // 0x140ff61b3: mov rdx, r14
    rdx = v4722;

    // 0x140ff61b6: xor rdx, rax
    rdx = t59;

    // 0x140ff61b9: imul rdx, rax
    rdx = t60;

    // 0x140ff61bd: mov rcx, rdx
    rcx = v4807;

    // 0x140ff61c0: shr rcx, 0x3c
    rcx = t61;

    // 0x140ff61c4: mov r8, rdx
    r8 = v4807;

    // 0x140ff61c7: shr r8, 0x20
    r8 = t62;

    // 0x140ff61cb: shr r8, cl
    r8 = t63;

    // 0x140ff61d8: mov r10, r14
    r10 = v4722;

    // 0x140ff61db: xor r10, rdi
    r10 = t64;

    // 0x140ff61de: imul r10, rdi
    r10 = t65;

    // 0x140ff61e2: mov rcx, r10
    rcx = v4847;

    // 0x140ff61e5: shr rcx, 0x3c
    rcx = t66;

    // 0x140ff61e9: mov r11, r10
    r11 = v4847;

    // 0x140ff61ec: shr r11, 0x20
    r11 = t67;

    // 0x140ff61f0: shr r11, cl
    r11 = t68;

    // 0x140ff61f3: xor r8, rdx
    r8 = t69;

    // 0x140ff61f6: imul r8, rax
    r8 = t70;

    // 0x140ff61fa: xor r11, r10
    r11 = t71;

    // 0x140ff61fd: imul r11, rdi
    r11 = t72;

    // 0x140ff6201: xor r8, rsi
    r8 = t73;

    // 0x140ff6215: add rax, r8
    rax = t74;

    // 0x140ff6218: xor r11, rsi
    r11 = t75;

    // 0x140ff6227: xor rdi, r11
    rdi = t76;

    // 0x140ff622a: setne cl
    rcx = t77;

    // 0x140ff623e: mov r10, r14
    r10 = v4722;

    // 0x140ff6241: xor r10, rdx
    r10 = t78;

    // 0x140ff6244: imul r10, rdx
    r10 = t79;

    // 0x140ff6248: mov rcx, r10
    rcx = v4973;

    // 0x140ff624b: shr rcx, 0x3c
    rcx = t80;

    // 0x140ff624f: mov r11, r10
    r11 = v4973;

    // 0x140ff6252: shr r11, 0x20
    r11 = t81;

    // 0x140ff6256: shr r11, cl
    r11 = t82;

    // 0x140ff6259: xor r11, r10
    r11 = t83;

    // 0x140ff625c: imul r11, rdx
    r11 = t84;

    // 0x140ff6260: xor r11, rsi
    r11 = t85;

    // 0x140ff626f: xor rcx, r11
    rcx = t86;

    // 0x140ff6272: setne dl
    rdx = t87;

    // 0x140ff627e: or rcx, rdi
    rcx = t88;

    // 0x140ff6281: sete dl
    rdx = t89;

    // 0x140ff628e: mov r10, r14
    r10 = v4722;

    // 0x140ff6291: xor r10, rdi
    r10 = t90;

    // 0x140ff6294: imul r10, rdi
    r10 = t91;

    // 0x140ff6298: mov rcx, r10
    rcx = v5076;

    // 0x140ff629b: shr rcx, 0x3c
    rcx = t92;

    // 0x140ff629f: mov r11, r10
    r11 = v5076;

    // 0x140ff62a2: shr r11, 0x20
    r11 = t93;

    // 0x140ff62a6: shr r11, cl
    r11 = t94;

    // 0x140ff62a9: xor r11, r10
    r11 = t95;

    // 0x140ff62ac: imul r11, rdi
    r11 = t96;

    // 0x140ff62b0: xor r11, rsi
    r11 = t97;

    // 0x140ff62c4: setne dil
    rdi = t98;

    // 0x140ff62cf: sete sil
    rsi = t99;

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
    r8 = t100;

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
    rax = t101;

    // 0x140ff63ae: sub rdi, rax
    rdi = t102;

    // 0x140ff63b1: imul rdi, rcx
    rdi = v5420;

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
    rdi = t103;

    // 0x140ff6453: mov rax, rbx
    rax = v5612;

    // 0x140ff6456: sub rax, rdi
    rax = t104;

    // 0x140ff6463: add r9, rax
    r9 = t105;

    // 0x140ff646a: add r9, rdi
    r9 = v5630;

    // 0x140ff6477: mov rdx, r14
    rdx = v4722;

    // 0x140ff647a: xor rdx, rax
    rdx = t106;

    // 0x140ff647d: imul rdx, rax
    rdx = t107;

    // 0x140ff6481: mov rcx, rdx
    rcx = v5681;

    // 0x140ff6484: shr rcx, 0x3c
    rcx = t108;

    // 0x140ff6488: mov rdi, rdx
    rdi = v5681;

    // 0x140ff648b: shr rdi, 0x20
    rdi = t109;

    // 0x140ff648f: shr rdi, cl
    rdi = t110;

    // 0x140ff6492: xor rdi, rdx
    rdi = t111;

    // 0x140ff649f: mov r10, r14
    r10 = v4722;

    // 0x140ff64a2: xor r10, rsi
    r10 = t112;

    // 0x140ff64a5: imul r10, rsi
    r10 = t113;

    // 0x140ff64a9: mov rcx, r10
    rcx = v5728;

    // 0x140ff64ac: shr rcx, 0x3c
    rcx = t114;

    // 0x140ff64b0: mov rdx, r10
    rdx = v5728;

    // 0x140ff64b3: shr rdx, 0x20
    rdx = t115;

    // 0x140ff64b7: shr rdx, cl
    rdx = t116;

    // 0x140ff64ba: imul rdi, rax
    rdi = t117;

    // 0x140ff64be: xor rdx, r10
    rdx = t118;

    // 0x140ff64c1: imul rdx, rsi
    rdx = t119;

    // 0x140ff64c5: xor rdx, rdi
    rdx = t120;

    // 0x140ff64d2: mov rsi, r14
    rsi = v4722;

    // 0x140ff64d5: xor rsi, rax
    rsi = t121;

    // 0x140ff64d8: imul rsi, rax
    rsi = t122;

    // 0x140ff64dc: mov rcx, rsi
    rcx = v5790;

    // 0x140ff64df: shr rcx, 0x3c
    rcx = t123;

    // 0x140ff64e3: mov r10, rsi
    r10 = v5790;

    // 0x140ff64e6: shr r10, 0x20
    r10 = t124;

    // 0x140ff64ea: shr r10, cl
    r10 = t125;

    // 0x140ff64f7: xor rcx, rdx
    rcx = t126;

    // 0x140ff64fa: xor r10, rsi
    r10 = t127;

    // 0x140ff64fd: imul r10, rax
    r10 = t128;

    // 0x140ff6501: xor r10, rdi
    r10 = t129;

    // 0x140ff650e: xor rax, r10
    rax = t130;

    // 0x140ff6511: or rax, rcx
    rax = t131;

    // 0x140ff651e: mov rsi, r14
    rsi = v4722;

    // 0x140ff6521: xor rsi, rdx
    rsi = t132;

    // 0x140ff6524: imul rsi, rdx
    rsi = t133;

    // 0x140ff6528: mov rcx, rsi
    rcx = v5873;

    // 0x140ff652b: shr rcx, 0x3c
    rcx = t134;

    // 0x140ff652f: mov r10, rsi
    r10 = v5873;

    // 0x140ff6532: shr r10, 0x20
    r10 = t135;

    // 0x140ff6536: shr r10, cl
    r10 = t136;

    // 0x140ff6539: xor r10, rsi
    r10 = t137;

    // 0x140ff653c: imul r10, rdx
    r10 = t138;

    // 0x140ff6540: xor r10, rdi
    r10 = t139;

    // 0x140ff654d: xor rcx, r10
    rcx = t140;

    // 0x140ff6550: mov r8, r13
    r8 = v4591;

    // 0x140ff655d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3257;

    // 0x140ff656e: sub rbx, r9
    rbx = t141;

    // 0x140ff657c: or rcx, rax
    rcx = t142;

    // 0x140ff6585: sete r12b
    r12 = t143;

    // 0x140ff6596: xor r14, rdx
    r14 = t144;

    // 0x140ff6599: imul r14, rdx
    r14 = t145;

    // 0x140ff659d: mov rcx, r14
    rcx = v6007;

    // 0x140ff65a0: shr rcx, 0x3c
    rcx = t146;

    // 0x140ff65a4: mov rax, r14
    rax = v6007;

    // 0x140ff65a7: shr rax, 0x20
    rax = t147;

    // 0x140ff65ab: shr rax, cl
    rax = t148;

    // 0x140ff65ae: xor rax, r14
    rax = t149;

    // 0x140ff65b1: imul rax, rdx
    rax = t150;

    // 0x140ff65b5: xor rax, rdi
    rax = t151;

    // 0x140ff65b8: sub rax, r9
    rax = t152;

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
    r13 = t153;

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
    r8 = t154;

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
    r11 = t155;

    // 0x140ff672c: sub r11, rbx
    r11 = v6492;

    // 0x140ff672f: sub r11, r13
    r11 = v6500;

    // 0x140ff6732: sub r11, r8
    r11 = v6508;

    // 0x140ff673f: add rax, r11
    rax = t156;

    // 0x140ff6742: add r14, qword ptr [rbp - 0x98]
    r14 = t157;

    // 0x140ff6749: add r14, r8
    r14 = v6534;

    // 0x140ff6756: add rcx, r14
    rcx = t158;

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
    r14 = t159;

    // 0x140ff6791: add r14, rax
    r14 = v6634;

    // 0x140ff6794: or r12, qword ptr [rbp - 0x30]
    r12 = v5963;

    // 0x140ff67a4: mov rax, qword ptr [rbp - 0x18]
    rax = v5583;

    // 0x140ff67a8: or rax, qword ptr [rbp - 0x20]
    rax = v5400;

    // 0x140ff67b0: sub rdx, r14
    rdx = t160;

    // 0x140ff67b3: imul rdx, rax
    rdx = v6697;

    // 0x140ff67c4: sub rax, r14
    rax = t161;

    // 0x140ff67c7: sub rax, rdx
    rax = t162;

    // 0x140ff67d4: add rsi, rax
    rsi = t163;

    // 0x140ff67e1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3002;

    // 0x140ff67e8: mov rax, rbx
    rax = v6746;

    // 0x140ff67eb: and rax, rdi
    rax = t164;

    // 0x140ff67ee: add rax, rax
    rax = t165;

    // 0x140ff67f1: lea rcx, [rbx + rdi]
    rcx = t166;

    // 0x140ff67f5: mov r10, rcx
    r10 = v6765;

    // 0x140ff67f8: sub rcx, rax
    rcx = t167;

    // 0x140ff67ff: lea rax, [r14 + rdx]
    rax = t168;

    // 0x140ff6803: add rax, rsi
    rax = v6781;

    // 0x140ff6806: mov r9, r15
    r9 = v6467;

    // 0x140ff6809: or r9, qword ptr [rbp - 0x10]
    r9 = v6219;

    // 0x140ff6817: and r10, r11
    r10 = t169;

    // 0x140ff681a: mov r8, rbx
    r8 = v6746;

    // 0x140ff681d: shr r8, 0x26
    r8 = t170;

    // 0x140ff6821: shr rbx, 0x25
    rbx = t171;

    // 0x140ff6825: and ebx, 0x11d7ae4
    rbx = t172;

    // 0x140ff682b: mov r15, rbx
    r15 = v6826;

    // 0x140ff682e: and rcx, r11
    rcx = t173;

    // 0x140ff6836: seta bl
    rbx = t174;

    // 0x140ff6839: or ebx, r15d
    rbx = t175;

    // 0x140ff683f: adc r8d, 0
    r8 = t176;

    // 0x140ff6843: sub r8d, ebx
    r8 = t177;

    // 0x140ff6846: sub rcx, r14
    rcx = t178;

    // 0x140ff6849: add r8d, 0x28ebd72
    r8 = t179;

    // 0x140ff6850: shl r8, 0x26
    r8 = t180;

    // 0x140ff6854: add rcx, r8
    rcx = t181;

    // 0x140ff6857: sub rcx, rdx
    rcx = t182;

    // 0x140ff685a: sub rcx, rsi
    rcx = v6925;

    // 0x140ff6861: add rcx, rax
    rcx = v6783;

    // 0x140ff6871: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3054;

    // 0x140ff6875: sub rax, rdi
    rax = t183;

    // 0x140ff6882: add rdx, rax
    rdx = t184;

    // 0x140ff6890: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2987;

    // 0x140ff6894: sub rsi, rdi
    rsi = t185;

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
    rsi = v7070;

    // 0x140ff68d9: setne bl
    rbx = t186;

    // 0x140ff68dc: or bl, dl
    rbx = t186;

    // 0x140ff68de: and bl, al
    rbx = t187;

    // 0x140ff68e0: mov rdx, r12
    rdx = v6646;

    // 0x140ff68e3: or rdx, r9
    rdx = v6793;

    // 0x140ff68e9: or rdx, rax
    rdx = v7123;

    // 0x140ff68f0: add rdx, rdi
    rdx = v7072;

    // 0x140ff68f3: mov r12, qword ptr [rbp - 0x60]
    r12 = v4292;

    // 0x140ff68fa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3067;

    // 0x140ff68fe: or eax, esi
    rax = t188;

    // 0x140ff6900: lea r8d, [r12 + rsi]
    r8 = t189;

    // 0x140ff6904: mov edi, r8d
    rdi = t189;

    // 0x140ff6914: and edi, eax
    rdi = t190;

    // 0x140ff691f: mov rax, rsi
    rax = v7148;

    // 0x140ff6922: mov r13, rsi
    r13 = v7148;

    // 0x140ff6925: shr rax, 0x1e
    rax = t191;

    // 0x140ff6929: mov r9, r12
    r9 = v7144;

    // 0x140ff692c: mov r14, r12
    r14 = v7144;

    // 0x140ff6939: lea r10d, [r9 + rax]
    r10 = t192;

    // 0x140ff693d: or r9d, eax
    r9 = t193;

    // 0x140ff6944: seta sil
    rsi = t194;

    // 0x140ff694d: seta bl
    rbx = t195;

    // 0x140ff6950: add r10d, esi
    r10 = t196;

    // 0x140ff6953: mov edi, r10d
    rdi = t196;

    // 0x140ff6956: and edi, r11d
    rdi = t197;

    // 0x140ff6959: sub r10d, r9d
    r10 = t198;

    // 0x140ff695c: sub r10d, ebx
    r10 = t199;

    // 0x140ff695f: and r11d, r10d
    r11 = t200;

    // 0x140ff6962: shl r10, 0x1e
    r10 = t201;

    // 0x140ff6966: or r8, r10
    r8 = v7320;

    // 0x140ff696d: mov r10, r13
    r10 = v7201;

    // 0x140ff6970: shr r10, 0x3c
    r10 = t202;

    // 0x140ff6977: or r12b, r10b
    r12 = t203;

    // 0x140ff698f: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4570;

    // 0x140ff6996: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4766;

    // 0x140ff69a2: add eax, esi
    rax = t204;

    // 0x140ff69a9: sete al
    rax = t205;

    // 0x140ff69ac: and sil, al
    rsi = t206;

    // 0x140ff69af: or sil, byte ptr [rbp - 0x48]
    rsi = t207;

    // 0x140ff69b6: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x140ff69bd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6575;

    // 0x140ff69cd: mov rax, qword ptr [rbp - 0x68]
    rax = v7038;

    // 0x140ff69d6: seta al
    rax = t208;

    // 0x140ff69de: add r9d, ebx
    r9 = t209;

    // 0x140ff69e1: neg r9d
    r9 = t210;

    // 0x140ff69eb: sete cl
    rcx = t211;

    // 0x140ff69ee: add r14b, r10b
    r14 = t203;

    // 0x140ff69f1: add r14b, sil
    r14 = t212;

    // 0x140ff69f4: and bl, cl
    rbx = t213;

    // 0x140ff69f6: or bl, al
    rbx = t214;

    // 0x140ff69f8: add bl, byte ptr [rbp - 1]
    rbx = t215;

    // 0x140ff69fb: sub r14b, bl
    r14 = t216;

    // 0x140ff6a08: and r8, rax
    r8 = t217;

    // 0x140ff6a0b: movzx eax, r14b
    rax = t218;

    // 0x140ff6a0f: shl rax, 0x3c
    rax = t219;

    // 0x140ff6a13: or r8, rax
    r8 = t220;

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
    rdx = t221;

    // 0x140ff6a45: shr rdi, 0x25
    rdi = t222;

    // 0x140ff6a4c: or esi, edi
    rsi = t223;

    // 0x140ff6a51: adc r10d, edi
    r10 = t224;

    // 0x140ff6a5a: sbb r10d, esi
    r10 = t225;

    // 0x140ff6a5d: shl r10, 0x25
    r10 = t226;

    // 0x140ff6a61: or r10, rcx
    r10 = v7692;

    // 0x140ff6a64: sub r10, r8
    r10 = t227;

    // 0x140ff6a67: mov r9, qword ptr [rbp - 0x40]
    r9 = v6679;

    // 0x140ff6a6b: imul r10, r9
    r10 = v7706;

    // 0x140ff6a6f: add r10, r8
    r10 = t228;

    // 0x140ff6a72: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3000;

    // 0x140ff6a76: mov rax, rdi
    rax = v7728;

    // 0x140ff6a79: sub rax, r10
    rax = t229;

    // 0x140ff6a7c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6646;

    // 0x140ff6a87: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3015;

    // 0x140ff6a8e: sub rcx, r10
    rcx = t230;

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

    // 0x140ff6ab8: imul rcx, r9
    rcx = v7801;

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

    // 0x140ff6ad7: sub rdx, rcx
    rdx = v7817;

    // 0x140ff6add: add rcx, rax
    rcx = v7825;

    // 0x140ff6ae4: add rcx, rdx
    rcx = v7863;

    // 0x140ff6ae7: mov rdx, rcx
    rdx = v7875;

    // 0x140ff6aea: lea rax, [rdi + 0x90]
    rax = t231;

    // 0x140ff6afb: and rax, rcx
    rax = t232;

    // 0x140ff6b05: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3178;

    // 0x140ff6b0c: adc ecx, 0
    rcx = t233;

    // 0x140ff6b17: shl rcx, 0x26
    rcx = t234;

    // 0x140ff6b1b: or rcx, rax
    rcx = t235;

    // 0x140ff6b1e: mov rax, rcx
    rax = v7933;

    // 0x140ff6b21: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3041;

    // 0x140ff6b28: sub rax, rdx
    rax = t236;

    // 0x140ff6b2f: add rax, rdx
    rax = v7942;

    // 0x140ff6b3a: mov rax, qword ptr [rbp - 0xf8]
    rax = v5036;

    // 0x140ff6b41: or rax, qword ptr [rbp - 0xe0]
    rax = t237;

    // 0x140ff6b48: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4949;

    // 0x140ff6b4f: or rsi, rax
    rsi = t238;

    // 0x140ff6b52: or rsi, r9
    rsi = t239;

    // 0x140ff6b55: mov rax, qword ptr [rbp - 0x148]
    rax = v3080;

    // 0x140ff6b5c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4410;

    // 0x140ff6b63: sub rdx, rax
    rdx = t240;

    // 0x140ff6b66: imul rsi, rdx
    rsi = t241;

    // 0x140ff6b6a: add rsi, rax
    rsi = t242;

    // 0x140ff6b6d: mov rax, rdi
    rax = v7728;

    // 0x140ff6b70: sub rax, rsi
    rax = t243;

    // 0x140ff6b77: sub rcx, rsi
    rcx = t244;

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
    rdx = t245;

    // 0x140ff6baa: add rax, rdx
    rax = t246;

    // 0x140ff6bad: add rcx, qword ptr [rbp - 0x98]
    rcx = t247;

    // 0x140ff6bb4: mov rdx, rcx
    rdx = v8107;

    // 0x140ff6bc1: add rcx, rdx
    rcx = t248;

    // 0x140ff6bc4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5583;

    // 0x140ff6bcc: add rcx, rax
    rcx = v8119;

    // 0x140ff6be1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5207;

    // 0x140ff6be5: imul rax, rcx
    rax = t249;

    // 0x140ff6bf3: imul rdx, rcx
    rdx = t250;

    // 0x140ff6c01: add rcx, rdx
    rcx = t251;

    // 0x140ff6c04: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8168;

    // 0x140ff6c09: sub rdx, rcx
    rdx = t252;

    // 0x140ff6c16: add rsi, rdx
    rsi = t253;

    // 0x140ff6c1d: sub rdx, rsi
    rdx = v8180;

    // 0x140ff6c2a: add rdi, rdx
    rdi = t254;

    // 0x140ff6c31: sub rdx, rdi
    rdx = v8202;

    // 0x140ff6c3e: add r8, rdx
    r8 = t255;

    // 0x140ff6c46: sub rdx, r8
    rdx = v8224;

    // 0x140ff6c53: add r9, rdx
    r9 = t256;

    // 0x140ff6c5b: add rax, qword ptr [rbp - 0x70]
    rax = t257;

    // 0x140ff6c5f: add rax, rcx
    rax = t258;

    // 0x140ff6c62: add rax, rsi
    rax = v8276;

    // 0x140ff6c65: add rax, rdi
    rax = v8284;

    // 0x140ff6c68: add rax, r8
    rax = v8292;

    // 0x140ff6c6b: add rax, r9
    rax = v8300;

    // 0x140ff6c78: add rcx, rax
    rcx = t259;

    // 0x140ff6c7b: add rcx, r11
    rcx = t260;

    // 0x140ff6c85: pop rbp
    rbp = v2057;

    // 0x14042dd40: mov rsp, r12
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
    r10 = t261;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8502;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t262;

    // 0x14014ff96: mov rcx, r10
    rcx = v8502;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t263;

    // 0x14014ff9d: shr rbx, cl
    rbx = t264;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8416;

    // 0x14014ffa3: xor rbx, r10
    rbx = t265;

    // 0x14014ffa6: imul rbx, r8
    rbx = t266;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t267;

    // 0x14014ffad: shl rax, 0x30
    rax = t268;

    // 0x14014ffb1: or rax, r9
    rax = t269;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t270;

    // 0x14014ffc9: neg rcx
    rcx = t271;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t272;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t273;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t274;

    // 0x14014fff8: imul rdx, rbx
    rdx = t275;

    // 0x140150003: sub r9, rdx
    r9 = t276;

    // 0x140150006: mov rdx, rax
    rdx = v8558;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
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

    // 0x14041810e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14167aabb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14167aacc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ff5b53: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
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
    *(uint8_t*)0x7fff001fedf7 = t361;
    *(uint8_t*)0x7fff001fedf6 = t362;
    *(uint8_t*)0x7fff001fedf5 = t363;
    *(uint8_t*)0x7fff001fedf4 = t364;
    *(uint8_t*)0x7fff001fedf3 = t365;
    *(uint8_t*)0x7fff001fedf2 = t366;
    *(uint8_t*)0x7fff001fedf1 = t367;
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
    *(bytes<0>*)<sym> = 0x2ac89ceb7a43bfb;

    // 0x140ff5bb8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2ac89ceb7a43bfc;

    // 0x140ff5bbf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x140ff5bc6: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x140ff5c05: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2952;

    // 0x140ff5c19: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t368;
    *(uint8_t*)0x7fff001fedce = t369;
    *(uint8_t*)0x7fff001fedcd = t370;
    *(uint8_t*)0x7fff001fedcc = t371;
    *(uint8_t*)0x7fff001fedcb = t372;
    *(uint8_t*)0x7fff001fedca = t373;
    *(uint8_t*)0x7fff001fedc9 = t374;
    *(uint64_t*)0x7fff001fedc8 = v2987;

    // 0x140ff5c2a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t375;
    *(uint8_t*)0x7fff001fed0e = t376;
    *(uint8_t*)0x7fff001fed0d = t377;
    *(uint8_t*)0x7fff001fed0c = t378;
    *(uint8_t*)0x7fff001fed0b = t379;
    *(uint8_t*)0x7fff001fed0a = t380;
    *(uint8_t*)0x7fff001fed09 = t381;
    *(uint64_t*)0x7fff001fed08 = v3002;

    // 0x140ff5c39: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t382;
    *(uint8_t*)0x7fff001fecf6 = t383;
    *(uint8_t*)0x7fff001fecf5 = t384;
    *(uint8_t*)0x7fff001fecf4 = t385;
    *(uint8_t*)0x7fff001fecf3 = t386;
    *(uint8_t*)0x7fff001fecf2 = t387;
    *(uint8_t*)0x7fff001fecf1 = t388;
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
    *(uint8_t*)0x7fff001feda7 = t389;
    *(uint8_t*)0x7fff001feda6 = t390;
    *(uint8_t*)0x7fff001feda5 = t391;
    *(uint8_t*)0x7fff001feda4 = t392;
    *(uint8_t*)0x7fff001feda3 = t393;
    *(uint8_t*)0x7fff001feda2 = t394;
    *(uint8_t*)0x7fff001feda1 = t395;
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x140ff5c63: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t396;
    *(uint8_t*)0x7fff001fedee = t397;
    *(uint8_t*)0x7fff001feded = t398;
    *(uint8_t*)0x7fff001fedec = t399;
    *(uint8_t*)0x7fff001fedeb = t400;
    *(uint8_t*)0x7fff001fedea = t401;
    *(uint8_t*)0x7fff001fede9 = t402;
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x140ff5c6f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t403;
    *(uint8_t*)0x7fff001fedb6 = t404;
    *(uint8_t*)0x7fff001fedb5 = t405;
    *(uint8_t*)0x7fff001fedb4 = t406;
    *(uint8_t*)0x7fff001fedb3 = t407;
    *(uint8_t*)0x7fff001fedb2 = t408;
    *(uint8_t*)0x7fff001fedb1 = t409;
    *(uint64_t*)0x7fff001fedb0 = v3067;

    // 0x140ff5c7b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t410;
    *(uint8_t*)0x7fff001fecee = t411;
    *(uint8_t*)0x7fff001feced = t412;
    *(uint8_t*)0x7fff001fecec = t413;
    *(uint8_t*)0x7fff001feceb = t414;
    *(uint8_t*)0x7fff001fecea = t415;
    *(uint8_t*)0x7fff001fece9 = t416;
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
    *(bytes<0>*)<sym> = 0x72852c2c0f361ac8;

    // 0x140ff5cb7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t417;
    *(uint8_t*)0x7fff001fedae = t418;
    *(uint8_t*)0x7fff001fedad = t419;
    *(uint8_t*)0x7fff001fedac = t420;
    *(uint8_t*)0x7fff001fedab = t421;
    *(uint8_t*)0x7fff001fedaa = t422;
    *(uint8_t*)0x7fff001feda9 = t423;
    *(uint64_t*)0x7fff001feda8 = v3131;

    // 0x140ff5ccc: cmp rax, rsi
    *(bytes<0>*)<sym> = t424;

    // 0x140ff5ccf: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x140ff5cd4: adc ecx, 0
    *(bytes<0>*)<sym> = t426;

    // 0x140ff5d04: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe1a1373b273470d8;

    // 0x140ff5d0a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x140ff5d3c: cmp rax, 0x30
    *(bytes<0>*)<sym> = t427;

    // 0x140ff5d40: adc edx, 0
    *(bytes<0>*)<sym> = t428;

    // 0x140ff5d67: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x91;
    *(uint8_t*)0x7fff001fecfe = 0xb1;
    *(uint8_t*)0x7fff001fecfd = 0xdc;
    *(uint8_t*)0x7fff001fecfc = 0xf;
    *(uint8_t*)0x7fff001fecfb = 0x87;
    *(uint8_t*)0x7fff001fecfa = 0xb0;
    *(uint8_t*)0x7fff001fecf9 = 0x18;
    *(uint64_t*)0x7fff001fecf8 = v3371;

    // 0x140ff5d89: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fece7 = t429;
    *(uint8_t*)0x7fff001fece6 = t430;
    *(uint8_t*)0x7fff001fece5 = t431;
    *(uint8_t*)0x7fff001fece4 = t432;
    *(uint8_t*)0x7fff001fece3 = t433;
    *(uint8_t*)0x7fff001fece2 = t434;
    *(uint8_t*)0x7fff001fece1 = t435;
    *(uint64_t*)0x7fff001fece0 = v3424;

    // 0x140ff5d94: cmp rax, 0x38
    *(bytes<0>*)<sym> = t436;

    // 0x140ff5d98: mov ecx, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x140ff5d9b: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t438;
    *(uint8_t*)0x7fff001fed06 = t439;
    *(uint8_t*)0x7fff001fed05 = t440;
    *(uint8_t*)0x7fff001fed04 = t441;
    *(uint8_t*)0x7fff001fed03 = t442;
    *(uint8_t*)0x7fff001fed02 = t443;
    *(uint8_t*)0x7fff001fed01 = t444;
    *(uint64_t*)0x7fff001fed00 = v3178;

    // 0x140ff5da2: adc ecx, 0
    *(bytes<0>*)<sym> = t445;

    // 0x140ff5dc6: lea eax, [rdi + 0x48]
    *(bytes<0>*)<sym> = t446;

    // 0x140ff5dce: and eax, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x140ff5dd9: cmp eax, 0x48
    *(bytes<0>*)<sym> = t448;

    // 0x140ff5ddf: add ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x140ff5dee: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t450;
    *(uint8_t*)0x7fff001fedde = t451;
    *(uint8_t*)0x7fff001feddd = t452;
    *(uint8_t*)0x7fff001feddc = t453;
    *(uint8_t*)0x7fff001feddb = t454;
    *(uint8_t*)0x7fff001fedda = t455;
    *(uint8_t*)0x7fff001fedd9 = t456;
    *(uint64_t*)0x7fff001fedd8 = v3000;

    // 0x140ff5df6: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t457;

    // 0x140ff5e04: movzx ecx, dl
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x140ff5e5c: cmp rbx, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t460;

    // 0x140ff5e63: mov eax, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x140ff5e66: adc eax, 0
    *(bytes<0>*)<sym> = t461;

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
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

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
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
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
    *(uint8_t*)0x7fff001fed2f = t462;
    *(uint8_t*)0x7fff001fed2e = t463;
    *(uint8_t*)0x7fff001fed2d = t464;
    *(uint8_t*)0x7fff001fed2c = t465;
    *(uint8_t*)0x7fff001fed2b = t466;
    *(uint8_t*)0x7fff001fed2a = t467;
    *(uint8_t*)0x7fff001fed29 = t468;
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
    *(bytes<0>*)<sym> = t469;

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
    *(bytes<0>*)<sym> = t470;

    // 0x140ff6302: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t471;
    *(uint8_t*)0x7fff001fee0e = t472;
    *(uint8_t*)0x7fff001fee0d = t473;
    *(uint8_t*)0x7fff001fee0c = t474;
    *(uint8_t*)0x7fff001fee0b = t475;
    *(uint8_t*)0x7fff001fee0a = t476;
    *(uint8_t*)0x7fff001fee09 = t477;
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
    *(uint8_t*)0x7fff001fed97 = 0x4c;
    *(uint8_t*)0x7fff001fed96 = 0xeb;
    *(uint8_t*)0x7fff001fed95 = 0x2c;
    *(uint8_t*)0x7fff001fed94 = 0x71;
    *(uint8_t*)0x7fff001fed93 = 0x9c;
    *(uint8_t*)0x7fff001fed92 = 0x45;
    *(uint8_t*)0x7fff001fed91 = 0x92;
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
    *(uint8_t*)0x7fff001fed87 = t478;
    *(uint8_t*)0x7fff001fed86 = t479;
    *(uint8_t*)0x7fff001fed85 = t480;
    *(uint8_t*)0x7fff001fed84 = t481;
    *(uint8_t*)0x7fff001fed83 = t482;
    *(uint8_t*)0x7fff001fed82 = t483;
    *(uint8_t*)0x7fff001fed81 = t484;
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
    *(bytes<0>*)<sym> = t485;

    // 0x140ff6833: cmp rcx, r10
    *(bytes<0>*)<sym> = t486;

    // 0x140ff6839: or ebx, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x140ff683c: cmp r10, rdi
    *(bytes<0>*)<sym> = t488;

    // 0x140ff683f: adc r8d, 0
    *(bytes<0>*)<sym> = t489;

    // 0x140ff6843: sub r8d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x140ff6849: add r8d, 0x28ebd72
    *(bytes<0>*)<sym> = t491;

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
    *(uint8_t*)0x7fff001fedcf = t492;
    *(uint8_t*)0x7fff001fedce = t493;
    *(uint8_t*)0x7fff001fedcd = t494;
    *(uint8_t*)0x7fff001fedcc = t495;
    *(uint8_t*)0x7fff001fedcb = t496;
    *(uint8_t*)0x7fff001fedca = t497;
    *(uint8_t*)0x7fff001fedc9 = t498;
    *(uint64_t*)0x7fff001fedc8 = v7038;

    // 0x140ff68fe: or eax, esi
    *(bytes<0>*)<sym> = t499;

    // 0x140ff6900: lea r8d, [r12 + rsi]
    *(bytes<0>*)<sym> = t499;

    // 0x140ff6914: and edi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x140ff6939: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t501;

    // 0x140ff693d: or r9d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x140ff6942: cmp ebx, edi
    *(bytes<0>*)<sym> = t502;

    // 0x140ff694a: cmp r8d, edi
    *(bytes<0>*)<sym> = t502;

    // 0x140ff6950: add r10d, esi
    *(bytes<0>*)<sym> = t503;

    // 0x140ff6956: and edi, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x140ff6959: sub r10d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x140ff695c: sub r10d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x140ff695f: and r11d, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x140ff697a: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t508;
    *(uint8_t*)0x7fff001fee2f = t508;

    // 0x140ff697e: cmp r15d, edi
    *(bytes<0>*)<sym> = t509;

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
    *(bytes<0>*)<sym> = t510;

    // 0x140ff69a4: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t511;

    // 0x140ff69b3: cmp r11d, edi
    *(bytes<0>*)<sym> = t512;

    // 0x140ff69c4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t513;
    *(uint8_t*)0x7fff001fee46 = t514;
    *(uint8_t*)0x7fff001fee45 = t515;
    *(uint8_t*)0x7fff001fee44 = t516;
    *(uint8_t*)0x7fff001fee43 = t517;
    *(uint8_t*)0x7fff001fee42 = t518;
    *(uint8_t*)0x7fff001fee41 = t519;
    *(uint64_t*)0x7fff001fee40 = v7434;

    // 0x140ff69c8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
    *(uint64_t*)0x7fff001fee48 = v6945;

    // 0x140ff69d1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
    *(uint64_t*)0x7fff001fee70 = v7458;

    // 0x140ff69d9: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7136;

    // 0x140ff69de: add r9d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x140ff69e1: neg r9d
    *(bytes<0>*)<sym> = t535;

    // 0x140ff69e4: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t536;

    // 0x140ff6a0b: movzx eax, r14b
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x140ff6a4c: or esi, edi
    *(bytes<0>*)<sym> = t539;

    // 0x140ff6a4e: cmp rdx, rax
    *(bytes<0>*)<sym> = v7620;

    // 0x140ff6a51: adc r10d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x140ff6a57: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7620;

    // 0x140ff6a5a: sbb r10d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x140ff6aa2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t542;
    *(uint8_t*)0x7fff001fef2e = t543;
    *(uint8_t*)0x7fff001fef2d = t544;
    *(uint8_t*)0x7fff001fef2c = t545;
    *(uint8_t*)0x7fff001fef2b = t546;
    *(uint8_t*)0x7fff001fef2a = t547;
    *(uint8_t*)0x7fff001fef29 = t548;
    *(uint64_t*)0x7fff001fef28 = v7778;

    // 0x140ff6afe: cmp rax, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t549;

    // 0x140ff6b0c: adc ecx, 0
    *(bytes<0>*)<sym> = t550;

    // 0x140ff6b0f: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x14;
    *(uint8_t*)0x7fff001fef36 = 0xa;
    *(uint8_t*)0x7fff001fef35 = 0x4b;
    *(uint8_t*)0x7fff001fef34 = 0x7;
    *(uint8_t*)0x7fff001fef33 = 0xa9;
    *(uint8_t*)0x7fff001fef32 = 0x82;
    *(uint8_t*)0x7fff001fef31 = 0xc1;
    *(uint64_t*)0x7fff001fef30 = v7883;

    // 0x140ff6b32: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v7956;

    // 0x140ff6b87: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t558;
    *(uint8_t*)0x7fff001fefb6 = t559;
    *(uint8_t*)0x7fff001fefb5 = t560;
    *(uint8_t*)0x7fff001fefb4 = t561;
    *(uint8_t*)0x7fff001fefb3 = t562;
    *(uint8_t*)0x7fff001fefb2 = t563;
    *(uint8_t*)0x7fff001fefb1 = t564;
    *(uint64_t*)0x7fff001fefb0 = v8066;

    // 0x140ff6bcf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t565;
    *(uint8_t*)0x7fff001fefde = t566;
    *(uint8_t*)0x7fff001fefdd = t567;
    *(uint8_t*)0x7fff001fefdc = t568;
    *(uint8_t*)0x7fff001fefdb = t569;
    *(uint8_t*)0x7fff001fefda = t570;
    *(uint8_t*)0x7fff001fefd9 = t571;
    *(uint64_t*)0x7fff001fefd8 = v8133;

    // 0x14042dd43: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14042dd48;

    // 0x14042dd50: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14042dd54;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8372;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v8380;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v8412;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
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
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;
```
