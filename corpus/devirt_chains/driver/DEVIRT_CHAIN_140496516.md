# Devirtualized pseudocode — chain driver_140496516

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496516` |
| seed | `0x4869ae5504de3614` |
| insns_emulated | `3883` |
| expected_insns | `972` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6fa61ba0712221da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 873 |
| raw mem_writes | 7292 |
| stmts after lifting | 2625 |
| constant-only writes before fold | 1249 |
| constant-only writes after fold  | 1249 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 783 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x30d181cca9dd5928
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x6fa61ba0712221dc
```

## CSE common sub-expressions

```
    t1 = (v2883 ^ v2881)
    t2 = (v2885 * v2881)
    t3 = (v2896 >> 0x3c)
    t4 = (v2905 >> 0x20)
    t5 = (v2907 >> (zext<64>(extract<7:0>(v2898)) & 0x3f))
    t6 = (v2914 ^ v2892)
    t7 = (v2930 ^ v2928)
    t8 = (v2932 * v2928)
    t9 = (v2943 >> 0x3c)
   t10 = (v2952 >> 0x20)
   t11 = (v2954 >> (zext<64>(extract<7:0>(v2945)) & 0x3f))
   t12 = (v2921 * v2881)
   t13 = (v2961 ^ v2939)
   t14 = (v2972 * v2928)
   t15 = (v2979 ^ v2968)
   t16 = (v2992 ^ v2990)
   t17 = (v2994 * v2990)
   t18 = (v3005 >> 0x3c)
   t19 = (v3014 >> 0x20)
   t20 = (v3016 >> (zext<64>(extract<7:0>(v3007)) & 0x3f))
   t21 = (v3030 + v2983)
   t22 = (v3023 ^ v3001)
   t23 = (v3051 * v2990)
   t24 = (v3058 ^ v2968)
   t25 = (v3069 ^ v3062)
   t26 = (v3080 ^ v3078)
   t27 = (v3082 * v3078)
   t28 = (v3093 >> 0x3c)
   t29 = (v3102 >> 0x20)
   t30 = (v3104 >> (zext<64>(extract<7:0>(v3095)) & 0x3f))
   t31 = (v3111 ^ v3089)
   t32 = (v3118 * v3078)
   t33 = (v3125 ^ v2968)
   t34 = (v3136 ^ v3129)
   t35 = (v3138 | v3071)
   t36 = concat(0x0, ((v3161 == 1) ? 0x1 : 0x0))
   t37 = (v3167 ^ v3165)
   t38 = (v3169 * v3165)
   t39 = (v3180 >> 0x3c)
   t40 = (v3189 >> 0x20)
   t41 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t42 = (v3198 ^ v3176)
   t43 = (v3205 * v3165)
   t44 = (v3212 ^ v2968)
   t45 = concat(0x0, ((v3238 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3675)
   t47 = (v3676 * v3032)
   t48 = (v3689 ^ v3687)
   t49 = (v3691 * v3687)
   t50 = (v3702 >> 0x3c)
   t51 = (v3711 >> 0x20)
   t52 = (v3713 >> (zext<64>(extract<7:0>(v3704)) & 0x3f))
   t53 = (v3729 ^ v3727)
   t54 = (v3731 * v3727)
   t55 = (v3742 >> 0x3c)
   t56 = (v3751 >> 0x20)
   t57 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t58 = (v3720 ^ v3698)
   t59 = (v3767 * v3687)
   t60 = (v3760 ^ v3738)
   t61 = (v3778 * v3727)
   t62 = (v3774 ^ v3785)
   t63 = (v3796 ^ v3789)
   t64 = (v3807 ^ v3805)
   t65 = (v3809 * v3805)
   t66 = (v3820 >> 0x3c)
   t67 = (v3829 >> 0x20)
   t68 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
   t69 = (v3838 ^ v3816)
   t70 = (v3845 * v3805)
   t71 = (v3852 ^ v3785)
   t72 = (v3863 ^ v3856)
   t73 = (v3872 + v3683)
   t74 = (v3913 - v3683)
   t75 = (v3915 + 0x58b5)
   t76 = (v3865 | v3798)
   t77 = concat(extract<63:8>(v3798), ((v3940 == 1) ? 0x1 : 0x0))
   t78 = (v2968 ^ v3785)
   t79 = concat(0x0, ((v3973 == 1) ? 0x1 : 0x0))
   t80 = (v3979 ^ v3977)
   t81 = (v3981 * v3977)
   t82 = (v3992 >> 0x3c)
   t83 = (v4001 >> 0x20)
   t84 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
   t85 = (v4010 ^ v3988)
   t86 = (v4026 * v3977)
   t87 = (v4033 ^ v3785)
   t88 = (v4037 - v3683)
   t89 = (v4062 + v4054)
   t90 = (v4080 + v4072)
   t91 = (v4152 - v4132)
   t92 = (v4178 + v4132)
   t93 = (v4192 & v4190)
   t94 = (v4194 + v4194)
   t95 = (v4190 + v2807)
   t96 = (v4209 - v4201)
   t97 = (v4229 & v4227)
   t98 = (v4217 & v4227)
   t99 = (v4245 >> 0x28)
  t100 = (v4254 >> 0x27)
  t101 = zext<?>(v4263)
  t102 = (v4219 & v4227)
  t103 = concat(0x0, (((~(v4287) & ~(v4291)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4295)
  t105 = zext<?>(v4337)
  t106 = zext<?>(v4346)
  t107 = zext<?>(v4355)
  t108 = (v4356 << 0x28)
  t109 = (v4364 | v4271)
  t110 = (v4378 - v4371)
  t111 = (v4388 + v4371)
  t112 = (v4411 - v4150)
  t113 = (v4421 + v4150)
  t114 = (v4549 - v4542)
  t115 = (v4559 + v4542)
  t116 = (v2807 - v4584)
  t117 = (v4625 + v4584)
  t118 = (v4044 - v4700)
  t119 = (v4710 + v4702)
  t120 = (v4720 + v4700)
  t121 = (v4730 + v4722)
  t122 = (v4811 + v4094)
  t123 = zext<?>(v4874)
  t124 = zext<?>(v4989)
  t125 = zext<?>(v5066)
  t126 = zext<?>(v5181)
  t127 = zext<?>(v5410)
  t128 = zext<?>(v5449)
  t129 = zext<?>(v5488)
  t130 = zext<?>(v5565)
  t131 = zext<?>(v5680)
  t132 = zext<?>(v5757)
  t133 = (v5893 + v5891)
  t134 = (v5914 + v5891)
  t135 = (v5895 + 0x140003dc3)
  t136 = (v5943 + v5935)
  t137 = concat(0x0, (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0))
  t138 = (v6039 ^ v5994)
  t139 = (v6041 + v6031)
  t140 = (v6056 + v6048)
  t141 = (v6068 ^ v6066)
  t142 = (v6070 * v6066)
  t143 = (v6081 >> 0x3c)
  t144 = (v6090 >> 0x20)
  t145 = (v6092 >> (zext<64>(extract<7:0>(v6083)) & 0x3f))
  t146 = (v6099 ^ v6077)
  t147 = (v6115 ^ v6113)
  t148 = (v6117 * v6113)
  t149 = (v6128 >> 0x3c)
  t150 = (v6137 >> 0x20)
  t151 = (v6139 >> (zext<64>(extract<7:0>(v6130)) & 0x3f))
  t152 = (v6106 * v6066)
  t153 = (v6146 ^ v6124)
  t154 = (v6157 * v6113)
  t155 = (v6164 ^ v6153)
  t156 = (v6177 ^ v6175)
  t157 = (v6179 * v6175)
  t158 = (v6190 >> 0x3c)
  t159 = (v6199 >> 0x20)
  t160 = (v6201 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t161 = (v6215 + v6168)
  t162 = (v6208 ^ v6186)
  t163 = (v6236 * v6175)
  t164 = (v6243 ^ v6153)
  t165 = (v6254 ^ v6247)
  t166 = (v6265 ^ v6263)
  t167 = (v6267 * v6263)
  t168 = (v6278 >> 0x3c)
  t169 = (v6287 >> 0x20)
  t170 = (v6289 >> (zext<64>(extract<7:0>(v6280)) & 0x3f))
  t171 = (v6296 ^ v6274)
  t172 = (v6303 * v6263)
  t173 = (v6310 ^ v6153)
  t174 = (v6321 ^ v6314)
  t175 = (v6058 * v6027)
  t176 = (v6323 | v6256)
  t177 = concat(0x0, ((v6346 == 1) ? 0x1 : 0x0))
  t178 = (v6352 ^ v6350)
  t179 = (v6354 * v6350)
  t180 = (v6365 >> 0x3c)
  t181 = (v6374 >> 0x20)
  t182 = (v6376 >> (zext<64>(extract<7:0>(v6367)) & 0x3f))
  t183 = (v6383 ^ v6361)
  t184 = (v6390 * v6350)
  t185 = (v6397 ^ v6153)
  t186 = concat(0x0, ((v6423 == 1) ? 0x1 : 0x0))
  t187 = (v6533 ^ v5994)
  t188 = (v6535 + v6031)
  t189 = (v6550 + v6542)
  t190 = (v6552 * v6027)
  t191 = (v6575 ^ v5994)
  t192 = (v6584 + v6577)
  t193 = (v6594 ^ v5994)
  t194 = (v6605 + v6596)
  t195 = (v6586 + v6031)
  t196 = (v6615 * v6027)
  t197 = (v6653 ^ v5994)
  t198 = (v6655 + v6645)
  t199 = (v6670 + v6662)
  t200 = (v6586 + v5977)
  t201 = (v6672 * v6027)
  t202 = (v6703 ^ v5994)
  t203 = (v6705 + v6645)
  t204 = (v6720 + v6712)
  t205 = (v6730 ^ v5994)
  t206 = (v6732 + v6645)
  t207 = (v6747 + v6739)
  t208 = (v6757 ^ v5994)
  t209 = (v6759 + v6031)
  t210 = (v6774 + v6766)
  t211 = (v6784 ^ v5994)
  t212 = (v6795 + v6786)
  t213 = (v6722 * v6027)
  t214 = (v6749 * v6027)
  t215 = (v6776 * v6027)
  t216 = zext<?>(v6860)
  t217 = (v6861 * v6217)
  t218 = (v6874 ^ v6872)
  t219 = (v6876 * v6872)
  t220 = (v6887 >> 0x3c)
  t221 = (v6896 >> 0x20)
  t222 = (v6898 >> (zext<64>(extract<7:0>(v6889)) & 0x3f))
  t223 = (v6914 ^ v6912)
  t224 = (v6916 * v6912)
  t225 = (v6927 >> 0x3c)
  t226 = (v6936 >> 0x20)
  t227 = (v6938 >> (zext<64>(extract<7:0>(v6929)) & 0x3f))
  t228 = (v6905 ^ v6883)
  t229 = (v6952 * v6872)
  t230 = (v6945 ^ v6923)
  t231 = (v6963 * v6912)
  t232 = (v6959 ^ v6970)
  t233 = (v6981 ^ v6974)
  t234 = (v6992 ^ v6990)
  t235 = (v6994 * v6990)
  t236 = (v7005 >> 0x3c)
  t237 = (v7014 >> 0x20)
  t238 = (v7016 >> (zext<64>(extract<7:0>(v7007)) & 0x3f))
  t239 = (v7023 ^ v7001)
  t240 = (v7030 * v6990)
  t241 = (v7037 ^ v6970)
  t242 = (v7048 ^ v7041)
  t243 = (v7057 + v6868)
  t244 = zext<?>(v7078)
  t245 = zext<?>(v7081)
  t246 = (v7100 - v6868)
  t247 = (v7102 + 0x58b5)
  t248 = (v7110 * v7082)
  t249 = (v7050 | v6983)
  t250 = concat(extract<63:8>(v6983), ((v7127 == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, ((((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0) & ((v7127 == 1) ? 0x1 : 0x0)))
  t252 = (v6153 ^ v6970)
  t253 = concat(0x0, ((v7160 == 1) ? 0x1 : 0x0))
  t254 = (v7166 ^ v7164)
  t255 = (v7168 * v7164)
  t256 = (v7179 >> 0x3c)
  t257 = (v7188 >> 0x20)
  t258 = (v7190 >> (zext<64>(extract<7:0>(v7181)) & 0x3f))
  t259 = zext<?>(v7205)
  t260 = zext<?>(v7208)
  t261 = (v7197 ^ v7175)
  t262 = (v7216 * v7164)
  t263 = (v7223 ^ v6970)
  t264 = (v7227 - v6868)
  t265 = (v7242 - v7118)
  t266 = (v7252 + v7244)
  t267 = (v7118 + v7059)
  t268 = (v7270 + v7262)
  t269 = (v7254 * v7209)
  t270 = (v7272 + v7280)
  t271 = zext<?>(v7303)
  t272 = concat(extract<63:8>(v7304), (extract<7:0>(v6603) ^ 0x40))
  t273 = concat(extract<63:8>(v7304), ((extract<7:0>(v6603) ^ 0x40) + 0x43))
  t274 = zext<?>(v7330)
  t275 = concat(extract<63:8>(v7331), ~(extract<7:0>(v6603)))
  t276 = concat(extract<63:8>(v7331), (~(extract<7:0>(v6603)) | ((v6000 == 1) ? 0x1 : 0x0)))
  t277 = zext<?>(v7355)
  t278 = zext<?>(v7358)
  t279 = (v7359 | v7209)
  t280 = (v7346 * v7366)
  t281 = (v7387 & v7385)
  t282 = (v7389 + v7389)
  t283 = (v7385 + v5992)
  t284 = (v7404 - v7396)
  t285 = (v7424 & v7422)
  t286 = (v7412 & v7422)
  t287 = (v7440 >> 0x28)
  t288 = (v7449 >> 0x27)
  t289 = zext<?>(v7458)
  t290 = (v7414 & v7422)
  t291 = concat(0x0, (((~(v7482) & ~(v7486)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v7490)
  t293 = zext<?>(v7532)
  t294 = zext<?>(v7541)
  t295 = zext<?>(v7550)
  t296 = (v7551 << 0x28)
  t297 = (v7559 | v7466)
  t298 = (v7573 - v7566)
  t299 = (v7575 * v7366)
  t300 = (v7583 + v7566)
  t301 = (v7606 - v7342)
  t302 = (v7608 * v7366)
  t303 = (v7616 + v7342)
  t304 = (v7746 * v7366)
  t305 = (v7812 * v7366)
  t306 = (v7843 ^ v6603)
  t307 = (v7852 - v7845)
  t308 = (v7862 + v7845)
  t309 = (v7854 * v7209)
  t310 = (v7864 + v7872)
  t311 = (v7234 - v7895)
  t312 = (v7905 + v7897)
  t313 = (v7915 + v7895)
  t314 = (v7925 + v7917)
  t315 = (v7907 * v7209)
  t316 = (v7927 + v7935)
  t317 = (v7958 * v7960)
  t318 = (v7960 * v7966)
  t319 = (v7974 + v7972)
  t320 = (v7976 * v7209)
  t321 = (v7962 + v7895)
  t322 = (v7988 + v7984)
  t323 = (v8004 + v7996)
  t324 = (v8006 + v7284)
  t325 = (v8190 * v8188)
  t326 = (v8196 >> 0x20)
  t327 = (v8205 >> 0x3c)
  t328 = (v8198 >> (zext<64>(extract<7:0>(v8207)) & 0x3f))
  t329 = (v8214 ^ v8192)
  t330 = (v8223 * v8188)
  t331 = (v8230 ^ v8184)
  t332 = (v8186 << 0x30)
  t333 = (v8241 | v8080)
  t334 = (v8255 * v8234)
  t335 = -(v8257)
  t336 = (v8273 * v8234)
  t337 = (v8279 ^ v8184)
  t338 = (v8281 ^ v8275)
  t339 = (v8295 * v8234)
  t340 = (v8301 - v8297)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2050)
  t349 = extract<55:48>(v2050)
  t350 = extract<47:40>(v2050)
  t351 = extract<39:32>(v2050)
  t352 = extract<31:24>(v2050)
  t353 = extract<23:16>(v2050)
  t354 = extract<15:8>(v2050)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2058)
  t363 = extract<55:48>(v2058)
  t364 = extract<47:40>(v2058)
  t365 = extract<39:32>(v2058)
  t366 = extract<31:24>(v2058)
  t367 = extract<23:16>(v2058)
  t368 = extract<15:8>(v2058)
  t369 = extract<63:56>(v2056)
  t370 = extract<55:48>(v2056)
  t371 = extract<47:40>(v2056)
  t372 = extract<39:32>(v2056)
  t373 = extract<31:24>(v2056)
  t374 = extract<23:16>(v2056)
  t375 = extract<15:8>(v2056)
  t376 = extract<63:56>(v2051)
  t377 = extract<55:48>(v2051)
  t378 = extract<47:40>(v2051)
  t379 = extract<39:32>(v2051)
  t380 = extract<31:24>(v2051)
  t381 = extract<23:16>(v2051)
  t382 = extract<15:8>(v2051)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2055)
  t391 = extract<55:48>(v2055)
  t392 = extract<47:40>(v2055)
  t393 = extract<39:32>(v2055)
  t394 = extract<31:24>(v2055)
  t395 = extract<23:16>(v2055)
  t396 = extract<15:8>(v2055)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v2403)
  t405 = extract<55:48>(v2403)
  t406 = extract<47:40>(v2403)
  t407 = extract<39:32>(v2403)
  t408 = extract<31:24>(v2403)
  t409 = extract<23:16>(v2403)
  t410 = extract<15:8>(v2403)
  t411 = extract<63:56>(v2059)
  t412 = extract<55:48>(v2059)
  t413 = extract<47:40>(v2059)
  t414 = extract<39:32>(v2059)
  t415 = extract<31:24>(v2059)
  t416 = extract<23:16>(v2059)
  t417 = extract<15:8>(v2059)
  t418 = extract<63:56>(v2049)
  t419 = extract<55:48>(v2049)
  t420 = extract<47:40>(v2049)
  t421 = extract<39:32>(v2049)
  t422 = extract<31:24>(v2049)
  t423 = extract<23:16>(v2049)
  t424 = extract<15:8>(v2049)
  t425 = extract<63:56>(v3032)
  t426 = extract<55:48>(v3032)
  t427 = extract<47:40>(v3032)
  t428 = extract<39:32>(v3032)
  t429 = extract<31:24>(v3032)
  t430 = extract<23:16>(v3032)
  t431 = extract<15:8>(v3032)
  t432 = (v3216 - v3223)
  t433 = extract<63:56>(v3240)
  t434 = extract<55:48>(v3240)
  t435 = extract<47:40>(v3240)
  t436 = extract<39:32>(v3240)
  t437 = extract<31:24>(v3240)
  t438 = extract<23:16>(v3240)
  t439 = extract<15:8>(v3240)
  t440 = extract<63:56>(v3253)
  t441 = extract<55:48>(v3253)
  t442 = extract<47:40>(v3253)
  t443 = extract<39:32>(v3253)
  t444 = extract<31:24>(v3253)
  t445 = extract<23:16>(v3253)
  t446 = extract<15:8>(v3253)
  t447 = extract<63:56>(v3266)
  t448 = extract<55:48>(v3266)
  t449 = extract<47:40>(v3266)
  t450 = extract<39:32>(v3266)
  t451 = extract<31:24>(v3266)
  t452 = extract<23:16>(v3266)
  t453 = extract<15:8>(v3266)
  t454 = extract<63:56>(v3281)
  t455 = extract<55:48>(v3281)
  t456 = extract<47:40>(v3281)
  t457 = extract<39:32>(v3281)
  t458 = extract<31:24>(v3281)
  t459 = extract<23:16>(v3281)
  t460 = extract<15:8>(v3281)
  t461 = extract<63:56>(v3307)
  t462 = extract<55:48>(v3307)
  t463 = extract<47:40>(v3307)
  t464 = extract<39:32>(v3307)
  t465 = extract<31:24>(v3307)
  t466 = extract<23:16>(v3307)
  t467 = extract<15:8>(v3307)
  t468 = (extract<31:0>(v3346) & extract<31:0>(v3163))
  t469 = extract<63:56>(v3874)
  t470 = extract<55:48>(v3874)
  t471 = extract<47:40>(v3874)
  t472 = extract<39:32>(v3874)
  t473 = extract<31:24>(v3874)
  t474 = extract<23:16>(v3874)
  t475 = extract<15:8>(v3874)
  t476 = (v3951 - v3958)
  t477 = (extract<31:0>(v4256) & 0x16d27c)
  t478 = (v4271 - v4238)
  t479 = (extract<31:0>(v4293) | v4263)
  t480 = (v4238 - v4231)
  t481 = extract<63:56>(v4094)
  t482 = extract<55:48>(v4094)
  t483 = extract<47:40>(v4094)
  t484 = extract<39:32>(v4094)
  t485 = extract<31:24>(v4094)
  t486 = extract<23:16>(v4094)
  t487 = extract<15:8>(v4094)
  t488 = extract<63:56>(v4182)
  t489 = extract<55:48>(v4182)
  t490 = extract<47:40>(v4182)
  t491 = extract<39:32>(v4182)
  t492 = extract<31:24>(v4182)
  t493 = extract<23:16>(v4182)
  t494 = extract<15:8>(v4182)
  t495 = (extract<31:0>(v4247) + zext<?>(v4305))
  t496 = (v4337 - v4295)
  t497 = (v4346 + 0xff8b693e)
  t498 = extract<63:56>(v4392)
  t499 = extract<55:48>(v4392)
  t500 = extract<47:40>(v4392)
  t501 = extract<39:32>(v4392)
  t502 = extract<31:24>(v4392)
  t503 = extract<23:16>(v4392)
  t504 = extract<15:8>(v4392)
  t505 = extract<63:56>(v4425)
  t506 = extract<55:48>(v4425)
  t507 = extract<47:40>(v4425)
  t508 = extract<39:32>(v4425)
  t509 = extract<31:24>(v4425)
  t510 = extract<23:16>(v4425)
  t511 = extract<15:8>(v4425)
  t512 = extract<63:56>(v4563)
  t513 = extract<55:48>(v4563)
  t514 = extract<47:40>(v4563)
  t515 = extract<39:32>(v4563)
  t516 = extract<31:24>(v4563)
  t517 = extract<23:16>(v4563)
  t518 = extract<15:8>(v4563)
  t519 = extract<63:56>(v4629)
  t520 = extract<55:48>(v4629)
  t521 = extract<47:40>(v4629)
  t522 = extract<39:32>(v4629)
  t523 = extract<31:24>(v4629)
  t524 = extract<23:16>(v4629)
  t525 = extract<15:8>(v4629)
  t526 = extract<63:56>(v4744)
  t527 = extract<55:48>(v4744)
  t528 = extract<47:40>(v4744)
  t529 = extract<39:32>(v4744)
  t530 = extract<31:24>(v4744)
  t531 = extract<23:16>(v4744)
  t532 = extract<15:8>(v4744)
  t533 = concat(v4325, v4326, v4327, v4328, v4329, v4330, v4331, v4332, v4314, v4315, v4316, v4317, v4318, v4319, v4320, v4321)
  t534 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v4401, v4402, v4403, v4404, v4405, v4406, v4407, v4408)
  t535 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t536 = concat(v4434, v4435, v4436, v4437, v4438, v4439, v4440, v4441, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t537 = concat(v4572, v4573, v4574, v4575, v4576, v4577, v4578, v4579, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t538 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v4607, v4608, v4609, v4610, v4611, v4612, v4613, v4614)
  t539 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t540 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t541 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t542 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v4638, v4639, v4640, v4641, v4642, v4643, v4644, v4645)
  t543 = extract<63:56>(v5895)
  t544 = extract<55:48>(v5895)
  t545 = extract<47:40>(v5895)
  t546 = extract<39:32>(v5895)
  t547 = extract<31:24>(v5895)
  t548 = extract<23:16>(v5895)
  t549 = extract<15:8>(v5895)
  t550 = extract<63:56>(v5916)
  t551 = extract<55:48>(v5916)
  t552 = extract<47:40>(v5916)
  t553 = extract<39:32>(v5916)
  t554 = extract<31:24>(v5916)
  t555 = extract<23:16>(v5916)
  t556 = extract<15:8>(v5916)
  t557 = extract<63:56>(v4837)
  t558 = extract<55:48>(v4837)
  t559 = extract<47:40>(v4837)
  t560 = extract<39:32>(v4837)
  t561 = extract<31:24>(v4837)
  t562 = extract<23:16>(v4837)
  t563 = extract<15:8>(v4837)
  t564 = (v5994 - v5996)
  t565 = ((v6000 == 1) ? 0x1 : 0x0)
  t566 = (v5994 - v6010)
  t567 = extract<63:56>(v6217)
  t568 = extract<55:48>(v6217)
  t569 = extract<47:40>(v6217)
  t570 = extract<39:32>(v6217)
  t571 = extract<31:24>(v6217)
  t572 = extract<23:16>(v6217)
  t573 = extract<15:8>(v6217)
  t574 = (v6401 - v6408)
  t575 = extract<63:56>(v6425)
  t576 = extract<55:48>(v6425)
  t577 = extract<47:40>(v6425)
  t578 = extract<39:32>(v6425)
  t579 = extract<31:24>(v6425)
  t580 = extract<23:16>(v6425)
  t581 = extract<15:8>(v6425)
  t582 = extract<63:56>(v6438)
  t583 = extract<55:48>(v6438)
  t584 = extract<47:40>(v6438)
  t585 = extract<39:32>(v6438)
  t586 = extract<31:24>(v6438)
  t587 = extract<23:16>(v6438)
  t588 = extract<15:8>(v6438)
  t589 = extract<63:56>(v6451)
  t590 = extract<55:48>(v6451)
  t591 = extract<47:40>(v6451)
  t592 = extract<39:32>(v6451)
  t593 = extract<31:24>(v6451)
  t594 = extract<23:16>(v6451)
  t595 = extract<15:8>(v6451)
  t596 = extract<63:56>(v6466)
  t597 = extract<55:48>(v6466)
  t598 = extract<47:40>(v6466)
  t599 = extract<39:32>(v6466)
  t600 = extract<31:24>(v6466)
  t601 = extract<23:16>(v6466)
  t602 = extract<15:8>(v6466)
  t603 = extract<63:56>(v6505)
  t604 = extract<55:48>(v6505)
  t605 = extract<47:40>(v6505)
  t606 = extract<39:32>(v6505)
  t607 = extract<31:24>(v6505)
  t608 = extract<23:16>(v6505)
  t609 = extract<15:8>(v6505)
  t610 = extract<63:56>(v6492)
  t611 = extract<55:48>(v6492)
  t612 = extract<47:40>(v6492)
  t613 = extract<39:32>(v6492)
  t614 = extract<31:24>(v6492)
  t615 = extract<23:16>(v6492)
  t616 = extract<15:8>(v6492)
  t617 = extract<63:56>(v6607)
  t618 = extract<55:48>(v6607)
  t619 = extract<47:40>(v6607)
  t620 = extract<39:32>(v6607)
  t621 = extract<31:24>(v6607)
  t622 = extract<23:16>(v6607)
  t623 = extract<15:8>(v6607)
  t624 = extract<63:56>(v6680)
  t625 = extract<55:48>(v6680)
  t626 = extract<47:40>(v6680)
  t627 = extract<39:32>(v6680)
  t628 = extract<31:24>(v6680)
  t629 = extract<23:16>(v6680)
  t630 = extract<15:8>(v6680)
  t631 = extract<63:56>(v6803)
  t632 = extract<55:48>(v6803)
  t633 = extract<47:40>(v6803)
  t634 = extract<39:32>(v6803)
  t635 = extract<31:24>(v6803)
  t636 = extract<23:16>(v6803)
  t637 = extract<15:8>(v6803)
  t638 = (extract<31:0>(v6531) & extract<31:0>(v6348))
  t639 = extract<63:56>(v7059)
  t640 = extract<55:48>(v7059)
  t641 = extract<47:40>(v7059)
  t642 = extract<39:32>(v7059)
  t643 = extract<31:24>(v7059)
  t644 = extract<23:16>(v7059)
  t645 = extract<15:8>(v7059)
  t646 = extract<31:0>(v6603)
  t647 = (v7078 & extract<31:0>(v6027))
  t648 = extract<63:56>(v7082)
  t649 = extract<55:48>(v7082)
  t650 = extract<47:40>(v7082)
  t651 = extract<39:32>(v7082)
  t652 = extract<31:24>(v7081)
  t653 = extract<23:16>(v7081)
  t654 = extract<15:8>(v7081)
  t655 = (v7138 - v7145)
  t656 = ((((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0) & ((v7127 == 1) ? 0x1 : 0x0))
  t657 = zext<?>(v7204)
  t658 = (extract<31:0>(v7162) & v7205)
  t659 = extract<63:56>(v6603)
  t660 = extract<55:48>(v6603)
  t661 = extract<47:40>(v6603)
  t662 = extract<39:32>(v6603)
  t663 = extract<31:24>(v6603)
  t664 = extract<23:16>(v6603)
  t665 = extract<15:8>(v6603)
  t666 = (~(extract<7:0>(v6603)) | ((v6000 == 1) ? 0x1 : 0x0))
  t667 = zext<?>(v7354)
  t668 = (v7355 & 0x1)
  t669 = (extract<31:0>(v7451) & 0x16d27c)
  t670 = (v7466 - v7433)
  t671 = (extract<31:0>(v7488) | v7458)
  t672 = (v7433 - v7426)
  t673 = extract<63:56>(v7284)
  t674 = extract<55:48>(v7284)
  t675 = extract<47:40>(v7284)
  t676 = extract<39:32>(v7284)
  t677 = extract<31:24>(v7284)
  t678 = extract<23:16>(v7284)
  t679 = extract<15:8>(v7284)
  t680 = extract<63:56>(v7377)
  t681 = extract<55:48>(v7377)
  t682 = extract<47:40>(v7377)
  t683 = extract<39:32>(v7377)
  t684 = extract<31:24>(v7377)
  t685 = extract<23:16>(v7377)
  t686 = extract<15:8>(v7377)
  t687 = (extract<31:0>(v7442) + zext<?>(v7500))
  t688 = (v7532 - v7490)
  t689 = (v7541 + 0xff8b693e)
  t690 = extract<63:56>(v7587)
  t691 = extract<55:48>(v7587)
  t692 = extract<47:40>(v7587)
  t693 = extract<39:32>(v7587)
  t694 = extract<31:24>(v7587)
  t695 = extract<23:16>(v7587)
  t696 = extract<15:8>(v7587)
  t697 = extract<63:56>(v7620)
  t698 = extract<55:48>(v7620)
  t699 = extract<47:40>(v7620)
  t700 = extract<39:32>(v7620)
  t701 = extract<31:24>(v7620)
  t702 = extract<23:16>(v7620)
  t703 = extract<15:8>(v7620)
  t704 = extract<63:56>(v7758)
  t705 = extract<55:48>(v7758)
  t706 = extract<47:40>(v7758)
  t707 = extract<39:32>(v7758)
  t708 = extract<31:24>(v7758)
  t709 = extract<23:16>(v7758)
  t710 = extract<15:8>(v7758)
  t711 = extract<63:56>(v7824)
  t712 = extract<55:48>(v7824)
  t713 = extract<47:40>(v7824)
  t714 = extract<39:32>(v7824)
  t715 = extract<31:24>(v7824)
  t716 = extract<23:16>(v7824)
  t717 = extract<15:8>(v7824)
  t718 = extract<63:56>(v7876)
  t719 = extract<55:48>(v7876)
  t720 = extract<47:40>(v7876)
  t721 = extract<39:32>(v7876)
  t722 = extract<31:24>(v7876)
  t723 = extract<23:16>(v7876)
  t724 = extract<15:8>(v7876)
  t725 = extract<63:56>(v7939)
  t726 = extract<55:48>(v7939)
  t727 = extract<47:40>(v7939)
  t728 = extract<39:32>(v7939)
  t729 = extract<31:24>(v7939)
  t730 = extract<23:16>(v7939)
  t731 = extract<15:8>(v7939)
  t732 = extract<63:56>(v8062)
  t733 = extract<55:48>(v8062)
  t734 = extract<47:40>(v8062)
  t735 = extract<39:32>(v8062)
  t736 = extract<31:24>(v8062)
  t737 = extract<23:16>(v8062)
  t738 = extract<15:8>(v8062)
  t739 = extract<63:56>(v8070)
  t740 = extract<55:48>(v8070)
  t741 = extract<47:40>(v8070)
  t742 = extract<39:32>(v8070)
  t743 = extract<31:24>(v8070)
  t744 = extract<23:16>(v8070)
  t745 = extract<15:8>(v8070)
  t746 = extract<63:56>(v8102)
  t747 = extract<55:48>(v8102)
  t748 = extract<47:40>(v8102)
  t749 = extract<39:32>(v8102)
  t750 = extract<31:24>(v8102)
  t751 = extract<23:16>(v8102)
  t752 = extract<15:8>(v8102)
  t753 = extract<63:56>(v8100)
  t754 = extract<55:48>(v8100)
  t755 = extract<47:40>(v8100)
  t756 = extract<39:32>(v8100)
  t757 = extract<31:24>(v8100)
  t758 = extract<23:16>(v8100)
  t759 = extract<15:8>(v8100)
  t760 = extract<7:0>(v8248)
  t761 = (0x2 * extract<7:0>(v8248))
  t762 = (0x3 * extract<7:0>(v8248))
  t763 = (0x4 * extract<7:0>(v8248))
  t764 = (0x5 * extract<7:0>(v8248))
  t765 = (0x6 * extract<7:0>(v8248))
  t766 = (0x7 * extract<7:0>(v8248))
  t767 = (0x8 * extract<7:0>(v8248))
  t768 = (0x9 * extract<7:0>(v8248))
  t769 = (0xa * extract<7:0>(v8248))
  t770 = (0xb * extract<7:0>(v8248))
  t771 = (0xc * extract<7:0>(v8248))
  t772 = (0xd * extract<7:0>(v8248))
  t773 = (0xe * extract<7:0>(v8248))
  t774 = (0xf * extract<7:0>(v8248))
  t775 = (0x10 * extract<7:0>(v8248))
  t776 = (0x11 * extract<7:0>(v8248))
  t777 = (0x12 * extract<7:0>(v8248))
  t778 = (0x13 * extract<7:0>(v8248))
  t779 = (0x14 * extract<7:0>(v8248))
  t780 = (0x15 * extract<7:0>(v8248))
  t781 = (0x16 * extract<7:0>(v8248))
  t782 = (0x17 * extract<7:0>(v8248))
  t783 = (0x18 * extract<7:0>(v8248))
  t784 = (0x19 * extract<7:0>(v8248))
  t785 = (0x1a * extract<7:0>(v8248))
  t786 = (0x1b * extract<7:0>(v8248))
  t787 = (0x1c * extract<7:0>(v8248))
  t788 = (0x1d * extract<7:0>(v8248))
  t789 = (0x1e * extract<7:0>(v8248))
  t790 = (0x1f * extract<7:0>(v8248))
  t791 = (0x20 * extract<7:0>(v8248))
  t792 = (0x21 * extract<7:0>(v8248))
  t793 = (0x22 * extract<7:0>(v8248))
  t794 = (0x23 * extract<7:0>(v8248))
  t795 = (0x24 * extract<7:0>(v8248))
  t796 = (0x25 * extract<7:0>(v8248))
  t797 = (0x26 * extract<7:0>(v8248))
  t798 = (0x27 * extract<7:0>(v8248))
  t799 = (0x28 * extract<7:0>(v8248))
  t800 = (0x29 * extract<7:0>(v8248))
  t801 = (0x2a * extract<7:0>(v8248))
  t802 = (0x2b * extract<7:0>(v8248))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a9f459: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410fe94c: mov rbp, rsp
    rbp = v2770;

    // 0x1410fe953: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1410fe95f: mov r10, r12
    r10 = v2673;

    // 0x1410fe962: mov r12, qword ptr [r12 + 0x170]
    r12 = v2049;

    // 0x1410fe96a: mov r8, qword ptr [r10 + 0x198]
    r8 = v2731;

    // 0x1410fe9c3: mov r11, r12
    r11 = v2807;

    // 0x1410fe9c6: xor r11, rdx
    r11 = t1;

    // 0x1410fe9c9: imul r11, rdx
    r11 = t2;

    // 0x1410fe9cd: mov rcx, r11
    rcx = v2892;

    // 0x1410fe9d0: shr rcx, 0x3c
    rcx = t3;

    // 0x1410fe9d4: mov r13, r11
    r13 = v2892;

    // 0x1410fe9d7: shr r13, 0x20
    r13 = t4;

    // 0x1410fe9db: shr r13, cl
    r13 = t5;

    // 0x1410fe9de: xor r13, r11
    r13 = t6;

    // 0x1410fe9eb: mov r14, r12
    r14 = v2807;

    // 0x1410fe9ee: xor r14, r11
    r14 = t7;

    // 0x1410fe9f1: imul r14, r11
    r14 = t8;

    // 0x1410fe9f5: mov rcx, r14
    rcx = v2939;

    // 0x1410fe9f8: shr rcx, 0x3c
    rcx = t9;

    // 0x1410fe9fc: mov rbx, r14
    rbx = v2939;

    // 0x1410fe9ff: shr rbx, 0x20
    rbx = t10;

    // 0x1410fea03: shr rbx, cl
    rbx = t11;

    // 0x1410fea06: imul r13, rdx
    r13 = t12;

    // 0x1410fea0a: xor rbx, r14
    rbx = t13;

    // 0x1410fea0d: imul rbx, r11
    rbx = t14;

    // 0x1410fea11: xor rbx, r13
    rbx = t15;

    // 0x1410fea1e: mov r14, r12
    r14 = v2807;

    // 0x1410fea21: xor r14, rdx
    r14 = t16;

    // 0x1410fea24: imul r14, rdx
    r14 = t17;

    // 0x1410fea28: mov rcx, r14
    rcx = v3001;

    // 0x1410fea2b: shr rcx, 0x3c
    rcx = t18;

    // 0x1410fea2f: mov r15, r14
    r15 = v3001;

    // 0x1410fea32: shr r15, 0x20
    r15 = t19;

    // 0x1410fea36: shr r15, cl
    r15 = t20;

    // 0x1410fea43: add rcx, rbx
    rcx = t21;

    // 0x1410fea4a: xor r15, r14
    r15 = t22;

    // 0x1410fea4d: imul r15, rdx
    r15 = t23;

    // 0x1410fea51: xor r15, r13
    r15 = t24;

    // 0x1410fea5e: xor rdx, r15
    rdx = t25;

    // 0x1410fea6b: mov r14, r12
    r14 = v2807;

    // 0x1410fea6e: xor r14, rbx
    r14 = t26;

    // 0x1410fea71: imul r14, rbx
    r14 = t27;

    // 0x1410fea75: mov rcx, r14
    rcx = v3089;

    // 0x1410fea78: shr rcx, 0x3c
    rcx = t28;

    // 0x1410fea7c: mov r15, r14
    r15 = v3089;

    // 0x1410fea7f: shr r15, 0x20
    r15 = t29;

    // 0x1410fea83: shr r15, cl
    r15 = t30;

    // 0x1410fea86: xor r15, r14
    r15 = t31;

    // 0x1410fea89: imul r15, rbx
    r15 = t32;

    // 0x1410fea8d: xor r15, r13
    r15 = t33;

    // 0x1410fea9a: xor rcx, r15
    rcx = t34;

    // 0x1410feaa3: or rcx, rdx
    rcx = t35;

    // 0x1410feaa6: sete bl
    rbx = t36;

    // 0x1410feab3: mov r14, r12
    r14 = v2807;

    // 0x1410feab6: xor r14, rdx
    r14 = t37;

    // 0x1410feab9: imul r14, rdx
    r14 = t38;

    // 0x1410feabd: mov rcx, r14
    rcx = v3176;

    // 0x1410feac0: shr rcx, 0x3c
    rcx = t39;

    // 0x1410feac4: mov r15, r14
    r15 = v3176;

    // 0x1410feac7: shr r15, 0x20
    r15 = t40;

    // 0x1410feacb: shr r15, cl
    r15 = t41;

    // 0x1410feace: xor r15, r14
    r15 = t42;

    // 0x1410fead1: imul r15, rdx
    r15 = t43;

    // 0x1410fead5: xor r15, r13
    r15 = t44;

    // 0x1410feae8: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x1410feaf0: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x1410feaf8: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x1410feb03: mov r11, qword ptr [r10 + 0xc0]
    r11 = v2390;

    // 0x1410feb0a: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x1410feb15: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v2406;

    // 0x1410feb20: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x1410feb2b: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x1410feb3a: sete r9b
    r9 = t45;

    // 0x1410feb8a: mov r15, r8
    r15 = v2809;

    // 0x1410febaa: mov rcx, r11
    rcx = v3279;

    // 0x1410fec51: mov rax, qword ptr [rax + r10]
    rax = v3495;

    // 0x1410fec5d: mov rax, qword ptr [rcx + r10]
    rax = v3495;

    // 0x1410fec6d: and r9d, ebx
    r9 = t46;

    // 0x1410fec70: imul r9, qword ptr [rbp - 0x18]
    r9 = t47;

    // 0x1410fec7f: mov r8, r12
    r8 = v2807;

    // 0x1410fec82: xor r8, rax
    r8 = t48;

    // 0x1410fec85: imul r8, rax
    r8 = t49;

    // 0x1410fec89: mov rcx, r8
    rcx = v3698;

    // 0x1410fec8c: shr rcx, 0x3c
    rcx = t50;

    // 0x1410fec90: mov rdi, r8
    rdi = v3698;

    // 0x1410fec93: shr rdi, 0x20
    rdi = t51;

    // 0x1410fec97: shr rdi, cl
    rdi = t52;

    // 0x1410feca4: mov rbx, r12
    rbx = v2807;

    // 0x1410feca7: xor rbx, rdx
    rbx = t53;

    // 0x1410fecaa: imul rbx, rdx
    rbx = t54;

    // 0x1410fecae: mov rcx, rbx
    rcx = v3738;

    // 0x1410fecb1: shr rcx, 0x3c
    rcx = t55;

    // 0x1410fecb5: mov r11, rbx
    r11 = v3738;

    // 0x1410fecb8: shr r11, 0x20
    r11 = t56;

    // 0x1410fecbc: shr r11, cl
    r11 = t57;

    // 0x1410fecbf: xor rdi, r8
    rdi = t58;

    // 0x1410fecc2: imul rdi, rax
    rdi = t59;

    // 0x1410fecc6: xor r11, rbx
    r11 = t60;

    // 0x1410fecc9: imul r11, rdx
    r11 = t61;

    // 0x1410feccd: xor rdi, r11
    rdi = t62;

    // 0x1410fecda: xor rax, rdi
    rax = t63;

    // 0x1410fece7: mov rdi, r12
    rdi = v2807;

    // 0x1410fecea: xor rdi, rdx
    rdi = t64;

    // 0x1410feced: imul rdi, rdx
    rdi = t65;

    // 0x1410fecf1: mov rcx, rdi
    rcx = v3816;

    // 0x1410fecf4: shr rcx, 0x3c
    rcx = t66;

    // 0x1410fecf8: mov r8, rdi
    r8 = v3816;

    // 0x1410fecfb: shr r8, 0x20
    r8 = t67;

    // 0x1410fecff: shr r8, cl
    r8 = t68;

    // 0x1410fed02: xor r8, rdi
    r8 = t69;

    // 0x1410fed05: imul r8, rdx
    r8 = t70;

    // 0x1410fed09: xor r8, r11
    r8 = t71;

    // 0x1410fed16: xor rcx, r8
    rcx = t72;

    // 0x1410fed19: mov r10, qword ptr [rbp - 0x20]
    r10 = v3320;

    // 0x1410fed1d: add r10, r9
    r10 = t73;

    // 0x1410fed37: sub rbx, r9
    rbx = t74;

    // 0x1410fed3a: add rbx, 0x58b5
    rbx = t75;

    // 0x1410fed45: or rcx, rax
    rcx = t76;

    // 0x1410fed48: sete al
    rax = t77;

    // 0x1410fed4e: xor r13, r11
    r13 = t78;

    // 0x1410fed61: sete r8b
    r8 = t79;

    // 0x1410fed6f: mov rdi, r12
    rdi = v2807;

    // 0x1410fed72: xor rdi, rdx
    rdi = t80;

    // 0x1410fed75: imul rdi, rdx
    rdi = t81;

    // 0x1410fed79: mov rcx, rdi
    rcx = v3988;

    // 0x1410fed7c: shr rcx, 0x3c
    rcx = t82;

    // 0x1410fed80: mov r13, rdi
    r13 = v3988;

    // 0x1410fed83: shr r13, 0x20
    r13 = t83;

    // 0x1410fed87: shr r13, cl
    r13 = t84;

    // 0x1410fed91: xor r13, rdi
    r13 = t85;

    // 0x1410fed94: imul r13, rdx
    r13 = t86;

    // 0x1410fed98: xor r13, r11
    r13 = t87;

    // 0x1410fed9b: sub r13, r9
    r13 = t88;

    // 0x1410fed9e: mov rcx, r13
    rcx = v4044;

    // 0x1410feda1: sub rcx, rbx
    rcx = v4052;

    // 0x1410fedae: add rdx, rcx
    rdx = t89;

    // 0x1410fedb1: add rbx, r10
    rbx = v3874;

    // 0x1410fedbe: add r14, rbx
    r14 = t90;

    // 0x1410fedc5: add r14, rdx
    r14 = v4082;

    // 0x1410fedd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3630;

    // 0x1410fede4: mov r15, qword ptr [rbp - 0x30]
    r15 = v3240;

    // 0x1410fede8: mov r11, r15
    r11 = v4150;

    // 0x1410fedeb: sub r11, rdx
    r11 = t91;

    // 0x1410fedf4: or rcx, r8
    rcx = v4164;

    // 0x1410fedf7: imul r11, rcx
    r11 = v4154;

    // 0x1410fedfb: add r11, rdx
    r11 = t92;

    // 0x1410fee08: mov rdx, r12
    rdx = v2807;

    // 0x1410fee0b: and rdx, rbx
    rdx = t93;

    // 0x1410fee0e: add rdx, rdx
    rdx = t94;

    // 0x1410fee11: add rbx, r12
    rbx = t95;

    // 0x1410fee14: mov r9, rbx
    r9 = v4209;

    // 0x1410fee17: sub rbx, rdx
    rbx = t96;

    // 0x1410fee24: mov rsi, r12
    rsi = v2807;

    // 0x1410fee27: and rsi, rdi
    rsi = t97;

    // 0x1410fee2a: and r9, rdi
    r9 = t98;

    // 0x1410fee2d: mov rdx, r12
    rdx = v2807;

    // 0x1410fee30: shr rdx, 0x28
    rdx = t99;

    // 0x1410fee34: mov r10, r12
    r10 = v2807;

    // 0x1410fee37: shr r10, 0x27
    r10 = t100;

    // 0x1410fee3b: and r10d, 0x16d27c
    r10 = t101;

    // 0x1410fee42: and rbx, rdi
    rbx = t102;

    // 0x1410fee4a: seta al
    rax = t103;

    // 0x1410fee4d: or eax, r10d
    rax = t104;

    // 0x1410fee53: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2805;

    // 0x1410fee5e: mov r11, rsi
    r11 = v4311;

    // 0x1410fee61: adc edx, 0
    rdx = t105;

    // 0x1410fee64: sub edx, eax
    rdx = t106;

    // 0x1410fee66: add edx, 0xff8b693e
    rdx = t107;

    // 0x1410fee6c: shl rdx, 0x28
    rdx = t108;

    // 0x1410fee70: or rdx, rbx
    rdx = t109;

    // 0x1410fee73: mov rax, qword ptr [rbp - 0x58]
    rax = v3253;

    // 0x1410fee77: sub rax, rdx
    rax = t110;

    // 0x1410fee7a: imul rax, rcx
    rax = v4380;

    // 0x1410fee7e: add rax, rdx
    rax = t111;

    // 0x1410fee85: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3266;

    // 0x1410fee89: sub rdx, r15
    rdx = t112;

    // 0x1410fee8c: imul rdx, rcx
    rdx = v4413;

    // 0x1410fee90: add rdx, r15
    rdx = t113;

    // 0x1410fee9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v3630;

    // 0x1410fee9e: mov rax, r10
    rax = v4444;

    // 0x1410feeb2: mov rbx, r10
    rbx = v4444;

    // 0x1410feec5: mov rax, rbx
    rax = v4468;

    // 0x1410feedb: mov rax, qword ptr [rbp - 0x60]
    rax = v3281;

    // 0x1410feedf: sub rax, r10
    rax = t114;

    // 0x1410feee2: imul rax, rcx
    rax = v4551;

    // 0x1410feee6: add rax, r10
    rax = t115;

    // 0x1410feef0: mov rax, qword ptr [rbp - 0x68]
    rax = v3294;

    // 0x1410feef4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3647;

    // 0x1410feefb: imul rax, rcx
    rax = v4586;

    // 0x1410fef09: sub r12, rdx
    r12 = t116;

    // 0x1410fef0c: imul r12, rcx
    r12 = v4617;

    // 0x1410fef10: add r12, rdx
    r12 = t117;

    // 0x1410fef46: add rdx, rcx
    rdx = v4669;

    // 0x1410fef50: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3279;

    // 0x1410fef54: sub r13, rdx
    r13 = t118;

    // 0x1410fef61: add rax, r13
    rax = t119;

    // 0x1410fef64: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3874;

    // 0x1410fef68: add rsi, rdx
    rsi = t120;

    // 0x1410fef75: add rcx, rsi
    rcx = t121;

    // 0x1410fef7c: add rcx, rax
    rcx = v4732;

    // 0x1410fef90: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3895;

    // 0x1410fefa6: mov rsi, rcx
    rsi = v4773;

    // 0x1410fefb3: add rcx, rsi
    rcx = v4779;

    // 0x1410fefba: add rax, rdx
    rax = v4700;

    // 0x1410fefbd: add rax, rcx
    rax = v4793;

    // 0x1410fefcd: add rcx, r14
    rcx = t122;

    // 0x1410fefd0: mov r12, r11
    r12 = v4335;

    // 0x1410fefd7: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v4681;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v4744;

    // 0x14038d534: mov rsp, r12
    rsp = v4827;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t123;
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;
    zmm0 = t127;
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;

    // 0x14038d56b: mov r12, rsp
    r12 = v4859;

    // 0x14119b013: mov rax, qword ptr [r12]
    rax = v4094;

    // 0x14119b021: add rcx, rax
    rcx = t133;

    // 0x14119b032: add rdx, rax
    rdx = t134;

    // 0x14119b03d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t135;

    // 0x14119b04f: add rax, rcx
    rax = t136;

    // 0x1410fe94c: mov rbp, rsp
    rbp = v5955;

    // 0x1410fe95f: mov r10, r12
    r10 = v5872;

    // 0x1410fe962: mov r12, qword ptr [r12 + 0x170]
    r12 = v4629;

    // 0x1410fe96a: mov r8, qword ptr [r10 + 0x198]
    r8 = v5916;

    // 0x1410fe991: seta sil
    rsi = t137;

    // 0x1410fe9a6: xor rcx, r8
    rcx = t138;

    // 0x1410fe9a9: add rcx, rdi
    rcx = t139;

    // 0x1410fe9b6: add rax, rcx
    rax = t140;

    // 0x1410fe9c3: mov r11, r12
    r11 = v5992;

    // 0x1410fe9c6: xor r11, rdx
    r11 = t141;

    // 0x1410fe9c9: imul r11, rdx
    r11 = t142;

    // 0x1410fe9cd: mov rcx, r11
    rcx = v6077;

    // 0x1410fe9d0: shr rcx, 0x3c
    rcx = t143;

    // 0x1410fe9d4: mov r13, r11
    r13 = v6077;

    // 0x1410fe9d7: shr r13, 0x20
    r13 = t144;

    // 0x1410fe9db: shr r13, cl
    r13 = t145;

    // 0x1410fe9de: xor r13, r11
    r13 = t146;

    // 0x1410fe9eb: mov r14, r12
    r14 = v5992;

    // 0x1410fe9ee: xor r14, r11
    r14 = t147;

    // 0x1410fe9f1: imul r14, r11
    r14 = t148;

    // 0x1410fe9f5: mov rcx, r14
    rcx = v6124;

    // 0x1410fe9f8: shr rcx, 0x3c
    rcx = t149;

    // 0x1410fe9fc: mov rbx, r14
    rbx = v6124;

    // 0x1410fe9ff: shr rbx, 0x20
    rbx = t150;

    // 0x1410fea03: shr rbx, cl
    rbx = t151;

    // 0x1410fea06: imul r13, rdx
    r13 = t152;

    // 0x1410fea0a: xor rbx, r14
    rbx = t153;

    // 0x1410fea0d: imul rbx, r11
    rbx = t154;

    // 0x1410fea11: xor rbx, r13
    rbx = t155;

    // 0x1410fea1e: mov r14, r12
    r14 = v5992;

    // 0x1410fea21: xor r14, rdx
    r14 = t156;

    // 0x1410fea24: imul r14, rdx
    r14 = t157;

    // 0x1410fea28: mov rcx, r14
    rcx = v6186;

    // 0x1410fea2b: shr rcx, 0x3c
    rcx = t158;

    // 0x1410fea2f: mov r15, r14
    r15 = v6186;

    // 0x1410fea32: shr r15, 0x20
    r15 = t159;

    // 0x1410fea36: shr r15, cl
    r15 = t160;

    // 0x1410fea43: add rcx, rbx
    rcx = t161;

    // 0x1410fea4a: xor r15, r14
    r15 = t162;

    // 0x1410fea4d: imul r15, rdx
    r15 = t163;

    // 0x1410fea51: xor r15, r13
    r15 = t164;

    // 0x1410fea5e: xor rdx, r15
    rdx = t165;

    // 0x1410fea6b: mov r14, r12
    r14 = v5992;

    // 0x1410fea6e: xor r14, rbx
    r14 = t166;

    // 0x1410fea71: imul r14, rbx
    r14 = t167;

    // 0x1410fea75: mov rcx, r14
    rcx = v6274;

    // 0x1410fea78: shr rcx, 0x3c
    rcx = t168;

    // 0x1410fea7c: mov r15, r14
    r15 = v6274;

    // 0x1410fea7f: shr r15, 0x20
    r15 = t169;

    // 0x1410fea83: shr r15, cl
    r15 = t170;

    // 0x1410fea86: xor r15, r14
    r15 = t171;

    // 0x1410fea89: imul r15, rbx
    r15 = t172;

    // 0x1410fea8d: xor r15, r13
    r15 = t173;

    // 0x1410fea9a: xor rcx, r15
    rcx = t174;

    // 0x1410fea9d: imul rax, rsi
    rax = t175;

    // 0x1410feaa3: or rcx, rdx
    rcx = t176;

    // 0x1410feaa6: sete bl
    rbx = t177;

    // 0x1410feab3: mov r14, r12
    r14 = v5992;

    // 0x1410feab6: xor r14, rdx
    r14 = t178;

    // 0x1410feab9: imul r14, rdx
    r14 = t179;

    // 0x1410feabd: mov rcx, r14
    rcx = v6361;

    // 0x1410feac0: shr rcx, 0x3c
    rcx = t180;

    // 0x1410feac4: mov r15, r14
    r15 = v6361;

    // 0x1410feac7: shr r15, 0x20
    r15 = t181;

    // 0x1410feacb: shr r15, cl
    r15 = t182;

    // 0x1410feace: xor r15, r14
    r15 = t183;

    // 0x1410fead1: imul r15, rdx
    r15 = t184;

    // 0x1410fead5: xor r15, r13
    r15 = t185;

    // 0x1410feae8: mov rcx, qword ptr [r10 + 8]
    rcx = v4182;

    // 0x1410feaf0: mov rcx, qword ptr [r10 + 0x30]
    rcx = v4392;

    // 0x1410feaf8: mov rdx, qword ptr [r10 + 0x88]
    rdx = v4425;

    // 0x1410feb0a: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v4563;

    // 0x1410feb20: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x1410feb2b: mov r10, qword ptr [r10]
    r10 = v5895;

    // 0x1410feb3a: sete r9b
    r9 = t186;

    // 0x1410feb48: xor rax, r8
    rax = t187;

    // 0x1410feb4b: add rax, rdi
    rax = t188;

    // 0x1410feb58: add r14, rax
    r14 = t189;

    // 0x1410feb5b: imul r14, rsi
    r14 = t190;

    // 0x1410feb6d: xor rcx, r8
    rcx = t191;

    // 0x1410feb7a: add rdx, rcx
    rdx = t192;

    // 0x1410feb87: xor rcx, r8
    rcx = t193;

    // 0x1410feb8a: mov r15, r8
    r15 = v5994;

    // 0x1410feb97: add r14, rcx
    r14 = t194;

    // 0x1410feb9a: lea rcx, [rdx + rdi]
    rcx = t195;

    // 0x1410feb9e: imul rcx, rsi
    rcx = t196;

    // 0x1410febaa: mov rcx, r11
    rcx = v6464;

    // 0x1410febba: xor r14, r8
    r14 = t197;

    // 0x1410febbd: add r14, rcx
    r14 = t198;

    // 0x1410febca: add rax, r14
    rax = t199;

    // 0x1410febcd: add rdx, qword ptr [rbp - 0x10]
    rdx = t200;

    // 0x1410febd1: imul rax, rsi
    rax = t201;

    // 0x1410febe3: xor rdx, r8
    rdx = t202;

    // 0x1410febe6: add rdx, rcx
    rdx = t203;

    // 0x1410febf3: add rax, rdx
    rax = t204;

    // 0x1410fec00: xor rdx, r8
    rdx = t205;

    // 0x1410fec03: add rdx, rcx
    rdx = t206;

    // 0x1410fec10: add rcx, rdx
    rcx = t207;

    // 0x1410fec1d: xor rdx, r8
    rdx = t208;

    // 0x1410fec20: add rdx, rdi
    rdx = t209;

    // 0x1410fec2d: add rdi, rdx
    rdi = t210;

    // 0x1410fec3a: xor rdx, r8
    rdx = t211;

    // 0x1410fec4a: add r8, rdx
    r8 = t212;

    // 0x1410fec4d: imul rax, rsi
    rax = t213;

    // 0x1410fec59: imul rcx, rsi
    rcx = t214;

    // 0x1410fec65: imul rdi, rsi
    rdi = t215;

    // 0x1410fec6d: and r9d, ebx
    r9 = t216;

    // 0x1410fec70: imul r9, qword ptr [rbp - 0x18]
    r9 = t217;

    // 0x1410fec7f: mov r8, r12
    r8 = v5992;

    // 0x1410fec82: xor r8, rax
    r8 = t218;

    // 0x1410fec85: imul r8, rax
    r8 = t219;

    // 0x1410fec89: mov rcx, r8
    rcx = v6883;

    // 0x1410fec8c: shr rcx, 0x3c
    rcx = t220;

    // 0x1410fec90: mov rdi, r8
    rdi = v6883;

    // 0x1410fec93: shr rdi, 0x20
    rdi = t221;

    // 0x1410fec97: shr rdi, cl
    rdi = t222;

    // 0x1410feca4: mov rbx, r12
    rbx = v5992;

    // 0x1410feca7: xor rbx, rdx
    rbx = t223;

    // 0x1410fecaa: imul rbx, rdx
    rbx = t224;

    // 0x1410fecae: mov rcx, rbx
    rcx = v6923;

    // 0x1410fecb1: shr rcx, 0x3c
    rcx = t225;

    // 0x1410fecb5: mov r11, rbx
    r11 = v6923;

    // 0x1410fecb8: shr r11, 0x20
    r11 = t226;

    // 0x1410fecbc: shr r11, cl
    r11 = t227;

    // 0x1410fecbf: xor rdi, r8
    rdi = t228;

    // 0x1410fecc2: imul rdi, rax
    rdi = t229;

    // 0x1410fecc6: xor r11, rbx
    r11 = t230;

    // 0x1410fecc9: imul r11, rdx
    r11 = t231;

    // 0x1410feccd: xor rdi, r11
    rdi = t232;

    // 0x1410fecda: xor rax, rdi
    rax = t233;

    // 0x1410fece7: mov rdi, r12
    rdi = v5992;

    // 0x1410fecea: xor rdi, rdx
    rdi = t234;

    // 0x1410feced: imul rdi, rdx
    rdi = t235;

    // 0x1410fecf1: mov rcx, rdi
    rcx = v7001;

    // 0x1410fecf4: shr rcx, 0x3c
    rcx = t236;

    // 0x1410fecf8: mov r8, rdi
    r8 = v7001;

    // 0x1410fecfb: shr r8, 0x20
    r8 = t237;

    // 0x1410fecff: shr r8, cl
    r8 = t238;

    // 0x1410fed02: xor r8, rdi
    r8 = t239;

    // 0x1410fed05: imul r8, rdx
    r8 = t240;

    // 0x1410fed09: xor r8, r11
    r8 = t241;

    // 0x1410fed16: xor rcx, r8
    rcx = t242;

    // 0x1410fed19: mov r10, qword ptr [rbp - 0x20]
    r10 = v6505;

    // 0x1410fed1d: add r10, r9
    r10 = t243;

    // 0x1410fed24: mov edx, r15d
    rdx = t244;

    // 0x1410fed27: and edx, esi
    rdx = t245;

    // 0x1410fed37: sub rbx, r9
    rbx = t246;

    // 0x1410fed3a: add rbx, 0x58b5
    rbx = t247;

    // 0x1410fed41: imul rbx, rdx
    rbx = t248;

    // 0x1410fed45: or rcx, rax
    rcx = t249;

    // 0x1410fed48: sete al
    rax = t250;

    // 0x1410fed4b: and sil, al
    rsi = t251;

    // 0x1410fed4e: xor r13, r11
    r13 = t252;

    // 0x1410fed61: sete r8b
    r8 = t253;

    // 0x1410fed6f: mov rdi, r12
    rdi = v5992;

    // 0x1410fed72: xor rdi, rdx
    rdi = t254;

    // 0x1410fed75: imul rdi, rdx
    rdi = t255;

    // 0x1410fed79: mov rcx, rdi
    rcx = v7175;

    // 0x1410fed7c: shr rcx, 0x3c
    rcx = t256;

    // 0x1410fed80: mov r13, rdi
    r13 = v7175;

    // 0x1410fed83: shr r13, 0x20
    r13 = t257;

    // 0x1410fed87: shr r13, cl
    r13 = t258;

    // 0x1410fed8a: movzx ecx, sil
    rcx = t259;

    // 0x1410fed8e: and r8d, ecx
    r8 = t260;

    // 0x1410fed91: xor r13, rdi
    r13 = t261;

    // 0x1410fed94: imul r13, rdx
    r13 = t262;

    // 0x1410fed98: xor r13, r11
    r13 = t263;

    // 0x1410fed9b: sub r13, r9
    r13 = t264;

    // 0x1410fed9e: mov rcx, r13
    rcx = v7234;

    // 0x1410feda1: sub rcx, rbx
    rcx = t265;

    // 0x1410fedae: add rdx, rcx
    rdx = t266;

    // 0x1410fedb1: add rbx, r10
    rbx = t267;

    // 0x1410fedbe: add r14, rbx
    r14 = t268;

    // 0x1410fedc1: imul rdx, r8
    rdx = t269;

    // 0x1410fedc5: add r14, rdx
    r14 = t270;

    // 0x1410fedcc: mov ecx, r15d
    rcx = t271;

    // 0x1410fedcf: xor cl, 0x40
    rcx = t272;

    // 0x1410fedd2: add cl, 0x43
    rcx = t273;

    // 0x1410fedd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6815;

    // 0x1410feddc: mov ecx, r15d
    rcx = t274;

    // 0x1410feddf: not cl
    rcx = t275;

    // 0x1410fede1: or cl, byte ptr [rbp - 1]
    rcx = t276;

    // 0x1410fede4: mov r15, qword ptr [rbp - 0x30]
    r15 = v6425;

    // 0x1410fede8: mov r11, r15
    r11 = v7342;

    // 0x1410fedeb: sub r11, rdx
    r11 = v7344;

    // 0x1410fedee: movzx ecx, cl
    rcx = t277;

    // 0x1410fedf1: and ecx, 1
    rcx = t278;

    // 0x1410fedf4: or rcx, r8
    rcx = t279;

    // 0x1410fedf7: imul r11, rcx
    r11 = t280;

    // 0x1410fedfb: add r11, rdx
    r11 = v7373;

    // 0x1410fee08: mov rdx, r12
    rdx = v5992;

    // 0x1410fee0b: and rdx, rbx
    rdx = t281;

    // 0x1410fee0e: add rdx, rdx
    rdx = t282;

    // 0x1410fee11: add rbx, r12
    rbx = t283;

    // 0x1410fee14: mov r9, rbx
    r9 = v7404;

    // 0x1410fee17: sub rbx, rdx
    rbx = t284;

    // 0x1410fee24: mov rsi, r12
    rsi = v5992;

    // 0x1410fee27: and rsi, rdi
    rsi = t285;

    // 0x1410fee2a: and r9, rdi
    r9 = t286;

    // 0x1410fee2d: mov rdx, r12
    rdx = v5992;

    // 0x1410fee30: shr rdx, 0x28
    rdx = t287;

    // 0x1410fee34: mov r10, r12
    r10 = v5992;

    // 0x1410fee37: shr r10, 0x27
    r10 = t288;

    // 0x1410fee3b: and r10d, 0x16d27c
    r10 = t289;

    // 0x1410fee42: and rbx, rdi
    rbx = t290;

    // 0x1410fee4a: seta al
    rax = t291;

    // 0x1410fee4d: or eax, r10d
    rax = t292;

    // 0x1410fee53: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5990;

    // 0x1410fee5e: mov r11, rsi
    r11 = v7506;

    // 0x1410fee61: adc edx, 0
    rdx = t293;

    // 0x1410fee64: sub edx, eax
    rdx = t294;

    // 0x1410fee66: add edx, 0xff8b693e
    rdx = t295;

    // 0x1410fee6c: shl rdx, 0x28
    rdx = t296;

    // 0x1410fee70: or rdx, rbx
    rdx = t297;

    // 0x1410fee73: mov rax, qword ptr [rbp - 0x58]
    rax = v6438;

    // 0x1410fee77: sub rax, rdx
    rax = t298;

    // 0x1410fee7a: imul rax, rcx
    rax = t299;

    // 0x1410fee7e: add rax, rdx
    rax = t300;

    // 0x1410fee85: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6451;

    // 0x1410fee89: sub rdx, r15
    rdx = t301;

    // 0x1410fee8c: imul rdx, rcx
    rdx = t302;

    // 0x1410fee90: add rdx, r15
    rdx = t303;

    // 0x1410fee9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v6815;

    // 0x1410fee9e: mov rax, r10
    rax = v7639;

    // 0x1410feeb2: mov rbx, r10
    rbx = v7639;

    // 0x1410feeb5: and r9, rdi
    r9 = v7422;

    // 0x1410feec5: mov rax, rbx
    rax = v7663;

    // 0x1410feed8: or r10, rax
    r10 = v7699;

    // 0x1410feedb: mov rax, qword ptr [rbp - 0x60]
    rax = v6466;

    // 0x1410feedf: sub rax, r10
    rax = v7744;

    // 0x1410feee2: imul rax, rcx
    rax = t304;

    // 0x1410feee6: add rax, r10
    rax = v7754;

    // 0x1410feef0: mov rax, qword ptr [rbp - 0x68]
    rax = v6479;

    // 0x1410feef4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6832;

    // 0x1410feef8: sub rax, rdx
    rax = v7777;

    // 0x1410feeff: add rax, rdx
    rax = v7779;

    // 0x1410fef09: sub r12, rdx
    r12 = v5992;

    // 0x1410fef0c: imul r12, rcx
    r12 = t305;

    // 0x1410fef10: add r12, rdx
    r12 = v7820;

    // 0x1410fef24: xor rax, qword ptr [rbp - 0x28]
    rax = t306;

    // 0x1410fef32: sub rcx, rax
    rcx = t307;

    // 0x1410fef3f: add rdx, rax
    rdx = t308;

    // 0x1410fef42: imul rcx, r8
    rcx = t309;

    // 0x1410fef46: add rdx, rcx
    rdx = t310;

    // 0x1410fef50: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6464;

    // 0x1410fef54: sub r13, rdx
    r13 = t311;

    // 0x1410fef61: add rax, r13
    rax = t312;

    // 0x1410fef64: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7059;

    // 0x1410fef68: add rsi, rdx
    rsi = t313;

    // 0x1410fef75: add rcx, rsi
    rcx = t314;

    // 0x1410fef78: imul rax, r8
    rax = t315;

    // 0x1410fef7c: add rcx, rax
    rcx = t316;

    // 0x1410fef90: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7082;

    // 0x1410fef94: imul rax, rcx
    rax = t317;

    // 0x1410fefa2: imul rcx, rsi
    rcx = t318;

    // 0x1410fefa6: mov rsi, rcx
    rsi = v7968;

    // 0x1410fefb3: add rcx, rsi
    rcx = t319;

    // 0x1410fefb6: imul rcx, r8
    rcx = t320;

    // 0x1410fefba: add rax, rdx
    rax = t321;

    // 0x1410fefbd: add rax, rcx
    rax = t322;

    // 0x1410fefca: add rcx, rax
    rcx = t323;

    // 0x1410fefcd: add rcx, r14
    rcx = t324;

    // 0x1410fefd0: mov r12, r11
    r12 = v7530;

    // 0x1410fefd7: pop rbp
    rbp = v4837;

    // 0x140392dd2: mov rsp, r12
    rsp = v8022;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7377;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7587;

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
    rsi = v7620;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7758;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7793;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7824;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8056;

    // 0x14014ff7b: mov rax, rcx
    rax = v8050;

    // 0x14014ff88: mov r10, rsi
    r10 = v8184;

    // 0x14014ff8b: imul r10, r8
    r10 = t325;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8192;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t326;

    // 0x14014ff96: mov rcx, r10
    rcx = v8192;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t327;

    // 0x14014ff9d: shr rbx, cl
    rbx = t328;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8106;

    // 0x14014ffa3: xor rbx, r10
    rbx = t329;

    // 0x14014ffa6: imul rbx, r8
    rbx = t330;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t331;

    // 0x14014ffad: shl rax, 0x30
    rax = t332;

    // 0x14014ffb1: or rax, r9
    rax = t333;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t334;

    // 0x14014ffc9: neg rcx
    rcx = t335;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t336;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t337;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t338;

    // 0x14014fff8: imul rdx, rbx
    rdx = t339;

    // 0x140150003: sub r9, rdx
    r9 = t340;

    // 0x140150006: mov rdx, rax
    rdx = v8248;

    // 0x140150009: call r9
    rsp = 0x7fff001fef20;

    // 0x14049651e: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x140496523;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t383;
    *(uint8_t*)0x7fff001fef3e = t384;
    *(uint8_t*)0x7fff001fef3d = t385;
    *(uint8_t*)0x7fff001fef3c = t386;
    *(uint8_t*)0x7fff001fef3b = t387;
    *(uint8_t*)0x7fff001fef3a = t388;
    *(uint8_t*)0x7fff001fef39 = t389;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t390;
    *(uint8_t*)0x7fff001fef46 = t391;
    *(uint8_t*)0x7fff001fef45 = t392;
    *(uint8_t*)0x7fff001fef44 = t393;
    *(uint8_t*)0x7fff001fef43 = t394;
    *(uint8_t*)0x7fff001fef42 = t395;
    *(uint8_t*)0x7fff001fef41 = t396;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t404;
    *(uint8_t*)0x7fff001fef96 = t405;
    *(uint8_t*)0x7fff001fef95 = t406;
    *(uint8_t*)0x7fff001fef94 = t407;
    *(uint8_t*)0x7fff001fef93 = t408;
    *(uint8_t*)0x7fff001fef92 = t409;
    *(uint8_t*)0x7fff001fef91 = t410;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t411;
    *(uint8_t*)0x7fff001fef9e = t412;
    *(uint8_t*)0x7fff001fef9d = t413;
    *(uint8_t*)0x7fff001fef9c = t414;
    *(uint8_t*)0x7fff001fef9b = t415;
    *(uint8_t*)0x7fff001fef9a = t416;
    *(uint8_t*)0x7fff001fef99 = t417;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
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

    // 0x14049652d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a9f46a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a9f47b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410fe94b: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410fe95b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1410fe97b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb94a949668db0f53;

    // 0x1410fe98e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb94a949668db0f54;

    // 0x1410fea46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t425;
    *(uint8_t*)0x7fff001fee1e = t426;
    *(uint8_t*)0x7fff001fee1d = t427;
    *(uint8_t*)0x7fff001fee1c = t428;
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint64_t*)0x7fff001fee18 = v3032;

    // 0x1410feae5: cmp r15, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x1410feaec: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t433;
    *(uint8_t*)0x7fff001fee06 = t434;
    *(uint8_t*)0x7fff001fee05 = t435;
    *(uint8_t*)0x7fff001fee04 = t436;
    *(uint8_t*)0x7fff001fee03 = t437;
    *(uint8_t*)0x7fff001fee02 = t438;
    *(uint8_t*)0x7fff001fee01 = t439;
    *(uint64_t*)0x7fff001fee00 = v3240;

    // 0x1410feaf4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t440;
    *(uint8_t*)0x7fff001fedde = t441;
    *(uint8_t*)0x7fff001feddd = t442;
    *(uint8_t*)0x7fff001feddc = t443;
    *(uint8_t*)0x7fff001feddb = t444;
    *(uint8_t*)0x7fff001fedda = t445;
    *(uint8_t*)0x7fff001fedd9 = t446;
    *(uint64_t*)0x7fff001fedd8 = v3253;

    // 0x1410feaff: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t447;
    *(uint8_t*)0x7fff001fede6 = t448;
    *(uint8_t*)0x7fff001fede5 = t449;
    *(uint8_t*)0x7fff001fede4 = t450;
    *(uint8_t*)0x7fff001fede3 = t451;
    *(uint8_t*)0x7fff001fede2 = t452;
    *(uint8_t*)0x7fff001fede1 = t453;
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x1410feb11: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t454;
    *(uint8_t*)0x7fff001fedd6 = t455;
    *(uint8_t*)0x7fff001fedd5 = t456;
    *(uint8_t*)0x7fff001fedd4 = t457;
    *(uint8_t*)0x7fff001fedd3 = t458;
    *(uint8_t*)0x7fff001fedd2 = t459;
    *(uint8_t*)0x7fff001fedd1 = t460;
    *(uint64_t*)0x7fff001fedd0 = v3281;

    // 0x1410feb1c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3294;

    // 0x1410feb27: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1410feb2e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3320;

    // 0x1410feb36: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001fedc7 = t447;
    *(uint8_t*)0x7fff001fedc6 = t448;
    *(uint8_t*)0x7fff001fedc5 = t449;
    *(uint8_t*)0x7fff001fedc4 = t450;
    *(uint8_t*)0x7fff001fedc3 = t451;
    *(uint8_t*)0x7fff001fedc2 = t452;
    *(uint8_t*)0x7fff001fedc1 = t453;
    *(uint64_t*)0x7fff001fedc0 = v3266;

    // 0x1410feb5f: mov qword ptr [r14 + r10], rcx
    *(uint8_t*)0x7fff001fedc7 = t461;
    *(uint8_t*)0x7fff001fedc6 = t462;
    *(uint8_t*)0x7fff001fedc5 = t463;
    *(uint8_t*)0x7fff001fedc4 = t464;
    *(uint8_t*)0x7fff001fedc3 = t465;
    *(uint8_t*)0x7fff001fedc2 = t466;
    *(uint8_t*)0x7fff001fedc1 = t467;
    *(uint64_t*)0x7fff001fedc0 = v3307;

    // 0x1410feba2: mov qword ptr [rcx + r10], r14
    *(uint64_t*)0x7fff001fedc0 = v3422;

    // 0x1410feba6: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3279;

    // 0x1410febd5: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001fedc0 = v3495;

    // 0x1410fec55: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3630;

    // 0x1410fec61: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3647;

    // 0x1410fec69: mov qword ptr [rdi + r10], r8
    *(uint64_t*)0x7fff001fedc0 = v3618;

    // 0x1410fec6d: and r9d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x1410fed20: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t469;
    *(uint8_t*)0x7fff001fee16 = t470;
    *(uint8_t*)0x7fff001fee15 = t471;
    *(uint8_t*)0x7fff001fee14 = t472;
    *(uint8_t*)0x7fff001fee13 = t473;
    *(uint8_t*)0x7fff001fee12 = t474;
    *(uint8_t*)0x7fff001fee11 = t475;
    *(uint64_t*)0x7fff001fee10 = v3874;

    // 0x1410fed29: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3895;

    // 0x1410fed5e: cmp r13, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x1410fedc8: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3418;

    // 0x1410fee3b: and r10d, 0x16d27c
    *(bytes<0>*)<sym> = t477;

    // 0x1410fee47: cmp rbx, r9
    *(bytes<0>*)<sym> = t478;

    // 0x1410fee4d: or eax, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x1410fee50: cmp r9, rsi
    *(bytes<0>*)<sym> = t480;

    // 0x1410fee57: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v4094;

    // 0x1410fee5a: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v4182;

    // 0x1410fee61: adc edx, 0
    *(bytes<0>*)<sym> = t495;

    // 0x1410fee64: sub edx, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1410fee66: add edx, 0xff8b693e
    *(bytes<0>*)<sym> = t497;

    // 0x1410fee81: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v4392;

    // 0x1410fee93: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t505;
    *(uint8_t*)0x7fff001feece = t506;
    *(uint8_t*)0x7fff001feecd = t507;
    *(uint8_t*)0x7fff001feecc = t508;
    *(uint8_t*)0x7fff001feecb = t509;
    *(uint8_t*)0x7fff001feeca = t510;
    *(uint8_t*)0x7fff001feec9 = t511;
    *(uint64_t*)0x7fff001feec8 = v4425;

    // 0x1410feebb: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xffffff1d3e162f06;

    // 0x1410feecb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410feee9: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v4563;

    // 0x1410fef02: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v4598;

    // 0x1410fef13: mov qword ptr [r11 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
    *(uint64_t*)0x7fff001fefb0 = v4629;

    // 0x1410fef49: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v4681;

    // 0x1410fef7f: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t526;
    *(uint8_t*)0x7fff001fefe6 = t527;
    *(uint8_t*)0x7fff001fefe5 = t528;
    *(uint8_t*)0x7fff001fefe4 = t529;
    *(uint8_t*)0x7fff001fefe3 = t530;
    *(uint8_t*)0x7fff001fefe2 = t531;
    *(uint8_t*)0x7fff001fefe1 = t532;
    *(uint64_t*)0x7fff001fefe0 = v4744;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v4841;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t533;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = v4325;
    *(uint8_t*)0x7fff001fedc6 = v4326;
    *(uint8_t*)0x7fff001fedc5 = v4327;
    *(uint8_t*)0x7fff001fedc4 = v4328;
    *(uint8_t*)0x7fff001fedc3 = v4329;
    *(uint8_t*)0x7fff001fedc2 = v4330;
    *(uint8_t*)0x7fff001fedc1 = v4331;
    *(uint8_t*)0x7fff001fedbf = v4314;
    *(uint8_t*)0x7fff001fedbe = v4315;
    *(uint8_t*)0x7fff001fedbd = v4316;
    *(uint8_t*)0x7fff001fedbc = v4317;
    *(uint8_t*)0x7fff001fedbb = v4318;
    *(uint8_t*)0x7fff001fedba = v4319;
    *(uint8_t*)0x7fff001fedb9 = v4320;
    *(uint128_t*)0x7fff001fedb8 = v4874;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t534;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = v2143;
    *(uint8_t*)0x7fff001fedf6 = v2144;
    *(uint8_t*)0x7fff001fedf5 = v2145;
    *(uint8_t*)0x7fff001fedf4 = v2146;
    *(uint8_t*)0x7fff001fedf3 = v2147;
    *(uint8_t*)0x7fff001fedf2 = v2148;
    *(uint8_t*)0x7fff001fedf1 = v2149;
    *(uint8_t*)0x7fff001fedef = v4401;
    *(uint8_t*)0x7fff001fedee = v4402;
    *(uint8_t*)0x7fff001feded = v4403;
    *(uint8_t*)0x7fff001fedec = v4404;
    *(uint8_t*)0x7fff001fedeb = v4405;
    *(uint8_t*)0x7fff001fedea = v4406;
    *(uint8_t*)0x7fff001fede9 = v4407;
    *(uint128_t*)0x7fff001fede8 = v4989;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t535;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2184;
    *(uint8_t*)0x7fff001fee16 = v2185;
    *(uint8_t*)0x7fff001fee15 = v2186;
    *(uint8_t*)0x7fff001fee14 = v2187;
    *(uint8_t*)0x7fff001fee13 = v2188;
    *(uint8_t*)0x7fff001fee12 = v2189;
    *(uint8_t*)0x7fff001fee11 = v2190;
    *(uint8_t*)0x7fff001fee0f = v2165;
    *(uint8_t*)0x7fff001fee0e = v2166;
    *(uint8_t*)0x7fff001fee0d = v2167;
    *(uint8_t*)0x7fff001fee0c = v2168;
    *(uint8_t*)0x7fff001fee0b = v2169;
    *(uint8_t*)0x7fff001fee0a = v2170;
    *(uint8_t*)0x7fff001fee09 = v2171;
    *(uint128_t*)0x7fff001fee08 = v5066;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t536;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v4434;
    *(uint8_t*)0x7fff001fee46 = v4435;
    *(uint8_t*)0x7fff001fee45 = v4436;
    *(uint8_t*)0x7fff001fee44 = v4437;
    *(uint8_t*)0x7fff001fee43 = v4438;
    *(uint8_t*)0x7fff001fee42 = v4439;
    *(uint8_t*)0x7fff001fee41 = v4440;
    *(uint8_t*)0x7fff001fee3f = v2214;
    *(uint8_t*)0x7fff001fee3e = v2215;
    *(uint8_t*)0x7fff001fee3d = v2216;
    *(uint8_t*)0x7fff001fee3c = v2217;
    *(uint8_t*)0x7fff001fee3b = v2218;
    *(uint8_t*)0x7fff001fee3a = v2219;
    *(uint8_t*)0x7fff001fee39 = v2220;
    *(uint128_t*)0x7fff001fee38 = v5181;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xf0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x3d;
    *(uint128_t*)0x7fff001fee78 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t537;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v4572;
    *(uint8_t*)0x7fff001feea6 = v4573;
    *(uint8_t*)0x7fff001feea5 = v4574;
    *(uint8_t*)0x7fff001feea4 = v4575;
    *(uint8_t*)0x7fff001feea3 = v4576;
    *(uint8_t*)0x7fff001feea2 = v4577;
    *(uint8_t*)0x7fff001feea1 = v4578;
    *(uint8_t*)0x7fff001fee9f = v2431;
    *(uint8_t*)0x7fff001fee9e = v2432;
    *(uint8_t*)0x7fff001fee9d = v2433;
    *(uint8_t*)0x7fff001fee9c = v2434;
    *(uint8_t*)0x7fff001fee9b = v2435;
    *(uint8_t*)0x7fff001fee9a = v2436;
    *(uint8_t*)0x7fff001fee99 = v2437;
    *(uint128_t*)0x7fff001fee98 = v5410;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t538;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2472;
    *(uint8_t*)0x7fff001feeb6 = v2473;
    *(uint8_t*)0x7fff001feeb5 = v2474;
    *(uint8_t*)0x7fff001feeb4 = v2475;
    *(uint8_t*)0x7fff001feeb3 = v2476;
    *(uint8_t*)0x7fff001feeb2 = v2477;
    *(uint8_t*)0x7fff001feeb1 = v2478;
    *(uint8_t*)0x7fff001feeb0 = v2479;
    *(uint8_t*)0x7fff001feeaf = v4607;
    *(uint8_t*)0x7fff001feeae = v4608;
    *(uint8_t*)0x7fff001feead = v4609;
    *(uint8_t*)0x7fff001feeac = v4610;
    *(uint8_t*)0x7fff001feeab = v4611;
    *(uint8_t*)0x7fff001feeaa = v4612;
    *(uint8_t*)0x7fff001feea9 = v4613;
    *(uint128_t*)0x7fff001feea8 = v5449;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t539;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v2494;
    *(uint8_t*)0x7fff001feec6 = v2495;
    *(uint8_t*)0x7fff001feec5 = v2496;
    *(uint8_t*)0x7fff001feec4 = v2497;
    *(uint8_t*)0x7fff001feec3 = v2498;
    *(uint8_t*)0x7fff001feec2 = v2499;
    *(uint8_t*)0x7fff001feec1 = v2500;
    *(uint8_t*)0x7fff001feec0 = v2501;
    *(uint8_t*)0x7fff001feebf = v2483;
    *(uint8_t*)0x7fff001feebe = v2484;
    *(uint8_t*)0x7fff001feebd = v2485;
    *(uint8_t*)0x7fff001feebc = v2486;
    *(uint8_t*)0x7fff001feebb = v2487;
    *(uint8_t*)0x7fff001feeba = v2488;
    *(uint8_t*)0x7fff001feeb9 = v2489;
    *(uint128_t*)0x7fff001feeb8 = v5488;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t540;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2535;
    *(uint8_t*)0x7fff001feee6 = v2536;
    *(uint8_t*)0x7fff001feee5 = v2537;
    *(uint8_t*)0x7fff001feee4 = v2538;
    *(uint8_t*)0x7fff001feee3 = v2539;
    *(uint8_t*)0x7fff001feee2 = v2540;
    *(uint8_t*)0x7fff001feee1 = v2541;
    *(uint8_t*)0x7fff001feee0 = v2542;
    *(uint8_t*)0x7fff001feedf = v2524;
    *(uint8_t*)0x7fff001feede = v2525;
    *(uint8_t*)0x7fff001feedd = v2526;
    *(uint8_t*)0x7fff001feedc = v2527;
    *(uint8_t*)0x7fff001feedb = v2528;
    *(uint8_t*)0x7fff001feeda = v2529;
    *(uint8_t*)0x7fff001feed9 = v2530;
    *(uint128_t*)0x7fff001feed8 = v5565;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t541;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = v2595;
    *(uint8_t*)0x7fff001fef16 = v2596;
    *(uint8_t*)0x7fff001fef15 = v2597;
    *(uint8_t*)0x7fff001fef14 = v2598;
    *(uint8_t*)0x7fff001fef13 = v2599;
    *(uint8_t*)0x7fff001fef12 = v2600;
    *(uint8_t*)0x7fff001fef11 = v2601;
    *(uint8_t*)0x7fff001fef10 = v2602;
    *(uint8_t*)0x7fff001fef0f = v2584;
    *(uint8_t*)0x7fff001fef0e = v2585;
    *(uint8_t*)0x7fff001fef0d = v2586;
    *(uint8_t*)0x7fff001fef0c = v2587;
    *(uint8_t*)0x7fff001fef0b = v2588;
    *(uint8_t*)0x7fff001fef0a = v2589;
    *(uint8_t*)0x7fff001fef09 = v2590;
    *(uint128_t*)0x7fff001fef08 = v5680;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t542;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = v2644;
    *(uint8_t*)0x7fff001fef36 = v2645;
    *(uint8_t*)0x7fff001fef35 = v2646;
    *(uint8_t*)0x7fff001fef34 = v2647;
    *(uint8_t*)0x7fff001fef33 = v2648;
    *(uint8_t*)0x7fff001fef32 = v2649;
    *(uint8_t*)0x7fff001fef31 = v2650;
    *(uint8_t*)0x7fff001fef2f = v4638;
    *(uint8_t*)0x7fff001fef2e = v4639;
    *(uint8_t*)0x7fff001fef2d = v4640;
    *(uint8_t*)0x7fff001fef2c = v4641;
    *(uint8_t*)0x7fff001fef2b = v4642;
    *(uint8_t*)0x7fff001fef2a = v4643;
    *(uint8_t*)0x7fff001fef29 = v4644;
    *(uint128_t*)0x7fff001fef28 = v5757;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0xffffffffffffff780000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119b024: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedbf = t543;
    *(uint8_t*)0x7fff001fedbe = t544;
    *(uint8_t*)0x7fff001fedbd = t545;
    *(uint8_t*)0x7fff001fedbc = t546;
    *(uint8_t*)0x7fff001fedbb = t547;
    *(uint8_t*)0x7fff001fedba = t548;
    *(uint8_t*)0x7fff001fedb9 = t549;
    *(uint64_t*)0x7fff001fedb8 = v5895;

    // 0x14119b035: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef57 = t550;
    *(uint8_t*)0x7fff001fef56 = t551;
    *(uint8_t*)0x7fff001fef55 = t552;
    *(uint8_t*)0x7fff001fef54 = t553;
    *(uint8_t*)0x7fff001fef53 = t554;
    *(uint8_t*)0x7fff001fef52 = t555;
    *(uint8_t*)0x7fff001fef51 = t556;
    *(uint64_t*)0x7fff001fef50 = v5916;

    // 0x1410fe94b: push rbp
    *(uint8_t*)0x7fff001feda7 = t557;
    *(uint8_t*)0x7fff001feda6 = t558;
    *(uint8_t*)0x7fff001feda5 = t559;
    *(uint8_t*)0x7fff001feda4 = t560;
    *(uint8_t*)0x7fff001feda3 = t561;
    *(uint8_t*)0x7fff001feda2 = t562;
    *(uint8_t*)0x7fff001feda1 = t563;
    *(uint64_t*)0x7fff001feda0 = v4837;

    // 0x1410fe95b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fed90 = v5977;

    // 0x1410fe97b: cmp r8, rax
    *(bytes<0>*)<sym> = t564;

    // 0x1410fe97e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fed9f = t565;
    *(uint8_t*)0x7fff001fed9f = t565;

    // 0x1410fe98e: cmp r8, rax
    *(bytes<0>*)<sym> = t566;

    // 0x1410fea46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fed8f = t567;
    *(uint8_t*)0x7fff001fed8e = t568;
    *(uint8_t*)0x7fff001fed8d = t569;
    *(uint8_t*)0x7fff001fed8c = t570;
    *(uint8_t*)0x7fff001fed8b = t571;
    *(uint8_t*)0x7fff001fed8a = t572;
    *(uint8_t*)0x7fff001fed89 = t573;
    *(uint64_t*)0x7fff001fed88 = v6217;

    // 0x1410feae5: cmp r15, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x1410feaec: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fed77 = t575;
    *(uint8_t*)0x7fff001fed76 = t576;
    *(uint8_t*)0x7fff001fed75 = t577;
    *(uint8_t*)0x7fff001fed74 = t578;
    *(uint8_t*)0x7fff001fed73 = t579;
    *(uint8_t*)0x7fff001fed72 = t580;
    *(uint8_t*)0x7fff001fed71 = t581;
    *(uint64_t*)0x7fff001fed70 = v6425;

    // 0x1410feaf4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fed4f = t582;
    *(uint8_t*)0x7fff001fed4e = t583;
    *(uint8_t*)0x7fff001fed4d = t584;
    *(uint8_t*)0x7fff001fed4c = t585;
    *(uint8_t*)0x7fff001fed4b = t586;
    *(uint8_t*)0x7fff001fed4a = t587;
    *(uint8_t*)0x7fff001fed49 = t588;
    *(uint64_t*)0x7fff001fed48 = v6438;

    // 0x1410feaff: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fed57 = t589;
    *(uint8_t*)0x7fff001fed56 = t590;
    *(uint8_t*)0x7fff001fed55 = t591;
    *(uint8_t*)0x7fff001fed54 = t592;
    *(uint8_t*)0x7fff001fed53 = t593;
    *(uint8_t*)0x7fff001fed52 = t594;
    *(uint8_t*)0x7fff001fed51 = t595;
    *(uint64_t*)0x7fff001fed50 = v6451;

    // 0x1410feb11: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fed47 = t596;
    *(uint8_t*)0x7fff001fed46 = t597;
    *(uint8_t*)0x7fff001fed45 = t598;
    *(uint8_t*)0x7fff001fed44 = t599;
    *(uint8_t*)0x7fff001fed43 = t600;
    *(uint8_t*)0x7fff001fed42 = t601;
    *(uint8_t*)0x7fff001fed41 = t602;
    *(uint64_t*)0x7fff001fed40 = v6466;

    // 0x1410feb1c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6479;

    // 0x1410feb27: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xed;
    *(uint64_t*)0x7fff001fed60 = v5990;

    // 0x1410feb2e: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fed87 = t603;
    *(uint8_t*)0x7fff001fed86 = t604;
    *(uint8_t*)0x7fff001fed85 = t605;
    *(uint8_t*)0x7fff001fed84 = t606;
    *(uint8_t*)0x7fff001fed83 = t607;
    *(uint8_t*)0x7fff001fed82 = t608;
    *(uint8_t*)0x7fff001fed81 = t609;
    *(uint64_t*)0x7fff001fed80 = v6505;

    // 0x1410feb36: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001fefff = t589;
    *(uint8_t*)0x7fff001feffe = t590;
    *(uint8_t*)0x7fff001feffd = t591;
    *(uint8_t*)0x7fff001feffc = t592;
    *(uint8_t*)0x7fff001feffb = t593;
    *(uint8_t*)0x7fff001feffa = t594;
    *(uint8_t*)0x7fff001feff9 = t595;
    *(uint64_t*)0x7fff001feff8 = v6451;

    // 0x1410feb5f: mov qword ptr [r14 + r10], rcx
    *(uint8_t*)0x7fff001feff7 = t610;
    *(uint8_t*)0x7fff001feff6 = t611;
    *(uint8_t*)0x7fff001feff5 = t612;
    *(uint8_t*)0x7fff001feff4 = t613;
    *(uint8_t*)0x7fff001feff3 = t614;
    *(uint8_t*)0x7fff001feff2 = t615;
    *(uint8_t*)0x7fff001feff1 = t616;
    *(uint64_t*)0x7fff001feff0 = v6492;

    // 0x1410feba2: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fefef = t617;
    *(uint8_t*)0x7fff001fefee = t618;
    *(uint8_t*)0x7fff001fefed = t619;
    *(uint8_t*)0x7fff001fefec = t620;
    *(uint8_t*)0x7fff001fefeb = t621;
    *(uint8_t*)0x7fff001fefea = t622;
    *(uint8_t*)0x7fff001fefe9 = t623;
    *(uint64_t*)0x7fff001fefe8 = v6607;

    // 0x1410feba6: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v6464;

    // 0x1410febd5: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x140377d1f = t624;
    *(uint8_t*)0x140377d1e = t625;
    *(uint8_t*)0x140377d1d = t626;
    *(uint8_t*)0x140377d1c = t627;
    *(uint8_t*)0x140377d1b = t628;
    *(uint8_t*)0x140377d1a = t629;
    *(uint8_t*)0x140377d19 = t630;
    *(uint64_t*)0x140377d18 = v6680;

    // 0x1410fec55: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6815;

    // 0x1410fec61: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6832;

    // 0x1410fec69: mov qword ptr [rdi + r10], r8
    *(uint8_t*)0x7fff001fef87 = t631;
    *(uint8_t*)0x7fff001fef86 = t632;
    *(uint8_t*)0x7fff001fef85 = t633;
    *(uint8_t*)0x7fff001fef84 = t634;
    *(uint8_t*)0x7fff001fef83 = t635;
    *(uint8_t*)0x7fff001fef82 = t636;
    *(uint8_t*)0x7fff001fef81 = t637;
    *(uint64_t*)0x7fff001fef80 = v6803;

    // 0x1410fec6d: and r9d, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x1410fed20: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fed87 = t639;
    *(uint8_t*)0x7fff001fed86 = t640;
    *(uint8_t*)0x7fff001fed85 = t641;
    *(uint8_t*)0x7fff001fed84 = t642;
    *(uint8_t*)0x7fff001fed83 = t643;
    *(uint8_t*)0x7fff001fed82 = t644;
    *(uint8_t*)0x7fff001fed81 = t645;
    *(uint64_t*)0x7fff001fed80 = v7059;

    // 0x1410fed24: mov edx, r15d
    *(bytes<0>*)<sym> = t646;

    // 0x1410fed27: and edx, esi
    *(bytes<0>*)<sym> = t647;

    // 0x1410fed29: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fed8f = t648;
    *(uint8_t*)0x7fff001fed8e = t649;
    *(uint8_t*)0x7fff001fed8d = t650;
    *(uint8_t*)0x7fff001fed8c = t651;
    *(uint8_t*)0x7fff001fed8b = t652;
    *(uint8_t*)0x7fff001fed8a = t653;
    *(uint8_t*)0x7fff001fed89 = t654;
    *(uint64_t*)0x7fff001fed88 = v7082;

    // 0x1410fed5e: cmp r13, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x1410fed8a: movzx ecx, sil
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x1410fed8e: and r8d, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x1410fedc8: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fed7f = t659;
    *(uint8_t*)0x7fff001fed7e = t660;
    *(uint8_t*)0x7fff001fed7d = t661;
    *(uint8_t*)0x7fff001fed7c = t662;
    *(uint8_t*)0x7fff001fed7b = t663;
    *(uint8_t*)0x7fff001fed7a = t664;
    *(uint8_t*)0x7fff001fed79 = t665;
    *(uint64_t*)0x7fff001fed78 = v6603;

    // 0x1410fedcc: mov ecx, r15d
    *(bytes<0>*)<sym> = t646;

    // 0x1410feddc: mov ecx, r15d
    *(bytes<0>*)<sym> = t646;

    // 0x1410fedee: movzx ecx, cl
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x1410fedf1: and ecx, 1
    *(bytes<0>*)<sym> = t668;

    // 0x1410fee3b: and r10d, 0x16d27c
    *(bytes<0>*)<sym> = t669;

    // 0x1410fee47: cmp rbx, r9
    *(bytes<0>*)<sym> = t670;

    // 0x1410fee4d: or eax, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x1410fee50: cmp r9, rsi
    *(bytes<0>*)<sym> = t672;

    // 0x1410fee57: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fedbf = t673;
    *(uint8_t*)0x7fff001fedbe = t674;
    *(uint8_t*)0x7fff001fedbd = t675;
    *(uint8_t*)0x7fff001fedbc = t676;
    *(uint8_t*)0x7fff001fedbb = t677;
    *(uint8_t*)0x7fff001fedba = t678;
    *(uint8_t*)0x7fff001fedb9 = t679;
    *(uint64_t*)0x7fff001fedb8 = v7284;

    // 0x1410fee5a: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fedc7 = t680;
    *(uint8_t*)0x7fff001fedc6 = t681;
    *(uint8_t*)0x7fff001fedc5 = t682;
    *(uint8_t*)0x7fff001fedc4 = t683;
    *(uint8_t*)0x7fff001fedc3 = t684;
    *(uint8_t*)0x7fff001fedc2 = t685;
    *(uint8_t*)0x7fff001fedc1 = t686;
    *(uint64_t*)0x7fff001fedc0 = v7377;

    // 0x1410fee61: adc edx, 0
    *(bytes<0>*)<sym> = t687;

    // 0x1410fee64: sub edx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x1410fee66: add edx, 0xff8b693e
    *(bytes<0>*)<sym> = t689;

    // 0x1410fee81: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fedef = t690;
    *(uint8_t*)0x7fff001fedee = t691;
    *(uint8_t*)0x7fff001feded = t692;
    *(uint8_t*)0x7fff001fedec = t693;
    *(uint8_t*)0x7fff001fedeb = t694;
    *(uint8_t*)0x7fff001fedea = t695;
    *(uint8_t*)0x7fff001fede9 = t696;
    *(uint64_t*)0x7fff001fede8 = v7587;

    // 0x1410fee93: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001fee47 = t697;
    *(uint8_t*)0x7fff001fee46 = t698;
    *(uint8_t*)0x7fff001fee45 = t699;
    *(uint8_t*)0x7fff001fee44 = t700;
    *(uint8_t*)0x7fff001fee43 = t701;
    *(uint8_t*)0x7fff001fee42 = t702;
    *(uint8_t*)0x7fff001fee41 = t703;
    *(uint64_t*)0x7fff001fee40 = v7620;

    // 0x1410feebb: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410feecb: cmp r9, rax
    *(bytes<0>*)<sym> = v7665;

    // 0x1410feee9: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001feea7 = t704;
    *(uint8_t*)0x7fff001feea6 = t705;
    *(uint8_t*)0x7fff001feea5 = t706;
    *(uint8_t*)0x7fff001feea4 = t707;
    *(uint8_t*)0x7fff001feea3 = t708;
    *(uint8_t*)0x7fff001feea2 = t709;
    *(uint8_t*)0x7fff001feea1 = t710;
    *(uint64_t*)0x7fff001feea0 = v7758;

    // 0x1410fef02: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7793;

    // 0x1410fef13: mov qword ptr [r11 + 0x170], r12
    *(uint8_t*)0x7fff001fef2f = t711;
    *(uint8_t*)0x7fff001fef2e = t712;
    *(uint8_t*)0x7fff001fef2d = t713;
    *(uint8_t*)0x7fff001fef2c = t714;
    *(uint8_t*)0x7fff001fef2b = t715;
    *(uint8_t*)0x7fff001fef2a = t716;
    *(uint8_t*)0x7fff001fef29 = t717;
    *(uint64_t*)0x7fff001fef28 = v7824;

    // 0x1410fef49: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fef57 = t718;
    *(uint8_t*)0x7fff001fef56 = t719;
    *(uint8_t*)0x7fff001fef55 = t720;
    *(uint8_t*)0x7fff001fef54 = t721;
    *(uint8_t*)0x7fff001fef53 = t722;
    *(uint8_t*)0x7fff001fef52 = t723;
    *(uint8_t*)0x7fff001fef51 = t724;
    *(uint64_t*)0x7fff001fef50 = v7876;

    // 0x1410fef7f: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fef5f = t725;
    *(uint8_t*)0x7fff001fef5e = t726;
    *(uint8_t*)0x7fff001fef5d = t727;
    *(uint8_t*)0x7fff001fef5c = t728;
    *(uint8_t*)0x7fff001fef5b = t729;
    *(uint8_t*)0x7fff001fef5a = t730;
    *(uint8_t*)0x7fff001fef59 = t731;
    *(uint64_t*)0x7fff001fef58 = v7939;

    // 0x140392dd5: call 0x14038d18e
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x39;
    *(uint8_t*)0x7fff001fedb1 = 0x2d;
    *(uint64_t*)0x7fff001fedb0 = 0x140392dda;

    // 0x140392de2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x1;
    *(uint8_t*)0x7fff001fef73 = 0x40;
    *(uint8_t*)0x7fff001fef72 = 0x39;
    *(uint8_t*)0x7fff001fef71 = 0x2d;
    *(uint64_t*)0x7fff001fef70 = 0x140392de6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef6f = t732;
    *(uint8_t*)0x7fff001fef6e = t733;
    *(uint8_t*)0x7fff001fef6d = t734;
    *(uint8_t*)0x7fff001fef6c = t735;
    *(uint8_t*)0x7fff001fef6b = t736;
    *(uint8_t*)0x7fff001fef6a = t737;
    *(uint8_t*)0x7fff001fef69 = t738;
    *(uint64_t*)0x7fff001fef68 = v8062;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef67 = t739;
    *(uint8_t*)0x7fff001fef66 = t740;
    *(uint8_t*)0x7fff001fef65 = t741;
    *(uint8_t*)0x7fff001fef64 = t742;
    *(uint8_t*)0x7fff001fef63 = t743;
    *(uint8_t*)0x7fff001fef62 = t744;
    *(uint8_t*)0x7fff001fef61 = t745;
    *(uint64_t*)0x7fff001fef60 = v8070;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef5f = t746;
    *(uint8_t*)0x7fff001fef5e = t747;
    *(uint8_t*)0x7fff001fef5d = t748;
    *(uint8_t*)0x7fff001fef5c = t749;
    *(uint8_t*)0x7fff001fef5b = t750;
    *(uint8_t*)0x7fff001fef5a = t751;
    *(uint8_t*)0x7fff001fef59 = t752;
    *(uint64_t*)0x7fff001fef58 = v8102;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef57 = t753;
    *(uint8_t*)0x7fff001fef56 = t754;
    *(uint8_t*)0x7fff001fef55 = t755;
    *(uint8_t*)0x7fff001fef54 = t756;
    *(uint8_t*)0x7fff001fef53 = t757;
    *(uint8_t*)0x7fff001fef52 = t758;
    *(uint8_t*)0x7fff001fef51 = t759;
    *(uint64_t*)0x7fff001fef50 = v8100;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x15;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = 0x14015000c;

    // 0x6fa61ba071220be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x6fa61ba071220be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x6fa61ba071220be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x6fa61ba071220be8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x6fa61ba071220bea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x6fa61ba071220bec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x6fa61ba071220bee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x6fa61ba071220bf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x6fa61ba071220bf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x6fa61ba071220bf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x6fa61ba071220bf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x6fa61ba071220bf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x6fa61ba071220bfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x6fa61ba071220bfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x6fa61ba071220bfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x6fa61ba071220c00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x6fa61ba071220c02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x6fa61ba071220c04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x6fa61ba071220c06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x6fa61ba071220c08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x6fa61ba071220c0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x6fa61ba071220c0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x6fa61ba071220c0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x6fa61ba071220c10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x6fa61ba071220c12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x6fa61ba071220c14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x6fa61ba071220c16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x6fa61ba071220c18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x6fa61ba071220c1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x6fa61ba071220c1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x6fa61ba071220c1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x6fa61ba071220c20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x6fa61ba071220c22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x6fa61ba071220c24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x6fa61ba071220c26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x6fa61ba071220c28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x6fa61ba071220c2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x6fa61ba071220c2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x6fa61ba071220c2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x6fa61ba071220c30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x6fa61ba071220c32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x6fa61ba071220c34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x6fa61ba071220c36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;
```
