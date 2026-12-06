# Devirtualized pseudocode — chain adll_18221e195

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221e195` |
| seed | `0x5a62899e49d3acc2` |
| insns_emulated | `987` |
| expected_insns | `896` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 1113 |
| stmts after lifting | 1991 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 527 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xbc17284dd4f41d07
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2909 - v2905)
    t2 = (v3452 - v2805)
    t3 = (v3607 + v2938)
    t4 = (v3614 - v3587)
    t5 = (v3630 + v3622)
    t6 = (v3653 + v3659)
    t7 = (v4077 - v4079)
    t8 = (v4081 - v4032)
    t9 = (v4110 - v4106)
   t10 = (v4126 + v4118)
   t11 = (v4032 + v4079)
   t12 = (v4136 + v4106)
   t13 = (v4244 ^ v4240)
   t14 = (v4246 * v4240)
   t15 = (v4257 >> 0x3c)
   t16 = (v4266 >> 0x20)
   t17 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t18 = (v4275 ^ v4253)
   t19 = (v4292 * v4240)
   t20 = (v4305 ^ v4303)
   t21 = (v4307 * v4303)
   t22 = (v4318 >> 0x3c)
   t23 = (v4327 >> 0x20)
   t24 = (v4329 >> (zext<64>(extract<7:0>(v4320)) & 0x3f))
   t25 = (v4336 ^ v4314)
   t26 = (v4343 * v4303)
   t27 = (v4299 ^ v4350)
   t28 = (v4361 + v4354)
   t29 = (v4373 ^ v4371)
   t30 = (v4375 * v4371)
   t31 = (v4386 >> 0x3c)
   t32 = (v4395 >> 0x20)
   t33 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t34 = (v4404 ^ v4382)
   t35 = (v4411 * v4371)
   t36 = (v4418 ^ v4350)
   t37 = (v4433 ^ v4426)
   t38 = (v4448 ^ v4446)
   t39 = (v4452 * v4446)
   t40 = (v4463 >> 0x3c)
   t41 = (v4472 >> 0x20)
   t42 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t43 = (v4481 ^ v4459)
   t44 = (v4488 * v4446)
   t45 = (v4495 ^ v4350)
   t46 = (v4506 ^ v4499)
   t47 = (v4508 | v4435)
   t48 = concat(0x0, ((v4531 == 1) ? 0x1 : 0x0))
   t49 = (v4537 ^ v4535)
   t50 = (v4539 * v4535)
   t51 = (v4550 >> 0x3c)
   t52 = (v4559 >> 0x20)
   t53 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t54 = (v4568 ^ v4546)
   t55 = (v4588 * v4535)
   t56 = (v4595 ^ v4350)
   t57 = concat(0x0, ((v4614 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4656)
   t59 = (v4363 * v4664)
   t60 = (v4987 - v4970)
   t61 = (v5010 + v4970)
   t62 = (v5136 - v5128)
   t63 = (v5146 + v5138)
   t64 = (v5388 - v5160)
   t65 = (v5593 - v5160)
   t66 = (v5616 + v5608)
   t67 = (v5644 ^ v5640)
   t68 = (v5646 * v5640)
   t69 = (v5657 >> 0x3c)
   t70 = (v5666 >> 0x20)
   t71 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
   t72 = (v5682 - v5632)
   t73 = (v5675 ^ v5653)
   t74 = (v5692 * v5640)
   t75 = (v5705 ^ v5703)
   t76 = (v5707 * v5703)
   t77 = (v5718 >> 0x3c)
   t78 = (v5727 >> 0x20)
   t79 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
   t80 = (v5736 ^ v5714)
   t81 = (v5743 * v5703)
   t82 = (v5699 ^ v5750)
   t83 = (v5763 ^ v5761)
   t84 = (v5765 * v5761)
   t85 = (v5776 >> 0x3c)
   t86 = (v5785 >> 0x20)
   t87 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
   t88 = (v5801 ^ v5754)
   t89 = (v5794 ^ v5772)
   t90 = (v5810 * v5761)
   t91 = (v5817 ^ v5750)
   t92 = (v5828 ^ v5821)
   t93 = (v5830 | v5803)
   t94 = concat(extract<63:8>(v5821), ((v5872 == 1) ? 0x1 : 0x0))
   t95 = (v5878 ^ v5876)
   t96 = (v5880 * v5876)
   t97 = (v5891 >> 0x3c)
   t98 = (v5900 >> 0x20)
   t99 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
  t100 = concat(extract<63:8>(v5821), 0x0)
  t101 = (v5909 ^ v5887)
  t102 = (v5923 * v5876)
  t103 = (v5930 ^ v5750)
  t104 = concat(0x0, ((v5956 == 1) ? 0x1 : 0x0))
  t105 = (v5964 ^ v5962)
  t106 = (v5966 * v5962)
  t107 = (v5977 >> 0x3c)
  t108 = (v5986 >> 0x20)
  t109 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
  t110 = (v5995 ^ v5973)
  t111 = (v6011 * v5962)
  t112 = (v6018 ^ v5750)
  t113 = (v6040 - v5160)
  t114 = (v6074 + v6066)
  t115 = (v5160 + v2792)
  t116 = (v6116 + v6108)
  t117 = (v6169 - v2833)
  t118 = concat(extract<63:8>(v5750), 0x1)
  t119 = (v6234 * v3943)
  t120 = (v6224 - v6236)
  t121 = (v6248 + v6240)
  t122 = concat(extract<63:8>(v6240), 0x0)
  t123 = zext<?>(v6282)
  t124 = (v6292 - v3587)
  t125 = (v6294 + v6302)
  t126 = (v6325 * v6290)
  t127 = (v6333 * v6290)
  t128 = (v6327 * v6312)
  t129 = (v6343 - v6339)
  t130 = (v6385 + v6335)
  t131 = concat(0x0, (0x1 | ((v4513 == 0) ? 0x1 : 0x0)))
  t132 = concat(0x0, ((v4614 == 0) ? 0x1 : 0x0))
  t133 = concat(0x0, (((v4614 == 0) ? 0x1 : 0x0) | ((v4440 == 0) ? 0x1 : 0x0)))
  t134 = concat(0x0, ((((v4614 == 0) ? 0x1 : 0x0) | ((v4440 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4513 == 0) ? 0x1 : 0x0))))
  t135 = zext<?>(v6436)
  t136 = zext<?>(v6441)
  t137 = zext<?>(v6460)
  t138 = (v6470 * v6171)
  t139 = (v6477 + v2833)
  t140 = (v6534 * v6527)
  t141 = (v6542 - v6536)
  t142 = (v6517 - v6536)
  t143 = (v6649 + v6339)
  t144 = (v6659 + v6651)
  t145 = -(v6661)
  t146 = (v6679 - v6651)
  t147 = (v6695 + v6703)
  t148 = (v6651 + v3659)
  t149 = (v6812 - v6814)
  t150 = (v6527 * v6816)
  t151 = (v6828 - v6814)
  t152 = (v6814 + v6824)
  t153 = (v6830 - v6824)
  t154 = (v6816 - v6824)
  t155 = (v6335 - v6937)
  t156 = (v6947 + v6939)
  t157 = (v6971 + v6963)
  t158 = (v7008 - v6236)
  t159 = (v7010 - v7018)
  t160 = (v6236 + v3995)
  t161 = (v7032 + v7018)
  t162 = (v7069 - v7067)
  t163 = (v7079 + v7071)
  t164 = (v7140 + v7132)
  t165 = (v7162 + v7154)
  t166 = (v7184 + v7176)
  t167 = (v6329 + v2992)
  t168 = (v7198 + v6937)
  t169 = (v7254 + v7246)
  t170 = (v7256 + v6141)
  t171 = (v7416 * v7414)
  t172 = (v7422 >> 0x20)
  t173 = (v7431 >> 0x3c)
  t174 = (v7424 >> (zext<64>(extract<7:0>(v7433)) & 0x3f))
  t175 = (v7440 ^ v7418)
  t176 = (v7447 * v7414)
  t177 = (v7454 ^ v7306)
  t178 = (v7465 * v7458)
  t179 = (v7471 ^ v7467)
  t180 = (v7458 * v7488)
  t181 = (v7494 ^ v7490)
  t182 = (v7513 * v7412)
  t183 = extract<127:64>((zext<?>(v7513) * zext<?>(v7412)))
  t184 = extract<63:0>(bvudiv(concat(v7516, v7515), zext<?>(v7316)))
  t185 = extract<63:0>(bvurem(concat(v7516, v7515), zext<?>(v7316)))
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2055)
  t194 = extract<55:48>(v2055)
  t195 = extract<47:40>(v2055)
  t196 = extract<39:32>(v2055)
  t197 = extract<31:24>(v2055)
  t198 = extract<23:16>(v2055)
  t199 = extract<15:8>(v2055)
  t200 = extract<63:56>(v2049)
  t201 = extract<55:48>(v2049)
  t202 = extract<47:40>(v2049)
  t203 = extract<39:32>(v2049)
  t204 = extract<31:24>(v2049)
  t205 = extract<23:16>(v2049)
  t206 = extract<15:8>(v2049)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2820)
  t264 = extract<55:48>(v2820)
  t265 = extract<47:40>(v2820)
  t266 = extract<39:32>(v2820)
  t267 = extract<31:24>(v2820)
  t268 = extract<23:16>(v2820)
  t269 = extract<15:8>(v2820)
  t270 = extract<63:56>(v2833)
  t271 = extract<55:48>(v2833)
  t272 = extract<47:40>(v2833)
  t273 = extract<39:32>(v2833)
  t274 = extract<31:24>(v2833)
  t275 = extract<23:16>(v2833)
  t276 = extract<15:8>(v2833)
  t277 = extract<63:56>(v2846)
  t278 = extract<55:48>(v2846)
  t279 = extract<47:40>(v2846)
  t280 = extract<39:32>(v2846)
  t281 = extract<31:24>(v2846)
  t282 = extract<23:16>(v2846)
  t283 = extract<15:8>(v2846)
  t284 = extract<63:56>(v2925)
  t285 = extract<55:48>(v2925)
  t286 = extract<47:40>(v2925)
  t287 = extract<39:32>(v2925)
  t288 = extract<31:24>(v2925)
  t289 = extract<23:16>(v2925)
  t290 = extract<15:8>(v2925)
  t291 = extract<63:56>(v2938)
  t292 = extract<55:48>(v2938)
  t293 = extract<47:40>(v2938)
  t294 = extract<39:32>(v2938)
  t295 = extract<31:24>(v2938)
  t296 = extract<23:16>(v2938)
  t297 = extract<15:8>(v2938)
  t298 = extract<63:56>(v2951)
  t299 = extract<55:48>(v2951)
  t300 = extract<47:40>(v2951)
  t301 = extract<39:32>(v2951)
  t302 = extract<31:24>(v2951)
  t303 = extract<23:16>(v2951)
  t304 = extract<15:8>(v2951)
  t305 = extract<63:56>(v2964)
  t306 = extract<55:48>(v2964)
  t307 = extract<47:40>(v2964)
  t308 = extract<39:32>(v2964)
  t309 = extract<31:24>(v2964)
  t310 = extract<23:16>(v2964)
  t311 = extract<15:8>(v2964)
  t312 = extract<63:56>(v2977)
  t313 = extract<55:48>(v2977)
  t314 = extract<47:40>(v2977)
  t315 = extract<39:32>(v2977)
  t316 = extract<31:24>(v2977)
  t317 = extract<23:16>(v2977)
  t318 = extract<15:8>(v2977)
  t319 = extract<63:56>(v3632)
  t320 = extract<55:48>(v3632)
  t321 = extract<47:40>(v3632)
  t322 = extract<39:32>(v3632)
  t323 = extract<31:24>(v3632)
  t324 = extract<23:16>(v3632)
  t325 = extract<15:8>(v3632)
  t326 = extract<63:56>(v3678)
  t327 = extract<55:48>(v3678)
  t328 = extract<47:40>(v3678)
  t329 = extract<39:32>(v3678)
  t330 = extract<31:24>(v3678)
  t331 = extract<23:16>(v3678)
  t332 = extract<15:8>(v3678)
  t333 = ((v4440 == 0) ? 0x1 : 0x0)
  t334 = ((v4513 == 0) ? 0x1 : 0x0)
  t335 = (v4599 - v4606)
  t336 = ((v4614 == 0) ? 0x1 : 0x0)
  t337 = (extract<31:0>(v4650) & extract<31:0>(v4533))
  t338 = extract<63:56>(v4657)
  t339 = extract<55:48>(v4657)
  t340 = extract<47:40>(v4657)
  t341 = extract<39:32>(v4657)
  t342 = extract<31:24>(v4656)
  t343 = extract<23:16>(v4656)
  t344 = extract<15:8>(v4656)
  t345 = (v5934 - v5941)
  t346 = extract<63:56>(v6022)
  t347 = extract<55:48>(v6022)
  t348 = extract<47:40>(v6022)
  t349 = extract<39:32>(v6022)
  t350 = extract<31:24>(v6022)
  t351 = extract<23:16>(v6022)
  t352 = extract<15:8>(v6022)
  t353 = extract<63:56>(v6141)
  t354 = extract<55:48>(v6141)
  t355 = extract<47:40>(v6141)
  t356 = extract<39:32>(v6141)
  t357 = extract<31:24>(v6141)
  t358 = extract<23:16>(v6141)
  t359 = extract<15:8>(v6141)
  t360 = (0xd2 & v4656)
  t361 = extract<63:56>(v6304)
  t362 = extract<55:48>(v6304)
  t363 = extract<47:40>(v6304)
  t364 = extract<39:32>(v6304)
  t365 = extract<31:24>(v6304)
  t366 = extract<23:16>(v6304)
  t367 = extract<15:8>(v6304)
  t368 = extract<63:56>(v6355)
  t369 = extract<55:48>(v6355)
  t370 = extract<47:40>(v6355)
  t371 = extract<39:32>(v6355)
  t372 = extract<31:24>(v6355)
  t373 = extract<23:16>(v6355)
  t374 = extract<15:8>(v6355)
  t375 = extract<63:56>(v6370)
  t376 = extract<55:48>(v6370)
  t377 = extract<47:40>(v6370)
  t378 = extract<39:32>(v6370)
  t379 = extract<31:24>(v6370)
  t380 = extract<23:16>(v6370)
  t381 = extract<15:8>(v6370)
  t382 = extract<63:56>(v6395)
  t383 = extract<55:48>(v6395)
  t384 = extract<47:40>(v6395)
  t385 = extract<39:32>(v6395)
  t386 = extract<31:24>(v6395)
  t387 = extract<23:16>(v6395)
  t388 = extract<15:8>(v6395)
  t389 = ((((v4614 == 0) ? 0x1 : 0x0) | ((v4440 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4513 == 0) ? 0x1 : 0x0)))
  t390 = zext<?>(v6435)
  t391 = (0x1 & v6436)
  t392 = (0x1 & v6441)
  t393 = extract<63:56>(v6149)
  t394 = extract<55:48>(v6149)
  t395 = extract<47:40>(v6149)
  t396 = extract<39:32>(v6149)
  t397 = extract<31:24>(v6149)
  t398 = extract<23:16>(v6149)
  t399 = extract<15:8>(v6149)
  t400 = extract<63:56>(v6481)
  t401 = extract<55:48>(v6481)
  t402 = extract<47:40>(v6481)
  t403 = extract<39:32>(v6481)
  t404 = extract<31:24>(v6481)
  t405 = extract<23:16>(v6481)
  t406 = extract<15:8>(v6481)
  t407 = extract<63:56>(v6630)
  t408 = extract<55:48>(v6630)
  t409 = extract<47:40>(v6630)
  t410 = extract<39:32>(v6630)
  t411 = extract<31:24>(v6630)
  t412 = extract<23:16>(v6630)
  t413 = extract<15:8>(v6630)
  t414 = extract<63:56>(v6793)
  t415 = extract<55:48>(v6793)
  t416 = extract<47:40>(v6793)
  t417 = extract<39:32>(v6793)
  t418 = extract<31:24>(v6793)
  t419 = extract<23:16>(v6793)
  t420 = extract<15:8>(v6793)
  t421 = extract<63:56>(v6918)
  t422 = extract<55:48>(v6918)
  t423 = extract<47:40>(v6918)
  t424 = extract<39:32>(v6918)
  t425 = extract<31:24>(v6918)
  t426 = extract<23:16>(v6918)
  t427 = extract<15:8>(v6918)
  t428 = extract<63:56>(v7048)
  t429 = extract<55:48>(v7048)
  t430 = extract<47:40>(v7048)
  t431 = extract<39:32>(v7048)
  t432 = extract<31:24>(v7048)
  t433 = extract<23:16>(v7048)
  t434 = extract<15:8>(v7048)
  t435 = extract<63:56>(v7342)
  t436 = extract<55:48>(v7342)
  t437 = extract<47:40>(v7342)
  t438 = extract<39:32>(v7342)
  t439 = extract<31:24>(v7342)
  t440 = extract<23:16>(v7342)
  t441 = extract<15:8>(v7342)
  t442 = extract<63:56>(v7332)
  t443 = extract<55:48>(v7332)
  t444 = extract<47:40>(v7332)
  t445 = extract<39:32>(v7332)
  t446 = extract<31:24>(v7332)
  t447 = extract<23:16>(v7332)
  t448 = extract<15:8>(v7332)
  t449 = extract<63:56>(v7298)
  t450 = extract<55:48>(v7298)
  t451 = extract<47:40>(v7298)
  t452 = extract<39:32>(v7298)
  t453 = extract<31:24>(v7298)
  t454 = extract<23:16>(v7298)
  t455 = extract<15:8>(v7298)
  t456 = (v7354 & v7473)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18005b852: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182245e95: mov rbp, rsp
    rbp = v2770;

    // 0x182245e9f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182245ea7: mov rcx, qword ptr [r12 + 8]
    rcx = v2056;

    // 0x182245eb5: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182245ec1: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182245eca: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182245ed3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x182245f03: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x182245f0f: mov rdi, rax
    rdi = v2907;

    // 0x182245f12: mov r15, rax
    r15 = v2907;

    // 0x182245f15: sub rdi, rdx
    rdi = t1;

    // 0x182245f1c: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182245f28: mov r13, qword ptr [r12 + 0x118]
    r13 = v2058;

    // 0x182245f37: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x182245f43: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x182245f4f: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x182245f5e: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x182245f66: mov rsi, qword ptr [r12 + 0x190]
    rsi = v2652;

    // 0x182245f7f: mov rdx, r9
    rdx = v2994;

    // 0x182245f90: mov r11, rdx
    r11 = v3033;

    // 0x182245f97: or rdi, r11
    rdi = v3000;

    // 0x182245f9a: mov r11, r9
    r11 = v2994;

    // 0x182245fc3: or r11, rdx
    r11 = v3092;

    // 0x182245fea: mov rbx, rdi
    rbx = v3146;

    // 0x182245ff4: mov rdx, r9
    rdx = v2994;

    // 0x182246007: mov r14, rdx
    r14 = v3183;

    // 0x18224600e: or r8, r14
    r8 = v3150;

    // 0x182246039: or rdx, r14
    rdx = v3247;

    // 0x182246043: mov rdi, r15
    rdi = v2911;

    // 0x182246049: lea r8, [rdx + r11]
    r8 = v3108;

    // 0x18224604d: sub rdi, rdx
    rdi = v3282;

    // 0x18224608a: imul r11, rbx
    r11 = v3328;

    // 0x182246091: mov r11, qword ptr [rbp - 0x18]
    r11 = v2892;

    // 0x1822460db: imul r8, rbx
    r8 = v3422;

    // 0x1822460e2: mov rdx, r15
    rdx = v2911;

    // 0x1822460e5: sub rdx, rcx
    rdx = t2;

    // 0x18224611a: imul rdi, rbx
    rdi = v3505;

    // 0x18224611e: mov r9, rbx
    r9 = v3148;

    // 0x182246121: mov rdx, r15
    rdx = v2911;

    // 0x182246124: mov rbx, r15
    rbx = v2911;

    // 0x182246147: add rcx, r8
    rcx = v3565;

    // 0x182246168: add rdx, r13
    rdx = t3;

    // 0x18224616b: sub rdx, rdi
    rdx = t4;

    // 0x182246178: add r8, rdx
    r8 = t5;

    // 0x18224617f: mov rdx, r8
    rdx = v3632;

    // 0x182246182: imul rdx, r9
    rdx = v3651;

    // 0x18224619a: add rdx, r8
    rdx = t6;

    // 0x1822461d5: imul r8, r9
    r8 = v3727;

    // 0x1822461d9: mov r14, r9
    r14 = v3517;

    // 0x182246213: mov r9, rdi
    r9 = v3797;

    // 0x18224622a: sub rcx, rdx
    rcx = v3821;

    // 0x182246244: add r8, rdx
    r8 = v3847;

    // 0x18224624b: add r8, rdi
    r8 = v3866;

    // 0x182246293: imul r9, r14
    r9 = v3914;

    // 0x182246297: mov r15, r14
    r15 = v3739;

    // 0x18224629e: mov rax, rcx
    rax = v3943;

    // 0x1822462bf: add r9, rax
    r9 = v4014;

    // 0x1822462f0: mov rax, rbx
    rax = v3521;

    // 0x1822462f3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2846;

    // 0x1822462f7: sub rax, rdi
    rax = t7;

    // 0x182246301: mov r12, r11
    r12 = v3366;

    // 0x182246308: imul rcx, r15
    rcx = v4069;

    // 0x18224630c: sub rax, r14
    rax = t8;

    // 0x18224630f: sub rax, rcx
    rax = t9;

    // 0x18224631c: add rdx, rax
    rdx = t10;

    // 0x18224631f: add r14, rdi
    r14 = t11;

    // 0x182246322: add r14, rcx
    r14 = t12;

    // 0x182246329: add r14, rdx
    r14 = v4144;

    // 0x18224632c: mov rax, rsi
    rax = v2992;

    // 0x182246332: mov r15, rbx
    r15 = v3521;

    // 0x182246366: add r15, rdx
    r15 = v4174;

    // 0x182246369: sub rdi, rdx
    rdi = v4212;

    // 0x182246376: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2951;

    // 0x18224637a: mov r11, rsi
    r11 = v4242;

    // 0x18224637d: xor r11, rdx
    r11 = t13;

    // 0x182246380: imul r11, rdx
    r11 = t14;

    // 0x182246384: mov rcx, r11
    rcx = v4253;

    // 0x182246387: shr rcx, 0x3c
    rcx = t15;

    // 0x18224638b: mov rax, r11
    rax = v4253;

    // 0x18224638e: shr rax, 0x20
    rax = t16;

    // 0x182246392: shr rax, cl
    rax = t17;

    // 0x1822463a2: xor rax, r11
    rax = t18;

    // 0x1822463a5: imul rax, rdx
    rax = t19;

    // 0x1822463b3: mov rdi, rsi
    rdi = v4242;

    // 0x1822463b6: xor rdi, rdx
    rdi = t20;

    // 0x1822463b9: imul rdi, rdx
    rdi = t21;

    // 0x1822463bd: mov rcx, rdi
    rcx = v4314;

    // 0x1822463c0: shr rcx, 0x3c
    rcx = t22;

    // 0x1822463c4: mov r11, rdi
    r11 = v4314;

    // 0x1822463c7: shr r11, 0x20
    r11 = t23;

    // 0x1822463cb: shr r11, cl
    r11 = t24;

    // 0x1822463ce: xor r11, rdi
    r11 = t25;

    // 0x1822463d1: imul r11, rdx
    r11 = t26;

    // 0x1822463d5: xor rax, r11
    rax = t27;

    // 0x1822463e2: add rbx, rax
    rbx = t28;

    // 0x1822463ef: mov rax, rsi
    rax = v4242;

    // 0x1822463f2: xor rax, rdi
    rax = t29;

    // 0x1822463f5: imul rax, rdi
    rax = t30;

    // 0x1822463f9: mov rcx, rax
    rcx = v4382;

    // 0x1822463fc: shr rcx, 0x3c
    rcx = t31;

    // 0x182246400: mov rdx, rax
    rdx = v4382;

    // 0x182246403: shr rdx, 0x20
    rdx = t32;

    // 0x182246407: shr rdx, cl
    rdx = t33;

    // 0x18224640a: xor rdx, rax
    rdx = t34;

    // 0x18224640d: imul rdx, rdi
    rdx = t35;

    // 0x182246416: xor rdx, r11
    rdx = t36;

    // 0x182246423: xor rdi, rdx
    rdi = t37;

    // 0x182246434: mov rax, rsi
    rax = v4242;

    // 0x182246437: mov r10, rsi
    r10 = v4242;

    // 0x18224643a: xor rax, rdx
    rax = t38;

    // 0x18224643d: imul rax, rdx
    rax = t39;

    // 0x182246441: mov rcx, rax
    rcx = v4459;

    // 0x182246444: shr rcx, 0x3c
    rcx = t40;

    // 0x182246448: mov rsi, rax
    rsi = v4459;

    // 0x18224644b: shr rsi, 0x20
    rsi = t41;

    // 0x18224644f: shr rsi, cl
    rsi = t42;

    // 0x182246452: xor rsi, rax
    rsi = t43;

    // 0x182246455: imul rsi, rdx
    rsi = t44;

    // 0x182246459: xor rsi, r11
    rsi = t45;

    // 0x182246466: xor rax, rsi
    rax = t46;

    // 0x18224646f: or rax, rdi
    rax = t47;

    // 0x182246472: sete dl
    rdx = t48;

    // 0x18224647f: mov rsi, r10
    rsi = v4450;

    // 0x182246482: xor rsi, rax
    rsi = t49;

    // 0x182246485: imul rsi, rax
    rsi = t50;

    // 0x182246489: mov rcx, rsi
    rcx = v4546;

    // 0x18224648c: shr rcx, 0x3c
    rcx = t51;

    // 0x182246490: mov rdi, rsi
    rdi = v4546;

    // 0x182246493: shr rdi, 0x20
    rdi = t52;

    // 0x182246497: shr rdi, cl
    rdi = t53;

    // 0x1822464a8: xor rdi, rsi
    rdi = t54;

    // 0x1822464ab: imul rdi, rax
    rdi = t55;

    // 0x1822464af: xor rdi, r11
    rdi = t56;

    // 0x1822464bf: mov rax, qword ptr [rbp - 0x10]
    rax = v2846;

    // 0x1822464c3: mov rax, qword ptr [r12 + rax]
    rax = v3444;

    // 0x1822464ed: sete al
    rax = t57;

    // 0x1822464f4: and eax, edx
    rax = t58;

    // 0x1822464f6: mov r14, rax
    r14 = v4657;

    // 0x18224650a: mov r9, qword ptr [rbp - 0x28]
    r9 = v2807;

    // 0x18224650e: mov rsi, r9
    rsi = v4679;

    // 0x182246518: mov rcx, rsi
    rcx = v4690;

    // 0x18224651f: mov rdx, rsi
    rdx = v4690;

    // 0x182246536: mov r8, r9
    r8 = v4679;

    // 0x182246540: mov rcx, r8
    rcx = v4737;

    // 0x182246547: mov rsi, r8
    rsi = v4737;

    // 0x182246569: mov rdi, r9
    rdi = v4679;

    // 0x182246573: mov rcx, rdi
    rcx = v4799;

    // 0x18224657a: mov r8, rdi
    r8 = v4799;

    // 0x182246581: shr r8, cl
    r8 = v4814;

    // 0x182246591: mov r13, rcx
    r13 = v4830;

    // 0x1822465c3: mov rdx, r9
    rdx = v4679;

    // 0x1822465c6: mov r12, r9
    r12 = v4679;

    // 0x1822465d0: mov rcx, rdx
    rcx = v4901;

    // 0x1822465d7: mov rdi, rdx
    rdi = v4901;

    // 0x1822465f8: mov rdx, rax
    rdx = v4950;

    // 0x182246602: imul rbx, r14
    rbx = t59;

    // 0x182246606: mov r15, qword ptr [rbp - 0x40]
    r15 = v3739;

    // 0x18224660d: mov r14, qword ptr [rbp - 0x38]
    r14 = v2859;

    // 0x18224661e: sub r8, rbx
    r8 = t60;

    // 0x18224662b: imul r8, rax
    r8 = v4989;

    // 0x18224663a: mov r9, rcx
    r9 = v5035;

    // 0x182246647: mov rdx, r12
    rdx = v4892;

    // 0x182246651: mov rcx, rdx
    rcx = v5050;

    // 0x182246658: mov rdi, rdx
    rdi = v5050;

    // 0x182246662: mov rcx, r9
    rcx = v5037;

    // 0x18224667a: add r8, rbx
    r8 = t61;

    // 0x18224667d: mov rax, rdi
    rax = v5110;

    // 0x182246680: sub rax, r8
    rax = t62;

    // 0x18224668d: add r9, rax
    r9 = t63;

    // 0x182246694: add r9, r8
    r9 = v5128;

    // 0x1822466a1: mov rdi, r11
    rdi = v4646;

    // 0x1822466a4: xor rdi, rax
    rdi = v5168;

    // 0x1822466ab: mov rcx, rdi
    rcx = v5179;

    // 0x1822466b2: mov rsi, rdi
    rsi = v5179;

    // 0x1822466c9: mov rbx, r11
    rbx = v4646;

    // 0x1822466cc: xor rbx, r8
    rbx = v5215;

    // 0x1822466d3: mov rcx, rbx
    rcx = v5226;

    // 0x1822466da: mov rdi, rbx
    rdi = v5226;

    // 0x1822466fc: mov r8, r11
    r8 = v4646;

    // 0x1822466ff: xor r8, rax
    r8 = v5277;

    // 0x182246706: mov rcx, r8
    rcx = v5288;

    // 0x18224670d: mov rbx, r8
    rbx = v5288;

    // 0x182246749: mov r15, qword ptr [rbp - 0x18]
    r15 = v2892;

    // 0x182246753: mov r10, r14
    r10 = v4978;

    // 0x182246760: sub r13, r9
    r13 = t64;

    // 0x182246771: mov rax, rcx
    rax = v5319;

    // 0x182246784: mov r8, r11
    r8 = v4646;

    // 0x18224678e: xor r8, rdi
    r8 = v5426;

    // 0x182246795: mov rcx, r8
    rcx = v5448;

    // 0x18224679c: mov rbx, r8
    rbx = v5448;

    // 0x1822467c5: mov rdx, rcx
    rdx = v5518;

    // 0x1822467d2: mov rbx, r11
    rbx = v4646;

    // 0x1822467d5: xor rbx, rdi
    rbx = v5522;

    // 0x1822467dc: mov rcx, rbx
    rcx = v5533;

    // 0x1822467e3: mov r15, rbx
    r15 = v5533;

    // 0x182246800: sub r15, r9
    r15 = t65;

    // 0x182246803: sub r15, r13
    r15 = v5600;

    // 0x182246810: add rdi, r15
    rdi = t66;

    // 0x18224681b: add rax, r9
    rax = v5160;

    // 0x182246828: mov r11, qword ptr [rbp - 0x20]
    r11 = v2951;

    // 0x18224682c: mov r12, r11
    r12 = v5642;

    // 0x18224682f: xor r12, r15
    r12 = t67;

    // 0x182246832: imul r12, r15
    r12 = t68;

    // 0x182246836: mov rcx, r12
    rcx = v5653;

    // 0x182246839: shr rcx, 0x3c
    rcx = t69;

    // 0x18224683d: mov rbx, r12
    rbx = v5653;

    // 0x182246840: shr rbx, 0x20
    rbx = t70;

    // 0x182246844: shr rbx, cl
    rbx = t71;

    // 0x182246851: sub rsi, rax
    rsi = t72;

    // 0x182246854: xor rbx, r12
    rbx = t73;

    // 0x182246857: imul rbx, r15
    rbx = t74;

    // 0x182246865: mov r12, r11
    r12 = v5642;

    // 0x182246868: xor r12, r15
    r12 = t75;

    // 0x18224686b: imul r12, r15
    r12 = t76;

    // 0x18224686f: mov rcx, r12
    rcx = v5714;

    // 0x182246872: shr rcx, 0x3c
    rcx = t77;

    // 0x182246876: mov rdx, r12
    rdx = v5714;

    // 0x182246879: shr rdx, 0x20
    rdx = t78;

    // 0x18224687d: shr rdx, cl
    rdx = t79;

    // 0x182246880: xor rdx, r12
    rdx = t80;

    // 0x182246883: imul rdx, r15
    rdx = t81;

    // 0x182246887: xor rbx, rdx
    rbx = t82;

    // 0x182246894: mov rax, r11
    rax = v5642;

    // 0x182246897: xor rax, r15
    rax = t83;

    // 0x18224689a: imul rax, r15
    rax = t84;

    // 0x18224689e: mov rcx, rax
    rcx = v5772;

    // 0x1822468a1: shr rcx, 0x3c
    rcx = t85;

    // 0x1822468a5: mov r12, rax
    r12 = v5772;

    // 0x1822468a8: shr r12, 0x20
    r12 = t86;

    // 0x1822468ac: shr r12, cl
    r12 = t87;

    // 0x1822468b9: xor rcx, rbx
    rcx = t88;

    // 0x1822468bc: xor r12, rax
    r12 = t89;

    // 0x1822468bf: imul r12, r15
    r12 = t90;

    // 0x1822468c3: xor r12, rdx
    r12 = t91;

    // 0x1822468d0: xor rax, r12
    rax = t92;

    // 0x1822468d7: mov r14, qword ptr [rbp - 0x30]
    r14 = v3797;

    // 0x1822468ea: or rax, rcx
    rax = t93;

    // 0x1822468ed: sete r12b
    r12 = t94;

    // 0x1822468fb: mov r10, r11
    r10 = v5642;

    // 0x1822468fe: xor r10, rax
    r10 = t95;

    // 0x182246901: imul r10, rax
    r10 = t96;

    // 0x182246905: mov rcx, r10
    rcx = v5887;

    // 0x182246908: shr rcx, 0x3c
    rcx = t97;

    // 0x18224690c: mov r15, r10
    r15 = v5887;

    // 0x18224690f: shr r15, 0x20
    r15 = t98;

    // 0x182246913: shr r15, cl
    r15 = t99;

    // 0x182246916: and r12b, r14b
    r12 = t100;

    // 0x182246919: xor r15, r10
    r15 = t101;

    // 0x18224691c: imul r15, rax
    r15 = t102;

    // 0x182246920: xor r15, rdx
    r15 = t103;

    // 0x182246932: sete cl
    rcx = t104;

    // 0x182246935: mov r14, rcx
    r14 = v5958;

    // 0x182246942: mov r10, r11
    r10 = v5642;

    // 0x182246945: xor r10, rax
    r10 = t105;

    // 0x182246948: imul r10, rax
    r10 = t106;

    // 0x18224694c: mov rcx, r10
    rcx = v5973;

    // 0x18224694f: shr rcx, 0x3c
    rcx = t107;

    // 0x182246953: mov r11, r10
    r11 = v5973;

    // 0x182246956: shr r11, 0x20
    r11 = t108;

    // 0x18224695a: shr r11, cl
    r11 = t109;

    // 0x182246964: xor r11, r10
    r11 = t110;

    // 0x182246967: imul r11, rax
    r11 = t111;

    // 0x18224696b: xor r11, rdx
    r11 = t112;

    // 0x182246972: mov rax, r11
    rax = v6022;

    // 0x182246975: sub rax, r9
    rax = t113;

    // 0x182246978: sub rax, r13
    rax = v6042;

    // 0x18224697b: sub rax, rsi
    rax = v6050;

    // 0x18224697e: sub rax, rdi
    rax = v6058;

    // 0x18224698b: add rcx, rax
    rcx = t114;

    // 0x18224698e: add r9, qword ptr [rbp - 0x78]
    r9 = t115;

    // 0x182246992: add r9, r13
    r9 = v6084;

    // 0x182246995: add r9, rdi
    r9 = v6092;

    // 0x182246998: add r9, rsi
    r9 = v6100;

    // 0x1822469a5: add rax, r9
    rax = t116;

    // 0x1822469b0: add rax, rcx
    rax = v6118;

    // 0x1822469b3: mov r10, rax
    r10 = v6141;

    // 0x1822469c1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2807;

    // 0x1822469c5: sub rdi, qword ptr [rbp - 0x70]
    rdi = t117;

    // 0x1822469c9: or r14, rbx
    r14 = v5850;

    // 0x1822469cc: mov r12, r14
    r12 = v6179;

    // 0x1822469da: mov rax, qword ptr [rbp - 0x98]
    rax = v4950;

    // 0x1822469f3: setne dl
    rdx = t118;

    // 0x1822469f6: mov rax, qword ptr [rbp - 0xf0]
    rax = v3394;

    // 0x182246a04: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4657;

    // 0x182246a0b: mov r14, rcx
    r14 = v6232;

    // 0x182246a0e: imul r14, qword ptr [rbp - 0x60]
    r14 = t119;

    // 0x182246a13: sub rax, r14
    rax = t120;

    // 0x182246a20: add rsi, rax
    rsi = t121;

    // 0x182246a23: mov r15, rsi
    r15 = v6250;

    // 0x182246a2b: mov al, byte ptr [rbp - 0x48]
    rax = t122;

    // 0x182246a2e: or dl, al
    rdx = t118;

    // 0x182246a36: and r9d, ecx
    r9 = t123;

    // 0x182246a39: mov rax, rcx
    rax = v6232;

    // 0x182246a3c: mov r8, qword ptr [rbp - 0x58]
    r8 = v2964;

    // 0x182246a40: sub r8, qword ptr [rbp - 0x68]
    r8 = t124;

    // 0x182246a4e: add r8, rcx
    r8 = t125;

    // 0x182246a51: mov rcx, r8
    rcx = v6304;

    // 0x182246a62: mov r8, rax
    r8 = v6290;

    // 0x182246a65: imul rsi, rax
    rsi = t126;

    // 0x182246a73: imul rbx, rax
    rbx = t127;

    // 0x182246a77: imul r8, rcx
    r8 = t128;

    // 0x182246a7b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3632;

    // 0x182246a7f: sub rcx, r8
    rcx = t129;

    // 0x182246a82: mov rax, qword ptr [rbp - 0xc8]
    rax = v4997;

    // 0x182246a89: imul rcx, rax
    rcx = v6345;

    // 0x182246a91: imul r15, rax
    r15 = v6258;

    // 0x182246aa3: add rcx, rbx
    rcx = t130;

    // 0x182246aa6: imul rcx, rax
    rcx = v6387;

    // 0x182246ab1: or r15b, byte ptr [rbp - 3]
    r15 = t131;

    // 0x182246ab5: mov al, byte ptr [rbp - 2]
    rax = t132;

    // 0x182246ab8: or al, byte ptr [rbp - 4]
    rax = t133;

    // 0x182246abb: or al, r15b
    rax = t134;

    // 0x182246abe: movzx r15d, al
    r15 = t135;

    // 0x182246ac5: and edx, r15d
    rdx = t136;

    // 0x182246ac8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5398;

    // 0x182246acf: or edx, r11d
    rdx = t136;

    // 0x182246ad6: and r15d, edx
    r15 = t137;

    // 0x182246ad9: mov r13, r12
    r13 = v6186;

    // 0x182246adc: or r15, r12
    r15 = v6461;

    // 0x182246adf: imul r15, rdi
    r15 = t138;

    // 0x182246ae3: add r15, qword ptr [rbp - 0x70]
    r15 = t139;

    // 0x182246ae7: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x182246af7: mov rax, qword ptr [rbp - 0x118]
    rax = v2925;

    // 0x182246afe: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4633;

    // 0x182246b05: sub rax, r15
    rax = v6513;

    // 0x182246b08: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5081;

    // 0x182246b0c: or r9d, edi
    r9 = t123;

    // 0x182246b0f: mov rcx, rax
    rcx = v6517;

    // 0x182246b12: imul rcx, r9
    rcx = t140;

    // 0x182246b16: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2938;

    // 0x182246b1d: sub rdx, r15
    rdx = v6540;

    // 0x182246b20: add r15, rcx
    r15 = v6536;

    // 0x182246b23: sub rdx, rcx
    rdx = t141;

    // 0x182246b26: sub rax, rcx
    rax = t142;

    // 0x182246b29: mov rcx, rdx
    rcx = v6558;

    // 0x182246b30: add r15, rcx
    r15 = v6550;

    // 0x182246b33: sub rax, rcx
    rax = v6566;

    // 0x182246b36: sub rdx, rcx
    rdx = v6558;

    // 0x182246b39: mov r10, qword ptr [rbp - 0x18]
    r10 = v5564;

    // 0x182246b41: add r15, rax
    r15 = v6580;

    // 0x182246b44: sub rdx, rax
    rdx = v6596;

    // 0x182246b4b: add rdx, r15
    rdx = v6610;

    // 0x182246b53: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6355;

    // 0x182246b57: add rcx, r8
    rcx = t143;

    // 0x182246b5a: mov rax, qword ptr [rbp - 0x68]
    rax = v3587;

    // 0x182246b5e: add rax, rcx
    rax = t144;

    // 0x182246b61: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4646;

    // 0x182246b68: sub r8, rax
    r8 = t145;

    // 0x182246b6b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6304;

    // 0x182246b6f: sub rdx, rcx
    rdx = t146;

    // 0x182246b72: mov rax, rdx
    rax = v6681;

    // 0x182246b79: sub r8, rax
    r8 = v6671;

    // 0x182246b86: add r8, rdi
    r8 = t147;

    // 0x182246b89: add rcx, qword ptr [rbp - 0x110]
    rcx = t148;

    // 0x182246b90: sub rdx, rax
    rdx = v6681;

    // 0x182246b93: add rcx, rax
    rcx = v6713;

    // 0x182246b96: mov rax, r8
    rax = v6705;

    // 0x182246b99: mov rdi, r11
    rdi = v6449;

    // 0x182246ba0: sub rdx, rax
    rdx = v6721;

    // 0x182246ba3: sub r8, rax
    r8 = v6705;

    // 0x182246ba6: add rcx, rax
    rcx = v6729;

    // 0x182246bad: sub r8, rdx
    r8 = v6753;

    // 0x182246bb0: add rcx, rdx
    rcx = v6761;

    // 0x182246bb7: add rcx, r8
    rcx = v6781;

    // 0x182246bc2: mov r11, qword ptr [rbp - 0x120]
    r11 = v2977;

    // 0x182246bc9: mov rax, qword ptr [rbp - 0xd8]
    rax = v4618;

    // 0x182246bd0: sub r11, rax
    r11 = t149;

    // 0x182246bd3: imul r9, r11
    r9 = t150;

    // 0x182246bd7: mov r8, qword ptr [rbp - 0x128]
    r8 = v2820;

    // 0x182246bde: sub r8, rax
    r8 = t151;

    // 0x182246be1: add rax, r9
    rax = t152;

    // 0x182246be4: sub r8, r9
    r8 = t153;

    // 0x182246be7: sub r11, r9
    r11 = t154;

    // 0x182246bea: mov rdx, r8
    rdx = v6846;

    // 0x182246bf1: mov r9, rdi
    r9 = v6739;

    // 0x182246bf4: add rax, rdx
    rax = v6838;

    // 0x182246bf7: sub r11, rdx
    r11 = v6854;

    // 0x182246bfa: sub r8, rdx
    r8 = v6846;

    // 0x182246c01: add rax, r11
    rax = v6870;

    // 0x182246c04: sub r8, r11
    r8 = v6886;

    // 0x182246c0b: add r8, rax
    r8 = v6898;

    // 0x182246c16: mov r11, qword ptr [rbp - 0x48]
    r11 = v6395;

    // 0x182246c1a: sub rbx, r11
    rbx = t155;

    // 0x182246c27: add rdx, rbx
    rdx = t156;

    // 0x182246c2a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5081;

    // 0x182246c32: sub rbx, rdx
    rbx = v6939;

    // 0x182246c3f: add rdi, rbx
    rdi = t157;

    // 0x182246c42: mov rax, r9
    rax = v6868;

    // 0x182246c49: or rax, rcx
    rax = v6957;

    // 0x182246c4c: or rax, r13
    rax = v6468;

    // 0x182246c4f: or rax, r10
    rax = v6604;

    // 0x182246c52: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3943;

    // 0x182246c56: sub rcx, r14
    rcx = t158;

    // 0x182246c59: mov r8, qword ptr [rbp - 0x28]
    r8 = v6370;

    // 0x182246c5d: sub rcx, r8
    rcx = t159;

    // 0x182246c64: add r14, qword ptr [rbp - 0x100]
    r14 = t160;

    // 0x182246c6b: add r14, r8
    r14 = t161;

    // 0x182246c6e: add r14, rcx
    r14 = v7040;

    // 0x182246c79: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5110;

    // 0x182246c7d: mov r8, qword ptr [rbp - 0x30]
    r8 = v6022;

    // 0x182246c81: sub r8, rcx
    r8 = t162;

    // 0x182246c8e: add rax, r8
    rax = t163;

    // 0x182246ca2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6004;

    // 0x182246caa: add r8, rax
    r8 = v7099;

    // 0x182246cb5: sub rbx, rdi
    rbx = v6963;

    // 0x182246cc2: add rax, rbx
    rax = t164;

    // 0x182246cc9: sub rbx, rax
    rbx = v7132;

    // 0x182246cd6: add r8, rbx
    r8 = t165;

    // 0x182246cde: sub rbx, r8
    rbx = v7154;

    // 0x182246ceb: add r9, rbx
    r9 = t166;

    // 0x182246cf2: add rsi, qword ptr [rbp - 0xf8]
    rsi = t167;

    // 0x182246cf9: add rsi, r11
    rsi = t168;

    // 0x182246cfc: add rsi, rdx
    rsi = v7206;

    // 0x182246cff: add rsi, rdi
    rsi = v7214;

    // 0x182246d02: add rsi, rax
    rsi = v7222;

    // 0x182246d05: add rsi, r8
    rsi = v7230;

    // 0x182246d08: add rsi, r9
    rsi = v7238;

    // 0x182246d15: add rax, rsi
    rax = t169;

    // 0x182246d18: add rax, qword ptr [rbp - 0x80]
    rax = t170;

    // 0x182246d23: pop rbp
    rbp = v2057;

    // 0x182220be7: mov rsp, r12
    rsp = v6489;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6481;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6630;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6793;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6918;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7048;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7352;

    // 0x18005c632: mov rsi, rdx
    rsi = v7306;

    // 0x18005c635: imul rsi, r11
    rsi = t171;

    // 0x18005c639: mov rax, rsi
    rax = v7418;

    // 0x18005c63c: shr rax, 0x20
    rax = t172;

    // 0x18005c640: mov rcx, rsi
    rcx = v7418;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t173;

    // 0x18005c647: shr rax, cl
    rax = t174;

    // 0x18005c64a: xor rax, rsi
    rax = t175;

    // 0x18005c64d: imul rax, r11
    rax = t176;

    // 0x18005c651: xor rax, rdx
    rax = t177;

    // 0x18005c65e: imul rdx, rax
    rdx = t178;

    // 0x18005c66c: xor rcx, rdx
    rcx = t179;

    // 0x18005c67e: imul rax, rdx
    rax = t180;

    // 0x18005c68c: xor rsi, rax
    rsi = t181;

    // 0x18005c68f: mov r11, rcx
    r11 = v7473;

    // 0x18005c697: mov rax, r11
    rax = v7503;

    // 0x18005c69a: mul r10
    rax = t182;
    rdx = t183;

    // 0x18005c69d: div r8
    rax = t184;
    rdx = t185;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t193;
    *(uint8_t*)0x7fff001fee6e = t194;
    *(uint8_t*)0x7fff001fee6d = t195;
    *(uint8_t*)0x7fff001fee6c = t196;
    *(uint8_t*)0x7fff001fee6b = t197;
    *(uint8_t*)0x7fff001fee6a = t198;
    *(uint8_t*)0x7fff001fee69 = t199;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t207;
    *(uint8_t*)0x7fff001fee7e = t208;
    *(uint8_t*)0x7fff001fee7d = t209;
    *(uint8_t*)0x7fff001fee7c = t210;
    *(uint8_t*)0x7fff001fee7b = t211;
    *(uint8_t*)0x7fff001fee7a = t212;
    *(uint8_t*)0x7fff001fee79 = t213;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t221;
    *(uint8_t*)0x7fff001feeae = t222;
    *(uint8_t*)0x7fff001feead = t223;
    *(uint8_t*)0x7fff001feeac = t224;
    *(uint8_t*)0x7fff001feeab = t225;
    *(uint8_t*)0x7fff001feeaa = t226;
    *(uint8_t*)0x7fff001feea9 = t227;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t228;
    *(uint8_t*)0x7fff001fef1e = t229;
    *(uint8_t*)0x7fff001fef1d = t230;
    *(uint8_t*)0x7fff001fef1c = t231;
    *(uint8_t*)0x7fff001fef1b = t232;
    *(uint8_t*)0x7fff001fef1a = t233;
    *(uint8_t*)0x7fff001fef19 = t234;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t235;
    *(uint8_t*)0x7fff001fef5e = t236;
    *(uint8_t*)0x7fff001fef5d = t237;
    *(uint8_t*)0x7fff001fef5c = t238;
    *(uint8_t*)0x7fff001fef5b = t239;
    *(uint8_t*)0x7fff001fef5a = t240;
    *(uint8_t*)0x7fff001fef59 = t241;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t242;
    *(uint8_t*)0x7fff001fef76 = t243;
    *(uint8_t*)0x7fff001fef75 = t244;
    *(uint8_t*)0x7fff001fef74 = t245;
    *(uint8_t*)0x7fff001fef73 = t246;
    *(uint8_t*)0x7fff001fef72 = t247;
    *(uint8_t*)0x7fff001fef71 = t248;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t249;
    *(uint8_t*)0x7fff001fefa6 = t250;
    *(uint8_t*)0x7fff001fefa5 = t251;
    *(uint8_t*)0x7fff001fefa4 = t252;
    *(uint8_t*)0x7fff001fefa3 = t253;
    *(uint8_t*)0x7fff001fefa2 = t254;
    *(uint8_t*)0x7fff001fefa1 = t255;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t256;
    *(uint8_t*)0x7fff001fefae = t257;
    *(uint8_t*)0x7fff001fefad = t258;
    *(uint8_t*)0x7fff001fefac = t259;
    *(uint8_t*)0x7fff001fefab = t260;
    *(uint8_t*)0x7fff001fefaa = t261;
    *(uint8_t*)0x7fff001fefa9 = t262;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221e1ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18005b863: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18005b874: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182245e94: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182245ea3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xe2;
    *(uint8_t*)0x7fff001fedbe = 0x69;
    *(uint8_t*)0x7fff001fedbd = 0x87;
    *(uint8_t*)0x7fff001fedbc = 0x4c;
    *(uint8_t*)0x7fff001fedbb = 0x8b;
    *(uint8_t*)0x7fff001fedba = 0xe1;
    *(uint8_t*)0x7fff001fedb9 = 0x7a;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x182245eb1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x182245eba: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t263;
    *(uint8_t*)0x7fff001fed0e = t264;
    *(uint8_t*)0x7fff001fed0d = t265;
    *(uint8_t*)0x7fff001fed0c = t266;
    *(uint8_t*)0x7fff001fed0b = t267;
    *(uint8_t*)0x7fff001fed0a = t268;
    *(uint8_t*)0x7fff001fed09 = t269;
    *(uint64_t*)0x7fff001fed08 = v2820;

    // 0x182245ec6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t270;
    *(uint8_t*)0x7fff001fedc6 = t271;
    *(uint8_t*)0x7fff001fedc5 = t272;
    *(uint8_t*)0x7fff001fedc4 = t273;
    *(uint8_t*)0x7fff001fedc3 = t274;
    *(uint8_t*)0x7fff001fedc2 = t275;
    *(uint8_t*)0x7fff001fedc1 = t276;
    *(uint64_t*)0x7fff001fedc0 = v2833;

    // 0x182245ecf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x182245ee5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfd9635d182814f47;

    // 0x182245ee8: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x182245ef8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfd9635d182814f48;

    // 0x182245eff: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x182245f21: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t284;
    *(uint8_t*)0x7fff001fed1e = t285;
    *(uint8_t*)0x7fff001fed1d = t286;
    *(uint8_t*)0x7fff001fed1c = t287;
    *(uint8_t*)0x7fff001fed1b = t288;
    *(uint8_t*)0x7fff001fed1a = t289;
    *(uint8_t*)0x7fff001fed19 = t290;
    *(uint64_t*)0x7fff001fed18 = v2925;

    // 0x182245f30: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t291;
    *(uint8_t*)0x7fff001fed2e = t292;
    *(uint8_t*)0x7fff001fed2d = t293;
    *(uint8_t*)0x7fff001fed2c = t294;
    *(uint8_t*)0x7fff001fed2b = t295;
    *(uint8_t*)0x7fff001fed2a = t296;
    *(uint8_t*)0x7fff001fed29 = t297;
    *(uint64_t*)0x7fff001fed28 = v2938;

    // 0x182245f3f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t298;
    *(uint8_t*)0x7fff001fee16 = t299;
    *(uint8_t*)0x7fff001fee15 = t300;
    *(uint8_t*)0x7fff001fee14 = t301;
    *(uint8_t*)0x7fff001fee13 = t302;
    *(uint8_t*)0x7fff001fee12 = t303;
    *(uint8_t*)0x7fff001fee11 = t304;
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x182245f4b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t305;
    *(uint8_t*)0x7fff001fedde = t306;
    *(uint8_t*)0x7fff001feddd = t307;
    *(uint8_t*)0x7fff001feddc = t308;
    *(uint8_t*)0x7fff001feddb = t309;
    *(uint8_t*)0x7fff001fedda = t310;
    *(uint8_t*)0x7fff001fedd9 = t311;
    *(uint64_t*)0x7fff001fedd8 = v2964;

    // 0x182245f57: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t312;
    *(uint8_t*)0x7fff001fed16 = t313;
    *(uint8_t*)0x7fff001fed15 = t314;
    *(uint8_t*)0x7fff001fed14 = t315;
    *(uint8_t*)0x7fff001fed13 = t316;
    *(uint8_t*)0x7fff001fed12 = t317;
    *(uint8_t*)0x7fff001fed11 = t318;
    *(uint64_t*)0x7fff001fed10 = v2977;

    // 0x182245f88: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182245fa1: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x182245fd0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8d9803e9b2bd8b5;

    // 0x182245fe3: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8d9803e9b2bd8b6;

    // 0x182245ffd: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182246018: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x182246099: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3358;

    // 0x1822460b7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x31;
    *(uint8_t*)0x7fff001fed46 = 0x1f;
    *(uint8_t*)0x7fff001fed45 = 0xa2;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0x2;
    *(uint8_t*)0x7fff001fed42 = 0x26;
    *(uint8_t*)0x7fff001fed41 = 0x6c;
    *(uint64_t*)0x7fff001fed40 = v3394;

    // 0x1822460ec: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7 = 0x23;
    *(uint8_t*)0x6 = 0xaa;
    *(uint8_t*)0x5 = 0xef;
    *(uint8_t*)0x4 = 0x6b;
    *(uint8_t*)0x3 = 0xe;
    *(uint8_t*)0x2 = 0xa6;
    *(uint8_t*)0x1 = 0x68;
    *(uint64_t*)0x0 = v3444;

    // 0x182246157: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x68;
    *(uint8_t*)0x7fff001fedce = 0x63;
    *(uint8_t*)0x7fff001fedcd = 0x7c;
    *(uint8_t*)0x7fff001fedcc = 0x6d;
    *(uint8_t*)0x7fff001fedcb = 0xac;
    *(uint8_t*)0x7fff001fedca = 0x3f;
    *(uint8_t*)0x7fff001fedc9 = 0xa8;
    *(uint64_t*)0x7fff001fedc8 = v3587;

    // 0x18224617b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t319;
    *(uint8_t*)0x7fff001fede6 = t320;
    *(uint8_t*)0x7fff001fede5 = t321;
    *(uint8_t*)0x7fff001fede4 = t322;
    *(uint8_t*)0x7fff001fede3 = t323;
    *(uint8_t*)0x7fff001fede2 = t324;
    *(uint8_t*)0x7fff001fede1 = t325;
    *(uint64_t*)0x7fff001fede0 = v3632;

    // 0x182246193: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x5;
    *(uint8_t*)0x7fff001fed26 = 0xd5;
    *(uint8_t*)0x7fff001fed25 = 0xfd;
    *(uint8_t*)0x7fff001fed24 = 0x3e;
    *(uint8_t*)0x7fff001fed23 = 0xdb;
    *(uint8_t*)0x7fff001fed22 = 0x8;
    *(uint8_t*)0x7fff001fed21 = 0x44;
    *(uint64_t*)0x7fff001fed20 = v3659;

    // 0x1822461a7: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x1821d3a97 = t326;
    *(uint8_t*)0x1821d3a96 = t327;
    *(uint8_t*)0x1821d3a95 = t328;
    *(uint8_t*)0x1821d3a94 = t329;
    *(uint8_t*)0x1821d3a93 = t330;
    *(uint8_t*)0x1821d3a92 = t331;
    *(uint8_t*)0x1821d3a91 = t332;
    *(uint64_t*)0x1821d3a90 = v3678;

    // 0x18224620c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa075b3d3288e7ab4;

    // 0x182246216: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3797;

    // 0x18224623d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xbd;
    *(uint64_t*)0x7fff001fed38 = v2992;

    // 0x18224627b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xc6;
    *(uint8_t*)0x7fff001fed56 = 0xfa;
    *(uint8_t*)0x7fff001fed55 = 0x3f;
    *(uint8_t*)0x7fff001fed54 = 0x48;
    *(uint8_t*)0x7fff001fed53 = 0x17;
    *(uint8_t*)0x7fff001fed52 = 0xcc;
    *(uint8_t*)0x7fff001fed51 = 0x35;
    *(uint64_t*)0x7fff001fed50 = v3888;

    // 0x18224628f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x5;
    *(uint8_t*)0x7fff001fedd6 = 0x19;
    *(uint8_t*)0x7fff001fedd5 = 0xfc;
    *(uint8_t*)0x7fff001fedd4 = 0xc1;
    *(uint8_t*)0x7fff001fedd3 = 0xcb;
    *(uint8_t*)0x7fff001fedd2 = 0xb4;
    *(uint8_t*)0x7fff001fedd1 = 0xe;
    *(uint64_t*)0x7fff001fedd0 = v3943;

    // 0x18224629a: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3739;

    // 0x1822462b5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xfa;
    *(uint8_t*)0x7fff001fed36 = 0xe6;
    *(uint8_t*)0x7fff001fed35 = 0x3;
    *(uint8_t*)0x7fff001fed34 = 0x3e;
    *(uint8_t*)0x7fff001fed33 = 0x34;
    *(uint8_t*)0x7fff001fed32 = 0x4b;
    *(uint8_t*)0x7fff001fed31 = 0xf1;
    *(uint64_t*)0x7fff001fed30 = v3995;

    // 0x1822462dc: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2859;

    // 0x1822462fa: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x182246426: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t333;
    *(uint8_t*)0x7fff001fee2c = t333;

    // 0x182246469: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t334;
    *(uint8_t*)0x7fff001fee2d = t334;

    // 0x1822464a4: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x1821d3a9f = 0x0;
    *(uint8_t*)0x1821d3a9e = 0x0;
    *(uint8_t*)0x1821d3a9d = 0x0;
    *(uint8_t*)0x1821d3a9c = 0x0;
    *(uint8_t*)0x1821d3a9b = 0x22;
    *(uint8_t*)0x1821d3a9a = 0x11;
    *(uint8_t*)0x1821d3a99 = 0x5d;
    *(uint64_t*)0x1821d3a98 = v4022;

    // 0x1822464bc: cmp rdi, rax
    *(bytes<0>*)<sym> = t335;

    // 0x1822464c7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x23;
    *(uint8_t*)0x7fff001fed5e = 0xaa;
    *(uint8_t*)0x7fff001fed5d = 0xef;
    *(uint8_t*)0x7fff001fed5c = 0x6b;
    *(uint8_t*)0x7fff001fed5b = 0xe;
    *(uint8_t*)0x7fff001fed5a = 0xa6;
    *(uint8_t*)0x7fff001fed59 = 0x68;
    *(uint64_t*)0x7fff001fed58 = v4618;

    // 0x1822464dc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4633;

    // 0x1822464f0: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t336;
    *(uint8_t*)0x7fff001fee2e = t336;

    // 0x1822464f4: and eax, edx
    *(bytes<0>*)<sym> = t337;

    // 0x1822464f9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v4657;

    // 0x182246594: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x90;
    *(uint8_t*)0x7fff001fed8e = 0x99;
    *(uint8_t*)0x7fff001fed8d = 0x8b;
    *(uint8_t*)0x7fff001fed8c = 0xad;
    *(uint8_t*)0x7fff001fed8b = 0x87;
    *(uint8_t*)0x7fff001fed8a = 0x1;
    *(uint8_t*)0x7fff001fed89 = 0xc;
    *(uint64_t*)0x7fff001fed88 = v4830;

    // 0x1822465b2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x7;
    *(uint8_t*)0x7fff001fed96 = 0x5f;
    *(uint8_t*)0x7fff001fed95 = 0x87;
    *(uint8_t*)0x7fff001fed94 = 0x3d;
    *(uint8_t*)0x7fff001fed93 = 0xd0;
    *(uint8_t*)0x7fff001fed92 = 0xc5;
    *(uint8_t*)0x7fff001fed91 = 0x30;
    *(uint64_t*)0x7fff001fed90 = v4870;

    // 0x1822465fb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x89;
    *(uint8_t*)0x7fff001fed9e = 0xbe;
    *(uint8_t*)0x7fff001fed9d = 0x67;
    *(uint8_t*)0x7fff001fed9c = 0xcc;
    *(uint8_t*)0x7fff001fed9b = 0x8f;
    *(uint8_t*)0x7fff001fed9a = 0x5c;
    *(uint8_t*)0x7fff001fed99 = 0xd2;
    *(uint64_t*)0x7fff001fed98 = v4950;

    // 0x182246624: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4997;

    // 0x182246668: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5081;

    // 0x182246676: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x3e;
    *(uint8_t*)0x7fff001fedf6 = 0xc4;
    *(uint8_t*)0x7fff001fedf5 = 0x27;
    *(uint8_t*)0x7fff001fedf4 = 0xc1;
    *(uint8_t*)0x7fff001fedf3 = 0x65;
    *(uint8_t*)0x7fff001fedf2 = 0x8c;
    *(uint8_t*)0x7fff001fedf1 = 0xf9;
    *(uint64_t*)0x7fff001fedf0 = v5110;

    // 0x182246724: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x4e;
    *(uint8_t*)0x7fff001fedae = 0xc7;
    *(uint8_t*)0x7fff001fedad = 0xd;
    *(uint8_t*)0x7fff001fedac = 0x4c;
    *(uint8_t*)0x7fff001fedab = 0x51;
    *(uint8_t*)0x7fff001fedaa = 0xcf;
    *(uint8_t*)0x7fff001feda9 = 0xb5;
    *(uint64_t*)0x7fff001feda8 = v5319;

    // 0x182246742: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x92;
    *(uint8_t*)0x7fff001feda6 = 0xb9;
    *(uint8_t*)0x7fff001feda5 = 0x79;
    *(uint8_t*)0x7fff001feda4 = 0x8e;
    *(uint8_t*)0x7fff001feda3 = 0x98;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0x68;
    *(uint64_t*)0x7fff001feda0 = v5357;

    // 0x182246766: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5398;

    // 0x182246787: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4646;

    // 0x1822467f2: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5564;

    // 0x1822468d3: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x2d;

    // 0x1822468e6: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5850;

    // 0x18224692f: cmp r15, rax
    *(bytes<0>*)<sym> = t345;

    // 0x18224696e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t346;
    *(uint8_t*)0x7fff001fee06 = t347;
    *(uint8_t*)0x7fff001fee05 = t348;
    *(uint8_t*)0x7fff001fee04 = t349;
    *(uint8_t*)0x7fff001fee03 = t350;
    *(uint8_t*)0x7fff001fee02 = t351;
    *(uint8_t*)0x7fff001fee01 = t352;
    *(uint64_t*)0x7fff001fee00 = v6022;

    // 0x1822469a8: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6004;

    // 0x1822469b6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t353;
    *(uint8_t*)0x7fff001fedb6 = t354;
    *(uint8_t*)0x7fff001fedb5 = t355;
    *(uint8_t*)0x7fff001fedb4 = t356;
    *(uint8_t*)0x7fff001fedb3 = t357;
    *(uint8_t*)0x7fff001fedb2 = t358;
    *(uint8_t*)0x7fff001fedb1 = t359;
    *(uint64_t*)0x7fff001fedb0 = v6141;

    // 0x182246a36: and r9d, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x182246a54: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t361;
    *(uint8_t*)0x7fff001fedde = t362;
    *(uint8_t*)0x7fff001feddd = t363;
    *(uint8_t*)0x7fff001feddc = t364;
    *(uint8_t*)0x7fff001feddb = t365;
    *(uint8_t*)0x7fff001fedda = t366;
    *(uint8_t*)0x7fff001fedd9 = t367;
    *(uint64_t*)0x7fff001fedd8 = v6304;

    // 0x182246a8d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t368;
    *(uint8_t*)0x7fff001fede6 = t369;
    *(uint8_t*)0x7fff001fede5 = t370;
    *(uint8_t*)0x7fff001fede4 = t371;
    *(uint8_t*)0x7fff001fede3 = t372;
    *(uint8_t*)0x7fff001fede2 = t373;
    *(uint8_t*)0x7fff001fede1 = t374;
    *(uint64_t*)0x7fff001fede0 = v6355;

    // 0x182246a95: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t375;
    *(uint8_t*)0x7fff001fee0e = t376;
    *(uint8_t*)0x7fff001fee0d = t377;
    *(uint8_t*)0x7fff001fee0c = t378;
    *(uint8_t*)0x7fff001fee0b = t379;
    *(uint8_t*)0x7fff001fee0a = t380;
    *(uint8_t*)0x7fff001fee09 = t381;
    *(uint64_t*)0x7fff001fee08 = v6370;

    // 0x182246aaa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t382;
    *(uint8_t*)0x7fff001fedee = t383;
    *(uint8_t*)0x7fff001feded = t384;
    *(uint8_t*)0x7fff001fedec = t385;
    *(uint8_t*)0x7fff001fedeb = t386;
    *(uint8_t*)0x7fff001fedea = t387;
    *(uint8_t*)0x7fff001fede9 = t388;
    *(uint64_t*)0x7fff001fede8 = v6395;

    // 0x182246abe: movzx r15d, al
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x182246ac5: and edx, r15d
    *(bytes<0>*)<sym> = t391;

    // 0x182246ad6: and r15d, edx
    *(bytes<0>*)<sym> = t392;

    // 0x182246aee: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t393;
    *(uint8_t*)0x7fff001fee46 = t394;
    *(uint8_t*)0x7fff001fee45 = t395;
    *(uint8_t*)0x7fff001fee44 = t396;
    *(uint8_t*)0x7fff001fee43 = t397;
    *(uint8_t*)0x7fff001fee42 = t398;
    *(uint8_t*)0x7fff001fee41 = t399;
    *(uint64_t*)0x7fff001fee40 = v6149;

    // 0x182246af2: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v6481;

    // 0x182246b4e: mov qword ptr [r12 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t407;
    *(uint8_t*)0x7fff001feeae = t408;
    *(uint8_t*)0x7fff001feead = t409;
    *(uint8_t*)0x7fff001feeac = t410;
    *(uint8_t*)0x7fff001feeab = t411;
    *(uint8_t*)0x7fff001feeaa = t412;
    *(uint8_t*)0x7fff001feea9 = t413;
    *(uint64_t*)0x7fff001feea8 = v6630;

    // 0x182246bba: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t414;
    *(uint8_t*)0x7fff001fefa6 = t415;
    *(uint8_t*)0x7fff001fefa5 = t416;
    *(uint8_t*)0x7fff001fefa4 = t417;
    *(uint8_t*)0x7fff001fefa3 = t418;
    *(uint8_t*)0x7fff001fefa2 = t419;
    *(uint8_t*)0x7fff001fefa1 = t420;
    *(uint64_t*)0x7fff001fefa0 = v6793;

    // 0x182246c0e: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t421;
    *(uint8_t*)0x7fff001fefae = t422;
    *(uint8_t*)0x7fff001fefad = t423;
    *(uint8_t*)0x7fff001fefac = t424;
    *(uint8_t*)0x7fff001fefab = t425;
    *(uint8_t*)0x7fff001fefaa = t426;
    *(uint8_t*)0x7fff001fefa9 = t427;
    *(uint64_t*)0x7fff001fefa8 = v6918;

    // 0x182246c71: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t428;
    *(uint8_t*)0x7fff001fefce = t429;
    *(uint8_t*)0x7fff001fefcd = t430;
    *(uint8_t*)0x7fff001fefcc = t431;
    *(uint8_t*)0x7fff001fefcb = t432;
    *(uint8_t*)0x7fff001fefca = t433;
    *(uint8_t*)0x7fff001fefc9 = t434;
    *(uint64_t*)0x7fff001fefc8 = v7048;

    // 0x182246cad: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x8e;
    *(uint8_t*)0x7fff001fefde = 0xb1;
    *(uint8_t*)0x7fff001fefdd = 0x14;
    *(uint8_t*)0x7fff001fefdc = 0x9c;
    *(uint8_t*)0x7fff001fefdb = 0x98;
    *(uint8_t*)0x7fff001fefda = 0xfb;
    *(uint8_t*)0x7fff001fefd9 = 0xec;
    *(uint64_t*)0x7fff001fefd8 = v7113;

    // 0x182220bea: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x182220bef;

    // 0x182220bf7: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x182220bfc;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t435;
    *(uint8_t*)0x7fff001feff6 = t436;
    *(uint8_t*)0x7fff001feff5 = t437;
    *(uint8_t*)0x7fff001feff4 = t438;
    *(uint8_t*)0x7fff001feff3 = t439;
    *(uint8_t*)0x7fff001feff2 = t440;
    *(uint8_t*)0x7fff001feff1 = t441;
    *(uint64_t*)0x7fff001feff0 = v7342;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t442;
    *(uint8_t*)0x7fff001fefee = t443;
    *(uint8_t*)0x7fff001fefed = t444;
    *(uint8_t*)0x7fff001fefec = t445;
    *(uint8_t*)0x7fff001fefeb = t446;
    *(uint8_t*)0x7fff001fefea = t447;
    *(uint8_t*)0x7fff001fefe9 = t448;
    *(uint64_t*)0x7fff001fefe8 = v7332;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t449;
    *(uint8_t*)0x7fff001fefe6 = t450;
    *(uint8_t*)0x7fff001fefe5 = t451;
    *(uint8_t*)0x7fff001fefe4 = t452;
    *(uint8_t*)0x7fff001fefe3 = t453;
    *(uint8_t*)0x7fff001fefe2 = t454;
    *(uint8_t*)0x7fff001fefe1 = t455;
    *(uint64_t*)0x7fff001fefe0 = v7298;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7354;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t456;
```
