# Devirtualized pseudocode — chain driver_140446e21

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140446e21` |
| seed | `0x8ae215851acdf719` |
| insns_emulated | `4000` |
| expected_insns | `1110` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1618` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1049 |
| raw mem_writes | 6853 |
| stmts after lifting | 7902 |
| constant-only writes before fold | 7004 |
| constant-only writes after fold  | 7004 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6368 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x161a
```

## CSE common sub-expressions

```
    t1 = (v3011 * v3009)
    t2 = zext<?>(v3159)
    t3 = (v3303 - v3157)
    t4 = (v3405 - v3155)
    t5 = concat(extract<63:8>(v3160), 0x0)
    t6 = (v3077 - v3155)
    t7 = (v4475 ^ v4471)
    t8 = (v4477 * v4471)
    t9 = (v4488 >> 0x3c)
   t10 = (v4497 >> 0x20)
   t11 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t12 = (v4506 ^ v4484)
   t13 = (v4532 * v4471)
   t14 = (v4547 ^ v4545)
   t15 = (v4549 * v4545)
   t16 = (v4560 >> 0x3c)
   t17 = (v4569 >> 0x20)
   t18 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
   t19 = (v4578 ^ v4556)
   t20 = (v4594 ^ v4592)
   t21 = (v4596 * v4592)
   t22 = (v4607 >> 0x3c)
   t23 = (v4616 >> 0x20)
   t24 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t25 = (v4585 * v4545)
   t26 = (v4625 ^ v4603)
   t27 = (v4636 * v4592)
   t28 = (v4643 ^ v4632)
   t29 = (v4656 ^ v4654)
   t30 = (v4658 * v4654)
   t31 = (v4669 >> 0x3c)
   t32 = (v4678 >> 0x20)
   t33 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t34 = (v4694 ^ v4647)
   t35 = (v4687 ^ v4665)
   t36 = (v4703 * v4654)
   t37 = (v4710 ^ v4632)
   t38 = (v4721 ^ v4714)
   t39 = (v4543 ^ v4632)
   t40 = (v4748 + v4730)
   t41 = (v4723 | v4696)
   t42 = concat(0x0, ((v4770 == 1) ? 0x1 : 0x0))
   t43 = (v4776 ^ v4774)
   t44 = (v4778 * v4774)
   t45 = (v4789 >> 0x3c)
   t46 = (v4798 >> 0x20)
   t47 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t48 = (v4807 ^ v4785)
   t49 = (v4814 * v4774)
   t50 = (v4821 ^ v4632)
   t51 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4846)
   t53 = (v4750 * v4854)
   t54 = (v5154 - v5128)
   t55 = (v5164 + v5128)
   t56 = (v5285 - v5277)
   t57 = (v5295 + v5287)
   t58 = (v5515 - v5309)
   t59 = (v5742 - v5309)
   t60 = (v5760 + v5752)
   t61 = (v5980 - v5972)
   t62 = (v6157 - v5309)
   t63 = (v6196 + v6188)
   t64 = (v5972 + v3051)
   t65 = (v6214 + v6239)
   t66 = (v6294 - v6287)
   t67 = (v6306 + v6287)
   t68 = (v6341 - v6318)
   t69 = -(v6318)
   t70 = (v6365 - v6318)
   t71 = (v6785 - v6715)
   t72 = (v6803 - v6795)
   t73 = (v6795 + v6715)
   t74 = zext<?>(v6943)
   t75 = zext<?>(v6950)
   t76 = (v7013 - v7011)
   t77 = (v7040 - v7011)
   t78 = (v7042 - v7036)
   t79 = (v7058 + v7050)
   t80 = (v7036 + v7011)
   t81 = (v6745 - v7173)
   t82 = (v7189 ^ v7187)
   t83 = (v7191 * v7187)
   t84 = (v7202 >> 0x3c)
   t85 = (v7211 >> 0x20)
   t86 = (v7213 >> (zext<64>(extract<7:0>(v7204)) & 0x3f))
   t87 = (v7220 ^ v7198)
   t88 = (v7235 * v7187)
   t89 = (v7248 ^ v7246)
   t90 = (v7250 * v7246)
   t91 = (v7261 >> 0x3c)
   t92 = (v7270 >> 0x20)
   t93 = (v7272 >> (zext<64>(extract<7:0>(v7263)) & 0x3f))
   t94 = (v7279 ^ v7257)
   t95 = (v7286 * v7246)
   t96 = (v7242 ^ v7293)
   t97 = (v7304 ^ v7297)
   t98 = (v7315 ^ v7313)
   t99 = (v7317 * v7313)
  t100 = (v7328 >> 0x3c)
  t101 = (v7337 >> 0x20)
  t102 = (v7339 >> (zext<64>(extract<7:0>(v7330)) & 0x3f))
  t103 = (v7346 ^ v7324)
  t104 = (v7353 * v7313)
  t105 = (v7360 ^ v7293)
  t106 = (v7371 ^ v7364)
  t107 = (v6951 ^ v7380)
  t108 = (v7382 * v7380)
  t109 = (v7393 >> 0x3c)
  t110 = (v7402 >> 0x20)
  t111 = (v7404 >> (zext<64>(extract<7:0>(v7395)) & 0x3f))
  t112 = (v7373 | v7306)
  t113 = (v7411 ^ v7389)
  t114 = (v7425 * v7380)
  t115 = (v7432 ^ v7293)
  t116 = (v7443 ^ v7436)
  t117 = -(v7452)
  t118 = (v7445 | v7418)
  t119 = concat(0x0, ((v7515 == 0) ? 0x1 : 0x0))
  t120 = (v7521 ^ v7519)
  t121 = (v7523 * v7519)
  t122 = (v7534 >> 0x3c)
  t123 = (v7543 >> 0x20)
  t124 = (v7545 >> (zext<64>(extract<7:0>(v7536)) & 0x3f))
  t125 = (v7552 ^ v7530)
  t126 = (v7559 * v7519)
  t127 = (v7572 ^ v7570)
  t128 = (v7574 * v7570)
  t129 = (v7585 >> 0x3c)
  t130 = (v7594 >> 0x20)
  t131 = (v7596 >> (zext<64>(extract<7:0>(v7587)) & 0x3f))
  t132 = (v7603 ^ v7581)
  t133 = (v7610 * v7570)
  t134 = (v7566 ^ v7617)
  t135 = (v7630 ^ v7628)
  t136 = (v7632 * v7628)
  t137 = (v7643 >> 0x3c)
  t138 = (v7652 >> 0x20)
  t139 = (v7654 >> (zext<64>(extract<7:0>(v7645)) & 0x3f))
  t140 = (v7668 ^ v7621)
  t141 = (v7661 ^ v7639)
  t142 = (v7677 * v7628)
  t143 = (v7684 ^ v7617)
  t144 = (v7695 ^ v7688)
  t145 = (v7697 | v7670)
  t146 = concat(0x0, ((v7716 == 1) ? 0x1 : 0x0))
  t147 = (v6944 ^ v7720)
  t148 = (v7722 * v7720)
  t149 = (v7733 >> 0x3c)
  t150 = (v7742 >> 0x20)
  t151 = (v7744 >> (zext<64>(extract<7:0>(v7735)) & 0x3f))
  t152 = (v7751 ^ v7729)
  t153 = (v7758 * v7720)
  t154 = (v7765 ^ v7617)
  t155 = concat(0x0, ((v7791 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7897)
  t157 = zext<?>(v7905)
  t158 = zext<?>(v7913)
  t159 = zext<?>(v7918)
  t160 = (v7927 * v7919)
  t161 = (v7934 + v7482)
  t162 = (v7991 - v7993)
  t163 = (v8009 - v7993)
  t164 = (v7993 + v8003)
  t165 = (v8016 - v8003)
  t166 = (v8040 + v8032)
  t167 = (v8075 - v8073)
  t168 = (v8085 + v8077)
  t169 = (v8107 - v8099)
  t170 = (v8123 - v8099)
  t171 = (v8143 + v8141)
  t172 = (v8099 + v3051)
  t173 = (v8173 + v8165)
  t174 = (v8204 * v8212)
  t175 = (v8218 * v8212)
  t176 = (v8224 + v8220)
  t177 = (v8220 - v8234)
  t178 = (v8255 + v8247)
  t179 = (v8277 + v8269)
  t180 = (v8299 + v8291)
  t181 = (v8313 + v3103)
  t182 = (v8315 + v8234)
  t183 = (v8355 + v8347)
  t184 = (v8357 + v7795)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v3013)
  t270 = extract<55:48>(v3013)
  t271 = extract<47:40>(v3013)
  t272 = extract<39:32>(v3013)
  t273 = extract<31:24>(v3013)
  t274 = extract<23:16>(v3013)
  t275 = extract<15:8>(v3013)
  t276 = extract<63:56>(v3064)
  t277 = extract<55:48>(v3064)
  t278 = extract<47:40>(v3064)
  t279 = extract<39:32>(v3064)
  t280 = extract<31:24>(v3064)
  t281 = extract<23:16>(v3064)
  t282 = extract<15:8>(v3064)
  t283 = extract<63:56>(v3090)
  t284 = extract<55:48>(v3090)
  t285 = extract<47:40>(v3090)
  t286 = extract<39:32>(v3090)
  t287 = extract<31:24>(v3090)
  t288 = extract<23:16>(v3090)
  t289 = extract<15:8>(v3090)
  t290 = extract<63:56>(v3116)
  t291 = extract<55:48>(v3116)
  t292 = extract<47:40>(v3116)
  t293 = extract<39:32>(v3116)
  t294 = extract<31:24>(v3116)
  t295 = extract<23:16>(v3116)
  t296 = extract<15:8>(v3116)
  t297 = extract<63:56>(v3142)
  t298 = extract<55:48>(v3142)
  t299 = extract<47:40>(v3142)
  t300 = extract<39:32>(v3142)
  t301 = extract<31:24>(v3142)
  t302 = extract<23:16>(v3142)
  t303 = extract<15:8>(v3142)
  t304 = extract<31:0>(v2403)
  t305 = extract<7:0>(v2403)
  t306 = extract<63:56>(v3169)
  t307 = extract<55:48>(v3169)
  t308 = extract<47:40>(v3169)
  t309 = extract<39:32>(v3169)
  t310 = extract<31:24>(v3169)
  t311 = extract<23:16>(v3169)
  t312 = extract<15:8>(v3169)
  t313 = extract<63:56>(v3182)
  t314 = extract<55:48>(v3182)
  t315 = extract<47:40>(v3182)
  t316 = extract<39:32>(v3182)
  t317 = extract<31:24>(v3182)
  t318 = extract<23:16>(v3182)
  t319 = extract<15:8>(v3182)
  t320 = extract<63:56>(v3157)
  t321 = extract<55:48>(v3157)
  t322 = extract<47:40>(v3157)
  t323 = extract<39:32>(v3157)
  t324 = extract<31:24>(v3157)
  t325 = extract<23:16>(v3157)
  t326 = extract<15:8>(v3157)
  t327 = extract<63:56>(v3328)
  t328 = extract<55:48>(v3328)
  t329 = extract<47:40>(v3328)
  t330 = extract<39:32>(v3328)
  t331 = extract<31:24>(v3328)
  t332 = extract<23:16>(v3328)
  t333 = extract<15:8>(v3328)
  t334 = extract<63:56>(v3478)
  t335 = extract<55:48>(v3478)
  t336 = extract<47:40>(v3478)
  t337 = extract<39:32>(v3478)
  t338 = extract<31:24>(v3478)
  t339 = extract<23:16>(v3478)
  t340 = extract<15:8>(v3478)
  t341 = extract<63:56>(v3155)
  t342 = extract<55:48>(v3155)
  t343 = extract<47:40>(v3155)
  t344 = extract<39:32>(v3155)
  t345 = extract<31:24>(v3155)
  t346 = extract<23:16>(v3155)
  t347 = extract<15:8>(v3155)
  t348 = extract<63:56>(v4730)
  t349 = extract<55:48>(v4730)
  t350 = extract<47:40>(v4730)
  t351 = extract<39:32>(v4730)
  t352 = extract<31:24>(v4730)
  t353 = extract<23:16>(v4730)
  t354 = extract<15:8>(v4730)
  t355 = (v4825 - v4832)
  t356 = (extract<31:0>(v4844) & extract<31:0>(v4772))
  t357 = extract<63:56>(v4847)
  t358 = extract<55:48>(v4847)
  t359 = extract<47:40>(v4847)
  t360 = extract<39:32>(v4847)
  t361 = extract<31:24>(v4846)
  t362 = extract<23:16>(v4846)
  t363 = extract<15:8>(v4846)
  t364 = extract<63:56>(v6249)
  t365 = extract<55:48>(v6249)
  t366 = extract<47:40>(v6249)
  t367 = extract<39:32>(v6249)
  t368 = extract<31:24>(v6249)
  t369 = extract<23:16>(v6249)
  t370 = extract<15:8>(v6249)
  t371 = extract<63:56>(v6456)
  t372 = extract<55:48>(v6456)
  t373 = extract<47:40>(v6456)
  t374 = extract<39:32>(v6456)
  t375 = extract<31:24>(v6456)
  t376 = extract<23:16>(v6456)
  t377 = extract<15:8>(v6456)
  t378 = zext<?>(v3346)
  t379 = extract<63:56>(v7080)
  t380 = extract<55:48>(v7080)
  t381 = extract<47:40>(v7080)
  t382 = extract<39:32>(v7080)
  t383 = extract<31:24>(v7080)
  t384 = extract<23:16>(v7080)
  t385 = extract<15:8>(v7080)
  t386 = extract<31:24>((v3159 - extract<31:0>(v7452)))
  t387 = extract<23:16>((v3159 - extract<31:0>(v7452)))
  t388 = extract<15:8>((v3159 - extract<31:0>(v7452)))
  t389 = extract<7:0>((v3159 - extract<31:0>(v7452)))
  t390 = (v3159 - extract<31:0>(v7452))
  t391 = (v7769 - v7776)
  t392 = extract<63:56>(v7795)
  t393 = extract<55:48>(v7795)
  t394 = extract<47:40>(v7795)
  t395 = extract<39:32>(v7795)
  t396 = extract<31:24>(v7795)
  t397 = extract<23:16>(v7795)
  t398 = extract<15:8>(v7795)
  t399 = extract<63:56>(v7808)
  t400 = extract<55:48>(v7808)
  t401 = extract<47:40>(v7808)
  t402 = extract<39:32>(v7808)
  t403 = extract<31:24>(v7808)
  t404 = extract<23:16>(v7808)
  t405 = extract<15:8>(v7808)
  t406 = extract<63:56>(v6831)
  t407 = extract<55:48>(v6831)
  t408 = extract<47:40>(v6831)
  t409 = extract<39:32>(v6831)
  t410 = extract<31:24>(v6831)
  t411 = extract<23:16>(v6831)
  t412 = extract<15:8>(v6831)
  t413 = extract<63:56>(v7858)
  t414 = extract<55:48>(v7858)
  t415 = extract<47:40>(v7858)
  t416 = extract<39:32>(v7858)
  t417 = extract<31:24>(v7858)
  t418 = extract<23:16>(v7858)
  t419 = extract<15:8>(v7858)
  t420 = extract<63:56>(v7227)
  t421 = extract<55:48>(v7227)
  t422 = extract<47:40>(v7227)
  t423 = extract<39:32>(v7227)
  t424 = extract<31:24>(v7227)
  t425 = extract<23:16>(v7227)
  t426 = extract<15:8>(v7227)
  t427 = (extract<31:0>(v7895) & extract<31:0>(v7718))
  t428 = (v7897 | extract<31:0>(v7517))
  t429 = (v7905 * (v3159 - extract<31:0>(v7452)))
  t430 = (v7913 + extract<31:0>(v3155))
  t431 = extract<63:56>(v7972)
  t432 = extract<55:48>(v7972)
  t433 = extract<47:40>(v7972)
  t434 = extract<39:32>(v7972)
  t435 = extract<31:24>(v7972)
  t436 = extract<23:16>(v7972)
  t437 = extract<15:8>(v7972)
  t438 = extract<63:56>(v8054)
  t439 = extract<55:48>(v8054)
  t440 = extract<47:40>(v8054)
  t441 = extract<39:32>(v8054)
  t442 = extract<31:24>(v8054)
  t443 = extract<23:16>(v8054)
  t444 = extract<15:8>(v8054)
  t445 = extract<63:56>(v8183)
  t446 = extract<55:48>(v8183)
  t447 = extract<47:40>(v8183)
  t448 = extract<39:32>(v8183)
  t449 = extract<31:24>(v8183)
  t450 = extract<23:16>(v8183)
  t451 = extract<15:8>(v8183)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418ce269: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b17b8e: mov rbp, rsp
    rbp = v2770;

    // 0x142b17b98: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142b17ba0: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142b17bd9: mov rdi, rsi
    rdi = v2836;

    // 0x142b17be6: mov rdx, rax
    rdx = v2842;

    // 0x142b17bf9: imul rsi, rdi
    rsi = v2862;

    // 0x142b17bfd: mov r11, rdi
    r11 = v2838;

    // 0x142b17c31: mov r9, rdx
    r9 = v2924;

    // 0x142b17c48: mov r8, rax
    r8 = v2842;

    // 0x142b17c7c: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x142b17c81: imul r9, r8
    r9 = t1;

    // 0x142b17c89: imul rdi, r11
    rdi = v2965;

    // 0x142b17ca1: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x142b17cac: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x142b17cc4: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142b17ccd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142b17cdc: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142b17ceb: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142b17cf7: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x142b17d06: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x142b17d0e: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x142b17d16: mov ebx, dword ptr [r12 + 0x150]
    rbx = t2;

    // 0x142b17d21: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142b17d2d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142b17d6a: mov r8, r13
    r8 = v2792;

    // 0x142b17d77: add rdx, rsi
    rdx = v3253;

    // 0x142b17d9b: mov rcx, rsi
    rcx = v3284;

    // 0x142b17da5: sub rcx, r11
    rcx = t3;

    // 0x142b17dac: add rcx, r11
    rcx = v3157;

    // 0x142b17dca: mov rdx, r13
    rdx = v2792;

    // 0x142b17df2: mov rdi, r9
    rdi = v3049;

    // 0x142b17df5: mov rdx, rsi
    rdx = v3371;

    // 0x142b17df8: mov r11, rsi
    r11 = v3371;

    // 0x142b17dfb: sub rdx, r14
    rdx = t4;

    // 0x142b17e23: mov bl, byte ptr [rbp - 0x48]
    rbx = t5;

    // 0x142b17e26: or bl, r9b
    rbx = t5;

    // 0x142b17e29: mov r13, r9
    r13 = v3448;

    // 0x142b17e37: mov rcx, qword ptr [rcx + r11]
    rcx = v3328;

    // 0x142b17e46: sub r15, r14
    r15 = t6;

    // 0x142b17e49: sub r15, rsi
    r15 = v3502;

    // 0x142b17e4c: add rsi, r14
    rsi = v3155;

    // 0x142b17e4f: mov r9, rdi
    r9 = v3403;

    // 0x142b17e88: mov r11, qword ptr [rbp - 0x10]
    r11 = v2838;

    // 0x142b17e8c: imul rdi, r11
    rdi = v3573;

    // 0x142b17ec5: sub rax, rdx
    rax = v3648;

    // 0x142b17ed8: add rdi, rdx
    rdi = v3674;

    // 0x142b17edf: add rdi, rsi
    rdi = v3682;

    // 0x142b17f17: imul rdx, r11
    rdx = v3740;

    // 0x142b17f31: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3129;

    // 0x142b17f35: mov r12, rdi
    r12 = v3794;

    // 0x142b17f49: mov rax, r9
    rax = v3819;

    // 0x142b17f57: mov r10, r15
    r10 = v3832;

    // 0x142b17f69: add r10, rcx
    r10 = v3845;

    // 0x142b17f6c: mov r13, r10
    r13 = v3860;

    // 0x142b17f6f: add r10, rax
    r10 = v3825;

    // 0x142b17faf: mov rdx, r10
    rdx = v3870;

    // 0x142b1801a: add rcx, rax
    rcx = v4122;

    // 0x142b18021: add r9, rcx
    r9 = v4130;

    // 0x142b18028: mov rax, qword ptr [rbp - 0x58]
    rax = v3129;

    // 0x142b18037: add rax, r15
    rax = v4153;

    // 0x142b1803a: add rax, r9
    rax = v4145;

    // 0x142b1803d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3887;

    // 0x142b18041: mov rcx, rsi
    rcx = v4189;

    // 0x142b18059: mov rax, rsi
    rax = v4189;

    // 0x142b180aa: mov rdx, rax
    rdx = v4376;

    // 0x142b180be: mov r15, qword ptr [rbp - 0x90]
    r15 = v2794;

    // 0x142b180cf: mov rsi, rcx
    rsi = v4407;

    // 0x142b180e5: mov r13, qword ptr [rbp - 0x60]
    r13 = v3403;

    // 0x142b180f2: imul rsi, rcx
    rsi = v4440;

    // 0x142b180fd: imul rdi, rcx
    rdi = v4421;

    // 0x142b18101: mov r8, rdi
    r8 = v4465;

    // 0x142b1810e: mov r11, qword ptr [rbp - 0x30]
    r11 = v3169;

    // 0x142b18112: mov rsi, r11
    rsi = v4473;

    // 0x142b18115: xor rsi, rdx
    rsi = t7;

    // 0x142b18118: imul rsi, rdx
    rsi = t8;

    // 0x142b1811c: mov rcx, rsi
    rcx = v4484;

    // 0x142b1811f: shr rcx, 0x3c
    rcx = t9;

    // 0x142b18123: mov rdi, rsi
    rdi = v4484;

    // 0x142b18126: shr rdi, 0x20
    rdi = t10;

    // 0x142b1812a: shr rdi, cl
    rdi = t11;

    // 0x142b18137: xor rdi, rsi
    rdi = t12;

    // 0x142b1813a: imul rdi, rdx
    rdi = t13;

    // 0x142b1813e: mov r9, rdi
    r9 = v4539;

    // 0x142b1814b: mov rsi, r11
    rsi = v4473;

    // 0x142b1814e: xor rsi, rax
    rsi = t14;

    // 0x142b18151: imul rsi, rax
    rsi = t15;

    // 0x142b18155: mov rcx, rsi
    rcx = v4556;

    // 0x142b18158: shr rcx, 0x3c
    rcx = t16;

    // 0x142b1815c: mov rdx, rsi
    rdx = v4556;

    // 0x142b1815f: shr rdx, 0x20
    rdx = t17;

    // 0x142b18163: shr rdx, cl
    rdx = t18;

    // 0x142b18166: xor rdx, rsi
    rdx = t19;

    // 0x142b18173: mov r8, r11
    r8 = v4473;

    // 0x142b18176: xor r8, rdi
    r8 = t20;

    // 0x142b18179: imul r8, rdi
    r8 = t21;

    // 0x142b1817d: mov rcx, r8
    rcx = v4603;

    // 0x142b18180: shr rcx, 0x3c
    rcx = t22;

    // 0x142b18184: mov rsi, r8
    rsi = v4603;

    // 0x142b18187: shr rsi, 0x20
    rsi = t23;

    // 0x142b1818b: shr rsi, cl
    rsi = t24;

    // 0x142b1818e: imul rdx, rax
    rdx = t25;

    // 0x142b18192: xor rsi, r8
    rsi = t26;

    // 0x142b18195: imul rsi, rdi
    rsi = t27;

    // 0x142b18199: xor rsi, rdx
    rsi = t28;

    // 0x142b181a6: mov rdi, r11
    rdi = v4473;

    // 0x142b181a9: xor rdi, rax
    rdi = t29;

    // 0x142b181ac: imul rdi, rax
    rdi = t30;

    // 0x142b181b0: mov rcx, rdi
    rcx = v4665;

    // 0x142b181b3: shr rcx, 0x3c
    rcx = t31;

    // 0x142b181b7: mov r8, rdi
    r8 = v4665;

    // 0x142b181ba: shr r8, 0x20
    r8 = t32;

    // 0x142b181be: shr r8, cl
    r8 = t33;

    // 0x142b181cb: xor rcx, rsi
    rcx = t34;

    // 0x142b181ce: xor r8, rdi
    r8 = t35;

    // 0x142b181d1: imul r8, rax
    r8 = t36;

    // 0x142b181d5: xor r8, rdx
    r8 = t37;

    // 0x142b181e2: xor rsi, r8
    rsi = t38;

    // 0x142b181e5: xor r9, rdx
    r9 = t39;

    // 0x142b181f9: add r10, r9
    r10 = t40;

    // 0x142b181fe: or rsi, rcx
    rsi = t41;

    // 0x142b18201: sete al
    rax = t42;

    // 0x142b1820e: mov r8, r11
    r8 = v4473;

    // 0x142b18211: xor r8, rsi
    r8 = t43;

    // 0x142b18214: imul r8, rsi
    r8 = t44;

    // 0x142b18218: mov rcx, r8
    rcx = v4785;

    // 0x142b1821b: shr rcx, 0x3c
    rcx = t45;

    // 0x142b1821f: mov rdi, r8
    rdi = v4785;

    // 0x142b18222: shr rdi, 0x20
    rdi = t46;

    // 0x142b18226: shr rdi, cl
    rdi = t47;

    // 0x142b18229: xor rdi, r8
    rdi = t48;

    // 0x142b1822c: imul rdi, rsi
    rdi = t49;

    // 0x142b18230: xor rdi, rdx
    rdi = t50;

    // 0x142b18245: sete cl
    rcx = t51;

    // 0x142b18248: and ecx, eax
    rcx = t52;

    // 0x142b1824a: mov r11, rcx
    r11 = v4847;

    // 0x142b1825e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3077;

    // 0x142b18265: mov rdi, r14
    rdi = v4869;

    // 0x142b1826f: mov rcx, rdi
    rcx = v4880;

    // 0x142b18276: mov rsi, rdi
    rsi = v4880;

    // 0x142b1828a: mov r9, r14
    r9 = v4869;

    // 0x142b18294: mov rcx, r9
    rcx = v4920;

    // 0x142b1829b: mov rdx, r9
    rdx = v4920;

    // 0x142b182cd: mov rdi, r14
    rdi = v4869;

    // 0x142b182d7: mov rcx, rdi
    rcx = v4998;

    // 0x142b182de: mov r8, rdi
    r8 = v4998;

    // 0x142b18309: mov r8, r14
    r8 = v4869;

    // 0x142b18313: mov rcx, r8
    rcx = v5065;

    // 0x142b1831a: mov r9, r8
    r9 = v5065;

    // 0x142b1833e: imul r10, r11
    r10 = t53;

    // 0x142b18345: mov r11, qword ptr [rbp - 0x10]
    r11 = v2838;

    // 0x142b1835a: sub rax, r10
    rax = t54;

    // 0x142b1835d: imul rax, rdi
    rax = v5156;

    // 0x142b1836a: mov r8, rdi
    r8 = v5182;

    // 0x142b1837b: mov rdi, r14
    rdi = v4869;

    // 0x142b18385: mov rcx, rdi
    rcx = v5201;

    // 0x142b1838c: mov r9, rdi
    r9 = v5201;

    // 0x142b183b1: add rax, r10
    rax = t55;

    // 0x142b183b4: mov rcx, r9
    rcx = v5259;

    // 0x142b183b7: sub rcx, rax
    rcx = t56;

    // 0x142b183c4: add rdi, rcx
    rdi = t57;

    // 0x142b183cb: add rdi, rax
    rdi = v5277;

    // 0x142b183d8: mov r14, qword ptr [rbp - 0x58]
    r14 = v3129;

    // 0x142b183dc: mov rdx, r14
    rdx = v5319;

    // 0x142b183df: xor rdx, rax
    rdx = v5317;

    // 0x142b183e6: mov rcx, rdx
    rcx = v5330;

    // 0x142b183ed: mov r10, rdx
    r10 = v5330;

    // 0x142b18401: mov r8, r14
    r8 = v5319;

    // 0x142b18404: xor r8, rsi
    r8 = v5359;

    // 0x142b1840b: mov rcx, r8
    rcx = v5370;

    // 0x142b18412: mov r9, r8
    r9 = v5370;

    // 0x142b18419: shr r9, cl
    r9 = v5385;

    // 0x142b18444: mov rsi, r14
    rsi = v5319;

    // 0x142b18447: xor rsi, rdx
    rsi = v5437;

    // 0x142b1844e: mov rcx, rsi
    rcx = v5448;

    // 0x142b18455: mov r8, rsi
    r8 = v5448;

    // 0x142b18479: mov r11, qword ptr [rbp - 0x28]
    r11 = v3448;

    // 0x142b1848a: sub r9, rdi
    r9 = t58;

    // 0x142b184af: mov rsi, r14
    rsi = v5319;

    // 0x142b184b2: xor rsi, rdx
    rsi = v5562;

    // 0x142b184b9: mov rcx, rsi
    rcx = v5573;

    // 0x142b184c0: mov r8, rsi
    r8 = v5573;

    // 0x142b184f8: mov rbx, rcx
    rbx = v5653;

    // 0x142b18509: mov rdx, r14
    rdx = v5319;

    // 0x142b1850c: xor rdx, rax
    rdx = v5673;

    // 0x142b18513: mov rcx, rdx
    rcx = v5684;

    // 0x142b1851a: mov rsi, rdx
    rsi = v5684;

    // 0x142b18535: mov rax, rsi
    rax = v5724;

    // 0x142b18538: sub rax, rdi
    rax = t59;

    // 0x142b1853b: sub rax, r9
    rax = v5744;

    // 0x142b18548: add r8, rax
    r8 = t60;

    // 0x142b18555: mov rdx, r14
    rdx = v5319;

    // 0x142b18558: xor rdx, rax
    rdx = v5770;

    // 0x142b1855f: mov rcx, rdx
    rcx = v5781;

    // 0x142b18566: mov r10, rdx
    r10 = v5781;

    // 0x142b1857d: mov r11, r14
    r11 = v5319;

    // 0x142b18580: xor r11, rsi
    r11 = v5817;

    // 0x142b18587: mov rcx, r11
    rcx = v5828;

    // 0x142b1858e: mov rdx, r11
    rdx = v5828;

    // 0x142b185b0: mov rsi, r14
    rsi = v5319;

    // 0x142b185b3: xor rsi, rax
    rsi = v5879;

    // 0x142b185ba: mov rcx, rsi
    rcx = v5890;

    // 0x142b185c1: mov r11, rsi
    r11 = v5890;

    // 0x142b185f6: mov rsi, r13
    rsi = v4431;

    // 0x142b18600: add r13, rdi
    r13 = v5309;

    // 0x142b1860d: sub rax, r13
    rax = t61;

    // 0x142b1862f: mov r11, r14
    r11 = v5319;

    // 0x142b18632: xor r11, rsi
    r11 = v6023;

    // 0x142b18639: mov rcx, r11
    rcx = v6034;

    // 0x142b18640: mov rbx, r11
    rbx = v6034;

    // 0x142b1866f: mov rbx, rsi
    rbx = v6097;

    // 0x142b1867c: mov rsi, r14
    rsi = v5319;

    // 0x142b1867f: xor rsi, rdx
    rsi = v6106;

    // 0x142b18686: mov rcx, rsi
    rcx = v6117;

    // 0x142b1868d: mov r11, rsi
    r11 = v6117;

    // 0x142b186a1: sub r11, rdi
    r11 = t62;

    // 0x142b186a4: sub r11, r9
    r11 = v6164;

    // 0x142b186a7: sub r11, r8
    r11 = v6172;

    // 0x142b186aa: sub r11, rax
    r11 = v6180;

    // 0x142b186b7: add rcx, r11
    rcx = t63;

    // 0x142b186ba: add r13, qword ptr [rbp - 0xb8]
    r13 = t64;

    // 0x142b186c1: add r13, rax
    r13 = v6206;

    // 0x142b186c8: mov rsi, rbx
    rsi = v6104;

    // 0x142b186d9: add r13, rax
    r13 = t65;

    // 0x142b186dc: add r13, rcx
    r13 = v6241;

    // 0x142b186ef: mov rax, qword ptr [rbp - 0x40]
    rax = v2983;

    // 0x142b186f6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3090;

    // 0x142b186fa: sub rcx, rax
    rcx = t66;

    // 0x142b186fd: mov r13, qword ptr [rbp - 0x30]
    r13 = v5136;

    // 0x142b18701: imul rcx, r13
    rcx = v6296;

    // 0x142b18705: add rcx, rax
    rcx = t67;

    // 0x142b18708: mov rax, rcx
    rax = v6310;

    // 0x142b1870f: add r12, qword ptr [rbp - 0x38]
    r12 = v3887;

    // 0x142b18721: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3013;

    // 0x142b18725: sub rdx, rax
    rdx = t68;

    // 0x142b18728: mov r10, qword ptr [rbp - 0x98]
    r10 = v5230;

    // 0x142b18733: sub r12, rax
    r12 = t69;

    // 0x142b18736: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3478;

    // 0x142b1873a: sub rcx, rax
    rcx = t70;

    // 0x142b1873d: add rax, rdx
    rax = v6318;

    // 0x142b18740: sub r12, rdx
    r12 = v6357;

    // 0x142b18743: sub rcx, rdx
    rcx = v6367;

    // 0x142b18746: mov r9, qword ptr [rbp - 0x28]
    r9 = v5653;

    // 0x142b1874a: mov rdx, r9
    rdx = v6399;

    // 0x142b1874d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5525;

    // 0x142b18751: or rdx, rbx
    rdx = v6403;

    // 0x142b1875c: add rax, r12
    rax = v6375;

    // 0x142b1875f: sub rcx, r12
    rcx = v6391;

    // 0x142b18762: or rsi, qword ptr [rbp - 0x10]
    rsi = v5990;

    // 0x142b1876a: mov r12, rsi
    r12 = v6443;

    // 0x142b1876d: add rcx, rax
    rcx = v6427;

    // 0x142b18774: mov rax, r14
    rax = v5319;

    // 0x142b1878b: mov rsi, rax
    rsi = v6488;

    // 0x142b1878e: mov rcx, rdx
    rcx = v6489;

    // 0x142b187b9: add rax, rsi
    rax = v6493;

    // 0x142b187c8: lea rsi, [rax + rcx]
    rsi = v6551;

    // 0x142b187d9: add rcx, rcx
    rcx = v6557;

    // 0x142b187dc: mov rdi, rsi
    rdi = v6553;

    // 0x142b187df: sub rsi, rcx
    rsi = v6553;

    // 0x142b187e8: mov rcx, rax
    rcx = v6535;

    // 0x142b187fb: mov r8, rax
    r8 = v6535;

    // 0x142b18825: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3694;

    // 0x142b18829: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3762;

    // 0x142b1884b: mov rdx, r15
    rdx = v4398;

    // 0x142b1885b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x142b18868: or r13, rbx
    r13 = v6304;

    // 0x142b1886b: or r9, r10
    r9 = v6351;

    // 0x142b18872: or r13, r9
    r13 = v6753;

    // 0x142b18875: mov rax, qword ptr [rbp - 0x130]
    rax = v3064;

    // 0x142b1887c: sub rax, rcx
    rax = t71;

    // 0x142b1887f: imul rax, r13
    rax = v6787;

    // 0x142b18883: mov r8, r13
    r8 = v6778;

    // 0x142b18886: mov r13, r15
    r13 = v6745;

    // 0x142b1888c: sub r13, rax
    r13 = t72;

    // 0x142b1888f: add rax, rcx
    rax = t73;

    // 0x142b18896: add r13, rax
    r13 = v6819;

    // 0x142b18899: mov rax, qword ptr [rbp - 0xa0]
    rax = v3077;

    // 0x142b188aa: mov rsi, rax
    rsi = v6849;

    // 0x142b188ba: mov rsi, r8
    rsi = v6799;

    // 0x142b188bd: or rsi, r12
    rsi = v6869;

    // 0x142b188c0: imul rsi, rax
    rsi = v6861;

    // 0x142b188dd: mov rax, qword ptr [rbp - 0xc8]
    rax = v5629;

    // 0x142b188eb: mov rax, qword ptr [rbp - 0xf8]
    rax = v4376;

    // 0x142b188f2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4450;

    // 0x142b188f9: movzx r14d, byte ptr [rsi + rax]
    r14 = t74;

    // 0x142b18908: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4513;

    // 0x142b1890f: movzx esi, byte ptr [rax + rsi]
    rsi = t75;

    // 0x142b18920: or rdx, r12
    rdx = v6966;

    // 0x142b1892d: imul rax, rdx
    rax = v6980;

    // 0x142b1893e: imul rdx, rdi
    rdx = v6735;

    // 0x142b18946: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3155;

    // 0x142b1894d: mov rax, qword ptr [rbp - 0x140]
    rax = v3116;

    // 0x142b18954: sub rax, rdi
    rax = t76;

    // 0x142b18957: mov r9, r8
    r9 = v6799;

    // 0x142b1895e: imul rax, r8
    rax = v7015;

    // 0x142b18962: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3619;

    // 0x142b18969: sub rdx, rdi
    rdx = t77;

    // 0x142b1896c: sub rdx, rax
    rdx = t78;

    // 0x142b18979: add r8, rdx
    r8 = t79;

    // 0x142b1897c: add rax, rdi
    rax = t80;

    // 0x142b18983: add r8, rax
    r8 = v7068;

    // 0x142b1898a: mov r8, qword ptr [rbp - 0x58]
    r8 = v3129;

    // 0x142b18991: imul r8, r9
    r8 = v7101;

    // 0x142b18995: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3284;

    // 0x142b189aa: add rdx, r8
    rdx = v7109;

    // 0x142b189b7: mov r8, qword ptr [rbp - 0x148]
    r8 = v3142;

    // 0x142b189be: sub r15, r8
    r15 = t81;

    // 0x142b189cf: mov r9, rsi
    r9 = v6951;

    // 0x142b189d2: xor r9, rdx
    r9 = t82;

    // 0x142b189d5: imul r9, rdx
    r9 = t83;

    // 0x142b189d9: mov rcx, r9
    rcx = v7198;

    // 0x142b189dc: shr rcx, 0x3c
    rcx = t84;

    // 0x142b189e0: mov rax, r9
    rax = v7198;

    // 0x142b189e3: shr rax, 0x20
    rax = t85;

    // 0x142b189e7: shr rax, cl
    rax = t86;

    // 0x142b189ea: add r15, r8
    r15 = v7173;

    // 0x142b189ed: xor rax, r9
    rax = t87;

    // 0x142b189f0: imul rax, rdx
    rax = t88;

    // 0x142b189fe: mov r11, rsi
    r11 = v6951;

    // 0x142b18a01: xor r11, r9
    r11 = t89;

    // 0x142b18a04: imul r11, r9
    r11 = t90;

    // 0x142b18a08: mov rcx, r11
    rcx = v7257;

    // 0x142b18a0b: shr rcx, 0x3c
    rcx = t91;

    // 0x142b18a0f: mov rdx, r11
    rdx = v7257;

    // 0x142b18a12: shr rdx, 0x20
    rdx = t92;

    // 0x142b18a16: shr rdx, cl
    rdx = t93;

    // 0x142b18a19: xor rdx, r11
    rdx = t94;

    // 0x142b18a1c: imul rdx, r9
    rdx = t95;

    // 0x142b18a20: xor rax, rdx
    rax = t96;

    // 0x142b18a2d: xor r9, rax
    r9 = t97;

    // 0x142b18a3a: mov r11, rsi
    r11 = v6951;

    // 0x142b18a3d: xor r11, rax
    r11 = t98;

    // 0x142b18a40: imul r11, rax
    r11 = t99;

    // 0x142b18a44: mov rcx, r11
    rcx = v7324;

    // 0x142b18a47: shr rcx, 0x3c
    rcx = t100;

    // 0x142b18a4b: mov rbx, r11
    rbx = v7324;

    // 0x142b18a4e: shr rbx, 0x20
    rbx = t101;

    // 0x142b18a52: shr rbx, cl
    rbx = t102;

    // 0x142b18a55: xor rbx, r11
    rbx = t103;

    // 0x142b18a58: imul rbx, rax
    rbx = t104;

    // 0x142b18a5c: xor rbx, rdx
    rbx = t105;

    // 0x142b18a69: xor rax, rbx
    rax = t106;

    // 0x142b18a76: xor rsi, r11
    rsi = t107;

    // 0x142b18a79: imul rsi, r11
    rsi = t108;

    // 0x142b18a7d: mov rcx, rsi
    rcx = v7389;

    // 0x142b18a80: shr rcx, 0x3c
    rcx = t109;

    // 0x142b18a84: mov rbx, rsi
    rbx = v7389;

    // 0x142b18a87: shr rbx, 0x20
    rbx = t110;

    // 0x142b18a8b: shr rbx, cl
    rbx = t111;

    // 0x142b18a8e: or rax, r9
    rax = t112;

    // 0x142b18a91: xor rbx, rsi
    rbx = t113;

    // 0x142b18a94: imul rbx, r11
    rbx = t114;

    // 0x142b18a98: xor rbx, rdx
    rbx = t115;

    // 0x142b18aa5: xor rcx, rbx
    rcx = t116;

    // 0x142b18aa8: mov rdx, rdi
    rdx = v7011;

    // 0x142b18abd: mov r12, r10
    r12 = v7454;

    // 0x142b18ace: add r12, rdx
    r12 = v7452;

    // 0x142b18ad1: mov r11, r9
    r11 = v7460;

    // 0x142b18ad4: sub r11, rdx
    r11 = t117;

    // 0x142b18adc: or rcx, rax
    rcx = t118;

    // 0x142b18adf: setne bl
    rbx = t119;

    // 0x142b18aec: mov rax, r14
    rax = v6944;

    // 0x142b18aef: xor rax, rsi
    rax = t120;

    // 0x142b18af2: imul rax, rsi
    rax = t121;

    // 0x142b18af6: mov rcx, rax
    rcx = v7530;

    // 0x142b18af9: shr rcx, 0x3c
    rcx = t122;

    // 0x142b18afd: mov rdx, rax
    rdx = v7530;

    // 0x142b18b00: shr rdx, 0x20
    rdx = t123;

    // 0x142b18b04: shr rdx, cl
    rdx = t124;

    // 0x142b18b07: xor rdx, rax
    rdx = t125;

    // 0x142b18b0a: imul rdx, rsi
    rdx = t126;

    // 0x142b18b18: mov rax, r14
    rax = v6944;

    // 0x142b18b1b: xor rax, r8
    rax = t127;

    // 0x142b18b1e: imul rax, r8
    rax = t128;

    // 0x142b18b22: mov rcx, rax
    rcx = v7581;

    // 0x142b18b25: shr rcx, 0x3c
    rcx = t129;

    // 0x142b18b29: mov rsi, rax
    rsi = v7581;

    // 0x142b18b2c: shr rsi, 0x20
    rsi = t130;

    // 0x142b18b30: shr rsi, cl
    rsi = t131;

    // 0x142b18b33: xor rsi, rax
    rsi = t132;

    // 0x142b18b36: imul rsi, r8
    rsi = t133;

    // 0x142b18b3a: xor rdx, rsi
    rdx = t134;

    // 0x142b18b47: mov r10, r14
    r10 = v6944;

    // 0x142b18b4a: xor r10, rax
    r10 = t135;

    // 0x142b18b4d: imul r10, rax
    r10 = t136;

    // 0x142b18b51: mov rcx, r10
    rcx = v7639;

    // 0x142b18b54: shr rcx, 0x3c
    rcx = t137;

    // 0x142b18b58: mov r8, r10
    r8 = v7639;

    // 0x142b18b5b: shr r8, 0x20
    r8 = t138;

    // 0x142b18b5f: shr r8, cl
    r8 = t139;

    // 0x142b18b6c: xor rcx, rdx
    rcx = t140;

    // 0x142b18b6f: xor r8, r10
    r8 = t141;

    // 0x142b18b72: imul r8, rax
    r8 = t142;

    // 0x142b18b76: xor r8, rsi
    r8 = t143;

    // 0x142b18b83: xor rax, r8
    rax = t144;

    // 0x142b18b88: or rax, rcx
    rax = t145;

    // 0x142b18b8b: sete dl
    rdx = t146;

    // 0x142b18b98: xor r14, rax
    r14 = t147;

    // 0x142b18b9b: imul r14, rax
    r14 = t148;

    // 0x142b18b9f: mov rcx, r14
    rcx = v7729;

    // 0x142b18ba2: shr rcx, 0x3c
    rcx = t149;

    // 0x142b18ba6: mov r8, r14
    r8 = v7729;

    // 0x142b18ba9: shr r8, 0x20
    r8 = t150;

    // 0x142b18bad: shr r8, cl
    r8 = t151;

    // 0x142b18bb0: xor r8, r14
    r8 = t152;

    // 0x142b18bb3: imul r8, rax
    r8 = t153;

    // 0x142b18bb7: xor r8, rsi
    r8 = t154;

    // 0x142b18bc9: mov r8, qword ptr [rbp - 0x150]
    r8 = v2673;

    // 0x142b18bd0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6249;

    // 0x142b18bda: mov rax, qword ptr [rbp - 0x80]
    rax = v6456;

    // 0x142b18be6: mov rax, qword ptr [rbp - 0x40]
    rax = v6882;

    // 0x142b18bee: mov rax, qword ptr [rbp - 0x50]
    rax = v6996;

    // 0x142b18bf9: mov rax, qword ptr [rbp - 0x48]
    rax = v7080;

    // 0x142b18c04: mov rax, qword ptr [rbp - 0x88]
    rax = v7154;

    // 0x142b18c19: sete cl
    rcx = t155;

    // 0x142b18c1c: and ecx, edx
    rcx = t156;

    // 0x142b18c1e: or ecx, ebx
    rcx = t157;

    // 0x142b18c20: imul ecx, dword ptr [rbp - 0x14]
    rcx = t158;

    // 0x142b18c24: add ecx, dword ptr [rbp - 0xa8]
    rcx = t159;

    // 0x142b18c2d: imul rdi, rcx
    rdi = t160;

    // 0x142b18c31: add rdi, r11
    rdi = t161;

    // 0x142b18c39: add r12, rdi
    r12 = v7472;

    // 0x142b18c3c: sub r9, rdi
    r9 = v7460;

    // 0x142b18c3f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6454;

    // 0x142b18c47: add r9, r12
    r9 = v7950;

    // 0x142b18c51: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3182;

    // 0x142b18c58: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3157;

    // 0x142b18c5f: sub rdx, rcx
    rdx = t162;

    // 0x142b18c62: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7995;

    // 0x142b18c78: sub rax, rcx
    rax = t163;

    // 0x142b18c7b: add rcx, rdx
    rcx = t164;

    // 0x142b18c7e: sub rax, rdx
    rax = t165;

    // 0x142b18c8b: add rdx, rax
    rdx = t166;

    // 0x142b18c92: add rdx, rcx
    rdx = v8024;

    // 0x142b18c9c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4730;

    // 0x142b18ca3: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5259;

    // 0x142b18caa: sub rdx, rcx
    rdx = t167;

    // 0x142b18cb7: add rax, rdx
    rax = t168;

    // 0x142b18cc2: add rax, rcx
    rax = v8073;

    // 0x142b18ccf: sub rcx, rax
    rcx = t169;

    // 0x142b18cd2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5525;

    // 0x142b18cda: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5724;

    // 0x142b18ce1: sub rdx, rax
    rdx = t170;

    // 0x142b18ce4: sub rdx, rcx
    rdx = v8125;

    // 0x142b18ce7: mov rdi, rdx
    rdi = v8133;

    // 0x142b18cf4: add rdx, rdi
    rdx = t171;

    // 0x142b18cfc: add rax, qword ptr [rbp - 0xb8]
    rax = t172;

    // 0x142b18d03: add rax, rcx
    rax = v8157;

    // 0x142b18d10: add rcx, rax
    rcx = t173;

    // 0x142b18d13: add rcx, rdx
    rcx = v8175;

    // 0x142b18d2e: mov rax, qword ptr [rbp - 0x108]
    rax = v4847;

    // 0x142b18d35: imul r9, rax
    r9 = t174;

    // 0x142b18d43: imul rcx, rax
    rcx = t175;

    // 0x142b18d51: add rax, rcx
    rax = t176;

    // 0x142b18d54: imul rax, qword ptr [rbp - 0x30]
    rax = v8226;

    // 0x142b18d59: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6760;

    // 0x142b18d5d: or rdi, rsi
    rdi = v8117;

    // 0x142b18d60: sub rcx, rax
    rcx = t177;

    // 0x142b18d6d: add rdx, rcx
    rdx = t178;

    // 0x142b18d74: sub rcx, rdx
    rcx = v8247;

    // 0x142b18d81: add rsi, rcx
    rsi = t179;

    // 0x142b18d89: sub rcx, rsi
    rcx = v8269;

    // 0x142b18d96: add rdi, rcx
    rdi = t180;

    // 0x142b18d9e: mov rcx, r9
    rcx = v8214;

    // 0x142b18da1: add rcx, qword ptr [rbp - 0xb0]
    rcx = t181;

    // 0x142b18da8: add rcx, rax
    rcx = t182;

    // 0x142b18dab: add rcx, rdx
    rcx = v8323;

    // 0x142b18dae: add rcx, rsi
    rcx = v8331;

    // 0x142b18db1: add rcx, rdi
    rcx = v8339;

    // 0x142b18dbe: add rax, rcx
    rax = t183;

    // 0x142b18dc1: add rax, r10
    rax = t184;

    // 0x142b18dc4: mov r12, r8
    r12 = v7793;

    // 0x142b18dce: pop rbp
    rbp = v2057;

    // 0x14039230e: mov rsp, r12
    rsp = v8373;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7808;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6831;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7832;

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
    r9 = v7858;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7871;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7227;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7972;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v8054;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039231e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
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
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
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
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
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
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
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
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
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

    // 0x140446e38: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418ce27a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418ce28b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b17b8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b17bbf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2d716e8558b769d5;

    // 0x142b17bd2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2d716e8558b769d6;

    // 0x142b17c00: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x142b17c34: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x7f;
    *(uint8_t*)0x7fff001fecfe = 0x7b;
    *(uint8_t*)0x7fff001fecfd = 0xb2;
    *(uint8_t*)0x7fff001fecfc = 0x7c;
    *(uint8_t*)0x7fff001fecfb = 0xb5;
    *(uint8_t*)0x7fff001fecfa = 0xfa;
    *(uint8_t*)0x7fff001fecf9 = 0x15;
    *(uint64_t*)0x7fff001fecf8 = v2924;

    // 0x142b17c6b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2983;

    // 0x142b17c85: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t269;
    *(uint8_t*)0x7fff001fedbe = t270;
    *(uint8_t*)0x7fff001fedbd = t271;
    *(uint8_t*)0x7fff001fedbc = t272;
    *(uint8_t*)0x7fff001fedbb = t273;
    *(uint8_t*)0x7fff001fedba = t274;
    *(uint8_t*)0x7fff001fedb9 = t275;
    *(uint64_t*)0x7fff001fedb8 = v3013;

    // 0x142b17c9a: cmp r10, r8
    *(bytes<0>*)<sym> = 0xdd18d35c1f645028;

    // 0x142b17ca5: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xe3;
    *(uint8_t*)0x7fff001fed7e = 0x55;
    *(uint8_t*)0x7fff001fed7d = 0x5d;
    *(uint8_t*)0x7fff001fed7c = 0xfb;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x3b;
    *(uint8_t*)0x7fff001fed79 = 0xe;
    *(uint64_t*)0x7fff001fed78 = v3051;

    // 0x142b17cb1: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t276;
    *(uint8_t*)0x7fff001fed06 = t277;
    *(uint8_t*)0x7fff001fed05 = t278;
    *(uint8_t*)0x7fff001fed04 = t279;
    *(uint8_t*)0x7fff001fed03 = t280;
    *(uint8_t*)0x7fff001fed02 = t281;
    *(uint8_t*)0x7fff001fed01 = t282;
    *(uint64_t*)0x7fff001fed00 = v3064;

    // 0x142b17cbd: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3077;

    // 0x142b17cc9: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t283;
    *(uint8_t*)0x7fff001fedce = t284;
    *(uint8_t*)0x7fff001fedcd = t285;
    *(uint8_t*)0x7fff001fedcc = t286;
    *(uint8_t*)0x7fff001fedcb = t287;
    *(uint8_t*)0x7fff001fedca = t288;
    *(uint8_t*)0x7fff001fedc9 = t289;
    *(uint64_t*)0x7fff001fedc8 = v3090;

    // 0x142b17cd5: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3103;

    // 0x142b17ce4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t290;
    *(uint8_t*)0x7fff001fecf6 = t291;
    *(uint8_t*)0x7fff001fecf5 = t292;
    *(uint8_t*)0x7fff001fecf4 = t293;
    *(uint8_t*)0x7fff001fecf3 = t294;
    *(uint8_t*)0x7fff001fecf2 = t295;
    *(uint8_t*)0x7fff001fecf1 = t296;
    *(uint64_t*)0x7fff001fecf0 = v3116;

    // 0x142b17cf3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3129;

    // 0x142b17cff: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t297;
    *(uint8_t*)0x7fff001fecee = t298;
    *(uint8_t*)0x7fff001feced = t299;
    *(uint8_t*)0x7fff001fecec = t300;
    *(uint8_t*)0x7fff001feceb = t301;
    *(uint8_t*)0x7fff001fecea = t302;
    *(uint8_t*)0x7fff001fece9 = t303;
    *(uint64_t*)0x7fff001fece8 = v3142;

    // 0x142b17d16: mov ebx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t304;

    // 0x142b17d1e: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = t252;
    *(uint8_t*)0x7fff001fee1e = t253;
    *(uint8_t*)0x7fff001fee1d = t254;
    *(uint8_t*)0x7fff001fee1c = t305;
    *(uint32_t*)0x7fff001fee1c = v3159;

    // 0x142b17d29: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v3169;

    // 0x142b17d35: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t313;
    *(uint8_t*)0x7fff001fecd6 = t314;
    *(uint8_t*)0x7fff001fecd5 = t315;
    *(uint8_t*)0x7fff001fecd4 = t316;
    *(uint8_t*)0x7fff001fecd3 = t317;
    *(uint8_t*)0x7fff001fecd2 = t318;
    *(uint8_t*)0x7fff001fecd1 = t319;
    *(uint64_t*)0x7fff001fecd0 = v3182;

    // 0x142b17d46: mov qword ptr [r8 + rcx], rsi
    *(uint64_t*)0x7fff001fed70 = v3002;

    // 0x142b17d94: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3284;

    // 0x142b17d9e: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t320;
    *(uint8_t*)0x7fff001fecde = t321;
    *(uint8_t*)0x7fff001fecdd = t322;
    *(uint8_t*)0x7fff001fecdc = t323;
    *(uint8_t*)0x7fff001fecdb = t324;
    *(uint8_t*)0x7fff001fecda = t325;
    *(uint8_t*)0x7fff001fecd9 = t326;
    *(uint64_t*)0x7fff001fecd8 = v3157;

    // 0x142b17db9: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed77 = t327;
    *(uint8_t*)0x7fff001fed76 = t328;
    *(uint8_t*)0x7fff001fed75 = t329;
    *(uint8_t*)0x7fff001fed74 = t330;
    *(uint8_t*)0x7fff001fed73 = t331;
    *(uint8_t*)0x7fff001fed72 = t332;
    *(uint8_t*)0x7fff001fed71 = t333;
    *(uint64_t*)0x7fff001fed70 = v3328;

    // 0x142b17dcd: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x142b17e08: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xef0c6a6b65198fcb;

    // 0x142b17e1c: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xef0c6a6b65198fcc;

    // 0x142b17e2c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3448;

    // 0x142b17e3b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t334;
    *(uint8_t*)0x7fff001fedb6 = t335;
    *(uint8_t*)0x7fff001fedb5 = t336;
    *(uint8_t*)0x7fff001fedb4 = t337;
    *(uint8_t*)0x7fff001fedb3 = t338;
    *(uint8_t*)0x7fff001fedb2 = t339;
    *(uint8_t*)0x7fff001fedb1 = t340;
    *(uint64_t*)0x7fff001fedb0 = v3478;

    // 0x142b17e3f: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t341;
    *(uint8_t*)0x7fff001fed8e = t342;
    *(uint8_t*)0x7fff001fed8d = t343;
    *(uint8_t*)0x7fff001fed8c = t344;
    *(uint8_t*)0x7fff001fed8b = t345;
    *(uint8_t*)0x7fff001fed8a = t346;
    *(uint8_t*)0x7fff001fed89 = t347;
    *(uint64_t*)0x7fff001fed88 = v3155;

    // 0x142b17e52: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3403;

    // 0x142b17eb4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xf0;
    *(uint8_t*)0x7fff001fed0e = 0x66;
    *(uint8_t*)0x7fff001fed0d = 0xd1;
    *(uint8_t*)0x7fff001fed0c = 0x44;
    *(uint8_t*)0x7fff001fed0b = 0xf1;
    *(uint8_t*)0x7fff001fed0a = 0x9d;
    *(uint8_t*)0x7fff001fed09 = 0x81;
    *(uint64_t*)0x7fff001fed08 = v3619;

    // 0x142b17ebb: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x88;
    *(uint8_t*)0x7fff001feda6 = 0x2;
    *(uint8_t*)0x7fff001feda5 = 0x97;
    *(uint8_t*)0x7fff001feda4 = 0xc9;
    *(uint8_t*)0x7fff001feda3 = 0x4;
    *(uint8_t*)0x7fff001feda2 = 0xd4;
    *(uint8_t*)0x7fff001feda1 = 0x50;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x142b17ee2: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3694;

    // 0x142b17f1e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3762;

    // 0x142b17f2a: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x142b17f65: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3845;

    // 0x142b17f82: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3887;

    // 0x142b17fc3: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b17fcb: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b17ff3: cmp r8d, 0x83dac7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b17fff: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b1804b: cmp qword ptr [rbp - 0x20], r13
    *(bytes<0>*)<sym> = v3845;

    // 0x142b18053: cmp rsi, r13
    *(bytes<0>*)<sym> = v4189;

    // 0x142b18080: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b180ad: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x41;
    *(uint8_t*)0x7fff001fed3e = 0x8a;
    *(uint8_t*)0x7fff001fed3d = 0x83;
    *(uint8_t*)0x7fff001fed3c = 0xda;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0x61;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4376;

    // 0x142b180f6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xbe;
    *(uint8_t*)0x7fff001fed46 = 0x75;
    *(uint8_t*)0x7fff001fed45 = 0xfc;
    *(uint8_t*)0x7fff001fed44 = 0x24;
    *(uint8_t*)0x7fff001fed43 = 0x38;
    *(uint8_t*)0x7fff001fed42 = 0xbd;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v4450;

    // 0x142b18130: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xb3;
    *(uint8_t*)0x7fff001fed4e = 0xc6;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xf7;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0x20;
    *(uint8_t*)0x7fff001fed49 = 0x9;
    *(uint64_t*)0x7fff001fed48 = v4513;

    // 0x142b181e8: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t348;
    *(uint8_t*)0x7fff001fed16 = t349;
    *(uint8_t*)0x7fff001fed15 = t350;
    *(uint8_t*)0x7fff001fed14 = t351;
    *(uint8_t*)0x7fff001fed13 = t352;
    *(uint8_t*)0x7fff001fed12 = t353;
    *(uint8_t*)0x7fff001fed11 = t354;
    *(uint64_t*)0x7fff001fed10 = v4730;

    // 0x142b1823d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x142b18248: and ecx, eax
    *(bytes<0>*)<sym> = t356;

    // 0x142b1824d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t357;
    *(uint8_t*)0x7fff001fed2e = t358;
    *(uint8_t*)0x7fff001fed2d = t359;
    *(uint8_t*)0x7fff001fed2c = t360;
    *(uint8_t*)0x7fff001fed2b = t361;
    *(uint8_t*)0x7fff001fed2a = t362;
    *(uint8_t*)0x7fff001fed29 = t363;
    *(uint64_t*)0x7fff001fed28 = v4847;

    // 0x142b1834c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5136;

    // 0x142b1836d: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142b18399: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5230;

    // 0x142b183aa: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xb3;
    *(uint8_t*)0x7fff001fed36 = 0x8f;
    *(uint8_t*)0x7fff001fed35 = 0xf6;
    *(uint8_t*)0x7fff001fed34 = 0x8d;
    *(uint8_t*)0x7fff001fed33 = 0xcf;
    *(uint8_t*)0x7fff001fed32 = 0xcc;
    *(uint8_t*)0x7fff001fed31 = 0x55;
    *(uint64_t*)0x7fff001fed30 = v5259;

    // 0x142b18490: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5525;

    // 0x142b1849b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xeb;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xcf;
    *(uint8_t*)0x7fff001fed63 = 0xb9;
    *(uint8_t*)0x7fff001fed62 = 0x75;
    *(uint8_t*)0x7fff001fed61 = 0x63;
    *(uint64_t*)0x7fff001fed60 = v5542;

    // 0x142b184e4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0xeb;
    *(uint8_t*)0x7fff001fed6d = 0x9b;
    *(uint8_t*)0x7fff001fed6c = 0xa;
    *(uint8_t*)0x7fff001fed6b = 0x6c;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0x74;
    *(uint64_t*)0x7fff001fed68 = v5629;

    // 0x142b184fb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5653;

    // 0x142b1852e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0xd8;
    *(uint8_t*)0x7fff001fed55 = 0xec;
    *(uint8_t*)0x7fff001fed54 = 0x6c;
    *(uint8_t*)0x7fff001fed53 = 0x24;
    *(uint8_t*)0x7fff001fed52 = 0x9a;
    *(uint8_t*)0x7fff001fed51 = 0x1a;
    *(uint64_t*)0x7fff001fed50 = v5724;

    // 0x142b18614: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5990;

    // 0x142b1865e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6dd6159820bad0d6;

    // 0x142b186cb: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6104;

    // 0x142b186df: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t364;
    *(uint8_t*)0x7fff001fed5e = t365;
    *(uint8_t*)0x7fff001fed5d = t366;
    *(uint8_t*)0x7fff001fed5c = t367;
    *(uint8_t*)0x7fff001fed5b = t368;
    *(uint8_t*)0x7fff001fed5a = t369;
    *(uint8_t*)0x7fff001fed59 = t370;
    *(uint64_t*)0x7fff001fed58 = v6249;

    // 0x142b18754: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6405;

    // 0x142b18770: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v6456;

    // 0x142b1880d: cmp rdi, r8
    *(bytes<0>*)<sym> = v6623;

    // 0x142b18816: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b18830: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6687;

    // 0x142b1886e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6760;

    // 0x142b188c8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v6882;

    // 0x142b188f9: movzx r14d, byte ptr [rsi + rax]
    *(bytes<0>*)<sym> = t378;

    // 0x142b1890f: movzx esi, byte ptr [rax + rsi]
    *(bytes<0>*)<sym> = t378;

    // 0x142b18942: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6996;

    // 0x142b1895a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6799;

    // 0x142b18986: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t379;
    *(uint8_t*)0x7fff001fedee = t380;
    *(uint8_t*)0x7fff001feded = t381;
    *(uint8_t*)0x7fff001fedec = t382;
    *(uint8_t*)0x7fff001fedeb = t383;
    *(uint8_t*)0x7fff001fedea = t384;
    *(uint8_t*)0x7fff001fede9 = t385;
    *(uint64_t*)0x7fff001fede8 = v7080;

    // 0x142b189a2: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6454;

    // 0x142b189b0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7154;

    // 0x142b18ad7: sub dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint32_t*)0x7fff001fee1c = t390;

    // 0x142b18bc6: cmp r8, rax
    *(bytes<0>*)<sym> = t391;

    // 0x142b18bd7: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t392;
    *(uint8_t*)0x7fff001fee46 = t393;
    *(uint8_t*)0x7fff001fee45 = t394;
    *(uint8_t*)0x7fff001fee44 = t395;
    *(uint8_t*)0x7fff001fee43 = t396;
    *(uint8_t*)0x7fff001fee42 = t397;
    *(uint8_t*)0x7fff001fee41 = t398;
    *(uint64_t*)0x7fff001fee40 = v7795;

    // 0x142b18bde: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v7808;

    // 0x142b18be2: mov qword ptr [r8 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v6831;

    // 0x142b18bea: mov qword ptr [r8 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7832;

    // 0x142b18bf2: mov qword ptr [r8 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7845;

    // 0x142b18bfd: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v7858;

    // 0x142b18c0b: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7871;

    // 0x142b18c12: mov qword ptr [r8 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v7227;

    // 0x142b18c1c: and ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x142b18c1e: or ecx, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x142b18c20: imul ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t429;

    // 0x142b18c24: add ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t430;

    // 0x142b18c4a: mov qword ptr [r8 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t431;
    *(uint8_t*)0x7fff001fef46 = t432;
    *(uint8_t*)0x7fff001fef45 = t433;
    *(uint8_t*)0x7fff001fef44 = t434;
    *(uint8_t*)0x7fff001fef43 = t435;
    *(uint8_t*)0x7fff001fef42 = t436;
    *(uint8_t*)0x7fff001fef41 = t437;
    *(uint64_t*)0x7fff001fef40 = v7972;

    // 0x142b18c95: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v8054;

    // 0x142b18d16: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t445;
    *(uint8_t*)0x7fff001fefde = t446;
    *(uint8_t*)0x7fff001fefdd = t447;
    *(uint8_t*)0x7fff001fefdc = t448;
    *(uint8_t*)0x7fff001fefdb = t449;
    *(uint8_t*)0x7fff001fefda = t450;
    *(uint8_t*)0x7fff001fefd9 = t451;
    *(uint64_t*)0x7fff001fefd8 = v8183;

    // 0x140392311: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x140392316;

    // 0x14039231e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x140392322;

    // 0x1618: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
