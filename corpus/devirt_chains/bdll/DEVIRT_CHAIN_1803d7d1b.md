# Devirtualized pseudocode — chain bdll_1803d7d1b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d7d1b` |
| seed | `0x1e5719f115073a95` |
| insns_emulated | `3602` |
| expected_insns | `887` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b2288` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 892 |
| raw mem_writes | 6316 |
| stmts after lifting | 2074 |
| constant-only writes before fold | 1176 |
| constant-only writes after fold  | 1176 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 572 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b228a
```

## CSE common sub-expressions

```
    t1 = (v2818 - v3021)
    t2 = (v3442 - v3408)
    t3 = (v3452 + v3444)
    t4 = (v2805 - v3021)
    t5 = (v3478 + v3468)
    t6 = (v3485 - v3408)
    t7 = (v3509 + v3501)
    t8 = (v3408 + v3021)
    t9 = (v3579 + v3577)
   t10 = (v3434 - v3625)
   t11 = (v3640 + v3632)
   t12 = (v3652 + v3468)
   t13 = (v3659 - v3625)
   t14 = (v3689 + v3681)
   t15 = (v3625 + v3021)
   t16 = (v3731 + v3729)
   t17 = (v4359 - v4076)
   t18 = (v4409 ^ v4405)
   t19 = (v4411 * v4405)
   t20 = (v4422 >> 0x3c)
   t21 = (v4431 >> 0x20)
   t22 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t23 = (v4440 ^ v4418)
   t24 = (v4456 ^ v4454)
   t25 = (v4460 * v4454)
   t26 = (v4471 >> 0x3c)
   t27 = (v4480 >> 0x20)
   t28 = (v4482 >> (zext<64>(extract<7:0>(v4473)) & 0x3f))
   t29 = (v4447 * v4405)
   t30 = (v4489 ^ v4467)
   t31 = (v4500 * v4454)
   t32 = (v4513 ^ v4511)
   t33 = (v4515 * v4511)
   t34 = (v4526 >> 0x3c)
   t35 = (v4535 >> 0x20)
   t36 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t37 = (v4544 ^ v4522)
   t38 = (v4551 * v4511)
   t39 = (v4558 ^ v4496)
   t40 = (v4569 ^ v4562)
   t41 = (v4580 ^ v4578)
   t42 = (v4582 * v4578)
   t43 = (v4593 >> 0x3c)
   t44 = (v4602 >> 0x20)
   t45 = (v4604 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t46 = (v4611 ^ v4589)
   t47 = (v4618 * v4578)
   t48 = (v4625 ^ v4496)
   t49 = (v4636 ^ v4629)
   t50 = (v4507 ^ v4496)
   t51 = (v4663 + v4645)
   t52 = (v4638 | v4571)
   t53 = concat(0x0, ((v4685 == 1) ? 0x1 : 0x0))
   t54 = (v4691 ^ v4689)
   t55 = (v4693 * v4689)
   t56 = (v4704 >> 0x3c)
   t57 = (v4713 >> 0x20)
   t58 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t59 = (v4722 ^ v4700)
   t60 = (v4729 * v4689)
   t61 = (v4736 ^ v4496)
   t62 = concat(0x0, ((v4755 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4761)
   t64 = (v4782 ^ v4780)
   t65 = (v4784 * v4780)
   t66 = (v4795 >> 0x3c)
   t67 = (v4804 >> 0x20)
   t68 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t69 = (v4813 ^ v4791)
   t70 = (v4829 ^ v4827)
   t71 = (v4831 * v4827)
   t72 = (v4842 >> 0x3c)
   t73 = (v4851 >> 0x20)
   t74 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t75 = (v4820 * v4780)
   t76 = (v4860 ^ v4838)
   t77 = (v4871 * v4827)
   t78 = (v4878 ^ v4867)
   t79 = (v4891 ^ v4889)
   t80 = (v4893 * v4889)
   t81 = (v4904 >> 0x3c)
   t82 = (v4913 >> 0x20)
   t83 = (v4915 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
   t84 = (v4929 ^ v4882)
   t85 = (v4922 ^ v4900)
   t86 = (v4938 * v4889)
   t87 = (v4945 ^ v4867)
   t88 = (v4956 ^ v4949)
   t89 = (v4958 | v4931)
   t90 = (v4974 ^ v4972)
   t91 = (v4978 * v4972)
   t92 = (v4989 >> 0x3c)
   t93 = (v4998 >> 0x20)
   t94 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
   t95 = (v5007 ^ v4985)
   t96 = (v5014 * v4972)
   t97 = (v5021 ^ v4867)
   t98 = (v5032 ^ v5025)
   t99 = (v4665 * v4762)
  t100 = (v5067 - v5041)
  t101 = (v5034 | v4965)
  t102 = concat(0x0, ((v5086 == 1) ? 0x1 : 0x0))
  t103 = (v5114 ^ v5112)
  t104 = (v5116 * v5112)
  t105 = (v5127 >> 0x3c)
  t106 = (v5136 >> 0x20)
  t107 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
  t108 = (v5145 ^ v5123)
  t109 = (v5152 * v5112)
  t110 = (v5159 ^ v4867)
  t111 = (v5189 - v5181)
  t112 = (v5199 + v5191)
  t113 = (v5445 - v5255)
  t114 = (v5668 - v5255)
  t115 = (v5686 + v5678)
  t116 = (v5752 - v5702)
  t117 = (v6099 - v5255)
  t118 = (v6133 + v6125)
  t119 = (v5255 + v2792)
  t120 = (v6167 + v6181)
  t121 = (v6183 + v6191)
  t122 = (v6237 - v6235)
  t123 = (v6314 + v6235)
  t124 = (v6350 - v6352)
  t125 = (v6376 - v6368)
  t126 = (v6386 + v6378)
  t127 = (v6411 - v6409)
  t128 = (v6480 - v6478)
  t129 = (v6548 - v6550)
  t130 = (v6560 + v6550)
  t131 = (v6616 - v6618)
  t132 = (v6628 + v6618)
  t133 = (v6651 - v6653)
  t134 = (v6663 + v6653)
  t135 = -(v6853)
  t136 = (v6863 - v6865)
  t137 = (v6845 + v6867)
  t138 = (v6887 + v6895)
  t139 = (v6092 - v6835)
  t140 = (v6933 + v6925)
  t141 = (v6835 + v6865)
  t142 = (v6971 + v6963)
  t143 = (v7085 * v7074)
  t144 = (v7097 + v7093)
  t145 = (v7111 * v7113)
  t146 = (v7119 + v7113)
  t147 = (v7115 + v7035)
  t148 = (v7163 + v7155)
  t149 = (v7165 + v6201)
  t150 = (v7359 * v7357)
  t151 = (v7365 >> 0x20)
  t152 = (v7374 >> 0x3c)
  t153 = (v7367 >> (zext<64>(extract<7:0>(v7376)) & 0x3f))
  t154 = (v7383 ^ v7361)
  t155 = (v7392 * v7357)
  t156 = (v7399 ^ v7355)
  t157 = (v7410 * v7403)
  t158 = -(v7412)
  t159 = (v7428 * v7403)
  t160 = -(v7430)
  t161 = (v7446 * v7403)
  t162 = -(v7448)
  t163 = (v7464 * v7403)
  t164 = (v7470 ^ v7355)
  t165 = (v7472 ^ v7466)
  t166 = (v7486 * v7403)
  t167 = (v7492 - v7488)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2247)
  t225 = extract<55:48>(v2247)
  t226 = extract<47:40>(v2247)
  t227 = extract<39:32>(v2247)
  t228 = extract<31:24>(v2247)
  t229 = extract<23:16>(v2247)
  t230 = extract<15:8>(v2247)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v2956)
  t253 = extract<55:48>(v2956)
  t254 = extract<47:40>(v2956)
  t255 = extract<39:32>(v2956)
  t256 = extract<31:24>(v2956)
  t257 = extract<23:16>(v2956)
  t258 = extract<15:8>(v2956)
  t259 = extract<63:56>(v2982)
  t260 = extract<55:48>(v2982)
  t261 = extract<47:40>(v2982)
  t262 = extract<39:32>(v2982)
  t263 = extract<31:24>(v2982)
  t264 = extract<23:16>(v2982)
  t265 = extract<15:8>(v2982)
  t266 = extract<63:56>(v2995)
  t267 = extract<55:48>(v2995)
  t268 = extract<47:40>(v2995)
  t269 = extract<39:32>(v2995)
  t270 = extract<31:24>(v2995)
  t271 = extract<23:16>(v2995)
  t272 = extract<15:8>(v2995)
  t273 = extract<63:56>(v3008)
  t274 = extract<55:48>(v3008)
  t275 = extract<47:40>(v3008)
  t276 = extract<39:32>(v3008)
  t277 = extract<31:24>(v3008)
  t278 = extract<23:16>(v3008)
  t279 = extract<15:8>(v3008)
  t280 = extract<63:56>(v3036)
  t281 = extract<55:48>(v3036)
  t282 = extract<47:40>(v3036)
  t283 = extract<39:32>(v3036)
  t284 = extract<31:24>(v3036)
  t285 = extract<23:16>(v3036)
  t286 = extract<15:8>(v3036)
  t287 = extract<63:56>(v3049)
  t288 = extract<55:48>(v3049)
  t289 = extract<47:40>(v3049)
  t290 = extract<39:32>(v3049)
  t291 = extract<31:24>(v3049)
  t292 = extract<23:16>(v3049)
  t293 = extract<15:8>(v3049)
  t294 = extract<63:56>(v3021)
  t295 = extract<55:48>(v3021)
  t296 = extract<47:40>(v3021)
  t297 = extract<39:32>(v3021)
  t298 = extract<31:24>(v3021)
  t299 = extract<23:16>(v3021)
  t300 = extract<15:8>(v3021)
  t301 = extract<63:56>(v4645)
  t302 = extract<55:48>(v4645)
  t303 = extract<47:40>(v4645)
  t304 = extract<39:32>(v4645)
  t305 = extract<31:24>(v4645)
  t306 = extract<23:16>(v4645)
  t307 = extract<15:8>(v4645)
  t308 = (v4740 - v4747)
  t309 = (extract<31:0>(v4759) & extract<31:0>(v4687))
  t310 = extract<63:56>(v4762)
  t311 = extract<55:48>(v4762)
  t312 = extract<47:40>(v4762)
  t313 = extract<39:32>(v4762)
  t314 = extract<31:24>(v4761)
  t315 = extract<23:16>(v4761)
  t316 = extract<15:8>(v4761)
  t317 = extract<63:56>(v5163)
  t318 = extract<55:48>(v5163)
  t319 = extract<47:40>(v5163)
  t320 = extract<39:32>(v5163)
  t321 = extract<31:24>(v5163)
  t322 = extract<23:16>(v5163)
  t323 = extract<15:8>(v5163)
  t324 = extract<63:56>(v6201)
  t325 = extract<55:48>(v6201)
  t326 = extract<47:40>(v6201)
  t327 = extract<39:32>(v6201)
  t328 = extract<31:24>(v6201)
  t329 = extract<23:16>(v6201)
  t330 = extract<15:8>(v6201)
  t331 = extract<63:56>(v6209)
  t332 = extract<55:48>(v6209)
  t333 = extract<47:40>(v6209)
  t334 = extract<39:32>(v6209)
  t335 = extract<31:24>(v6209)
  t336 = extract<23:16>(v6209)
  t337 = extract<15:8>(v6209)
  t338 = extract<63:56>(v6318)
  t339 = extract<55:48>(v6318)
  t340 = extract<47:40>(v6318)
  t341 = extract<39:32>(v6318)
  t342 = extract<31:24>(v6318)
  t343 = extract<23:16>(v6318)
  t344 = extract<15:8>(v6318)
  t345 = extract<63:56>(v6459)
  t346 = extract<55:48>(v6459)
  t347 = extract<47:40>(v6459)
  t348 = extract<39:32>(v6459)
  t349 = extract<31:24>(v6459)
  t350 = extract<23:16>(v6459)
  t351 = extract<15:8>(v6459)
  t352 = extract<63:56>(v6529)
  t353 = extract<55:48>(v6529)
  t354 = extract<47:40>(v6529)
  t355 = extract<39:32>(v6529)
  t356 = extract<31:24>(v6529)
  t357 = extract<23:16>(v6529)
  t358 = extract<15:8>(v6529)
  t359 = extract<63:56>(v6564)
  t360 = extract<55:48>(v6564)
  t361 = extract<47:40>(v6564)
  t362 = extract<39:32>(v6564)
  t363 = extract<31:24>(v6564)
  t364 = extract<23:16>(v6564)
  t365 = extract<15:8>(v6564)
  t366 = extract<63:56>(v6632)
  t367 = extract<55:48>(v6632)
  t368 = extract<47:40>(v6632)
  t369 = extract<39:32>(v6632)
  t370 = extract<31:24>(v6632)
  t371 = extract<23:16>(v6632)
  t372 = extract<15:8>(v6632)
  t373 = extract<63:56>(v6667)
  t374 = extract<55:48>(v6667)
  t375 = extract<47:40>(v6667)
  t376 = extract<39:32>(v6667)
  t377 = extract<31:24>(v6667)
  t378 = extract<23:16>(v6667)
  t379 = extract<15:8>(v6667)
  t380 = extract<63:56>(v6981)
  t381 = extract<55:48>(v6981)
  t382 = extract<47:40>(v6981)
  t383 = extract<39:32>(v6981)
  t384 = extract<31:24>(v6981)
  t385 = extract<23:16>(v6981)
  t386 = extract<15:8>(v6981)
  t387 = extract<63:56>(v7231)
  t388 = extract<55:48>(v7231)
  t389 = extract<47:40>(v7231)
  t390 = extract<39:32>(v7231)
  t391 = extract<31:24>(v7231)
  t392 = extract<23:16>(v7231)
  t393 = extract<15:8>(v7231)
  t394 = extract<63:56>(v7235)
  t395 = extract<55:48>(v7235)
  t396 = extract<47:40>(v7235)
  t397 = extract<39:32>(v7235)
  t398 = extract<31:24>(v7235)
  t399 = extract<23:16>(v7235)
  t400 = extract<15:8>(v7235)
  t401 = extract<63:56>(v7251)
  t402 = extract<55:48>(v7251)
  t403 = extract<47:40>(v7251)
  t404 = extract<39:32>(v7251)
  t405 = extract<31:24>(v7251)
  t406 = extract<23:16>(v7251)
  t407 = extract<15:8>(v7251)
  t408 = extract<63:56>(v7209)
  t409 = extract<55:48>(v7209)
  t410 = extract<47:40>(v7209)
  t411 = extract<39:32>(v7209)
  t412 = extract<31:24>(v7209)
  t413 = extract<23:16>(v7209)
  t414 = extract<15:8>(v7209)
  t415 = extract<63:56>(v7243)
  t416 = extract<55:48>(v7243)
  t417 = extract<47:40>(v7243)
  t418 = extract<39:32>(v7243)
  t419 = extract<31:24>(v7243)
  t420 = extract<23:16>(v7243)
  t421 = extract<15:8>(v7243)
  t422 = extract<7:0>(v7488)
  t423 = (0x2 * extract<7:0>(v7488))
  t424 = (0x3 * extract<7:0>(v7488))
  t425 = (0x4 * extract<7:0>(v7488))
  t426 = (0x5 * extract<7:0>(v7488))
  t427 = (0x6 * extract<7:0>(v7488))
  t428 = (0x7 * extract<7:0>(v7488))
  t429 = (0x8 * extract<7:0>(v7488))
  t430 = (0x9 * extract<7:0>(v7488))
  t431 = (0xa * extract<7:0>(v7488))
  t432 = (0xb * extract<7:0>(v7488))
  t433 = (0xc * extract<7:0>(v7488))
  t434 = (0xd * extract<7:0>(v7488))
  t435 = (0xe * extract<7:0>(v7488))
  t436 = (0xf * extract<7:0>(v7488))
  t437 = (0x10 * extract<7:0>(v7488))
  t438 = (0x11 * extract<7:0>(v7488))
  t439 = (0x12 * extract<7:0>(v7488))
  t440 = (0x13 * extract<7:0>(v7488))
  t441 = (0x14 * extract<7:0>(v7488))
  t442 = (0x15 * extract<7:0>(v7488))
  t443 = (0x16 * extract<7:0>(v7488))
  t444 = (0x17 * extract<7:0>(v7488))
  t445 = (0x18 * extract<7:0>(v7488))
  t446 = (0x19 * extract<7:0>(v7488))
  t447 = (0x1a * extract<7:0>(v7488))
  t448 = (0x1b * extract<7:0>(v7488))
  t449 = (0x1c * extract<7:0>(v7488))
  t450 = (0x1d * extract<7:0>(v7488))
  t451 = (0x1e * extract<7:0>(v7488))
  t452 = (0x1f * extract<7:0>(v7488))
  t453 = (0x20 * extract<7:0>(v7488))
  t454 = (0x21 * extract<7:0>(v7488))
  t455 = (0x22 * extract<7:0>(v7488))
  t456 = (0x23 * extract<7:0>(v7488))
  t457 = (0x24 * extract<7:0>(v7488))
  t458 = (0x25 * extract<7:0>(v7488))
  t459 = (0x26 * extract<7:0>(v7488))
  t460 = (0x27 * extract<7:0>(v7488))
  t461 = (0x28 * extract<7:0>(v7488))
  t462 = (0x29 * extract<7:0>(v7488))
  t463 = (0x2a * extract<7:0>(v7488))
  t464 = (0x2b * extract<7:0>(v7488))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18100d624: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f5d8c1: mov rbp, rsp
    rbp = v2770;

    // 0x180f5d8cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f5d8d3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180f5d8db: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180f5d8f7: mov rax, rdi
    rax = v2818;

    // 0x180f5d8fd: mov rdx, rax
    rdx = v2822;

    // 0x180f5d938: mov r15, r11
    r15 = v2886;

    // 0x180f5d951: mov r14, r9
    r14 = v2867;

    // 0x180f5d957: imul r8, rdx
    r8 = v2842;

    // 0x180f5d97b: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180f5d984: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180f5d990: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180f5d99c: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180f5d9ab: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180f5d9ba: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x180f5d9d1: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x180f5d9e0: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180f5d9ec: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180f5da16: mov r8, rax
    r8 = v2822;

    // 0x180f5da29: imul r9, rdx
    r9 = v3109;

    // 0x180f5da3d: mov rsi, qword ptr [r8 + rsi]
    rsi = v2948;

    // 0x180f5da55: mov r8, rax
    r8 = v2822;

    // 0x180f5da68: imul r9, rdx
    r9 = v3173;

    // 0x180f5da7c: mov rsi, qword ptr [r8 + rsi]
    rsi = v2948;

    // 0x180f5da94: mov r8, rax
    r8 = v2822;

    // 0x180f5daa7: imul r9, rdx
    r9 = v3237;

    // 0x180f5dabb: mov rsi, qword ptr [r8 + rsi]
    rsi = v2948;

    // 0x180f5dad0: mov r8, rax
    r8 = v2822;

    // 0x180f5dae3: imul r9, rdx
    r9 = v3301;

    // 0x180f5daf7: mov rsi, qword ptr [r8 + rsi]
    rsi = v2948;

    // 0x180f5db1f: imul r8, rdx
    r8 = v3363;

    // 0x180f5db33: mov rax, qword ptr [rax + rsi]
    rax = v2948;

    // 0x180f5db5f: sub rdi, r11
    rdi = t1;

    // 0x180f5db62: mov rsi, rdi
    rsi = v3434;

    // 0x180f5db65: sub rsi, rdx
    rsi = t2;

    // 0x180f5db72: add r8, rsi
    r8 = t3;

    // 0x180f5db75: mov rsi, r8
    rsi = v3454;

    // 0x180f5db7c: sub rcx, r11
    rcx = t4;

    // 0x180f5db8c: add r9, rcx
    r9 = t5;

    // 0x180f5db8f: sub r9, rdx
    r9 = t6;

    // 0x180f5db92: sub r9, rsi
    r9 = v3493;

    // 0x180f5db9f: add r10, r9
    r10 = t7;

    // 0x180f5dba2: add rdx, r11
    rdx = t8;

    // 0x180f5dbac: add rdx, rsi
    rdx = v3519;

    // 0x180f5dbaf: sub r8, rsi
    r8 = v3454;

    // 0x180f5dbba: sub r8, r10
    r8 = v3546;

    // 0x180f5dbc7: add r10, rdx
    r10 = v3538;

    // 0x180f5dbca: add r10, rax
    r10 = t9;

    // 0x180f5dbea: sub rdi, r8
    rdi = t10;

    // 0x180f5dbf7: add r9, rdi
    r9 = t11;

    // 0x180f5dc07: add rdi, rcx
    rdi = t12;

    // 0x180f5dc0a: mov rcx, r9
    rcx = v3642;

    // 0x180f5dc11: sub rdi, r8
    rdi = t13;

    // 0x180f5dc14: sub rdi, rcx
    rdi = v3673;

    // 0x180f5dc21: add r10, rdi
    r10 = t14;

    // 0x180f5dc24: lea rdi, [r8 + r11]
    rdi = t15;

    // 0x180f5dc28: add rdi, rcx
    rdi = v3699;

    // 0x180f5dc2b: sub r9, rcx
    r9 = v3642;

    // 0x180f5dc32: sub r9, r10
    r9 = v3709;

    // 0x180f5dc3f: add r10, rdi
    r10 = v3701;

    // 0x180f5dc42: add r10, r8
    r10 = t16;

    // 0x180f5dc5f: mov r11, rax
    r11 = v3751;

    // 0x180f5dc87: mov r11, rax
    r11 = v3751;

    // 0x180f5dcaf: and r9, r11
    r9 = v3833;

    // 0x180f5dcc0: mov r14, rsi
    r14 = v3610;

    // 0x180f5dce2: or r10, r14
    r10 = v3924;

    // 0x180f5dd05: mov r15, rax
    r15 = v3751;

    // 0x180f5dd08: xor r15, r14
    r15 = v4036;

    // 0x180f5dd0f: mov rcx, r15
    rcx = v4047;

    // 0x180f5dd16: mov r11, r15
    r11 = v4047;

    // 0x180f5dd20: or r10, rbx
    r10 = v4020;

    // 0x180f5dd34: mov r14, rax
    r14 = v3751;

    // 0x180f5dd37: xor r14, rbx
    r14 = v4094;

    // 0x180f5dd3e: mov rcx, r14
    rcx = v4105;

    // 0x180f5dd45: mov r15, r14
    r15 = v4105;

    // 0x180f5dd70: mov r15, rax
    r15 = v3751;

    // 0x180f5dd7a: xor r15, rbx
    r15 = v4161;

    // 0x180f5dd81: mov rcx, r15
    rcx = v4183;

    // 0x180f5dd8f: mov r12, r15
    r12 = v4183;

    // 0x180f5ddc2: xor rax, r14
    rax = v4266;

    // 0x180f5ddc9: mov rcx, rax
    rcx = v4275;

    // 0x180f5ddd0: mov r12, rax
    r12 = v4275;

    // 0x180f5ddfd: mov rax, qword ptr [rbp - 0x38]
    rax = v3049;

    // 0x180f5de01: sub rax, r10
    rax = t17;

    // 0x180f5de08: add rax, r10
    rax = v4076;

    // 0x180f5de2a: mov r9, qword ptr [rbp - 0x28]
    r9 = v2956;

    // 0x180f5de2e: mov rdi, r9
    rdi = v4407;

    // 0x180f5de31: xor rdi, rdx
    rdi = t18;

    // 0x180f5de34: imul rdi, rdx
    rdi = t19;

    // 0x180f5de38: mov rcx, rdi
    rcx = v4418;

    // 0x180f5de3b: shr rcx, 0x3c
    rcx = t20;

    // 0x180f5de3f: mov rsi, rdi
    rsi = v4418;

    // 0x180f5de42: shr rsi, 0x20
    rsi = t21;

    // 0x180f5de46: shr rsi, cl
    rsi = t22;

    // 0x180f5de49: xor rsi, rdi
    rsi = t23;

    // 0x180f5de56: mov r8, r9
    r8 = v4407;

    // 0x180f5de59: mov r11, r9
    r11 = v4407;

    // 0x180f5de5c: xor r8, rdi
    r8 = t24;

    // 0x180f5de5f: imul r8, rdi
    r8 = t25;

    // 0x180f5de63: mov rcx, r8
    rcx = v4467;

    // 0x180f5de66: shr rcx, 0x3c
    rcx = t26;

    // 0x180f5de6a: mov rax, r8
    rax = v4467;

    // 0x180f5de6d: shr rax, 0x20
    rax = t27;

    // 0x180f5de71: shr rax, cl
    rax = t28;

    // 0x180f5de74: imul rsi, rdx
    rsi = t29;

    // 0x180f5de78: xor rax, r8
    rax = t30;

    // 0x180f5de7b: imul rax, rdi
    rax = t31;

    // 0x180f5de89: mov rdi, r9
    rdi = v4407;

    // 0x180f5de8c: xor rdi, rdx
    rdi = t32;

    // 0x180f5de8f: imul rdi, rdx
    rdi = t33;

    // 0x180f5de93: mov rcx, rdi
    rcx = v4522;

    // 0x180f5de96: shr rcx, 0x3c
    rcx = t34;

    // 0x180f5de9a: mov r9, rdi
    r9 = v4522;

    // 0x180f5de9d: shr r9, 0x20
    r9 = t35;

    // 0x180f5dea1: shr r9, cl
    r9 = t36;

    // 0x180f5dea4: xor r9, rdi
    r9 = t37;

    // 0x180f5dea7: imul r9, rdx
    r9 = t38;

    // 0x180f5deab: xor r9, rsi
    r9 = t39;

    // 0x180f5deb8: xor r8, r9
    r8 = t40;

    // 0x180f5dec5: mov rdi, r11
    rdi = v4458;

    // 0x180f5dec8: xor rdi, rdx
    rdi = t41;

    // 0x180f5decb: imul rdi, rdx
    rdi = t42;

    // 0x180f5decf: mov rcx, rdi
    rcx = v4589;

    // 0x180f5ded2: shr rcx, 0x3c
    rcx = t43;

    // 0x180f5ded6: mov r9, rdi
    r9 = v4589;

    // 0x180f5ded9: shr r9, 0x20
    r9 = t44;

    // 0x180f5dedd: shr r9, cl
    r9 = t45;

    // 0x180f5dee0: xor r9, rdi
    r9 = t46;

    // 0x180f5dee3: imul r9, rdx
    r9 = t47;

    // 0x180f5dee7: xor r9, rsi
    r9 = t48;

    // 0x180f5def4: xor rcx, r9
    rcx = t49;

    // 0x180f5def7: xor rax, rsi
    rax = t50;

    // 0x180f5df0b: add rdx, rax
    rdx = t51;

    // 0x180f5df10: or rcx, r8
    rcx = t52;

    // 0x180f5df13: sete dil
    rdi = t53;

    // 0x180f5df21: mov r9, r11
    r9 = v4458;

    // 0x180f5df24: xor r9, r8
    r9 = t54;

    // 0x180f5df27: imul r9, r8
    r9 = t55;

    // 0x180f5df2b: mov rcx, r9
    rcx = v4700;

    // 0x180f5df2e: shr rcx, 0x3c
    rcx = t56;

    // 0x180f5df32: mov r10, r9
    r10 = v4700;

    // 0x180f5df35: shr r10, 0x20
    r10 = t57;

    // 0x180f5df39: shr r10, cl
    r10 = t58;

    // 0x180f5df3c: xor r10, r9
    r10 = t59;

    // 0x180f5df3f: imul r10, r8
    r10 = t60;

    // 0x180f5df43: xor r10, rsi
    r10 = t61;

    // 0x180f5df58: sete al
    rax = t62;

    // 0x180f5df5b: and eax, edi
    rax = t63;

    // 0x180f5df6e: mov r8, r11
    r8 = v4458;

    // 0x180f5df71: xor r8, rdi
    r8 = t64;

    // 0x180f5df74: imul r8, rdi
    r8 = t65;

    // 0x180f5df78: mov rcx, r8
    rcx = v4791;

    // 0x180f5df7b: shr rcx, 0x3c
    rcx = t66;

    // 0x180f5df7f: mov rsi, r8
    rsi = v4791;

    // 0x180f5df82: shr rsi, 0x20
    rsi = t67;

    // 0x180f5df86: shr rsi, cl
    rsi = t68;

    // 0x180f5df89: xor rsi, r8
    rsi = t69;

    // 0x180f5df96: mov r10, r11
    r10 = v4458;

    // 0x180f5df99: xor r10, r9
    r10 = t70;

    // 0x180f5df9c: imul r10, r9
    r10 = t71;

    // 0x180f5dfa0: mov rcx, r10
    rcx = v4838;

    // 0x180f5dfa3: shr rcx, 0x3c
    rcx = t72;

    // 0x180f5dfa7: mov r8, r10
    r8 = v4838;

    // 0x180f5dfaa: shr r8, 0x20
    r8 = t73;

    // 0x180f5dfae: shr r8, cl
    r8 = t74;

    // 0x180f5dfb1: imul rsi, rdi
    rsi = t75;

    // 0x180f5dfb5: xor r8, r10
    r8 = t76;

    // 0x180f5dfb8: imul r8, r9
    r8 = t77;

    // 0x180f5dfbc: xor r8, rsi
    r8 = t78;

    // 0x180f5dfc9: mov r9, r11
    r9 = v4458;

    // 0x180f5dfcc: xor r9, rdi
    r9 = t79;

    // 0x180f5dfcf: imul r9, rdi
    r9 = t80;

    // 0x180f5dfd3: mov rcx, r9
    rcx = v4900;

    // 0x180f5dfd6: shr rcx, 0x3c
    rcx = t81;

    // 0x180f5dfda: mov r10, r9
    r10 = v4900;

    // 0x180f5dfdd: shr r10, 0x20
    r10 = t82;

    // 0x180f5dfe1: shr r10, cl
    r10 = t83;

    // 0x180f5dfee: xor rcx, r8
    rcx = t84;

    // 0x180f5dff1: xor r10, r9
    r10 = t85;

    // 0x180f5dff4: imul r10, rdi
    r10 = t86;

    // 0x180f5dff8: xor r10, rsi
    r10 = t87;

    // 0x180f5e005: xor r8, r10
    r8 = t88;

    // 0x180f5e008: or r8, rcx
    r8 = t89;

    // 0x180f5e015: mov r9, r11
    r9 = v4458;

    // 0x180f5e018: mov rbx, r11
    rbx = v4458;

    // 0x180f5e01b: xor r9, rdi
    r9 = t90;

    // 0x180f5e01e: imul r9, rdi
    r9 = t91;

    // 0x180f5e022: mov rcx, r9
    rcx = v4985;

    // 0x180f5e025: shr rcx, 0x3c
    rcx = t92;

    // 0x180f5e029: mov r10, r9
    r10 = v4985;

    // 0x180f5e02c: shr r10, 0x20
    r10 = t93;

    // 0x180f5e030: shr r10, cl
    r10 = t94;

    // 0x180f5e033: xor r10, r9
    r10 = t95;

    // 0x180f5e036: imul r10, rdi
    r10 = t96;

    // 0x180f5e03a: xor r10, rsi
    r10 = t97;

    // 0x180f5e047: xor rcx, r10
    rcx = t98;

    // 0x180f5e04a: imul rdx, rax
    rdx = t99;

    // 0x180f5e04e: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x180f5e069: sub rdi, rdx
    rdi = t100;

    // 0x180f5e070: or rcx, r8
    rcx = t101;

    // 0x180f5e078: sete al
    rax = t102;

    // 0x180f5e07e: mov r11, rax
    r11 = v5092;

    // 0x180f5e08f: mov r8, rbx
    r8 = v4976;

    // 0x180f5e092: xor r8, rax
    r8 = t103;

    // 0x180f5e095: imul r8, rax
    r8 = t104;

    // 0x180f5e099: mov rcx, r8
    rcx = v5123;

    // 0x180f5e09c: shr rcx, 0x3c
    rcx = t105;

    // 0x180f5e0a0: mov r9, r8
    r9 = v5123;

    // 0x180f5e0a3: shr r9, 0x20
    r9 = t106;

    // 0x180f5e0a7: shr r9, cl
    r9 = t107;

    // 0x180f5e0aa: xor r9, r8
    r9 = t108;

    // 0x180f5e0ad: imul r9, rax
    r9 = t109;

    // 0x180f5e0b1: xor r9, rsi
    r9 = t110;

    // 0x180f5e0b8: add rdi, rdx
    rdi = v5041;

    // 0x180f5e0bb: mov rax, r9
    rax = v5163;

    // 0x180f5e0be: sub rax, rdi
    rax = t111;

    // 0x180f5e0cb: add r8, rax
    r8 = t112;

    // 0x180f5e0d8: mov r9, qword ptr [rbp - 0x30]
    r9 = v3267;

    // 0x180f5e0dc: mov rsi, r9
    rsi = v5211;

    // 0x180f5e0e6: mov rcx, rsi
    rcx = v5222;

    // 0x180f5e0ed: mov rax, rsi
    rax = v5222;

    // 0x180f5e0fb: add r8, rdi
    r8 = v5181;

    // 0x180f5e10f: mov rdi, r9
    rdi = v5211;

    // 0x180f5e119: mov rcx, rdi
    rcx = v5285;

    // 0x180f5e120: mov rdx, rdi
    rdx = v5285;

    // 0x180f5e13e: mov rdi, r9
    rdi = v5211;

    // 0x180f5e141: mov r11, r9
    r11 = v5211;

    // 0x180f5e14b: mov rcx, rdi
    rcx = v5345;

    // 0x180f5e152: mov r9, rdi
    r9 = v5345;

    // 0x180f5e169: mov rdx, rcx
    rdx = v5376;

    // 0x180f5e18e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2888;

    // 0x180f5e19f: sub r12, r8
    r12 = t113;

    // 0x180f5e1ad: mov rcx, rdx
    rcx = v5383;

    // 0x180f5e1c3: mov r9, r11
    r9 = v5336;

    // 0x180f5e1c6: mov rbx, r11
    rbx = v5336;

    // 0x180f5e1d0: mov rcx, r9
    rcx = v5503;

    // 0x180f5e1d7: mov r11, r9
    r11 = v5503;

    // 0x180f5e201: mov rdi, rcx
    rdi = v5577;

    // 0x180f5e215: mov rcx, rbx
    rcx = v5590;

    // 0x180f5e21c: mov r11, rbx
    r11 = v5590;

    // 0x180f5e240: mov rax, r11
    rax = v5650;

    // 0x180f5e243: sub rax, r8
    rax = t114;

    // 0x180f5e246: sub rax, r12
    rax = v5670;

    // 0x180f5e253: add r10, rax
    r10 = t115;

    // 0x180f5e25e: add rdx, r8
    rdx = v5255;

    // 0x180f5e26b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3062;

    // 0x180f5e272: mov r14, r9
    r14 = v5712;

    // 0x180f5e275: xor r14, rbx
    r14 = v5710;

    // 0x180f5e27c: mov rcx, r14
    rcx = v5723;

    // 0x180f5e283: mov rax, r14
    rax = v5723;

    // 0x180f5e28a: shr rax, cl
    rax = v5738;

    // 0x180f5e297: sub r15, rdx
    r15 = t116;

    // 0x180f5e2ab: mov r14, r9
    r14 = v5712;

    // 0x180f5e2ae: xor r14, rbx
    r14 = v5773;

    // 0x180f5e2b5: mov rcx, r14
    rcx = v5784;

    // 0x180f5e2bc: mov rdx, r14
    rdx = v5784;

    // 0x180f5e2da: mov r13, r9
    r13 = v5712;

    // 0x180f5e2dd: xor r13, rbx
    r13 = v5831;

    // 0x180f5e2e4: mov rcx, r13
    rcx = v5842;

    // 0x180f5e2eb: mov r14, r13
    r14 = v5842;

    // 0x180f5e319: mov r11, qword ptr [rbp - 0x20]
    r11 = v2807;

    // 0x180f5e320: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2913;

    // 0x180f5e342: mov r14, r9
    r14 = v5712;

    // 0x180f5e345: xor r14, rdx
    r14 = v5946;

    // 0x180f5e34c: mov rcx, r14
    rcx = v5957;

    // 0x180f5e353: mov r13, r14
    r13 = v5957;

    // 0x180f5e387: mov rdx, r9
    rdx = v5712;

    // 0x180f5e38a: mov r14, r9
    r14 = v5712;

    // 0x180f5e38d: xor rdx, r13
    rdx = v6030;

    // 0x180f5e394: mov rcx, rdx
    rcx = v6043;

    // 0x180f5e39b: mov rdi, rdx
    rdi = v6043;

    // 0x180f5e3b4: mov rax, rdi
    rax = v6092;

    // 0x180f5e3b7: sub rax, r8
    rax = t117;

    // 0x180f5e3ba: sub rax, r12
    rax = v6101;

    // 0x180f5e3bd: sub rax, r15
    rax = v6109;

    // 0x180f5e3c0: sub rax, r10
    rax = v6117;

    // 0x180f5e3cd: add rcx, rax
    rcx = t118;

    // 0x180f5e3d0: add r8, qword ptr [rbp - 0x40]
    r8 = t119;

    // 0x180f5e3d4: add r8, r12
    r8 = v6143;

    // 0x180f5e3d7: add r8, r10
    r8 = v6151;

    // 0x180f5e3da: add r8, r15
    r8 = v6159;

    // 0x180f5e3dd: mov rdx, rsi
    rdx = v6074;

    // 0x180f5e3ee: add r8, rax
    r8 = t120;

    // 0x180f5e3f6: add r8, rax
    r8 = t121;

    // 0x180f5e3f9: add r8, rcx
    r8 = v6193;

    // 0x180f5e3fc: mov r9, r8
    r9 = v6201;

    // 0x180f5e403: mov r10, qword ptr [rbp - 0x50]
    r10 = v5559;

    // 0x180f5e410: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3203;

    // 0x180f5e417: mov r8, qword ptr [rbp - 0x28]
    r8 = v2956;

    // 0x180f5e41b: sub r8, rsi
    r8 = t122;

    // 0x180f5e41e: mov r13, rdx
    r13 = v6175;

    // 0x180f5e421: mov rbx, rdx
    rbx = v6175;

    // 0x180f5e428: mov r11, qword ptr [rbp - 0x10]
    r11 = v5920;

    // 0x180f5e42c: or r13, r11
    r13 = v6262;

    // 0x180f5e442: or rdx, r13
    rdx = v6303;

    // 0x180f5e445: mov rax, r8
    rax = v6239;

    // 0x180f5e448: imul rax, rdx
    rax = v6312;

    // 0x180f5e44c: add rax, rsi
    rax = t123;

    // 0x180f5e44f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2673;

    // 0x180f5e467: mov rax, qword ptr [rbp - 0x98]
    rax = v4645;

    // 0x180f5e46e: sub rsi, rax
    rsi = t124;

    // 0x180f5e471: mov r10, qword ptr [rbp - 0x90]
    r10 = v5049;

    // 0x180f5e47c: add rsi, rax
    rsi = v6352;

    // 0x180f5e47f: mov rax, qword ptr [rbp - 0x70]
    rax = v5163;

    // 0x180f5e483: sub rax, rsi
    rax = t125;

    // 0x180f5e490: add r9, rax
    r9 = t126;

    // 0x180f5e493: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5092;

    // 0x180f5e49b: or rcx, r10
    rcx = v6362;

    // 0x180f5e49e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3008;

    // 0x180f5e4a5: mov rax, qword ptr [rbp - 0x100]
    rax = v2982;

    // 0x180f5e4ac: sub rax, r12
    rax = t127;

    // 0x180f5e4af: mov r10, r11
    r10 = v6262;

    // 0x180f5e4b2: mov r11, qword ptr [rbp - 0x78]
    r11 = v5455;

    // 0x180f5e4b6: or r10, r11
    r10 = v6423;

    // 0x180f5e4b9: or r10, rbx
    r10 = v6249;

    // 0x180f5e4bc: or r10, rcx
    r10 = v6402;

    // 0x180f5e4bf: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5621;

    // 0x180f5e4c3: or r10, rbx
    r10 = v6446;

    // 0x180f5e4ca: add rax, r12
    rax = v6409;

    // 0x180f5e4d1: mov rax, qword ptr [rbp - 0x108]
    rax = v3023;

    // 0x180f5e4d8: mov r15, qword ptr [rbp - 0x110]
    r15 = v2995;

    // 0x180f5e4df: sub r15, rax
    r15 = t128;

    // 0x180f5e4e6: add r15, rax
    r15 = v6478;

    // 0x180f5e4f0: mov r10, r12
    r10 = v6409;

    // 0x180f5e4f3: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3610;

    // 0x180f5e4fa: sub r10, r15
    r10 = v6513;

    // 0x180f5e4fd: imul r10, rdx
    r10 = v6517;

    // 0x180f5e501: add r10, r15
    r10 = v6525;

    // 0x180f5e50b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3021;

    // 0x180f5e512: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3139;

    // 0x180f5e519: sub r10, r15
    r10 = t129;

    // 0x180f5e51c: imul r10, rdx
    r10 = v6552;

    // 0x180f5e520: add r10, r15
    r10 = t130;

    // 0x180f5e52a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3331;

    // 0x180f5e534: imul rax, rdx
    rax = v6585;

    // 0x180f5e542: mov rax, qword ptr [rbp - 0x118]
    rax = v3036;

    // 0x180f5e549: mov r10, qword ptr [rbp - 0x30]
    r10 = v3267;

    // 0x180f5e54d: sub rax, r10
    rax = t131;

    // 0x180f5e550: imul rax, rdx
    rax = v6620;

    // 0x180f5e554: add rax, r10
    rax = t132;

    // 0x180f5e55e: mov rax, qword ptr [rbp - 0x38]
    rax = v3049;

    // 0x180f5e562: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3393;

    // 0x180f5e569: sub rax, r10
    rax = t133;

    // 0x180f5e56c: imul rax, rdx
    rax = v6655;

    // 0x180f5e570: add rax, r10
    rax = t134;

    // 0x180f5e584: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x180f5e596: mov r15, r14
    r15 = v6034;

    // 0x180f5e599: mov rax, r14
    rax = v6034;

    // 0x180f5e5a3: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4373;

    // 0x180f5e5b7: mov r10, rax
    r10 = v6745;

    // 0x180f5e5be: add r12, r10
    r12 = v6725;

    // 0x180f5e5c1: sub r15, r10
    r15 = v6737;

    // 0x180f5e5c4: sub rax, r10
    rax = v6745;

    // 0x180f5e5c7: or r11, rbx
    r11 = v6446;

    // 0x180f5e5ca: mov r14, rbx
    r14 = v6446;

    // 0x180f5e5d1: add r12, r15
    r12 = v6759;

    // 0x180f5e5d4: sub rax, r15
    rax = v6775;

    // 0x180f5e5db: add rax, r12
    rax = v6796;

    // 0x180f5e5e5: add r9, rsi
    r9 = v6368;

    // 0x180f5e5f2: add rsi, qword ptr [rbp - 0xc8]
    rsi = v6843;

    // 0x180f5e5f9: mov r10, r9
    r10 = v6835;

    // 0x180f5e5fc: neg r10
    r10 = t135;

    // 0x180f5e5ff: mov r15, r10
    r15 = v6855;

    // 0x180f5e602: mov r12, qword ptr [rbp - 0x40]
    r12 = v2792;

    // 0x180f5e606: sub r15, r12
    r15 = t136;

    // 0x180f5e609: add rsi, r15
    rsi = t137;

    // 0x180f5e610: sub r10, rsi
    r10 = v6855;

    // 0x180f5e61d: add r10, rax
    r10 = t138;

    // 0x180f5e625: sub rdi, r9
    rdi = t139;

    // 0x180f5e628: sub rdi, rsi
    rdi = v6909;

    // 0x180f5e62b: sub rdi, r10
    rdi = v6917;

    // 0x180f5e638: add rbx, rdi
    rbx = t140;

    // 0x180f5e640: add r9, r12
    r9 = t141;

    // 0x180f5e643: add r9, rsi
    r9 = v6947;

    // 0x180f5e646: add r9, r10
    r9 = v6955;

    // 0x180f5e653: add rsi, r9
    rsi = t142;

    // 0x180f5e656: add rsi, rbx
    rsi = v6973;

    // 0x180f5e689: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2969;

    // 0x180f5e6a0: add rsi, rdx
    rsi = v7047;

    // 0x180f5e6aa: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4762;

    // 0x180f5e6c3: imul rsi, rcx
    rsi = t143;

    // 0x180f5e6d1: add rdx, rsi
    rdx = t144;

    // 0x180f5e6d8: mov rax, rcx
    rax = v7074;

    // 0x180f5e6e5: imul rax, rcx
    rax = t145;

    // 0x180f5e6e9: sub rsi, rdx
    rsi = v7093;

    // 0x180f5e6ec: add rsi, rcx
    rsi = t146;

    // 0x180f5e6f3: add rax, rdi
    rax = t147;

    // 0x180f5e6f6: add rax, rdx
    rax = v7139;

    // 0x180f5e6f9: add rax, rsi
    rax = v7147;

    // 0x180f5e706: add rcx, rax
    rcx = t148;

    // 0x180f5e709: add rcx, qword ptr [rbp - 0x18]
    rcx = t149;

    // 0x180f5e70d: mov r12, r8
    r12 = v6326;

    // 0x180f5e717: pop rbp
    rbp = v2057;

    // 0x1803e8bb4: mov rsp, r12
    rsp = v7181;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6318;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6459;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6494;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6529;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6564;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6597;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6632;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6667;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6816;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v7223;

    // 0x180198970: mov r8, rcx
    r8 = v7223;

    // 0x180198973: imul r8, rax
    r8 = t150;

    // 0x180198977: mov r14, r8
    r14 = v7361;

    // 0x18019897a: shr r14, 0x20
    r14 = t151;

    // 0x18019897e: mov rcx, r8
    rcx = v7361;

    // 0x180198981: shr rcx, 0x3c
    rcx = t152;

    // 0x180198985: shr r14, cl
    r14 = t153;

    // 0x180198988: mov rsi, rdx
    rsi = v7225;

    // 0x18019898b: xor r14, r8
    r14 = t154;

    // 0x18019898e: imul r14, rax
    r14 = t155;

    // 0x180198992: xor r14, rdi
    r14 = t156;

    // 0x18019899f: imul rax, r14
    rax = t157;

    // 0x1801989aa: neg rax
    rax = t158;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t159;

    // 0x1801989c6: neg rax
    rax = t160;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t161;

    // 0x1801989e2: neg rax
    rax = t162;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t163;

    // 0x180198a01: xor r8, rdi
    r8 = t164;

    // 0x180198a04: xor r8, rax
    r8 = t165;

    // 0x180198a11: imul rax, r14
    rax = t166;

    // 0x180198a1c: sub r9, rax
    r9 = t167;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t175;
    *(uint8_t*)0x7fff001fee7e = t176;
    *(uint8_t*)0x7fff001fee7d = t177;
    *(uint8_t*)0x7fff001fee7c = t178;
    *(uint8_t*)0x7fff001fee7b = t179;
    *(uint8_t*)0x7fff001fee7a = t180;
    *(uint8_t*)0x7fff001fee79 = t181;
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
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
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
    *(uint8_t*)0x7fff001feebf = t189;
    *(uint8_t*)0x7fff001feebe = t190;
    *(uint8_t*)0x7fff001feebd = t191;
    *(uint8_t*)0x7fff001feebc = t192;
    *(uint8_t*)0x7fff001feebb = t193;
    *(uint8_t*)0x7fff001feeba = t194;
    *(uint8_t*)0x7fff001feeb9 = t195;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t196;
    *(uint8_t*)0x7fff001feec6 = t197;
    *(uint8_t*)0x7fff001feec5 = t198;
    *(uint8_t*)0x7fff001feec4 = t199;
    *(uint8_t*)0x7fff001feec3 = t200;
    *(uint8_t*)0x7fff001feec2 = t201;
    *(uint8_t*)0x7fff001feec1 = t202;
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
    *(uint8_t*)0x7fff001feee7 = t203;
    *(uint8_t*)0x7fff001feee6 = t204;
    *(uint8_t*)0x7fff001feee5 = t205;
    *(uint8_t*)0x7fff001feee4 = t206;
    *(uint8_t*)0x7fff001feee3 = t207;
    *(uint8_t*)0x7fff001feee2 = t208;
    *(uint8_t*)0x7fff001feee1 = t209;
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
    *(uint8_t*)0x7fff001feeff = t210;
    *(uint8_t*)0x7fff001feefe = t211;
    *(uint8_t*)0x7fff001feefd = t212;
    *(uint8_t*)0x7fff001feefc = t213;
    *(uint8_t*)0x7fff001feefb = t214;
    *(uint8_t*)0x7fff001feefa = t215;
    *(uint8_t*)0x7fff001feef9 = t216;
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
    *(uint8_t*)0x7fff001fef0f = t217;
    *(uint8_t*)0x7fff001fef0e = t218;
    *(uint8_t*)0x7fff001fef0d = t219;
    *(uint8_t*)0x7fff001fef0c = t220;
    *(uint8_t*)0x7fff001fef0b = t221;
    *(uint8_t*)0x7fff001fef0a = t222;
    *(uint8_t*)0x7fff001fef09 = t223;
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
    *(uint8_t*)0x7fff001fef37 = t224;
    *(uint8_t*)0x7fff001fef36 = t225;
    *(uint8_t*)0x7fff001fef35 = t226;
    *(uint8_t*)0x7fff001fef34 = t227;
    *(uint8_t*)0x7fff001fef33 = t228;
    *(uint8_t*)0x7fff001fef32 = t229;
    *(uint8_t*)0x7fff001fef31 = t230;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef7f = t238;
    *(uint8_t*)0x7fff001fef7e = t239;
    *(uint8_t*)0x7fff001fef7d = t240;
    *(uint8_t*)0x7fff001fef7c = t241;
    *(uint8_t*)0x7fff001fef7b = t242;
    *(uint8_t*)0x7fff001fef7a = t243;
    *(uint8_t*)0x7fff001fef79 = t244;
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t245;
    *(uint8_t*)0x7fff001fefbe = t246;
    *(uint8_t*)0x7fff001fefbd = t247;
    *(uint8_t*)0x7fff001fefbc = t248;
    *(uint8_t*)0x7fff001fefbb = t249;
    *(uint8_t*)0x7fff001fefba = t250;
    *(uint8_t*)0x7fff001fefb9 = t251;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d7d32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18100d635: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18100d646: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f5d8c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f5d8cf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x5b;
    *(uint8_t*)0x7fff001fedf6 = 0xbd;
    *(uint8_t*)0x7fff001fedf5 = 0x8a;
    *(uint8_t*)0x7fff001fedf4 = 0x82;
    *(uint8_t*)0x7fff001fedf3 = 0x78;
    *(uint8_t*)0x7fff001fedf2 = 0x2a;
    *(uint8_t*)0x7fff001fedf1 = 0xef;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x180f5d91d: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x8a2b38ab3c51b2de;

    // 0x180f5d931: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x9b523299e1ed0656;

    // 0x180f5d945: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x9b523299e1ed0655;

    // 0x180f5d94b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180f5d980: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t252;
    *(uint8_t*)0x7fff001fee0e = t253;
    *(uint8_t*)0x7fff001fee0d = t254;
    *(uint8_t*)0x7fff001fee0c = t255;
    *(uint8_t*)0x7fff001fee0b = t256;
    *(uint8_t*)0x7fff001fee0a = t257;
    *(uint8_t*)0x7fff001fee09 = t258;
    *(uint64_t*)0x7fff001fee08 = v2956;

    // 0x180f5d989: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2969;

    // 0x180f5d995: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t259;
    *(uint8_t*)0x7fff001fed36 = t260;
    *(uint8_t*)0x7fff001fed35 = t261;
    *(uint8_t*)0x7fff001fed34 = t262;
    *(uint8_t*)0x7fff001fed33 = t263;
    *(uint8_t*)0x7fff001fed32 = t264;
    *(uint8_t*)0x7fff001fed31 = t265;
    *(uint64_t*)0x7fff001fed30 = v2982;

    // 0x180f5d9a4: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t266;
    *(uint8_t*)0x7fff001fed26 = t267;
    *(uint8_t*)0x7fff001fed25 = t268;
    *(uint8_t*)0x7fff001fed24 = t269;
    *(uint8_t*)0x7fff001fed23 = t270;
    *(uint8_t*)0x7fff001fed22 = t271;
    *(uint8_t*)0x7fff001fed21 = t272;
    *(uint64_t*)0x7fff001fed20 = v2995;

    // 0x180f5d9b3: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t273;
    *(uint8_t*)0x7fff001fed3e = t274;
    *(uint8_t*)0x7fff001fed3d = t275;
    *(uint8_t*)0x7fff001fed3c = t276;
    *(uint8_t*)0x7fff001fed3b = t277;
    *(uint8_t*)0x7fff001fed3a = t278;
    *(uint8_t*)0x7fff001fed39 = t279;
    *(uint64_t*)0x7fff001fed38 = v3008;

    // 0x180f5d9ca: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3023;

    // 0x180f5d9d9: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t280;
    *(uint8_t*)0x7fff001fed1e = t281;
    *(uint8_t*)0x7fff001fed1d = t282;
    *(uint8_t*)0x7fff001fed1c = t283;
    *(uint8_t*)0x7fff001fed1b = t284;
    *(uint8_t*)0x7fff001fed1a = t285;
    *(uint8_t*)0x7fff001fed19 = t286;
    *(uint64_t*)0x7fff001fed18 = v3036;

    // 0x180f5d9e8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t287;
    *(uint8_t*)0x7fff001fedfe = t288;
    *(uint8_t*)0x7fff001fedfd = t289;
    *(uint8_t*)0x7fff001fedfc = t290;
    *(uint8_t*)0x7fff001fedfb = t291;
    *(uint8_t*)0x7fff001fedfa = t292;
    *(uint8_t*)0x7fff001fedf9 = t293;
    *(uint64_t*)0x7fff001fedf8 = v3049;

    // 0x180f5d9f4: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3062;

    // 0x180f5da05: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x7fff001fed0f = 0x6d;
    *(uint8_t*)0x7fff001fed0e = 0x97;
    *(uint8_t*)0x7fff001fed0d = 0xd5;
    *(uint8_t*)0x7fff001fed0c = 0xcf;
    *(uint8_t*)0x7fff001fed0b = 0xd0;
    *(uint8_t*)0x7fff001fed0a = 0x12;
    *(uint8_t*)0x7fff001fed09 = 0xcb;
    *(uint64_t*)0x7fff001fed08 = v2948;

    // 0x180f5da41: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x6d;
    *(uint8_t*)0x7fff001fed46 = 0x97;
    *(uint8_t*)0x7fff001fed45 = 0xd5;
    *(uint8_t*)0x7fff001fed44 = 0xcf;
    *(uint8_t*)0x7fff001fed43 = 0xd0;
    *(uint8_t*)0x7fff001fed42 = 0x12;
    *(uint8_t*)0x7fff001fed41 = 0xcb;
    *(uint64_t*)0x7fff001fed40 = v3139;

    // 0x180f5da80: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x6d;
    *(uint8_t*)0x7fff001fed66 = 0x97;
    *(uint8_t*)0x7fff001fed65 = 0xd5;
    *(uint8_t*)0x7fff001fed64 = 0xcf;
    *(uint8_t*)0x7fff001fed63 = 0xd0;
    *(uint8_t*)0x7fff001fed62 = 0x12;
    *(uint8_t*)0x7fff001fed61 = 0xcb;
    *(uint64_t*)0x7fff001fed60 = v3203;

    // 0x180f5dabf: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x6d;
    *(uint8_t*)0x7fff001fee06 = 0x97;
    *(uint8_t*)0x7fff001fee05 = 0xd5;
    *(uint8_t*)0x7fff001fee04 = 0xcf;
    *(uint8_t*)0x7fff001fee03 = 0xd0;
    *(uint8_t*)0x7fff001fee02 = 0x12;
    *(uint8_t*)0x7fff001fee01 = 0xcb;
    *(uint64_t*)0x7fff001fee00 = v3267;

    // 0x180f5dafb: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x6d;
    *(uint8_t*)0x7fff001fed4e = 0x97;
    *(uint8_t*)0x7fff001fed4d = 0xd5;
    *(uint8_t*)0x7fff001fed4c = 0xcf;
    *(uint8_t*)0x7fff001fed4b = 0xd0;
    *(uint8_t*)0x7fff001fed4a = 0x12;
    *(uint8_t*)0x7fff001fed49 = 0xcb;
    *(uint64_t*)0x7fff001fed48 = v3331;

    // 0x180f5db37: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x6d;
    *(uint8_t*)0x7fff001fed56 = 0x97;
    *(uint8_t*)0x7fff001fed55 = 0xd5;
    *(uint8_t*)0x7fff001fed54 = 0xcf;
    *(uint8_t*)0x7fff001fed53 = 0xd0;
    *(uint8_t*)0x7fff001fed52 = 0x12;
    *(uint8_t*)0x7fff001fed51 = 0xcb;
    *(uint64_t*)0x7fff001fed50 = v3393;

    // 0x180f5db58: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xe4c00e573c34350c;

    // 0x180f5dba5: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t294;
    *(uint8_t*)0x7fff001fed5e = t295;
    *(uint8_t*)0x7fff001fed5d = t296;
    *(uint8_t*)0x7fff001fed5c = t297;
    *(uint8_t*)0x7fff001fed5b = t298;
    *(uint8_t*)0x7fff001fed5a = t299;
    *(uint8_t*)0x7fff001fed59 = t300;
    *(uint64_t*)0x7fff001fed58 = v3021;

    // 0x180f5dbb2: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x180f5dbcd: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2913;

    // 0x180f5dbe3: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x18;
    *(uint8_t*)0x7fff001fee16 = 0x69;
    *(uint8_t*)0x7fff001fee15 = 0x6b;
    *(uint8_t*)0x7fff001fee14 = 0xfa;
    *(uint8_t*)0x7fff001fee13 = 0x47;
    *(uint8_t*)0x7fff001fee12 = 0x8f;
    *(uint8_t*)0x7fff001fee11 = 0xcf;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x180f5dc6e: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x180f5dc8e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x180f5dcc3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3610;

    // 0x180f5dcd4: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180f5dce9: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5dd73: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3751;

    // 0x180f5dd88: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x180f5ddda: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x177f = 0xff;
    *(uint8_t*)0x177e = 0xff;
    *(uint8_t*)0x177d = 0xff;
    *(uint8_t*)0x177c = 0xff;
    *(uint8_t*)0x177b = 0xff;
    *(uint8_t*)0x177a = 0xff;
    *(uint8_t*)0x1779 = 0xff;
    *(uint64_t*)0x1778 = v3906;

    // 0x180f5ddf4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdd28ede0f69f6b2d;

    // 0x180f5de0b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4373;

    // 0x180f5de1c: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x1777 = 0x0;
    *(uint8_t*)0x1776 = 0x0;
    *(uint8_t*)0x1775 = 0x0;
    *(uint8_t*)0x1774 = 0x0;
    *(uint8_t*)0x1773 = 0x0;
    *(uint8_t*)0x1772 = 0x0;
    *(uint8_t*)0x1771 = 0x0;
    *(uint64_t*)0x1770 = v4373;

    // 0x180f5defa: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t301;
    *(uint8_t*)0x7fff001fed9e = t302;
    *(uint8_t*)0x7fff001fed9d = t303;
    *(uint8_t*)0x7fff001fed9c = t304;
    *(uint8_t*)0x7fff001fed9b = t305;
    *(uint8_t*)0x7fff001fed9a = t306;
    *(uint8_t*)0x7fff001fed99 = t307;
    *(uint64_t*)0x7fff001fed98 = v4645;

    // 0x180f5df50: cmp r10, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x180f5df5b: and eax, edi
    *(bytes<0>*)<sym> = t309;

    // 0x180f5df5d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t310;
    *(uint8_t*)0x7fff001fed96 = t311;
    *(uint8_t*)0x7fff001fed95 = t312;
    *(uint8_t*)0x7fff001fed94 = t313;
    *(uint8_t*)0x7fff001fed93 = t314;
    *(uint8_t*)0x7fff001fed92 = t315;
    *(uint8_t*)0x7fff001fed91 = t316;
    *(uint64_t*)0x7fff001fed90 = v4762;

    // 0x180f5e058: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5049;

    // 0x180f5e081: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5092;

    // 0x180f5e0b4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t317;
    *(uint8_t*)0x7fff001fedc6 = t318;
    *(uint8_t*)0x7fff001fedc5 = t319;
    *(uint8_t*)0x7fff001fedc4 = t320;
    *(uint8_t*)0x7fff001fedc3 = t321;
    *(uint8_t*)0x7fff001fedc2 = t322;
    *(uint8_t*)0x7fff001fedc1 = t323;
    *(uint64_t*)0x7fff001fedc0 = v5163;

    // 0x180f5e16c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb9;
    *(uint8_t*)0x7fff001fedd6 = 0xa2;
    *(uint8_t*)0x7fff001fedd5 = 0xdf;
    *(uint8_t*)0x7fff001fedd4 = 0xcd;
    *(uint8_t*)0x7fff001fedd3 = 0x9a;
    *(uint8_t*)0x7fff001fedd2 = 0xde;
    *(uint8_t*)0x7fff001fedd1 = 0xc3;
    *(uint64_t*)0x7fff001fedd0 = v5376;

    // 0x180f5e187: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xaa;
    *(uint8_t*)0x7fff001fedde = 0x12;
    *(uint8_t*)0x7fff001feddd = 0xc9;
    *(uint8_t*)0x7fff001feddc = 0x57;
    *(uint8_t*)0x7fff001feddb = 0xf5;
    *(uint8_t*)0x7fff001fedda = 0x83;
    *(uint8_t*)0x7fff001fedd9 = 0x72;
    *(uint64_t*)0x7fff001fedd8 = v5416;

    // 0x180f5e1a5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5455;

    // 0x180f5e1fa: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xd9;
    *(uint8_t*)0x7fff001fede6 = 0x94;
    *(uint8_t*)0x7fff001fede5 = 0x70;
    *(uint8_t*)0x7fff001fede4 = 0xd3;
    *(uint8_t*)0x7fff001fede3 = 0xe3;
    *(uint8_t*)0x7fff001fede2 = 0xb5;
    *(uint8_t*)0x7fff001fede1 = 0x16;
    *(uint64_t*)0x7fff001fede0 = v5559;

    // 0x180f5e22b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5621;

    // 0x180f5e239: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xa6;
    *(uint8_t*)0x7fff001fedae = 0x7a;
    *(uint8_t*)0x7fff001fedad = 0x1b;
    *(uint8_t*)0x7fff001fedac = 0x18;
    *(uint8_t*)0x7fff001fedab = 0xbe;
    *(uint8_t*)0x7fff001fedaa = 0x54;
    *(uint8_t*)0x7fff001feda9 = 0x12;
    *(uint64_t*)0x7fff001feda8 = v5650;

    // 0x180f5e32a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5920;

    // 0x180f5e376: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9ba60708c931b0d6;

    // 0x180f5e3ff: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t324;
    *(uint8_t*)0x7fff001fee1e = t325;
    *(uint8_t*)0x7fff001fee1d = t326;
    *(uint8_t*)0x7fff001fee1c = t327;
    *(uint8_t*)0x7fff001fee1b = t328;
    *(uint8_t*)0x7fff001fee1a = t329;
    *(uint8_t*)0x7fff001fee19 = t330;
    *(uint64_t*)0x7fff001fee18 = v6201;

    // 0x180f5e424: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6175;

    // 0x180f5e456: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t331;
    *(uint8_t*)0x7fff001fee46 = t332;
    *(uint8_t*)0x7fff001fee45 = t333;
    *(uint8_t*)0x7fff001fee44 = t334;
    *(uint8_t*)0x7fff001fee43 = t335;
    *(uint8_t*)0x7fff001fee42 = t336;
    *(uint8_t*)0x7fff001fee41 = t337;
    *(uint64_t*)0x7fff001fee40 = v6209;

    // 0x180f5e459: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v6318;

    // 0x180f5e4cd: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t345;
    *(uint8_t*)0x7fff001feebe = t346;
    *(uint8_t*)0x7fff001feebd = t347;
    *(uint8_t*)0x7fff001feebc = t348;
    *(uint8_t*)0x7fff001feebb = t349;
    *(uint8_t*)0x7fff001feeba = t350;
    *(uint8_t*)0x7fff001feeb9 = t351;
    *(uint64_t*)0x7fff001feeb8 = v6459;

    // 0x180f5e4e9: mov qword ptr [r8 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint64_t*)0x7fff001feec0 = v6494;

    // 0x180f5e504: mov qword ptr [r8 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t352;
    *(uint8_t*)0x7fff001feefe = t353;
    *(uint8_t*)0x7fff001feefd = t354;
    *(uint8_t*)0x7fff001feefc = t355;
    *(uint8_t*)0x7fff001feefb = t356;
    *(uint8_t*)0x7fff001feefa = t357;
    *(uint8_t*)0x7fff001feef9 = t358;
    *(uint64_t*)0x7fff001feef8 = v6529;

    // 0x180f5e523: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t359;
    *(uint8_t*)0x7fff001fef36 = t360;
    *(uint8_t*)0x7fff001fef35 = t361;
    *(uint8_t*)0x7fff001fef34 = t362;
    *(uint8_t*)0x7fff001fef33 = t363;
    *(uint8_t*)0x7fff001fef32 = t364;
    *(uint8_t*)0x7fff001fef31 = t365;
    *(uint64_t*)0x7fff001fef30 = v6564;

    // 0x180f5e53b: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6597;

    // 0x180f5e557: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
    *(uint64_t*)0x7fff001fef60 = v6632;

    // 0x180f5e573: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t373;
    *(uint8_t*)0x7fff001fef7e = t374;
    *(uint8_t*)0x7fff001fef7d = t375;
    *(uint8_t*)0x7fff001fef7c = t376;
    *(uint8_t*)0x7fff001fef7b = t377;
    *(uint8_t*)0x7fff001fef7a = t378;
    *(uint8_t*)0x7fff001fef79 = t379;
    *(uint64_t*)0x7fff001fef78 = v6667;

    // 0x180f5e5de: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6816;

    // 0x180f5e659: mov qword ptr [r8 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t380;
    *(uint8_t*)0x7fff001fefde = t381;
    *(uint8_t*)0x7fff001fefdd = t382;
    *(uint8_t*)0x7fff001fefdc = t383;
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint64_t*)0x7fff001fefd8 = v6981;

    // 0x180f5e66d: mov qword ptr [r8 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7002;

    // 0x180f5e6a3: mov qword ptr [r8 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7055;

    // 0x1803e8bb7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x1803e8bbc;

    // 0x1803e8bc4: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x1803e8bc9;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t387;
    *(uint8_t*)0x7fff001feff6 = t388;
    *(uint8_t*)0x7fff001feff5 = t389;
    *(uint8_t*)0x7fff001feff4 = t390;
    *(uint8_t*)0x7fff001feff3 = t391;
    *(uint8_t*)0x7fff001feff2 = t392;
    *(uint8_t*)0x7fff001feff1 = t393;
    *(uint64_t*)0x7fff001feff0 = v7231;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t394;
    *(uint8_t*)0x7fff001fefee = t395;
    *(uint8_t*)0x7fff001fefed = t396;
    *(uint8_t*)0x7fff001fefec = t397;
    *(uint8_t*)0x7fff001fefeb = t398;
    *(uint8_t*)0x7fff001fefea = t399;
    *(uint8_t*)0x7fff001fefe9 = t400;
    *(uint64_t*)0x7fff001fefe8 = v7235;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t401;
    *(uint8_t*)0x7fff001fefe6 = t402;
    *(uint8_t*)0x7fff001fefe5 = t403;
    *(uint8_t*)0x7fff001fefe4 = t404;
    *(uint8_t*)0x7fff001fefe3 = t405;
    *(uint8_t*)0x7fff001fefe2 = t406;
    *(uint8_t*)0x7fff001fefe1 = t407;
    *(uint64_t*)0x7fff001fefe0 = v7251;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t408;
    *(uint8_t*)0x7fff001fefde = t409;
    *(uint8_t*)0x7fff001fefdd = t410;
    *(uint8_t*)0x7fff001fefdc = t411;
    *(uint8_t*)0x7fff001fefdb = t412;
    *(uint8_t*)0x7fff001fefda = t413;
    *(uint8_t*)0x7fff001fefd9 = t414;
    *(uint64_t*)0x7fff001fefd8 = v7209;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t415;
    *(uint8_t*)0x7fff001fefd6 = t416;
    *(uint8_t*)0x7fff001fefd5 = t417;
    *(uint8_t*)0x7fff001fefd4 = t418;
    *(uint8_t*)0x7fff001fefd3 = t419;
    *(uint8_t*)0x7fff001fefd2 = t420;
    *(uint8_t*)0x7fff001fefd1 = t421;
    *(uint64_t*)0x7fff001fefd0 = v7243;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;
```
