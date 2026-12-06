# Devirtualized pseudocode — chain bdll_1803aa35b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aa35b` |
| seed | `0xe76261ee0275c2c2` |
| insns_emulated | `3368` |
| expected_insns | `898` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae6344e03ee35618` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 909 |
| raw mem_writes | 5903 |
| stmts after lifting | 2202 |
| constant-only writes before fold | 1197 |
| constant-only writes after fold  | 1197 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 661 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x4a768e31669d3304
   rcx = 0x0
   rdx = 0x0
   r12 = 0x3a07758484a615eb
   r13 = 0x4c7a95
   rsp = 0x7fff001fef98
   rip = 0xae6344e03ee3561a
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2901)
    t2 = (v2903 + v2894)
    t3 = (v2919 + v2911)
    t4 = (v4046 ^ v4044)
    t5 = (v4050 * v4044)
    t6 = (v4061 >> 0x3c)
    t7 = (v4070 >> 0x20)
    t8 = (v4072 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
    t9 = (v4042 ^ v4086)
   t10 = (v4088 * v4086)
   t11 = (v4099 >> 0x3c)
   t12 = (v4108 >> 0x20)
   t13 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t14 = (v4079 ^ v4057)
   t15 = (v4124 * v4044)
   t16 = (v4117 ^ v4095)
   t17 = (v4135 * v4086)
   t18 = (v4142 ^ v4131)
   t19 = (v4153 ^ v4146)
   t20 = (v4175 ^ v4162)
   t21 = (v4177 * v4162)
   t22 = (v4188 >> 0x3c)
   t23 = (v4197 >> 0x20)
   t24 = (v4199 >> (zext<64>(extract<7:0>(v4190)) & 0x3f))
   t25 = (v4206 ^ v4184)
   t26 = (v4213 * v4162)
   t27 = (v4220 ^ v4131)
   t28 = (v4242 ^ v4224)
   t29 = (v4253 ^ v4251)
   t30 = (v4255 * v4251)
   t31 = (v4266 >> 0x3c)
   t32 = (v4275 >> 0x20)
   t33 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t34 = (v4244 | v4155)
   t35 = (v4284 ^ v4262)
   t36 = (v4298 * v4251)
   t37 = (v4305 ^ v4131)
   t38 = (v4316 ^ v4309)
   t39 = (v4318 | v4291)
   t40 = concat(0x0, ((v4343 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4349)
   t42 = (v4350 | v4368)
   t43 = (v4471 | v4381)
   t44 = (v4485 * v4478)
   t45 = (v4497 ^ v4495)
   t46 = (v4499 * v4495)
   t47 = (v4510 >> 0x3c)
   t48 = (v4519 >> 0x20)
   t49 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t50 = (v4535 + v4487)
   t51 = (v4528 ^ v4506)
   t52 = (v4545 * v4495)
   t53 = (v4560 ^ v4558)
   t54 = (v4562 * v4558)
   t55 = (v4573 >> 0x3c)
   t56 = (v4582 >> 0x20)
   t57 = (v4584 >> (zext<64>(extract<7:0>(v4575)) & 0x3f))
   t58 = (v4591 ^ v4569)
   t59 = (v4607 ^ v4605)
   t60 = (v4609 * v4605)
   t61 = (v4620 >> 0x3c)
   t62 = (v4629 >> 0x20)
   t63 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t64 = (v4598 * v4558)
   t65 = (v4638 ^ v4616)
   t66 = (v4649 * v4605)
   t67 = (v4656 ^ v4645)
   t68 = (v4669 ^ v4667)
   t69 = (v4671 * v4667)
   t70 = (v4682 >> 0x3c)
   t71 = (v4691 >> 0x20)
   t72 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t73 = (v4707 ^ v4660)
   t74 = (v4700 ^ v4678)
   t75 = (v4716 * v4667)
   t76 = (v4537 * v2109)
   t77 = (v4723 ^ v4645)
   t78 = (v4749 ^ v4742)
   t79 = (v4799 ^ v4780)
   t80 = (v4556 ^ v4645)
   t81 = (v4839 + v4821)
   t82 = (v4751 | v4709)
   t83 = concat(0x0, ((v4861 == 1) ? 0x1 : 0x0))
   t84 = (v4493 ^ v4865)
   t85 = (v4867 * v4865)
   t86 = (v4878 >> 0x3c)
   t87 = (v4887 >> 0x20)
   t88 = (v4889 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
   t89 = (v4896 ^ v4874)
   t90 = (v4903 * v4865)
   t91 = (v4910 ^ v4645)
   t92 = concat(0x0, ((v4929 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4935)
   t94 = (v4841 * v4936)
   t95 = (v5067 - v4954)
   t96 = (v5077 + v5069)
   t97 = (v5170 - v5091)
   t98 = (v5184 - v5091)
   t99 = (v5186 - v5180)
  t100 = (v5202 + v5194)
  t101 = (v5424 - v5091)
  t102 = (v5426 - v5180)
  t103 = (v5450 + v5442)
  t104 = (v5475 + v5091)
  t105 = (v5487 - v5479)
  t106 = (v5499 ^ v5497)
  t107 = (v5501 * v5497)
  t108 = (v5512 >> 0x3c)
  t109 = (v5521 >> 0x20)
  t110 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
  t111 = (v5530 ^ v5508)
  t112 = (v5537 * v5497)
  t113 = (v5544 ^ v4131)
  t114 = (v5555 - v5091)
  t115 = (v5557 - v5180)
  t116 = (v5585 - v5581)
  t117 = (v5601 + v5593)
  t118 = (v5091 + v5223)
  t119 = (v5611 + v5475)
  t120 = (v5627 + v5581)
  t121 = (v5643 + v5635)
  t122 = (v5603 * v4350)
  t123 = (v5645 + v5653)
  t124 = (v5685 | v4444)
  t125 = (v5748 + v2831)
  t126 = (v5236 - v5755)
  t127 = (v5763 + v5771)
  t128 = (v5781 * v5773)
  t129 = concat(extract<63:8>(v5508), 0x1)
  t130 = -(v5755)
  t131 = (v5926 - v5783)
  t132 = (v5934 + v5771)
  t133 = (v5773 - v5783)
  t134 = (v5783 + v5755)
  t135 = (v5967 - v5985)
  t136 = (v5975 + v5985)
  t137 = (v6005 + v5997)
  t138 = (v5989 * v6015)
  t139 = (v6007 + v6017)
  t140 = (v6040 * v6042)
  t141 = (v6042 - v6048)
  t142 = (v6050 * v5692)
  t143 = (v6072 - v6058)
  t144 = (v6082 + v6074)
  t145 = (v6044 + v6074)
  t146 = (v6092 - v6100)
  t147 = (v6058 + v6048)
  t148 = (v6112 + v6100)
  t149 = (v6104 * v6015)
  t150 = (v6120 + v6128)
  t151 = (v6153 - v6146)
  t152 = (v6163 + v6155)
  t153 = concat(extract<63:8>(v5508), 0x0)
  t154 = concat(extract<63:8>(v5508), 0xce)
  t155 = (v6165 * v6223)
  t156 = (v6183 + v6230)
  t157 = (v6291 - v6048)
  t158 = (v6336 - v6346)
  t159 = (v6358 * v6132)
  t160 = (v6401 * v6223)
  t161 = (v6409 + v4780)
  t162 = (v6189 + v2831)
  t163 = (v6429 + v6421)
  t164 = (v6431 + v6457)
  t165 = -(v6479)
  t166 = (v5548 + v6493)
  t167 = (v6495 + v6457)
  t168 = (v6457 - v6475)
  t169 = (v6519 + v6439)
  t170 = (v6503 - v6475)
  t171 = (v6565 + v6557)
  t172 = (v6575 + v6475)
  t173 = (v6567 * v6607)
  t174 = (v6599 + v6609)
  t175 = concat(extract<63:8>(v6850), 0x1)
  t176 = (v6948 - v6946)
  t177 = (v6958 + v6950)
  t178 = (v6980 - v6972)
  t179 = (v6990 + v6982)
  t180 = (v7004 - v6972)
  t181 = (v7024 + v7022)
  t182 = (v6972 + v5223)
  t183 = (v7054 + v7046)
  t184 = (v7083 * v7085)
  t185 = (v7091 * v7085)
  t186 = (v7093 + v7097)
  t187 = (v7113 + v7105)
  t188 = (v7105 - v7123)
  t189 = (v7135 + v7127)
  t190 = (v7097 + v7149)
  t191 = (v7177 + v7169)
  t192 = (v7169 - v7187)
  t193 = (v7199 + v7191)
  t194 = (v7201 * v6607)
  t195 = (v7087 + v5238)
  t196 = (v7221 + v7123)
  t197 = (v7245 + v7187)
  t198 = (v7253 + v7209)
  t199 = (v7269 + v7261)
  t200 = (v7271 + v6787)
  t201 = (v7489 * v7487)
  t202 = (v7495 >> 0x20)
  t203 = (v7504 >> 0x3c)
  t204 = zext<?>(v7515)
  t205 = (v7513 >> (zext<64>(extract<7:0>(v7506)) & 0x3f))
  t206 = (v7518 ^ v7491)
  t207 = (v7525 * v7487)
  t208 = (v7532 ^ v7485)
  t209 = (v7483 << 0x9)
  t210 = (v7543 | v7319)
  t211 = zext<?>(v7558)
  t212 = (v7497 >> (zext<64>(extract<7:0>(v7506)) & 0x3f))
  t213 = (v7491 ^ v7561)
  t214 = (v7568 * v7487)
  t215 = (v7575 ^ v7485)
  t216 = (v7586 * v7536)
  t217 = -(v7588)
  t218 = (v7604 * v7536)
  t219 = -(v7606)
  t220 = (v7622 * v7536)
  t221 = -(v7624)
  t222 = (v7640 * v7536)
  t223 = -(v7642)
  t224 = (v7658 * v7579)
  t225 = (v7664 ^ v7485)
  t226 = (v7666 ^ v7660)
  t227 = (v7680 * v7536)
  t228 = (v7686 - v7682)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2247)
  t286 = extract<55:48>(v2247)
  t287 = extract<47:40>(v2247)
  t288 = extract<39:32>(v2247)
  t289 = extract<31:24>(v2247)
  t290 = extract<23:16>(v2247)
  t291 = extract<15:8>(v2247)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2831)
  t314 = extract<55:48>(v2831)
  t315 = extract<47:40>(v2831)
  t316 = extract<39:32>(v2831)
  t317 = extract<31:24>(v2831)
  t318 = extract<23:16>(v2831)
  t319 = extract<15:8>(v2831)
  t320 = extract<63:56>(v2929)
  t321 = extract<55:48>(v2929)
  t322 = extract<47:40>(v2929)
  t323 = extract<39:32>(v2929)
  t324 = extract<31:24>(v2929)
  t325 = extract<23:16>(v2929)
  t326 = extract<15:8>(v2929)
  t327 = extract<63:56>(v4048)
  t328 = extract<55:48>(v4048)
  t329 = extract<47:40>(v4048)
  t330 = extract<39:32>(v4048)
  t331 = extract<31:24>(v4048)
  t332 = extract<23:16>(v4048)
  t333 = extract<15:8>(v4048)
  t334 = extract<63:56>(v4131)
  t335 = extract<55:48>(v4131)
  t336 = extract<47:40>(v4131)
  t337 = extract<39:32>(v4131)
  t338 = extract<31:24>(v4131)
  t339 = extract<23:16>(v4131)
  t340 = extract<15:8>(v4131)
  t341 = (extract<31:0>(v4347) & 0x1)
  t342 = extract<63:56>(v4350)
  t343 = extract<55:48>(v4350)
  t344 = extract<47:40>(v4350)
  t345 = extract<39:32>(v4350)
  t346 = extract<31:24>(v4349)
  t347 = extract<23:16>(v4349)
  t348 = extract<15:8>(v4349)
  t349 = extract<63:56>(v4727)
  t350 = extract<55:48>(v4727)
  t351 = extract<47:40>(v4727)
  t352 = extract<39:32>(v4727)
  t353 = extract<31:24>(v4727)
  t354 = extract<23:16>(v4727)
  t355 = extract<15:8>(v4727)
  t356 = extract<63:56>(v4803)
  t357 = extract<55:48>(v4803)
  t358 = extract<47:40>(v4803)
  t359 = extract<39:32>(v4803)
  t360 = extract<31:24>(v4803)
  t361 = extract<23:16>(v4803)
  t362 = extract<15:8>(v4803)
  t363 = extract<63:56>(v4821)
  t364 = extract<55:48>(v4821)
  t365 = extract<47:40>(v4821)
  t366 = extract<39:32>(v4821)
  t367 = extract<31:24>(v4821)
  t368 = extract<23:16>(v4821)
  t369 = extract<15:8>(v4821)
  t370 = (v4914 - v4921)
  t371 = (extract<31:0>(v4933) & extract<31:0>(v4863))
  t372 = extract<63:56>(v4936)
  t373 = extract<55:48>(v4936)
  t374 = extract<47:40>(v4936)
  t375 = extract<39:32>(v4936)
  t376 = extract<31:24>(v4935)
  t377 = extract<23:16>(v4935)
  t378 = extract<15:8>(v4935)
  t379 = extract<63:56>(v5251)
  t380 = extract<55:48>(v5251)
  t381 = extract<47:40>(v5251)
  t382 = extract<39:32>(v5251)
  t383 = extract<31:24>(v5251)
  t384 = extract<23:16>(v5251)
  t385 = extract<15:8>(v5251)
  t386 = extract<63:56>(v5264)
  t387 = extract<55:48>(v5264)
  t388 = extract<47:40>(v5264)
  t389 = extract<39:32>(v5264)
  t390 = extract<31:24>(v5264)
  t391 = extract<23:16>(v5264)
  t392 = extract<15:8>(v5264)
  t393 = extract<63:56>(v5277)
  t394 = extract<55:48>(v5277)
  t395 = extract<47:40>(v5277)
  t396 = extract<39:32>(v5277)
  t397 = extract<31:24>(v5277)
  t398 = extract<23:16>(v5277)
  t399 = extract<15:8>(v5277)
  t400 = extract<63:56>(v5657)
  t401 = extract<55:48>(v5657)
  t402 = extract<47:40>(v5657)
  t403 = extract<39:32>(v5657)
  t404 = extract<31:24>(v5657)
  t405 = extract<23:16>(v5657)
  t406 = extract<15:8>(v5657)
  t407 = extract<63:56>(v6021)
  t408 = extract<55:48>(v6021)
  t409 = extract<47:40>(v6021)
  t410 = extract<39:32>(v6021)
  t411 = extract<31:24>(v6021)
  t412 = extract<23:16>(v6021)
  t413 = extract<15:8>(v6021)
  t414 = extract<63:56>(v6234)
  t415 = extract<55:48>(v6234)
  t416 = extract<47:40>(v6234)
  t417 = extract<39:32>(v6234)
  t418 = extract<31:24>(v6234)
  t419 = extract<23:16>(v6234)
  t420 = extract<15:8>(v6234)
  t421 = extract<63:56>(v6370)
  t422 = extract<55:48>(v6370)
  t423 = extract<47:40>(v6370)
  t424 = extract<39:32>(v6370)
  t425 = extract<31:24>(v6370)
  t426 = extract<23:16>(v6370)
  t427 = extract<15:8>(v6370)
  t428 = extract<63:56>(v6787)
  t429 = extract<55:48>(v6787)
  t430 = extract<47:40>(v6787)
  t431 = extract<39:32>(v6787)
  t432 = extract<31:24>(v6787)
  t433 = extract<23:16>(v6787)
  t434 = extract<15:8>(v6787)
  t435 = extract<63:56>(v6800)
  t436 = extract<55:48>(v6800)
  t437 = extract<47:40>(v6800)
  t438 = extract<39:32>(v6800)
  t439 = extract<31:24>(v6800)
  t440 = extract<23:16>(v6800)
  t441 = extract<15:8>(v6800)
  t442 = extract<63:56>(v6813)
  t443 = extract<55:48>(v6813)
  t444 = extract<47:40>(v6813)
  t445 = extract<39:32>(v6813)
  t446 = extract<31:24>(v6813)
  t447 = extract<23:16>(v6813)
  t448 = extract<15:8>(v6813)
  t449 = extract<63:56>(v6134)
  t450 = extract<55:48>(v6134)
  t451 = extract<47:40>(v6134)
  t452 = extract<39:32>(v6134)
  t453 = extract<31:24>(v6134)
  t454 = extract<23:16>(v6134)
  t455 = extract<15:8>(v6134)
  t456 = extract<63:56>(v6837)
  t457 = extract<55:48>(v6837)
  t458 = extract<47:40>(v6837)
  t459 = extract<39:32>(v6837)
  t460 = extract<31:24>(v6837)
  t461 = extract<23:16>(v6837)
  t462 = extract<15:8>(v6837)
  t463 = extract<63:56>(v6850)
  t464 = extract<55:48>(v6850)
  t465 = extract<47:40>(v6850)
  t466 = extract<39:32>(v6850)
  t467 = extract<31:24>(v6850)
  t468 = extract<23:16>(v6850)
  t469 = extract<15:8>(v6850)
  t470 = extract<63:56>(v6413)
  t471 = extract<55:48>(v6413)
  t472 = extract<47:40>(v6413)
  t473 = extract<39:32>(v6413)
  t474 = extract<31:24>(v6413)
  t475 = extract<23:16>(v6413)
  t476 = extract<15:8>(v6413)
  t477 = extract<63:56>(v6613)
  t478 = extract<55:48>(v6613)
  t479 = extract<47:40>(v6613)
  t480 = extract<39:32>(v6613)
  t481 = extract<31:24>(v6613)
  t482 = extract<23:16>(v6613)
  t483 = extract<15:8>(v6613)
  t484 = extract<63:56>(v7064)
  t485 = extract<55:48>(v7064)
  t486 = extract<47:40>(v7064)
  t487 = extract<39:32>(v7064)
  t488 = extract<31:24>(v7064)
  t489 = extract<23:16>(v7064)
  t490 = extract<15:8>(v7064)
  t491 = extract<63:56>(v7335)
  t492 = extract<55:48>(v7335)
  t493 = extract<47:40>(v7335)
  t494 = extract<39:32>(v7335)
  t495 = extract<31:24>(v7335)
  t496 = extract<23:16>(v7335)
  t497 = extract<15:8>(v7335)
  t498 = extract<63:56>(v7339)
  t499 = extract<55:48>(v7339)
  t500 = extract<47:40>(v7339)
  t501 = extract<39:32>(v7339)
  t502 = extract<31:24>(v7339)
  t503 = extract<23:16>(v7339)
  t504 = extract<15:8>(v7339)
  t505 = extract<63:56>(v7359)
  t506 = extract<55:48>(v7359)
  t507 = extract<47:40>(v7359)
  t508 = extract<39:32>(v7359)
  t509 = extract<31:24>(v7359)
  t510 = extract<23:16>(v7359)
  t511 = extract<15:8>(v7359)
  t512 = extract<63:56>(v7355)
  t513 = extract<55:48>(v7355)
  t514 = extract<47:40>(v7355)
  t515 = extract<39:32>(v7355)
  t516 = extract<31:24>(v7355)
  t517 = extract<23:16>(v7355)
  t518 = extract<15:8>(v7355)
  t519 = extract<63:56>(v7313)
  t520 = extract<55:48>(v7313)
  t521 = extract<47:40>(v7313)
  t522 = extract<39:32>(v7313)
  t523 = extract<31:24>(v7313)
  t524 = extract<23:16>(v7313)
  t525 = extract<15:8>(v7313)
  t526 = extract<63:56>(v7347)
  t527 = extract<55:48>(v7347)
  t528 = extract<47:40>(v7347)
  t529 = extract<39:32>(v7347)
  t530 = extract<31:24>(v7347)
  t531 = extract<23:16>(v7347)
  t532 = extract<15:8>(v7347)
  t533 = extract<31:0>(v7506)
  t534 = extract<7:0>(v7682)
  t535 = (0x2 * extract<7:0>(v7682))
  t536 = (0x3 * extract<7:0>(v7682))
  t537 = (0x4 * extract<7:0>(v7682))
  t538 = (0x5 * extract<7:0>(v7682))
  t539 = (0x6 * extract<7:0>(v7682))
  t540 = (0x7 * extract<7:0>(v7682))
  t541 = (0x8 * extract<7:0>(v7682))
  t542 = (0x9 * extract<7:0>(v7682))
  t543 = (0xa * extract<7:0>(v7682))
  t544 = (0xb * extract<7:0>(v7682))
  t545 = (0xc * extract<7:0>(v7682))
  t546 = (0xd * extract<7:0>(v7682))
  t547 = (0xe * extract<7:0>(v7682))
  t548 = (0xf * extract<7:0>(v7682))
  t549 = (0x10 * extract<7:0>(v7682))
  t550 = (0x11 * extract<7:0>(v7682))
  t551 = (0x12 * extract<7:0>(v7682))
  t552 = (0x13 * extract<7:0>(v7682))
  t553 = (0x14 * extract<7:0>(v7682))
  t554 = (0x15 * extract<7:0>(v7682))
  t555 = (0x16 * extract<7:0>(v7682))
  t556 = (0x17 * extract<7:0>(v7682))
  t557 = (0x18 * extract<7:0>(v7682))
  t558 = (0x19 * extract<7:0>(v7682))
  t559 = (0x1a * extract<7:0>(v7682))
  t560 = (0x1b * extract<7:0>(v7682))
  t561 = (0x1c * extract<7:0>(v7682))
  t562 = (0x1d * extract<7:0>(v7682))
  t563 = (0x1e * extract<7:0>(v7682))
  t564 = (0x1f * extract<7:0>(v7682))
  t565 = (0x20 * extract<7:0>(v7682))
  t566 = (0x21 * extract<7:0>(v7682))
  t567 = (0x22 * extract<7:0>(v7682))
  t568 = (0x23 * extract<7:0>(v7682))
  t569 = (0x24 * extract<7:0>(v7682))
  t570 = (0x25 * extract<7:0>(v7682))
  t571 = (0x26 * extract<7:0>(v7682))
  t572 = (0x27 * extract<7:0>(v7682))
  t573 = (0x28 * extract<7:0>(v7682))
  t574 = (0x29 * extract<7:0>(v7682))
  t575 = (0x2a * extract<7:0>(v7682))
  t576 = (0x2b * extract<7:0>(v7682))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b211d7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18045d8fd: mov rbp, rsp
    rbp = v2809;

    // 0x18045d907: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18045d916: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2755;

    // 0x18045d91e: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v2770;

    // 0x18045d962: sub rcx, rdx
    rcx = t1;

    // 0x18045d965: add rcx, rax
    rcx = t2;

    // 0x18045d972: add rax, rcx
    rax = t3;

    // 0x18045d975: imul rax, rsi
    rax = v2921;

    // 0x18045d987: mov rdx, r8
    rdx = v2844;

    // 0x18045d991: mov rcx, rdx
    rcx = v2955;

    // 0x18045d998: mov rsi, rdx
    rsi = v2955;

    // 0x18045d9a5: mov r9, rsi
    r9 = v2984;

    // 0x18045d9b2: mov rsi, r8
    rsi = v2844;

    // 0x18045d9bc: mov rcx, rsi
    rcx = v3004;

    // 0x18045d9c3: mov rdi, rsi
    rdi = v3004;

    // 0x18045d9fe: mov rdx, r8
    rdx = v2844;

    // 0x18045da08: mov rcx, rdx
    rcx = v3102;

    // 0x18045da0f: mov rsi, rdx
    rsi = v3102;

    // 0x18045da23: mov r11, r9
    r11 = v3033;

    // 0x18045da4d: mov rsi, r8
    rsi = v2844;

    // 0x18045da57: mov rcx, rsi
    rcx = v3209;

    // 0x18045da5e: mov rax, rsi
    rax = v3209;

    // 0x18045da79: mov rsi, r8
    rsi = v2844;

    // 0x18045da7c: mov r10, r8
    r10 = v2844;

    // 0x18045da86: mov rcx, rsi
    rcx = v3262;

    // 0x18045da8d: mov rdi, rsi
    rdi = v3262;

    // 0x18045da9a: mov r9, rdi
    r9 = v3291;

    // 0x18045daa7: mov rdi, r8
    rdi = v2844;

    // 0x18045dab1: mov rcx, rdi
    rcx = v3311;

    // 0x18045dab8: mov r8, rdi
    r8 = v3311;

    // 0x18045dad3: mov r11, r9
    r11 = v3340;

    // 0x18045db34: mov rsi, rbx
    rsi = v2846;

    // 0x18045db4b: mov r9, r10
    r9 = v3253;

    // 0x18045db4e: mov rdi, r10
    rdi = v3253;

    // 0x18045db58: mov rcx, rdi
    rcx = v3516;

    // 0x18045db5f: mov r10, rdi
    r10 = v3516;

    // 0x18045db7a: mov r8, r9
    r8 = v3505;

    // 0x18045db84: mov rcx, r8
    rcx = v3567;

    // 0x18045db8b: mov rax, r8
    rax = v3567;

    // 0x18045dba9: mov r8, r9
    r8 = v3505;

    // 0x18045dbb3: mov rcx, r8
    rcx = v3625;

    // 0x18045dbba: mov rbx, r8
    rbx = v3625;

    // 0x18045dbd1: mov rax, rcx
    rax = v3656;

    // 0x18045dc19: mov r8, r9
    r8 = v3505;

    // 0x18045dc23: mov rcx, r8
    rcx = v3759;

    // 0x18045dc2a: mov r15, r8
    r15 = v3759;

    // 0x18045dc5a: mov rdx, rax
    rdx = v3840;

    // 0x18045dc6e: mov r15, r9
    r15 = v3505;

    // 0x18045dc78: mov rcx, r15
    rcx = v3866;

    // 0x18045dc7f: mov rax, r15
    rax = v3866;

    // 0x18045dcb2: mov rcx, r9
    rcx = v3953;

    // 0x18045dcb9: mov rdx, r12
    rdx = v2673;

    // 0x18045dcc3: mov r12, r9
    r12 = v3953;

    // 0x18045dcf5: mov rax, qword ptr [rdx + 0xb8]
    rax = v2054;

    // 0x18045dd06: mov rdi, rax
    rdi = v4042;

    // 0x18045dd09: mov r9, rax
    r9 = v4042;

    // 0x18045dd0c: xor rdi, rsi
    rdi = t4;

    // 0x18045dd0f: imul rdi, rsi
    rdi = t5;

    // 0x18045dd13: mov rcx, rdi
    rcx = v4057;

    // 0x18045dd16: shr rcx, 0x3c
    rcx = t6;

    // 0x18045dd1a: mov r8, rdi
    r8 = v4057;

    // 0x18045dd1d: shr r8, 0x20
    r8 = t7;

    // 0x18045dd21: shr r8, cl
    r8 = t8;

    // 0x18045dd2e: xor rax, rdx
    rax = t9;

    // 0x18045dd31: imul rax, rdx
    rax = t10;

    // 0x18045dd35: mov rcx, rax
    rcx = v4095;

    // 0x18045dd38: shr rcx, 0x3c
    rcx = t11;

    // 0x18045dd3c: mov r12, rax
    r12 = v4095;

    // 0x18045dd3f: shr r12, 0x20
    r12 = t12;

    // 0x18045dd43: shr r12, cl
    r12 = t13;

    // 0x18045dd46: xor r8, rdi
    r8 = t14;

    // 0x18045dd49: imul r8, rsi
    r8 = t15;

    // 0x18045dd4d: xor r12, rax
    r12 = t16;

    // 0x18045dd50: imul r12, rdx
    r12 = t17;

    // 0x18045dd54: xor r12, r8
    r12 = t18;

    // 0x18045dd61: xor rdi, r12
    rdi = t19;

    // 0x18045dd75: mov rdx, r9
    rdx = v4048;

    // 0x18045dd78: xor rdx, rax
    rdx = t20;

    // 0x18045dd7b: imul rdx, rax
    rdx = t21;

    // 0x18045dd7f: mov rcx, rdx
    rcx = v4184;

    // 0x18045dd82: shr rcx, 0x3c
    rcx = t22;

    // 0x18045dd86: mov rsi, rdx
    rsi = v4184;

    // 0x18045dd89: shr rsi, 0x20
    rsi = t23;

    // 0x18045dd8d: shr rsi, cl
    rsi = t24;

    // 0x18045dd90: xor rsi, rdx
    rsi = t25;

    // 0x18045dd93: imul rsi, rax
    rsi = t26;

    // 0x18045dd97: xor rsi, r8
    rsi = t27;

    // 0x18045ddab: xor rax, rsi
    rax = t28;

    // 0x18045ddb8: mov rsi, r9
    rsi = v4048;

    // 0x18045ddbb: xor rsi, rdx
    rsi = t29;

    // 0x18045ddbe: imul rsi, rdx
    rsi = t30;

    // 0x18045ddc2: mov rcx, rsi
    rcx = v4262;

    // 0x18045ddc5: shr rcx, 0x3c
    rcx = t31;

    // 0x18045ddc9: mov r12, rsi
    r12 = v4262;

    // 0x18045ddcc: shr r12, 0x20
    r12 = t32;

    // 0x18045ddd0: shr r12, cl
    r12 = t33;

    // 0x18045ddd3: or rax, rdi
    rax = t34;

    // 0x18045ddd6: xor r12, rsi
    r12 = t35;

    // 0x18045ddd9: imul r12, rdx
    r12 = t36;

    // 0x18045dddd: xor r12, r8
    r12 = t37;

    // 0x18045ddea: xor rcx, r12
    rcx = t38;

    // 0x18045dded: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2879;

    // 0x18045ddf3: mov r11, qword ptr [rbp - 0x10]
    r11 = v2846;

    // 0x18045ddfa: or rcx, rax
    rcx = t39;

    // 0x18045de02: sete cl
    rcx = t40;

    // 0x18045de05: and ecx, esi
    rcx = t41;

    // 0x18045de15: or rcx, rax
    rcx = t42;

    // 0x18045de38: mov r12, qword ptr [rbp - 0x78]
    r12 = v3897;

    // 0x18045de3c: mov rsi, r12
    rsi = v4440;

    // 0x18045de3f: or rsi, rdx
    rsi = v4420;

    // 0x18045de52: or rax, rcx
    rax = t43;

    // 0x18045de5f: imul rdi, rax
    rdi = t44;

    // 0x18045de63: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x18045de6a: mov rdx, qword ptr [r13 + 8]
    rdx = v2059;

    // 0x18045de78: mov rsi, rdx
    rsi = v4493;

    // 0x18045de7b: xor rsi, rax
    rsi = t45;

    // 0x18045de7e: imul rsi, rax
    rsi = t46;

    // 0x18045de82: mov rcx, rsi
    rcx = v4506;

    // 0x18045de85: shr rcx, 0x3c
    rcx = t47;

    // 0x18045de89: mov r9, rsi
    r9 = v4506;

    // 0x18045de8c: shr r9, 0x20
    r9 = t48;

    // 0x18045de90: shr r9, cl
    r9 = t49;

    // 0x18045de9d: add r8, rdi
    r8 = t50;

    // 0x18045dea0: xor r9, rsi
    r9 = t51;

    // 0x18045dea3: imul r9, rax
    r9 = t52;

    // 0x18045dea7: mov r14, r9
    r14 = v4552;

    // 0x18045deb4: mov rax, rdx
    rax = v4493;

    // 0x18045deb7: xor rax, rdi
    rax = t53;

    // 0x18045deba: imul rax, rdi
    rax = t54;

    // 0x18045debe: mov rcx, rax
    rcx = v4569;

    // 0x18045dec1: shr rcx, 0x3c
    rcx = t55;

    // 0x18045dec5: mov r9, rax
    r9 = v4569;

    // 0x18045dec8: shr r9, 0x20
    r9 = t56;

    // 0x18045decc: shr r9, cl
    r9 = t57;

    // 0x18045decf: xor r9, rax
    r9 = t58;

    // 0x18045dedc: mov rbx, rdx
    rbx = v4493;

    // 0x18045dedf: xor rbx, rsi
    rbx = t59;

    // 0x18045dee2: imul rbx, rsi
    rbx = t60;

    // 0x18045dee6: mov rcx, rbx
    rcx = v4616;

    // 0x18045dee9: shr rcx, 0x3c
    rcx = t61;

    // 0x18045deed: mov rax, rbx
    rax = v4616;

    // 0x18045def0: shr rax, 0x20
    rax = t62;

    // 0x18045def4: shr rax, cl
    rax = t63;

    // 0x18045def7: imul r9, rdi
    r9 = t64;

    // 0x18045defb: xor rax, rbx
    rax = t65;

    // 0x18045defe: imul rax, rsi
    rax = t66;

    // 0x18045df02: xor rax, r9
    rax = t67;

    // 0x18045df0f: mov rdi, rdx
    rdi = v4493;

    // 0x18045df12: xor rdi, rsi
    rdi = t68;

    // 0x18045df15: imul rdi, rsi
    rdi = t69;

    // 0x18045df19: mov rcx, rdi
    rcx = v4678;

    // 0x18045df1c: shr rcx, 0x3c
    rcx = t70;

    // 0x18045df20: mov rbx, rdi
    rbx = v4678;

    // 0x18045df23: shr rbx, 0x20
    rbx = t71;

    // 0x18045df27: shr rbx, cl
    rbx = t72;

    // 0x18045df34: xor rcx, rax
    rcx = t73;

    // 0x18045df37: xor rbx, rdi
    rbx = t74;

    // 0x18045df3a: imul rbx, rsi
    rbx = t75;

    // 0x18045df3e: imul r8, qword ptr [r13 + 0x10]
    r8 = t76;

    // 0x18045df47: xor rbx, r9
    rbx = t77;

    // 0x18045df54: xor rsi, rbx
    rsi = t78;

    // 0x18045df7f: mov rdi, qword ptr [r13 + 0x120]
    rdi = v2058;

    // 0x18045df86: mov r8, r13
    r8 = v4491;

    // 0x18045df89: xor rdi, rax
    rdi = t79;

    // 0x18045df93: xor r14, r9
    r14 = t80;

    // 0x18045dfa4: add rbx, r14
    rbx = t81;

    // 0x18045dfa9: or rsi, rcx
    rsi = t82;

    // 0x18045dfac: sete al
    rax = t83;

    // 0x18045dfb9: xor rdx, rsi
    rdx = t84;

    // 0x18045dfbc: imul rdx, rsi
    rdx = t85;

    // 0x18045dfc0: mov rcx, rdx
    rcx = v4874;

    // 0x18045dfc3: shr rcx, 0x3c
    rcx = t86;

    // 0x18045dfc7: mov rdi, rdx
    rdi = v4874;

    // 0x18045dfca: shr rdi, 0x20
    rdi = t87;

    // 0x18045dfce: shr rdi, cl
    rdi = t88;

    // 0x18045dfd1: xor rdi, rdx
    rdi = t89;

    // 0x18045dfd4: imul rdi, rsi
    rdi = t90;

    // 0x18045dfd8: xor rdi, r9
    rdi = t91;

    // 0x18045dfed: sete cl
    rcx = t92;

    // 0x18045dff0: and ecx, eax
    rcx = t93;

    // 0x18045dff6: imul rbx, rcx
    rbx = t94;

    // 0x18045dffc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3171;

    // 0x18045e011: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3505;

    // 0x18045e018: mov rsi, rdi
    rsi = v4978;

    // 0x18045e022: mov rcx, rsi
    rcx = v4989;

    // 0x18045e029: mov r9, rsi
    r9 = v4989;

    // 0x18045e033: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3424;

    // 0x18045e04f: mov rax, r9
    rax = v5049;

    // 0x18045e052: sub rax, rbx
    rax = t95;

    // 0x18045e05f: add r14, rax
    r14 = t96;

    // 0x18045e066: add r14, rbx
    r14 = v4954;

    // 0x18045e073: mov rdx, rdi
    rdx = v4978;

    // 0x18045e076: mov r11, rdi
    r11 = v4978;

    // 0x18045e080: mov rcx, rdx
    rcx = v5112;

    // 0x18045e087: mov rdi, rdx
    rdi = v5112;

    // 0x18045e0ac: sub rsi, r14
    rsi = t97;

    // 0x18045e0af: imul rsi, qword ptr [rbp - 0x20]
    rsi = v5172;

    // 0x18045e0b4: mov rax, rdi
    rax = v5152;

    // 0x18045e0b7: sub rax, r14
    rax = t98;

    // 0x18045e0ba: sub rax, rsi
    rax = t99;

    // 0x18045e0c7: add r13, rax
    r13 = t100;

    // 0x18045e0d2: mov r15, qword ptr [r8]
    r15 = v2710;

    // 0x18045e0d9: mov r9, qword ptr [r8 + 0x38]
    r9 = v2050;

    // 0x18045e0dd: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2234;

    // 0x18045e0e5: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x18045e0f0: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x18045e0fe: mov rcx, qword ptr [r8 + 0xc8]
    rcx = v2051;

    // 0x18045e109: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2411;

    // 0x18045e117: mov rcx, qword ptr [r8 + 0x198]
    rcx = v2729;

    // 0x18045e125: mov rax, qword ptr [r8 + 0x1a0]
    rax = v2742;

    // 0x18045e137: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2929;

    // 0x18045e14f: mov rdi, r11
    rdi = v5103;

    // 0x18045e159: mov rcx, rdi
    rcx = v5355;

    // 0x18045e160: mov rbx, rdi
    rbx = v5355;

    // 0x18045e16d: mov r8, qword ptr [rbp - 0x90]
    r8 = v3387;

    // 0x18045e186: mov rcx, rbx
    rcx = v5406;

    // 0x18045e189: sub rcx, r14
    rcx = t101;

    // 0x18045e18c: sub rcx, rsi
    rcx = t102;

    // 0x18045e18f: sub rcx, r13
    rcx = v5434;

    // 0x18045e19c: add rax, rcx
    rax = t103;

    // 0x18045e1aa: lea rdi, [rsi + r13]
    rdi = v5180;

    // 0x18045e1ae: lea rcx, [rdi + r14]
    rcx = t104;

    // 0x18045e1b2: add rcx, rax
    rcx = v5477;

    // 0x18045e1bf: sub rdx, rcx
    rdx = t105;

    // 0x18045e1cc: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4048;

    // 0x18045e1d3: xor rbx, r12
    rbx = t106;

    // 0x18045e1d6: imul rbx, r12
    rbx = t107;

    // 0x18045e1da: mov rcx, rbx
    rcx = v5508;

    // 0x18045e1dd: shr rcx, 0x3c
    rcx = t108;

    // 0x18045e1e1: mov r11, rbx
    r11 = v5508;

    // 0x18045e1e4: shr r11, 0x20
    r11 = t109;

    // 0x18045e1e8: shr r11, cl
    r11 = t110;

    // 0x18045e1eb: xor r11, rbx
    r11 = t111;

    // 0x18045e1ee: imul r11, r12
    r11 = t112;

    // 0x18045e1f2: xor r11, qword ptr [rbp - 0xd0]
    r11 = t113;

    // 0x18045e1f9: mov rcx, r11
    rcx = v5548;

    // 0x18045e1fc: sub rcx, r14
    rcx = t114;

    // 0x18045e1ff: sub rcx, rsi
    rcx = t115;

    // 0x18045e202: sub rcx, r13
    rcx = v5565;

    // 0x18045e205: imul rdx, qword ptr [rbp - 0x80]
    rdx = v5489;

    // 0x18045e20a: sub rcx, rax
    rcx = v5573;

    // 0x18045e20d: sub rcx, rdx
    rcx = t116;

    // 0x18045e21a: add rsi, rcx
    rsi = t117;

    // 0x18045e21d: add r14, r15
    r14 = t118;

    // 0x18045e220: add r14, rdi
    r14 = t119;

    // 0x18045e223: add r14, rax
    r14 = v5619;

    // 0x18045e226: add r14, rdx
    r14 = t120;

    // 0x18045e233: add rax, r14
    rax = t121;

    // 0x18045e236: imul rsi, qword ptr [rbp - 0x88]
    rsi = t122;

    // 0x18045e23e: add rax, rsi
    rax = t123;

    // 0x18045e245: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4936;

    // 0x18045e249: or rdx, qword ptr [rbp - 0x40]
    rdx = v5676;

    // 0x18045e24d: or rdx, r8
    rdx = v5678;

    // 0x18045e250: or rdx, qword ptr [rbp - 0xe0]
    rdx = t124;

    // 0x18045e28b: add rdi, qword ptr [rbp - 0xb0]
    rdi = t125;

    // 0x18045e292: sub r9, rdi
    r9 = t126;

    // 0x18045e29f: add r9, r15
    r9 = t127;

    // 0x18045e2a2: mov rcx, rdx
    rcx = v5692;

    // 0x18045e2a5: imul rcx, r9
    rcx = t128;

    // 0x18045e2c2: mov r13, r12
    r13 = v5823;

    // 0x18045e2c9: or r8, r13
    r8 = v5833;

    // 0x18045e2d9: sete bl
    rbx = t129;

    // 0x18045e2e8: sete bl
    rbx = t129;

    // 0x18045e301: sub rax, rdi
    rax = t130;

    // 0x18045e304: sub rax, rcx
    rax = t131;

    // 0x18045e307: add rax, r15
    rax = t132;

    // 0x18045e312: add rax, rsi
    rax = v5942;

    // 0x18045e315: sub r9, rcx
    r9 = t133;

    // 0x18045e318: add rcx, rdi
    rcx = t134;

    // 0x18045e31b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4368;

    // 0x18045e31f: imul rax, rdi
    rax = v5959;

    // 0x18045e323: sub r9, rax
    r9 = t135;

    // 0x18045e326: add rcx, rax
    rcx = t136;

    // 0x18045e333: add rax, rcx
    rax = t137;

    // 0x18045e336: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4350;

    // 0x18045e33d: imul r9, rsi
    r9 = t138;

    // 0x18045e341: add rax, r9
    rax = t139;

    // 0x18045e352: mov rax, qword ptr [rbp - 0xc0]
    rax = v5251;

    // 0x18045e359: imul rcx, rax
    rcx = t140;

    // 0x18045e35d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5303;

    // 0x18045e364: sub rax, r15
    rax = t141;

    // 0x18045e367: imul rax, rdx
    rax = t142;

    // 0x18045e36b: mov r14, r15
    r14 = v6048;

    // 0x18045e371: mov rdx, r14
    rdx = v6064;

    // 0x18045e374: sub rdx, rax
    rdx = t143;

    // 0x18045e377: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4803;

    // 0x18045e37e: add r8, rdx
    r8 = t144;

    // 0x18045e381: add rcx, rdx
    rcx = t145;

    // 0x18045e384: imul r8, rdi
    r8 = v6084;

    // 0x18045e388: sub rcx, r8
    rcx = t146;

    // 0x18045e38b: add rax, r15
    rax = t147;

    // 0x18045e38e: add rax, r8
    rax = t148;

    // 0x18045e391: imul rcx, rsi
    rcx = t149;

    // 0x18045e395: mov r8, rsi
    r8 = v6015;

    // 0x18045e398: add rax, rcx
    rax = t150;

    // 0x18045e3a5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2846;

    // 0x18045e3ac: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5264;

    // 0x18045e3b3: sub r9, rcx
    r9 = t151;

    // 0x18045e3c0: add rdx, r9
    rdx = t152;

    // 0x18045e3d0: mov r12, r9
    r12 = v6175;

    // 0x18045e3dd: mov rcx, rsi
    rcx = v6144;

    // 0x18045e3e9: mov bl, byte ptr [rbp - 1]
    rbx = t153;

    // 0x18045e3ec: or bl, cl
    rbx = t154;

    // 0x18045e3f4: or rsi, r8
    rsi = v6132;

    // 0x18045e3f7: imul rdx, rsi
    rdx = t155;

    // 0x18045e3fb: add r12, rdx
    r12 = t156;

    // 0x18045e407: mov r13, qword ptr [rbp - 0x98]
    r13 = v3456;

    // 0x18045e40e: or rdx, r13
    rdx = v6262;

    // 0x18045e411: mov r13, qword ptr [rbp - 0x90]
    r13 = v5388;

    // 0x18045e418: mov rbx, r13
    rbx = v6271;

    // 0x18045e41b: mov r12, qword ptr [rbp - 0x78]
    r12 = v3897;

    // 0x18045e41f: or rbx, r12
    rbx = v6275;

    // 0x18045e422: or rbx, rdx
    rbx = v6264;

    // 0x18045e425: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5277;

    // 0x18045e429: sub rdx, r15
    rdx = t157;

    // 0x18045e439: sub r10, rbx
    r10 = v6320;

    // 0x18045e43c: sub rdx, rbx
    rdx = v6293;

    // 0x18045e43f: lea rcx, [rbx + r15]
    rcx = v6048;

    // 0x18045e443: imul r10, rdi
    r10 = v6328;

    // 0x18045e44a: sub rdx, r10
    rdx = t158;

    // 0x18045e44d: imul rdx, r8
    rdx = t159;

    // 0x18045e451: add rdx, rcx
    rdx = v6366;

    // 0x18045e458: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5290;

    // 0x18045e473: imul rcx, rsi
    rcx = t160;

    // 0x18045e477: add rcx, qword ptr [rbp - 0x100]
    rcx = t161;

    // 0x18045e47e: add r9, qword ptr [rbp - 0xb0]
    r9 = t162;

    // 0x18045e48f: add rsi, r9
    rsi = t163;

    // 0x18045e49c: mov rdx, r10
    rdx = v6439;

    // 0x18045e4a2: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5020;

    // 0x18045e4aa: sub r14, rdx
    r14 = v6064;

    // 0x18045e4ad: add rsi, r14
    rsi = t164;

    // 0x18045e4b0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4420;

    // 0x18045e4b4: imul rsi, rdi
    rsi = v6465;

    // 0x18045e4b8: lea r9, [rdx + rsi]
    r9 = v6475;

    // 0x18045e4bc: neg r9
    r9 = t165;

    // 0x18045e4c3: mov r8, qword ptr [rbp - 0x28]
    r8 = v5223;

    // 0x18045e4c7: add r11, r8
    r11 = t166;

    // 0x18045e4ca: add r11, r14
    r11 = t167;

    // 0x18045e4cd: sub r14, rsi
    r14 = t168;

    // 0x18045e4d0: sub r14, r9
    r14 = v6511;

    // 0x18045e4d3: add r14, r10
    r14 = t169;

    // 0x18045e4d6: mov r12, r13
    r12 = v6271;

    // 0x18045e4dd: sub r11, rsi
    r11 = t170;

    // 0x18045e4e0: sub r11, r9
    r11 = v6541;

    // 0x18045e4e3: sub r11, r14
    r11 = v6549;

    // 0x18045e4f0: add r10, r11
    r10 = t171;

    // 0x18045e4f3: add rdx, r15
    rdx = v6048;

    // 0x18045e4f6: add rdx, rsi
    rdx = t172;

    // 0x18045e4f9: add rdx, r9
    rdx = v6583;

    // 0x18045e4fc: add rdx, r14
    rdx = v6591;

    // 0x18045e4ff: mov r15, qword ptr [rbp - 0x88]
    r15 = v4350;

    // 0x18045e506: imul r10, r15
    r10 = t173;

    // 0x18045e50a: add rdx, r10
    rdx = t174;

    // 0x18045e517: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5316;

    // 0x18045e51e: mov r10, rbx
    r10 = v6451;

    // 0x18045e525: add rsi, r10
    rsi = v6623;

    // 0x18045e528: mov r11, r8
    r11 = v6493;

    // 0x18045e52e: mov r8, rsi
    r8 = v6639;

    // 0x18045e542: imul rsi, rdi
    rsi = v6669;

    // 0x18045e549: sub r9, r10
    r9 = v6681;

    // 0x18045e54c: add r10, rsi
    r10 = v6677;

    // 0x18045e555: mov r13, qword ptr [rbp - 0x78]
    r13 = v3897;

    // 0x18045e55d: sub r9, r10
    r9 = v6689;

    // 0x18045e560: add rsi, r10
    rsi = v6705;

    // 0x18045e567: mov r11, r12
    r11 = v6535;

    // 0x18045e56a: add rsi, r9
    rsi = v6735;

    // 0x18045e56d: mov r10, qword ptr [rbp - 0x118]
    r10 = v3822;

    // 0x18045e585: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3505;

    // 0x18045e596: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x18045e59d: mov r14, qword ptr [rbp - 0x58]
    r14 = v5657;

    // 0x18045e5a5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4727;

    // 0x18045e5ae: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6021;

    // 0x18045e5bc: mov rax, qword ptr [rbp - 0x10]
    rax = v6234;

    // 0x18045e5c8: mov rax, qword ptr [rbp - 0x18]
    rax = v6370;

    // 0x18045e5ec: setne al
    rax = t175;

    // 0x18045e5ef: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3456;

    // 0x18045e604: add rax, r8
    rax = v6768;

    // 0x18045e60f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4821;

    // 0x18045e613: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5049;

    // 0x18045e61a: sub rdx, rcx
    rdx = t176;

    // 0x18045e627: add rax, rdx
    rax = t177;

    // 0x18045e62e: add rax, rcx
    rax = v6946;

    // 0x18045e631: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5152;

    // 0x18045e638: sub rdx, rax
    rdx = t178;

    // 0x18045e645: add rcx, rdx
    rcx = t179;

    // 0x18045e64c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5406;

    // 0x18045e650: sub rdx, rax
    rdx = t180;

    // 0x18045e653: sub rdx, rcx
    rdx = v7006;

    // 0x18045e656: mov r8, rdx
    r8 = v7014;

    // 0x18045e663: add rdx, r8
    rdx = t181;

    // 0x18045e666: add rax, qword ptr [rbp - 0x28]
    rax = t182;

    // 0x18045e66e: add rax, rcx
    rax = v7034;

    // 0x18045e67b: add rcx, rax
    rcx = t183;

    // 0x18045e67e: add rcx, rdx
    rcx = v7056;

    // 0x18045e693: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4936;

    // 0x18045e697: imul rax, rcx
    rax = t184;

    // 0x18045e6a5: imul rsi, rcx
    rsi = t185;

    // 0x18045e6b3: lea rdx, [rsi + rcx]
    rdx = t186;

    // 0x18045e6bb: sub rsi, rdx
    rsi = v7093;

    // 0x18045e6c8: add rdi, rsi
    rdi = t187;

    // 0x18045e6cb: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7115;

    // 0x18045e6d0: sub rsi, rdi
    rsi = t188;

    // 0x18045e6dd: add r8, rsi
    r8 = t189;

    // 0x18045e6e4: sub rsi, r8
    rsi = v7127;

    // 0x18045e6e7: add rcx, rsi
    rcx = t190;

    // 0x18045e6ee: sub rsi, rcx
    rsi = v7149;

    // 0x18045e6fb: add r9, rsi
    r9 = t191;

    // 0x18045e6fe: imul r9, qword ptr [rbp - 0x80]
    r9 = v7179;

    // 0x18045e703: sub rsi, r9
    rsi = t192;

    // 0x18045e710: add r10, rsi
    r10 = t193;

    // 0x18045e713: imul r10, r15
    r10 = t194;

    // 0x18045e717: add rax, qword ptr [rbp - 0x38]
    rax = t195;

    // 0x18045e71b: add rax, rdx
    rax = v7213;

    // 0x18045e71e: add rax, rdi
    rax = t196;

    // 0x18045e721: add rax, r8
    rax = v7229;

    // 0x18045e724: add rax, rcx
    rax = v7237;

    // 0x18045e727: add rax, r9
    rax = t197;

    // 0x18045e72a: add rax, r10
    rax = t198;

    // 0x18045e737: add rcx, rax
    rcx = t199;

    // 0x18045e73a: add rcx, r14
    rcx = t200;

    // 0x18045e744: pop rbp
    rbp = v2057;

    // 0x1803b12f8: mov rsp, r12
    rsp = v6785;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6813;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6134;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6837;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6850;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6413;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v7341;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7327;

    // 0x180185f57: mov r15, rcx
    r15 = v7327;

    // 0x180185f5a: imul r15, r14
    r15 = t201;

    // 0x180185f5e: mov r13, r15
    r13 = v7491;

    // 0x180185f61: shr r13, 0x20
    r13 = t202;

    // 0x180185f65: mov rbx, r15
    rbx = v7491;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t203;

    // 0x180185f6c: mov r12, r13
    r12 = v7497;

    // 0x180185f6f: mov ecx, ebx
    rcx = t204;

    // 0x180185f71: shr r12, cl
    r12 = t205;

    // 0x180185f74: xor r12, r15
    r12 = t206;

    // 0x180185f77: imul r12, r14
    r12 = t207;

    // 0x180185f7b: xor r12, rdi
    r12 = t208;

    // 0x180185f7e: shl rsi, 9
    rsi = t209;

    // 0x180185f82: or rsi, r8
    rsi = t210;

    // 0x180185f97: mov ecx, ebx
    rcx = t211;

    // 0x180185f99: shr r13, cl
    r13 = t212;

    // 0x180185f9c: xor r15, r13
    r15 = t213;

    // 0x180185f9f: imul r15, r14
    r15 = t214;

    // 0x180185fa3: xor r15, rdi
    r15 = t215;

    // 0x180185fb0: imul rax, r12
    rax = t216;

    // 0x180185fbb: neg rax
    rax = t217;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t218;

    // 0x180185fd7: neg rax
    rax = t219;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t220;

    // 0x180185ff3: neg rax
    rax = t221;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t222;

    // 0x18018600f: neg rax
    rax = t223;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t224;

    // 0x18018602e: xor r8, rdi
    r8 = t225;

    // 0x180186031: xor r8, rax
    r8 = t226;

    // 0x18018603e: imul rax, r12
    rax = t227;

    // 0x180186049: sub r9, rax
    r9 = t228;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t236;
    *(uint8_t*)0x7fff001fee7e = t237;
    *(uint8_t*)0x7fff001fee7d = t238;
    *(uint8_t*)0x7fff001fee7c = t239;
    *(uint8_t*)0x7fff001fee7b = t240;
    *(uint8_t*)0x7fff001fee7a = t241;
    *(uint8_t*)0x7fff001fee79 = t242;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t250;
    *(uint8_t*)0x7fff001feebe = t251;
    *(uint8_t*)0x7fff001feebd = t252;
    *(uint8_t*)0x7fff001feebc = t253;
    *(uint8_t*)0x7fff001feebb = t254;
    *(uint8_t*)0x7fff001feeba = t255;
    *(uint8_t*)0x7fff001feeb9 = t256;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t257;
    *(uint8_t*)0x7fff001feec6 = t258;
    *(uint8_t*)0x7fff001feec5 = t259;
    *(uint8_t*)0x7fff001feec4 = t260;
    *(uint8_t*)0x7fff001feec3 = t261;
    *(uint8_t*)0x7fff001feec2 = t262;
    *(uint8_t*)0x7fff001feec1 = t263;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t264;
    *(uint8_t*)0x7fff001feee6 = t265;
    *(uint8_t*)0x7fff001feee5 = t266;
    *(uint8_t*)0x7fff001feee4 = t267;
    *(uint8_t*)0x7fff001feee3 = t268;
    *(uint8_t*)0x7fff001feee2 = t269;
    *(uint8_t*)0x7fff001feee1 = t270;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t271;
    *(uint8_t*)0x7fff001feefe = t272;
    *(uint8_t*)0x7fff001feefd = t273;
    *(uint8_t*)0x7fff001feefc = t274;
    *(uint8_t*)0x7fff001feefb = t275;
    *(uint8_t*)0x7fff001feefa = t276;
    *(uint8_t*)0x7fff001feef9 = t277;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t278;
    *(uint8_t*)0x7fff001fef0e = t279;
    *(uint8_t*)0x7fff001fef0d = t280;
    *(uint8_t*)0x7fff001fef0c = t281;
    *(uint8_t*)0x7fff001fef0b = t282;
    *(uint8_t*)0x7fff001fef0a = t283;
    *(uint8_t*)0x7fff001fef09 = t284;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t285;
    *(uint8_t*)0x7fff001fef36 = t286;
    *(uint8_t*)0x7fff001fef35 = t287;
    *(uint8_t*)0x7fff001fef34 = t288;
    *(uint8_t*)0x7fff001fef33 = t289;
    *(uint8_t*)0x7fff001fef32 = t290;
    *(uint8_t*)0x7fff001fef31 = t291;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t299;
    *(uint8_t*)0x7fff001fef7e = t300;
    *(uint8_t*)0x7fff001fef7d = t301;
    *(uint8_t*)0x7fff001fef7c = t302;
    *(uint8_t*)0x7fff001fef7b = t303;
    *(uint8_t*)0x7fff001fef7a = t304;
    *(uint8_t*)0x7fff001fef79 = t305;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t306;
    *(uint8_t*)0x7fff001fefbe = t307;
    *(uint8_t*)0x7fff001fefbd = t308;
    *(uint8_t*)0x7fff001fefbc = t309;
    *(uint8_t*)0x7fff001fefbb = t310;
    *(uint8_t*)0x7fff001fefba = t311;
    *(uint8_t*)0x7fff001fefb9 = t312;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803aa372: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b211e8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b211f6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b21208: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180b2121a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180b2122f: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18045d8fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18045d90f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t313;
    *(uint8_t*)0x7fff001fed86 = t314;
    *(uint8_t*)0x7fff001fed85 = t315;
    *(uint8_t*)0x7fff001fed84 = t316;
    *(uint8_t*)0x7fff001fed83 = t317;
    *(uint8_t*)0x7fff001fed82 = t318;
    *(uint8_t*)0x7fff001fed81 = t319;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x18045d930: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x30fd60a77974b0e1;

    // 0x18045d933: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18045d943: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x30fd60a77974b0e2;

    // 0x18045d94a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2879;

    // 0x18045d979: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t320;
    *(uint8_t*)0x7fff001fedc6 = t321;
    *(uint8_t*)0x7fff001fedc5 = t322;
    *(uint8_t*)0x7fff001fedc4 = t323;
    *(uint8_t*)0x7fff001fedc3 = t324;
    *(uint8_t*)0x7fff001fedc2 = t325;
    *(uint8_t*)0x7fff001fedc1 = t326;
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x18045d9ea: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3064;

    // 0x18045d9f1: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x18045da26: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3033;

    // 0x18045da39: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3171;

    // 0x18045da40: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x18045dae8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3387;

    // 0x18045dafe: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x78646492aa189e72;

    // 0x18045db04: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3424;

    // 0x18045db18: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x936fc7310319b829;

    // 0x18045db1e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3456;

    // 0x18045db31: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x936fc7310319b82a;

    // 0x18045db37: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x18045dbd4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xe4;
    *(uint8_t*)0x7fff001fed16 = 0x7c;
    *(uint8_t*)0x7fff001fed15 = 0x28;
    *(uint8_t*)0x7fff001fed14 = 0xb8;
    *(uint8_t*)0x7fff001fed13 = 0x1d;
    *(uint8_t*)0x7fff001fed12 = 0xcf;
    *(uint8_t*)0x7fff001fed11 = 0x96;
    *(uint64_t*)0x7fff001fed10 = v3656;

    // 0x18045dbf2: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xf3;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0x85;
    *(uint8_t*)0x7fff001fed0c = 0x20;
    *(uint8_t*)0x7fff001fed0b = 0xfb;
    *(uint8_t*)0x7fff001fed0a = 0x9;
    *(uint8_t*)0x7fff001fed09 = 0x25;
    *(uint64_t*)0x7fff001fed08 = v3696;

    // 0x18045dbfe: mov dword ptr [rbp - 0x58], r15d
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x18045dc05: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x18045dc50: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xdc;
    *(uint8_t*)0x7fff001fed1e = 0x96;
    *(uint8_t*)0x7fff001fed1d = 0x85;
    *(uint8_t*)0x7fff001fed1c = 0x9;
    *(uint8_t*)0x7fff001fed1b = 0xb4;
    *(uint8_t*)0x7fff001fed1a = 0xc8;
    *(uint8_t*)0x7fff001fed19 = 0x73;
    *(uint64_t*)0x7fff001fed18 = v3822;

    // 0x18045dc67: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x7;
    *(uint8_t*)0x7fff001fed96 = 0x67;
    *(uint8_t*)0x7fff001fed95 = 0xa6;
    *(uint8_t*)0x7fff001fed94 = 0x49;
    *(uint8_t*)0x7fff001fed93 = 0x72;
    *(uint8_t*)0x7fff001fed92 = 0xeb;
    *(uint8_t*)0x7fff001fed91 = 0x30;
    *(uint64_t*)0x7fff001fed90 = v3505;

    // 0x18045dc8f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3897;

    // 0x18045dc9a: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3369;

    // 0x18045dcbc: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18045dcda: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3997;

    // 0x18045dd6e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t327;
    *(uint8_t*)0x7fff001fed5e = t328;
    *(uint8_t*)0x7fff001fed5d = t329;
    *(uint8_t*)0x7fff001fed5c = t330;
    *(uint8_t*)0x7fff001fed5b = t331;
    *(uint8_t*)0x7fff001fed5a = t332;
    *(uint8_t*)0x7fff001fed59 = t333;
    *(uint64_t*)0x7fff001fed58 = v4048;

    // 0x18045dd9a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t334;
    *(uint8_t*)0x7fff001fed66 = t335;
    *(uint8_t*)0x7fff001fed65 = t336;
    *(uint8_t*)0x7fff001fed64 = t337;
    *(uint8_t*)0x7fff001fed63 = t338;
    *(uint8_t*)0x7fff001fed62 = t339;
    *(uint8_t*)0x7fff001fed61 = t340;
    *(uint64_t*)0x7fff001fed60 = v4131;

    // 0x18045de05: and ecx, esi
    *(bytes<0>*)<sym> = t341;

    // 0x18045de07: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint8_t*)0x7fff001fedab = t346;
    *(uint8_t*)0x7fff001fedaa = t347;
    *(uint8_t*)0x7fff001feda9 = t348;
    *(uint64_t*)0x7fff001feda8 = v4350;

    // 0x18045de11: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4368;

    // 0x18045de2e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4420;

    // 0x18045de42: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4444;

    // 0x18045df43: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v4727;

    // 0x18045df64: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xe4;
    *(uint8_t*)0x7fff001fed3e = 0x21;
    *(uint8_t*)0x7fff001fed3d = 0x5b;
    *(uint8_t*)0x7fff001fed3c = 0x7d;
    *(uint8_t*)0x7fff001fed3b = 0x1;
    *(uint8_t*)0x7fff001fed3a = 0xfa;
    *(uint8_t*)0x7fff001fed39 = 0xb2;
    *(uint64_t*)0x7fff001fed38 = v4760;

    // 0x18045df78: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xec;
    *(uint8_t*)0x7fff001fed36 = 0x98;
    *(uint8_t*)0x7fff001fed35 = 0xe7;
    *(uint8_t*)0x7fff001fed34 = 0xea;
    *(uint8_t*)0x7fff001fed33 = 0xec;
    *(uint8_t*)0x7fff001fed32 = 0x85;
    *(uint8_t*)0x7fff001fed31 = 0x50;
    *(uint64_t*)0x7fff001fed30 = v4780;

    // 0x18045df8c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v4803;

    // 0x18045df96: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t363;
    *(uint8_t*)0x7fff001fedce = t364;
    *(uint8_t*)0x7fff001fedcd = t365;
    *(uint8_t*)0x7fff001fedcc = t366;
    *(uint8_t*)0x7fff001fedcb = t367;
    *(uint8_t*)0x7fff001fedca = t368;
    *(uint8_t*)0x7fff001fedc9 = t369;
    *(uint64_t*)0x7fff001fedc8 = v4821;

    // 0x18045dfe5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x18045dff0: and ecx, eax
    *(bytes<0>*)<sym> = t371;

    // 0x18045dff2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v4936;

    // 0x18045e039: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5020;

    // 0x18045e048: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xda;
    *(uint8_t*)0x7fff001fed26 = 0xa;
    *(uint8_t*)0x7fff001fed25 = 0x90;
    *(uint8_t*)0x7fff001fed24 = 0x5b;
    *(uint8_t*)0x7fff001fed23 = 0xc8;
    *(uint8_t*)0x7fff001fed22 = 0xb2;
    *(uint8_t*)0x7fff001fed21 = 0x91;
    *(uint64_t*)0x7fff001fed20 = v5049;

    // 0x18045e09b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x9b;
    *(uint8_t*)0x7fff001fed2e = 0xd7;
    *(uint8_t*)0x7fff001fed2d = 0x95;
    *(uint8_t*)0x7fff001fed2c = 0x5a;
    *(uint8_t*)0x7fff001fed2b = 0x3f;
    *(uint8_t*)0x7fff001fed2a = 0xb2;
    *(uint8_t*)0x7fff001fed29 = 0xe2;
    *(uint64_t*)0x7fff001fed28 = v5152;

    // 0x18045e0d5: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xca;
    *(uint8_t*)0x7fff001fee0e = 0xa3;
    *(uint8_t*)0x7fff001fee0d = 0xf8;
    *(uint8_t*)0x7fff001fee0c = 0x75;
    *(uint8_t*)0x7fff001fee0b = 0xa7;
    *(uint8_t*)0x7fff001fee0a = 0xce;
    *(uint8_t*)0x7fff001fee09 = 0x15;
    *(uint64_t*)0x7fff001fee08 = v5223;

    // 0x18045e0e1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v5238;

    // 0x18045e0e9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t379;
    *(uint8_t*)0x7fff001fed76 = t380;
    *(uint8_t*)0x7fff001fed75 = t381;
    *(uint8_t*)0x7fff001fed74 = t382;
    *(uint8_t*)0x7fff001fed73 = t383;
    *(uint8_t*)0x7fff001fed72 = t384;
    *(uint8_t*)0x7fff001fed71 = t385;
    *(uint64_t*)0x7fff001fed70 = v5251;

    // 0x18045e0f7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t386;
    *(uint8_t*)0x7fff001fed6e = t387;
    *(uint8_t*)0x7fff001fed6d = t388;
    *(uint8_t*)0x7fff001fed6c = t389;
    *(uint8_t*)0x7fff001fed6b = t390;
    *(uint8_t*)0x7fff001fed6a = t391;
    *(uint8_t*)0x7fff001fed69 = t392;
    *(uint64_t*)0x7fff001fed68 = v5264;

    // 0x18045e105: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t393;
    *(uint8_t*)0x7fff001fee1e = t394;
    *(uint8_t*)0x7fff001fee1d = t395;
    *(uint8_t*)0x7fff001fee1c = t396;
    *(uint8_t*)0x7fff001fee1b = t397;
    *(uint8_t*)0x7fff001fee1a = t398;
    *(uint8_t*)0x7fff001fee19 = t399;
    *(uint64_t*)0x7fff001fee18 = v5277;

    // 0x18045e110: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5290;

    // 0x18045e11e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x2c;
    *(uint8_t*)0x7fff001fed7e = 0xfb;
    *(uint8_t*)0x7fff001fed7d = 0x8e;
    *(uint8_t*)0x7fff001fed7c = 0xa6;
    *(uint8_t*)0x7fff001fed7b = 0x58;
    *(uint8_t*)0x7fff001fed7a = 0x28;
    *(uint8_t*)0x7fff001fed79 = 0x44;
    *(uint64_t*)0x7fff001fed78 = v5303;

    // 0x18045e12c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x2;
    *(uint8_t*)0x7fff001fede6 = 0x97;
    *(uint8_t*)0x7fff001fede5 = 0x57;
    *(uint8_t*)0x7fff001fede4 = 0xf3;
    *(uint8_t*)0x7fff001fede3 = 0xd;
    *(uint8_t*)0x7fff001fede2 = 0xab;
    *(uint8_t*)0x7fff001fede1 = 0x3;
    *(uint64_t*)0x7fff001fede0 = v5316;

    // 0x18045e182: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xc5;
    *(uint8_t*)0x7fff001fedc6 = 0x9;
    *(uint8_t*)0x7fff001fedc5 = 0x1e;
    *(uint8_t*)0x7fff001fedc4 = 0x81;
    *(uint8_t*)0x7fff001fedc3 = 0x7b;
    *(uint8_t*)0x7fff001fedc2 = 0x4c;
    *(uint8_t*)0x7fff001fedc1 = 0x7b;
    *(uint64_t*)0x7fff001fedc0 = v5406;

    // 0x18045e1a3: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5388;

    // 0x18045e241: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v5657;

    // 0x18045e2ac: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18045e2b5: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18045e2df: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18045e344: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v6021;

    // 0x18045e3fe: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v6234;

    // 0x18045e454: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v6370;

    // 0x18045e5a1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v6787;

    // 0x18045e5a9: mov qword ptr [r12 + 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = t435;
    *(uint8_t*)0x7fff001fee56 = t436;
    *(uint8_t*)0x7fff001fee55 = t437;
    *(uint8_t*)0x7fff001fee54 = t438;
    *(uint8_t*)0x7fff001fee53 = t439;
    *(uint8_t*)0x7fff001fee52 = t440;
    *(uint8_t*)0x7fff001fee51 = t441;
    *(uint64_t*)0x7fff001fee50 = v6800;

    // 0x18045e5b2: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t442;
    *(uint8_t*)0x7fff001fee7e = t443;
    *(uint8_t*)0x7fff001fee7d = t444;
    *(uint8_t*)0x7fff001fee7c = t445;
    *(uint8_t*)0x7fff001fee7b = t446;
    *(uint8_t*)0x7fff001fee7a = t447;
    *(uint8_t*)0x7fff001fee79 = t448;
    *(uint64_t*)0x7fff001fee78 = v6813;

    // 0x18045e5b7: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t449;
    *(uint8_t*)0x7fff001feebe = t450;
    *(uint8_t*)0x7fff001feebd = t451;
    *(uint8_t*)0x7fff001feebc = t452;
    *(uint8_t*)0x7fff001feebb = t453;
    *(uint8_t*)0x7fff001feeba = t454;
    *(uint8_t*)0x7fff001feeb9 = t455;
    *(uint64_t*)0x7fff001feeb8 = v6134;

    // 0x18045e5c0: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t456;
    *(uint8_t*)0x7fff001feec6 = t457;
    *(uint8_t*)0x7fff001feec5 = t458;
    *(uint8_t*)0x7fff001feec4 = t459;
    *(uint8_t*)0x7fff001feec3 = t460;
    *(uint8_t*)0x7fff001feec2 = t461;
    *(uint8_t*)0x7fff001feec1 = t462;
    *(uint64_t*)0x7fff001feec0 = v6837;

    // 0x18045e5cc: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t463;
    *(uint8_t*)0x7fff001fef0e = t464;
    *(uint8_t*)0x7fff001fef0d = t465;
    *(uint8_t*)0x7fff001fef0c = t466;
    *(uint8_t*)0x7fff001fef0b = t467;
    *(uint8_t*)0x7fff001fef0a = t468;
    *(uint8_t*)0x7fff001fef09 = t469;
    *(uint64_t*)0x7fff001fef08 = v6850;

    // 0x18045e5d4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v6413;

    // 0x18045e5dc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v6613;

    // 0x18045e5e4: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6749;

    // 0x18045e607: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6927;

    // 0x18045e681: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t484;
    *(uint8_t*)0x7fff001feff6 = t485;
    *(uint8_t*)0x7fff001feff5 = t486;
    *(uint8_t*)0x7fff001feff4 = t487;
    *(uint8_t*)0x7fff001feff3 = t488;
    *(uint8_t*)0x7fff001feff2 = t489;
    *(uint8_t*)0x7fff001feff1 = t490;
    *(uint64_t*)0x7fff001feff0 = v7064;

    // 0x1803b12fb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1803b1300;

    // 0x1803b1308: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1803b130d;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t491;
    *(uint8_t*)0x7fff001feff6 = t492;
    *(uint8_t*)0x7fff001feff5 = t493;
    *(uint8_t*)0x7fff001feff4 = t494;
    *(uint8_t*)0x7fff001feff3 = t495;
    *(uint8_t*)0x7fff001feff2 = t496;
    *(uint8_t*)0x7fff001feff1 = t497;
    *(uint64_t*)0x7fff001feff0 = v7335;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t498;
    *(uint8_t*)0x7fff001fefee = t499;
    *(uint8_t*)0x7fff001fefed = t500;
    *(uint8_t*)0x7fff001fefec = t501;
    *(uint8_t*)0x7fff001fefeb = t502;
    *(uint8_t*)0x7fff001fefea = t503;
    *(uint8_t*)0x7fff001fefe9 = t504;
    *(uint64_t*)0x7fff001fefe8 = v7339;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t505;
    *(uint8_t*)0x7fff001fefe6 = t506;
    *(uint8_t*)0x7fff001fefe5 = t507;
    *(uint8_t*)0x7fff001fefe4 = t508;
    *(uint8_t*)0x7fff001fefe3 = t509;
    *(uint8_t*)0x7fff001fefe2 = t510;
    *(uint8_t*)0x7fff001fefe1 = t511;
    *(uint64_t*)0x7fff001fefe0 = v7359;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7349;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t512;
    *(uint8_t*)0x7fff001fefd6 = t513;
    *(uint8_t*)0x7fff001fefd5 = t514;
    *(uint8_t*)0x7fff001fefd4 = t515;
    *(uint8_t*)0x7fff001fefd3 = t516;
    *(uint8_t*)0x7fff001fefd2 = t517;
    *(uint8_t*)0x7fff001fefd1 = t518;
    *(uint64_t*)0x7fff001fefd0 = v7355;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t519;
    *(uint8_t*)0x7fff001fefce = t520;
    *(uint8_t*)0x7fff001fefcd = t521;
    *(uint8_t*)0x7fff001fefcc = t522;
    *(uint8_t*)0x7fff001fefcb = t523;
    *(uint8_t*)0x7fff001fefca = t524;
    *(uint8_t*)0x7fff001fefc9 = t525;
    *(uint64_t*)0x7fff001fefc8 = v7313;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t526;
    *(uint8_t*)0x7fff001fefc6 = t527;
    *(uint8_t*)0x7fff001fefc5 = t528;
    *(uint8_t*)0x7fff001fefc4 = t529;
    *(uint8_t*)0x7fff001fefc3 = t530;
    *(uint8_t*)0x7fff001fefc2 = t531;
    *(uint8_t*)0x7fff001fefc1 = t532;
    *(uint64_t*)0x7fff001fefc0 = v7347;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xae6344e03ee343c2: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t534;
    *(uint8_t*)0x4a768e31669d3304 = t534;

    // 0xae6344e03ee343c4: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t535;
    *(uint8_t*)0x4a768e31669d3304 = t535;

    // 0xae6344e03ee343c6: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t536;
    *(uint8_t*)0x4a768e31669d3304 = t536;

    // 0xae6344e03ee343c8: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t537;
    *(uint8_t*)0x4a768e31669d3304 = t537;

    // 0xae6344e03ee343ca: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t538;
    *(uint8_t*)0x4a768e31669d3304 = t538;

    // 0xae6344e03ee343cc: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t539;
    *(uint8_t*)0x4a768e31669d3304 = t539;

    // 0xae6344e03ee343ce: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t540;
    *(uint8_t*)0x4a768e31669d3304 = t540;

    // 0xae6344e03ee343d0: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t541;
    *(uint8_t*)0x4a768e31669d3304 = t541;

    // 0xae6344e03ee343d2: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t542;
    *(uint8_t*)0x4a768e31669d3304 = t542;

    // 0xae6344e03ee343d4: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t543;
    *(uint8_t*)0x4a768e31669d3304 = t543;

    // 0xae6344e03ee343d6: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t544;
    *(uint8_t*)0x4a768e31669d3304 = t544;

    // 0xae6344e03ee343d8: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t545;
    *(uint8_t*)0x4a768e31669d3304 = t545;

    // 0xae6344e03ee343da: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t546;
    *(uint8_t*)0x4a768e31669d3304 = t546;

    // 0xae6344e03ee343dc: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t547;
    *(uint8_t*)0x4a768e31669d3304 = t547;

    // 0xae6344e03ee343de: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t548;
    *(uint8_t*)0x4a768e31669d3304 = t548;

    // 0xae6344e03ee343e0: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t549;
    *(uint8_t*)0x4a768e31669d3304 = t549;

    // 0xae6344e03ee343e2: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t550;
    *(uint8_t*)0x4a768e31669d3304 = t550;

    // 0xae6344e03ee343e4: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t551;
    *(uint8_t*)0x4a768e31669d3304 = t551;

    // 0xae6344e03ee343e6: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t552;
    *(uint8_t*)0x4a768e31669d3304 = t552;

    // 0xae6344e03ee343e8: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t553;
    *(uint8_t*)0x4a768e31669d3304 = t553;

    // 0xae6344e03ee343ea: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t554;
    *(uint8_t*)0x4a768e31669d3304 = t554;

    // 0xae6344e03ee343ec: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t555;
    *(uint8_t*)0x4a768e31669d3304 = t555;

    // 0xae6344e03ee343ee: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t556;
    *(uint8_t*)0x4a768e31669d3304 = t556;

    // 0xae6344e03ee343f0: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t557;
    *(uint8_t*)0x4a768e31669d3304 = t557;

    // 0xae6344e03ee343f2: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t558;
    *(uint8_t*)0x4a768e31669d3304 = t558;

    // 0xae6344e03ee343f4: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t559;
    *(uint8_t*)0x4a768e31669d3304 = t559;

    // 0xae6344e03ee343f6: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t560;
    *(uint8_t*)0x4a768e31669d3304 = t560;

    // 0xae6344e03ee343f8: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t561;
    *(uint8_t*)0x4a768e31669d3304 = t561;

    // 0xae6344e03ee343fa: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t562;
    *(uint8_t*)0x4a768e31669d3304 = t562;

    // 0xae6344e03ee343fc: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t563;
    *(uint8_t*)0x4a768e31669d3304 = t563;

    // 0xae6344e03ee343fe: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t564;
    *(uint8_t*)0x4a768e31669d3304 = t564;

    // 0xae6344e03ee34400: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t565;
    *(uint8_t*)0x4a768e31669d3304 = t565;

    // 0xae6344e03ee34402: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t566;
    *(uint8_t*)0x4a768e31669d3304 = t566;

    // 0xae6344e03ee34404: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t567;
    *(uint8_t*)0x4a768e31669d3304 = t567;

    // 0xae6344e03ee34406: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t568;
    *(uint8_t*)0x4a768e31669d3304 = t568;

    // 0xae6344e03ee34408: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t569;
    *(uint8_t*)0x4a768e31669d3304 = t569;

    // 0xae6344e03ee3440a: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t570;
    *(uint8_t*)0x4a768e31669d3304 = t570;

    // 0xae6344e03ee3440c: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t571;
    *(uint8_t*)0x4a768e31669d3304 = t571;

    // 0xae6344e03ee3440e: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t572;
    *(uint8_t*)0x4a768e31669d3304 = t572;

    // 0xae6344e03ee34410: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t573;
    *(uint8_t*)0x4a768e31669d3304 = t573;

    // 0xae6344e03ee34412: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t574;
    *(uint8_t*)0x4a768e31669d3304 = t574;

    // 0xae6344e03ee34414: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t575;
    *(uint8_t*)0x4a768e31669d3304 = t575;

    // 0xae6344e03ee34416: add byte ptr [rax], al
    *(uint8_t*)0x4a768e31669d3304 = t576;
    *(uint8_t*)0x4a768e31669d3304 = t576;
```
