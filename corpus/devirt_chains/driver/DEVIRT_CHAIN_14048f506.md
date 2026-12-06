# Devirtualized pseudocode — chain driver_14048f506

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048f506` |
| seed | `0xbf8235460d0ba8d8` |
| insns_emulated | `3982` |
| expected_insns | `1040` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048e39` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1064 |
| raw mem_writes | 6705 |
| stmts after lifting | 2205 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 667 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.01 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048e3b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3045)
    t2 = zext<?>(v4351)
    t3 = zext<?>(v4360)
    t4 = zext<?>(v4392)
    t5 = zext<?>(v4409)
    t6 = zext<?>(v4418)
    t7 = zext<?>(v4433)
    t8 = zext<?>(v4442)
    t9 = zext<?>(v4455)
   t10 = zext<?>(v4464)
   t11 = (v4823 ^ v4819)
   t12 = (v4825 * v4819)
   t13 = (v4836 >> 0x3c)
   t14 = (v4845 >> 0x20)
   t15 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t16 = (v4854 ^ v4832)
   t17 = (v4870 ^ v4868)
   t18 = (v4872 * v4868)
   t19 = (v4883 >> 0x3c)
   t20 = (v4892 >> 0x20)
   t21 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t22 = (v4861 * v4819)
   t23 = (v4901 ^ v4879)
   t24 = (v4912 * v4868)
   t25 = (v4925 ^ v4923)
   t26 = (v4927 * v4923)
   t27 = (v4938 >> 0x3c)
   t28 = (v4947 >> 0x20)
   t29 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t30 = (v4956 ^ v4934)
   t31 = (v4963 * v4923)
   t32 = (v4970 ^ v4908)
   t33 = (v4981 ^ v4974)
   t34 = (v4992 ^ v4990)
   t35 = (v4994 * v4990)
   t36 = (v5005 >> 0x3c)
   t37 = (v5014 >> 0x20)
   t38 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
   t39 = (v5023 ^ v5001)
   t40 = (v5030 * v4990)
   t41 = (v5037 ^ v4908)
   t42 = (v5048 ^ v5041)
   t43 = (v4919 ^ v4908)
   t44 = (v5075 + v5057)
   t45 = (v5050 | v4983)
   t46 = concat(0x0, ((v5097 == 1) ? 0x1 : 0x0))
   t47 = (v5103 ^ v5101)
   t48 = (v5105 * v5101)
   t49 = (v5116 >> 0x3c)
   t50 = (v5125 >> 0x20)
   t51 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
   t52 = (v5134 ^ v5112)
   t53 = (v5141 * v5101)
   t54 = (v5148 ^ v4908)
   t55 = concat(0x0, ((v5167 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5173)
   t57 = (v5196 ^ v5194)
   t58 = (v5198 * v5194)
   t59 = (v5209 >> 0x3c)
   t60 = (v5218 >> 0x20)
   t61 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
   t62 = (v5227 ^ v5205)
   t63 = (v5243 ^ v5241)
   t64 = (v5245 * v5241)
   t65 = (v5256 >> 0x3c)
   t66 = (v5265 >> 0x20)
   t67 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
   t68 = (v5234 * v5194)
   t69 = (v5274 ^ v5252)
   t70 = (v5285 * v5241)
   t71 = (v5292 ^ v5281)
   t72 = (v5305 ^ v5303)
   t73 = (v5307 * v5303)
   t74 = (v5318 >> 0x3c)
   t75 = (v5327 >> 0x20)
   t76 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t77 = (v5343 ^ v5296)
   t78 = (v5336 ^ v5314)
   t79 = (v5352 * v5303)
   t80 = (v5359 ^ v5281)
   t81 = (v5370 ^ v5363)
   t82 = (v5372 | v5345)
   t83 = (v5388 ^ v5386)
   t84 = (v5390 * v5386)
   t85 = (v5401 >> 0x3c)
   t86 = (v5410 >> 0x20)
   t87 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
   t88 = (v5419 ^ v5397)
   t89 = (v5426 * v5386)
   t90 = (v5433 ^ v5281)
   t91 = (v5444 ^ v5437)
   t92 = (v5077 * v5181)
   t93 = (v5492 - v5453)
   t94 = (v5446 | v5379)
   t95 = concat(0x0, ((v5511 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5517)
   t97 = (v5538 ^ v5536)
   t98 = (v5540 * v5536)
   t99 = (v5551 >> 0x3c)
  t100 = (v5560 >> 0x20)
  t101 = (v5562 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
  t102 = (v5569 ^ v5547)
  t103 = (v5576 * v5536)
  t104 = (v5583 ^ v5281)
  t105 = (v5502 + v5453)
  t106 = (v5587 - v5594)
  t107 = (v5610 + v5602)
  t108 = (v5612 * v5518)
  t109 = (v5620 + v5594)
  t110 = (v5915 - v5666)
  t111 = (v5938 + v5666)
  t112 = (v5982 - v5980)
  t113 = -(v5980)
  t114 = (v5984 + 0x91a80)
  t115 = (v6020 + v6012)
  t116 = zext<?>(v6406)
  t117 = zext<?>(v6416)
  t118 = zext<?>(v6426)
  t119 = zext<?>(v6443)
  t120 = zext<?>(v6461)
  t121 = (v6471 * v6453)
  t122 = (v6539 - v5666)
  t123 = (v6546 - v5938)
  t124 = (v6562 - v6158)
  t125 = (v6578 + v6570)
  t126 = (v5666 + v2792)
  t127 = (v6588 + v5938)
  t128 = (v6604 + v6158)
  t129 = (v6620 + v6612)
  t130 = (v6692 - v6690)
  t131 = (v6694 - v6683)
  t132 = (v6710 + v6702)
  t133 = (v6720 * v6404)
  t134 = (v6683 + v6722)
  t135 = (v6728 - v6737)
  t136 = (v6747 + v6739)
  t137 = (v6722 + v6759)
  t138 = (v6712 - v6763)
  t139 = (v6779 * v6414)
  t140 = (v6789 - v6737)
  t141 = (v6796 - v6759)
  t142 = (v6804 - v6783)
  t143 = (v6820 + v6812)
  t144 = (v6832 - v6737)
  t145 = (v6839 - v6759)
  t146 = (v6847 - v6783)
  t147 = (v6783 + v6855)
  t148 = (v6859 - v6855)
  t149 = (v6771 - v6867)
  t150 = (v6901 + v6893)
  t151 = (v6911 + v6763)
  t152 = (v6919 + v6867)
  t153 = (v6935 - v6951)
  t154 = (v6943 + v6951)
  t155 = (v6971 + v6963)
  t156 = (v7028 - v7021)
  t157 = (v7038 + v7030)
  t158 = (v7048 * v7050)
  t159 = (v7021 + v7052)
  t160 = (v7058 - v7067)
  t161 = (v7083 + v7075)
  t162 = (v7052 + v7093)
  t163 = (v7040 - v7097)
  t164 = (v7113 * v6781)
  t165 = (v7121 - v7067)
  t166 = (v7128 - v7093)
  t167 = (v7136 - v7115)
  t168 = (v7152 + v7144)
  t169 = (v7164 - v7067)
  t170 = (v7177 - v7093)
  t171 = (v7185 - v7115)
  t172 = (v7115 + v7173)
  t173 = (v7193 - v7173)
  t174 = (v7105 - v7201)
  t175 = (v7239 + v7231)
  t176 = (v7093 + v7067)
  t177 = (v7249 + v7201)
  t178 = (v7265 - v7283)
  t179 = (v7273 + v7283)
  t180 = (v7303 + v7295)
  t181 = (v7360 * v7050)
  t182 = (v7368 - v7362)
  t183 = (v7386 - v7362)
  t184 = (v7398 - v7362)
  t185 = (v7362 + v7378)
  t186 = (v7388 - v7378)
  t187 = (v7400 - v7378)
  t188 = (v7352 - v7408)
  t189 = (v7440 * v7442)
  t190 = (v7416 - v7444)
  t191 = (v7424 - v7444)
  t192 = (v7444 + v7456)
  t193 = (v7460 - v7456)
  t194 = (v7432 - v7468)
  t195 = (v7408 + v7492)
  t196 = (v7494 + v7468)
  t197 = (v7524 - v7540)
  t198 = (v7532 + v7540)
  t199 = (v7583 - v7340)
  t200 = (v7585 + v7593)
  t201 = (v7603 * v7605)
  t202 = (v7366 - v7607)
  t203 = (v7623 - v7607)
  t204 = (v7396 - v7607)
  t205 = (v7607 + v7619)
  t206 = (v7643 - v7619)
  t207 = (v7633 - v7619)
  t208 = (v7595 - v7641)
  t209 = (v7669 * v7442)
  t210 = (v7645 - v7673)
  t211 = (v7653 - v7673)
  t212 = (v7673 + v7687)
  t213 = (v7691 - v7687)
  t214 = (v7717 + v7641)
  t215 = (v7661 - v7699)
  t216 = (v7719 + v7699)
  t217 = (v7745 * v7605)
  t218 = (v7747 + v7751)
  t219 = (v7747 - v7755)
  t220 = (v7767 + v7759)
  t221 = (v7769 * v7671)
  t222 = (v7759 - v7777)
  t223 = (v7789 + v7781)
  t224 = (v7803 - v7805)
  t225 = (v7743 * v7821)
  t226 = (v7781 - v7799)
  t227 = (v7821 + v7827)
  t228 = (v7859 - v7877)
  t229 = (v7889 + v7877)
  t230 = (v7805 + v2792)
  t231 = (v7934 + v7926)
  t232 = (v7971 + v7963)
  t233 = (v7963 - v7981)
  t234 = (v7985 + v7993)
  t235 = (v7823 + v2844)
  t236 = (v8007 + v7755)
  t237 = (v8015 + v7777)
  t238 = (v8023 + v7799)
  t239 = (v8039 + v7981)
  t240 = (v8055 + v6636)
  t241 = (v8071 + v8063)
  t242 = (v8318 * v8316)
  t243 = (v8324 >> 0x20)
  t244 = (v8333 >> 0x3c)
  t245 = (v8326 >> (zext<64>(extract<7:0>(v8335)) & 0x3f))
  t246 = (v8342 ^ v8320)
  t247 = (v8349 * v8316)
  t248 = (v8356 ^ v8310)
  t249 = (v8367 * v8360)
  t250 = (v8373 ^ v8369)
  t251 = (v8375 * v8308)
  t252 = (v8386 * v8360)
  t253 = -(v8388)
  t254 = (v8404 * v8360)
  t255 = -(v8406)
  t256 = (v8422 * v8360)
  t257 = (v8428 ^ v8310)
  t258 = (v8430 ^ v8424)
  t259 = (v8312 * v8360)
  t260 = (v8464 - v8460)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v2805)
  t346 = extract<55:48>(v2805)
  t347 = extract<47:40>(v2805)
  t348 = extract<39:32>(v2805)
  t349 = extract<31:24>(v2805)
  t350 = extract<23:16>(v2805)
  t351 = extract<15:8>(v2805)
  t352 = extract<63:56>(v2818)
  t353 = extract<55:48>(v2818)
  t354 = extract<47:40>(v2818)
  t355 = extract<39:32>(v2818)
  t356 = extract<31:24>(v2818)
  t357 = extract<23:16>(v2818)
  t358 = extract<15:8>(v2818)
  t359 = extract<63:56>(v2831)
  t360 = extract<55:48>(v2831)
  t361 = extract<47:40>(v2831)
  t362 = extract<39:32>(v2831)
  t363 = extract<31:24>(v2831)
  t364 = extract<23:16>(v2831)
  t365 = extract<15:8>(v2831)
  t366 = extract<63:56>(v3006)
  t367 = extract<55:48>(v3006)
  t368 = extract<47:40>(v3006)
  t369 = extract<39:32>(v3006)
  t370 = extract<31:24>(v3006)
  t371 = extract<23:16>(v3006)
  t372 = extract<15:8>(v3006)
  t373 = extract<63:56>(v3032)
  t374 = extract<55:48>(v3032)
  t375 = extract<47:40>(v3032)
  t376 = extract<39:32>(v3032)
  t377 = extract<31:24>(v3032)
  t378 = extract<23:16>(v3032)
  t379 = extract<15:8>(v3032)
  t380 = extract<31:0>(v2059)
  t381 = extract<63:56>(v3048)
  t382 = extract<55:48>(v3048)
  t383 = extract<47:40>(v3048)
  t384 = extract<39:32>(v3048)
  t385 = extract<31:24>(v3048)
  t386 = extract<23:16>(v3048)
  t387 = extract<15:8>(v3048)
  t388 = extract<63:56>(v3550)
  t389 = extract<55:48>(v3550)
  t390 = extract<47:40>(v3550)
  t391 = extract<39:32>(v3550)
  t392 = extract<31:24>(v3550)
  t393 = extract<23:16>(v3550)
  t394 = extract<15:8>(v3550)
  t395 = (v3045 - 0x66a623a5)
  t396 = (v4351 + 0xe293ff97)
  t397 = (0x535db16f - v4360)
  t398 = (v4360 + 0x66a623a5)
  t399 = (v4392 + 0xeb71c0ab)
  t400 = -(v4418)
  t401 = (v4409 + v4418)
  t402 = (v4433 + v4442)
  t403 = (v4455 + 0x1d6c0069)
  t404 = extract<31:24>(v4464)
  t405 = extract<23:16>(v4464)
  t406 = extract<15:8>(v4464)
  t407 = extract<7:0>(v4464)
  t408 = extract<63:56>(v5057)
  t409 = extract<55:48>(v5057)
  t410 = extract<47:40>(v5057)
  t411 = extract<39:32>(v5057)
  t412 = extract<31:24>(v5057)
  t413 = extract<23:16>(v5057)
  t414 = extract<15:8>(v5057)
  t415 = (v5152 - v5159)
  t416 = (extract<31:0>(v5171) & extract<31:0>(v5099))
  t417 = extract<63:56>(v5174)
  t418 = extract<55:48>(v5174)
  t419 = extract<47:40>(v5174)
  t420 = extract<39:32>(v5174)
  t421 = extract<31:24>(v5173)
  t422 = extract<23:16>(v5173)
  t423 = extract<15:8>(v5173)
  t424 = (extract<31:0>(v5515) & 0x1)
  t425 = extract<63:56>(v5518)
  t426 = extract<55:48>(v5518)
  t427 = extract<47:40>(v5518)
  t428 = extract<39:32>(v5518)
  t429 = extract<31:24>(v5517)
  t430 = extract<23:16>(v5517)
  t431 = extract<15:8>(v5517)
  t432 = (0xee & v5173)
  t433 = (v6406 | v5517)
  t434 = (0xee & v6416)
  t435 = (0xee & v6426)
  t436 = (v6443 & 0x1)
  t437 = extract<63:56>(v6636)
  t438 = extract<55:48>(v6636)
  t439 = extract<47:40>(v6636)
  t440 = extract<39:32>(v6636)
  t441 = extract<31:24>(v6636)
  t442 = extract<23:16>(v6636)
  t443 = extract<15:8>(v6636)
  t444 = extract<63:56>(v6482)
  t445 = extract<55:48>(v6482)
  t446 = extract<47:40>(v6482)
  t447 = extract<39:32>(v6482)
  t448 = extract<31:24>(v6482)
  t449 = extract<23:16>(v6482)
  t450 = extract<15:8>(v6482)
  t451 = extract<63:56>(v6996)
  t452 = extract<55:48>(v6996)
  t453 = extract<47:40>(v6996)
  t454 = extract<39:32>(v6996)
  t455 = extract<31:24>(v6996)
  t456 = extract<23:16>(v6996)
  t457 = extract<15:8>(v6996)
  t458 = extract<63:56>(v7317)
  t459 = extract<55:48>(v7317)
  t460 = extract<47:40>(v7317)
  t461 = extract<39:32>(v7317)
  t462 = extract<31:24>(v7317)
  t463 = extract<23:16>(v7317)
  t464 = extract<15:8>(v7317)
  t465 = extract<63:56>(v7564)
  t466 = extract<55:48>(v7564)
  t467 = extract<47:40>(v7564)
  t468 = extract<39:32>(v7564)
  t469 = extract<31:24>(v7564)
  t470 = extract<23:16>(v7564)
  t471 = extract<15:8>(v7564)
  t472 = extract<63:56>(v7905)
  t473 = extract<55:48>(v7905)
  t474 = extract<47:40>(v7905)
  t475 = extract<39:32>(v7905)
  t476 = extract<31:24>(v7905)
  t477 = extract<23:16>(v7905)
  t478 = extract<15:8>(v7905)
  t479 = extract<63:56>(v7944)
  t480 = extract<55:48>(v7944)
  t481 = extract<47:40>(v7944)
  t482 = extract<39:32>(v7944)
  t483 = extract<31:24>(v7944)
  t484 = extract<23:16>(v7944)
  t485 = extract<15:8>(v7944)
  t486 = extract<63:56>(v8145)
  t487 = extract<55:48>(v8145)
  t488 = extract<47:40>(v8145)
  t489 = extract<39:32>(v8145)
  t490 = extract<31:24>(v8145)
  t491 = extract<23:16>(v8145)
  t492 = extract<15:8>(v8145)
  t493 = extract<63:56>(v8121)
  t494 = extract<55:48>(v8121)
  t495 = extract<47:40>(v8121)
  t496 = extract<39:32>(v8121)
  t497 = extract<31:24>(v8121)
  t498 = extract<23:16>(v8121)
  t499 = extract<15:8>(v8121)
  t500 = extract<63:56>(v8143)
  t501 = extract<55:48>(v8143)
  t502 = extract<47:40>(v8143)
  t503 = extract<39:32>(v8143)
  t504 = extract<31:24>(v8143)
  t505 = extract<23:16>(v8143)
  t506 = extract<15:8>(v8143)
  t507 = extract<63:56>(v8129)
  t508 = extract<55:48>(v8129)
  t509 = extract<47:40>(v8129)
  t510 = extract<39:32>(v8129)
  t511 = extract<31:24>(v8129)
  t512 = extract<23:16>(v8129)
  t513 = extract<15:8>(v8129)
  t514 = extract<63:56>(v8161)
  t515 = extract<55:48>(v8161)
  t516 = extract<47:40>(v8161)
  t517 = extract<39:32>(v8161)
  t518 = extract<31:24>(v8161)
  t519 = extract<23:16>(v8161)
  t520 = extract<15:8>(v8161)
  t521 = extract<63:56>(v8151)
  t522 = extract<55:48>(v8151)
  t523 = extract<47:40>(v8151)
  t524 = extract<39:32>(v8151)
  t525 = extract<31:24>(v8151)
  t526 = extract<23:16>(v8151)
  t527 = extract<15:8>(v8151)
  t528 = extract<63:56>(v8159)
  t529 = extract<55:48>(v8159)
  t530 = extract<47:40>(v8159)
  t531 = extract<39:32>(v8159)
  t532 = extract<31:24>(v8159)
  t533 = extract<23:16>(v8159)
  t534 = extract<15:8>(v8159)
  t535 = extract<63:56>(v8165)
  t536 = extract<55:48>(v8165)
  t537 = extract<47:40>(v8165)
  t538 = extract<39:32>(v8165)
  t539 = extract<31:24>(v8165)
  t540 = extract<23:16>(v8165)
  t541 = extract<15:8>(v8165)
  t542 = extract<7:0>(v8466)
  t543 = (0x2 * extract<7:0>(v8466))
  t544 = (0x3 * extract<7:0>(v8466))
  t545 = (0x4 * extract<7:0>(v8466))
  t546 = (0x5 * extract<7:0>(v8466))
  t547 = (0x6 * extract<7:0>(v8466))
  t548 = (0x7 * extract<7:0>(v8466))
  t549 = (0x8 * extract<7:0>(v8466))
  t550 = (0x9 * extract<7:0>(v8466))
  t551 = (0xa * extract<7:0>(v8466))
  t552 = (0xb * extract<7:0>(v8466))
  t553 = (0xc * extract<7:0>(v8466))
  t554 = (0xd * extract<7:0>(v8466))
  t555 = (0xe * extract<7:0>(v8466))
  t556 = (0xf * extract<7:0>(v8466))
  t557 = (0x10 * extract<7:0>(v8466))
  t558 = (0x11 * extract<7:0>(v8466))
  t559 = (0x12 * extract<7:0>(v8466))
  t560 = (0x13 * extract<7:0>(v8466))
  t561 = (0x14 * extract<7:0>(v8466))
  t562 = (0x15 * extract<7:0>(v8466))
  t563 = (0x16 * extract<7:0>(v8466))
  t564 = (0x17 * extract<7:0>(v8466))
  t565 = (0x18 * extract<7:0>(v8466))
  t566 = (0x19 * extract<7:0>(v8466))
  t567 = (0x1a * extract<7:0>(v8466))
  t568 = (0x1b * extract<7:0>(v8466))
  t569 = (0x1c * extract<7:0>(v8466))
  t570 = (0x1d * extract<7:0>(v8466))
  t571 = (0x1e * extract<7:0>(v8466))
  t572 = (0x1f * extract<7:0>(v8466))
  t573 = (0x20 * extract<7:0>(v8466))
  t574 = (0x21 * extract<7:0>(v8466))
  t575 = (0x22 * extract<7:0>(v8466))
  t576 = (0x23 * extract<7:0>(v8466))
  t577 = (0x24 * extract<7:0>(v8466))
  t578 = (0x25 * extract<7:0>(v8466))
  t579 = (0x26 * extract<7:0>(v8466))
  t580 = (0x27 * extract<7:0>(v8466))
  t581 = (0x28 * extract<7:0>(v8466))
  t582 = (0x29 * extract<7:0>(v8466))
  t583 = (0x2a * extract<7:0>(v8466))
  t584 = (0x2b * extract<7:0>(v8466))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d4ff3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141008081: mov rbp, rsp
    rbp = v2770;

    // 0x14100808b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141008093: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14100809c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410080a8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410080b4: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1410080bc: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x141008140: imul rdi, rdx
    rdi = v2877;

    // 0x141008144: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141008156: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141008165: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141008174: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141008180: mov edx, dword ptr [r12 + 0x158]
    rdx = t1;

    // 0x141008188: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14100820b: mov r15, rdi
    r15 = v3154;

    // 0x141008225: imul r11, r13
    r11 = v3137;

    // 0x141008252: add r15, rbx
    r15 = v3217;

    // 0x141008255: mov r9, r10
    r9 = v2946;

    // 0x141008258: imul r15, r10
    r15 = v3259;

    // 0x141008282: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2916;

    // 0x141008286: imul r14, rcx
    r14 = v3300;

    // 0x1410082d6: mov r8, qword ptr [rbp - 0x10]
    r8 = v2977;

    // 0x1410082dd: mov r15, rdi
    r15 = v3400;

    // 0x1410082f4: imul r11, r13
    r11 = v3381;

    // 0x14100830f: add rbx, r12
    rbx = v3461;

    // 0x141008312: imul rbx, r10
    rbx = v3473;

    // 0x14100833c: imul r15, rcx
    r15 = v3512;

    // 0x14100834d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3032;

    // 0x14100838c: mov r14, rdi
    r14 = v3400;

    // 0x14100839f: imul r10, r13
    r10 = v3591;

    // 0x1410083ba: add r11, r15
    r11 = v3650;

    // 0x1410083bd: imul r11, r9
    r11 = v3662;

    // 0x1410083e7: imul r14, rcx
    r14 = v3701;

    // 0x14100840b: mov r14, r8
    r14 = v3739;

    // 0x14100841b: mov rbx, r8
    rbx = v3767;

    // 0x141008459: mov r15, r14
    r15 = v3763;

    // 0x141008477: mov r11, rbx
    r11 = v3775;

    // 0x14100847a: imul r11, r13
    r11 = v3877;

    // 0x14100847e: mov rbx, r8
    rbx = v3807;

    // 0x141008484: imul rbx, r9
    rbx = v3885;

    // 0x1410084a8: imul r14, rcx
    r14 = v3905;

    // 0x1410084f4: mov r15, rdi
    r15 = v3400;

    // 0x141008507: imul r10, r13
    r10 = v4003;

    // 0x141008522: add rbx, r12
    rbx = v4062;

    // 0x141008525: imul rbx, r9
    rbx = v4074;

    // 0x141008549: mov r12, qword ptr [rbp - 0x10]
    r12 = v2977;

    // 0x141008553: imul r15, rcx
    r15 = v4113;

    // 0x14100859f: mov r14, rdi
    r14 = v3400;

    // 0x1410085b2: imul r10, r13
    r10 = v4192;

    // 0x1410085cd: add r11, r15
    r11 = v4251;

    // 0x1410085d0: imul r11, r9
    r11 = v4263;

    // 0x1410085d4: mov r15, r9
    r15 = v3267;

    // 0x1410085fa: mov r9, r12
    r9 = v4121;

    // 0x141008600: imul r14, rcx
    r14 = v4304;

    // 0x14100860f: sub edx, ebx
    rdx = t2;

    // 0x141008611: add edx, 0xe293ff97
    rdx = t3;

    // 0x141008617: mov r11d, edx
    r11 = t3;

    // 0x14100861a: imul r11d, r13d
    r11 = t3;

    // 0x14100862b: sub r14d, r11d
    r14 = t4;

    // 0x141008631: add r11d, ebx
    r11 = t5;

    // 0x141008634: add r14d, 0xeb71c0ab
    r14 = t6;

    // 0x14100863b: mov rbx, r15
    rbx = v4275;

    // 0x14100863e: imul r14d, ebx
    r14 = t6;

    // 0x141008642: sub edx, r14d
    rdx = t7;

    // 0x141008645: add r11d, r14d
    r11 = t8;

    // 0x141008648: imul edx, ecx
    rdx = t7;

    // 0x14100864b: add edx, r11d
    rdx = t9;

    // 0x14100864e: add edx, 0x1d6c0069
    rdx = t10;

    // 0x1410086ad: imul r12, r13
    r12 = v4510;

    // 0x1410086c4: add rdx, r11
    rdx = v4571;

    // 0x1410086c7: imul rdx, r15
    rdx = v4579;

    // 0x1410086f1: mov r8, rcx
    r8 = v3324;

    // 0x1410086f4: imul rdi, rcx
    rdi = v4618;

    // 0x141008725: imul rcx, r13
    rcx = v4684;

    // 0x141008749: imul rsi, r15
    rsi = v4723;

    // 0x141008781: imul rdi, r8
    rdi = v4762;

    // 0x141008796: mov r15, qword ptr [rbp - 0x70]
    r15 = v2831;

    // 0x14100879a: mov rdi, r15
    rdi = v4821;

    // 0x14100879d: xor rdi, rdx
    rdi = t11;

    // 0x1410087a0: imul rdi, rdx
    rdi = t12;

    // 0x1410087a4: mov rcx, rdi
    rcx = v4832;

    // 0x1410087a7: shr rcx, 0x3c
    rcx = t13;

    // 0x1410087ab: mov rsi, rdi
    rsi = v4832;

    // 0x1410087ae: shr rsi, 0x20
    rsi = t14;

    // 0x1410087b2: shr rsi, cl
    rsi = t15;

    // 0x1410087b5: xor rsi, rdi
    rsi = t16;

    // 0x1410087c2: mov r10, r15
    r10 = v4821;

    // 0x1410087c5: xor r10, rdi
    r10 = t17;

    // 0x1410087c8: imul r10, rdi
    r10 = t18;

    // 0x1410087cc: mov rcx, r10
    rcx = v4879;

    // 0x1410087cf: shr rcx, 0x3c
    rcx = t19;

    // 0x1410087d3: mov r8, r10
    r8 = v4879;

    // 0x1410087d6: shr r8, 0x20
    r8 = t20;

    // 0x1410087da: shr r8, cl
    r8 = t21;

    // 0x1410087dd: imul rsi, rdx
    rsi = t22;

    // 0x1410087e1: xor r8, r10
    r8 = t23;

    // 0x1410087e4: imul r8, rdi
    r8 = t24;

    // 0x1410087f2: mov rdi, r15
    rdi = v4821;

    // 0x1410087f5: xor rdi, rdx
    rdi = t25;

    // 0x1410087f8: imul rdi, rdx
    rdi = t26;

    // 0x1410087fc: mov rcx, rdi
    rcx = v4934;

    // 0x1410087ff: shr rcx, 0x3c
    rcx = t27;

    // 0x141008803: mov r11, rdi
    r11 = v4934;

    // 0x141008806: shr r11, 0x20
    r11 = t28;

    // 0x14100880a: shr r11, cl
    r11 = t29;

    // 0x14100880d: xor r11, rdi
    r11 = t30;

    // 0x141008810: imul r11, rdx
    r11 = t31;

    // 0x141008814: xor r11, rsi
    r11 = t32;

    // 0x141008821: xor r10, r11
    r10 = t33;

    // 0x14100882e: mov rdi, r15
    rdi = v4821;

    // 0x141008831: xor rdi, rdx
    rdi = t34;

    // 0x141008834: imul rdi, rdx
    rdi = t35;

    // 0x141008838: mov rcx, rdi
    rcx = v5001;

    // 0x14100883b: shr rcx, 0x3c
    rcx = t36;

    // 0x14100883f: mov r11, rdi
    r11 = v5001;

    // 0x141008842: shr r11, 0x20
    r11 = t37;

    // 0x141008846: shr r11, cl
    r11 = t38;

    // 0x141008849: xor r11, rdi
    r11 = t39;

    // 0x14100884c: imul r11, rdx
    r11 = t40;

    // 0x141008850: xor r11, rsi
    r11 = t41;

    // 0x14100885d: xor rcx, r11
    rcx = t42;

    // 0x141008860: xor r8, rsi
    r8 = t43;

    // 0x141008874: add rdx, r8
    rdx = t44;

    // 0x141008879: or rcx, r10
    rcx = t45;

    // 0x14100887c: sete dil
    rdi = t46;

    // 0x14100888a: mov r11, r15
    r11 = v4821;

    // 0x14100888d: xor r11, r10
    r11 = t47;

    // 0x141008890: imul r11, r10
    r11 = t48;

    // 0x141008894: mov rcx, r11
    rcx = v5112;

    // 0x141008897: shr rcx, 0x3c
    rcx = t49;

    // 0x14100889b: mov r14, r11
    r14 = v5112;

    // 0x14100889e: shr r14, 0x20
    r14 = t50;

    // 0x1410088a2: shr r14, cl
    r14 = t51;

    // 0x1410088a5: xor r14, r11
    r14 = t52;

    // 0x1410088a8: imul r14, r10
    r14 = t53;

    // 0x1410088ac: xor r14, rsi
    r14 = t54;

    // 0x1410088c1: sete cl
    rcx = t55;

    // 0x1410088c4: and ecx, edi
    rcx = t56;

    // 0x1410088c6: mov r8, rcx
    r8 = v5174;

    // 0x1410088d7: mov r10, r15
    r10 = v4821;

    // 0x1410088da: xor r10, rdi
    r10 = t57;

    // 0x1410088dd: imul r10, rdi
    r10 = t58;

    // 0x1410088e1: mov rcx, r10
    rcx = v5205;

    // 0x1410088e4: shr rcx, 0x3c
    rcx = t59;

    // 0x1410088e8: mov rsi, r10
    rsi = v5205;

    // 0x1410088eb: shr rsi, 0x20
    rsi = t60;

    // 0x1410088ef: shr rsi, cl
    rsi = t61;

    // 0x1410088f2: xor rsi, r10
    rsi = t62;

    // 0x1410088ff: mov r14, r15
    r14 = v4821;

    // 0x141008902: xor r14, r11
    r14 = t63;

    // 0x141008905: imul r14, r11
    r14 = t64;

    // 0x141008909: mov rcx, r14
    rcx = v5252;

    // 0x14100890c: shr rcx, 0x3c
    rcx = t65;

    // 0x141008910: mov r10, r14
    r10 = v5252;

    // 0x141008913: shr r10, 0x20
    r10 = t66;

    // 0x141008917: shr r10, cl
    r10 = t67;

    // 0x14100891a: imul rsi, rdi
    rsi = t68;

    // 0x14100891e: xor r10, r14
    r10 = t69;

    // 0x141008921: imul r10, r11
    r10 = t70;

    // 0x141008925: xor r10, rsi
    r10 = t71;

    // 0x141008932: mov r11, r15
    r11 = v4821;

    // 0x141008935: xor r11, rdi
    r11 = t72;

    // 0x141008938: imul r11, rdi
    r11 = t73;

    // 0x14100893c: mov rcx, r11
    rcx = v5314;

    // 0x14100893f: shr rcx, 0x3c
    rcx = t74;

    // 0x141008943: mov r14, r11
    r14 = v5314;

    // 0x141008946: shr r14, 0x20
    r14 = t75;

    // 0x14100894a: shr r14, cl
    r14 = t76;

    // 0x141008957: xor rcx, r10
    rcx = t77;

    // 0x14100895a: xor r14, r11
    r14 = t78;

    // 0x14100895d: imul r14, rdi
    r14 = t79;

    // 0x141008961: xor r14, rsi
    r14 = t80;

    // 0x14100896e: xor r10, r14
    r10 = t81;

    // 0x141008971: or r10, rcx
    r10 = t82;

    // 0x14100897e: mov r11, r15
    r11 = v4821;

    // 0x141008981: xor r11, rdi
    r11 = t83;

    // 0x141008984: imul r11, rdi
    r11 = t84;

    // 0x141008988: mov rcx, r11
    rcx = v5397;

    // 0x14100898b: shr rcx, 0x3c
    rcx = t85;

    // 0x14100898f: mov r14, r11
    r14 = v5397;

    // 0x141008992: shr r14, 0x20
    r14 = t86;

    // 0x141008996: shr r14, cl
    r14 = t87;

    // 0x141008999: xor r14, r11
    r14 = t88;

    // 0x14100899c: imul r14, rdi
    r14 = t89;

    // 0x1410089a0: xor r14, rsi
    r14 = t90;

    // 0x1410089ad: xor rcx, r14
    rcx = t91;

    // 0x1410089b0: imul rdx, r8
    rdx = t92;

    // 0x1410089c1: mov r14, rax
    r14 = v2846;

    // 0x1410089d5: sub rdi, rdx
    rdi = t93;

    // 0x1410089d8: imul rdi, r8
    rdi = v5494;

    // 0x1410089dc: or rcx, r10
    rcx = t94;

    // 0x1410089e4: sete al
    rax = t95;

    // 0x1410089e7: and eax, r13d
    rax = t96;

    // 0x1410089f8: mov r8, r15
    r8 = v4821;

    // 0x1410089fb: xor r8, r10
    r8 = t97;

    // 0x1410089fe: imul r8, r10
    r8 = t98;

    // 0x141008a02: mov rcx, r8
    rcx = v5547;

    // 0x141008a05: shr rcx, 0x3c
    rcx = t99;

    // 0x141008a09: mov r11, r8
    r11 = v5547;

    // 0x141008a0c: shr r11, 0x20
    r11 = t100;

    // 0x141008a10: shr r11, cl
    r11 = t101;

    // 0x141008a13: xor r11, r8
    r11 = t102;

    // 0x141008a16: imul r11, r10
    r11 = t103;

    // 0x141008a1a: xor r11, rsi
    r11 = t104;

    // 0x141008a1d: add rdi, rdx
    rdi = t105;

    // 0x141008a20: sub r11, rdi
    r11 = t106;

    // 0x141008a2d: add r13, r11
    r13 = t107;

    // 0x141008a30: imul r13, rax
    r13 = t108;

    // 0x141008a3e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3063;

    // 0x141008a42: mov rsi, r8
    rsi = v5626;

    // 0x141008a45: xor rsi, rdx
    rsi = v5624;

    // 0x141008a4c: mov rcx, rsi
    rcx = v5637;

    // 0x141008a53: mov rax, rsi
    rax = v5637;

    // 0x141008a5a: shr rax, cl
    rax = v5652;

    // 0x141008a5d: add r13, rdi
    r13 = t109;

    // 0x141008a71: mov rsi, r8
    rsi = v5626;

    // 0x141008a74: xor rsi, rdx
    rsi = v5685;

    // 0x141008a7b: mov rcx, rsi
    rcx = v5696;

    // 0x141008a82: mov rdi, rsi
    rdi = v5696;

    // 0x141008aad: mov rdi, r8
    rdi = v5626;

    // 0x141008ab0: xor rdi, rsi
    rdi = v5752;

    // 0x141008ab7: mov rcx, rdi
    rcx = v5763;

    // 0x141008abe: mov r10, rdi
    r10 = v5763;

    // 0x141008ae9: xor r8, rdi
    r8 = v5819;

    // 0x141008af0: mov rcx, r8
    rcx = v5828;

    // 0x141008af7: mov r10, r8
    r10 = v5828;

    // 0x141008b1b: mov rdx, rbx
    rdx = v4427;

    // 0x141008b20: mov r11, r14
    r11 = v5472;

    // 0x141008b34: sub rbx, r13
    rbx = t110;

    // 0x141008b3e: imul rbx, rcx
    rbx = v5917;

    // 0x141008b52: mov rcx, rax
    rcx = v5960;

    // 0x141008b59: lea rax, [rbx + r13]
    rax = t111;

    // 0x141008b67: sub r15, rax
    r15 = t112;

    // 0x141008b6a: neg rax
    rax = t113;

    // 0x141008b6d: add r15, 0x91a80
    r15 = t114;

    // 0x141008b78: sub rax, r15
    rax = v5992;

    // 0x141008b85: add r14, rax
    r14 = t115;

    // 0x141008b92: mov r9, qword ptr [rbp - 0x80]
    r9 = v3340;

    // 0x141008b96: mov rsi, r9
    rsi = v6032;

    // 0x141008b99: xor rsi, r10
    rsi = v6030;

    // 0x141008ba0: mov rcx, rsi
    rcx = v6043;

    // 0x141008ba7: mov rax, rsi
    rax = v6043;

    // 0x141008bbe: mov rsi, r9
    rsi = v6032;

    // 0x141008bc1: xor rsi, rdx
    rsi = v6079;

    // 0x141008bc8: mov rcx, rsi
    rcx = v6090;

    // 0x141008bcf: mov r8, rsi
    r8 = v6090;

    // 0x141008be7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2916;

    // 0x141008bf4: imul r14, rcx
    r14 = v6022;

    // 0x141008c18: mov rsi, r9
    rsi = v6032;

    // 0x141008c1b: xor rsi, rax
    rsi = v6188;

    // 0x141008c22: mov rcx, rsi
    rcx = v6199;

    // 0x141008c29: mov r10, rsi
    r10 = v6199;

    // 0x141008c5b: mov rax, r9
    rax = v6032;

    // 0x141008c5e: xor rax, rsi
    rax = v6272;

    // 0x141008c65: mov rcx, rax
    rcx = v6283;

    // 0x141008c6c: mov r10, rax
    r10 = v6283;

    // 0x141008c80: mov r11, qword ptr [rbp - 0x78]
    r11 = v4800;

    // 0x141008cab: mov rsi, rax
    rsi = v6366;

    // 0x141008cc1: mov r12, qword ptr [rbp - 0x20]
    r12 = v5174;

    // 0x141008cc5: and eax, r12d
    rax = t116;

    // 0x141008cc8: mov r11, qword ptr [rbp - 0x50]
    r11 = v5518;

    // 0x141008ccc: or eax, r11d
    rax = t117;

    // 0x141008cd2: and ecx, eax
    rcx = t118;

    // 0x141008cd4: or ecx, dword ptr [rbp - 0x10]
    rcx = t118;

    // 0x141008cda: and eax, ecx
    rax = t119;

    // 0x141008cdc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x141008ce0: sub rcx, r9
    rcx = v6451;

    // 0x141008ce3: and eax, 1
    rax = t120;

    // 0x141008ce6: mov r10, rsi
    r10 = v6373;

    // 0x141008ce9: or eax, r10d
    rax = t120;

    // 0x141008cec: imul rax, rcx
    rax = t121;

    // 0x141008cf0: add rax, r9
    rax = v6478;

    // 0x141008cfd: xor r9, rsi
    r9 = v6490;

    // 0x141008d04: mov rcx, r9
    rcx = v6499;

    // 0x141008d0b: mov rdi, r9
    rdi = v6499;

    // 0x141008d1f: sub rdi, r13
    rdi = t122;

    // 0x141008d22: sub rdi, rbx
    rdi = t123;

    // 0x141008d25: sub rdi, r15
    rdi = v6554;

    // 0x141008d28: sub rdi, r14
    rdi = t124;

    // 0x141008d35: add rdx, rdi
    rdx = t125;

    // 0x141008d38: add r13, qword ptr [rbp - 0x60]
    r13 = t126;

    // 0x141008d3c: add r13, rbx
    r13 = t127;

    // 0x141008d3f: add r13, r15
    r13 = v6596;

    // 0x141008d42: add r13, r14
    r13 = t128;

    // 0x141008d4f: add rcx, r13
    rcx = t129;

    // 0x141008d56: mov r13, r10
    r13 = v6469;

    // 0x141008d59: add rcx, rdx
    rcx = v6622;

    // 0x141008d60: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x141008d75: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5472;

    // 0x141008d7c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2844;

    // 0x141008d80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2818;

    // 0x141008d87: sub rcx, r14
    rcx = t130;

    // 0x141008d8a: sub rcx, rax
    rcx = t131;

    // 0x141008d97: add rdx, rcx
    rdx = t132;

    // 0x141008d9a: mov rdi, rdx
    rdi = v6712;

    // 0x141008d9d: imul rdi, r12
    rdi = t133;

    // 0x141008dae: mov rcx, rsi
    rcx = v6681;

    // 0x141008db1: lea rsi, [rax + rdi]
    rsi = t134;

    // 0x141008db5: sub r8, rsi
    r8 = t135;

    // 0x141008dc2: add r9, r8
    r9 = t136;

    // 0x141008dc5: mov r12, qword ptr [rbp - 0x58]
    r12 = v5474;

    // 0x141008dc9: imul r9, r12
    r9 = v6749;

    // 0x141008dcd: add rdi, r9
    rdi = t137;

    // 0x141008dd0: sub rdx, rdi
    rdx = t138;

    // 0x141008dd3: mov r10, rdx
    r10 = v6771;

    // 0x141008dd6: mov r15, r11
    r15 = v6414;

    // 0x141008dd9: imul r10, r11
    r10 = t139;

    // 0x141008dea: sub r8, rsi
    r8 = t140;

    // 0x141008ded: sub r8, r9
    r8 = t141;

    // 0x141008df0: sub r8, r10
    r8 = t142;

    // 0x141008dfd: add rbx, r8
    rbx = t143;

    // 0x141008e0d: sub r8, rsi
    r8 = t144;

    // 0x141008e10: sub r8, r9
    r8 = t145;

    // 0x141008e13: imul rbx, qword ptr [rbp - 0x30]
    rbx = v6822;

    // 0x141008e18: sub r8, r10
    r8 = t146;

    // 0x141008e1b: lea rsi, [r10 + rbx]
    rsi = t147;

    // 0x141008e1f: sub r8, rbx
    r8 = t148;

    // 0x141008e22: sub rdx, rsi
    rdx = t149;

    // 0x141008e25: mov r11, qword ptr [rbp - 0x10]
    r11 = v5960;

    // 0x141008e29: mov r9, r11
    r9 = v6885;

    // 0x141008e30: sub r8, r9
    r8 = v6869;

    // 0x141008e3d: add r10, r8
    r10 = t150;

    // 0x141008e43: add rax, rdi
    rax = t151;

    // 0x141008e46: add rax, rsi
    rax = t152;

    // 0x141008e49: sub rdx, r9
    rdx = v6877;

    // 0x141008e4c: add rax, r9
    rax = v6927;

    // 0x141008e4f: imul r10, qword ptr [rbp - 0x28]
    r10 = v6903;

    // 0x141008e54: sub rdx, r10
    rdx = t153;

    // 0x141008e57: add rax, r10
    rax = t154;

    // 0x141008e64: add rsi, rax
    rsi = t155;

    // 0x141008e6f: add rsi, rdx
    rsi = v6973;

    // 0x141008e72: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008e84: mov rdi, rcx
    rdi = v6735;

    // 0x141008e8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3006;

    // 0x141008e91: sub rcx, rdx
    rcx = t156;

    // 0x141008e9e: add rax, rcx
    rax = t157;

    // 0x141008ea1: mov rsi, rax
    rsi = v7040;

    // 0x141008ea4: mov r14, qword ptr [rbp - 0x20]
    r14 = v5174;

    // 0x141008ea8: imul rsi, r14
    rsi = t158;

    // 0x141008eb9: mov rcx, rdi
    rcx = v7019;

    // 0x141008ebc: add rdx, rsi
    rdx = t159;

    // 0x141008ebf: sub r8, rdx
    r8 = t160;

    // 0x141008ecc: add rdi, r8
    rdi = t161;

    // 0x141008ecf: imul rdi, r12
    rdi = v7085;

    // 0x141008ed3: add rsi, rdi
    rsi = t162;

    // 0x141008ed6: sub rax, rsi
    rax = t163;

    // 0x141008ed9: mov rsi, rax
    rsi = v7105;

    // 0x141008edc: imul rsi, r15
    rsi = t164;

    // 0x141008eed: sub r8, rdx
    r8 = t165;

    // 0x141008ef0: sub r8, rdi
    r8 = t166;

    // 0x141008ef3: sub r8, rsi
    r8 = t167;

    // 0x141008f00: add r9, r8
    r9 = t168;

    // 0x141008f10: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5925;

    // 0x141008f14: imul r9, rbx
    r9 = v7154;

    // 0x141008f18: sub r8, rdx
    r8 = t169;

    // 0x141008f1b: sub r8, rdi
    r8 = t170;

    // 0x141008f1e: sub r8, rsi
    r8 = t171;

    // 0x141008f21: add rsi, r9
    rsi = t172;

    // 0x141008f24: sub r8, r9
    r8 = t173;

    // 0x141008f27: sub rax, rsi
    rax = t174;

    // 0x141008f2a: mov r9, r11
    r9 = v6885;

    // 0x141008f31: sub r8, r9
    r8 = v7209;

    // 0x141008f3e: add r10, r8
    r10 = t175;

    // 0x141008f41: add rdi, rdx
    rdi = t176;

    // 0x141008f44: add rdi, rsi
    rdi = t177;

    // 0x141008f47: sub rax, r9
    rax = v7217;

    // 0x141008f4a: add rdi, r9
    rdi = v7257;

    // 0x141008f4d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6145;

    // 0x141008f51: imul r10, r11
    r10 = v7241;

    // 0x141008f55: sub rax, r10
    rax = t178;

    // 0x141008f58: add rdi, r10
    rdi = t179;

    // 0x141008f65: add rdx, rdi
    rdx = t180;

    // 0x141008f6c: add rdx, rax
    rdx = v7305;

    // 0x141008f6f: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008f7a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3019;

    // 0x141008f81: mov r13, qword ptr [rbp - 0x90]
    r13 = v3763;

    // 0x141008f98: mov rdx, r9
    rdx = v7352;

    // 0x141008f9b: imul rdx, r14
    rdx = t181;

    // 0x141008f9f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3767;

    // 0x141008fa6: mov rdi, rcx
    rdi = v7366;

    // 0x141008fa9: sub rdi, rdx
    rdi = t182;

    // 0x141008fac: imul rdi, r12
    rdi = v7370;

    // 0x141008fb0: mov r15, r12
    r15 = v6757;

    // 0x141008fb3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3807;

    // 0x141008fba: mov r8, r14
    r8 = v7384;

    // 0x141008fbd: sub r8, rdx
    r8 = t183;

    // 0x141008fc0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3858;

    // 0x141008fc7: mov rsi, r12
    rsi = v7396;

    // 0x141008fca: sub rsi, rdx
    rsi = t184;

    // 0x141008fcd: add rdx, rdi
    rdx = t185;

    // 0x141008fd0: sub r8, rdi
    r8 = t186;

    // 0x141008fd3: sub rsi, rdi
    rsi = t187;

    // 0x141008fd6: sub r9, rdx
    r9 = t188;

    // 0x141008fd9: mov rdi, r9
    rdi = v7432;

    // 0x141008fdc: mov r10, qword ptr [rbp - 0x50]
    r10 = v5518;

    // 0x141008fe0: imul rdi, r10
    rdi = t189;

    // 0x141008fe4: sub r8, rdi
    r8 = t190;

    // 0x141008fe7: imul r8, rbx
    r8 = v7448;

    // 0x141008feb: sub rsi, rdi
    rsi = t191;

    // 0x141008fee: add rdi, r8
    rdi = t192;

    // 0x141008ff1: sub rsi, r8
    rsi = t193;

    // 0x141008ff4: sub r9, rdi
    r9 = t194;

    // 0x141008ff7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3915;

    // 0x141008ffe: add rdx, r8
    rdx = t195;

    // 0x141009001: add rdx, rdi
    rdx = t196;

    // 0x141009004: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5960;

    // 0x14100900c: sub rsi, rdi
    rsi = v7476;

    // 0x14100900f: sub r9, rdi
    r9 = v7484;

    // 0x141009012: add rdx, rdi
    rdx = v7502;

    // 0x141009015: imul rsi, r11
    rsi = v7516;

    // 0x141009019: sub r9, rsi
    r9 = t197;

    // 0x14100901c: add rdx, rsi
    rdx = t198;

    // 0x141009024: add rdx, r9
    rdx = v7552;

    // 0x14100902e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3048;

    // 0x141009035: sub rbx, r13
    rbx = t199;

    // 0x141009042: add rbx, rax
    rbx = t200;

    // 0x141009045: mov rax, rbx
    rax = v7595;

    // 0x141009048: mov r13, qword ptr [rbp - 0x20]
    r13 = v5174;

    // 0x14100904c: imul rax, r13
    rax = t201;

    // 0x141009050: sub rcx, rax
    rcx = t202;

    // 0x141009053: imul rcx, r15
    rcx = v7611;

    // 0x141009057: mov rdi, r14
    rdi = v7384;

    // 0x14100905a: sub rdi, rax
    rdi = t203;

    // 0x14100905d: sub r12, rax
    r12 = t204;

    // 0x141009060: lea rsi, [rax + rcx]
    rsi = t205;

    // 0x141009064: mov rax, rdi
    rax = v7625;

    // 0x141009067: sub rax, rcx
    rax = t206;

    // 0x14100906a: sub r12, rcx
    r12 = t207;

    // 0x14100906d: sub rbx, rsi
    rbx = t208;

    // 0x141009070: mov rdx, rbx
    rdx = v7661;

    // 0x141009073: mov r9, r10
    r9 = v7442;

    // 0x141009076: imul rdx, r10
    rdx = t209;

    // 0x14100907a: sub rax, rdx
    rax = t210;

    // 0x14100907d: mov r10, qword ptr [rbp - 0x30]
    r10 = v5925;

    // 0x141009081: imul rax, r10
    rax = v7677;

    // 0x141009085: sub r12, rdx
    r12 = t211;

    // 0x141009088: add rdx, rax
    rdx = t212;

    // 0x14100908b: sub r12, rax
    r12 = t213;

    // 0x14100908e: mov rax, r12
    rax = v7707;

    // 0x141009091: mov r11, r8
    r11 = v7492;

    // 0x141009094: add r11, rsi
    r11 = t214;

    // 0x141009097: sub rbx, rdx
    rbx = t215;

    // 0x14100909a: add r11, rdx
    r11 = t216;

    // 0x14100909d: mov rdi, r13
    rdi = v7605;

    // 0x1410090aa: imul r15, r13
    r15 = t217;

    // 0x1410090b8: lea r14, [r15 + rcx]
    r14 = t218;

    // 0x1410090bc: imul r14, qword ptr [rbp - 0x58]
    r14 = v7753;

    // 0x1410090c1: sub r15, r14
    r15 = t219;

    // 0x1410090ce: add rdx, r15
    rdx = t220;

    // 0x1410090d1: imul rdx, r9
    rdx = t221;

    // 0x1410090d5: sub r15, rdx
    r15 = t222;

    // 0x1410090e2: add r8, r15
    r8 = t223;

    // 0x1410090e5: imul r8, r10
    r8 = v7791;

    // 0x1410090f3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5057;

    // 0x1410090fa: sub r9, rsi
    r9 = t224;

    // 0x1410090fd: mov r12, qword ptr [rbp - 0x10]
    r12 = v5960;

    // 0x14100910f: imul rdi, r10
    rdi = t225;

    // 0x141009113: sub r15, r8
    r15 = t226;

    // 0x141009116: add r10, r15
    r10 = t227;

    // 0x141009121: sub rax, r12
    rax = v7715;

    // 0x141009124: sub rbx, r12
    rbx = v7727;

    // 0x141009127: add r11, r12
    r11 = v7735;

    // 0x14100912a: mov r13, qword ptr [rbp - 0x28]
    r13 = v6145;

    // 0x14100912e: imul rax, r13
    rax = v7851;

    // 0x141009132: sub rbx, rax
    rbx = t228;

    // 0x141009135: mov r12, r11
    r12 = v7867;

    // 0x141009138: add r12, rax
    r12 = t229;

    // 0x14100913b: mov r11, qword ptr [rbp - 0x18]
    r11 = v6634;

    // 0x141009143: add r12, rbx
    r12 = v7891;

    // 0x141009146: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x141009151: add rsi, qword ptr [rbp - 0x60]
    rsi = t230;

    // 0x14100915f: add rbx, rsi
    rbx = t231;

    // 0x141009162: add rbx, r9
    rbx = v7936;

    // 0x14100916c: sub r15, r10
    r15 = v7827;

    // 0x141009179: add r9, r15
    r9 = t232;

    // 0x14100917c: imul r9, r13
    r9 = v7973;

    // 0x141009180: sub r15, r9
    r15 = t233;

    // 0x14100918d: add r15, rax
    r15 = t234;

    // 0x141009194: add rdi, qword ptr [rbp - 0x48]
    rdi = t235;

    // 0x141009198: add rdi, r14
    rdi = t236;

    // 0x14100919b: add rdi, rdx
    rdi = t237;

    // 0x14100919e: add rdi, r8
    rdi = t238;

    // 0x1410091a1: add rdi, r10
    rdi = v8031;

    // 0x1410091a4: add rdi, r9
    rdi = t239;

    // 0x1410091a7: add rdi, r15
    rdi = v8047;

    // 0x1410091aa: add rdi, qword ptr [rbp - 0x40]
    rdi = t240;

    // 0x1410091b8: add rax, rdi
    rax = t241;

    // 0x1410091bb: mov r12, rcx
    r12 = v7913;

    // 0x1410091c5: pop rbp
    rbp = v2057;

    // 0x14046443c: mov rsp, r12
    rsp = v8081;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6482;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6996;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7317;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7564;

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
    rdx = v7905;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8139;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8115;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8109;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t10;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3550;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8310;

    // 0x1401c0827: imul r8, rdx
    r8 = t242;

    // 0x1401c082b: mov r13, r8
    r13 = v8320;

    // 0x1401c082e: shr r13, 0x20
    r13 = t243;

    // 0x1401c0832: mov rcx, r8
    rcx = v8320;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t244;

    // 0x1401c0839: shr r13, cl
    r13 = t245;

    // 0x1401c083c: xor r13, r8
    r13 = t246;

    // 0x1401c083f: imul r13, rdx
    r13 = t247;

    // 0x1401c0843: xor r13, rbx
    r13 = t248;

    // 0x1401c0850: imul rcx, r13
    rcx = t249;

    // 0x1401c085e: xor r14, rcx
    r14 = t250;

    // 0x1401c0861: imul r14, rax
    r14 = t251;

    // 0x1401c086f: imul rax, r13
    rax = t252;

    // 0x1401c087a: neg rax
    rax = t253;

    // 0x1401c088b: imul rax, r13
    rax = t254;

    // 0x1401c0896: neg rax
    rax = t255;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t256;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t257;

    // 0x1401c08b8: xor rbp, rax
    rbp = t258;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8402;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t259;

    // 0x1401c08d0: sub rax, r12
    rax = t260;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8437;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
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
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048f51d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d5004: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d5015: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141008080: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14100808f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa5;
    *(uint8_t*)0x7fff001fedd6 = 0x7f;
    *(uint8_t*)0x7fff001fedd5 = 0xfe;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0x10;
    *(uint8_t*)0x7fff001fedd2 = 0xdd;
    *(uint8_t*)0x7fff001fedd1 = 0x53;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141008098: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t345;
    *(uint8_t*)0x7fff001fedf6 = t346;
    *(uint8_t*)0x7fff001fedf5 = t347;
    *(uint8_t*)0x7fff001fedf4 = t348;
    *(uint8_t*)0x7fff001fedf3 = t349;
    *(uint8_t*)0x7fff001fedf2 = t350;
    *(uint8_t*)0x7fff001fedf1 = t351;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1410080a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t352;
    *(uint8_t*)0x7fff001fed7e = t353;
    *(uint8_t*)0x7fff001fed7d = t354;
    *(uint8_t*)0x7fff001fed7c = t355;
    *(uint8_t*)0x7fff001fed7b = t356;
    *(uint8_t*)0x7fff001fed7a = t357;
    *(uint8_t*)0x7fff001fed79 = t358;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x1410080b0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t359;
    *(uint8_t*)0x7fff001fedc6 = t360;
    *(uint8_t*)0x7fff001fedc5 = t361;
    *(uint8_t*)0x7fff001fedc4 = t362;
    *(uint8_t*)0x7fff001fedc3 = t363;
    *(uint8_t*)0x7fff001fedc2 = t364;
    *(uint8_t*)0x7fff001fedc1 = t365;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x1410080f5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x39815059c03ea24f;

    // 0x1410080f8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141008108: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x39815059c03ea250;

    // 0x14100810f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x141008120: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5d3fba55c7c9fd1e;

    // 0x141008131: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5d3fba55c7c9fd1d;

    // 0x141008137: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14100814c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2977;

    // 0x14100815e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t366;
    *(uint8_t*)0x7fff001fed76 = t367;
    *(uint8_t*)0x7fff001fed75 = t368;
    *(uint8_t*)0x7fff001fed74 = t369;
    *(uint8_t*)0x7fff001fed73 = t370;
    *(uint8_t*)0x7fff001fed72 = t371;
    *(uint8_t*)0x7fff001fed71 = t372;
    *(uint64_t*)0x7fff001fed70 = v3006;

    // 0x14100816d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3019;

    // 0x14100817c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t373;
    *(uint8_t*)0x7fff001fee16 = t374;
    *(uint8_t*)0x7fff001fee15 = t375;
    *(uint8_t*)0x7fff001fee14 = t376;
    *(uint8_t*)0x7fff001fee13 = t377;
    *(uint8_t*)0x7fff001fee12 = t378;
    *(uint8_t*)0x7fff001fee11 = t379;
    *(uint64_t*)0x7fff001fee10 = v3032;

    // 0x141008180: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t380;

    // 0x141008190: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t381;
    *(uint8_t*)0x7fff001fed66 = t382;
    *(uint8_t*)0x7fff001fed65 = t383;
    *(uint8_t*)0x7fff001fed64 = t384;
    *(uint8_t*)0x7fff001fed63 = t385;
    *(uint8_t*)0x7fff001fed62 = t386;
    *(uint8_t*)0x7fff001fed61 = t387;
    *(uint64_t*)0x7fff001fed60 = v3048;

    // 0x1410081a4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x1410081bf: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xb2aa7647923b0e7b;

    // 0x1410081c2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1410081d3: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xb2aa7647923b0e7c;

    // 0x141008211: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x141008248: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14100829b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3340;

    // 0x1410082e3: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x141008351: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001ff03f = t388;
    *(uint8_t*)0x7fff001ff03e = t389;
    *(uint8_t*)0x7fff001ff03d = t390;
    *(uint8_t*)0x7fff001ff03c = t391;
    *(uint8_t*)0x7fff001ff03b = t392;
    *(uint8_t*)0x7fff001ff03a = t393;
    *(uint8_t*)0x7fff001ff039 = t394;
    *(uint64_t*)0x7fff001ff038 = v3550;

    // 0x14100841e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xed;
    *(uint8_t*)0x7fff001fed9e = 0x61;
    *(uint8_t*)0x7fff001fed9d = 0x31;
    *(uint8_t*)0x7fff001fed9c = 0xb2;
    *(uint8_t*)0x7fff001fed9b = 0xd7;
    *(uint8_t*)0x7fff001fed9a = 0x7e;
    *(uint8_t*)0x7fff001fed99 = 0x15;
    *(uint64_t*)0x7fff001fed98 = v3767;

    // 0x141008442: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x64;
    *(uint8_t*)0x7fff001fed96 = 0x82;
    *(uint8_t*)0x7fff001fed95 = 0xdb;
    *(uint8_t*)0x7fff001fed94 = 0x58;
    *(uint8_t*)0x7fff001fed93 = 0xc7;
    *(uint8_t*)0x7fff001fed92 = 0x10;
    *(uint8_t*)0x7fff001fed91 = 0x7f;
    *(uint64_t*)0x7fff001fed90 = v3807;

    // 0x14100845c: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x91;
    *(uint8_t*)0x7fff001feda6 = 0x18;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0xd5;
    *(uint8_t*)0x7fff001feda2 = 0xc;
    *(uint8_t*)0x7fff001feda1 = 0xde;
    *(uint64_t*)0x7fff001feda0 = v3763;

    // 0x141008470: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xc1;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x5f;
    *(uint8_t*)0x7fff001fed8c = 0x38;
    *(uint8_t*)0x7fff001fed8b = 0x7b;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xd4;
    *(uint64_t*)0x7fff001fed88 = v3858;

    // 0x14100849b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x3e;
    *(uint8_t*)0x7fff001fed86 = 0x5a;
    *(uint8_t*)0x7fff001fed85 = 0xa0;
    *(uint8_t*)0x7fff001fed84 = 0xc7;
    *(uint8_t*)0x7fff001fed83 = 0x84;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x2b;
    *(uint64_t*)0x7fff001fed80 = v3915;

    // 0x1410084b9: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3954;

    // 0x141008564: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3954;

    // 0x14100860f: sub edx, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x141008611: add edx, 0xe293ff97
    *(bytes<0>*)<sym> = t396;

    // 0x14100862b: sub r14d, r11d
    *(bytes<0>*)<sym> = t397;

    // 0x141008631: add r11d, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x141008634: add r14d, 0xeb71c0ab
    *(bytes<0>*)<sym> = t399;

    // 0x141008642: sub edx, r14d
    *(bytes<0>*)<sym> = t400;

    // 0x141008645: add r11d, r14d
    *(bytes<0>*)<sym> = t401;

    // 0x14100864b: add edx, r11d
    *(bytes<0>*)<sym> = t402;

    // 0x14100864e: add edx, 0x1d6c0069
    *(bytes<0>*)<sym> = t403;

    // 0x14100865e: mov dword ptr [r11 + r10], edx
    *(uint8_t*)0x7fff001ff023 = t404;
    *(uint8_t*)0x7fff001ff022 = t405;
    *(uint8_t*)0x7fff001ff021 = t406;
    *(uint8_t*)0x7fff001ff020 = t407;
    *(uint32_t*)0x7fff001ff020 = v4464;

    // 0x141008788: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0x7;
    *(uint64_t*)0x7fff001fedb8 = v4800;

    // 0x141008863: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t408;
    *(uint8_t*)0x7fff001fedae = t409;
    *(uint8_t*)0x7fff001fedad = t410;
    *(uint8_t*)0x7fff001fedac = t411;
    *(uint8_t*)0x7fff001fedab = t412;
    *(uint8_t*)0x7fff001fedaa = t413;
    *(uint8_t*)0x7fff001feda9 = t414;
    *(uint64_t*)0x7fff001feda8 = v5057;

    // 0x1410088b9: cmp r14, rcx
    *(bytes<0>*)<sym> = t415;

    // 0x1410088c4: and ecx, edi
    *(bytes<0>*)<sym> = t416;

    // 0x1410088c9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v5174;

    // 0x1410089ba: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0xee;

    // 0x1410089c7: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5474;

    // 0x1410089e7: and eax, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x1410089ea: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t425;
    *(uint8_t*)0x7fff001fede6 = t426;
    *(uint8_t*)0x7fff001fede5 = t427;
    *(uint8_t*)0x7fff001fede4 = t428;
    *(uint8_t*)0x7fff001fede3 = t429;
    *(uint8_t*)0x7fff001fede2 = t430;
    *(uint8_t*)0x7fff001fede1 = t431;
    *(uint64_t*)0x7fff001fede0 = v5518;

    // 0x141008b23: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xc4;
    *(uint8_t*)0x7fff001fedce = 0x31;
    *(uint8_t*)0x7fff001fedcd = 0x27;
    *(uint8_t*)0x7fff001fedcc = 0xa7;
    *(uint8_t*)0x7fff001fedcb = 0x61;
    *(uint8_t*)0x7fff001fedca = 0xde;
    *(uint8_t*)0x7fff001fedc9 = 0x46;
    *(uint64_t*)0x7fff001fedc8 = v5472;

    // 0x141008b3a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5925;

    // 0x141008b55: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5960;

    // 0x141008bf0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6145;

    // 0x141008c07: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x687ace4898e94a85;

    // 0x141008c4b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x674db9eeef05c315;

    // 0x141008c84: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6314;

    // 0x141008c9c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x92d720967abdc823;

    // 0x141008cc5: and eax, r12d
    *(bytes<0>*)<sym> = t432;

    // 0x141008ccc: or eax, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x141008cd2: and ecx, eax
    *(bytes<0>*)<sym> = t434;

    // 0x141008cda: and eax, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x141008ce3: and eax, 1
    *(bytes<0>*)<sym> = t436;

    // 0x141008d5c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t437;
    *(uint8_t*)0x7fff001fedf6 = t438;
    *(uint8_t*)0x7fff001fedf5 = t439;
    *(uint8_t*)0x7fff001fedf4 = t440;
    *(uint8_t*)0x7fff001fedf3 = t441;
    *(uint8_t*)0x7fff001fedf2 = t442;
    *(uint8_t*)0x7fff001fedf1 = t443;
    *(uint64_t*)0x7fff001fedf0 = v6636;

    // 0x141008d64: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t437;
    *(uint8_t*)0x7fff001fee46 = t438;
    *(uint8_t*)0x7fff001fee45 = t439;
    *(uint8_t*)0x7fff001fee44 = t440;
    *(uint8_t*)0x7fff001fee43 = t441;
    *(uint8_t*)0x7fff001fee42 = t442;
    *(uint8_t*)0x7fff001fee41 = t443;
    *(uint64_t*)0x7fff001fee40 = v6636;

    // 0x141008d67: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v6482;

    // 0x141008e67: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6634;

    // 0x141008e76: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
    *(uint64_t*)0x7fff001fee70 = v6996;

    // 0x141008f73: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v7317;

    // 0x141009027: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
    *(uint64_t*)0x7fff001fef30 = v7564;

    // 0x14100914a: mov qword ptr [rcx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
    *(uint64_t*)0x7fff001fefb0 = v7905;

    // 0x141009165: mov qword ptr [rcx + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t479;
    *(uint8_t*)0x7fff001fefde = t480;
    *(uint8_t*)0x7fff001fefdd = t481;
    *(uint8_t*)0x7fff001fefdc = t482;
    *(uint8_t*)0x7fff001fefdb = t483;
    *(uint8_t*)0x7fff001fefda = t484;
    *(uint8_t*)0x7fff001fefd9 = t485;
    *(uint64_t*)0x7fff001fefd8 = v7944;

    // 0x14046443f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x140464444;

    // 0x14046444c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x140464450;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t486;
    *(uint8_t*)0x7fff001feff6 = t487;
    *(uint8_t*)0x7fff001feff5 = t488;
    *(uint8_t*)0x7fff001feff4 = t489;
    *(uint8_t*)0x7fff001feff3 = t490;
    *(uint8_t*)0x7fff001feff2 = t491;
    *(uint8_t*)0x7fff001feff1 = t492;
    *(uint64_t*)0x7fff001feff0 = v8145;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t493;
    *(uint8_t*)0x7fff001fefee = t494;
    *(uint8_t*)0x7fff001fefed = t495;
    *(uint8_t*)0x7fff001fefec = t496;
    *(uint8_t*)0x7fff001fefeb = t497;
    *(uint8_t*)0x7fff001fefea = t498;
    *(uint8_t*)0x7fff001fefe9 = t499;
    *(uint64_t*)0x7fff001fefe8 = v8121;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v8143;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8119;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t507;
    *(uint8_t*)0x7fff001fefd6 = t508;
    *(uint8_t*)0x7fff001fefd5 = t509;
    *(uint8_t*)0x7fff001fefd4 = t510;
    *(uint8_t*)0x7fff001fefd3 = t511;
    *(uint8_t*)0x7fff001fefd2 = t512;
    *(uint8_t*)0x7fff001fefd1 = t513;
    *(uint64_t*)0x7fff001fefd0 = v8129;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t514;
    *(uint8_t*)0x7fff001fefce = t515;
    *(uint8_t*)0x7fff001fefcd = t516;
    *(uint8_t*)0x7fff001fefcc = t517;
    *(uint8_t*)0x7fff001fefcb = t518;
    *(uint8_t*)0x7fff001fefca = t519;
    *(uint8_t*)0x7fff001fefc9 = t520;
    *(uint64_t*)0x7fff001fefc8 = v8161;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t521;
    *(uint8_t*)0x7fff001fefc6 = t522;
    *(uint8_t*)0x7fff001fefc5 = t523;
    *(uint8_t*)0x7fff001fefc4 = t524;
    *(uint8_t*)0x7fff001fefc3 = t525;
    *(uint8_t*)0x7fff001fefc2 = t526;
    *(uint8_t*)0x7fff001fefc1 = t527;
    *(uint64_t*)0x7fff001fefc0 = v8151;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t528;
    *(uint8_t*)0x7fff001fefbe = t529;
    *(uint8_t*)0x7fff001fefbd = t530;
    *(uint8_t*)0x7fff001fefbc = t531;
    *(uint8_t*)0x7fff001fefbb = t532;
    *(uint8_t*)0x7fff001fefba = t533;
    *(uint8_t*)0x7fff001fefb9 = t534;
    *(uint64_t*)0x7fff001fefb8 = v8159;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t535;
    *(uint8_t*)0x7fff001fef16 = t536;
    *(uint8_t*)0x7fff001fef15 = t537;
    *(uint8_t*)0x7fff001fef14 = t538;
    *(uint8_t*)0x7fff001fef13 = t539;
    *(uint8_t*)0x7fff001fef12 = t540;
    *(uint8_t*)0x7fff001fef11 = t541;
    *(uint64_t*)0x7fff001fef10 = v8165;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t556;
    *(uint8_t*)0xc7ac146427047829 = t556;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t557;
    *(uint8_t*)0xc7ac146427047829 = t557;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t558;
    *(uint8_t*)0xc7ac146427047829 = t558;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t568;
    *(uint8_t*)0xc7ac146427047829 = t568;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t569;
    *(uint8_t*)0xc7ac146427047829 = t569;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t570;
    *(uint8_t*)0xc7ac146427047829 = t570;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t571;
    *(uint8_t*)0xc7ac146427047829 = t571;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t572;
    *(uint8_t*)0xc7ac146427047829 = t572;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t573;
    *(uint8_t*)0xc7ac146427047829 = t573;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t574;
    *(uint8_t*)0xc7ac146427047829 = t574;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t575;
    *(uint8_t*)0xc7ac146427047829 = t575;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t576;
    *(uint8_t*)0xc7ac146427047829 = t576;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t577;
    *(uint8_t*)0xc7ac146427047829 = t577;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t578;
    *(uint8_t*)0xc7ac146427047829 = t578;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t579;
    *(uint8_t*)0xc7ac146427047829 = t579;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t580;
    *(uint8_t*)0xc7ac146427047829 = t580;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t581;
    *(uint8_t*)0xc7ac146427047829 = t581;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t582;
    *(uint8_t*)0xc7ac146427047829 = t582;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t583;
    *(uint8_t*)0xc7ac146427047829 = t583;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t584;
    *(uint8_t*)0xc7ac146427047829 = t584;
```
