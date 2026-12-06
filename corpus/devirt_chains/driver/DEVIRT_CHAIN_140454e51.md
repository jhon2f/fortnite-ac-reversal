# Devirtualized pseudocode — chain driver_140454e51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140454e51` |
| seed | `0x700e2dbccc2faa22` |
| insns_emulated | `3724` |
| expected_insns | `1016` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7fbf0e2b5e03b7a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 990 |
| raw mem_writes | 6514 |
| stmts after lifting | 2370 |
| constant-only writes before fold | 1309 |
| constant-only writes after fold  | 1309 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xef95c2f2fd4e63f0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x7fbf0e2b5e03b7a8
```

## CSE common sub-expressions

```
    t1 = (v4406 * v2952)
    t2 = (v4414 ^ v4412)
    t3 = (v4418 * v4412)
    t4 = (v4429 >> 0x3c)
    t5 = (v4438 >> 0x20)
    t6 = (v4440 >> (zext<64>(extract<7:0>(v4431)) & 0x3f))
    t7 = (v4447 ^ v4425)
    t8 = (v4463 ^ v4461)
    t9 = (v4465 * v4461)
   t10 = (v4476 >> 0x3c)
   t11 = (v4485 >> 0x20)
   t12 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t13 = (v4454 * v4412)
   t14 = (v4494 ^ v4472)
   t15 = (v4505 * v4461)
   t16 = (v4518 ^ v4516)
   t17 = (v4520 * v4516)
   t18 = (v4531 >> 0x3c)
   t19 = (v4540 >> 0x20)
   t20 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t21 = (v4549 ^ v4527)
   t22 = (v4556 * v4516)
   t23 = (v4501 ^ v4512)
   t24 = (v4589 - v4582)
   t25 = (v4563 ^ v4512)
   t26 = concat(0x0, ((v4643 == 0) ? 0x1 : 0x0))
   t27 = (v4416 ^ v4647)
   t28 = (v4662 * v4647)
   t29 = (v4673 >> 0x3c)
   t30 = (v4682 >> 0x20)
   t31 = (v4684 >> (zext<64>(extract<7:0>(v4675)) & 0x3f))
   t32 = (v4691 ^ v4669)
   t33 = (v4708 * v4647)
   t34 = (v4645 | v4603)
   t35 = (v4715 ^ v4512)
   t36 = concat(0x0, ((v4748 == 0) ? 0x1 : 0x0))
   t37 = (v4773 ^ v4771)
   t38 = (v4775 * v4771)
   t39 = (v4786 >> 0x3c)
   t40 = (v4795 >> 0x20)
   t41 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t42 = (v4804 ^ v4782)
   t43 = (v4828 * v4771)
   t44 = (v4835 ^ v4512)
   t45 = concat(0x0, ((v4861 == 0) ? 0x1 : 0x0))
   t46 = (v4863 | v4769)
   t47 = (v4865 | v4719)
   t48 = (v4872 * v4591)
   t49 = (v4879 + v4582)
   t50 = (v4942 - v4883)
   t51 = (v4997 + v4949)
   t52 = -(v5176)
   t53 = concat(extract<63:8>(v5178), 0x0)
   t54 = (v5410 - v5199)
   t55 = (v5420 + v5412)
   t56 = (v5422 + v5392)
   t57 = (v5467 ^ v5463)
   t58 = (v5469 * v5463)
   t59 = (v5480 >> 0x3c)
   t60 = (v5489 >> 0x20)
   t61 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
   t62 = (v5505 + v5455)
   t63 = (v5498 ^ v5476)
   t64 = (v5515 * v5463)
   t65 = (v5528 ^ v5526)
   t66 = (v5530 * v5526)
   t67 = (v5541 >> 0x3c)
   t68 = (v5550 >> 0x20)
   t69 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
   t70 = (v5559 ^ v5537)
   t71 = (v5566 * v5526)
   t72 = (v5522 ^ v5573)
   t73 = (v5584 ^ v5577)
   t74 = (v5595 ^ v5593)
   t75 = (v5597 * v5593)
   t76 = (v5608 >> 0x3c)
   t77 = (v5617 >> 0x20)
   t78 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
   t79 = (v5626 ^ v5604)
   t80 = (v5633 * v5593)
   t81 = (v5640 ^ v5573)
   t82 = (v5653 ^ v5651)
   t83 = (v5655 * v5651)
   t84 = (v5666 >> 0x3c)
   t85 = (v5675 >> 0x20)
   t86 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t87 = (v5691 ^ v5644)
   t88 = (v5693 | v5586)
   t89 = (v5684 ^ v5662)
   t90 = (v5707 * v5651)
   t91 = (v5714 ^ v5573)
   t92 = (v5725 ^ v5718)
   t93 = (v5727 | v5700)
   t94 = concat(0x0, ((v5769 == 1) ? 0x1 : 0x0))
   t95 = (v5797 ^ v5795)
   t96 = (v5799 * v5795)
   t97 = (v5810 >> 0x3c)
   t98 = (v5819 >> 0x20)
   t99 = (v5821 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
  t100 = (v5828 ^ v5806)
  t101 = (v5835 * v5795)
  t102 = (v5842 ^ v5573)
  t103 = (v5846 - v4883)
  t104 = (v5880 - v5853)
  t105 = (v5898 + v5890)
  t106 = (v5908 + v4883)
  t107 = (v5853 + v5910)
  t108 = (v5945 + v5937)
  t109 = (v5978 * v5465)
  t110 = (v5992 * v5988)
  t111 = (v5994 + v5982)
  t112 = (v6006 * v5988)
  t113 = zext<?>(v6012)
  t114 = zext<?>(v6015)
  t115 = (v6016 + v6016)
  t116 = (v5980 + v6031)
  t117 = (v6033 + 0x70bbe0ee)
  t118 = (v6035 - v6023)
  t119 = (v6055 * v6053)
  t120 = (v6057 + v6008)
  t121 = (v5998 + v6103)
  t122 = (v6115 - v6103)
  t123 = (v6043 & v6143)
  t124 = (v6152 >> 0x21)
  t125 = (v6161 >> 0x20)
  t126 = zext<?>(v6170)
  t127 = zext<?>(v6188)
  t128 = (v6045 & v6143)
  t129 = zext<?>(v6212)
  t130 = zext<?>(v6221)
  t131 = (v6222 << 0x21)
  t132 = (v6230 + v6197)
  t133 = (v6237 + v6087)
  t134 = (v6245 - v6103)
  t135 = (v6008 - v6103)
  t136 = (v6269 * v5980)
  t137 = (v6261 + v6276)
  t138 = (v6342 * v6344)
  t139 = (v6358 * v6356)
  t140 = (v6360 + v6346)
  t141 = (v6352 * v6340)
  t142 = zext<?>(v6378)
  t143 = zext<?>(v6381)
  t144 = (v6382 + v6382)
  t145 = (v6031 + v6376)
  t146 = (v6405 - v6389)
  t147 = (v6415 * v6344)
  t148 = (v6417 + v6372)
  t149 = (v6429 & v6431)
  t150 = (v6440 >> 0x21)
  t151 = (v6376 >> 0x20)
  t152 = zext<?>(v6456)
  t153 = (v6397 >> 0x1)
  t154 = (v6407 & v6431)
  t155 = concat(0x0, (((~(v6487) & ~(v6491)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6495)
  t157 = zext<?>(v6511)
  t158 = zext<?>(v6520)
  t159 = zext<?>(v6529)
  t160 = (v6530 << 0x21)
  t161 = (v6538 | v6471)
  t162 = (v6552 * v6356)
  t163 = (v6554 + v6372)
  t164 = (v6566 * v6545)
  t165 = (v6568 + v6421)
  t166 = (v6421 + v6545)
  t167 = (v6364 + v6582)
  t168 = (v6572 - v6582)
  t169 = (v6558 - v6582)
  t170 = (v6677 - v6670)
  t171 = (v6687 + v6679)
  t172 = concat(extract<63:8>(v6457), 0x0)
  t173 = concat(extract<63:8>(v6421), 0x0)
  t174 = (v6892 - v6894)
  t175 = (v6922 + v6894)
  t176 = (v6959 * v6957)
  t177 = (v6961 + v4416)
  t178 = (v6953 * v6973)
  t179 = (v7040 * v6951)
  t180 = (v7042 + v6975)
  t181 = (v6951 * v6957)
  t182 = (v7070 + v6975)
  t183 = (v6965 + v7084)
  t184 = (v7062 - v7084)
  t185 = (v7074 - v7084)
  t186 = (v7157 - v2792)
  t187 = (v7167 + v7159)
  t188 = (v7177 * v6545)
  t189 = (v7183 - v7185)
  t190 = (v7179 - v7185)
  t191 = (v7199 - v7195)
  t192 = (v7368 - v7370)
  t193 = (v7380 + v7372)
  t194 = (v7185 + v7425)
  t195 = -(v7425)
  t196 = (v7472 - v7474)
  t197 = (v7484 + v7476)
  t198 = (v7531 * v7533)
  t199 = (v7547 * v7545)
  t200 = (v7549 + v7535)
  t201 = (v7541 * v7529)
  t202 = (v7565 * v7533)
  t203 = (v7567 + v7561)
  t204 = (v7595 + v7571)
  t205 = (v7603 - v7589)
  t206 = (v7619 + v7611)
  t207 = (v7533 * v7545)
  t208 = (v7553 + v7589)
  t209 = (v7561 - v7589)
  t210 = (v7641 + v7629)
  t211 = (v7710 + v7702)
  t212 = (v7728 + v7720)
  t213 = (v7864 + v5959)
  t214 = (v7880 + v7872)
  t215 = (v8056 * v8054)
  t216 = (v8062 >> 0x20)
  t217 = (v8071 >> 0x3c)
  t218 = (v8064 >> (zext<64>(extract<7:0>(v8073)) & 0x3f))
  t219 = (v8080 ^ v8058)
  t220 = (v8089 * v8054)
  t221 = (v8096 ^ v8050)
  t222 = (v8052 << 0x30)
  t223 = (v8107 | v7946)
  t224 = (v8121 * v8100)
  t225 = -(v8123)
  t226 = (v8139 * v8100)
  t227 = (v8145 ^ v8050)
  t228 = (v8147 ^ v8141)
  t229 = (v8161 * v8100)
  t230 = (v8167 - v8163)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2058)
  t253 = extract<55:48>(v2058)
  t254 = extract<47:40>(v2058)
  t255 = extract<39:32>(v2058)
  t256 = extract<31:24>(v2058)
  t257 = extract<23:16>(v2058)
  t258 = extract<15:8>(v2058)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2051)
  t267 = extract<55:48>(v2051)
  t268 = extract<47:40>(v2051)
  t269 = extract<39:32>(v2051)
  t270 = extract<31:24>(v2051)
  t271 = extract<23:16>(v2051)
  t272 = extract<15:8>(v2051)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v2403)
  t295 = extract<55:48>(v2403)
  t296 = extract<47:40>(v2403)
  t297 = extract<39:32>(v2403)
  t298 = extract<31:24>(v2403)
  t299 = extract<23:16>(v2403)
  t300 = extract<15:8>(v2403)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2049)
  t309 = extract<55:48>(v2049)
  t310 = extract<47:40>(v2049)
  t311 = extract<39:32>(v2049)
  t312 = extract<31:24>(v2049)
  t313 = extract<23:16>(v2049)
  t314 = extract<15:8>(v2049)
  t315 = extract<63:56>(v2805)
  t316 = extract<55:48>(v2805)
  t317 = extract<47:40>(v2805)
  t318 = extract<39:32>(v2805)
  t319 = extract<31:24>(v2805)
  t320 = extract<23:16>(v2805)
  t321 = extract<15:8>(v2805)
  t322 = extract<63:56>(v2818)
  t323 = extract<55:48>(v2818)
  t324 = extract<47:40>(v2818)
  t325 = extract<39:32>(v2818)
  t326 = extract<31:24>(v2818)
  t327 = extract<23:16>(v2818)
  t328 = extract<15:8>(v2818)
  t329 = extract<63:56>(v2920)
  t330 = extract<55:48>(v2920)
  t331 = extract<47:40>(v2920)
  t332 = extract<39:32>(v2920)
  t333 = extract<31:24>(v2920)
  t334 = extract<23:16>(v2920)
  t335 = extract<15:8>(v2920)
  t336 = extract<63:56>(v2937)
  t337 = extract<55:48>(v2937)
  t338 = extract<47:40>(v2937)
  t339 = extract<39:32>(v2937)
  t340 = extract<31:24>(v2937)
  t341 = extract<23:16>(v2937)
  t342 = extract<15:8>(v2937)
  t343 = extract<63:56>(v2952)
  t344 = extract<55:48>(v2952)
  t345 = extract<47:40>(v2952)
  t346 = extract<39:32>(v2952)
  t347 = extract<31:24>(v2952)
  t348 = extract<23:16>(v2952)
  t349 = extract<15:8>(v2952)
  t350 = extract<63:56>(v2978)
  t351 = extract<55:48>(v2978)
  t352 = extract<47:40>(v2978)
  t353 = extract<39:32>(v2978)
  t354 = extract<31:24>(v2978)
  t355 = extract<23:16>(v2978)
  t356 = extract<15:8>(v2978)
  t357 = extract<63:56>(v2991)
  t358 = extract<55:48>(v2991)
  t359 = extract<47:40>(v2991)
  t360 = extract<39:32>(v2991)
  t361 = extract<31:24>(v2991)
  t362 = extract<23:16>(v2991)
  t363 = extract<15:8>(v2991)
  t364 = extract<63:56>(v3004)
  t365 = extract<55:48>(v3004)
  t366 = extract<47:40>(v3004)
  t367 = extract<39:32>(v3004)
  t368 = extract<31:24>(v3004)
  t369 = extract<23:16>(v3004)
  t370 = extract<15:8>(v3004)
  t371 = extract<63:56>(v3017)
  t372 = extract<55:48>(v3017)
  t373 = extract<47:40>(v3017)
  t374 = extract<39:32>(v3017)
  t375 = extract<31:24>(v3017)
  t376 = extract<23:16>(v3017)
  t377 = extract<15:8>(v3017)
  t378 = (v4621 - v4628)
  t379 = extract<63:56>(v4416)
  t380 = extract<55:48>(v4416)
  t381 = extract<47:40>(v4416)
  t382 = extract<39:32>(v4416)
  t383 = extract<31:24>(v4416)
  t384 = extract<23:16>(v4416)
  t385 = extract<15:8>(v4416)
  t386 = (v4726 - v4733)
  t387 = (v4839 - v4846)
  t388 = extract<63:56>(v5178)
  t389 = extract<55:48>(v5178)
  t390 = extract<47:40>(v5178)
  t391 = extract<39:32>(v5178)
  t392 = extract<31:24>(v5178)
  t393 = extract<23:16>(v5178)
  t394 = extract<15:8>(v5178)
  t395 = extract<63:56>(v5861)
  t396 = extract<55:48>(v5861)
  t397 = extract<47:40>(v5861)
  t398 = extract<39:32>(v5861)
  t399 = extract<31:24>(v5861)
  t400 = extract<23:16>(v5861)
  t401 = extract<15:8>(v5861)
  t402 = extract<63:56>(v5910)
  t403 = extract<55:48>(v5910)
  t404 = extract<47:40>(v5910)
  t405 = extract<39:32>(v5910)
  t406 = extract<31:24>(v5910)
  t407 = extract<23:16>(v5910)
  t408 = extract<15:8>(v5910)
  t409 = extract<63:56>(v5959)
  t410 = extract<55:48>(v5959)
  t411 = extract<47:40>(v5959)
  t412 = extract<39:32>(v5959)
  t413 = extract<31:24>(v5959)
  t414 = extract<23:16>(v5959)
  t415 = extract<15:8>(v5959)
  t416 = extract<31:0>(v5980)
  t417 = (v6012 & 0x3c2ad280)
  t418 = (extract<31:0>(v6163) & 0x5f590467)
  t419 = (v6145 - v6178)
  t420 = (extract<31:0>(v6154) + zext<?>(v6182))
  t421 = (v6145 - v6197)
  t422 = (v6188 - (v6170 + zext<?>(v6206)))
  t423 = (v6212 + 0x6fac8233)
  t424 = extract<31:0>(v6376)
  t425 = (v6378 & 0xcb6ef192)
  t426 = (extract<31:0>(v6449) & 0x588898ce)
  t427 = (v6471 - v6433)
  t428 = (extract<31:0>(v6493) | v6456)
  t429 = (extract<31:0>(v6464) - 0x65b778c9)
  t430 = (extract<31:0>(v6442) + zext<?>(v6505))
  t431 = (v6511 - v6495)
  t432 = (v6520 + 0x6c444c67)
  t433 = extract<63:56>(v6735)
  t434 = extract<55:48>(v6735)
  t435 = extract<47:40>(v6735)
  t436 = extract<39:32>(v6735)
  t437 = extract<31:24>(v6735)
  t438 = extract<23:16>(v6735)
  t439 = extract<15:8>(v6735)
  t440 = extract<63:56>(v6332)
  t441 = extract<55:48>(v6332)
  t442 = extract<47:40>(v6332)
  t443 = extract<39:32>(v6332)
  t444 = extract<31:24>(v6332)
  t445 = extract<23:16>(v6332)
  t446 = extract<15:8>(v6332)
  t447 = extract<63:56>(v6664)
  t448 = extract<55:48>(v6664)
  t449 = extract<47:40>(v6664)
  t450 = extract<39:32>(v6664)
  t451 = extract<31:24>(v6664)
  t452 = extract<23:16>(v6664)
  t453 = extract<15:8>(v6664)
  t454 = extract<63:56>(v6926)
  t455 = extract<55:48>(v6926)
  t456 = extract<47:40>(v6926)
  t457 = extract<39:32>(v6926)
  t458 = extract<31:24>(v6926)
  t459 = extract<23:16>(v6926)
  t460 = extract<15:8>(v6926)
  t461 = extract<63:56>(v7138)
  t462 = extract<55:48>(v7138)
  t463 = extract<47:40>(v7138)
  t464 = extract<39:32>(v7138)
  t465 = extract<31:24>(v7138)
  t466 = extract<23:16>(v7138)
  t467 = extract<15:8>(v7138)
  t468 = extract<63:56>(v7453)
  t469 = extract<55:48>(v7453)
  t470 = extract<47:40>(v7453)
  t471 = extract<39:32>(v7453)
  t472 = extract<31:24>(v7453)
  t473 = extract<23:16>(v7453)
  t474 = extract<15:8>(v7453)
  t475 = extract<63:56>(v7681)
  t476 = extract<55:48>(v7681)
  t477 = extract<47:40>(v7681)
  t478 = extract<39:32>(v7681)
  t479 = extract<31:24>(v7681)
  t480 = extract<23:16>(v7681)
  t481 = extract<15:8>(v7681)
  t482 = extract<63:56>(v7742)
  t483 = extract<55:48>(v7742)
  t484 = extract<47:40>(v7742)
  t485 = extract<39:32>(v7742)
  t486 = extract<31:24>(v7742)
  t487 = extract<23:16>(v7742)
  t488 = extract<15:8>(v7742)
  t489 = extract<63:56>(v7936)
  t490 = extract<55:48>(v7936)
  t491 = extract<47:40>(v7936)
  t492 = extract<39:32>(v7936)
  t493 = extract<31:24>(v7936)
  t494 = extract<23:16>(v7936)
  t495 = extract<15:8>(v7936)
  t496 = extract<63:56>(v7966)
  t497 = extract<55:48>(v7966)
  t498 = extract<47:40>(v7966)
  t499 = extract<39:32>(v7966)
  t500 = extract<31:24>(v7966)
  t501 = extract<23:16>(v7966)
  t502 = extract<15:8>(v7966)
  t503 = extract<7:0>(v8114)
  t504 = (0x2 * extract<7:0>(v8114))
  t505 = (0x3 * extract<7:0>(v8114))
  t506 = (0x4 * extract<7:0>(v8114))
  t507 = (0x5 * extract<7:0>(v8114))
  t508 = (0x6 * extract<7:0>(v8114))
  t509 = (0x7 * extract<7:0>(v8114))
  t510 = (0x8 * extract<7:0>(v8114))
  t511 = (0x9 * extract<7:0>(v8114))
  t512 = (0xa * extract<7:0>(v8114))
  t513 = (0xb * extract<7:0>(v8114))
  t514 = (0xc * extract<7:0>(v8114))
  t515 = (0xd * extract<7:0>(v8114))
  t516 = (0xe * extract<7:0>(v8114))
  t517 = (0xf * extract<7:0>(v8114))
  t518 = (0x10 * extract<7:0>(v8114))
  t519 = (0x11 * extract<7:0>(v8114))
  t520 = (0x12 * extract<7:0>(v8114))
  t521 = (0x13 * extract<7:0>(v8114))
  t522 = (0x14 * extract<7:0>(v8114))
  t523 = (0x15 * extract<7:0>(v8114))
  t524 = (0x16 * extract<7:0>(v8114))
  t525 = (0x17 * extract<7:0>(v8114))
  t526 = (0x18 * extract<7:0>(v8114))
  t527 = (0x19 * extract<7:0>(v8114))
  t528 = (0x1a * extract<7:0>(v8114))
  t529 = (0x1b * extract<7:0>(v8114))
  t530 = (0x1c * extract<7:0>(v8114))
  t531 = (0x1d * extract<7:0>(v8114))
  t532 = (0x1e * extract<7:0>(v8114))
  t533 = (0x1f * extract<7:0>(v8114))
  t534 = (0x20 * extract<7:0>(v8114))
  t535 = (0x21 * extract<7:0>(v8114))
  t536 = (0x22 * extract<7:0>(v8114))
  t537 = (0x23 * extract<7:0>(v8114))
  t538 = (0x24 * extract<7:0>(v8114))
  t539 = (0x25 * extract<7:0>(v8114))
  t540 = (0x26 * extract<7:0>(v8114))
  t541 = (0x27 * extract<7:0>(v8114))
  t542 = (0x28 * extract<7:0>(v8114))
  t543 = (0x29 * extract<7:0>(v8114))
  t544 = (0x2a * extract<7:0>(v8114))
  t545 = (0x2b * extract<7:0>(v8114))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021009b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14136ba35: mov rbp, rsp
    rbp = v2770;

    // 0x14136ba3f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14136ba4a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14136ba56: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14136ba64: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14136ba73: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14136bab8: mov r8, rdx
    r8 = v2883;

    // 0x14136bac8: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x14136bad8: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14136bae7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14136baef: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14136bafe: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14136bb0d: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14136bb1c: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x14136bb2b: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14136bb3a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14136bb93: mov r10, rax
    r10 = v2879;

    // 0x14136bc09: mov rdi, r10
    rdi = v3114;

    // 0x14136bc4c: mov r9, rdi
    r9 = v3253;

    // 0x14136bc4f: mov rdi, rsi
    rdi = v2881;

    // 0x14136bc63: mov rdx, r11
    rdx = v2950;

    // 0x14136bc66: mov rsi, r11
    rsi = v2950;

    // 0x14136bc73: mov r11, rdi
    r11 = v3312;

    // 0x14136bc86: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2833;

    // 0x14136bcd9: mov rdx, rcx
    rdx = v3472;

    // 0x14136bce0: mov rax, r11
    rax = v3357;

    // 0x14136bcf6: imul rcx, rdx
    rcx = v3507;

    // 0x14136bd2b: mov r13, r9
    r13 = v3310;

    // 0x14136bd2e: add r8, rdx
    r8 = v3573;

    // 0x14136bd49: mov r8, rsi
    r8 = v3336;

    // 0x14136bd5f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2965;

    // 0x14136bd73: mov rdi, rsi
    rdi = v3647;

    // 0x14136bd76: xor rdi, rax
    rdi = v3649;

    // 0x14136bd7d: mov rcx, rdi
    rcx = v3660;

    // 0x14136bd84: mov r15, rdi
    r15 = v3660;

    // 0x14136bd98: mov r10, rsi
    r10 = v3647;

    // 0x14136bd9b: xor r10, r9
    r10 = v3689;

    // 0x14136bda2: mov rcx, r10
    rcx = v3700;

    // 0x14136bda9: mov r11, r10
    r11 = v3700;

    // 0x14136bdd1: mov r10, rax
    r10 = v3760;

    // 0x14136bde9: mov rdi, rsi
    rdi = v3647;

    // 0x14136bdec: xor rdi, rax
    rdi = v3780;

    // 0x14136bdf3: mov rcx, rdi
    rcx = v3802;

    // 0x14136bdfa: mov r9, rdi
    r9 = v3802;

    // 0x14136be1f: mov rdi, rax
    rdi = v3862;

    // 0x14136be55: mov rcx, rdi
    rcx = v3869;

    // 0x14136be58: or rcx, r10
    rcx = v3767;

    // 0x14136be68: xor rsi, rdi
    rsi = v3960;

    // 0x14136be6f: mov rcx, rsi
    rcx = v3969;

    // 0x14136be76: mov r10, rsi
    r10 = v3969;

    // 0x14136becc: mov r8, r12
    r8 = v3637;

    // 0x14136becf: imul r8, rcx
    r8 = v4085;

    // 0x14136bee0: mov rbx, r12
    rbx = v4100;

    // 0x14136bee6: mov r9, rbx
    r9 = v4104;

    // 0x14136beec: mov rdi, r8
    rdi = v4087;

    // 0x14136befa: imul r15, rcx
    r15 = v4077;

    // 0x14136befe: mov r8, rcx
    r8 = v4040;

    // 0x14136bf19: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2833;

    // 0x14136bf40: imul rax, r8
    rax = v4199;

    // 0x14136bf58: mov r8, qword ptr [rbp - 0x20]
    r8 = v3472;

    // 0x14136bf5c: imul rax, r8
    rax = v4246;

    // 0x14136bf77: mov r12, rax
    r12 = v4306;

    // 0x14136bfc0: add rcx, rdx
    rcx = v4362;

    // 0x14136bfd5: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t1;

    // 0x14136bfe7: mov rax, rcx
    rax = v4408;

    // 0x14136bfea: mov rdx, rcx
    rdx = v4408;

    // 0x14136bfed: xor rax, r11
    rax = t2;

    // 0x14136bff0: imul rax, r11
    rax = t3;

    // 0x14136bff4: mov rcx, rax
    rcx = v4425;

    // 0x14136bff7: shr rcx, 0x3c
    rcx = t4;

    // 0x14136bffb: mov rdi, rax
    rdi = v4425;

    // 0x14136bffe: shr rdi, 0x20
    rdi = t5;

    // 0x14136c002: shr rdi, cl
    rdi = t6;

    // 0x14136c005: xor rdi, rax
    rdi = t7;

    // 0x14136c012: mov rax, rdx
    rax = v4416;

    // 0x14136c015: xor rax, r10
    rax = t8;

    // 0x14136c018: imul rax, r10
    rax = t9;

    // 0x14136c01c: mov rcx, rax
    rcx = v4472;

    // 0x14136c01f: shr rcx, 0x3c
    rcx = t10;

    // 0x14136c023: mov rsi, rax
    rsi = v4472;

    // 0x14136c026: shr rsi, 0x20
    rsi = t11;

    // 0x14136c02a: shr rsi, cl
    rsi = t12;

    // 0x14136c02d: imul rdi, r11
    rdi = t13;

    // 0x14136c031: xor rsi, rax
    rsi = t14;

    // 0x14136c034: imul rsi, r10
    rsi = t15;

    // 0x14136c042: mov r10, rdx
    r10 = v4416;

    // 0x14136c045: xor r10, rax
    r10 = t16;

    // 0x14136c048: imul r10, rax
    r10 = t17;

    // 0x14136c04c: mov rcx, r10
    rcx = v4527;

    // 0x14136c04f: shr rcx, 0x3c
    rcx = t18;

    // 0x14136c053: mov r11, r10
    r11 = v4527;

    // 0x14136c056: shr r11, 0x20
    r11 = t19;

    // 0x14136c05a: shr r11, cl
    r11 = t20;

    // 0x14136c05d: xor r11, r10
    r11 = t21;

    // 0x14136c060: imul r11, rax
    r11 = t22;

    // 0x14136c06c: xor rdi, rsi
    rdi = t23;

    // 0x14136c079: sub r14, rdi
    r14 = t24;

    // 0x14136c07c: mov rax, qword ptr [rbp - 0x98]
    rax = v2846;

    // 0x14136c08d: xor r11, rsi
    r11 = t25;

    // 0x14136c0a0: setne r10b
    r10 = t26;

    // 0x14136c0ae: mov r8, rdx
    r8 = v4416;

    // 0x14136c0b8: xor rdx, r11
    rdx = t27;

    // 0x14136c0bb: imul rdx, r11
    rdx = t28;

    // 0x14136c0bf: mov rcx, rdx
    rcx = v4669;

    // 0x14136c0c2: shr rcx, 0x3c
    rcx = t29;

    // 0x14136c0c6: mov rax, rdx
    rax = v4669;

    // 0x14136c0c9: shr rax, 0x20
    rax = t30;

    // 0x14136c0cd: shr rax, cl
    rax = t31;

    // 0x14136c0de: mov r13, qword ptr [rbp - 0x80]
    r13 = v3587;

    // 0x14136c0e6: xor rax, rdx
    rax = t32;

    // 0x14136c0e9: imul rax, r11
    rax = t33;

    // 0x14136c0ed: or r10, r9
    r10 = t34;

    // 0x14136c0f0: xor rax, rsi
    rax = t35;

    // 0x14136c103: mov rax, qword ptr [rbp - 0x78]
    rax = v4126;

    // 0x14136c107: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4207;

    // 0x14136c117: setne r12b
    r12 = t36;

    // 0x14136c125: mov rdx, r8
    rdx = v4649;

    // 0x14136c128: xor rdx, rax
    rdx = t37;

    // 0x14136c12b: imul rdx, rax
    rdx = t38;

    // 0x14136c12f: mov rcx, rdx
    rcx = v4782;

    // 0x14136c132: shr rcx, 0x3c
    rcx = t39;

    // 0x14136c136: mov r9, rdx
    r9 = v4782;

    // 0x14136c139: shr r9, 0x20
    r9 = t40;

    // 0x14136c13d: shr r9, cl
    r9 = t41;

    // 0x14136c140: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4277;

    // 0x14136c144: mov r8, qword ptr [rbp - 0x58]
    r8 = v4385;

    // 0x14136c148: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4567;

    // 0x14136c150: xor r9, rdx
    r9 = t42;

    // 0x14136c153: imul r9, rax
    r9 = t43;

    // 0x14136c157: xor r9, rsi
    r9 = t44;

    // 0x14136c169: setne bl
    rbx = t45;

    // 0x14136c16c: or rbx, r12
    rbx = t46;

    // 0x14136c16f: or rbx, r10
    rbx = t47;

    // 0x14136c172: imul rbx, r14
    rbx = t48;

    // 0x14136c176: add rbx, rdi
    rbx = t49;

    // 0x14136c183: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3647;

    // 0x14136c187: xor rsi, rdx
    rsi = v4891;

    // 0x14136c18e: mov rcx, rsi
    rcx = v4902;

    // 0x14136c195: mov rax, rsi
    rax = v4902;

    // 0x14136c1aa: sub rax, rbx
    rax = t50;

    // 0x14136c1b7: mov r8, r11
    r8 = v4767;

    // 0x14136c1ba: xor r8, rdi
    r8 = v4957;

    // 0x14136c1c1: mov rcx, r8
    rcx = v4968;

    // 0x14136c1c8: mov rsi, r8
    rsi = v4968;

    // 0x14136c1dc: add rdx, rax
    rdx = t51;

    // 0x14136c1f0: mov r8, r11
    r8 = v4767;

    // 0x14136c1f3: xor r8, rdi
    r8 = v5018;

    // 0x14136c1fa: mov rcx, r8
    rcx = v5029;

    // 0x14136c201: mov rax, r8
    rax = v5029;

    // 0x14136c22c: mov r8, r11
    r8 = v4767;

    // 0x14136c22f: mov r10, r11
    r10 = v4767;

    // 0x14136c232: xor r8, rsi
    r8 = v5085;

    // 0x14136c239: mov rcx, r8
    rcx = v5098;

    // 0x14136c240: mov r9, r8
    r9 = v5098;

    // 0x14136c261: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4040;

    // 0x14136c265: mov r14, qword ptr [rbp - 0x20]
    r14 = v3472;

    // 0x14136c270: mov rsi, rbx
    rsi = v4883;

    // 0x14136c273: neg rsi
    rsi = t52;

    // 0x14136c276: mov r11, rsi
    r11 = v5178;

    // 0x14136c27d: imul rdx, rcx
    rdx = v4999;

    // 0x14136c288: sete sil
    rsi = t53;

    // 0x14136c296: mov r8, r10
    r8 = v5089;

    // 0x14136c29d: xor r8, rdi
    r8 = v5223;

    // 0x14136c2a4: mov rcx, r8
    rcx = v5245;

    // 0x14136c2ab: mov r9, r8
    r9 = v5245;

    // 0x14136c2bc: mov rdi, r14
    rdi = v5156;

    // 0x14136c2db: mov r14, rcx
    r14 = v5328;

    // 0x14136c2ec: mov r8, r10
    r8 = v5089;

    // 0x14136c2ef: xor r8, rdi
    r8 = v5334;

    // 0x14136c2f6: mov rcx, r8
    rcx = v5345;

    // 0x14136c2fd: mov r9, r8
    r9 = v5345;

    // 0x14136c318: mov rsi, r11
    rsi = v5186;

    // 0x14136c31b: sub rsi, rdx
    rsi = t54;

    // 0x14136c328: add rdi, rsi
    rdi = t55;

    // 0x14136c32b: add rdi, r9
    rdi = t56;

    // 0x14136c332: mov r13, r14
    r13 = v5374;

    // 0x14136c339: sub rsi, rdi
    rsi = v5412;

    // 0x14136c346: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2805;

    // 0x14136c34d: mov r11, r10
    r11 = v5465;

    // 0x14136c350: xor r11, r8
    r11 = t57;

    // 0x14136c353: imul r11, r8
    r11 = t58;

    // 0x14136c357: mov rcx, r11
    rcx = v5476;

    // 0x14136c35a: shr rcx, 0x3c
    rcx = t59;

    // 0x14136c35e: mov r9, r11
    r9 = v5476;

    // 0x14136c361: shr r9, 0x20
    r9 = t60;

    // 0x14136c365: shr r9, cl
    r9 = t61;

    // 0x14136c372: add rax, rsi
    rax = t62;

    // 0x14136c375: xor r9, r11
    r9 = t63;

    // 0x14136c378: imul r9, r8
    r9 = t64;

    // 0x14136c386: mov r8, r10
    r8 = v5465;

    // 0x14136c389: xor r8, rsi
    r8 = t65;

    // 0x14136c38c: imul r8, rsi
    r8 = t66;

    // 0x14136c390: mov rcx, r8
    rcx = v5537;

    // 0x14136c393: shr rcx, 0x3c
    rcx = t67;

    // 0x14136c397: mov r11, r8
    r11 = v5537;

    // 0x14136c39a: shr r11, 0x20
    r11 = t68;

    // 0x14136c39e: shr r11, cl
    r11 = t69;

    // 0x14136c3a1: xor r11, r8
    r11 = t70;

    // 0x14136c3a4: imul r11, rsi
    r11 = t71;

    // 0x14136c3a8: xor r9, r11
    r9 = t72;

    // 0x14136c3b5: xor rsi, r9
    rsi = t73;

    // 0x14136c3c2: mov r14, r10
    r14 = v5465;

    // 0x14136c3c5: xor r14, r8
    r14 = t74;

    // 0x14136c3c8: imul r14, r8
    r14 = t75;

    // 0x14136c3cc: mov rcx, r14
    rcx = v5604;

    // 0x14136c3cf: shr rcx, 0x3c
    rcx = t76;

    // 0x14136c3d3: mov r9, r14
    r9 = v5604;

    // 0x14136c3d6: shr r9, 0x20
    r9 = t77;

    // 0x14136c3da: shr r9, cl
    r9 = t78;

    // 0x14136c3dd: xor r9, r14
    r9 = t79;

    // 0x14136c3e0: imul r9, r8
    r9 = t80;

    // 0x14136c3e4: xor r9, r11
    r9 = t81;

    // 0x14136c3f1: mov r14, r10
    r14 = v5465;

    // 0x14136c3f4: xor r14, r8
    r14 = t82;

    // 0x14136c3f7: imul r14, r8
    r14 = t83;

    // 0x14136c3fb: mov rcx, r14
    rcx = v5662;

    // 0x14136c3fe: shr rcx, 0x3c
    rcx = t84;

    // 0x14136c402: mov r15, r14
    r15 = v5662;

    // 0x14136c405: shr r15, 0x20
    r15 = t85;

    // 0x14136c409: shr r15, cl
    r15 = t86;

    // 0x14136c416: xor rcx, r9
    rcx = t87;

    // 0x14136c419: or rcx, rsi
    rcx = t88;

    // 0x14136c41c: xor r15, r14
    r15 = t89;

    // 0x14136c41f: imul r15, r8
    r15 = t90;

    // 0x14136c423: xor r15, r11
    r15 = t91;

    // 0x14136c430: xor rsi, r15
    rsi = t92;

    // 0x14136c433: mov r12, qword ptr [rbp - 0x98]
    r12 = v2846;

    // 0x14136c43d: mov r9, qword ptr [rbp - 0x68]
    r9 = v3585;

    // 0x14136c450: or rsi, rcx
    rsi = t93;

    // 0x14136c458: sete cl
    rcx = t94;

    // 0x14136c45e: mov r9, rcx
    r9 = v5775;

    // 0x14136c472: mov r8, r10
    r8 = v5465;

    // 0x14136c475: xor r8, rsi
    r8 = t95;

    // 0x14136c478: imul r8, rsi
    r8 = t96;

    // 0x14136c47c: mov rcx, r8
    rcx = v5806;

    // 0x14136c47f: shr rcx, 0x3c
    rcx = t97;

    // 0x14136c483: mov r14, r8
    r14 = v5806;

    // 0x14136c486: shr r14, 0x20
    r14 = t98;

    // 0x14136c48a: shr r14, cl
    r14 = t99;

    // 0x14136c48d: xor r14, r8
    r14 = t100;

    // 0x14136c490: imul r14, rsi
    r14 = t101;

    // 0x14136c494: xor r14, r11
    r14 = t102;

    // 0x14136c497: add rdi, rdx
    rdi = v5199;

    // 0x14136c49a: sub r14, rbx
    r14 = t103;

    // 0x14136c4a1: mov rcx, r14
    rcx = v5861;

    // 0x14136c4a4: sub rcx, rdi
    rcx = t104;

    // 0x14136c4a7: sub rcx, rax
    rcx = v5882;

    // 0x14136c4b4: add rdx, rcx
    rdx = t105;

    // 0x14136c4b7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14136c4be: add rcx, rbx
    rcx = t106;

    // 0x14136c4c5: add rdi, rcx
    rdi = t107;

    // 0x14136c4c8: add rdi, rax
    rdi = v5929;

    // 0x14136c4d5: add rax, rdi
    rax = t108;

    // 0x14136c4dc: add rax, rdx
    rax = v5947;

    // 0x14136c4ed: mov r14, r10
    r14 = v5465;

    // 0x14136c4f0: imul rax, r10
    rax = t109;

    // 0x14136c4f4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4603;

    // 0x14136c4f8: imul rcx, r10
    rcx = v5465;

    // 0x14136c506: imul rsi, rcx
    rsi = t110;

    // 0x14136c50a: add rsi, rax
    rsi = t111;

    // 0x14136c517: imul r9, rcx
    r9 = t112;

    // 0x14136c51b: mov eax, r14d
    rax = t113;

    // 0x14136c51e: and eax, 0x3c2ad280
    rax = t114;

    // 0x14136c523: add rax, rax
    rax = t115;

    // 0x14136c52c: lea r11, [r14 + r10]
    r11 = t116;

    // 0x14136c530: add r11, 0x70bbe0ee
    r11 = t117;

    // 0x14136c537: mov rdi, r11
    rdi = v6035;

    // 0x14136c53a: sub r11, rax
    r11 = t118;

    // 0x14136c547: mov rdx, r14
    rdx = v5980;

    // 0x14136c54a: imul rdx, r8
    rdx = t119;

    // 0x14136c557: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4754;

    // 0x14136c55e: add rdx, r9
    rdx = t120;

    // 0x14136c56f: lea r12, [rdx + rbx]
    r12 = v6087;

    // 0x14136c573: imul r12, qword ptr [rbp - 0x18]
    r12 = v6101;

    // 0x14136c578: add rsi, r12
    rsi = t121;

    // 0x14136c57b: add rcx, rdx
    rcx = v6087;

    // 0x14136c57e: sub rcx, r12
    rcx = t122;

    // 0x14136c585: add rsi, rcx
    rsi = v6107;

    // 0x14136c592: and rdi, r15
    rdi = t123;

    // 0x14136c595: mov rbx, r14
    rbx = v5980;

    // 0x14136c598: shr rbx, 0x21
    rbx = t124;

    // 0x14136c59c: mov rax, r14
    rax = v5980;

    // 0x14136c59f: shr rax, 0x20
    rax = t125;

    // 0x14136c5a3: and eax, 0x5f590467
    rax = t126;

    // 0x14136c5b2: adc ebx, 0
    rbx = t127;

    // 0x14136c5b5: and r11, r15
    r11 = t128;

    // 0x14136c5bb: sbb ebx, eax
    rbx = t129;

    // 0x14136c5bd: add ebx, 0x6fac8233
    rbx = t130;

    // 0x14136c5c3: shl rbx, 0x21
    rbx = t131;

    // 0x14136c5c7: add rbx, r11
    rbx = t132;

    // 0x14136c5ca: add rbx, rdx
    rbx = t133;

    // 0x14136c5cd: sub rbx, r12
    rbx = t134;

    // 0x14136c5d0: sub r9, r12
    r9 = t135;

    // 0x14136c5d6: imul r8, r14
    r8 = t136;

    // 0x14136c5da: add r9, r8
    r9 = t137;

    // 0x14136c5dd: sub rbx, rcx
    rbx = v6253;

    // 0x14136c5e0: sub r9, rcx
    r9 = v6280;

    // 0x14136c5e3: mov r11, qword ptr [rbp - 0x38]
    r11 = v5747;

    // 0x14136c5eb: add rsi, rbx
    rsi = v6135;

    // 0x14136c5ee: sub r9, rbx
    r9 = v6296;

    // 0x14136c5f1: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5775;

    // 0x14136c5fc: add r9, rsi
    r9 = v6310;

    // 0x14136c60d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2818;

    // 0x14136c611: imul rdx, r13
    rdx = t138;

    // 0x14136c615: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4603;

    // 0x14136c619: imul rcx, r13
    rcx = v6344;

    // 0x14136c627: mov r8, rcx
    r8 = v6352;

    // 0x14136c62a: imul r8, r15
    r8 = t139;

    // 0x14136c62e: add r8, rdx
    r8 = t140;

    // 0x14136c631: imul rcx, rax
    rcx = t141;

    // 0x14136c635: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2937;

    // 0x14136c63c: mov eax, edi
    rax = t142;

    // 0x14136c63e: and eax, 0xcb6ef192
    rax = t143;

    // 0x14136c643: add rax, rax
    rax = t144;

    // 0x14136c646: add r10, rdi
    r10 = t145;

    // 0x14136c649: mov rdx, r10
    rdx = v6397;

    // 0x14136c64c: sub rdx, rax
    rdx = t146;

    // 0x14136c653: imul rbx, r13
    rbx = t147;

    // 0x14136c657: add rbx, rcx
    rbx = t148;

    // 0x14136c65a: mov rsi, r10
    rsi = v6397;

    // 0x14136c667: and rsi, r12
    rsi = t149;

    // 0x14136c66a: mov rax, rdi
    rax = v6376;

    // 0x14136c66d: shr rax, 0x21
    rax = t150;

    // 0x14136c671: shr rdi, 0x20
    rdi = t151;

    // 0x14136c675: and edi, 0x588898ce
    rdi = t152;

    // 0x14136c67b: shr r10, 1
    r10 = t153;

    // 0x14136c67e: and rdx, r12
    rdx = t154;

    // 0x14136c687: seta r12b
    r12 = t155;

    // 0x14136c68b: or r12d, edi
    r12 = t156;

    // 0x14136c695: adc eax, 0
    rax = t157;

    // 0x14136c698: sub eax, r12d
    rax = t158;

    // 0x14136c69b: add eax, 0x6c444c67
    rax = t159;

    // 0x14136c6a0: shl rax, 0x21
    rax = t160;

    // 0x14136c6a4: or rax, rdx
    rax = t161;

    // 0x14136c6a7: mov rsi, r13
    rsi = v6344;

    // 0x14136c6aa: imul rsi, r15
    rsi = t162;

    // 0x14136c6ae: add rsi, rcx
    rsi = t163;

    // 0x14136c6bb: imul rcx, rax
    rcx = t164;

    // 0x14136c6bf: add rcx, rbx
    rcx = t165;

    // 0x14136c6c2: lea rdx, [rbx + rax]
    rdx = t166;

    // 0x14136c6c6: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6580;

    // 0x14136c6cb: add r8, rdx
    r8 = t167;

    // 0x14136c6ce: sub rcx, rdx
    rcx = t168;

    // 0x14136c6d1: sub rsi, rdx
    rsi = t169;

    // 0x14136c6d9: add r8, rcx
    r8 = v6586;

    // 0x14136c6dc: sub rsi, rcx
    rsi = v6602;

    // 0x14136c6df: mov rcx, r14
    rcx = v6326;

    // 0x14136c6e2: or rcx, r11
    rcx = v6304;

    // 0x14136c6e9: mov r11, rcx
    r11 = v6632;

    // 0x14136c6f0: add rsi, r8
    rsi = v6614;

    // 0x14136c6f3: mov rcx, rsi
    rcx = v6656;

    // 0x14136c700: mov r13, qword ptr [rbp - 0x98]
    r13 = v2846;

    // 0x14136c70a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2920;

    // 0x14136c711: sub rdx, rsi
    rdx = t170;

    // 0x14136c71e: add r8, rdx
    r8 = t171;

    // 0x14136c721: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5310;

    // 0x14136c72c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4018;

    // 0x14136c733: or r10, qword ptr [rbp - 0xf8]
    r10 = v3862;

    // 0x14136c73a: mov dil, byte ptr [rbp - 0x48]
    rdi = t172;

    // 0x14136c741: or r10, qword ptr [rbp - 0x88]
    r10 = v3760;

    // 0x14136c748: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2673;

    // 0x14136c74f: mov r10, qword ptr [rbp - 0x20]
    r10 = v5959;

    // 0x14136c75e: setne bl
    rbx = t173;

    // 0x14136c761: or bl, dil
    rbx = t173;

    // 0x14136c779: or rcx, r11
    rcx = v6643;

    // 0x14136c784: add rdi, r8
    rdi = v6792;

    // 0x14136c7bb: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2937;

    // 0x14136c7c2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2805;

    // 0x14136c7c9: sub rcx, rdx
    rcx = t174;

    // 0x14136c7d2: or rsi, r14
    rsi = v6906;

    // 0x14136c7d5: mov r13, r14
    r13 = v6326;

    // 0x14136c7d8: imul rsi, rcx
    rsi = v6896;

    // 0x14136c7dc: add rsi, rdx
    rsi = t175;

    // 0x14136c7df: mov rdi, r15
    rdi = v6733;

    // 0x14136c7e9: mov r15, qword ptr [rbp - 0x10]
    r15 = v4603;

    // 0x14136c7ed: mov r8, r15
    r8 = v6947;

    // 0x14136c7f0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2952;

    // 0x14136c7f7: imul r8, rcx
    r8 = v6951;

    // 0x14136c805: mov rsi, r8
    rsi = v6953;

    // 0x14136c808: imul rsi, r9
    rsi = t176;

    // 0x14136c80c: add rsi, qword ptr [rbp - 0xe8]
    rsi = t177;

    // 0x14136c81d: imul r8, rdx
    r8 = t178;

    // 0x14136c821: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4754;

    // 0x14136c825: mov r10, rdx
    r10 = v6979;

    // 0x14136c84e: or rdx, r10
    rdx = v7026;

    // 0x14136c855: imul r10, rcx
    r10 = t179;

    // 0x14136c859: add r10, r8
    r10 = t180;

    // 0x14136c86a: lea rbx, [rdx + r10]
    rbx = v7046;

    // 0x14136c86e: add r11, r10
    r11 = v7046;

    // 0x14136c871: imul rcx, r9
    rcx = t181;

    // 0x14136c875: add rcx, r8
    rcx = t182;

    // 0x14136c878: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5158;

    // 0x14136c87c: imul rbx, rdx
    rbx = v7060;

    // 0x14136c880: add rsi, rbx
    rsi = t183;

    // 0x14136c883: sub r11, rbx
    r11 = t184;

    // 0x14136c886: sub rcx, rbx
    rcx = t185;

    // 0x14136c889: mov r10, qword ptr [rbp - 0x30]
    r10 = v5374;

    // 0x14136c891: add rsi, r11
    rsi = v7088;

    // 0x14136c894: sub rcx, r11
    rcx = v7104;

    // 0x14136c89c: add rcx, rsi
    rcx = v7118;

    // 0x14136c8a6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5178;

    // 0x14136c8aa: sub rcx, qword ptr [rbp - 0xa8]
    rcx = t186;

    // 0x14136c8bb: add r8, rcx
    r8 = t187;

    // 0x14136c8c8: imul rbx, rax
    rbx = t188;

    // 0x14136c8cc: mov r12, rax
    r12 = v6545;

    // 0x14136c8cf: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2991;

    // 0x14136c8d6: sub r12, rdi
    r12 = t189;

    // 0x14136c8d9: imul r12, rdx
    r12 = v7187;

    // 0x14136c8dd: sub rbx, rdi
    rbx = t190;

    // 0x14136c8e0: sub rbx, r12
    rbx = t191;

    // 0x14136c8f5: imul r11, rdx
    r11 = v7223;

    // 0x14136c90a: or r10, rdx
    r10 = v7082;

    // 0x14136c90d: mov rsi, r10
    rsi = v7243;

    // 0x14136c913: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2965;

    // 0x14136c928: mov rdx, rsi
    rdx = v7261;

    // 0x14136c92f: add rdx, qword ptr [rbp - 0x100]
    rdx = v3886;

    // 0x14136c94c: add rax, qword ptr [rbp - 0x110]
    rax = v3387;

    // 0x14136c957: add rax, rsi
    rax = v7293;

    // 0x14136c95a: add rcx, rsi
    rcx = v7283;

    // 0x14136c95d: mov r15, qword ptr [rbp - 0x38]
    r15 = v5747;

    // 0x14136c965: add rdx, rax
    rdx = v7323;

    // 0x14136c968: sub rcx, rax
    rcx = v7313;

    // 0x14136c96f: add rcx, rdx
    rcx = v7327;

    // 0x14136c972: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2673;

    // 0x14136c980: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2978;

    // 0x14136c987: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6843;

    // 0x14136c98e: sub rcx, rsi
    rcx = t192;

    // 0x14136c99b: add rax, rcx
    rax = t193;

    // 0x14136c9ab: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6800;

    // 0x14136c9b3: add rcx, rax
    rcx = v7392;

    // 0x14136c9bd: add rbx, r12
    rbx = v7195;

    // 0x14136c9c0: add rdi, rbx
    rdi = t194;

    // 0x14136c9c3: neg rbx
    rbx = t195;

    // 0x14136c9cb: add rbx, rdi
    rbx = v7433;

    // 0x14136c9d5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3004;

    // 0x14136c9dc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6863;

    // 0x14136c9e3: sub rcx, rdi
    rcx = t196;

    // 0x14136c9f0: add rax, rcx
    rax = t197;

    // 0x14136ca04: add rcx, rax
    rcx = v7500;

    // 0x14136ca0e: mov r12, rdx
    r12 = v7355;

    // 0x14136ca1f: mov r9, qword ptr [rbp - 0x130]
    r9 = v3017;

    // 0x14136ca26: imul rcx, r9
    rcx = t198;

    // 0x14136ca2a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4603;

    // 0x14136ca2e: imul rdx, r9
    rdx = v7533;

    // 0x14136ca3c: mov rdi, rdx
    rdi = v7541;

    // 0x14136ca3f: imul rdi, rsi
    rdi = t199;

    // 0x14136ca43: add rdi, rcx
    rdi = t200;

    // 0x14136ca46: imul rdx, rax
    rdx = t201;

    // 0x14136ca4e: imul rax, r9
    rax = t202;

    // 0x14136ca52: add rax, rdx
    rax = t203;

    // 0x14136ca55: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5089;

    // 0x14136ca59: add rbx, rax
    rbx = v7571;

    // 0x14136ca5c: imul rbx, r10
    rbx = v7581;

    // 0x14136ca60: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3521;

    // 0x14136ca6e: add rcx, rax
    rcx = t204;

    // 0x14136ca71: sub rcx, rbx
    rcx = t205;

    // 0x14136ca7e: add rax, rcx
    rax = t206;

    // 0x14136ca81: imul r9, rsi
    r9 = t207;

    // 0x14136ca85: add rdi, rbx
    rdi = t208;

    // 0x14136ca88: sub rdx, rbx
    rdx = t209;

    // 0x14136ca8b: add rdx, r9
    rdx = t210;

    // 0x14136ca92: add rdi, rax
    rdi = v7633;

    // 0x14136ca95: sub rdx, rax
    rdx = v7649;

    // 0x14136ca9c: add rdx, rdi
    rdx = v7661;

    // 0x14136caa7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5861;

    // 0x14136caab: sub rcx, r8
    rcx = v7700;

    // 0x14136cab8: add rax, rcx
    rax = t211;

    // 0x14136cabb: add r8, qword ptr [rbp - 0x60]
    r8 = v5910;

    // 0x14136cac9: add rcx, r8
    rcx = t212;

    // 0x14136cad0: add rcx, rax
    rcx = v7730;

    // 0x14136cb02: imul rax, qword ptr [rbp - 0x18]
    rax = v7790;

    // 0x14136cb07: sub r11, r14
    r11 = v7225;

    // 0x14136cb1b: sub r11, rcx
    r11 = v7796;

    // 0x14136cb36: add rax, r14
    rax = v7840;

    // 0x14136cb39: add rax, rcx
    rax = v7848;

    // 0x14136cb3c: add rax, rsi
    rax = v7856;

    // 0x14136cb3f: add rax, qword ptr [rbp - 0x20]
    rax = t213;

    // 0x14136cb4d: add rcx, rax
    rcx = t214;

    // 0x14136cb57: pop rbp
    rbp = v2057;

    // 0x1403ded15: mov rsp, r12
    rsp = v7527;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6332;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6664;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6822;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6926;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7138;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7347;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7406;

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
    rbx = v7453;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7508;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7681;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7922;

    // 0x14014ff7b: mov rax, rcx
    rax = v7916;

    // 0x14014ff88: mov r10, rsi
    r10 = v8050;

    // 0x14014ff8b: imul r10, r8
    r10 = t215;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8058;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t216;

    // 0x14014ff96: mov rcx, r10
    rcx = v8058;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t217;

    // 0x14014ff9d: shr rbx, cl
    rbx = t218;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7972;

    // 0x14014ffa3: xor rbx, r10
    rbx = t219;

    // 0x14014ffa6: imul rbx, r8
    rbx = t220;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t221;

    // 0x14014ffad: shl rax, 0x30
    rax = t222;

    // 0x14014ffb1: or rax, r9
    rax = t223;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t224;

    // 0x14014ffc9: neg rcx
    rcx = t225;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t226;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t227;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t228;

    // 0x14014fff8: imul rdx, rbx
    rdx = t229;

    // 0x140150003: sub r9, rdx
    r9 = t230;

    // 0x140150006: mov rdx, rax
    rdx = v8114;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee77 = t238;
    *(uint8_t*)0x7fff001fee76 = t239;
    *(uint8_t*)0x7fff001fee75 = t240;
    *(uint8_t*)0x7fff001fee74 = t241;
    *(uint8_t*)0x7fff001fee73 = t242;
    *(uint8_t*)0x7fff001fee72 = t243;
    *(uint8_t*)0x7fff001fee71 = t244;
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
    *(uint8_t*)0x7fff001fee97 = t245;
    *(uint8_t*)0x7fff001fee96 = t246;
    *(uint8_t*)0x7fff001fee95 = t247;
    *(uint8_t*)0x7fff001fee94 = t248;
    *(uint8_t*)0x7fff001fee93 = t249;
    *(uint8_t*)0x7fff001fee92 = t250;
    *(uint8_t*)0x7fff001fee91 = t251;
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
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001fef2f = t266;
    *(uint8_t*)0x7fff001fef2e = t267;
    *(uint8_t*)0x7fff001fef2d = t268;
    *(uint8_t*)0x7fff001fef2c = t269;
    *(uint8_t*)0x7fff001fef2b = t270;
    *(uint8_t*)0x7fff001fef2a = t271;
    *(uint8_t*)0x7fff001fef29 = t272;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t273;
    *(uint8_t*)0x7fff001fef3e = t274;
    *(uint8_t*)0x7fff001fef3d = t275;
    *(uint8_t*)0x7fff001fef3c = t276;
    *(uint8_t*)0x7fff001fef3b = t277;
    *(uint8_t*)0x7fff001fef3a = t278;
    *(uint8_t*)0x7fff001fef39 = t279;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t280;
    *(uint8_t*)0x7fff001fef46 = t281;
    *(uint8_t*)0x7fff001fef45 = t282;
    *(uint8_t*)0x7fff001fef44 = t283;
    *(uint8_t*)0x7fff001fef43 = t284;
    *(uint8_t*)0x7fff001fef42 = t285;
    *(uint8_t*)0x7fff001fef41 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef97 = t294;
    *(uint8_t*)0x7fff001fef96 = t295;
    *(uint8_t*)0x7fff001fef95 = t296;
    *(uint8_t*)0x7fff001fef94 = t297;
    *(uint8_t*)0x7fff001fef93 = t298;
    *(uint8_t*)0x7fff001fef92 = t299;
    *(uint8_t*)0x7fff001fef91 = t300;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t301;
    *(uint8_t*)0x7fff001fef9e = t302;
    *(uint8_t*)0x7fff001fef9d = t303;
    *(uint8_t*)0x7fff001fef9c = t304;
    *(uint8_t*)0x7fff001fef9b = t305;
    *(uint8_t*)0x7fff001fef9a = t306;
    *(uint8_t*)0x7fff001fef99 = t307;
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
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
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

    // 0x140454e68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402100ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402100bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14136ba34: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14136ba43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb9;
    *(uint8_t*)0x7fff001fed8e = 0x1d;
    *(uint8_t*)0x7fff001fed8d = 0xac;
    *(uint8_t*)0x7fff001fed8c = 0x1a;
    *(uint8_t*)0x7fff001fed8b = 0x74;
    *(uint8_t*)0x7fff001fed8a = 0xa1;
    *(uint8_t*)0x7fff001fed89 = 0xe7;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14136ba4f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t315;
    *(uint8_t*)0x7fff001fed86 = t316;
    *(uint8_t*)0x7fff001fed85 = t317;
    *(uint8_t*)0x7fff001fed84 = t318;
    *(uint8_t*)0x7fff001fed83 = t319;
    *(uint8_t*)0x7fff001fed82 = t320;
    *(uint8_t*)0x7fff001fed81 = t321;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x14136ba5b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t322;
    *(uint8_t*)0x7fff001fee0e = t323;
    *(uint8_t*)0x7fff001fee0d = t324;
    *(uint8_t*)0x7fff001fee0c = t325;
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x14136ba6c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x14136ba85: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xecbcf958ea08d9c9;

    // 0x14136ba88: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14136ba98: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xecbcf958ea08d9ca;

    // 0x14136bacd: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t329;
    *(uint8_t*)0x7fff001feda6 = t330;
    *(uint8_t*)0x7fff001feda5 = t331;
    *(uint8_t*)0x7fff001feda4 = t332;
    *(uint8_t*)0x7fff001feda3 = t333;
    *(uint8_t*)0x7fff001feda2 = t334;
    *(uint8_t*)0x7fff001feda1 = t335;
    *(uint64_t*)0x7fff001feda0 = v2920;

    // 0x14136bae0: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t336;
    *(uint8_t*)0x7fff001fed7e = t337;
    *(uint8_t*)0x7fff001fed7d = t338;
    *(uint8_t*)0x7fff001fed7c = t339;
    *(uint8_t*)0x7fff001fed7b = t340;
    *(uint8_t*)0x7fff001fed7a = t341;
    *(uint8_t*)0x7fff001fed79 = t342;
    *(uint64_t*)0x7fff001fed78 = v2937;

    // 0x14136baf7: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t343;
    *(uint8_t*)0x7fff001fed5e = t344;
    *(uint8_t*)0x7fff001fed5d = t345;
    *(uint8_t*)0x7fff001fed5c = t346;
    *(uint8_t*)0x7fff001fed5b = t347;
    *(uint8_t*)0x7fff001fed5a = t348;
    *(uint8_t*)0x7fff001fed59 = t349;
    *(uint64_t*)0x7fff001fed58 = v2952;

    // 0x14136bb06: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2965;

    // 0x14136bb15: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t350;
    *(uint8_t*)0x7fff001fed0e = t351;
    *(uint8_t*)0x7fff001fed0d = t352;
    *(uint8_t*)0x7fff001fed0c = t353;
    *(uint8_t*)0x7fff001fed0b = t354;
    *(uint8_t*)0x7fff001fed0a = t355;
    *(uint8_t*)0x7fff001fed09 = t356;
    *(uint64_t*)0x7fff001fed08 = v2978;

    // 0x14136bb24: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t357;
    *(uint8_t*)0x7fff001fed2e = t358;
    *(uint8_t*)0x7fff001fed2d = t359;
    *(uint8_t*)0x7fff001fed2c = t360;
    *(uint8_t*)0x7fff001fed2b = t361;
    *(uint8_t*)0x7fff001fed2a = t362;
    *(uint8_t*)0x7fff001fed29 = t363;
    *(uint64_t*)0x7fff001fed28 = v2991;

    // 0x14136bb33: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t364;
    *(uint8_t*)0x7fff001fed16 = t365;
    *(uint8_t*)0x7fff001fed15 = t366;
    *(uint8_t*)0x7fff001fed14 = t367;
    *(uint8_t*)0x7fff001fed13 = t368;
    *(uint8_t*)0x7fff001fed12 = t369;
    *(uint8_t*)0x7fff001fed11 = t370;
    *(uint64_t*)0x7fff001fed10 = v3004;

    // 0x14136bb42: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t371;
    *(uint8_t*)0x7fff001fed06 = t372;
    *(uint8_t*)0x7fff001fed05 = t373;
    *(uint8_t*)0x7fff001fed04 = t374;
    *(uint8_t*)0x7fff001fed03 = t375;
    *(uint8_t*)0x7fff001fed02 = t376;
    *(uint8_t*)0x7fff001fed01 = t377;
    *(uint64_t*)0x7fff001fed00 = v3017;

    // 0x14136bb49: mov qword ptr [rdx + rsi], r10
    *(uint8_t*)0x7fff001fecff = t350;
    *(uint8_t*)0x7fff001fecfe = t351;
    *(uint8_t*)0x7fff001fecfd = t352;
    *(uint8_t*)0x7fff001fecfc = t353;
    *(uint8_t*)0x7fff001fecfb = t354;
    *(uint8_t*)0x7fff001fecfa = t355;
    *(uint8_t*)0x7fff001fecf9 = t356;
    *(uint64_t*)0x7fff001fecf8 = v2978;

    // 0x14136bb6e: mov qword ptr [rdx + rsi], r15
    *(uint8_t*)0x7fff001fecff = t329;
    *(uint8_t*)0x7fff001fecfe = t330;
    *(uint8_t*)0x7fff001fecfd = t331;
    *(uint8_t*)0x7fff001fecfc = t332;
    *(uint8_t*)0x7fff001fecfb = t333;
    *(uint8_t*)0x7fff001fecfa = t334;
    *(uint8_t*)0x7fff001fecf9 = t335;
    *(uint64_t*)0x7fff001fecf8 = v2920;

    // 0x14136bb96: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fecf8 = v2831;

    // 0x14136bbbb: mov qword ptr [rcx + rsi], r13
    *(uint8_t*)0x7fff001fecff = t336;
    *(uint8_t*)0x7fff001fecfe = t337;
    *(uint8_t*)0x7fff001fecfd = t338;
    *(uint8_t*)0x7fff001fecfc = t339;
    *(uint8_t*)0x7fff001fecfb = t340;
    *(uint8_t*)0x7fff001fecfa = t341;
    *(uint8_t*)0x7fff001fecf9 = t342;
    *(uint64_t*)0x7fff001fecf8 = v2937;

    // 0x14136bbe0: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001fecff = t364;
    *(uint8_t*)0x7fff001fecfe = t365;
    *(uint8_t*)0x7fff001fecfd = t366;
    *(uint8_t*)0x7fff001fecfc = t367;
    *(uint8_t*)0x7fff001fecfb = t368;
    *(uint8_t*)0x7fff001fecfa = t369;
    *(uint8_t*)0x7fff001fecf9 = t370;
    *(uint64_t*)0x7fff001fecf8 = v3004;

    // 0x14136bbf4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x14136bc0c: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fecff = t357;
    *(uint8_t*)0x7fff001fecfe = t358;
    *(uint8_t*)0x7fff001fecfd = t359;
    *(uint8_t*)0x7fff001fecfc = t360;
    *(uint8_t*)0x7fff001fecfb = t361;
    *(uint8_t*)0x7fff001fecfa = t362;
    *(uint8_t*)0x7fff001fecf9 = t363;
    *(uint64_t*)0x7fff001fecf8 = v2991;

    // 0x14136bc52: mov qword ptr [rdx + rsi], rcx
    *(uint64_t*)0x7fff001fecf8 = v3277;

    // 0x14136bc69: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2950;

    // 0x14136bc93: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x6d;
    *(uint8_t*)0x7fff001fed26 = 0x3c;
    *(uint8_t*)0x7fff001fed25 = 0xb0;
    *(uint8_t*)0x7fff001fed24 = 0x7b;
    *(uint8_t*)0x7fff001fed23 = 0xb;
    *(uint8_t*)0x7fff001fed22 = 0xc6;
    *(uint8_t*)0x7fff001fed21 = 0xf6;
    *(uint64_t*)0x7fff001fed20 = v3387;

    // 0x14136bc9e: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001fecff = 0x6d;
    *(uint8_t*)0x7fff001fecfe = 0x3c;
    *(uint8_t*)0x7fff001fecfd = 0xb0;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0xb;
    *(uint8_t*)0x7fff001fecfa = 0xc6;
    *(uint8_t*)0x7fff001fecf9 = 0xf6;
    *(uint64_t*)0x7fff001fecf8 = v3387;

    // 0x14136bca2: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14136bcc0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18488b2e518f1b91;

    // 0x14136bcd3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18488b2e518f1b92;

    // 0x14136bcdc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3472;

    // 0x14136bd07: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xe1;
    *(uint8_t*)0x7fff001fed1e = 0xed;
    *(uint8_t*)0x7fff001fed1d = 0x5;
    *(uint8_t*)0x7fff001fed1c = 0xf3;
    *(uint8_t*)0x7fff001fed1b = 0x7c;
    *(uint8_t*)0x7fff001fed1a = 0xa2;
    *(uint8_t*)0x7fff001fed19 = 0xfc;
    *(uint64_t*)0x7fff001fed18 = v3521;

    // 0x14136bd31: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3587;

    // 0x14136bdd4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3760;

    // 0x14136bde5: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3647;

    // 0x14136be0e: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3736;

    // 0x14136be22: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3862;

    // 0x14136be3b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3886;

    // 0x14136be97: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4018;

    // 0x14136beb2: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x61;
    *(uint8_t*)0x7fff001fed9e = 0xfd;
    *(uint8_t*)0x7fff001fed9d = 0xbc;
    *(uint8_t*)0x7fff001fed9c = 0x38;
    *(uint8_t*)0x7fff001fed9b = 0xcf;
    *(uint8_t*)0x7fff001fed9a = 0x8d;
    *(uint8_t*)0x7fff001fed99 = 0x22;
    *(uint64_t*)0x7fff001fed98 = v2846;

    // 0x14136bef6: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4126;

    // 0x14136bf01: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4040;

    // 0x14136bf36: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4207;

    // 0x14136bf63: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4277;

    // 0x14136bfb8: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3585;

    // 0x14136bfc3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4385;

    // 0x14136c068: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4567;

    // 0x14136c089: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4603;

    // 0x14136c09d: cmp r11, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x14136c0b1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t379;
    *(uint8_t*)0x7fff001fed4e = t380;
    *(uint8_t*)0x7fff001fed4d = t381;
    *(uint8_t*)0x7fff001fed4c = t382;
    *(uint8_t*)0x7fff001fed4b = t383;
    *(uint8_t*)0x7fff001fed4a = t384;
    *(uint8_t*)0x7fff001fed49 = t385;
    *(uint64_t*)0x7fff001fed48 = v4416;

    // 0x14136c100: cmp rax, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x14136c10f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4754;

    // 0x14136c14c: mov qword ptr [rbx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4813;

    // 0x14136c166: cmp r9, rax
    *(bytes<0>*)<sym> = t387;

    // 0x14136c26c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5158;

    // 0x14136c279: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t388;
    *(uint8_t*)0x7fff001fedc6 = t389;
    *(uint8_t*)0x7fff001fedc5 = t390;
    *(uint8_t*)0x7fff001fedc4 = t391;
    *(uint8_t*)0x7fff001fedc3 = t392;
    *(uint8_t*)0x7fff001fedc2 = t393;
    *(uint8_t*)0x7fff001fedc1 = t394;
    *(uint64_t*)0x7fff001fedc0 = v5178;

    // 0x14136c284: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xfc;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0xf6;
    *(uint8_t*)0x7fff001feddc = 0xf7;
    *(uint8_t*)0x7fff001feddb = 0xe;
    *(uint8_t*)0x7fff001fedda = 0xd2;
    *(uint8_t*)0x7fff001fedd9 = 0xfc;
    *(uint64_t*)0x7fff001fedd8 = v5203;

    // 0x14136c299: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5089;

    // 0x14136c2d4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xaa;
    *(uint8_t*)0x7fff001fede6 = 0xf4;
    *(uint8_t*)0x7fff001fede5 = 0xc;
    *(uint8_t*)0x7fff001fede4 = 0xe9;
    *(uint8_t*)0x7fff001fede3 = 0x9;
    *(uint8_t*)0x7fff001fede2 = 0x9e;
    *(uint8_t*)0x7fff001fede1 = 0xaf;
    *(uint64_t*)0x7fff001fede0 = v5310;

    // 0x14136c314: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x43;
    *(uint8_t*)0x7fff001fedb6 = 0xd9;
    *(uint8_t*)0x7fff001fedb5 = 0xdf;
    *(uint8_t*)0x7fff001fedb4 = 0x9e;
    *(uint8_t*)0x7fff001fedb3 = 0xfc;
    *(uint8_t*)0x7fff001fedb2 = 0xe1;
    *(uint8_t*)0x7fff001fedb1 = 0x49;
    *(uint64_t*)0x7fff001fedb0 = v5392;

    // 0x14136c335: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5374;

    // 0x14136c448: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5747;

    // 0x14136c461: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5775;

    // 0x14136c49d: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t395;
    *(uint8_t*)0x7fff001fedce = t396;
    *(uint8_t*)0x7fff001fedcd = t397;
    *(uint8_t*)0x7fff001fedcc = t398;
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint64_t*)0x7fff001fedc8 = v5861;

    // 0x14136c4c1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t402;
    *(uint8_t*)0x7fff001fedd6 = t403;
    *(uint8_t*)0x7fff001fedd5 = t404;
    *(uint8_t*)0x7fff001fedd4 = t405;
    *(uint8_t*)0x7fff001fedd3 = t406;
    *(uint8_t*)0x7fff001fedd2 = t407;
    *(uint8_t*)0x7fff001fedd1 = t408;
    *(uint64_t*)0x7fff001fedd0 = v5910;

    // 0x14136c4df: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t409;
    *(uint8_t*)0x7fff001fee16 = t410;
    *(uint8_t*)0x7fff001fee15 = t411;
    *(uint8_t*)0x7fff001fee14 = t412;
    *(uint8_t*)0x7fff001fee13 = t413;
    *(uint8_t*)0x7fff001fee12 = t414;
    *(uint8_t*)0x7fff001fee11 = t415;
    *(uint64_t*)0x7fff001fee10 = v5959;

    // 0x14136c51b: mov eax, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x14136c51e: and eax, 0x3c2ad280
    *(bytes<0>*)<sym> = t417;

    // 0x14136c5a3: and eax, 0x5f590467
    *(bytes<0>*)<sym> = t418;

    // 0x14136c5af: cmp rdi, r13
    *(bytes<0>*)<sym> = t419;

    // 0x14136c5b2: adc ebx, 0
    *(bytes<0>*)<sym> = t420;

    // 0x14136c5b8: cmp rdi, r11
    *(bytes<0>*)<sym> = t421;

    // 0x14136c5bb: sbb ebx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x14136c5bd: add ebx, 0x6fac8233
    *(bytes<0>*)<sym> = t423;

    // 0x14136c63c: mov eax, edi
    *(bytes<0>*)<sym> = t424;

    // 0x14136c63e: and eax, 0xcb6ef192
    *(bytes<0>*)<sym> = t425;

    // 0x14136c675: and edi, 0x588898ce
    *(bytes<0>*)<sym> = t426;

    // 0x14136c684: cmp rdx, rsi
    *(bytes<0>*)<sym> = t427;

    // 0x14136c68b: or r12d, edi
    *(bytes<0>*)<sym> = t428;

    // 0x14136c68e: cmp r10d, 0x65b778c9
    *(bytes<0>*)<sym> = t429;

    // 0x14136c695: adc eax, 0
    *(bytes<0>*)<sym> = t430;

    // 0x14136c698: sub eax, r12d
    *(bytes<0>*)<sym> = t431;

    // 0x14136c69b: add eax, 0x6c444c67
    *(bytes<0>*)<sym> = t432;

    // 0x14136c6ec: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6632;

    // 0x14136c753: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v6735;

    // 0x14136c756: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v6332;

    // 0x14136c75a: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v6664;

    // 0x14136c77c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6800;

    // 0x14136c787: mov qword ptr [r15 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = 0xd1;
    *(uint8_t*)0x7fff001fee96 = 0x3f;
    *(uint8_t*)0x7fff001fee95 = 0x80;
    *(uint8_t*)0x7fff001fee94 = 0xf4;
    *(uint8_t*)0x7fff001fee93 = 0x41;
    *(uint8_t*)0x7fff001fee92 = 0x3b;
    *(uint8_t*)0x7fff001fee91 = 0x2b;
    *(uint64_t*)0x7fff001fee90 = v6822;

    // 0x14136c798: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x35;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0x48;
    *(uint8_t*)0x7fff001feda4 = 0xdd;
    *(uint8_t*)0x7fff001feda3 = 0xee;
    *(uint8_t*)0x7fff001feda2 = 0xe3;
    *(uint8_t*)0x7fff001feda1 = 0x28;
    *(uint64_t*)0x7fff001feda0 = v6843;

    // 0x14136c7ac: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x35;
    *(uint8_t*)0x7fff001fedae = 0xb3;
    *(uint8_t*)0x7fff001fedad = 0x63;
    *(uint8_t*)0x7fff001fedac = 0xa1;
    *(uint8_t*)0x7fff001fedab = 0xfc;
    *(uint8_t*)0x7fff001fedaa = 0x14;
    *(uint8_t*)0x7fff001feda9 = 0x2a;
    *(uint64_t*)0x7fff001feda8 = v6863;

    // 0x14136c7e2: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
    *(uint64_t*)0x7fff001feec8 = v6926;

    // 0x14136c89f: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v7138;

    // 0x14136c979: mov qword ptr [rdx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7347;

    // 0x14136c9b6: mov qword ptr [rdx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0x18;
    *(uint8_t*)0x7fff001fef46 = 0x2f;
    *(uint8_t*)0x7fff001fef45 = 0xaa;
    *(uint8_t*)0x7fff001fef44 = 0x72;
    *(uint8_t*)0x7fff001fef43 = 0x47;
    *(uint8_t*)0x7fff001fef42 = 0x29;
    *(uint8_t*)0x7fff001fef41 = 0x9;
    *(uint64_t*)0x7fff001fef40 = v7406;

    // 0x14136c9ce: mov qword ptr [rdx + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t468;
    *(uint8_t*)0x7fff001fef96 = t469;
    *(uint8_t*)0x7fff001fef95 = t470;
    *(uint8_t*)0x7fff001fef94 = t471;
    *(uint8_t*)0x7fff001fef93 = t472;
    *(uint8_t*)0x7fff001fef92 = t473;
    *(uint8_t*)0x7fff001fef91 = t474;
    *(uint64_t*)0x7fff001fef90 = v7453;

    // 0x14136ca07: mov qword ptr [rdx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0xff;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0xff;
    *(uint8_t*)0x7fff001fef9a = 0xff;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v7508;

    // 0x14136ca9f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
    *(uint64_t*)0x7fff001fefb0 = v7681;

    // 0x14136cad3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v7742;

    // 0x14136caf0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7771;

    // 0x1403ded18: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x1403ded1d;

    // 0x1403ded25: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x1403ded29;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0xd1;
    *(uint8_t*)0x7fff001feff6 = 0x3f;
    *(uint8_t*)0x7fff001feff5 = 0x80;
    *(uint8_t*)0x7fff001feff4 = 0xf4;
    *(uint8_t*)0x7fff001feff3 = 0x41;
    *(uint8_t*)0x7fff001feff2 = 0x3b;
    *(uint8_t*)0x7fff001feff1 = 0x2b;
    *(uint64_t*)0x7fff001feff0 = v7928;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t489;
    *(uint8_t*)0x7fff001fefee = t490;
    *(uint8_t*)0x7fff001fefed = t491;
    *(uint8_t*)0x7fff001fefec = t492;
    *(uint8_t*)0x7fff001fefeb = t493;
    *(uint8_t*)0x7fff001fefea = t494;
    *(uint8_t*)0x7fff001fefe9 = t495;
    *(uint64_t*)0x7fff001fefe8 = v7936;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0xff;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0xff;
    *(uint8_t*)0x7fff001fefe2 = 0xff;
    *(uint8_t*)0x7fff001fefe1 = 0xff;
    *(uint64_t*)0x7fff001fefe0 = v7968;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t496;
    *(uint8_t*)0x7fff001fefde = t497;
    *(uint8_t*)0x7fff001fefdd = t498;
    *(uint8_t*)0x7fff001fefdc = t499;
    *(uint8_t*)0x7fff001fefdb = t500;
    *(uint8_t*)0x7fff001fefda = t501;
    *(uint8_t*)0x7fff001fefd9 = t502;
    *(uint64_t*)0x7fff001fefd8 = v7966;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x7fbf0e2b5e03a344: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x7fbf0e2b5e03a346: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x7fbf0e2b5e03a348: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x7fbf0e2b5e03a34a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x7fbf0e2b5e03a34c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x7fbf0e2b5e03a34e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x7fbf0e2b5e03a350: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x7fbf0e2b5e03a352: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x7fbf0e2b5e03a354: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x7fbf0e2b5e03a356: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x7fbf0e2b5e03a358: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x7fbf0e2b5e03a35a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x7fbf0e2b5e03a35c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x7fbf0e2b5e03a35e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x7fbf0e2b5e03a360: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x7fbf0e2b5e03a362: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x7fbf0e2b5e03a364: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x7fbf0e2b5e03a366: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x7fbf0e2b5e03a368: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x7fbf0e2b5e03a36a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x7fbf0e2b5e03a36c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x7fbf0e2b5e03a36e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x7fbf0e2b5e03a370: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x7fbf0e2b5e03a372: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x7fbf0e2b5e03a374: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x7fbf0e2b5e03a376: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x7fbf0e2b5e03a378: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x7fbf0e2b5e03a37a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x7fbf0e2b5e03a37c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x7fbf0e2b5e03a37e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x7fbf0e2b5e03a380: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x7fbf0e2b5e03a382: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x7fbf0e2b5e03a384: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x7fbf0e2b5e03a386: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x7fbf0e2b5e03a388: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x7fbf0e2b5e03a38a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x7fbf0e2b5e03a38c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x7fbf0e2b5e03a38e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x7fbf0e2b5e03a390: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x7fbf0e2b5e03a392: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x7fbf0e2b5e03a394: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x7fbf0e2b5e03a396: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x7fbf0e2b5e03a398: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;
```
