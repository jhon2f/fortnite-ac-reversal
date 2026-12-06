# Devirtualized pseudocode — chain driver_1404712e7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404712e7` |
| seed | `0x9680b7cd88daf796` |
| insns_emulated | `3683` |
| expected_insns | `1014` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3491a2d40f493e0c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 978 |
| raw mem_writes | 6517 |
| stmts after lifting | 2433 |
| constant-only writes before fold | 1411 |
| constant-only writes after fold  | 1411 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 740 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2458793dee8cab21
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3491a2d40f493e0e
```

## CSE common sub-expressions

```
    t1 = (v3344 ^ v3342)
    t2 = (v3348 * v3342)
    t3 = (v3359 >> 0x3c)
    t4 = (v3368 >> 0x30)
    t5 = zext<?>(v3379)
    t6 = (v3372 >> (zext<64>(extract<7:0>(v3361)) & 0x3f))
    t7 = (v3382 ^ v3355)
    t8 = (v3418 * v3342)
    t9 = (v3431 ^ v3429)
   t10 = (v3433 * v3429)
   t11 = (v3444 >> 0x3c)
   t12 = (v3453 >> 0x30)
   t13 = zext<?>(v3464)
   t14 = (v3457 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
   t15 = (v3467 ^ v3440)
   t16 = (v3474 * v3429)
   t17 = (v3487 ^ v3485)
   t18 = (v3502 * v3485)
   t19 = (v3513 >> 0x3c)
   t20 = (v3522 >> 0x30)
   t21 = zext<?>(v3537)
   t22 = (v3530 >> (zext<64>(extract<7:0>(v3515)) & 0x3f))
   t23 = (v3540 ^ v3509)
   t24 = (v3489 ^ v3554)
   t25 = (v3556 * v3554)
   t26 = (v3567 >> 0x3c)
   t27 = (v3576 >> 0x30)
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
   t67 = (v5254 >> 0xc)
   t68 = zext<?>(v5322)
   t69 = (v5556 ^ v5554)
   t70 = (v5558 * v5554)
   t71 = (v5569 >> 0x3c)
   t72 = concat(extract<63:8>(v5565), 0xf0)
   t73 = (v5578 >> 0x30)
   t74 = zext<?>(v5591)
   t75 = (v5584 >> (zext<64>(extract<7:0>(v5571)) & 0x3f))
   t76 = (v5594 ^ v5580)
   t77 = (v5609 * v5554)
   t78 = (v5616 ^ v3425)
   t79 = concat(extract<63:8>(v5580), 0x20)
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
   t92 = (v5993 + v5955)
   t93 = (v6433 - v6440)
   t94 = (v6456 + v6448)
   t95 = (v6527 - v6440)
   t96 = (v6556 - v6440)
   t97 = (v6602 + v6594)
   t98 = (v6440 + v4531)
   t99 = (v6636 + v6628)
  t100 = (v6698 * v6706)
  t101 = (v6723 + v6721)
  t102 = (v6725 - v6673)
  t103 = (v6733 - v6708)
  t104 = (v6764 - v6673)
  t105 = (v6766 - v6708)
  t106 = (v6774 - v6749)
  t107 = (v6708 + v6800)
  t108 = (v6808 + v6749)
  t109 = (v6721 + v6902)
  t110 = (v6902 - v6912)
  t111 = (v6926 - v6912)
  t112 = (v6912 + v6922)
  t113 = (v6928 - v6922)
  t114 = (v6999 - v6673)
  t115 = (v6991 * v6706)
  t116 = (v7001 - v7009)
  t117 = (v7009 + v6800)
  t118 = (v7050 + v7046)
  t119 = (v7106 - v7099)
  t120 = (v7116 + v7108)
  t121 = concat(extract<63:8>(v6706), 0x0)
  t122 = concat(extract<63:8>(v6904), 0x4c)
  t123 = (v7342 + v7334)
  t124 = (v7352 - v7362)
  t125 = (v7362 + v4429)
  t126 = (v7405 | v4357)
  t127 = (v7414 | v7407)
  t128 = (v7416 | v7022)
  t129 = (v7441 * v7439)
  t130 = (v7447 + v7443)
  t131 = (v7449 * v4624)
  t132 = (v7472 * v4472)
  t133 = (v7474 + v7478)
  t134 = (v7488 - v7478)
  t135 = (v7490 + v4489)
  t136 = (v7480 + v7506)
  t137 = (v7518 - v7506)
  t138 = (v7551 - v7553)
  t139 = (v7553 + v4531)
  t140 = (v7573 + v7571)
  t141 = (v7608 * v7610)
  t142 = (v7616 * v7610)
  t143 = (v7622 + v7618)
  t144 = (v7618 - v7632)
  t145 = (v7644 + v7636)
  t146 = (v7666 + v7658)
  t147 = (v7688 + v7680)
  t148 = (v7612 + v4596)
  t149 = (v7702 + v7632)
  t150 = (v7734 + v6652)
  t151 = (v7750 + v7742)
  t152 = (v7930 * v7928)
  t153 = (v7936 >> 0x20)
  t154 = (v7945 >> 0x3c)
  t155 = (v7938 >> (zext<64>(extract<7:0>(v7947)) & 0x3f))
  t156 = (v7954 ^ v7932)
  t157 = (v7963 * v7928)
  t158 = (v7970 ^ v7926)
  t159 = (v7961 << 0xc)
  t160 = (v7981 | v5323)
  t161 = (v7995 * v7974)
  t162 = (v8001 ^ v7926)
  t163 = (v8003 ^ v7997)
  t164 = (v8017 * v7974)
  t165 = (v8023 - v8019)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2050)
  t174 = extract<55:48>(v2050)
  t175 = extract<47:40>(v2050)
  t176 = extract<39:32>(v2050)
  t177 = extract<31:24>(v2050)
  t178 = extract<23:16>(v2050)
  t179 = extract<15:8>(v2050)
  t180 = extract<63:56>(v2054)
  t181 = extract<55:48>(v2054)
  t182 = extract<47:40>(v2054)
  t183 = extract<39:32>(v2054)
  t184 = extract<31:24>(v2054)
  t185 = extract<23:16>(v2054)
  t186 = extract<15:8>(v2054)
  t187 = extract<63:56>(v2058)
  t188 = extract<55:48>(v2058)
  t189 = extract<47:40>(v2058)
  t190 = extract<39:32>(v2058)
  t191 = extract<31:24>(v2058)
  t192 = extract<23:16>(v2058)
  t193 = extract<15:8>(v2058)
  t194 = extract<63:56>(v2056)
  t195 = extract<55:48>(v2056)
  t196 = extract<47:40>(v2056)
  t197 = extract<39:32>(v2056)
  t198 = extract<31:24>(v2056)
  t199 = extract<23:16>(v2056)
  t200 = extract<15:8>(v2056)
  t201 = extract<63:56>(v2051)
  t202 = extract<55:48>(v2051)
  t203 = extract<47:40>(v2051)
  t204 = extract<39:32>(v2051)
  t205 = extract<31:24>(v2051)
  t206 = extract<23:16>(v2051)
  t207 = extract<15:8>(v2051)
  t208 = extract<63:56>(v2053)
  t209 = extract<55:48>(v2053)
  t210 = extract<47:40>(v2053)
  t211 = extract<39:32>(v2053)
  t212 = extract<31:24>(v2053)
  t213 = extract<23:16>(v2053)
  t214 = extract<15:8>(v2053)
  t215 = extract<63:56>(v2055)
  t216 = extract<55:48>(v2055)
  t217 = extract<47:40>(v2055)
  t218 = extract<39:32>(v2055)
  t219 = extract<31:24>(v2055)
  t220 = extract<23:16>(v2055)
  t221 = extract<15:8>(v2055)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v2403)
  t230 = extract<55:48>(v2403)
  t231 = extract<47:40>(v2403)
  t232 = extract<39:32>(v2403)
  t233 = extract<31:24>(v2403)
  t234 = extract<23:16>(v2403)
  t235 = extract<15:8>(v2403)
  t236 = extract<63:56>(v2059)
  t237 = extract<55:48>(v2059)
  t238 = extract<47:40>(v2059)
  t239 = extract<39:32>(v2059)
  t240 = extract<31:24>(v2059)
  t241 = extract<23:16>(v2059)
  t242 = extract<15:8>(v2059)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<31:0>(v3361)
  t251 = extract<31:0>(v3446)
  t252 = extract<63:56>(v3346)
  t253 = extract<55:48>(v3346)
  t254 = extract<47:40>(v3346)
  t255 = extract<39:32>(v3346)
  t256 = extract<31:24>(v3346)
  t257 = extract<23:16>(v3346)
  t258 = extract<15:8>(v3346)
  t259 = extract<31:0>(v3515)
  t260 = extract<31:0>(v3569)
  t261 = extract<63:56>(v3425)
  t262 = extract<55:48>(v3425)
  t263 = extract<47:40>(v3425)
  t264 = extract<39:32>(v3425)
  t265 = extract<31:24>(v3425)
  t266 = extract<23:16>(v3425)
  t267 = extract<15:8>(v3425)
  t268 = (v3999 - v4271)
  t269 = (extract<31:0>(v4310) & extract<31:0>(v4384))
  t270 = extract<63:56>(v4387)
  t271 = extract<55:48>(v4387)
  t272 = extract<47:40>(v4387)
  t273 = extract<39:32>(v4387)
  t274 = extract<31:24>(v4386)
  t275 = extract<23:16>(v4386)
  t276 = extract<15:8>(v4386)
  t277 = extract<63:56>(v4452)
  t278 = extract<55:48>(v4452)
  t279 = extract<47:40>(v4452)
  t280 = extract<39:32>(v4452)
  t281 = extract<31:24>(v4452)
  t282 = extract<23:16>(v4452)
  t283 = extract<15:8>(v4452)
  t284 = extract<63:56>(v4472)
  t285 = extract<55:48>(v4472)
  t286 = extract<47:40>(v4472)
  t287 = extract<39:32>(v4472)
  t288 = extract<31:24>(v4472)
  t289 = extract<23:16>(v4472)
  t290 = extract<15:8>(v4472)
  t291 = extract<63:56>(v4489)
  t292 = extract<55:48>(v4489)
  t293 = extract<47:40>(v4489)
  t294 = extract<39:32>(v4489)
  t295 = extract<31:24>(v4489)
  t296 = extract<23:16>(v4489)
  t297 = extract<15:8>(v4489)
  t298 = extract<63:56>(v4512)
  t299 = extract<55:48>(v4512)
  t300 = extract<47:40>(v4512)
  t301 = extract<39:32>(v4512)
  t302 = extract<31:24>(v4512)
  t303 = extract<23:16>(v4512)
  t304 = extract<15:8>(v4512)
  t305 = extract<63:56>(v4557)
  t306 = extract<55:48>(v4557)
  t307 = extract<47:40>(v4557)
  t308 = extract<39:32>(v4557)
  t309 = extract<31:24>(v4557)
  t310 = extract<23:16>(v4557)
  t311 = extract<15:8>(v4557)
  t312 = extract<63:56>(v4570)
  t313 = extract<55:48>(v4570)
  t314 = extract<47:40>(v4570)
  t315 = extract<39:32>(v4570)
  t316 = extract<31:24>(v4570)
  t317 = extract<23:16>(v4570)
  t318 = extract<15:8>(v4570)
  t319 = extract<63:56>(v4609)
  t320 = extract<55:48>(v4609)
  t321 = extract<47:40>(v4609)
  t322 = extract<39:32>(v4609)
  t323 = extract<31:24>(v4609)
  t324 = extract<23:16>(v4609)
  t325 = extract<15:8>(v4609)
  t326 = extract<63:56>(v4624)
  t327 = extract<55:48>(v4624)
  t328 = extract<47:40>(v4624)
  t329 = extract<39:32>(v4624)
  t330 = extract<31:24>(v4624)
  t331 = extract<23:16>(v4624)
  t332 = extract<15:8>(v4624)
  t333 = extract<63:56>(v4637)
  t334 = extract<55:48>(v4637)
  t335 = extract<47:40>(v4637)
  t336 = extract<39:32>(v4637)
  t337 = extract<31:24>(v4637)
  t338 = extract<23:16>(v4637)
  t339 = extract<15:8>(v4637)
  t340 = extract<63:56>(v4685)
  t341 = extract<55:48>(v4685)
  t342 = extract<47:40>(v4685)
  t343 = extract<39:32>(v4685)
  t344 = extract<31:24>(v4685)
  t345 = extract<23:16>(v4685)
  t346 = extract<15:8>(v4685)
  t347 = extract<31:0>((0x13 + v5003))
  t348 = (v5005 & 0xfffffff)
  t349 = (v5008 - 0x13)
  t350 = (extract<31:0>(v5018) + extract<31:0>(v5040))
  t351 = (v5042 & 0xfffffff)
  t352 = ((((v5034 == 1) ? 0x1 : 0x0) & ((v5081 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5069))
  t353 = zext<?>(v5107)
  t354 = extract<63:56>(v5003)
  t355 = extract<55:48>(v5003)
  t356 = extract<47:40>(v5003)
  t357 = extract<39:32>(v5003)
  t358 = extract<31:24>(v5003)
  t359 = extract<23:16>(v5003)
  t360 = extract<15:8>(v5003)
  t361 = extract<63:56>(v5256)
  t362 = extract<55:48>(v5256)
  t363 = extract<47:40>(v5256)
  t364 = extract<39:32>(v5256)
  t365 = extract<31:24>(v5256)
  t366 = extract<23:16>(v5256)
  t367 = extract<15:8>(v5256)
  t368 = (0xfff & extract<31:0>(v4622))
  t369 = extract<63:56>(v5323)
  t370 = extract<55:48>(v5323)
  t371 = extract<47:40>(v5323)
  t372 = extract<39:32>(v5323)
  t373 = extract<31:24>(v5322)
  t374 = extract<23:16>(v5322)
  t375 = extract<15:8>(v5322)
  t376 = extract<31:0>(v5571)
  t377 = extract<63:56>(v5620)
  t378 = extract<55:48>(v5620)
  t379 = extract<47:40>(v5620)
  t380 = extract<39:32>(v5620)
  t381 = extract<31:24>(v5620)
  t382 = extract<23:16>(v5620)
  t383 = extract<15:8>(v5620)
  t384 = extract<31:0>(v5664)
  t385 = extract<63:56>(v6652)
  t386 = extract<55:48>(v6652)
  t387 = extract<47:40>(v6652)
  t388 = extract<39:32>(v6652)
  t389 = extract<31:24>(v6652)
  t390 = extract<23:16>(v6652)
  t391 = extract<15:8>(v6652)
  t392 = extract<63:56>(v6956)
  t393 = extract<55:48>(v6956)
  t394 = extract<47:40>(v6956)
  t395 = extract<39:32>(v6956)
  t396 = extract<31:24>(v6956)
  t397 = extract<23:16>(v6956)
  t398 = extract<15:8>(v6956)
  t399 = extract<63:56>(v7173)
  t400 = extract<55:48>(v7173)
  t401 = extract<47:40>(v7173)
  t402 = extract<39:32>(v7173)
  t403 = extract<31:24>(v7173)
  t404 = extract<23:16>(v7173)
  t405 = extract<15:8>(v7173)
  t406 = extract<63:56>(v6850)
  t407 = extract<55:48>(v6850)
  t408 = extract<47:40>(v6850)
  t409 = extract<39:32>(v6850)
  t410 = extract<31:24>(v6850)
  t411 = extract<23:16>(v6850)
  t412 = extract<15:8>(v6850)
  t413 = extract<63:56>(v7221)
  t414 = extract<55:48>(v7221)
  t415 = extract<47:40>(v7221)
  t416 = extract<39:32>(v7221)
  t417 = extract<31:24>(v7221)
  t418 = extract<23:16>(v7221)
  t419 = extract<15:8>(v7221)
  t420 = extract<63:56>(v7058)
  t421 = extract<55:48>(v7058)
  t422 = extract<47:40>(v7058)
  t423 = extract<39:32>(v7058)
  t424 = extract<31:24>(v7058)
  t425 = extract<23:16>(v7058)
  t426 = extract<15:8>(v7058)
  t427 = extract<63:56>(v7386)
  t428 = extract<55:48>(v7386)
  t429 = extract<47:40>(v7386)
  t430 = extract<39:32>(v7386)
  t431 = extract<31:24>(v7386)
  t432 = extract<23:16>(v7386)
  t433 = extract<15:8>(v7386)
  t434 = extract<63:56>(v7457)
  t435 = extract<55:48>(v7457)
  t436 = extract<47:40>(v7457)
  t437 = extract<39:32>(v7457)
  t438 = extract<31:24>(v7457)
  t439 = extract<23:16>(v7457)
  t440 = extract<15:8>(v7457)
  t441 = extract<63:56>(v7532)
  t442 = extract<55:48>(v7532)
  t443 = extract<47:40>(v7532)
  t444 = extract<39:32>(v7532)
  t445 = extract<31:24>(v7532)
  t446 = extract<23:16>(v7532)
  t447 = extract<15:8>(v7532)
  t448 = extract<63:56>(v7589)
  t449 = extract<55:48>(v7589)
  t450 = extract<47:40>(v7589)
  t451 = extract<39:32>(v7589)
  t452 = extract<31:24>(v7589)
  t453 = extract<23:16>(v7589)
  t454 = extract<15:8>(v7589)
  t455 = extract<63:56>(v7800)
  t456 = extract<55:48>(v7800)
  t457 = extract<47:40>(v7800)
  t458 = extract<39:32>(v7800)
  t459 = extract<31:24>(v7800)
  t460 = extract<23:16>(v7800)
  t461 = extract<15:8>(v7800)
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
  t483 = extract<7:0>(v8019)
  t484 = (0x2 * extract<7:0>(v8019))
  t485 = (0x3 * extract<7:0>(v8019))
  t486 = (0x4 * extract<7:0>(v8019))
  t487 = (0x5 * extract<7:0>(v8019))
  t488 = (0x6 * extract<7:0>(v8019))
  t489 = (0x7 * extract<7:0>(v8019))
  t490 = (0x8 * extract<7:0>(v8019))
  t491 = (0x9 * extract<7:0>(v8019))
  t492 = (0xa * extract<7:0>(v8019))
  t493 = (0xb * extract<7:0>(v8019))
  t494 = (0xc * extract<7:0>(v8019))
  t495 = (0xd * extract<7:0>(v8019))
  t496 = (0xe * extract<7:0>(v8019))
  t497 = (0xf * extract<7:0>(v8019))
  t498 = (0x10 * extract<7:0>(v8019))
  t499 = (0x11 * extract<7:0>(v8019))
  t500 = (0x12 * extract<7:0>(v8019))
  t501 = (0x13 * extract<7:0>(v8019))
  t502 = (0x14 * extract<7:0>(v8019))
  t503 = (0x15 * extract<7:0>(v8019))
  t504 = (0x16 * extract<7:0>(v8019))
  t505 = (0x17 * extract<7:0>(v8019))
  t506 = (0x18 * extract<7:0>(v8019))
  t507 = (0x19 * extract<7:0>(v8019))
  t508 = (0x1a * extract<7:0>(v8019))
  t509 = (0x1b * extract<7:0>(v8019))
  t510 = (0x1c * extract<7:0>(v8019))
  t511 = (0x1d * extract<7:0>(v8019))
  t512 = (0x1e * extract<7:0>(v8019))
  t513 = (0x1f * extract<7:0>(v8019))
  t514 = (0x20 * extract<7:0>(v8019))
  t515 = (0x21 * extract<7:0>(v8019))
  t516 = (0x22 * extract<7:0>(v8019))
  t517 = (0x23 * extract<7:0>(v8019))
  t518 = (0x24 * extract<7:0>(v8019))
  t519 = (0x25 * extract<7:0>(v8019))
  t520 = (0x26 * extract<7:0>(v8019))
  t521 = (0x27 * extract<7:0>(v8019))
  t522 = (0x28 * extract<7:0>(v8019))
  t523 = (0x29 * extract<7:0>(v8019))
  t524 = (0x2a * extract<7:0>(v8019))
  t525 = (0x2b * extract<7:0>(v8019))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414f18d6: mov rax, qword ptr [r12]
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

    // 0x140726eaa: or rax, r14
    rax = v3015;

    // 0x140726eba: xor rdx, r9
    rdx = v3122;

    // 0x140726ec1: mov rax, rdx
    rax = v3131;

    // 0x140726ec8: mov r10, rdx
    r10 = v3131;

    // 0x140726eff: imul rcx, rax
    rcx = v3192;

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

    // 0x140727476: imul rdi, r11
    rdi = v4861;

    // 0x14072747a: mov rsi, r12
    rsi = v3884;

    // 0x140727486: mov r14, qword ptr [rbp - 0x48]
    r14 = v3927;

    // 0x14072749e: mov r9, r8
    r9 = v4407;

    // 0x1407274ae: mov r8, qword ptr [rbp - 0x78]
    r8 = v3042;

    // 0x1407274b5: imul r8, r11
    r8 = v4932;

    // 0x1407274b9: mov r15, qword ptr [rbp - 0x50]
    r15 = v3888;

    // 0x1407274cd: add rsi, rdi
    rsi = v4970;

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

    // 0x140727544: mov rsi, r15
    rsi = v4944;

    // 0x14072755e: add rcx, rdi
    rcx = v5183;

    // 0x14072757c: mov rcx, r15
    rcx = v4944;

    // 0x140727599: mov rdx, r10
    rdx = v4622;

    // 0x14072759c: shr rdx, cl
    rdx = t67;

    // 0x1407275a6: add rsi, rdi
    rsi = v5274;

    // 0x1407275b7: mov rdx, r9
    rdx = v4918;

    // 0x1407275c8: and ecx, r10d
    rcx = t68;

    // 0x1407275d8: mov r12, r9
    r12 = v4918;

    // 0x1407275db: mov rdi, r15
    rdi = v4944;

    // 0x1407275f5: add rsi, r9
    rsi = v5365;

    // 0x140727630: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3292;

    // 0x140727634: imul rsi, rdx
    rsi = v5422;

    // 0x140727638: mov rcx, r15
    rcx = v4944;

    // 0x140727641: mov rdi, rcx
    rdi = v5446;

    // 0x14072765c: add r14, rcx
    r14 = v5474;

    // 0x140727699: imul rdi, rdx
    rdi = v5522;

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

    // 0x140727810: imul rax, rcx
    rax = v5972;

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
    rax = t92;

    // 0x140727986: sub r9, rax
    r9 = t93;

    // 0x140727993: add rdx, r9
    rdx = t94;

    // 0x1407279a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3607;

    // 0x1407279b3: mov rdi, rcx
    rdi = v6492;

    // 0x1407279ba: mov r8, rcx
    r8 = v6492;

    // 0x1407279bd: mov r9, rcx
    r9 = v6492;

    // 0x1407279d5: sub rdi, rax
    rdi = t95;

    // 0x1407279d8: sub rdi, rdx
    rdi = v6529;

    // 0x1407279e9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3262;

    // 0x1407279f8: sub r8, rax
    r8 = t96;

    // 0x1407279fb: sub r8, rdx
    r8 = v6578;

    // 0x1407279fe: sub r8, rdi
    r8 = v6586;

    // 0x140727a0b: add rcx, r8
    rcx = t97;

    // 0x140727a0e: add rax, qword ptr [rbp - 0xb0]
    rax = t98;

    // 0x140727a15: add rax, rdx
    rax = v6612;

    // 0x140727a18: add rax, rdi
    rax = v6620;

    // 0x140727a25: add rsi, rax
    rsi = t99;

    // 0x140727a28: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4116;

    // 0x140727a33: add rsi, rcx
    rsi = v6638;

    // 0x140727a51: mov r8, qword ptr [rbp - 0x40]
    r8 = v2803;

    // 0x140727a69: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4387;

    // 0x140727a70: imul rcx, rbx
    rcx = t100;

    // 0x140727a74: mov r11, qword ptr [rbp - 0x18]
    r11 = v5980;

    // 0x140727a78: or r13, r11
    r13 = v6712;

    // 0x140727a7b: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4666;

    // 0x140727a82: mov rax, qword ptr [rbp - 0xa0]
    rax = v4637;

    // 0x140727a89: add rax, r15
    rax = t101;

    // 0x140727a8c: sub rax, r14
    rax = t102;

    // 0x140727a8f: sub rax, rcx
    rax = t103;

    // 0x140727a92: imul rax, r13
    rax = v6741;

    // 0x140727a9a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4685;

    // 0x140727aa1: sub rsi, r14
    rsi = t104;

    // 0x140727aa4: sub rsi, rcx
    rsi = t105;

    // 0x140727aa7: sub rsi, rax
    rsi = t106;

    // 0x140727aba: add rcx, rdi
    rcx = t107;

    // 0x140727abd: add rcx, rax
    rcx = t108;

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
    r15 = t109;

    // 0x140727b0b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4637;

    // 0x140727b12: sub rax, rdx
    rax = t110;

    // 0x140727b15: imul rax, r13
    rax = v6914;

    // 0x140727b19: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4557;

    // 0x140727b1d: sub rsi, rdx
    rsi = t111;

    // 0x140727b20: add rdx, rax
    rdx = t112;

    // 0x140727b23: sub rsi, rax
    rsi = t113;

    // 0x140727b2a: add rsi, rdx
    rsi = v6936;

    // 0x140727b50: mov rdx, r15
    rdx = v6904;

    // 0x140727b53: sub rdx, r14
    rdx = t114;

    // 0x140727b56: imul rsi, rbx
    rsi = t115;

    // 0x140727b5a: mov r14, r9
    r14 = v6572;

    // 0x140727b5d: or r14, r11
    r14 = v6712;

    // 0x140727b60: or r14, r12
    r14 = v7015;

    // 0x140727b63: mov rax, r14
    rax = v7022;

    // 0x140727b66: or rax, qword ptr [rbp - 0x10]
    rax = v7029;

    // 0x140727b6a: sub rdx, rsi
    rdx = t116;

    // 0x140727b6d: imul rdx, rax
    rdx = v7038;

    // 0x140727b71: add rsi, rdi
    rsi = t117;

    // 0x140727b74: add rsi, rdx
    rsi = t118;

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
    r9 = t119;

    // 0x140727bc2: add r12, r9
    r12 = t120;

    // 0x140727bc5: mov r9, qword ptr [rbp - 0x58]
    r9 = v5927;

    // 0x140727bcd: mov bl, byte ptr [rbp - 1]
    rbx = t121;

    // 0x140727bd0: mov r15b, byte ptr [rbp - 3]
    r15 = t122;

    // 0x140727bd4: or r15b, bl
    r15 = t122;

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
    rax = v6839;

    // 0x140727c42: add rcx, rax
    rcx = v7299;

    // 0x140727c5d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5256;

    // 0x140727c61: add rcx, rax
    rcx = t123;

    // 0x140727c64: add rax, qword ptr [rbp - 0x188]
    rax = v7334;

    // 0x140727c6b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6714;

    // 0x140727c6f: imul rcx, rsi
    rcx = v7344;

    // 0x140727c73: sub rax, rcx
    rax = t124;

    // 0x140727c76: add rcx, qword ptr [rbp - 0x140]
    rcx = t125;

    // 0x140727c81: add rcx, rax
    rcx = v7374;

    // 0x140727c8b: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4328;

    // 0x140727c92: or rcx, qword ptr [rbp - 0x170]
    rcx = t126;

    // 0x140727c99: mov rax, qword ptr [rbp - 0x180]
    rax = v4295;

    // 0x140727ca0: or rax, rcx
    rax = t127;

    // 0x140727ca3: or rax, r14
    rax = t128;

    // 0x140727ca6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6415;

    // 0x140727caa: or rax, rdi
    rax = v7423;

    // 0x140727cad: mov rcx, rax
    rcx = v7432;

    // 0x140727cba: imul rax, rcx
    rax = t129;

    // 0x140727cc8: add rcx, rax
    rcx = t130;

    // 0x140727ccb: imul rcx, qword ptr [rbp - 0x148]
    rcx = t131;

    // 0x140727ce4: imul rax, qword ptr [rbp - 0x158]
    rax = t132;

    // 0x140727cec: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4452;

    // 0x140727cf3: add rax, rdx
    rax = t133;

    // 0x140727cf6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3399;

    // 0x140727cfd: sub rcx, rdx
    rcx = t134;

    // 0x140727d00: add rcx, qword ptr [rbp - 0x160]
    rcx = t135;

    // 0x140727d07: imul rcx, rsi
    rcx = v7498;

    // 0x140727d0b: add rax, rcx
    rax = t136;

    // 0x140727d0e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4512;

    // 0x140727d15: sub rdx, rcx
    rdx = t137;

    // 0x140727d1c: add rdx, rax
    rdx = v7510;

    // 0x140727d30: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5620;

    // 0x140727d34: sub rax, rcx
    rax = t138;

    // 0x140727d37: add rcx, qword ptr [rbp - 0xb0]
    rcx = t139;

    // 0x140727d3e: mov rdx, rcx
    rdx = v7563;

    // 0x140727d4b: add rcx, rdx
    rcx = t140;

    // 0x140727d4e: mov r8, qword ptr [rbp - 0x38]
    r8 = v6572;

    // 0x140727d56: add rcx, rax
    rcx = v7575;

    // 0x140727d6a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4387;

    // 0x140727d71: imul rax, rcx
    rax = t141;

    // 0x140727d7f: imul rdx, rcx
    rdx = t142;

    // 0x140727d8d: add rcx, rdx
    rcx = t143;

    // 0x140727d90: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7624;

    // 0x140727d95: sub rdx, rcx
    rdx = t144;

    // 0x140727da2: add rsi, rdx
    rsi = t145;

    // 0x140727da9: sub rdx, rsi
    rdx = v7636;

    // 0x140727db6: add rdi, rdx
    rdi = t146;

    // 0x140727dbd: sub rdx, rdi
    rdx = v7658;

    // 0x140727dca: add r8, rdx
    r8 = t147;

    // 0x140727dd5: add rax, qword ptr [rbp - 0xe0]
    rax = t148;

    // 0x140727ddc: add rax, rcx
    rax = t149;

    // 0x140727ddf: add rax, rsi
    rax = v7710;

    // 0x140727de2: add rax, rdi
    rax = v7718;

    // 0x140727de5: add rax, r8
    rax = v7726;

    // 0x140727de8: add rax, qword ptr [rbp - 0x20]
    rax = t150;

    // 0x140727df6: add rcx, rax
    rcx = t151;

    // 0x140727df9: mov r12, r9
    r12 = v7171;

    // 0x140727e03: pop rbp
    rbp = v2057;

    // 0x14049023a: mov rsp, r12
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

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7532;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140233e83: mov rdi, r9
    rdi = v7818;

    // 0x140233e86: mov rsi, rdx
    rsi = v7844;

    // 0x140233e89: mov rax, rcx
    rax = v7788;

    // 0x140233e96: mov r9, rcx
    r9 = v7788;

    // 0x140233e99: imul r9, rdx
    r9 = t152;

    // 0x140233e9d: mov r14, r9
    r14 = v7932;

    // 0x140233ea0: shr r14, 0x20
    r14 = t153;

    // 0x140233ea4: mov rcx, r9
    rcx = v7932;

    // 0x140233ea7: shr rcx, 0x3c
    rcx = t154;

    // 0x140233eab: shr r14, cl
    r14 = t155;

    // 0x140233eae: mov rbx, qword ptr [rsp + 0x70]
    rbx = v5256;

    // 0x140233eb3: xor r14, r9
    r14 = t156;

    // 0x140233eb6: imul r14, rdx
    r14 = t157;

    // 0x140233eba: xor r14, rax
    r14 = t158;

    // 0x140233ebd: shl rbx, 0xc
    rbx = t159;

    // 0x140233ec1: or rbx, qword ptr [rsp + 0x78]
    rbx = t160;

    // 0x140233ed0: imul rdx, r14
    rdx = t161;

    // 0x140233ede: xor rcx, rax
    rcx = t162;

    // 0x140233ee1: xor rcx, rdx
    rcx = t163;

    // 0x140233eee: imul rax, r14
    rax = t164;

    // 0x140233ef9: sub r9, rax
    r9 = t165;

    // 0x140233efc: mov rdx, r8
    rdx = v7794;

    // 0x140233eff: mov r8, rbx
    r8 = v7988;

    // 0x140233f02: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t173;
    *(uint8_t*)0x7fff001fee76 = t174;
    *(uint8_t*)0x7fff001fee75 = t175;
    *(uint8_t*)0x7fff001fee74 = t176;
    *(uint8_t*)0x7fff001fee73 = t177;
    *(uint8_t*)0x7fff001fee72 = t178;
    *(uint8_t*)0x7fff001fee71 = t179;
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
    *(uint8_t*)0x7fff001fee97 = t180;
    *(uint8_t*)0x7fff001fee96 = t181;
    *(uint8_t*)0x7fff001fee95 = t182;
    *(uint8_t*)0x7fff001fee94 = t183;
    *(uint8_t*)0x7fff001fee93 = t184;
    *(uint8_t*)0x7fff001fee92 = t185;
    *(uint8_t*)0x7fff001fee91 = t186;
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
    *(uint8_t*)0x7fff001feecf = t187;
    *(uint8_t*)0x7fff001feece = t188;
    *(uint8_t*)0x7fff001feecd = t189;
    *(uint8_t*)0x7fff001feecc = t190;
    *(uint8_t*)0x7fff001feecb = t191;
    *(uint8_t*)0x7fff001feeca = t192;
    *(uint8_t*)0x7fff001feec9 = t193;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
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
    *(uint8_t*)0x7fff001fef2f = t201;
    *(uint8_t*)0x7fff001fef2e = t202;
    *(uint8_t*)0x7fff001fef2d = t203;
    *(uint8_t*)0x7fff001fef2c = t204;
    *(uint8_t*)0x7fff001fef2b = t205;
    *(uint8_t*)0x7fff001fef2a = t206;
    *(uint8_t*)0x7fff001fef29 = t207;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t208;
    *(uint8_t*)0x7fff001fef3e = t209;
    *(uint8_t*)0x7fff001fef3d = t210;
    *(uint8_t*)0x7fff001fef3c = t211;
    *(uint8_t*)0x7fff001fef3b = t212;
    *(uint8_t*)0x7fff001fef3a = t213;
    *(uint8_t*)0x7fff001fef39 = t214;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t215;
    *(uint8_t*)0x7fff001fef46 = t216;
    *(uint8_t*)0x7fff001fef45 = t217;
    *(uint8_t*)0x7fff001fef44 = t218;
    *(uint8_t*)0x7fff001fef43 = t219;
    *(uint8_t*)0x7fff001fef42 = t220;
    *(uint8_t*)0x7fff001fef41 = t221;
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
    *(uint8_t*)0x7fff001fef67 = t222;
    *(uint8_t*)0x7fff001fef66 = t223;
    *(uint8_t*)0x7fff001fef65 = t224;
    *(uint8_t*)0x7fff001fef64 = t225;
    *(uint8_t*)0x7fff001fef63 = t226;
    *(uint8_t*)0x7fff001fef62 = t227;
    *(uint8_t*)0x7fff001fef61 = t228;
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
    *(uint8_t*)0x7fff001fef97 = t229;
    *(uint8_t*)0x7fff001fef96 = t230;
    *(uint8_t*)0x7fff001fef95 = t231;
    *(uint8_t*)0x7fff001fef94 = t232;
    *(uint8_t*)0x7fff001fef93 = t233;
    *(uint8_t*)0x7fff001fef92 = t234;
    *(uint8_t*)0x7fff001fef91 = t235;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t236;
    *(uint8_t*)0x7fff001fef9e = t237;
    *(uint8_t*)0x7fff001fef9d = t238;
    *(uint8_t*)0x7fff001fef9c = t239;
    *(uint8_t*)0x7fff001fef9b = t240;
    *(uint8_t*)0x7fff001fef9a = t241;
    *(uint8_t*)0x7fff001fef99 = t242;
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
    *(uint8_t*)0x7fff001fefb7 = t243;
    *(uint8_t*)0x7fff001fefb6 = t244;
    *(uint8_t*)0x7fff001fefb5 = t245;
    *(uint8_t*)0x7fff001fefb4 = t246;
    *(uint8_t*)0x7fff001fefb3 = t247;
    *(uint8_t*)0x7fff001fefb2 = t248;
    *(uint8_t*)0x7fff001fefb1 = t249;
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

    // 0x1404712fe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414f18e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414f18f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140726d7f: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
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
    *(bytes<0>*)<sym> = 0x0;

    // 0x140726efb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3198;

    // 0x140726f03: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3216;

    // 0x140726f11: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf229169b3c54b2d5;

    // 0x140726f24: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf229169b3c54b2d6;

    // 0x140726f2a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3262;

    // 0x140726f3a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2bb094d771bc7b94;

    // 0x140726f40: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3292;

    // 0x140726f4e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2bb094d771bc7b93;

    // 0x140726f51: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140726f92: mov ecx, eax
    *(bytes<0>*)<sym> = t250;

    // 0x140726fa7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3399;

    // 0x140726fd8: mov ecx, eax
    *(bytes<0>*)<sym> = t251;

    // 0x140726ff4: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t252;
    *(uint8_t*)0x7fff001fedde = t253;
    *(uint8_t*)0x7fff001feddd = t254;
    *(uint8_t*)0x7fff001feddc = t255;
    *(uint8_t*)0x7fff001feddb = t256;
    *(uint8_t*)0x7fff001fedda = t257;
    *(uint8_t*)0x7fff001fedd9 = t258;
    *(uint64_t*)0x7fff001fedd8 = v3346;

    // 0x140727012: mov ecx, eax
    *(bytes<0>*)<sym> = t259;

    // 0x14072703a: mov ecx, eax
    *(bytes<0>*)<sym> = t260;

    // 0x14072706b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xaa;
    *(uint8_t*)0x7fff001fedae = 0x3d;
    *(uint8_t*)0x7fff001fedad = 0x57;
    *(uint8_t*)0x7fff001fedac = 0x9a;
    *(uint8_t*)0x7fff001fedab = 0x3b;
    *(uint8_t*)0x7fff001fedaa = 0xfb;
    *(uint8_t*)0x7fff001feda9 = 0xc8;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x14072709e: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3607;

    // 0x1407270fc: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x54;

    // 0x140727115: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x80;
    *(uint8_t*)0x7fff001fed3e = 0xbf;
    *(uint8_t*)0x7fff001fed3d = 0xa9;
    *(uint8_t*)0x7fff001fed3c = 0x12;
    *(uint8_t*)0x7fff001fed3b = 0x21;
    *(uint8_t*)0x7fff001fed3a = 0xbb;
    *(uint8_t*)0x7fff001fed39 = 0x2e;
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
    *(uint8_t*)0x7fff001fedcf = t261;
    *(uint8_t*)0x7fff001fedce = t262;
    *(uint8_t*)0x7fff001fedcd = t263;
    *(uint8_t*)0x7fff001fedcc = t264;
    *(uint8_t*)0x7fff001fedcb = t265;
    *(uint8_t*)0x7fff001fedca = t266;
    *(uint8_t*)0x7fff001fedc9 = t267;
    *(uint64_t*)0x7fff001fedc8 = v3425;

    // 0x14072717d: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x4c;

    // 0x1407271ca: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x392be1ff59ed5c71;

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
    *(bytes<0>*)<sym> = t268;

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
    *(bytes<0>*)<sym> = t269;

    // 0x1407272d8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t270;
    *(uint8_t*)0x7fff001feda6 = t271;
    *(uint8_t*)0x7fff001feda5 = t272;
    *(uint8_t*)0x7fff001feda4 = t273;
    *(uint8_t*)0x7fff001feda3 = t274;
    *(uint8_t*)0x7fff001feda2 = t275;
    *(uint8_t*)0x7fff001feda1 = t276;
    *(uint64_t*)0x7fff001feda0 = v4387;

    // 0x1407272f3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x6c;
    *(uint8_t*)0x7fff001fecfe = 0x53;
    *(uint8_t*)0x7fff001fecfd = 0xca;
    *(uint8_t*)0x7fff001fecfc = 0xde;
    *(uint8_t*)0x7fff001fecfb = 0x7b;
    *(uint8_t*)0x7fff001fecfa = 0xdc;
    *(uint8_t*)0x7fff001fecf9 = 0x23;
    *(uint64_t*)0x7fff001fecf8 = v4409;

    // 0x140727307: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xb;
    *(uint8_t*)0x7fff001fecf6 = 0x1f;
    *(uint8_t*)0x7fff001fecf5 = 0x7b;
    *(uint8_t*)0x7fff001fecf4 = 0x21;
    *(uint8_t*)0x7fff001fecf3 = 0xbe;
    *(uint8_t*)0x7fff001fecf2 = 0x7f;
    *(uint8_t*)0x7fff001fecf1 = 0x6c;
    *(uint64_t*)0x7fff001fecf0 = v4429;

    // 0x14072731f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t277;
    *(uint8_t*)0x7fff001fece6 = t278;
    *(uint8_t*)0x7fff001fece5 = t279;
    *(uint8_t*)0x7fff001fece4 = t280;
    *(uint8_t*)0x7fff001fece3 = t281;
    *(uint8_t*)0x7fff001fece2 = t282;
    *(uint8_t*)0x7fff001fece1 = t283;
    *(uint64_t*)0x7fff001fece0 = v4452;

    // 0x14072732d: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t284;
    *(uint8_t*)0x7fff001fecde = t285;
    *(uint8_t*)0x7fff001fecdd = t286;
    *(uint8_t*)0x7fff001fecdc = t287;
    *(uint8_t*)0x7fff001fecdb = t288;
    *(uint8_t*)0x7fff001fecda = t289;
    *(uint8_t*)0x7fff001fecd9 = t290;
    *(uint64_t*)0x7fff001fecd8 = v4472;

    // 0x140727342: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t291;
    *(uint8_t*)0x7fff001fecd6 = t292;
    *(uint8_t*)0x7fff001fecd5 = t293;
    *(uint8_t*)0x7fff001fecd4 = t294;
    *(uint8_t*)0x7fff001fecd3 = t295;
    *(uint8_t*)0x7fff001fecd2 = t296;
    *(uint8_t*)0x7fff001fecd1 = t297;
    *(uint64_t*)0x7fff001fecd0 = v4489;

    // 0x140727353: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t298;
    *(uint8_t*)0x7fff001fecce = t299;
    *(uint8_t*)0x7fff001feccd = t300;
    *(uint8_t*)0x7fff001feccc = t301;
    *(uint8_t*)0x7fff001feccb = t302;
    *(uint8_t*)0x7fff001fecca = t303;
    *(uint8_t*)0x7fff001fecc9 = t304;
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
    *(uint8_t*)0x7fff001fee0f = t305;
    *(uint8_t*)0x7fff001fee0e = t306;
    *(uint8_t*)0x7fff001fee0d = t307;
    *(uint8_t*)0x7fff001fee0c = t308;
    *(uint8_t*)0x7fff001fee0b = t309;
    *(uint8_t*)0x7fff001fee0a = t310;
    *(uint8_t*)0x7fff001fee09 = t311;
    *(uint64_t*)0x7fff001fee08 = v4557;

    // 0x14072737b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t312;
    *(uint8_t*)0x7fff001fed36 = t313;
    *(uint8_t*)0x7fff001fed35 = t314;
    *(uint8_t*)0x7fff001fed34 = t315;
    *(uint8_t*)0x7fff001fed33 = t316;
    *(uint8_t*)0x7fff001fed32 = t317;
    *(uint8_t*)0x7fff001fed31 = t318;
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
    *(uint8_t*)0x7fff001fed0f = t319;
    *(uint8_t*)0x7fff001fed0e = t320;
    *(uint8_t*)0x7fff001fed0d = t321;
    *(uint8_t*)0x7fff001fed0c = t322;
    *(uint8_t*)0x7fff001fed0b = t323;
    *(uint8_t*)0x7fff001fed0a = t324;
    *(uint8_t*)0x7fff001fed09 = t325;
    *(uint64_t*)0x7fff001fed08 = v4609;

    // 0x1407273b7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t326;
    *(uint8_t*)0x7fff001fecee = t327;
    *(uint8_t*)0x7fff001feced = t328;
    *(uint8_t*)0x7fff001fecec = t329;
    *(uint8_t*)0x7fff001feceb = t330;
    *(uint8_t*)0x7fff001fecea = t331;
    *(uint8_t*)0x7fff001fece9 = t332;
    *(uint64_t*)0x7fff001fece8 = v4624;

    // 0x1407273c5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t333;
    *(uint8_t*)0x7fff001fed96 = t334;
    *(uint8_t*)0x7fff001fed95 = t335;
    *(uint8_t*)0x7fff001fed94 = t336;
    *(uint8_t*)0x7fff001fed93 = t337;
    *(uint8_t*)0x7fff001fed92 = t338;
    *(uint8_t*)0x7fff001fed91 = t339;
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
    *(uint8_t*)0x7fff001fed67 = t340;
    *(uint8_t*)0x7fff001fed66 = t341;
    *(uint8_t*)0x7fff001fed65 = t342;
    *(uint8_t*)0x7fff001fed64 = t343;
    *(uint8_t*)0x7fff001fed63 = t344;
    *(uint8_t*)0x7fff001fed62 = t345;
    *(uint8_t*)0x7fff001fed61 = t346;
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
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4907;

    // 0x1407274e2: lea esi, [r8 + 0x13]
    *(bytes<0>*)<sym> = t347;

    // 0x1407274e6: and esi, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1407274f1: cmp esi, 0x13
    *(bytes<0>*)<sym> = t349;

    // 0x1407274f7: add edi, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x14072750a: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t351;

    // 0x14072751d: movzx ecx, cl
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x140727533: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5137;

    // 0x14072756b: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff057 = t354;
    *(uint8_t*)0x7fff001ff056 = t355;
    *(uint8_t*)0x7fff001ff055 = t356;
    *(uint8_t*)0x7fff001ff054 = t357;
    *(uint8_t*)0x7fff001ff053 = t358;
    *(uint8_t*)0x7fff001ff052 = t359;
    *(uint8_t*)0x7fff001ff051 = t360;
    *(uint64_t*)0x7fff001ff050 = v5003;

    // 0x14072759f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t361;
    *(uint8_t*)0x7fff001fedbe = t362;
    *(uint8_t*)0x7fff001fedbd = t363;
    *(uint8_t*)0x7fff001fedbc = t364;
    *(uint8_t*)0x7fff001fedbb = t365;
    *(uint8_t*)0x7fff001fedba = t366;
    *(uint8_t*)0x7fff001fedb9 = t367;
    *(uint64_t*)0x7fff001fedb8 = v5256;

    // 0x1407275b3: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff027 = t361;
    *(uint8_t*)0x7fff001ff026 = t362;
    *(uint8_t*)0x7fff001ff025 = t363;
    *(uint8_t*)0x7fff001ff024 = t364;
    *(uint8_t*)0x7fff001ff023 = t365;
    *(uint8_t*)0x7fff001ff022 = t366;
    *(uint8_t*)0x7fff001ff021 = t367;
    *(uint64_t*)0x7fff001ff020 = v5256;

    // 0x1407275c8: and ecx, r10d
    *(bytes<0>*)<sym> = t368;

    // 0x140727602: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001ff02f = t369;
    *(uint8_t*)0x7fff001ff02e = t370;
    *(uint8_t*)0x7fff001ff02d = t371;
    *(uint8_t*)0x7fff001ff02c = t372;
    *(uint8_t*)0x7fff001ff02b = t373;
    *(uint8_t*)0x7fff001ff02a = t374;
    *(uint8_t*)0x7fff001ff029 = t375;
    *(uint64_t*)0x7fff001ff028 = v5323;

    // 0x1407276c7: mov ecx, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x1407276db: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v5620;

    // 0x140727700: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x14072772f: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x140727750: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xa6;
    *(uint8_t*)0x7fff001fedd6 = 0x79;
    *(uint8_t*)0x7fff001fedd5 = 0x31;
    *(uint8_t*)0x7fff001fedd4 = 0x2a;
    *(uint8_t*)0x7fff001fedd3 = 0x11;
    *(uint8_t*)0x7fff001fedd2 = 0x25;
    *(uint8_t*)0x7fff001fedd1 = 0x7f;
    *(uint64_t*)0x7fff001fedd0 = v5761;

    // 0x140727772: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x140727796: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x4a;
    *(uint8_t*)0x7fff001fedce = 0x11;
    *(uint8_t*)0x7fff001fedcd = 0x22;
    *(uint8_t*)0x7fff001fedcc = 0xa6;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0x75;
    *(uint8_t*)0x7fff001fedc9 = 0xb7;
    *(uint64_t*)0x7fff001fedc8 = v5844;

    // 0x1407277b5: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x1407277d6: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x86;
    *(uint8_t*)0x7fff001fedde = 0xb7;
    *(uint8_t*)0x7fff001feddd = 0x9;
    *(uint8_t*)0x7fff001feddc = 0xed;
    *(uint8_t*)0x7fff001feddb = 0x87;
    *(uint8_t*)0x7fff001fedda = 0x3c;
    *(uint8_t*)0x7fff001fedd9 = 0x89;
    *(uint64_t*)0x7fff001fedd8 = v5927;

    // 0x14072780c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5980;

    // 0x140727843: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x140727857: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v5601;

    // 0x140727883: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x1407278a7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xac;
    *(uint8_t*)0x7fff001fedee = 0x6c;
    *(uint8_t*)0x7fff001feded = 0x22;
    *(uint8_t*)0x7fff001fedec = 0x8d;
    *(uint8_t*)0x7fff001fedeb = 0xeb;
    *(uint8_t*)0x7fff001fedea = 0xd4;
    *(uint8_t*)0x7fff001fede9 = 0x3b;
    *(uint64_t*)0x7fff001fede8 = v6153;

    // 0x1407278c9: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x1407278ed: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x34;
    *(uint8_t*)0x7fff001fede6 = 0xa7;
    *(uint8_t*)0x7fff001fede5 = 0xe5;
    *(uint8_t*)0x7fff001fede4 = 0x61;
    *(uint8_t*)0x7fff001fede3 = 0x88;
    *(uint8_t*)0x7fff001fede2 = 0x53;
    *(uint8_t*)0x7fff001fede1 = 0xc5;
    *(uint64_t*)0x7fff001fede0 = v6238;

    // 0x14072790f: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x140727930: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xdb;
    *(uint8_t*)0x7fff001fed76 = 0x23;
    *(uint8_t*)0x7fff001fed75 = 0x82;
    *(uint8_t*)0x7fff001fed74 = 0x51;
    *(uint8_t*)0x7fff001fed73 = 0xf4;
    *(uint8_t*)0x7fff001fed72 = 0x64;
    *(uint8_t*)0x7fff001fed71 = 0x80;
    *(uint64_t*)0x7fff001fed70 = v6323;

    // 0x140727967: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x14072799a: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6415;

    // 0x140727a36: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t389;
    *(uint8_t*)0x7fff001fee12 = t390;
    *(uint8_t*)0x7fff001fee11 = t391;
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
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v6956;

    // 0x140727bf9: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t399;
    *(uint8_t*)0x7fff001fee46 = t400;
    *(uint8_t*)0x7fff001fee45 = t401;
    *(uint8_t*)0x7fff001fee44 = t402;
    *(uint8_t*)0x7fff001fee43 = t403;
    *(uint8_t*)0x7fff001fee42 = t404;
    *(uint8_t*)0x7fff001fee41 = t405;
    *(uint64_t*)0x7fff001fee40 = v7173;

    // 0x140727bfc: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v6850;

    // 0x140727c04: mov qword ptr [r9 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7197;

    // 0x140727c08: mov qword ptr [r9 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6894;

    // 0x140727c10: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v7221;

    // 0x140727c14: mov qword ptr [r9 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7076;

    // 0x140727c45: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7313;

    // 0x140727c84: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v7386;

    // 0x140727cd3: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
    *(uint64_t*)0x7fff001fef60 = v7457;

    // 0x140727d1f: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v7532;

    // 0x140727d59: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t448;
    *(uint8_t*)0x7fff001fefde = t449;
    *(uint8_t*)0x7fff001fefdd = t450;
    *(uint8_t*)0x7fff001fefdc = t451;
    *(uint8_t*)0x7fff001fefdb = t452;
    *(uint8_t*)0x7fff001fefda = t453;
    *(uint8_t*)0x7fff001fefd9 = t454;
    *(uint64_t*)0x7fff001fefd8 = v7589;

    // 0x14049023d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x140490242;

    // 0x14049024a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x14049024e;

    // 0x140233e7a: push r14
    *(uint8_t*)0x7fff001feff7 = t455;
    *(uint8_t*)0x7fff001feff6 = t456;
    *(uint8_t*)0x7fff001feff5 = t457;
    *(uint8_t*)0x7fff001feff4 = t458;
    *(uint8_t*)0x7fff001feff3 = t459;
    *(uint8_t*)0x7fff001feff2 = t460;
    *(uint8_t*)0x7fff001feff1 = t461;
    *(uint64_t*)0x7fff001feff0 = v7800;

    // 0x140233e7c: push rsi
    *(uint8_t*)0x7fff001fefef = t462;
    *(uint8_t*)0x7fff001fefee = t463;
    *(uint8_t*)0x7fff001fefed = t464;
    *(uint8_t*)0x7fff001fefec = t465;
    *(uint8_t*)0x7fff001fefeb = t466;
    *(uint8_t*)0x7fff001fefea = t467;
    *(uint8_t*)0x7fff001fefe9 = t468;
    *(uint64_t*)0x7fff001fefe8 = v7808;

    // 0x140233e7d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t469;
    *(uint8_t*)0x7fff001fefe6 = t470;
    *(uint8_t*)0x7fff001fefe5 = t471;
    *(uint8_t*)0x7fff001fefe4 = t472;
    *(uint8_t*)0x7fff001fefe3 = t473;
    *(uint8_t*)0x7fff001fefe2 = t474;
    *(uint8_t*)0x7fff001fefe1 = t475;
    *(uint64_t*)0x7fff001fefe0 = v7840;

    // 0x140233e7e: push rbx
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v7838;

    // 0x140233f02: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x23;
    *(uint8_t*)0x7fff001fefa9 = 0x3f;
    *(uint64_t*)0x7fff001fefa8 = 0x140233f05;

    // 0x3491a2d40f4929f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x3491a2d40f4929f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x3491a2d40f4929f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x3491a2d40f4929f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x3491a2d40f4929fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x3491a2d40f4929fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x3491a2d40f4929fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x3491a2d40f492a00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x3491a2d40f492a02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x3491a2d40f492a04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x3491a2d40f492a06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x3491a2d40f492a08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x3491a2d40f492a0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x3491a2d40f492a0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x3491a2d40f492a0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x3491a2d40f492a10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x3491a2d40f492a12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x3491a2d40f492a14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x3491a2d40f492a16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x3491a2d40f492a18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x3491a2d40f492a1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x3491a2d40f492a1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x3491a2d40f492a1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x3491a2d40f492a20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x3491a2d40f492a22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x3491a2d40f492a24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x3491a2d40f492a26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x3491a2d40f492a28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x3491a2d40f492a2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x3491a2d40f492a2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x3491a2d40f492a2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x3491a2d40f492a30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x3491a2d40f492a32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x3491a2d40f492a34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x3491a2d40f492a36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x3491a2d40f492a38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x3491a2d40f492a3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x3491a2d40f492a3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x3491a2d40f492a3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x3491a2d40f492a40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x3491a2d40f492a42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x3491a2d40f492a44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x3491a2d40f492a46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;
```
