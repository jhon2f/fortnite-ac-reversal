# Devirtualized pseudocode — chain driver_1403ecf29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ecf29` |
| seed | `0x24d4d40683602510` |
| insns_emulated | `3633` |
| expected_insns | `1034` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2599a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 6173 |
| stmts after lifting | 2274 |
| constant-only writes before fold | 1261 |
| constant-only writes after fold  | 1261 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 696 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2599c
```

## CSE common sub-expressions

```
    t1 = (v3373 - v3300)
    t2 = (v3409 + v3388)
    t3 = (v3424 + v3416)
    t4 = (v3467 - v3461)
    t5 = (v3483 + v3475)
    t6 = (v3304 - v3375)
    t7 = (v3517 - v3497)
    t8 = (v3605 + v3525)
    t9 = (v3461 + v3300)
   t10 = (v3683 + v3685)
   t11 = (v3497 + v3388)
   t12 = (v3954 - v3461)
   t13 = (v3994 - v3685)
   t14 = (v4010 + v4002)
   t15 = (v4435 ^ v4433)
   t16 = (v4439 * v4433)
   t17 = (v4450 >> 0x3c)
   t18 = (v4476 >> 0x26)
   t19 = zext<?>(v4487)
   t20 = (v4480 >> (zext<64>(extract<7:0>(v4452)) & 0x3f))
   t21 = (v4490 ^ v4446)
   t22 = (v4497 * v4433)
   t23 = (v4510 ^ v4508)
   t24 = (v4512 * v4508)
   t25 = (v4523 >> 0x3c)
   t26 = (v4532 >> 0x26)
   t27 = zext<?>(v4543)
   t28 = (v4536 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t29 = (v4546 ^ v4519)
   t30 = (v4553 * v4508)
   t31 = (v4504 ^ v4560)
   t32 = (v4571 + v4564)
   t33 = (v4594 ^ v4592)
   t34 = (v4598 * v4592)
   t35 = (v4609 >> 0x3c)
   t36 = (v4618 >> 0x26)
   t37 = zext<?>(v4629)
   t38 = (v4622 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t39 = (v4632 ^ v4605)
   t40 = (v4639 * v4592)
   t41 = (v4646 ^ v4560)
   t42 = (v4657 ^ v4650)
   t43 = (v4668 ^ v4666)
   t44 = (v4683 * v4666)
   t45 = (v4694 >> 0x3c)
   t46 = (v4703 >> 0x26)
   t47 = zext<?>(v4714)
   t48 = (v4707 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t49 = (v4717 ^ v4690)
   t50 = (v4724 * v4666)
   t51 = (v4731 ^ v4560)
   t52 = (v4742 ^ v4735)
   t53 = (v4744 | v4659)
   t54 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
   t55 = (v4891 ^ v4889)
   t56 = (v4893 * v4889)
   t57 = (v4904 >> 0x3c)
   t58 = (v4913 >> 0x26)
   t59 = zext<?>(v4924)
   t60 = (v4917 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
   t61 = (v4927 ^ v4900)
   t62 = (v4947 * v4889)
   t63 = (v4954 ^ v4560)
   t64 = concat(0x0, ((v4973 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4979)
   t66 = (v5220 * v4987)
   t67 = (v5248 - v5222)
   t68 = (v5258 + v5222)
   t69 = (v5449 - v5456)
   t70 = (v5472 + v5464)
   t71 = (v5578 - v5532)
   t72 = (v5551 - v5532)
   t73 = (v5607 - v5590)
   t74 = (v5669 + v5615)
   t75 = (v5590 + v5710)
   t76 = (v5716 + v5532)
   t77 = (v5697 - v5532)
   t78 = (v5726 - v5590)
   t79 = (v5734 - v5710)
   t80 = (v5761 - v5718)
   t81 = (v5787 + v5779)
   t82 = (v5718 + v4771)
   t83 = (v5813 + v5805)
   t84 = (v5868 + v5875)
   t85 = (v4784 - v5877)
   t86 = (v5885 + v5893)
   t87 = (v5903 * v5895)
   t88 = (v5877 + v5905)
   t89 = (v5893 - v5909)
   t90 = (v5905 + v5929)
   t91 = (v5895 - v5933)
   t92 = (v6014 + v5875)
   t93 = (v6016 + v6007)
   t94 = (v6040 & v5986)
   t95 = (v6042 + v5917)
   t96 = (v6032 - v5929)
   t97 = (v6049 - v5929)
   t98 = (v5929 + v5909)
   t99 = (v6057 - v6092)
  t100 = (v6065 - v6092)
  t101 = (v5967 - v6092)
  t102 = (v6073 + v6092)
  t103 = (v6106 - v6141)
  t104 = (v6114 - v6141)
  t105 = (v6122 + v6141)
  t106 = (v6200 + v6192)
  t107 = (v6258 - v6256)
  t108 = (v6270 * v6260)
  t109 = (v6256 + v6272)
  t110 = (v6284 - v6276)
  t111 = (v6248 + v6286)
  t112 = (v6272 + v6304)
  t113 = (v6260 - v6308)
  t114 = (v4812 - v6276)
  t115 = (v6341 - v6304)
  t116 = (v6024 >> 0x1b)
  t117 = (v6349 - v6326)
  t118 = (v6374 - v6276)
  t119 = (v6393 - v6304)
  t120 = (v6401 - v6326)
  t121 = (v6409 - v6389)
  t122 = (v6389 + v6326)
  t123 = (v6304 + v6276)
  t124 = (v6316 - v6425)
  t125 = (v6433 + v6425)
  t126 = (v6509 - v6491)
  t127 = (v6530 | v6268)
  t128 = (v6532 | v6096)
  t129 = (v6511 + v6546)
  t130 = (v6539 * v6548)
  t131 = zext<?>(v6560)
  t132 = zext<?>(v6568)
  t133 = zext<?>(v6594)
  t134 = (v6627 >> 0x18)
  t135 = zext<?>(v6636)
  t136 = zext<?>(v6639)
  t137 = concat(0x0, (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6681)
  t140 = zext<?>(v6692)
  t141 = zext<?>(v6701)
  t142 = (v6702 << 0x18)
  t143 = zext<?>(v6728)
  t144 = zext<?>(v6736)
  t145 = (v6762 >> 0x30)
  t146 = zext<?>(v6782)
  t147 = concat(0x0, (((~(v6806) & ~(v6810)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6823)
  t149 = zext<?>(v6832)
  t150 = zext<?>(v6843)
  t151 = concat(0x0, ((v6866 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6870)
  t153 = zext<?>(v6878)
  t154 = concat(0x0, (((~(v6895) & ~(v6899)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6903)
  t156 = zext<?>(v6912)
  t157 = zext<?>(v6921)
  t158 = zext<?>(v6932)
  t159 = concat(0x0, ((v6953 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6996)
  t161 = zext<?>(v7004)
  t162 = zext<?>(v7012)
  t163 = zext<?>(v7023)
  t164 = zext<?>(v7032)
  t165 = zext<?>(v7041)
  t166 = (v7052 & v6719)
  t167 = (v7050 << 0x30)
  t168 = (v7054 + v7061)
  t169 = (v6546 - v6550)
  t170 = (v7076 + v6511)
  t171 = (v7084 - v7094)
  t172 = (v6550 + v7094)
  t173 = (v7068 + v7096)
  t174 = (v7128 - v7122)
  t175 = (v7086 - v7122)
  t176 = (v7104 + v7122)
  t177 = (v7182 + v7174)
  t178 = (v7366 - v7368)
  t179 = (v7378 * v7380)
  t180 = (v7386 * v7380)
  t181 = (v7380 * v7370)
  t182 = (v7368 + v7392)
  t183 = (v7221 - v7396)
  t184 = (v7412 + v7404)
  t185 = (v7392 + v7424)
  t186 = (v7370 - v7428)
  t187 = -(v7396)
  t188 = (v7450 - v7424)
  t189 = (v7458 - v7446)
  t190 = (v7478 - v7396)
  t191 = (v7480 - v7424)
  t192 = (v7488 - v7446)
  t193 = (v7496 - v7474)
  t194 = (v7474 + v7446)
  t195 = (v7424 + v7396)
  t196 = (v7528 - v7512)
  t197 = (v7520 + v7512)
  t198 = (v7740 + v7388)
  t199 = (v7388 - v7750)
  t200 = (v7762 + v7754)
  t201 = (v7784 + v7776)
  t202 = (v7776 - v7794)
  t203 = (v7806 + v7798)
  t204 = (v7798 - v7816)
  t205 = (v7828 + v7820)
  t206 = (v7850 + v7842)
  t207 = (v7382 + v2792)
  t208 = (v7864 + v7750)
  t209 = (v7880 + v7794)
  t210 = (v7888 + v7816)
  t211 = (v7920 + v7912)
  t212 = (v7922 + v5847)
  t213 = (v8106 * v8104)
  t214 = (v8112 >> 0x20)
  t215 = (v8121 >> 0x3c)
  t216 = (v8114 >> (zext<64>(extract<7:0>(v8123)) & 0x3f))
  t217 = (v8130 ^ v8108)
  t218 = (v8139 * v8104)
  t219 = (v8146 ^ v8100)
  t220 = (v8102 << 0x30)
  t221 = (v8157 | v7996)
  t222 = (v8171 * v8150)
  t223 = -(v8173)
  t224 = (v8189 * v8150)
  t225 = (v8195 ^ v8100)
  t226 = (v8197 ^ v8191)
  t227 = (v8211 * v8150)
  t228 = (v8217 - v8213)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v3371)
  t314 = extract<55:48>(v3371)
  t315 = extract<47:40>(v3371)
  t316 = extract<39:32>(v3371)
  t317 = extract<31:24>(v3371)
  t318 = extract<23:16>(v3371)
  t319 = extract<15:8>(v3371)
  t320 = extract<63:56>(v3388)
  t321 = extract<55:48>(v3388)
  t322 = extract<47:40>(v3388)
  t323 = extract<39:32>(v3388)
  t324 = extract<31:24>(v3388)
  t325 = extract<23:16>(v3388)
  t326 = extract<15:8>(v3388)
  t327 = extract<63:56>(v3689)
  t328 = extract<55:48>(v3689)
  t329 = extract<47:40>(v3689)
  t330 = extract<39:32>(v3689)
  t331 = extract<31:24>(v3689)
  t332 = extract<23:16>(v3689)
  t333 = extract<15:8>(v3689)
  t334 = extract<31:0>(v4452)
  t335 = extract<31:0>(v4525)
  t336 = extract<63:56>(v4573)
  t337 = extract<55:48>(v4573)
  t338 = extract<47:40>(v4573)
  t339 = extract<39:32>(v4573)
  t340 = extract<31:24>(v4573)
  t341 = extract<23:16>(v4573)
  t342 = extract<15:8>(v4573)
  t343 = extract<31:0>(v4611)
  t344 = extract<63:56>(v4596)
  t345 = extract<55:48>(v4596)
  t346 = extract<47:40>(v4596)
  t347 = extract<39:32>(v4596)
  t348 = extract<31:24>(v4596)
  t349 = extract<23:16>(v4596)
  t350 = extract<15:8>(v4596)
  t351 = extract<31:0>(v4696)
  t352 = extract<63:56>(v4786)
  t353 = extract<55:48>(v4786)
  t354 = extract<47:40>(v4786)
  t355 = extract<39:32>(v4786)
  t356 = extract<31:24>(v4786)
  t357 = extract<23:16>(v4786)
  t358 = extract<15:8>(v4786)
  t359 = extract<63:56>(v4814)
  t360 = extract<55:48>(v4814)
  t361 = extract<47:40>(v4814)
  t362 = extract<39:32>(v4814)
  t363 = extract<31:24>(v4814)
  t364 = extract<23:16>(v4814)
  t365 = extract<15:8>(v4814)
  t366 = extract<63:56>(v4827)
  t367 = extract<55:48>(v4827)
  t368 = extract<47:40>(v4827)
  t369 = extract<39:32>(v4827)
  t370 = extract<31:24>(v4827)
  t371 = extract<23:16>(v4827)
  t372 = extract<15:8>(v4827)
  t373 = extract<63:56>(v4840)
  t374 = extract<55:48>(v4840)
  t375 = extract<47:40>(v4840)
  t376 = extract<39:32>(v4840)
  t377 = extract<31:24>(v4840)
  t378 = extract<23:16>(v4840)
  t379 = extract<15:8>(v4840)
  t380 = extract<63:56>(v4853)
  t381 = extract<55:48>(v4853)
  t382 = extract<47:40>(v4853)
  t383 = extract<39:32>(v4853)
  t384 = extract<31:24>(v4853)
  t385 = extract<23:16>(v4853)
  t386 = extract<15:8>(v4853)
  t387 = extract<31:0>(v4906)
  t388 = (v4958 - v4965)
  t389 = (extract<31:0>(v4977) & extract<31:0>(v4887))
  t390 = extract<63:56>(v4980)
  t391 = extract<55:48>(v4980)
  t392 = extract<47:40>(v4980)
  t393 = extract<39:32>(v4980)
  t394 = extract<31:24>(v4979)
  t395 = extract<23:16>(v4979)
  t396 = extract<15:8>(v4979)
  t397 = extract<63:56>(v5847)
  t398 = extract<55:48>(v5847)
  t399 = extract<47:40>(v5847)
  t400 = extract<39:32>(v5847)
  t401 = extract<31:24>(v5847)
  t402 = extract<23:16>(v5847)
  t403 = extract<15:8>(v5847)
  t404 = extract<63:56>(v6216)
  t405 = extract<55:48>(v6216)
  t406 = extract<47:40>(v6216)
  t407 = extract<39:32>(v6216)
  t408 = extract<31:24>(v6216)
  t409 = extract<23:16>(v6216)
  t410 = extract<15:8>(v6216)
  t411 = extract<63:56>(v6511)
  t412 = extract<55:48>(v6511)
  t413 = extract<47:40>(v6511)
  t414 = extract<39:32>(v6511)
  t415 = extract<31:24>(v6511)
  t416 = extract<23:16>(v6511)
  t417 = extract<15:8>(v6511)
  t418 = extract<31:0>(v6558)
  t419 = (v6568 & 0xffffff)
  t420 = extract<31:0>(v6629)
  t421 = -(v6594)
  t422 = (v6636 + extract<31:0>(v6662))
  t423 = (v6681 - v6639)
  t424 = (v6692 - extract<31:0>(v6679))
  t425 = (v6681 & 0xffffff)
  t426 = (v6701 & 0xffffff)
  t427 = extract<63:56>(v6764)
  t428 = extract<55:48>(v6764)
  t429 = extract<47:40>(v6764)
  t430 = extract<39:32>(v6764)
  t431 = extract<31:24>(v6764)
  t432 = extract<23:16>(v6764)
  t433 = extract<15:8>(v6764)
  t434 = extract<31:0>(v6764)
  t435 = -(v6728)
  t436 = (extract<31:0>(v6629) - 0xb7bd1c64)
  t437 = (v6823 + extract<31:0>(v6662))
  t438 = (v6832 & 0xffffff)
  t439 = (v6843 - 0x42e39c)
  t440 = (extract<31:0>(v6868) & extract<31:0>(v6662))
  t441 = (v6870 | extract<31:0>(v6812))
  t442 = (v6736 - v6728)
  t443 = (0xb7bd1c64 + v6639)
  t444 = (v6903 + extract<31:0>(v6679))
  t445 = -(v6912)
  t446 = (v6921 & 0xffffff)
  t447 = (v6932 - 0x42e39c)
  t448 = extract<63:56>(v6957)
  t449 = extract<55:48>(v6957)
  t450 = extract<47:40>(v6957)
  t451 = extract<39:32>(v6957)
  t452 = extract<31:24>(v6957)
  t453 = extract<23:16>(v6957)
  t454 = extract<15:8>(v6957)
  t455 = extract<63:56>(v6970)
  t456 = extract<55:48>(v6970)
  t457 = extract<47:40>(v6970)
  t458 = extract<39:32>(v6970)
  t459 = extract<31:24>(v6970)
  t460 = extract<23:16>(v6970)
  t461 = extract<15:8>(v6970)
  t462 = extract<63:56>(v6481)
  t463 = extract<55:48>(v6481)
  t464 = extract<47:40>(v6481)
  t465 = extract<39:32>(v6481)
  t466 = extract<31:24>(v6481)
  t467 = extract<23:16>(v6481)
  t468 = extract<15:8>(v6481)
  t469 = (extract<31:0>(v6994) & extract<31:0>(v6679))
  t470 = (v6996 | extract<31:0>(v6901))
  t471 = (v7004 + v6782)
  t472 = (v7023 + v6878)
  t473 = (v7032 - v7012)
  t474 = extract<63:56>(v7198)
  t475 = extract<55:48>(v7198)
  t476 = extract<47:40>(v7198)
  t477 = extract<39:32>(v7198)
  t478 = extract<31:24>(v7198)
  t479 = extract<23:16>(v7198)
  t480 = extract<15:8>(v7198)
  t481 = extract<63:56>(v7570)
  t482 = extract<55:48>(v7570)
  t483 = extract<47:40>(v7570)
  t484 = extract<39:32>(v7570)
  t485 = extract<31:24>(v7570)
  t486 = extract<23:16>(v7570)
  t487 = extract<15:8>(v7570)
  t488 = extract<63:56>(v7978)
  t489 = extract<55:48>(v7978)
  t490 = extract<47:40>(v7978)
  t491 = extract<39:32>(v7978)
  t492 = extract<31:24>(v7978)
  t493 = extract<23:16>(v7978)
  t494 = extract<15:8>(v7978)
  t495 = extract<63:56>(v7986)
  t496 = extract<55:48>(v7986)
  t497 = extract<47:40>(v7986)
  t498 = extract<31:24>(v7986)
  t499 = extract<23:16>(v7986)
  t500 = extract<15:8>(v7986)
  t501 = extract<63:56>(v8018)
  t502 = extract<55:48>(v8018)
  t503 = extract<47:40>(v8018)
  t504 = extract<31:24>(v8018)
  t505 = extract<23:16>(v8018)
  t506 = extract<15:8>(v8018)
  t507 = extract<63:56>(v8016)
  t508 = extract<55:48>(v8016)
  t509 = extract<47:40>(v8016)
  t510 = extract<39:32>(v8016)
  t511 = extract<31:24>(v8016)
  t512 = extract<23:16>(v8016)
  t513 = extract<15:8>(v8016)
  t514 = extract<7:0>(v8164)
  t515 = (0x2 * extract<7:0>(v8164))
  t516 = (0x3 * extract<7:0>(v8164))
  t517 = (0x4 * extract<7:0>(v8164))
  t518 = (0x5 * extract<7:0>(v8164))
  t519 = (0x6 * extract<7:0>(v8164))
  t520 = (0x7 * extract<7:0>(v8164))
  t521 = (0x8 * extract<7:0>(v8164))
  t522 = (0x9 * extract<7:0>(v8164))
  t523 = (0xa * extract<7:0>(v8164))
  t524 = (0xb * extract<7:0>(v8164))
  t525 = (0xc * extract<7:0>(v8164))
  t526 = (0xd * extract<7:0>(v8164))
  t527 = (0xe * extract<7:0>(v8164))
  t528 = (0xf * extract<7:0>(v8164))
  t529 = (0x10 * extract<7:0>(v8164))
  t530 = (0x11 * extract<7:0>(v8164))
  t531 = (0x12 * extract<7:0>(v8164))
  t532 = (0x13 * extract<7:0>(v8164))
  t533 = (0x14 * extract<7:0>(v8164))
  t534 = (0x15 * extract<7:0>(v8164))
  t535 = (0x16 * extract<7:0>(v8164))
  t536 = (0x17 * extract<7:0>(v8164))
  t537 = (0x18 * extract<7:0>(v8164))
  t538 = (0x19 * extract<7:0>(v8164))
  t539 = (0x1a * extract<7:0>(v8164))
  t540 = (0x1b * extract<7:0>(v8164))
  t541 = (0x1c * extract<7:0>(v8164))
  t542 = (0x1d * extract<7:0>(v8164))
  t543 = (0x1e * extract<7:0>(v8164))
  t544 = (0x1f * extract<7:0>(v8164))
  t545 = (0x20 * extract<7:0>(v8164))
  t546 = (0x21 * extract<7:0>(v8164))
  t547 = (0x22 * extract<7:0>(v8164))
  t548 = (0x23 * extract<7:0>(v8164))
  t549 = (0x24 * extract<7:0>(v8164))
  t550 = (0x25 * extract<7:0>(v8164))
  t551 = (0x26 * extract<7:0>(v8164))
  t552 = (0x27 * extract<7:0>(v8164))
  t553 = (0x28 * extract<7:0>(v8164))
  t554 = (0x29 * extract<7:0>(v8164))
  t555 = (0x2a * extract<7:0>(v8164))
  t556 = (0x2b * extract<7:0>(v8164))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421ac426: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140764b75: mov rbp, rsp
    rbp = v2770;

    // 0x140764b7f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140764b8e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140764b9d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140764bcc: mov r8, rsi
    r8 = v2849;

    // 0x140764bdd: mov r9, r15
    r9 = v2859;

    // 0x140764be0: xor r9, rdi
    r9 = v2861;

    // 0x140764be7: mov rdx, r9
    rdx = v2872;

    // 0x140764bf7: mov rsi, r9
    rsi = v2872;

    // 0x140764c11: mov r11, r15
    r11 = v2859;

    // 0x140764c14: xor r11, r9
    r11 = v2929;

    // 0x140764c1b: mov rdx, r11
    rdx = v2940;

    // 0x140764c22: mov r14, r11
    r14 = v2940;

    // 0x140764c47: mov r9, r15
    r9 = v2859;

    // 0x140764c4a: xor r9, rdi
    r9 = v2995;

    // 0x140764c51: mov rdx, r9
    rdx = v3006;

    // 0x140764c58: mov r11, r9
    r11 = v3006;

    // 0x140764c98: or rdx, rcx
    rdx = v3045;

    // 0x140764ca9: mov r9, r15
    r9 = v2859;

    // 0x140764cac: xor r9, rdi
    r9 = v3106;

    // 0x140764cb3: mov rdx, r9
    rdx = v3117;

    // 0x140764cba: mov r11, r9
    r11 = v3117;

    // 0x140764ce8: imul r8, rcx
    r8 = v2857;

    // 0x140764cf0: mov rdi, rcx
    rdi = v3182;

    // 0x140764d43: mov rdx, r10
    rdx = v3300;

    // 0x140764d70: mov r8, rdx
    r8 = v3356;

    // 0x140764d77: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140764d7f: mov rdx, rcx
    rdx = v3371;

    // 0x140764d82: mov rsi, rcx
    rsi = v3371;

    // 0x140764d89: sub rdx, r10
    rdx = t1;

    // 0x140764d9d: add rcx, rdx
    rcx = t2;

    // 0x140764daa: add rbx, rcx
    rbx = t3;

    // 0x140764dca: imul rbx, r8
    rbx = v3426;

    // 0x140764dce: mov rcx, r9
    rcx = v3304;

    // 0x140764dd4: sub rcx, rbx
    rcx = t4;

    // 0x140764dd7: imul rdx, rdi
    rdx = v3453;

    // 0x140764ddb: add rdx, rcx
    rdx = t5;

    // 0x140764deb: mov rax, r13
    rax = v2818;

    // 0x140764df2: sub r9, rsi
    r9 = t6;

    // 0x140764df5: sub r9, r14
    r9 = t7;

    // 0x140764e02: mov r13, r15
    r13 = v2859;

    // 0x140764e05: xor r13, r11
    r13 = v3533;

    // 0x140764e0c: mov rsi, r13
    rsi = v3544;

    // 0x140764e1b: mov rdi, r13
    rdi = v3544;

    // 0x140764e39: add r12, r9
    r12 = t8;

    // 0x140764e4d: mov r13, r15
    r13 = v2859;

    // 0x140764e50: mov r11, r15
    r11 = v2859;

    // 0x140764e53: xor r11, r9
    r11 = v3626;

    // 0x140764e5a: mov rsi, r11
    rsi = v3639;

    // 0x140764e61: mov r15, r11
    r15 = v3639;

    // 0x140764e75: lea rcx, [rbx + r10]
    rcx = t9;

    // 0x140764e79: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3487;

    // 0x140764e7e: add rcx, rdx
    rcx = t10;

    // 0x140764ead: mov r9, r13
    r9 = v3628;

    // 0x140764eb0: mov rdi, r13
    rdi = v3628;

    // 0x140764eb7: xor r9, r8
    r9 = v3741;

    // 0x140764ebe: mov rsi, r9
    rsi = v3765;

    // 0x140764ec5: mov r11, r9
    r11 = v3765;

    // 0x140764f09: xor rdi, r8
    rdi = v3859;

    // 0x140764f10: mov rsi, rdi
    rsi = v3868;

    // 0x140764f17: mov r11, rdi
    r11 = v3868;

    // 0x140764f4d: add r14, qword ptr [rbp - 0x18]
    r14 = t11;

    // 0x140764f51: sub r14, rbx
    r14 = t12;

    // 0x140764f5a: mov r10, rax
    r10 = v3970;

    // 0x140764f61: add r14, r12
    r14 = v3962;

    // 0x140764f64: sub r14, rdx
    r14 = t13;

    // 0x140764f71: add rdx, r14
    rdx = t14;

    // 0x140764f7e: mov r11, qword ptr [rbp - 0x48]
    r11 = v2818;

    // 0x140764faf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2673;

    // 0x140764fb6: mov rcx, qword ptr [rbx + 0xa8]
    rcx = v2315;

    // 0x140764fbd: mov r9, rcx
    r9 = v4069;

    // 0x140764fda: mov r14, qword ptr [rbp - 0x30]
    r14 = v3356;

    // 0x140764fde: imul rax, r14
    rax = v4050;

    // 0x140764fe5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3189;

    // 0x140764ff3: mov r9, r8
    r9 = v4136;

    // 0x140765006: imul rdi, qword ptr [rbp - 0x58]
    rdi = v4093;

    // 0x140765032: add rdi, r9
    rdi = v4207;

    // 0x140765035: mov r10, qword ptr [rbp - 0x10]
    r10 = v3264;

    // 0x140765039: imul rsi, r10
    rsi = v4168;

    // 0x140765053: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3234;

    // 0x14076505e: add rax, r8
    rax = v4255;

    // 0x14076508b: imul rcx, r14
    rcx = v4305;

    // 0x1407650af: imul rdi, r10
    rdi = v4344;

    // 0x1407650c0: mov r10, r11
    r10 = v4022;

    // 0x1407650f1: add r12, r8
    r12 = v4411;

    // 0x1407650f4: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x140765105: mov r8, rcx
    r8 = v4431;

    // 0x140765108: mov r11, rcx
    r11 = v4431;

    // 0x14076510b: xor r8, rdi
    r8 = t15;

    // 0x14076510e: imul r8, rdi
    r8 = t16;

    // 0x140765112: mov rsi, r8
    rsi = v4446;

    // 0x140765115: shr rsi, 0x3c
    rsi = t17;

    // 0x140765122: mov r9, r8
    r9 = v4446;

    // 0x140765127: shr r9, cl
    r9 = t18;

    // 0x14076512a: mov ecx, esi
    rcx = t19;

    // 0x14076512c: shr r9, cl
    r9 = t20;

    // 0x14076512f: xor r9, r8
    r9 = t21;

    // 0x140765132: imul r9, rdi
    r9 = t22;

    // 0x140765140: mov r10, r11
    r10 = v4437;

    // 0x140765143: xor r10, r8
    r10 = t23;

    // 0x140765146: imul r10, r8
    r10 = t24;

    // 0x14076514a: mov rsi, r10
    rsi = v4519;

    // 0x14076514d: shr rsi, 0x3c
    rsi = t25;

    // 0x140765151: mov rdi, r10
    rdi = v4519;

    // 0x140765156: shr rdi, cl
    rdi = t26;

    // 0x140765159: mov ecx, esi
    rcx = t27;

    // 0x14076515b: shr rdi, cl
    rdi = t28;

    // 0x14076515e: xor rdi, r10
    rdi = t29;

    // 0x140765161: imul rdi, r8
    rdi = t30;

    // 0x140765165: xor r9, rdi
    r9 = t31;

    // 0x140765172: add rcx, r9
    rcx = t32;

    // 0x140765183: mov r10, r11
    r10 = v4437;

    // 0x140765186: mov r14, r11
    r14 = v4437;

    // 0x140765189: xor r10, r9
    r10 = t33;

    // 0x14076518c: imul r10, r9
    r10 = t34;

    // 0x140765190: mov rsi, r10
    rsi = v4605;

    // 0x140765193: shr rsi, 0x3c
    rsi = t35;

    // 0x140765197: mov r11, r10
    r11 = v4605;

    // 0x14076519c: shr r11, cl
    r11 = t36;

    // 0x14076519f: mov ecx, esi
    rcx = t37;

    // 0x1407651a1: shr r11, cl
    r11 = t38;

    // 0x1407651a4: xor r11, r10
    r11 = t39;

    // 0x1407651a7: imul r11, r9
    r11 = t40;

    // 0x1407651ab: xor r11, rdi
    r11 = t41;

    // 0x1407651b8: xor r10, r11
    r10 = t42;

    // 0x1407651c5: mov r11, r14
    r11 = v4596;

    // 0x1407651c8: mov r13, r14
    r13 = v4596;

    // 0x1407651d2: xor r11, r9
    r11 = t43;

    // 0x1407651d5: imul r11, r9
    r11 = t44;

    // 0x1407651d9: mov rsi, r11
    rsi = v4690;

    // 0x1407651dc: shr rsi, 0x3c
    rsi = t45;

    // 0x1407651e0: mov r14, r11
    r14 = v4690;

    // 0x1407651e5: shr r14, cl
    r14 = t46;

    // 0x1407651e8: mov ecx, esi
    rcx = t47;

    // 0x1407651ea: shr r14, cl
    r14 = t48;

    // 0x1407651ed: xor r14, r11
    r14 = t49;

    // 0x1407651f0: imul r14, r9
    r14 = t50;

    // 0x1407651f4: xor r14, rdi
    r14 = t51;

    // 0x140765201: xor rcx, r14
    rcx = t52;

    // 0x14076520b: or rcx, r10
    rcx = t53;

    // 0x14076520e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x140765215: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14076521f: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x140765223: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x140765239: mov r15, qword ptr [rcx + 0x50]
    r15 = v2054;

    // 0x14076523d: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x14076524b: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x140765256: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x140765261: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x14076526f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3324;

    // 0x140765273: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4117;

    // 0x14076527f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3689;

    // 0x140765287: sete r9b
    r9 = t54;

    // 0x140765295: mov r11, r13
    r11 = v4670;

    // 0x140765298: xor r11, rdx
    r11 = t55;

    // 0x14076529b: imul r11, rdx
    r11 = t56;

    // 0x14076529f: mov rsi, r11
    rsi = v4900;

    // 0x1407652a2: shr rsi, 0x3c
    rsi = t57;

    // 0x1407652a6: mov r13, r11
    r13 = v4900;

    // 0x1407652ab: shr r13, cl
    r13 = t58;

    // 0x1407652ae: mov ecx, esi
    rcx = t59;

    // 0x1407652b0: shr r13, cl
    r13 = t60;

    // 0x1407652c1: xor r13, r11
    r13 = t61;

    // 0x1407652c4: imul r13, rdx
    r13 = t62;

    // 0x1407652c8: xor r13, rdi
    r13 = t63;

    // 0x1407652dd: sete al
    rax = t64;

    // 0x1407652e0: and eax, r9d
    rax = t65;

    // 0x1407652e3: mov r12, rax
    r12 = v4980;

    // 0x1407652f4: mov r11, r8
    r11 = v4885;

    // 0x1407652f7: mov rdi, r8
    rdi = v4885;

    // 0x1407652fa: xor rdi, rax
    rdi = v5000;

    // 0x140765301: mov rsi, rdi
    rsi = v5013;

    // 0x140765308: mov r8, qword ptr [rbp - 0x48]
    r8 = v2818;

    // 0x140765315: mov rdx, rdi
    rdx = v5013;

    // 0x140765333: mov r9, r11
    r9 = v5002;

    // 0x140765336: xor r9, rdi
    r9 = v5076;

    // 0x14076533d: mov rsi, r9
    rsi = v5087;

    // 0x140765344: mov rax, r9
    rax = v5087;

    // 0x140765372: mov rdi, r11
    rdi = v5002;

    // 0x140765375: mov r13, r11
    r13 = v5002;

    // 0x140765378: xor rdi, rdx
    rdi = v5147;

    // 0x14076537f: mov rsi, rdi
    rsi = v5160;

    // 0x140765386: mov r11, rdi
    r11 = v5160;

    // 0x140765393: xor r11, rdi
    r11 = v5160;

    // 0x1407653aa: mov r10, qword ptr [rbp - 0x60]
    r10 = v4573;

    // 0x1407653ae: imul r10, r12
    r10 = t66;

    // 0x1407653b5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3356;

    // 0x1407653ca: sub rdi, r10
    rdi = t67;

    // 0x1407653cd: imul rdi, rdx
    rdi = v5250;

    // 0x1407653e1: mov r11, r13
    r11 = v5151;

    // 0x1407653eb: xor r11, r9
    r11 = v5271;

    // 0x1407653f2: mov rsi, r11
    rsi = v5293;

    // 0x1407653f9: mov r12, r11
    r12 = v5293;

    // 0x140765406: xor r12, r11
    r12 = v5293;

    // 0x14076540d: mov rsi, r8
    rsi = v5228;

    // 0x140765428: mov r8, rdx
    r8 = v5370;

    // 0x140765439: mov r11, r13
    r11 = v5151;

    // 0x14076543c: xor r11, r9
    r11 = v5376;

    // 0x140765443: mov rsi, r11
    rsi = v5387;

    // 0x14076544a: mov r13, r11
    r13 = v5387;

    // 0x14076545e: xor r13, r11
    r13 = v5387;

    // 0x140765468: add rdi, r10
    rdi = t68;

    // 0x14076546b: sub r13, rdi
    r13 = t69;

    // 0x140765478: add r12, r13
    r12 = t70;

    // 0x140765489: mov r9, qword ptr [rbp - 0x70]
    r9 = v3628;

    // 0x14076548d: mov r8, r9
    r8 = v5488;

    // 0x140765490: xor r8, rax
    r8 = v5486;

    // 0x140765497: mov rsi, r8
    rsi = v5499;

    // 0x14076549e: mov rdx, r8
    rdx = v5499;

    // 0x1407654af: add r12, rdi
    r12 = v5456;

    // 0x1407654c0: mov r8, qword ptr [rbp - 0x58]
    r8 = v3182;

    // 0x1407654c4: mov rax, qword ptr [rbp - 0x10]
    rax = v3264;

    // 0x1407654cb: mov r10, qword ptr [rbp - 0x48]
    r10 = v2818;

    // 0x1407654dc: sub rsi, r12
    rsi = t71;

    // 0x1407654e2: imul rsi, rax
    rsi = v5580;

    // 0x1407654e6: mov rbx, rax
    rbx = v5588;

    // 0x1407654f0: sub rdx, r12
    rdx = t72;

    // 0x1407654f3: sub rdx, rsi
    rdx = t73;

    // 0x140765500: mov rcx, r9
    rcx = v5488;

    // 0x140765503: xor rcx, rdi
    rcx = v5623;

    // 0x14076550a: mov rax, rcx
    rax = v5634;

    // 0x140765511: mov r13, rcx
    r13 = v5634;

    // 0x140765514: mov r9, rcx
    r9 = v5634;

    // 0x14076552c: add rax, rdx
    rax = t74;

    // 0x14076553a: mov rdx, r13
    rdx = v5690;

    // 0x140765544: imul rax, r8
    rax = v5671;

    // 0x140765548: mov r13, r8
    r13 = v5562;

    // 0x14076554b: lea rcx, [rsi + rax]
    rcx = t75;

    // 0x14076554f: add rcx, r12
    rcx = t76;

    // 0x140765552: sub rdx, r12
    rdx = t77;

    // 0x140765555: sub rdx, rsi
    rdx = t78;

    // 0x140765558: sub rdx, rax
    rdx = t79;

    // 0x14076555e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3234;

    // 0x140765572: sub rsi, rcx
    rsi = t80;

    // 0x14076557c: mov r12, rax
    r12 = v5771;

    // 0x14076557f: sub rdx, rsi
    rdx = v5742;

    // 0x14076558c: add rax, rdx
    rax = t81;

    // 0x14076558f: add rcx, qword ptr [rbp - 0xc8]
    rcx = t82;

    // 0x140765596: add rcx, rsi
    rcx = v5797;

    // 0x1407655a3: add rdx, rcx
    rdx = t83;

    // 0x1407655a6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3970;

    // 0x1407655b4: add rdx, rax
    rdx = v5815;

    // 0x1407655c8: mov r11, qword ptr [rbp - 0x50]
    r11 = v3371;

    // 0x1407655cc: add rsi, r11
    rsi = t84;

    // 0x1407655cf: sub r14, rsi
    r14 = t85;

    // 0x1407655dc: add r14, rdi
    r14 = t86;

    // 0x1407655df: mov rax, qword ptr [rbp - 0x38]
    rax = v4980;

    // 0x1407655e3: imul rax, r14
    rax = t87;

    // 0x1407655e7: add rsi, rax
    rsi = t88;

    // 0x1407655ea: sub rdi, rsi
    rdi = t89;

    // 0x1407655ed: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5151;

    // 0x1407655f4: lea rdx, [rdi + rcx]
    rdx = v5917;

    // 0x1407655f8: imul rdx, qword ptr [rbp - 0x40]
    rdx = v5927;

    // 0x1407655fd: add rax, rdx
    rax = t90;

    // 0x140765609: mov r8, qword ptr [rbp - 0x20]
    r8 = v4870;

    // 0x140765610: sub r14, rax
    r14 = t91;

    // 0x140765648: add rax, r11
    rax = t92;

    // 0x14076564b: add rax, rcx
    rax = t93;

    // 0x14076564e: add r8, rdi
    r8 = v5917;

    // 0x140765651: mov rcx, rax
    rcx = v6024;

    // 0x140765654: and rcx, r9
    rcx = t94;

    // 0x140765657: add rcx, rdi
    rcx = t95;

    // 0x14076565a: sub r8, rdx
    r8 = t96;

    // 0x14076565d: sub rcx, rdx
    rcx = t97;

    // 0x140765660: add rdx, rsi
    rdx = t98;

    // 0x140765663: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5420;

    // 0x140765667: or rdi, rbx
    rdi = v5594;

    // 0x14076566a: mov rsi, r14
    rsi = v5967;

    // 0x14076566d: imul rsi, rdi
    rsi = v6090;

    // 0x140765671: mov rbx, rdi
    rbx = v6083;

    // 0x140765674: sub r8, rsi
    r8 = t99;

    // 0x140765677: sub rcx, rsi
    rcx = t100;

    // 0x14076567a: sub r14, rsi
    r14 = t101;

    // 0x14076567d: add rdx, rsi
    rdx = t102;

    // 0x140765684: imul r8, r13
    r8 = v6098;

    // 0x140765688: sub rcx, r8
    rcx = t103;

    // 0x14076568b: sub r14, r8
    r14 = t104;

    // 0x14076568e: add rdx, r8
    rdx = t105;

    // 0x140765699: sub r14, rcx
    r14 = v6153;

    // 0x14076569c: add rdx, rcx
    rdx = v6161;

    // 0x1407656a9: add rcx, rdx
    rcx = t106;

    // 0x1407656ac: mov r11, qword ptr [rbp - 0x18]
    r11 = v5825;

    // 0x1407656b4: add rcx, r14
    rcx = v6202;

    // 0x1407656c5: mov r9, r10
    r9 = v5569;

    // 0x1407656d8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4840;

    // 0x1407656dc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4786;

    // 0x1407656e3: sub r14, rdi
    r14 = t107;

    // 0x1407656e6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4980;

    // 0x1407656ea: mov rcx, rsi
    rcx = v6268;

    // 0x1407656ed: imul rcx, r14
    rcx = t108;

    // 0x1407656f1: add rdi, rcx
    rdi = t109;

    // 0x1407656f4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3371;

    // 0x1407656f8: sub rdx, rdi
    rdx = t110;

    // 0x1407656fb: add r10, rdx
    r10 = t111;

    // 0x1407656fe: mov r8, qword ptr [rbp - 0x40]
    r8 = v5230;

    // 0x140765702: imul r10, r8
    r10 = v6294;

    // 0x140765706: add rcx, r10
    rcx = t112;

    // 0x140765709: sub r14, rcx
    r14 = t113;

    // 0x14076570c: mov rdx, r14
    rdx = v6316;

    // 0x14076570f: imul rdx, rbx
    rdx = v6324;

    // 0x140765717: sub r15, rdi
    r15 = t114;

    // 0x14076571a: sub r15, r10
    r15 = t115;

    // 0x140765726: shr rax, cl
    rax = t116;

    // 0x140765729: sub r15, rdx
    r15 = t117;

    // 0x14076572c: imul r15, r13
    r15 = v6381;

    // 0x140765730: sub rax, rdi
    rax = t118;

    // 0x140765733: sub rax, r10
    rax = t119;

    // 0x140765736: sub rax, rdx
    rax = t120;

    // 0x140765739: sub rax, r15
    rax = t121;

    // 0x14076573c: add r15, rdx
    r15 = t122;

    // 0x14076573f: add r10, rdi
    r10 = t123;

    // 0x140765742: sub r14, r15
    r14 = t124;

    // 0x140765745: add r10, r15
    r10 = t125;

    // 0x14076574c: sub r14, rax
    r14 = v6441;

    // 0x14076574f: add r10, rax
    r10 = v6449;

    // 0x140765756: add r10, r14
    r10 = v6469;

    // 0x14076576a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4814;

    // 0x140765771: sub rcx, rax
    rcx = t126;

    // 0x14076577b: mov rdi, r8
    rdi = v6302;

    // 0x14076577e: or rdi, rsi
    rdi = t127;

    // 0x140765781: or rdi, rbx
    rdi = t128;

    // 0x14076578e: lea rax, [rcx + r14]
    rax = t129;

    // 0x140765792: imul rdi, rax
    rdi = t130;

    // 0x140765796: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4870;

    // 0x14076579c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4827;

    // 0x1407657a0: or eax, ecx
    rax = t131;

    // 0x1407657a2: lea r9d, [rdx + rcx]
    r9 = t132;

    // 0x1407657a6: mov rsi, rcx
    rsi = v6558;

    // 0x1407657a9: mov ebx, r9d
    rbx = t132;

    // 0x1407657b8: and ebx, ecx
    rbx = t133;

    // 0x1407657bd: mov r8, rdx
    r8 = v6554;

    // 0x1407657ca: mov rcx, rsi
    rcx = v6571;

    // 0x1407657cd: shr rcx, 0x18
    rcx = t134;

    // 0x1407657d1: lea r12d, [r8 + rcx]
    r12 = t135;

    // 0x1407657d5: or r8d, ecx
    r8 = t136;

    // 0x1407657dc: seta sil
    rsi = t137;

    // 0x1407657e6: seta r13b
    r13 = t138;

    // 0x1407657ea: add r12d, esi
    r12 = t139;

    // 0x1407657ed: mov ebx, r12d
    rbx = t139;

    // 0x1407657f0: sub r12d, r8d
    r12 = t140;

    // 0x1407657f3: sub r12d, r13d
    r12 = t141;

    // 0x1407657f6: mov r15d, r12d
    r15 = t141;

    // 0x1407657f9: shl r12, 0x18
    r12 = t142;

    // 0x1407657fd: or r9, r12
    r9 = v6712;

    // 0x140765805: and ebx, eax
    rbx = t143;

    // 0x140765807: and r15d, eax
    r15 = t144;

    // 0x140765812: mov rax, qword ptr [rbp - 0x28]
    rax = v4827;

    // 0x140765816: shr rax, 0x30
    rax = t145;

    // 0x14076581e: or edx, eax
    rdx = t146;

    // 0x140765828: seta dl
    rdx = t147;

    // 0x14076582b: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x140765834: sub ecx, eax
    rcx = t148;

    // 0x140765836: add ecx, esi
    rcx = t149;

    // 0x14076583e: and ecx, r11d
    rcx = t150;

    // 0x14076584d: sete r11b
    r11 = t151;

    // 0x140765851: and r11d, esi
    r11 = t152;

    // 0x140765854: or r11d, edx
    r11 = t153;

    // 0x14076585c: seta cl
    rcx = t154;

    // 0x14076585f: add eax, r8d
    rax = t155;

    // 0x140765862: add eax, r13d
    rax = t156;

    // 0x140765865: neg eax
    rax = t157;

    // 0x14076586c: and eax, edx
    rax = t158;

    // 0x140765873: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2673;

    // 0x14076587a: mov rax, qword ptr [rbp - 0x10]
    rax = v5847;

    // 0x140765881: mov rax, qword ptr [rbp - 0x70]
    rax = v6216;

    // 0x14076588d: sete dl
    rdx = t159;

    // 0x140765890: and edx, r13d
    rdx = t160;

    // 0x140765893: or edx, ecx
    rdx = t161;

    // 0x140765895: add edx, dword ptr [rbp - 0x68]
    rdx = t162;

    // 0x140765898: mov rax, qword ptr [rbp - 0x20]
    rax = v6744;

    // 0x14076589c: add eax, dword ptr [rbp - 0x28]
    rax = t163;

    // 0x14076589f: add eax, r11d
    rax = t164;

    // 0x1407658a2: sub eax, edx
    rax = t165;

    // 0x1407658a4: mov rcx, rax
    rcx = v7042;

    // 0x1407658b1: and rax, r9
    rax = t166;

    // 0x1407658b4: shl rcx, 0x30
    rcx = t167;

    // 0x1407658b8: add rax, rcx
    rax = t168;

    // 0x1407658bb: sub r14, rdi
    r14 = t169;

    // 0x1407658be: mov rcx, r14
    rcx = v7076;

    // 0x1407658c1: add r14, qword ptr [rbp - 0x98]
    r14 = t170;

    // 0x1407658c8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6491;

    // 0x1407658cc: sub rcx, rdx
    rcx = t171;

    // 0x1407658cf: add rdi, rdx
    rdi = t172;

    // 0x1407658d2: add rax, rcx
    rax = t173;

    // 0x1407658d5: mov r8, qword ptr [rbp - 0x58]
    r8 = v5714;

    // 0x1407658d9: imul rax, r8
    rax = v7112;

    // 0x1407658dd: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5151;

    // 0x1407658e4: add rcx, r15
    rcx = v7096;

    // 0x1407658e7: sub rcx, rax
    rcx = t174;

    // 0x1407658ea: sub r14, rax
    r14 = t175;

    // 0x1407658ed: add rdi, rax
    rdi = t176;

    // 0x1407658f0: mov r13, qword ptr [rbp - 0x60]
    r13 = v5777;

    // 0x1407658f8: sub r14, rcx
    r14 = v7144;

    // 0x1407658fb: add rdi, rcx
    rdi = v7152;

    // 0x140765908: add rax, rdi
    rax = t177;

    // 0x14076590b: mov r12, qword ptr [rbp - 0x18]
    r12 = v5825;

    // 0x140765913: add rax, r14
    rax = v7184;

    // 0x140765927: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x140765941: mov r9, qword ptr [rbp - 0x100]
    r9 = v2805;

    // 0x140765952: or rax, r8
    rax = v7120;

    // 0x140765955: mov r14, r8
    r14 = v7120;

    // 0x14076596e: add r8, rsi
    r8 = v7243;

    // 0x140765979: add rdi, qword ptr [rbp - 0x80]
    rdi = v5986;

    // 0x14076598b: add rdi, rax
    rdi = v7293;

    // 0x14076598e: add rdx, rax
    rdx = v7285;

    // 0x140765995: add r8, rdi
    r8 = v7323;

    // 0x140765998: sub rdx, rdi
    rdx = v7315;

    // 0x14076599f: add rdx, r8
    rdx = v7327;

    // 0x1407659a9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4853;

    // 0x1407659b0: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4596;

    // 0x1407659b7: sub r9, rdi
    r9 = t178;

    // 0x1407659c4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4980;

    // 0x1407659c8: imul rax, rdx
    rax = t179;

    // 0x1407659d6: imul r8, rdx
    r8 = t180;

    // 0x1407659da: imul rdx, r9
    rdx = t181;

    // 0x1407659de: add rdi, rdx
    rdi = t182;

    // 0x1407659e1: sub rcx, rdi
    rcx = t183;

    // 0x1407659ee: add rsi, rcx
    rsi = t184;

    // 0x1407659f1: mov r10, qword ptr [rbp - 0x40]
    r10 = v5230;

    // 0x1407659f5: imul rsi, r10
    rsi = v7414;

    // 0x1407659f9: add rdx, rsi
    rdx = t185;

    // 0x1407659fc: sub r9, rdx
    r9 = t186;

    // 0x1407659ff: mov r11, qword ptr [rbp - 0x78]
    r11 = v6096;

    // 0x140765a03: imul r11, r9
    r11 = v7436;

    // 0x140765a07: sub r15, rdi
    r15 = t187;

    // 0x140765a0a: sub r15, rsi
    r15 = t188;

    // 0x140765a0d: sub r15, r11
    r15 = t189;

    // 0x140765a10: imul r15, r14
    r15 = v7466;

    // 0x140765a14: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4799;

    // 0x140765a1b: sub rdx, rdi
    rdx = t190;

    // 0x140765a1e: sub rdx, rsi
    rdx = t191;

    // 0x140765a21: sub rdx, r11
    rdx = t192;

    // 0x140765a24: sub rdx, r15
    rdx = t193;

    // 0x140765a27: add r15, r11
    r15 = t194;

    // 0x140765a2a: add rsi, rdi
    rsi = t195;

    // 0x140765a2d: mov rcx, r9
    rcx = v7436;

    // 0x140765a30: sub rcx, r15
    rcx = t196;

    // 0x140765a33: add rsi, r15
    rsi = t197;

    // 0x140765a3a: sub rcx, rdx
    rcx = v7530;

    // 0x140765a3d: add rsi, rdx
    rsi = v7538;

    // 0x140765a44: add rsi, rcx
    rsi = v7558;

    // 0x140765a72: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4771;

    // 0x140765ae4: add rcx, r8
    rcx = t198;

    // 0x140765ae7: imul rcx, r10
    rcx = v7742;

    // 0x140765aeb: sub r8, rcx
    r8 = t199;

    // 0x140765af8: add rdx, r8
    rdx = t200;

    // 0x140765b00: sub r8, rdx
    r8 = v7754;

    // 0x140765b0d: add rsi, r8
    rsi = t201;

    // 0x140765b10: imul rsi, qword ptr [rbp - 0x88]
    rsi = v7786;

    // 0x140765b18: sub r8, rsi
    r8 = t202;

    // 0x140765b25: add rdi, r8
    rdi = t203;

    // 0x140765b28: imul rdi, r14
    rdi = v7808;

    // 0x140765b2c: sub r8, rdi
    r8 = t204;

    // 0x140765b39: add r9, r8
    r9 = t205;

    // 0x140765b40: sub r8, r9
    r8 = v7820;

    // 0x140765b4d: add r10, r8
    r10 = t206;

    // 0x140765b54: add rax, qword ptr [rbp - 0xd0]
    rax = t207;

    // 0x140765b5b: add rax, rcx
    rax = t208;

    // 0x140765b5e: add rax, rdx
    rax = v7872;

    // 0x140765b61: add rax, rsi
    rax = t209;

    // 0x140765b64: add rax, rdi
    rax = t210;

    // 0x140765b67: add rax, r9
    rax = v7896;

    // 0x140765b6a: add rax, r10
    rax = v7904;

    // 0x140765b77: add rcx, rax
    rcx = t211;

    // 0x140765b7a: add rcx, qword ptr [rbp - 0x10]
    rcx = t212;

    // 0x140765b7e: mov r12, rbx
    r12 = v6955;

    // 0x140765b88: pop rbp
    rbp = v2057;

    // 0x14040f0e2: mov rsp, r12
    rsp = v7938;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6970;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6481;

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
    r9 = v7198;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7347;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7570;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7972;

    // 0x14014ff7b: mov rax, rcx
    rax = v7966;

    // 0x14014ff88: mov r10, rsi
    r10 = v8100;

    // 0x14014ff8b: imul r10, r8
    r10 = t213;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8108;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t214;

    // 0x14014ff96: mov rcx, r10
    rcx = v8108;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t215;

    // 0x14014ff9d: shr rbx, cl
    rbx = t216;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8022;

    // 0x14014ffa3: xor rbx, r10
    rbx = t217;

    // 0x14014ffa6: imul rbx, r8
    rbx = t218;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t219;

    // 0x14014ffad: shl rax, 0x30
    rax = t220;

    // 0x14014ffb1: or rax, r9
    rax = t221;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t222;

    // 0x14014ffc9: neg rcx
    rcx = t223;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t224;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t225;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t226;

    // 0x14014fff8: imul rdx, rbx
    rdx = t227;

    // 0x140150003: sub r9, rdx
    r9 = t228;

    // 0x140150006: mov rdx, rax
    rdx = v8164;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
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
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x1403ecf40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421ac437: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421ac448: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140764b74: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140764b87: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140764b96: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x140764c82: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v2984;

    // 0x140764cdb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140764cec: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3189;

    // 0x140764cf3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3182;

    // 0x140764d03: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd2713c97fe49c704;

    // 0x140764d09: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3234;

    // 0x140764d1c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1cedfb9df24bde0;

    // 0x140764d23: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3264;

    // 0x140764d31: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1cedfb9df24bddf;

    // 0x140764d37: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140764d5a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x140764d6a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x56d06040f17a073c;

    // 0x140764d73: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3356;

    // 0x140764d85: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t313;
    *(uint8_t*)0x7fff001fede6 = t314;
    *(uint8_t*)0x7fff001fede5 = t315;
    *(uint8_t*)0x7fff001fede4 = t316;
    *(uint8_t*)0x7fff001fede3 = t317;
    *(uint8_t*)0x7fff001fede2 = t318;
    *(uint8_t*)0x7fff001fede1 = t319;
    *(uint64_t*)0x7fff001fede0 = v3371;

    // 0x140764d8c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t320;
    *(uint8_t*)0x7fff001fee1e = t321;
    *(uint8_t*)0x7fff001fee1d = t322;
    *(uint8_t*)0x7fff001fee1c = t323;
    *(uint8_t*)0x7fff001fee1b = t324;
    *(uint8_t*)0x7fff001fee1a = t325;
    *(uint8_t*)0x7fff001fee19 = t326;
    *(uint64_t*)0x7fff001fee18 = v3388;

    // 0x140764dee: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xac;
    *(uint8_t*)0x7fff001fedee = 0x8e;
    *(uint8_t*)0x7fff001feded = 0x63;
    *(uint8_t*)0x7fff001fedec = 0x2b;
    *(uint8_t*)0x7fff001fedeb = 0x48;
    *(uint8_t*)0x7fff001fedea = 0x45;
    *(uint8_t*)0x7fff001fede9 = 0xfb;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x140764e28: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140764e81: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t327;
    *(uint8_t*)0x7fff001fedf6 = t328;
    *(uint8_t*)0x7fff001fedf5 = t329;
    *(uint8_t*)0x7fff001fedf4 = t330;
    *(uint8_t*)0x7fff001fedf3 = t331;
    *(uint8_t*)0x7fff001fedf2 = t332;
    *(uint8_t*)0x7fff001fedf1 = t333;
    *(uint64_t*)0x7fff001fedf0 = v3689;

    // 0x140764e95: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcd669ad44124701a;

    // 0x140764e9c: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140764eb3: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3628;

    // 0x140764edc: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3679;

    // 0x140764eef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2361e6f5bdd3e292;

    // 0x140764ef9: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x140764f40: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfb1c0b47ac295678;

    // 0x140764f47: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140764f5d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3970;

    // 0x140764fec: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4117;

    // 0x14076512a: mov ecx, esi
    *(bytes<0>*)<sym> = t334;

    // 0x140765159: mov ecx, esi
    *(bytes<0>*)<sym> = t335;

    // 0x140765175: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t336;
    *(uint8_t*)0x7fff001fedd6 = t337;
    *(uint8_t*)0x7fff001fedd5 = t338;
    *(uint8_t*)0x7fff001fedd4 = t339;
    *(uint8_t*)0x7fff001fedd3 = t340;
    *(uint8_t*)0x7fff001fedd2 = t341;
    *(uint8_t*)0x7fff001fedd1 = t342;
    *(uint64_t*)0x7fff001fedd0 = v4573;

    // 0x14076519f: mov ecx, esi
    *(bytes<0>*)<sym> = t343;

    // 0x1407651cb: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t344;
    *(uint8_t*)0x7fff001fed4e = t345;
    *(uint8_t*)0x7fff001fed4d = t346;
    *(uint8_t*)0x7fff001fed4c = t347;
    *(uint8_t*)0x7fff001fed4b = t348;
    *(uint8_t*)0x7fff001fed4a = t349;
    *(uint8_t*)0x7fff001fed49 = t350;
    *(uint64_t*)0x7fff001fed48 = v4596;

    // 0x1407651e8: mov ecx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x140765218: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x72;
    *(uint8_t*)0x7fff001fed6e = 0xd9;
    *(uint8_t*)0x7fff001fed6d = 0x1c;
    *(uint8_t*)0x7fff001fed6c = 0xed;
    *(uint8_t*)0x7fff001fed6b = 0xde;
    *(uint8_t*)0x7fff001fed6a = 0x4;
    *(uint8_t*)0x7fff001fed69 = 0xd5;
    *(uint64_t*)0x7fff001fed68 = v4771;

    // 0x140765227: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t352;
    *(uint8_t*)0x7fff001fed56 = t353;
    *(uint8_t*)0x7fff001fed55 = t354;
    *(uint8_t*)0x7fff001fed54 = t355;
    *(uint8_t*)0x7fff001fed53 = t356;
    *(uint8_t*)0x7fff001fed52 = t357;
    *(uint8_t*)0x7fff001fed51 = t358;
    *(uint64_t*)0x7fff001fed50 = v4786;

    // 0x140765232: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4799;

    // 0x140765244: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t359;
    *(uint8_t*)0x7fff001fed9e = t360;
    *(uint8_t*)0x7fff001fed9d = t361;
    *(uint8_t*)0x7fff001fed9c = t362;
    *(uint8_t*)0x7fff001fed9b = t363;
    *(uint8_t*)0x7fff001fed9a = t364;
    *(uint8_t*)0x7fff001fed99 = t365;
    *(uint64_t*)0x7fff001fed98 = v4814;

    // 0x140765252: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t366;
    *(uint8_t*)0x7fff001fee0e = t367;
    *(uint8_t*)0x7fff001fee0d = t368;
    *(uint8_t*)0x7fff001fee0c = t369;
    *(uint8_t*)0x7fff001fee0b = t370;
    *(uint8_t*)0x7fff001fee0a = t371;
    *(uint8_t*)0x7fff001fee09 = t372;
    *(uint64_t*)0x7fff001fee08 = v4827;

    // 0x14076525d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t373;
    *(uint8_t*)0x7fff001fedce = t374;
    *(uint8_t*)0x7fff001fedcd = t375;
    *(uint8_t*)0x7fff001fedcc = t376;
    *(uint8_t*)0x7fff001fedcb = t377;
    *(uint8_t*)0x7fff001fedca = t378;
    *(uint8_t*)0x7fff001fedc9 = t379;
    *(uint64_t*)0x7fff001fedc8 = v4840;

    // 0x140765268: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t380;
    *(uint8_t*)0x7fff001fed46 = t381;
    *(uint8_t*)0x7fff001fed45 = t382;
    *(uint8_t*)0x7fff001fed44 = t383;
    *(uint8_t*)0x7fff001fed43 = t384;
    *(uint8_t*)0x7fff001fed42 = t385;
    *(uint8_t*)0x7fff001fed41 = t386;
    *(uint64_t*)0x7fff001fed40 = v4853;

    // 0x14076527b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4870;

    // 0x1407652ae: mov ecx, esi
    *(bytes<0>*)<sym> = t387;

    // 0x1407652bd: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4423;

    // 0x1407652d5: cmp r13, rax
    *(bytes<0>*)<sym> = t388;

    // 0x1407652e0: and eax, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x1407652e6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t390;
    *(uint8_t*)0x7fff001fedfe = t391;
    *(uint8_t*)0x7fff001fedfd = t392;
    *(uint8_t*)0x7fff001fedfc = t393;
    *(uint8_t*)0x7fff001fedfb = t394;
    *(uint8_t*)0x7fff001fedfa = t395;
    *(uint8_t*)0x7fff001fedf9 = t396;
    *(uint64_t*)0x7fff001fedf8 = v4980;

    // 0x1407653bc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5230;

    // 0x1407653e4: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5151;

    // 0x140765422: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb5f69eab5e1671ed;

    // 0x14076545a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5420;

    // 0x1407654e9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5588;

    // 0x14076553d: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x86;
    *(uint8_t*)0x7fff001feda6 = 0x44;
    *(uint8_t*)0x7fff001feda5 = 0x67;
    *(uint8_t*)0x7fff001feda4 = 0x60;
    *(uint8_t*)0x7fff001feda3 = 0xcd;
    *(uint8_t*)0x7fff001feda2 = 0x95;
    *(uint8_t*)0x7fff001feda1 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v5690;

    // 0x1407655ac: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5825;

    // 0x1407655b7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
    *(uint64_t*)0x7fff001fee20 = v5847;

    // 0x14076562d: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xb7;
    *(uint8_t*)0x7fff001fedb6 = 0xc;
    *(uint8_t*)0x7fff001fedb5 = 0xf2;
    *(uint8_t*)0x7fff001fedb4 = 0x10;
    *(uint8_t*)0x7fff001fedb3 = 0x20;
    *(uint8_t*)0x7fff001fedb2 = 0x73;
    *(uint8_t*)0x7fff001fedb1 = 0xa2;
    *(uint64_t*)0x7fff001fedb0 = v5986;

    // 0x140765680: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5714;

    // 0x140765691: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5777;

    // 0x1407656b7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t404;
    *(uint8_t*)0x7fff001fedc6 = t405;
    *(uint8_t*)0x7fff001fedc5 = t406;
    *(uint8_t*)0x7fff001fedc4 = t407;
    *(uint8_t*)0x7fff001fedc3 = t408;
    *(uint8_t*)0x7fff001fedc2 = t409;
    *(uint8_t*)0x7fff001fedc1 = t410;
    *(uint64_t*)0x7fff001fedc0 = v6216;

    // 0x140765713: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6096;

    // 0x140765766: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x5e;
    *(uint8_t*)0x7fff001fede6 = 0x86;
    *(uint8_t*)0x7fff001fede5 = 0x36;
    *(uint8_t*)0x7fff001fede4 = 0xad;
    *(uint8_t*)0x7fff001fede3 = 0xb8;
    *(uint8_t*)0x7fff001fede2 = 0x9a;
    *(uint8_t*)0x7fff001fede1 = 0xa;
    *(uint64_t*)0x7fff001fede0 = v6491;

    // 0x140765774: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t411;
    *(uint8_t*)0x7fff001fed9e = t412;
    *(uint8_t*)0x7fff001fed9d = t413;
    *(uint8_t*)0x7fff001fed9c = t414;
    *(uint8_t*)0x7fff001fed9b = t415;
    *(uint8_t*)0x7fff001fed9a = t416;
    *(uint8_t*)0x7fff001fed99 = t417;
    *(uint64_t*)0x7fff001fed98 = v6511;

    // 0x1407657a0: or eax, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1407657a2: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t418;

    // 0x1407657b8: and ebx, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x1407657d1: lea r12d, [r8 + rcx]
    *(bytes<0>*)<sym> = t420;

    // 0x1407657d5: or r8d, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x1407657da: cmp eax, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x1407657e3: cmp r9d, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x1407657ea: add r12d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x1407657f0: sub r12d, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x1407657f3: sub r12d, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x140765805: and ebx, eax
    *(bytes<0>*)<sym> = t425;

    // 0x140765807: and r15d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x14076580e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6744;

    // 0x14076581a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t427;
    *(uint8_t*)0x7fff001fee0e = t428;
    *(uint8_t*)0x7fff001fee0d = t429;
    *(uint8_t*)0x7fff001fee0c = t430;
    *(uint8_t*)0x7fff001fee0b = t431;
    *(uint8_t*)0x7fff001fee0a = t432;
    *(uint8_t*)0x7fff001fee09 = t433;
    *(uint64_t*)0x7fff001fee08 = v6764;

    // 0x14076581e: or edx, eax
    *(bytes<0>*)<sym> = t434;

    // 0x140765820: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = t431;
    *(uint8_t*)0x7fff001fedca = t432;
    *(uint8_t*)0x7fff001fedc9 = t433;
    *(uint32_t*)0x7fff001fedc8 = v6782;

    // 0x140765825: cmp r11d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x140765834: sub ecx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x140765836: add ecx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x14076583e: and ecx, r11d
    *(bytes<0>*)<sym> = t438;

    // 0x14076584a: cmp ecx, r12d
    *(bytes<0>*)<sym> = t439;

    // 0x140765851: and r11d, esi
    *(bytes<0>*)<sym> = t440;

    // 0x140765854: or r11d, edx
    *(bytes<0>*)<sym> = t441;

    // 0x140765859: cmp r15d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x14076585f: add eax, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x140765862: add eax, r13d
    *(bytes<0>*)<sym> = t444;

    // 0x140765865: neg eax
    *(bytes<0>*)<sym> = t445;

    // 0x14076586c: and eax, edx
    *(bytes<0>*)<sym> = t446;

    // 0x140765870: cmp eax, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x14076587e: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t448;
    *(uint8_t*)0x7fff001fee46 = t449;
    *(uint8_t*)0x7fff001fee45 = t450;
    *(uint8_t*)0x7fff001fee44 = t451;
    *(uint8_t*)0x7fff001fee43 = t452;
    *(uint8_t*)0x7fff001fee42 = t453;
    *(uint8_t*)0x7fff001fee41 = t454;
    *(uint64_t*)0x7fff001fee40 = v6957;

    // 0x140765885: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t455;
    *(uint8_t*)0x7fff001fee4e = t456;
    *(uint8_t*)0x7fff001fee4d = t457;
    *(uint8_t*)0x7fff001fee4c = t458;
    *(uint8_t*)0x7fff001fee4b = t459;
    *(uint8_t*)0x7fff001fee4a = t460;
    *(uint8_t*)0x7fff001fee49 = t461;
    *(uint64_t*)0x7fff001fee48 = v6970;

    // 0x140765889: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t462;
    *(uint8_t*)0x7fff001fee76 = t463;
    *(uint8_t*)0x7fff001fee75 = t464;
    *(uint8_t*)0x7fff001fee74 = t465;
    *(uint8_t*)0x7fff001fee73 = t466;
    *(uint8_t*)0x7fff001fee72 = t467;
    *(uint8_t*)0x7fff001fee71 = t468;
    *(uint64_t*)0x7fff001fee70 = v6481;

    // 0x140765890: and edx, r13d
    *(bytes<0>*)<sym> = t469;

    // 0x140765893: or edx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x140765895: add edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t471;

    // 0x14076589c: add eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t434;

    // 0x14076589f: add eax, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x1407658a2: sub eax, edx
    *(bytes<0>*)<sym> = t473;

    // 0x140765916: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v7198;

    // 0x1407659a2: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7347;

    // 0x140765a47: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
    *(uint64_t*)0x7fff001fefb0 = v7570;

    // 0x140765a88: mov dword ptr [rbx + 0x198], edx
    *(uint32_t*)0x7fff001fefd8 = 0xb222799f;

    // 0x140765a9e: mov dword ptr [rbx + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0xe72f8458;

    // 0x140765aa4: mov dword ptr [rbx + 0x1a0], 0x4ed57412
    *(uint32_t*)0x7fff001fefe0 = 0x4ed57412;

    // 0x140765ab8: mov qword ptr [rbx + 0x1a4], rcx
    *(uint64_t*)0x7fff001fefe4 = v7698;

    // 0x140765ad3: mov qword ptr [rbx + 0x1ac], rcx
    *(uint64_t*)0x7fff001fefec = v7721;

    // 0x14040f0e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x14040f0ea;

    // 0x14040f0f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x14040f0f6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t488;
    *(uint8_t*)0x7fff001feff6 = t489;
    *(uint8_t*)0x7fff001feff5 = t490;
    *(uint8_t*)0x7fff001feff4 = t491;
    *(uint8_t*)0x7fff001feff3 = t492;
    *(uint8_t*)0x7fff001feff2 = t493;
    *(uint8_t*)0x7fff001feff1 = t494;
    *(uint64_t*)0x7fff001feff0 = v7978;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t495;
    *(uint8_t*)0x7fff001fefee = t496;
    *(uint8_t*)0x7fff001fefed = t497;
    *(uint8_t*)0x7fff001fefeb = t498;
    *(uint8_t*)0x7fff001fefea = t499;
    *(uint8_t*)0x7fff001fefe9 = t500;
    *(uint64_t*)0x7fff001fefe8 = v7986;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t501;
    *(uint8_t*)0x7fff001fefe6 = t502;
    *(uint8_t*)0x7fff001fefe5 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v8018;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v8016;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;
```
