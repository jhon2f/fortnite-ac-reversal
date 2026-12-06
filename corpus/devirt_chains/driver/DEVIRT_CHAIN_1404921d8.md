# Devirtualized pseudocode — chain driver_1404921d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404921d8` |
| seed | `0xc5fe13a8a7669714` |
| insns_emulated | `4000` |
| expected_insns | `1268` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5516549e8f8cbea9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1230 |
| raw mem_writes | 6471 |
| stmts after lifting | 2517 |
| constant-only writes before fold | 1481 |
| constant-only writes after fold  | 1481 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 898 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xe101fa96bb6334ba
   rdx = 0x8d5522950a9e6315
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5516549e8f8cbeab
```

## CSE common sub-expressions

```
    t1 = (v4132 * v3076)
    t2 = zext<?>(v4143)
    t3 = zext<?>(v4146)
    t4 = (v4174 >> 0x1f)
    t5 = concat(0x0, (((~(v4192) & ~(v4196)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v4200)
    t7 = (v4209 << 0x1f)
    t8 = (v4147 | v4219)
    t9 = (v4139 >> 0x3e)
   t10 = zext<?>(v4257)
   t11 = concat(extract<63:8>(v4258), (((~(v4267) & ~(v4271)) == 1) ? 0x1 : 0x0))
   t12 = concat(0x0, ((v4280 == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, ((((~(v4192) & ~(v4196)) == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)))
   t14 = concat(0x0, (((((~(v4192) & ~(v4196)) == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) | (((~(v4267) & ~(v4271)) == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((((~(v4192) & ~(v4196)) == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) | (((~(v4267) & ~(v4271)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4249)))
   t16 = zext<?>(v4307)
   t17 = (v4308 << 0x3e)
   t18 = (v4226 & v4317)
   t19 = (v4319 | v4310)
   t20 = (v4358 - v4326)
   t21 = (v4757 & v3961)
   t22 = (v4766 & v3961)
   t23 = (v4755 >> 0x21)
   t24 = zext<?>(v4801)
   t25 = (v4802 << 0x21)
   t26 = (v4810 | v4768)
   t27 = (v5501 - v4824)
   t28 = (v5888 - v4824)
   t29 = (v5896 + v5869)
   t30 = (v5920 + v5912)
   t31 = (v6145 ^ v6141)
   t32 = (v6147 * v6141)
   t33 = (v6158 >> 0x3c)
   t34 = (v6167 >> 0x20)
   t35 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
   t36 = (v6185 ^ v6183)
   t37 = (v6187 * v6183)
   t38 = (v6198 >> 0x3c)
   t39 = (v6207 >> 0x20)
   t40 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
   t41 = (v6176 ^ v6154)
   t42 = (v6223 * v6141)
   t43 = (v6216 ^ v6194)
   t44 = (v6234 * v6183)
   t45 = (v6247 ^ v6245)
   t46 = (v6249 * v6245)
   t47 = (v6260 >> 0x3c)
   t48 = (v6269 >> 0x20)
   t49 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t50 = (v6278 ^ v6256)
   t51 = (v6285 * v6245)
   t52 = (v6292 ^ v6241)
   t53 = (v6305 ^ v6303)
   t54 = (v6307 * v6303)
   t55 = (v6318 >> 0x3c)
   t56 = (v6327 >> 0x20)
   t57 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
   t58 = (v6343 ^ v6296)
   t59 = (v6336 ^ v6314)
   t60 = (v6352 * v6303)
   t61 = (v6359 ^ v6241)
   t62 = (v6370 ^ v6363)
   t63 = (v6394 ^ v6241)
   t64 = (v6414 + v6396)
   t65 = (v6372 | v6345)
   t66 = concat(0x0, ((v6436 == 1) ? 0x1 : 0x0))
   t67 = (v6143 ^ v6440)
   t68 = (v6442 * v6440)
   t69 = (v6453 >> 0x3c)
   t70 = (v6462 >> 0x20)
   t71 = (v6464 >> (zext<64>(extract<7:0>(v6455)) & 0x3f))
   t72 = (v6471 ^ v6449)
   t73 = (v6478 * v6440)
   t74 = (v6485 ^ v6241)
   t75 = concat(0x0, ((v6504 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6510)
   t77 = (v6416 * v6518)
   t78 = (v6650 - v6635)
   t79 = (v7050 - v7042)
   t80 = (v7060 + v7052)
   t81 = (v7104 - v7076)
   t82 = (v7171 - v7076)
   t83 = (v7235 - v7076)
   t84 = (v7265 ^ v7261)
   t85 = (v7267 * v7261)
   t86 = (v7278 >> 0x3c)
   t87 = (v7287 >> 0x20)
   t88 = (v7289 >> (zext<64>(extract<7:0>(v7280)) & 0x3f))
   t89 = (v7303 + v7253)
   t90 = (v7296 ^ v7274)
   t91 = (v7313 * v7261)
   t92 = (v7326 ^ v7324)
   t93 = (v7328 * v7324)
   t94 = (v7339 >> 0x3c)
   t95 = (v7348 >> 0x20)
   t96 = (v7350 >> (zext<64>(extract<7:0>(v7341)) & 0x3f))
   t97 = (v7357 ^ v7335)
   t98 = (v7364 * v7324)
   t99 = (v7320 ^ v7371)
  t100 = (v7382 ^ v7375)
  t101 = (v7393 ^ v7391)
  t102 = (v7395 * v7391)
  t103 = (v7406 >> 0x3c)
  t104 = (v7415 >> 0x20)
  t105 = (v7417 >> (zext<64>(extract<7:0>(v7408)) & 0x3f))
  t106 = (v7424 ^ v7402)
  t107 = (v7431 * v7391)
  t108 = (v7438 ^ v7371)
  t109 = (v7451 ^ v7449)
  t110 = (v7453 * v7449)
  t111 = (v7464 >> 0x3c)
  t112 = (v7473 >> 0x20)
  t113 = (v7475 >> (zext<64>(extract<7:0>(v7466)) & 0x3f))
  t114 = (v7489 ^ v7442)
  t115 = (v7491 | v7384)
  t116 = (v7482 ^ v7460)
  t117 = (v7505 * v7449)
  t118 = (v7512 ^ v7371)
  t119 = (v7523 ^ v7516)
  t120 = (v7525 | v7498)
  t121 = concat(0x0, ((v7563 == 1) ? 0x1 : 0x0))
  t122 = (v7580 ^ v7578)
  t123 = (v7582 * v7578)
  t124 = (v7593 >> 0x3c)
  t125 = (v7602 >> 0x20)
  t126 = (v7604 >> (zext<64>(extract<7:0>(v7595)) & 0x3f))
  t127 = (v7611 ^ v7589)
  t128 = (v7618 * v7578)
  t129 = (v7625 ^ v7371)
  t130 = (v7629 - v7076)
  t131 = (v7668 + v7660)
  t132 = (v7076 + v2792)
  t133 = (v7702 + v7725)
  t134 = zext<?>(v7745)
  t135 = zext<?>(v7748)
  t136 = (v7749 + v7749)
  t137 = (v7764 + v7743)
  t138 = (v7766 - v7756)
  t139 = (v7784 & v7786)
  t140 = (v7774 & v7786)
  t141 = (v7802 >> 0x21)
  t142 = (v7743 >> 0x20)
  t143 = zext<?>(v7818)
  t144 = zext<?>(v7834)
  t145 = (v7776 & v7786)
  t146 = zext<?>(v7858)
  t147 = zext<?>(v7867)
  t148 = (v7868 << 0x21)
  t149 = (v7876 | v7843)
  t150 = (v7890 - v7883)
  t151 = (v7926 * v7892)
  t152 = -(v7883)
  t153 = (v7883 + v7933)
  t154 = (v7939 - v7933)
  t155 = (v7892 - v7933)
  t156 = (v8036 * v8038)
  t157 = (v8038 - v8044)
  t158 = (v7906 * v8046)
  t159 = (v8040 - v8044)
  t160 = (v8058 - v8054)
  t161 = (v8046 - v8054)
  t162 = (v8054 + v8044)
  t163 = (v8149 - v8153)
  t164 = (v8169 * v8153)
  t165 = -(v8153)
  t166 = (v8209 + v8219)
  t167 = (v8708 * v8710)
  t168 = (v8724 * v8726)
  t169 = -(v8732)
  t170 = (v8716 - v8754)
  t171 = (v8712 - v8732)
  t172 = (v8840 - v8842)
  t173 = (v8864 - v8856)
  t174 = (v8874 + v8866)
  t175 = (v8888 - v8856)
  t176 = (v8906 * v8726)
  t177 = (v8912 + v8908)
  t178 = (v8934 + v8926)
  t179 = (v8954 + v8962)
  t180 = (v8964 + 0x13939)
  t181 = (v9053 - v8856)
  t182 = (v9081 + v9079)
  t183 = (v8856 + v2792)
  t184 = (v9115 + v9107)
  t185 = (v9150 * v8726)
  t186 = (v9164 + v9156)
  t187 = (v9186 + v9178)
  t188 = (v9208 + v9200)
  t189 = (v9152 + v3063)
  t190 = (v9270 + v7735)
  t191 = (v9286 + v9278)
  t192 = (v9440 * v9438)
  t193 = (v9446 >> 0x20)
  t194 = (v9455 >> 0x3c)
  t195 = (v9448 >> (zext<64>(extract<7:0>(v9457)) & 0x3f))
  t196 = (v9464 ^ v9442)
  t197 = (v9471 * v9438)
  t198 = (v9478 ^ v9436)
  t199 = (v9489 * v9482)
  t200 = (v9495 ^ v9436)
  t201 = (v9497 ^ v9491)
  t202 = (v9511 * v9482)
  t203 = (v9519 ^ v9517)
  t204 = (v9528 & v9330)
  t205 = (v9330 >> 0x35)
  t206 = (v9544 * v9482)
  t207 = (v9550 - v9546)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2805)
  t293 = extract<55:48>(v2805)
  t294 = extract<47:40>(v2805)
  t295 = extract<39:32>(v2805)
  t296 = extract<31:24>(v2805)
  t297 = extract<23:16>(v2805)
  t298 = extract<15:8>(v2805)
  t299 = extract<63:56>(v3024)
  t300 = extract<55:48>(v3024)
  t301 = extract<47:40>(v3024)
  t302 = extract<39:32>(v3024)
  t303 = extract<31:24>(v3024)
  t304 = extract<23:16>(v3024)
  t305 = extract<15:8>(v3024)
  t306 = extract<63:56>(v3037)
  t307 = extract<55:48>(v3037)
  t308 = extract<47:40>(v3037)
  t309 = extract<39:32>(v3037)
  t310 = extract<31:24>(v3037)
  t311 = extract<23:16>(v3037)
  t312 = extract<15:8>(v3037)
  t313 = extract<63:56>(v3050)
  t314 = extract<55:48>(v3050)
  t315 = extract<47:40>(v3050)
  t316 = extract<39:32>(v3050)
  t317 = extract<31:24>(v3050)
  t318 = extract<23:16>(v3050)
  t319 = extract<15:8>(v3050)
  t320 = extract<63:56>(v3076)
  t321 = extract<55:48>(v3076)
  t322 = extract<47:40>(v3076)
  t323 = extract<39:32>(v3076)
  t324 = extract<31:24>(v3076)
  t325 = extract<23:16>(v3076)
  t326 = extract<15:8>(v3076)
  t327 = extract<63:56>(v3102)
  t328 = extract<55:48>(v3102)
  t329 = extract<47:40>(v3102)
  t330 = extract<39:32>(v3102)
  t331 = extract<31:24>(v3102)
  t332 = extract<23:16>(v3102)
  t333 = extract<15:8>(v3102)
  t334 = extract<63:56>(v3128)
  t335 = extract<55:48>(v3128)
  t336 = extract<47:40>(v3128)
  t337 = extract<39:32>(v3128)
  t338 = extract<31:24>(v3128)
  t339 = extract<23:16>(v3128)
  t340 = extract<15:8>(v3128)
  t341 = extract<63:56>(v3141)
  t342 = extract<55:48>(v3141)
  t343 = extract<47:40>(v3141)
  t344 = extract<39:32>(v3141)
  t345 = extract<31:24>(v3141)
  t346 = extract<23:16>(v3141)
  t347 = extract<15:8>(v3141)
  t348 = extract<63:56>(v3154)
  t349 = extract<55:48>(v3154)
  t350 = extract<47:40>(v3154)
  t351 = extract<39:32>(v3154)
  t352 = extract<31:24>(v3154)
  t353 = extract<23:16>(v3154)
  t354 = extract<15:8>(v3154)
  t355 = extract<31:0>(v4139)
  t356 = (v4143 & 0x7fffffff)
  t357 = -(v4146)
  t358 = (extract<31:0>(v4176) + extract<31:0>(v4198))
  t359 = (v4200 & 0x7fffffff)
  t360 = -(v4257)
  t361 = ((((((~(v4192) & ~(v4196)) == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) | (((~(v4267) & ~(v4271)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4249))
  t362 = zext<?>(v4306)
  t363 = extract<31:0>(v4775)
  t364 = extract<63:56>(v4824)
  t365 = extract<55:48>(v4824)
  t366 = extract<47:40>(v4824)
  t367 = extract<39:32>(v4824)
  t368 = extract<31:24>(v4824)
  t369 = extract<23:16>(v4824)
  t370 = extract<15:8>(v4824)
  t371 = extract<63:56>(v6396)
  t372 = extract<55:48>(v6396)
  t373 = extract<47:40>(v6396)
  t374 = extract<39:32>(v6396)
  t375 = extract<31:24>(v6396)
  t376 = extract<23:16>(v6396)
  t377 = extract<15:8>(v6396)
  t378 = (v6489 - v6496)
  t379 = (extract<31:0>(v6508) & extract<31:0>(v6438))
  t380 = extract<63:56>(v6511)
  t381 = extract<55:48>(v6511)
  t382 = extract<47:40>(v6511)
  t383 = extract<39:32>(v6511)
  t384 = extract<31:24>(v6510)
  t385 = extract<23:16>(v6510)
  t386 = extract<15:8>(v6510)
  t387 = extract<31:0>(v7743)
  t388 = (v7745 & 0x5a57aba1)
  t389 = (extract<31:0>(v7811) & 0x6660cb3d)
  t390 = (v7795 - v7788)
  t391 = (extract<31:0>(v7804) + zext<?>(v7828))
  t392 = (v7795 - v7843)
  t393 = (v7834 - (v7818 + zext<?>(v7852)))
  t394 = (v7858 + 0x3330659e)
  t395 = extract<63:56>(v8017)
  t396 = extract<55:48>(v8017)
  t397 = extract<47:40>(v8017)
  t398 = extract<39:32>(v8017)
  t399 = extract<31:24>(v8017)
  t400 = extract<23:16>(v8017)
  t401 = extract<15:8>(v8017)
  t402 = extract<63:56>(v7735)
  t403 = extract<55:48>(v7735)
  t404 = extract<47:40>(v7735)
  t405 = extract<39:32>(v7735)
  t406 = extract<31:24>(v7735)
  t407 = extract<23:16>(v7735)
  t408 = extract<15:8>(v7735)
  t409 = extract<63:56>(v8595)
  t410 = extract<55:48>(v8595)
  t411 = extract<47:40>(v8595)
  t412 = extract<39:32>(v8595)
  t413 = extract<31:24>(v8595)
  t414 = extract<23:16>(v8595)
  t415 = extract<15:8>(v8595)
  t416 = extract<63:56>(v8137)
  t417 = extract<55:48>(v8137)
  t418 = extract<47:40>(v8137)
  t419 = extract<39:32>(v8137)
  t420 = extract<31:24>(v8137)
  t421 = extract<23:16>(v8137)
  t422 = extract<15:8>(v8137)
  t423 = extract<63:56>(v8255)
  t424 = extract<55:48>(v8255)
  t425 = extract<47:40>(v8255)
  t426 = extract<39:32>(v8255)
  t427 = extract<31:24>(v8255)
  t428 = extract<23:16>(v8255)
  t429 = extract<15:8>(v8255)
  t430 = extract<63:56>(v8436)
  t431 = extract<55:48>(v8436)
  t432 = extract<47:40>(v8436)
  t433 = extract<39:32>(v8436)
  t434 = extract<31:24>(v8436)
  t435 = extract<23:16>(v8436)
  t436 = extract<15:8>(v8436)
  t437 = extract<63:56>(v9032)
  t438 = extract<55:48>(v9032)
  t439 = extract<47:40>(v9032)
  t440 = extract<39:32>(v9032)
  t441 = extract<31:24>(v9032)
  t442 = extract<23:16>(v9032)
  t443 = extract<15:8>(v9032)
  t444 = extract<63:56>(v9131)
  t445 = extract<55:48>(v9131)
  t446 = extract<47:40>(v9131)
  t447 = extract<39:32>(v9131)
  t448 = extract<31:24>(v9131)
  t449 = extract<23:16>(v9131)
  t450 = extract<15:8>(v9131)
  t451 = extract<63:56>(v9344)
  t452 = extract<55:48>(v9344)
  t453 = extract<47:40>(v9344)
  t454 = extract<39:32>(v9344)
  t455 = extract<31:24>(v9344)
  t456 = extract<23:16>(v9344)
  t457 = extract<15:8>(v9344)
  t458 = extract<63:56>(v9376)
  t459 = extract<55:48>(v9376)
  t460 = extract<47:40>(v9376)
  t461 = extract<39:32>(v9376)
  t462 = extract<31:24>(v9376)
  t463 = extract<23:16>(v9376)
  t464 = extract<15:8>(v9376)
  t465 = extract<63:56>(v9537)
  t466 = extract<55:48>(v9537)
  t467 = extract<47:40>(v9537)
  t468 = extract<39:32>(v9537)
  t469 = extract<31:24>(v9537)
  t470 = extract<23:16>(v9537)
  t471 = extract<15:8>(v9537)
  t472 = extract<7:0>(v9530)
  t473 = (0x2 * extract<7:0>(v9530))
  t474 = (0x3 * extract<7:0>(v9530))
  t475 = (0x4 * extract<7:0>(v9530))
  t476 = (0x5 * extract<7:0>(v9530))
  t477 = (0x6 * extract<7:0>(v9530))
  t478 = (0x7 * extract<7:0>(v9530))
  t479 = (0x8 * extract<7:0>(v9530))
  t480 = (0x9 * extract<7:0>(v9530))
  t481 = (0xa * extract<7:0>(v9530))
  t482 = (0xb * extract<7:0>(v9530))
  t483 = (0xc * extract<7:0>(v9530))
  t484 = (0xd * extract<7:0>(v9530))
  t485 = (0xe * extract<7:0>(v9530))
  t486 = (0xf * extract<7:0>(v9530))
  t487 = (0x10 * extract<7:0>(v9530))
  t488 = (0x11 * extract<7:0>(v9530))
  t489 = (0x12 * extract<7:0>(v9530))
  t490 = (0x13 * extract<7:0>(v9530))
  t491 = (0x14 * extract<7:0>(v9530))
  t492 = (0x15 * extract<7:0>(v9530))
  t493 = (0x16 * extract<7:0>(v9530))
  t494 = (0x17 * extract<7:0>(v9530))
  t495 = (0x18 * extract<7:0>(v9530))
  t496 = (0x19 * extract<7:0>(v9530))
  t497 = (0x1a * extract<7:0>(v9530))
  t498 = (0x1b * extract<7:0>(v9530))
  t499 = (0x1c * extract<7:0>(v9530))
  t500 = (0x1d * extract<7:0>(v9530))
  t501 = (0x1e * extract<7:0>(v9530))
  t502 = (0x1f * extract<7:0>(v9530))
  t503 = (0x20 * extract<7:0>(v9530))
  t504 = (0x21 * extract<7:0>(v9530))
  t505 = (0x22 * extract<7:0>(v9530))
  t506 = (0x23 * extract<7:0>(v9530))
  t507 = (0x24 * extract<7:0>(v9530))
  t508 = (0x25 * extract<7:0>(v9530))
  t509 = (0x26 * extract<7:0>(v9530))
  t510 = (0x27 * extract<7:0>(v9530))
  t511 = (0x28 * extract<7:0>(v9530))
  t512 = (0x29 * extract<7:0>(v9530))
  t513 = (0x2a * extract<7:0>(v9530))
  t514 = (0x2b * extract<7:0>(v9530))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417925fe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eefc3e: mov rbp, rsp
    rbp = v2770;

    // 0x141eefc48: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141eefc53: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141eefc5f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141eefc8a: mov rsi, rcx
    rsi = v2857;

    // 0x141eefc91: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141eefcc5: mov rdx, rcx
    rdx = v2932;

    // 0x141eefced: or rdx, rsi
    rdx = v2934;

    // 0x141eefcf4: imul rcx, rdx
    rcx = v2978;

    // 0x141eefcfe: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141eefd0a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141eefd16: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141eefd25: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141eefd34: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141eefd43: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141eefd52: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141eefd70: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141eefd7c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141eefd88: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141eefec2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3089;

    // 0x141eefec9: mov r15, rcx
    r15 = v3609;

    // 0x141eefecf: mov rsi, rcx
    rsi = v3609;

    // 0x141eefee0: mov r8, r9
    r8 = v3636;

    // 0x141eefef2: add r8, rax
    r8 = v3649;

    // 0x141eefefc: mov r13, r10
    r13 = v3672;

    // 0x141eeff03: add r13, r8
    r13 = v3664;

    // 0x141eeff0e: add rax, rax
    rax = v3695;

    // 0x141eeff1b: add rdi, r13
    rdi = v3710;

    // 0x141eeff1e: mov r14, rdi
    r14 = v3712;

    // 0x141eeff21: sub rdi, rax
    rdi = v3712;

    // 0x141eeff48: mov rdx, r12
    rdx = v3746;

    // 0x141eeff57: mov rax, rcx
    rax = v3609;

    // 0x141eeffe6: mov r15, qword ptr [rbp - 0x10]
    r15 = v2818;

    // 0x141eefff7: mov r12, qword ptr [rbp - 0x38]
    r12 = v2872;

    // 0x141ef0020: add rdx, rax
    rdx = v4001;

    // 0x141ef0023: sub rcx, rax
    rcx = v4079;

    // 0x141ef0052: imul rax, qword ptr [rbp - 0xa8]
    rax = t1;

    // 0x141ef005a: lea r10d, [rax + rcx]
    r10 = t2;

    // 0x141ef005e: and r10d, edx
    r10 = t3;

    // 0x141ef0061: mov r9, rcx
    r9 = v4117;

    // 0x141ef0064: mov r14, rcx
    r14 = v4117;

    // 0x141ef0070: mov r8, rax
    r8 = v4139;

    // 0x141ef0073: shr r8, 0x1f
    r8 = t4;

    // 0x141ef007c: seta cl
    rcx = t5;

    // 0x141ef007f: add r8d, ecx
    r8 = t6;

    // 0x141ef0082: add r9d, r8d
    r9 = t6;

    // 0x141ef0085: mov ebx, r9d
    rbx = t6;

    // 0x141ef0088: shl r9, 0x1f
    r9 = t7;

    // 0x141ef008c: or r10, r9
    r10 = t8;

    // 0x141ef008f: mov r9, r14
    r9 = v4156;

    // 0x141ef0096: shr rax, 0x3e
    rax = t9;

    // 0x141ef009a: add al, r9b
    rax = v4242;

    // 0x141ef009d: and ebx, edx
    rbx = t10;

    // 0x141ef00a1: seta bl
    rbx = t11;

    // 0x141ef00ab: sete sil
    rsi = t12;

    // 0x141ef00af: and cl, sil
    rcx = t13;

    // 0x141ef00b2: or cl, bl
    rcx = t14;

    // 0x141ef00b4: add cl, al
    rcx = t15;

    // 0x141ef00b6: movzx eax, cl
    rax = t16;

    // 0x141ef00b9: shl rax, 0x3e
    rax = t17;

    // 0x141ef00c7: and r10, rcx
    r10 = t18;

    // 0x141ef00ca: or r10, rax
    r10 = t19;

    // 0x141ef00cd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3441;

    // 0x141ef00e4: sub r8, r10
    r8 = t20;

    // 0x141ef00e7: mov r9, qword ptr [rbp - 0x58]
    r9 = v2986;

    // 0x141ef00eb: imul r8, r9
    r8 = v4360;

    // 0x141ef015e: mov rax, qword ptr [rbp - 0x40]
    rax = v2949;

    // 0x141ef0172: imul rcx, r9
    rcx = v4580;

    // 0x141ef01d8: mov r11, r8
    r11 = v4739;

    // 0x141ef01de: mov r9, qword ptr [rbp - 0x48]
    r9 = v3128;

    // 0x141ef01e2: mov rax, r9
    rax = v4755;

    // 0x141ef01e5: and rax, r13
    rax = t21;

    // 0x141ef01e8: lea rsi, [r14 + r9]
    rsi = v4755;

    // 0x141ef01ec: and rsi, r13
    rsi = t22;

    // 0x141ef01ef: shr r9, 0x21
    r9 = t23;

    // 0x141ef01f3: mov r8, r14
    r8 = v4156;

    // 0x141ef01f6: mov r10, r14
    r10 = v4156;

    // 0x141ef0200: adc r8d, r9d
    r8 = t24;

    // 0x141ef0203: shl r8, 0x21
    r8 = t25;

    // 0x141ef0207: or r8, rsi
    r8 = t26;

    // 0x141ef020a: mov r15, r8
    r15 = v4817;

    // 0x141ef0217: mov rsi, rax
    rsi = v4828;

    // 0x141ef021a: mov r14, rax
    r14 = v4828;

    // 0x141ef0243: mov r9, rsi
    r9 = v4871;

    // 0x141ef027c: mov rcx, rsi
    rcx = v4871;

    // 0x141ef02ea: mov r9, r8
    r9 = v5133;

    // 0x141ef02f4: mov rcx, r9
    rcx = v5151;

    // 0x141ef02fb: mov rbx, r9
    rbx = v5151;

    // 0x141ef0316: mov r12, r8
    r12 = v5133;

    // 0x141ef0320: mov rcx, r12
    rcx = v5202;

    // 0x141ef0327: mov rdx, r12
    rdx = v5202;

    // 0x141ef0352: mov r12, r8
    r12 = v5133;

    // 0x141ef035c: mov rcx, r12
    rcx = v5269;

    // 0x141ef0363: mov r13, r12
    r13 = v5269;

    // 0x141ef0395: mov rcx, r8
    rcx = v5334;

    // 0x141ef039c: mov r13, r8
    r13 = v5334;

    // 0x141ef03f9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4031;

    // 0x141ef0401: sub rdx, r15
    rdx = t27;

    // 0x141ef0404: add rdx, rax
    rdx = v5514;

    // 0x141ef0411: mov r12, qword ptr [rbp - 0x10]
    r12 = v2818;

    // 0x141ef0418: mov rcx, r14
    rcx = v4838;

    // 0x141ef0435: mov r8, r10
    r8 = v4784;

    // 0x141ef0438: xor r8, rdi
    r8 = v5561;

    // 0x141ef043f: mov rcx, r8
    rcx = v5572;

    // 0x141ef0446: mov rsi, r8
    rsi = v5572;

    // 0x141ef045a: mov rbx, r10
    rbx = v4784;

    // 0x141ef045d: xor rbx, r9
    rbx = v5601;

    // 0x141ef0464: mov rcx, rbx
    rcx = v5612;

    // 0x141ef046b: mov r13, rbx
    r13 = v5612;

    // 0x141ef04a1: mov r8, r10
    r8 = v4784;

    // 0x141ef04a4: xor r8, rsi
    r8 = v5679;

    // 0x141ef04ab: mov rcx, r8
    rcx = v5701;

    // 0x141ef04b2: mov r9, r8
    r9 = v5701;

    // 0x141ef04d3: mov r14, qword ptr [rbp - 0x20]
    r14 = v2902;

    // 0x141ef04e1: or rcx, rdi
    rcx = v5672;

    // 0x141ef04f2: mov r8, r10
    r8 = v4784;

    // 0x141ef04f5: xor r8, rdi
    r8 = v5790;

    // 0x141ef04fc: mov rcx, r8
    rcx = v5801;

    // 0x141ef0503: mov r9, r8
    r9 = v5801;

    // 0x141ef052e: imul r11, rcx
    r11 = v5553;

    // 0x141ef0532: mov rbx, rcx
    rbx = v5862;

    // 0x141ef0539: mov r8, qword ptr [rbp - 0x38]
    r8 = v2872;

    // 0x141ef0540: sub rax, r15
    rax = t28;

    // 0x141ef0543: add rax, r11
    rax = t29;

    // 0x141ef0546: sub rax, rdx
    rax = v5904;

    // 0x141ef0553: add rcx, rax
    rcx = t30;

    // 0x141ef0556: mov r11, rcx
    r11 = v5922;

    // 0x141ef0566: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2949;

    // 0x141ef0587: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4828;

    // 0x141ef05a2: sub rcx, rax
    rcx = v5994;

    // 0x141ef05b2: imul rsi, rbx
    rsi = v5982;

    // 0x141ef05bc: add r10, rax
    r10 = v6032;

    // 0x141ef05bf: mov r8, qword ptr [rbp - 0x50]
    r8 = v2857;

    // 0x141ef05c7: add r10, rdi
    r10 = v6040;

    // 0x141ef05e4: mov r15, r12
    r15 = v5532;

    // 0x141ef060f: add rcx, rsi
    rcx = v6110;

    // 0x141ef0620: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3141;

    // 0x141ef0624: mov r9, rdx
    r9 = v6143;

    // 0x141ef0627: xor r9, rsi
    r9 = t31;

    // 0x141ef062a: imul r9, rsi
    r9 = t32;

    // 0x141ef062e: mov rcx, r9
    rcx = v6154;

    // 0x141ef0631: shr rcx, 0x3c
    rcx = t33;

    // 0x141ef0635: mov rdi, r9
    rdi = v6154;

    // 0x141ef0638: shr rdi, 0x20
    rdi = t34;

    // 0x141ef063c: shr rdi, cl
    rdi = t35;

    // 0x141ef0649: mov r14, rdx
    r14 = v6143;

    // 0x141ef064c: xor r14, rbx
    r14 = t36;

    // 0x141ef064f: imul r14, rbx
    r14 = t37;

    // 0x141ef0653: mov rcx, r14
    rcx = v6194;

    // 0x141ef0656: shr rcx, 0x3c
    rcx = t38;

    // 0x141ef065a: mov rax, r14
    rax = v6194;

    // 0x141ef065d: shr rax, 0x20
    rax = t39;

    // 0x141ef0661: shr rax, cl
    rax = t40;

    // 0x141ef0664: xor rdi, r9
    rdi = t41;

    // 0x141ef0667: imul rdi, rsi
    rdi = t42;

    // 0x141ef066b: xor rax, r14
    rax = t43;

    // 0x141ef066e: imul rax, rbx
    rax = t44;

    // 0x141ef067c: mov rbx, rdx
    rbx = v6143;

    // 0x141ef067f: xor rbx, r9
    rbx = t45;

    // 0x141ef0682: imul rbx, r9
    rbx = t46;

    // 0x141ef0686: mov rcx, rbx
    rcx = v6256;

    // 0x141ef0689: shr rcx, 0x3c
    rcx = t47;

    // 0x141ef068d: mov rsi, rbx
    rsi = v6256;

    // 0x141ef0690: shr rsi, 0x20
    rsi = t48;

    // 0x141ef0694: shr rsi, cl
    rsi = t49;

    // 0x141ef0697: xor rsi, rbx
    rsi = t50;

    // 0x141ef069a: imul rsi, r9
    rsi = t51;

    // 0x141ef069e: xor rsi, rax
    rsi = t52;

    // 0x141ef06ab: mov rbx, rdx
    rbx = v6143;

    // 0x141ef06ae: xor rbx, r9
    rbx = t53;

    // 0x141ef06b1: imul rbx, r9
    rbx = t54;

    // 0x141ef06b5: mov rcx, rbx
    rcx = v6314;

    // 0x141ef06b8: shr rcx, 0x3c
    rcx = t55;

    // 0x141ef06bc: mov r14, rbx
    r14 = v6314;

    // 0x141ef06bf: shr r14, 0x20
    r14 = t56;

    // 0x141ef06c3: shr r14, cl
    r14 = t57;

    // 0x141ef06d0: xor rcx, rsi
    rcx = t58;

    // 0x141ef06d3: xor r14, rbx
    r14 = t59;

    // 0x141ef06d6: imul r14, r9
    r14 = t60;

    // 0x141ef06da: xor r14, rax
    r14 = t61;

    // 0x141ef06e7: xor r9, r14
    r9 = t62;

    // 0x141ef06f2: mov rsi, rdi
    rsi = v6230;

    // 0x141ef06f5: xor rsi, rax
    rsi = t63;

    // 0x141ef0706: add r11, rsi
    r11 = t64;

    // 0x141ef070b: or r9, rcx
    r9 = t65;

    // 0x141ef070e: sete bl
    rbx = t66;

    // 0x141ef071b: xor rdx, r9
    rdx = t67;

    // 0x141ef071e: imul rdx, r9
    rdx = t68;

    // 0x141ef0722: mov rcx, rdx
    rcx = v6449;

    // 0x141ef0725: shr rcx, 0x3c
    rcx = t69;

    // 0x141ef0729: mov r14, rdx
    r14 = v6449;

    // 0x141ef072c: shr r14, 0x20
    r14 = t70;

    // 0x141ef0730: shr r14, cl
    r14 = t71;

    // 0x141ef0733: xor r14, rdx
    r14 = t72;

    // 0x141ef0736: imul r14, r9
    r14 = t73;

    // 0x141ef073a: xor r14, rax
    r14 = t74;

    // 0x141ef074f: sete al
    rax = t75;

    // 0x141ef0752: and eax, ebx
    rax = t76;

    // 0x141ef0754: mov r8, rax
    r8 = v6511;

    // 0x141ef0765: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3089;

    // 0x141ef076c: mov r9, rdi
    r9 = v6533;

    // 0x141ef076f: xor r9, rsi
    r9 = v6531;

    // 0x141ef0776: mov rcx, r9
    rcx = v6544;

    // 0x141ef077d: mov rbx, r9
    rbx = v6544;

    // 0x141ef0791: mov rax, rdi
    rax = v6533;

    // 0x141ef0794: xor rax, r14
    rax = v6573;

    // 0x141ef079b: mov rcx, rax
    rcx = v6584;

    // 0x141ef07a2: mov r12, rax
    r12 = v6584;

    // 0x141ef07ba: imul r11, r8
    r11 = t77;

    // 0x141ef07be: mov r9, qword ptr [rbp - 0x20]
    r9 = v2902;

    // 0x141ef07d2: sub rdx, r11
    rdx = t78;

    // 0x141ef0803: mov rax, rdi
    rax = v6533;

    // 0x141ef0806: xor rax, rsi
    rax = v6713;

    // 0x141ef080d: mov rcx, rax
    rcx = v6724;

    // 0x141ef0814: mov r12, rax
    r12 = v6724;

    // 0x141ef0828: mov r15, qword ptr [rbp - 0x28]
    r15 = v4600;

    // 0x141ef082c: mov r8, qword ptr [rbp - 0x58]
    r8 = v4746;

    // 0x141ef0857: mov rax, qword ptr [rbp - 0x70]
    rax = v4824;

    // 0x141ef085b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5759;

    // 0x141ef085f: lea rax, [rcx + rax]
    rax = v6820;

    // 0x141ef0863: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6379;

    // 0x141ef087d: mov rsi, rdi
    rsi = v6533;

    // 0x141ef0880: xor rsi, rax
    rsi = v6843;

    // 0x141ef0887: mov rcx, rsi
    rcx = v6854;

    // 0x141ef088e: mov r12, rsi
    r12 = v6854;

    // 0x141ef08a2: mov r14, qword ptr [rbp - 0x68]
    r14 = v6122;

    // 0x141ef08d3: mov r10, rcx
    r10 = v6960;

    // 0x141ef08e0: mov rsi, rdi
    rsi = v6533;

    // 0x141ef08e3: xor rsi, rax
    rsi = v6964;

    // 0x141ef08ea: mov rcx, rsi
    rcx = v6975;

    // 0x141ef08f1: mov rdi, rsi
    rdi = v6975;

    // 0x141ef0910: add rdx, r11
    rdx = v6635;

    // 0x141ef0913: mov rax, rdi
    rax = v7024;

    // 0x141ef0916: sub rax, rdx
    rax = t79;

    // 0x141ef0923: add r12, rax
    r12 = t80;

    // 0x141ef092a: mov r14, r10
    r14 = v7006;

    // 0x141ef092d: add r12, rdx
    r12 = v7042;

    // 0x141ef0930: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5484;

    // 0x141ef093a: mov r15, qword ptr [rbp - 0x50]
    r15 = v2857;

    // 0x141ef094e: sub r9, r12
    r9 = t81;

    // 0x141ef0966: mov r11, qword ptr [rbp - 8]
    r11 = v4784;

    // 0x141ef096a: xor r11, rdx
    r11 = v7131;

    // 0x141ef0971: mov rcx, r11
    rcx = v7142;

    // 0x141ef0978: mov rsi, r11
    rsi = v7142;

    // 0x141ef098c: sub r8, r12
    r8 = t82;

    // 0x141ef098f: sub r8, r9
    r8 = v7173;

    // 0x141ef09ab: mov rdx, rsi
    rdx = v7200;

    // 0x141ef09ae: sub rdx, r12
    rdx = t83;

    // 0x141ef09b1: sub rdx, r9
    rdx = v7237;

    // 0x141ef09b4: sub rdx, r8
    rdx = v7245;

    // 0x141ef09c1: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3037;

    // 0x141ef09c8: mov rbx, r10
    rbx = v7263;

    // 0x141ef09cb: xor rbx, r11
    rbx = t84;

    // 0x141ef09ce: imul rbx, r11
    rbx = t85;

    // 0x141ef09d2: mov rcx, rbx
    rcx = v7274;

    // 0x141ef09d5: shr rcx, 0x3c
    rcx = t86;

    // 0x141ef09d9: mov rax, rbx
    rax = v7274;

    // 0x141ef09dc: shr rax, 0x20
    rax = t87;

    // 0x141ef09e0: shr rax, cl
    rax = t88;

    // 0x141ef09ed: add r13, rdx
    r13 = t89;

    // 0x141ef09f0: xor rax, rbx
    rax = t90;

    // 0x141ef09f3: imul rax, r11
    rax = t91;

    // 0x141ef0a01: mov rbx, r10
    rbx = v7263;

    // 0x141ef0a04: xor rbx, r11
    rbx = t92;

    // 0x141ef0a07: imul rbx, r11
    rbx = t93;

    // 0x141ef0a0b: mov rcx, rbx
    rcx = v7335;

    // 0x141ef0a0e: shr rcx, 0x3c
    rcx = t94;

    // 0x141ef0a12: mov rsi, rbx
    rsi = v7335;

    // 0x141ef0a15: shr rsi, 0x20
    rsi = t95;

    // 0x141ef0a19: shr rsi, cl
    rsi = t96;

    // 0x141ef0a1c: xor rsi, rbx
    rsi = t97;

    // 0x141ef0a1f: imul rsi, r11
    rsi = t98;

    // 0x141ef0a23: xor rax, rsi
    rax = t99;

    // 0x141ef0a30: xor rbx, rax
    rbx = t100;

    // 0x141ef0a3d: mov rdx, r10
    rdx = v7263;

    // 0x141ef0a40: xor rdx, r11
    rdx = t101;

    // 0x141ef0a43: imul rdx, r11
    rdx = t102;

    // 0x141ef0a47: mov rcx, rdx
    rcx = v7402;

    // 0x141ef0a4a: shr rcx, 0x3c
    rcx = t103;

    // 0x141ef0a4e: mov rax, rdx
    rax = v7402;

    // 0x141ef0a51: shr rax, 0x20
    rax = t104;

    // 0x141ef0a55: shr rax, cl
    rax = t105;

    // 0x141ef0a58: xor rax, rdx
    rax = t106;

    // 0x141ef0a5b: imul rax, r11
    rax = t107;

    // 0x141ef0a5f: xor rax, rsi
    rax = t108;

    // 0x141ef0a6c: mov rdx, r10
    rdx = v7263;

    // 0x141ef0a6f: xor rdx, rdi
    rdx = t109;

    // 0x141ef0a72: imul rdx, rdi
    rdx = t110;

    // 0x141ef0a76: mov rcx, rdx
    rcx = v7460;

    // 0x141ef0a79: shr rcx, 0x3c
    rcx = t111;

    // 0x141ef0a7d: mov r11, rdx
    r11 = v7460;

    // 0x141ef0a80: shr r11, 0x20
    r11 = t112;

    // 0x141ef0a84: shr r11, cl
    r11 = t113;

    // 0x141ef0a91: xor rcx, rax
    rcx = t114;

    // 0x141ef0a94: or rcx, rbx
    rcx = t115;

    // 0x141ef0a97: xor r11, rdx
    r11 = t116;

    // 0x141ef0a9a: imul r11, rdi
    r11 = t117;

    // 0x141ef0a9e: xor r11, rsi
    r11 = t118;

    // 0x141ef0aab: xor rax, r11
    rax = t119;

    // 0x141ef0aae: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5862;

    // 0x141ef0ab9: mov rbx, rdi
    rbx = v7534;

    // 0x141ef0ac0: or rax, rcx
    rax = t120;

    // 0x141ef0ac8: sete al
    rax = t121;

    // 0x141ef0ace: mov r11, rax
    r11 = v7569;

    // 0x141ef0adb: mov rdi, r10
    rdi = v7263;

    // 0x141ef0ade: xor rdi, rax
    rdi = t122;

    // 0x141ef0ae1: imul rdi, rax
    rdi = t123;

    // 0x141ef0ae5: mov rcx, rdi
    rcx = v7589;

    // 0x141ef0ae8: shr rcx, 0x3c
    rcx = t124;

    // 0x141ef0aec: mov rdx, rdi
    rdx = v7589;

    // 0x141ef0aef: shr rdx, 0x20
    rdx = t125;

    // 0x141ef0af3: shr rdx, cl
    rdx = t126;

    // 0x141ef0af6: xor rdx, rdi
    rdx = t127;

    // 0x141ef0af9: imul rdx, rax
    rdx = t128;

    // 0x141ef0afd: xor rdx, rsi
    rdx = t129;

    // 0x141ef0b00: sub rdx, r12
    rdx = t130;

    // 0x141ef0b03: sub rdx, r9
    rdx = v7636;

    // 0x141ef0b06: sub rdx, r8
    rdx = v7644;

    // 0x141ef0b09: sub rdx, r13
    rdx = v7652;

    // 0x141ef0b16: add rax, rdx
    rax = t131;

    // 0x141ef0b19: add r12, qword ptr [rbp - 0xc8]
    r12 = t132;

    // 0x141ef0b20: add r12, r9
    r12 = v7678;

    // 0x141ef0b23: add r12, r8
    r12 = v7686;

    // 0x141ef0b26: add r12, r13
    r12 = v7694;

    // 0x141ef0b3b: add r12, rcx
    r12 = t133;

    // 0x141ef0b3e: add r12, rax
    r12 = v7727;

    // 0x141ef0b41: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3050;

    // 0x141ef0b48: mov eax, edi
    rax = t134;

    // 0x141ef0b4a: and eax, 0x5a57aba1
    rax = t135;

    // 0x141ef0b4f: add rax, rax
    rax = t136;

    // 0x141ef0b5c: add rcx, rdi
    rcx = t137;

    // 0x141ef0b5f: mov rdx, rcx
    rdx = v7766;

    // 0x141ef0b62: sub rcx, rax
    rcx = t138;

    // 0x141ef0b65: mov rsi, rdi
    rsi = v7743;

    // 0x141ef0b72: and rsi, r8
    rsi = t139;

    // 0x141ef0b75: and rdx, r8
    rdx = t140;

    // 0x141ef0b78: mov rax, rdi
    rax = v7743;

    // 0x141ef0b7b: shr rax, 0x21
    rax = t141;

    // 0x141ef0b7f: shr rdi, 0x20
    rdi = t142;

    // 0x141ef0b83: and edi, 0x6660cb3d
    rdi = t143;

    // 0x141ef0b8c: adc eax, 0
    rax = t144;

    // 0x141ef0b8f: and rcx, r8
    rcx = t145;

    // 0x141ef0b95: sbb eax, edi
    rax = t146;

    // 0x141ef0b97: add eax, 0x3330659e
    rax = t147;

    // 0x141ef0b9c: shl rax, 0x21
    rax = t148;

    // 0x141ef0ba0: or rax, rcx
    rax = t149;

    // 0x141ef0ba3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2805;

    // 0x141ef0baa: sub rdi, rax
    rdi = t150;

    // 0x141ef0bad: mov r9, qword ptr [rbp - 0x40]
    r9 = v6511;

    // 0x141ef0bb1: mov rdx, r9
    rdx = v7900;

    // 0x141ef0bb4: mov r8, qword ptr [rbp - 0x38]
    r8 = v6660;

    // 0x141ef0bb8: or rdx, r8
    rdx = v7902;

    // 0x141ef0bbb: mov rcx, rdx
    rcx = v7906;

    // 0x141ef0bbe: mov r10, r14
    r10 = v7074;

    // 0x141ef0bc1: or rcx, r14
    rcx = v7913;

    // 0x141ef0bc4: mov r15, qword ptr [rbp - 0x10]
    r15 = v7114;

    // 0x141ef0bc8: or rcx, r15
    rcx = v7917;

    // 0x141ef0bcb: imul rcx, rdi
    rcx = t151;

    // 0x141ef0bcf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6828;

    // 0x141ef0bd3: sub rsi, rax
    rsi = t152;

    // 0x141ef0bd6: add rax, rcx
    rax = t153;

    // 0x141ef0bd9: sub rsi, rcx
    rsi = t154;

    // 0x141ef0bdc: sub rdi, rcx
    rdi = t155;

    // 0x141ef0bdf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7218;

    // 0x141ef0be7: add rax, rsi
    rax = v7947;

    // 0x141ef0bea: sub rdi, rsi
    rdi = v7963;

    // 0x141ef0bed: mov r13, rbx
    r13 = v7545;

    // 0x141ef0bf0: or r13, r11
    r13 = v7576;

    // 0x141ef0bfe: add rdi, rax
    rdi = v7977;

    // 0x141ef0c12: mov rax, qword ptr [rbp - 0xe0]
    rax = v3024;

    // 0x141ef0c19: imul rsi, rax
    rsi = t156;

    // 0x141ef0c1d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3102;

    // 0x141ef0c24: sub rax, r11
    rax = t157;

    // 0x141ef0c27: imul rdx, rax
    rdx = t158;

    // 0x141ef0c2b: sub rsi, r11
    rsi = t159;

    // 0x141ef0c2e: sub rsi, rdx
    rsi = t160;

    // 0x141ef0c31: sub rax, rdx
    rax = t161;

    // 0x141ef0c34: lea rdi, [rdx + r11]
    rdi = t162;

    // 0x141ef0c40: add rdi, rsi
    rdi = v8082;

    // 0x141ef0c43: sub rax, rsi
    rax = v8074;

    // 0x141ef0c46: or r13, rcx
    r13 = v7971;

    // 0x141ef0c49: mov r11, r15
    r11 = v7924;

    // 0x141ef0c4c: mov rdx, r15
    rdx = v7924;

    // 0x141ef0c4f: or rdx, r13
    rdx = v8115;

    // 0x141ef0c56: add rax, rdi
    rax = v8099;

    // 0x141ef0c63: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4746;

    // 0x141ef0c6b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3076;

    // 0x141ef0c72: sub rsi, rcx
    rsi = t163;

    // 0x141ef0c79: mov r14, r8
    r14 = v7904;

    // 0x141ef0c86: imul r8, rcx
    r8 = t164;

    // 0x141ef0c8a: sub r8, rsi
    r8 = v8171;

    // 0x141ef0c91: add r8, rsi
    r8 = v8163;

    // 0x141ef0c94: lea rsi, [r8 + rcx]
    rsi = v8153;

    // 0x141ef0c9b: mov rdi, r8
    rdi = v8197;

    // 0x141ef0c9e: mov r10, r8
    r10 = v8197;

    // 0x141ef0ca1: sub rdi, rcx
    rdi = t165;

    // 0x141ef0cb2: add rdi, r8
    rdi = t166;

    // 0x141ef0cb9: add rsi, rdi
    rsi = v8195;

    // 0x141ef0cbc: sub r10, rdi
    r10 = v8207;

    // 0x141ef0cc3: add r10, rsi
    r10 = v8235;

    // 0x141ef0cde: mov r15, qword ptr [rbp - 0x90]
    r15 = v3089;

    // 0x141ef0ce9: mov rcx, qword ptr [rbp - 8]
    rcx = v4784;

    // 0x141ef0ced: sub r15, rcx
    r15 = v8271;

    // 0x141ef0cf0: mov r8, r9
    r8 = v7900;

    // 0x141ef0cfb: sub rsi, r9
    rsi = v8265;

    // 0x141ef0cfe: mov rcx, r14
    rcx = v8167;

    // 0x141ef0d05: sub rdi, r9
    rdi = v8273;

    // 0x141ef0d08: add r9, rsi
    r9 = v8305;

    // 0x141ef0d0b: sub rdi, rsi
    rdi = v8309;

    // 0x141ef0d0e: add rsi, r8
    rsi = v8289;

    // 0x141ef0d11: sub r15, rsi
    r15 = v8279;

    // 0x141ef0d14: mov r14, qword ptr [rbp - 0x60]
    r14 = v7074;

    // 0x141ef0d1c: add r9, rdi
    r9 = v8351;

    // 0x141ef0d1f: sub r15, rdi
    r15 = v8341;

    // 0x141ef0d26: add r15, r9
    r15 = v8355;

    // 0x141ef0d29: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6700;

    // 0x141ef0d34: or rsi, qword ptr [rbp - 0x70]
    rsi = v8385;

    // 0x141ef0d3c: or rsi, r13
    rsi = v8399;

    // 0x141ef0d3f: or rsi, r11
    rsi = v8406;

    // 0x141ef0d4c: imul rdi, rsi
    rdi = v8420;

    // 0x141ef0d5d: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v3102;

    // 0x141ef0d65: mov rdi, rcx
    rdi = v8303;

    // 0x141ef0d68: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3115;

    // 0x141ef0d81: add r8, r9
    r8 = v8442;

    // 0x141ef0da0: add r11, r9
    r11 = v8470;

    // 0x141ef0da7: add r8, r11
    r8 = v8482;

    // 0x141ef0daa: sub r9, r11
    r9 = v8470;

    // 0x141ef0db1: add r9, r8
    r9 = v8486;

    // 0x141ef0dbe: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6828;

    // 0x141ef0dc2: mov rdx, rbx
    rdx = v8516;

    // 0x141ef0dc5: or rdx, r13
    rdx = v8514;

    // 0x141ef0dc8: add r13, rbx
    r13 = v8514;

    // 0x141ef0dcb: mov rdi, r13
    rdi = v8527;

    // 0x141ef0dde: mov rdx, rbx
    rdx = v8516;

    // 0x141ef0de5: mov r8, rdi
    r8 = v8547;

    // 0x141ef0df4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2673;

    // 0x141ef0dfe: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8017;

    // 0x141ef0e39: or rdx, r13
    rdx = v8660;

    // 0x141ef0e46: mov rax, qword ptr [rbp - 0xf0]
    rax = v3154;

    // 0x141ef0e4d: imul rsi, rax
    rsi = t167;

    // 0x141ef0e51: sub rax, rdx
    rax = v8710;

    // 0x141ef0e54: mov rdi, rax
    rdi = v8716;

    // 0x141ef0e57: mov r8, qword ptr [rbp - 0x40]
    r8 = v6511;

    // 0x141ef0e5b: imul rdi, r8
    rdi = t168;

    // 0x141ef0e5f: add rdx, rdi
    rdx = v8728;

    // 0x141ef0e62: sub rbx, rdx
    rbx = t169;

    // 0x141ef0e65: mov r13, qword ptr [rbp - 0x38]
    r13 = v6660;

    // 0x141ef0e6d: add rdi, rbx
    rdi = v8728;

    // 0x141ef0e70: sub rax, rdi
    rax = t170;

    // 0x141ef0e73: sub rsi, rdx
    rsi = t171;

    // 0x141ef0e76: mov rcx, qword ptr [rbp - 8]
    rcx = v4784;

    // 0x141ef0e7a: sub rcx, rdx
    rcx = t169;

    // 0x141ef0e7d: add rdx, rbx
    rdx = v8732;

    // 0x141ef0e80: sub rsi, rbx
    rsi = v8770;

    // 0x141ef0e83: sub rcx, rbx
    rcx = v8780;

    // 0x141ef0e8a: add rdx, rsi
    rdx = v8788;

    // 0x141ef0e8d: sub rax, rsi
    rax = v8762;

    // 0x141ef0e90: sub rcx, rsi
    rcx = v8804;

    // 0x141ef0e9d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6396;

    // 0x141ef0ea1: sub rsi, rdi
    rsi = t172;

    // 0x141ef0ea8: add rsi, rdi
    rsi = v8842;

    // 0x141ef0eab: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7024;

    // 0x141ef0eaf: sub rdi, rsi
    rdi = t173;

    // 0x141ef0ebc: add r9, rdi
    r9 = t174;

    // 0x141ef0ecd: sub r10, rsi
    r10 = t175;

    // 0x141ef0ed0: sub r10, r9
    r10 = v8890;

    // 0x141ef0edd: imul r15, r8
    r15 = t176;

    // 0x141ef0eeb: add r11, r15
    r11 = t177;

    // 0x141ef0ef2: sub r15, r11
    r15 = v8908;

    // 0x141ef0eff: add r13, r15
    r13 = t178;

    // 0x141ef0f06: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7114;

    // 0x141ef0f0e: sub r15, r13
    r15 = v8926;

    // 0x141ef0f1b: lea r14, [r15 + rbx]
    r14 = t179;

    // 0x141ef0f1f: add r14, 0x13939
    r14 = t180;

    // 0x141ef0f2e: add rdx, rdi
    rdx = v8816;

    // 0x141ef0f31: sub rcx, rdi
    rcx = v8832;

    // 0x141ef0f34: sub rax, rdi
    rax = v8824;

    // 0x141ef0f37: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7218;

    // 0x141ef0f3f: add rdx, rcx
    rdx = v8982;

    // 0x141ef0f42: sub rax, rcx
    rax = v8998;

    // 0x141ef0f4d: add rax, rdx
    rax = v9012;

    // 0x141ef0f50: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x141ef0f5e: mov rax, qword ptr [rbp - 0x80]
    rax = v7200;

    // 0x141ef0f62: sub rax, rsi
    rax = t181;

    // 0x141ef0f65: sub rax, r9
    rax = v9055;

    // 0x141ef0f68: sub rax, r10
    rax = v9063;

    // 0x141ef0f6b: mov rcx, rax
    rcx = v9071;

    // 0x141ef0f78: add rax, rcx
    rax = t182;

    // 0x141ef0f7b: add rsi, qword ptr [rbp - 0xc8]
    rsi = t183;

    // 0x141ef0f82: add rsi, r9
    rsi = v9091;

    // 0x141ef0f85: add rsi, r10
    rsi = v9099;

    // 0x141ef0f92: add rcx, rsi
    rcx = t184;

    // 0x141ef0f95: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7534;

    // 0x141ef0f9d: add rcx, rax
    rcx = v9117;

    // 0x141ef0fb1: imul rax, r8
    rax = t185;

    // 0x141ef0fb5: sub r15, r14
    r15 = v8954;

    // 0x141ef0fc2: add rcx, r15
    rcx = t186;

    // 0x141ef0fc9: sub r15, rcx
    r15 = v9156;

    // 0x141ef0fd6: add rdx, r15
    rdx = t187;

    // 0x141ef0fdd: sub r15, rdx
    r15 = v9178;

    // 0x141ef0fea: add rsi, r15
    rsi = t188;

    // 0x141ef0ff2: add rax, qword ptr [rbp - 0xc0]
    rax = t189;

    // 0x141ef0ff9: add rax, r11
    rax = v9222;

    // 0x141ef0ffc: add rax, r13
    rax = v9230;

    // 0x141ef0fff: add rax, r14
    rax = v9238;

    // 0x141ef1002: add rax, rcx
    rax = v9246;

    // 0x141ef1005: add rax, rdx
    rax = v9254;

    // 0x141ef1008: add rax, rsi
    rax = v9262;

    // 0x141ef100b: add rax, r12
    rax = t190;

    // 0x141ef1018: add rcx, rax
    rcx = t191;

    // 0x141ef101b: mov r12, rdi
    r12 = v9040;

    // 0x141ef1025: pop rbp
    rbp = v2057;

    // 0x140433edb: mov rsp, r12
    rsp = v9296;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8595;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8137;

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
    r9 = v8255;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8375;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8436;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8506;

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
    rdx = v9032;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14019932b: mov r9, rdx
    r9 = v9380;

    // 0x14019932e: mov rax, rcx
    rax = v9324;

    // 0x14019933b: mov r11, rcx
    r11 = v9324;

    // 0x14019933e: imul r11, rdx
    r11 = t192;

    // 0x140199342: mov r10, r11
    r10 = v9442;

    // 0x140199345: shr r10, 0x20
    r10 = t193;

    // 0x140199349: mov rcx, r11
    rcx = v9442;

    // 0x14019934c: shr rcx, 0x3c
    rcx = t194;

    // 0x140199350: shr r10, cl
    r10 = t195;

    // 0x140199353: xor r10, r11
    r10 = t196;

    // 0x140199356: imul r10, rdx
    r10 = t197;

    // 0x14019935a: xor r10, rax
    r10 = t198;

    // 0x140199367: imul rdx, r10
    rdx = t199;

    // 0x140199375: xor rcx, rax
    rcx = t200;

    // 0x140199378: xor rcx, rdx
    rcx = t201;

    // 0x140199385: imul rsi, r10
    rsi = t202;

    // 0x140199389: movabs rdi, 0xa5de92694bef8023
    rdi = 0xa5de92694bef8023;

    // 0x140199393: mov rdx, rsi
    rdx = v9513;

    // 0x140199396: xor rdx, rdi
    rdx = t203;

    // 0x1401993a3: and rax, r8
    rax = t204;

    // 0x1401993a6: shr r8, 0x35
    r8 = t205;

    // 0x1401993b4: imul r11, r10
    r11 = t206;

    // 0x1401993bf: sub r10, r11
    r10 = t207;

    // 0x1401993c7: mov r8, rax
    r8 = v9530;

    // 0x1401993ca: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x1404921ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14179260f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141792620: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141eefc3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eefc4c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xca;
    *(uint8_t*)0x7fff001fed6e = 0xfa;
    *(uint8_t*)0x7fff001fed6d = 0x63;
    *(uint8_t*)0x7fff001fed6c = 0xfb;
    *(uint8_t*)0x7fff001fed6b = 0x8d;
    *(uint8_t*)0x7fff001fed6a = 0xc0;
    *(uint8_t*)0x7fff001fed69 = 0x34;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141eefc58: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x141eefc67: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x141eefc84: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x63578f71a5e34c82;

    // 0x141eefc8d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2857;

    // 0x141eefc99: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2872;

    // 0x141eefca9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcf458a2556c5e626;

    // 0x141eefcaf: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2902;

    // 0x141eefcbf: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcf458a2556c5e625;

    // 0x141eefcc8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2932;

    // 0x141eefcd9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2949;

    // 0x141eefcf0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2986;

    // 0x141eefd03: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t299;
    *(uint8_t*)0x7fff001fed56 = t300;
    *(uint8_t*)0x7fff001fed55 = t301;
    *(uint8_t*)0x7fff001fed54 = t302;
    *(uint8_t*)0x7fff001fed53 = t303;
    *(uint8_t*)0x7fff001fed52 = t304;
    *(uint8_t*)0x7fff001fed51 = t305;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x141eefd0f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t306;
    *(uint8_t*)0x7fff001fed5e = t307;
    *(uint8_t*)0x7fff001fed5d = t308;
    *(uint8_t*)0x7fff001fed5c = t309;
    *(uint8_t*)0x7fff001fed5b = t310;
    *(uint8_t*)0x7fff001fed5a = t311;
    *(uint8_t*)0x7fff001fed59 = t312;
    *(uint64_t*)0x7fff001fed58 = v3037;

    // 0x141eefd1e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t313;
    *(uint8_t*)0x7fff001fedae = t314;
    *(uint8_t*)0x7fff001fedad = t315;
    *(uint8_t*)0x7fff001fedac = t316;
    *(uint8_t*)0x7fff001fedab = t317;
    *(uint8_t*)0x7fff001fedaa = t318;
    *(uint8_t*)0x7fff001feda9 = t319;
    *(uint64_t*)0x7fff001feda8 = v3050;

    // 0x141eefd2d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x141eefd3c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t320;
    *(uint8_t*)0x7fff001fed8e = t321;
    *(uint8_t*)0x7fff001fed8d = t322;
    *(uint8_t*)0x7fff001fed8c = t323;
    *(uint8_t*)0x7fff001fed8b = t324;
    *(uint8_t*)0x7fff001fed8a = t325;
    *(uint8_t*)0x7fff001fed89 = t326;
    *(uint64_t*)0x7fff001fed88 = v3076;

    // 0x141eefd4b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3089;

    // 0x141eefd5a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t327;
    *(uint8_t*)0x7fff001fed96 = t328;
    *(uint8_t*)0x7fff001fed95 = t329;
    *(uint8_t*)0x7fff001fed94 = t330;
    *(uint8_t*)0x7fff001fed93 = t331;
    *(uint8_t*)0x7fff001fed92 = t332;
    *(uint8_t*)0x7fff001fed91 = t333;
    *(uint64_t*)0x7fff001fed90 = v3102;

    // 0x141eefd69: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3115;

    // 0x141eefd78: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t334;
    *(uint8_t*)0x7fff001fedee = t335;
    *(uint8_t*)0x7fff001feded = t336;
    *(uint8_t*)0x7fff001fedec = t337;
    *(uint8_t*)0x7fff001fedeb = t338;
    *(uint8_t*)0x7fff001fedea = t339;
    *(uint8_t*)0x7fff001fede9 = t340;
    *(uint64_t*)0x7fff001fede8 = v3128;

    // 0x141eefd84: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t341;
    *(uint8_t*)0x7fff001fedb6 = t342;
    *(uint8_t*)0x7fff001fedb5 = t343;
    *(uint8_t*)0x7fff001fedb4 = t344;
    *(uint8_t*)0x7fff001fedb3 = t345;
    *(uint8_t*)0x7fff001fedb2 = t346;
    *(uint8_t*)0x7fff001fedb1 = t347;
    *(uint64_t*)0x7fff001fedb0 = v3141;

    // 0x141eefd90: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t348;
    *(uint8_t*)0x7fff001fed46 = t349;
    *(uint8_t*)0x7fff001fed45 = t350;
    *(uint8_t*)0x7fff001fed44 = t351;
    *(uint8_t*)0x7fff001fed43 = t352;
    *(uint8_t*)0x7fff001fed42 = t353;
    *(uint8_t*)0x7fff001fed41 = t354;
    *(uint64_t*)0x7fff001fed40 = v3154;

    // 0x141eefda5: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141eefde7: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141eefe15: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eefe5f: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3441;

    // 0x141eefe65: cmp dword ptr [rbp - 8], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eefe6f: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eefe77: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eefe89: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eefe9d: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x141eefeac: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x757d91d1;

    // 0x141eefeee: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3649;

    // 0x141eeff72: cmp qword ptr [rbp - 8], r8
    *(bytes<0>*)<sym> = v3649;

    // 0x141eeff9b: cmp r12, r8
    *(bytes<0>*)<sym> = v3746;

    // 0x141eeffb7: cmp r14, r13
    *(bytes<0>*)<sym> = v3762;

    // 0x141eeffc9: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef0001: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4031;

    // 0x141ef005a: lea r10d, [rax + rcx]
    *(bytes<0>*)<sym> = t355;

    // 0x141ef005e: and r10d, edx
    *(bytes<0>*)<sym> = t356;

    // 0x141ef0079: cmp ebx, r10d
    *(bytes<0>*)<sym> = t357;

    // 0x141ef007f: add r8d, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x141ef009d: and ebx, edx
    *(bytes<0>*)<sym> = t359;

    // 0x141ef009f: cmp esi, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x141ef00a4: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t359;

    // 0x141ef00b6: movzx eax, cl
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x141ef00fc: cmp cl, al
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141ef010a: cmp cl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ef0125: cmp r11b, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141ef0136: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef017c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4600;

    // 0x141ef01ab: cmp si, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ef01c0: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef01fd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef0200: adc r8d, r9d
    *(bytes<0>*)<sym> = t363;

    // 0x141ef021d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4828;

    // 0x141ef024c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x75;
    *(uint8_t*)0x7fff001fedda = 0x7d;
    *(uint8_t*)0x7fff001fedd9 = 0x91;
    *(uint64_t*)0x7fff001fedd8 = v4746;

    // 0x141ef0258: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0xa826e26;

    // 0x141ef029a: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0xf57d91da;

    // 0x141ef02ac: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x141ef02b2: test r13d, r13d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141ef03ee: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5484;

    // 0x141ef03fd: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t364;
    *(uint8_t*)0x7fff001fedc6 = t365;
    *(uint8_t*)0x7fff001fedc5 = t366;
    *(uint8_t*)0x7fff001fedc4 = t367;
    *(uint8_t*)0x7fff001fedc3 = t368;
    *(uint8_t*)0x7fff001fedc2 = t369;
    *(uint8_t*)0x7fff001fedc1 = t370;
    *(uint64_t*)0x7fff001fedc0 = v4824;

    // 0x141ef049d: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4784;

    // 0x141ef04db: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5759;

    // 0x141ef0521: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef0535: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5862;

    // 0x141ef0612: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6122;

    // 0x141ef06ee: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6379;

    // 0x141ef06f8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t371;
    *(uint8_t*)0x7fff001fee06 = t372;
    *(uint8_t*)0x7fff001fee05 = t373;
    *(uint8_t*)0x7fff001fee04 = t374;
    *(uint8_t*)0x7fff001fee03 = t375;
    *(uint8_t*)0x7fff001fee02 = t376;
    *(uint8_t*)0x7fff001fee01 = t377;
    *(uint64_t*)0x7fff001fee00 = v6396;

    // 0x141ef0747: cmp r14, rax
    *(bytes<0>*)<sym> = t378;

    // 0x141ef0752: and eax, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x141ef0757: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t380;
    *(uint8_t*)0x7fff001fedf6 = t381;
    *(uint8_t*)0x7fff001fedf5 = t382;
    *(uint8_t*)0x7fff001fedf4 = t383;
    *(uint8_t*)0x7fff001fedf3 = t384;
    *(uint8_t*)0x7fff001fedf2 = t385;
    *(uint8_t*)0x7fff001fedf1 = t386;
    *(uint64_t*)0x7fff001fedf0 = v6511;

    // 0x141ef07d8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6660;

    // 0x141ef07f5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6700;

    // 0x141ef0830: mov dword ptr [rcx + r15], r8d
    *(uint8_t*)0x7fff001fed3b = 0x75;
    *(uint8_t*)0x7fff001fed3a = 0x7d;
    *(uint8_t*)0x7fff001fed39 = 0x91;
    *(uint8_t*)0x7fff001fed38 = 0xda;
    *(uint32_t*)0x7fff001fed38 = 0x757d91da;

    // 0x141ef0850: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6800;

    // 0x141ef086b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6828;

    // 0x141ef08a6: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x19;
    *(uint8_t*)0x7fff001ff009 = 0x93;
    *(uint64_t*)0x7fff001ff008 = v6885;

    // 0x141ef08c5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x82fd17c339469d12;

    // 0x141ef08cc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6947;

    // 0x141ef090c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xa7;
    *(uint8_t*)0x7fff001fedce = 0x8;
    *(uint8_t*)0x7fff001fedcd = 0x8c;
    *(uint8_t*)0x7fff001fedcc = 0x6c;
    *(uint8_t*)0x7fff001fedcb = 0x5b;
    *(uint8_t*)0x7fff001fedca = 0x26;
    *(uint8_t*)0x7fff001fedc9 = 0xf5;
    *(uint64_t*)0x7fff001fedc8 = v7024;

    // 0x141ef0954: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7114;

    // 0x141ef099c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xdc;
    *(uint8_t*)0x7fff001fedb6 = 0xe1;
    *(uint8_t*)0x7fff001fedb5 = 0x4b;
    *(uint8_t*)0x7fff001fedb4 = 0x7c;
    *(uint8_t*)0x7fff001fedb3 = 0xa9;
    *(uint8_t*)0x7fff001fedb2 = 0x75;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v7200;

    // 0x141ef09a3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7218;

    // 0x141ef0abc: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7534;

    // 0x141ef0b2d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7576;

    // 0x141ef0b48: mov eax, edi
    *(bytes<0>*)<sym> = t387;

    // 0x141ef0b4a: and eax, 0x5a57aba1
    *(bytes<0>*)<sym> = t388;

    // 0x141ef0b83: and edi, 0x6660cb3d
    *(bytes<0>*)<sym> = t389;

    // 0x141ef0b89: cmp rdx, rsi
    *(bytes<0>*)<sym> = t390;

    // 0x141ef0b8c: adc eax, 0
    *(bytes<0>*)<sym> = t391;

    // 0x141ef0b92: cmp rdx, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x141ef0b95: sbb eax, edi
    *(bytes<0>*)<sym> = t393;

    // 0x141ef0b97: add eax, 0x3330659e
    *(bytes<0>*)<sym> = t394;

    // 0x141ef0bf7: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7995;

    // 0x141ef0c01: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t395;
    *(uint8_t*)0x7fff001fed9e = t396;
    *(uint8_t*)0x7fff001fed9d = t397;
    *(uint8_t*)0x7fff001fed9c = t398;
    *(uint8_t*)0x7fff001fed9b = t399;
    *(uint8_t*)0x7fff001fed9a = t400;
    *(uint8_t*)0x7fff001fed99 = t401;
    *(uint64_t*)0x7fff001fed98 = v8017;

    // 0x141ef0c38: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7074;

    // 0x141ef0df1: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef0dfb: mov qword ptr [r8], r12
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v7735;

    // 0x141ef0e05: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v8595;

    // 0x141ef0e09: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v8137;

    // 0x141ef0e0d: mov qword ptr [r8 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v8255;

    // 0x141ef0e14: mov qword ptr [r8 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8375;

    // 0x141ef0e1b: mov qword ptr [r8 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t430;
    *(uint8_t*)0x7fff001fef46 = t431;
    *(uint8_t*)0x7fff001fef45 = t432;
    *(uint8_t*)0x7fff001fef44 = t433;
    *(uint8_t*)0x7fff001fef43 = t434;
    *(uint8_t*)0x7fff001fef42 = t435;
    *(uint8_t*)0x7fff001fef41 = t436;
    *(uint64_t*)0x7fff001fef40 = v8436;

    // 0x141ef0e28: cmp rdi, r13
    *(bytes<0>*)<sym> = v8547;

    // 0x141ef0e2e: mov qword ptr [r8 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8506;

    // 0x141ef0f57: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v9032;

    // 0x141ef0fa0: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t444;
    *(uint8_t*)0x7fff001fefde = t445;
    *(uint8_t*)0x7fff001fefdd = t446;
    *(uint8_t*)0x7fff001fefdc = t447;
    *(uint8_t*)0x7fff001fefdb = t448;
    *(uint8_t*)0x7fff001fefda = t449;
    *(uint8_t*)0x7fff001fefd9 = t450;
    *(uint64_t*)0x7fff001fefd8 = v9131;

    // 0x140433ede: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140433ee3;

    // 0x140433eeb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140433eef;

    // 0x140199325: push rsi
    *(uint8_t*)0x7fff001feff7 = t451;
    *(uint8_t*)0x7fff001feff6 = t452;
    *(uint8_t*)0x7fff001feff5 = t453;
    *(uint8_t*)0x7fff001feff4 = t454;
    *(uint8_t*)0x7fff001feff3 = t455;
    *(uint8_t*)0x7fff001feff2 = t456;
    *(uint8_t*)0x7fff001feff1 = t457;
    *(uint64_t*)0x7fff001feff0 = v9344;

    // 0x140199326: push rdi
    *(uint8_t*)0x7fff001fefef = t458;
    *(uint8_t*)0x7fff001fefee = t459;
    *(uint8_t*)0x7fff001fefed = t460;
    *(uint8_t*)0x7fff001fefec = t461;
    *(uint8_t*)0x7fff001fefeb = t462;
    *(uint8_t*)0x7fff001fefea = t463;
    *(uint8_t*)0x7fff001fefe9 = t464;
    *(uint64_t*)0x7fff001fefe8 = v9376;

    // 0x1401993c2: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefe7 = t465;
    *(uint8_t*)0x7fff001fefe6 = t466;
    *(uint8_t*)0x7fff001fefe5 = t467;
    *(uint8_t*)0x7fff001fefe4 = t468;
    *(uint8_t*)0x7fff001fefe3 = t469;
    *(uint8_t*)0x7fff001fefe2 = t470;
    *(uint8_t*)0x7fff001fefe1 = t471;
    *(uint64_t*)0x7fff001fefe0 = v9537;

    // 0x1401993ca: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x19;
    *(uint8_t*)0x7fff001fefb9 = 0x93;
    *(uint64_t*)0x7fff001fefb8 = 0x1401993cd;

    // 0x5516549e8f8caa15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x5516549e8f8caa17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x5516549e8f8caa19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x5516549e8f8caa1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x5516549e8f8caa1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x5516549e8f8caa1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x5516549e8f8caa21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x5516549e8f8caa23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x5516549e8f8caa25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x5516549e8f8caa27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x5516549e8f8caa29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x5516549e8f8caa2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x5516549e8f8caa2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x5516549e8f8caa2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x5516549e8f8caa31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x5516549e8f8caa33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x5516549e8f8caa35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x5516549e8f8caa37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x5516549e8f8caa39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x5516549e8f8caa3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x5516549e8f8caa3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x5516549e8f8caa3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x5516549e8f8caa41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x5516549e8f8caa43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x5516549e8f8caa45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x5516549e8f8caa47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x5516549e8f8caa49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x5516549e8f8caa4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x5516549e8f8caa4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x5516549e8f8caa4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x5516549e8f8caa51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x5516549e8f8caa53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x5516549e8f8caa55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x5516549e8f8caa57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x5516549e8f8caa59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x5516549e8f8caa5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x5516549e8f8caa5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x5516549e8f8caa5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x5516549e8f8caa61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x5516549e8f8caa63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x5516549e8f8caa65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x5516549e8f8caa67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x5516549e8f8caa69: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;
```
