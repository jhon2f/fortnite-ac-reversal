# Devirtualized pseudocode — chain driver_1404883ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404883ea` |
| seed | `0xde45fdaeb079e79e` |
| insns_emulated | `1456` |
| expected_insns | `2065` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1304 |
| raw mem_writes | 1409 |
| stmts after lifting | 2712 |
| constant-only writes before fold | 1449 |
| constant-only writes after fold  | 1449 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 828 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2824 + v2818)
    t2 = (v2839 - v2831)
    t3 = (v2849 + v2841)
    t4 = (v3141 - v3139)
    t5 = (v3154 + v3132)
    t6 = (v3170 + v3162)
    t7 = (v3577 - v3546)
    t8 = (v3546 + v3567)
    t9 = (v3699 - v3563)
   t10 = (v3692 + v3701)
   t11 = (v3717 + v3709)
   t12 = (v3754 + v3701)
   t13 = (v3769 + v3761)
   t14 = (v3779 * v3113)
   t15 = (v3781 >> 0x21)
   t16 = (v3804 & v3854)
   t17 = (v3834 >> 0x22)
   t18 = zext<?>(v3907)
   t19 = (v3806 & v3854)
   t20 = (v3931 << 0x22)
   t21 = (v3950 | v3916)
   t22 = (v3990 + v3701)
   t23 = (v4005 + v3997)
   t24 = (v5027 & v4688)
   t25 = zext<?>(v5046)
   t26 = (v5055 << 0x22)
   t27 = (v5063 | v5029)
   t28 = (v5079 ^ v5077)
   t29 = (v5083 * v5077)
   t30 = (v5094 >> 0x3c)
   t31 = (v5103 >> 0x20)
   t32 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
   t33 = (v5112 ^ v5090)
   t34 = (v5128 ^ v5126)
   t35 = (v5130 * v5126)
   t36 = (v5141 >> 0x3c)
   t37 = (v5150 >> 0x20)
   t38 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t39 = (v5119 * v5077)
   t40 = (v5159 ^ v5137)
   t41 = (v5170 * v5126)
   t42 = (v5177 ^ v5166)
   t43 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v5207)
   t45 = (v5219 ^ v5217)
   t46 = (v5221 * v5217)
   t47 = (v5232 >> 0x3c)
   t48 = (v5241 >> 0x20)
   t49 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t50 = (v5250 ^ v5228)
   t51 = (v5257 * v5217)
   t52 = (v5264 ^ v5166)
   t53 = concat(0x0, ((v5290 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5294)
   t55 = (v5306 ^ v5304)
   t56 = (v5308 * v5304)
   t57 = (v5319 >> 0x3c)
   t58 = (v5328 >> 0x20)
   t59 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
   t60 = (v5337 ^ v5315)
   t61 = (v5344 * v5304)
   t62 = (v5351 ^ v5166)
   t63 = concat(0x0, ((v5377 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v5428)
   t65 = zext<?>(v5445)
   t66 = zext<?>(v5453)
   t67 = (v4259 * v5454)
   t68 = (v5420 + v5472)
   t69 = (v5554 ^ v5550)
   t70 = (v5556 * v5550)
   t71 = (v5567 >> 0x3c)
   t72 = (v5576 >> 0x20)
   t73 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
   t74 = (v5585 ^ v5563)
   t75 = (v5611 * v5550)
   t76 = (v5624 ^ v5622)
   t77 = (v5626 * v5622)
   t78 = (v5637 >> 0x3c)
   t79 = (v5646 >> 0x20)
   t80 = (v5648 >> (zext<64>(extract<7:0>(v5639)) & 0x3f))
   t81 = (v5655 ^ v5633)
   t82 = (v5673 ^ v5671)
   t83 = (v5675 * v5671)
   t84 = (v5686 >> 0x3c)
   t85 = (v5695 >> 0x20)
   t86 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
   t87 = (v5669 * v5622)
   t88 = (v5704 ^ v5682)
   t89 = (v5715 * v5671)
   t90 = (v5722 ^ v5618)
   t91 = (v5735 ^ v5733)
   t92 = (v5737 * v5733)
   t93 = (v5748 >> 0x3c)
   t94 = (v5757 >> 0x20)
   t95 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
   t96 = (v5773 ^ v5726)
   t97 = (v5766 ^ v5744)
   t98 = (v5782 * v5733)
   t99 = (v5789 ^ v5618)
  t100 = (v5802 ^ v5800)
  t101 = (v5804 * v5800)
  t102 = (v5815 >> 0x3c)
  t103 = (v5824 >> 0x20)
  t104 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t105 = (v5840 ^ v5793)
  t106 = (v5833 ^ v5811)
  t107 = (v5849 * v5800)
  t108 = (v5711 ^ v5618)
  t109 = (v5856 ^ v5618)
  t110 = (v5900 + v5860)
  t111 = concat(0x0, ((v5925 == 1) ? 0x1 : 0x0))
  t112 = (v5842 | v5775)
  t113 = concat(0x0, ((v5943 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5989)
  t115 = (v5902 * v5990)
  t116 = (v6098 - v6072)
  t117 = (v6108 + v6072)
  t118 = (v6398 - v6390)
  t119 = (v6408 + v6400)
  t120 = (v6478 - v6489)
  t121 = (v6505 + v6497)
  t122 = (v6523 ^ v6521)
  t123 = (v6525 * v6521)
  t124 = (v6536 >> 0x3c)
  t125 = (v6545 >> 0x20)
  t126 = (v6547 >> (zext<64>(extract<7:0>(v6538)) & 0x3f))
  t127 = (v6515 + v6489)
  t128 = (v6554 ^ v6532)
  t129 = (v6569 * v6521)
  t130 = (v6576 ^ v5166)
  t131 = (v6613 - v6561)
  t132 = (v6587 - v6561)
  t133 = (v6676 + v6650)
  t134 = (v6709 + v6701)
  t135 = (v6561 + v2792)
  t136 = (v6743 + v6735)
  t137 = (v6796 + v2818)
  t138 = (v6798 + v6810)
  t139 = -(v6853)
  t140 = (v6878 - v6853)
  t141 = (v6880 - v6874)
  t142 = (v6853 + v6922)
  t143 = -(v6922)
  t144 = (v6988 - v6990)
  t145 = (v7000 + v6990)
  t146 = zext<?>(v7059)
  t147 = (v7023 * v7060)
  t148 = (v7082 + v7078)
  t149 = (v7094 - v7004)
  t150 = (v7084 + v7101)
  t151 = (v7125 ^ v7123)
  t152 = (v7127 * v7123)
  t153 = (v7138 >> 0x3c)
  t154 = (v7147 >> 0x20)
  t155 = (v7149 >> (zext<64>(extract<7:0>(v7140)) & 0x3f))
  t156 = (v5081 ^ v7182)
  t157 = (v7184 * v7182)
  t158 = (v7195 >> 0x3c)
  t159 = (v7204 >> 0x20)
  t160 = (v7206 >> (zext<64>(extract<7:0>(v7197)) & 0x3f))
  t161 = (v7156 ^ v7134)
  t162 = (v7220 * v7123)
  t163 = (v7213 ^ v7191)
  t164 = (v7231 * v7182)
  t165 = (v7238 ^ v7227)
  t166 = (v7249 ^ v7242)
  t167 = (v7265 + v7251)
  t168 = (0xffffffffffffffff + zext<?>(v7269))
  t169 = (v7267 & v7292)
  t170 = (v7290 >> 0x17)
  t171 = (v7309 & v7292)
  t172 = zext<?>(v7462)
  t173 = concat(extract<63:8>(v7463), (extract<7:0>(v7242) ^ 0x3))
  t174 = concat(extract<63:8>(v7463), ((extract<7:0>(v7242) ^ 0x3) + 0x1e))
  t175 = zext<?>(v7480)
  t176 = concat(extract<63:8>(v7481), (((extract<7:0>(v7242) ^ 0x3) + 0x1e) & 0x1f))
  t177 = zext<?>(v7539)
  t178 = concat(0x0, ((extract<7:0>(v7242) ^ 0x3) + 0x1e))
  t179 = concat(extract<63:8>(v7540), 0x0)
  t180 = concat(extract<63:8>(v7549), (((extract<7:0>(v7242) ^ 0x3) + 0x1e) & 0x1f))
  t181 = concat(0x0, -(zext<?>(v7585)))
  t182 = concat(0x0, (-(zext<?>(v7585)) << 0x5))
  t183 = zext<?>(v7613)
  t184 = concat(extract<63:8>(v7614), (extract<7:0>(v7242) ^ 0x7f))
  t185 = concat(extract<63:8>(v7614), ((extract<7:0>(v7242) ^ 0x7f) + 0x23))
  t186 = zext<?>(v7654)
  t187 = -(v8069)
  t188 = (v8095 - v8102)
  t189 = (v8112 + v8104)
  t190 = (v8126 * v8102)
  t191 = (v8102 + v8122)
  t192 = (v8128 - v8122)
  t193 = concat(extract<63:8>(v8085), 0x0)
  t194 = concat(extract<63:8>(v8172), 0x0)
  t195 = -(v8475)
  t196 = (v8495 + v8475)
  t197 = (v8511 - v8499)
  t198 = (v8526 + v8518)
  t199 = (v8548 ^ v7242)
  t200 = (v8557 * v8550)
  t201 = (v8550 - v8540)
  t202 = (v8571 + v8563)
  t203 = (v8559 - v8540)
  t204 = (v8601 + v8593)
  t205 = (v8677 + v5860)
  t206 = zext<?>(v8693)
  t207 = zext<?>(v8696)
  t208 = zext<?>(v8707)
  t209 = zext<?>(v8712)
  t210 = (v8685 >> 0x20)
  t211 = zext<?>(v8735)
  t212 = zext<?>(v8744)
  t213 = zext<?>(v8749)
  t214 = zext<?>(v8780)
  t215 = zext<?>(v8797)
  t216 = (v8817 * v8705)
  t217 = (v8823 + v8819)
  t218 = (v8789 | v8705)
  t219 = (v8848 | v8493)
  t220 = (v8864 * v8770)
  t221 = (v8875 + v8760)
  t222 = (v8877 - v8871)
  t223 = (v8885 - v8871)
  t224 = (v8871 + v8646)
  t225 = (v8939 + v8931)
  t226 = (v8976 - v8974)
  t227 = (v8990 * v8974)
  t228 = (v8992 - v8986)
  t229 = (v8986 + v8974)
  t230 = (v9134 * v9136)
  t231 = -(v9165)
  t232 = (v9177 + v9165)
  t233 = (v9189 * v9191)
  t234 = (v9191 - v9181)
  t235 = (v9193 - v9181)
  t236 = zext<?>(v9258)
  t237 = zext<?>(v9289)
  t238 = zext<?>(v9326)
  t239 = zext<?>(v9329)
  t240 = zext<?>(v9346)
  t241 = zext<?>(v9376)
  t242 = zext<?>(v9392)
  t243 = zext<?>(v9415)
  t244 = (v9503 + v6580)
  t245 = (v9532 * v5990)
  t246 = (v8819 - v9538)
  t247 = (v9548 + v9540)
  t248 = (v9570 + v9562)
  t249 = (v9562 - v9580)
  t250 = (v9592 + v9584)
  t251 = (v9614 + v9606)
  t252 = (v9534 + v3022)
  t253 = (v9628 + v9538)
  t254 = (v9644 + v9580)
  t255 = (v9660 + v6777)
  t256 = (v9678 + v9668)
  t257 = (v9860 * v9858)
  t258 = (v9866 >> 0x20)
  t259 = (v9875 >> 0x3c)
  t260 = (v9868 >> (zext<64>(extract<7:0>(v9877)) & 0x3f))
  t261 = (v9884 ^ v9862)
  t262 = (v9893 * v9858)
  t263 = (v9900 ^ v9854)
  t264 = (v9856 << 0x30)
  t265 = (v9911 | v9750)
  t266 = (v9925 * v9904)
  t267 = -(v9927)
  t268 = (v9943 * v9904)
  t269 = (v9949 ^ v9854)
  t270 = (v9951 ^ v9945)
  t271 = (v9965 * v9904)
  t272 = (v9971 - v9967)
  t273 = (v10037 * v10035)
  t274 = (v10043 >> 0x20)
  t275 = (v10052 >> 0x3c)
  t276 = (v10045 >> (zext<64>(extract<7:0>(v10054)) & 0x3f))
  t277 = (v10061 ^ v10039)
  t278 = (v10068 * v10035)
  t279 = (v10075 ^ v10033)
  t280 = (v10086 * v10079)
  t281 = (v10092 ^ v10088)
  t282 = (v10101 * v10079)
  t283 = (v10107 ^ v10103)
  t284 = (v10116 * v10079)
  t285 = (v10122 ^ v10118)
  t286 = (v10141 * v10031)
  t287 = extract<127:64>((zext<?>(v10141) * zext<?>(v10031)))
  t288 = extract<63:0>(bvudiv(concat(v10144, v10143), 0x0))
  t289 = extract<63:0>(bvurem(concat(v10144, v10143), 0x0))
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v2805)
  t375 = extract<55:48>(v2805)
  t376 = extract<47:40>(v2805)
  t377 = extract<39:32>(v2805)
  t378 = extract<31:24>(v2805)
  t379 = extract<23:16>(v2805)
  t380 = extract<15:8>(v2805)
  t381 = extract<63:56>(v2889)
  t382 = extract<55:48>(v2889)
  t383 = extract<47:40>(v2889)
  t384 = extract<39:32>(v2889)
  t385 = extract<31:24>(v2889)
  t386 = extract<23:16>(v2889)
  t387 = extract<15:8>(v2889)
  t388 = extract<63:56>(v2983)
  t389 = extract<55:48>(v2983)
  t390 = extract<47:40>(v2983)
  t391 = extract<39:32>(v2983)
  t392 = extract<31:24>(v2983)
  t393 = extract<23:16>(v2983)
  t394 = extract<15:8>(v2983)
  t395 = extract<63:56>(v2996)
  t396 = extract<55:48>(v2996)
  t397 = extract<47:40>(v2996)
  t398 = extract<39:32>(v2996)
  t399 = extract<31:24>(v2996)
  t400 = extract<23:16>(v2996)
  t401 = extract<15:8>(v2996)
  t402 = extract<63:56>(v3035)
  t403 = extract<55:48>(v3035)
  t404 = extract<47:40>(v3035)
  t405 = extract<39:32>(v3035)
  t406 = extract<31:24>(v3035)
  t407 = extract<23:16>(v3035)
  t408 = extract<15:8>(v3035)
  t409 = extract<63:56>(v3061)
  t410 = extract<55:48>(v3061)
  t411 = extract<47:40>(v3061)
  t412 = extract<39:32>(v3061)
  t413 = extract<31:24>(v3061)
  t414 = extract<23:16>(v3061)
  t415 = extract<15:8>(v3061)
  t416 = extract<63:56>(v3087)
  t417 = extract<55:48>(v3087)
  t418 = extract<47:40>(v3087)
  t419 = extract<39:32>(v3087)
  t420 = extract<31:24>(v3087)
  t421 = extract<23:16>(v3087)
  t422 = extract<15:8>(v3087)
  t423 = extract<63:56>(v3100)
  t424 = extract<55:48>(v3100)
  t425 = extract<47:40>(v3100)
  t426 = extract<39:32>(v3100)
  t427 = extract<31:24>(v3100)
  t428 = extract<23:16>(v3100)
  t429 = extract<15:8>(v3100)
  t430 = extract<63:56>(v3113)
  t431 = extract<55:48>(v3113)
  t432 = extract<47:40>(v3113)
  t433 = extract<39:32>(v3113)
  t434 = extract<31:24>(v3113)
  t435 = extract<23:16>(v3113)
  t436 = extract<15:8>(v3113)
  t437 = extract<63:56>(v2818)
  t438 = extract<55:48>(v2818)
  t439 = extract<47:40>(v2818)
  t440 = extract<39:32>(v2818)
  t441 = extract<31:24>(v2818)
  t442 = extract<23:16>(v2818)
  t443 = extract<15:8>(v2818)
  t444 = extract<63:56>(v3806)
  t445 = extract<55:48>(v3806)
  t446 = extract<47:40>(v3806)
  t447 = extract<39:32>(v3806)
  t448 = extract<31:24>(v3806)
  t449 = extract<23:16>(v3806)
  t450 = extract<15:8>(v3806)
  t451 = (extract<31:0>(v3885) + zext<?>(v3901))
  t452 = extract<63:56>(v3931)
  t453 = extract<55:48>(v3931)
  t454 = extract<47:40>(v3931)
  t455 = extract<39:32>(v3931)
  t456 = extract<31:24>(v3907)
  t457 = extract<23:16>(v3907)
  t458 = extract<15:8>(v3907)
  t459 = extract<63:56>(v3957)
  t460 = extract<55:48>(v3957)
  t461 = extract<47:40>(v3957)
  t462 = extract<39:32>(v3957)
  t463 = extract<31:24>(v3957)
  t464 = extract<23:16>(v3957)
  t465 = extract<15:8>(v3957)
  t466 = (v3907 + zext<?>(v5038))
  t467 = (v5181 - v5188)
  t468 = extract<31:0>(v5205)
  t469 = (v5268 - v5275)
  t470 = extract<31:0>(v5292)
  t471 = ((v5290 == 1) ? 0x1 : 0x0)
  t472 = (v5355 - v5362)
  t473 = extract<31:0>(v5379)
  t474 = (v5294 & v5207)
  t475 = extract<31:24>(v5428)
  t476 = extract<23:16>(v5428)
  t477 = extract<15:8>(v5428)
  t478 = (extract<31:0>(v5443) & extract<31:0>(v5379))
  t479 = (v5445 & v5428)
  t480 = extract<63:56>(v5454)
  t481 = extract<55:48>(v5454)
  t482 = extract<47:40>(v5454)
  t483 = extract<39:32>(v5454)
  t484 = extract<31:24>(v5453)
  t485 = extract<23:16>(v5453)
  t486 = extract<15:8>(v5453)
  t487 = extract<63:56>(v5860)
  t488 = extract<55:48>(v5860)
  t489 = extract<47:40>(v5860)
  t490 = extract<39:32>(v5860)
  t491 = extract<31:24>(v5860)
  t492 = extract<23:16>(v5860)
  t493 = extract<15:8>(v5860)
  t494 = (v5878 - v5910)
  t495 = (extract<31:0>(v5929) & extract<31:0>(v5945))
  t496 = extract<63:56>(v5990)
  t497 = extract<55:48>(v5990)
  t498 = extract<47:40>(v5990)
  t499 = extract<39:32>(v5990)
  t500 = extract<31:24>(v5989)
  t501 = extract<23:16>(v5989)
  t502 = extract<15:8>(v5989)
  t503 = extract<63:56>(v6580)
  t504 = extract<55:48>(v6580)
  t505 = extract<47:40>(v6580)
  t506 = extract<39:32>(v6580)
  t507 = extract<31:24>(v6580)
  t508 = extract<23:16>(v6580)
  t509 = extract<15:8>(v6580)
  t510 = extract<63:56>(v6777)
  t511 = extract<55:48>(v6777)
  t512 = extract<47:40>(v6777)
  t513 = extract<39:32>(v6777)
  t514 = extract<31:24>(v6777)
  t515 = extract<23:16>(v6777)
  t516 = extract<15:8>(v6777)
  t517 = (extract<31:0>(v6817) & 0xddedd18a)
  t518 = extract<63:56>(v7060)
  t519 = extract<55:48>(v7060)
  t520 = extract<47:40>(v7060)
  t521 = extract<39:32>(v7060)
  t522 = extract<31:24>(v7059)
  t523 = extract<23:16>(v7059)
  t524 = extract<15:8>(v7059)
  t525 = extract<63:56>(v7163)
  t526 = extract<55:48>(v7163)
  t527 = extract<47:40>(v7163)
  t528 = extract<39:32>(v7163)
  t529 = extract<31:24>(v7163)
  t530 = extract<23:16>(v7163)
  t531 = extract<15:8>(v7163)
  t532 = extract<31:0>(v7242)
  t533 = extract<31:0>(v7472)
  t534 = (((extract<7:0>(v7242) ^ 0x3) + 0x1e) & 0x1f)
  t535 = extract<31:0>(v7606)
  t536 = extract<63:56>(v8362)
  t537 = extract<55:48>(v8362)
  t538 = extract<47:40>(v8362)
  t539 = extract<39:32>(v8362)
  t540 = extract<31:24>(v8362)
  t541 = extract<23:16>(v8362)
  t542 = extract<15:8>(v8362)
  t543 = extract<63:56>(v6950)
  t544 = extract<55:48>(v6950)
  t545 = extract<47:40>(v6950)
  t546 = extract<39:32>(v6950)
  t547 = extract<31:24>(v6950)
  t548 = extract<23:16>(v6950)
  t549 = extract<15:8>(v6950)
  t550 = extract<63:56>(v8085)
  t551 = extract<55:48>(v8085)
  t552 = extract<47:40>(v8085)
  t553 = extract<39:32>(v8085)
  t554 = extract<31:24>(v8085)
  t555 = extract<23:16>(v8085)
  t556 = extract<15:8>(v8085)
  t557 = extract<63:56>(v8172)
  t558 = extract<55:48>(v8172)
  t559 = extract<47:40>(v8172)
  t560 = extract<39:32>(v8172)
  t561 = extract<31:24>(v8172)
  t562 = extract<23:16>(v8172)
  t563 = extract<15:8>(v8172)
  t564 = extract<63:56>(v8625)
  t565 = extract<55:48>(v8625)
  t566 = extract<47:40>(v8625)
  t567 = extract<39:32>(v8625)
  t568 = extract<31:24>(v8625)
  t569 = extract<23:16>(v8625)
  t570 = extract<15:8>(v8625)
  t571 = extract<31:0>(v8685)
  t572 = (v8693 - 0x4039aae8)
  t573 = (v8696 * v5989)
  t574 = (v8707 + 0x4039aae8)
  t575 = (extract<31:0>(v8728) - 0x1)
  t576 = (v8735 * v5989)
  t577 = (v8744 + 0x1)
  t578 = (0x3cf91b96 - v8712)
  t579 = (0x5d1e9a37 - v8749)
  t580 = extract<31:24>(v8797)
  t581 = extract<23:16>(v8797)
  t582 = extract<15:8>(v8797)
  t583 = extract<63:56>(v8833)
  t584 = extract<55:48>(v8833)
  t585 = extract<47:40>(v8833)
  t586 = extract<39:32>(v8833)
  t587 = extract<31:24>(v8833)
  t588 = extract<23:16>(v8833)
  t589 = extract<15:8>(v8833)
  t590 = extract<63:56>(v8953)
  t591 = extract<55:48>(v8953)
  t592 = extract<47:40>(v8953)
  t593 = extract<39:32>(v8953)
  t594 = extract<31:24>(v8953)
  t595 = extract<23:16>(v8953)
  t596 = extract<15:8>(v8953)
  t597 = extract<63:56>(v9012)
  t598 = extract<55:48>(v9012)
  t599 = extract<47:40>(v9012)
  t600 = extract<39:32>(v9012)
  t601 = extract<31:24>(v9012)
  t602 = extract<23:16>(v9012)
  t603 = extract<15:8>(v9012)
  t604 = extract<63:56>(v9146)
  t605 = extract<55:48>(v9146)
  t606 = extract<47:40>(v9146)
  t607 = extract<39:32>(v9146)
  t608 = extract<31:24>(v9146)
  t609 = extract<23:16>(v9146)
  t610 = extract<15:8>(v9146)
  t611 = extract<63:56>(v9239)
  t612 = extract<55:48>(v9239)
  t613 = extract<47:40>(v9239)
  t614 = extract<39:32>(v9239)
  t615 = extract<31:24>(v9239)
  t616 = extract<23:16>(v9239)
  t617 = extract<15:8>(v9239)
  t618 = (v8780 + v8712)
  t619 = (0x9f899767 - v9258)
  t620 = (v9326 & extract<31:0>(v5205))
  t621 = (0xc4cea0a9 - v9258)
  t622 = extract<31:24>(v9258)
  t623 = extract<23:16>(v9258)
  t624 = extract<15:8>(v9258)
  t625 = (v8797 + v8749)
  t626 = (0xc4051556 - v9376)
  t627 = (0xb96853c7 - v9376)
  t628 = extract<31:24>(v9376)
  t629 = extract<23:16>(v9376)
  t630 = extract<15:8>(v9376)
  t631 = extract<7:0>(v9376)
  t632 = extract<63:56>(v9511)
  t633 = extract<55:48>(v9511)
  t634 = extract<47:40>(v9511)
  t635 = extract<39:32>(v9511)
  t636 = extract<31:24>(v9511)
  t637 = extract<23:16>(v9511)
  t638 = extract<15:8>(v9511)
  t639 = extract<63:56>(v9732)
  t640 = extract<55:48>(v9732)
  t641 = extract<47:40>(v9732)
  t642 = extract<39:32>(v9732)
  t643 = extract<31:24>(v9732)
  t644 = extract<23:16>(v9732)
  t645 = extract<15:8>(v9732)
  t646 = extract<63:56>(v9740)
  t647 = extract<55:48>(v9740)
  t648 = extract<47:40>(v9740)
  t649 = extract<39:32>(v9740)
  t650 = extract<31:24>(v9740)
  t651 = extract<23:16>(v9740)
  t652 = extract<15:8>(v9740)
  t653 = extract<63:56>(v9772)
  t654 = extract<55:48>(v9772)
  t655 = extract<47:40>(v9772)
  t656 = extract<39:32>(v9772)
  t657 = extract<31:24>(v9772)
  t658 = extract<23:16>(v9772)
  t659 = extract<15:8>(v9772)
  t660 = extract<63:56>(v9854)
  t661 = extract<55:48>(v9854)
  t662 = extract<47:40>(v9854)
  t663 = extract<39:32>(v9854)
  t664 = extract<31:24>(v9854)
  t665 = extract<23:16>(v9854)
  t666 = extract<15:8>(v9854)
  t667 = extract<63:56>(v9891)
  t668 = extract<55:48>(v9891)
  t669 = extract<47:40>(v9891)
  t670 = extract<39:32>(v9891)
  t671 = extract<31:24>(v9891)
  t672 = extract<23:16>(v9891)
  t673 = extract<15:8>(v9891)
  t674 = extract<63:56>(v9904)
  t675 = extract<55:48>(v9904)
  t676 = extract<47:40>(v9904)
  t677 = extract<39:32>(v9904)
  t678 = extract<31:24>(v9904)
  t679 = extract<23:16>(v9904)
  t680 = extract<15:8>(v9904)
  t681 = (v10109 & v10094)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412c7b90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427b6c59: mov rbp, rsp
    rbp = v2770;

    // 0x1427b6c63: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427b6c6e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1427b6c7a: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x1427b6c82: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1427b6c97: add rcx, r15
    rcx = t1;

    // 0x1427b6c9e: sub rdx, rcx
    rdx = t2;

    // 0x1427b6cab: add rax, rdx
    rax = t3;

    // 0x1427b6cc5: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1427b6cf8: mov rdi, r9
    rdi = v2820;

    // 0x1427b6d06: or r8, rsi
    r8 = v2876;

    // 0x1427b6d0d: add rax, rcx
    rax = v2831;

    // 0x1427b6d10: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1427b6d19: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1427b6d28: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1427b6d34: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1427b6d40: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1427b6d4f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1427b6d5b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1427b6d79: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1427b6d88: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1427b6d97: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1427b6dc7: mov rdx, r15
    rdx = v2818;

    // 0x1427b6dce: sub rdx, rsi
    rdx = t4;

    // 0x1427b6dd1: add rdx, rcx
    rdx = t5;

    // 0x1427b6dde: add r10, rdx
    r10 = t6;

    // 0x1427b6deb: mov rsi, rax
    rsi = v3128;

    // 0x1427b6dee: mov rbx, rax
    rbx = v3128;

    // 0x1427b6df1: xor rsi, rdx
    rsi = v3180;

    // 0x1427b6df8: mov rcx, rsi
    rcx = v3193;

    // 0x1427b6dff: mov rax, rsi
    rax = v3193;

    // 0x1427b6e16: mov r11, rbx
    r11 = v3184;

    // 0x1427b6e19: mov r9, rbx
    r9 = v3184;

    // 0x1427b6e1c: xor r11, rsi
    r11 = v3229;

    // 0x1427b6e23: mov rcx, r11
    rcx = v3242;

    // 0x1427b6e2a: mov rbx, r11
    rbx = v3242;

    // 0x1427b6e69: mov r11, r9
    r11 = v3233;

    // 0x1427b6e6c: xor r11, rdx
    r11 = v3322;

    // 0x1427b6e73: mov rcx, r11
    rcx = v3344;

    // 0x1427b6e7a: mov rbx, r11
    rbx = v3344;

    // 0x1427b6ead: or rcx, rsi
    rcx = v3302;

    // 0x1427b6ebd: mov r11, r9
    r11 = v3233;

    // 0x1427b6ec0: xor r11, rsi
    r11 = v3447;

    // 0x1427b6ec7: mov rcx, r11
    rcx = v3458;

    // 0x1427b6ece: mov rbx, r11
    rbx = v3458;

    // 0x1427b6f06: imul r10, rcx
    r10 = v3172;

    // 0x1427b6f0a: mov rbx, rcx
    rbx = v3539;

    // 0x1427b6f15: mov rdx, r9
    rdx = v3563;

    // 0x1427b6f22: mov rcx, rdx
    rcx = v3569;

    // 0x1427b6f25: sub rcx, r10
    rcx = t7;

    // 0x1427b6f28: add r10, rsi
    r10 = t8;

    // 0x1427b6f3a: mov r11, r14
    r11 = v3022;

    // 0x1427b6f40: mov rax, rsi
    rax = v3567;

    // 0x1427b6f4d: mov r13, rdi
    r13 = v2949;

    // 0x1427b6f63: imul r10, rbx
    r10 = v3645;

    // 0x1427b6f86: mov r10, r15
    r10 = v2818;

    // 0x1427b6f89: sub r10, r9
    r10 = t9;

    // 0x1427b6f8c: add rdx, r10
    rdx = t10;

    // 0x1427b6f99: add rsi, rdx
    rsi = t11;

    // 0x1427b6f9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2876;

    // 0x1427b6fb7: mov r15, rdx
    r15 = v3735;

    // 0x1427b6fc7: add rdx, r10
    rdx = t12;

    // 0x1427b6fd4: add rbx, rdx
    rbx = t13;

    // 0x1427b6fe1: imul rdx, qword ptr [rbp - 0xd0]
    rdx = t14;

    // 0x1427b6fe9: mov r8, rdx
    r8 = v3781;

    // 0x1427b6fef: add r8, r8
    r8 = v3787;

    // 0x1427b6ff2: lea r9, [rdx + r15]
    r9 = v3781;

    // 0x1427b6ff6: mov rsi, r9
    rsi = v3802;

    // 0x1427b6ff9: sub r9, r8
    r9 = v3802;

    // 0x1427b7003: mov r8, r15
    r8 = v3750;

    // 0x1427b700a: mov r14, rdx
    r14 = v3781;

    // 0x1427b700d: shr rdx, 0x21
    rdx = t15;

    // 0x1427b7022: mov r8, r15
    r8 = v3750;

    // 0x1427b702c: mov rax, r15
    rax = v3750;

    // 0x1427b7032: and rsi, rcx
    rsi = t16;

    // 0x1427b7035: shr r14, 0x22
    r14 = t17;

    // 0x1427b7040: adc r8d, r14d
    r8 = t18;

    // 0x1427b7043: and r9, rcx
    r9 = t19;

    // 0x1427b7049: sbb r8d, edx
    r8 = t18;

    // 0x1427b7050: shl r8, 0x22
    r8 = t20;

    // 0x1427b7054: or r8, r9
    r8 = t21;

    // 0x1427b7073: add rdx, r10
    rdx = t22;

    // 0x1427b7080: add rsi, rdx
    rsi = t23;

    // 0x1427b7087: mov r9, rdi
    r9 = v3727;

    // 0x1427b70b8: mov r8, r13
    r8 = v3626;

    // 0x1427b70bb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3022;

    // 0x1427b70c5: mov rdi, qword ptr [rbp - 8]
    rdi = v3009;

    // 0x1427b70c9: mov rdx, rdi
    rdx = v4088;

    // 0x1427b70d9: mov r13, qword ptr [rbp - 0x18]
    r13 = v3539;

    // 0x1427b70dd: imul rcx, r13
    rcx = v4051;

    // 0x1427b70e4: mov r11, qword ptr [rbp - 0x10]
    r11 = v2919;

    // 0x1427b70e8: imul rcx, r11
    rcx = v4116;

    // 0x1427b7111: mov r10, r8
    r10 = v4068;

    // 0x1427b7127: imul rcx, r13
    rcx = v4183;

    // 0x1427b712e: mov r13, rcx
    r13 = v4195;

    // 0x1427b7164: mov r8, rsi
    r8 = v4160;

    // 0x1427b7167: mov rdi, rsi
    rdi = v4160;

    // 0x1427b717b: mov r15, rdx
    r15 = v4280;

    // 0x1427b7182: mov rcx, rsi
    rcx = v4160;

    // 0x1427b719a: mov rsi, rcx
    rsi = v4324;

    // 0x1427b71a4: mov rbx, rax
    rbx = v4331;

    // 0x1427b71b2: add rbx, r9
    rbx = v4357;

    // 0x1427b71b5: mov rcx, rbx
    rcx = v4361;

    // 0x1427b71b8: add rbx, r15
    rbx = v4297;

    // 0x1427b71d0: add r12, r15
    r12 = v4379;

    // 0x1427b71e9: add r15, rdx
    r15 = v4406;

    // 0x1427b71ec: add r15, r12
    r15 = v4398;

    // 0x1427b71f3: add rax, r15
    rax = v4443;

    // 0x1427b71f6: imul r13, r11
    r13 = v4203;

    // 0x1427b720b: mov r15, rbx
    r15 = v4371;

    // 0x1427b722f: mov r13, rdx
    r13 = v4524;

    // 0x1427b7236: or r13, r15
    r13 = v4492;

    // 0x1427b7248: add rbx, rbx
    rbx = v4599;

    // 0x1427b724b: mov r12, rcx
    r12 = v4597;

    // 0x1427b724e: sub rcx, rbx
    rcx = v4597;

    // 0x1427b7251: mov rax, r15
    rax = v4492;

    // 0x1427b7260: mov rdx, r13
    rdx = v4590;

    // 0x1427b7263: mov rbx, r13
    rbx = v4590;

    // 0x1427b729f: or rax, rcx
    rax = v4727;

    // 0x1427b72a2: mov rdx, rax
    rdx = v4759;

    // 0x1427b72bb: mov rbx, rsi
    rbx = v4791;

    // 0x1427b72c9: mov rcx, r12
    rcx = v4804;

    // 0x1427b72d7: add rcx, r15
    rcx = v4817;

    // 0x1427b72da: mov rdi, rcx
    rdi = v4821;

    // 0x1427b72dd: add rcx, rbx
    rcx = v4797;

    // 0x1427b7314: mov rax, rcx
    rax = v4831;

    // 0x1427b731a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3806;

    // 0x1427b7321: sub r9, rcx
    r9 = v4929;

    // 0x1427b732a: mov rdx, rax
    rdx = v4922;

    // 0x1427b734a: mov rax, r9
    rax = v4931;

    // 0x1427b734d: and rax, r11
    rax = t24;

    // 0x1427b7353: mov r9, qword ptr [rbp - 0x30]
    r9 = v3931;

    // 0x1427b7357: adc r9d, 0
    r9 = t25;

    // 0x1427b735b: sub r9d, edx
    r9 = t25;

    // 0x1427b735e: shl r9, 0x22
    r9 = t26;

    // 0x1427b7362: or r9, rax
    r9 = t27;

    // 0x1427b736f: mov rsi, r9
    rsi = v5070;

    // 0x1427b7372: mov r8, r9
    r8 = v5070;

    // 0x1427b7375: xor rsi, rdx
    rsi = t28;

    // 0x1427b7378: imul rsi, rdx
    rsi = t29;

    // 0x1427b737c: mov rcx, rsi
    rcx = v5090;

    // 0x1427b737f: shr rcx, 0x3c
    rcx = t30;

    // 0x1427b7383: mov rax, rsi
    rax = v5090;

    // 0x1427b7386: shr rax, 0x20
    rax = t31;

    // 0x1427b738a: shr rax, cl
    rax = t32;

    // 0x1427b738d: xor rax, rsi
    rax = t33;

    // 0x1427b739a: mov rdi, r9
    rdi = v5070;

    // 0x1427b739d: xor rdi, rsi
    rdi = t34;

    // 0x1427b73a0: imul rdi, rsi
    rdi = t35;

    // 0x1427b73a4: mov rcx, rdi
    rcx = v5137;

    // 0x1427b73a7: shr rcx, 0x3c
    rcx = t36;

    // 0x1427b73ab: mov r11, rdi
    r11 = v5137;

    // 0x1427b73ae: shr r11, 0x20
    r11 = t37;

    // 0x1427b73b2: shr r11, cl
    r11 = t38;

    // 0x1427b73b5: imul rax, rdx
    rax = t39;

    // 0x1427b73b9: xor r11, rdi
    r11 = t40;

    // 0x1427b73bc: imul r11, rsi
    r11 = t41;

    // 0x1427b73c0: xor r11, rax
    r11 = t42;

    // 0x1427b73d2: sete dl
    rdx = t43;

    // 0x1427b73d5: mov ebx, edx
    rbx = t44;

    // 0x1427b73e7: mov rsi, r9
    rsi = v5070;

    // 0x1427b73ea: xor rsi, rdx
    rsi = t45;

    // 0x1427b73ed: imul rsi, rdx
    rsi = t46;

    // 0x1427b73f1: mov rcx, rsi
    rcx = v5228;

    // 0x1427b73f4: shr rcx, 0x3c
    rcx = t47;

    // 0x1427b73f8: mov rdi, rsi
    rdi = v5228;

    // 0x1427b73fb: shr rdi, 0x20
    rdi = t48;

    // 0x1427b73ff: shr rdi, cl
    rdi = t49;

    // 0x1427b7402: xor rdi, rsi
    rdi = t50;

    // 0x1427b7405: imul rdi, rdx
    rdi = t51;

    // 0x1427b7409: xor rdi, rax
    rdi = t52;

    // 0x1427b741b: sete dl
    rdx = t53;

    // 0x1427b741e: mov r12d, edx
    r12 = t54;

    // 0x1427b7431: mov rsi, r9
    rsi = v5070;

    // 0x1427b7434: xor rsi, rdx
    rsi = t55;

    // 0x1427b7437: imul rsi, rdx
    rsi = t56;

    // 0x1427b743b: mov rcx, rsi
    rcx = v5315;

    // 0x1427b743e: shr rcx, 0x3c
    rcx = t57;

    // 0x1427b7442: mov rdi, rsi
    rdi = v5315;

    // 0x1427b7445: shr rdi, 0x20
    rdi = t58;

    // 0x1427b7449: shr rdi, cl
    rdi = t59;

    // 0x1427b744c: xor rdi, rsi
    rdi = t60;

    // 0x1427b744f: imul rdi, rdx
    rdi = t61;

    // 0x1427b7453: xor rdi, rax
    rdi = t62;

    // 0x1427b7465: sete dl
    rdx = t63;

    // 0x1427b746f: mov rsi, qword ptr [rbp - 8]
    rsi = v3009;

    // 0x1427b747e: mov rcx, rsi
    rcx = v5408;

    // 0x1427b748e: and r12d, ebx
    r12 = t64;

    // 0x1427b7495: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3061;

    // 0x1427b749c: and ecx, edx
    rcx = t65;

    // 0x1427b749e: and ecx, r12d
    rcx = t66;

    // 0x1427b74a5: imul r14, rcx
    r14 = t67;

    // 0x1427b74a9: add rsi, r14
    rsi = t68;

    // 0x1427b74ac: mov r14, rsi
    r14 = v5476;

    // 0x1427b74c9: mov r13, r10
    r13 = v4164;

    // 0x1427b74ed: mov r9, rdx
    r9 = v5534;

    // 0x1427b74f0: mov r12, qword ptr [rbp - 0x50]
    r12 = v2876;

    // 0x1427b7502: mov r15, qword ptr [rbp - 0x28]
    r15 = v2983;

    // 0x1427b7506: mov rdi, r15
    rdi = v5552;

    // 0x1427b7509: xor rdi, rdx
    rdi = t69;

    // 0x1427b750c: imul rdi, rdx
    rdi = t70;

    // 0x1427b7510: mov rcx, rdi
    rcx = v5563;

    // 0x1427b7513: shr rcx, 0x3c
    rcx = t71;

    // 0x1427b7517: mov r10, rdi
    r10 = v5563;

    // 0x1427b751a: shr r10, 0x20
    r10 = t72;

    // 0x1427b751e: shr r10, cl
    r10 = t73;

    // 0x1427b7521: add r9, rsi
    r9 = v5542;

    // 0x1427b752b: xor r10, rdi
    r10 = t74;

    // 0x1427b752e: imul r10, rdx
    r10 = t75;

    // 0x1427b753c: mov rsi, r15
    rsi = v5552;

    // 0x1427b753f: xor rsi, rdx
    rsi = t76;

    // 0x1427b7542: imul rsi, rdx
    rsi = t77;

    // 0x1427b7546: mov rcx, rsi
    rcx = v5633;

    // 0x1427b7549: shr rcx, 0x3c
    rcx = t78;

    // 0x1427b754d: mov rdi, rsi
    rdi = v5633;

    // 0x1427b7550: shr rdi, 0x20
    rdi = t79;

    // 0x1427b7554: shr rdi, cl
    rdi = t80;

    // 0x1427b7557: xor rdi, rsi
    rdi = t81;

    // 0x1427b755a: mov r9, rdi
    r9 = v5662;

    // 0x1427b7567: mov rdi, r15
    rdi = v5552;

    // 0x1427b756a: xor rdi, rsi
    rdi = t82;

    // 0x1427b756d: imul rdi, rsi
    rdi = t83;

    // 0x1427b7571: mov rcx, rdi
    rcx = v5682;

    // 0x1427b7574: shr rcx, 0x3c
    rcx = t84;

    // 0x1427b7578: mov r11, rdi
    r11 = v5682;

    // 0x1427b757b: shr r11, 0x20
    r11 = t85;

    // 0x1427b757f: shr r11, cl
    r11 = t86;

    // 0x1427b7582: imul r9, rdx
    r9 = t87;

    // 0x1427b7586: xor r11, rdi
    r11 = t88;

    // 0x1427b7589: imul r11, rsi
    r11 = t89;

    // 0x1427b758d: xor r11, r10
    r11 = t90;

    // 0x1427b759a: mov rbx, r15
    rbx = v5552;

    // 0x1427b759d: xor rbx, rdi
    rbx = t91;

    // 0x1427b75a0: imul rbx, rdi
    rbx = t92;

    // 0x1427b75a4: mov rcx, rbx
    rcx = v5744;

    // 0x1427b75a7: shr rcx, 0x3c
    rcx = t93;

    // 0x1427b75ab: mov rsi, rbx
    rsi = v5744;

    // 0x1427b75ae: shr rsi, 0x20
    rsi = t94;

    // 0x1427b75b2: shr rsi, cl
    rsi = t95;

    // 0x1427b75bf: xor rdx, r11
    rdx = t96;

    // 0x1427b75c2: xor rsi, rbx
    rsi = t97;

    // 0x1427b75c5: imul rsi, rdi
    rsi = t98;

    // 0x1427b75c9: xor rsi, r10
    rsi = t99;

    // 0x1427b75d6: mov rbx, r15
    rbx = v5552;

    // 0x1427b75d9: xor rbx, rdi
    rbx = t100;

    // 0x1427b75dc: imul rbx, rdi
    rbx = t101;

    // 0x1427b75e0: mov rcx, rbx
    rcx = v5811;

    // 0x1427b75e3: shr rcx, 0x3c
    rcx = t102;

    // 0x1427b75e7: mov r11, rbx
    r11 = v5811;

    // 0x1427b75ea: shr r11, 0x20
    r11 = t103;

    // 0x1427b75ee: shr r11, cl
    r11 = t104;

    // 0x1427b75fb: xor rcx, rsi
    rcx = t105;

    // 0x1427b75fe: xor r11, rbx
    r11 = t106;

    // 0x1427b7601: imul r11, rdi
    r11 = t107;

    // 0x1427b7605: xor r9, r10
    r9 = t108;

    // 0x1427b760f: xor r11, r10
    r11 = t109;

    // 0x1427b7627: add rdi, r9
    rdi = t110;

    // 0x1427b763a: sete r9b
    r9 = t111;

    // 0x1427b763e: mov r15, r9
    r15 = v5927;

    // 0x1427b7643: or rcx, rdx
    rcx = t112;

    // 0x1427b7646: sete sil
    rsi = t113;

    // 0x1427b7654: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3599;

    // 0x1427b765b: mov r10, rbx
    r10 = v5949;

    // 0x1427b765e: xor r10, rdx
    r10 = v5947;

    // 0x1427b7665: mov rcx, r10
    rcx = v5960;

    // 0x1427b766c: mov r11, r10
    r11 = v5960;

    // 0x1427b7676: and r15d, esi
    r15 = t114;

    // 0x1427b768e: mov rsi, rbx
    rsi = v5949;

    // 0x1427b7691: mov r9, rbx
    r9 = v5949;

    // 0x1427b7694: xor rsi, rdx
    rsi = v6019;

    // 0x1427b769b: mov rcx, rsi
    rcx = v6032;

    // 0x1427b76a2: mov r14, rsi
    r14 = v6032;

    // 0x1427b76b3: imul rdi, r15
    rdi = t115;

    // 0x1427b76ba: mov r12, qword ptr [rbp - 0x10]
    r12 = v2919;

    // 0x1427b76d2: sub r10, rdi
    r10 = t116;

    // 0x1427b76d5: imul r10, rcx
    r10 = v6100;

    // 0x1427b76f8: mov rsi, r9
    rsi = v6023;

    // 0x1427b76fb: xor rsi, rdx
    rsi = v6138;

    // 0x1427b7702: mov rcx, rsi
    rcx = v6149;

    // 0x1427b7709: mov r14, rsi
    r14 = v6149;

    // 0x1427b773c: mov r14, r9
    r14 = v6023;

    // 0x1427b773f: xor r14, rsi
    r14 = v6222;

    // 0x1427b7746: mov rcx, r14
    rcx = v6233;

    // 0x1427b774d: mov r15, r14
    r15 = v6233;

    // 0x1427b777a: mov rbx, rcx
    rbx = v6301;

    // 0x1427b778e: mov rsi, r9
    rsi = v6023;

    // 0x1427b7791: xor rsi, rdx
    rsi = v6321;

    // 0x1427b7798: mov rcx, rsi
    rcx = v6332;

    // 0x1427b779f: mov r9, rsi
    r9 = v6332;

    // 0x1427b77b7: add r10, rdi
    r10 = t117;

    // 0x1427b77ba: mov rcx, r9
    rcx = v6372;

    // 0x1427b77bd: sub rcx, r10
    rcx = t118;

    // 0x1427b77ca: add rdi, rcx
    rdi = t119;

    // 0x1427b77cd: mov r9, qword ptr [rbp - 0x18]
    r9 = v3539;

    // 0x1427b77de: mov r11, qword ptr [rbp - 0x78]
    r11 = v3233;

    // 0x1427b77e2: xor r11, rdx
    r11 = v6427;

    // 0x1427b77e9: mov rcx, r11
    rcx = v6438;

    // 0x1427b77f0: mov rsi, r11
    rsi = v6438;

    // 0x1427b7809: add rdi, r10
    rdi = v6390;

    // 0x1427b780c: sub rsi, rdi
    rsi = t120;

    // 0x1427b7819: add rdx, rsi
    rdx = t121;

    // 0x1427b781c: imul rdx, r9
    rdx = v6507;

    // 0x1427b7820: mov r11, r9
    r11 = v6420;

    // 0x1427b782d: mov r10, r8
    r10 = v5081;

    // 0x1427b7830: xor r10, rsi
    r10 = t122;

    // 0x1427b7833: imul r10, rsi
    r10 = t123;

    // 0x1427b7837: mov rcx, r10
    rcx = v6532;

    // 0x1427b783a: shr rcx, 0x3c
    rcx = t124;

    // 0x1427b783e: mov r9, r10
    r9 = v6532;

    // 0x1427b7841: shr r9, 0x20
    r9 = t125;

    // 0x1427b7845: shr r9, cl
    r9 = t126;

    // 0x1427b7848: add rdx, rdi
    rdx = t127;

    // 0x1427b784b: xor r9, r10
    r9 = t128;

    // 0x1427b784e: imul r9, rsi
    r9 = t129;

    // 0x1427b7852: xor r9, rax
    r9 = t130;

    // 0x1427b7855: mov rsi, r9
    rsi = v6580;

    // 0x1427b785c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2876;

    // 0x1427b7862: mov r14, r13
    r14 = v5504;

    // 0x1427b7872: sub rax, rdx
    rax = t131;

    // 0x1427b787c: mov rbx, rcx
    rbx = v6623;

    // 0x1427b7886: sub rsi, rdx
    rsi = t132;

    // 0x1427b7889: sub rsi, rax
    rsi = v6642;

    // 0x1427b788f: mov r9, rdi
    r9 = v6600;

    // 0x1427b78a4: add rcx, rsi
    rcx = t133;

    // 0x1427b78af: sub rsi, rcx
    rsi = v6650;

    // 0x1427b78bc: add rdi, rsi
    rdi = t134;

    // 0x1427b78bf: add rdx, qword ptr [rbp - 0xa0]
    rdx = t135;

    // 0x1427b78c6: add rdx, rax
    rdx = v6719;

    // 0x1427b78c9: add rdx, rcx
    rdx = v6727;

    // 0x1427b78d6: add rax, rdx
    rax = t136;

    // 0x1427b78d9: mov r13, qword ptr [rbp - 8]
    r13 = v5454;

    // 0x1427b78e8: add rax, rdi
    rax = v6745;

    // 0x1427b78f9: add rsi, qword ptr [rbp - 0x20]
    rsi = t137;

    // 0x1427b7907: mov rdx, r14
    rdx = v6604;

    // 0x1427b790d: add rsi, rax
    rsi = t138;

    // 0x1427b7912: mov r9, r14
    r9 = v6604;

    // 0x1427b791b: mov rax, qword ptr [rbp - 0x40]
    rax = v3677;

    // 0x1427b7922: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2805;

    // 0x1427b7929: sub rax, rcx
    rax = t139;

    // 0x1427b7930: imul rax, r11
    rax = v6855;

    // 0x1427b7934: mov r15, rsi
    r15 = v6817;

    // 0x1427b7937: sub r15, rcx
    r15 = t140;

    // 0x1427b793a: sub r15, rax
    r15 = t141;

    // 0x1427b793d: mov rdx, r10
    rdx = v6669;

    // 0x1427b7940: or rdx, rbx
    rdx = v6629;

    // 0x1427b7947: mov rdi, rdx
    rdi = v6898;

    // 0x1427b794e: add r15, rax
    r15 = v6874;

    // 0x1427b7951: add rcx, r15
    rcx = t142;

    // 0x1427b7954: neg r15
    r15 = t143;

    // 0x1427b795b: add r15, rcx
    r15 = v6930;

    // 0x1427b797f: mov rax, rcx
    rax = v6969;

    // 0x1427b7982: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2889;

    // 0x1427b7989: sub rax, rcx
    rax = t144;

    // 0x1427b798c: imul rax, r11
    rax = v6992;

    // 0x1427b7990: add rax, rcx
    rax = t145;

    // 0x1427b79c3: and esi, ecx
    rsi = t146;

    // 0x1427b79cc: imul rdx, rsi
    rdx = t147;

    // 0x1427b79da: add rsi, rdx
    rsi = t148;

    // 0x1427b79ea: sub rcx, rax
    rcx = t149;

    // 0x1427b79ed: add rsi, rcx
    rsi = t150;

    // 0x1427b79f4: mov r9, rsi
    r9 = v7117;

    // 0x1427b7a01: mov rdi, r8
    rdi = v5081;

    // 0x1427b7a04: xor rdi, rdx
    rdi = t151;

    // 0x1427b7a07: imul rdi, rdx
    rdi = t152;

    // 0x1427b7a0b: mov rcx, rdi
    rcx = v7134;

    // 0x1427b7a0e: shr rcx, 0x3c
    rcx = t153;

    // 0x1427b7a12: mov rsi, rdi
    rsi = v7134;

    // 0x1427b7a15: shr rsi, 0x20
    rsi = t154;

    // 0x1427b7a19: shr rsi, cl
    rsi = t155;

    // 0x1427b7a1c: add r9, rax
    r9 = v7004;

    // 0x1427b7a2d: xor r8, rax
    r8 = t156;

    // 0x1427b7a30: imul r8, rax
    r8 = t157;

    // 0x1427b7a34: mov rcx, r8
    rcx = v7191;

    // 0x1427b7a37: shr rcx, 0x3c
    rcx = t158;

    // 0x1427b7a3b: mov r12, r8
    r12 = v7191;

    // 0x1427b7a3e: shr r12, 0x20
    r12 = t159;

    // 0x1427b7a42: shr r12, cl
    r12 = t160;

    // 0x1427b7a45: xor rsi, rdi
    rsi = t161;

    // 0x1427b7a48: imul rsi, rdx
    rsi = t162;

    // 0x1427b7a4c: xor r12, r8
    r12 = t163;

    // 0x1427b7a4f: imul r12, rax
    r12 = t164;

    // 0x1427b7a53: xor r12, rsi
    r12 = t165;

    // 0x1427b7a60: xor rax, r12
    rax = t166;

    // 0x1427b7a70: add r8, rax
    r8 = t167;

    // 0x1427b7a73: adc r11, -1
    r11 = t168;

    // 0x1427b7a7c: mov r10, r8
    r10 = v7267;

    // 0x1427b7a84: and r8, rax
    r8 = t169;

    // 0x1427b7a87: mov rcx, r8
    rcx = v7294;

    // 0x1427b7a8a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4273;

    // 0x1427b7a95: shr r10, 0x17
    r10 = t170;

    // 0x1427b7a99: and r10, rax
    r10 = t171;

    // 0x1427b7a9c: mov rax, r10
    rax = v7316;

    // 0x1427b7aa3: mov rdx, rax
    rdx = v7325;

    // 0x1427b7aaa: mov rsi, r8
    rsi = v7294;

    // 0x1427b7aad: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4324;

    // 0x1427b7ab8: mov r9, rsi
    r9 = v7342;

    // 0x1427b7abf: add r9, rcx
    r9 = v7305;

    // 0x1427b7ac2: mov r13, r9
    r13 = v7355;

    // 0x1427b7ac5: add r9, rdx
    r9 = v7331;

    // 0x1427b7acc: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4413;

    // 0x1427b7ad7: add rdx, rbx
    rdx = v7373;

    // 0x1427b7ade: add rsi, rdx
    rsi = v7383;

    // 0x1427b7ae5: add rsi, rdi
    rsi = v7406;

    // 0x1427b7aec: add rax, rsi
    rax = v7410;

    // 0x1427b7afc: mov rsi, r9
    rsi = v7365;

    // 0x1427b7b02: mov rbx, r9
    rbx = v7365;

    // 0x1427b7b12: mov r14d, r12d
    r14 = t172;

    // 0x1427b7b15: xor r14b, 3
    r14 = t173;

    // 0x1427b7b19: add r14b, 0x1e
    r14 = t174;

    // 0x1427b7b1d: mov edi, r14d
    rdi = t175;

    // 0x1427b7b20: and dil, 0x1f
    rdi = t176;

    // 0x1427b7b39: lea ecx, [rax + r14]
    rcx = t177;

    // 0x1427b7b3d: or al, r14b
    rax = t178;

    // 0x1427b7b40: mov r14d, ecx
    r14 = t177;

    // 0x1427b7b43: sub cl, al
    rcx = t179;

    // 0x1427b7b45: and r14b, 0x1f
    r14 = t180;

    // 0x1427b7b4f: and cl, 0x1f
    rcx = t179;

    // 0x1427b7b55: sbb al, 0
    rax = t181;

    // 0x1427b7b57: shl al, 5
    rax = t182;

    // 0x1427b7b5a: or al, cl
    rax = t182;

    // 0x1427b7b5c: mov ecx, r12d
    rcx = t183;

    // 0x1427b7b5f: xor cl, 0x7f
    rcx = t184;

    // 0x1427b7b62: add cl, 0x23
    rcx = t185;

    // 0x1427b7b65: mov r13, rdx
    r13 = v7515;

    // 0x1427b7b6c: or r13, rsi
    r13 = v7444;

    // 0x1427b7b72: mov ecx, eax
    rcx = t186;

    // 0x1427b7b7e: add r9, r9
    r9 = v7666;

    // 0x1427b7b81: mov rdi, rcx
    rdi = v7664;

    // 0x1427b7b84: sub rcx, r9
    rcx = v7664;

    // 0x1427b7b87: mov rax, rsi
    rax = v7444;

    // 0x1427b7b96: mov rdx, r13
    rdx = v7657;

    // 0x1427b7bd5: or rax, rcx
    rax = v7785;

    // 0x1427b7bd8: mov rcx, rax
    rcx = v7824;

    // 0x1427b7bee: mov rsi, rcx
    rsi = v7835;

    // 0x1427b7bf1: mov rdx, rcx
    rdx = v7835;

    // 0x1427b7c00: mov rcx, rax
    rcx = v7849;

    // 0x1427b7c07: mov rdi, rcx
    rdi = v7878;

    // 0x1427b7c0e: add rdi, rdx
    rdi = v7864;

    // 0x1427b7c11: mov rax, rsi
    rax = v7868;

    // 0x1427b7c18: add rax, rdi
    rax = v7891;

    // 0x1427b7c52: mov r8, qword ptr [rbp - 0x38]
    r8 = v4466;

    // 0x1427b7c5e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5592;

    // 0x1427b7c65: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5885;

    // 0x1427b7c74: or rsi, rax
    rsi = v7925;

    // 0x1427b7c85: mov rax, qword ptr [rbp - 0x68]
    rax = v7163;

    // 0x1427b7c89: sub rcx, rax
    rcx = t187;

    // 0x1427b7c8c: mov r8, qword ptr [rbp - 8]
    r8 = v6755;

    // 0x1427b7c94: add rcx, rax
    rcx = v8069;

    // 0x1427b7ca8: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2996;

    // 0x1427b7caf: sub rax, rdi
    rax = t188;

    // 0x1427b7cbc: add rsi, rax
    rsi = t189;

    // 0x1427b7cbf: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8114;

    // 0x1427b7cce: imul rdx, rdi
    rdx = t190;

    // 0x1427b7cd2: add rdi, rsi
    rdi = t191;

    // 0x1427b7cd5: sub rdx, rsi
    rdx = t192;

    // 0x1427b7cd8: mov rax, qword ptr [rbp - 0x20]
    rax = v6898;

    // 0x1427b7cdc: or rax, r8
    rax = v8079;

    // 0x1427b7ce7: add rdx, rdi
    rdx = v8132;

    // 0x1427b7cf0: mov rax, qword ptr [rbp - 0x40]
    rax = v3677;

    // 0x1427b7cfa: mov r9, rax
    r9 = v8182;

    // 0x1427b7d44: or rax, r11
    rax = v8298;

    // 0x1427b7d62: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2673;

    // 0x1427b7d69: mov r8, qword ptr [rbp - 0x10]
    r8 = v6777;

    // 0x1427b7d80: seta cl
    rcx = t193;

    // 0x1427b7d8d: sete dl
    rdx = t194;

    // 0x1427b7dac: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3035;

    // 0x1427b7db3: sub rdx, rsi
    rdx = t195;

    // 0x1427b7db6: add rdx, rcx
    rdx = v8477;

    // 0x1427b7db9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6519;

    // 0x1427b7dbd: imul rdx, rbx
    rdx = v8485;

    // 0x1427b7dc1: add rdx, rsi
    rdx = t196;

    // 0x1427b7dce: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6604;

    // 0x1427b7dd8: sub rsi, rdx
    rsi = t197;

    // 0x1427b7de5: add rcx, rsi
    rcx = t198;

    // 0x1427b7df0: add rcx, rdx
    rcx = v8499;

    // 0x1427b7dfd: xor rdx, r12
    rdx = t199;

    // 0x1427b7e0a: imul rsi, rdx
    rsi = t200;

    // 0x1427b7e0e: sub rdx, rcx
    rdx = t201;

    // 0x1427b7e1b: add rdi, rdx
    rdi = t202;

    // 0x1427b7e23: sub rsi, rcx
    rsi = t203;

    // 0x1427b7e26: sub rsi, rdi
    rsi = v8585;

    // 0x1427b7e33: add rdx, rsi
    rdx = t204;

    // 0x1427b7e36: add rdi, rcx
    rdi = v8540;

    // 0x1427b7e39: mov rsi, qword ptr [rbp - 8]
    rsi = v6755;

    // 0x1427b7e41: add rdi, rdx
    rdi = v8611;

    // 0x1427b7e58: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2792;

    // 0x1427b7e5f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3022;

    // 0x1427b7e80: add rdx, qword ptr [rbp - 0x120]
    rdx = t205;

    // 0x1427b7e87: mov r13d, edx
    r13 = t206;

    // 0x1427b7e8a: sub r13d, edi
    r13 = t207;

    // 0x1427b7e8d: mov r14, qword ptr [rbp - 0x28]
    r14 = v5990;

    // 0x1427b7e91: imul r13d, r14d
    r13 = t208;

    // 0x1427b7e95: add r13d, edi
    r13 = t209;

    // 0x1427b7e9c: shr rdx, 0x20
    rdx = t210;

    // 0x1427b7ea0: sub edx, edi
    rdx = t211;

    // 0x1427b7ea2: imul edx, r14d
    rdx = t212;

    // 0x1427b7ea6: add edx, edi
    rdx = t213;

    // 0x1427b7eb5: mov r15, qword ptr [rbp - 0x48]
    r15 = v3048;

    // 0x1427b7eb9: add r15, r10
    r15 = v8760;

    // 0x1427b7ec2: sub r9d, r13d
    r9 = t214;

    // 0x1427b7ec5: mov r11, qword ptr [rbp - 0x118]
    r11 = v6080;

    // 0x1427b7ecc: imul r9d, r11d
    r9 = t214;

    // 0x1427b7ed5: sub edi, edx
    rdi = t215;

    // 0x1427b7ed7: imul edi, r11d
    rdi = t215;

    // 0x1427b7ee8: imul r8, r14
    r8 = t216;

    // 0x1427b7ef6: add rdi, r8
    rdi = t217;

    // 0x1427b7ef9: imul rdi, r11
    rdi = v8825;

    // 0x1427b7f01: or r11, r14
    r11 = t218;

    // 0x1427b7f04: or r11, rbx
    r11 = t219;

    // 0x1427b7f07: mov r14, qword ptr [rbp - 0x110]
    r14 = v6301;

    // 0x1427b7f0e: or r11, r14
    r11 = v8855;

    // 0x1427b7f11: imul r11, r15
    r11 = t220;

    // 0x1427b7f15: mov rax, qword ptr [rbp - 0x88]
    rax = v7060;

    // 0x1427b7f1c: add rax, r10
    rax = t221;

    // 0x1427b7f1f: add r10, qword ptr [rbp - 0x140]
    r10 = v8760;

    // 0x1427b7f26: sub rax, r11
    rax = t222;

    // 0x1427b7f29: sub r10, r11
    r10 = t223;

    // 0x1427b7f2c: add r11, rcx
    r11 = t224;

    // 0x1427b7f2f: mov r15, qword ptr [rbp - 0x20]
    r15 = v6898;

    // 0x1427b7f37: sub r10, rax
    r10 = v8901;

    // 0x1427b7f3a: add r11, rax
    r11 = v8909;

    // 0x1427b7f47: add rcx, r11
    rcx = t225;

    // 0x1427b7f4e: add rcx, r10
    rcx = v8941;

    // 0x1427b7f51: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x1427b7f5f: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3061;

    // 0x1427b7f66: mov rax, qword ptr [rbp - 0x90]
    rax = v6969;

    // 0x1427b7f6d: sub rax, r11
    rax = t226;

    // 0x1427b7f70: imul rax, rbx
    rax = v8978;

    // 0x1427b7f7e: imul rcx, r11
    rcx = t227;

    // 0x1427b7f82: sub rcx, rax
    rcx = t228;

    // 0x1427b7f85: lea r10, [rax + r11]
    r10 = t229;

    // 0x1427b7f89: mov rax, qword ptr [rbp - 0x38]
    rax = v8150;

    // 0x1427b7f91: add rcx, r10
    rcx = v9004;

    // 0x1427b7fa5: mov r10, qword ptr [rbp - 0x168]
    r10 = v3074;

    // 0x1427b7fb4: add rcx, r10
    rcx = v9033;

    // 0x1427b7fbe: mov r10, qword ptr [rbp - 0x160]
    r10 = v3309;

    // 0x1427b7fc5: or r10, qword ptr [rbp - 0x180]
    r10 = v2951;

    // 0x1427b7fcc: or r10, qword ptr [rbp - 0x158]
    r10 = v3418;

    // 0x1427b7fd3: or r10, qword ptr [rbp - 0x150]
    r10 = v3522;

    // 0x1427b7fda: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3087;

    // 0x1427b7fe1: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3599;

    // 0x1427b7fe8: sub rcx, r12
    rcx = v9085;

    // 0x1427b7feb: or r10, r15
    r10 = v8917;

    // 0x1427b7fee: or r10, rsi
    r10 = v8619;

    // 0x1427b7ff5: add r10, r12
    r10 = v9087;

    // 0x1427b8009: mov r10, qword ptr [rbp - 0x178]
    r10 = v3100;

    // 0x1427b8010: imul rcx, r10
    rcx = t230;

    // 0x1427b8018: add rcx, r10
    rcx = v9136;

    // 0x1427b8022: mov rax, qword ptr [rbp - 0xd0]
    rax = v3113;

    // 0x1427b8029: mov r10, qword ptr [rbp - 0x130]
    r10 = v4160;

    // 0x1427b8030: sub r10, rax
    r10 = t231;

    // 0x1427b8033: imul r10, rbx
    r10 = v9169;

    // 0x1427b8037: add r10, rax
    r10 = t232;

    // 0x1427b8044: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3957;

    // 0x1427b804b: imul rax, rcx
    rax = t233;

    // 0x1427b804f: sub rcx, r10
    rcx = t234;

    // 0x1427b8056: sub rax, r10
    rax = t235;

    // 0x1427b8059: add r10, rcx
    r10 = v9181;

    // 0x1427b805c: sub rax, rcx
    rax = v9209;

    // 0x1427b805f: mov r12, rsi
    r12 = v8619;

    // 0x1427b8066: add rax, r10
    rax = v9217;

    // 0x1427b8070: add r9d, r13d
    r9 = t236;

    // 0x1427b807d: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2792;

    // 0x1427b808d: sub ecx, r9d
    rcx = t237;

    // 0x1427b8094: add ecx, r9d
    rcx = t236;

    // 0x1427b8097: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2876;

    // 0x1427b80a4: mov r9d, dword ptr [rbp - 0x30]
    r9 = t238;

    // 0x1427b80a8: and r9d, dword ptr [rbp - 0x98]
    r9 = t239;

    // 0x1427b80b7: sub esi, ecx
    rsi = t240;

    // 0x1427b80bd: add esi, ecx
    rsi = t236;

    // 0x1427b80c5: mov ecx, dword ptr [rbp - 0x40]
    rcx = t215;

    // 0x1427b80c8: add ecx, edx
    rcx = t241;

    // 0x1427b80ce: sub eax, ecx
    rax = t242;

    // 0x1427b80d4: add eax, ecx
    rax = t241;

    // 0x1427b80db: sub ecx, eax
    rcx = t243;

    // 0x1427b80e1: add ecx, eax
    rcx = t241;

    // 0x1427b80fa: mov r11, r12
    r11 = v9233;

    // 0x1427b810a: add rcx, rax
    rcx = v9461;

    // 0x1427b8132: add rax, qword ptr [rbp - 0x78]
    rax = t244;

    // 0x1427b813d: mov r12, rdi
    r12 = v8961;

    // 0x1427b814a: imul rax, qword ptr [rbp - 0x28]
    rax = t245;

    // 0x1427b814f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8833;

    // 0x1427b8153: sub r8, rdi
    r8 = t246;

    // 0x1427b8160: add rcx, r8
    rcx = t247;

    // 0x1427b8167: sub r8, rcx
    r8 = v9540;

    // 0x1427b8174: add rdx, r8
    rdx = t248;

    // 0x1427b8177: imul rdx, rbx
    rdx = v9572;

    // 0x1427b817b: sub r8, rdx
    r8 = t249;

    // 0x1427b8188: add rsi, r8
    rsi = t250;

    // 0x1427b818f: sub r8, rsi
    r8 = v9584;

    // 0x1427b819c: add r9, r8
    r9 = t251;

    // 0x1427b81a3: add rax, qword ptr [rbp - 0x58]
    rax = t252;

    // 0x1427b81a7: add rax, rdi
    rax = t253;

    // 0x1427b81aa: add rax, rcx
    rax = v9636;

    // 0x1427b81ad: add rax, rdx
    rax = t254;

    // 0x1427b81b0: add rax, rsi
    rax = v9652;

    // 0x1427b81b3: add rax, qword ptr [rbp - 0x10]
    rax = t255;

    // 0x1427b81c1: add rcx, r9
    rcx = v9676;

    // 0x1427b81c4: add rcx, rax
    rcx = t256;

    // 0x1427b81ce: pop rbp
    rbp = v2057;

    // 0x1403bbda6: mov rsp, r12
    rsp = v9530;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6950;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8085;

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
    rsi = v8172;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8625;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8953;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9012;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9043;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9115;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9146;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9239;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9726;

    // 0x14014ff7b: mov rax, rcx
    rax = v9720;

    // 0x14014ff88: mov r10, rsi
    r10 = v9854;

    // 0x14014ff8b: imul r10, r8
    r10 = t257;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9862;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t258;

    // 0x14014ff96: mov rcx, r10
    rcx = v9862;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t259;

    // 0x14014ff9d: shr rbx, cl
    rbx = t260;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9776;

    // 0x14014ffa3: xor rbx, r10
    rbx = t261;

    // 0x14014ffa6: imul rbx, r8
    rbx = t262;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t263;

    // 0x14014ffad: shl rax, 0x30
    rax = t264;

    // 0x14014ffb1: or rax, r9
    rax = t265;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t266;

    // 0x14014ffc9: neg rcx
    rcx = t267;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t268;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t269;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t270;

    // 0x14014fff8: imul rdx, rbx
    rdx = t271;

    // 0x140150003: sub r9, rdx
    r9 = t272;

    // 0x140150006: mov rdx, rax
    rdx = v9918;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v9981;

    // 0x140097d94: mov rax, rcx
    rax = v9958;

    // 0x140097da1: mov r10, rcx
    r10 = v9958;

    // 0x140097da4: imul r10, rdx
    r10 = t273;

    // 0x140097da8: mov rsi, r10
    rsi = v10039;

    // 0x140097dab: shr rsi, 0x20
    rsi = t274;

    // 0x140097daf: mov rcx, r10
    rcx = v10039;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t275;

    // 0x140097db6: shr rsi, cl
    rsi = t276;

    // 0x140097db9: xor rsi, r10
    rsi = t277;

    // 0x140097dbc: imul rsi, rdx
    rsi = t278;

    // 0x140097dc0: xor rsi, rax
    rsi = t279;

    // 0x140097dcd: imul rax, rsi
    rax = t280;

    // 0x140097ddb: xor rcx, rax
    rcx = t281;

    // 0x140097de8: imul rax, rsi
    rax = t282;

    // 0x140097df6: xor r11, rax
    r11 = t283;

    // 0x140097e03: imul rax, rsi
    rax = t284;

    // 0x140097e11: xor rsi, rax
    rsi = t285;

    // 0x140097e14: mov r10, rcx
    r10 = v10094;

    // 0x140097e1c: mov rax, r10
    rax = v10131;

    // 0x140097e1f: mul r9
    rax = t286;
    rdx = t287;

    // 0x140097e22: div r8
    rax = t288;
    rdx = t289;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x140488401: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412c7ba1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412c7bb2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427b6c58: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427b6c67: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x39;
    *(uint8_t*)0x7fff001fed96 = 0x48;
    *(uint8_t*)0x7fff001fed95 = 0x99;
    *(uint8_t*)0x7fff001fed94 = 0x7b;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x6b;
    *(uint8_t*)0x7fff001fed91 = 0x51;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1427b6c73: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t374;
    *(uint8_t*)0x7fff001feda6 = t375;
    *(uint8_t*)0x7fff001feda5 = t376;
    *(uint8_t*)0x7fff001feda4 = t377;
    *(uint8_t*)0x7fff001feda3 = t378;
    *(uint8_t*)0x7fff001feda2 = t379;
    *(uint8_t*)0x7fff001feda1 = t380;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1427b6cba: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd64f68247ce6c09a;

    // 0x1427b6cc1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2876;

    // 0x1427b6cca: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t381;
    *(uint8_t*)0x7fff001fedae = t382;
    *(uint8_t*)0x7fff001fedad = t383;
    *(uint8_t*)0x7fff001fedac = t384;
    *(uint8_t*)0x7fff001fedab = t385;
    *(uint8_t*)0x7fff001fedaa = t386;
    *(uint8_t*)0x7fff001feda9 = t387;
    *(uint64_t*)0x7fff001feda8 = v2889;

    // 0x1427b6cdd: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1a8ebf719b7a54ca;

    // 0x1427b6ce4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2919;

    // 0x1427b6cf5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1a8ebf719b7a54c9;

    // 0x1427b6cff: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2951;

    // 0x1427b6d15: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t388;
    *(uint8_t*)0x7fff001fee0e = t389;
    *(uint8_t*)0x7fff001fee0d = t390;
    *(uint8_t*)0x7fff001fee0c = t391;
    *(uint8_t*)0x7fff001fee0b = t392;
    *(uint8_t*)0x7fff001fee0a = t393;
    *(uint8_t*)0x7fff001fee09 = t394;
    *(uint64_t*)0x7fff001fee08 = v2983;

    // 0x1427b6d21: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t395;
    *(uint8_t*)0x7fff001fed0e = t396;
    *(uint8_t*)0x7fff001fed0d = t397;
    *(uint8_t*)0x7fff001fed0c = t398;
    *(uint8_t*)0x7fff001fed0b = t399;
    *(uint8_t*)0x7fff001fed0a = t400;
    *(uint8_t*)0x7fff001fed09 = t401;
    *(uint64_t*)0x7fff001fed08 = v2996;

    // 0x1427b6d30: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3009;

    // 0x1427b6d3c: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3022;

    // 0x1427b6d48: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t402;
    *(uint8_t*)0x7fff001fecfe = t403;
    *(uint8_t*)0x7fff001fecfd = t404;
    *(uint8_t*)0x7fff001fecfc = t405;
    *(uint8_t*)0x7fff001fecfb = t406;
    *(uint8_t*)0x7fff001fecfa = t407;
    *(uint8_t*)0x7fff001fecf9 = t408;
    *(uint64_t*)0x7fff001fecf8 = v3035;

    // 0x1427b6d57: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3048;

    // 0x1427b6d63: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t409;
    *(uint8_t*)0x7fff001fed5e = t410;
    *(uint8_t*)0x7fff001fed5d = t411;
    *(uint8_t*)0x7fff001fed5c = t412;
    *(uint8_t*)0x7fff001fed5b = t413;
    *(uint8_t*)0x7fff001fed5a = t414;
    *(uint8_t*)0x7fff001fed59 = t415;
    *(uint64_t*)0x7fff001fed58 = v3061;

    // 0x1427b6d72: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3074;

    // 0x1427b6d81: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t416;
    *(uint8_t*)0x7fff001fecc6 = t417;
    *(uint8_t*)0x7fff001fecc5 = t418;
    *(uint8_t*)0x7fff001fecc4 = t419;
    *(uint8_t*)0x7fff001fecc3 = t420;
    *(uint8_t*)0x7fff001fecc2 = t421;
    *(uint8_t*)0x7fff001fecc1 = t422;
    *(uint64_t*)0x7fff001fecc0 = v3087;

    // 0x1427b6d90: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t423;
    *(uint8_t*)0x7fff001fecbe = t424;
    *(uint8_t*)0x7fff001fecbd = t425;
    *(uint8_t*)0x7fff001fecbc = t426;
    *(uint8_t*)0x7fff001fecbb = t427;
    *(uint8_t*)0x7fff001fecba = t428;
    *(uint8_t*)0x7fff001fecb9 = t429;
    *(uint64_t*)0x7fff001fecb8 = v3100;

    // 0x1427b6d9f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t430;
    *(uint8_t*)0x7fff001fed66 = t431;
    *(uint8_t*)0x7fff001fed65 = t432;
    *(uint8_t*)0x7fff001fed64 = t433;
    *(uint8_t*)0x7fff001fed63 = t434;
    *(uint8_t*)0x7fff001fed62 = t435;
    *(uint8_t*)0x7fff001fed61 = t436;
    *(uint64_t*)0x7fff001fed60 = v3113;

    // 0x1427b6dca: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t437;
    *(uint8_t*)0x7fff001fee16 = t438;
    *(uint8_t*)0x7fff001fee15 = t439;
    *(uint8_t*)0x7fff001fee14 = t440;
    *(uint8_t*)0x7fff001fee13 = t441;
    *(uint8_t*)0x7fff001fee12 = t442;
    *(uint8_t*)0x7fff001fee11 = t443;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1427b6e54: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3309;

    // 0x1427b6e65: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3233;

    // 0x1427b6e8e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3271;

    // 0x1427b6ea4: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3418;

    // 0x1427b6eee: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b6ef5: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3522;

    // 0x1427b6f0d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3539;

    // 0x1427b6f33: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3599;

    // 0x1427b6f75: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3677;

    // 0x1427b6fb3: mov qword ptr [rsi + r9], rdx
    *(uint64_t*)0x7fff001fedd0 = v3735;

    // 0x1427b6ffc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t444;
    *(uint8_t*)0x7fff001fed9e = t445;
    *(uint8_t*)0x7fff001fed9d = t446;
    *(uint8_t*)0x7fff001fed9c = t447;
    *(uint8_t*)0x7fff001fed9b = t448;
    *(uint8_t*)0x7fff001fed9a = t449;
    *(uint8_t*)0x7fff001fed99 = t450;
    *(uint64_t*)0x7fff001fed98 = v3806;

    // 0x1427b7025: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3750;

    // 0x1427b703d: cmp rsi, rax
    *(bytes<0>*)<sym> = v3878;

    // 0x1427b7040: adc r8d, r14d
    *(bytes<0>*)<sym> = t451;

    // 0x1427b7046: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b704c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t452;
    *(uint8_t*)0x7fff001fee06 = t453;
    *(uint8_t*)0x7fff001fee05 = t454;
    *(uint8_t*)0x7fff001fee04 = t455;
    *(uint8_t*)0x7fff001fee03 = t456;
    *(uint8_t*)0x7fff001fee02 = t457;
    *(uint8_t*)0x7fff001fee01 = t458;
    *(uint64_t*)0x7fff001fee00 = v3931;

    // 0x1427b705b: mov qword ptr [rbx + r14], r8
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v3957;

    // 0x1427b705f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t459;
    *(uint8_t*)0x7fff001fecee = t460;
    *(uint8_t*)0x7fff001feced = t461;
    *(uint8_t*)0x7fff001fecec = t462;
    *(uint8_t*)0x7fff001feceb = t463;
    *(uint8_t*)0x7fff001fecea = t464;
    *(uint8_t*)0x7fff001fece9 = t465;
    *(uint64_t*)0x7fff001fece8 = v3957;

    // 0x1427b708a: mov qword ptr [rsi + r14], r8
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v3957;

    // 0x1427b713e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4207;

    // 0x1427b7174: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4273;

    // 0x1427b7185: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4160;

    // 0x1427b719d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4324;

    // 0x1427b71c2: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1427b71db: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4413;

    // 0x1427b71fa: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4466;

    // 0x1427b7213: cmp r9, rcx
    *(bytes<0>*)<sym> = v4357;

    // 0x1427b7219: cmp r15, rcx
    *(bytes<0>*)<sym> = v4492;

    // 0x1427b728a: cmp r12, rdx
    *(bytes<0>*)<sym> = v4697;

    // 0x1427b7292: cmp r12, rcx
    *(bytes<0>*)<sym> = v4697;

    // 0x1427b7333: cmp r15, rdi
    *(bytes<0>*)<sym> = v4817;

    // 0x1427b7339: cmp rax, rdi
    *(bytes<0>*)<sym> = v4922;

    // 0x1427b7341: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1427b7350: cmp rax, rcx
    *(bytes<0>*)<sym> = v5029;

    // 0x1427b7357: adc r9d, 0
    *(bytes<0>*)<sym> = t466;

    // 0x1427b73cf: cmp r11, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1427b73d5: mov ebx, edx
    *(bytes<0>*)<sym> = t468;

    // 0x1427b73d7: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t468;

    // 0x1427b7418: cmp rdi, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x1427b741e: mov r12d, edx
    *(bytes<0>*)<sym> = t470;

    // 0x1427b7421: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t471;
    *(uint32_t*)0x7fff001fed84 = t470;

    // 0x1427b7462: cmp rdi, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x1427b7468: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t473;

    // 0x1427b748e: and r12d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x1427b7491: mov dword ptr [rbp - 0x68], r12d
    *(uint8_t*)0x7fff001fedcb = t475;
    *(uint8_t*)0x7fff001fedca = t476;
    *(uint8_t*)0x7fff001fedc9 = t477;
    *(uint32_t*)0x7fff001fedc8 = v5428;

    // 0x1427b749c: and ecx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x1427b749e: and ecx, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x1427b74a1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t480;
    *(uint8_t*)0x7fff001fee2e = t481;
    *(uint8_t*)0x7fff001fee2d = t482;
    *(uint8_t*)0x7fff001fee2c = t483;
    *(uint8_t*)0x7fff001fee2b = t484;
    *(uint8_t*)0x7fff001fee2a = t485;
    *(uint8_t*)0x7fff001fee29 = t486;
    *(uint64_t*)0x7fff001fee28 = v5454;

    // 0x1427b7524: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v5592;

    // 0x1427b7608: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t487;
    *(uint8_t*)0x7fff001fed16 = t488;
    *(uint8_t*)0x7fff001fed15 = t489;
    *(uint8_t*)0x7fff001fed14 = t490;
    *(uint8_t*)0x7fff001fed13 = t491;
    *(uint8_t*)0x7fff001fed12 = t492;
    *(uint8_t*)0x7fff001fed11 = t493;
    *(uint64_t*)0x7fff001fed10 = v5860;

    // 0x1427b7616: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5885;

    // 0x1427b7637: cmp r11, rsi
    *(bytes<0>*)<sym> = t494;

    // 0x1427b7676: and r15d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x1427b7679: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t496;
    *(uint8_t*)0x7fff001fee0e = t497;
    *(uint8_t*)0x7fff001fee0d = t498;
    *(uint8_t*)0x7fff001fee0c = t499;
    *(uint8_t*)0x7fff001fee0b = t500;
    *(uint8_t*)0x7fff001fee0a = t501;
    *(uint8_t*)0x7fff001fee09 = t502;
    *(uint64_t*)0x7fff001fee08 = v5990;

    // 0x1427b76c1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6080;

    // 0x1427b76e8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5c19786560737300;

    // 0x1427b772c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6321b8c02138a8c;

    // 0x1427b776b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7793819cb7eb103b;

    // 0x1427b777d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6301;

    // 0x1427b77b3: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x91;
    *(uint8_t*)0x7fff001fedb6 = 0xa2;
    *(uint8_t*)0x7fff001fedb5 = 0x24;
    *(uint8_t*)0x7fff001fedb4 = 0x5a;
    *(uint8_t*)0x7fff001fedb3 = 0xb;
    *(uint8_t*)0x7fff001fedb2 = 0x34;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = v6372;

    // 0x1427b7858: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t503;
    *(uint8_t*)0x7fff001fedbe = t504;
    *(uint8_t*)0x7fff001fedbd = t505;
    *(uint8_t*)0x7fff001fedbc = t506;
    *(uint8_t*)0x7fff001fedbb = t507;
    *(uint8_t*)0x7fff001fedba = t508;
    *(uint8_t*)0x7fff001fedb9 = t509;
    *(uint64_t*)0x7fff001fedb8 = v6580;

    // 0x1427b787f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6623;

    // 0x1427b78ab: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6669;

    // 0x1427b78e4: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6755;

    // 0x1427b78eb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
    *(uint64_t*)0x7fff001fee20 = v6777;

    // 0x1427b792c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6519;

    // 0x1427b794a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6898;

    // 0x1427b7978: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x6e;
    *(uint8_t*)0x7fff001feda6 = 0xe;
    *(uint8_t*)0x7fff001feda5 = 0xf6;
    *(uint8_t*)0x7fff001feda4 = 0x51;
    *(uint8_t*)0x7fff001feda3 = 0x5c;
    *(uint8_t*)0x7fff001feda2 = 0x70;
    *(uint8_t*)0x7fff001feda1 = 0x10;
    *(uint64_t*)0x7fff001feda0 = v6969;

    // 0x1427b79b0: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x91;
    *(uint8_t*)0x7fff001fed7e = 0x22;
    *(uint8_t*)0x7fff001fed7d = 0xde;
    *(uint8_t*)0x7fff001fed7c = 0x1a;
    *(uint8_t*)0x7fff001fed7b = 0x9;
    *(uint8_t*)0x7fff001fed7a = 0xb9;
    *(uint8_t*)0x7fff001fed79 = 0x91;
    *(uint64_t*)0x7fff001fed78 = v6604;

    // 0x1427b79c3: and esi, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1427b79c5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t518;
    *(uint8_t*)0x7fff001fedae = t519;
    *(uint8_t*)0x7fff001fedad = t520;
    *(uint8_t*)0x7fff001fedac = t521;
    *(uint8_t*)0x7fff001fedab = t522;
    *(uint8_t*)0x7fff001fedaa = t523;
    *(uint8_t*)0x7fff001feda9 = t524;
    *(uint64_t*)0x7fff001feda8 = v7060;

    // 0x1427b7a1f: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t525;
    *(uint8_t*)0x7fff001fedce = t526;
    *(uint8_t*)0x7fff001fedcd = t527;
    *(uint8_t*)0x7fff001fedcc = t528;
    *(uint8_t*)0x7fff001fedcb = t529;
    *(uint8_t*)0x7fff001fedca = t530;
    *(uint8_t*)0x7fff001fedc9 = t531;
    *(uint64_t*)0x7fff001fedc8 = v7163;

    // 0x1427b7b12: mov r14d, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x1427b7b1d: mov edi, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x1427b7b26: cmp rcx, r13
    *(bytes<0>*)<sym> = v7305;

    // 0x1427b7b2c: cmp rsi, r13
    *(bytes<0>*)<sym> = v7444;

    // 0x1427b7b39: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t533;

    // 0x1427b7b49: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b7b52: cmp r14b, cl
    *(bytes<0>*)<sym> = t534;

    // 0x1427b7b5c: mov ecx, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x1427b7b72: mov ecx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1427b7bbc: cmp rdi, rbx
    *(bytes<0>*)<sym> = v7755;

    // 0x1427b7bc4: cmp rdi, rcx
    *(bytes<0>*)<sym> = v7755;

    // 0x1427b7c47: cmp rdx, rdi
    *(bytes<0>*)<sym> = v7864;

    // 0x1427b7c59: cmp rax, rdi
    *(bytes<0>*)<sym> = v7925;

    // 0x1427b7c6c: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8034;

    // 0x1427b7cdf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8150;

    // 0x1427b7d16: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b7d1f: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1427b7d47: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b7d4e: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b7d5f: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x1427b7d6d: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t536;
    *(uint8_t*)0x7fff001fee46 = t537;
    *(uint8_t*)0x7fff001fee45 = t538;
    *(uint8_t*)0x7fff001fee44 = t539;
    *(uint8_t*)0x7fff001fee43 = t540;
    *(uint8_t*)0x7fff001fee42 = t541;
    *(uint8_t*)0x7fff001fee41 = t542;
    *(uint64_t*)0x7fff001fee40 = v8362;

    // 0x1427b7d71: mov qword ptr [r13 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t543;
    *(uint8_t*)0x7fff001fee4e = t544;
    *(uint8_t*)0x7fff001fee4d = t545;
    *(uint8_t*)0x7fff001fee4c = t546;
    *(uint8_t*)0x7fff001fee4b = t547;
    *(uint8_t*)0x7fff001fee4a = t548;
    *(uint8_t*)0x7fff001fee49 = t549;
    *(uint64_t*)0x7fff001fee48 = v6950;

    // 0x1427b7d75: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t550;
    *(uint8_t*)0x7fff001fee76 = t551;
    *(uint8_t*)0x7fff001fee75 = t552;
    *(uint8_t*)0x7fff001fee74 = t553;
    *(uint8_t*)0x7fff001fee73 = t554;
    *(uint8_t*)0x7fff001fee72 = t555;
    *(uint8_t*)0x7fff001fee71 = t556;
    *(uint64_t*)0x7fff001fee70 = v8085;

    // 0x1427b7d79: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t557;
    *(uint8_t*)0x7fff001feece = t558;
    *(uint8_t*)0x7fff001feecd = t559;
    *(uint8_t*)0x7fff001feecc = t560;
    *(uint8_t*)0x7fff001feecb = t561;
    *(uint8_t*)0x7fff001feeca = t562;
    *(uint8_t*)0x7fff001feec9 = t563;
    *(uint64_t*)0x7fff001feec8 = v8172;

    // 0x1427b7d87: test edi, 0x1ff80001
    *(bytes<0>*)<sym> = 0x1ff80001;

    // 0x1427b7e44: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t564;
    *(uint8_t*)0x7fff001fef2e = t565;
    *(uint8_t*)0x7fff001fef2d = t566;
    *(uint8_t*)0x7fff001fef2c = t567;
    *(uint8_t*)0x7fff001fef2b = t568;
    *(uint8_t*)0x7fff001fef2a = t569;
    *(uint8_t*)0x7fff001fef29 = t570;
    *(uint64_t*)0x7fff001fef28 = v8625;

    // 0x1427b7e87: mov r13d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1427b7e8a: sub r13d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x1427b7e91: imul r13d, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x1427b7e95: add r13d, edi
    *(bytes<0>*)<sym> = t574;

    // 0x1427b7ea0: sub edx, edi
    *(bytes<0>*)<sym> = t575;

    // 0x1427b7ea2: imul edx, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x1427b7ea6: add edx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x1427b7ec2: sub r9d, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x1427b7ed5: sub edi, edx
    *(bytes<0>*)<sym> = t579;

    // 0x1427b7edb: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint32_t*)0x7fff001fedf0 = v8797;

    // 0x1427b7efd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t583;
    *(uint8_t*)0x7fff001fedee = t584;
    *(uint8_t*)0x7fff001feded = t585;
    *(uint8_t*)0x7fff001fedec = t586;
    *(uint8_t*)0x7fff001fedeb = t587;
    *(uint8_t*)0x7fff001fedea = t588;
    *(uint8_t*)0x7fff001fede9 = t589;
    *(uint64_t*)0x7fff001fede8 = v8833;

    // 0x1427b7f58: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t590;
    *(uint8_t*)0x7fff001fef36 = t591;
    *(uint8_t*)0x7fff001fef35 = t592;
    *(uint8_t*)0x7fff001fef34 = t593;
    *(uint8_t*)0x7fff001fef33 = t594;
    *(uint8_t*)0x7fff001fef32 = t595;
    *(uint8_t*)0x7fff001fef31 = t596;
    *(uint64_t*)0x7fff001fef30 = v8953;

    // 0x1427b7f94: mov qword ptr [rdi + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t597;
    *(uint8_t*)0x7fff001fef46 = t598;
    *(uint8_t*)0x7fff001fef45 = t599;
    *(uint8_t*)0x7fff001fef44 = t600;
    *(uint8_t*)0x7fff001fef43 = t601;
    *(uint8_t*)0x7fff001fef42 = t602;
    *(uint8_t*)0x7fff001fef41 = t603;
    *(uint64_t*)0x7fff001fef40 = v9012;

    // 0x1427b7fb7: mov qword ptr [rdi + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9043;

    // 0x1427b7ff8: mov qword ptr [rdi + 0x150], r10
    *(uint64_t*)0x7fff001fef90 = v9115;

    // 0x1427b801b: mov qword ptr [rdi + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t604;
    *(uint8_t*)0x7fff001fef9e = t605;
    *(uint8_t*)0x7fff001fef9d = t606;
    *(uint8_t*)0x7fff001fef9c = t607;
    *(uint8_t*)0x7fff001fef9b = t608;
    *(uint8_t*)0x7fff001fef9a = t609;
    *(uint8_t*)0x7fff001fef99 = t610;
    *(uint64_t*)0x7fff001fef98 = v9146;

    // 0x1427b8069: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t611;
    *(uint8_t*)0x7fff001fefb6 = t612;
    *(uint8_t*)0x7fff001fefb5 = t613;
    *(uint8_t*)0x7fff001fefb4 = t614;
    *(uint8_t*)0x7fff001fefb3 = t615;
    *(uint8_t*)0x7fff001fefb2 = t616;
    *(uint8_t*)0x7fff001fefb1 = t617;
    *(uint64_t*)0x7fff001fefb0 = v9239;

    // 0x1427b8070: add r9d, r13d
    *(bytes<0>*)<sym> = t618;

    // 0x1427b808d: sub ecx, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x1427b80a4: mov r9d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t473;

    // 0x1427b80a8: and r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t620;

    // 0x1427b80b7: sub esi, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x1427b80bf: mov dword ptr [rdi + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = t622;
    *(uint8_t*)0x7fff001fefda = t623;
    *(uint8_t*)0x7fff001fefd9 = t624;
    *(uint32_t*)0x7fff001fefd8 = v9258;

    // 0x1427b80c8: add ecx, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1427b80ce: sub eax, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x1427b80db: sub ecx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x1427b80e3: mov dword ptr [rdi + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t628;
    *(uint8_t*)0x7fff001fefde = t629;
    *(uint8_t*)0x7fff001fefdd = t630;
    *(uint8_t*)0x7fff001fefdc = t631;
    *(uint32_t*)0x7fff001fefdc = v9376;

    // 0x1427b810d: mov qword ptr [rdi + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9469;

    // 0x1427b811e: mov qword ptr [rdi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9488;

    // 0x1427b8136: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v9511;

    // 0x1403bbda9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x1403bbdae;

    // 0x1403bbdb6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1403bbdba;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t639;
    *(uint8_t*)0x7fff001feff6 = t640;
    *(uint8_t*)0x7fff001feff5 = t641;
    *(uint8_t*)0x7fff001feff4 = t642;
    *(uint8_t*)0x7fff001feff3 = t643;
    *(uint8_t*)0x7fff001feff2 = t644;
    *(uint8_t*)0x7fff001feff1 = t645;
    *(uint64_t*)0x7fff001feff0 = v9732;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t646;
    *(uint8_t*)0x7fff001fefee = t647;
    *(uint8_t*)0x7fff001fefed = t648;
    *(uint8_t*)0x7fff001fefec = t649;
    *(uint8_t*)0x7fff001fefeb = t650;
    *(uint8_t*)0x7fff001fefea = t651;
    *(uint8_t*)0x7fff001fefe9 = t652;
    *(uint64_t*)0x7fff001fefe8 = v9740;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t653;
    *(uint8_t*)0x7fff001fefe6 = t654;
    *(uint8_t*)0x7fff001fefe5 = t655;
    *(uint8_t*)0x7fff001fefe4 = t656;
    *(uint8_t*)0x7fff001fefe3 = t657;
    *(uint8_t*)0x7fff001fefe2 = t658;
    *(uint8_t*)0x7fff001fefe1 = t659;
    *(uint64_t*)0x7fff001fefe0 = v9772;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9770;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t660;
    *(uint8_t*)0x7fff001fefa6 = t661;
    *(uint8_t*)0x7fff001fefa5 = t662;
    *(uint8_t*)0x7fff001fefa4 = t663;
    *(uint8_t*)0x7fff001fefa3 = t664;
    *(uint8_t*)0x7fff001fefa2 = t665;
    *(uint8_t*)0x7fff001fefa1 = t666;
    *(uint64_t*)0x7fff001fefa0 = v9854;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t667;
    *(uint8_t*)0x7fff001fef9e = t668;
    *(uint8_t*)0x7fff001fef9d = t669;
    *(uint8_t*)0x7fff001fef9c = t670;
    *(uint8_t*)0x7fff001fef9b = t671;
    *(uint8_t*)0x7fff001fef9a = t672;
    *(uint8_t*)0x7fff001fef99 = t673;
    *(uint64_t*)0x7fff001fef98 = v9891;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t674;
    *(uint8_t*)0x7fff001fef96 = t675;
    *(uint8_t*)0x7fff001fef95 = t676;
    *(uint8_t*)0x7fff001fef94 = t677;
    *(uint8_t*)0x7fff001fef93 = t678;
    *(uint8_t*)0x7fff001fef92 = t679;
    *(uint8_t*)0x7fff001fef91 = t680;
    *(uint64_t*)0x7fff001fef90 = v9904;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t681;
```
