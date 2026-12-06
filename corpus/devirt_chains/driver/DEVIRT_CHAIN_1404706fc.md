# Devirtualized pseudocode — chain driver_1404706fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404706fc` |
| seed | `0xedb569a20fc5b8b9` |
| insns_emulated | `3748` |
| expected_insns | `1079` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1019 |
| raw mem_writes | 6357 |
| stmts after lifting | 2246 |
| constant-only writes before fold | 1165 |
| constant-only writes after fold  | 1165 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 620 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1460
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2872)
    t2 = zext<?>(v2883)
    t3 = zext<?>(v2891)
    t4 = zext<?>(v2907)
    t5 = concat(0x0, (((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3001)
    t7 = zext<?>(v3010)
    t8 = zext<?>(v3018)
    t9 = zext<?>(v3026)
   t10 = zext<?>(v3034)
   t11 = zext<?>(v3037)
   t12 = zext<?>(v3054)
   t13 = concat(extract<63:8>(v3055), ((v3068 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0)))
   t15 = concat(extract<63:8>(v3011), (((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0))
   t16 = concat(extract<63:8>(v3011), ((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))))
   t17 = concat(extract<63:8>(v3055), 0x1)
   t18 = concat(extract<63:8>(v3011), (((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3037)))
   t19 = zext<?>(v3146)
   t20 = zext<?>(v3149)
   t21 = zext<?>(v3157)
   t22 = zext<?>(v3165)
   t23 = (v3175 ^ v3173)
   t24 = (v3177 * v3173)
   t25 = (v3188 >> 0x3c)
   t26 = (v3197 >> 0x20)
   t27 = (v3199 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t28 = (v3206 ^ v3184)
   t29 = (v3213 * v3173)
   t30 = (v3226 ^ v3224)
   t31 = (v3228 * v3224)
   t32 = (v3239 >> 0x3c)
   t33 = (v3248 >> 0x20)
   t34 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t35 = (v3257 ^ v3235)
   t36 = (v3264 * v3224)
   t37 = (v3271 ^ v3220)
   t38 = (v3282 ^ v3275)
   t39 = (v3293 ^ v3291)
   t40 = (v3295 * v3291)
   t41 = (v3306 >> 0x3c)
   t42 = (v3315 >> 0x20)
   t43 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t44 = (v3324 ^ v3302)
   t45 = (v3331 * v3291)
   t46 = (v3338 ^ v3220)
   t47 = (v3360 ^ v3342)
   t48 = (v3362 | v3284)
   t49 = concat(0x0, ((v3381 == 1) ? 0x1 : 0x0))
   t50 = (v3387 ^ v3385)
   t51 = (v3389 * v3385)
   t52 = (v3400 >> 0x3c)
   t53 = (v3409 >> 0x20)
   t54 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t55 = (v3418 ^ v3396)
   t56 = (v3425 * v3385)
   t57 = (v3432 ^ v3220)
   t58 = concat(0x0, ((v3451 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3461)
   t60 = (v3455 * v3462)
   t61 = (v3598 - v3480)
   t62 = (v3616 + v3480)
   t63 = (v3624 + v3639)
   t64 = (v4107 * v4109)
   t65 = (v4115 - v4111)
   t66 = (v4131 + v4111)
   t67 = (v4139 + v4147)
   t68 = (v4204 * v4109)
   t69 = (v4212 - v4220)
   t70 = (v4247 + v4220)
   t71 = (v4255 + v4232)
   t72 = (v4456 >> 0x28)
   t73 = (v4509 & v4507)
   t74 = (v4518 & v4021)
   t75 = (v4647 >> 0x24)
   t76 = (v4592 & v4507)
   t77 = (v4019 >> 0x25)
   t78 = zext<?>(v4692)
   t79 = (v4594 & v4507)
   t80 = (v4716 << 0x25)
   t81 = (v4724 | v4701)
   t82 = (v4740 & v4738)
   t83 = (v4760 >> 0x26)
   t84 = zext<?>(v4839)
   t85 = (v4852 >> 0x17)
   t86 = zext<?>(v4879)
   t87 = zext<?>(v4882)
   t88 = zext<?>(v4890)
   t89 = zext<?>(v4898)
   t90 = (v4906 >> 0x18)
   t91 = zext<?>(v4926)
   t92 = zext<?>(v4929)
   t93 = zext<?>(v4981)
   t94 = zext<?>(v5005)
   t95 = (v4997 << 0x18)
   t96 = (v4899 | v5013)
   t97 = (v5029 >> 0x30)
   t98 = concat(0x0, (((~(v5070) & ~(v5074)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5109)
  t100 = zext<?>(v5188)
  t101 = zext<?>(v5197)
  t102 = (v5214 & v5020)
  t103 = (v5206 << 0x30)
  t104 = (v5216 | v5223)
  t105 = (v5230 - v4731)
  t106 = (v5256 + v4731)
  t107 = (v3166 ^ v5709)
  t108 = (v5711 * v5709)
  t109 = (v5722 >> 0x3c)
  t110 = (v5731 >> 0x20)
  t111 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
  t112 = (v5740 ^ v5718)
  t113 = (v5755 * v5709)
  t114 = (v5762 ^ v3220)
  t115 = (v5784 - v5747)
  t116 = (v5794 + v5786)
  t117 = (v5808 ^ v5804)
  t118 = (v5810 * v5804)
  t119 = (v5821 >> 0x3c)
  t120 = (v5830 >> 0x20)
  t121 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t122 = zext<?>(v5848)
  t123 = (v5839 ^ v5817)
  t124 = (v5867 * v5804)
  t125 = (v5880 ^ v5878)
  t126 = (v5882 * v5878)
  t127 = (v5893 >> 0x3c)
  t128 = (v5902 >> 0x20)
  t129 = (v5904 >> (zext<64>(extract<7:0>(v5895)) & 0x3f))
  t130 = (v5911 ^ v5889)
  t131 = (v5918 * v5878)
  t132 = (v5925 ^ v5874)
  t133 = (v5936 ^ v5929)
  t134 = (v5947 ^ v5945)
  t135 = (v5949 * v5945)
  t136 = (v5960 >> 0x3c)
  t137 = (v5969 >> 0x20)
  t138 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t139 = (v5978 ^ v5956)
  t140 = (v5985 * v5945)
  t141 = (v5992 ^ v5874)
  t142 = (v6003 ^ v5996)
  t143 = (v5796 * v5849)
  t144 = (v5747 + v6012)
  t145 = (v6042 - v6027)
  t146 = -(v6027)
  t147 = (v6005 | v5938)
  t148 = concat(extract<63:8>(v5938), ((v6082 == 1) ? 0x1 : 0x0))
  t149 = (v6088 ^ v6086)
  t150 = (v6090 * v6086)
  t151 = (v6101 >> 0x3c)
  t152 = (v6110 >> 0x20)
  t153 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
  t154 = concat(extract<63:8>(v5938), (((v6082 == 1) ? 0x1 : 0x0) & 0x1))
  t155 = (v6119 ^ v6097)
  t156 = (v6133 * v6086)
  t157 = (v6140 ^ v5874)
  t158 = concat(0x0, ((v6166 == 1) ? 0x1 : 0x0))
  t159 = (v6174 ^ v6172)
  t160 = (v6176 * v6172)
  t161 = (v6187 >> 0x3c)
  t162 = (v6196 >> 0x20)
  t163 = (v6198 >> (zext<64>(extract<7:0>(v6189)) & 0x3f))
  t164 = zext<?>(v6213)
  t165 = zext<?>(v6216)
  t166 = (v6205 ^ v6183)
  t167 = (v6235 * v6172)
  t168 = (v6242 ^ v5874)
  t169 = (v6253 - v5747)
  t170 = (v6255 - v6029)
  t171 = (v6263 - v6073)
  t172 = (v6279 + v6271)
  t173 = (v6281 * v6217)
  t174 = (v6073 + v6289)
  t175 = (v6052 - v6293)
  t176 = (v6314 + v6306)
  t177 = (v6693 - v6701)
  t178 = (v6703 - v6073)
  t179 = (v6711 - v6289)
  t180 = (v6719 - v6611)
  t181 = (v6735 + v6727)
  t182 = (v6745 + v6701)
  t183 = (v6753 + v6293)
  t184 = (v6761 + v6611)
  t185 = (v6777 + v6769)
  t186 = (v6825 - v6827)
  t187 = (v6861 * v6829)
  t188 = (v6874 - v6827)
  t189 = (v6827 + v6868)
  t190 = (v6876 - v6868)
  t191 = (v6829 - v6868)
  t192 = (v6884 + v6910)
  t193 = (v6922 - v6910)
  t194 = (v6964 - v6957)
  t195 = (v6974 + v6966)
  t196 = (v7067 | v6857)
  t197 = (v7074 | v7081)
  t198 = (v6976 * v7083)
  t199 = (v7023 + v7090)
  t200 = (v7167 * v7081)
  t201 = (v7159 + v7175)
  t202 = (v7175 + v7149)
  t203 = (v4731 - v7179)
  t204 = (v7187 + v7203)
  t205 = (v7203 + v7179)
  t206 = -(v7207)
  t207 = (v7231 * v6857)
  t208 = (v7237 - v7215)
  t209 = (v7239 - v7233)
  t210 = (v7223 - v7233)
  t211 = (v7215 + v7233)
  t212 = (v7255 - v7271)
  t213 = (v7263 + v7271)
  t214 = (v7454 + v7441)
  t215 = (v7464 * v7456)
  t216 = (v7435 + v7471)
  t217 = (v7441 + v7483)
  t218 = (v7485 - v7471)
  t219 = (v7456 - v7471)
  t220 = (v7475 + v7509)
  t221 = (v7501 - v7509)
  t222 = (v7042 | v6217)
  t223 = (v7521 * v7529)
  t224 = (v7536 + v7513)
  t225 = (v7751 + v2796)
  t226 = (v7755 * v7083)
  t227 = (v7763 + v7745)
  t228 = (v7483 - v7790)
  t229 = (v7805 + v7797)
  t230 = (v7807 * v7815)
  t231 = (v7824 + v7832)
  t232 = (v7866 - v7864)
  t233 = (v7868 - v7857)
  t234 = (v7886 + v7884)
  t235 = (v7888 * v7815)
  t236 = (v7910 + v7896)
  t237 = (v7979 - v7971)
  t238 = (v7989 + v7981)
  t239 = (v7991 * v7999)
  t240 = (v6246 - v7971)
  t241 = (v8005 - v8001)
  t242 = (v8021 + v8013)
  t243 = (v8023 * v8031)
  t244 = (v8037 - v8001)
  t245 = (v8045 - v8033)
  t246 = (v8061 + v8053)
  t247 = (v8071 + v8001)
  t248 = (v8079 + v8033)
  t249 = (v8095 + v8087)
  t250 = (v8189 * v7999)
  t251 = (v8179 - v8197)
  t252 = (v8209 + v8201)
  t253 = (v8201 - v8219)
  t254 = (v8231 + v8223)
  t255 = (v8233 * v8031)
  t256 = (v8223 - v8241)
  t257 = (v8253 + v8245)
  t258 = (v8245 - v8263)
  t259 = (v8279 + v8197)
  t260 = (v8287 + v8219)
  t261 = (v8295 + v8241)
  t262 = (v8303 + v8263)
  t263 = (v8327 + v8319)
  t264 = (v8329 + v6793)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<31:0>(v2796)
  t350 = (v2872 & 0x7fff)
  t351 = extract<63:56>(v2796)
  t352 = extract<55:48>(v2796)
  t353 = extract<47:40>(v2796)
  t354 = extract<39:32>(v2796)
  t355 = extract<31:24>(v2796)
  t356 = extract<23:16>(v2796)
  t357 = extract<15:8>(v2796)
  t358 = (v2891 >> 0xf)
  t359 = -(extract<15:0>(v2883))
  t360 = (v2907 + extract<31:0>(v2966))
  t361 = (0x7fff & v3001)
  t362 = (v3001 << 0xf)
  t363 = (v3018 | v2883)
  t364 = extract<31:0>(v2894)
  t365 = (v3034 >> 0x1e)
  t366 = (v3054 & 0x7fff)
  t367 = -(extract<15:0>(v3010))
  t368 = (((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3037))
  t369 = zext<?>(v3145)
  t370 = (v3146 << 0x1e)
  t371 = (v3026 & 0x3fffffff)
  t372 = (v3157 | v3149)
  t373 = extract<63:56>(v3220)
  t374 = extract<55:48>(v3220)
  t375 = extract<47:40>(v3220)
  t376 = extract<39:32>(v3220)
  t377 = extract<31:24>(v3220)
  t378 = extract<23:16>(v3220)
  t379 = extract<15:8>(v3220)
  t380 = (v3436 - v3443)
  t381 = (extract<31:0>(v3459) & extract<31:0>(v3383))
  t382 = extract<63:56>(v3462)
  t383 = extract<55:48>(v3462)
  t384 = extract<47:40>(v3462)
  t385 = extract<39:32>(v3462)
  t386 = extract<31:24>(v3461)
  t387 = extract<23:16>(v3461)
  t388 = extract<15:8>(v3461)
  t389 = extract<63:56>(v3993)
  t390 = extract<55:48>(v3993)
  t391 = extract<47:40>(v3993)
  t392 = extract<39:32>(v3993)
  t393 = extract<31:24>(v3993)
  t394 = extract<23:16>(v3993)
  t395 = extract<15:8>(v3993)
  t396 = extract<63:56>(v4023)
  t397 = extract<55:48>(v4023)
  t398 = extract<47:40>(v4023)
  t399 = extract<39:32>(v4023)
  t400 = extract<31:24>(v4023)
  t401 = extract<23:16>(v4023)
  t402 = extract<15:8>(v4023)
  t403 = extract<63:56>(v4036)
  t404 = extract<55:48>(v4036)
  t405 = extract<47:40>(v4036)
  t406 = extract<39:32>(v4036)
  t407 = extract<31:24>(v4036)
  t408 = extract<23:16>(v4036)
  t409 = extract<15:8>(v4036)
  t410 = extract<63:56>(v4049)
  t411 = extract<55:48>(v4049)
  t412 = extract<47:40>(v4049)
  t413 = extract<39:32>(v4049)
  t414 = extract<31:24>(v4049)
  t415 = extract<23:16>(v4049)
  t416 = extract<15:8>(v4049)
  t417 = extract<63:56>(v4062)
  t418 = extract<55:48>(v4062)
  t419 = extract<47:40>(v4062)
  t420 = extract<39:32>(v4062)
  t421 = extract<31:24>(v4062)
  t422 = extract<23:16>(v4062)
  t423 = extract<15:8>(v4062)
  t424 = extract<63:56>(v4019)
  t425 = extract<55:48>(v4019)
  t426 = extract<47:40>(v4019)
  t427 = extract<39:32>(v4019)
  t428 = extract<31:24>(v4019)
  t429 = extract<23:16>(v4019)
  t430 = extract<15:8>(v4019)
  t431 = (v4670 - v4511)
  t432 = (extract<31:0>(v4677) + zext<?>(v4686))
  t433 = extract<63:56>(v4021)
  t434 = extract<55:48>(v4021)
  t435 = extract<47:40>(v4021)
  t436 = extract<39:32>(v4021)
  t437 = extract<31:24>(v4021)
  t438 = extract<23:16>(v4021)
  t439 = extract<15:8>(v4021)
  t440 = extract<31:0>(v4822)
  t441 = (v4879 & 0xffffff)
  t442 = (v4839 & 0xffffff)
  t443 = extract<31:0>(v4910)
  t444 = (extract<31:0>(v4910) & 0xffffff)
  t445 = (v4926 & 0xffffff)
  t446 = (0xffffff & v4926)
  t447 = (v4929 - v4981)
  t448 = extract<31:0>(v5076)
  t449 = extract<31:0>(v5031)
  t450 = (v5188 + v5109)
  t451 = extract<63:56>(v5230)
  t452 = extract<55:48>(v5230)
  t453 = extract<47:40>(v5230)
  t454 = extract<39:32>(v5230)
  t455 = extract<31:24>(v5230)
  t456 = extract<23:16>(v5230)
  t457 = extract<15:8>(v5230)
  t458 = extract<63:56>(v5260)
  t459 = extract<55:48>(v5260)
  t460 = extract<47:40>(v5260)
  t461 = extract<39:32>(v5260)
  t462 = extract<31:24>(v5260)
  t463 = extract<23:16>(v5260)
  t464 = extract<15:8>(v5260)
  t465 = extract<63:56>(v5766)
  t466 = extract<55:48>(v5766)
  t467 = extract<47:40>(v5766)
  t468 = extract<39:32>(v5766)
  t469 = extract<31:24>(v5766)
  t470 = extract<23:16>(v5766)
  t471 = extract<15:8>(v5766)
  t472 = (v3461 & 0x1)
  t473 = extract<63:56>(v5849)
  t474 = extract<55:48>(v5849)
  t475 = extract<47:40>(v5849)
  t476 = extract<39:32>(v5849)
  t477 = extract<31:24>(v5848)
  t478 = extract<23:16>(v5848)
  t479 = extract<15:8>(v5848)
  t480 = extract<63:56>(v6012)
  t481 = extract<55:48>(v6012)
  t482 = extract<47:40>(v6012)
  t483 = extract<39:32>(v6012)
  t484 = extract<31:24>(v6012)
  t485 = extract<23:16>(v6012)
  t486 = extract<15:8>(v6012)
  t487 = (v6144 - v6151)
  t488 = (((v6082 == 1) ? 0x1 : 0x0) & 0x1)
  t489 = zext<?>(v6212)
  t490 = (extract<31:0>(v6170) & v6213)
  t491 = extract<63:56>(v6217)
  t492 = extract<55:48>(v6217)
  t493 = extract<47:40>(v6217)
  t494 = extract<39:32>(v6217)
  t495 = extract<31:24>(v6216)
  t496 = extract<23:16>(v6216)
  t497 = extract<15:8>(v6216)
  t498 = extract<63:56>(v6293)
  t499 = extract<55:48>(v6293)
  t500 = extract<47:40>(v6293)
  t501 = extract<39:32>(v6293)
  t502 = extract<31:24>(v6293)
  t503 = extract<23:16>(v6293)
  t504 = extract<15:8>(v6293)
  t505 = extract<63:56>(v6793)
  t506 = extract<55:48>(v6793)
  t507 = extract<47:40>(v6793)
  t508 = extract<39:32>(v6793)
  t509 = extract<31:24>(v6793)
  t510 = extract<23:16>(v6793)
  t511 = extract<15:8>(v6793)
  t512 = extract<63:56>(v6936)
  t513 = extract<55:48>(v6936)
  t514 = extract<47:40>(v6936)
  t515 = extract<39:32>(v6936)
  t516 = extract<31:24>(v6936)
  t517 = extract<23:16>(v6936)
  t518 = extract<15:8>(v6936)
  t519 = extract<63:56>(v7094)
  t520 = extract<55:48>(v7094)
  t521 = extract<47:40>(v7094)
  t522 = extract<39:32>(v7094)
  t523 = extract<31:24>(v7094)
  t524 = extract<23:16>(v7094)
  t525 = extract<15:8>(v7094)
  t526 = extract<63:56>(v7642)
  t527 = extract<55:48>(v7642)
  t528 = extract<47:40>(v7642)
  t529 = extract<39:32>(v7642)
  t530 = extract<31:24>(v7642)
  t531 = extract<23:16>(v7642)
  t532 = extract<15:8>(v7642)
  t533 = extract<63:56>(v7655)
  t534 = extract<55:48>(v7655)
  t535 = extract<47:40>(v7655)
  t536 = extract<39:32>(v7655)
  t537 = extract<31:24>(v7655)
  t538 = extract<23:16>(v7655)
  t539 = extract<15:8>(v7655)
  t540 = extract<63:56>(v7668)
  t541 = extract<55:48>(v7668)
  t542 = extract<47:40>(v7668)
  t543 = extract<39:32>(v7668)
  t544 = extract<31:24>(v7668)
  t545 = extract<23:16>(v7668)
  t546 = extract<15:8>(v7668)
  t547 = extract<63:56>(v7295)
  t548 = extract<55:48>(v7295)
  t549 = extract<47:40>(v7295)
  t550 = extract<39:32>(v7295)
  t551 = extract<31:24>(v7295)
  t552 = extract<23:16>(v7295)
  t553 = extract<15:8>(v7295)
  t554 = extract<63:56>(v7540)
  t555 = extract<55:48>(v7540)
  t556 = extract<47:40>(v7540)
  t557 = extract<39:32>(v7540)
  t558 = extract<31:24>(v7540)
  t559 = extract<23:16>(v7540)
  t560 = extract<15:8>(v7540)
  t561 = extract<63:56>(v7767)
  t562 = extract<55:48>(v7767)
  t563 = extract<47:40>(v7767)
  t564 = extract<39:32>(v7767)
  t565 = extract<31:24>(v7767)
  t566 = extract<23:16>(v7767)
  t567 = extract<15:8>(v7767)
  t568 = extract<63:56>(v7836)
  t569 = extract<55:48>(v7836)
  t570 = extract<47:40>(v7836)
  t571 = extract<39:32>(v7836)
  t572 = extract<31:24>(v7836)
  t573 = extract<23:16>(v7836)
  t574 = extract<15:8>(v7836)
  t575 = extract<63:56>(v7918)
  t576 = extract<55:48>(v7918)
  t577 = extract<47:40>(v7918)
  t578 = extract<39:32>(v7918)
  t579 = extract<31:24>(v7918)
  t580 = extract<23:16>(v7918)
  t581 = extract<15:8>(v7918)
  t582 = extract<63:56>(v8111)
  t583 = extract<55:48>(v8111)
  t584 = extract<47:40>(v8111)
  t585 = extract<39:32>(v8111)
  t586 = extract<31:24>(v8111)
  t587 = extract<23:16>(v8111)
  t588 = extract<15:8>(v8111)
  t589 = extract<7:0>(v8403)
  t590 = (0x2 * extract<7:0>(v8403))
  t591 = (0x3 * extract<7:0>(v8403))
  t592 = (0x4 * extract<7:0>(v8403))
  t593 = (0x5 * extract<7:0>(v8403))
  t594 = (0x6 * extract<7:0>(v8403))
  t595 = (0x7 * extract<7:0>(v8403))
  t596 = (0x8 * extract<7:0>(v8403))
  t597 = (0x9 * extract<7:0>(v8403))
  t598 = (0xa * extract<7:0>(v8403))
  t599 = (0xb * extract<7:0>(v8403))
  t600 = (0xc * extract<7:0>(v8403))
  t601 = (0xd * extract<7:0>(v8403))
  t602 = (0xe * extract<7:0>(v8403))
  t603 = (0xf * extract<7:0>(v8403))
  t604 = (0x10 * extract<7:0>(v8403))
  t605 = (0x11 * extract<7:0>(v8403))
  t606 = (0x12 * extract<7:0>(v8403))
  t607 = (0x13 * extract<7:0>(v8403))
  t608 = (0x14 * extract<7:0>(v8403))
  t609 = (0x15 * extract<7:0>(v8403))
  t610 = (0x16 * extract<7:0>(v8403))
  t611 = (0x17 * extract<7:0>(v8403))
  t612 = (0x18 * extract<7:0>(v8403))
  t613 = (0x19 * extract<7:0>(v8403))
  t614 = (0x1a * extract<7:0>(v8403))
  t615 = (0x1b * extract<7:0>(v8403))
  t616 = (0x1c * extract<7:0>(v8403))
  t617 = (0x1d * extract<7:0>(v8403))
  t618 = (0x1e * extract<7:0>(v8403))
  t619 = (0x1f * extract<7:0>(v8403))
  t620 = (0x20 * extract<7:0>(v8403))
  t621 = (0x21 * extract<7:0>(v8403))
  t622 = (0x22 * extract<7:0>(v8403))
  t623 = (0x23 * extract<7:0>(v8403))
  t624 = (0x24 * extract<7:0>(v8403))
  t625 = (0x25 * extract<7:0>(v8403))
  t626 = (0x26 * extract<7:0>(v8403))
  t627 = (0x27 * extract<7:0>(v8403))
  t628 = (0x28 * extract<7:0>(v8403))
  t629 = (0x29 * extract<7:0>(v8403))
  t630 = (0x2a * extract<7:0>(v8403))
  t631 = (0x2b * extract<7:0>(v8403))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14007859d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c1fc9c: mov rbp, rsp
    rbp = v2770;

    // 0x141c1fca6: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141c1fcae: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141c1fcb6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c1fcbe: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141c1fcf2: mov rdx, rdi
    rdx = v2794;

    // 0x141c1fd03: mov r10d, ecx
    r10 = t1;

    // 0x141c1fd06: sub r10d, edx
    r10 = t1;

    // 0x141c1fd09: and r10d, edi
    r10 = t2;

    // 0x141c1fd0c: mov r8d, ecx
    r8 = t3;

    // 0x141c1fd0f: mov rax, rcx
    rax = v2796;

    // 0x141c1fd19: shr r8d, 0xf
    r8 = t4;

    // 0x141c1fd35: seta r9b
    r9 = t5;

    // 0x141c1fd3b: mov r13d, r8d
    r13 = t4;

    // 0x141c1fd3e: sub r13d, ebx
    r13 = t4;

    // 0x141c1fd45: add r13d, r9d
    r13 = t6;

    // 0x141c1fd48: and edi, r13d
    rdi = t7;

    // 0x141c1fd4b: shl r13d, 0xf
    r13 = t8;

    // 0x141c1fd4f: or r13d, r10d
    r13 = t9;

    // 0x141c1fd52: mov r10d, eax
    r10 = t10;

    // 0x141c1fd55: shr r10d, 0x1e
    r10 = t11;

    // 0x141c1fd60: add r8d, r9d
    r8 = t12;

    // 0x141c1fd6a: sete r8b
    r8 = t13;

    // 0x141c1fd6e: and r9b, r8b
    r9 = t14;

    // 0x141c1fd74: seta dil
    rdi = t15;

    // 0x141c1fd78: or dil, r9b
    rdi = t16;

    // 0x141c1fd80: sete r8b
    r8 = t17;

    // 0x141c1fd8c: add dil, r10b
    rdi = t18;

    // 0x141c1fd8f: sub dil, cl
    rdi = t18;

    // 0x141c1fd92: movzx ecx, dil
    rcx = t19;

    // 0x141c1fd96: shl ecx, 0x1e
    rcx = t20;

    // 0x141c1fd99: and r13d, 0x3fffffff
    r13 = t21;

    // 0x141c1fda0: or r13d, ecx
    r13 = t22;

    // 0x141c1fdad: mov r8, r13
    r8 = v3166;

    // 0x141c1fdb0: xor r8, rdi
    r8 = t23;

    // 0x141c1fdb3: imul r8, rdi
    r8 = t24;

    // 0x141c1fdb7: mov rcx, r8
    rcx = v3184;

    // 0x141c1fdba: shr rcx, 0x3c
    rcx = t25;

    // 0x141c1fdbe: mov rax, r8
    rax = v3184;

    // 0x141c1fdc1: shr rax, 0x20
    rax = t26;

    // 0x141c1fdc5: shr rax, cl
    rax = t27;

    // 0x141c1fdc8: xor rax, r8
    rax = t28;

    // 0x141c1fdcb: imul rax, rdi
    rax = t29;

    // 0x141c1fdd9: mov r8, r13
    r8 = v3166;

    // 0x141c1fddc: xor r8, rdi
    r8 = t30;

    // 0x141c1fddf: imul r8, rdi
    r8 = t31;

    // 0x141c1fde3: mov rcx, r8
    rcx = v3235;

    // 0x141c1fde6: shr rcx, 0x3c
    rcx = t32;

    // 0x141c1fdea: mov r9, r8
    r9 = v3235;

    // 0x141c1fded: shr r9, 0x20
    r9 = t33;

    // 0x141c1fdf1: shr r9, cl
    r9 = t34;

    // 0x141c1fdf4: xor r9, r8
    r9 = t35;

    // 0x141c1fdf7: imul r9, rdi
    r9 = t36;

    // 0x141c1fdfb: xor r9, rax
    r9 = t37;

    // 0x141c1fe08: xor r8, r9
    r8 = t38;

    // 0x141c1fe15: mov r9, r13
    r9 = v3166;

    // 0x141c1fe18: xor r9, rdi
    r9 = t39;

    // 0x141c1fe1b: imul r9, rdi
    r9 = t40;

    // 0x141c1fe1f: mov rcx, r9
    rcx = v3302;

    // 0x141c1fe22: shr rcx, 0x3c
    rcx = t41;

    // 0x141c1fe26: mov r10, r9
    r10 = v3302;

    // 0x141c1fe29: shr r10, 0x20
    r10 = t42;

    // 0x141c1fe2d: shr r10, cl
    r10 = t43;

    // 0x141c1fe30: xor r10, r9
    r10 = t44;

    // 0x141c1fe33: imul r10, rdi
    r10 = t45;

    // 0x141c1fe37: xor r10, rax
    r10 = t46;

    // 0x141c1fe48: xor rcx, r10
    rcx = t47;

    // 0x141c1fe4d: or rcx, r8
    rcx = t48;

    // 0x141c1fe50: sete dil
    rdi = t49;

    // 0x141c1fe5e: mov r9, r13
    r9 = v3166;

    // 0x141c1fe61: xor r9, r8
    r9 = t50;

    // 0x141c1fe64: imul r9, r8
    r9 = t51;

    // 0x141c1fe68: mov rcx, r9
    rcx = v3396;

    // 0x141c1fe6b: shr rcx, 0x3c
    rcx = t52;

    // 0x141c1fe6f: mov r10, r9
    r10 = v3396;

    // 0x141c1fe72: shr r10, 0x20
    r10 = t53;

    // 0x141c1fe76: shr r10, cl
    r10 = t54;

    // 0x141c1fe79: xor r10, r9
    r10 = t55;

    // 0x141c1fe7c: imul r10, r8
    r10 = t56;

    // 0x141c1fe80: xor r10, rax
    r10 = t57;

    // 0x141c1fe90: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x141c1fe9d: sete al
    rax = t58;

    // 0x141c1fea0: and eax, edi
    rax = t59;

    // 0x141c1fea6: imul rcx, rax
    rcx = t60;

    // 0x141c1fecd: mov r8, rax
    r8 = v3515;

    // 0x141c1fefb: mov r11, rax
    r11 = v3573;

    // 0x141c1ff12: sub rsi, rcx
    rsi = t61;

    // 0x141c1ff15: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2802;

    // 0x141c1ff1c: add rbx, rcx
    rbx = t62;

    // 0x141c1ff1f: or r11, r8
    r11 = v3517;

    // 0x141c1ff22: imul rsi, r11
    rsi = v3606;

    // 0x141c1ff30: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2851;

    // 0x141c1ff34: mov r9, rdx
    r9 = v3645;

    // 0x141c1ff37: xor r9, r8
    r9 = v3643;

    // 0x141c1ff3e: mov rcx, r9
    rcx = v3656;

    // 0x141c1ff45: mov rax, r9
    rax = v3656;

    // 0x141c1ff4f: add rbx, rsi
    rbx = t63;

    // 0x141c1ff63: mov r8, rdx
    r8 = v3645;

    // 0x141c1ff66: xor r8, rsi
    r8 = v3704;

    // 0x141c1ff6d: mov rcx, r8
    rcx = v3715;

    // 0x141c1ff74: mov r9, r8
    r9 = v3715;

    // 0x141c1ff9f: mov r9, rdx
    r9 = v3645;

    // 0x141c1ffa2: xor r9, rsi
    r9 = v3771;

    // 0x141c1ffa9: mov rcx, r9
    rcx = v3782;

    // 0x141c1ffb0: mov r10, r9
    r10 = v3782;

    // 0x141c1ffe8: mov r9, rdx
    r9 = v3645;

    // 0x141c1ffeb: xor r9, r8
    r9 = v3865;

    // 0x141c1fff2: mov rcx, r9
    rcx = v3876;

    // 0x141c1fff9: mov r10, r9
    r10 = v3876;

    // 0x141c20039: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c20048: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c20053: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c20068: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141c2006d: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x141c20075: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141c20081: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141c2008d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141c20099: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141c200b5: mov r8, rdx
    r8 = v3645;

    // 0x141c200d2: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x141c200da: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3462;

    // 0x141c200de: imul rsi, rbx
    rsi = t64;

    // 0x141c200e5: sub rdx, rsi
    rdx = t65;

    // 0x141c200eb: add rcx, rsi
    rcx = t66;

    // 0x141c200ee: imul rdx, r11
    rdx = v4123;

    // 0x141c200f2: add rcx, rdx
    rcx = t67;

    // 0x141c2012b: imul rax, rbx
    rax = t68;

    // 0x141c2012f: sub rdx, rax
    rdx = t69;

    // 0x141c20132: imul rdx, r11
    rdx = v4224;

    // 0x141c20140: add rcx, rax
    rcx = t70;

    // 0x141c20143: add rcx, rdx
    rcx = t71;

    // 0x141c2017b: mov rcx, r14
    rcx = v2792;

    // 0x141c20198: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4356;

    // 0x141c201b7: mov rdi, rsi
    rdi = v4404;

    // 0x141c201de: mov rdx, rcx
    rdx = v4446;

    // 0x141c201e1: mov rax, r10
    rax = v4021;

    // 0x141c201e4: shr rax, 0x28
    rax = t72;

    // 0x141c201ec: mov rsi, r8
    rsi = v4084;

    // 0x141c201ef: mov rbx, r8
    rbx = v4084;

    // 0x141c201fa: add rsi, rax
    rsi = v4465;

    // 0x141c201fd: imul rdx, rdi
    rdx = v4454;

    // 0x141c2020f: mov rdi, r9
    rdi = v4019;

    // 0x141c20212: and rdi, r11
    rdi = t73;

    // 0x141c2021f: mov rcx, r8
    rcx = v4084;

    // 0x141c20225: and rax, r10
    rax = t74;

    // 0x141c2022b: mov rcx, rsi
    rcx = v4484;

    // 0x141c20236: add rsi, rax
    rsi = v4536;

    // 0x141c2023b: mov r8, rsi
    r8 = v4557;

    // 0x141c20241: add r8, r8
    r8 = v4575;

    // 0x141c20244: lea rax, [rsi + r9]
    rax = v4019;

    // 0x141c20248: mov rdx, rax
    rdx = v4590;

    // 0x141c2024b: sub rax, r8
    rax = v4590;

    // 0x141c20258: mov r12, rsi
    r12 = v4557;

    // 0x141c20269: mov rcx, r9
    rcx = v4019;

    // 0x141c2026c: shr rcx, 0x24
    rcx = t75;

    // 0x141c20276: and rdx, r11
    rdx = t76;

    // 0x141c20279: shr r9, 0x25
    r9 = t77;

    // 0x141c20280: adc r12d, r9d
    r12 = t78;

    // 0x141c20283: and rax, r11
    rax = t79;

    // 0x141c20289: sbb r12d, esi
    r12 = t78;

    // 0x141c2028c: shl r12, 0x25
    r12 = t80;

    // 0x141c20290: or r12, rax
    r12 = t81;

    // 0x141c2029d: mov rax, r10
    rax = v4021;

    // 0x141c202a0: and rax, rcx
    rax = t82;

    // 0x141c202aa: mov rdx, r10
    rdx = v4021;

    // 0x141c202b4: shr rdx, 0x26
    rdx = t83;

    // 0x141c202bb: mov rax, rbx
    rax = v4471;

    // 0x141c202cc: add rax, rcx
    rax = v4756;

    // 0x141c202d1: mov r9, qword ptr [rbp - 0x78]
    r9 = v4036;

    // 0x141c202da: lea r8d, [rax + r9]
    r8 = t84;

    // 0x141c202de: mov edx, r8d
    rdx = t84;

    // 0x141c202e1: sub r8d, ecx
    r8 = t84;

    // 0x141c202e4: mov rcx, r9
    rcx = v4822;

    // 0x141c202e7: shr rcx, 0x17
    rcx = t85;

    // 0x141c202eb: mov rsi, rax
    rsi = v4812;

    // 0x141c202f9: mov ebx, r9d
    rbx = t86;

    // 0x141c202fc: and ebx, edi
    rbx = t87;

    // 0x141c202fe: and edx, edi
    rdx = t88;

    // 0x141c20300: and r8d, edi
    r8 = t89;

    // 0x141c20303: mov rcx, r9
    rcx = v4822;

    // 0x141c20306: mov r11, r9
    r11 = v4822;

    // 0x141c20309: shr rcx, 0x18
    rcx = t90;

    // 0x141c2030d: mov r15, rax
    r15 = v4812;

    // 0x141c20314: lea r9d, [r15 + rcx]
    r9 = t91;

    // 0x141c20318: and ecx, edi
    rcx = t92;

    // 0x141c2032d: add r9d, r14d
    r9 = t91;

    // 0x141c20330: mov ebx, r9d
    rbx = t91;

    // 0x141c20333: and ebx, edi
    rbx = t93;

    // 0x141c20335: sub r9d, esi
    r9 = t91;

    // 0x141c20338: sub r9d, r10d
    r9 = t91;

    // 0x141c2033b: and edi, r9d
    rdi = t94;

    // 0x141c2033e: shl r9, 0x18
    r9 = t95;

    // 0x141c20342: or r8, r9
    r8 = t96;

    // 0x141c20345: mov rdx, r11
    rdx = v4908;

    // 0x141c20348: mov r9, r11
    r9 = v4908;

    // 0x141c2034b: shr r9, 0x30
    r9 = t97;

    // 0x141c2034f: mov r11, rax
    r11 = v4812;

    // 0x141c20361: seta dl
    rdx = t98;

    // 0x141c20376: or ecx, edx
    rcx = t99;

    // 0x141c20397: add r11d, r9d
    r11 = t100;

    // 0x141c2039a: add r11d, ecx
    r11 = t101;

    // 0x141c2039d: sub r11d, edi
    r11 = t101;

    // 0x141c203aa: and rax, r8
    rax = t102;

    // 0x141c203ad: shl r11, 0x30
    r11 = t103;

    // 0x141c203b1: or rax, r11
    rax = t104;

    // 0x141c203bb: sub rax, r12
    rax = t105;

    // 0x141c203be: imul rax, qword ptr [rbp - 0x20]
    rax = v5248;

    // 0x141c203c3: add rax, r12
    rax = t106;

    // 0x141c203c6: mov rcx, qword ptr [rbp - 8]
    rcx = v4368;

    // 0x141c203ca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4492;

    // 0x141c203dc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2851;

    // 0x141c203e0: mov rdx, rdi
    rdx = v5285;

    // 0x141c203e3: xor rdx, rax
    rdx = v5283;

    // 0x141c203ea: mov rcx, rdx
    rcx = v5296;

    // 0x141c203f1: mov rsi, rdx
    rsi = v5296;

    // 0x141c20406: mov r9, rsi
    r9 = v5336;

    // 0x141c20417: mov rsi, rdi
    rsi = v5285;

    // 0x141c2041a: mov r10, rdi
    r10 = v5285;

    // 0x141c2041d: xor rsi, rdx
    rsi = v5356;

    // 0x141c20424: mov rcx, rsi
    rcx = v5369;

    // 0x141c2042b: mov rax, rsi
    rax = v5369;

    // 0x141c20442: mov r8, r10
    r8 = v5360;

    // 0x141c20445: xor r8, rdi
    r8 = v5405;

    // 0x141c2044c: mov rcx, r8
    rcx = v5416;

    // 0x141c20453: mov rsi, r8
    rsi = v5416;

    // 0x141c20475: mov rdi, r10
    rdi = v5360;

    // 0x141c20478: xor rdi, rdx
    rdi = v5467;

    // 0x141c2047f: mov rcx, rdi
    rcx = v5478;

    // 0x141c20486: mov r8, rdi
    r8 = v5478;

    // 0x141c204b7: mov r8, rdx
    r8 = v5543;

    // 0x141c204cb: mov rsi, r10
    rsi = v5360;

    // 0x141c204ce: xor rsi, rdx
    rsi = v5563;

    // 0x141c204d5: mov rcx, rsi
    rcx = v5574;

    // 0x141c204dc: mov rdi, rsi
    rdi = v5574;

    // 0x141c20539: sub r11, rax
    r11 = v5695;

    // 0x141c2053c: imul r11, rcx
    r11 = v5697;

    // 0x141c2054a: xor r13, rdx
    r13 = t107;

    // 0x141c2054d: imul r13, rdx
    r13 = t108;

    // 0x141c20551: mov rcx, r13
    rcx = v5718;

    // 0x141c20554: shr rcx, 0x3c
    rcx = t109;

    // 0x141c20558: mov rsi, r13
    rsi = v5718;

    // 0x141c2055b: shr rsi, 0x20
    rsi = t110;

    // 0x141c2055f: shr rsi, cl
    rsi = t111;

    // 0x141c20562: add r11, rax
    r11 = v5705;

    // 0x141c20565: xor rsi, r13
    rsi = t112;

    // 0x141c20568: imul rsi, rdx
    rsi = t113;

    // 0x141c2056c: xor rsi, qword ptr [rbp - 0x28]
    rsi = t114;

    // 0x141c20577: mov rax, rsi
    rax = v5766;

    // 0x141c2057a: sub rax, r11
    rax = t115;

    // 0x141c20587: add r10, rax
    r10 = t116;

    // 0x141c20594: mov r14, qword ptr [rbp - 0x48]
    r14 = v4049;

    // 0x141c20598: mov rdi, r14
    rdi = v5806;

    // 0x141c2059b: xor rdi, rax
    rdi = t117;

    // 0x141c2059e: imul rdi, rax
    rdi = t118;

    // 0x141c205a2: mov rcx, rdi
    rcx = v5817;

    // 0x141c205a5: shr rcx, 0x3c
    rcx = t119;

    // 0x141c205a9: mov rdx, rdi
    rdx = v5817;

    // 0x141c205ac: shr rdx, 0x20
    rdx = t120;

    // 0x141c205b0: shr rdx, cl
    rdx = t121;

    // 0x141c205b3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3462;

    // 0x141c205b7: and esi, ebx
    rsi = t122;

    // 0x141c205bd: xor rdx, rdi
    rdx = t123;

    // 0x141c205c0: imul rdx, rax
    rdx = t124;

    // 0x141c205ce: mov rdi, r14
    rdi = v5806;

    // 0x141c205d1: xor rdi, rax
    rdi = t125;

    // 0x141c205d4: imul rdi, rax
    rdi = t126;

    // 0x141c205d8: mov rcx, rdi
    rcx = v5889;

    // 0x141c205db: shr rcx, 0x3c
    rcx = t127;

    // 0x141c205df: mov r8, rdi
    r8 = v5889;

    // 0x141c205e2: shr r8, 0x20
    r8 = t128;

    // 0x141c205e6: shr r8, cl
    r8 = t129;

    // 0x141c205e9: xor r8, rdi
    r8 = t130;

    // 0x141c205ec: imul r8, rax
    r8 = t131;

    // 0x141c205f0: xor r8, rdx
    r8 = t132;

    // 0x141c205fd: xor rdi, r8
    rdi = t133;

    // 0x141c2060a: mov r8, r14
    r8 = v5806;

    // 0x141c2060d: xor r8, rax
    r8 = t134;

    // 0x141c20610: imul r8, rax
    r8 = t135;

    // 0x141c20614: mov rcx, r8
    rcx = v5956;

    // 0x141c20617: shr rcx, 0x3c
    rcx = t136;

    // 0x141c2061b: mov r9, r8
    r9 = v5956;

    // 0x141c2061e: shr r9, 0x20
    r9 = t137;

    // 0x141c20622: shr r9, cl
    r9 = t138;

    // 0x141c20625: xor r9, r8
    r9 = t139;

    // 0x141c20628: imul r9, rax
    r9 = t140;

    // 0x141c2062c: xor r9, rdx
    r9 = t141;

    // 0x141c20639: xor rcx, r9
    rcx = t142;

    // 0x141c2063c: imul r10, rsi
    r10 = t143;

    // 0x141c20640: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3515;

    // 0x141c20649: lea rax, [r11 + r10]
    rax = t144;

    // 0x141c2064d: mov r13, r10
    r13 = v6012;

    // 0x141c20661: sub r15, rax
    r15 = t145;

    // 0x141c20664: neg rax
    rax = t146;

    // 0x141c2066f: imul r15, r8
    r15 = v6044;

    // 0x141c20673: or rcx, rdi
    rcx = t147;

    // 0x141c20676: sete dil
    rdi = t148;

    // 0x141c20684: mov r10, r14
    r10 = v5806;

    // 0x141c20687: xor r10, r8
    r10 = t149;

    // 0x141c2068a: imul r10, r8
    r10 = t150;

    // 0x141c2068e: mov rcx, r10
    rcx = v6097;

    // 0x141c20691: shr rcx, 0x3c
    rcx = t151;

    // 0x141c20695: mov rbx, r10
    rbx = v6097;

    // 0x141c20698: shr rbx, 0x20
    rbx = t152;

    // 0x141c2069c: shr rbx, cl
    rbx = t153;

    // 0x141c2069f: and dil, sil
    rdi = t154;

    // 0x141c206a2: xor rbx, r10
    rbx = t155;

    // 0x141c206a5: imul rbx, r8
    rbx = t156;

    // 0x141c206a9: xor rbx, rdx
    rbx = t157;

    // 0x141c206bb: sete sil
    rsi = t158;

    // 0x141c206bf: mov r9, rsi
    r9 = v6168;

    // 0x141c206cc: mov rsi, r14
    rsi = v5806;

    // 0x141c206cf: xor rsi, r8
    rsi = t159;

    // 0x141c206d2: imul rsi, r8
    rsi = t160;

    // 0x141c206d6: mov rcx, rsi
    rcx = v6183;

    // 0x141c206d9: shr rcx, 0x3c
    rcx = t161;

    // 0x141c206dd: mov rbx, rsi
    rbx = v6183;

    // 0x141c206e0: shr rbx, 0x20
    rbx = t162;

    // 0x141c206e4: shr rbx, cl
    rbx = t163;

    // 0x141c206e7: movzx ecx, dil
    rcx = t164;

    // 0x141c206eb: and r9d, ecx
    r9 = t165;

    // 0x141c206f2: xor rbx, rsi
    rbx = t166;

    // 0x141c206f5: imul rbx, r8
    rbx = t167;

    // 0x141c206f9: xor rbx, rdx
    rbx = t168;

    // 0x141c206fc: mov rcx, rbx
    rcx = v6246;

    // 0x141c206ff: sub rcx, r11
    rcx = t169;

    // 0x141c20702: sub rcx, r13
    rcx = t170;

    // 0x141c20705: sub rcx, r15
    rcx = t171;

    // 0x141c20712: add r8, rcx
    r8 = t172;

    // 0x141c20715: imul r8, r9
    r8 = t173;

    // 0x141c20719: lea rcx, [r15 + r8]
    rcx = t174;

    // 0x141c20724: sub rax, rcx
    rax = t175;

    // 0x141c20731: add rdi, rax
    rdi = t176;

    // 0x141c2073e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4006;

    // 0x141c20745: mov r14, r10
    r14 = v6326;

    // 0x141c2074f: mov rcx, r14
    rcx = v6337;

    // 0x141c20756: mov rsi, r14
    rsi = v6337;

    // 0x141c2076d: mov rax, r10
    rax = v6326;

    // 0x141c20777: mov rcx, rax
    rcx = v6384;

    // 0x141c2077e: mov r14, rax
    r14 = v6384;

    // 0x141c207a0: mov rdx, r10
    rdx = v6326;

    // 0x141c207aa: mov rcx, rdx
    rcx = v6446;

    // 0x141c207b1: mov r9, rdx
    r9 = v6446;

    // 0x141c207ec: mov r9, r10
    r9 = v6326;

    // 0x141c207f6: mov rcx, r9
    rcx = v6529;

    // 0x141c207fd: mov r14, r9
    r14 = v6529;

    // 0x141c2081e: mov r9, qword ptr [rbp - 0x20]
    r9 = v4404;

    // 0x141c20825: mov r14, qword ptr [rbp - 0x70]
    r14 = v2798;

    // 0x141c20833: imul rdi, rcx
    rdi = v6316;

    // 0x141c20851: mov r9, r10
    r9 = v6326;

    // 0x141c2085b: mov rcx, r9
    rcx = v6644;

    // 0x141c20862: mov rdx, r9
    rdx = v6644;

    // 0x141c20876: mov rax, rdx
    rax = v6684;

    // 0x141c2087c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6012;

    // 0x141c20883: sub rax, rsi
    rax = t177;

    // 0x141c20886: sub rax, r15
    rax = t178;

    // 0x141c20889: sub rax, r8
    rax = t179;

    // 0x141c2088c: sub rax, rdi
    rax = t180;

    // 0x141c20899: add rcx, rax
    rcx = t181;

    // 0x141c208a3: add r11, rsi
    r11 = t182;

    // 0x141c208a6: add r11, qword ptr [rbp - 0xa8]
    r11 = t183;

    // 0x141c208ad: add r11, rdi
    r11 = t184;

    // 0x141c208ba: add rax, r11
    rax = t185;

    // 0x141c208bd: mov r10, r13
    r10 = v6626;

    // 0x141c208c4: add rax, rcx
    rax = v6779;

    // 0x141c208cb: mov rdi, r14
    rdi = v6589;

    // 0x141c208d5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3993;

    // 0x141c208d9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4023;

    // 0x141c208dd: sub r8, rsi
    r8 = t186;

    // 0x141c208ea: mov r11, qword ptr [rbp - 0x10]
    r11 = v6217;

    // 0x141c208ee: mov rax, r11
    rax = v6857;

    // 0x141c208f1: or rax, rcx
    rax = v6859;

    // 0x141c208f4: imul rax, r8
    rax = t187;

    // 0x141c208f8: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4019;

    // 0x141c208ff: mov rcx, r9
    rcx = v6872;

    // 0x141c20902: sub rcx, rsi
    rcx = t188;

    // 0x141c20905: add rsi, rax
    rsi = t189;

    // 0x141c20908: sub rcx, rax
    rcx = t190;

    // 0x141c2090b: sub r8, rax
    r8 = t191;

    // 0x141c2090e: mov r15, qword ptr [rbp - 0x38]
    r15 = v6598;

    // 0x141c20912: imul rcx, r15
    rcx = v6892;

    // 0x141c20916: add rsi, rcx
    rsi = t192;

    // 0x141c20919: mov rax, r8
    rax = v6900;

    // 0x141c2091c: sub rax, rcx
    rax = t193;

    // 0x141c20923: add rax, rsi
    rax = v6914;

    // 0x141c20937: mov rax, r9
    rax = v6872;

    // 0x141c2093a: sub rax, rsi
    rax = t194;

    // 0x141c20947: add rdi, rax
    rdi = t195;

    // 0x141c20957: mov rcx, qword ptr [rbp - 8]
    rcx = v5651;

    // 0x141c20972: or r13, r15
    r13 = v6908;

    // 0x141c20975: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3573;

    // 0x141c2097c: mov r9, qword ptr [rbp - 0x28]
    r9 = v6060;

    // 0x141c20980: or rsi, r9
    rsi = v7051;

    // 0x141c20983: or rsi, rcx
    rsi = v7053;

    // 0x141c20989: or rsi, r11
    rsi = t196;

    // 0x141c2098c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5849;

    // 0x141c20990: or rsi, rcx
    rsi = t197;

    // 0x141c20993: imul rdi, rsi
    rdi = t198;

    // 0x141c20997: add rax, rdi
    rax = t199;

    // 0x141c2099e: mov r14, qword ptr [rbp - 0x80]
    r14 = v4161;

    // 0x141c209a2: mov rax, r14
    rax = v7113;

    // 0x141c209ab: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4296;

    // 0x141c209b2: or rdi, rax
    rdi = v7124;

    // 0x141c209c3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2851;

    // 0x141c209c7: sub rax, r8
    rax = v7135;

    // 0x141c209ca: imul rax, qword ptr [rbp - 0x40]
    rax = v7141;

    // 0x141c209dd: add r8, rax
    r8 = v7149;

    // 0x141c209e3: imul rdi, rcx
    rdi = t200;

    // 0x141c209e7: add r8, rdi
    r8 = t201;

    // 0x141c209ea: add rdi, rax
    rdi = t202;

    // 0x141c209ed: sub r12, r8
    r12 = t203;

    // 0x141c209f0: imul r12, r9
    r12 = v7195;

    // 0x141c209f4: add rdi, r12
    rdi = t204;

    // 0x141c209f7: add r12, r8
    r12 = t205;

    // 0x141c209fa: neg rdi
    rdi = t206;

    // 0x141c209fd: mov rax, rdi
    rax = v7223;

    // 0x141c20a00: imul rax, r11
    rax = t207;

    // 0x141c20a04: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5230;

    // 0x141c20a0b: sub rcx, r12
    rcx = t208;

    // 0x141c20a0e: sub rcx, rax
    rcx = t209;

    // 0x141c20a11: sub rdi, rax
    rdi = t210;

    // 0x141c20a14: add r12, rax
    r12 = t211;

    // 0x141c20a17: imul rcx, r15
    rcx = v7247;

    // 0x141c20a1b: sub rdi, rcx
    rdi = t212;

    // 0x141c20a1e: add r12, rcx
    r12 = t213;

    // 0x141c20a25: add r12, rdi
    r12 = v7283;

    // 0x141c20a32: mov r8, r14
    r8 = v7113;

    // 0x141c20a38: add rax, rax
    rax = v7307;

    // 0x141c20a45: lea r11, [r14 + rdi]
    r11 = v7322;

    // 0x141c20a49: mov r15, r11
    r15 = v7324;

    // 0x141c20a4c: sub r11, rax
    r11 = v7324;

    // 0x141c20a5c: mov rcx, r14
    rcx = v7113;

    // 0x141c20aa8: mov rdi, qword ptr [rbp - 8]
    rdi = v7003;

    // 0x141c20aac: or rdi, qword ptr [rbp - 0x88]
    rdi = v3573;

    // 0x141c20ab3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4021;

    // 0x141c20aba: add r11, rax
    r11 = t214;

    // 0x141c20abd: or rdi, qword ptr [rbp - 0x18]
    rdi = v5849;

    // 0x141c20ac1: imul rdi, r11
    rdi = t215;

    // 0x141c20ac5: add r9, rdi
    r9 = t216;

    // 0x141c20ac8: mov r14, qword ptr [rbp - 0x78]
    r14 = v4036;

    // 0x141c20acc: add rax, r14
    rax = t217;

    // 0x141c20acf: sub rax, rdi
    rax = t218;

    // 0x141c20ad2: sub r11, rdi
    r11 = t219;

    // 0x141c20ad5: imul rax, qword ptr [rbp - 0x28]
    rax = v7493;

    // 0x141c20ada: add r9, rax
    r9 = t220;

    // 0x141c20add: sub r11, rax
    r11 = t221;

    // 0x141c20ae0: or r13, qword ptr [rbp - 0x10]
    r13 = t222;

    // 0x141c20ae4: imul r11, r13
    r11 = t223;

    // 0x141c20ae8: add r11, r9
    r11 = t224;

    // 0x141c20af5: mov r15, qword ptr [rbp - 0x80]
    r15 = v4161;

    // 0x141c20af9: mov rdi, r15
    rdi = v7550;

    // 0x141c20aff: add rdi, rdi
    rdi = v7554;

    // 0x141c20b02: add r15, rax
    r15 = v7548;

    // 0x141c20b05: mov r9, r15
    r9 = v7569;

    // 0x141c20b08: sub r15, rdi
    r15 = v7569;

    // 0x141c20b27: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x141c20b2e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6793;

    // 0x141c20b35: mov r8, qword ptr [rbp - 0x30]
    r8 = v6936;

    // 0x141c20b3d: mov r8, qword ptr [rbp - 0x58]
    r8 = v7094;

    // 0x141c20b53: mov r12, rax
    r12 = v7640;

    // 0x141c20b84: add rdi, qword ptr [rbp - 0x108]
    rdi = t225;

    // 0x141c20b8b: imul rdi, rsi
    rdi = t226;

    // 0x141c20b8f: add rdi, rax
    rdi = t227;

    // 0x141c20ba4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2798;

    // 0x141c20bab: sub r14, rax
    r14 = t228;

    // 0x141c20bb8: add rcx, r14
    rcx = t229;

    // 0x141c20bbb: or r13, qword ptr [rbp - 0x60]
    r13 = v7529;

    // 0x141c20bcc: imul rcx, r13
    rcx = t230;

    // 0x141c20bd0: add rsi, rcx
    rsi = t231;

    // 0x141c20be8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x141c20bef: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4062;

    // 0x141c20bf6: sub rcx, rsi
    rcx = t232;

    // 0x141c20bf9: sub rcx, rax
    rcx = t233;

    // 0x141c20bfc: mov rdi, rcx
    rdi = v7876;

    // 0x141c20c09: add rcx, rdi
    rcx = t234;

    // 0x141c20c0c: imul rcx, r13
    rcx = t235;

    // 0x141c20c20: add rsi, rcx
    rsi = t236;

    // 0x141c20c35: mov r9, qword ptr [rbp - 0x90]
    r9 = v3980;

    // 0x141c20c3f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3937;

    // 0x141c20c54: sub rax, rcx
    rax = v7955;

    // 0x141c20c57: mov r10, qword ptr [rbp - 0x40]
    r10 = v5677;

    // 0x141c20c5b: imul rax, r10
    rax = v7957;

    // 0x141c20c5f: add rax, rcx
    rax = v7967;

    // 0x141c20c62: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5766;

    // 0x141c20c69: sub rsi, rax
    rsi = t237;

    // 0x141c20c76: add rcx, rsi
    rcx = t238;

    // 0x141c20c79: mov r14, qword ptr [rbp - 0x18]
    r14 = v5849;

    // 0x141c20c7d: imul rcx, r14
    rcx = t239;

    // 0x141c20c81: sub rbx, rax
    rbx = t240;

    // 0x141c20c84: sub rbx, rcx
    rbx = t241;

    // 0x141c20c91: add rsi, rbx
    rsi = t242;

    // 0x141c20c94: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6217;

    // 0x141c20c98: imul rsi, rbx
    rsi = t243;

    // 0x141c20c9f: sub rdx, rcx
    rdx = t244;

    // 0x141c20ca2: sub rdx, rsi
    rdx = t245;

    // 0x141c20caf: add rdi, rdx
    rdi = t246;

    // 0x141c20cb5: add rax, rcx
    rax = t247;

    // 0x141c20cb8: add rax, rsi
    rax = t248;

    // 0x141c20cc5: add rcx, rax
    rcx = t249;

    // 0x141c20cc8: mov r11, qword ptr [rbp - 0x48]
    r11 = v6626;

    // 0x141c20cd0: add rcx, rdi
    rcx = v8097;

    // 0x141c20d0c: add rax, rcx
    rax = v8165;

    // 0x141c20d0f: imul rax, r10
    rax = v8167;

    // 0x141c20d23: imul rdx, r14
    rdx = t250;

    // 0x141c20d27: sub rcx, rdx
    rcx = t251;

    // 0x141c20d34: add rsi, rcx
    rsi = t252;

    // 0x141c20d37: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8211;

    // 0x141c20d3c: sub rcx, rsi
    rcx = t253;

    // 0x141c20d49: add rdi, rcx
    rdi = t254;

    // 0x141c20d4c: imul rdi, rbx
    rdi = t255;

    // 0x141c20d50: sub rcx, rdi
    rcx = t256;

    // 0x141c20d5d: add r8, rcx
    r8 = t257;

    // 0x141c20d60: imul r8, qword ptr [rbp - 0x38]
    r8 = v8255;

    // 0x141c20d65: sub rcx, r8
    rcx = t258;

    // 0x141c20d73: add rax, rdx
    rax = t259;

    // 0x141c20d76: add rax, rsi
    rax = t260;

    // 0x141c20d79: add rax, rdi
    rax = t261;

    // 0x141c20d7c: add rax, r8
    rax = t262;

    // 0x141c20d7f: add rax, rcx
    rax = v8311;

    // 0x141c20d8c: add rcx, rax
    rcx = t263;

    // 0x141c20d8f: add rcx, qword ptr [rbp - 0x20]
    rcx = t264;

    // 0x141c20d9a: pop rbp
    rbp = v2057;

    // 0x1404394d5: mov rsp, r12
    rsp = v7703;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7655;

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
    r14 = v7668;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7295;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7540;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7767;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7836;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7918;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404394e5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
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
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x140470713: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400785ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400785bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c1fc9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c1fcd3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2802;

    // 0x141c1fce1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x141c1fd03: mov r10d, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x141c1fd09: and r10d, edi
    *(bytes<0>*)<sym> = t350;

    // 0x141c1fd0c: mov r8d, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x141c1fd12: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t351;
    *(uint8_t*)0x7fff001fed2e = t352;
    *(uint8_t*)0x7fff001fed2d = t353;
    *(uint8_t*)0x7fff001fed2c = t354;
    *(uint8_t*)0x7fff001fed2b = t355;
    *(uint8_t*)0x7fff001fed2a = t356;
    *(uint8_t*)0x7fff001fed29 = t357;
    *(uint64_t*)0x7fff001fed28 = v2796;

    // 0x141c1fd19: shr r8d, 0xf
    *(bytes<0>*)<sym> = t358;

    // 0x141c1fd1f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2851;

    // 0x141c1fd28: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1fd31: cmp r11w, r10w
    *(bytes<0>*)<sym> = t359;

    // 0x141c1fd45: add r13d, r9d
    *(bytes<0>*)<sym> = t360;

    // 0x141c1fd48: and edi, r13d
    *(bytes<0>*)<sym> = t361;

    // 0x141c1fd4b: shl r13d, 0xf
    *(bytes<0>*)<sym> = t362;

    // 0x141c1fd4f: or r13d, r10d
    *(bytes<0>*)<sym> = t363;

    // 0x141c1fd52: mov r10d, eax
    *(bytes<0>*)<sym> = t364;

    // 0x141c1fd55: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t365;

    // 0x141c1fd60: add r8d, r9d
    *(bytes<0>*)<sym> = t360;

    // 0x141c1fd63: test r8d, 0x7fff
    *(bytes<0>*)<sym> = t366;

    // 0x141c1fd71: cmp bx, di
    *(bytes<0>*)<sym> = t367;

    // 0x141c1fd7b: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1fd92: movzx ecx, dil
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x141c1fd96: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t370;

    // 0x141c1fd99: and r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t371;

    // 0x141c1fda0: or r13d, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x141c1fe3a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t373;
    *(uint8_t*)0x7fff001fee0e = t374;
    *(uint8_t*)0x7fff001fee0d = t375;
    *(uint8_t*)0x7fff001fee0c = t376;
    *(uint8_t*)0x7fff001fee0b = t377;
    *(uint8_t*)0x7fff001fee0a = t378;
    *(uint8_t*)0x7fff001fee09 = t379;
    *(uint64_t*)0x7fff001fee08 = v3220;

    // 0x141c1fe8d: cmp r10, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x141c1fea0: and eax, edi
    *(bytes<0>*)<sym> = t381;

    // 0x141c1fea2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t382;
    *(uint8_t*)0x7fff001fee1e = t383;
    *(uint8_t*)0x7fff001fee1d = t384;
    *(uint8_t*)0x7fff001fee1c = t385;
    *(uint8_t*)0x7fff001fee1b = t386;
    *(uint8_t*)0x7fff001fee1a = t387;
    *(uint8_t*)0x7fff001fee19 = t388;
    *(uint64_t*)0x7fff001fee18 = v3462;

    // 0x141c1feb4: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x6e015e5255604dd5;

    // 0x141c1fec7: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x6e015e5255604dd6;

    // 0x141c1fed0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3515;

    // 0x141c1fee0: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x82ffc587300af25e;

    // 0x141c1fee6: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141c1fef5: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x82ffc587300af25d;

    // 0x141c1fefe: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3573;

    // 0x141c1ffc4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3700;

    // 0x141c20017: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeff4ad9f7886765c;

    // 0x141c20024: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3937;

    // 0x141c20041: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3961;

    // 0x141c2004c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x25;
    *(uint8_t*)0x7fff001feda6 = 0x59;
    *(uint8_t*)0x7fff001feda5 = 0x2;
    *(uint8_t*)0x7fff001feda4 = 0x78;
    *(uint8_t*)0x7fff001feda3 = 0x36;
    *(uint8_t*)0x7fff001feda2 = 0x56;
    *(uint8_t*)0x7fff001feda1 = 0xae;
    *(uint64_t*)0x7fff001feda0 = v3980;

    // 0x141c20058: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t389;
    *(uint8_t*)0x7fff001fee06 = t390;
    *(uint8_t*)0x7fff001fee05 = t391;
    *(uint8_t*)0x7fff001fee04 = t392;
    *(uint8_t*)0x7fff001fee03 = t393;
    *(uint8_t*)0x7fff001fee02 = t394;
    *(uint8_t*)0x7fff001fee01 = t395;
    *(uint64_t*)0x7fff001fee00 = v3993;

    // 0x141c20061: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v4006;

    // 0x141c2007d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t396;
    *(uint8_t*)0x7fff001fedde = t397;
    *(uint8_t*)0x7fff001feddd = t398;
    *(uint8_t*)0x7fff001feddc = t399;
    *(uint8_t*)0x7fff001feddb = t400;
    *(uint8_t*)0x7fff001fedda = t401;
    *(uint8_t*)0x7fff001fedd9 = t402;
    *(uint64_t*)0x7fff001fedd8 = v4023;

    // 0x141c20089: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t403;
    *(uint8_t*)0x7fff001fedbe = t404;
    *(uint8_t*)0x7fff001fedbd = t405;
    *(uint8_t*)0x7fff001fedbc = t406;
    *(uint8_t*)0x7fff001fedbb = t407;
    *(uint8_t*)0x7fff001fedba = t408;
    *(uint8_t*)0x7fff001fedb9 = t409;
    *(uint64_t*)0x7fff001fedb8 = v4036;

    // 0x141c20095: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t410;
    *(uint8_t*)0x7fff001fedee = t411;
    *(uint8_t*)0x7fff001feded = t412;
    *(uint8_t*)0x7fff001fedec = t413;
    *(uint8_t*)0x7fff001fedeb = t414;
    *(uint8_t*)0x7fff001fedea = t415;
    *(uint8_t*)0x7fff001fede9 = t416;
    *(uint64_t*)0x7fff001fede8 = v4049;

    // 0x141c200a1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t417;
    *(uint8_t*)0x7fff001fed3e = t418;
    *(uint8_t*)0x7fff001fed3d = t419;
    *(uint8_t*)0x7fff001fed3c = t420;
    *(uint8_t*)0x7fff001fed3b = t421;
    *(uint8_t*)0x7fff001fed3a = t422;
    *(uint8_t*)0x7fff001fed39 = t423;
    *(uint64_t*)0x7fff001fed38 = v4062;

    // 0x141c20103: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4161;

    // 0x141c20111: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xfc;
    *(uint8_t*)0x7fff001fedc6 = 0xae;
    *(uint8_t*)0x7fff001fedc5 = 0x9a;
    *(uint8_t*)0x7fff001fedc4 = 0x11;
    *(uint8_t*)0x7fff001fedc3 = 0xc8;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0x12;
    *(uint64_t*)0x7fff001fedc0 = v2798;

    // 0x141c20136: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141c20158: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4296;

    // 0x141c2016b: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x29;
    *(uint32_t*)0x7fff001fed20 = 0x29;

    // 0x141c201a0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4368;

    // 0x141c201b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1fa84192398f0d34;

    // 0x141c201ba: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4404;

    // 0x141c20201: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4492;

    // 0x141c20251: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141c20262: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t424;
    *(uint8_t*)0x7fff001fed6e = t425;
    *(uint8_t*)0x7fff001fed6d = t426;
    *(uint8_t*)0x7fff001fed6c = t427;
    *(uint8_t*)0x7fff001fed6b = t428;
    *(uint8_t*)0x7fff001fed6a = t429;
    *(uint8_t*)0x7fff001fed69 = t430;
    *(uint64_t*)0x7fff001fed68 = v4019;

    // 0x141c2027d: cmp rdx, rdi
    *(bytes<0>*)<sym> = t431;

    // 0x141c20280: adc r12d, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x141c20286: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c202ad: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v4021;

    // 0x141c202da: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t440;

    // 0x141c202f9: mov ebx, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x141c202fc: and ebx, edi
    *(bytes<0>*)<sym> = t441;

    // 0x141c202fe: and edx, edi
    *(bytes<0>*)<sym> = t442;

    // 0x141c20300: and r8d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x141c20314: lea r9d, [r15 + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x141c20318: and ecx, edi
    *(bytes<0>*)<sym> = t444;

    // 0x141c2031d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20326: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20333: and ebx, edi
    *(bytes<0>*)<sym> = t445;

    // 0x141c2033b: and edi, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x141c2035f: cmp ecx, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x141c20369: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20376: or ecx, edx
    *(bytes<0>*)<sym> = t448;

    // 0x141c2037a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20386: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20397: add r11d, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x141c2039a: add r11d, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x141c203b4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t451;
    *(uint8_t*)0x7fff001fed7e = t452;
    *(uint8_t*)0x7fff001fed7d = t453;
    *(uint8_t*)0x7fff001fed7c = t454;
    *(uint8_t*)0x7fff001fed7b = t455;
    *(uint8_t*)0x7fff001fed7a = t456;
    *(uint8_t*)0x7fff001fed79 = t457;
    *(uint64_t*)0x7fff001fed78 = v5230;

    // 0x141c203ce: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = t458;
    *(uint8_t*)0x7fff001ff00e = t459;
    *(uint8_t*)0x7fff001ff00d = t460;
    *(uint8_t*)0x7fff001ff00c = t461;
    *(uint8_t*)0x7fff001ff00b = t462;
    *(uint8_t*)0x7fff001ff00a = t463;
    *(uint8_t*)0x7fff001ff009 = t464;
    *(uint64_t*)0x7fff001ff008 = v5260;

    // 0x141c20409: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xa2;
    *(uint8_t*)0x7fff001fede6 = 0xb7;
    *(uint8_t*)0x7fff001fede5 = 0xb7;
    *(uint8_t*)0x7fff001fede4 = 0x7d;
    *(uint8_t*)0x7fff001fede3 = 0x99;
    *(uint8_t*)0x7fff001fede2 = 0x9f;
    *(uint8_t*)0x7fff001fede1 = 0xe5;
    *(uint64_t*)0x7fff001fede0 = v5336;

    // 0x141c204ba: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xef;
    *(uint8_t*)0x7fff001fed86 = 0xfd;
    *(uint8_t*)0x7fff001fed85 = 0xdf;
    *(uint8_t*)0x7fff001fed84 = 0xfd;
    *(uint8_t*)0x7fff001fed83 = 0xfa;
    *(uint8_t*)0x7fff001fed82 = 0xb7;
    *(uint8_t*)0x7fff001fed81 = 0x74;
    *(uint64_t*)0x7fff001fed80 = v5543;

    // 0x141c20517: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5651;

    // 0x141c2052b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5677;

    // 0x141c20570: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t465;
    *(uint8_t*)0x7fff001fed76 = t466;
    *(uint8_t*)0x7fff001fed75 = t467;
    *(uint8_t*)0x7fff001fed74 = t468;
    *(uint8_t*)0x7fff001fed73 = t469;
    *(uint8_t*)0x7fff001fed72 = t470;
    *(uint8_t*)0x7fff001fed71 = t471;
    *(uint64_t*)0x7fff001fed70 = v5766;

    // 0x141c205b7: and esi, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x141c205b9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t473;
    *(uint8_t*)0x7fff001fee1e = t474;
    *(uint8_t*)0x7fff001fee1d = t475;
    *(uint8_t*)0x7fff001fee1c = t476;
    *(uint8_t*)0x7fff001fee1b = t477;
    *(uint8_t*)0x7fff001fee1a = t478;
    *(uint8_t*)0x7fff001fee19 = t479;
    *(uint64_t*)0x7fff001fee18 = v5849;

    // 0x141c20650: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t480;
    *(uint8_t*)0x7fff001fed96 = t481;
    *(uint8_t*)0x7fff001fed95 = t482;
    *(uint8_t*)0x7fff001fed94 = t483;
    *(uint8_t*)0x7fff001fed93 = t484;
    *(uint8_t*)0x7fff001fed92 = t485;
    *(uint8_t*)0x7fff001fed91 = t486;
    *(uint64_t*)0x7fff001fed90 = v6012;

    // 0x141c2066b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6060;

    // 0x141c206b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x141c206e7: movzx ecx, dil
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x141c206eb: and r9d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x141c206ee: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
    *(uint64_t*)0x7fff001fee20 = v6217;

    // 0x141c2071d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t498;
    *(uint8_t*)0x7fff001fed8e = t499;
    *(uint8_t*)0x7fff001fed8d = t500;
    *(uint8_t*)0x7fff001fed8c = t501;
    *(uint8_t*)0x7fff001fed8b = t502;
    *(uint8_t*)0x7fff001fed8a = t503;
    *(uint8_t*)0x7fff001fed89 = t504;
    *(uint64_t*)0x7fff001fed88 = v6293;

    // 0x141c2082f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6598;

    // 0x141c208c7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v6793;

    // 0x141c208e6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6839;

    // 0x141c20926: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t512;
    *(uint8_t*)0x7fff001fee06 = t513;
    *(uint8_t*)0x7fff001fee05 = t514;
    *(uint8_t*)0x7fff001fee04 = t515;
    *(uint8_t*)0x7fff001fee03 = t516;
    *(uint8_t*)0x7fff001fee02 = t517;
    *(uint8_t*)0x7fff001fee01 = t518;
    *(uint64_t*)0x7fff001fee00 = v6936;

    // 0x141c2094c: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v5543;

    // 0x141c2095d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7003;

    // 0x141c2096e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6626;

    // 0x141c2099a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t519;
    *(uint8_t*)0x7fff001fedde = t520;
    *(uint8_t*)0x7fff001feddd = t521;
    *(uint8_t*)0x7fff001feddc = t522;
    *(uint8_t*)0x7fff001feddb = t523;
    *(uint8_t*)0x7fff001fedda = t524;
    *(uint8_t*)0x7fff001fedd9 = t525;
    *(uint64_t*)0x7fff001fedd8 = v7094;

    // 0x141c20a6f: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20a7a: cmp r15, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b1a: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b24: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b32: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t526;
    *(uint8_t*)0x7fff001fee46 = t527;
    *(uint8_t*)0x7fff001fee45 = t528;
    *(uint8_t*)0x7fff001fee44 = t529;
    *(uint8_t*)0x7fff001fee43 = t530;
    *(uint8_t*)0x7fff001fee42 = t531;
    *(uint8_t*)0x7fff001fee41 = t532;
    *(uint64_t*)0x7fff001fee40 = v7642;

    // 0x141c20b39: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t533;
    *(uint8_t*)0x7fff001fee4e = t534;
    *(uint8_t*)0x7fff001fee4d = t535;
    *(uint8_t*)0x7fff001fee4c = t536;
    *(uint8_t*)0x7fff001fee4b = t537;
    *(uint8_t*)0x7fff001fee4a = t538;
    *(uint8_t*)0x7fff001fee49 = t539;
    *(uint64_t*)0x7fff001fee48 = v7655;

    // 0x141c20b41: mov qword ptr [rax + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t540;
    *(uint8_t*)0x7fff001fee96 = t541;
    *(uint8_t*)0x7fff001fee95 = t542;
    *(uint8_t*)0x7fff001fee94 = t543;
    *(uint8_t*)0x7fff001fee93 = t544;
    *(uint8_t*)0x7fff001fee92 = t545;
    *(uint8_t*)0x7fff001fee91 = t546;
    *(uint64_t*)0x7fff001fee90 = v7668;

    // 0x141c20b45: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v7295;

    // 0x141c20b4c: mov qword ptr [rax + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v7540;

    // 0x141c20b92: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v7767;

    // 0x141c20bd3: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v7836;

    // 0x141c20c23: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v7918;

    // 0x141c20cd3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t582;
    *(uint8_t*)0x7fff001fefde = t583;
    *(uint8_t*)0x7fff001fefdd = t584;
    *(uint8_t*)0x7fff001fefdc = t585;
    *(uint8_t*)0x7fff001fefdb = t586;
    *(uint8_t*)0x7fff001fefda = t587;
    *(uint8_t*)0x7fff001fefd9 = t588;
    *(uint64_t*)0x7fff001fefd8 = v8111;

    // 0x141c20cec: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x62;
    *(uint8_t*)0x7fff001fefe6 = 0x16;
    *(uint8_t*)0x7fff001fefe5 = 0x1a;
    *(uint8_t*)0x7fff001fefe4 = 0xd5;
    *(uint8_t*)0x7fff001fefe3 = 0xe0;
    *(uint8_t*)0x7fff001fefe2 = 0xda;
    *(uint8_t*)0x7fff001fefe1 = 0xe7;
    *(uint64_t*)0x7fff001fefe0 = v8140;

    // 0x1404394d8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1404394dd;

    // 0x1404394e5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x1404394e9;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;
```
