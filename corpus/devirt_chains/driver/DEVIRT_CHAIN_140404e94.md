# Devirtualized pseudocode — chain driver_140404e94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140404e94` |
| seed | `0x5c6db8e60e4a6fc3` |
| insns_emulated | `1158` |
| expected_insns | `1014` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1009 |
| raw mem_writes | 1603 |
| stmts after lifting | 2612 |
| constant-only writes before fold | 1629 |
| constant-only writes after fold  | 1629 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 942 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3344 ^ v3342)
    t2 = (v3348 * v3342)
    t3 = (v3359 >> 0x3c)
    t4 = (v3368 >> 0x20)
    t5 = zext<?>(v3379)
    t6 = (v3372 >> (zext<64>(extract<7:0>(v3361)) & 0x3f))
    t7 = (v3382 ^ v3355)
    t8 = (v3418 * v3342)
    t9 = (v3431 ^ v3429)
   t10 = (v3433 * v3429)
   t11 = (v3444 >> 0x3c)
   t12 = (v3453 >> 0x20)
   t13 = zext<?>(v3464)
   t14 = (v3457 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
   t15 = (v3467 ^ v3440)
   t16 = (v3474 * v3429)
   t17 = (v3487 ^ v3485)
   t18 = (v3502 * v3485)
   t19 = (v3513 >> 0x3c)
   t20 = (v3522 >> 0x20)
   t21 = zext<?>(v3537)
   t22 = (v3530 >> (zext<64>(extract<7:0>(v3515)) & 0x3f))
   t23 = (v3540 ^ v3509)
   t24 = (v3489 ^ v3554)
   t25 = (v3556 * v3554)
   t26 = (v3567 >> 0x3c)
   t27 = (v3576 >> 0x20)
   t28 = zext<?>(v3587)
   t29 = (v3580 >> (zext<64>(extract<7:0>(v3569)) & 0x3f))
   t30 = (v3547 * v3485)
   t31 = (v3590 ^ v3563)
   t32 = (v3679 * v3554)
   t33 = (v3481 ^ v3425)
   t34 = (v3597 ^ v3425)
   t35 = (v3686 ^ v3425)
   t36 = concat(0x0, ((v4293 == 0) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v4293 == 1) ? 0x1 : 0x0))
   t38 = (v4312 ^ v3992)
   t39 = concat(0x0, ((v4326 == 0) ? 0x1 : 0x0))
   t40 = (v4341 ^ v3985)
   t41 = concat(0x0, ((v4355 == 0) ? 0x1 : 0x0))
   t42 = (v4350 | v4321)
   t43 = concat(0x0, ((v4382 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4386)
   t45 = (v4450 ^ v4429)
   t46 = (v4470 * v4452)
   t47 = (v4487 * v4472)
   t48 = (v4489 - v4452)
   t49 = (v4504 + v2049)
   t50 = (v4650 + v4666)
   t51 = zext<?>(v5005)
   t52 = zext<?>(v5008)
   t53 = (v5016 >> 0x1c)
   t54 = concat(0x0, ((v5034 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v5042)
   t56 = (v5051 << 0x1c)
   t57 = (v5053 | v5009)
   t58 = (v5067 >> 0x38)
   t59 = concat(extract<63:8>(v5043), ((v5081 == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, (((v5034 == 1) ? 0x1 : 0x0) & ((v5081 == 1) ? 0x1 : 0x0)))
   t61 = concat(0x0, ((((v5034 == 1) ? 0x1 : 0x0) & ((v5081 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5069)))
   t62 = (v5060 & v4843)
   t63 = zext<?>(v5108)
   t64 = (v5109 << 0x38)
   t65 = (v5100 | v5111)
   t66 = (v3884 - v5118)
   t67 = (v5254 >> 0x3c)
   t68 = zext<?>(v5322)
   t69 = (v5556 ^ v5554)
   t70 = (v5558 * v5554)
   t71 = (v5569 >> 0x3c)
   t72 = concat(extract<63:8>(v5565), 0x20)
   t73 = (v5578 >> 0x20)
   t74 = zext<?>(v5591)
   t75 = (v5584 >> (zext<64>(extract<7:0>(v5571)) & 0x3f))
   t76 = (v5594 ^ v5580)
   t77 = (v5609 * v5554)
   t78 = (v5616 ^ v3425)
   t79 = concat(extract<63:8>(v5580), 0x90)
   t80 = zext<?>(v5666)
   t81 = zext<?>(v5722)
   t82 = zext<?>(v5805)
   t83 = zext<?>(v5888)
   t84 = (v5945 + v5620)
   t85 = (v5947 * v4387)
   t86 = (v5970 - v5955)
   t87 = zext<?>(v6043)
   t88 = zext<?>(v6114)
   t89 = zext<?>(v6199)
   t90 = zext<?>(v6284)
   t91 = zext<?>(v6394)
   t92 = (v6433 - v6440)
   t93 = (v6456 + v6448)
   t94 = (v6527 - v6440)
   t95 = (v6556 - v6440)
   t96 = (v6602 + v6594)
   t97 = (v6440 + v4531)
   t98 = (v6636 + v6628)
   t99 = (v6698 * v6706)
  t100 = (v6723 + v6721)
  t101 = (v6725 - v6673)
  t102 = (v6733 - v6708)
  t103 = (v6764 - v6673)
  t104 = (v6766 - v6708)
  t105 = (v6708 + v6800)
  t106 = (v6721 + v6902)
  t107 = (v6902 - v6912)
  t108 = (v6926 - v6912)
  t109 = (v6999 - v6673)
  t110 = (v6991 * v6706)
  t111 = (v7001 - v7009)
  t112 = (v7009 + v6800)
  t113 = (v7106 - v7099)
  t114 = (v7116 + v7108)
  t115 = concat(extract<63:8>(v6706), 0x1)
  t116 = concat(extract<63:8>(v6904), 0x3c)
  t117 = concat(extract<63:8>(v6904), 0x3d)
  t118 = (v7305 + v7299)
  t119 = (v7342 + v7334)
  t120 = (v7405 | v4357)
  t121 = (v7414 | v7407)
  t122 = (v7441 * v7439)
  t123 = (v7447 + v7443)
  t124 = (v7449 * v4624)
  t125 = (v7472 * v4472)
  t126 = (v7474 + v7478)
  t127 = (v7488 - v7478)
  t128 = (v7490 + v4489)
  t129 = (v7551 - v7553)
  t130 = (v7553 + v4531)
  t131 = (v7573 + v7571)
  t132 = (v7608 * v7610)
  t133 = (v7616 * v7610)
  t134 = (v7622 + v7618)
  t135 = (v7644 + v7636)
  t136 = (v7666 + v7658)
  t137 = (v7688 + v7680)
  t138 = (v7612 + v4596)
  t139 = (v7734 + v6652)
  t140 = (v7750 + v7742)
  t141 = (v7844 * v8059)
  t142 = (v8065 >> 0x20)
  t143 = (v8074 >> 0x3c)
  t144 = (v8067 >> (zext<64>(extract<7:0>(v8076)) & 0x3f))
  t145 = (v8083 ^ v8061)
  t146 = (v8092 * v8059)
  t147 = (v8099 ^ v8055)
  t148 = (v8110 * v8103)
  t149 = (v8116 ^ v8112)
  t150 = concat(extract<63:8>(v8118), 0x0)
  t151 = concat(extract<63:8>(v8118), 0x8)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<31:0>(v3361)
  t237 = extract<31:0>(v3446)
  t238 = extract<63:56>(v3346)
  t239 = extract<55:48>(v3346)
  t240 = extract<47:40>(v3346)
  t241 = extract<39:32>(v3346)
  t242 = extract<31:24>(v3346)
  t243 = extract<23:16>(v3346)
  t244 = extract<15:8>(v3346)
  t245 = extract<31:0>(v3515)
  t246 = extract<31:0>(v3569)
  t247 = extract<63:56>(v3425)
  t248 = extract<55:48>(v3425)
  t249 = extract<47:40>(v3425)
  t250 = extract<39:32>(v3425)
  t251 = extract<31:24>(v3425)
  t252 = extract<23:16>(v3425)
  t253 = extract<15:8>(v3425)
  t254 = (v3999 - v4271)
  t255 = (extract<31:0>(v4310) & extract<31:0>(v4384))
  t256 = extract<63:56>(v4387)
  t257 = extract<55:48>(v4387)
  t258 = extract<47:40>(v4387)
  t259 = extract<39:32>(v4387)
  t260 = extract<31:24>(v4386)
  t261 = extract<23:16>(v4386)
  t262 = extract<15:8>(v4386)
  t263 = extract<63:56>(v4452)
  t264 = extract<55:48>(v4452)
  t265 = extract<47:40>(v4452)
  t266 = extract<39:32>(v4452)
  t267 = extract<31:24>(v4452)
  t268 = extract<23:16>(v4452)
  t269 = extract<15:8>(v4452)
  t270 = extract<63:56>(v4472)
  t271 = extract<55:48>(v4472)
  t272 = extract<47:40>(v4472)
  t273 = extract<39:32>(v4472)
  t274 = extract<31:24>(v4472)
  t275 = extract<23:16>(v4472)
  t276 = extract<15:8>(v4472)
  t277 = extract<63:56>(v4489)
  t278 = extract<55:48>(v4489)
  t279 = extract<47:40>(v4489)
  t280 = extract<39:32>(v4489)
  t281 = extract<31:24>(v4489)
  t282 = extract<23:16>(v4489)
  t283 = extract<15:8>(v4489)
  t284 = extract<63:56>(v4512)
  t285 = extract<55:48>(v4512)
  t286 = extract<47:40>(v4512)
  t287 = extract<39:32>(v4512)
  t288 = extract<31:24>(v4512)
  t289 = extract<23:16>(v4512)
  t290 = extract<15:8>(v4512)
  t291 = extract<63:56>(v4557)
  t292 = extract<55:48>(v4557)
  t293 = extract<47:40>(v4557)
  t294 = extract<39:32>(v4557)
  t295 = extract<31:24>(v4557)
  t296 = extract<23:16>(v4557)
  t297 = extract<15:8>(v4557)
  t298 = extract<63:56>(v4570)
  t299 = extract<55:48>(v4570)
  t300 = extract<47:40>(v4570)
  t301 = extract<39:32>(v4570)
  t302 = extract<31:24>(v4570)
  t303 = extract<23:16>(v4570)
  t304 = extract<15:8>(v4570)
  t305 = extract<63:56>(v4609)
  t306 = extract<55:48>(v4609)
  t307 = extract<47:40>(v4609)
  t308 = extract<39:32>(v4609)
  t309 = extract<31:24>(v4609)
  t310 = extract<23:16>(v4609)
  t311 = extract<15:8>(v4609)
  t312 = extract<63:56>(v4624)
  t313 = extract<55:48>(v4624)
  t314 = extract<47:40>(v4624)
  t315 = extract<39:32>(v4624)
  t316 = extract<31:24>(v4624)
  t317 = extract<23:16>(v4624)
  t318 = extract<15:8>(v4624)
  t319 = extract<63:56>(v4637)
  t320 = extract<55:48>(v4637)
  t321 = extract<47:40>(v4637)
  t322 = extract<39:32>(v4637)
  t323 = extract<31:24>(v4637)
  t324 = extract<23:16>(v4637)
  t325 = extract<15:8>(v4637)
  t326 = extract<63:56>(v4685)
  t327 = extract<55:48>(v4685)
  t328 = extract<47:40>(v4685)
  t329 = extract<39:32>(v4685)
  t330 = extract<31:24>(v4685)
  t331 = extract<23:16>(v4685)
  t332 = extract<15:8>(v4685)
  t333 = extract<31:0>((0x13 + v5003))
  t334 = (v5005 & 0xfffffff)
  t335 = (v5008 - 0x13)
  t336 = (extract<31:0>(v5018) + extract<31:0>(v5040))
  t337 = (v5042 & 0xfffffff)
  t338 = ((((v5034 == 1) ? 0x1 : 0x0) & ((v5081 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5069))
  t339 = zext<?>(v5107)
  t340 = extract<63:56>(v5003)
  t341 = extract<55:48>(v5003)
  t342 = extract<47:40>(v5003)
  t343 = extract<39:32>(v5003)
  t344 = extract<31:24>(v5003)
  t345 = extract<23:16>(v5003)
  t346 = extract<15:8>(v5003)
  t347 = extract<63:56>(v5256)
  t348 = extract<55:48>(v5256)
  t349 = extract<47:40>(v5256)
  t350 = extract<39:32>(v5256)
  t351 = extract<31:24>(v5256)
  t352 = extract<23:16>(v5256)
  t353 = extract<15:8>(v5256)
  t354 = (0x40d0778f & extract<31:0>(v4622))
  t355 = extract<63:56>(v5323)
  t356 = extract<55:48>(v5323)
  t357 = extract<47:40>(v5323)
  t358 = extract<39:32>(v5323)
  t359 = extract<31:24>(v5322)
  t360 = extract<23:16>(v5322)
  t361 = extract<15:8>(v5322)
  t362 = extract<31:0>(v5571)
  t363 = extract<63:56>(v5620)
  t364 = extract<55:48>(v5620)
  t365 = extract<47:40>(v5620)
  t366 = extract<39:32>(v5620)
  t367 = extract<31:24>(v5620)
  t368 = extract<23:16>(v5620)
  t369 = extract<15:8>(v5620)
  t370 = extract<31:0>(v5664)
  t371 = extract<63:56>(v6652)
  t372 = extract<55:48>(v6652)
  t373 = extract<47:40>(v6652)
  t374 = extract<39:32>(v6652)
  t375 = extract<31:24>(v6652)
  t376 = extract<23:16>(v6652)
  t377 = extract<15:8>(v6652)
  t378 = extract<63:56>(v6956)
  t379 = extract<55:48>(v6956)
  t380 = extract<47:40>(v6956)
  t381 = extract<39:32>(v6956)
  t382 = extract<31:24>(v6956)
  t383 = extract<23:16>(v6956)
  t384 = extract<15:8>(v6956)
  t385 = extract<63:56>(v7173)
  t386 = extract<55:48>(v7173)
  t387 = extract<47:40>(v7173)
  t388 = extract<39:32>(v7173)
  t389 = extract<31:24>(v7173)
  t390 = extract<23:16>(v7173)
  t391 = extract<15:8>(v7173)
  t392 = extract<63:56>(v6850)
  t393 = extract<55:48>(v6850)
  t394 = extract<47:40>(v6850)
  t395 = extract<39:32>(v6850)
  t396 = extract<31:24>(v6850)
  t397 = extract<23:16>(v6850)
  t398 = extract<15:8>(v6850)
  t399 = extract<63:56>(v7221)
  t400 = extract<55:48>(v7221)
  t401 = extract<47:40>(v7221)
  t402 = extract<39:32>(v7221)
  t403 = extract<31:24>(v7221)
  t404 = extract<23:16>(v7221)
  t405 = extract<15:8>(v7221)
  t406 = extract<63:56>(v7058)
  t407 = extract<55:48>(v7058)
  t408 = extract<47:40>(v7058)
  t409 = extract<39:32>(v7058)
  t410 = extract<31:24>(v7058)
  t411 = extract<23:16>(v7058)
  t412 = extract<15:8>(v7058)
  t413 = extract<63:56>(v7313)
  t414 = extract<55:48>(v7313)
  t415 = extract<47:40>(v7313)
  t416 = extract<39:32>(v7313)
  t417 = extract<31:24>(v7313)
  t418 = extract<23:16>(v7313)
  t419 = extract<15:8>(v7313)
  t420 = extract<63:56>(v7457)
  t421 = extract<55:48>(v7457)
  t422 = extract<47:40>(v7457)
  t423 = extract<39:32>(v7457)
  t424 = extract<31:24>(v7457)
  t425 = extract<23:16>(v7457)
  t426 = extract<15:8>(v7457)
  t427 = extract<63:56>(v7532)
  t428 = extract<55:48>(v7532)
  t429 = extract<47:40>(v7532)
  t430 = extract<39:32>(v7532)
  t431 = extract<31:24>(v7532)
  t432 = extract<23:16>(v7532)
  t433 = extract<15:8>(v7532)
  t434 = extract<63:56>(v7589)
  t435 = extract<55:48>(v7589)
  t436 = extract<47:40>(v7589)
  t437 = extract<39:32>(v7589)
  t438 = extract<31:24>(v7589)
  t439 = extract<23:16>(v7589)
  t440 = extract<15:8>(v7589)
  t441 = extract<63:56>(v7824)
  t442 = extract<55:48>(v7824)
  t443 = extract<47:40>(v7824)
  t444 = extract<39:32>(v7824)
  t445 = extract<31:24>(v7824)
  t446 = extract<23:16>(v7824)
  t447 = extract<15:8>(v7824)
  t448 = extract<63:56>(v7800)
  t449 = extract<55:48>(v7800)
  t450 = extract<47:40>(v7800)
  t451 = extract<39:32>(v7800)
  t452 = extract<31:24>(v7800)
  t453 = extract<23:16>(v7800)
  t454 = extract<15:8>(v7800)
  t455 = extract<63:56>(v7822)
  t456 = extract<55:48>(v7822)
  t457 = extract<47:40>(v7822)
  t458 = extract<39:32>(v7822)
  t459 = extract<31:24>(v7822)
  t460 = extract<23:16>(v7822)
  t461 = extract<15:8>(v7822)
  t462 = extract<63:56>(v7808)
  t463 = extract<55:48>(v7808)
  t464 = extract<47:40>(v7808)
  t465 = extract<39:32>(v7808)
  t466 = extract<31:24>(v7808)
  t467 = extract<23:16>(v7808)
  t468 = extract<15:8>(v7808)
  t469 = extract<63:56>(v7840)
  t470 = extract<55:48>(v7840)
  t471 = extract<47:40>(v7840)
  t472 = extract<39:32>(v7840)
  t473 = extract<31:24>(v7840)
  t474 = extract<23:16>(v7840)
  t475 = extract<15:8>(v7840)
  t476 = extract<63:56>(v7838)
  t477 = extract<55:48>(v7838)
  t478 = extract<47:40>(v7838)
  t479 = extract<39:32>(v7838)
  t480 = extract<31:24>(v7838)
  t481 = extract<23:16>(v7838)
  t482 = extract<15:8>(v7838)
  t483 = (v8118 - 0x40)
  t484 = (v8118 - 0x320)
  t485 = extract<63:56>(v8057)
  t486 = extract<55:48>(v8057)
  t487 = extract<47:40>(v8057)
  t488 = extract<39:32>(v8057)
  t489 = extract<31:24>(v8057)
  t490 = extract<23:16>(v8057)
  t491 = extract<15:8>(v8057)
  t492 = extract<63:56>(v8118)
  t493 = extract<55:48>(v8118)
  t494 = extract<47:40>(v8118)
  t495 = extract<39:32>(v8118)
  t496 = extract<31:24>(v8118)
  t497 = extract<23:16>(v8118)
  t498 = extract<15:8>(v8118)
  t499 = extract<63:56>(v8055)
  t500 = extract<55:48>(v8055)
  t501 = extract<47:40>(v8055)
  t502 = extract<39:32>(v8055)
  t503 = extract<31:24>(v8055)
  t504 = extract<23:16>(v8055)
  t505 = extract<15:8>(v8055)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020fed6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140726d80: mov rbp, rsp
    rbp = v2770;

    // 0x140726d91: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140726d99: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140726da8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140726dca: mov rsi, rdx
    rsi = v2829;

    // 0x140726dcd: xor rsi, r9
    rsi = v2831;

    // 0x140726dd4: mov rax, rsi
    rax = v2842;

    // 0x140726de6: mov rdi, rsi
    rdi = v2842;

    // 0x140726df1: shr rdi, cl
    rdi = v2876;

    // 0x140726e01: mov r11, rdx
    r11 = v2829;

    // 0x140726e04: xor r11, r10
    r11 = v2899;

    // 0x140726e0b: mov rax, r11
    rax = v2910;

    // 0x140726e12: mov rsi, r11
    rsi = v2910;

    // 0x140726e38: mov r10, rdx
    r10 = v2829;

    // 0x140726e3b: xor r10, r9
    r10 = v2965;

    // 0x140726e42: mov rax, r10
    rax = v2976;

    // 0x140726e49: mov r11, r10
    r11 = v2976;

    // 0x140726e79: mov rdi, rax
    rdi = v3042;

    // 0x140726ea1: mov r11, rcx
    r11 = v3085;

    // 0x140726eba: xor rdx, r9
    rdx = v3122;

    // 0x140726ec1: mov rax, rdx
    rax = v3131;

    // 0x140726ec8: mov r10, rdx
    r10 = v3131;

    // 0x140726f5e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x140726f65: mov rax, qword ptr [rbx + 0x88]
    rax = v2058;

    // 0x140726f76: mov r9, rax
    r9 = v3340;

    // 0x140726f79: mov r10, rax
    r10 = v3340;

    // 0x140726f7c: xor r9, rdx
    r9 = t1;

    // 0x140726f7f: imul r9, rdx
    r9 = t2;

    // 0x140726f83: mov rax, r9
    rax = v3355;

    // 0x140726f86: shr rax, 0x3c
    rax = t3;

    // 0x140726f8a: mov rsi, r9
    rsi = v3355;

    // 0x140726f8f: shr rsi, cl
    rsi = t4;

    // 0x140726f92: mov ecx, eax
    rcx = t5;

    // 0x140726f94: shr rsi, cl
    rsi = t6;

    // 0x140726fae: xor rsi, r9
    rsi = t7;

    // 0x140726fb1: imul rsi, rdx
    rsi = t8;

    // 0x140726fbf: mov r8, r10
    r8 = v3346;

    // 0x140726fc2: xor r8, rdx
    r8 = t9;

    // 0x140726fc5: imul r8, rdx
    r8 = t10;

    // 0x140726fc9: mov rax, r8
    rax = v3440;

    // 0x140726fcc: shr rax, 0x3c
    rax = t11;

    // 0x140726fd0: mov r14, r8
    r14 = v3440;

    // 0x140726fd5: shr r14, cl
    r14 = t12;

    // 0x140726fd8: mov ecx, eax
    rcx = t13;

    // 0x140726fda: shr r14, cl
    r14 = t14;

    // 0x140726fdd: xor r14, r8
    r14 = t15;

    // 0x140726fe0: imul r14, rdx
    r14 = t16;

    // 0x140726fee: mov rdx, r10
    rdx = v3346;

    // 0x140726ff1: mov r9, r10
    r9 = v3346;

    // 0x140726ff8: xor rdx, r11
    rdx = t17;

    // 0x140726ffb: imul rdx, r11
    rdx = t18;

    // 0x140726fff: mov rax, rdx
    rax = v3509;

    // 0x140727002: shr rax, 0x3c
    rax = t19;

    // 0x140727006: mov r10, rdx
    r10 = v3509;

    // 0x14072700f: shr r10, cl
    r10 = t20;

    // 0x140727012: mov ecx, eax
    rcx = t21;

    // 0x140727014: shr r10, cl
    r10 = t22;

    // 0x140727017: xor r10, rdx
    r10 = t23;

    // 0x140727024: xor r9, r8
    r9 = t24;

    // 0x140727027: imul r9, r8
    r9 = t25;

    // 0x14072702b: mov rax, r9
    rax = v3563;

    // 0x14072702e: shr rax, 0x3c
    rax = t26;

    // 0x140727032: mov rdx, r9
    rdx = v3563;

    // 0x140727037: shr rdx, cl
    rdx = t27;

    // 0x14072703a: mov ecx, eax
    rcx = t28;

    // 0x14072703c: shr rdx, cl
    rdx = t29;

    // 0x14072703f: imul r10, r11
    r10 = t30;

    // 0x140727051: mov r12, rax
    r12 = v3601;

    // 0x140727054: mov r15, rax
    r15 = v3601;

    // 0x14072705e: mov rax, r12
    rax = v3616;

    // 0x140727068: mov rbx, r13
    rbx = v2818;

    // 0x140727078: mov rdi, r12
    rdi = v3616;

    // 0x140727083: shr rdi, cl
    rdi = v3663;

    // 0x140727086: xor rdx, r9
    rdx = t31;

    // 0x140727089: imul rdx, r8
    rdx = t32;

    // 0x1407270a2: mov r9, r15
    r9 = v3607;

    // 0x1407270ac: mov rax, r9
    rax = v3723;

    // 0x1407270b3: mov r12, r9
    r12 = v3723;

    // 0x1407270e2: mov r9, r15
    r9 = v3607;

    // 0x1407270ec: mov rax, r9
    rax = v3794;

    // 0x1407270f3: mov r12, r9
    r12 = v3794;

    // 0x140727112: mov r9, rdi
    r9 = v3697;

    // 0x14072712c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3262;

    // 0x14072713a: mov r13, r12
    r13 = v3884;

    // 0x140727145: mov r8, qword ptr [rbp - 0x18]
    r8 = v3085;

    // 0x14072714c: mov r13, qword ptr [rbp - 0x10]
    r13 = v3216;

    // 0x140727150: sub r8, r13
    r8 = v3909;

    // 0x14072715a: imul r8, rcx
    r8 = v3919;

    // 0x140727162: add r13, qword ptr [rbp - 0xb8]
    r13 = v3399;

    // 0x140727171: xor r14, rsi
    r14 = t33;

    // 0x140727174: xor r10, rsi
    r10 = t34;

    // 0x140727177: xor rdx, rsi
    rdx = t35;

    // 0x140727191: mov r13, qword ptr [rbp - 0x38]
    r13 = v3607;

    // 0x14072719c: mov rsi, r13
    rsi = v4037;

    // 0x1407271a3: mov rax, r13
    rax = v4037;

    // 0x1407271e9: or rax, rsi
    rax = v4145;

    // 0x1407271f6: imul rcx, rax
    rcx = v4159;

    // 0x140727204: imul rsi, rax
    rsi = v4165;

    // 0x140727212: imul rdi, rax
    rdi = v4171;

    // 0x140727220: imul r11, rax
    r11 = v4177;

    // 0x140727231: mov r11, rax
    r11 = v4185;

    // 0x14072725c: mov r9, rax
    r9 = v4229;

    // 0x14072728b: setne sil
    rsi = t36;

    // 0x140727296: sete cl
    rcx = t37;

    // 0x140727299: mov rsi, rcx
    rsi = v4308;

    // 0x1407272a8: xor rax, r10
    rax = t38;

    // 0x1407272ab: setne cl
    rcx = t39;

    // 0x1407272c1: xor rcx, r14
    rcx = t40;

    // 0x1407272c4: setne dl
    rdx = t41;

    // 0x1407272d0: or rcx, rax
    rcx = t42;

    // 0x1407272d3: sete dl
    rdx = t43;

    // 0x1407272d6: and esi, edx
    rsi = t44;

    // 0x1407272e9: mov r8, qword ptr [rbp - 0x88]
    r8 = v2818;

    // 0x14072730e: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x140727315: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14072731c: xor rcx, rdx
    rcx = t45;

    // 0x140727326: mov rdi, rsi
    rdi = v4387;

    // 0x140727329: imul rdi, rcx
    rdi = t46;

    // 0x14072733e: imul rdx, rdi
    rdx = t47;

    // 0x140727349: sub rdx, rcx
    rdx = t48;

    // 0x14072734c: add rdx, qword ptr [rax + 0x170]
    rdx = t49;

    // 0x14072735a: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14072736f: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140727377: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x14072738d: mov rbx, qword ptr [rax + 0xc0]
    rbx = v2390;

    // 0x14072739b: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1407273a9: mov r10, qword ptr [rax + 0xf8]
    r10 = v2053;

    // 0x1407273b0: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x1407273be: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1407273cc: mov rsi, qword ptr [rax + 8]
    rsi = v2048;

    // 0x1407273d8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3940;

    // 0x1407273dc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3955;

    // 0x1407273ee: mov r13, qword ptr [rbp - 0x40]
    r13 = v2803;

    // 0x1407273fc: add rsi, rdi
    rsi = t50;

    // 0x14072742a: mov rax, rdx
    rax = v4660;

    // 0x140727442: or rax, rdi
    rax = v4747;

    // 0x140727465: or rax, rsi
    rax = v4845;

    // 0x140727472: mov r11, qword ptr [rbp - 0x60]
    r11 = v3198;

    // 0x14072747a: mov rsi, r12
    rsi = v3884;

    // 0x140727480: add rax, rdi
    rax = v4852;

    // 0x140727483: sub rsi, rdi
    rsi = v4877;

    // 0x140727486: mov r14, qword ptr [rbp - 0x48]
    r14 = v3927;

    // 0x14072748a: imul rsi, r14
    rsi = v4893;

    // 0x14072749e: mov r9, r8
    r9 = v4407;

    // 0x1407274ae: mov r8, qword ptr [rbp - 0x78]
    r8 = v3042;

    // 0x1407274b9: mov r15, qword ptr [rbp - 0x50]
    r15 = v3888;

    // 0x1407274c0: sub rdi, r8
    rdi = v4946;

    // 0x1407274c6: add rsi, r8
    rsi = v4962;

    // 0x1407274c9: imul rdi, r14
    rdi = v4954;

    // 0x1407274de: mov r8, qword ptr [rbp - 0x58]
    r8 = v3346;

    // 0x1407274e2: lea esi, [r8 + 0x13]
    rsi = t51;

    // 0x1407274e6: and esi, ecx
    rsi = t52;

    // 0x1407274e8: mov rdi, r8
    rdi = v5003;

    // 0x1407274eb: shr rdi, 0x1c
    rdi = t53;

    // 0x1407274f4: setb cl
    rcx = t54;

    // 0x1407274f7: add edi, ecx
    rdi = t55;

    // 0x1407274f9: mov r11, rdi
    r11 = v5043;

    // 0x1407274fc: shl r11, 0x1c
    r11 = t56;

    // 0x140727500: or r11, rsi
    r11 = t57;

    // 0x140727503: mov rsi, r8
    rsi = v5003;

    // 0x140727506: shr rsi, 0x38
    rsi = t58;

    // 0x140727510: sete dil
    rdi = t59;

    // 0x140727514: and cl, dil
    rcx = t60;

    // 0x140727517: add cl, sil
    rcx = t61;

    // 0x14072751a: and r11, rdx
    r11 = t62;

    // 0x14072751d: movzx ecx, cl
    rcx = t63;

    // 0x140727520: shl rcx, 0x38
    rcx = t64;

    // 0x140727524: or r11, rcx
    r11 = t65;

    // 0x140727527: sub r12, r11
    r12 = t66;

    // 0x14072752a: imul r12, r14
    r12 = v5125;

    // 0x140727544: mov rsi, r15
    rsi = v4944;

    // 0x140727557: imul rdi, r14
    rdi = v5171;

    // 0x14072757c: mov rcx, r15
    rcx = v4944;

    // 0x14072758f: imul rdi, r14
    rdi = v5233;

    // 0x140727599: mov rdx, r10
    rdx = v4622;

    // 0x14072759c: shr rdx, cl
    rdx = t67;

    // 0x1407275b7: mov rdx, r9
    rdx = v4918;

    // 0x1407275c8: and ecx, r10d
    rcx = t68;

    // 0x1407275d8: mov r12, r9
    r12 = v4918;

    // 0x1407275db: mov rdi, r15
    rdi = v4944;

    // 0x1407275ee: imul r9, r14
    r9 = v5353;

    // 0x140727630: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3292;

    // 0x140727638: mov rcx, r15
    rcx = v4944;

    // 0x14072763e: sub rcx, rsi
    rcx = v5438;

    // 0x140727641: mov rdi, rcx
    rdi = v5446;

    // 0x140727654: add r14, rsi
    r14 = v5466;

    // 0x14072765c: add r14, rcx
    r14 = v5474;

    // 0x14072769d: mov r12, rdx
    r12 = v5430;

    // 0x1407276aa: mov rcx, r8
    rcx = v5003;

    // 0x1407276ad: xor rcx, rsi
    rcx = t69;

    // 0x1407276b0: imul rcx, rsi
    rcx = t70;

    // 0x1407276b4: mov r8, rcx
    r8 = v5565;

    // 0x1407276b7: shr r8, 0x3c
    r8 = t71;

    // 0x1407276bb: mov r15, rcx
    r15 = v5565;

    // 0x1407276be: mov rdx, rcx
    rdx = v5565;

    // 0x1407276c1: mov cl, byte ptr [rbp - 0x70]
    rcx = t72;

    // 0x1407276c4: shr r15, cl
    r15 = t73;

    // 0x1407276c7: mov ecx, r8d
    rcx = t74;

    // 0x1407276ca: shr r15, cl
    r15 = t75;

    // 0x1407276cd: add rbx, rdi
    rbx = v5540;

    // 0x1407276d0: xor r15, rdx
    r15 = t76;

    // 0x1407276d3: imul r15, rsi
    r15 = t77;

    // 0x1407276d7: xor r15, qword ptr [rbp - 0x68]
    r15 = t78;

    // 0x1407276e9: mov r9, rax
    r9 = v4907;

    // 0x1407276ec: xor r9, rsi
    r9 = v5638;

    // 0x1407276f3: mov rdi, r9
    rdi = v5649;

    // 0x1407276fa: mov r8, r9
    r8 = v5649;

    // 0x1407276fd: mov dl, byte ptr [rbp - 0x80]
    rdx = t79;

    // 0x140727700: mov ecx, edx
    rcx = t80;

    // 0x140727707: shr r8, cl
    r8 = v5669;

    // 0x14072771b: mov r11, rax
    r11 = v4907;

    // 0x14072771e: xor r11, r9
    r11 = v5696;

    // 0x140727725: mov rdi, r11
    rdi = v5707;

    // 0x14072772c: mov rsi, r11
    rsi = v5707;

    // 0x14072772f: mov ecx, edx
    rcx = t81;

    // 0x14072775e: mov r9, rax
    r9 = v4907;

    // 0x140727761: xor r9, r8
    r9 = v5779;

    // 0x140727768: mov rdi, r9
    rdi = v5790;

    // 0x14072776f: mov r11, r9
    r11 = v5790;

    // 0x140727772: mov ecx, edx
    rcx = t82;

    // 0x140727779: shr r11, cl
    r11 = v5808;

    // 0x140727793: mov r11, rcx
    r11 = v5844;

    // 0x1407277a4: xor rax, r8
    rax = v5864;

    // 0x1407277ab: mov rdi, rax
    rdi = v5873;

    // 0x1407277b2: mov r9, rax
    r9 = v5873;

    // 0x1407277b5: mov ecx, edx
    rcx = t83;

    // 0x1407277e4: add rsi, r15
    rsi = t84;

    // 0x1407277e7: imul rsi, qword ptr [rbp - 0x90]
    rsi = t85;

    // 0x1407277f2: mov r12, qword ptr [rbp - 0x88]
    r12 = v2818;

    // 0x140727806: sub rax, rsi
    rax = t86;

    // 0x140727814: mov rcx, r11
    rcx = v5851;

    // 0x14072782b: mov r10, qword ptr [rbp - 0x10]
    r10 = v5137;

    // 0x14072782f: mov r9, r10
    r9 = v6017;

    // 0x140727832: xor r9, r8
    r9 = v6015;

    // 0x140727839: mov rdi, r9
    rdi = v6028;

    // 0x140727840: mov r11, r9
    r11 = v6028;

    // 0x140727843: mov ecx, edx
    rcx = t87;

    // 0x14072786c: mov r9, r10
    r9 = v6017;

    // 0x14072786f: mov r14, r10
    r14 = v6017;

    // 0x140727872: xor r9, r8
    r9 = v6086;

    // 0x140727879: mov rdi, r9
    rdi = v6099;

    // 0x140727880: mov r10, r9
    r10 = v6099;

    // 0x140727883: mov ecx, edx
    rcx = t88;

    // 0x1407278a4: mov r15, rcx
    r15 = v6153;

    // 0x1407278b5: mov r9, r14
    r9 = v6090;

    // 0x1407278b8: xor r9, r8
    r9 = v6173;

    // 0x1407278bf: mov rdi, r9
    rdi = v6184;

    // 0x1407278c6: mov r10, r9
    r10 = v6184;

    // 0x1407278c9: mov ecx, edx
    rcx = t89;

    // 0x1407278ea: mov r10, rcx
    r10 = v6238;

    // 0x1407278fb: mov r9, r14
    r9 = v6090;

    // 0x1407278fe: xor r9, r8
    r9 = v6258;

    // 0x140727905: mov rdi, r9
    rdi = v6269;

    // 0x14072790c: mov rbx, r9
    rbx = v6269;

    // 0x14072790f: mov ecx, edx
    rcx = t90;

    // 0x140727937: mov rcx, r10
    rcx = v6245;

    // 0x140727950: mov rcx, r14
    rcx = v6090;

    // 0x140727953: xor rcx, r8
    rcx = v6366;

    // 0x14072795a: mov rdi, rcx
    rdi = v6377;

    // 0x140727961: mov r9, rcx
    r9 = v6377;

    // 0x140727964: mov r10, rcx
    r10 = v6377;

    // 0x140727967: mov ecx, edx
    rcx = t91;

    // 0x140727983: add rax, rsi
    rax = v5955;

    // 0x140727986: sub r9, rax
    r9 = t92;

    // 0x140727993: add rdx, r9
    rdx = t93;

    // 0x1407279a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3607;

    // 0x1407279b3: mov rdi, rcx
    rdi = v6492;

    // 0x1407279ba: mov r8, rcx
    r8 = v6492;

    // 0x1407279bd: mov r9, rcx
    r9 = v6492;

    // 0x1407279d5: sub rdi, rax
    rdi = t94;

    // 0x1407279d8: sub rdi, rdx
    rdi = v6529;

    // 0x1407279e9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3262;

    // 0x1407279f8: sub r8, rax
    r8 = t95;

    // 0x1407279fb: sub r8, rdx
    r8 = v6578;

    // 0x1407279fe: sub r8, rdi
    r8 = v6586;

    // 0x140727a0b: add rcx, r8
    rcx = t96;

    // 0x140727a0e: add rax, qword ptr [rbp - 0xb0]
    rax = t97;

    // 0x140727a15: add rax, rdx
    rax = v6612;

    // 0x140727a18: add rax, rdi
    rax = v6620;

    // 0x140727a25: add rsi, rax
    rsi = t98;

    // 0x140727a28: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4116;

    // 0x140727a33: add rsi, rcx
    rsi = v6638;

    // 0x140727a51: mov r8, qword ptr [rbp - 0x40]
    r8 = v2803;

    // 0x140727a69: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4387;

    // 0x140727a70: imul rcx, rbx
    rcx = t99;

    // 0x140727a74: mov r11, qword ptr [rbp - 0x18]
    r11 = v5980;

    // 0x140727a78: or r13, r11
    r13 = v6712;

    // 0x140727a7b: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4666;

    // 0x140727a82: mov rax, qword ptr [rbp - 0xa0]
    rax = v4637;

    // 0x140727a89: add rax, r15
    rax = t100;

    // 0x140727a8c: sub rax, r14
    rax = t101;

    // 0x140727a8f: sub rax, rcx
    rax = t102;

    // 0x140727a9a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4685;

    // 0x140727aa1: sub rsi, r14
    rsi = t103;

    // 0x140727aa4: sub rsi, rcx
    rsi = t104;

    // 0x140727aa7: sub rsi, rax
    rsi = v6774;

    // 0x140727aba: add rcx, rdi
    rcx = t105;

    // 0x140727abd: add rcx, rax
    rcx = v6808;

    // 0x140727ac0: mov r10, rdx
    r10 = v6646;

    // 0x140727ac3: mov r12, rdx
    r12 = v6646;

    // 0x140727aca: or r10, r9
    r10 = v6572;

    // 0x140727ad1: add rcx, rsi
    rcx = v6816;

    // 0x140727ad4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4252;

    // 0x140727adb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4544;

    // 0x140727ae6: mov rax, qword ptr [rbp - 0xd8]
    rax = v4229;

    // 0x140727af4: mov r8, rdx
    r8 = v6869;

    // 0x140727af7: add r8, rsi
    r8 = v6862;

    // 0x140727afa: add r8, qword ptr [rbp - 0xe8]
    r8 = v4704;

    // 0x140727b01: mov rax, qword ptr [rbp - 0x100]
    rax = v4570;

    // 0x140727b08: add r15, rax
    r15 = t106;

    // 0x140727b0b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4637;

    // 0x140727b12: sub rax, rdx
    rax = t107;

    // 0x140727b19: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4557;

    // 0x140727b1d: sub rsi, rdx
    rsi = t108;

    // 0x140727b20: add rdx, rax
    rdx = v6912;

    // 0x140727b23: sub rsi, rax
    rsi = v6928;

    // 0x140727b2a: add rsi, rdx
    rsi = v6936;

    // 0x140727b50: mov rdx, r15
    rdx = v6904;

    // 0x140727b53: sub rdx, r14
    rdx = t109;

    // 0x140727b56: imul rsi, rbx
    rsi = t110;

    // 0x140727b5a: mov r14, r9
    r14 = v6572;

    // 0x140727b5d: or r14, r11
    r14 = v6712;

    // 0x140727b60: or r14, r12
    r14 = v6826;

    // 0x140727b63: mov rax, r14
    rax = v7022;

    // 0x140727b66: or rax, qword ptr [rbp - 0x10]
    rax = v6415;

    // 0x140727b6a: sub rdx, rsi
    rdx = t111;

    // 0x140727b71: add rsi, rdi
    rsi = t112;

    // 0x140727b74: add rsi, rdx
    rsi = v7050;

    // 0x140727b77: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4208;

    // 0x140727b7e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4583;

    // 0x140727b89: mov rax, qword ptr [rbp - 0x110]
    rax = v4185;

    // 0x140727b93: add rdx, rdi
    rdx = v7070;

    // 0x140727b96: add rdx, qword ptr [rbp - 0x118]
    rdx = v4719;

    // 0x140727bae: mov r9, qword ptr [rbp - 0x128]
    r9 = v4609;

    // 0x140727bb5: sub r9, rdi
    r9 = t113;

    // 0x140727bc2: add r12, r9
    r12 = t114;

    // 0x140727bc5: mov r9, qword ptr [rbp - 0x58]
    r9 = v5927;

    // 0x140727bcd: mov bl, byte ptr [rbp - 1]
    rbx = t115;

    // 0x140727bd0: mov r15b, byte ptr [rbp - 3]
    r15 = t116;

    // 0x140727bd4: or r15b, bl
    r15 = t117;

    // 0x140727bdf: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6323;

    // 0x140727bee: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x140727bf5: mov r11, qword ptr [rbp - 0x20]
    r11 = v6652;

    // 0x140727c00: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6868;

    // 0x140727c0c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6956;

    // 0x140727c2e: or rax, r10
    rax = v7290;

    // 0x140727c31: imul rax, r12
    rax = v7118;

    // 0x140727c42: add rcx, rax
    rcx = t118;

    // 0x140727c5d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5256;

    // 0x140727c61: add rcx, rax
    rcx = t119;

    // 0x140727c64: add rax, qword ptr [rbp - 0x188]
    rax = v7334;

    // 0x140727c6b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6714;

    // 0x140727c73: sub rax, rcx
    rax = v7352;

    // 0x140727c76: add rcx, qword ptr [rbp - 0x140]
    rcx = v4429;

    // 0x140727c81: add rcx, rax
    rcx = v7374;

    // 0x140727c8b: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4328;

    // 0x140727c92: or rcx, qword ptr [rbp - 0x170]
    rcx = t120;

    // 0x140727c99: mov rax, qword ptr [rbp - 0x180]
    rax = v4295;

    // 0x140727ca0: or rax, rcx
    rax = t121;

    // 0x140727ca3: or rax, r14
    rax = v7416;

    // 0x140727ca6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6415;

    // 0x140727caa: or rax, rdi
    rax = v7423;

    // 0x140727cad: mov rcx, rax
    rcx = v7432;

    // 0x140727cba: imul rax, rcx
    rax = t122;

    // 0x140727cc8: add rcx, rax
    rcx = t123;

    // 0x140727ccb: imul rcx, qword ptr [rbp - 0x148]
    rcx = t124;

    // 0x140727ce4: imul rax, qword ptr [rbp - 0x158]
    rax = t125;

    // 0x140727cec: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4452;

    // 0x140727cf3: add rax, rdx
    rax = t126;

    // 0x140727cf6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3399;

    // 0x140727cfd: sub rcx, rdx
    rcx = t127;

    // 0x140727d00: add rcx, qword ptr [rbp - 0x160]
    rcx = t128;

    // 0x140727d0b: add rax, rcx
    rax = v7480;

    // 0x140727d0e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4512;

    // 0x140727d15: sub rdx, rcx
    rdx = v7518;

    // 0x140727d1c: add rdx, rax
    rdx = v7510;

    // 0x140727d30: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5620;

    // 0x140727d34: sub rax, rcx
    rax = t129;

    // 0x140727d37: add rcx, qword ptr [rbp - 0xb0]
    rcx = t130;

    // 0x140727d3e: mov rdx, rcx
    rdx = v7563;

    // 0x140727d4b: add rcx, rdx
    rcx = t131;

    // 0x140727d4e: mov r8, qword ptr [rbp - 0x38]
    r8 = v6572;

    // 0x140727d56: add rcx, rax
    rcx = v7575;

    // 0x140727d6a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4387;

    // 0x140727d71: imul rax, rcx
    rax = t132;

    // 0x140727d7f: imul rdx, rcx
    rdx = t133;

    // 0x140727d8d: add rcx, rdx
    rcx = t134;

    // 0x140727d95: sub rdx, rcx
    rdx = v7618;

    // 0x140727da2: add rsi, rdx
    rsi = t135;

    // 0x140727da9: sub rdx, rsi
    rdx = v7636;

    // 0x140727db6: add rdi, rdx
    rdi = t136;

    // 0x140727dbd: sub rdx, rdi
    rdx = v7658;

    // 0x140727dca: add r8, rdx
    r8 = t137;

    // 0x140727dd5: add rax, qword ptr [rbp - 0xe0]
    rax = t138;

    // 0x140727ddc: add rax, rcx
    rax = v7702;

    // 0x140727ddf: add rax, rsi
    rax = v7710;

    // 0x140727de2: add rax, rdi
    rax = v7718;

    // 0x140727de5: add rax, r8
    rax = v7726;

    // 0x140727de8: add rax, qword ptr [rbp - 0x20]
    rax = t139;

    // 0x140727df6: add rcx, rax
    rcx = t140;

    // 0x140727df9: mov r12, r9
    r12 = v7171;

    // 0x140727e03: pop rbp
    rbp = v2057;

    // 0x140490e14: mov rsp, r12
    rsp = v7760;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6850;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7221;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7058;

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
    r9 = v7313;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7386;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7457;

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
    rdx = v7532;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7794;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v7844;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7788;

    // 0x14001ac3d: imul rdx, rax
    rdx = t141;

    // 0x14001ac41: mov r15, rdx
    r15 = v8061;

    // 0x14001ac44: shr r15, 0x20
    r15 = t142;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8061;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t143;

    // 0x14001ac4f: shr r15, cl
    r15 = t144;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t145;

    // 0x14001ac5f: imul r15, rax
    r15 = t146;

    // 0x14001ac63: xor r15, rbx
    r15 = t147;

    // 0x14001ac70: imul rax, r15
    rax = t148;

    // 0x14001ac7e: xor r8, rax
    r8 = t149;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8132;

    // 0x14027c200: mov rax, rcx
    rax = v8134;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t150;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t151;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140404eab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020fee7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020fef8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140726d7f: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140726d8a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140726da1: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2805;

    // 0x140726e72: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2803;

    // 0x140726e7c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3042;

    // 0x140726ea4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3085;

    // 0x140726eea: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc94a52539e8ff9be;

    // 0x140726efb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3198;

    // 0x140726f03: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3216;

    // 0x140726f11: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6850eb9d78e31ac5;

    // 0x140726f24: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6850eb9d78e31ac6;

    // 0x140726f2a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3262;

    // 0x140726f3a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa1d869d9ae4ae384;

    // 0x140726f40: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3292;

    // 0x140726f4e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa1d869d9ae4ae383;

    // 0x140726f92: mov ecx, eax
    *(bytes<0>*)<sym> = t236;

    // 0x140726fa7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x89;
    *(uint8_t*)0x7fff001fed7e = 0xa8;
    *(uint8_t*)0x7fff001fed7d = 0x54;
    *(uint8_t*)0x7fff001fed7c = 0xf8;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x11;
    *(uint8_t*)0x7fff001fed79 = 0x18;
    *(uint64_t*)0x7fff001fed78 = v3399;

    // 0x140726fd8: mov ecx, eax
    *(bytes<0>*)<sym> = t237;

    // 0x140726ff4: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t238;
    *(uint8_t*)0x7fff001fedde = t239;
    *(uint8_t*)0x7fff001feddd = t240;
    *(uint8_t*)0x7fff001feddc = t241;
    *(uint8_t*)0x7fff001feddb = t242;
    *(uint8_t*)0x7fff001fedda = t243;
    *(uint8_t*)0x7fff001fedd9 = t244;
    *(uint64_t*)0x7fff001fedd8 = v3346;

    // 0x140727012: mov ecx, eax
    *(bytes<0>*)<sym> = t245;

    // 0x14072703a: mov ecx, eax
    *(bytes<0>*)<sym> = t246;

    // 0x14072706b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x20;
    *(uint8_t*)0x7fff001fedae = 0x65;
    *(uint8_t*)0x7fff001fedad = 0x2c;
    *(uint8_t*)0x7fff001fedac = 0x9c;
    *(uint8_t*)0x7fff001fedab = 0x78;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0x30;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x14072709e: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3607;

    // 0x140727115: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x2a;
    *(uint8_t*)0x7fff001fed3e = 0x8f;
    *(uint8_t*)0x7fff001fed3d = 0x55;
    *(uint8_t*)0x7fff001fed3c = 0xe1;
    *(uint8_t*)0x7fff001fed3b = 0xef;
    *(uint8_t*)0x7fff001fed3a = 0x12;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3697;

    // 0x140727141: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3888;

    // 0x140727156: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3927;

    // 0x14072715e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3940;

    // 0x140727169: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3955;

    // 0x14072716d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t247;
    *(uint8_t*)0x7fff001fedce = t248;
    *(uint8_t*)0x7fff001fedcd = t249;
    *(uint8_t*)0x7fff001fedcc = t250;
    *(uint8_t*)0x7fff001fedcb = t251;
    *(uint8_t*)0x7fff001fedca = t252;
    *(uint8_t*)0x7fff001fedc9 = t253;
    *(uint64_t*)0x7fff001fedc8 = v3425;

    // 0x1407271ca: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3d2c4145702c7f7c;

    // 0x1407271d7: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4116;

    // 0x140727234: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4185;

    // 0x140727248: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4208;

    // 0x14072725f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4229;

    // 0x140727273: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4252;

    // 0x140727288: cmp rdx, rax
    *(bytes<0>*)<sym> = t254;

    // 0x14072728f: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4295;

    // 0x1407272ae: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4328;

    // 0x1407272c7: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4357;

    // 0x1407272d6: and esi, edx
    *(bytes<0>*)<sym> = t255;

    // 0x1407272d8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t256;
    *(uint8_t*)0x7fff001feda6 = t257;
    *(uint8_t*)0x7fff001feda5 = t258;
    *(uint8_t*)0x7fff001feda4 = t259;
    *(uint8_t*)0x7fff001feda3 = t260;
    *(uint8_t*)0x7fff001feda2 = t261;
    *(uint8_t*)0x7fff001feda1 = t262;
    *(uint64_t*)0x7fff001feda0 = v4387;

    // 0x1407272f3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xe6;
    *(uint8_t*)0x7fff001fecfe = 0xb;
    *(uint8_t*)0x7fff001fecfd = 0xb1;
    *(uint8_t*)0x7fff001fecfc = 0xd8;
    *(uint8_t*)0x7fff001fecfb = 0x38;
    *(uint8_t*)0x7fff001fecfa = 0xad;
    *(uint8_t*)0x7fff001fecf9 = 0xdb;
    *(uint64_t*)0x7fff001fecf8 = v4409;

    // 0x140727307: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x84;
    *(uint8_t*)0x7fff001fecf6 = 0xd7;
    *(uint8_t*)0x7fff001fecf5 = 0x62;
    *(uint8_t*)0x7fff001fecf4 = 0x1b;
    *(uint8_t*)0x7fff001fecf3 = 0x7b;
    *(uint8_t*)0x7fff001fecf2 = 0x51;
    *(uint8_t*)0x7fff001fecf1 = 0x25;
    *(uint64_t*)0x7fff001fecf0 = v4429;

    // 0x14072731f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t263;
    *(uint8_t*)0x7fff001fece6 = t264;
    *(uint8_t*)0x7fff001fece5 = t265;
    *(uint8_t*)0x7fff001fece4 = t266;
    *(uint8_t*)0x7fff001fece3 = t267;
    *(uint8_t*)0x7fff001fece2 = t268;
    *(uint8_t*)0x7fff001fece1 = t269;
    *(uint64_t*)0x7fff001fece0 = v4452;

    // 0x14072732d: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t270;
    *(uint8_t*)0x7fff001fecde = t271;
    *(uint8_t*)0x7fff001fecdd = t272;
    *(uint8_t*)0x7fff001fecdc = t273;
    *(uint8_t*)0x7fff001fecdb = t274;
    *(uint8_t*)0x7fff001fecda = t275;
    *(uint8_t*)0x7fff001fecd9 = t276;
    *(uint64_t*)0x7fff001fecd8 = v4472;

    // 0x140727342: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t277;
    *(uint8_t*)0x7fff001fecd6 = t278;
    *(uint8_t*)0x7fff001fecd5 = t279;
    *(uint8_t*)0x7fff001fecd4 = t280;
    *(uint8_t*)0x7fff001fecd3 = t281;
    *(uint8_t*)0x7fff001fecd2 = t282;
    *(uint8_t*)0x7fff001fecd1 = t283;
    *(uint64_t*)0x7fff001fecd0 = v4489;

    // 0x140727353: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t284;
    *(uint8_t*)0x7fff001fecce = t285;
    *(uint8_t*)0x7fff001feccd = t286;
    *(uint8_t*)0x7fff001feccc = t287;
    *(uint8_t*)0x7fff001feccb = t288;
    *(uint8_t*)0x7fff001fecca = t289;
    *(uint8_t*)0x7fff001fecc9 = t290;
    *(uint64_t*)0x7fff001fecc8 = v4512;

    // 0x14072735d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x1;
    *(uint8_t*)0x7fff001fed86 = 0x29;
    *(uint8_t*)0x7fff001fed85 = 0x84;
    *(uint8_t*)0x7fff001fed84 = 0xb0;
    *(uint8_t*)0x7fff001fed83 = 0xee;
    *(uint8_t*)0x7fff001fed82 = 0x68;
    *(uint8_t*)0x7fff001fed81 = 0xfa;
    *(uint64_t*)0x7fff001fed80 = v4531;

    // 0x140727368: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4544;

    // 0x140727373: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t291;
    *(uint8_t*)0x7fff001fee0e = t292;
    *(uint8_t*)0x7fff001fee0d = t293;
    *(uint8_t*)0x7fff001fee0c = t294;
    *(uint8_t*)0x7fff001fee0b = t295;
    *(uint8_t*)0x7fff001fee0a = t296;
    *(uint8_t*)0x7fff001fee09 = t297;
    *(uint64_t*)0x7fff001fee08 = v4557;

    // 0x14072737b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t298;
    *(uint8_t*)0x7fff001fed36 = t299;
    *(uint8_t*)0x7fff001fed35 = t300;
    *(uint8_t*)0x7fff001fed34 = t301;
    *(uint8_t*)0x7fff001fed33 = t302;
    *(uint8_t*)0x7fff001fed32 = t303;
    *(uint8_t*)0x7fff001fed31 = t304;
    *(uint64_t*)0x7fff001fed30 = v4570;

    // 0x140727386: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4583;

    // 0x140727394: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v4596;

    // 0x1407273a2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t305;
    *(uint8_t*)0x7fff001fed0e = t306;
    *(uint8_t*)0x7fff001fed0d = t307;
    *(uint8_t*)0x7fff001fed0c = t308;
    *(uint8_t*)0x7fff001fed0b = t309;
    *(uint8_t*)0x7fff001fed0a = t310;
    *(uint8_t*)0x7fff001fed09 = t311;
    *(uint64_t*)0x7fff001fed08 = v4609;

    // 0x1407273b7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t312;
    *(uint8_t*)0x7fff001fecee = t313;
    *(uint8_t*)0x7fff001feced = t314;
    *(uint8_t*)0x7fff001fecec = t315;
    *(uint8_t*)0x7fff001feceb = t316;
    *(uint8_t*)0x7fff001fecea = t317;
    *(uint8_t*)0x7fff001fece9 = t318;
    *(uint64_t*)0x7fff001fece8 = v4624;

    // 0x1407273c5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t319;
    *(uint8_t*)0x7fff001fed96 = t320;
    *(uint8_t*)0x7fff001fed95 = t321;
    *(uint8_t*)0x7fff001fed94 = t322;
    *(uint8_t*)0x7fff001fed93 = t323;
    *(uint8_t*)0x7fff001fed92 = t324;
    *(uint8_t*)0x7fff001fed91 = t325;
    *(uint64_t*)0x7fff001fed90 = v4637;

    // 0x1407273f5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x6a;
    *(uint8_t*)0x7fff001fed6e = 0x7a;
    *(uint8_t*)0x7fff001fed6d = 0x40;
    *(uint8_t*)0x7fff001fed6c = 0x2b;
    *(uint8_t*)0x7fff001fed6b = 0x93;
    *(uint8_t*)0x7fff001fed6a = 0x78;
    *(uint8_t*)0x7fff001fed69 = 0x6b;
    *(uint64_t*)0x7fff001fed68 = v4666;

    // 0x1407273ff: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t326;
    *(uint8_t*)0x7fff001fed66 = t327;
    *(uint8_t*)0x7fff001fed65 = t328;
    *(uint8_t*)0x7fff001fed64 = t329;
    *(uint8_t*)0x7fff001fed63 = t330;
    *(uint8_t*)0x7fff001fed62 = t331;
    *(uint8_t*)0x7fff001fed61 = t332;
    *(uint64_t*)0x7fff001fed60 = v4685;

    // 0x14072740a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4704;

    // 0x140727415: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4719;

    // 0x140727437: cmp edi, esi
    *(bytes<0>*)<sym> = 0x54;

    // 0x14072744b: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407274da: mov qword ptr [rdi + rsi], rax
    *(uint64_t*)0x7fff001fec98 = v4907;

    // 0x1407274e2: lea esi, [r8 + 0x13]
    *(bytes<0>*)<sym> = t333;

    // 0x1407274e6: and esi, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x1407274f1: cmp esi, 0x13
    *(bytes<0>*)<sym> = t335;

    // 0x1407274f7: add edi, ecx
    *(bytes<0>*)<sym> = t336;

    // 0x14072750a: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t337;

    // 0x14072751d: movzx ecx, cl
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x140727533: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5137;

    // 0x14072756b: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fec9f = t340;
    *(uint8_t*)0x7fff001fec9e = t341;
    *(uint8_t*)0x7fff001fec9d = t342;
    *(uint8_t*)0x7fff001fec9c = t343;
    *(uint8_t*)0x7fff001fec9b = t344;
    *(uint8_t*)0x7fff001fec9a = t345;
    *(uint8_t*)0x7fff001fec99 = t346;
    *(uint64_t*)0x7fff001fec98 = v5003;

    // 0x14072759f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t347;
    *(uint8_t*)0x7fff001fedbe = t348;
    *(uint8_t*)0x7fff001fedbd = t349;
    *(uint8_t*)0x7fff001fedbc = t350;
    *(uint8_t*)0x7fff001fedbb = t351;
    *(uint8_t*)0x7fff001fedba = t352;
    *(uint8_t*)0x7fff001fedb9 = t353;
    *(uint64_t*)0x7fff001fedb8 = v5256;

    // 0x1407275b3: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fec9f = t347;
    *(uint8_t*)0x7fff001fec9e = t348;
    *(uint8_t*)0x7fff001fec9d = t349;
    *(uint8_t*)0x7fff001fec9c = t350;
    *(uint8_t*)0x7fff001fec9b = t351;
    *(uint8_t*)0x7fff001fec9a = t352;
    *(uint8_t*)0x7fff001fec99 = t353;
    *(uint64_t*)0x7fff001fec98 = v5256;

    // 0x1407275c8: and ecx, r10d
    *(bytes<0>*)<sym> = t354;

    // 0x140727602: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fec9f = t355;
    *(uint8_t*)0x7fff001fec9e = t356;
    *(uint8_t*)0x7fff001fec9d = t357;
    *(uint8_t*)0x7fff001fec9c = t358;
    *(uint8_t*)0x7fff001fec9b = t359;
    *(uint8_t*)0x7fff001fec9a = t360;
    *(uint8_t*)0x7fff001fec99 = t361;
    *(uint64_t*)0x7fff001fec98 = v5323;

    // 0x1407276c7: mov ecx, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x1407276db: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t363;
    *(uint8_t*)0x7fff001fedc6 = t364;
    *(uint8_t*)0x7fff001fedc5 = t365;
    *(uint8_t*)0x7fff001fedc4 = t366;
    *(uint8_t*)0x7fff001fedc3 = t367;
    *(uint8_t*)0x7fff001fedc2 = t368;
    *(uint8_t*)0x7fff001fedc1 = t369;
    *(uint64_t*)0x7fff001fedc0 = v5620;

    // 0x140727700: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x14072772f: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x140727750: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x9d;
    *(uint8_t*)0x7fff001fedd6 = 0xeb;
    *(uint8_t*)0x7fff001fedd5 = 0xfa;
    *(uint8_t*)0x7fff001fedd4 = 0xc1;
    *(uint8_t*)0x7fff001fedd3 = 0x84;
    *(uint8_t*)0x7fff001fedd2 = 0x8d;
    *(uint8_t*)0x7fff001fedd1 = 0x33;
    *(uint64_t*)0x7fff001fedd0 = v5761;

    // 0x140727772: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x140727796: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xaf;
    *(uint8_t*)0x7fff001fedce = 0x6b;
    *(uint8_t*)0x7fff001fedcd = 0xa4;
    *(uint8_t*)0x7fff001fedcc = 0x44;
    *(uint8_t*)0x7fff001fedcb = 0x84;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0xab;
    *(uint64_t*)0x7fff001fedc8 = v5844;

    // 0x1407277b5: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x1407277d6: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xfe;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0xa2;
    *(uint8_t*)0x7fff001feddb = 0x7c;
    *(uint8_t*)0x7fff001fedda = 0x29;
    *(uint8_t*)0x7fff001fedd9 = 0xc7;
    *(uint64_t*)0x7fff001fedd8 = v5927;

    // 0x14072780c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5980;

    // 0x140727843: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x140727857: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5601;

    // 0x140727883: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x1407278a7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x28;
    *(uint8_t*)0x7fff001fedee = 0x27;
    *(uint8_t*)0x7fff001feded = 0x6b;
    *(uint8_t*)0x7fff001fedec = 0xc6;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0x79;
    *(uint8_t*)0x7fff001fede9 = 0x97;
    *(uint64_t*)0x7fff001fede8 = v6153;

    // 0x1407278c9: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x1407278ed: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x6a;
    *(uint8_t*)0x7fff001fede6 = 0x65;
    *(uint8_t*)0x7fff001fede5 = 0x42;
    *(uint8_t*)0x7fff001fede4 = 0xbd;
    *(uint8_t*)0x7fff001fede3 = 0x5e;
    *(uint8_t*)0x7fff001fede2 = 0xf2;
    *(uint8_t*)0x7fff001fede1 = 0xbd;
    *(uint64_t*)0x7fff001fede0 = v6238;

    // 0x14072790f: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x140727930: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x1a;
    *(uint8_t*)0x7fff001fed76 = 0x66;
    *(uint8_t*)0x7fff001fed75 = 0xa7;
    *(uint8_t*)0x7fff001fed74 = 0x9e;
    *(uint8_t*)0x7fff001fed73 = 0x6d;
    *(uint8_t*)0x7fff001fed72 = 0x78;
    *(uint8_t*)0x7fff001fed71 = 0x76;
    *(uint64_t*)0x7fff001fed70 = v6323;

    // 0x140727967: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x14072799a: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6415;

    // 0x140727a36: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t371;
    *(uint8_t*)0x7fff001fee16 = t372;
    *(uint8_t*)0x7fff001fee15 = t373;
    *(uint8_t*)0x7fff001fee14 = t374;
    *(uint8_t*)0x7fff001fee13 = t375;
    *(uint8_t*)0x7fff001fee12 = t376;
    *(uint8_t*)0x7fff001fee11 = t377;
    *(uint64_t*)0x7fff001fee10 = v6652;

    // 0x140727a96: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6714;

    // 0x140727ac6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6572;

    // 0x140727af0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6868;

    // 0x140727b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t378;
    *(uint8_t*)0x7fff001fee0e = t379;
    *(uint8_t*)0x7fff001fee0d = t380;
    *(uint8_t*)0x7fff001fee0c = t381;
    *(uint8_t*)0x7fff001fee0b = t382;
    *(uint8_t*)0x7fff001fee0a = t383;
    *(uint8_t*)0x7fff001fee09 = t384;
    *(uint64_t*)0x7fff001fee08 = v6956;

    // 0x140727bf9: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t385;
    *(uint8_t*)0x7fff001fee46 = t386;
    *(uint8_t*)0x7fff001fee45 = t387;
    *(uint8_t*)0x7fff001fee44 = t388;
    *(uint8_t*)0x7fff001fee43 = t389;
    *(uint8_t*)0x7fff001fee42 = t390;
    *(uint8_t*)0x7fff001fee41 = t391;
    *(uint64_t*)0x7fff001fee40 = v7173;

    // 0x140727bfc: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t392;
    *(uint8_t*)0x7fff001fee4e = t393;
    *(uint8_t*)0x7fff001fee4d = t394;
    *(uint8_t*)0x7fff001fee4c = t395;
    *(uint8_t*)0x7fff001fee4b = t396;
    *(uint8_t*)0x7fff001fee4a = t397;
    *(uint8_t*)0x7fff001fee49 = t398;
    *(uint64_t*)0x7fff001fee48 = v6850;

    // 0x140727c04: mov qword ptr [r9 + 0x10], rcx
    *(uint64_t*)0x7fff001fee50 = v7197;

    // 0x140727c08: mov qword ptr [r9 + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v6894;

    // 0x140727c10: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t399;
    *(uint8_t*)0x7fff001fee76 = t400;
    *(uint8_t*)0x7fff001fee75 = t401;
    *(uint8_t*)0x7fff001fee74 = t402;
    *(uint8_t*)0x7fff001fee73 = t403;
    *(uint8_t*)0x7fff001fee72 = t404;
    *(uint8_t*)0x7fff001fee71 = t405;
    *(uint64_t*)0x7fff001fee70 = v7221;

    // 0x140727c14: mov qword ptr [r9 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t406;
    *(uint8_t*)0x7fff001fee96 = t407;
    *(uint8_t*)0x7fff001fee95 = t408;
    *(uint8_t*)0x7fff001fee94 = t409;
    *(uint8_t*)0x7fff001fee93 = t410;
    *(uint8_t*)0x7fff001fee92 = t411;
    *(uint8_t*)0x7fff001fee91 = t412;
    *(uint64_t*)0x7fff001fee90 = v7058;

    // 0x140727c18: mov qword ptr [r9 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7089;

    // 0x140727c1c: mov qword ptr [r9 + 0x58], rax
    *(uint64_t*)0x7fff001fee98 = v7076;

    // 0x140727c45: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v7313;

    // 0x140727c84: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x84;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x62;
    *(uint8_t*)0x7fff001fef34 = 0x1b;
    *(uint8_t*)0x7fff001fef33 = 0x7b;
    *(uint8_t*)0x7fff001fef32 = 0x51;
    *(uint8_t*)0x7fff001fef31 = 0x25;
    *(uint64_t*)0x7fff001fef30 = v7386;

    // 0x140727cd3: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
    *(uint64_t*)0x7fff001fef60 = v7457;

    // 0x140727d1f: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t427;
    *(uint8_t*)0x7fff001fefb6 = t428;
    *(uint8_t*)0x7fff001fefb5 = t429;
    *(uint8_t*)0x7fff001fefb4 = t430;
    *(uint8_t*)0x7fff001fefb3 = t431;
    *(uint8_t*)0x7fff001fefb2 = t432;
    *(uint8_t*)0x7fff001fefb1 = t433;
    *(uint64_t*)0x7fff001fefb0 = v7532;

    // 0x140727d59: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t434;
    *(uint8_t*)0x7fff001fefde = t435;
    *(uint8_t*)0x7fff001fefdd = t436;
    *(uint8_t*)0x7fff001fefdc = t437;
    *(uint8_t*)0x7fff001fefdb = t438;
    *(uint8_t*)0x7fff001fefda = t439;
    *(uint8_t*)0x7fff001fefd9 = t440;
    *(uint64_t*)0x7fff001fefd8 = v7589;

    // 0x140490e17: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x140490e1c;

    // 0x140490e24: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x140490e28;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t441;
    *(uint8_t*)0x7fff001feff6 = t442;
    *(uint8_t*)0x7fff001feff5 = t443;
    *(uint8_t*)0x7fff001feff4 = t444;
    *(uint8_t*)0x7fff001feff3 = t445;
    *(uint8_t*)0x7fff001feff2 = t446;
    *(uint8_t*)0x7fff001feff1 = t447;
    *(uint64_t*)0x7fff001feff0 = v7824;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t448;
    *(uint8_t*)0x7fff001fefee = t449;
    *(uint8_t*)0x7fff001fefed = t450;
    *(uint8_t*)0x7fff001fefec = t451;
    *(uint8_t*)0x7fff001fefeb = t452;
    *(uint8_t*)0x7fff001fefea = t453;
    *(uint8_t*)0x7fff001fefe9 = t454;
    *(uint64_t*)0x7fff001fefe8 = v7800;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t455;
    *(uint8_t*)0x7fff001fefe6 = t456;
    *(uint8_t*)0x7fff001fefe5 = t457;
    *(uint8_t*)0x7fff001fefe4 = t458;
    *(uint8_t*)0x7fff001fefe3 = t459;
    *(uint8_t*)0x7fff001fefe2 = t460;
    *(uint8_t*)0x7fff001fefe1 = t461;
    *(uint64_t*)0x7fff001fefe0 = v7822;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7798;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t462;
    *(uint8_t*)0x7fff001fefd6 = t463;
    *(uint8_t*)0x7fff001fefd5 = t464;
    *(uint8_t*)0x7fff001fefd4 = t465;
    *(uint8_t*)0x7fff001fefd3 = t466;
    *(uint8_t*)0x7fff001fefd2 = t467;
    *(uint8_t*)0x7fff001fefd1 = t468;
    *(uint64_t*)0x7fff001fefd0 = v7808;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t469;
    *(uint8_t*)0x7fff001fefce = t470;
    *(uint8_t*)0x7fff001fefcd = t471;
    *(uint8_t*)0x7fff001fefcc = t472;
    *(uint8_t*)0x7fff001fefcb = t473;
    *(uint8_t*)0x7fff001fefca = t474;
    *(uint8_t*)0x7fff001fefc9 = t475;
    *(uint64_t*)0x7fff001fefc8 = v7840;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t476;
    *(uint8_t*)0x7fff001fefc6 = t477;
    *(uint8_t*)0x7fff001fefc5 = t478;
    *(uint8_t*)0x7fff001fefc4 = t479;
    *(uint8_t*)0x7fff001fefc3 = t480;
    *(uint8_t*)0x7fff001fefc2 = t481;
    *(uint8_t*)0x7fff001fefc1 = t482;
    *(uint64_t*)0x7fff001fefc0 = v7838;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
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

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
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

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t483;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t484;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t485;
    *(uint8_t*)0x7fff001fee96 = t486;
    *(uint8_t*)0x7fff001fee95 = t487;
    *(uint8_t*)0x7fff001fee94 = t488;
    *(uint8_t*)0x7fff001fee93 = t489;
    *(uint8_t*)0x7fff001fee92 = t490;
    *(uint8_t*)0x7fff001fee91 = t491;
    *(uint64_t*)0x7fff001fee90 = v8057;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8159;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t492;
    *(uint8_t*)0x7fff001fee7e = t493;
    *(uint8_t*)0x7fff001fee7d = t494;
    *(uint8_t*)0x7fff001fee7c = t495;
    *(uint8_t*)0x7fff001fee7b = t496;
    *(uint8_t*)0x7fff001fee7a = t497;
    *(uint8_t*)0x7fff001fee79 = t498;
    *(uint64_t*)0x7fff001fee78 = v8118;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8161;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8134;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8155;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
    *(uint64_t*)0x7fff001fee20 = v8055;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
