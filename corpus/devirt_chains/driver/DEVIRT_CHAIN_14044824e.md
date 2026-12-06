# Devirtualized pseudocode — chain driver_14044824e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044824e` |
| seed | `0x93c415ec1dd08b98` |
| insns_emulated | `4000` |
| expected_insns | `1119` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2567a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1708 |
| raw mem_writes | 5892 |
| stmts after lifting | 3480 |
| constant-only writes before fold | 2066 |
| constant-only writes after fold  | 2066 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1424 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.80 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2567c
```

## CSE common sub-expressions

```
    t1 = (v3378 + v2053)
    t2 = (v3496 - v3634)
    t3 = (v3761 + v3754)
    t4 = (v3769 - v3777)
    t5 = (v3789 + v3781)
    t6 = (v6655 ^ v6651)
    t7 = (v6657 * v6651)
    t8 = (v6668 >> 0x3c)
    t9 = (v6677 >> 0x20)
   t10 = (v6679 >> (zext<64>(extract<7:0>(v6670)) & 0x3f))
   t11 = (v6686 ^ v6664)
   t12 = (v6703 * v6651)
   t13 = (v6716 ^ v6714)
   t14 = (v6718 * v6714)
   t15 = (v6729 >> 0x3c)
   t16 = (v6738 >> 0x20)
   t17 = (v6740 >> (zext<64>(extract<7:0>(v6731)) & 0x3f))
   t18 = (v6747 ^ v6725)
   t19 = (v6754 * v6714)
   t20 = (v6710 ^ v6761)
   t21 = (v6772 ^ v6765)
   t22 = (v6783 ^ v6781)
   t23 = (v6785 * v6781)
   t24 = (v6796 >> 0x3c)
   t25 = (v6805 >> 0x20)
   t26 = (v6807 >> (zext<64>(extract<7:0>(v6798)) & 0x3f))
   t27 = (v6814 ^ v6792)
   t28 = (v6821 * v6781)
   t29 = (v6828 ^ v6761)
   t30 = (v6841 ^ v6839)
   t31 = (v6843 * v6839)
   t32 = (v6854 >> 0x3c)
   t33 = (v6863 >> 0x20)
   t34 = (v6865 >> (zext<64>(extract<7:0>(v6856)) & 0x3f))
   t35 = (v6879 ^ v6832)
   t36 = (v6881 | v6774)
   t37 = (v6872 ^ v6850)
   t38 = (v6895 * v6839)
   t39 = (v6902 ^ v6761)
   t40 = (v6913 ^ v6906)
   t41 = (v6915 | v6888)
   t42 = concat(0x0, ((v6968 == 1) ? 0x1 : 0x0))
   t43 = (v6983 ^ v6981)
   t44 = (v6985 * v6981)
   t45 = (v6996 >> 0x3c)
   t46 = (v7005 >> 0x20)
   t47 = (v7007 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
   t48 = (v7014 ^ v6992)
   t49 = (v7021 * v6981)
   t50 = (v7028 ^ v6761)
   t51 = (v7032 - v6228)
   t52 = (v7071 + v7063)
   t53 = (v7167 - v7139)
   t54 = (v7205 - v7163)
   t55 = (v7207 + v7147)
   t56 = (v7231 - v7260)
   t57 = (v7248 + v7260)
   t58 = (v7328 + v7320)
   t59 = (v7386 - v7388)
   t60 = (v7404 - v7388)
   t61 = (v7388 + v7400)
   t62 = (v7406 - v7400)
   t63 = (v7390 - v7400)
   t64 = zext<?>(v7487)
   t65 = zext<?>(v7495)
   t66 = zext<?>(v7508)
   t67 = zext<?>(v7519)
   t68 = zext<?>(v7522)
   t69 = zext<?>(v7530)
   t70 = zext<?>(v7538)
   t71 = (v7546 >> 0x18)
   t72 = zext<?>(v7555)
   t73 = zext<?>(v7558)
   t74 = zext<?>(v7575)
   t75 = zext<?>(v7578)
   t76 = concat(0x0, (((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v7620)
   t79 = zext<?>(v7631)
   t80 = zext<?>(v7639)
   t81 = zext<?>(v7648)
   t82 = zext<?>(v7657)
   t83 = (v7649 << 0x18)
   t84 = (v7539 | v7665)
   t85 = (v7485 >> 0x30)
   t86 = zext<?>(v7695)
   t87 = concat(0x0, (((~(v7712) & ~(v7716)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v7720)
   t89 = concat(0x0, ((v7741 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v7745)
   t91 = zext<?>(v7753)
   t92 = concat(0x0, (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7778)
   t94 = zext<?>(v7787)
   t95 = concat(0x0, ((v7808 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v7812)
   t97 = zext<?>(v7820)
   t98 = zext<?>(v7828)
   t99 = zext<?>(v7837)
  t100 = zext<?>(v7846)
  t101 = zext<?>(v7855)
  t102 = (v7864 & v7672)
  t103 = (v7856 << 0x30)
  t104 = (v7866 | v7873)
  t105 = concat(extract<63:8>(v7696), 0x1)
  t106 = concat(extract<63:8>(v7788), 0x90)
  t107 = concat(extract<63:8>(v7788), 0x91)
  t108 = concat(extract<63:8>(v7933), 0x1)
  t109 = (v7971 - v7880)
  t110 = (v7981 + v7880)
  t111 = (v8193 + v3706)
  t112 = (v8218 - v8216)
  t113 = (v8270 & 0xffffffffffffff00)
  t114 = (v8279 | v8272)
  t115 = (v8268 - v8281)
  t116 = -(v8281)
  t117 = (v8302 - v8296)
  t118 = (v8281 + v8296)
  t119 = (v8288 - v8296)
  t120 = zext<?>(v8605)
  t121 = zext<?>(v8608)
  t122 = (v8649 * v8609)
  t123 = (v8745 - v8664)
  t124 = (v8664 + v8785)
  t125 = (v8958 * v8609)
  t126 = (v8985 + v8993)
  t127 = (v9109 * v8609)
  t128 = (v9136 + v9144)
  t129 = (v9259 * v8609)
  t130 = (v9286 + v9294)
  t131 = concat(extract<63:8>(v8609), 0x0)
  t132 = (v10340 ^ v10336)
  t133 = (v10342 * v10336)
  t134 = (v10353 >> 0x3c)
  t135 = (v10362 >> 0x20)
  t136 = (v10364 >> (zext<64>(extract<7:0>(v10355)) & 0x3f))
  t137 = (v10371 ^ v10349)
  t138 = (v10396 * v10336)
  t139 = (v10409 ^ v10407)
  t140 = (v10411 * v10407)
  t141 = (v10422 >> 0x3c)
  t142 = (v10431 >> 0x20)
  t143 = (v10433 >> (zext<64>(extract<7:0>(v10424)) & 0x3f))
  t144 = (v10440 ^ v10418)
  t145 = (v10447 * v10407)
  t146 = (v10454 ^ v10403)
  t147 = (v10467 ^ v10465)
  t148 = (v10469 * v10465)
  t149 = (v10480 >> 0x3c)
  t150 = (v10489 >> 0x20)
  t151 = (v10491 >> (zext<64>(extract<7:0>(v10482)) & 0x3f))
  t152 = (v10505 ^ v10458)
  t153 = (v10498 ^ v10476)
  t154 = (v10514 * v10465)
  t155 = (v10521 ^ v10403)
  t156 = (v10532 ^ v10525)
  t157 = (v10534 | v10507)
  t158 = concat(extract<63:8>(v10573), ((v10578 == 1) ? 0x1 : 0x0))
  t159 = (v10584 ^ v10582)
  t160 = (v10588 * v10582)
  t161 = (v10599 >> 0x3c)
  t162 = (v10608 >> 0x20)
  t163 = (v10610 >> (zext<64>(extract<7:0>(v10601)) & 0x3f))
  t164 = concat(extract<63:8>(v10573), 0x0)
  t165 = (v10617 ^ v10595)
  t166 = (v10631 * v10582)
  t167 = (v10638 ^ v10403)
  t168 = concat(0x0, ((v10664 == 1) ? 0x1 : 0x0))
  t169 = (v10586 ^ v10668)
  t170 = (v10670 * v10668)
  t171 = (v10681 >> 0x3c)
  t172 = (v10690 >> 0x20)
  t173 = (v10692 >> (zext<64>(extract<7:0>(v10683)) & 0x3f))
  t174 = (v10699 ^ v10677)
  t175 = (v10717 * v10668)
  t176 = (v10724 ^ v10403)
  t177 = (v10772 + v10764)
  t178 = (v11068 - v11070)
  t179 = (v11147 & v11166)
  t180 = (v11193 >> 0x21)
  t181 = zext<?>(v11204)
  t182 = zext<?>(v11220)
  t183 = zext<?>(v11244)
  t184 = (v11245 << 0x21)
  t185 = zext<?>(v11284)
  t186 = zext<?>(v11294)
  t187 = (v11307 - v11277)
  t188 = zext<?>(v11345)
  t189 = zext<?>(v11348)
  t190 = zext<?>(v11356)
  t191 = (v11371 >> 0x17)
  t192 = zext<?>(v11380)
  t193 = zext<?>(v11383)
  t194 = zext<?>(v11400)
  t195 = zext<?>(v11403)
  t196 = concat(0x0, (((~(v11437) & ~(v11441)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v11455)
  t198 = zext<?>(v11471)
  t199 = zext<?>(v11480)
  t200 = (v11472 << 0x17)
  t201 = (v11136 >> 0x2e)
  t202 = zext<?>(v11518)
  t203 = concat(0x0, (((~(v11590) & ~(v11594)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v11639)
  t205 = zext<?>(v11648)
  t206 = concat(0x0, ((v11669 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v11673)
  t208 = zext<?>(v11681)
  t209 = zext<?>(v11689)
  t210 = zext<?>(v11698)
  t211 = zext<?>(v11715)
  t212 = (v11724 & v11495)
  t213 = (v11716 << 0x2e)
  t214 = (v11726 - v11277)
  t215 = (v11750 + v11733)
  t216 = (v11825 + v8581)
  t217 = (v11866 + v8777)
  t218 = (v12045 + v10728)
  t219 = (v12416 * v12414)
  t220 = (v12422 >> 0x20)
  t221 = (v12431 >> 0x3c)
  t222 = (v12424 >> (zext<64>(extract<7:0>(v12433)) & 0x3f))
  t223 = (v12440 ^ v12418)
  t224 = (v12449 * v12414)
  t225 = (v12456 ^ v12410)
  t226 = (v12481 * v12460)
  t227 = -(v12483)
  t228 = (v12499 * v12460)
  t229 = (v12505 ^ v12410)
  t230 = (v12507 ^ v12501)
  t231 = (v12521 * v12460)
  t232 = (v12527 - v12523)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2403)
  t297 = extract<55:48>(v2403)
  t298 = extract<47:40>(v2403)
  t299 = extract<39:32>(v2403)
  t300 = extract<31:24>(v2403)
  t301 = extract<23:16>(v2403)
  t302 = extract<15:8>(v2403)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v3386)
  t318 = extract<55:48>(v3386)
  t319 = extract<47:40>(v3386)
  t320 = extract<39:32>(v3386)
  t321 = extract<31:24>(v3386)
  t322 = extract<23:16>(v3386)
  t323 = extract<15:8>(v3386)
  t324 = extract<63:56>(v3418)
  t325 = extract<55:48>(v3418)
  t326 = extract<47:40>(v3418)
  t327 = extract<39:32>(v3418)
  t328 = extract<31:24>(v3418)
  t329 = extract<23:16>(v3418)
  t330 = extract<15:8>(v3418)
  t331 = extract<63:56>(v3431)
  t332 = extract<55:48>(v3431)
  t333 = extract<47:40>(v3431)
  t334 = extract<39:32>(v3431)
  t335 = extract<31:24>(v3431)
  t336 = extract<23:16>(v3431)
  t337 = extract<15:8>(v3431)
  t338 = extract<63:56>(v3444)
  t339 = extract<55:48>(v3444)
  t340 = extract<47:40>(v3444)
  t341 = extract<39:32>(v3444)
  t342 = extract<31:24>(v3444)
  t343 = extract<23:16>(v3444)
  t344 = extract<15:8>(v3444)
  t345 = extract<63:56>(v3457)
  t346 = extract<55:48>(v3457)
  t347 = extract<47:40>(v3457)
  t348 = extract<39:32>(v3457)
  t349 = extract<31:24>(v3457)
  t350 = extract<23:16>(v3457)
  t351 = extract<15:8>(v3457)
  t352 = extract<63:56>(v3470)
  t353 = extract<55:48>(v3470)
  t354 = extract<47:40>(v3470)
  t355 = extract<39:32>(v3470)
  t356 = extract<31:24>(v3470)
  t357 = extract<23:16>(v3470)
  t358 = extract<15:8>(v3470)
  t359 = extract<63:56>(v3483)
  t360 = extract<55:48>(v3483)
  t361 = extract<47:40>(v3483)
  t362 = extract<39:32>(v3483)
  t363 = extract<31:24>(v3483)
  t364 = extract<23:16>(v3483)
  t365 = extract<15:8>(v3483)
  t366 = extract<63:56>(v3498)
  t367 = extract<55:48>(v3498)
  t368 = extract<47:40>(v3498)
  t369 = extract<39:32>(v3498)
  t370 = extract<31:24>(v3498)
  t371 = extract<23:16>(v3498)
  t372 = extract<15:8>(v3498)
  t373 = extract<63:56>(v7462)
  t374 = extract<55:48>(v7462)
  t375 = extract<47:40>(v7462)
  t376 = extract<39:32>(v7462)
  t377 = extract<31:24>(v7462)
  t378 = extract<23:16>(v7462)
  t379 = extract<15:8>(v7462)
  t380 = (0xcaf09116 | extract<31:0>(v7485))
  t381 = (0xcaf09116 + extract<31:0>(v6653))
  t382 = (v7495 - v7487)
  t383 = extract<31:0>(v7485)
  t384 = (v7519 & 0xffffff)
  t385 = (v7495 & 0xffffff)
  t386 = (v7508 & 0xffffff)
  t387 = extract<31:0>(v7548)
  t388 = (v7555 & 0xffffff)
  t389 = extract<31:0>((v7568 + v7548))
  t390 = (extract<31:0>(v7548) | 0xca)
  t391 = (v7522 - v7530)
  t392 = (v7538 - v7530)
  t393 = (v7575 + extract<31:0>(v7601))
  t394 = (v7620 & 0xffffff)
  t395 = (v7620 - v7578)
  t396 = (v7639 - extract<31:0>(v7618))
  t397 = (0xffffff & v7648)
  t398 = extract<31:0>(v7686)
  t399 = (v7558 - v7631)
  t400 = (0xca + extract<31:0>(v7601))
  t401 = (v7720 & 0xffffff)
  t402 = (extract<31:0>(v7743) & extract<31:0>(v7601))
  t403 = (v7745 | extract<31:0>(v7718))
  t404 = (v7657 - v7631)
  t405 = (v7578 + extract<31:0>(v7618))
  t406 = -(v7778)
  t407 = (v7787 & 0xffffff)
  t408 = (extract<31:0>(v7810) & extract<31:0>(v7618))
  t409 = (v7812 | extract<31:0>(v7776))
  t410 = (v7820 + v7695)
  t411 = (v7837 + v7753)
  t412 = (v7846 - v7828)
  t413 = extract<63:56>(v7353)
  t414 = extract<55:48>(v7353)
  t415 = extract<47:40>(v7353)
  t416 = extract<39:32>(v7353)
  t417 = extract<31:24>(v7353)
  t418 = extract<23:16>(v7353)
  t419 = extract<15:8>(v7353)
  t420 = extract<63:56>(v7933)
  t421 = extract<55:48>(v7933)
  t422 = extract<47:40>(v7933)
  t423 = extract<39:32>(v7933)
  t424 = extract<31:24>(v7933)
  t425 = extract<23:16>(v7933)
  t426 = extract<15:8>(v7933)
  t427 = extract<63:56>(v7985)
  t428 = extract<55:48>(v7985)
  t429 = extract<47:40>(v7985)
  t430 = extract<39:32>(v7985)
  t431 = extract<31:24>(v7985)
  t432 = extract<23:16>(v7985)
  t433 = extract<15:8>(v7985)
  t434 = extract<63:56>(v8197)
  t435 = extract<55:48>(v8197)
  t436 = extract<47:40>(v8197)
  t437 = extract<39:32>(v8197)
  t438 = extract<31:24>(v8197)
  t439 = extract<23:16>(v8197)
  t440 = extract<15:8>(v8197)
  t441 = extract<63:56>(v8234)
  t442 = extract<55:48>(v8234)
  t443 = extract<47:40>(v8234)
  t444 = extract<39:32>(v8234)
  t445 = extract<31:24>(v8234)
  t446 = extract<23:16>(v8234)
  t447 = extract<15:8>(v8234)
  t448 = extract<63:56>(v8352)
  t449 = extract<55:48>(v8352)
  t450 = extract<47:40>(v8352)
  t451 = extract<39:32>(v8352)
  t452 = extract<31:24>(v8352)
  t453 = extract<23:16>(v8352)
  t454 = extract<15:8>(v8352)
  t455 = extract<63:56>(v8552)
  t456 = extract<55:48>(v8552)
  t457 = extract<47:40>(v8552)
  t458 = extract<39:32>(v8552)
  t459 = extract<31:24>(v8552)
  t460 = extract<23:16>(v8552)
  t461 = extract<15:8>(v8552)
  t462 = extract<63:56>(v8581)
  t463 = extract<55:48>(v8581)
  t464 = extract<47:40>(v8581)
  t465 = extract<39:32>(v8581)
  t466 = extract<31:24>(v8581)
  t467 = extract<23:16>(v8581)
  t468 = extract<15:8>(v8581)
  t469 = extract<31:0>(v8581)
  t470 = (v8605 >> 0x1f)
  t471 = extract<63:56>(v8838)
  t472 = extract<55:48>(v8838)
  t473 = extract<47:40>(v8838)
  t474 = extract<39:32>(v8838)
  t475 = extract<31:24>(v8838)
  t476 = extract<23:16>(v8838)
  t477 = extract<15:8>(v8838)
  t478 = extract<63:56>(v8851)
  t479 = extract<55:48>(v8851)
  t480 = extract<47:40>(v8851)
  t481 = extract<39:32>(v8851)
  t482 = extract<31:24>(v8851)
  t483 = extract<23:16>(v8851)
  t484 = extract<15:8>(v8851)
  t485 = extract<63:56>(v8864)
  t486 = extract<55:48>(v8864)
  t487 = extract<47:40>(v8864)
  t488 = extract<39:32>(v8864)
  t489 = extract<31:24>(v8864)
  t490 = extract<23:16>(v8864)
  t491 = extract<15:8>(v8864)
  t492 = extract<63:56>(v8877)
  t493 = extract<55:48>(v8877)
  t494 = extract<47:40>(v8877)
  t495 = extract<39:32>(v8877)
  t496 = extract<31:24>(v8877)
  t497 = extract<23:16>(v8877)
  t498 = extract<15:8>(v8877)
  t499 = extract<63:56>(v8892)
  t500 = extract<55:48>(v8892)
  t501 = extract<47:40>(v8892)
  t502 = extract<39:32>(v8892)
  t503 = extract<31:24>(v8892)
  t504 = extract<23:16>(v8892)
  t505 = extract<15:8>(v8892)
  t506 = extract<63:56>(v8905)
  t507 = extract<55:48>(v8905)
  t508 = extract<47:40>(v8905)
  t509 = extract<39:32>(v8905)
  t510 = extract<31:24>(v8905)
  t511 = extract<23:16>(v8905)
  t512 = extract<15:8>(v8905)
  t513 = (v10642 - v10649)
  t514 = extract<63:56>(v10728)
  t515 = extract<55:48>(v10728)
  t516 = extract<47:40>(v10728)
  t517 = extract<39:32>(v10728)
  t518 = extract<31:24>(v10728)
  t519 = extract<23:16>(v10728)
  t520 = extract<15:8>(v10728)
  t521 = extract<63:56>(v11115)
  t522 = extract<55:48>(v11115)
  t523 = extract<47:40>(v11115)
  t524 = extract<39:32>(v11115)
  t525 = extract<31:24>(v11115)
  t526 = extract<23:16>(v11115)
  t527 = extract<15:8>(v11115)
  t528 = extract<31:0>(v11195)
  t529 = (extract<31:0>(v11195) + zext<?>(v11214))
  t530 = (v11220 - (v11204 + zext<?>(v11238)))
  t531 = extract<31:0>(v11136)
  t532 = extract<63:56>(v11309)
  t533 = extract<55:48>(v11309)
  t534 = extract<47:40>(v11309)
  t535 = extract<39:32>(v11309)
  t536 = extract<31:24>(v11309)
  t537 = extract<23:16>(v11309)
  t538 = extract<15:8>(v11309)
  t539 = (v11345 & 0x7fffff)
  t540 = (v11294 & 0x7fffff)
  t541 = extract<31:0>(v11373)
  t542 = (v11380 & 0x7fffff)
  t543 = -(v11356)
  t544 = (v11400 & 0x7fffff)
  t545 = -(extract<31:0>(v11443))
  t546 = (0x7fffff & v11471)
  t547 = extract<31:0>(v11509)
  t548 = (v11480 - v11455)
  t549 = extract<63:56>(v11626)
  t550 = extract<55:48>(v11626)
  t551 = extract<47:40>(v11626)
  t552 = extract<39:32>(v11626)
  t553 = extract<31:24>(v11626)
  t554 = extract<23:16>(v11626)
  t555 = extract<15:8>(v11626)
  t556 = (v11403 + extract<31:0>(v11443))
  t557 = -(v11639)
  t558 = (v11648 & 0x7fffff)
  t559 = (extract<31:0>(v11671) & extract<31:0>(v11443))
  t560 = (v11673 | extract<31:0>(v11624))
  t561 = (v11681 + v11518)
  t562 = (v11698 - v11689)
  t563 = extract<63:56>(v11804)
  t564 = extract<55:48>(v11804)
  t565 = extract<47:40>(v11804)
  t566 = extract<39:32>(v11804)
  t567 = extract<31:24>(v11804)
  t568 = extract<23:16>(v11804)
  t569 = extract<15:8>(v11804)
  t570 = extract<63:56>(v11870)
  t571 = extract<55:48>(v11870)
  t572 = extract<47:40>(v11870)
  t573 = extract<39:32>(v11870)
  t574 = extract<31:24>(v11870)
  t575 = extract<23:16>(v11870)
  t576 = extract<15:8>(v11870)
  t577 = extract<63:56>(v12288)
  t578 = extract<55:48>(v12288)
  t579 = extract<47:40>(v12288)
  t580 = extract<39:32>(v12288)
  t581 = extract<31:24>(v12288)
  t582 = extract<23:16>(v12288)
  t583 = extract<15:8>(v12288)
  t584 = extract<63:56>(v12296)
  t585 = extract<55:48>(v12296)
  t586 = extract<47:40>(v12296)
  t587 = extract<39:32>(v12296)
  t588 = extract<31:24>(v12296)
  t589 = extract<23:16>(v12296)
  t590 = extract<15:8>(v12296)
  t591 = extract<63:56>(v12328)
  t592 = extract<55:48>(v12328)
  t593 = extract<47:40>(v12328)
  t594 = extract<39:32>(v12328)
  t595 = extract<31:24>(v12328)
  t596 = extract<23:16>(v12328)
  t597 = extract<15:8>(v12328)
  t598 = extract<63:56>(v12326)
  t599 = extract<55:48>(v12326)
  t600 = extract<47:40>(v12326)
  t601 = extract<39:32>(v12326)
  t602 = extract<31:24>(v12326)
  t603 = extract<23:16>(v12326)
  t604 = extract<15:8>(v12326)
  t605 = extract<7:0>(v12474)
  t606 = (0x2 * extract<7:0>(v12474))
  t607 = (0x3 * extract<7:0>(v12474))
  t608 = (0x4 * extract<7:0>(v12474))
  t609 = (0x5 * extract<7:0>(v12474))
  t610 = (0x6 * extract<7:0>(v12474))
  t611 = (0x7 * extract<7:0>(v12474))
  t612 = (0x8 * extract<7:0>(v12474))
  t613 = (0x9 * extract<7:0>(v12474))
  t614 = (0xa * extract<7:0>(v12474))
  t615 = (0xb * extract<7:0>(v12474))
  t616 = (0xc * extract<7:0>(v12474))
  t617 = (0xd * extract<7:0>(v12474))
  t618 = (0xe * extract<7:0>(v12474))
  t619 = (0xf * extract<7:0>(v12474))
  t620 = (0x10 * extract<7:0>(v12474))
  t621 = (0x11 * extract<7:0>(v12474))
  t622 = (0x12 * extract<7:0>(v12474))
  t623 = (0x13 * extract<7:0>(v12474))
  t624 = (0x14 * extract<7:0>(v12474))
  t625 = (0x15 * extract<7:0>(v12474))
  t626 = (0x16 * extract<7:0>(v12474))
  t627 = (0x17 * extract<7:0>(v12474))
  t628 = (0x18 * extract<7:0>(v12474))
  t629 = (0x19 * extract<7:0>(v12474))
  t630 = (0x1a * extract<7:0>(v12474))
  t631 = (0x1b * extract<7:0>(v12474))
  t632 = (0x1c * extract<7:0>(v12474))
  t633 = (0x1d * extract<7:0>(v12474))
  t634 = (0x1e * extract<7:0>(v12474))
  t635 = (0x1f * extract<7:0>(v12474))
  t636 = (0x20 * extract<7:0>(v12474))
  t637 = (0x21 * extract<7:0>(v12474))
  t638 = (0x22 * extract<7:0>(v12474))
  t639 = (0x23 * extract<7:0>(v12474))
  t640 = (0x24 * extract<7:0>(v12474))
  t641 = (0x25 * extract<7:0>(v12474))
  t642 = (0x26 * extract<7:0>(v12474))
  t643 = (0x27 * extract<7:0>(v12474))
  t644 = (0x28 * extract<7:0>(v12474))
  t645 = (0x29 * extract<7:0>(v12474))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14209f4a8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e060f6: mov rbp, rsp
    rbp = v2783;

    // 0x140e06100: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140e06108: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140e06110: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x140e0612f: mov r15, rcx
    r15 = v2822;

    // 0x140e0614a: mov r8, rbx
    r8 = v2807;

    // 0x140e0614d: xor r8, rdi
    r8 = v2845;

    // 0x140e06154: mov rcx, r8
    rcx = v2856;

    // 0x140e0615b: mov rax, r8
    rax = v2856;

    // 0x140e06179: mov r8, rbx
    r8 = v2807;

    // 0x140e0617c: xor r8, rdi
    r8 = v2904;

    // 0x140e06183: mov rcx, r8
    rcx = v2915;

    // 0x140e0618a: mov r9, r8
    r9 = v2915;

    // 0x140e0619e: mov r14, r9
    r14 = v2951;

    // 0x140e061b8: mov rdi, rbx
    rdi = v2807;

    // 0x140e061bb: xor rdi, rax
    rdi = v2973;

    // 0x140e061c2: mov rcx, rdi
    rcx = v2984;

    // 0x140e061c9: mov r9, rdi
    r9 = v2984;

    // 0x140e061f0: or rax, r8
    rax = v2966;

    // 0x140e06201: mov r8, rbx
    r8 = v2807;

    // 0x140e06204: xor r8, rax
    r8 = v3067;

    // 0x140e0620b: mov rcx, r8
    rcx = v3078;

    // 0x140e06212: mov r9, r8
    r9 = v3078;

    // 0x140e06244: imul rax, r14
    rax = v3135;

    // 0x140e062a3: mov r8, r9
    r8 = v3242;

    // 0x140e062d0: mov rdi, rax
    rdi = v3328;

    // 0x140e062d7: add rdx, rsi
    rdx = v3300;

    // 0x140e062f4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140e062fc: mov rcx, r15
    rcx = v3366;

    // 0x140e06302: add rcx, qword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x140e06311: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140e0631c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140e06328: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140e06334: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140e06340: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140e0634f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140e0635e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140e0636d: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140e06375: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e06384: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140e063ae: mov rsi, rbx
    rsi = v2807;

    // 0x140e063bf: mov rdx, rbx
    rdx = v2807;

    // 0x140e063d4: or rdx, rsi
    rdx = v3563;

    // 0x140e063de: sub rsi, rdx
    rsi = v3620;

    // 0x140e063e1: imul rsi, r14
    rsi = v3622;

    // 0x140e063e5: mov r14, r9
    r14 = v3242;

    // 0x140e063e8: mov rcx, r9
    rcx = v3242;

    // 0x140e063eb: sub rcx, rdx
    rcx = v3636;

    // 0x140e063f5: lea rdi, [rsi + rdx]
    rdi = v3630;

    // 0x140e06410: mov rbx, rdi
    rbx = v3679;

    // 0x140e0641d: mov rdi, r8
    rdi = v3374;

    // 0x140e06448: sub r10, r14
    r10 = t2;

    // 0x140e0644b: add r10, rax
    r10 = t3;

    // 0x140e0644e: imul rdx, qword ptr [rbp - 0x30]
    rdx = v3733;

    // 0x140e06453: sub r10, rdx
    r10 = t4;

    // 0x140e06460: add r8, r10
    r8 = t5;

    // 0x140e06467: add r8, rdx
    r8 = v3777;

    // 0x140e06473: mov r13, r14
    r13 = v3634;

    // 0x140e06483: imul r15, rax
    r15 = v3841;

    // 0x140e0651f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3706;

    // 0x140e06547: mov rax, qword ptr [rbp - 0x40]
    rax = v3885;

    // 0x140e06559: mov r9, qword ptr [rbp - 0x80]
    r9 = v2809;

    // 0x140e0656d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2822;

    // 0x140e06575: mov r8, qword ptr [rbp - 0x60]
    r8 = v3141;

    // 0x140e06579: imul rdx, r8
    rdx = v4218;

    // 0x140e0657d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3257;

    // 0x140e06587: mov r11, qword ptr [rbp - 0x90]
    r11 = v2805;

    // 0x140e06594: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3328;

    // 0x140e0659c: add rax, rcx
    rax = v4254;

    // 0x140e065ac: add rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e065c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3572;

    // 0x140e065cc: or rcx, rax
    rcx = v4290;

    // 0x140e065d6: mov rax, r12
    rax = v4329;

    // 0x140e065d9: sub rax, rcx
    rax = v4331;

    // 0x140e065e0: imul rax, r8
    rax = v4333;

    // 0x140e065e4: mov r15, rax
    r15 = v4352;

    // 0x140e065eb: mov rdx, r11
    rdx = v4244;

    // 0x140e065ee: mov rax, r11
    rax = v4244;

    // 0x140e065fb: sub r14, rcx
    r14 = v4373;

    // 0x140e06640: imul rcx, qword ptr [rbp - 0x48]
    rcx = v4452;

    // 0x140e06658: mov rdi, r9
    rdi = v4197;

    // 0x140e0667b: imul rdx, r8
    rdx = v4501;

    // 0x140e0667f: mov r15, r8
    r15 = v4220;

    // 0x140e06695: mov r9, qword ptr [rbp - 0x30]
    r9 = v3213;

    // 0x140e06699: imul rsi, r9
    rsi = v4533;

    // 0x140e066ad: mov r8, qword ptr [rbp - 0x28]
    r8 = v3194;

    // 0x140e066b5: add r11, rsi
    r11 = v4560;

    // 0x140e066c2: mov rax, rdi
    rax = v4489;

    // 0x140e066c8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3374;

    // 0x140e066cc: mov rdx, r12
    rdx = v4329;

    // 0x140e066d5: mov rsi, rdx
    rsi = v4619;

    // 0x140e066f2: mov rsi, rax
    rsi = v4598;

    // 0x140e06705: imul rdx, r15
    rdx = v4631;

    // 0x140e0670c: imul rax, r9
    rax = v4672;

    // 0x140e06738: sub r13, rsi
    r13 = v4713;

    // 0x140e0674e: add r10, rsi
    r10 = v4751;

    // 0x140e06751: mov rax, qword ptr [rbp - 0x70]
    rax = v3681;

    // 0x140e06759: add r10, rcx
    r10 = v4759;

    // 0x140e06765: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140e06769: mov rdx, rcx
    rdx = v4794;

    // 0x140e0677d: mov rdi, rsi
    rdi = v4819;

    // 0x140e0678b: mov r10, r15
    r10 = v4832;

    // 0x140e0679d: add r10, r8
    r10 = v4845;

    // 0x140e067a0: mov r8, r10
    r8 = v4860;

    // 0x140e067a3: add r10, rdi
    r10 = v4825;

    // 0x140e067c0: mov rdi, r10
    rdi = v4870;

    // 0x140e067c6: add rdi, rdi
    rdi = v4898;

    // 0x140e067c9: add r10, r12
    r10 = v4894;

    // 0x140e067cc: mov r13, r10
    r13 = v4913;

    // 0x140e067cf: sub r10, rdi
    r10 = v4913;

    // 0x140e06801: mov rax, qword ptr [rbp - 0x20]
    rax = v4322;

    // 0x140e06805: mov r12, qword ptr [rbp - 0x40]
    r12 = v4352;

    // 0x140e06809: add r12, rax
    r12 = v4999;

    // 0x140e06821: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e06839: mov rdx, r9
    rdx = v4887;

    // 0x140e06849: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4414;

    // 0x140e0688d: mov rax, qword ptr [rbp - 0x10]
    rax = v4949;

    // 0x140e06891: mov rcx, qword ptr [r11 + rax]
    rcx = v5115;

    // 0x140e068a5: mov r14, rdx
    r14 = v5237;

    // 0x140e068ad: mov r8, rcx
    r8 = v5212;

    // 0x140e068b3: mov r9, rcx
    r9 = v5212;

    // 0x140e068b6: mov r11, rcx
    r11 = v5212;

    // 0x140e068cb: mov r10, rdi
    r10 = v5286;

    // 0x140e068d9: mov rax, rcx
    rax = v5299;

    // 0x140e068e7: add rax, rdx
    rax = v5312;

    // 0x140e068ea: mov rsi, rax
    rsi = v5316;

    // 0x140e068ed: add rax, r10
    rax = v5292;

    // 0x140e06905: mov r9, r11
    r9 = v5259;

    // 0x140e06938: add rax, r8
    rax = v5417;

    // 0x140e0693b: mov r9, rdi
    r9 = v5410;

    // 0x140e0697a: mov rax, r9
    rax = v5516;

    // 0x140e06984: mov r15, qword ptr [rbp - 0x30]
    r15 = v3213;

    // 0x140e06988: imul rax, r15
    rax = v5547;

    // 0x140e06996: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2809;

    // 0x140e069ba: mov r14, qword ptr [rbp - 0x28]
    r14 = v3194;

    // 0x140e069c2: add rdx, rax
    rdx = v5606;

    // 0x140e069cf: mov r8, qword ptr [rbp - 0x38]
    r8 = v2807;

    // 0x140e069d3: mov rsi, r8
    rsi = v5630;

    // 0x140e069d6: xor rsi, rax
    rsi = v5628;

    // 0x140e069dd: mov rcx, rsi
    rcx = v5641;

    // 0x140e069e4: mov r11, rsi
    r11 = v5641;

    // 0x140e069fb: mov rdi, r8
    rdi = v5630;

    // 0x140e069fe: mov r10, r8
    r10 = v5630;

    // 0x140e06a01: xor rdi, rsi
    rdi = v5677;

    // 0x140e06a08: mov rcx, rdi
    rcx = v5690;

    // 0x140e06a0f: mov r8, rdi
    r8 = v5690;

    // 0x140e06a24: mov r9, r8
    r9 = v5730;

    // 0x140e06a31: mov rsi, r10
    rsi = v5681;

    // 0x140e06a34: xor rsi, rax
    rsi = v5736;

    // 0x140e06a3b: mov rcx, rsi
    rcx = v5747;

    // 0x140e06a42: mov r8, rsi
    r8 = v5747;

    // 0x140e06a6d: mov rsi, r10
    rsi = v5681;

    // 0x140e06a70: xor rsi, rax
    rsi = v5803;

    // 0x140e06a77: mov rcx, rsi
    rcx = v5814;

    // 0x140e06a7e: mov r8, rsi
    r8 = v5814;

    // 0x140e06ac5: mov r8, r10
    r8 = v5681;

    // 0x140e06ac8: mov r9, r10
    r9 = v5681;

    // 0x140e06acb: xor r8, rdi
    r8 = v5914;

    // 0x140e06ad2: mov rcx, r8
    rcx = v5927;

    // 0x140e06ad9: mov r10, r8
    r10 = v5927;

    // 0x140e06aed: mov r12, qword ptr [rbp - 0x18]
    r12 = v4773;

    // 0x140e06b16: mov rdi, rcx
    rdi = v6003;

    // 0x140e06b1f: mov r12, rbx
    r12 = v5563;

    // 0x140e06b22: mov rax, r15
    rax = v5555;

    // 0x140e06b27: mov r8, rcx
    r8 = v6029;

    // 0x140e06b2e: mov r10, qword ptr [rbp - 0x60]
    r10 = v3141;

    // 0x140e06b43: mov rdx, r9
    rdx = v5918;

    // 0x140e06b46: xor rdx, rax
    rdx = v6069;

    // 0x140e06b4d: mov rcx, rdx
    rcx = v6080;

    // 0x140e06b54: mov r9, rdx
    r9 = v6080;

    // 0x140e06b69: mov rax, r9
    rax = v6120;

    // 0x140e06b7e: sub rdx, rsi
    rdx = v6144;

    // 0x140e06b81: imul rdx, r8
    rdx = v6146;

    // 0x140e06b85: add rdx, rsi
    rdx = v6154;

    // 0x140e06ba2: mov rdi, r13
    rdi = v5200;

    // 0x140e06bac: mov rcx, rdi
    rcx = v6195;

    // 0x140e06bb3: mov rax, rdi
    rax = v6195;

    // 0x140e06bbd: imul r11, r10
    r11 = v6176;

    // 0x140e06bd5: mov rdi, r13
    rdi = v5200;

    // 0x140e06bdf: mov rcx, rdi
    rcx = v6258;

    // 0x140e06be6: mov rdx, rdi
    rdx = v6258;

    // 0x140e06c04: mov rdi, r13
    rdi = v5200;

    // 0x140e06c0e: mov rcx, rdi
    rcx = v6316;

    // 0x140e06c15: mov r8, rdi
    r8 = v6316;

    // 0x140e06c4e: mov rsi, r14
    rsi = v5614;

    // 0x140e06c83: mov rdi, r13
    rdi = v5200;

    // 0x140e06c94: mov rcx, rdi
    rcx = v6474;

    // 0x140e06c9b: mov r8, rdi
    r8 = v6474;

    // 0x140e06cd7: mov r8, r13
    r8 = v5200;

    // 0x140e06ce1: mov rcx, r8
    rcx = v6568;

    // 0x140e06ce8: mov rax, r8
    rax = v6568;

    // 0x140e06d09: sub rax, r9
    rax = v6635;

    // 0x140e06d16: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3457;

    // 0x140e06d1d: mov r8, r14
    r8 = v6653;

    // 0x140e06d20: xor r8, rdx
    r8 = t6;

    // 0x140e06d23: imul r8, rdx
    r8 = t7;

    // 0x140e06d27: mov rcx, r8
    rcx = v6664;

    // 0x140e06d2a: shr rcx, 0x3c
    rcx = t8;

    // 0x140e06d2e: mov rdi, r8
    rdi = v6664;

    // 0x140e06d31: shr rdi, 0x20
    rdi = t9;

    // 0x140e06d35: shr rdi, cl
    rdi = t10;

    // 0x140e06d45: xor rdi, r8
    rdi = t11;

    // 0x140e06d48: imul rdi, rdx
    rdi = t12;

    // 0x140e06d56: mov r8, r14
    r8 = v6653;

    // 0x140e06d59: xor r8, rdx
    r8 = t13;

    // 0x140e06d5c: imul r8, rdx
    r8 = t14;

    // 0x140e06d60: mov rcx, r8
    rcx = v6725;

    // 0x140e06d63: shr rcx, 0x3c
    rcx = t15;

    // 0x140e06d67: mov rsi, r8
    rsi = v6725;

    // 0x140e06d6a: shr rsi, 0x20
    rsi = t16;

    // 0x140e06d6e: shr rsi, cl
    rsi = t17;

    // 0x140e06d71: xor rsi, r8
    rsi = t18;

    // 0x140e06d74: imul rsi, rdx
    rsi = t19;

    // 0x140e06d78: xor rdi, rsi
    rdi = t20;

    // 0x140e06d85: xor rdx, rdi
    rdx = t21;

    // 0x140e06d92: mov r10, r14
    r10 = v6653;

    // 0x140e06d95: xor r10, r8
    r10 = t22;

    // 0x140e06d98: imul r10, r8
    r10 = t23;

    // 0x140e06d9c: mov rcx, r10
    rcx = v6792;

    // 0x140e06d9f: shr rcx, 0x3c
    rcx = t24;

    // 0x140e06da3: mov rdi, r10
    rdi = v6792;

    // 0x140e06da6: shr rdi, 0x20
    rdi = t25;

    // 0x140e06daa: shr rdi, cl
    rdi = t26;

    // 0x140e06dad: xor rdi, r10
    rdi = t27;

    // 0x140e06db0: imul rdi, r8
    rdi = t28;

    // 0x140e06db4: xor rdi, rsi
    rdi = t29;

    // 0x140e06dc1: mov r10, r14
    r10 = v6653;

    // 0x140e06dc4: xor r10, r8
    r10 = t30;

    // 0x140e06dc7: imul r10, r8
    r10 = t31;

    // 0x140e06dcb: mov rcx, r10
    rcx = v6850;

    // 0x140e06dce: shr rcx, 0x3c
    rcx = t32;

    // 0x140e06dd2: mov rbx, r10
    rbx = v6850;

    // 0x140e06dd5: shr rbx, 0x20
    rbx = t33;

    // 0x140e06dd9: shr rbx, cl
    rbx = t34;

    // 0x140e06de6: xor rcx, rdi
    rcx = t35;

    // 0x140e06de9: or rcx, rdx
    rcx = t36;

    // 0x140e06dec: xor rbx, r10
    rbx = t37;

    // 0x140e06def: imul rbx, r8
    rbx = t38;

    // 0x140e06df3: xor rbx, rsi
    rbx = t39;

    // 0x140e06e00: xor rdx, rbx
    rdx = t40;

    // 0x140e06e0a: mov rax, qword ptr [rbp - 0x70]
    rax = v3681;

    // 0x140e06e15: add r8, r11
    r8 = v6228;

    // 0x140e06e2d: or rdx, rcx
    rdx = t41;

    // 0x140e06e35: sete dil
    rdi = t42;

    // 0x140e06e45: mov rax, r14
    rax = v6653;

    // 0x140e06e48: xor rax, rdx
    rax = t43;

    // 0x140e06e4b: imul rax, rdx
    rax = t44;

    // 0x140e06e4f: mov rcx, rax
    rcx = v6992;

    // 0x140e06e52: shr rcx, 0x3c
    rcx = t45;

    // 0x140e06e56: mov r10, rax
    r10 = v6992;

    // 0x140e06e59: shr r10, 0x20
    r10 = t46;

    // 0x140e06e5d: shr r10, cl
    r10 = t47;

    // 0x140e06e60: xor r10, rax
    r10 = t48;

    // 0x140e06e63: imul r10, rdx
    r10 = t49;

    // 0x140e06e67: xor r10, rsi
    r10 = t50;

    // 0x140e06e6a: sub r10, r11
    r10 = t51;

    // 0x140e06e6d: sub r10, r9
    r10 = v7039;

    // 0x140e06e70: sub r10, r13
    r10 = v7047;

    // 0x140e06e73: sub r10, rbx
    r10 = v7055;

    // 0x140e06e80: add rax, r10
    rax = t52;

    // 0x140e06e8a: add r8, rbx
    r8 = v7081;

    // 0x140e06e9e: add rcx, rax
    rcx = v7099;

    // 0x140e06ec0: mov rax, rdx
    rax = v7147;

    // 0x140e06ec6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140e06eca: lea rsi, [rax + rcx]
    rsi = v7151;

    // 0x140e06ece: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7161;

    // 0x140e06ed3: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3418;

    // 0x140e06eda: sub r10, r8
    r10 = t53;

    // 0x140e06ee6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5200;

    // 0x140e06eed: mov r9, r11
    r9 = v7194;

    // 0x140e06ef3: mov rcx, r10
    rcx = v7169;

    // 0x140e06ef6: sub rcx, rsi
    rcx = t54;

    // 0x140e06ef9: add rcx, rdx
    rcx = t55;

    // 0x140e06eff: add rax, r9
    rax = v7198;

    // 0x140e06f02: mov r9, rdi
    r9 = v6974;

    // 0x140e06f05: or r9, r15
    r9 = v6957;

    // 0x140e06f0b: mov rdi, rcx
    rdi = v7215;

    // 0x140e06f0e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6051;

    // 0x140e06f12: imul rcx, rdx
    rcx = v7215;

    // 0x140e06f16: sub rax, rcx
    rax = t56;

    // 0x140e06f1c: add rsi, rcx
    rsi = t57;

    // 0x140e06f1f: mov r15, qword ptr [rbp - 0x10]
    r15 = v6599;

    // 0x140e06f23: or r15, qword ptr [rbp - 0x30]
    r15 = v6415;

    // 0x140e06f2f: sub rdi, rax
    rdi = v7272;

    // 0x140e06f32: add rsi, rax
    rsi = v7280;

    // 0x140e06f3f: add r12, rsi
    r12 = t58;

    // 0x140e06f4a: add r12, rdi
    r12 = v7330;

    // 0x140e06f5b: or r13, rdx
    r13 = v7258;

    // 0x140e06f5e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3431;

    // 0x140e06f65: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5516;

    // 0x140e06f6c: sub rdx, rcx
    rdx = t59;

    // 0x140e06f6f: mov rax, rdx
    rax = v7390;

    // 0x140e06f72: imul rax, r13
    rax = v7398;

    // 0x140e06f76: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3444;

    // 0x140e06f7d: sub rsi, rcx
    rsi = t60;

    // 0x140e06f80: add rcx, rax
    rcx = t61;

    // 0x140e06f83: sub rsi, rax
    rsi = t62;

    // 0x140e06f86: sub rdx, rax
    rdx = t63;

    // 0x140e06f8d: add rcx, rsi
    rcx = v7414;

    // 0x140e06f90: sub rdx, rsi
    rdx = v7430;

    // 0x140e06f97: add rdx, rcx
    rdx = v7442;

    // 0x140e06fa1: mov rcx, r11
    rcx = v7194;

    // 0x140e06fa6: mov r15, r14
    r15 = v6653;

    // 0x140e06fa9: or eax, r15d
    rax = t64;

    // 0x140e06fac: add r11d, r14d
    r11 = t65;

    // 0x140e06faf: mov r14, rcx
    r14 = v7481;

    // 0x140e06fb2: mov ecx, r11d
    rcx = t65;

    // 0x140e06fb5: sub r11d, eax
    r11 = t66;

    // 0x140e06fbe: mov edx, r15d
    rdx = t67;

    // 0x140e06fc1: and edx, r9d
    rdx = t68;

    // 0x140e06fc4: and ecx, r9d
    rcx = t69;

    // 0x140e06fc7: and r11d, r9d
    r11 = t70;

    // 0x140e06fca: mov rsi, r15
    rsi = v7485;

    // 0x140e06fcd: shr rsi, 0x18
    rsi = t71;

    // 0x140e06fd1: mov r10d, esi
    r10 = t72;

    // 0x140e06fd4: and r10d, r9d
    r10 = t73;

    // 0x140e06fd7: mov r8, r14
    r8 = v7504;

    // 0x140e06fde: lea eax, [r8 + rsi]
    rax = t74;

    // 0x140e06fe2: or esi, r8d
    rsi = t75;

    // 0x140e06fe9: seta dil
    rdi = t76;

    // 0x140e06ff2: seta bl
    rbx = t77;

    // 0x140e06ff5: add eax, edi
    rax = t78;

    // 0x140e06ff7: mov ecx, eax
    rcx = t78;

    // 0x140e06ff9: and ecx, r9d
    rcx = t79;

    // 0x140e06ffc: sub eax, esi
    rax = t80;

    // 0x140e06ffe: sub eax, ebx
    rax = t81;

    // 0x140e07000: and r9d, eax
    r9 = t82;

    // 0x140e07003: shl rax, 0x18
    rax = t83;

    // 0x140e07007: or r11, rax
    r11 = t84;

    // 0x140e0700e: shr r15, 0x30
    r15 = t85;

    // 0x140e07015: or edx, r15d
    rdx = t86;

    // 0x140e0701d: seta al
    rax = t87;

    // 0x140e07020: add r8d, edi
    r8 = t88;

    // 0x140e0702d: sete r10b
    r10 = t89;

    // 0x140e07031: and r10d, edi
    r10 = t90;

    // 0x140e07034: or r10d, eax
    r10 = t91;

    // 0x140e0703c: seta al
    rax = t92;

    // 0x140e0703f: add esi, ebx
    rsi = t93;

    // 0x140e07041: neg esi
    rsi = t94;

    // 0x140e0704b: sete cl
    rcx = t95;

    // 0x140e0704e: and ecx, ebx
    rcx = t96;

    // 0x140e07050: or ecx, eax
    rcx = t97;

    // 0x140e07052: add ecx, edx
    rcx = t98;

    // 0x140e07054: add r14d, r15d
    r14 = t99;

    // 0x140e07057: add r14d, r10d
    r14 = t100;

    // 0x140e0705a: sub r14d, ecx
    r14 = t101;

    // 0x140e07067: and rcx, r11
    rcx = t102;

    // 0x140e0706a: shl r14, 0x30
    r14 = t103;

    // 0x140e0706e: or rcx, r14
    rcx = t104;

    // 0x140e07071: mov dl, byte ptr [rbp - 1]
    rdx = t105;

    // 0x140e07074: mov sil, byte ptr [rbp - 0x68]
    rsi = t106;

    // 0x140e07078: or sil, dl
    rsi = t107;

    // 0x140e0707b: mov rax, qword ptr [rbp - 0xc0]
    rax = v6537;

    // 0x140e07089: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2673;

    // 0x140e07090: mov rax, qword ptr [rbp - 0x28]
    rax = v7111;

    // 0x140e0709b: mov rax, qword ptr [rbp - 0x88]
    rax = v7462;

    // 0x140e070a6: setne al
    rax = t108;

    // 0x140e070a9: or al, dl
    rax = t108;

    // 0x140e070ab: and al, sil
    rax = t108;

    // 0x140e070b1: or rax, qword ptr [rbp - 0x58]
    rax = v7962;

    // 0x140e070b5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3470;

    // 0x140e070bc: sub rdx, rcx
    rdx = t109;

    // 0x140e070bf: imul rdx, rax
    rdx = v7973;

    // 0x140e070c3: add rdx, rcx
    rdx = t110;

    // 0x140e070cd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6120;

    // 0x140e070e2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6051;

    // 0x140e070e6: imul rbx, rcx
    rbx = v8016;

    // 0x140e070f4: mov r12, qword ptr [rbp - 0x78]
    r12 = v6003;

    // 0x140e07106: add r9, rdi
    r9 = v8038;

    // 0x140e07109: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6029;

    // 0x140e0710d: imul r9, rdx
    r9 = v8040;

    // 0x140e07121: imul r8, rcx
    r8 = v8064;

    // 0x140e07125: or rcx, rdx
    rcx = v8024;

    // 0x140e07128: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x140e0712c: mov r14, qword ptr [rbp - 0x48]
    r14 = v5244;

    // 0x140e07133: imul rcx, r11
    rcx = v8087;

    // 0x140e07141: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2809;

    // 0x140e07162: mov r14, qword ptr [rbp - 0x70]
    r14 = v7290;

    // 0x140e0716a: add rdx, r10
    rdx = v8148;

    // 0x140e0716d: sub r11, r10
    r11 = v8138;

    // 0x140e07170: mov r10, qword ptr [rbp - 0x58]
    r10 = v7241;

    // 0x140e07178: add r11, rdx
    r11 = v8152;

    // 0x140e07182: imul rax, qword ptr [rbp - 0x110]
    rax = v3386;

    // 0x140e0718a: add rax, qword ptr [rbp - 0xa0]
    rax = t111;

    // 0x140e07198: mov rax, qword ptr [rbp - 0x108]
    rax = v3483;

    // 0x140e0719f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3511;

    // 0x140e071a6: sub rcx, rax
    rcx = t112;

    // 0x140e071ad: mov r11, r10
    r11 = v8168;

    // 0x140e071b0: add rcx, rax
    rcx = v8216;

    // 0x140e071c2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3498;

    // 0x140e071c9: mov rax, rdx
    rax = v8268;

    // 0x140e071cc: and rax, 0xffffffffffffff00
    rax = t113;

    // 0x140e071d6: or rcx, rax
    rcx = t114;

    // 0x140e071d9: sub rdx, rcx
    rdx = t115;

    // 0x140e071dc: imul r13, rdx
    r13 = v8288;

    // 0x140e071e0: mov r10, qword ptr [rbp - 0x50]
    r10 = v5212;

    // 0x140e071e4: sub r10, rcx
    r10 = t116;

    // 0x140e071e7: sub r10, r13
    r10 = t117;

    // 0x140e071ee: lea rax, [rcx + r13]
    rax = t118;

    // 0x140e071f2: sub rdx, r13
    rdx = t119;

    // 0x140e071f5: add rax, r10
    rax = v8322;

    // 0x140e071f8: sub rdx, r10
    rdx = v8324;

    // 0x140e071ff: add rdx, rax
    rdx = v8332;

    // 0x140e07209: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5870;

    // 0x140e0724e: sub rdi, rcx
    rdi = v8416;

    // 0x140e07251: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6599;

    // 0x140e07259: sub rdi, rdx
    rdi = v8438;

    // 0x140e0725c: mov rsi, rdx
    rsi = v8448;

    // 0x140e07270: add rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x140e0727d: add rax, rcx
    rax = v8492;

    // 0x140e07280: add rax, rsi
    rax = v8500;

    // 0x140e07283: add rax, rdx
    rax = v8508;

    // 0x140e07297: mov r12, r15
    r12 = v7907;

    // 0x140e072a1: pop rbp
    rbp = v2057;

    // 0x141b59d73: mov rbp, rsp
    rbp = v8557;

    // 0x141b59d7d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141b59d85: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141b59d94: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8391;

    // 0x141b59da9: mov r13d, esi
    r13 = t120;

    // 0x141b59dac: shr r13d, 0x1f
    r13 = t121;

    // 0x141b59db7: mov rcx, r9
    rcx = v8616;

    // 0x141b59dd2: mov r14, rax
    r14 = v8641;

    // 0x141b59ddc: imul r8, r13
    r8 = t122;

    // 0x141b59df3: mov r10, rdi
    r10 = v8685;

    // 0x141b59e1f: mov rax, r10
    rax = v8687;

    // 0x141b59e29: mov rdi, r10
    rdi = v8733;

    // 0x141b59e32: sub r14, r8
    r14 = t123;

    // 0x141b59e38: imul r14, rbx
    r14 = v8753;

    // 0x141b59e4c: mov r15, rbx
    r15 = v8777;

    // 0x141b59e70: add r8, r15
    r8 = t124;

    // 0x141b59e73: mov r11, qword ptr [r12]
    r11 = v7909;

    // 0x141b59e7b: mov r11, qword ptr [r12 + 8]
    r11 = v7353;

    // 0x141b59e84: mov r11, qword ptr [r12 + 0x30]
    r11 = v7933;

    // 0x141b59e8d: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141b59e96: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141b59ea5: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141b59ead: mov r11, qword ptr [r12 + 0xe8]
    r11 = v7985;

    // 0x141b59eb9: mov r11, qword ptr [r12 + 0x170]
    r11 = v8352;

    // 0x141b59ed9: mov r8, r9
    r8 = v8938;

    // 0x141b59f09: imul rbx, r13
    rbx = t125;

    // 0x141b59f0d: add r14, rbx
    r14 = t126;

    // 0x141b59f17: mov r11, r10
    r11 = v9009;

    // 0x141b59f1d: sub r11, r14
    r11 = v9019;

    // 0x141b59f30: add r8, r14
    r8 = v9045;

    // 0x141b59f33: mov r14, rax
    r14 = v8731;

    // 0x141b59f3a: add r8, rbx
    r8 = v9053;

    // 0x141b59f8c: imul rbx, r13
    rbx = t127;

    // 0x141b59f90: add r9, rbx
    r9 = t128;

    // 0x141b59f9a: sub r10, r9
    r10 = v9160;

    // 0x141b59fb4: add r8, r9
    r8 = v9186;

    // 0x141b59fbf: add r8, r11
    r8 = v9205;

    // 0x141b5a00a: imul r9, r13
    r9 = t129;

    // 0x141b5a00e: add rcx, r9
    rcx = t130;

    // 0x141b5a018: sub rdi, rcx
    rdi = v9310;

    // 0x141b5a02c: add rax, rcx
    rax = v9336;

    // 0x141b5a033: add rax, r8
    rax = v9344;

    // 0x141b5a07b: add rax, r8
    rax = v9421;

    // 0x141b5a08f: mov r9, r10
    r9 = v9238;

    // 0x141b5a092: mov r8, r10
    r8 = v9238;

    // 0x141b5a095: xor r8, rdi
    r8 = v9452;

    // 0x141b5a09c: mov rcx, r8
    rcx = v9465;

    // 0x141b5a0a3: mov r11, r8
    r11 = v9465;

    // 0x141b5a0b7: mov rbx, r9
    rbx = v9454;

    // 0x141b5a0ba: mov r15, r9
    r15 = v9454;

    // 0x141b5a0bd: xor rbx, r10
    rbx = v9494;

    // 0x141b5a0c4: mov rcx, rbx
    rcx = v9507;

    // 0x141b5a0cb: mov r9, rbx
    r9 = v9507;

    // 0x141b5a0ed: mov r10, r15
    r10 = v9498;

    // 0x141b5a0f0: xor r10, r8
    r10 = v9558;

    // 0x141b5a0f7: mov rcx, r10
    rcx = v9569;

    // 0x141b5a0fe: mov rdi, r10
    rdi = v9569;

    // 0x141b5a11c: mov r10, r15
    r10 = v9498;

    // 0x141b5a11f: xor r10, r8
    r10 = v9616;

    // 0x141b5a126: mov rcx, r10
    rcx = v9627;

    // 0x141b5a12d: mov rbx, r10
    rbx = v9627;

    // 0x141b5a184: mov r10, r15
    r10 = v9498;

    // 0x141b5a187: xor r10, r8
    r10 = v9736;

    // 0x141b5a18e: mov rcx, r10
    rcx = v9747;

    // 0x141b5a195: mov r14, r10
    r14 = v9747;

    // 0x141b5a1bd: mov rax, r8
    rax = v9811;

    // 0x141b5a1ca: mov r9, r15
    r9 = v9498;

    // 0x141b5a1cd: xor r9, r8
    r9 = v9815;

    // 0x141b5a1d4: mov rcx, r9
    rcx = v9826;

    // 0x141b5a1db: mov r14, r9
    r14 = v9826;

    // 0x141b5a1fc: mov r9, r15
    r9 = v9498;

    // 0x141b5a1ff: xor r9, r8
    r9 = v9884;

    // 0x141b5a206: mov rcx, r9
    rcx = v9895;

    // 0x141b5a20d: mov r10, r9
    r10 = v9895;

    // 0x141b5a238: mov r10, r15
    r10 = v9498;

    // 0x141b5a23b: xor r10, r9
    r10 = v9951;

    // 0x141b5a242: mov rcx, r10
    rcx = v9962;

    // 0x141b5a249: mov rbx, r10
    rbx = v9962;

    // 0x141b5a277: mov r11, rdx
    r11 = v8594;

    // 0x141b5a28a: sub r9, rdi
    r9 = v10057;

    // 0x141b5a2a2: mov rdx, r15
    rdx = v9498;

    // 0x141b5a2ac: xor r15, r10
    r15 = v10080;

    // 0x141b5a2b3: mov rcx, r15
    rcx = v10102;

    // 0x141b5a2c1: mov r12, r15
    r12 = v10102;

    // 0x141b5a2c8: shr r12, cl
    r12 = v10128;

    // 0x141b5a2f4: mov r15, rdx
    r15 = v10082;

    // 0x141b5a2f7: xor r15, r10
    r15 = v10186;

    // 0x141b5a2fe: mov rcx, r15
    rcx = v10197;

    // 0x141b5a305: mov r12, r15
    r12 = v10197;

    // 0x141b5a323: add r9, rdi
    r9 = v10018;

    // 0x141b5a326: sub r12, r9
    r12 = v10257;

    // 0x141b5a336: and r13b, sil
    r13 = t131;

    // 0x141b5a33d: add r15, r9
    r15 = v10264;

    // 0x141b5a352: sub rbx, r15
    rbx = v10322;

    // 0x141b5a363: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8905;

    // 0x141b5a367: mov r8, rdx
    r8 = v10338;

    // 0x141b5a36a: xor r8, rdi
    r8 = t132;

    // 0x141b5a36d: imul r8, rdi
    r8 = t133;

    // 0x141b5a371: mov rcx, r8
    rcx = v10349;

    // 0x141b5a374: shr rcx, 0x3c
    rcx = t134;

    // 0x141b5a378: mov rax, r8
    rax = v10349;

    // 0x141b5a37b: shr rax, 0x20
    rax = t135;

    // 0x141b5a37f: shr rax, cl
    rax = t136;

    // 0x141b5a38c: sub r14, r15
    r14 = v10378;

    // 0x141b5a38f: sub r14, rbx
    r14 = v10380;

    // 0x141b5a392: xor rax, r8
    rax = t137;

    // 0x141b5a395: imul rax, rdi
    rax = t138;

    // 0x141b5a3a3: mov r9, rdx
    r9 = v10338;

    // 0x141b5a3a6: xor r9, r8
    r9 = t139;

    // 0x141b5a3a9: imul r9, r8
    r9 = t140;

    // 0x141b5a3ad: mov rcx, r9
    rcx = v10418;

    // 0x141b5a3b0: shr rcx, 0x3c
    rcx = t141;

    // 0x141b5a3b4: mov rdi, r9
    rdi = v10418;

    // 0x141b5a3b7: shr rdi, 0x20
    rdi = t142;

    // 0x141b5a3bb: shr rdi, cl
    rdi = t143;

    // 0x141b5a3be: xor rdi, r9
    rdi = t144;

    // 0x141b5a3c1: imul rdi, r8
    rdi = t145;

    // 0x141b5a3c5: xor rdi, rax
    rdi = t146;

    // 0x141b5a3d2: mov r9, rdx
    r9 = v10338;

    // 0x141b5a3d5: xor r9, r8
    r9 = t147;

    // 0x141b5a3d8: imul r9, r8
    r9 = t148;

    // 0x141b5a3dc: mov rcx, r9
    rcx = v10476;

    // 0x141b5a3df: shr rcx, 0x3c
    rcx = t149;

    // 0x141b5a3e3: mov r10, r9
    r10 = v10476;

    // 0x141b5a3e6: shr r10, 0x20
    r10 = t150;

    // 0x141b5a3ea: shr r10, cl
    r10 = t151;

    // 0x141b5a3f7: xor rcx, rdi
    rcx = t152;

    // 0x141b5a3fa: xor r10, r9
    r10 = t153;

    // 0x141b5a3fd: imul r10, r8
    r10 = t154;

    // 0x141b5a401: xor r10, rax
    r10 = t155;

    // 0x141b5a40e: xor rdi, r10
    rdi = t156;

    // 0x141b5a411: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9061;

    // 0x141b5a41b: mov r12, r11
    r12 = v10037;

    // 0x141b5a426: mov r13, r8
    r13 = v10554;

    // 0x141b5a430: or rdi, rcx
    rdi = t157;

    // 0x141b5a433: sete dil
    rdi = t158;

    // 0x141b5a441: mov r9, rdx
    r9 = v10338;

    // 0x141b5a444: mov r11, rdx
    r11 = v10338;

    // 0x141b5a447: xor r9, r8
    r9 = t159;

    // 0x141b5a44a: imul r9, r8
    r9 = t160;

    // 0x141b5a44e: mov rcx, r9
    rcx = v10595;

    // 0x141b5a451: shr rcx, 0x3c
    rcx = t161;

    // 0x141b5a455: mov r10, r9
    r10 = v10595;

    // 0x141b5a458: shr r10, 0x20
    r10 = t162;

    // 0x141b5a45c: shr r10, cl
    r10 = t163;

    // 0x141b5a45f: and dil, sil
    rdi = t164;

    // 0x141b5a462: xor r10, r9
    r10 = t165;

    // 0x141b5a465: imul r10, r8
    r10 = t166;

    // 0x141b5a469: xor r10, rax
    r10 = t167;

    // 0x141b5a47b: sete dl
    rdx = t168;

    // 0x141b5a488: xor r11, rsi
    r11 = t169;

    // 0x141b5a48b: imul r11, rsi
    r11 = t170;

    // 0x141b5a48f: mov rcx, r11
    rcx = v10677;

    // 0x141b5a492: shr rcx, 0x3c
    rcx = t171;

    // 0x141b5a496: mov r9, r11
    r9 = v10677;

    // 0x141b5a499: shr r9, 0x20
    r9 = t172;

    // 0x141b5a49d: shr r9, cl
    r9 = t173;

    // 0x141b5a4a6: mov r10, rdx
    r10 = v10708;

    // 0x141b5a4a9: xor r9, r11
    r9 = t174;

    // 0x141b5a4ac: imul r9, rsi
    r9 = t175;

    // 0x141b5a4b0: xor r9, rax
    r9 = t176;

    // 0x141b5a4ba: mov rax, r9
    rax = v10728;

    // 0x141b5a4bd: sub rax, r15
    rax = v10746;

    // 0x141b5a4c0: sub rax, rbx
    rax = v10748;

    // 0x141b5a4c3: sub rax, r14
    rax = v10756;

    // 0x141b5a4d0: add rsi, rax
    rsi = t177;

    // 0x141b5a4d3: add r15, qword ptr [rbp - 0x70]
    r15 = v8825;

    // 0x141b5a4d7: add r15, rbx
    r15 = v10782;

    // 0x141b5a4da: add r15, r14
    r15 = v10790;

    // 0x141b5a4ea: mov rdi, rax
    rdi = v10808;

    // 0x141b5a4fd: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9077;

    // 0x141b5a504: mov rax, r15
    rax = v10846;

    // 0x141b5a515: add rdi, rsi
    rdi = v10816;

    // 0x141b5a51c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8838;

    // 0x141b5a520: sub rsi, rax
    rsi = v10891;

    // 0x141b5a52c: mov rdx, r15
    rdx = v10846;

    // 0x141b5a532: mov r11, qword ptr [rbp - 0x48]
    r11 = v9855;

    // 0x141b5a536: mov rcx, r11
    rcx = v10927;

    // 0x141b5a53d: sub rdx, rax
    rdx = v10920;

    // 0x141b5a540: add rax, rcx
    rax = v10931;

    // 0x141b5a543: sub rdx, rcx
    rdx = v10935;

    // 0x141b5a546: sub rsi, rcx
    rsi = v10893;

    // 0x141b5a54e: add rax, rdx
    rax = v10967;

    // 0x141b5a551: sub rsi, rdx
    rsi = v10959;

    // 0x141b5a554: mov rcx, rsi
    rcx = v10979;

    // 0x141b5a557: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10309;

    // 0x141b5a55b: or rdx, r13
    rdx = v10560;

    // 0x141b5a562: or r10, rdx
    r10 = v10991;

    // 0x141b5a565: or r10, qword ptr [rbp - 0x50]
    r10 = v10228;

    // 0x141b5a56d: mov rsi, r10
    rsi = v11016;

    // 0x141b5a574: add rcx, rax
    rcx = v10971;

    // 0x141b5a581: mov rax, qword ptr [rbp - 0x30]
    rax = v8851;

    // 0x141b5a585: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8864;

    // 0x141b5a589: sub rax, rcx
    rax = t178;

    // 0x141b5a593: mov r10, r11
    r10 = v10927;

    // 0x141b5a599: or rdx, rsi
    rdx = v11027;

    // 0x141b5a5a4: add rax, rcx
    rax = v11070;

    // 0x141b5a5ab: mov rcx, r15
    rcx = v10846;

    // 0x141b5a5ae: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8877;

    // 0x141b5a5b5: or rcx, r14
    rcx = v11136;

    // 0x141b5a5b8: lea rax, [r15 + r14]
    rax = v11136;

    // 0x141b5a5bc: mov rdx, rax
    rdx = v11145;

    // 0x141b5a5d3: mov rdi, r15
    rdi = v10846;

    // 0x141b5a5d9: and rdx, rcx
    rdx = t179;

    // 0x141b5a5dc: mov r8, r15
    r8 = v10846;

    // 0x141b5a5e3: mov r9, r14
    r9 = v11136;

    // 0x141b5a5e6: shr r9, 0x21
    r9 = t180;

    // 0x141b5a5ed: or ebx, r9d
    rbx = t181;

    // 0x141b5a5f3: adc r8d, r9d
    r8 = t182;

    // 0x141b5a5fc: sbb r8d, ebx
    r8 = t183;

    // 0x141b5a609: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9356;

    // 0x141b5a610: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9433;

    // 0x141b5a61b: shl r8, 0x21
    r8 = t184;

    // 0x141b5a61f: or r8, rax
    r8 = v11270;

    // 0x141b5a622: mov eax, r14d
    rax = t185;

    // 0x141b5a625: or eax, r15d
    rax = t185;

    // 0x141b5a628: lea edi, [r15 + r14]
    rdi = t186;

    // 0x141b5a62c: mov edx, edi
    rdx = t186;

    // 0x141b5a630: mov rax, qword ptr [rbp - 0x38]
    rax = v8892;

    // 0x141b5a634: sub rax, r8
    rax = t187;

    // 0x141b5a648: mov ebx, r14d
    rbx = t188;

    // 0x141b5a64b: and ebx, ecx
    rbx = t189;

    // 0x141b5a64d: and edx, ecx
    rdx = t190;

    // 0x141b5a651: mov r13, r14
    r13 = v11136;

    // 0x141b5a654: shr r13, 0x17
    r13 = t191;

    // 0x141b5a658: mov r10d, r13d
    r10 = t192;

    // 0x141b5a65b: and r10d, ecx
    r10 = t193;

    // 0x141b5a65e: mov r12, r15
    r12 = v10846;

    // 0x141b5a665: lea r9d, [r12 + r13]
    r9 = t194;

    // 0x141b5a669: or r13d, r12d
    r13 = t195;

    // 0x141b5a678: seta bl
    rbx = t196;

    // 0x141b5a67b: add r9d, esi
    r9 = t194;

    // 0x141b5a67e: mov edx, r9d
    rdx = t194;

    // 0x141b5a681: and edx, ecx
    rdx = t197;

    // 0x141b5a686: sub r9d, ebx
    r9 = t198;

    // 0x141b5a689: and ecx, r9d
    rcx = t199;

    // 0x141b5a68c: shl r9, 0x17
    r9 = t200;

    // 0x141b5a690: or rdi, r9
    rdi = v11488;

    // 0x141b5a697: shr r14, 0x2e
    r14 = t201;

    // 0x141b5a69e: or r9d, r14d
    r9 = t202;

    // 0x141b5a6c4: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8542;

    // 0x141b5a6cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10872;

    // 0x141b5a6d3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11040;

    // 0x141b5a6dc: seta al
    rax = t203;

    // 0x141b5a6df: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11115;

    // 0x141b5a6e8: add r13d, ebx
    r13 = t204;

    // 0x141b5a6eb: neg r13d
    r13 = t205;

    // 0x141b5a6f7: sete cl
    rcx = t206;

    // 0x141b5a6fa: and ecx, ebx
    rcx = t207;

    // 0x141b5a6fc: or ecx, eax
    rcx = t208;

    // 0x141b5a6fe: add ecx, r9d
    rcx = t209;

    // 0x141b5a701: add r15d, r14d
    r15 = t210;

    // 0x141b5a704: add r15d, r10d
    r15 = t210;

    // 0x141b5a707: sub r15d, ecx
    r15 = t211;

    // 0x141b5a714: and rax, rdi
    rax = t212;

    // 0x141b5a717: shl r15, 0x2e
    r15 = t213;

    // 0x141b5a71b: sub rax, r8
    rax = t214;

    // 0x141b5a71e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11328;

    // 0x141b5a722: sub rax, rsi
    rax = v11740;

    // 0x141b5a725: add rax, r15
    rax = t215;

    // 0x141b5a728: lea rcx, [rsi + r8]
    rcx = v11277;

    // 0x141b5a72c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11309;

    // 0x141b5a730: sub rdx, rsi
    rdx = v11768;

    // 0x141b5a733: mov r8, qword ptr [rbp - 0x60]
    r8 = v10039;

    // 0x141b5a73b: add rcx, rax
    rcx = v11766;

    // 0x141b5a73e: sub rdx, rax
    rdx = v11770;

    // 0x141b5a746: add rdx, rcx
    rdx = v11784;

    // 0x141b5a751: mov rax, qword ptr [rbp - 0xf0]
    rax = v8641;

    // 0x141b5a75c: add rax, qword ptr [rbp - 0xf8]
    rax = t216;

    // 0x141b5a763: or r11, qword ptr [rbp - 0x80]
    r11 = v11159;

    // 0x141b5a767: mov r9, qword ptr [rbp - 0x88]
    r9 = v10708;

    // 0x141b5a76e: or r11, r9
    r11 = v11841;

    // 0x141b5a771: mov r10, qword ptr [rbp - 0x50]
    r10 = v10228;

    // 0x141b5a775: or r11, r10
    r11 = v11850;

    // 0x141b5a778: imul r11, rax
    r11 = v11833;

    // 0x141b5a77c: add r11, qword ptr [rbp - 0xe8]
    r11 = t217;

    // 0x141b5a78b: mov rax, qword ptr [rbp - 0x58]
    rax = v8905;

    // 0x141b5a78f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9498;

    // 0x141b5a796: sub rax, rcx
    rax = v11889;

    // 0x141b5a79e: add rax, rcx
    rax = v11891;

    // 0x141b5a7c4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9692;

    // 0x141b5a7ce: mov r11, qword ptr [rbp - 0x40]
    r11 = v10309;

    // 0x141b5a7d9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8825;

    // 0x141b5a7dd: sub rax, rcx
    rax = v11951;

    // 0x141b5a7f3: add rdi, rcx
    rdi = v11987;

    // 0x141b5a803: mov rbx, qword ptr [rbp - 0x90]
    rbx = v10554;

    // 0x141b5a80a: or rbx, r9
    rbx = v11848;

    // 0x141b5a811: add rax, rdx
    rax = v12005;

    // 0x141b5a826: add rax, qword ptr [rbp - 0xa0]
    rax = t218;

    // 0x141b5a831: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8890;

    // 0x141b5a848: add rcx, rax
    rcx = v12071;

    // 0x141b5a85d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9855;

    // 0x141b5a87d: add rcx, rdx
    rcx = v12112;

    // 0x141b5a884: sub rdx, rcx
    rdx = v12108;

    // 0x141b5a891: add rsi, rdx
    rsi = v12134;

    // 0x141b5a898: sub rdx, rsi
    rdx = v12126;

    // 0x141b5a8a5: add rdi, rdx
    rdi = v12156;

    // 0x141b5a8ac: sub rdx, rdi
    rdx = v12148;

    // 0x141b5a8b9: add r8, rdx
    r8 = v12178;

    // 0x141b5a8c0: add rax, r9
    rax = v12059;

    // 0x141b5a8c3: add rax, rcx
    rax = v12192;

    // 0x141b5a8c6: add rax, rsi
    rax = v12200;

    // 0x141b5a8c9: add rax, rdi
    rax = v12208;

    // 0x141b5a8cc: add rax, r8
    rax = v12216;

    // 0x141b5a8e7: pop rbp
    rbp = v8552;

    // 0x1403ae973: mov rsp, r12
    rsp = v11596;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11611;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11626;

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
    r9 = v11804;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8174;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8197;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8234;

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
    rbx = v11870;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11905;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12282;

    // 0x14014ff7b: mov rax, rcx
    rax = v12276;

    // 0x14014ff88: mov r10, rsi
    r10 = v12410;

    // 0x14014ff8b: imul r10, r8
    r10 = t219;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12418;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t220;

    // 0x14014ff96: mov rcx, r10
    rcx = v12418;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t221;

    // 0x14014ff9d: shr rbx, cl
    rbx = t222;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12332;

    // 0x14014ffa3: xor rbx, r10
    rbx = t223;

    // 0x14014ffa6: imul rbx, r8
    rbx = t224;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t225;

    // 0x14014ffb1: or rax, r9
    rax = v12306;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t226;

    // 0x14014ffc9: neg rcx
    rcx = t227;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t228;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t229;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t230;

    // 0x14014fff8: imul rdx, rbx
    rdx = t231;

    // 0x140150003: sub r9, rdx
    r9 = t232;

    // 0x140150006: mov rdx, rax
    rdx = v12474;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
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
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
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
    *(uint8_t*)0x7fff001feecf = t254;
    *(uint8_t*)0x7fff001feece = t255;
    *(uint8_t*)0x7fff001feecd = t256;
    *(uint8_t*)0x7fff001feecc = t257;
    *(uint8_t*)0x7fff001feecb = t258;
    *(uint8_t*)0x7fff001feeca = t259;
    *(uint8_t*)0x7fff001feec9 = t260;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef97 = t296;
    *(uint8_t*)0x7fff001fef96 = t297;
    *(uint8_t*)0x7fff001fef95 = t298;
    *(uint8_t*)0x7fff001fef94 = t299;
    *(uint8_t*)0x7fff001fef93 = t300;
    *(uint8_t*)0x7fff001fef92 = t301;
    *(uint8_t*)0x7fff001fef91 = t302;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t303;
    *(uint8_t*)0x7fff001fef9e = t304;
    *(uint8_t*)0x7fff001fef9d = t305;
    *(uint8_t*)0x7fff001fef9c = t306;
    *(uint8_t*)0x7fff001fef9b = t307;
    *(uint8_t*)0x7fff001fef9a = t308;
    *(uint8_t*)0x7fff001fef99 = t309;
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
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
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

    // 0x140448265: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14209f4b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14209f4c7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14209f4dc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e060f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e06132: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x140e061dd: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2962;

    // 0x140e06230: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06248: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3141;

    // 0x140e06256: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbc5fafdbac22253f;

    // 0x140e0626a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbc5fafdbac222540;

    // 0x140e0627e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcf741ff35690c60;

    // 0x140e06285: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3213;

    // 0x140e06293: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcf741ff35690c5f;

    // 0x140e06299: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e062a6: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x140e062b0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x140e062c5: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3194;

    // 0x140e062d3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3328;

    // 0x140e0630a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t317;
    *(uint8_t*)0x7fff001fed26 = t318;
    *(uint8_t*)0x7fff001fed25 = t319;
    *(uint8_t*)0x7fff001fed24 = t320;
    *(uint8_t*)0x7fff001fed23 = t321;
    *(uint8_t*)0x7fff001fed22 = t322;
    *(uint8_t*)0x7fff001fed21 = t323;
    *(uint64_t*)0x7fff001fed20 = v3386;

    // 0x140e06315: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3405;

    // 0x140e06321: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t324;
    *(uint8_t*)0x7fff001fed56 = t325;
    *(uint8_t*)0x7fff001fed55 = t326;
    *(uint8_t*)0x7fff001fed54 = t327;
    *(uint8_t*)0x7fff001fed53 = t328;
    *(uint8_t*)0x7fff001fed52 = t329;
    *(uint8_t*)0x7fff001fed51 = t330;
    *(uint64_t*)0x7fff001fed50 = v3418;

    // 0x140e0632d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t331;
    *(uint8_t*)0x7fff001fedae = t332;
    *(uint8_t*)0x7fff001fedad = t333;
    *(uint8_t*)0x7fff001fedac = t334;
    *(uint8_t*)0x7fff001fedab = t335;
    *(uint8_t*)0x7fff001fedaa = t336;
    *(uint8_t*)0x7fff001feda9 = t337;
    *(uint64_t*)0x7fff001feda8 = v3431;

    // 0x140e06339: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t338;
    *(uint8_t*)0x7fff001fed4e = t339;
    *(uint8_t*)0x7fff001fed4d = t340;
    *(uint8_t*)0x7fff001fed4c = t341;
    *(uint8_t*)0x7fff001fed4b = t342;
    *(uint8_t*)0x7fff001fed4a = t343;
    *(uint8_t*)0x7fff001fed49 = t344;
    *(uint64_t*)0x7fff001fed48 = v3444;

    // 0x140e06348: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t345;
    *(uint8_t*)0x7fff001fed5e = t346;
    *(uint8_t*)0x7fff001fed5d = t347;
    *(uint8_t*)0x7fff001fed5c = t348;
    *(uint8_t*)0x7fff001fed5b = t349;
    *(uint8_t*)0x7fff001fed5a = t350;
    *(uint8_t*)0x7fff001fed59 = t351;
    *(uint64_t*)0x7fff001fed58 = v3457;

    // 0x140e06357: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t352;
    *(uint8_t*)0x7fff001fed3e = t353;
    *(uint8_t*)0x7fff001fed3d = t354;
    *(uint8_t*)0x7fff001fed3c = t355;
    *(uint8_t*)0x7fff001fed3b = t356;
    *(uint8_t*)0x7fff001fed3a = t357;
    *(uint8_t*)0x7fff001fed39 = t358;
    *(uint64_t*)0x7fff001fed38 = v3470;

    // 0x140e06366: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t359;
    *(uint8_t*)0x7fff001fed2e = t360;
    *(uint8_t*)0x7fff001fed2d = t361;
    *(uint8_t*)0x7fff001fed2c = t362;
    *(uint8_t*)0x7fff001fed2b = t363;
    *(uint8_t*)0x7fff001fed2a = t364;
    *(uint8_t*)0x7fff001fed29 = t365;
    *(uint64_t*)0x7fff001fed28 = v3483;

    // 0x140e0637d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t366;
    *(uint8_t*)0x7fff001fed1e = t367;
    *(uint8_t*)0x7fff001fed1d = t368;
    *(uint8_t*)0x7fff001fed1c = t369;
    *(uint8_t*)0x7fff001fed1b = t370;
    *(uint8_t*)0x7fff001fed1a = t371;
    *(uint8_t*)0x7fff001fed19 = t372;
    *(uint64_t*)0x7fff001fed18 = v3498;

    // 0x140e0638c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x49;
    *(uint8_t*)0x7fff001fed36 = 0x3;
    *(uint8_t*)0x7fff001fed35 = 0xcf;
    *(uint8_t*)0x7fff001fed34 = 0xba;
    *(uint8_t*)0x7fff001fed33 = 0x32;
    *(uint8_t*)0x7fff001fed32 = 0xdc;
    *(uint8_t*)0x7fff001fed31 = 0xc1;
    *(uint64_t*)0x7fff001fed30 = v3511;

    // 0x140e063aa: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140e063b4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3543;

    // 0x140e063c6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3572;

    // 0x140e063ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3563;

    // 0x140e06409: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8c7d8820b01e23aa;

    // 0x140e06420: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3374;

    // 0x140e0642a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3706;

    // 0x140e06441: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x140e0646d: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3681;

    // 0x140e0647f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3849;

    // 0x140e064a0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3885;

    // 0x140e064c8: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140e064f3: cmp bx, r9w
    *(bytes<0>*)<sym> = 0xc001;

    // 0x140e06505: cmp di, r11w
    *(bytes<0>*)<sym> = 0x2fff;

    // 0x140e0650f: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x2fff;

    // 0x140e0651b: cmp r10w, di
    *(bytes<0>*)<sym> = 0xd001;

    // 0x140e06526: mov dword ptr [r15 + rdi], edx
    *(uint32_t*)0x7fff001fed98 = 0xcaf09116;

    // 0x140e0654b: mov dword ptr [r8 + rax], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140e065bd: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v4290;

    // 0x140e065dc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4322;

    // 0x140e065e7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4352;

    // 0x140e0661f: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4414;

    // 0x140e0675c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4773;

    // 0x140e06799: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4845;

    // 0x140e067ed: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4949;

    // 0x140e067fa: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06842: cmp qword ptr [rbp - 0x48], r8
    *(bytes<0>*)<sym> = v4845;

    // 0x140e0684d: mov qword ptr [r14 + r12], rcx
    *(uint64_t*)0x7fff001fed80 = v5115;

    // 0x140e06851: cmp r9, r8
    *(bytes<0>*)<sym> = v4887;

    // 0x140e0687a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e068b9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5212;

    // 0x140e06944: cmp rdx, rsi
    *(bytes<0>*)<sym> = v5312;

    // 0x140e0694a: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5410;

    // 0x140e0695f: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06973: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v5516;

    // 0x140e0697d: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v5244;

    // 0x140e06aa2: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5870;

    // 0x140e06af1: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fed80 = v5620;

    // 0x140e06b09: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4713f7a5cbbf90e6;

    // 0x140e06b19: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6003;

    // 0x140e06b2a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6029;

    // 0x140e06b35: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6051;

    // 0x140e06b6c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6120;

    // 0x140e06c64: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6415;

    // 0x140e06c6f: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v6432;

    // 0x140e06c86: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v5200;

    // 0x140e06cc2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6537;

    // 0x140e06cf8: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6599;

    // 0x140e06ea1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7111;

    // 0x140e06f2b: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v7290;

    // 0x140e06f46: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7241;

    // 0x140e06f9a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t373;
    *(uint8_t*)0x7fff001fedae = t374;
    *(uint8_t*)0x7fff001fedad = t375;
    *(uint8_t*)0x7fff001fedac = t376;
    *(uint8_t*)0x7fff001fedab = t377;
    *(uint8_t*)0x7fff001fedaa = t378;
    *(uint8_t*)0x7fff001feda9 = t379;
    *(uint64_t*)0x7fff001feda8 = v7462;

    // 0x140e06fa9: or eax, r15d
    *(bytes<0>*)<sym> = t380;

    // 0x140e06fac: add r11d, r14d
    *(bytes<0>*)<sym> = t381;

    // 0x140e06fb5: sub r11d, eax
    *(bytes<0>*)<sym> = t382;

    // 0x140e06fbe: mov edx, r15d
    *(bytes<0>*)<sym> = t383;

    // 0x140e06fc1: and edx, r9d
    *(bytes<0>*)<sym> = t384;

    // 0x140e06fc4: and ecx, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x140e06fc7: and r11d, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x140e06fd1: mov r10d, esi
    *(bytes<0>*)<sym> = t387;

    // 0x140e06fd4: and r10d, r9d
    *(bytes<0>*)<sym> = t388;

    // 0x140e06fde: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t389;

    // 0x140e06fe2: or esi, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x140e06fe7: cmp edx, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x140e06fef: cmp r11d, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x140e06ff5: add eax, edi
    *(bytes<0>*)<sym> = t393;

    // 0x140e06ff9: and ecx, r9d
    *(bytes<0>*)<sym> = t394;

    // 0x140e06ffc: sub eax, esi
    *(bytes<0>*)<sym> = t395;

    // 0x140e06ffe: sub eax, ebx
    *(bytes<0>*)<sym> = t396;

    // 0x140e07000: and r9d, eax
    *(bytes<0>*)<sym> = t397;

    // 0x140e07015: or edx, r15d
    *(bytes<0>*)<sym> = t398;

    // 0x140e0701a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x140e07020: add r8d, edi
    *(bytes<0>*)<sym> = t400;

    // 0x140e07026: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t401;

    // 0x140e07031: and r10d, edi
    *(bytes<0>*)<sym> = t402;

    // 0x140e07034: or r10d, eax
    *(bytes<0>*)<sym> = t403;

    // 0x140e07039: cmp r9d, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x140e0703f: add esi, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x140e07041: neg esi
    *(bytes<0>*)<sym> = t406;

    // 0x140e07045: test esi, 0xffffff
    *(bytes<0>*)<sym> = t407;

    // 0x140e0704e: and ecx, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x140e07050: or ecx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x140e07052: add ecx, edx
    *(bytes<0>*)<sym> = t410;

    // 0x140e07054: add r14d, r15d
    *(bytes<0>*)<sym> = t398;

    // 0x140e07057: add r14d, r10d
    *(bytes<0>*)<sym> = t411;

    // 0x140e0705a: sub r14d, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x140e07094: mov qword ptr [r15], rax
    *(uint64_t*)0x7fff001fee40 = v7909;

    // 0x140e07097: mov qword ptr [r15 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v7353;

    // 0x140e070a2: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
    *(uint64_t*)0x7fff001fee70 = v7933;

    // 0x140e070c6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v7985;

    // 0x140e0717b: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8174;

    // 0x140e07191: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v8197;

    // 0x140e071b3: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t441;
    *(uint8_t*)0x7fff001fef46 = t442;
    *(uint8_t*)0x7fff001fef45 = t443;
    *(uint8_t*)0x7fff001fef44 = t444;
    *(uint8_t*)0x7fff001fef43 = t445;
    *(uint8_t*)0x7fff001fef42 = t446;
    *(uint8_t*)0x7fff001fef41 = t447;
    *(uint64_t*)0x7fff001fef40 = v8234;

    // 0x140e07202: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t448;
    *(uint8_t*)0x7fff001fefb6 = t449;
    *(uint8_t*)0x7fff001fefb5 = t450;
    *(uint8_t*)0x7fff001fefb4 = t451;
    *(uint8_t*)0x7fff001fefb3 = t452;
    *(uint8_t*)0x7fff001fefb2 = t453;
    *(uint8_t*)0x7fff001fefb1 = t454;
    *(uint64_t*)0x7fff001fefb0 = v8352;

    // 0x140e07224: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8391;

    // 0x141b59d72: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
    *(uint64_t*)0x7fff001fee30 = v8552;

    // 0x141b59d8d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t462;
    *(uint8_t*)0x7fff001fed3e = t463;
    *(uint8_t*)0x7fff001fed3d = t464;
    *(uint8_t*)0x7fff001fed3c = t465;
    *(uint8_t*)0x7fff001fed3b = t466;
    *(uint8_t*)0x7fff001fed3a = t467;
    *(uint8_t*)0x7fff001fed39 = t468;
    *(uint64_t*)0x7fff001fed38 = v8581;

    // 0x141b59da9: mov r13d, esi
    *(bytes<0>*)<sym> = t469;

    // 0x141b59dac: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t470;

    // 0x141b59dbd: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v8579;

    // 0x141b59dd5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x3f;
    *(uint8_t*)0x7fff001fed46 = 0xbf;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0xed;
    *(uint8_t*)0x7fff001fed43 = 0x25;
    *(uint8_t*)0x7fff001fed42 = 0x31;
    *(uint8_t*)0x7fff001fed41 = 0xeb;
    *(uint64_t*)0x7fff001fed40 = v8641;

    // 0x141b59dec: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xafdf2dd956cdc85a;

    // 0x141b59e02: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xff49f6e24f598f82;

    // 0x141b59e13: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xff49f6e24f598f81;

    // 0x141b59e4f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0xc0;
    *(uint8_t*)0x7fff001fed4e = 0x40;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x11;
    *(uint8_t*)0x7fff001fed4b = 0xda;
    *(uint8_t*)0x7fff001fed4a = 0xee;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v8777;

    // 0x141b59e77: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x9a;
    *(uint8_t*)0x7fff001fedc6 = 0x90;
    *(uint8_t*)0x7fff001fedc5 = 0x7e;
    *(uint8_t*)0x7fff001fedc4 = 0x12;
    *(uint8_t*)0x7fff001fedc3 = 0x27;
    *(uint8_t*)0x7fff001fedc2 = 0xfa;
    *(uint8_t*)0x7fff001fedc1 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v8825;

    // 0x141b59e80: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t471;
    *(uint8_t*)0x7fff001fee0e = t472;
    *(uint8_t*)0x7fff001fee0d = t473;
    *(uint8_t*)0x7fff001fee0c = t474;
    *(uint8_t*)0x7fff001fee0b = t475;
    *(uint8_t*)0x7fff001fee0a = t476;
    *(uint8_t*)0x7fff001fee09 = t477;
    *(uint64_t*)0x7fff001fee08 = v8838;

    // 0x141b59e89: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t478;
    *(uint8_t*)0x7fff001fee06 = t479;
    *(uint8_t*)0x7fff001fee05 = t480;
    *(uint8_t*)0x7fff001fee04 = t481;
    *(uint8_t*)0x7fff001fee03 = t482;
    *(uint8_t*)0x7fff001fee02 = t483;
    *(uint8_t*)0x7fff001fee01 = t484;
    *(uint64_t*)0x7fff001fee00 = v8851;

    // 0x141b59e92: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t485;
    *(uint8_t*)0x7fff001fee1e = t486;
    *(uint8_t*)0x7fff001fee1d = t487;
    *(uint8_t*)0x7fff001fee1c = t488;
    *(uint8_t*)0x7fff001fee1b = t489;
    *(uint8_t*)0x7fff001fee1a = t490;
    *(uint8_t*)0x7fff001fee19 = t491;
    *(uint64_t*)0x7fff001fee18 = v8864;

    // 0x141b59e9e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t492;
    *(uint8_t*)0x7fff001fed5e = t493;
    *(uint8_t*)0x7fff001fed5d = t494;
    *(uint8_t*)0x7fff001fed5c = t495;
    *(uint8_t*)0x7fff001fed5b = t496;
    *(uint8_t*)0x7fff001fed5a = t497;
    *(uint8_t*)0x7fff001fed59 = t498;
    *(uint64_t*)0x7fff001fed58 = v8877;

    // 0x141b59eb5: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t499;
    *(uint8_t*)0x7fff001fedfe = t500;
    *(uint8_t*)0x7fff001fedfd = t501;
    *(uint8_t*)0x7fff001fedfc = t502;
    *(uint8_t*)0x7fff001fedfb = t503;
    *(uint8_t*)0x7fff001fedfa = t504;
    *(uint8_t*)0x7fff001fedf9 = t505;
    *(uint64_t*)0x7fff001fedf8 = v8892;

    // 0x141b59ec1: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t506;
    *(uint8_t*)0x7fff001fedde = t507;
    *(uint8_t*)0x7fff001feddd = t508;
    *(uint8_t*)0x7fff001feddc = t509;
    *(uint8_t*)0x7fff001feddb = t510;
    *(uint8_t*)0x7fff001fedda = t511;
    *(uint8_t*)0x7fff001fedd9 = t512;
    *(uint64_t*)0x7fff001fedd8 = v8905;

    // 0x141b59ec5: mov qword ptr [r14 + r8], rbx
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0xbf;
    *(uint8_t*)0x7fff001fed2d = 0xbe;
    *(uint8_t*)0x7fff001fed2c = 0x7b;
    *(uint8_t*)0x7fff001fed2b = 0x32;
    *(uint8_t*)0x7fff001fed2a = 0xc6;
    *(uint8_t*)0x7fff001fed29 = 0x8b;
    *(uint64_t*)0x7fff001fed28 = v8809;

    // 0x141b59f4b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9077;

    // 0x141b59fad: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8890;

    // 0x141b59fbb: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9061;

    // 0x141b5a036: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xe2;
    *(uint8_t*)0x7fff001fed6e = 0xaa;
    *(uint8_t*)0x7fff001fed6d = 0xe0;
    *(uint8_t*)0x7fff001fed6c = 0xef;
    *(uint8_t*)0x7fff001fed6b = 0xf7;
    *(uint8_t*)0x7fff001fed6a = 0x50;
    *(uint8_t*)0x7fff001fed69 = 0x52;
    *(uint64_t*)0x7fff001fed68 = v9356;

    // 0x141b5a07e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v9433;

    // 0x141b5a15e: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xb6;
    *(uint8_t*)0x7fff001fed66 = 0x6b;
    *(uint8_t*)0x7fff001fed65 = 0x44;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0x4d;
    *(uint8_t*)0x7fff001fed62 = 0x36;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v9692;

    // 0x141b5a1b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6f25b2bd4aff4b7d;

    // 0x141b5a1e7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9855;

    // 0x141b5a272: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x6;

    // 0x141b5a27c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10039;

    // 0x141b5a2a5: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9498;

    // 0x141b5a2ba: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v8542;

    // 0x141b5a2e4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x28497b8c763d7895;

    // 0x141b5a315: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10228;

    // 0x141b5a344: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10309;

    // 0x141b5a429: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10554;

    // 0x141b5a478: cmp r10, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x141b5a4b3: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t514;
    *(uint8_t*)0x7fff001fed96 = t515;
    *(uint8_t*)0x7fff001fed95 = t516;
    *(uint8_t*)0x7fff001fed94 = t517;
    *(uint8_t*)0x7fff001fed93 = t518;
    *(uint8_t*)0x7fff001fed92 = t519;
    *(uint8_t*)0x7fff001fed91 = t520;
    *(uint64_t*)0x7fff001fed90 = v10728;

    // 0x141b5a4ed: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x60;
    *(uint8_t*)0x7fff001fed9e = 0xc5;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0xb5;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0x76;
    *(uint8_t*)0x7fff001fed99 = 0xe1;
    *(uint64_t*)0x7fff001fed98 = v10552;

    // 0x141b5a50a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10708;

    // 0x141b5a518: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xed;
    *(uint8_t*)0x7fff001fee26 = 0xbd;
    *(uint8_t*)0x7fff001fee25 = 0x31;
    *(uint8_t*)0x7fff001fee24 = 0x21;
    *(uint8_t*)0x7fff001fee23 = 0xc8;
    *(uint8_t*)0x7fff001fee22 = 0x13;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10872;

    // 0x141b5a55e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10991;

    // 0x141b5a570: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11016;

    // 0x141b5a577: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11040;

    // 0x141b5a59c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11093;

    // 0x141b5a5a7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t521;
    *(uint8_t*)0x7fff001fee06 = t522;
    *(uint8_t*)0x7fff001fee05 = t523;
    *(uint8_t*)0x7fff001fee04 = t524;
    *(uint8_t*)0x7fff001fee03 = t525;
    *(uint8_t*)0x7fff001fee02 = t526;
    *(uint8_t*)0x7fff001fee01 = t527;
    *(uint64_t*)0x7fff001fee00 = v11115;

    // 0x141b5a5ed: or ebx, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x141b5a5f0: cmp rdx, rdi
    *(bytes<0>*)<sym> = v11177;

    // 0x141b5a5f3: adc r8d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x141b5a5f9: cmp rdx, rax
    *(bytes<0>*)<sym> = v11177;

    // 0x141b5a5fc: sbb r8d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x141b5a617: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11257;

    // 0x141b5a622: mov eax, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x141b5a628: lea edi, [r15 + r14]
    *(bytes<0>*)<sym> = t531;

    // 0x141b5a637: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t532;
    *(uint8_t*)0x7fff001fedfe = t533;
    *(uint8_t*)0x7fff001fedfd = t534;
    *(uint8_t*)0x7fff001fedfc = t535;
    *(uint8_t*)0x7fff001fedfb = t536;
    *(uint8_t*)0x7fff001fedfa = t537;
    *(uint8_t*)0x7fff001fedf9 = t538;
    *(uint64_t*)0x7fff001fedf8 = v11309;

    // 0x141b5a63f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11328;

    // 0x141b5a648: mov ebx, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x141b5a64b: and ebx, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x141b5a64d: and edx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x141b5a658: mov r10d, r13d
    *(bytes<0>*)<sym> = t541;

    // 0x141b5a65b: and r10d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x141b5a665: lea r9d, [r12 + r13]
    *(bytes<0>*)<sym> = t541;

    // 0x141b5a669: or r13d, r12d
    *(bytes<0>*)<sym> = t541;

    // 0x141b5a66e: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5a676: cmp edi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x141b5a681: and edx, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x141b5a686: sub r9d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x141b5a689: and ecx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x141b5a69e: or r9d, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x141b5a6a3: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5a6af: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5a6c2: cmp ecx, edx
    *(bytes<0>*)<sym> = t548;

    // 0x141b5a6cf: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xed;
    *(uint8_t*)0x7fff001fee46 = 0xbd;
    *(uint8_t*)0x7fff001fee45 = 0x31;
    *(uint8_t*)0x7fff001fee44 = 0x21;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x13;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v11598;

    // 0x141b5a6d7: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11611;

    // 0x141b5a6e3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t549;
    *(uint8_t*)0x7fff001fee76 = t550;
    *(uint8_t*)0x7fff001fee75 = t551;
    *(uint8_t*)0x7fff001fee74 = t552;
    *(uint8_t*)0x7fff001fee73 = t553;
    *(uint8_t*)0x7fff001fee72 = t554;
    *(uint8_t*)0x7fff001fee71 = t555;
    *(uint64_t*)0x7fff001fee70 = v11626;

    // 0x141b5a6e8: add r13d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141b5a6eb: neg r13d
    *(bytes<0>*)<sym> = t557;

    // 0x141b5a6f0: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t558;

    // 0x141b5a6fa: and ecx, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x141b5a6fc: or ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x141b5a6fe: add ecx, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x141b5a701: add r15d, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x141b5a707: sub r15d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141b5a749: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t563;
    *(uint8_t*)0x7fff001fef2e = t564;
    *(uint8_t*)0x7fff001fef2d = t565;
    *(uint8_t*)0x7fff001fef2c = t566;
    *(uint8_t*)0x7fff001fef2b = t567;
    *(uint8_t*)0x7fff001fef2a = t568;
    *(uint8_t*)0x7fff001fef29 = t569;
    *(uint64_t*)0x7fff001fef28 = v11804;

    // 0x141b5a783: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t570;
    *(uint8_t*)0x7fff001fef96 = t571;
    *(uint8_t*)0x7fff001fef95 = t572;
    *(uint8_t*)0x7fff001fef94 = t573;
    *(uint8_t*)0x7fff001fef93 = t574;
    *(uint8_t*)0x7fff001fef92 = t575;
    *(uint8_t*)0x7fff001fef91 = t576;
    *(uint64_t*)0x7fff001fef90 = v11870;

    // 0x141b5a7a1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11905;

    // 0x141b5a814: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12026;

    // 0x141b5a84b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12079;

    // 0x1403ae976: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae97b;

    // 0x1403ae983: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae987;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v12288;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v12296;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v12328;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v12326;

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
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;
```
