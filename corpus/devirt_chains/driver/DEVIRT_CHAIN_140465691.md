# Devirtualized pseudocode — chain driver_140465691

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140465691` |
| seed | `0x8d1351fbbf370ba4` |
| insns_emulated | `4000` |
| expected_insns | `1284` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1199 |
| raw mem_writes | 6621 |
| stmts after lifting | 7820 |
| constant-only writes before fold | 6796 |
| constant-only writes after fold  | 6796 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 6063 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14be
```

## CSE common sub-expressions

```
    t1 = (v2893 - v2857)
    t2 = (v2895 - v2863)
    t3 = (v2922 + v2914)
    t4 = (v2938 + v2857)
    t5 = (v5215 ^ v5211)
    t6 = (v5217 * v5211)
    t7 = (v5228 >> 0x3c)
    t8 = (v5237 >> 0x20)
    t9 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t10 = (v5246 ^ v5224)
   t11 = (v5271 * v5211)
   t12 = (v5284 ^ v5282)
   t13 = (v5286 * v5282)
   t14 = (v5297 >> 0x3c)
   t15 = (v5306 >> 0x20)
   t16 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t17 = (v5315 ^ v5293)
   t18 = (v5322 * v5282)
   t19 = (v5329 ^ v5278)
   t20 = (v5342 ^ v5340)
   t21 = (v5344 * v5340)
   t22 = (v5355 >> 0x3c)
   t23 = (v5364 >> 0x20)
   t24 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t25 = (v5380 ^ v5333)
   t26 = (v5373 ^ v5351)
   t27 = (v5389 * v5340)
   t28 = (v5396 ^ v5278)
   t29 = (v5407 ^ v5400)
   t30 = (v5409 | v5382)
   t31 = (v5425 ^ v5423)
   t32 = (v5427 * v5423)
   t33 = (v5438 >> 0x3c)
   t34 = (v5447 >> 0x20)
   t35 = (v5449 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
   t36 = (v5456 ^ v5434)
   t37 = (v5463 * v5423)
   t38 = (v5470 ^ v5278)
   t39 = (v5481 ^ v5474)
   t40 = (v5483 | v5416)
   t41 = concat(0x0, ((v5540 == 1) ? 0x1 : 0x0))
   t42 = (v5548 ^ v5546)
   t43 = (v5550 * v5546)
   t44 = (v5561 >> 0x3c)
   t45 = (v5570 >> 0x20)
   t46 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
   t47 = (v5579 ^ v5557)
   t48 = (v5604 * v5546)
   t49 = (v5611 ^ v5278)
   t50 = (v5651 + v5643)
   t51 = (v6108 ^ v6104)
   t52 = (v6110 * v6104)
   t53 = (v6121 >> 0x3c)
   t54 = (v6130 >> 0x20)
   t55 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
   t56 = (v6139 ^ v6117)
   t57 = (v6156 * v6104)
   t58 = (v6169 ^ v6167)
   t59 = (v6173 * v6167)
   t60 = (v6184 >> 0x3c)
   t61 = (v6193 >> 0x20)
   t62 = (v6195 >> (zext<64>(extract<7:0>(v6186)) & 0x3f))
   t63 = (v6202 ^ v6180)
   t64 = (v6209 * v6167)
   t65 = (v6216 ^ v6163)
   t66 = (v6227 ^ v6220)
   t67 = (v6238 ^ v6236)
   t68 = (v6240 * v6236)
   t69 = (v6251 >> 0x3c)
   t70 = (v6260 >> 0x20)
   t71 = (v6262 >> (zext<64>(extract<7:0>(v6253)) & 0x3f))
   t72 = (v6269 ^ v6247)
   t73 = (v6276 * v6236)
   t74 = (v6283 ^ v6163)
   t75 = (v6294 ^ v6287)
   t76 = (v6296 | v6229)
   t77 = concat(0xb33572, ((v6360 == 1) ? 0x1 : 0x0))
   t78 = (v6366 ^ v6364)
   t79 = (v6370 * v6364)
   t80 = (v6381 >> 0x3c)
   t81 = (v6390 >> 0x20)
   t82 = (v6392 >> (zext<64>(extract<7:0>(v6383)) & 0x3f))
   t83 = (v6399 ^ v6377)
   t84 = (v6413 * v6364)
   t85 = (v6420 ^ v6163)
   t86 = concat(0x0, ((v6446 == 1) ? 0x1 : 0x0))
   t87 = (v6452 ^ v6450)
   t88 = (v6454 * v6450)
   t89 = (v6465 >> 0x3c)
   t90 = (v6474 >> 0x20)
   t91 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
   t92 = (v6483 ^ v6461)
   t93 = (v6512 * v6450)
   t94 = (v6519 ^ v6163)
   t95 = (v6562 + v6554)
   t96 = (v6820 & v6805)
   t97 = (v6829 >> 0x16)
   t98 = (v6833 & v6805)
   t99 = zext<?>(v6957)
  t100 = zext<?>(v7055)
  t101 = zext<?>(v7058)
  t102 = zext<?>(v7066)
  t103 = zext<?>(v7074)
  t104 = (v7095 >> 0x1c)
  t105 = zext<?>(v7117)
  t106 = (v6831 >> 0x2c)
  t107 = (v7310 >> 0x37)
  t108 = (v7353 >> 0x1b)
  t109 = zext<?>(v7422)
  t110 = zext<?>(v7455)
  t111 = (v7443 << 0x1c)
  t112 = (v6955 >> 0x38)
  t113 = zext<?>(v7492)
  t114 = concat(0x0, (((~(v7502) & ~(v7506)) == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, extract<7:0>(v7470))
  t116 = concat(0x0, (extract<7:0>(v7470) + (((~(v7502) & ~(v7506)) == 1) ? 0x1 : 0x0)))
  t117 = (v7610 + v7463)
  t118 = zext<?>(v7615)
  t119 = (v7616 << 0x38)
  t120 = (v7612 & v7625)
  t121 = (v7627 | v7618)
  t122 = (v7634 >> 0x1a)
  t123 = (v7792 & 0xffffffffffffff00)
  t124 = (v7801 | v7794)
  t125 = (v7829 - v7803)
  t126 = (v7821 ^ v7855)
  t127 = (v7855 - v7847)
  t128 = (v7906 - v7847)
  t129 = (v7937 + v7929)
  t130 = (v7993 - v7847)
  t131 = (v8030 + v8070)
  t132 = zext<?>(v8120)
  t133 = zext<?>(v8128)
  t134 = zext<?>(v8137)
  t135 = zext<?>(v8146)
  t136 = zext<?>(v8149)
  t137 = zext<?>(v8160)
  t138 = zext<?>(v8168)
  t139 = (v8187 - v7857)
  t140 = (v8235 + v7857)
  t141 = concat(0x0, (((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, (((~(v8361) & ~(v8365)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v8369)
  t144 = zext<?>(v8372)
  t145 = (v8381 << 0x1c)
  t146 = (v8169 | v8383)
  t147 = zext<?>(v8399)
  t148 = zext<?>(v8466)
  t149 = concat(extract<63:8>(v8373), (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v8493)
  t151 = concat(extract<63:8>(v8494), ((v8508 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, ((((~(v8361) & ~(v8365)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, (((((~(v8361) & ~(v8365)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, ((((((~(v8361) & ~(v8365)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)) - zext<?>(v8528)))
  t155 = (v8390 & v8592)
  t156 = concat(0x0, -(((((((~(v8361) & ~(v8365)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)) - zext<?>(v8528))))
  t157 = zext<?>(v8610)
  t158 = (v8611 << 0x38)
  t159 = (v8594 + v8613)
  t160 = (v8989 - v2957)
  t161 = (v8991 - v7973)
  t162 = (v9009 + v9007)
  t163 = (v9027 + v9019)
  t164 = (v9268 + v5615)
  t165 = extract<63:56>(v2048)
  t166 = extract<55:48>(v2048)
  t167 = extract<47:40>(v2048)
  t168 = extract<39:32>(v2048)
  t169 = extract<31:24>(v2048)
  t170 = extract<23:16>(v2048)
  t171 = extract<15:8>(v2048)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2058)
  t187 = extract<55:48>(v2058)
  t188 = extract<47:40>(v2058)
  t189 = extract<39:32>(v2058)
  t190 = extract<31:24>(v2058)
  t191 = extract<23:16>(v2058)
  t192 = extract<15:8>(v2058)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2057)
  t222 = extract<55:48>(v2057)
  t223 = extract<47:40>(v2057)
  t224 = extract<39:32>(v2057)
  t225 = extract<31:24>(v2057)
  t226 = extract<23:16>(v2057)
  t227 = extract<15:8>(v2057)
  t228 = extract<63:56>(v2403)
  t229 = extract<55:48>(v2403)
  t230 = extract<47:40>(v2403)
  t231 = extract<39:32>(v2403)
  t232 = extract<31:24>(v2403)
  t233 = extract<23:16>(v2403)
  t234 = extract<15:8>(v2403)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2805)
  t250 = extract<55:48>(v2805)
  t251 = extract<47:40>(v2805)
  t252 = extract<39:32>(v2805)
  t253 = extract<31:24>(v2805)
  t254 = extract<23:16>(v2805)
  t255 = extract<15:8>(v2805)
  t256 = extract<63:56>(v2818)
  t257 = extract<55:48>(v2818)
  t258 = extract<47:40>(v2818)
  t259 = extract<39:32>(v2818)
  t260 = extract<31:24>(v2818)
  t261 = extract<23:16>(v2818)
  t262 = extract<15:8>(v2818)
  t263 = extract<63:56>(v2844)
  t264 = extract<55:48>(v2844)
  t265 = extract<47:40>(v2844)
  t266 = extract<39:32>(v2844)
  t267 = extract<31:24>(v2844)
  t268 = extract<23:16>(v2844)
  t269 = extract<15:8>(v2844)
  t270 = extract<63:56>(v2857)
  t271 = extract<55:48>(v2857)
  t272 = extract<47:40>(v2857)
  t273 = extract<39:32>(v2857)
  t274 = extract<31:24>(v2857)
  t275 = extract<23:16>(v2857)
  t276 = extract<15:8>(v2857)
  t277 = extract<63:56>(v2961)
  t278 = extract<55:48>(v2961)
  t279 = extract<47:40>(v2961)
  t280 = extract<39:32>(v2961)
  t281 = extract<31:24>(v2961)
  t282 = extract<23:16>(v2961)
  t283 = extract<15:8>(v2961)
  t284 = extract<63:56>(v2987)
  t285 = extract<55:48>(v2987)
  t286 = extract<47:40>(v2987)
  t287 = extract<39:32>(v2987)
  t288 = extract<31:24>(v2987)
  t289 = extract<23:16>(v2987)
  t290 = extract<15:8>(v2987)
  t291 = extract<63:56>(v3000)
  t292 = extract<55:48>(v3000)
  t293 = extract<47:40>(v3000)
  t294 = extract<39:32>(v3000)
  t295 = extract<31:24>(v3000)
  t296 = extract<23:16>(v3000)
  t297 = extract<15:8>(v3000)
  t298 = extract<63:56>(v3013)
  t299 = extract<55:48>(v3013)
  t300 = extract<47:40>(v3013)
  t301 = extract<39:32>(v3013)
  t302 = extract<31:24>(v3013)
  t303 = extract<23:16>(v3013)
  t304 = extract<15:8>(v3013)
  t305 = extract<63:56>(v3026)
  t306 = extract<55:48>(v3026)
  t307 = extract<47:40>(v3026)
  t308 = extract<39:32>(v3026)
  t309 = extract<31:24>(v3026)
  t310 = extract<23:16>(v3026)
  t311 = extract<15:8>(v3026)
  t312 = extract<63:56>(v3039)
  t313 = extract<55:48>(v3039)
  t314 = extract<47:40>(v3039)
  t315 = extract<39:32>(v3039)
  t316 = extract<31:24>(v3039)
  t317 = extract<23:16>(v3039)
  t318 = extract<15:8>(v3039)
  t319 = extract<63:56>(v3989)
  t320 = extract<55:48>(v3989)
  t321 = extract<47:40>(v3989)
  t322 = extract<39:32>(v3989)
  t323 = extract<31:24>(v3989)
  t324 = extract<23:16>(v3989)
  t325 = extract<15:8>(v3989)
  t326 = extract<63:56>(v5615)
  t327 = extract<55:48>(v5615)
  t328 = extract<47:40>(v5615)
  t329 = extract<39:32>(v5615)
  t330 = extract<31:24>(v5615)
  t331 = extract<23:16>(v5615)
  t332 = extract<15:8>(v5615)
  t333 = (v6424 - v6431)
  t334 = extract<31:0>(v6955)
  t335 = extract<63:56>(v6977)
  t336 = extract<55:48>(v6977)
  t337 = extract<47:40>(v6977)
  t338 = extract<39:32>(v6977)
  t339 = extract<31:24>(v6955)
  t340 = extract<23:16>(v6955)
  t341 = extract<15:8>(v6955)
  t342 = extract<63:56>(v6998)
  t343 = extract<55:48>(v6998)
  t344 = extract<47:40>(v6998)
  t345 = extract<39:32>(v6998)
  t346 = extract<31:24>(v6998)
  t347 = extract<23:16>(v6998)
  t348 = extract<15:8>(v6998)
  t349 = (v7055 & 0xfffffff)
  t350 = (v6957 & 0xfffffff)
  t351 = extract<63:56>(v7075)
  t352 = extract<55:48>(v7075)
  t353 = extract<47:40>(v7075)
  t354 = extract<39:32>(v7075)
  t355 = extract<31:24>(v7074)
  t356 = extract<23:16>(v7074)
  t357 = extract<15:8>(v7074)
  t358 = extract<63:56>(v7097)
  t359 = extract<55:48>(v7097)
  t360 = extract<47:40>(v7097)
  t361 = extract<39:32>(v7097)
  t362 = extract<31:24>(v7097)
  t363 = extract<23:16>(v7097)
  t364 = extract<15:8>(v7097)
  t365 = (extract<31:0>(v7097) & 0xfffffff)
  t366 = extract<31:24>(v7117)
  t367 = extract<23:16>(v7117)
  t368 = extract<15:8>(v7117)
  t369 = extract<7:0>(v7117)
  t370 = extract<31:0>(v7420)
  t371 = (v7422 & 0xfffffff)
  t372 = (v7117 - v7492)
  t373 = (extract<7:0>(v7470) + (((~(v7502) & ~(v7506)) == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v7614)
  t375 = extract<63:56>(v7643)
  t376 = extract<55:48>(v7643)
  t377 = extract<47:40>(v7643)
  t378 = extract<39:32>(v7643)
  t379 = extract<31:24>(v7643)
  t380 = extract<23:16>(v7643)
  t381 = extract<15:8>(v7643)
  t382 = (v6957 | 0x3ffffff)
  t383 = (0x3ffffff + v6957)
  t384 = -(v8120)
  t385 = extract<31:0>((v8116 + v8138))
  t386 = (v8146 + 0x3ffffff)
  t387 = (v8128 & 0xfffffff)
  t388 = (v8149 & 0xfffffff)
  t389 = extract<63:56>(v7857)
  t390 = extract<55:48>(v7857)
  t391 = extract<47:40>(v7857)
  t392 = extract<39:32>(v7857)
  t393 = extract<31:24>(v7857)
  t394 = extract<23:16>(v7857)
  t395 = extract<15:8>(v7857)
  t396 = extract<63:56>(v8267)
  t397 = extract<55:48>(v8267)
  t398 = extract<47:40>(v8267)
  t399 = extract<39:32>(v8267)
  t400 = extract<31:24>(v8267)
  t401 = extract<23:16>(v8267)
  t402 = extract<15:8>(v8267)
  t403 = (v7074 - v8160)
  t404 = (v8168 - v8160)
  t405 = extract<31:0>(v8350)
  t406 = (v8369 - extract<31:0>(v8367))
  t407 = (extract<31:0>(v8397) & 0xf)
  t408 = (extract<31:0>(v8350) + v8399)
  t409 = (v8372 - v8466)
  t410 = -(v8399)
  t411 = (v8493 - extract<31:0>(v8367))
  t412 = (v8466 - v8399)
  t413 = extract<63:56>(v8106)
  t414 = extract<55:48>(v8106)
  t415 = extract<47:40>(v8106)
  t416 = extract<39:32>(v8106)
  t417 = extract<31:24>(v8106)
  t418 = extract<23:16>(v8106)
  t419 = extract<15:8>(v8106)
  t420 = extract<63:56>(v8239)
  t421 = extract<55:48>(v8239)
  t422 = extract<47:40>(v8239)
  t423 = extract<39:32>(v8239)
  t424 = extract<31:24>(v8239)
  t425 = extract<23:16>(v8239)
  t426 = extract<15:8>(v8239)
  t427 = -(((((((~(v8361) & ~(v8365)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)) - zext<?>(v8528)))
  t428 = zext<?>(v8609)
  t429 = extract<63:56>(v9035)
  t430 = extract<55:48>(v9035)
  t431 = extract<47:40>(v9035)
  t432 = extract<39:32>(v9035)
  t433 = extract<31:24>(v9035)
  t434 = extract<23:16>(v9035)
  t435 = extract<15:8>(v9035)
  t436 = extract<63:56>(v9276)
  t437 = extract<55:48>(v9276)
  t438 = extract<47:40>(v9276)
  t439 = extract<39:32>(v9276)
  t440 = extract<31:24>(v9276)
  t441 = extract<23:16>(v9276)
  t442 = extract<15:8>(v9276)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402183b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424b242f: mov rbp, rsp
    rbp = v2770;

    // 0x1424b2439: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424b2444: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424b244d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424b2462: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1424b246b: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1424b2473: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1424b249a: mov r14, rdx
    r14 = v2887;

    // 0x1424b24a4: mov rax, rbx
    rax = v2891;

    // 0x1424b24a7: sub rax, r9
    rax = t1;

    // 0x1424b24b1: sub rax, r8
    rax = t2;

    // 0x1424b24be: add rcx, rax
    rcx = t3;

    // 0x1424b24d6: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1424b24de: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1424b24e6: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1424b24f5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1424b2501: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1424b250d: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1424b2519: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1424b2528: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1424b2534: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1424b2543: lea rsi, [r10 + r9]
    rsi = t4;

    // 0x1424b255e: mov r9, rbx
    r9 = v2891;

    // 0x1424b2564: mov rsi, r9
    rsi = v3078;

    // 0x1424b2589: add rcx, r10
    rcx = v3121;

    // 0x1424b25be: add rcx, r10
    rcx = v3183;

    // 0x1424b25d9: mov r9, r11
    r9 = v2859;

    // 0x1424b25df: mov r11, rbx
    r11 = v2891;

    // 0x1424b25e5: mov r14, r11
    r14 = v3216;

    // 0x1424b261b: mov r15, rax
    r15 = v3275;

    // 0x1424b2650: imul rcx, r14
    rcx = v3236;

    // 0x1424b2682: imul r15, r14
    r15 = v3402;

    // 0x1424b26bd: mov r12, r15
    r12 = v3459;

    // 0x1424b26de: mov r9, rdx
    r9 = v3201;

    // 0x1424b26f6: mov r9, r13
    r9 = v3516;

    // 0x1424b2726: or rax, r15
    rax = v3598;

    // 0x1424b2729: sub rbx, rax
    rbx = v2891;

    // 0x1424b272c: mov rdx, rax
    rdx = v3636;

    // 0x1424b2736: mov rax, rbx
    rax = v3643;

    // 0x1424b2739: mov r13, qword ptr [rbp - 0x28]
    r13 = v2889;

    // 0x1424b2741: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3013;

    // 0x1424b2748: sub rdi, rdx
    rdi = v3672;

    // 0x1424b274b: sub rdi, rax
    rdi = v3674;

    // 0x1424b274e: sub rbx, rax
    rbx = v3643;

    // 0x1424b2755: mov r12, qword ptr [rbp - 0x18]
    r12 = v3307;

    // 0x1424b275d: add r9, rdi
    r9 = v3702;

    // 0x1424b2760: sub rbx, rdi
    rbx = v3690;

    // 0x1424b276d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3205;

    // 0x1424b2795: add r8, r15
    r8 = v2863;

    // 0x1424b27bc: sub rax, rdi
    rax = v3799;

    // 0x1424b27cc: mov rax, qword ptr [rbp - 0x30]
    rax = v2938;

    // 0x1424b27d7: add rax, r15
    rax = v3831;

    // 0x1424b27da: add rax, rdi
    rax = v3839;

    // 0x1424b27ff: mov r12, r15
    r12 = v3885;

    // 0x1424b2805: mov rax, qword ptr [rbp - 0x20]
    rax = v3275;

    // 0x1424b281b: mov rdx, rsi
    rdx = v3150;

    // 0x1424b2844: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2987;

    // 0x1424b2858: or rdx, r15
    rdx = v3964;

    // 0x1424b2860: mov rax, rdx
    rax = v4019;

    // 0x1424b2890: mov rdx, rsi
    rdx = v4093;

    // 0x1424b28a0: mov r10, rdi
    r10 = v4114;

    // 0x1424b28b4: add r10, rax
    r10 = v4135;

    // 0x1424b28bb: add rdx, r10
    rdx = v4146;

    // 0x1424b28f9: or rdi, rdx
    rdi = v4178;

    // 0x1424b28fc: mov r8, rdi
    r8 = v4246;

    // 0x1424b28ff: mov r10, qword ptr [rbp - 0x58]
    r10 = v2974;

    // 0x1424b2903: mov rcx, r10
    rcx = v4255;

    // 0x1424b2914: mov rax, rcx
    rax = v4259;

    // 0x1424b291a: mov rsi, rax
    rsi = v4270;

    // 0x1424b2939: mov rax, rcx
    rax = v4289;

    // 0x1424b294a: add rax, rsi
    rax = v4275;

    // 0x1424b297d: mov rdx, rax
    rdx = v4317;

    // 0x1424b298a: mov r14, rax
    r14 = v4317;

    // 0x1424b29c0: mov r12, rax
    r12 = v4317;

    // 0x1424b2a2c: mov rcx, r8
    rcx = v4253;

    // 0x1424b2a39: sub rax, r8
    rax = v4676;

    // 0x1424b2a3c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2889;

    // 0x1424b2a44: sub rcx, rax
    rcx = v4707;

    // 0x1424b2a47: add rax, r8
    rax = v4253;

    // 0x1424b2a54: mov r13, qword ptr [rbp - 0x10]
    r13 = v3205;

    // 0x1424b2a62: add rdx, rcx
    rdx = v4767;

    // 0x1424b2a65: add rcx, rsi
    rcx = v4623;

    // 0x1424b2a68: mov r14, qword ptr [rbp - 0x18]
    r14 = v3307;

    // 0x1424b2a70: add rax, rcx
    rax = v4793;

    // 0x1424b2a73: sub rdx, rcx
    rdx = v4775;

    // 0x1424b2a83: mov r15, qword ptr [rbp - 0x20]
    r15 = v3275;

    // 0x1424b2a8b: add rcx, rax
    rcx = v4797;

    // 0x1424b2a9f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3054;

    // 0x1424b2aa6: mov rsi, rdx
    rsi = v4850;

    // 0x1424b2aa9: xor rsi, rax
    rsi = v4848;

    // 0x1424b2ab0: mov rcx, rsi
    rcx = v4861;

    // 0x1424b2ab7: mov r8, rsi
    r8 = v4861;

    // 0x1424b2acb: mov r9, rdx
    r9 = v4850;

    // 0x1424b2ace: mov r10, rdx
    r10 = v4850;

    // 0x1424b2ad1: xor r9, rdi
    r9 = v4890;

    // 0x1424b2ad8: mov rcx, r9
    rcx = v4903;

    // 0x1424b2adf: mov rdx, r9
    rdx = v4903;

    // 0x1424b2b01: mov rdi, r10
    rdi = v4894;

    // 0x1424b2b04: xor rdi, rsi
    rdi = v4954;

    // 0x1424b2b0b: mov rcx, rdi
    rcx = v4965;

    // 0x1424b2b12: mov rax, rdi
    rax = v4965;

    // 0x1424b2b30: mov rdi, r10
    rdi = v4894;

    // 0x1424b2b33: xor rdi, rsi
    rdi = v5012;

    // 0x1424b2b3a: mov rcx, rdi
    rcx = v5023;

    // 0x1424b2b41: mov r9, rdi
    r9 = v5023;

    // 0x1424b2b99: mov r9, r10
    r9 = v4894;

    // 0x1424b2b9c: xor r9, rdi
    r9 = v5132;

    // 0x1424b2ba3: mov rcx, r9
    rcx = v5143;

    // 0x1424b2baa: mov r10, r9
    r10 = v5143;

    // 0x1424b2bd0: mov r8, rdx
    r8 = v5207;

    // 0x1424b2bdd: mov r11, qword ptr [rbp - 0x48]
    r11 = v2844;

    // 0x1424b2be1: mov r9, r11
    r9 = v5213;

    // 0x1424b2be4: xor r9, rdi
    r9 = t5;

    // 0x1424b2be7: imul r9, rdi
    r9 = t6;

    // 0x1424b2beb: mov rcx, r9
    rcx = v5224;

    // 0x1424b2bee: shr rcx, 0x3c
    rcx = t7;

    // 0x1424b2bf2: mov rdx, r9
    rdx = v5224;

    // 0x1424b2bf5: shr rdx, 0x20
    rdx = t8;

    // 0x1424b2bf9: shr rdx, cl
    rdx = t9;

    // 0x1424b2c06: xor rdx, r9
    rdx = t10;

    // 0x1424b2c09: imul rdx, rdi
    rdx = t11;

    // 0x1424b2c17: mov r9, r11
    r9 = v5213;

    // 0x1424b2c1a: xor r9, rdi
    r9 = t12;

    // 0x1424b2c1d: imul r9, rdi
    r9 = t13;

    // 0x1424b2c21: mov rcx, r9
    rcx = v5293;

    // 0x1424b2c24: shr rcx, 0x3c
    rcx = t14;

    // 0x1424b2c28: mov rsi, r9
    rsi = v5293;

    // 0x1424b2c2b: shr rsi, 0x20
    rsi = t15;

    // 0x1424b2c2f: shr rsi, cl
    rsi = t16;

    // 0x1424b2c32: xor rsi, r9
    rsi = t17;

    // 0x1424b2c35: imul rsi, rdi
    rsi = t18;

    // 0x1424b2c39: xor rsi, rdx
    rsi = t19;

    // 0x1424b2c46: mov r9, r11
    r9 = v5213;

    // 0x1424b2c49: xor r9, rdi
    r9 = t20;

    // 0x1424b2c4c: imul r9, rdi
    r9 = t21;

    // 0x1424b2c50: mov rcx, r9
    rcx = v5351;

    // 0x1424b2c53: shr rcx, 0x3c
    rcx = t22;

    // 0x1424b2c57: mov r10, r9
    r10 = v5351;

    // 0x1424b2c5a: shr r10, 0x20
    r10 = t23;

    // 0x1424b2c5e: shr r10, cl
    r10 = t24;

    // 0x1424b2c6b: xor rcx, rsi
    rcx = t25;

    // 0x1424b2c6e: xor r10, r9
    r10 = t26;

    // 0x1424b2c71: imul r10, rdi
    r10 = t27;

    // 0x1424b2c75: xor r10, rdx
    r10 = t28;

    // 0x1424b2c82: xor r9, r10
    r9 = t29;

    // 0x1424b2c85: or r9, rcx
    r9 = t30;

    // 0x1424b2c92: mov rdi, r11
    rdi = v5213;

    // 0x1424b2c95: xor rdi, rsi
    rdi = t31;

    // 0x1424b2c98: imul rdi, rsi
    rdi = t32;

    // 0x1424b2c9c: mov rcx, rdi
    rcx = v5434;

    // 0x1424b2c9f: shr rcx, 0x3c
    rcx = t33;

    // 0x1424b2ca3: mov r10, rdi
    r10 = v5434;

    // 0x1424b2ca6: shr r10, 0x20
    r10 = t34;

    // 0x1424b2caa: shr r10, cl
    r10 = t35;

    // 0x1424b2cad: xor r10, rdi
    r10 = t36;

    // 0x1424b2cb0: imul r10, rsi
    r10 = t37;

    // 0x1424b2cb4: xor r10, rdx
    r10 = t38;

    // 0x1424b2cc1: xor rcx, r10
    rcx = t39;

    // 0x1424b2cdb: sub rsi, rax
    rsi = v5514;

    // 0x1424b2ce4: or rcx, r9
    rcx = t40;

    // 0x1424b2ce7: sete dil
    rdi = t41;

    // 0x1424b2ceb: mov r9, rdi
    r9 = v5542;

    // 0x1424b2cf8: mov r10, r11
    r10 = v5213;

    // 0x1424b2cfb: xor r10, rdi
    r10 = t42;

    // 0x1424b2cfe: imul r10, rdi
    r10 = t43;

    // 0x1424b2d02: mov rcx, r10
    rcx = v5557;

    // 0x1424b2d05: shr rcx, 0x3c
    rcx = t44;

    // 0x1424b2d09: mov r8, r10
    r8 = v5557;

    // 0x1424b2d0c: shr r8, 0x20
    r8 = t45;

    // 0x1424b2d10: shr r8, cl
    r8 = t46;

    // 0x1424b2d1a: xor r8, r10
    r8 = t47;

    // 0x1424b2d1d: imul r8, rdi
    r8 = t48;

    // 0x1424b2d21: xor r8, rdx
    r8 = t49;

    // 0x1424b2d2b: add rsi, rax
    rsi = v5490;

    // 0x1424b2d2e: mov rcx, r8
    rcx = v5615;

    // 0x1424b2d31: sub rcx, rsi
    rcx = v5641;

    // 0x1424b2d3e: add r12, rcx
    r12 = t50;

    // 0x1424b2d45: add r12, rsi
    r12 = v5633;

    // 0x1424b2d52: mov rax, qword ptr [rbp - 0x58]
    rax = v2974;

    // 0x1424b2d56: mov rsi, rax
    rsi = v5675;

    // 0x1424b2d59: xor rsi, rdi
    rsi = v5673;

    // 0x1424b2d60: mov rcx, rsi
    rcx = v5686;

    // 0x1424b2d67: mov rdx, rsi
    rdx = v5686;

    // 0x1424b2d7e: mov r9, rax
    r9 = v5675;

    // 0x1424b2d81: mov r10, rax
    r10 = v5675;

    // 0x1424b2d84: xor r9, r8
    r9 = v5722;

    // 0x1424b2d8b: mov rcx, r9
    rcx = v5735;

    // 0x1424b2d92: mov rsi, r9
    rsi = v5735;

    // 0x1424b2db4: mov r8, rax
    r8 = v5675;

    // 0x1424b2db7: xor r8, rdi
    r8 = v5786;

    // 0x1424b2dbe: mov rcx, r8
    rcx = v5797;

    // 0x1424b2dc5: mov r9, r8
    r9 = v5797;

    // 0x1424b2df6: mov rax, r14
    rax = v4791;

    // 0x1424b2e05: sub rdx, r12
    rdx = v5873;

    // 0x1424b2e26: mov r8, r10
    r8 = v5726;

    // 0x1424b2e29: xor r8, rdi
    r8 = v5916;

    // 0x1424b2e30: mov rcx, r8
    rcx = v5927;

    // 0x1424b2e37: mov r9, r8
    r9 = v5927;

    // 0x1424b2e5e: mov r9, rdi
    r9 = v5991;

    // 0x1424b2e6b: mov r8, r10
    r8 = v5726;

    // 0x1424b2e6e: xor r8, rdi
    r8 = v5995;

    // 0x1424b2e75: mov rcx, r8
    rcx = v6006;

    // 0x1424b2e7c: mov r10, r8
    r10 = v6006;

    // 0x1424b2e8c: mov rbx, r9
    rbx = v6037;

    // 0x1424b2ea4: mov r8, r10
    r8 = v6068;

    // 0x1424b2ea7: sub r8, r12
    r8 = v6086;

    // 0x1424b2eaa: sub r8, rdx
    r8 = v6088;

    // 0x1424b2eb7: mov r11, qword ptr [rbp - 0x90]
    r11 = v2857;

    // 0x1424b2ebe: mov r10, r11
    r10 = v6106;

    // 0x1424b2ec1: xor r10, r9
    r10 = t51;

    // 0x1424b2ec4: imul r10, r9
    r10 = t52;

    // 0x1424b2ec8: mov rcx, r10
    rcx = v6117;

    // 0x1424b2ecb: shr rcx, 0x3c
    rcx = t53;

    // 0x1424b2ecf: mov rdi, r10
    rdi = v6117;

    // 0x1424b2ed2: shr rdi, 0x20
    rdi = t54;

    // 0x1424b2ed6: shr rdi, cl
    rdi = t55;

    // 0x1424b2ee6: xor rdi, r10
    rdi = t56;

    // 0x1424b2ee9: imul rdi, r9
    rdi = t57;

    // 0x1424b2ef7: mov r9, r11
    r9 = v6106;

    // 0x1424b2efa: mov r14, r11
    r14 = v6106;

    // 0x1424b2efd: xor r9, r8
    r9 = t58;

    // 0x1424b2f00: imul r9, r8
    r9 = t59;

    // 0x1424b2f04: mov rcx, r9
    rcx = v6180;

    // 0x1424b2f07: shr rcx, 0x3c
    rcx = t60;

    // 0x1424b2f0b: mov r11, r9
    r11 = v6180;

    // 0x1424b2f0e: shr r11, 0x20
    r11 = t61;

    // 0x1424b2f12: shr r11, cl
    r11 = t62;

    // 0x1424b2f15: xor r11, r9
    r11 = t63;

    // 0x1424b2f18: imul r11, r8
    r11 = t64;

    // 0x1424b2f1c: xor r11, rdi
    r11 = t65;

    // 0x1424b2f29: xor r10, r11
    r10 = t66;

    // 0x1424b2f36: mov r9, r14
    r9 = v6171;

    // 0x1424b2f39: xor r9, r8
    r9 = t67;

    // 0x1424b2f3c: imul r9, r8
    r9 = t68;

    // 0x1424b2f40: mov rcx, r9
    rcx = v6247;

    // 0x1424b2f43: shr rcx, 0x3c
    rcx = t69;

    // 0x1424b2f47: mov r11, r9
    r11 = v6247;

    // 0x1424b2f4a: shr r11, 0x20
    r11 = t70;

    // 0x1424b2f4e: shr r11, cl
    r11 = t71;

    // 0x1424b2f51: xor r11, r9
    r11 = t72;

    // 0x1424b2f54: imul r11, r8
    r11 = t73;

    // 0x1424b2f58: xor r11, rdi
    r11 = t74;

    // 0x1424b2f65: xor rcx, r11
    rcx = t75;

    // 0x1424b2f6f: mov rax, r15
    rax = v4823;

    // 0x1424b2f78: add r8, r12
    r8 = v5665;

    // 0x1424b2f85: sub r9, r8
    r9 = v6328;

    // 0x1424b2f94: or rcx, r10
    rcx = t76;

    // 0x1424b2f97: sete bl
    rbx = t77;

    // 0x1424b2fa4: mov r11, r14
    r11 = v6171;

    // 0x1424b2fa7: mov r15, r14
    r15 = v6171;

    // 0x1424b2faa: xor r11, r10
    r11 = t78;

    // 0x1424b2fad: imul r11, r10
    r11 = t79;

    // 0x1424b2fb1: mov rcx, r11
    rcx = v6377;

    // 0x1424b2fb4: shr rcx, 0x3c
    rcx = t80;

    // 0x1424b2fb8: mov r14, r11
    r14 = v6377;

    // 0x1424b2fbb: shr r14, 0x20
    r14 = t81;

    // 0x1424b2fbf: shr r14, cl
    r14 = t82;

    // 0x1424b2fc4: xor r14, r11
    r14 = t83;

    // 0x1424b2fc7: imul r14, r10
    r14 = t84;

    // 0x1424b2fcb: xor r14, rdi
    r14 = t85;

    // 0x1424b2fdd: sete al
    rax = t86;

    // 0x1424b2fea: mov r11, r15
    r11 = v6368;

    // 0x1424b2fed: xor r11, r10
    r11 = t87;

    // 0x1424b2ff0: imul r11, r10
    r11 = t88;

    // 0x1424b2ff4: mov rcx, r11
    rcx = v6461;

    // 0x1424b2ff7: shr rcx, 0x3c
    rcx = t89;

    // 0x1424b2ffb: mov r14, r11
    r14 = v6461;

    // 0x1424b2ffe: shr r14, 0x20
    r14 = t90;

    // 0x1424b3002: shr r14, cl
    r14 = t91;

    // 0x1424b3008: mov rbx, rax
    rbx = v6448;

    // 0x1424b3011: xor r14, r11
    r14 = t92;

    // 0x1424b3014: imul r14, r10
    r14 = t93;

    // 0x1424b3018: xor r14, rdi
    r14 = t94;

    // 0x1424b301b: sub r14, r12
    r14 = v6523;

    // 0x1424b301e: sub r14, rdx
    r14 = v6530;

    // 0x1424b3021: sub r14, rsi
    r14 = v6538;

    // 0x1424b3024: sub r14, r9
    r14 = v6546;

    // 0x1424b3031: add rax, r14
    rax = t95;

    // 0x1424b3034: add r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x1424b303b: add r8, r9
    r8 = v6572;

    // 0x1424b304f: add rcx, rax
    rcx = v6590;

    // 0x1424b3059: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1424b305d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4623;

    // 0x1424b3061: sub r13, rsi
    r13 = v6621;

    // 0x1424b3064: mov rax, qword ptr [rbp - 0x88]
    rax = v5253;

    // 0x1424b3079: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3205;

    // 0x1424b3087: add rsi, rax
    rsi = v6635;

    // 0x1424b308a: mov rdi, rdx
    rdi = v6643;

    // 0x1424b308d: sub rdi, rsi
    rdi = v6669;

    // 0x1424b30a2: add rax, rdi
    rax = v6689;

    // 0x1424b30a5: sub r13, rax
    r13 = v6625;

    // 0x1424b30a8: add rdi, rsi
    rdi = v6661;

    // 0x1424b30b2: mov rdx, r13
    rdx = v6701;

    // 0x1424b30cb: sub rax, rcx
    rax = v6736;

    // 0x1424b30e0: add rdx, rsi
    rdx = v6763;

    // 0x1424b30e7: add rsi, rcx
    rsi = v6743;

    // 0x1424b30f6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2974;

    // 0x1424b30fa: mov r12, rdi
    r12 = v6807;

    // 0x1424b3100: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3000;

    // 0x1424b3104: mov r15, rdx
    r15 = v6818;

    // 0x1424b3107: and r15, rax
    r15 = t96;

    // 0x1424b310a: mov r10, rdx
    r10 = v6818;

    // 0x1424b310d: mov r14, rdx
    r14 = v6818;

    // 0x1424b3110: shr r10, 0x16
    r10 = t97;

    // 0x1424b3114: and r10, rax
    r10 = t98;

    // 0x1424b311e: mov rax, r15
    rax = v6822;

    // 0x1424b3125: mov rcx, rax
    rcx = v6863;

    // 0x1424b312f: mov rdx, r10
    rdx = v6840;

    // 0x1424b3136: mov rax, rdx
    rax = v6882;

    // 0x1424b313d: mov r8, r15
    r8 = v6822;

    // 0x1424b3144: mov rbx, r8
    rbx = v6897;

    // 0x1424b314b: add rbx, rcx
    rbx = v6867;

    // 0x1424b314e: mov r11, rbx
    r11 = v6910;

    // 0x1424b3151: add rbx, rax
    rbx = v6888;

    // 0x1424b3168: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3013;

    // 0x1424b316f: lea ecx, [rbx + r9]
    rcx = t99;

    // 0x1424b3178: mov rax, rcx
    rax = v6958;

    // 0x1424b317b: sub eax, ebx
    rax = t99;

    // 0x1424b317d: mov rbx, rax
    rbx = v6977;

    // 0x1424b3187: sub r13, qword ptr [rbp - 0x18]
    r13 = v6701;

    // 0x1424b319b: mov rax, qword ptr [rbp - 0x10]
    rax = v3205;

    // 0x1424b31ac: mov eax, r9d
    rax = t100;

    // 0x1424b31af: and eax, r13d
    rax = t101;

    // 0x1424b31b2: and ecx, r13d
    rcx = t102;

    // 0x1424b31b5: and ebx, r13d
    rbx = t103;

    // 0x1424b31b8: mov r13, rbx
    r13 = v7075;

    // 0x1424b31c2: mov rbx, r9
    rbx = v6955;

    // 0x1424b31c5: shr rbx, 0x1c
    rbx = t104;

    // 0x1424b31d5: and ebx, esi
    rbx = t105;

    // 0x1424b31fa: shr r14, 0x2c
    r14 = t106;

    // 0x1424b3202: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2974;

    // 0x1424b320e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6937;

    // 0x1424b3212: mov rax, rsi
    rax = v7207;

    // 0x1424b3243: mov r8, rsi
    r8 = v7207;

    // 0x1424b3248: mov rdi, r9
    rdi = v6955;

    // 0x1424b324b: shr rdi, 0x37
    rdi = t107;

    // 0x1424b3260: mov r14, r9
    r14 = v6955;

    // 0x1424b3263: shr r14, 0x1b
    r14 = t108;

    // 0x1424b3267: mov rax, r8
    rax = v7300;

    // 0x1424b3284: mov r12, qword ptr [rbp - 0xc0]
    r12 = v7147;

    // 0x1424b328b: mov rax, qword ptr [rbp - 0xd0]
    rax = v7097;

    // 0x1424b3292: lea r10d, [r12 + rax]
    r10 = t109;

    // 0x1424b3296: mov edi, r10d
    rdi = t109;

    // 0x1424b3299: sub edi, esi
    rdi = t109;

    // 0x1424b329d: add edi, edx
    rdi = t109;

    // 0x1424b329f: mov r11d, edi
    r11 = t109;

    // 0x1424b32a7: and r11d, eax
    r11 = t110;

    // 0x1424b32aa: shl rdi, 0x1c
    rdi = t111;

    // 0x1424b32ae: shr r9, 0x38
    r9 = t112;

    // 0x1424b32b5: add r10d, edx
    r10 = t109;

    // 0x1424b32b8: and r10d, eax
    r10 = t113;

    // 0x1424b32c2: seta r8b
    r8 = t114;

    // 0x1424b32d7: or al, r8b
    rax = t114;

    // 0x1424b32f6: add cl, r9b
    rcx = t115;

    // 0x1424b32f9: add cl, al
    rcx = t116;

    // 0x1424b32fb: sub cl, r8b
    rcx = t116;

    // 0x1424b32fe: mov rax, qword ptr [rbp - 0xc8]
    rax = v7075;

    // 0x1424b3305: lea rsi, [rax + rdi]
    rsi = t117;

    // 0x1424b3309: movzx eax, cl
    rax = t118;

    // 0x1424b330c: shl rax, 0x38
    rax = t119;

    // 0x1424b331a: and rsi, rcx
    rsi = t120;

    // 0x1424b331d: or rsi, rax
    rsi = t121;

    // 0x1424b3323: shr rsi, cl
    rsi = t122;

    // 0x1424b332a: mov rax, qword ptr [rbp - 0x30]
    rax = v3847;

    // 0x1424b332e: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3903;

    // 0x1424b3335: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4829;

    // 0x1424b3340: mov rax, rsi
    rax = v7643;

    // 0x1424b3343: sub rax, qword ptr [rbp - 0x108]
    rax = v7678;

    // 0x1424b334a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6767;

    // 0x1424b334e: add rdx, qword ptr [rbp - 0x110]
    rdx = v6709;

    // 0x1424b3355: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7017;

    // 0x1424b335c: sub rax, rsi
    rax = v7680;

    // 0x1424b335f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6998;

    // 0x1424b3363: sub rcx, rsi
    rcx = v7708;

    // 0x1424b3366: add rdx, rsi
    rdx = v7698;

    // 0x1424b3369: mov r13, qword ptr [rbp - 0x78]
    r13 = v6338;

    // 0x1424b3371: sub rcx, rax
    rcx = v7710;

    // 0x1424b3374: add rdx, rax
    rdx = v7728;

    // 0x1424b337c: add rdx, rcx
    rdx = v7748;

    // 0x1424b3383: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3205;

    // 0x1424b338d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2818;

    // 0x1424b3391: mov rcx, rsi
    rcx = v7790;

    // 0x1424b3394: and rcx, 0xffffffffffffff00
    rcx = t123;

    // 0x1424b339f: or r11, rcx
    r11 = t124;

    // 0x1424b33bc: mov rcx, rsi
    rcx = v7790;

    // 0x1424b33bf: sub rcx, r11
    rcx = t125;

    // 0x1424b33c2: mov r12, qword ptr [rbp - 0x88]
    r12 = v5253;

    // 0x1424b33c9: mov rax, r12
    rax = v7839;

    // 0x1424b33d0: add r11, rax
    r11 = v7803;

    // 0x1424b33d3: mov r10, qword ptr [rbp - 0x70]
    r10 = v3026;

    // 0x1424b33d7: xor r9, r10
    r9 = t126;

    // 0x1424b33da: sub r10, r11
    r10 = t127;

    // 0x1424b33dd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5496;

    // 0x1424b33e5: add rax, r10
    rax = v7874;

    // 0x1424b33e8: sub rcx, rax
    rcx = v7831;

    // 0x1424b33eb: mov rax, rcx
    rax = v7886;

    // 0x1424b33ee: mov r8, rcx
    r8 = v7886;

    // 0x1424b33f1: mov r15, qword ptr [rbp - 0x80]
    r15 = v5586;

    // 0x1424b3406: sub rcx, r11
    rcx = t128;

    // 0x1424b3409: sub rcx, r10
    rcx = v7913;

    // 0x1424b340c: sub rcx, rax
    rcx = v7921;

    // 0x1424b3419: add rsi, rcx
    rsi = t129;

    // 0x1424b341c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6037;

    // 0x1424b3420: or rcx, qword ptr [rbp - 0x48]
    rcx = v5883;

    // 0x1424b343d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2957;

    // 0x1424b344c: sub rdi, r11
    rdi = t130;

    // 0x1424b344f: sub rdi, r10
    rdi = v8006;

    // 0x1424b3452: sub rdi, rax
    rdi = v8014;

    // 0x1424b3455: sub rdi, rsi
    rdi = v8022;

    // 0x1424b3458: add rsi, rax
    rsi = v7900;

    // 0x1424b345b: add r10, r11
    r10 = v7847;

    // 0x1424b345e: sub r8, rsi
    r8 = v7896;

    // 0x1424b3461: add r10, rsi
    r10 = v8046;

    // 0x1424b346e: add rdi, rax
    rdi = t131;

    // 0x1424b3475: sub r8, rdi
    r8 = v8054;

    // 0x1424b3478: add r10, rdi
    r10 = v8062;

    // 0x1424b347b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6494;

    // 0x1424b3483: add r10, r8
    r10 = v8092;

    // 0x1424b348b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6977;

    // 0x1424b3492: mov ecx, esi
    rcx = t99;

    // 0x1424b3494: or ecx, eax
    rcx = t132;

    // 0x1424b3496: add eax, esi
    rax = t133;

    // 0x1424b3498: neg ecx
    rcx = t134;

    // 0x1424b349a: lea r11d, [rsi + rcx]
    r11 = t135;

    // 0x1424b349e: add r11d, 0x3ffffff
    r11 = t136;

    // 0x1424b34aa: and eax, ecx
    rax = t137;

    // 0x1424b34ac: and r11d, ecx
    r11 = t138;

    // 0x1424b34af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3205;

    // 0x1424b34b8: mov r13, qword ptr [rbp - 0x178]
    r13 = v2831;

    // 0x1424b34c3: sub r13, r9
    r13 = t139;

    // 0x1424b34cc: or rcx, rdi
    rcx = v8210;

    // 0x1424b34d3: imul r13, rcx
    r13 = v8200;

    // 0x1424b34d7: add r13, r9
    r13 = t140;

    // 0x1424b34da: mov rsi, r15
    rsi = v7898;

    // 0x1424b34dd: or rsi, rbx
    rsi = v7872;

    // 0x1424b34e0: or rsi, r12
    rsi = v7839;

    // 0x1424b34e3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2961;

    // 0x1424b34ea: mov r9, qword ptr [rbp - 0x140]
    r9 = v4253;

    // 0x1424b34f1: sub rcx, r9
    rcx = v8263;

    // 0x1424b34ff: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4707;

    // 0x1424b3506: sub rcx, rsi
    rcx = v8290;

    // 0x1424b3510: mov r8, qword ptr [rbp - 0x90]
    r8 = v2857;

    // 0x1424b3517: lea rbx, [rcx + r8]
    rbx = v8311;

    // 0x1424b3520: add rsi, rbx
    rsi = v8315;

    // 0x1424b3523: add r9, rsi
    r9 = v8319;

    // 0x1424b352e: seta cl
    rcx = t141;

    // 0x1424b3537: seta r15b
    r15 = t142;

    // 0x1424b353b: mov eax, ecx
    rax = t143;

    // 0x1424b353d: sub eax, r15d
    rax = t144;

    // 0x1424b3540: mov r8, rax
    r8 = v8373;

    // 0x1424b3543: shl r8, 0x1c
    r8 = t145;

    // 0x1424b3547: or r11, r8
    r11 = t146;

    // 0x1424b354a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7097;

    // 0x1424b3551: and edx, 0xf
    rdx = t147;

    // 0x1424b3554: mov r12, qword ptr [rbp - 0x118]
    r12 = v7211;

    // 0x1424b355f: add r12d, edx
    r12 = t147;

    // 0x1424b3562: add r12d, dword ptr [rbp - 0xc0]
    r12 = t147;

    // 0x1424b3571: mov r8d, r12d
    r8 = t147;

    // 0x1424b3574: sub r8d, r14d
    r8 = t147;

    // 0x1424b357d: sub r8d, edx
    r8 = t147;

    // 0x1424b3580: add ecx, r8d
    rcx = t148;

    // 0x1424b3585: seta al
    rax = t149;

    // 0x1424b358b: sub r14d, r12d
    r14 = t150;

    // 0x1424b3591: sete r14b
    r14 = t151;

    // 0x1424b3595: and r15b, r14b
    r15 = t152;

    // 0x1424b3598: or r15b, al
    r15 = t153;

    // 0x1424b359e: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x1424b35a5: mov rax, qword ptr [rbp - 0xd8]
    rax = v6602;

    // 0x1424b35b0: mov rax, qword ptr [rbp - 0x18]
    rax = v7752;

    // 0x1424b35c3: sbb r15b, 0
    r15 = t154;

    // 0x1424b35d1: and r11, rax
    r11 = t155;

    // 0x1424b35d4: neg r15b
    r15 = t156;

    // 0x1424b35d7: movzx eax, r15b
    rax = t157;

    // 0x1424b35db: shl rax, 0x38
    rax = t158;

    // 0x1424b35df: add r11, rax
    r11 = t159;

    // 0x1424b35e2: add r11, qword ptr [rbp - 0x98]
    r11 = v8620;

    // 0x1424b35e9: sub r11, rbx
    r11 = v8628;

    // 0x1424b35ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v8267;

    // 0x1424b35f3: sub rax, rsi
    rax = v8644;

    // 0x1424b35fb: add r9, r11
    r9 = v8654;

    // 0x1424b35fe: sub rax, r11
    rax = v8646;

    // 0x1424b3605: add rax, r9
    rax = v8658;

    // 0x1424b3610: mov r15, qword ptr [rbp - 0x58]
    r15 = v2974;

    // 0x1424b3614: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3636;

    // 0x1424b361b: sub r15, rcx
    r15 = v8697;

    // 0x1424b361e: mov rax, r15
    rax = v8701;

    // 0x1424b3621: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5253;

    // 0x1424b362c: add rcx, rax
    rcx = v8713;

    // 0x1424b362f: sub r15, rax
    r15 = v8701;

    // 0x1424b3632: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4676;

    // 0x1424b3639: sub rsi, rcx
    rsi = v8733;

    // 0x1424b363c: mov r9, qword ptr [rbp - 0x38]
    r9 = v5496;

    // 0x1424b3644: mov r10, qword ptr [rbp - 0x60]
    r10 = v7643;

    // 0x1424b3648: sub r10, rcx
    r10 = v8749;

    // 0x1424b364f: sub r15, rsi
    r15 = v8725;

    // 0x1424b3652: sub r10, rsi
    r10 = v8751;

    // 0x1424b3655: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3039;

    // 0x1424b365c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3054;

    // 0x1424b3663: sub rbx, r11
    rbx = v8777;

    // 0x1424b3670: mov rcx, rdx
    rcx = v8711;

    // 0x1424b3689: add r11, rcx
    r11 = v8803;

    // 0x1424b368c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6643;

    // 0x1424b3693: sub rdx, r11
    rdx = v8815;

    // 0x1424b36a7: add rcx, rdx
    rcx = v8835;

    // 0x1424b36aa: sub rbx, rcx
    rbx = v8781;

    // 0x1424b36ad: mov rcx, rbx
    rcx = v8847;

    // 0x1424b36b0: mov r9, qword ptr [rbp - 0x80]
    r9 = v5586;

    // 0x1424b36b8: mov r8, qword ptr [rbp - 0x90]
    r8 = v2857;

    // 0x1424b36bf: sub r8, r11
    r8 = v8863;

    // 0x1424b36c2: mov r14, r11
    r14 = v8807;

    // 0x1424b36c5: sub r8, rdx
    r8 = v8865;

    // 0x1424b36c8: sub r8, rcx
    r8 = v8875;

    // 0x1424b36cb: mov r13, qword ptr [rbp - 0x30]
    r13 = v7949;

    // 0x1424b36d3: mov r11, r8
    r11 = v8893;

    // 0x1424b36d6: mov r8, r13
    r8 = v8891;

    // 0x1424b36d9: or r8, r9
    r8 = v8857;

    // 0x1424b36e0: add rax, r8
    rax = v8908;

    // 0x1424b36e3: sub r10, r8
    r10 = v8769;

    // 0x1424b36e6: sub r15, r8
    r15 = v8761;

    // 0x1424b36e9: mov r13, qword ptr [rbp - 0x78]
    r13 = v6338;

    // 0x1424b36ed: mov r8, r10
    r8 = v8920;

    // 0x1424b36f4: add rax, r8
    rax = v8940;

    // 0x1424b36f7: mov r10, r8
    r10 = v8940;

    // 0x1424b36fa: mov r8, r15
    r8 = v8928;

    // 0x1424b36fd: sub r8, r10
    r8 = v8954;

    // 0x1424b3700: mov r10, qword ptr [rbp - 0x20]
    r10 = v6494;

    // 0x1424b3708: add r8, rax
    r8 = v8944;

    // 0x1424b3713: mov rax, qword ptr [rbp - 0xa0]
    rax = v3013;

    // 0x1424b371a: sub rax, qword ptr [rbp - 0xa8]
    rax = t160;

    // 0x1424b3721: sub rax, qword ptr [rbp - 0x70]
    rax = t161;

    // 0x1424b3725: mov r8, rax
    r8 = v8999;

    // 0x1424b3732: add rax, r8
    rax = t162;

    // 0x1424b3735: imul rax, qword ptr [rbp - 0x10]
    rax = v9011;

    // 0x1424b373a: mov r8, qword ptr [rbp - 0x50]
    r8 = v7993;

    // 0x1424b374b: add r8, rax
    r8 = t163;

    // 0x1424b3756: mov r8, qword ptr [rbp - 0x68]
    r8 = v7857;

    // 0x1424b375a: sub r8, r14
    r8 = v9054;

    // 0x1424b375d: sub r8, rdx
    r8 = v9056;

    // 0x1424b3760: sub r8, rcx
    r8 = v9064;

    // 0x1424b3763: sub r8, r11
    r8 = v9072;

    // 0x1424b3766: add r11, rcx
    r11 = v8859;

    // 0x1424b3769: add rdx, r14
    rdx = v8873;

    // 0x1424b376c: mov rax, rbx
    rax = v8847;

    // 0x1424b376f: sub rax, r11
    rax = v9104;

    // 0x1424b3772: add rdx, r11
    rdx = v9088;

    // 0x1424b3779: sub rax, r8
    rax = v9106;

    // 0x1424b377c: add rdx, r8
    rdx = v9122;

    // 0x1424b3783: mov rbx, r10
    rbx = v8964;

    // 0x1424b3786: add rdx, rax
    rdx = v9142;

    // 0x1424b3791: mov rax, qword ptr [rbp - 0x160]
    rax = v5088;

    // 0x1424b3798: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6068;

    // 0x1424b37a2: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x1424b37bd: sub rdx, rcx
    rdx = v9171;

    // 0x1424b37c0: mov r10, rdx
    r10 = v9203;

    // 0x1424b37d0: add rcx, rax
    rcx = v9181;

    // 0x1424b37e0: mov r10, qword ptr [rbp - 0x28]
    r10 = v6037;

    // 0x1424b37e8: add rax, rdx
    rax = v9233;

    // 0x1424b3800: add rax, qword ptr [rbp - 0x148]
    rax = t164;

    // 0x1424b3819: add rax, rdi
    rax = v9295;

    // 0x1424b3821: sub rdi, rax
    rdi = v8799;

    // 0x1424b382e: add rcx, rdi
    rcx = v9317;

    // 0x1424b3835: sub rdi, rcx
    rdi = v9309;

    // 0x1424b3842: lea rdx, [rdi + r8]
    rdx = v9339;

    // 0x1424b384b: sub rdi, rdx
    rdi = v9331;

    // 0x1424b3858: add r9, rdi
    r9 = v9355;

    // 0x1424b385f: sub rdi, r9
    rdi = v9347;

    // 0x1424b386c: add r10, rdi
    r10 = v9377;

    // 0x1424b3873: sub rdi, r10
    rdi = v9369;

    // 0x1424b3876: add rdi, r8
    rdi = v9339;

    // 0x1424b387d: add rsi, qword ptr [rbp - 0xe8]
    rsi = v2959;

    // 0x1424b3884: add rsi, rax
    rsi = v9411;

    // 0x1424b3887: add rsi, rcx
    rsi = v9419;

    // 0x1424b388a: add rsi, rdx
    rsi = v9427;

    // 0x1424b388d: add rsi, r9
    rsi = v9435;

    // 0x1424b3890: add rsi, r10
    rsi = v9443;

    // 0x1424b3893: add rsi, rdi
    rsi = v9451;

    // 0x1424b38b1: pop rbp
    rbp = v2057;

    // 0x14044823a: mov rsp, r12
    rsp = v8534;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8549;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8106;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8239;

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
    r9 = v8678;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8970;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9035;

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
    rdx = v9148;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044824a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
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
    *(uint8_t*)0x7fff001fee77 = t172;
    *(uint8_t*)0x7fff001fee76 = t173;
    *(uint8_t*)0x7fff001fee75 = t174;
    *(uint8_t*)0x7fff001fee74 = t175;
    *(uint8_t*)0x7fff001fee73 = t176;
    *(uint8_t*)0x7fff001fee72 = t177;
    *(uint8_t*)0x7fff001fee71 = t178;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t179;
    *(uint8_t*)0x7fff001fee96 = t180;
    *(uint8_t*)0x7fff001fee95 = t181;
    *(uint8_t*)0x7fff001fee94 = t182;
    *(uint8_t*)0x7fff001fee93 = t183;
    *(uint8_t*)0x7fff001fee92 = t184;
    *(uint8_t*)0x7fff001fee91 = t185;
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
    *(uint8_t*)0x7fff001feecf = t186;
    *(uint8_t*)0x7fff001feece = t187;
    *(uint8_t*)0x7fff001feecd = t188;
    *(uint8_t*)0x7fff001feecc = t189;
    *(uint8_t*)0x7fff001feecb = t190;
    *(uint8_t*)0x7fff001feeca = t191;
    *(uint8_t*)0x7fff001feec9 = t192;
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
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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
    *(uint8_t*)0x7fff001fef2f = t200;
    *(uint8_t*)0x7fff001fef2e = t201;
    *(uint8_t*)0x7fff001fef2d = t202;
    *(uint8_t*)0x7fff001fef2c = t203;
    *(uint8_t*)0x7fff001fef2b = t204;
    *(uint8_t*)0x7fff001fef2a = t205;
    *(uint8_t*)0x7fff001fef29 = t206;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t207;
    *(uint8_t*)0x7fff001fef3e = t208;
    *(uint8_t*)0x7fff001fef3d = t209;
    *(uint8_t*)0x7fff001fef3c = t210;
    *(uint8_t*)0x7fff001fef3b = t211;
    *(uint8_t*)0x7fff001fef3a = t212;
    *(uint8_t*)0x7fff001fef39 = t213;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t214;
    *(uint8_t*)0x7fff001fef46 = t215;
    *(uint8_t*)0x7fff001fef45 = t216;
    *(uint8_t*)0x7fff001fef44 = t217;
    *(uint8_t*)0x7fff001fef43 = t218;
    *(uint8_t*)0x7fff001fef42 = t219;
    *(uint8_t*)0x7fff001fef41 = t220;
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
    *(uint8_t*)0x7fff001fef67 = t221;
    *(uint8_t*)0x7fff001fef66 = t222;
    *(uint8_t*)0x7fff001fef65 = t223;
    *(uint8_t*)0x7fff001fef64 = t224;
    *(uint8_t*)0x7fff001fef63 = t225;
    *(uint8_t*)0x7fff001fef62 = t226;
    *(uint8_t*)0x7fff001fef61 = t227;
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
    *(uint8_t*)0x7fff001fef97 = t228;
    *(uint8_t*)0x7fff001fef96 = t229;
    *(uint8_t*)0x7fff001fef95 = t230;
    *(uint8_t*)0x7fff001fef94 = t231;
    *(uint8_t*)0x7fff001fef93 = t232;
    *(uint8_t*)0x7fff001fef92 = t233;
    *(uint8_t*)0x7fff001fef91 = t234;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t235;
    *(uint8_t*)0x7fff001fef9e = t236;
    *(uint8_t*)0x7fff001fef9d = t237;
    *(uint8_t*)0x7fff001fef9c = t238;
    *(uint8_t*)0x7fff001fef9b = t239;
    *(uint8_t*)0x7fff001fef9a = t240;
    *(uint8_t*)0x7fff001fef99 = t241;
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
    *(uint8_t*)0x7fff001fefb7 = t242;
    *(uint8_t*)0x7fff001fefb6 = t243;
    *(uint8_t*)0x7fff001fefb5 = t244;
    *(uint8_t*)0x7fff001fefb4 = t245;
    *(uint8_t*)0x7fff001fefb3 = t246;
    *(uint8_t*)0x7fff001fefb2 = t247;
    *(uint8_t*)0x7fff001fefb1 = t248;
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

    // 0x1404656a8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402183c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402183d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424b242e: push rbp
    *(uint8_t*)0x7fff001fee37 = t221;
    *(uint8_t*)0x7fff001fee36 = t222;
    *(uint8_t*)0x7fff001fee35 = t223;
    *(uint8_t*)0x7fff001fee34 = t224;
    *(uint8_t*)0x7fff001fee33 = t225;
    *(uint8_t*)0x7fff001fee32 = t226;
    *(uint8_t*)0x7fff001fee31 = t227;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424b243d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa0;
    *(uint8_t*)0x7fff001fed46 = 0xd4;
    *(uint8_t*)0x7fff001fed45 = 0xbd;
    *(uint8_t*)0x7fff001fed44 = 0x7;
    *(uint8_t*)0x7fff001fed43 = 0x95;
    *(uint8_t*)0x7fff001fed42 = 0x78;
    *(uint8_t*)0x7fff001fed41 = 0x85;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1424b2449: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t249;
    *(uint8_t*)0x7fff001fede6 = t250;
    *(uint8_t*)0x7fff001fede5 = t251;
    *(uint8_t*)0x7fff001fede4 = t252;
    *(uint8_t*)0x7fff001fede3 = t253;
    *(uint8_t*)0x7fff001fede2 = t254;
    *(uint8_t*)0x7fff001fede1 = t255;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1424b2452: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t256;
    *(uint8_t*)0x7fff001fedce = t257;
    *(uint8_t*)0x7fff001fedcd = t258;
    *(uint8_t*)0x7fff001fedcc = t259;
    *(uint8_t*)0x7fff001fedcb = t260;
    *(uint8_t*)0x7fff001fedca = t261;
    *(uint8_t*)0x7fff001fedc9 = t262;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1424b245b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v2831;

    // 0x1424b2467: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t263;
    *(uint8_t*)0x7fff001fedee = t264;
    *(uint8_t*)0x7fff001feded = t265;
    *(uint8_t*)0x7fff001fedec = t266;
    *(uint8_t*)0x7fff001fedeb = t267;
    *(uint8_t*)0x7fff001fedea = t268;
    *(uint8_t*)0x7fff001fede9 = t269;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x1424b2494: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfa479370f1f90416;

    // 0x1424b24aa: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t270;
    *(uint8_t*)0x7fff001feda6 = t271;
    *(uint8_t*)0x7fff001feda5 = t272;
    *(uint8_t*)0x7fff001feda4 = t273;
    *(uint8_t*)0x7fff001feda3 = t274;
    *(uint8_t*)0x7fff001feda2 = t275;
    *(uint8_t*)0x7fff001feda1 = t276;
    *(uint64_t*)0x7fff001feda0 = v2857;

    // 0x1424b24d2: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2938;

    // 0x1424b24ee: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t277;
    *(uint8_t*)0x7fff001fed86 = t278;
    *(uint8_t*)0x7fff001fed85 = t279;
    *(uint8_t*)0x7fff001fed84 = t280;
    *(uint8_t*)0x7fff001fed83 = t281;
    *(uint8_t*)0x7fff001fed82 = t282;
    *(uint8_t*)0x7fff001fed81 = t283;
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x1424b24fd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x1424b2509: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t284;
    *(uint8_t*)0x7fff001fedfe = t285;
    *(uint8_t*)0x7fff001fedfd = t286;
    *(uint8_t*)0x7fff001fedfc = t287;
    *(uint8_t*)0x7fff001fedfb = t288;
    *(uint8_t*)0x7fff001fedfa = t289;
    *(uint8_t*)0x7fff001fedf9 = t290;
    *(uint64_t*)0x7fff001fedf8 = v2987;

    // 0x1424b2515: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t291;
    *(uint8_t*)0x7fff001fedd6 = t292;
    *(uint8_t*)0x7fff001fedd5 = t293;
    *(uint8_t*)0x7fff001fedd4 = t294;
    *(uint8_t*)0x7fff001fedd3 = t295;
    *(uint8_t*)0x7fff001fedd2 = t296;
    *(uint8_t*)0x7fff001fedd1 = t297;
    *(uint64_t*)0x7fff001fedd0 = v3000;

    // 0x1424b2521: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t298;
    *(uint8_t*)0x7fff001fed96 = t299;
    *(uint8_t*)0x7fff001fed95 = t300;
    *(uint8_t*)0x7fff001fed94 = t301;
    *(uint8_t*)0x7fff001fed93 = t302;
    *(uint8_t*)0x7fff001fed92 = t303;
    *(uint8_t*)0x7fff001fed91 = t304;
    *(uint64_t*)0x7fff001fed90 = v3013;

    // 0x1424b2530: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t305;
    *(uint8_t*)0x7fff001fedc6 = t306;
    *(uint8_t*)0x7fff001fedc5 = t307;
    *(uint8_t*)0x7fff001fedc4 = t308;
    *(uint8_t*)0x7fff001fedc3 = t309;
    *(uint8_t*)0x7fff001fedc2 = t310;
    *(uint8_t*)0x7fff001fedc1 = t311;
    *(uint64_t*)0x7fff001fedc0 = v3026;

    // 0x1424b253c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t312;
    *(uint8_t*)0x7fff001fecb6 = t313;
    *(uint8_t*)0x7fff001fecb5 = t314;
    *(uint8_t*)0x7fff001fecb4 = t315;
    *(uint8_t*)0x7fff001fecb3 = t316;
    *(uint8_t*)0x7fff001fecb2 = t317;
    *(uint8_t*)0x7fff001fecb1 = t318;
    *(uint64_t*)0x7fff001fecb0 = v3039;

    // 0x1424b254a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3054;

    // 0x1424b2577: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2889;

    // 0x1424b2582: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2959;

    // 0x1424b2602: cmp r9, r14
    *(bytes<0>*)<sym> = 0x9543d175f8aef521;

    // 0x1424b2605: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1424b2615: cmp r9, r14
    *(bytes<0>*)<sym> = 0x9543d175f8aef522;

    // 0x1424b261e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3275;

    // 0x1424b262e: cmp r9, r14
    *(bytes<0>*)<sym> = 0xb7baa25b51b41a0e;

    // 0x1424b2634: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3307;

    // 0x1424b2642: cmp r9, r14
    *(bytes<0>*)<sym> = 0xb7baa25b51b41a0d;

    // 0x1424b2657: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2957;

    // 0x1424b266e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3205;

    // 0x1424b26b6: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1424b26f0: cmp r9, r13
    *(bytes<0>*)<sym> = 0xfffffffb91c0a1c8;

    // 0x1424b2710: cmp r12, r13
    *(bytes<0>*)<sym> = 0xfffffffa4da99cb8;

    // 0x1424b2718: cmp r12, r15
    *(bytes<0>*)<sym> = v3523;

    // 0x1424b272f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3636;

    // 0x1424b27dd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3847;

    // 0x1424b2811: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3903;

    // 0x1424b282c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xfffffffd8a4930e9;

    // 0x1424b2835: cmp r12, r15
    *(bytes<0>*)<sym> = v3918;

    // 0x1424b2848: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7fff001fecaf = t319;
    *(uint8_t*)0x7fff001fecae = t320;
    *(uint8_t*)0x7fff001fecad = t321;
    *(uint8_t*)0x7fff001fecac = t322;
    *(uint8_t*)0x7fff001fecab = t323;
    *(uint8_t*)0x7fff001fecaa = t324;
    *(uint8_t*)0x7fff001feca9 = t325;
    *(uint64_t*)0x7fff001feca8 = v3989;

    // 0x1424b28d0: cmp rax, r10
    *(bytes<0>*)<sym> = v4135;

    // 0x1424b28d9: cmp r10, rdx
    *(bytes<0>*)<sym> = v4171;

    // 0x1424b28ef: mov dword ptr [rax + rcx], r11d
    *(uint8_t*)0x7fff001fecab = 0xe5;
    *(uint8_t*)0x7fff001fecaa = 0xe2;
    *(uint8_t*)0x7fff001feca9 = 0x2c;
    *(uint32_t*)0x7fff001feca8 = 0xe5e22c78;

    // 0x1424b299b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b29a1: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x4d8064;

    // 0x1424b29da: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b29f1: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xb324b;

    // 0x1424b29f8: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4623;

    // 0x1424b2a1e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x84;
    *(uint8_t*)0x7fff001fecde = 0x3e;
    *(uint8_t*)0x7fff001fecdd = 0x5;
    *(uint8_t*)0x7fff001fecdc = 0x99;
    *(uint8_t*)0x7fff001fecdb = 0x25;
    *(uint8_t*)0x7fff001fecda = 0xcd;
    *(uint8_t*)0x7fff001fecd9 = 0x80;
    *(uint64_t*)0x7fff001fecd8 = v4676;

    // 0x1424b2a25: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4253;

    // 0x1424b2a32: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4707;

    // 0x1424b2a8e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4829;

    // 0x1424b2b72: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x71;
    *(uint8_t*)0x7fff001fecd6 = 0x91;
    *(uint8_t*)0x7fff001fecd5 = 0xba;
    *(uint8_t*)0x7fff001fecd4 = 0xee;
    *(uint8_t*)0x7fff001fecd3 = 0x32;
    *(uint8_t*)0x7fff001fecd2 = 0xfe;
    *(uint8_t*)0x7fff001fecd1 = 0x11;
    *(uint64_t*)0x7fff001fecd0 = v5088;

    // 0x1424b2bca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x818242fb6546f534;

    // 0x1424b2bff: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5253;

    // 0x1424b2ccd: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5496;

    // 0x1424b2d16: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5586;

    // 0x1424b2d24: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t326;
    *(uint8_t*)0x7fff001fecee = t327;
    *(uint8_t*)0x7fff001feced = t328;
    *(uint8_t*)0x7fff001fecec = t329;
    *(uint8_t*)0x7fff001feceb = t330;
    *(uint8_t*)0x7fff001fecea = t331;
    *(uint8_t*)0x7fff001fece9 = t332;
    *(uint64_t*)0x7fff001fece8 = v5615;

    // 0x1424b2e0c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5883;

    // 0x1424b2e57: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x159643269fcc0003;

    // 0x1424b2e8f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6037;

    // 0x1424b2e9d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x72;
    *(uint8_t*)0x7fff001fecfe = 0x42;
    *(uint8_t*)0x7fff001fecfd = 0x19;
    *(uint8_t*)0x7fff001fecfc = 0x18;
    *(uint8_t*)0x7fff001fecfb = 0xd5;
    *(uint8_t*)0x7fff001fecfa = 0xfe;
    *(uint8_t*)0x7fff001fecf9 = 0x3c;
    *(uint64_t*)0x7fff001fecf8 = v6068;

    // 0x1424b2f8c: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6338;

    // 0x1424b2fda: cmp r14, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x1424b300d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6494;

    // 0x1424b3052: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x93;
    *(uint8_t*)0x7fff001fed5e = 0xc4;
    *(uint8_t*)0x7fff001fed5d = 0x15;
    *(uint8_t*)0x7fff001fed5c = 0xec;
    *(uint8_t*)0x7fff001fed5b = 0x1d;
    *(uint8_t*)0x7fff001fed5a = 0xd0;
    *(uint8_t*)0x7fff001fed59 = 0x8b;
    *(uint64_t*)0x7fff001fed58 = v6602;

    // 0x1424b3080: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x7f;
    *(uint8_t*)0x7fff001fed0e = 0x51;
    *(uint8_t*)0x7fff001fed0d = 0x3f;
    *(uint8_t*)0x7fff001fed0c = 0x72;
    *(uint8_t*)0x7fff001fed0b = 0x52;
    *(uint8_t*)0x7fff001fed0a = 0x9f;
    *(uint8_t*)0x7fff001fed09 = 0x4c;
    *(uint64_t*)0x7fff001fed08 = v6643;

    // 0x1424b30ab: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6709;

    // 0x1424b30e3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6767;

    // 0x1424b30ea: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6786;

    // 0x1424b3128: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6863;

    // 0x1424b3164: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6937;

    // 0x1424b316f: lea ecx, [rbx + r9]
    *(bytes<0>*)<sym> = t334;

    // 0x1424b3180: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v6977;

    // 0x1424b318b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t342;
    *(uint8_t*)0x7fff001fede6 = t343;
    *(uint8_t*)0x7fff001fede5 = t344;
    *(uint8_t*)0x7fff001fede4 = t345;
    *(uint8_t*)0x7fff001fede3 = t346;
    *(uint8_t*)0x7fff001fede2 = t347;
    *(uint8_t*)0x7fff001fede1 = t348;
    *(uint64_t*)0x7fff001fede0 = v6998;

    // 0x1424b3194: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7017;

    // 0x1424b31a3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1424b31ac: mov eax, r9d
    *(bytes<0>*)<sym> = t334;

    // 0x1424b31af: and eax, r13d
    *(bytes<0>*)<sym> = t349;

    // 0x1424b31b2: and ecx, r13d
    *(bytes<0>*)<sym> = t350;

    // 0x1424b31b5: and ebx, r13d
    *(bytes<0>*)<sym> = t350;

    // 0x1424b31bb: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v7075;

    // 0x1424b31c9: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t358;
    *(uint8_t*)0x7fff001fed66 = t359;
    *(uint8_t*)0x7fff001fed65 = t360;
    *(uint8_t*)0x7fff001fed64 = t361;
    *(uint8_t*)0x7fff001fed63 = t362;
    *(uint8_t*)0x7fff001fed62 = t363;
    *(uint8_t*)0x7fff001fed61 = t364;
    *(uint64_t*)0x7fff001fed60 = v7097;

    // 0x1424b31d5: and ebx, esi
    *(bytes<0>*)<sym> = t365;

    // 0x1424b31d7: mov dword ptr [rbp - 0xb4], ebx
    *(uint8_t*)0x7fff001fed7f = t366;
    *(uint8_t*)0x7fff001fed7e = t367;
    *(uint8_t*)0x7fff001fed7d = t368;
    *(uint8_t*)0x7fff001fed7c = t369;
    *(uint32_t*)0x7fff001fed7c = v7117;

    // 0x1424b31df: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b31e4: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7147;

    // 0x1424b31ed: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b3219: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7211;

    // 0x1424b322a: cmp qword ptr [rbp - 0xf8], r11
    *(bytes<0>*)<sym> = v6863;

    // 0x1424b3240: cmp rsi, r11
    *(bytes<0>*)<sym> = v7207;

    // 0x1424b326e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7364;

    // 0x1424b327a: mov dword ptr [rbp - 0xb8], r13d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1424b3292: lea r10d, [r12 + rax]
    *(bytes<0>*)<sym> = t370;

    // 0x1424b32a7: and r11d, eax
    *(bytes<0>*)<sym> = t371;

    // 0x1424b32b8: and r10d, eax
    *(bytes<0>*)<sym> = t371;

    // 0x1424b32bb: cmp dword ptr [rbp - 0xb4], r10d
    *(bytes<0>*)<sym> = t372;

    // 0x1424b32c9: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b32da: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b32e0: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b3309: movzx eax, cl
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x1424b3326: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v7643;

    // 0x1424b333c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7665;

    // 0x1424b337f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7752;

    // 0x1424b3424: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7949;

    // 0x1424b3439: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x9d;
    *(uint8_t*)0x7fff001fedc6 = 0x72;
    *(uint8_t*)0x7fff001fedc5 = 0xa1;
    *(uint8_t*)0x7fff001fedc4 = 0xe1;
    *(uint8_t*)0x7fff001fedc3 = 0x38;
    *(uint8_t*)0x7fff001fedc2 = 0x8a;
    *(uint8_t*)0x7fff001fedc1 = 0xf;
    *(uint64_t*)0x7fff001fedc0 = v7973;

    // 0x1424b3448: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x9d;
    *(uint8_t*)0x7fff001fede6 = 0x73;
    *(uint8_t*)0x7fff001fede5 = 0x21;
    *(uint8_t*)0x7fff001fede4 = 0xe0;
    *(uint8_t*)0x7fff001fede3 = 0x38;
    *(uint8_t*)0x7fff001fede2 = 0xa9;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v7993;

    // 0x1424b3494: or ecx, eax
    *(bytes<0>*)<sym> = t382;

    // 0x1424b3496: add eax, esi
    *(bytes<0>*)<sym> = t383;

    // 0x1424b3498: neg ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1424b349a: lea r11d, [rsi + rcx]
    *(bytes<0>*)<sym> = t385;

    // 0x1424b349e: add r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t386;

    // 0x1424b34aa: and eax, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x1424b34ac: and r11d, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x1424b34bf: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t389;
    *(uint8_t*)0x7fff001fedce = t390;
    *(uint8_t*)0x7fff001fedcd = t391;
    *(uint8_t*)0x7fff001fedcc = t392;
    *(uint8_t*)0x7fff001fedcb = t393;
    *(uint8_t*)0x7fff001fedca = t394;
    *(uint8_t*)0x7fff001fedc9 = t395;
    *(uint64_t*)0x7fff001fedc8 = v7857;

    // 0x1424b34cf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8217;

    // 0x1424b34f4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t396;
    *(uint8_t*)0x7fff001fed86 = t397;
    *(uint8_t*)0x7fff001fed85 = t398;
    *(uint8_t*)0x7fff001fed84 = t399;
    *(uint8_t*)0x7fff001fed83 = t400;
    *(uint8_t*)0x7fff001fed82 = t401;
    *(uint8_t*)0x7fff001fed81 = t402;
    *(uint64_t*)0x7fff001fed80 = v8267;

    // 0x1424b3509: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8292;

    // 0x1424b3528: cmp dword ptr [rbp - 0xc8], eax
    *(bytes<0>*)<sym> = t403;

    // 0x1424b3534: cmp r11d, eax
    *(bytes<0>*)<sym> = t404;

    // 0x1424b353b: mov eax, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x1424b353d: sub eax, r15d
    *(bytes<0>*)<sym> = t406;

    // 0x1424b3551: and edx, 0xf
    *(bytes<0>*)<sym> = t407;

    // 0x1424b3580: add ecx, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x1424b3583: cmp eax, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x1424b358b: sub r14d, r12d
    *(bytes<0>*)<sym> = t410;

    // 0x1424b358e: cmp r14d, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x1424b359b: cmp ecx, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x1424b35ac: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x93;
    *(uint8_t*)0x7fff001fee46 = 0xc4;
    *(uint8_t*)0x7fff001fee45 = 0x15;
    *(uint8_t*)0x7fff001fee44 = 0xec;
    *(uint8_t*)0x7fff001fee43 = 0x1d;
    *(uint8_t*)0x7fff001fee42 = 0xd0;
    *(uint8_t*)0x7fff001fee41 = 0x8b;
    *(uint64_t*)0x7fff001fee40 = v8536;

    // 0x1424b35b4: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8549;

    // 0x1424b35b9: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v8106;

    // 0x1424b35be: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t420;
    *(uint8_t*)0x7fff001fee8e = t421;
    *(uint8_t*)0x7fff001fee8d = t422;
    *(uint8_t*)0x7fff001fee8c = t423;
    *(uint8_t*)0x7fff001fee8b = t424;
    *(uint8_t*)0x7fff001fee8a = t425;
    *(uint8_t*)0x7fff001fee89 = t426;
    *(uint64_t*)0x7fff001fee88 = v8239;

    // 0x1424b35d7: movzx eax, r15b
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x1424b3608: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8678;

    // 0x1424b370b: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8970;

    // 0x1424b374e: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
    *(uint64_t*)0x7fff001fef60 = v9035;

    // 0x1424b3789: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9148;

    // 0x1424b37eb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xea;
    *(uint8_t*)0x7fff001fefde = 0xb3;
    *(uint8_t*)0x7fff001fefdd = 0x40;
    *(uint8_t*)0x7fff001fefdc = 0x24;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0x79;
    *(uint64_t*)0x7fff001fefd8 = v9247;

    // 0x1424b3807: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t436;
    *(uint8_t*)0x7fff001fefe6 = t437;
    *(uint8_t*)0x7fff001fefe5 = t438;
    *(uint8_t*)0x7fff001fefe4 = t439;
    *(uint8_t*)0x7fff001fefe3 = t440;
    *(uint8_t*)0x7fff001fefe2 = t441;
    *(uint8_t*)0x7fff001fefe1 = t442;
    *(uint64_t*)0x7fff001fefe0 = v9276;

    // 0x14044823d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x140448242;

    // 0x14044824a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x14044824e;

    // 0x14bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
