# Devirtualized pseudocode — chain driver_140408a30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140408a30` |
| seed | `0x5d11542aac95d43d` |
| insns_emulated | `3848` |
| expected_insns | `1183` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6500d427427ceb00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1134 |
| raw mem_writes | 6531 |
| stmts after lifting | 2605 |
| constant-only writes before fold | 1504 |
| constant-only writes after fold  | 1504 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 841 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

## Final register state (meta.final_regs)

```
   rax = 0x6500d427427cd6e8
   rcx = 0xaa2ad70dcd4a9f28
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6500d427427ceb02
```

## CSE common sub-expressions

```
    t1 = (v4409 ^ v4405)
    t2 = (v4411 * v4405)
    t3 = (v4422 >> 0x3c)
    t4 = (v4431 >> 0x20)
    t5 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
    t6 = (v4440 ^ v4418)
    t7 = (v4466 * v4405)
    t8 = (v4479 ^ v4477)
    t9 = (v4481 * v4477)
   t10 = (v4492 >> 0x3c)
   t11 = (v4501 >> 0x20)
   t12 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t13 = (v4510 ^ v4488)
   t14 = (v4517 * v4477)
   t15 = (v4473 ^ v4524)
   t16 = (v4535 + v4528)
   t17 = (v4547 ^ v4545)
   t18 = (v4549 * v4545)
   t19 = (v4560 >> 0x3c)
   t20 = (v4569 >> 0x20)
   t21 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
   t22 = (v4578 ^ v4556)
   t23 = (v4585 * v4545)
   t24 = (v4592 ^ v4524)
   t25 = (v4605 ^ v4603)
   t26 = (v4607 * v4603)
   t27 = (v4618 >> 0x3c)
   t28 = (v4627 >> 0x20)
   t29 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t30 = (v4643 ^ v4596)
   t31 = (v4636 ^ v4614)
   t32 = (v4652 * v4603)
   t33 = (v4659 ^ v4524)
   t34 = (v4670 ^ v4663)
   t35 = (v4672 | v4645)
   t36 = concat(0x0, ((v4759 == 1) ? 0x1 : 0x0))
   t37 = (v4765 ^ v4763)
   t38 = (v4767 * v4763)
   t39 = (v4778 >> 0x3c)
   t40 = (v4787 >> 0x20)
   t41 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t42 = (v4796 ^ v4774)
   t43 = (v4816 * v4763)
   t44 = (v4823 ^ v4524)
   t45 = concat(0x0, ((v4849 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4895)
   t47 = (v4896 * v4537)
   t48 = (v5152 - v4907)
   t49 = (v5165 + 0x985d8)
   t50 = (v4907 + v5194)
   t51 = (v5300 - v5298)
   t52 = (v5310 + v5302)
   t53 = (v5324 ^ v5320)
   t54 = (v5326 * v5320)
   t55 = (v5337 >> 0x3c)
   t56 = (v5346 >> 0x20)
   t57 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
   t58 = (v5364 ^ v5362)
   t59 = (v5368 * v5362)
   t60 = (v5379 >> 0x3c)
   t61 = (v5388 >> 0x20)
   t62 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
   t63 = (v5355 ^ v5333)
   t64 = (v5404 * v5320)
   t65 = (v5397 ^ v5375)
   t66 = (v5415 * v5362)
   t67 = (v5462 - v5454)
   t68 = (v5411 ^ v5422)
   t69 = concat(0x0, ((v5504 == 1) ? 0x1 : 0x0))
   t70 = (v5514 ^ v5512)
   t71 = (v5516 * v5512)
   t72 = (v5527 >> 0x3c)
   t73 = (v5536 >> 0x20)
   t74 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t75 = (v5545 ^ v5523)
   t76 = (v5552 * v5512)
   t77 = (v5559 ^ v5422)
   t78 = concat(0x0, ((v5585 == 1) ? 0x1 : 0x0))
   t79 = (v5604 ^ v5602)
   t80 = (v5606 * v5602)
   t81 = (v5617 >> 0x3c)
   t82 = (v5626 >> 0x20)
   t83 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
   t84 = (v5635 ^ v5613)
   t85 = (v5659 * v5602)
   t86 = zext<?>(v5670)
   t87 = concat(extract<63:8>(v5671), (((v5504 == 1) ? 0x1 : 0x0) & ((v5585 == 1) ? 0x1 : 0x0)))
   t88 = concat(extract<63:8>(v5671), 0x0)
   t89 = (v5666 ^ v5422)
   t90 = concat(0x0, ((v5709 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5713)
   t92 = (v5725 ^ v5723)
   t93 = (v5727 * v5723)
   t94 = (v5738 >> 0x3c)
   t95 = (v5747 >> 0x20)
   t96 = (v5749 >> (zext<64>(extract<7:0>(v5740)) & 0x3f))
   t97 = (v5756 ^ v5734)
   t98 = (v5776 * v5723)
   t99 = (v5783 ^ v5422)
  t100 = (v5805 - v5454)
  t101 = (v5834 + v5826)
  t102 = (v5889 - v5881)
  t103 = (v6324 - v5454)
  t104 = (v6358 + v6350)
  t105 = (v6368 + v6370)
  t106 = (v5194 + v6372)
  t107 = (v6423 + v6415)
  t108 = (v6492 >> 0x21)
  t109 = (v6526 & v6490)
  t110 = (v6958 - v6960)
  t111 = (v6954 - v6960)
  t112 = (v6976 - v6972)
  t113 = (v6998 + v6960)
  t114 = (v6960 * v6950)
  t115 = (v7008 - v6998)
  t116 = -(v6998)
  t117 = (v7157 - v7159)
  t118 = (v7179 - v7159)
  t119 = (v7183 - v7169)
  t120 = (v7199 + v7191)
  t121 = (v7215 + v7159)
  t122 = (v7223 * v7175)
  t123 = (v7227 - v7215)
  t124 = -(v7215)
  t125 = (v7149 - v7292)
  t126 = (v7302 + v7292)
  t127 = (v7310 - v7314)
  t128 = (v7324 + v7316)
  t129 = (v7354 - v7346)
  t130 = (v7356 - v7292)
  t131 = (v7372 * v7292)
  t132 = (v7306 * v7292)
  t133 = (v7374 - v7346)
  t134 = (v7378 - v7346)
  t135 = (v7573 + v3068)
  t136 = (v7587 + v7583)
  t137 = (v6943 - v7804)
  t138 = (v7800 - v7804)
  t139 = (v7818 - v7814)
  t140 = (v7838 + v7804)
  t141 = (v7804 * v7796)
  t142 = (v7848 - v7838)
  t143 = -(v7838)
  t144 = (v7915 - v7919)
  t145 = (v7929 + v7921)
  t146 = (v7995 * v7919)
  t147 = (v7919 * v7953)
  t148 = zext<?>(v8122)
  t149 = concat(extract<63:8>(v8123), (((v5709 == 1) ? 0x1 : 0x0) & ((v5504 == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v8123), 0x0)
  t151 = (v8252 - v8250)
  t152 = (v8283 - v8250)
  t153 = (v8290 - v8275)
  t154 = (v8306 + v8298)
  t155 = (v8330 * v8250)
  t156 = (v8334 - v8322)
  t157 = (v8332 + v8350)
  t158 = -(v8350)
  t159 = (v8609 - v4907)
  t160 = (v8611 - v8619)
  t161 = (v8631 + v8629)
  t162 = (v8641 + v8619)
  t163 = (v8651 + v8643)
  t164 = (v8812 + v6471)
  t165 = (v8998 * v8996)
  t166 = (v9004 >> 0x20)
  t167 = (v9013 >> 0x3c)
  t168 = (v9006 >> (zext<64>(extract<7:0>(v9015)) & 0x3f))
  t169 = (v9022 ^ v9000)
  t170 = (v9029 * v8996)
  t171 = (v9036 ^ v8912)
  t172 = (v9060 * v9040)
  t173 = (v9066 ^ v8912)
  t174 = (v9068 ^ v9062)
  t175 = (v9040 * v8994)
  t176 = (v9086 - v9082)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v3012)
  t262 = extract<55:48>(v3012)
  t263 = extract<47:40>(v3012)
  t264 = extract<39:32>(v3012)
  t265 = extract<31:24>(v3012)
  t266 = extract<23:16>(v3012)
  t267 = extract<15:8>(v3012)
  t268 = extract<63:56>(v3025)
  t269 = extract<55:48>(v3025)
  t270 = extract<47:40>(v3025)
  t271 = extract<39:32>(v3025)
  t272 = extract<31:24>(v3025)
  t273 = extract<23:16>(v3025)
  t274 = extract<15:8>(v3025)
  t275 = extract<63:56>(v3042)
  t276 = extract<55:48>(v3042)
  t277 = extract<47:40>(v3042)
  t278 = extract<39:32>(v3042)
  t279 = extract<31:24>(v3042)
  t280 = extract<23:16>(v3042)
  t281 = extract<15:8>(v3042)
  t282 = extract<63:56>(v3068)
  t283 = extract<55:48>(v3068)
  t284 = extract<47:40>(v3068)
  t285 = extract<39:32>(v3068)
  t286 = extract<31:24>(v3068)
  t287 = extract<23:16>(v3068)
  t288 = extract<15:8>(v3068)
  t289 = extract<63:56>(v3096)
  t290 = extract<55:48>(v3096)
  t291 = extract<47:40>(v3096)
  t292 = extract<39:32>(v3096)
  t293 = extract<31:24>(v3096)
  t294 = extract<23:16>(v3096)
  t295 = extract<15:8>(v3096)
  t296 = extract<63:56>(v3109)
  t297 = extract<55:48>(v3109)
  t298 = extract<47:40>(v3109)
  t299 = extract<39:32>(v3109)
  t300 = extract<31:24>(v3109)
  t301 = extract<23:16>(v3109)
  t302 = extract<15:8>(v3109)
  t303 = extract<63:56>(v3122)
  t304 = extract<55:48>(v3122)
  t305 = extract<47:40>(v3122)
  t306 = extract<39:32>(v3122)
  t307 = extract<31:24>(v3122)
  t308 = extract<23:16>(v3122)
  t309 = extract<15:8>(v3122)
  t310 = extract<63:56>(v3135)
  t311 = extract<55:48>(v3135)
  t312 = extract<47:40>(v3135)
  t313 = extract<39:32>(v3135)
  t314 = extract<31:24>(v3135)
  t315 = extract<23:16>(v3135)
  t316 = extract<15:8>(v3135)
  t317 = extract<63:56>(v3174)
  t318 = extract<55:48>(v3174)
  t319 = extract<47:40>(v3174)
  t320 = extract<39:32>(v3174)
  t321 = extract<31:24>(v3174)
  t322 = extract<23:16>(v3174)
  t323 = extract<15:8>(v3174)
  t324 = extract<63:56>(v3040)
  t325 = extract<55:48>(v3040)
  t326 = extract<47:40>(v3040)
  t327 = extract<39:32>(v3040)
  t328 = extract<31:24>(v3040)
  t329 = extract<23:16>(v3040)
  t330 = extract<15:8>(v3040)
  t331 = extract<63:56>(v3094)
  t332 = extract<55:48>(v3094)
  t333 = extract<47:40>(v3094)
  t334 = extract<39:32>(v3094)
  t335 = extract<31:24>(v3094)
  t336 = extract<23:16>(v3094)
  t337 = extract<15:8>(v3094)
  t338 = extract<63:56>(v3623)
  t339 = extract<55:48>(v3623)
  t340 = extract<47:40>(v3623)
  t341 = extract<39:32>(v3623)
  t342 = extract<31:24>(v3623)
  t343 = extract<23:16>(v3623)
  t344 = extract<15:8>(v3623)
  t345 = (v4827 - v4834)
  t346 = (extract<31:0>(v4851) & extract<31:0>(v4761))
  t347 = extract<63:56>(v4907)
  t348 = extract<55:48>(v4907)
  t349 = extract<47:40>(v4907)
  t350 = extract<39:32>(v4907)
  t351 = extract<31:24>(v4907)
  t352 = extract<23:16>(v4907)
  t353 = extract<15:8>(v4907)
  t354 = (v5489 - v5496)
  t355 = ((v5504 == 1) ? 0x1 : 0x0)
  t356 = (v5563 - v5570)
  t357 = extract<31:0>(v5506)
  t358 = (v5687 - v5694)
  t359 = extract<31:0>(v5711)
  t360 = ((v5709 == 1) ? 0x1 : 0x0)
  t361 = extract<63:56>(v5787)
  t362 = extract<55:48>(v5787)
  t363 = extract<47:40>(v5787)
  t364 = extract<39:32>(v5787)
  t365 = extract<31:24>(v5787)
  t366 = extract<23:16>(v5787)
  t367 = extract<15:8>(v5787)
  t368 = extract<63:56>(v5454)
  t369 = extract<55:48>(v5454)
  t370 = extract<47:40>(v5454)
  t371 = extract<39:32>(v5454)
  t372 = extract<31:24>(v5454)
  t373 = extract<23:16>(v5454)
  t374 = extract<15:8>(v5454)
  t375 = extract<63:56>(v6372)
  t376 = extract<55:48>(v6372)
  t377 = extract<47:40>(v6372)
  t378 = extract<39:32>(v6372)
  t379 = extract<31:24>(v6372)
  t380 = extract<23:16>(v6372)
  t381 = extract<15:8>(v6372)
  t382 = extract<63:56>(v6471)
  t383 = extract<55:48>(v6471)
  t384 = extract<47:40>(v6471)
  t385 = extract<39:32>(v6471)
  t386 = extract<31:24>(v6471)
  t387 = extract<23:16>(v6471)
  t388 = extract<15:8>(v6471)
  t389 = extract<63:56>(v7104)
  t390 = extract<55:48>(v7104)
  t391 = extract<47:40>(v7104)
  t392 = extract<39:32>(v7104)
  t393 = extract<31:24>(v7104)
  t394 = extract<23:16>(v7104)
  t395 = extract<15:8>(v7104)
  t396 = extract<63:56>(v7094)
  t397 = extract<55:48>(v7094)
  t398 = extract<47:40>(v7094)
  t399 = extract<39:32>(v7094)
  t400 = extract<31:24>(v7094)
  t401 = extract<23:16>(v7094)
  t402 = extract<15:8>(v7094)
  t403 = extract<63:56>(v7273)
  t404 = extract<55:48>(v7273)
  t405 = extract<47:40>(v7273)
  t406 = extract<39:32>(v7273)
  t407 = extract<31:24>(v7273)
  t408 = extract<23:16>(v7273)
  t409 = extract<15:8>(v7273)
  t410 = extract<63:56>(v7452)
  t411 = extract<55:48>(v7452)
  t412 = extract<47:40>(v7452)
  t413 = extract<39:32>(v7452)
  t414 = extract<31:24>(v7452)
  t415 = extract<23:16>(v7452)
  t416 = extract<15:8>(v7452)
  t417 = extract<63:56>(v7589)
  t418 = extract<55:48>(v7589)
  t419 = extract<47:40>(v7589)
  t420 = extract<39:32>(v7589)
  t421 = extract<31:24>(v7589)
  t422 = extract<23:16>(v7589)
  t423 = extract<15:8>(v7589)
  t424 = extract<63:56>(v7894)
  t425 = extract<55:48>(v7894)
  t426 = extract<47:40>(v7894)
  t427 = extract<39:32>(v7894)
  t428 = extract<31:24>(v7894)
  t429 = extract<23:16>(v7894)
  t430 = extract<15:8>(v7894)
  t431 = extract<63:56>(v8049)
  t432 = extract<55:48>(v8049)
  t433 = extract<47:40>(v8049)
  t434 = extract<39:32>(v8049)
  t435 = extract<31:24>(v8049)
  t436 = extract<23:16>(v8049)
  t437 = extract<15:8>(v8049)
  t438 = extract<63:56>(v8378)
  t439 = extract<55:48>(v8378)
  t440 = extract<47:40>(v8378)
  t441 = extract<39:32>(v8378)
  t442 = extract<31:24>(v8378)
  t443 = extract<23:16>(v8378)
  t444 = extract<15:8>(v8378)
  t445 = extract<63:56>(v8665)
  t446 = extract<55:48>(v8665)
  t447 = extract<47:40>(v8665)
  t448 = extract<39:32>(v8665)
  t449 = extract<31:24>(v8665)
  t450 = extract<23:16>(v8665)
  t451 = extract<15:8>(v8665)
  t452 = extract<63:56>(v8868)
  t453 = extract<55:48>(v8868)
  t454 = extract<47:40>(v8868)
  t455 = extract<39:32>(v8868)
  t456 = extract<31:24>(v8868)
  t457 = extract<23:16>(v8868)
  t458 = extract<15:8>(v8868)
  t459 = extract<63:56>(v8876)
  t460 = extract<55:48>(v8876)
  t461 = extract<47:40>(v8876)
  t462 = extract<39:32>(v8876)
  t463 = extract<31:24>(v8876)
  t464 = extract<23:16>(v8876)
  t465 = extract<15:8>(v8876)
  t466 = extract<63:56>(v8908)
  t467 = extract<55:48>(v8908)
  t468 = extract<47:40>(v8908)
  t469 = extract<39:32>(v8908)
  t470 = extract<31:24>(v8908)
  t471 = extract<23:16>(v8908)
  t472 = extract<15:8>(v8908)
  t473 = extract<63:56>(v8906)
  t474 = extract<55:48>(v8906)
  t475 = extract<47:40>(v8906)
  t476 = extract<39:32>(v8906)
  t477 = extract<31:24>(v8906)
  t478 = extract<23:16>(v8906)
  t479 = extract<15:8>(v8906)
  t480 = extract<63:56>(v8992)
  t481 = extract<55:48>(v8992)
  t482 = extract<47:40>(v8992)
  t483 = extract<39:32>(v8992)
  t484 = extract<31:24>(v8992)
  t485 = extract<23:16>(v8992)
  t486 = extract<15:8>(v8992)
  t487 = extract<7:0>(v9088)
  t488 = (0x2 * extract<7:0>(v9088))
  t489 = (0x3 * extract<7:0>(v9088))
  t490 = (0x4 * extract<7:0>(v9088))
  t491 = (0x5 * extract<7:0>(v9088))
  t492 = (0x6 * extract<7:0>(v9088))
  t493 = (0x7 * extract<7:0>(v9088))
  t494 = (0x8 * extract<7:0>(v9088))
  t495 = (0x9 * extract<7:0>(v9088))
  t496 = (0xa * extract<7:0>(v9088))
  t497 = (0xb * extract<7:0>(v9088))
  t498 = (0xc * extract<7:0>(v9088))
  t499 = (0xd * extract<7:0>(v9088))
  t500 = (0xe * extract<7:0>(v9088))
  t501 = (0xf * extract<7:0>(v9088))
  t502 = (0x10 * extract<7:0>(v9088))
  t503 = (0x11 * extract<7:0>(v9088))
  t504 = (0x12 * extract<7:0>(v9088))
  t505 = (0x13 * extract<7:0>(v9088))
  t506 = (0x14 * extract<7:0>(v9088))
  t507 = (0x15 * extract<7:0>(v9088))
  t508 = (0x16 * extract<7:0>(v9088))
  t509 = (0x17 * extract<7:0>(v9088))
  t510 = (0x18 * extract<7:0>(v9088))
  t511 = (0x19 * extract<7:0>(v9088))
  t512 = (0x1a * extract<7:0>(v9088))
  t513 = (0x1b * extract<7:0>(v9088))
  t514 = (0x1c * extract<7:0>(v9088))
  t515 = (0x1d * extract<7:0>(v9088))
  t516 = (0x1e * extract<7:0>(v9088))
  t517 = (0x1f * extract<7:0>(v9088))
  t518 = (0x20 * extract<7:0>(v9088))
  t519 = (0x21 * extract<7:0>(v9088))
  t520 = (0x22 * extract<7:0>(v9088))
  t521 = (0x23 * extract<7:0>(v9088))
  t522 = (0x24 * extract<7:0>(v9088))
  t523 = (0x25 * extract<7:0>(v9088))
  t524 = (0x26 * extract<7:0>(v9088))
  t525 = (0x27 * extract<7:0>(v9088))
  t526 = (0x28 * extract<7:0>(v9088))
  t527 = (0x29 * extract<7:0>(v9088))
  t528 = (0x2a * extract<7:0>(v9088))
  t529 = (0x2b * extract<7:0>(v9088))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140042a5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141363727: mov rbp, rsp
    rbp = v2770;

    // 0x141363731: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14136373c: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141363744: mov r9, r12
    r9 = v2673;

    // 0x141363747: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141363790: mov rdi, rcx
    rdi = v2888;

    // 0x1413637c7: mov rax, rsi
    rax = v2944;

    // 0x1413637da: or rdi, rcx
    rdi = v2890;

    // 0x1413637dd: imul rdx, rdi
    rdx = v2964;

    // 0x1413637e7: mov r11, r9
    r11 = v2807;

    // 0x1413637f1: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x1413637f9: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x141363808: mov r10, qword ptr [r9 + 0x50]
    r10 = v2054;

    // 0x14136380c: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x14136381a: mov rax, qword ptr [r9 + 0xc0]
    rax = v2390;

    // 0x141363828: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x141363836: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x141363841: mov r9, qword ptr [r9 + 0xf8]
    r9 = v2053;

    // 0x141363848: mov rax, qword ptr [r11 + 0x100]
    rax = v2055;

    // 0x141363856: mov r13, qword ptr [r11 + 0x120]
    r13 = v2057;

    // 0x141363864: mov rbx, qword ptr [r11 + 0x150]
    rbx = v2403;

    // 0x14136386f: mov r14, qword ptr [r11 + 0x158]
    r14 = v2059;

    // 0x141363899: mov r11, qword ptr [r11 + 0x170]
    r11 = v2049;

    // 0x1413638c2: mov r11, rsi
    r11 = v2944;

    // 0x1413638d5: imul rbx, rdi
    rbx = v3221;

    // 0x1413638fa: mov r10, rsi
    r10 = v2944;

    // 0x14136390d: imul r11, rdi
    r11 = v3283;

    // 0x141363932: mov r9, rsi
    r9 = v2944;

    // 0x141363945: imul r10, rdi
    r10 = v3345;

    // 0x14136396a: mov r8, rsi
    r8 = v2944;

    // 0x14136397d: imul r9, rdi
    r9 = v3407;

    // 0x1413639a2: mov r8, rsi
    r8 = v2944;

    // 0x1413639b5: imul r9, rdi
    r9 = v3469;

    // 0x1413639da: mov r8, rsi
    r8 = v2944;

    // 0x1413639ed: imul r9, rdi
    r9 = v3531;

    // 0x141363a12: mov r8, rsi
    r8 = v2944;

    // 0x141363a25: imul r9, rdi
    r9 = v3593;

    // 0x141363a39: mov rax, qword ptr [rbp - 0x10]
    rax = v3122;

    // 0x141363a4e: mov rax, rsi
    rax = v2944;

    // 0x141363a8b: imul r8, rdi
    r8 = v3657;

    // 0x141363aa7: mov r8, r11
    r8 = v3726;

    // 0x141363aaa: mov r14, qword ptr [rbp - 0x90]
    r14 = v3055;

    // 0x141363ac4: imul r9, rdi
    r9 = v3750;

    // 0x141363adb: mov r8, rsi
    r8 = v2944;

    // 0x141363aee: imul r9, rdi
    r9 = v3799;

    // 0x141363b2a: mov r8, rsi
    r8 = v2944;

    // 0x141363b3d: imul r9, rdi
    r9 = v3897;

    // 0x141363b58: mov r9, rsi
    r9 = v2944;

    // 0x141363b80: imul rcx, rdi
    rcx = v3957;

    // 0x141363bcd: mov r9, rsi
    r9 = v2944;

    // 0x141363be0: imul rbx, rdi
    rbx = v4108;

    // 0x141363c0b: imul r9, rdi
    r9 = v4166;

    // 0x141363c71: mov r13, qword ptr [rbp - 0x18]
    r13 = v2858;

    // 0x141363c75: imul rdi, r13
    rdi = v4281;

    // 0x141363c89: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2828;

    // 0x141363c94: add r11, rdi
    r11 = v4308;

    // 0x141363cc7: mov rbx, rdi
    rbx = v4389;

    // 0x141363cce: mov r14, r15
    r14 = v4330;

    // 0x141363cdb: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3068;

    // 0x141363ce2: mov r9, r10
    r9 = v4407;

    // 0x141363ce5: xor r9, rdi
    r9 = t1;

    // 0x141363ce8: imul r9, rdi
    r9 = t2;

    // 0x141363cec: mov rcx, r9
    rcx = v4418;

    // 0x141363cef: shr rcx, 0x3c
    rcx = t3;

    // 0x141363cf3: mov r8, r9
    r8 = v4418;

    // 0x141363cf6: shr r8, 0x20
    r8 = t4;

    // 0x141363cfa: shr r8, cl
    r8 = t5;

    // 0x141363cfd: add rbx, rsi
    rbx = v4397;

    // 0x141363d04: xor r8, r9
    r8 = t6;

    // 0x141363d07: imul r8, rdi
    r8 = t7;

    // 0x141363d15: mov r9, r10
    r9 = v4407;

    // 0x141363d18: xor r9, rsi
    r9 = t8;

    // 0x141363d1b: imul r9, rsi
    r9 = t9;

    // 0x141363d1f: mov rcx, r9
    rcx = v4488;

    // 0x141363d22: shr rcx, 0x3c
    rcx = t10;

    // 0x141363d26: mov rdi, r9
    rdi = v4488;

    // 0x141363d29: shr rdi, 0x20
    rdi = t11;

    // 0x141363d2d: shr rdi, cl
    rdi = t12;

    // 0x141363d30: xor rdi, r9
    rdi = t13;

    // 0x141363d33: imul rdi, rsi
    rdi = t14;

    // 0x141363d37: xor r8, rdi
    r8 = t15;

    // 0x141363d44: add rsi, r8
    rsi = t16;

    // 0x141363d51: mov rbx, r10
    rbx = v4407;

    // 0x141363d54: xor rbx, r9
    rbx = t17;

    // 0x141363d57: imul rbx, r9
    rbx = t18;

    // 0x141363d5b: mov rcx, rbx
    rcx = v4556;

    // 0x141363d5e: shr rcx, 0x3c
    rcx = t19;

    // 0x141363d62: mov r8, rbx
    r8 = v4556;

    // 0x141363d65: shr r8, 0x20
    r8 = t20;

    // 0x141363d69: shr r8, cl
    r8 = t21;

    // 0x141363d6c: xor r8, rbx
    r8 = t22;

    // 0x141363d6f: imul r8, r9
    r8 = t23;

    // 0x141363d73: xor r8, rdi
    r8 = t24;

    // 0x141363d80: mov rbx, r10
    rbx = v4407;

    // 0x141363d83: xor rbx, r9
    rbx = t25;

    // 0x141363d86: imul rbx, r9
    rbx = t26;

    // 0x141363d8a: mov rcx, rbx
    rcx = v4614;

    // 0x141363d8d: shr rcx, 0x3c
    rcx = t27;

    // 0x141363d91: mov r15, rbx
    r15 = v4614;

    // 0x141363d94: shr r15, 0x20
    r15 = t28;

    // 0x141363d98: shr r15, cl
    r15 = t29;

    // 0x141363da5: xor rcx, r8
    rcx = t30;

    // 0x141363da8: xor r15, rbx
    r15 = t31;

    // 0x141363dab: imul r15, r9
    r15 = t32;

    // 0x141363daf: xor r15, rdi
    r15 = t33;

    // 0x141363dbc: xor r8, r15
    r8 = t34;

    // 0x141363df4: or r8, rcx
    r8 = t35;

    // 0x141363df7: sete bl
    rbx = t36;

    // 0x141363e04: mov r9, r10
    r9 = v4407;

    // 0x141363e07: xor r9, r8
    r9 = t37;

    // 0x141363e0a: imul r9, r8
    r9 = t38;

    // 0x141363e0e: mov rcx, r9
    rcx = v4774;

    // 0x141363e11: shr rcx, 0x3c
    rcx = t39;

    // 0x141363e15: mov r15, r9
    r15 = v4774;

    // 0x141363e18: shr r15, 0x20
    r15 = t40;

    // 0x141363e1c: shr r15, cl
    r15 = t41;

    // 0x141363e2d: xor r15, r9
    r15 = t42;

    // 0x141363e30: imul r15, r8
    r15 = t43;

    // 0x141363e34: xor r15, rdi
    r15 = t44;

    // 0x141363e47: sete r8b
    r8 = t45;

    // 0x141363e55: mov r11, qword ptr [rbp - 0x80]
    r11 = v3081;

    // 0x141363e59: mov rdi, r11
    rdi = v4855;

    // 0x141363e5c: xor rdi, rax
    rdi = v4853;

    // 0x141363e63: mov rcx, rdi
    rcx = v4866;

    // 0x141363e6a: mov rdx, rdi
    rdx = v4866;

    // 0x141363e74: and r8d, ebx
    r8 = t46;

    // 0x141363e77: imul r8, rsi
    r8 = t47;

    // 0x141363e7b: mov r10, r8
    r10 = v4903;

    // 0x141363e8f: mov rdi, r11
    rdi = v4855;

    // 0x141363e92: xor rdi, rsi
    rdi = v4920;

    // 0x141363e99: mov rcx, rdi
    rcx = v4931;

    // 0x141363ea0: mov rax, rdi
    rax = v4931;

    // 0x141363ebe: mov rdi, r11
    rdi = v4855;

    // 0x141363ec1: xor rdi, rsi
    rdi = v4978;

    // 0x141363ec8: mov rcx, rdi
    rcx = v4989;

    // 0x141363ecf: mov r8, rdi
    r8 = v4989;

    // 0x141363ed6: shr r8, cl
    r8 = v5004;

    // 0x141363f0a: mov rdi, r11
    rdi = v4855;

    // 0x141363f0d: mov r15, r11
    r15 = v4855;

    // 0x141363f10: xor rdi, rdx
    rdi = v5061;

    // 0x141363f17: mov rcx, rdi
    rcx = v5074;

    // 0x141363f1e: mov r8, rdi
    r8 = v5074;

    // 0x141363f3f: mov rdi, r13
    rdi = v4306;

    // 0x141363f5c: sub r9, r10
    r9 = t48;

    // 0x141363f5f: add r9, 0x985d8
    r9 = t49;

    // 0x141363f6d: imul r9, rdx
    r9 = v5173;

    // 0x141363f7e: mov r11, rcx
    r11 = v5209;

    // 0x141363f92: mov rdi, r15
    rdi = v5065;

    // 0x141363f95: xor rdi, rsi
    rdi = v5229;

    // 0x141363f9c: mov rcx, rdi
    rcx = v5240;

    // 0x141363fa3: mov rdx, rdi
    rdx = v5240;

    // 0x141363fbe: lea r15, [r10 + r9]
    r15 = t50;

    // 0x141363fc2: mov rax, rdx
    rax = v5280;

    // 0x141363fc5: sub rax, r15
    rax = t51;

    // 0x141363fd2: add rbx, rax
    rbx = t52;

    // 0x141363fdf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3174;

    // 0x141363fe6: mov r8, rdx
    r8 = v5322;

    // 0x141363fe9: xor r8, rdi
    r8 = t53;

    // 0x141363fec: imul r8, rdi
    r8 = t54;

    // 0x141363ff0: mov rcx, r8
    rcx = v5333;

    // 0x141363ff3: shr rcx, 0x3c
    rcx = t55;

    // 0x141363ff7: mov rsi, r8
    rsi = v5333;

    // 0x141363ffa: shr rsi, 0x20
    rsi = t56;

    // 0x141363ffe: shr rsi, cl
    rsi = t57;

    // 0x14136400b: mov rax, rdx
    rax = v5322;

    // 0x14136400e: mov r10, rdx
    r10 = v5322;

    // 0x141364011: xor rax, r13
    rax = t58;

    // 0x141364014: imul rax, r13
    rax = t59;

    // 0x141364018: mov rcx, rax
    rcx = v5375;

    // 0x14136401b: shr rcx, 0x3c
    rcx = t60;

    // 0x14136401f: mov rdx, rax
    rdx = v5375;

    // 0x141364022: shr rdx, 0x20
    rdx = t61;

    // 0x141364026: shr rdx, cl
    rdx = t62;

    // 0x141364029: xor rsi, r8
    rsi = t63;

    // 0x14136402c: imul rsi, rdi
    rsi = t64;

    // 0x141364030: xor rdx, rax
    rdx = t65;

    // 0x141364033: imul rdx, r13
    rdx = t66;

    // 0x141364045: mov r8, r14
    r8 = v4403;

    // 0x14136404b: mov r12, r15
    r12 = v5298;

    // 0x14136404e: add r12, rbx
    r12 = v5452;

    // 0x14136405b: sub r15, r12
    r15 = t67;

    // 0x141364069: xor rsi, rdx
    rsi = t68;

    // 0x141364079: sete r14b
    r14 = t69;

    // 0x14136408b: mov rsi, r10
    rsi = v5366;

    // 0x14136408e: xor rsi, rax
    rsi = t70;

    // 0x141364091: imul rsi, rax
    rsi = t71;

    // 0x141364095: mov rcx, rsi
    rcx = v5523;

    // 0x141364098: shr rcx, 0x3c
    rcx = t72;

    // 0x14136409c: mov rdi, rsi
    rdi = v5523;

    // 0x14136409f: shr rdi, 0x20
    rdi = t73;

    // 0x1413640a3: shr rdi, cl
    rdi = t74;

    // 0x1413640a6: xor rdi, rsi
    rdi = t75;

    // 0x1413640a9: imul rdi, rax
    rdi = t76;

    // 0x1413640ad: xor rdi, rdx
    rdi = t77;

    // 0x1413640bf: sete cl
    rcx = t78;

    // 0x1413640c2: mov rax, rcx
    rax = v5587;

    // 0x1413640d6: mov rsi, r10
    rsi = v5366;

    // 0x1413640d9: xor rsi, rdi
    rsi = t79;

    // 0x1413640dc: imul rsi, rdi
    rsi = t80;

    // 0x1413640e0: mov rcx, rsi
    rcx = v5613;

    // 0x1413640e3: shr rcx, 0x3c
    rcx = t81;

    // 0x1413640e7: mov r13, rsi
    r13 = v5613;

    // 0x1413640ea: shr r13, 0x20
    r13 = t82;

    // 0x1413640ee: shr r13, cl
    r13 = t83;

    // 0x1413640fb: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3819;

    // 0x1413640ff: mov r11, qword ptr [rbp - 0x20]
    r11 = v3857;

    // 0x141364107: xor r13, rsi
    r13 = t84;

    // 0x14136410a: imul r13, rdi
    r13 = t85;

    // 0x14136410e: mov edi, r14d
    rdi = t86;

    // 0x141364111: and dil, al
    rdi = t87;

    // 0x141364114: and dil, r8b
    rdi = t88;

    // 0x141364117: xor r13, rdx
    r13 = t89;

    // 0x141364129: sete cl
    rcx = t90;

    // 0x14136412c: mov r14d, ecx
    r14 = t91;

    // 0x14136413f: mov rsi, r10
    rsi = v5366;

    // 0x141364142: xor rsi, rax
    rsi = t92;

    // 0x141364145: imul rsi, rax
    rsi = t93;

    // 0x141364149: mov rcx, rsi
    rcx = v5734;

    // 0x14136414c: shr rcx, 0x3c
    rcx = t94;

    // 0x141364150: mov r8, rsi
    r8 = v5734;

    // 0x141364153: shr r8, 0x20
    r8 = t95;

    // 0x141364157: shr r8, cl
    r8 = t96;

    // 0x141364164: mov r10, qword ptr [rbp - 0x38]
    r10 = v3917;

    // 0x14136416f: xor r8, rsi
    r8 = t97;

    // 0x141364172: imul r8, rax
    r8 = t98;

    // 0x141364176: xor r8, rdx
    r8 = t99;

    // 0x14136417d: mov rax, r8
    rax = v5787;

    // 0x141364187: sub rax, r12
    rax = t100;

    // 0x14136418a: sub rax, r15
    rax = v5818;

    // 0x141364197: add r8, rax
    r8 = t101;

    // 0x1413641b4: add rax, r12
    rax = v5454;

    // 0x1413641c1: sub r10, rax
    r10 = t102;

    // 0x1413641ce: mov r14, qword ptr [rbp - 0x80]
    r14 = v3081;

    // 0x1413641d2: mov r11, r14
    r11 = v5901;

    // 0x1413641d5: xor r11, r13
    r11 = v5899;

    // 0x1413641dc: mov rcx, r11
    rcx = v5912;

    // 0x1413641e3: mov rsi, r11
    rsi = v5912;

    // 0x1413641f7: mov rdx, r14
    rdx = v5901;

    // 0x1413641fa: xor rdx, rdi
    rdx = v5941;

    // 0x141364201: mov rcx, rdx
    rcx = v5952;

    // 0x141364208: mov rax, rdx
    rax = v5952;

    // 0x141364220: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2920;

    // 0x141364263: mov rdx, r14
    rdx = v5901;

    // 0x141364266: xor rdx, rax
    rdx = v6056;

    // 0x14136426d: mov rcx, rdx
    rcx = v6067;

    // 0x141364274: mov rdi, rdx
    rdi = v6067;

    // 0x141364288: mov r13, qword ptr [rbp - 0x30]
    r13 = v4001;

    // 0x1413642ba: mov rdx, r14
    rdx = v5901;

    // 0x1413642bd: xor rdx, rax
    rdx = v6153;

    // 0x1413642c4: mov rcx, rdx
    rcx = v6164;

    // 0x1413642cb: mov rdi, rdx
    rdi = v6164;

    // 0x1413642df: mov r12, qword ptr [rbp - 0x58]
    r12 = v4128;

    // 0x141364312: mov rdx, r14
    rdx = v5901;

    // 0x141364315: xor rdx, rax
    rdx = v6238;

    // 0x14136431c: mov rcx, rdx
    rcx = v6249;

    // 0x141364323: mov rdi, rdx
    rdi = v6249;

    // 0x141364337: mov r13, qword ptr [rbp - 0x40]
    r13 = v4197;

    // 0x14136433b: mov r12, qword ptr [rbp - 0x60]
    r12 = v4235;

    // 0x141364351: mov rax, rdi
    rax = v6306;

    // 0x141364354: sub rax, qword ptr [rbp - 0xe8]
    rax = t103;

    // 0x14136435b: sub rax, r15
    rax = v6326;

    // 0x14136435e: sub rax, r8
    rax = v6334;

    // 0x141364361: sub rax, r10
    rax = v6342;

    // 0x14136436e: add rcx, rax
    rcx = t104;

    // 0x141364371: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x141364378: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4907;

    // 0x14136437f: add rax, rdx
    rax = t105;

    // 0x141364386: add r9, rax
    r9 = t106;

    // 0x141364389: add r9, qword ptr [rbp - 0xf8]
    r9 = v6391;

    // 0x141364390: add r9, qword ptr [rbp - 0xf0]
    r9 = v6399;

    // 0x141364397: add r9, r10
    r9 = v6407;

    // 0x1413643a4: add rdx, r9
    rdx = t107;

    // 0x1413643bd: add rdx, rcx
    rdx = v6425;

    // 0x1413643c4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3096;

    // 0x1413643cb: mov rax, rdx
    rax = v6490;

    // 0x1413643ce: shr rax, 0x21
    rax = t108;

    // 0x1413643d6: mov rsi, r14
    rsi = v5901;

    // 0x1413643e1: add rsi, rax
    rsi = v6501;

    // 0x1413643f1: and rax, rdx
    rax = t109;

    // 0x1413643f7: mov rdi, rsi
    rdi = v6518;

    // 0x141364402: add rdi, rax
    rdi = v6542;

    // 0x141364431: mov rax, rdi
    rax = v6563;

    // 0x141364438: mov r8, rdi
    r8 = v6563;

    // 0x141364479: mov r14, rdi
    r14 = v6563;

    // 0x1413644ba: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4447;

    // 0x1413644be: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4705;

    // 0x1413644c5: mov r8, qword ptr [rbp - 0x100]
    r8 = v4732;

    // 0x141364507: mov rsi, r13
    rsi = v6943;

    // 0x14136450a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3012;

    // 0x14136450e: sub rsi, r8
    rsi = t110;

    // 0x141364511: mov r15, qword ptr [rbp - 0x10]
    r15 = v5181;

    // 0x141364515: imul rsi, r15
    rsi = v6962;

    // 0x141364519: sub rax, r8
    rax = t111;

    // 0x14136451c: sub rax, rsi
    rax = t112;

    // 0x14136451f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5209;

    // 0x14136452a: add rax, rsi
    rax = v6972;

    // 0x14136452d: lea rdi, [rax + r8]
    rdi = t113;

    // 0x141364531: imul r8, rcx
    r8 = t114;

    // 0x141364535: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5846;

    // 0x141364539: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5472;

    // 0x14136453d: or rdx, rsi
    rdx = v7014;

    // 0x141364540: sub r8, rax
    r8 = t115;

    // 0x141364543: neg rax
    rax = t116;

    // 0x14136454e: add rdi, rax
    rdi = v7006;

    // 0x141364551: sub r8, rax
    r8 = v7023;

    // 0x141364554: mov rax, qword ptr [rbp - 0x30]
    rax = v6449;

    // 0x141364558: or rax, qword ptr [rbp - 0x38]
    rax = v6012;

    // 0x141364564: add r8, rdi
    r8 = v7054;

    // 0x141364567: mov r14, qword ptr [rbp - 0x130]
    r14 = v2807;

    // 0x14136456e: mov rax, qword ptr [rbp - 0x40]
    rax = v6471;

    // 0x141364591: mov r11, qword ptr [rbp - 0x118]
    r11 = v2805;

    // 0x14136459e: mov rcx, rdi
    rcx = v7149;

    // 0x1413645a1: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3025;

    // 0x1413645a8: sub rcx, rbx
    rcx = t117;

    // 0x1413645ab: imul rcx, r15
    rcx = v7161;

    // 0x1413645af: mov rax, r15
    rax = v6970;

    // 0x1413645c4: sub r9, rbx
    r9 = t118;

    // 0x1413645c7: sub r9, rcx
    r9 = t119;

    // 0x1413645d4: add r10, r9
    r10 = t120;

    // 0x1413645d7: mov r15, r12
    r15 = v6992;

    // 0x1413645de: add r10, rcx
    r10 = v7169;

    // 0x1413645e1: mov r9, rbx
    r9 = v7159;

    // 0x1413645e4: lea rcx, [r10 + rbx]
    rcx = t121;

    // 0x1413645e8: imul r9, r8
    r9 = t122;

    // 0x1413645ec: sub r9, r10
    r9 = t123;

    // 0x1413645ef: neg r10
    r10 = t124;

    // 0x1413645f6: add rcx, r10
    rcx = v7225;

    // 0x1413645f9: sub r9, r10
    r9 = v7231;

    // 0x1413645fc: mov r12, qword ptr [rbp - 0x68]
    r12 = v7072;

    // 0x141364604: add r9, rcx
    r9 = v7251;

    // 0x14136460b: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3042;

    // 0x141364612: sub rdi, rbx
    rdi = t125;

    // 0x141364615: imul rdi, rax
    rdi = v7294;

    // 0x14136462b: lea r8, [rdi + rbx]
    r8 = t126;

    // 0x14136462f: sub r10, r8
    r10 = t127;

    // 0x14136463c: add r9, r10
    r9 = t128;

    // 0x141364643: add r8, r9
    r8 = v7314;

    // 0x141364646: add r9, rdi
    r9 = v7302;

    // 0x141364649: mov r10, qword ptr [rbp - 0x88]
    r10 = v3174;

    // 0x141364650: sub r10, r9
    r10 = t129;

    // 0x141364653: sub r10, rbx
    r10 = t130;

    // 0x141364660: imul rdi, rbx
    rdi = t131;

    // 0x141364664: imul rcx, rbx
    rcx = t132;

    // 0x141364668: sub rdi, r9
    rdi = t133;

    // 0x14136466b: sub rcx, r9
    rcx = t134;

    // 0x141364672: add r8, r10
    r8 = v7338;

    // 0x141364675: sub rdi, r10
    rdi = v7382;

    // 0x141364678: sub rcx, r10
    rcx = v7390;

    // 0x14136467b: mov rax, qword ptr [rbp - 0x20]
    rax = v5846;

    // 0x141364683: add r8, rdi
    r8 = v7402;

    // 0x141364686: sub rcx, rdi
    rcx = v7418;

    // 0x14136468d: add rcx, r8
    rcx = v7432;

    // 0x1413646cd: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2809;

    // 0x1413646e0: or r9, qword ptr [rbp - 0xd8]
    r9 = v2888;

    // 0x1413646e7: or r9, rax
    r9 = v7525;

    // 0x1413646ea: mov rbx, rax
    rbx = v7426;

    // 0x1413646ed: or r9, r12
    r9 = v7532;

    // 0x1413646f0: imul rcx, r9
    rcx = v7479;

    // 0x1413646f7: mov r15, r14
    r15 = v7102;

    // 0x14136470b: add rcx, qword ptr [rbp - 0xb0]
    rcx = t135;

    // 0x141364712: imul rcx, r9
    rcx = v7575;

    // 0x141364720: add r8, rcx
    r8 = t136;

    // 0x141364737: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3081;

    // 0x14136473b: sub rcx, rdx
    rcx = v7610;

    // 0x141364759: mov rax, qword ptr [rbp - 0x10]
    rax = v5181;

    // 0x14136475d: imul r8, rax
    r8 = v7629;

    // 0x141364761: lea rcx, [r8 + rdx]
    rcx = v7645;

    // 0x141364772: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5209;

    // 0x14136477d: add rcx, r10
    rcx = v7649;

    // 0x141364780: add r10, r8
    r10 = v7645;

    // 0x141364786: sub r9, rdx
    r9 = v7683;

    // 0x141364796: mov r11, qword ptr [rbp - 0x18]
    r11 = v5472;

    // 0x14136479e: add rcx, r8
    rcx = v7667;

    // 0x1413647a1: add r8, r10
    r8 = v7675;

    // 0x1413647bc: add rcx, r8
    rcx = v7715;

    // 0x1413647bf: sub r9, r8
    r9 = v7737;

    // 0x1413647c6: add r9, rcx
    r9 = v7757;

    // 0x1413647e2: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3096;

    // 0x1413647e9: sub r13, r9
    r13 = t137;

    // 0x1413647ec: imul r13, rax
    r13 = v7806;

    // 0x1413647f0: sub r8, r9
    r8 = t138;

    // 0x1413647f3: sub r8, r13
    r8 = t139;

    // 0x1413647fa: add r8, r13
    r8 = v7814;

    // 0x1413647fd: lea rdx, [r8 + r9]
    rdx = t140;

    // 0x141364801: imul r9, rcx
    r9 = t141;

    // 0x141364805: sub r9, r8
    r9 = t142;

    // 0x141364808: neg r8
    r8 = t143;

    // 0x141364810: add rdx, r8
    rdx = v7846;

    // 0x141364813: sub r9, r8
    r9 = v7852;

    // 0x14136481a: mov r13, r12
    r13 = v7267;

    // 0x14136481d: add r9, rdx
    r9 = v7872;

    // 0x141364839: mov r9, qword ptr [rbp - 0x148]
    r9 = v3135;

    // 0x141364840: sub rcx, r9
    rcx = t144;

    // 0x14136484d: add rsi, rcx
    rsi = t145;

    // 0x141364850: mov rcx, r14
    rcx = v7661;

    // 0x141364853: mov r12, r14
    r12 = v7661;

    // 0x141364876: add rcx, r9
    rcx = v7919;

    // 0x141364879: add rsi, rdx
    rsi = v7931;

    // 0x141364880: add rcx, rsi
    rcx = v7959;

    // 0x141364883: sub rdx, rsi
    rdx = v7949;

    // 0x141364890: imul rsi, r9
    rsi = t146;

    // 0x141364894: imul r9, r8
    r9 = t147;

    // 0x141364898: add rsi, rdx
    rsi = v7997;

    // 0x14136489b: add r9, rdx
    r9 = v8001;

    // 0x14136489e: mov r8, r9
    r8 = v8013;

    // 0x1413648a1: mov r14, rbx
    r14 = v7539;

    // 0x1413648a8: add rcx, rsi
    rcx = v7979;

    // 0x1413648ab: sub r8, rsi
    r8 = v8021;

    // 0x1413648b2: add r8, rcx
    r8 = v8029;

    // 0x1413648b5: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3161;

    // 0x1413648cd: mov r9, qword ptr [rbp - 0x160]
    r9 = v3148;

    // 0x1413648f6: mov eax, dword ptr [rbp - 0x94]
    rax = t148;

    // 0x1413648fc: and al, byte ptr [rbp - 2]
    rax = t149;

    // 0x1413648ff: and al, byte ptr [rbp - 0xa8]
    rax = t150;

    // 0x141364908: mov r10, qword ptr [rbp - 0x110]
    r10 = v5587;

    // 0x141364919: mov rax, qword ptr [rbp - 0x38]
    rax = v6012;

    // 0x141364928: or rsi, rdx
    rsi = v8170;

    // 0x14136492b: or rsi, r10
    rsi = v8177;

    // 0x141364932: imul rsi, rcx
    rsi = v8081;

    // 0x141364959: mov r10, r15
    r10 = v7560;

    // 0x14136495c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3174;

    // 0x141364963: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3109;

    // 0x14136496a: sub rdx, rdi
    rdx = t151;

    // 0x14136496d: mov r15, r12
    r15 = v7941;

    // 0x141364970: mov rcx, r12
    rcx = v7941;

    // 0x141364973: mov r12, qword ptr [rbp - 0x10]
    r12 = v5181;

    // 0x141364977: or rcx, r12
    rcx = v8266;

    // 0x14136497a: imul rcx, rdx
    rcx = v8254;

    // 0x141364988: mov r8, qword ptr [rbp - 0x48]
    r8 = v2809;

    // 0x14136498f: sub rdx, rdi
    rdx = t152;

    // 0x141364992: sub rdx, rcx
    rdx = t153;

    // 0x14136499f: add rsi, rdx
    rsi = t154;

    // 0x1413649a2: mov rbx, r11
    rbx = v7709;

    // 0x1413649a9: add rsi, rcx
    rsi = v8275;

    // 0x1413649b6: mov rdx, rdi
    rdx = v8250;

    // 0x1413649b9: imul rcx, rdi
    rcx = t155;

    // 0x1413649bd: sub rcx, rsi
    rcx = t156;

    // 0x1413649c4: add rcx, rsi
    rcx = v8322;

    // 0x1413649c7: add rdx, rcx
    rdx = t157;

    // 0x1413649ca: neg rcx
    rcx = t158;

    // 0x1413649d1: add rcx, rdx
    rcx = v8358;

    // 0x1413649e8: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2792;

    // 0x141364a0a: sub r11, rcx
    r11 = v8408;

    // 0x141364a0d: add rcx, rdx
    rcx = v8399;

    // 0x141364a2e: sub rdi, rdx
    rdi = v8470;

    // 0x141364a39: mov r8, r11
    r8 = v8438;

    // 0x141364a3c: sub r8, rsi
    r8 = v8492;

    // 0x141364a50: mov r8, r11
    r8 = v8438;

    // 0x141364a57: sub r8, rdx
    r8 = v8518;

    // 0x141364a5a: sub r8, rdi
    r8 = v8526;

    // 0x141364a5d: sub r8, r9
    r8 = v8534;

    // 0x141364a72: add rcx, rsi
    rcx = v8446;

    // 0x141364a75: add rcx, r9
    rcx = v8564;

    // 0x141364a85: add rsi, rdx
    rsi = v8582;

    // 0x141364a8f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5787;

    // 0x141364a93: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t159;

    // 0x141364a9a: mov r9, qword ptr [rbp - 0x90]
    r9 = v3055;

    // 0x141364aa1: sub rcx, r9
    rcx = t160;

    // 0x141364aa4: mov rdx, rcx
    rdx = v8621;

    // 0x141364ab1: add rcx, rdx
    rcx = t161;

    // 0x141364ab4: mov rax, qword ptr [rbp - 0x60]
    rax = v6372;

    // 0x141364ab8: add rax, r9
    rax = t162;

    // 0x141364ac5: add rdx, rax
    rdx = t163;

    // 0x141364acc: add rdx, rcx
    rdx = v8653;

    // 0x141364ae0: mov r11, r12
    r11 = v8266;

    // 0x141364ae3: imul rcx, r12
    rcx = v8684;

    // 0x141364af1: imul r11, rdx
    r11 = v8692;

    // 0x141364b07: sub r11, rsi
    r11 = v8694;

    // 0x141364b1b: sub r11, rdi
    r11 = v8706;

    // 0x141364b2f: sub r11, r8
    r11 = v8728;

    // 0x141364b3c: add rcx, rsi
    rcx = v8770;

    // 0x141364b3f: add rcx, rdi
    rcx = v8778;

    // 0x141364b42: add rcx, r8
    rcx = v8786;

    // 0x141364b45: add rcx, r11
    rcx = v8794;

    // 0x141364b55: add rax, qword ptr [rbp - 0x40]
    rax = t164;

    // 0x141364b59: mov r12, r10
    r12 = v8248;

    // 0x141364b63: pop rbp
    rbp = v2057;

    // 0x140425af5: mov rsp, r12
    rsp = v8828;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7094;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7273;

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
    rsi = v7452;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7589;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7777;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7894;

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
    rdi = v8049;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8378;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e4f9: mov rsi, r8
    rsi = v8862;

    // 0x14010e4fc: mov rax, rcx
    rax = v8856;

    // 0x14010e4ff: movabs r8, 0xa54ed725191fd339
    r8 = 0xa54ed725191fd339;

    // 0x14010e509: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14010e513: mov r10, rdx
    r10 = v8912;

    // 0x14010e516: imul r10, r9
    r10 = t165;

    // 0x14010e51a: mov rbx, r10
    rbx = v9000;

    // 0x14010e51d: shr rbx, 0x20
    rbx = t166;

    // 0x14010e521: mov rcx, r10
    rcx = v9000;

    // 0x14010e524: shr rcx, 0x3c
    rcx = t167;

    // 0x14010e528: shr rbx, cl
    rbx = t168;

    // 0x14010e52b: xor rbx, r10
    rbx = t169;

    // 0x14010e52e: imul rbx, r9
    rbx = t170;

    // 0x14010e532: xor rbx, rdx
    rbx = t171;

    // 0x14010e538: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14010e54b: imul rax, rbx
    rax = t172;

    // 0x14010e559: xor rdi, rdx
    rdi = t173;

    // 0x14010e55c: xor rdi, rax
    rdi = t174;

    // 0x14010e55f: imul rbx, r8
    rbx = t175;

    // 0x14010e56a: sub rax, rbx
    rax = t176;

    // 0x14010e56d: mov rcx, rdi
    rcx = v9075;

    // 0x14010e570: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x140408a47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140042a6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140042a7f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141363726: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141363735: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x32;
    *(uint8_t*)0x7fff001fed56 = 0x62;
    *(uint8_t*)0x7fff001fed55 = 0x13;
    *(uint8_t*)0x7fff001fed54 = 0x1b;
    *(uint8_t*)0x7fff001fed53 = 0x81;
    *(uint8_t*)0x7fff001fed52 = 0xba;
    *(uint8_t*)0x7fff001fed51 = 0x13;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x14136375b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf843c541cb0a618e;

    // 0x141363761: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2828;

    // 0x141363774: cmp r12, rax
    *(bytes<0>*)<sym> = 0x127ae36d3c272a4a;

    // 0x14136377a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2858;

    // 0x14136378a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf843c541cb0a618d;

    // 0x141363793: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2888;

    // 0x1413637a6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc91b8523ddaf8162;

    // 0x1413637ac: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2920;

    // 0x1413637ea: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2807;

    // 0x1413637f5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t261;
    *(uint8_t*)0x7fff001fedbe = t262;
    *(uint8_t*)0x7fff001fedbd = t263;
    *(uint8_t*)0x7fff001fedbc = t264;
    *(uint8_t*)0x7fff001fedbb = t265;
    *(uint8_t*)0x7fff001fedba = t266;
    *(uint8_t*)0x7fff001fedb9 = t267;
    *(uint64_t*)0x7fff001fedb8 = v3012;

    // 0x1413637fd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t268;
    *(uint8_t*)0x7fff001fecfe = t269;
    *(uint8_t*)0x7fff001fecfd = t270;
    *(uint8_t*)0x7fff001fecfc = t271;
    *(uint8_t*)0x7fff001fecfb = t272;
    *(uint8_t*)0x7fff001fecfa = t273;
    *(uint8_t*)0x7fff001fecf9 = t274;
    *(uint64_t*)0x7fff001fecf8 = v3025;

    // 0x141363813: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t275;
    *(uint8_t*)0x7fff001fed0e = t276;
    *(uint8_t*)0x7fff001fed0d = t277;
    *(uint8_t*)0x7fff001fed0c = t278;
    *(uint8_t*)0x7fff001fed0b = t279;
    *(uint8_t*)0x7fff001fed0a = t280;
    *(uint8_t*)0x7fff001fed09 = t281;
    *(uint64_t*)0x7fff001fed08 = v3042;

    // 0x141363821: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3055;

    // 0x14136382f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t282;
    *(uint8_t*)0x7fff001fed86 = t283;
    *(uint8_t*)0x7fff001fed85 = t284;
    *(uint8_t*)0x7fff001fed84 = t285;
    *(uint8_t*)0x7fff001fed83 = t286;
    *(uint8_t*)0x7fff001fed82 = t287;
    *(uint8_t*)0x7fff001fed81 = t288;
    *(uint64_t*)0x7fff001fed80 = v3068;

    // 0x14136383d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3081;

    // 0x14136384f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t289;
    *(uint8_t*)0x7fff001fed7e = t290;
    *(uint8_t*)0x7fff001fed7d = t291;
    *(uint8_t*)0x7fff001fed7c = t292;
    *(uint8_t*)0x7fff001fed7b = t293;
    *(uint8_t*)0x7fff001fed7a = t294;
    *(uint8_t*)0x7fff001fed79 = t295;
    *(uint64_t*)0x7fff001fed78 = v3096;

    // 0x14136385d: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t296;
    *(uint8_t*)0x7fff001fece6 = t297;
    *(uint8_t*)0x7fff001fece5 = t298;
    *(uint8_t*)0x7fff001fece4 = t299;
    *(uint8_t*)0x7fff001fece3 = t300;
    *(uint8_t*)0x7fff001fece2 = t301;
    *(uint8_t*)0x7fff001fece1 = t302;
    *(uint64_t*)0x7fff001fece0 = v3109;

    // 0x14136386b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
    *(uint64_t*)0x7fff001fee20 = v3122;

    // 0x141363876: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t310;
    *(uint8_t*)0x7fff001fecee = t311;
    *(uint8_t*)0x7fff001feced = t312;
    *(uint8_t*)0x7fff001fecec = t313;
    *(uint8_t*)0x7fff001feceb = t314;
    *(uint8_t*)0x7fff001fecea = t315;
    *(uint8_t*)0x7fff001fece9 = t316;
    *(uint64_t*)0x7fff001fece8 = v3135;

    // 0x141363884: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3148;

    // 0x141363892: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3161;

    // 0x1413638a0: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t317;
    *(uint8_t*)0x7fff001fedae = t318;
    *(uint8_t*)0x7fff001fedad = t319;
    *(uint8_t*)0x7fff001fedac = t320;
    *(uint8_t*)0x7fff001fedab = t321;
    *(uint8_t*)0x7fff001fedaa = t322;
    *(uint8_t*)0x7fff001feda9 = t323;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x1413638b1: mov qword ptr [r11 + r8], rax
    *(uint8_t*)0x7fff001fecc7 = t289;
    *(uint8_t*)0x7fff001fecc6 = t290;
    *(uint8_t*)0x7fff001fecc5 = t291;
    *(uint8_t*)0x7fff001fecc4 = t292;
    *(uint8_t*)0x7fff001fecc3 = t293;
    *(uint8_t*)0x7fff001fecc2 = t294;
    *(uint8_t*)0x7fff001fecc1 = t295;
    *(uint64_t*)0x7fff001fecc0 = v3096;

    // 0x1413638e9: mov qword ptr [r11 + r8], r10
    *(uint8_t*)0x7fff001fecc7 = t324;
    *(uint8_t*)0x7fff001fecc6 = t325;
    *(uint8_t*)0x7fff001fecc5 = t326;
    *(uint8_t*)0x7fff001fecc4 = t327;
    *(uint8_t*)0x7fff001fecc3 = t328;
    *(uint8_t*)0x7fff001fecc2 = t329;
    *(uint8_t*)0x7fff001fecc1 = t330;
    *(uint64_t*)0x7fff001fecc0 = v3040;

    // 0x141363921: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fecc7 = t331;
    *(uint8_t*)0x7fff001fecc6 = t332;
    *(uint8_t*)0x7fff001fecc5 = t333;
    *(uint8_t*)0x7fff001fecc4 = t334;
    *(uint8_t*)0x7fff001fecc3 = t335;
    *(uint8_t*)0x7fff001fecc2 = t336;
    *(uint8_t*)0x7fff001fecc1 = t337;
    *(uint64_t*)0x7fff001fecc0 = v3094;

    // 0x141363959: mov qword ptr [r9 + r8], rdx
    *(uint64_t*)0x7fff001fecc0 = v3038;

    // 0x141363991: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fecc7 = t275;
    *(uint8_t*)0x7fff001fecc6 = t276;
    *(uint8_t*)0x7fff001fecc5 = t277;
    *(uint8_t*)0x7fff001fecc4 = t278;
    *(uint8_t*)0x7fff001fecc3 = t279;
    *(uint8_t*)0x7fff001fecc2 = t280;
    *(uint8_t*)0x7fff001fecc1 = t281;
    *(uint64_t*)0x7fff001fecc0 = v3042;

    // 0x1413639c9: mov qword ptr [r8 + rdx], r14
    *(uint8_t*)0x7fff001fecc7 = t310;
    *(uint8_t*)0x7fff001fecc6 = t311;
    *(uint8_t*)0x7fff001fecc5 = t312;
    *(uint8_t*)0x7fff001fecc4 = t313;
    *(uint8_t*)0x7fff001fecc3 = t314;
    *(uint8_t*)0x7fff001fecc2 = t315;
    *(uint8_t*)0x7fff001fecc1 = t316;
    *(uint64_t*)0x7fff001fecc0 = v3135;

    // 0x141363a01: mov qword ptr [r8 + rdx], r13
    *(uint8_t*)0x7fff001fecc7 = t296;
    *(uint8_t*)0x7fff001fecc6 = t297;
    *(uint8_t*)0x7fff001fecc5 = t298;
    *(uint8_t*)0x7fff001fecc4 = t299;
    *(uint8_t*)0x7fff001fecc3 = t300;
    *(uint8_t*)0x7fff001fecc2 = t301;
    *(uint8_t*)0x7fff001fecc1 = t302;
    *(uint64_t*)0x7fff001fecc0 = v3109;

    // 0x141363a3d: mov qword ptr [r8 + rdx], rax
    *(uint8_t*)0x7fff001fecc7 = t338;
    *(uint8_t*)0x7fff001fecc6 = t339;
    *(uint8_t*)0x7fff001fecc5 = t340;
    *(uint8_t*)0x7fff001fecc4 = t341;
    *(uint8_t*)0x7fff001fecc3 = t342;
    *(uint8_t*)0x7fff001fecc2 = t343;
    *(uint8_t*)0x7fff001fecc1 = t344;
    *(uint64_t*)0x7fff001fecc0 = v3623;

    // 0x141363a8f: mov qword ptr [r8 + rax], r9
    *(uint64_t*)0x7fff001fecc0 = v3694;

    // 0x141363af8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xd9;
    *(uint8_t*)0x7fff001fee0e = 0x44;
    *(uint8_t*)0x7fff001fee0d = 0x61;
    *(uint8_t*)0x7fff001fee0c = 0x54;
    *(uint8_t*)0x7fff001fee0b = 0x59;
    *(uint8_t*)0x7fff001fee0a = 0x2d;
    *(uint8_t*)0x7fff001fee09 = 0x1e;
    *(uint64_t*)0x7fff001fee08 = v3819;

    // 0x141363b19: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3857;

    // 0x141363b47: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3917;

    // 0x141363b7a: mov dword ptr [rbp - 0x70], ebx
    *(uint32_t*)0x7fff001fedc0 = 0x44c0b662;

    // 0x141363b87: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4001;

    // 0x141363b98: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0xb1;
    *(uint8_t*)0x7fff001fecf6 = 0x81;
    *(uint8_t*)0x7fff001fecf5 = 0x2f;
    *(uint8_t*)0x7fff001fecf4 = 0x6;
    *(uint8_t*)0x7fff001fecf3 = 0x5b;
    *(uint8_t*)0x7fff001fecf2 = 0xe8;
    *(uint8_t*)0x7fff001fecf1 = 0x31;
    *(uint64_t*)0x7fff001fecf0 = v4022;

    // 0x141363bae: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xf5;
    *(uint8_t*)0x7fff001fed66 = 0x81;
    *(uint8_t*)0x7fff001fed65 = 0x12;
    *(uint8_t*)0x7fff001fed64 = 0x99;
    *(uint8_t*)0x7fff001fed63 = 0xcb;
    *(uint8_t*)0x7fff001fed62 = 0xe0;
    *(uint8_t*)0x7fff001fed61 = 0x67;
    *(uint64_t*)0x7fff001fed60 = v4049;

    // 0x141363bb9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4068;

    // 0x141363bea: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4128;

    // 0x141363c0f: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x141363c1c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4197;

    // 0x141363c3d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4235;

    // 0x141363d00: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4447;

    // 0x141363dce: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x61;
    *(uint8_t*)0x7fff001fee2a = 0x24;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint32_t*)0x7fff001fee28 = 0x6124085e;

    // 0x141363ddc: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v4705;

    // 0x141363deb: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4732;

    // 0x141363e29: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001fecc0 = v3675;

    // 0x141363e44: cmp r15, rax
    *(bytes<0>*)<sym> = t345;

    // 0x141363e74: and r8d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x141363f47: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0x5e;
    *(uint8_t*)0x7fff001feded = 0xf2;
    *(uint8_t*)0x7fff001fedec = 0x35;
    *(uint8_t*)0x7fff001fedeb = 0x9e;
    *(uint8_t*)0x7fff001fedea = 0xdb;
    *(uint8_t*)0x7fff001fede9 = 0x3e;
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x141363f55: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t347;
    *(uint8_t*)0x7fff001fed76 = t348;
    *(uint8_t*)0x7fff001fed75 = t349;
    *(uint8_t*)0x7fff001fed74 = t350;
    *(uint8_t*)0x7fff001fed73 = t351;
    *(uint8_t*)0x7fff001fed72 = t352;
    *(uint8_t*)0x7fff001fed71 = t353;
    *(uint64_t*)0x7fff001fed70 = v4907;

    // 0x141363f69: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5181;

    // 0x141363f81: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5209;

    // 0x141363fb7: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x5b;
    *(uint8_t*)0x7fff001fed16 = 0xef;
    *(uint8_t*)0x7fff001fed15 = 0x8f;
    *(uint8_t*)0x7fff001fed14 = 0x77;
    *(uint8_t*)0x7fff001fed13 = 0xa5;
    *(uint8_t*)0x7fff001fed12 = 0x2d;
    *(uint8_t*)0x7fff001fed11 = 0x57;
    *(uint64_t*)0x7fff001fed10 = v5280;

    // 0x14136403b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5426;

    // 0x141364061: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5472;

    // 0x141364076: cmp rsi, rax
    *(bytes<0>*)<sym> = t354;

    // 0x14136407d: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t355;
    *(uint8_t*)0x7fff001fee2e = t355;

    // 0x1413640bc: cmp rdi, rax
    *(bytes<0>*)<sym> = t356;

    // 0x1413640c5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5587;

    // 0x141364103: mov qword ptr [rcx + rbx], r11
    *(uint64_t*)0x7fff001fecc0 = v5646;

    // 0x14136410e: mov edi, r14d
    *(bytes<0>*)<sym> = t357;

    // 0x141364126: cmp r13, rax
    *(bytes<0>*)<sym> = t358;

    // 0x14136412c: mov r14d, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x14136412f: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t360;
    *(uint32_t*)0x7fff001fed9c = t359;

    // 0x14136416b: mov dword ptr [rcx + r10], ebx
    *(uint32_t*)0x7fff001fecc0 = 0x44c0b662;

    // 0x141364179: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t361;
    *(uint8_t*)0x7fff001fedc6 = t362;
    *(uint8_t*)0x7fff001fedc5 = t363;
    *(uint8_t*)0x7fff001fedc4 = t364;
    *(uint8_t*)0x7fff001fedc3 = t365;
    *(uint8_t*)0x7fff001fedc2 = t366;
    *(uint8_t*)0x7fff001fedc1 = t367;
    *(uint64_t*)0x7fff001fedc0 = v5787;

    // 0x141364180: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t368;
    *(uint8_t*)0x7fff001fed4e = t369;
    *(uint8_t*)0x7fff001fed4d = t370;
    *(uint8_t*)0x7fff001fed4c = t371;
    *(uint8_t*)0x7fff001fed4b = t372;
    *(uint8_t*)0x7fff001fed4a = t373;
    *(uint8_t*)0x7fff001fed49 = t374;
    *(uint64_t*)0x7fff001fed48 = v5454;

    // 0x1413641a1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5846;

    // 0x1413641ad: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5868;

    // 0x14136422a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6012;

    // 0x14136423f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4afb90410d3415cd;

    // 0x14136428c: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint128_t*)0x7fff001fecc0 = 0xfffffffffffffffff5811299cbe06762;

    // 0x1413642a5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa050fb1f0f378530;

    // 0x1413642ac: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1413642e6: mov word ptr [rcx + r12], bx
    *(uint16_t*)0x7fff001fecc0 = 0x85e;

    // 0x1413642ff: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6c43e51378f9183f;

    // 0x14136433f: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001fecc7 = 0xd;
    *(uint8_t*)0x7fff001fecc6 = 0x81;
    *(uint8_t*)0x7fff001fecc5 = 0x33;
    *(uint8_t*)0x7fff001fecc4 = 0x2b;
    *(uint8_t*)0x7fff001fecc3 = 0x74;
    *(uint8_t*)0x7fff001fecc2 = 0xdd;
    *(uint8_t*)0x7fff001fecc1 = 0xed;
    *(uint64_t*)0x7fff001fecc0 = v6282;

    // 0x14136434d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xa6;
    *(uint8_t*)0x7fff001fedde = 0x22;
    *(uint8_t*)0x7fff001feddd = 0xb9;
    *(uint8_t*)0x7fff001feddc = 0x46;
    *(uint8_t*)0x7fff001feddb = 0xc1;
    *(uint8_t*)0x7fff001fedda = 0xeb;
    *(uint8_t*)0x7fff001fedd9 = 0x8b;
    *(uint64_t*)0x7fff001fedd8 = v6306;

    // 0x141364382: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v6372;

    // 0x1413643b5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6449;

    // 0x1413643c0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t382;
    *(uint8_t*)0x7fff001fedf6 = t383;
    *(uint8_t*)0x7fff001fedf5 = t384;
    *(uint8_t*)0x7fff001fedf4 = t385;
    *(uint8_t*)0x7fff001fedf3 = t386;
    *(uint8_t*)0x7fff001fedf2 = t387;
    *(uint8_t*)0x7fff001fedf1 = t388;
    *(uint64_t*)0x7fff001fedf0 = v6471;

    // 0x141364448: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141364451: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136448e: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141364495: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413644a8: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413644b5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413644cc: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v6869;

    // 0x14136454a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7016;

    // 0x14136455c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7072;

    // 0x141364572: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t389;
    *(uint8_t*)0x7fff001fee46 = t390;
    *(uint8_t*)0x7fff001fee45 = t391;
    *(uint8_t*)0x7fff001fee44 = t392;
    *(uint8_t*)0x7fff001fee43 = t393;
    *(uint8_t*)0x7fff001fee42 = t394;
    *(uint8_t*)0x7fff001fee41 = t395;
    *(uint64_t*)0x7fff001fee40 = v7104;

    // 0x141364575: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v7094;

    // 0x141364607: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v7273;

    // 0x141364690: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t410;
    *(uint8_t*)0x7fff001feece = t411;
    *(uint8_t*)0x7fff001feecd = t412;
    *(uint8_t*)0x7fff001feecc = t413;
    *(uint8_t*)0x7fff001feecb = t414;
    *(uint8_t*)0x7fff001feeca = t415;
    *(uint8_t*)0x7fff001feec9 = t416;
    *(uint64_t*)0x7fff001feec8 = v7452;

    // 0x1413646fa: mov qword ptr [r14 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7552;

    // 0x141364723: mov qword ptr [r14 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t417;
    *(uint8_t*)0x7fff001fef2e = t418;
    *(uint8_t*)0x7fff001fef2d = t419;
    *(uint8_t*)0x7fff001fef2c = t420;
    *(uint8_t*)0x7fff001fef2b = t421;
    *(uint8_t*)0x7fff001fef2a = t422;
    *(uint8_t*)0x7fff001fef29 = t423;
    *(uint64_t*)0x7fff001fef28 = v7589;

    // 0x1413647c9: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x4c;
    *(uint8_t*)0x7fff001fef36 = 0xe9;
    *(uint8_t*)0x7fff001fef35 = 0xba;
    *(uint8_t*)0x7fff001fef34 = 0x25;
    *(uint8_t*)0x7fff001fef33 = 0xcc;
    *(uint8_t*)0x7fff001fef32 = 0x47;
    *(uint8_t*)0x7fff001fef31 = 0x65;
    *(uint64_t*)0x7fff001fef30 = v7777;

    // 0x141364820: mov qword ptr [r15 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t424;
    *(uint8_t*)0x7fff001fef46 = t425;
    *(uint8_t*)0x7fff001fef45 = t426;
    *(uint8_t*)0x7fff001fef44 = t427;
    *(uint8_t*)0x7fff001fef43 = t428;
    *(uint8_t*)0x7fff001fef42 = t429;
    *(uint8_t*)0x7fff001fef41 = t430;
    *(uint64_t*)0x7fff001fef40 = v7894;

    // 0x1413648f6: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t359;

    // 0x141364944: mov qword ptr [r15 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
    *(uint64_t*)0x7fff001fef98 = v8049;

    // 0x14136494b: mov qword ptr [r15 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v8207;

    // 0x141364952: mov qword ptr [r15 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8199;

    // 0x1413649d4: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v8378;

    // 0x141364a88: mov qword ptr [r10 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8590;

    // 0x141364acf: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t445;
    *(uint8_t*)0x7fff001fefe6 = t446;
    *(uint8_t*)0x7fff001fefe5 = t447;
    *(uint8_t*)0x7fff001fefe4 = t448;
    *(uint8_t*)0x7fff001fefe3 = t449;
    *(uint8_t*)0x7fff001fefe2 = t450;
    *(uint8_t*)0x7fff001fefe1 = t451;
    *(uint64_t*)0x7fff001fefe0 = v8665;

    // 0x140425af8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x140425afd;

    // 0x140425b05: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x140425b09;

    // 0x14010e4f0: push r14
    *(uint8_t*)0x7fff001feff7 = t452;
    *(uint8_t*)0x7fff001feff6 = t453;
    *(uint8_t*)0x7fff001feff5 = t454;
    *(uint8_t*)0x7fff001feff4 = t455;
    *(uint8_t*)0x7fff001feff3 = t456;
    *(uint8_t*)0x7fff001feff2 = t457;
    *(uint8_t*)0x7fff001feff1 = t458;
    *(uint64_t*)0x7fff001feff0 = v8868;

    // 0x14010e4f2: push rsi
    *(uint8_t*)0x7fff001fefef = t459;
    *(uint8_t*)0x7fff001fefee = t460;
    *(uint8_t*)0x7fff001fefed = t461;
    *(uint8_t*)0x7fff001fefec = t462;
    *(uint8_t*)0x7fff001fefeb = t463;
    *(uint8_t*)0x7fff001fefea = t464;
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint64_t*)0x7fff001fefe8 = v8876;

    // 0x14010e4f3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t466;
    *(uint8_t*)0x7fff001fefe6 = t467;
    *(uint8_t*)0x7fff001fefe5 = t468;
    *(uint8_t*)0x7fff001fefe4 = t469;
    *(uint8_t*)0x7fff001fefe3 = t470;
    *(uint8_t*)0x7fff001fefe2 = t471;
    *(uint8_t*)0x7fff001fefe1 = t472;
    *(uint64_t*)0x7fff001fefe0 = v8908;

    // 0x14010e4f4: push rbx
    *(uint8_t*)0x7fff001fefdf = t473;
    *(uint8_t*)0x7fff001fefde = t474;
    *(uint8_t*)0x7fff001fefdd = t475;
    *(uint8_t*)0x7fff001fefdc = t476;
    *(uint8_t*)0x7fff001fefdb = t477;
    *(uint8_t*)0x7fff001fefda = t478;
    *(uint8_t*)0x7fff001fefd9 = t479;
    *(uint64_t*)0x7fff001fefd8 = v8906;

    // 0x14010e535: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff087 = t480;
    *(uint8_t*)0x7fff001ff086 = t481;
    *(uint8_t*)0x7fff001ff085 = t482;
    *(uint8_t*)0x7fff001ff084 = t483;
    *(uint8_t*)0x7fff001ff083 = t484;
    *(uint8_t*)0x7fff001ff082 = t485;
    *(uint8_t*)0x7fff001ff081 = t486;
    *(uint64_t*)0x7fff001ff080 = v8992;

    // 0x14010e570: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x10;
    *(uint8_t*)0x7fff001fefa9 = 0xe5;
    *(uint64_t*)0x7fff001fefa8 = 0x14010e572;

    // 0x6500d427427cd6e8: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t487;
    *(uint8_t*)0x6500d427427cd6e8 = t487;

    // 0x6500d427427cd6ea: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t488;
    *(uint8_t*)0x6500d427427cd6e8 = t488;

    // 0x6500d427427cd6ec: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t489;
    *(uint8_t*)0x6500d427427cd6e8 = t489;

    // 0x6500d427427cd6ee: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t490;
    *(uint8_t*)0x6500d427427cd6e8 = t490;

    // 0x6500d427427cd6f0: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t491;
    *(uint8_t*)0x6500d427427cd6e8 = t491;

    // 0x6500d427427cd6f2: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t492;
    *(uint8_t*)0x6500d427427cd6e8 = t492;

    // 0x6500d427427cd6f4: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t493;
    *(uint8_t*)0x6500d427427cd6e8 = t493;

    // 0x6500d427427cd6f6: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t494;
    *(uint8_t*)0x6500d427427cd6e8 = t494;

    // 0x6500d427427cd6f8: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t495;
    *(uint8_t*)0x6500d427427cd6e8 = t495;

    // 0x6500d427427cd6fa: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t496;
    *(uint8_t*)0x6500d427427cd6e8 = t496;

    // 0x6500d427427cd6fc: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t497;
    *(uint8_t*)0x6500d427427cd6e8 = t497;

    // 0x6500d427427cd6fe: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t498;
    *(uint8_t*)0x6500d427427cd6e8 = t498;

    // 0x6500d427427cd700: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t499;
    *(uint8_t*)0x6500d427427cd6e8 = t499;

    // 0x6500d427427cd702: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t500;
    *(uint8_t*)0x6500d427427cd6e8 = t500;

    // 0x6500d427427cd704: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t501;
    *(uint8_t*)0x6500d427427cd6e8 = t501;

    // 0x6500d427427cd706: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t502;
    *(uint8_t*)0x6500d427427cd6e8 = t502;

    // 0x6500d427427cd708: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t503;
    *(uint8_t*)0x6500d427427cd6e8 = t503;

    // 0x6500d427427cd70a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t504;
    *(uint8_t*)0x6500d427427cd6e8 = t504;

    // 0x6500d427427cd70c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t505;
    *(uint8_t*)0x6500d427427cd6e8 = t505;

    // 0x6500d427427cd70e: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t506;
    *(uint8_t*)0x6500d427427cd6e8 = t506;

    // 0x6500d427427cd710: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t507;
    *(uint8_t*)0x6500d427427cd6e8 = t507;

    // 0x6500d427427cd712: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t508;
    *(uint8_t*)0x6500d427427cd6e8 = t508;

    // 0x6500d427427cd714: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t509;
    *(uint8_t*)0x6500d427427cd6e8 = t509;

    // 0x6500d427427cd716: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t510;
    *(uint8_t*)0x6500d427427cd6e8 = t510;

    // 0x6500d427427cd718: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t511;
    *(uint8_t*)0x6500d427427cd6e8 = t511;

    // 0x6500d427427cd71a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t512;
    *(uint8_t*)0x6500d427427cd6e8 = t512;

    // 0x6500d427427cd71c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t513;
    *(uint8_t*)0x6500d427427cd6e8 = t513;

    // 0x6500d427427cd71e: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t514;
    *(uint8_t*)0x6500d427427cd6e8 = t514;

    // 0x6500d427427cd720: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t515;
    *(uint8_t*)0x6500d427427cd6e8 = t515;

    // 0x6500d427427cd722: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t516;
    *(uint8_t*)0x6500d427427cd6e8 = t516;

    // 0x6500d427427cd724: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t517;
    *(uint8_t*)0x6500d427427cd6e8 = t517;

    // 0x6500d427427cd726: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t518;
    *(uint8_t*)0x6500d427427cd6e8 = t518;

    // 0x6500d427427cd728: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t519;
    *(uint8_t*)0x6500d427427cd6e8 = t519;

    // 0x6500d427427cd72a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t520;
    *(uint8_t*)0x6500d427427cd6e8 = t520;

    // 0x6500d427427cd72c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t521;
    *(uint8_t*)0x6500d427427cd6e8 = t521;

    // 0x6500d427427cd72e: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t522;
    *(uint8_t*)0x6500d427427cd6e8 = t522;

    // 0x6500d427427cd730: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t523;
    *(uint8_t*)0x6500d427427cd6e8 = t523;

    // 0x6500d427427cd732: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t524;
    *(uint8_t*)0x6500d427427cd6e8 = t524;

    // 0x6500d427427cd734: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t525;
    *(uint8_t*)0x6500d427427cd6e8 = t525;

    // 0x6500d427427cd736: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t526;
    *(uint8_t*)0x6500d427427cd6e8 = t526;

    // 0x6500d427427cd738: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t527;
    *(uint8_t*)0x6500d427427cd6e8 = t527;

    // 0x6500d427427cd73a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t528;
    *(uint8_t*)0x6500d427427cd6e8 = t528;

    // 0x6500d427427cd73c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t529;
    *(uint8_t*)0x6500d427427cd6e8 = t529;
```
