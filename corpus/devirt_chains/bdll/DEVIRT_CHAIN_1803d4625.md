# Devirtualized pseudocode — chain bdll_1803d4625

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d4625` |
| seed | `0xef2817d337455e1c` |
| insns_emulated | `4000` |
| expected_insns | `974` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181202cd4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3468 |
| raw mem_writes | 3664 |
| stmts after lifting | 7132 |
| constant-only writes before fold | 5070 |
| constant-only writes after fold  | 5070 |
| byte-stores coalesced | 370 |
| stmts killed by DCE | 3856 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff090
   rcx = 0x7
   rdx = 0x706416b9006e4322
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feb18
   rip = 0x181202cd8
```

## CSE common sub-expressions

```
    t1 = (v2958 ^ v2818)
    t2 = concat(extract<63:8>(v2966), 0x0)
    t3 = (v3409 ^ v3407)
    t4 = (v3411 * v3407)
    t5 = (v3422 >> 0x3c)
    t6 = (v3431 >> 0x20)
    t7 = (v3433 >> (zext<64>(extract<7:0>(v3424)) & 0x3f))
    t8 = (v3440 ^ v3418)
    t9 = (v3447 * v3407)
   t10 = (v3460 ^ v3458)
   t11 = (v3462 * v3458)
   t12 = (v3473 >> 0x3c)
   t13 = (v3482 >> 0x20)
   t14 = (v3484 >> (zext<64>(extract<7:0>(v3475)) & 0x3f))
   t15 = (v3491 ^ v3469)
   t16 = (v3498 * v3458)
   t17 = (v3505 ^ v3454)
   t18 = (v3520 ^ v3518)
   t19 = (v3522 * v3518)
   t20 = (v3533 >> 0x3c)
   t21 = (v3542 >> 0x20)
   t22 = (v3544 >> (zext<64>(extract<7:0>(v3535)) & 0x3f))
   t23 = (v3558 ^ v3509)
   t24 = (v3551 ^ v3529)
   t25 = (v3580 * v3518)
   t26 = (v3587 ^ v3516)
   t27 = (v3611 ^ v3609)
   t28 = (v3613 * v3609)
   t29 = (v3624 >> 0x3c)
   t30 = (v3633 >> 0x20)
   t31 = (v3635 >> (zext<64>(extract<7:0>(v3626)) & 0x3f))
   t32 = (v3649 ^ v3591)
   t33 = (v3642 ^ v3620)
   t34 = (v3669 * v3609)
   t35 = (v3676 ^ v3516)
   t36 = (v3687 ^ v3680)
   t37 = (v3651 | v3567)
   t38 = (v3720 | v3689)
   t39 = concat(0x0, ((v3732 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4988)
   t41 = zext<?>(v4991)
   t42 = zext<?>(v4999)
   t43 = zext<?>(v5002)
   t44 = (v5010 >> 0x17)
   t45 = zext<?>(v5019)
   t46 = zext<?>(v5022)
   t47 = zext<?>(v5038)
   t48 = zext<?>(v5049)
   t49 = (v5039 << 0x17)
   t50 = (v5057 | v5003)
   t51 = (v5071 >> 0x2e)
   t52 = zext<?>(v5094)
   t53 = (v5124 & v5064)
   t54 = (v5095 << 0x2e)
   t55 = (v5126 - v5180)
   t56 = (v5182 + v5133)
   t57 = (v5280 ^ v5278)
   t58 = (v5282 * v5278)
   t59 = (v5293 >> 0x3c)
   t60 = (v5302 >> 0x20)
   t61 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t62 = (v5311 ^ v5289)
   t63 = (v5340 * v5278)
   t64 = (v5347 ^ v3516)
   t65 = (v5407 + v5399)
   t66 = (v5742 >> 0x34)
   t67 = (v5782 - v5744)
   t68 = (v5851 & v5849)
   t69 = (0x8 + v3405)
   t70 = (v5860 & v5849)
   t71 = (v5871 - v5869)
   t72 = (v3405 >> 0x28)
   t73 = zext<?>(v5907)
   t74 = (v5908 << 0x28)
   t75 = (v5916 | v5862)
   t76 = (v5923 - v5869)
   t77 = (v5981 ^ v2818)
   t78 = (v6012 * v5989)
   t79 = (v5989 - v6004)
   t80 = (v6014 - v6004)
   t81 = (v6131 & v6139)
   t82 = (v6148 - v6141)
   t83 = (v6191 - v6141)
   t84 = (v6215 + v6207)
   t85 = (v6290 - v6139)
   t86 = (v6304 - v6139)
   t87 = (v7034 - v7036)
   t88 = (v7030 - v7036)
   t89 = (v7164 | v3560)
   t90 = (v7166 | v3651)
   t91 = concat(0x0, ((v7202 == 0) ? 0x1 : 0x0))
   t92 = concat(0x0, (((v7202 == 0) ? 0x1 : 0x0) | 0x1))
   t93 = concat(0x0, ((((v7202 == 0) ? 0x1 : 0x0) | 0x1) & 0x41))
   t94 = zext<?>(v7367)
   t95 = (v7377 * v7110)
   t96 = extract<127:64>((zext<?>(v7377) * 0xc9d8d533847166c4))
   t97 = (v7388 + v4880)
   t98 = ((v7393 + v4903) + zext<?>(v7403))
   t99 = (v7441 - v7439)
  t100 = (v7451 + v7443)
  t101 = zext<?>(v7814)
  t102 = (v7929 * v7927)
  t103 = (v7935 >> 0x20)
  t104 = (v7944 >> 0x3c)
  t105 = (v7937 >> (zext<64>(extract<7:0>(v7946)) & 0x3f))
  t106 = (v7953 ^ v7931)
  t107 = (v7964 * v7927)
  t108 = (v7971 ^ v7921)
  t109 = (v7917 << 0x34)
  t110 = (v7982 | v7772)
  t111 = (v7996 * v7975)
  t112 = (v8002 ^ v7998)
  t113 = (v7960 * v7975)
  t114 = (v8031 ^ v7923)
  t115 = zext<?>(v8053)
  t116 = zext<?>(v8058)
  t117 = zext<?>(v9657)
  t118 = (v9662 ^ v9660)
  t119 = (v9666 * v9660)
  t120 = (v9677 >> 0x3c)
  t121 = (v9686 >> 0x20)
  t122 = (v9688 >> (zext<64>(extract<7:0>(v9679)) & 0x3f))
  t123 = (v9704 ^ v9702)
  t124 = (v9706 * v9702)
  t125 = (v9717 >> 0x3c)
  t126 = (v9726 >> 0x20)
  t127 = (v9728 >> (zext<64>(extract<7:0>(v9719)) & 0x3f))
  t128 = (v9695 ^ v9673)
  t129 = (v9742 * v9660)
  t130 = (v9735 ^ v9713)
  t131 = (v9753 * v9702)
  t132 = (v9760 ^ v9749)
  t133 = (v9771 ^ v9764)
  t134 = (v9793 ^ v9780)
  t135 = (v9795 * v9780)
  t136 = (v9806 >> 0x3c)
  t137 = (v9815 >> 0x20)
  t138 = (v9817 >> (zext<64>(extract<7:0>(v9808)) & 0x3f))
  t139 = (v9824 ^ v9802)
  t140 = (v9831 * v9780)
  t141 = (v9838 ^ v9749)
  t142 = (v9860 ^ v9853)
  t143 = (v9862 | v9773)
  t144 = concat(0x0, ((v9881 == 1) ? 0x1 : 0x0))
  t145 = (v9887 ^ v9885)
  t146 = (v9889 * v9885)
  t147 = (v9900 >> 0x3c)
  t148 = (v9909 >> 0x20)
  t149 = (v9911 >> (zext<64>(extract<7:0>(v9902)) & 0x3f))
  t150 = (v9918 ^ v9896)
  t151 = (v9925 * v9885)
  t152 = (v9932 ^ v9749)
  t153 = concat(0x0, ((v9951 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v9957)
  t155 = (v9982 ^ v9980)
  t156 = (v9986 * v9980)
  t157 = (v9997 >> 0x3c)
  t158 = (v10006 >> 0x20)
  t159 = (v10008 >> (zext<64>(extract<7:0>(v9999)) & 0x3f))
  t160 = (v10024 ^ v10022)
  t161 = (v10028 * v10022)
  t162 = (v10039 >> 0x3c)
  t163 = (v10048 >> 0x20)
  t164 = (v10050 >> (zext<64>(extract<7:0>(v10041)) & 0x3f))
  t165 = (v10015 ^ v9993)
  t166 = (v10064 * v9980)
  t167 = (v10057 ^ v10035)
  t168 = (v10075 * v10022)
  t169 = (v10082 ^ v10071)
  t170 = (v10093 ^ v10086)
  t171 = (v10115 ^ v10102)
  t172 = (v10117 * v10102)
  t173 = (v10128 >> 0x3c)
  t174 = (v10137 >> 0x20)
  t175 = (v10139 >> (zext<64>(extract<7:0>(v10130)) & 0x3f))
  t176 = (v10146 ^ v10124)
  t177 = (v10153 * v10102)
  t178 = (v10160 ^ v10071)
  t179 = (v10182 ^ v10164)
  t180 = (v10184 | v10095)
  t181 = concat(extract<63:8>(v10095), ((v10216 == 1) ? 0x1 : 0x0))
  t182 = (v10222 ^ v10220)
  t183 = (v10224 * v10220)
  t184 = (v10235 >> 0x3c)
  t185 = (v10244 >> 0x20)
  t186 = (v10246 >> (zext<64>(extract<7:0>(v10237)) & 0x3f))
  t187 = (v10253 ^ v10231)
  t188 = (v10260 * v10220)
  t189 = concat(extract<63:8>(v10095), (((v10216 == 1) ? 0x1 : 0x0) & 0x1))
  t190 = (v10267 ^ v10071)
  t191 = concat(0x0, ((v10293 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v10300)
  t193 = zext<?>(v10303)
  t194 = (v10335 | v10322)
  t195 = (v10355 * v10337)
  t196 = (v10361 + v10357)
  t197 = (v10363 * v8146)
  t198 = (v13086 & v13088)
  t199 = (v13082 >> 0x2a)
  t200 = zext<?>(v13112)
  t201 = (v13113 << 0x2a)
  t202 = (v13121 | v13090)
  t203 = (v13135 - v13128)
  t204 = (v13149 - v13128)
  t205 = (v14157 ^ v14155)
  t206 = (v14159 * v14155)
  t207 = (v14170 >> 0x3c)
  t208 = (v14179 >> 0x20)
  t209 = (v14181 >> (zext<64>(extract<7:0>(v14172)) & 0x3f))
  t210 = (v14188 ^ v14166)
  t211 = (v14211 * v14155)
  t212 = (v14218 ^ v9749)
  t213 = (v14431 + v14264)
  t214 = (v14441 * v14433)
  t215 = (v14641 - v14443)
  t216 = (v14691 + v14643)
  t217 = (v15024 - v15031)
  t218 = (v15047 + v15039)
  t219 = -(v15069)
  t220 = (v14433 - v15061)
  t221 = (v15139 + v15131)
  t222 = (v15151 ^ v15149)
  t223 = (v15153 * v15149)
  t224 = (v15164 >> 0x3c)
  t225 = (v15173 >> 0x20)
  t226 = (v15175 >> (zext<64>(extract<7:0>(v15166)) & 0x3f))
  t227 = (v15182 ^ v15160)
  t228 = (v15189 * v15149)
  t229 = (v15196 ^ v10071)
  t230 = (v15218 - v15061)
  t231 = (v15236 - v15244)
  t232 = (v15256 + v15248)
  t233 = (v15061 + v10490)
  t234 = (v15274 + v15244)
  t235 = (v15290 + v15282)
  t236 = (v15258 * v10304)
  t237 = (v15292 + v15300)
  t238 = (v14514 * v15087)
  t239 = (v15339 * v15335)
  t240 = (v15341 + v15325)
  t241 = (v15353 * v15335)
  t242 = (v15355 + v15331)
  t243 = (v15835 + v15395)
  t244 = (v15878 * v15880)
  t245 = (v15880 + v15395)
  t246 = (v15882 + v15395)
  t247 = (v15988 + v16014)
  t248 = (v16004 - v16014)
  t249 = (v16026 * v10304)
  t250 = (v16034 + v16018)
  t251 = (v16098 & v16100)
  t252 = (v16102 + v16102)
  t253 = (v16090 + v16100)
  t254 = (v16117 - v16109)
  t255 = (v16100 >> 0x29)
  t256 = zext<?>(v16151)
  t257 = (v16119 & v16159)
  t258 = (v16129 >> 0x2a)
  t259 = zext<?>(v16197)
  t260 = (v16121 & v16159)
  t261 = zext<?>(v16221)
  t262 = (v16222 << 0x2a)
  t263 = (v16230 | v16206)
  t264 = (v16271 - v16237)
  t265 = (v16294 - v16237)
  t266 = (v16237 + v16290)
  t267 = (v16296 - v16290)
  t268 = (v16312 * v10337)
  t269 = (v16320 + v16304)
  t270 = (v16651 * v10304)
  t271 = (v16699 + v16707)
  t272 = (v16730 * v16732)
  t273 = (v16740 * v16732)
  t274 = (v16746 * v16742)
  t275 = (v16742 * v16752)
  t276 = (v16754 + v16734)
  t277 = (v16775 * v16732)
  t278 = (v16777 + v16748)
  t279 = (v16752 * v16732)
  t280 = (v16813 * v16732)
  t281 = (v16809 + v16801)
  t282 = (v16815 + v16801)
  t283 = (v16875 * v10337)
  t284 = (v16883 + v16867)
  t285 = (v16953 * v16738)
  t286 = (v16967 - v16961)
  t287 = (v17073 + v16993)
  t288 = concat(extract<63:8>(v23652), 0x1)
  t289 = (v23878 - v23880)
  t290 = (v23882 + v23871)
  t291 = (v23890 + v23898)
  t292 = (v23936 - v23924)
  t293 = (v23949 - v23924)
  t294 = -(v23924)
  t295 = (v24023 * v24031)
  t296 = (v24033 + v24015)
  t297 = (v24058 - v24064)
  t298 = (v24066 + v16481)
  t299 = (v24074 + v24082)
  t300 = (v24060 - v24064)
  t301 = (v24064 + v24092)
  t302 = (v24096 - v24092)
  t303 = (v24120 + v24112)
  t304 = (v24122 * v10304)
  t305 = (v24130 + v24104)
  t306 = (v24146 ^ v24142)
  t307 = (v24148 * v24142)
  t308 = (v24159 >> 0x3c)
  t309 = (v24168 >> 0x20)
  t310 = (v24170 >> (zext<64>(extract<7:0>(v24161)) & 0x3f))
  t311 = (v24177 ^ v24155)
  t312 = (v24193 * v24142)
  t313 = (v24206 ^ v24204)
  t314 = (v24208 * v24204)
  t315 = (v24219 >> 0x3c)
  t316 = (v24215 >> 0x20)
  t317 = (v24230 >> (zext<64>(extract<7:0>(v24223)) & 0x3f))
  t318 = (v24237 ^ v24221)
  t319 = (v24244 * v24204)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2054)
  t363 = extract<55:48>(v2054)
  t364 = extract<47:40>(v2054)
  t365 = extract<39:32>(v2054)
  t366 = extract<31:24>(v2054)
  t367 = extract<23:16>(v2054)
  t368 = extract<15:8>(v2054)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2247)
  t377 = extract<55:48>(v2247)
  t378 = extract<47:40>(v2247)
  t379 = extract<39:32>(v2247)
  t380 = extract<31:24>(v2247)
  t381 = extract<23:16>(v2247)
  t382 = extract<15:8>(v2247)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2053)
  t391 = extract<55:48>(v2053)
  t392 = extract<47:40>(v2053)
  t393 = extract<39:32>(v2053)
  t394 = extract<31:24>(v2053)
  t395 = extract<23:16>(v2053)
  t396 = extract<15:8>(v2053)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v2818)
  t405 = extract<55:48>(v2818)
  t406 = extract<47:40>(v2818)
  t407 = extract<39:32>(v2818)
  t408 = extract<31:24>(v2818)
  t409 = extract<23:16>(v2818)
  t410 = extract<15:8>(v2818)
  t411 = extract<63:56>(v2966)
  t412 = extract<55:48>(v2966)
  t413 = extract<47:40>(v2966)
  t414 = extract<39:32>(v2966)
  t415 = extract<31:24>(v2966)
  t416 = extract<23:16>(v2966)
  t417 = extract<15:8>(v2966)
  t418 = extract<63:56>(v3560)
  t419 = extract<55:48>(v3560)
  t420 = extract<47:40>(v3560)
  t421 = extract<39:32>(v3560)
  t422 = extract<31:24>(v3560)
  t423 = extract<23:16>(v3560)
  t424 = extract<15:8>(v3560)
  t425 = extract<63:56>(v3516)
  t426 = extract<55:48>(v3516)
  t427 = extract<47:40>(v3516)
  t428 = extract<39:32>(v3516)
  t429 = extract<31:24>(v3516)
  t430 = extract<23:16>(v3516)
  t431 = extract<15:8>(v3516)
  t432 = extract<63:56>(v3651)
  t433 = extract<55:48>(v3651)
  t434 = extract<47:40>(v3651)
  t435 = extract<39:32>(v3651)
  t436 = extract<31:24>(v3651)
  t437 = extract<23:16>(v3651)
  t438 = extract<15:8>(v3651)
  t439 = extract<63:56>(v3689)
  t440 = extract<55:48>(v3689)
  t441 = extract<47:40>(v3689)
  t442 = extract<39:32>(v3689)
  t443 = extract<31:24>(v3689)
  t444 = extract<23:16>(v3689)
  t445 = extract<15:8>(v3689)
  t446 = extract<63:56>(v4632)
  t447 = extract<55:48>(v4632)
  t448 = extract<47:40>(v4632)
  t449 = extract<39:32>(v4632)
  t450 = extract<31:24>(v4632)
  t451 = extract<23:16>(v4632)
  t452 = extract<15:8>(v4632)
  t453 = extract<63:56>(v4658)
  t454 = extract<55:48>(v4658)
  t455 = extract<47:40>(v4658)
  t456 = extract<39:32>(v4658)
  t457 = extract<31:24>(v4658)
  t458 = extract<23:16>(v4658)
  t459 = extract<15:8>(v4658)
  t460 = extract<63:56>(v4671)
  t461 = extract<55:48>(v4671)
  t462 = extract<47:40>(v4671)
  t463 = extract<39:32>(v4671)
  t464 = extract<31:24>(v4671)
  t465 = extract<23:16>(v4671)
  t466 = extract<15:8>(v4671)
  t467 = extract<63:56>(v4684)
  t468 = extract<55:48>(v4684)
  t469 = extract<47:40>(v4684)
  t470 = extract<39:32>(v4684)
  t471 = extract<31:24>(v4684)
  t472 = extract<23:16>(v4684)
  t473 = extract<15:8>(v4684)
  t474 = extract<63:56>(v4697)
  t475 = extract<55:48>(v4697)
  t476 = extract<47:40>(v4697)
  t477 = extract<39:32>(v4697)
  t478 = extract<31:24>(v4697)
  t479 = extract<23:16>(v4697)
  t480 = extract<15:8>(v4697)
  t481 = extract<63:56>(v4710)
  t482 = extract<55:48>(v4710)
  t483 = extract<47:40>(v4710)
  t484 = extract<39:32>(v4710)
  t485 = extract<31:24>(v4710)
  t486 = extract<23:16>(v4710)
  t487 = extract<15:8>(v4710)
  t488 = extract<63:56>(v4736)
  t489 = extract<55:48>(v4736)
  t490 = extract<47:40>(v4736)
  t491 = extract<39:32>(v4736)
  t492 = extract<31:24>(v4736)
  t493 = extract<23:16>(v4736)
  t494 = extract<15:8>(v4736)
  t495 = extract<63:56>(v4779)
  t496 = extract<55:48>(v4779)
  t497 = extract<47:40>(v4779)
  t498 = extract<39:32>(v4779)
  t499 = extract<31:24>(v4779)
  t500 = extract<23:16>(v4779)
  t501 = extract<15:8>(v4779)
  t502 = extract<31:0>(v3405)
  t503 = (v4988 & 0x7fffff)
  t504 = extract<31:0>((0x108 + v3405))
  t505 = (v4999 & 0x7fffff)
  t506 = extract<31:0>(v5012)
  t507 = (v5019 & 0x7fffff)
  t508 = (v5002 - v4991)
  t509 = (extract<31:0>(v5012) + zext<?>(v5032))
  t510 = (v5038 & 0x7fffff)
  t511 = (v5049 - v5022)
  t512 = (extract<31:0>(v5073) + zext<?>(v5082))
  t513 = extract<63:56>(v5351)
  t514 = extract<55:48>(v5351)
  t515 = extract<47:40>(v5351)
  t516 = extract<39:32>(v5351)
  t517 = extract<31:24>(v5351)
  t518 = extract<23:16>(v5351)
  t519 = extract<15:8>(v5351)
  t520 = extract<63:56>(v5830)
  t521 = extract<55:48>(v5830)
  t522 = extract<47:40>(v5830)
  t523 = extract<39:32>(v5830)
  t524 = extract<31:24>(v5830)
  t525 = extract<23:16>(v5830)
  t526 = extract<15:8>(v5830)
  t527 = (v5862 - v5853)
  t528 = (extract<31:0>(v5892) + zext<?>(v5901))
  t529 = extract<63:56>(v6101)
  t530 = extract<55:48>(v6101)
  t531 = extract<47:40>(v6101)
  t532 = extract<39:32>(v6101)
  t533 = extract<31:24>(v6101)
  t534 = extract<23:16>(v6101)
  t535 = extract<15:8>(v6101)
  t536 = extract<63:56>(v6269)
  t537 = extract<55:48>(v6269)
  t538 = extract<47:40>(v6269)
  t539 = extract<39:32>(v6269)
  t540 = extract<31:24>(v6269)
  t541 = extract<23:16>(v6269)
  t542 = extract<15:8>(v6269)
  t543 = extract<63:56>(v6372)
  t544 = extract<55:48>(v6372)
  t545 = extract<47:40>(v6372)
  t546 = extract<39:32>(v6372)
  t547 = extract<31:24>(v6372)
  t548 = extract<23:16>(v6372)
  t549 = extract<15:8>(v6372)
  t550 = extract<63:56>(v7219)
  t551 = extract<55:48>(v7219)
  t552 = extract<47:40>(v7219)
  t553 = extract<39:32>(v7219)
  t554 = extract<31:24>(v7219)
  t555 = extract<23:16>(v7219)
  t556 = extract<15:8>(v7219)
  t557 = extract<63:56>(v7232)
  t558 = extract<55:48>(v7232)
  t559 = extract<47:40>(v7232)
  t560 = extract<39:32>(v7232)
  t561 = extract<31:24>(v7232)
  t562 = extract<23:16>(v7232)
  t563 = extract<15:8>(v7232)
  t564 = extract<63:56>(v7245)
  t565 = extract<55:48>(v7245)
  t566 = extract<47:40>(v7245)
  t567 = extract<39:32>(v7245)
  t568 = extract<31:24>(v7245)
  t569 = extract<23:16>(v7245)
  t570 = extract<15:8>(v7245)
  t571 = extract<63:56>(v7271)
  t572 = extract<55:48>(v7271)
  t573 = extract<47:40>(v7271)
  t574 = extract<39:32>(v7271)
  t575 = extract<31:24>(v7271)
  t576 = extract<23:16>(v7271)
  t577 = extract<15:8>(v7271)
  t578 = extract<63:56>(v6514)
  t579 = extract<55:48>(v6514)
  t580 = extract<47:40>(v6514)
  t581 = extract<39:32>(v6514)
  t582 = extract<31:24>(v6514)
  t583 = extract<23:16>(v6514)
  t584 = extract<15:8>(v6514)
  t585 = extract<63:56>(v7078)
  t586 = extract<55:48>(v7078)
  t587 = extract<47:40>(v7078)
  t588 = extract<39:32>(v7078)
  t589 = extract<31:24>(v7078)
  t590 = extract<23:16>(v7078)
  t591 = extract<15:8>(v7078)
  t592 = ((((v7202 == 0) ? 0x1 : 0x0) | 0x1) & 0x41)
  t593 = zext<?>(v7366)
  t594 = extract<63:56>(v7409)
  t595 = extract<55:48>(v7409)
  t596 = extract<47:40>(v7409)
  t597 = extract<39:32>(v7409)
  t598 = extract<31:24>(v7409)
  t599 = extract<23:16>(v7409)
  t600 = extract<15:8>(v7409)
  t601 = extract<63:56>(v7401)
  t602 = extract<55:48>(v7401)
  t603 = extract<47:40>(v7401)
  t604 = extract<39:32>(v7401)
  t605 = extract<31:24>(v7401)
  t606 = extract<23:16>(v7401)
  t607 = extract<15:8>(v7401)
  t608 = concat(v7418, v7419, v7420, v7421, v7422, v7423, v7424, v7425, v7429, v7430, v7431, v7432, v7433, v7434, v7435, v7436)
  t609 = extract<63:56>(v7778)
  t610 = extract<55:48>(v7778)
  t611 = extract<47:40>(v7778)
  t612 = extract<39:32>(v7778)
  t613 = extract<31:24>(v7778)
  t614 = extract<23:16>(v7778)
  t615 = extract<15:8>(v7778)
  t616 = extract<63:56>(v7782)
  t617 = extract<55:48>(v7782)
  t618 = extract<47:40>(v7782)
  t619 = extract<39:32>(v7782)
  t620 = extract<31:24>(v7782)
  t621 = extract<23:16>(v7782)
  t622 = extract<15:8>(v7782)
  t623 = extract<63:56>(v7798)
  t624 = extract<55:48>(v7798)
  t625 = extract<47:40>(v7798)
  t626 = extract<39:32>(v7798)
  t627 = extract<31:24>(v7798)
  t628 = extract<23:16>(v7798)
  t629 = extract<15:8>(v7798)
  t630 = extract<63:56>(v7756)
  t631 = extract<55:48>(v7756)
  t632 = extract<47:40>(v7756)
  t633 = extract<39:32>(v7756)
  t634 = extract<31:24>(v7756)
  t635 = extract<23:16>(v7756)
  t636 = extract<15:8>(v7756)
  t637 = extract<63:56>(v7790)
  t638 = extract<55:48>(v7790)
  t639 = extract<47:40>(v7790)
  t640 = extract<39:32>(v7790)
  t641 = extract<31:24>(v7790)
  t642 = extract<23:16>(v7790)
  t643 = extract<15:8>(v7790)
  t644 = -(v8004)
  t645 = extract<63:56>(v8035)
  t646 = extract<55:48>(v8035)
  t647 = extract<47:40>(v8035)
  t648 = extract<39:32>(v8035)
  t649 = extract<31:24>(v8035)
  t650 = extract<23:16>(v8035)
  t651 = extract<15:8>(v8035)
  t652 = (extract<31:0>(v7975) * 0x9f683947)
  t653 = (0xc3a8354 ^ v8053)
  t654 = extract<63:56>(v8137)
  t655 = extract<55:48>(v8137)
  t656 = extract<47:40>(v8137)
  t657 = extract<39:32>(v8137)
  t658 = extract<31:24>(v8137)
  t659 = extract<23:16>(v8137)
  t660 = extract<15:8>(v8137)
  t661 = extract<63:56>(v8093)
  t662 = extract<55:48>(v8093)
  t663 = extract<47:40>(v8093)
  t664 = extract<39:32>(v8093)
  t665 = extract<31:24>(v8093)
  t666 = extract<23:16>(v8093)
  t667 = extract<15:8>(v8093)
  t668 = extract<63:56>(v8217)
  t669 = extract<55:48>(v8217)
  t670 = extract<47:40>(v8217)
  t671 = extract<39:32>(v8217)
  t672 = extract<31:24>(v8217)
  t673 = extract<23:16>(v8217)
  t674 = extract<15:8>(v8217)
  t675 = extract<63:56>(v8134)
  t676 = extract<55:48>(v8134)
  t677 = extract<47:40>(v8134)
  t678 = extract<39:32>(v8134)
  t679 = extract<31:24>(v8134)
  t680 = extract<23:16>(v8134)
  t681 = extract<15:8>(v8134)
  t682 = extract<63:56>(v8077)
  t683 = extract<55:48>(v8077)
  t684 = extract<47:40>(v8077)
  t685 = extract<39:32>(v8077)
  t686 = extract<31:24>(v8077)
  t687 = extract<23:16>(v8077)
  t688 = extract<15:8>(v8077)
  t689 = extract<63:56>(v8079)
  t690 = extract<55:48>(v8079)
  t691 = extract<47:40>(v8079)
  t692 = extract<39:32>(v8079)
  t693 = extract<31:24>(v8079)
  t694 = extract<23:16>(v8079)
  t695 = extract<15:8>(v8079)
  t696 = extract<63:56>(v8004)
  t697 = extract<55:48>(v8004)
  t698 = extract<47:40>(v8004)
  t699 = extract<39:32>(v8004)
  t700 = extract<31:24>(v8004)
  t701 = extract<23:16>(v8004)
  t702 = extract<15:8>(v8004)
  t703 = extract<63:56>(v8149)
  t704 = extract<55:48>(v8149)
  t705 = extract<47:40>(v8149)
  t706 = extract<39:32>(v8149)
  t707 = extract<31:24>(v8149)
  t708 = extract<23:16>(v8149)
  t709 = extract<15:8>(v8149)
  t710 = extract<63:56>(v8146)
  t711 = extract<55:48>(v8146)
  t712 = extract<47:40>(v8146)
  t713 = extract<39:32>(v8146)
  t714 = extract<31:24>(v8146)
  t715 = extract<23:16>(v8146)
  t716 = extract<15:8>(v8146)
  t717 = extract<63:56>(v8344)
  t718 = extract<55:48>(v8344)
  t719 = extract<47:40>(v8344)
  t720 = extract<39:32>(v8344)
  t721 = extract<31:24>(v8344)
  t722 = extract<23:16>(v8344)
  t723 = extract<15:8>(v8344)
  t724 = extract<63:56>(v8341)
  t725 = extract<55:48>(v8341)
  t726 = extract<47:40>(v8341)
  t727 = extract<39:32>(v8341)
  t728 = extract<31:24>(v8341)
  t729 = extract<23:16>(v8341)
  t730 = extract<15:8>(v8341)
  t731 = extract<63:56>(v8140)
  t732 = extract<55:48>(v8140)
  t733 = extract<47:40>(v8140)
  t734 = extract<39:32>(v8140)
  t735 = extract<31:24>(v8140)
  t736 = extract<23:16>(v8140)
  t737 = extract<15:8>(v8140)
  t738 = extract<63:56>(v7802)
  t739 = extract<55:48>(v7802)
  t740 = extract<47:40>(v7802)
  t741 = extract<39:32>(v7802)
  t742 = extract<31:24>(v7802)
  t743 = extract<23:16>(v7802)
  t744 = extract<15:8>(v7802)
  t745 = extract<63:56>(v8505)
  t746 = extract<55:48>(v8505)
  t747 = extract<47:40>(v8505)
  t748 = extract<39:32>(v8505)
  t749 = extract<31:24>(v8505)
  t750 = extract<23:16>(v8505)
  t751 = extract<15:8>(v8505)
  t752 = extract<63:56>(v7812)
  t753 = extract<55:48>(v7812)
  t754 = extract<47:40>(v7812)
  t755 = extract<39:32>(v7812)
  t756 = extract<31:24>(v7812)
  t757 = extract<23:16>(v7812)
  t758 = extract<15:8>(v7812)
  t759 = zext<?>(v8734)
  t760 = extract<63:56>(v9664)
  t761 = extract<55:48>(v9664)
  t762 = extract<47:40>(v9664)
  t763 = extract<39:32>(v9664)
  t764 = extract<31:24>(v9657)
  t765 = extract<23:16>(v9657)
  t766 = extract<15:8>(v9657)
  t767 = extract<63:56>(v9749)
  t768 = extract<55:48>(v9749)
  t769 = extract<47:40>(v9749)
  t770 = extract<39:32>(v9749)
  t771 = extract<31:24>(v9749)
  t772 = extract<23:16>(v9749)
  t773 = extract<15:8>(v9749)
  t774 = (v9936 - v9943)
  t775 = (extract<31:0>(v9955) & extract<31:0>(v9883))
  t776 = extract<63:56>(v9958)
  t777 = extract<55:48>(v9958)
  t778 = extract<47:40>(v9958)
  t779 = extract<39:32>(v9958)
  t780 = extract<31:24>(v9957)
  t781 = extract<23:16>(v9957)
  t782 = extract<15:8>(v9957)
  t783 = extract<63:56>(v10026)
  t784 = extract<55:48>(v10026)
  t785 = extract<47:40>(v10026)
  t786 = extract<39:32>(v10026)
  t787 = extract<31:24>(v10026)
  t788 = extract<23:16>(v10026)
  t789 = extract<15:8>(v10026)
  t790 = extract<63:56>(v10071)
  t791 = extract<55:48>(v10071)
  t792 = extract<47:40>(v10071)
  t793 = extract<39:32>(v10071)
  t794 = extract<31:24>(v10071)
  t795 = extract<23:16>(v10071)
  t796 = extract<15:8>(v10071)
  t797 = (v10278 - v10285)
  t798 = (((v10216 == 1) ? 0x1 : 0x0) & 0x1)
  t799 = zext<?>(v10299)
  t800 = (extract<31:0>(v10297) & v10300)
  t801 = extract<63:56>(v10304)
  t802 = extract<55:48>(v10304)
  t803 = extract<47:40>(v10304)
  t804 = extract<39:32>(v10304)
  t805 = extract<31:24>(v10303)
  t806 = extract<23:16>(v10303)
  t807 = extract<15:8>(v10303)
  t808 = extract<63:56>(v10337)
  t809 = extract<55:48>(v10337)
  t810 = extract<47:40>(v10337)
  t811 = extract<39:32>(v10337)
  t812 = extract<31:24>(v10337)
  t813 = extract<23:16>(v10337)
  t814 = extract<15:8>(v10337)
  t815 = extract<63:56>(v10456)
  t816 = extract<55:48>(v10456)
  t817 = extract<47:40>(v10456)
  t818 = extract<39:32>(v10456)
  t819 = extract<31:24>(v10456)
  t820 = extract<23:16>(v10456)
  t821 = extract<15:8>(v10456)
  t822 = extract<63:56>(v10475)
  t823 = extract<55:48>(v10475)
  t824 = extract<47:40>(v10475)
  t825 = extract<39:32>(v10475)
  t826 = extract<31:24>(v10475)
  t827 = extract<23:16>(v10475)
  t828 = extract<15:8>(v10475)
  t829 = extract<63:56>(v10503)
  t830 = extract<55:48>(v10503)
  t831 = extract<47:40>(v10503)
  t832 = extract<39:32>(v10503)
  t833 = extract<31:24>(v10503)
  t834 = extract<23:16>(v10503)
  t835 = extract<15:8>(v10503)
  t836 = extract<63:56>(v10516)
  t837 = extract<55:48>(v10516)
  t838 = extract<47:40>(v10516)
  t839 = extract<39:32>(v10516)
  t840 = extract<31:24>(v10516)
  t841 = extract<23:16>(v10516)
  t842 = extract<15:8>(v10516)
  t843 = extract<63:56>(v10529)
  t844 = extract<55:48>(v10529)
  t845 = extract<47:40>(v10529)
  t846 = extract<39:32>(v10529)
  t847 = extract<31:24>(v10529)
  t848 = extract<23:16>(v10529)
  t849 = extract<15:8>(v10529)
  t850 = extract<63:56>(v10568)
  t851 = extract<55:48>(v10568)
  t852 = extract<47:40>(v10568)
  t853 = extract<39:32>(v10568)
  t854 = extract<31:24>(v10568)
  t855 = extract<23:16>(v10568)
  t856 = extract<15:8>(v10568)
  t857 = extract<63:56>(v10581)
  t858 = extract<55:48>(v10581)
  t859 = extract<47:40>(v10581)
  t860 = extract<39:32>(v10581)
  t861 = extract<31:24>(v10581)
  t862 = extract<23:16>(v10581)
  t863 = extract<15:8>(v10581)
  t864 = (extract<31:0>(v13097) + zext<?>(v13106))
  t865 = extract<63:56>(v14264)
  t866 = extract<55:48>(v14264)
  t867 = extract<47:40>(v14264)
  t868 = extract<39:32>(v14264)
  t869 = extract<31:24>(v14264)
  t870 = extract<23:16>(v14264)
  t871 = extract<15:8>(v14264)
  t872 = extract<63:56>(v15200)
  t873 = extract<55:48>(v15200)
  t874 = extract<47:40>(v15200)
  t875 = extract<39:32>(v15200)
  t876 = extract<31:24>(v15200)
  t877 = extract<23:16>(v15200)
  t878 = extract<15:8>(v15200)
  t879 = extract<63:56>(v15304)
  t880 = extract<55:48>(v15304)
  t881 = extract<47:40>(v15304)
  t882 = extract<39:32>(v15304)
  t883 = extract<31:24>(v15304)
  t884 = extract<23:16>(v15304)
  t885 = extract<15:8>(v15304)
  t886 = extract<63:56>(v16038)
  t887 = extract<55:48>(v16038)
  t888 = extract<47:40>(v16038)
  t889 = extract<39:32>(v16038)
  t890 = extract<31:24>(v16038)
  t891 = extract<23:16>(v16038)
  t892 = extract<15:8>(v16038)
  t893 = (extract<31:0>(v16138) & 0x7ce14c)
  t894 = (v16168 - v16161)
  t895 = ((0x3e70a6 + extract<31:0>(v16175)) + zext<?>(v16191))
  t896 = (v16168 - v16206)
  t897 = (v16197 - (v16151 + zext<?>(v16215)))
  t898 = extract<63:56>(v16324)
  t899 = extract<55:48>(v16324)
  t900 = extract<47:40>(v16324)
  t901 = extract<39:32>(v16324)
  t902 = extract<31:24>(v16324)
  t903 = extract<23:16>(v16324)
  t904 = extract<15:8>(v16324)
  t905 = extract<63:56>(v16711)
  t906 = extract<55:48>(v16711)
  t907 = extract<47:40>(v16711)
  t908 = extract<39:32>(v16711)
  t909 = extract<31:24>(v16711)
  t910 = extract<23:16>(v16711)
  t911 = extract<15:8>(v16711)
  t912 = extract<63:56>(v16887)
  t913 = extract<55:48>(v16887)
  t914 = extract<47:40>(v16887)
  t915 = extract<39:32>(v16887)
  t916 = extract<31:24>(v16887)
  t917 = extract<23:16>(v16887)
  t918 = extract<15:8>(v16887)
  t919 = extract<63:56>(v16985)
  t920 = extract<55:48>(v16985)
  t921 = extract<47:40>(v16985)
  t922 = extract<39:32>(v16985)
  t923 = extract<31:24>(v16985)
  t924 = extract<23:16>(v16985)
  t925 = extract<15:8>(v16985)
  t926 = extract<63:56>(v17077)
  t927 = extract<55:48>(v17077)
  t928 = extract<47:40>(v17077)
  t929 = extract<39:32>(v17077)
  t930 = extract<31:24>(v17077)
  t931 = extract<23:16>(v17077)
  t932 = extract<15:8>(v17077)
  t933 = extract<63:56>(v23587)
  t934 = extract<55:48>(v23587)
  t935 = extract<47:40>(v23587)
  t936 = extract<39:32>(v23587)
  t937 = extract<31:24>(v23587)
  t938 = extract<23:16>(v23587)
  t939 = extract<15:8>(v23587)
  t940 = extract<63:56>(v23600)
  t941 = extract<55:48>(v23600)
  t942 = extract<47:40>(v23600)
  t943 = extract<39:32>(v23600)
  t944 = extract<31:24>(v23600)
  t945 = extract<23:16>(v23600)
  t946 = extract<15:8>(v23600)
  t947 = extract<63:56>(v23613)
  t948 = extract<55:48>(v23613)
  t949 = extract<47:40>(v23613)
  t950 = extract<39:32>(v23613)
  t951 = extract<31:24>(v23613)
  t952 = extract<23:16>(v23613)
  t953 = extract<15:8>(v23613)
  t954 = extract<63:56>(v23626)
  t955 = extract<55:48>(v23626)
  t956 = extract<47:40>(v23626)
  t957 = extract<39:32>(v23626)
  t958 = extract<31:24>(v23626)
  t959 = extract<23:16>(v23626)
  t960 = extract<15:8>(v23626)
  t961 = extract<63:56>(v23639)
  t962 = extract<55:48>(v23639)
  t963 = extract<47:40>(v23639)
  t964 = extract<39:32>(v23639)
  t965 = extract<31:24>(v23639)
  t966 = extract<23:16>(v23639)
  t967 = extract<15:8>(v23639)
  t968 = extract<63:56>(v23652)
  t969 = extract<55:48>(v23652)
  t970 = extract<47:40>(v23652)
  t971 = extract<39:32>(v23652)
  t972 = extract<31:24>(v23652)
  t973 = extract<23:16>(v23652)
  t974 = extract<15:8>(v23652)
  t975 = extract<63:56>(v24037)
  t976 = extract<55:48>(v24037)
  t977 = extract<47:40>(v24037)
  t978 = extract<39:32>(v24037)
  t979 = extract<31:24>(v24037)
  t980 = extract<23:16>(v24037)
  t981 = extract<15:8>(v24037)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18135f0fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f6a3ec: mov rbp, rsp
    rbp = v2783;

    // 0x180f6a3f6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180f6a402: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180f6a40e: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180f6a416: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180f6a473: add r9, rcx
    r9 = v2920;

    // 0x180f6a494: xor rax, rdi
    rax = t1;

    // 0x180f6a4a8: seta al
    rax = t2;

    // 0x180f6a4cf: mov rdi, r10
    rdi = v2831;

    // 0x180f6a4d2: xor rdi, rsi
    rdi = v3026;

    // 0x180f6a4d9: mov rcx, rdi
    rcx = v3037;

    // 0x180f6a4e0: mov r8, rdi
    r8 = v3037;

    // 0x180f6a4e7: shr r8, cl
    r8 = v3052;

    // 0x180f6a4f7: mov r9, r10
    r9 = v2831;

    // 0x180f6a4fa: mov r11, r10
    r11 = v2831;

    // 0x180f6a4fd: xor r9, rdi
    r9 = v3073;

    // 0x180f6a504: mov rcx, r9
    rcx = v3086;

    // 0x180f6a50b: mov r10, r9
    r10 = v3086;

    // 0x180f6a54f: mov rdi, r11
    rdi = v3077;

    // 0x180f6a552: xor rdi, rsi
    rdi = v3177;

    // 0x180f6a559: mov rcx, rdi
    rcx = v3199;

    // 0x180f6a560: mov r9, rdi
    r9 = v3199;

    // 0x180f6a5a0: mov rdi, r11
    rdi = v3077;

    // 0x180f6a5a3: xor rdi, rsi
    rdi = v3297;

    // 0x180f6a5aa: mov rcx, rdi
    rcx = v3308;

    // 0x180f6a5b1: mov r10, rdi
    r10 = v3308;

    // 0x180f6a5e6: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180f6a5f5: mov rdi, r13
    rdi = v3405;

    // 0x180f6a5f8: xor rdi, rsi
    rdi = t3;

    // 0x180f6a5fb: imul rdi, rsi
    rdi = t4;

    // 0x180f6a5ff: mov rcx, rdi
    rcx = v3418;

    // 0x180f6a602: shr rcx, 0x3c
    rcx = t5;

    // 0x180f6a606: mov r8, rdi
    r8 = v3418;

    // 0x180f6a609: shr r8, 0x20
    r8 = t6;

    // 0x180f6a60d: shr r8, cl
    r8 = t7;

    // 0x180f6a610: xor r8, rdi
    r8 = t8;

    // 0x180f6a613: imul r8, rsi
    r8 = t9;

    // 0x180f6a621: mov rbx, r13
    rbx = v3405;

    // 0x180f6a624: xor rbx, rsi
    rbx = t10;

    // 0x180f6a627: imul rbx, rsi
    rbx = t11;

    // 0x180f6a62b: mov rcx, rbx
    rcx = v3469;

    // 0x180f6a62e: shr rcx, 0x3c
    rcx = t12;

    // 0x180f6a632: mov rdi, rbx
    rdi = v3469;

    // 0x180f6a635: shr rdi, 0x20
    rdi = t13;

    // 0x180f6a639: shr rdi, cl
    rdi = t14;

    // 0x180f6a63c: xor rdi, rbx
    rdi = t15;

    // 0x180f6a63f: imul rdi, rsi
    rdi = t16;

    // 0x180f6a643: xor rdi, r8
    rdi = t17;

    // 0x180f6a646: mov r9, r8
    r9 = v3454;

    // 0x180f6a653: mov r14, r13
    r14 = v3405;

    // 0x180f6a656: xor r14, rbx
    r14 = t18;

    // 0x180f6a659: imul r14, rbx
    r14 = t19;

    // 0x180f6a65d: mov rcx, r14
    rcx = v3529;

    // 0x180f6a660: shr rcx, 0x3c
    rcx = t20;

    // 0x180f6a664: mov rsi, r14
    rsi = v3529;

    // 0x180f6a667: shr rsi, 0x20
    rsi = t21;

    // 0x180f6a66b: shr rsi, cl
    rsi = t22;

    // 0x180f6a678: xor rcx, rdi
    rcx = t23;

    // 0x180f6a67b: mov r8, rcx
    r8 = v3560;

    // 0x180f6a685: xor rsi, r14
    rsi = t24;

    // 0x180f6a688: imul rsi, rbx
    rsi = t25;

    // 0x180f6a68c: xor rsi, r9
    rsi = t26;

    // 0x180f6a6a0: mov rbx, r13
    rbx = v3405;

    // 0x180f6a6a3: xor rbx, rdi
    rbx = t27;

    // 0x180f6a6a6: imul rbx, rdi
    rbx = t28;

    // 0x180f6a6aa: mov rcx, rbx
    rcx = v3620;

    // 0x180f6a6ad: shr rcx, 0x3c
    rcx = t29;

    // 0x180f6a6b1: mov r14, rbx
    r14 = v3620;

    // 0x180f6a6b4: shr r14, 0x20
    r14 = t30;

    // 0x180f6a6b8: shr r14, cl
    r14 = t31;

    // 0x180f6a6c5: xor rcx, rsi
    rcx = t32;

    // 0x180f6a6cf: xor r14, rbx
    r14 = t33;

    // 0x180f6a6d2: imul r14, rdi
    r14 = t34;

    // 0x180f6a6d6: xor r14, r9
    r14 = t35;

    // 0x180f6a6e3: xor rsi, r14
    rsi = t36;

    // 0x180f6a6f5: or rcx, r8
    rcx = t37;

    // 0x180f6a6f8: or rcx, rsi
    rcx = t38;

    // 0x180f6a700: sete cl
    rcx = t39;

    // 0x180f6a70c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180f6a71e: mov rdi, rcx
    rdi = v3756;

    // 0x180f6a721: mov rsi, rcx
    rsi = v3756;

    // 0x180f6a72b: mov rcx, rdi
    rcx = v3771;

    // 0x180f6a732: mov r8, rdi
    r8 = v3771;

    // 0x180f6a746: mov r14, rsi
    r14 = v3762;

    // 0x180f6a750: mov rcx, r14
    rcx = v3811;

    // 0x180f6a75e: mov r12, r14
    r12 = v3811;

    // 0x180f6a794: mov rbx, rsi
    rbx = v3762;

    // 0x180f6a79e: mov rcx, rbx
    rcx = v3911;

    // 0x180f6a7a5: mov r14, rbx
    r14 = v3911;

    // 0x180f6a7b6: mov rdi, r8
    rdi = v3858;

    // 0x180f6a7d0: mov r8, r15
    r8 = v2833;

    // 0x180f6a7f1: mov r14, rsi
    r14 = v3762;

    // 0x180f6a7fb: mov rcx, r14
    rcx = v4024;

    // 0x180f6a802: mov r12, r14
    r12 = v4024;

    // 0x180f6a837: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3077;

    // 0x180f6a83e: mov r14, rdi
    r14 = v4099;

    // 0x180f6a841: xor r14, rdx
    r14 = v4097;

    // 0x180f6a848: mov rcx, r14
    rcx = v4110;

    // 0x180f6a84f: mov r12, r14
    r12 = v4110;

    // 0x180f6a86a: mov rdx, rdi
    rdx = v4099;

    // 0x180f6a86d: xor rdx, r14
    rdx = v4150;

    // 0x180f6a874: mov rcx, rdx
    rcx = v4161;

    // 0x180f6a87b: mov r9, rdx
    r9 = v4161;

    // 0x180f6a88f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3013;

    // 0x180f6a8b9: mov rax, rdi
    rax = v4099;

    // 0x180f6a8bc: xor rax, rdx
    rax = v4235;

    // 0x180f6a8c3: mov rcx, rax
    rcx = v4246;

    // 0x180f6a8ca: mov r12, rax
    r12 = v4246;

    // 0x180f6a8f0: mov rax, rcx
    rax = v4310;

    // 0x180f6a904: mov rdx, rdi
    rdx = v4099;

    // 0x180f6a907: xor rdx, r8
    rdx = v4325;

    // 0x180f6a90e: mov rcx, rdx
    rcx = v4336;

    // 0x180f6a915: mov r12, rdx
    r12 = v4336;

    // 0x180f6a966: or rax, rdx
    rax = v4458;

    // 0x180f6a974: or rax, rdx
    rax = v4478;

    // 0x180f6a977: or r10, qword ptr [rbp - 0x98]
    r10 = v3738;

    // 0x180f6a97e: or r10, rax
    r10 = v4491;

    // 0x180f6a985: mov rax, qword ptr [rbp - 0x20]
    rax = v3392;

    // 0x180f6a98d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3284;

    // 0x180f6a9a0: or rdx, rax
    rdx = v4534;

    // 0x180f6a9a3: or rdx, r10
    rdx = v4561;

    // 0x180f6a9b7: imul rax, rdx
    rax = v4586;

    // 0x180f6a9c8: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x180f6a9de: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180f6a9e8: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180f6a9f3: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180f6a9fe: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180f6aa09: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180f6aa14: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180f6aa22: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180f6aa30: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x180f6aa4c: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x180f6aa80: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2928;

    // 0x180f6aa84: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2966;

    // 0x180f6aa96: mov r8, qword ptr [rbp - 0x90]
    r8 = v2833;

    // 0x180f6aaa0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2879;

    // 0x180f6aaa4: mov rax, rbx
    rax = v4803;

    // 0x180f6aac0: imul rdx, rax
    rdx = v4817;

    // 0x180f6aac4: mov r10, qword ptr [rbp - 0x58]
    r10 = v2805;

    // 0x180f6aaef: mov r15, rdx
    r15 = v4880;

    // 0x180f6ab10: mov r8, rbx
    r8 = v4803;

    // 0x180f6ab23: imul rbx, rax
    rbx = v4943;

    // 0x180f6ab37: mov r10, rax
    r10 = v4965;

    // 0x180f6ab46: mov r8d, r13d
    r8 = t40;

    // 0x180f6ab49: and r8d, edx
    r8 = t41;

    // 0x180f6ab4c: lea r14d, [r13 + 0x108]
    r14 = t42;

    // 0x180f6ab53: and r14d, edx
    r14 = t43;

    // 0x180f6ab56: mov rax, r13
    rax = v3405;

    // 0x180f6ab59: shr rax, 0x17
    rax = t44;

    // 0x180f6ab5d: mov r12d, eax
    r12 = t45;

    // 0x180f6ab60: and r12d, edx
    r12 = t46;

    // 0x180f6ab66: adc eax, 0
    rax = t47;

    // 0x180f6ab69: mov r8d, eax
    r8 = t47;

    // 0x180f6ab6c: and r8d, edx
    r8 = t48;

    // 0x180f6ab6f: shl rax, 0x17
    rax = t49;

    // 0x180f6ab73: or rax, r14
    rax = t50;

    // 0x180f6ab76: mov r14, r13
    r14 = v3405;

    // 0x180f6ab79: shr r14, 0x2e
    r14 = t51;

    // 0x180f6ab8e: adc r14d, 0
    r14 = t52;

    // 0x180f6abab: and r8, rax
    r8 = t53;

    // 0x180f6abae: shl r14, 0x2e
    r14 = t54;

    // 0x180f6abbc: mov rdx, rdi
    rdx = v4099;

    // 0x180f6abbf: xor rdx, rax
    rdx = v5140;

    // 0x180f6abc6: mov rcx, rdx
    rcx = v5151;

    // 0x180f6abcd: mov rsi, rdx
    rsi = v5151;

    // 0x180f6abde: sub r8, r12
    r8 = t55;

    // 0x180f6abe1: add r8, r14
    r8 = t56;

    // 0x180f6ac0a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3266;

    // 0x180f6ac25: mov rbx, r13
    rbx = v3405;

    // 0x180f6ac28: xor rbx, rdx
    rbx = t57;

    // 0x180f6ac2b: imul rbx, rdx
    rbx = t58;

    // 0x180f6ac2f: mov rcx, rbx
    rcx = v5289;

    // 0x180f6ac32: shr rcx, 0x3c
    rcx = t59;

    // 0x180f6ac36: mov rsi, rbx
    rsi = v5289;

    // 0x180f6ac39: shr rsi, 0x20
    rsi = t60;

    // 0x180f6ac3d: shr rsi, cl
    rsi = t61;

    // 0x180f6ac4c: mov r11, qword ptr [rbp - 0x48]
    r11 = v3379;

    // 0x180f6ac53: xor rsi, rbx
    rsi = t62;

    // 0x180f6ac56: imul rsi, rdx
    rsi = t63;

    // 0x180f6ac5a: xor rsi, qword ptr [rbp - 0x118]
    rsi = t64;

    // 0x180f6ac73: sub rax, r15
    rax = v5373;

    // 0x180f6ac76: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4478;

    // 0x180f6ac81: add rax, r15
    rax = v5369;

    // 0x180f6ac84: mov rcx, rsi
    rcx = v5351;

    // 0x180f6ac87: sub rcx, rax
    rcx = v5397;

    // 0x180f6ac94: add r10, rcx
    r10 = t65;

    // 0x180f6ac97: mov r15, qword ptr [rbp - 0x98]
    r15 = v3738;

    // 0x180f6aca2: add r10, rax
    r10 = v5389;

    // 0x180f6acaf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3762;

    // 0x180f6acba: mov rcx, rdx
    rcx = v5442;

    // 0x180f6acc1: mov rbx, rdx
    rbx = v5442;

    // 0x180f6ace3: sub rsi, r10
    rsi = v5489;

    // 0x180f6aceb: sub rbx, r10
    rbx = v5482;

    // 0x180f6acee: sub rbx, rsi
    rbx = v5503;

    // 0x180f6acfb: mov rdx, rdi
    rdx = v4099;

    // 0x180f6acfe: xor rdx, rax
    rdx = v5519;

    // 0x180f6ad05: mov rcx, rdx
    rcx = v5530;

    // 0x180f6ad0c: mov rdi, rdx
    rdi = v5530;

    // 0x180f6ad31: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4427;

    // 0x180f6ad40: add rax, r10
    rax = v5423;

    // 0x180f6ad43: mov rdx, rdi
    rdx = v5580;

    // 0x180f6ad46: sub rdx, r10
    rdx = v5614;

    // 0x180f6ad49: sub rdx, rsi
    rdx = v5616;

    // 0x180f6ad4c: sub rdx, rcx
    rdx = v5624;

    // 0x180f6ad59: sub rcx, rax
    rcx = v5640;

    // 0x180f6ad61: sub rdx, rcx
    rdx = v5632;

    // 0x180f6ad71: add rax, qword ptr [rbp - 0xd0]
    rax = v4619;

    // 0x180f6ad78: add rax, rcx
    rax = v5672;

    // 0x180f6ad88: mov r10, qword ptr [rbp - 0x10]
    r10 = v4543;

    // 0x180f6ad90: add rcx, rsi
    rcx = v5690;

    // 0x180f6ad97: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2833;

    // 0x180f6ada6: mov rax, qword ptr [rbp - 0xb8]
    rax = v4684;

    // 0x180f6adad: shr rax, cl
    rax = t66;

    // 0x180f6adb4: mov rcx, r11
    rcx = v5333;

    // 0x180f6adc9: add rdx, rax
    rdx = v5744;

    // 0x180f6adcc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4632;

    // 0x180f6add3: sub rsi, rax
    rsi = t67;

    // 0x180f6ade4: add rax, rsi
    rax = v5784;

    // 0x180f6ade7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4505;

    // 0x180f6adeb: or rcx, r10
    rcx = v5698;

    // 0x180f6adf6: add rax, rdx
    rax = v5774;

    // 0x180f6ae07: mov rdx, r13
    rdx = v3405;

    // 0x180f6ae0a: and rdx, rax
    rdx = t68;

    // 0x180f6ae0d: lea rsi, [r13 + 8]
    rsi = t69;

    // 0x180f6ae11: and rsi, rax
    rsi = t70;

    // 0x180f6ae14: mov r12, qword ptr [rbp - 0x100]
    r12 = v4710;

    // 0x180f6ae1b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4658;

    // 0x180f6ae22: sub rcx, r12
    rcx = t71;

    // 0x180f6ae29: or r15, r14
    r15 = v5383;

    // 0x180f6ae2c: shr r13, 0x28
    r13 = t72;

    // 0x180f6ae33: adc r13d, 0
    r13 = t73;

    // 0x180f6ae37: shl r13, 0x28
    r13 = t74;

    // 0x180f6ae3b: or r13, rsi
    r13 = t75;

    // 0x180f6ae3e: sub r13, r12
    r13 = t76;

    // 0x180f6ae41: mov rsi, r13
    rsi = v5930;

    // 0x180f6ae44: sub rsi, r11
    rsi = v5938;

    // 0x180f6ae4b: lea rdx, [r11 + r12]
    rdx = v5869;

    // 0x180f6ae4f: add rdx, rsi
    rdx = v5952;

    // 0x180f6ae52: add rsi, r11
    rsi = v5881;

    // 0x180f6ae6f: xor rdi, qword ptr [rbp - 0x80]
    rdi = t77;

    // 0x180f6ae73: sub rcx, rsi
    rcx = v5873;

    // 0x180f6ae76: add rsi, r12
    rsi = v5869;

    // 0x180f6ae83: imul r10, rdi
    r10 = t78;

    // 0x180f6ae87: sub rdi, rsi
    rdi = t79;

    // 0x180f6ae8a: sub r10, rsi
    r10 = t80;

    // 0x180f6ae8d: mov rax, qword ptr [rbp - 0x30]
    rax = v4445;

    // 0x180f6ae91: or rax, r9
    rax = v5598;

    // 0x180f6ae98: mov rsi, rax
    rsi = v6036;

    // 0x180f6ae9b: add rdx, rcx
    rdx = v5954;

    // 0x180f6ae9e: sub rdi, rcx
    rdi = v6018;

    // 0x180f6aea1: sub r10, rcx
    r10 = v6026;

    // 0x180f6aea4: mov r8, qword ptr [rbp - 0x38]
    r8 = v4458;

    // 0x180f6aeac: add rdx, rdi
    rdx = v6049;

    // 0x180f6aeaf: sub r10, rdi
    r10 = v6065;

    // 0x180f6aeb2: mov r11, qword ptr [rbp - 0x10]
    r11 = v4543;

    // 0x180f6aeba: add r10, rdx
    r10 = v6079;

    // 0x180f6aedb: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4684;

    // 0x180f6aee2: and rdx, r9
    rdx = t81;

    // 0x180f6aee5: mov r14, qword ptr [rbp - 0x20]
    r14 = v4671;

    // 0x180f6aee9: sub r14, rdx
    r14 = t82;

    // 0x180f6aeec: mov rax, rsi
    rax = v6047;

    // 0x180f6aeef: mov rcx, rsi
    rcx = v6047;

    // 0x180f6aef2: or rax, r15
    rax = v5885;

    // 0x180f6aef5: mov r10, qword ptr [rbp - 0x48]
    r10 = v5333;

    // 0x180f6aef9: or rax, r10
    rax = v6169;

    // 0x180f6af14: sub rsi, rdx
    rsi = t83;

    // 0x180f6af17: sub rsi, rax
    rsi = v6199;

    // 0x180f6af24: add rdi, rsi
    rdi = t84;

    // 0x180f6af27: add rdx, rax
    rdx = v6141;

    // 0x180f6af2a: sub r14, rax
    r14 = v6150;

    // 0x180f6af2d: mov rsi, r8
    rsi = v6073;

    // 0x180f6af34: add rdx, rdi
    rdx = v6225;

    // 0x180f6af37: mov rax, r14
    rax = v6233;

    // 0x180f6af3a: sub rax, rdi
    rax = v6255;

    // 0x180f6af41: add rax, rdx
    rax = v6247;

    // 0x180f6af48: mov rdx, r9
    rdx = v6139;

    // 0x180f6af4b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4965;

    // 0x180f6af52: sub r8, r9
    r8 = t85;

    // 0x180f6af59: mov rax, qword ptr [rbp - 0x40]
    rax = v3762;

    // 0x180f6af5d: sub rax, r9
    rax = t86;

    // 0x180f6af60: sub rax, r8
    rax = v6306;

    // 0x180f6af6b: add rax, r8
    rax = v6300;

    // 0x180f6af6e: add rdx, rax
    rdx = v6288;

    // 0x180f6af71: or r11, rsi
    r11 = v6241;

    // 0x180f6af7b: add rax, rdx
    rax = v6345;

    // 0x180f6af82: mov rax, r10
    rax = v6169;

    // 0x180f6af85: mov r8, qword ptr [rbp - 0x88]
    r8 = v3077;

    // 0x180f6afac: mov rax, r8
    rax = v6393;

    // 0x180f6afaf: mov r8, qword ptr [rbp - 0x120]
    r8 = v4697;

    // 0x180f6afb6: sub r8, rax
    r8 = v6413;

    // 0x180f6afb9: add r14, r8
    r14 = v6415;

    // 0x180f6afc1: add rsi, rax
    rsi = v6411;

    // 0x180f6afc4: add r14, rsi
    r14 = v6435;

    // 0x180f6afd9: add rsi, r12
    rsi = v5869;

    // 0x180f6afea: add r13, r9
    r13 = v5930;

    // 0x180f6aff1: add rsi, r13
    rsi = v6461;

    // 0x180f6aff4: sub r9, r13
    r9 = v6471;

    // 0x180f6aff7: or r11, rcx
    r11 = v6160;

    // 0x180f6affe: add r9, rsi
    r9 = v6487;

    // 0x180f6b00b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5318;

    // 0x180f6b03e: mov rdi, rcx
    rdi = v6602;

    // 0x180f6b052: mov rax, r10
    rax = v6531;

    // 0x180f6b05c: mov rcx, rax
    rcx = v6631;

    // 0x180f6b063: mov rdx, rax
    rdx = v6631;

    // 0x180f6b086: mov rax, r10
    rax = v6531;

    // 0x180f6b090: mov rcx, rax
    rcx = v6698;

    // 0x180f6b097: mov r11, rax
    r11 = v6698;

    // 0x180f6b0b5: mov rax, r10
    rax = v6531;

    // 0x180f6b0bf: mov rcx, rax
    rcx = v6756;

    // 0x180f6b0c6: mov rdi, rax
    rdi = v6756;

    // 0x180f6b101: mov rdi, r10
    rdi = v6531;

    // 0x180f6b10b: mov rcx, rdi
    rcx = v6839;

    // 0x180f6b112: mov r8, rdi
    r8 = v6839;

    // 0x180f6b164: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4723;

    // 0x180f6b16e: mov r11, qword ptr [rbp - 0x38]
    r11 = v4458;

    // 0x180f6b179: add rdx, rcx
    rdx = v6954;

    // 0x180f6b17c: sub rax, rcx
    rax = v6970;

    // 0x180f6b17f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4543;

    // 0x180f6b187: add rax, rdx
    rax = v6978;

    // 0x180f6b194: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7008;

    // 0x180f6b1bf: mov rsi, r10
    rsi = v6531;

    // 0x180f6b1c2: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4736;

    // 0x180f6b1c9: sub rsi, rdi
    rsi = t87;

    // 0x180f6b1d0: sub rdx, rdi
    rdx = t88;

    // 0x180f6b1d3: add rdi, rsi
    rdi = v7036;

    // 0x180f6b1d6: sub rdx, rsi
    rdx = v7050;

    // 0x180f6b1dd: add rdx, rdi
    rdx = v7058;

    // 0x180f6b1e0: mov r8, qword ptr [rbp - 0x140]
    r8 = v4762;

    // 0x180f6b1f8: mov r13, qword ptr [rbp - 0x148]
    r13 = v4749;

    // 0x180f6b21d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3013;

    // 0x180f6b231: mov r15, qword ptr [rbp - 0x158]
    r15 = v4310;

    // 0x180f6b23b: mov r11, qword ptr [rbp - 0x160]
    r11 = v3689;

    // 0x180f6b242: or r11, qword ptr [rbp - 0x168]
    r11 = t89;

    // 0x180f6b24c: mov r8, qword ptr [rbp - 0x90]
    r8 = v2833;

    // 0x180f6b262: or r11, qword ptr [rbp - 0x170]
    r11 = t90;

    // 0x180f6b269: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2673;

    // 0x180f6b270: mov r12, qword ptr [rbp - 0x28]
    r12 = v5704;

    // 0x180f6b277: mov r12, qword ptr [rbp - 0x50]
    r12 = v5830;

    // 0x180f6b27f: mov r10, qword ptr [rbp - 0x80]
    r10 = v6101;

    // 0x180f6b287: mov r10, qword ptr [rbp - 0x20]
    r10 = v6269;

    // 0x180f6b292: mov r10, qword ptr [rbp - 0x150]
    r10 = v4604;

    // 0x180f6b2a0: mov r10, qword ptr [rbp - 0x40]
    r10 = v6372;

    // 0x180f6b2ce: mov r10, r11
    r10 = v7204;

    // 0x180f6b2d1: setne cl
    rcx = t91;

    // 0x180f6b2d4: mov rax, r15
    rax = v7157;

    // 0x180f6b2d7: or rax, rdi
    rax = v7177;

    // 0x180f6b2da: or cl, r8b
    rcx = t92;

    // 0x180f6b2dd: and cl, bl
    rcx = t93;

    // 0x180f6b2df: movzx ecx, cl
    rcx = t94;

    // 0x180f6b2e2: or rax, rcx
    rax = v7368;

    // 0x180f6b2e5: or rax, qword ptr [rbp - 0xc0]
    rax = v7370;

    // 0x180f6b2f0: mul rsi
    rax = t95;
    rdx = t96;

    // 0x180f6b2f3: add rdx, r13
    rdx = v7389;

    // 0x180f6b2f6: add rax, qword ptr [rbp - 0x70]
    rax = t97;

    // 0x180f6b2fa: adc rdx, qword ptr [rbp - 0x78]
    rdx = t98;

    // 0x180f6b30c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5209;

    // 0x180f6b310: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5351;

    // 0x180f6b314: sub rcx, rdx
    rcx = t99;

    // 0x180f6b321: add rax, rcx
    rax = t100;

    // 0x180f6b324: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3738;

    // 0x180f6b32f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5580;

    // 0x180f6b336: sub rcx, rax
    rcx = v7469;

    // 0x180f6b339: mov rsi, rcx
    rsi = v7477;

    // 0x180f6b350: add rdx, rax
    rdx = v7497;

    // 0x180f6b360: mov r11, qword ptr [rbp - 0x10]
    r11 = v4543;

    // 0x180f6b368: add rax, rcx
    rax = v7515;

    // 0x180f6b37c: mov rax, qword ptr [rbp - 0x48]
    rax = v5333;

    // 0x180f6b38e: add rcx, rdx
    rcx = v7556;

    // 0x180f6b3a7: sub rdx, rcx
    rdx = v7552;

    // 0x180f6b3aa: add rsi, rdx
    rsi = v7570;

    // 0x180f6b3b1: sub rdx, rsi
    rdx = v7576;

    // 0x180f6b3be: add rdi, rdx
    rdi = v7604;

    // 0x180f6b3c6: sub rdx, rdi
    rdx = v7596;

    // 0x180f6b3d3: add r8, rdx
    r8 = v7626;

    // 0x180f6b3db: sub rdx, r8
    rdx = v7618;

    // 0x180f6b3e8: add r9, rdx
    r9 = v7648;

    // 0x180f6b3ef: add rax, qword ptr [rbp - 0xe0]
    rax = v4645;

    // 0x180f6b3f6: add rax, rcx
    rax = v7662;

    // 0x180f6b3f9: add rax, rsi
    rax = v7670;

    // 0x180f6b3fc: add rax, rdi
    rax = v7678;

    // 0x180f6b3ff: add rax, r8
    rax = v7686;

    // 0x180f6b402: add rax, r9
    rax = v7694;

    // 0x180f6b416: mov r12, r10
    r12 = v7339;

    // 0x180f6b420: pop rbp
    rbp = v2057;

    // 0x1803f9cc9: mov rsp, r12
    rsp = v7728;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7219;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7232;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7245;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7258;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7271;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6443;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6514;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7000;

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
    rax = v7024;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7078;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t101;

    // 0x1800117ed: mov rsi, r9
    rsi = v7784;

    // 0x1800117f0: mov rbx, r8
    rbx = v7762;

    // 0x1800117f3: mov rdi, rcx
    rdi = v7770;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v4779;

    // 0x18001181c: mov r15, rax
    r15 = v7921;

    // 0x18001181f: imul r15, r11
    r15 = t102;

    // 0x180011823: mov r8, r15
    r8 = v7931;

    // 0x180011826: shr r8, 0x20
    r8 = t103;

    // 0x18001182a: mov rcx, r15
    rcx = v7931;

    // 0x18001182d: shr rcx, 0x3c
    rcx = t104;

    // 0x180011831: shr r8, cl
    r8 = t105;

    // 0x180011848: xor r8, r15
    r8 = t106;

    // 0x18001184b: imul r8, r11
    r8 = t107;

    // 0x18001184f: xor r8, rax
    r8 = t108;

    // 0x180011852: shl rbx, 0x34
    rbx = t109;

    // 0x180011856: or rbx, rdx
    rbx = t110;

    // 0x180011863: imul rdx, r8
    rdx = t111;

    // 0x180011871: xor r11, rdx
    r11 = t112;

    // 0x18001187d: imul rcx, r8
    rcx = t113;

    // 0x180011881: xor rcx, r10
    rcx = t114;

    // 0x180011888: imul r8d, r14d
    r8 = t115;

    // 0x18001188c: xor r9d, r8d
    r9 = t116;

    // 0x18001188f: mov r8, rsi
    r8 = v7915;

    // 0x180011892: mov ecx, r9d
    rcx = t116;

    // 0x180011898: mov rcx, rbx
    rcx = v7989;

    // 0x18001189b: mov rdx, rdi
    rdx = v7919;

    // 0x180291f30: mov rax, rcx
    rax = v8077;

    // 0x180011976: pop rbx
    rbx = v7790;

    // 0x180011977: pop rdi
    rdi = v7756;

    // 0x180011978: pop rsi
    rsi = v7798;

    // 0x180011979: pop r12
    r12 = v7792;

    // 0x18001197b: pop r14
    r14 = v7782;

    // 0x18001197d: pop r15
    r15 = v7778;

    // 0x180390143: pop rax
    rax = v8093;

    // 0x18039025e: pop rbx
    rbx = v8134;

    // 0x18039025f: pop rax
    rax = v8217;

    // 0x1803901b4: pop rax
    rax = v8344;

    // 0x1802056b5: mov rax, qword ptr [r12]
    rax = v8771;

    // 0x18120019d: mov rbp, rsp
    rbp = v8864;

    // 0x1812001a0: sub rsp, 0x318
    rsp = 0x7fff001feb18;

    // 0x1812001a7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v8070;

    // 0x1812001b3: mov r11, qword ptr [r12 + 0x50]
    r11 = v8328;

    // 0x1812001bf: mov rax, qword ptr [r12 + 0x198]
    rax = v8825;

    // 0x1812001f6: mov rdx, rax
    rdx = v8940;

    // 0x1812001f9: mov r10, rax
    r10 = v8940;

    // 0x1812001fc: xor rdx, rsi
    rdx = v8942;

    // 0x181200203: mov rcx, rdx
    rcx = v8955;

    // 0x18120020a: mov rax, rdx
    rax = v8955;

    // 0x181200221: mov r8, r10
    r8 = v8946;

    // 0x181200224: xor r8, rdi
    r8 = v8991;

    // 0x18120022b: mov rcx, r8
    rcx = v9002;

    // 0x181200232: mov rdx, r8
    rdx = v9002;

    // 0x181200254: mov rdi, r10
    rdi = v8946;

    // 0x18120025e: xor rdi, rsi
    rdi = v9053;

    // 0x181200265: mov rcx, rdi
    rcx = v9075;

    // 0x18120026c: mov r8, rdi
    r8 = v9075;

    // 0x181200273: shr r8, cl
    r8 = v9090;

    // 0x1812002a7: mov rdi, r10
    rdi = v8946;

    // 0x1812002aa: xor rdi, rax
    rdi = v9147;

    // 0x1812002b1: mov rcx, rdi
    rcx = v9158;

    // 0x1812002b8: mov r8, rdi
    r8 = v9158;

    // 0x18120031f: mov r15, r9
    r15 = v8936;

    // 0x1812003bc: mov r11, qword ptr [rbp - 0x100]
    r11 = v8912;

    // 0x1812003ca: mov rbx, rsi
    rbx = v9575;

    // 0x1812003d4: mov rsi, qword ptr [rbp - 0x160]
    rsi = v8899;

    // 0x1812003e8: sub rax, rdx
    rax = v9602;

    // 0x1812003ee: add r13, rdx
    r13 = v9618;

    // 0x1812003f1: imul rax, rbx
    rax = v9610;

    // 0x1812003ff: movzx ecx, byte ptr [r12 + 0x178]
    rcx = t117;

    // 0x181200412: mov rdx, rcx
    rdx = v9658;

    // 0x181200415: mov r9, rcx
    r9 = v9658;

    // 0x181200418: xor rdx, rax
    rdx = t118;

    // 0x18120041b: imul rdx, rax
    rdx = t119;

    // 0x18120041f: mov rcx, rdx
    rcx = v9673;

    // 0x181200422: shr rcx, 0x3c
    rcx = t120;

    // 0x181200426: mov r10, rdx
    r10 = v9673;

    // 0x181200429: shr r10, 0x20
    r10 = t121;

    // 0x18120042d: shr r10, cl
    r10 = t122;

    // 0x18120043a: mov rdi, r9
    rdi = v9664;

    // 0x18120043d: xor rdi, rsi
    rdi = t123;

    // 0x181200440: imul rdi, rsi
    rdi = t124;

    // 0x181200444: mov rcx, rdi
    rcx = v9713;

    // 0x181200447: shr rcx, 0x3c
    rcx = t125;

    // 0x18120044b: mov r8, rdi
    r8 = v9713;

    // 0x18120044e: shr r8, 0x20
    r8 = t126;

    // 0x181200452: shr r8, cl
    r8 = t127;

    // 0x181200455: xor r10, rdx
    r10 = t128;

    // 0x181200458: imul r10, rax
    r10 = t129;

    // 0x18120045c: xor r8, rdi
    r8 = t130;

    // 0x18120045f: imul r8, rsi
    r8 = t131;

    // 0x181200463: xor r8, r10
    r8 = t132;

    // 0x181200470: xor rdx, r8
    rdx = t133;

    // 0x181200484: mov rsi, r9
    rsi = v9664;

    // 0x181200487: xor rsi, rax
    rsi = t134;

    // 0x18120048a: imul rsi, rax
    rsi = t135;

    // 0x18120048e: mov rcx, rsi
    rcx = v9802;

    // 0x181200491: shr rcx, 0x3c
    rcx = t136;

    // 0x181200495: mov rdi, rsi
    rdi = v9802;

    // 0x181200498: shr rdi, 0x20
    rdi = t137;

    // 0x18120049c: shr rdi, cl
    rdi = t138;

    // 0x18120049f: xor rdi, rsi
    rdi = t139;

    // 0x1812004a2: imul rdi, rax
    rdi = t140;

    // 0x1812004ad: xor rdi, r10
    rdi = t141;

    // 0x1812004ba: xor rcx, rdi
    rcx = t142;

    // 0x1812004bf: or rcx, rdx
    rcx = t143;

    // 0x1812004c2: sete al
    rax = t144;

    // 0x1812004cf: mov rsi, r9
    rsi = v9664;

    // 0x1812004d2: xor rsi, rdx
    rsi = t145;

    // 0x1812004d5: imul rsi, rdx
    rsi = t146;

    // 0x1812004d9: mov rcx, rsi
    rcx = v9896;

    // 0x1812004dc: shr rcx, 0x3c
    rcx = t147;

    // 0x1812004e0: mov rdi, rsi
    rdi = v9896;

    // 0x1812004e3: shr rdi, 0x20
    rdi = t148;

    // 0x1812004e7: shr rdi, cl
    rdi = t149;

    // 0x1812004ea: xor rdi, rsi
    rdi = t150;

    // 0x1812004ed: imul rdi, rdx
    rdi = t151;

    // 0x1812004f1: xor rdi, r10
    rdi = t152;

    // 0x181200506: sete cl
    rcx = t153;

    // 0x181200509: and ecx, eax
    rcx = t154;

    // 0x18120050b: mov r10, rcx
    r10 = v9958;

    // 0x181200515: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8505;

    // 0x181200527: mov rdx, rcx
    rdx = v9978;

    // 0x18120052a: mov r8, rcx
    r8 = v9978;

    // 0x18120052d: xor rdx, rax
    rdx = t155;

    // 0x181200530: imul rdx, rax
    rdx = t156;

    // 0x181200534: mov rcx, rdx
    rcx = v9993;

    // 0x181200537: shr rcx, 0x3c
    rcx = t157;

    // 0x18120053b: mov r9, rdx
    r9 = v9993;

    // 0x18120053e: shr r9, 0x20
    r9 = t158;

    // 0x181200542: shr r9, cl
    r9 = t159;

    // 0x18120054f: mov rdi, r8
    rdi = v9984;

    // 0x181200552: mov r14, r8
    r14 = v9984;

    // 0x181200555: xor rdi, rsi
    rdi = t160;

    // 0x181200558: imul rdi, rsi
    rdi = t161;

    // 0x18120055c: mov rcx, rdi
    rcx = v10035;

    // 0x18120055f: shr rcx, 0x3c
    rcx = t162;

    // 0x181200563: mov r8, rdi
    r8 = v10035;

    // 0x181200566: shr r8, 0x20
    r8 = t163;

    // 0x18120056a: shr r8, cl
    r8 = t164;

    // 0x18120056d: xor r9, rdx
    r9 = t165;

    // 0x181200570: imul r9, rax
    r9 = t166;

    // 0x181200574: xor r8, rdi
    r8 = t167;

    // 0x181200577: imul r8, rsi
    r8 = t168;

    // 0x18120057b: xor r8, r9
    r8 = t169;

    // 0x181200588: xor rdx, r8
    rdx = t170;

    // 0x18120059c: mov rsi, r14
    rsi = v10026;

    // 0x18120059f: xor rsi, rax
    rsi = t171;

    // 0x1812005a2: imul rsi, rax
    rsi = t172;

    // 0x1812005a6: mov rcx, rsi
    rcx = v10124;

    // 0x1812005a9: shr rcx, 0x3c
    rcx = t173;

    // 0x1812005ad: mov rdi, rsi
    rdi = v10124;

    // 0x1812005b0: shr rdi, 0x20
    rdi = t174;

    // 0x1812005b4: shr rdi, cl
    rdi = t175;

    // 0x1812005b7: xor rdi, rsi
    rdi = t176;

    // 0x1812005ba: imul rdi, rax
    rdi = t177;

    // 0x1812005be: xor rdi, r9
    rdi = t178;

    // 0x1812005d2: xor rcx, rdi
    rcx = t179;

    // 0x1812005e1: or rcx, rdx
    rcx = t180;

    // 0x1812005e4: sete dl
    rdx = t181;

    // 0x1812005f1: mov rdi, r14
    rdi = v10026;

    // 0x1812005f4: xor rdi, rsi
    rdi = t182;

    // 0x1812005f7: imul rdi, rsi
    rdi = t183;

    // 0x1812005fb: mov rcx, rdi
    rcx = v10231;

    // 0x1812005fe: shr rcx, 0x3c
    rcx = t184;

    // 0x181200602: mov r8, rdi
    r8 = v10231;

    // 0x181200605: shr r8, 0x20
    r8 = t185;

    // 0x181200609: shr r8, cl
    r8 = t186;

    // 0x18120060c: xor r8, rdi
    r8 = t187;

    // 0x18120060f: imul r8, rsi
    r8 = t188;

    // 0x181200613: and dl, bl
    rdx = t189;

    // 0x181200615: xor r8, r9
    r8 = t190;

    // 0x18120062a: sete sil
    rsi = t191;

    // 0x18120062e: movzx ecx, dl
    rcx = t192;

    // 0x181200631: and esi, ecx
    rsi = t193;

    // 0x181200644: mov rcx, rsi
    rcx = v10304;

    // 0x181200647: or rcx, rax
    rcx = t194;

    // 0x18120065b: imul rax, rcx
    rax = t195;

    // 0x181200669: add rcx, rax
    rcx = t196;

    // 0x18120066c: mov rax, qword ptr [r12 + 0xf8]
    rax = v8143;

    // 0x181200685: mov rdx, r10
    rdx = v9965;

    // 0x1812006ba: add rax, rdi
    rax = v10416;

    // 0x1812006bd: add rax, qword ptr [r12 + 0x80]
    rax = v8079;

    // 0x1812006cc: imul rcx, qword ptr [r12 + 0xb8]
    rcx = t197;

    // 0x1812006dc: mov rax, qword ptr [r12]
    rax = v8804;

    // 0x1812006e7: mov rax, qword ptr [r12 + 0x78]
    rax = v8077;

    // 0x1812006f3: mov rax, qword ptr [r12 + 0x88]
    rax = v8004;

    // 0x181200702: mov rax, qword ptr [r12 + 0xa0]
    rax = v8149;

    // 0x181200711: mov rax, qword ptr [r12 + 0xc0]
    rax = v8492;

    // 0x181200720: mov rax, qword ptr [r12 + 0xc8]
    rax = v8109;

    // 0x18120072f: mov rax, qword ptr [r12 + 0xf0]
    rax = v8341;

    // 0x18120073e: mov rax, qword ptr [r12 + 0x120]
    rax = v8140;

    // 0x18120074d: mov rax, qword ptr [r12 + 0x190]
    rax = v8095;

    // 0x18120077a: mov rsi, rcx
    rsi = v10609;

    // 0x181200799: mov rax, rsi
    rax = v10633;

    // 0x1812007a2: mov r10, rax
    r10 = v10703;

    // 0x1812007c5: mov r9, r8
    r9 = v10778;

    // 0x1812007eb: mov rcx, rdx
    rcx = v10707;

    // 0x18120095f: add rdx, rcx
    rdx = v11430;

    // 0x181200999: mov r8, rdx
    r8 = v11449;

    // 0x181200a02: mov r12, rdi
    r12 = v11593;

    // 0x181200b5b: mov r12, qword ptr [rbp - 0x58]
    r12 = v11856;

    // 0x181200b7f: mov r14, r10
    r14 = v12288;

    // 0x181200ba1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11593;

    // 0x181200ba8: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12013;

    // 0x181200d12: mov r8, rdi
    r8 = v12946;

    // 0x181200d18: mov rdx, rax
    rdx = v12869;

    // 0x181200d55: mov rax, qword ptr [rbp - 0x1a8]
    rax = v10026;

    // 0x181200d5c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8946;

    // 0x181200d63: lea rcx, [rax + rdx]
    rcx = v13082;

    // 0x181200d71: and rcx, rsi
    rcx = t198;

    // 0x181200d74: shr rax, 0x2a
    rax = t199;

    // 0x181200d7b: adc eax, 0
    rax = t200;

    // 0x181200d7e: shl rax, 0x2a
    rax = t201;

    // 0x181200d82: or rax, rcx
    rax = t202;

    // 0x181200d8c: sub r12, rax
    r12 = t203;

    // 0x181200d9e: sub r13, rax
    r13 = t204;

    // 0x181200da1: sub r13, r12
    r13 = v13151;

    // 0x181200da4: imul r13, qword ptr [rbp - 0x98]
    r13 = v13159;

    // 0x181200dac: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v10384;

    // 0x181200db9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8936;

    // 0x181200de2: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9638;

    // 0x181200dfd: mov rcx, r9
    rcx = v13171;

    // 0x181200e08: mov r14, r8
    r14 = v13253;

    // 0x181200e17: mov r9, qword ptr [rbp - 0x150]
    r9 = v10371;

    // 0x181200e59: add rax, r12
    rax = v13128;

    // 0x181200f17: mov r10, qword ptr [rbp - 0x100]
    r10 = v8912;

    // 0x181200f2e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9196;

    // 0x181200f35: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9539;

    // 0x181200f47: sub rax, rcx
    rax = v13780;

    // 0x181200f4a: mov rbx, qword ptr [rbp - 0x160]
    rbx = v8899;

    // 0x181200f54: add r14, rcx
    r14 = v13798;

    // 0x181200f57: mov r13, qword ptr [rbp - 0x98]
    r13 = v9577;

    // 0x181200f5e: imul rax, r13
    rax = v13788;

    // 0x18120100e: mov rdi, rsi
    rdi = v14083;

    // 0x18120102b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9196;

    // 0x18120103d: sub rax, rcx
    rax = v14121;

    // 0x181201040: mov r9, rcx
    r9 = v14129;

    // 0x181201043: imul rax, r13
    rax = v14133;

    // 0x181201054: mov rsi, qword ptr [rbp - 0x228]
    rsi = v9664;

    // 0x18120105b: xor rsi, rdx
    rsi = t205;

    // 0x18120105e: imul rsi, rdx
    rsi = t206;

    // 0x181201062: mov rcx, rsi
    rcx = v14166;

    // 0x181201065: shr rcx, 0x3c
    rcx = t207;

    // 0x181201069: mov r8, rsi
    r8 = v14166;

    // 0x18120106c: shr r8, 0x20
    r8 = t208;

    // 0x181201070: shr r8, cl
    r8 = t209;

    // 0x181201073: add r11, r9
    r11 = v14147;

    // 0x181201079: xor r8, rsi
    r8 = t210;

    // 0x18120107c: imul r8, rdx
    r8 = t211;

    // 0x18120108a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8936;

    // 0x18120108e: mov rdx, rsi
    rdx = v14224;

    // 0x181201091: xor rdx, rax
    rdx = v14222;

    // 0x181201098: mov rcx, rdx
    rcx = v14235;

    // 0x18120109f: mov r12, rdx
    r12 = v14235;

    // 0x1812010a9: xor r8, qword ptr [rbp - 0xf0]
    r8 = t212;

    // 0x1812010c8: mov rdx, rsi
    rdx = v14224;

    // 0x1812010cb: mov r9, rsi
    r9 = v14224;

    // 0x1812010ce: xor rdx, rax
    rdx = v14293;

    // 0x1812010d5: mov rcx, rdx
    rcx = v14306;

    // 0x1812010dc: mov rsi, rdx
    rsi = v14306;

    // 0x181201107: mov rsi, r9
    rsi = v14297;

    // 0x18120110a: mov r10, r9
    r10 = v14297;

    // 0x18120110d: xor rsi, rdx
    rsi = v14362;

    // 0x181201114: mov rcx, rsi
    rcx = v14375;

    // 0x18120111b: mov rbx, rsi
    rbx = v14375;

    // 0x181201146: add r9, r8
    r9 = t213;

    // 0x181201149: mov rbx, qword ptr [rbp - 0x148]
    rbx = v9958;

    // 0x181201150: imul rbx, r9
    rbx = t214;

    // 0x181201167: mov rdx, r10
    rdx = v14366;

    // 0x18120116a: mov r13, r10
    r13 = v14366;

    // 0x18120116d: xor rdx, r8
    rdx = v14463;

    // 0x181201174: mov rcx, rdx
    rcx = v14476;

    // 0x18120117b: mov rax, rdx
    rax = v14476;

    // 0x181201193: mov r14, rdi
    r14 = v14090;

    // 0x1812011c5: mov rdi, rax
    rdi = v14552;

    // 0x1812011d9: mov rdx, r13
    rdx = v14467;

    // 0x1812011dc: xor rdx, rax
    rdx = v14572;

    // 0x1812011e3: mov rcx, rdx
    rcx = v14583;

    // 0x1812011ea: mov rsi, rdx
    rsi = v14583;

    // 0x181201205: mov rax, rsi
    rax = v14623;

    // 0x181201208: sub rax, rbx
    rax = t215;

    // 0x181201215: mov rsi, r10
    rsi = v14546;

    // 0x18120121f: mov rcx, rsi
    rcx = v14662;

    // 0x181201226: mov r12, rsi
    r12 = v14662;

    // 0x18120123a: add r13, rax
    r13 = t216;

    // 0x18120124e: mov rdx, r10
    rdx = v14546;

    // 0x181201258: mov rcx, rdx
    rcx = v14723;

    // 0x18120125f: mov rsi, rdx
    rsi = v14723;

    // 0x181201266: shr rsi, cl
    rsi = v14738;

    // 0x181201292: mov rsi, r10
    rsi = v14546;

    // 0x18120129c: mov rcx, rsi
    rcx = v14798;

    // 0x1812012a3: mov r8, rsi
    r8 = v14798;

    // 0x1812012da: mov rsi, r10
    rsi = v14546;

    // 0x1812012e4: mov rcx, rsi
    rcx = v14885;

    // 0x1812012eb: mov r8, rsi
    r8 = v14885;

    // 0x181201320: mov rsi, r10
    rsi = v14546;

    // 0x18120132a: mov rcx, rsi
    rcx = v14966;

    // 0x181201331: mov r8, rsi
    r8 = v14966;

    // 0x18120134e: add r13, rbx
    r13 = v14443;

    // 0x181201351: sub r8, r13
    r8 = t217;

    // 0x18120135e: add rbx, r8
    rbx = t218;

    // 0x181201365: add rbx, r13
    rbx = v15031;

    // 0x181201368: mov rcx, rbx
    rcx = v15061;

    // 0x18120136b: neg rcx
    rcx = t219;

    // 0x18120136e: mov r13, rcx
    r13 = v15071;

    // 0x181201371: mov rax, qword ptr [rbp - 0xc8]
    rax = v9539;

    // 0x18120137c: mov r8, qword ptr [rbp - 0x148]
    r8 = v9958;

    // 0x181201383: mov edx, r8d
    rdx = t154;

    // 0x18120138f: sub r9, rbx
    r9 = t220;

    // 0x181201392: sub r9, r13
    r9 = v15109;

    // 0x18120139d: sub rcx, rax
    rcx = v15071;

    // 0x1812013aa: add r12, rcx
    r12 = t221;

    // 0x1812013b7: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v10026;

    // 0x1812013be: xor rsi, rdx
    rsi = t222;

    // 0x1812013c1: imul rsi, rdx
    rsi = t223;

    // 0x1812013c5: mov rcx, rsi
    rcx = v15160;

    // 0x1812013c8: shr rcx, 0x3c
    rcx = t224;

    // 0x1812013cc: mov rdi, rsi
    rdi = v15160;

    // 0x1812013cf: shr rdi, 0x20
    rdi = t225;

    // 0x1812013d3: shr rdi, cl
    rdi = t226;

    // 0x1812013d6: xor rdi, rsi
    rdi = t227;

    // 0x1812013d9: imul rdi, rdx
    rdi = t228;

    // 0x1812013dd: xor rdi, qword ptr [rbp - 0x138]
    rdi = t229;

    // 0x1812013eb: mov rcx, rdi
    rcx = v15200;

    // 0x1812013ee: sub rcx, rbx
    rcx = t230;

    // 0x1812013f1: sub rcx, r13
    rcx = v15220;

    // 0x1812013f4: sub rcx, r9
    rcx = v15228;

    // 0x1812013f7: imul r12, qword ptr [rbp - 0x158]
    r12 = v15141;

    // 0x1812013ff: sub rcx, r12
    rcx = t231;

    // 0x18120140c: add rdx, rcx
    rdx = t232;

    // 0x18120140f: add rbx, qword ptr [rbp - 0x230]
    rbx = t233;

    // 0x181201416: add rbx, rax
    rbx = v15266;

    // 0x181201419: add rbx, r12
    rbx = t234;

    // 0x181201426: add rax, rbx
    rax = t235;

    // 0x181201429: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t236;

    // 0x181201431: add rax, rdx
    rax = t237;

    // 0x181201457: imul r14, r8
    r14 = t238;

    // 0x181201465: imul rsi, r14
    rsi = t239;

    // 0x181201469: add rsi, rax
    rsi = t240;

    // 0x181201476: imul rax, r14
    rax = t241;

    // 0x18120147a: add rax, rcx
    rax = t242;

    // 0x181201487: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8886;

    // 0x181201492: add rcx, rax
    rcx = v15359;

    // 0x18120149d: add rsi, rcx
    rsi = v15345;

    // 0x1812014a0: sub rax, rcx
    rax = v15359;

    // 0x1812014ad: mov r8, r10
    r8 = v14546;

    // 0x1812014b7: mov rcx, r8
    rcx = v15414;

    // 0x1812014be: mov r13, r8
    r13 = v15414;

    // 0x1812014e0: mov rcx, r10
    rcx = v15463;

    // 0x1812014e7: mov rdi, r10
    rdi = v15463;

    // 0x18120150b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13830;

    // 0x1812015f5: add r15, rax
    r15 = t243;

    // 0x1812015f8: add rcx, rax
    rcx = v15395;

    // 0x1812015fb: add rdx, rax
    rdx = v15395;

    // 0x181201608: mov rdi, qword ptr [rbp - 0x118]
    rdi = v10529;

    // 0x18120160f: imul r8, rdi
    r8 = t244;

    // 0x181201613: add rdi, rax
    rdi = t245;

    // 0x181201616: add r8, rax
    r8 = t246;

    // 0x181201621: add rsi, r15
    rsi = v15387;

    // 0x181201624: sub rcx, r15
    rcx = v15862;

    // 0x181201627: sub rdx, r15
    rdx = v15870;

    // 0x18120162a: sub rdi, r15
    rdi = v15886;

    // 0x18120162d: sub r8, r15
    r8 = v15894;

    // 0x181201630: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9539;

    // 0x18120163b: add rsi, rcx
    rsi = v15906;

    // 0x18120163e: sub rdx, rcx
    rdx = v15922;

    // 0x181201641: sub rdi, rcx
    rdi = v15930;

    // 0x181201644: sub r8, rcx
    r8 = v15938;

    // 0x18120164f: add rsi, rdx
    rsi = v15952;

    // 0x181201652: sub rdi, rdx
    rdi = v15968;

    // 0x181201655: sub r8, rdx
    r8 = v15976;

    // 0x181201658: mov r12, qword ptr [rbp - 0x158]
    r12 = v10322;

    // 0x18120165f: imul rdi, r12
    rdi = v15996;

    // 0x181201663: add rsi, rdi
    rsi = t247;

    // 0x181201666: sub r8, rdi
    r8 = t248;

    // 0x181201669: imul r8, qword ptr [rbp - 0xf8]
    r8 = t249;

    // 0x181201671: add r8, rsi
    r8 = t250;

    // 0x18120167b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15499;

    // 0x18120168f: mov r11, rcx
    r11 = v16059;

    // 0x1812016a3: mov rax, rdx
    rax = v16090;

    // 0x1812016a6: mov r8, qword ptr [rbp - 0x120]
    r8 = v10581;

    // 0x1812016ad: and rax, r8
    rax = t251;

    // 0x1812016b0: add rax, rax
    rax = t252;

    // 0x1812016b3: lea rcx, [rdx + r8]
    rcx = t253;

    // 0x1812016b7: mov rsi, rcx
    rsi = v16117;

    // 0x1812016ba: sub rcx, rax
    rcx = t254;

    // 0x1812016bd: mov rdi, r8
    rdi = v16100;

    // 0x1812016c0: shr r8, 0x29
    r8 = t255;

    // 0x1812016c4: mov r10, r8
    r10 = v16131;

    // 0x1812016c7: mov r8, rdx
    r8 = v16090;

    // 0x1812016ca: mov rax, rdx
    rax = v16090;

    // 0x1812016d1: and r10d, edx
    r10 = t256;

    // 0x1812016e1: and rsi, r15
    rsi = t257;

    // 0x1812016e4: shr rdi, 0x2a
    rdi = t258;

    // 0x1812016ef: adc eax, edi
    rax = t259;

    // 0x1812016f1: and rcx, r15
    rcx = t260;

    // 0x1812016f7: sbb eax, r10d
    rax = t261;

    // 0x1812016fa: shl rax, 0x2a
    rax = t262;

    // 0x1812016fe: or rax, rcx
    rax = t263;

    // 0x181201711: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10503;

    // 0x181201718: sub rdx, rax
    rdx = t264;

    // 0x181201721: imul rcx, rdx
    rcx = v16273;

    // 0x181201725: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10371;

    // 0x18120172c: sub rdx, rax
    rdx = t265;

    // 0x18120172f: add rax, rcx
    rax = t266;

    // 0x181201732: sub rdx, rcx
    rdx = t267;

    // 0x181201735: imul rdx, qword ptr [rbp - 0x140]
    rdx = t268;

    // 0x18120173d: add rdx, rax
    rdx = t269;

    // 0x18120176b: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v10384;

    // 0x181201780: mov rcx, qword ptr [rbp - 0x198]
    rcx = v10399;

    // 0x18120178b: mov r10, qword ptr [rbp - 0x130]
    r10 = v10456;

    // 0x181201792: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v14552;

    // 0x18120179d: mov r8, qword ptr [rbp - 0x160]
    r8 = v8899;

    // 0x1812017a4: mov rdi, r8
    rdi = v16386;

    // 0x1812017c3: mov r13, qword ptr [rbp - 0x80]
    r13 = v10433;

    // 0x1812017c7: sub r13, r10
    r13 = v16443;

    // 0x1812017ca: mov r15, qword ptr [rbp - 0x88]
    r15 = v10416;

    // 0x1812017d1: add r15, r13
    r15 = v16445;

    // 0x1812017d4: add rdx, r15
    rdx = v16399;

    // 0x1812017f2: mov rdi, qword ptr [rbp - 0x218]
    rdi = v10542;

    // 0x1812017fc: add rsi, r15
    rsi = v16501;

    // 0x18120180d: add r8, r15
    r8 = v16519;

    // 0x181201810: mov r15, qword ptr [rbp - 0xa0]
    r15 = v14995;

    // 0x18120181b: sub r13, rdx
    r13 = v16445;

    // 0x181201822: add rax, r13
    rax = v16537;

    // 0x181201825: mov rdi, r13
    rdi = v16537;

    // 0x18120182c: mov r13, r9
    r13 = v15946;

    // 0x18120182f: sub rax, rdi
    rax = v16549;

    // 0x181201832: mov r14, qword ptr [rbp - 0x98]
    r14 = v15091;

    // 0x18120183d: sub rsi, rdx
    rsi = v16509;

    // 0x181201840: sub rsi, rdi
    rsi = v16579;

    // 0x181201843: sub rsi, rax
    rsi = v16587;

    // 0x181201853: imul rsi, r12
    rsi = v16605;

    // 0x181201857: sub r8, rdx
    r8 = v16523;

    // 0x18120185a: sub r8, rdi
    r8 = v16617;

    // 0x18120185d: sub r8, rax
    r8 = v16625;

    // 0x181201870: add rcx, r11
    rcx = v16366;

    // 0x181201873: add rcx, r10
    rcx = v16382;

    // 0x181201876: add rcx, rdx
    rcx = v16533;

    // 0x181201879: add rcx, rdi
    rcx = v16559;

    // 0x18120187c: add rcx, rax
    rcx = v16575;

    // 0x18120187f: add rcx, rsi
    rcx = v16613;

    // 0x181201882: imul r9, qword ptr [rbp - 0xf8]
    r9 = t270;

    // 0x18120188a: add rcx, r9
    rcx = t271;

    // 0x18120189e: mov r9, qword ptr [rbp - 0x90]
    r9 = v10516;

    // 0x1812018a5: imul rsi, r9
    rsi = t272;

    // 0x1812018a9: mov r12, qword ptr [rbp - 0x148]
    r12 = v9958;

    // 0x1812018b0: mov rax, r12
    rax = v16738;

    // 0x1812018b3: imul rax, r9
    rax = t273;

    // 0x1812018c1: imul rdx, rax
    rdx = t274;

    // 0x1812018cf: imul rax, rcx
    rax = t275;

    // 0x1812018d3: add rax, rsi
    rax = t276;

    // 0x1812018d6: mov rsi, r15
    rsi = v16531;

    // 0x1812018d9: or rsi, rbx
    rsi = v16380;

    // 0x1812018e6: imul rdi, r9
    rdi = t277;

    // 0x1812018ea: add rdi, rdx
    rdi = t278;

    // 0x1812018f1: add rax, rdi
    rax = v16758;

    // 0x1812018f4: sub rdx, rdi
    rdx = v16748;

    // 0x1812018f7: imul rcx, r9
    rcx = t279;

    // 0x181201905: imul rsi, r9
    rsi = t280;

    // 0x181201909: add rcx, rdx
    rcx = t281;

    // 0x18120190c: add rsi, rdx
    rsi = t282;

    // 0x181201913: add rax, rdx
    rax = v16793;

    // 0x181201916: sub rcx, rdx
    rcx = v16819;

    // 0x181201919: sub rsi, rdx
    rsi = v16827;

    // 0x181201920: add rax, rcx
    rax = v16839;

    // 0x181201923: sub rsi, rcx
    rsi = v16855;

    // 0x181201926: imul rsi, qword ptr [rbp - 0x140]
    rsi = t283;

    // 0x18120192e: add rsi, rax
    rsi = t284;

    // 0x18120193d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13253;

    // 0x181201962: mov rax, qword ptr [rbp - 0x208]
    rax = v10555;

    // 0x181201969: mov rsi, rax
    rsi = v16934;

    // 0x18120197a: imul rcx, r12
    rcx = t285;

    // 0x18120198c: mov rdx, rax
    rdx = v16934;

    // 0x18120198f: sub rsi, rcx
    rsi = t286;

    // 0x181201996: add rsi, rcx
    rsi = v16961;

    // 0x181201999: mov rdi, rsi
    rdi = v16985;

    // 0x1812019ad: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16059;

    // 0x1812019c8: mov r9, rcx
    r9 = v17008;

    // 0x1812019ef: add rax, rdi
    rax = t287;

    // 0x181201a44: mov r11, rdi
    r11 = v17212;

    // 0x181201a58: mov rdi, r9
    rdi = v17033;

    // 0x181201a75: mov r8, qword ptr [rbp - 0x30]
    r8 = v10635;

    // 0x181201a80: mov r15, r8
    r15 = v17273;

    // 0x181201a98: mov r14, qword ptr [rbp - 0x18]
    r14 = v15516;

    // 0x181201ae0: mov r11, r9
    r11 = v17246;

    // 0x181201b23: mov rax, qword ptr [rbp - 0x210]
    rax = v10722;

    // 0x181201b3b: mov rdi, rdx
    rdi = v17564;

    // 0x181201b65: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10778;

    // 0x181201c31: mov rax, qword ptr [rbp - 0x128]
    rax = v17599;

    // 0x181201c3b: mov r8, qword ptr [rbp - 0x130]
    r8 = v17573;

    // 0x181201cc4: add r9, rax
    r9 = v18217;

    // 0x181201ccb: add r9, rsi
    r9 = v18248;

    // 0x181201cce: mov rax, qword ptr [rbp - 0x18]
    rax = v17359;

    // 0x181201ce5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16059;

    // 0x181201d41: mov r15, r9
    r15 = v18267;

    // 0x181201de0: mov r8, rbx
    r8 = v18687;

    // 0x181201dea: mov rax, qword ptr [rbp - 0x28]
    rax = v16059;

    // 0x181201df6: mov rax, qword ptr [rbp - 0x100]
    rax = v8912;

    // 0x181201eca: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16059;

    // 0x181201fa9: mov rdi, rax
    rdi = v19444;

    // 0x181202033: mov rcx, rax
    rcx = v19670;

    // 0x181202088: mov rax, qword ptr [rbp - 0xd0]
    rax = v19423;

    // 0x1812020a3: mov r11, qword ptr [rbp - 0x38]
    r11 = v18512;

    // 0x1812020ab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18703;

    // 0x18120211e: mov r11, qword ptr [rbp - 0x30]
    r11 = v19275;

    // 0x18120212d: mov r13, qword ptr [rbp - 0x88]
    r13 = v19335;

    // 0x18120216c: mov r15, qword ptr [rbp - 0x188]
    r15 = v19743;

    // 0x1812021e8: mov r9, qword ptr [rbp - 0x190]
    r9 = v19117;

    // 0x181202277: mov rbx, r15
    rbx = v20401;

    // 0x1812022af: mov rdx, qword ptr [rbp - 0x20]
    rdx = v19591;

    // 0x1812022ba: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19522;

    // 0x181202337: mov rcx, qword ptr [rbp - 0x38]
    rcx = v19922;

    // 0x181202364: mov r13, rcx
    r13 = v20882;

    // 0x181202373: mov r10, rcx
    r10 = v20910;

    // 0x1812023a0: mov r12, qword ptr [rbp - 0x238]
    r12 = v20152;

    // 0x1812023ae: mov rsi, rdx
    rsi = v20987;

    // 0x1812023b7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v19423;

    // 0x1812023ef: mov rdi, r10
    rdi = v20912;

    // 0x1812023ff: mov r10, r13
    r10 = v20886;

    // 0x181202455: mov r13, qword ptr [rbp - 0x30]
    r13 = v20014;

    // 0x181202484: mov rax, qword ptr [rbp - 0x20]
    rax = v20579;

    // 0x181202491: mov rbx, rax
    rbx = v21292;

    // 0x1812024a8: mov r8, rcx
    r8 = v21336;

    // 0x1812024b2: mov rax, qword ptr [rbp - 0x78]
    rax = v19444;

    // 0x1812024b9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v20823;

    // 0x1812024c0: mov rcx, r12
    rcx = v20977;

    // 0x18120250d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v21139;

    // 0x181202523: mov rcx, qword ptr [rbp - 0x90]
    rcx = v20231;

    // 0x181202543: mov r14, qword ptr [rbp - 0x270]
    r14 = v18651;

    // 0x181202551: mov rbx, qword ptr [rbp - 0x70]
    rbx = v18703;

    // 0x181202702: mov r14, qword ptr [rbp - 0x168]
    r14 = v21381;

    // 0x18120273e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v21302;

    // 0x18120276b: mov r11, qword ptr [rbp - 0x170]
    r11 = v21336;

    // 0x18120277c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21400;

    // 0x181202796: mov rsi, rcx
    rsi = v22325;

    // 0x1812027fb: mov r9, qword ptr [rbp - 0x90]
    r9 = v21540;

    // 0x181202808: mov rcx, qword ptr [rbp - 0x28]
    rcx = v19096;

    // 0x18120280f: mov rax, qword ptr [rbp - 0x278]
    rax = v18948;

    // 0x181202823: mov rax, qword ptr [rbp - 0xe8]
    rax = v19069;

    // 0x18120282d: mov r11, qword ptr [rbp - 0x268]
    r11 = v20185;

    // 0x181202881: mov rdi, qword ptr [rbp - 0x120]
    rdi = v20206;

    // 0x18120288b: mov r14, qword ptr [rbp - 0x18]
    r14 = v21501;

    // 0x181202936: mov r13, qword ptr [rbp - 0x30]
    r13 = v22513;

    // 0x1812029bd: mov rcx, rax
    rcx = v23238;

    // 0x1812029d0: mov rsi, qword ptr [rbp - 0x288]
    rsi = v17212;

    // 0x1812029d7: mov rdx, rsi
    rdx = v23260;

    // 0x1812029ff: mov rdx, qword ptr [rbp - 0x290]
    rdx = v17321;

    // 0x181202a4f: shr r14d, 0x14
    r14 = 0xb4c;

    // 0x181202a53: mov r10, rax
    r10 = v23308;

    // 0x181202a82: mov r11d, 0xfffff
    r11 = 0xfffff;

    // 0x181202aa4: mov r9, qword ptr [rbp - 0x220]
    r9 = v8767;

    // 0x181202aab: mov rcx, qword ptr [rbp - 0x138]
    rcx = v15304;

    // 0x181202ab5: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v16038;

    // 0x181202ac0: mov rcx, qword ptr [rbp - 0x150]
    rcx = v16324;

    // 0x181202acb: mov rcx, qword ptr [rbp - 0x198]
    rcx = v16711;

    // 0x181202ad9: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v16887;

    // 0x181202ae7: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v10475;

    // 0x181202af5: seta cl
    rcx = t288;

    // 0x181202b1a: mov rcx, qword ptr [rbp - 0x298]
    rcx = v17183;

    // 0x181202b23: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v10384;

    // 0x181202b31: mov rsi, rcx
    rsi = v23755;

    // 0x181202b70: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v16938;

    // 0x181202b77: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v16985;

    // 0x181202b7e: sub rcx, rsi
    rcx = t289;

    // 0x181202b81: add rcx, rdx
    rcx = t290;

    // 0x181202b88: add rcx, rax
    rcx = t291;

    // 0x181202b8b: mov r12, qword ptr [rbp - 0xa0]
    r12 = v14995;

    // 0x181202b96: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v17077;

    // 0x181202b9d: add rdi, rcx
    rdi = v23914;

    // 0x181202ba0: add rcx, rsi
    rcx = v23880;

    // 0x181202bad: mov rsi, qword ptr [rbp - 0x208]
    rsi = v10555;

    // 0x181202bc9: sub rax, rcx
    rax = t292;

    // 0x181202bcc: sub rdx, rcx
    rdx = t293;

    // 0x181202bcf: neg rcx
    rcx = t294;

    // 0x181202bd2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9539;

    // 0x181202bdd: mov rsi, rdi
    rsi = v23916;

    // 0x181202be0: add rsi, rcx
    rsi = v23983;

    // 0x181202be3: sub rax, rcx
    rax = v23953;

    // 0x181202be6: sub rdx, rcx
    rdx = v23961;

    // 0x181202be9: mov r15, qword ptr [rbp - 0x98]
    r15 = v15091;

    // 0x181202bf4: add rsi, rax
    rsi = v23985;

    // 0x181202bf7: sub rdx, rax
    rdx = v24001;

    // 0x181202bfa: mov r10, qword ptr [rbp - 0x140]
    r10 = v10337;

    // 0x181202c01: imul rdx, r10
    rdx = t295;

    // 0x181202c05: add rdx, rsi
    rdx = t296;

    // 0x181202c16: mov rax, qword ptr [rbp - 0x218]
    rax = v10542;

    // 0x181202c21: mov rdx, qword ptr [rbp - 0x2f0]
    rdx = v10568;

    // 0x181202c28: sub rax, rdx
    rax = t297;

    // 0x181202c2b: add rax, qword ptr [rbp - 0x2c0]
    rax = t298;

    // 0x181202c3c: add rax, rsi
    rax = t299;

    // 0x181202c3f: imul rax, qword ptr [rbp - 0x158]
    rax = v24084;

    // 0x181202c47: sub rcx, rdx
    rcx = t300;

    // 0x181202c4a: add rdx, rax
    rdx = t301;

    // 0x181202c4d: sub rcx, rax
    rcx = t302;

    // 0x181202c5a: add rbx, rcx
    rbx = t303;

    // 0x181202c5d: imul rbx, qword ptr [rbp - 0xf8]
    rbx = t304;

    // 0x181202c65: add rbx, rdx
    rbx = t305;

    // 0x181202c72: mov r9, qword ptr [rbp - 0x228]
    r9 = v9664;

    // 0x181202c79: mov r8, r9
    r8 = v24144;

    // 0x181202c7c: xor r8, rsi
    r8 = t306;

    // 0x181202c7f: imul r8, rsi
    r8 = t307;

    // 0x181202c83: mov rcx, r8
    rcx = v24155;

    // 0x181202c86: shr rcx, 0x3c
    rcx = t308;

    // 0x181202c8a: mov rdx, r8
    rdx = v24155;

    // 0x181202c8d: shr rdx, 0x20
    rdx = t309;

    // 0x181202c91: shr rdx, cl
    rdx = t310;

    // 0x181202c9e: xor rdi, qword ptr [rbp - 0x100]
    rdi = 0x1aac81fddcb518ce;

    // 0x181202ca5: xor rdx, r8
    rdx = t311;

    // 0x181202ca8: imul rdx, rsi
    rdx = t312;

    // 0x181202cac: movabs rsi, 0x4c4d35d254a4a257
    rsi = 0x4c4d35d254a4a257;

    // 0x181202cb6: mov r8, r9
    r8 = v24144;

    // 0x181202cb9: xor r8, rsi
    r8 = t313;

    // 0x181202cbc: imul r8, rsi
    r8 = t314;

    // 0x181202cc0: mov rcx, r8
    rcx = v24215;

    // 0x181202cc3: mov r9, r8
    r9 = v24215;

    // 0x181202cc6: shr rcx, 0x3c
    rcx = t315;

    // 0x181202cca: shr r8, 0x20
    r8 = t316;

    // 0x181202cce: shr r8, cl
    r8 = t317;

    // 0x181202cd1: xor r8, r9
    r8 = t318;

    // 0x181202cd4: imul r8, rsi
    r8 = t319;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t327;
    *(uint8_t*)0x7fff001fee7e = t328;
    *(uint8_t*)0x7fff001fee7d = t329;
    *(uint8_t*)0x7fff001fee7c = t330;
    *(uint8_t*)0x7fff001fee7b = t331;
    *(uint8_t*)0x7fff001fee7a = t332;
    *(uint8_t*)0x7fff001fee79 = t333;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t341;
    *(uint8_t*)0x7fff001feebe = t342;
    *(uint8_t*)0x7fff001feebd = t343;
    *(uint8_t*)0x7fff001feebc = t344;
    *(uint8_t*)0x7fff001feebb = t345;
    *(uint8_t*)0x7fff001feeba = t346;
    *(uint8_t*)0x7fff001feeb9 = t347;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t348;
    *(uint8_t*)0x7fff001feec6 = t349;
    *(uint8_t*)0x7fff001feec5 = t350;
    *(uint8_t*)0x7fff001feec4 = t351;
    *(uint8_t*)0x7fff001feec3 = t352;
    *(uint8_t*)0x7fff001feec2 = t353;
    *(uint8_t*)0x7fff001feec1 = t354;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t355;
    *(uint8_t*)0x7fff001feee6 = t356;
    *(uint8_t*)0x7fff001feee5 = t357;
    *(uint8_t*)0x7fff001feee4 = t358;
    *(uint8_t*)0x7fff001feee3 = t359;
    *(uint8_t*)0x7fff001feee2 = t360;
    *(uint8_t*)0x7fff001feee1 = t361;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t362;
    *(uint8_t*)0x7fff001feefe = t363;
    *(uint8_t*)0x7fff001feefd = t364;
    *(uint8_t*)0x7fff001feefc = t365;
    *(uint8_t*)0x7fff001feefb = t366;
    *(uint8_t*)0x7fff001feefa = t367;
    *(uint8_t*)0x7fff001feef9 = t368;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t369;
    *(uint8_t*)0x7fff001fef0e = t370;
    *(uint8_t*)0x7fff001fef0d = t371;
    *(uint8_t*)0x7fff001fef0c = t372;
    *(uint8_t*)0x7fff001fef0b = t373;
    *(uint8_t*)0x7fff001fef0a = t374;
    *(uint8_t*)0x7fff001fef09 = t375;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t376;
    *(uint8_t*)0x7fff001fef36 = t377;
    *(uint8_t*)0x7fff001fef35 = t378;
    *(uint8_t*)0x7fff001fef34 = t379;
    *(uint8_t*)0x7fff001fef33 = t380;
    *(uint8_t*)0x7fff001fef32 = t381;
    *(uint8_t*)0x7fff001fef31 = t382;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t390;
    *(uint8_t*)0x7fff001fef7e = t391;
    *(uint8_t*)0x7fff001fef7d = t392;
    *(uint8_t*)0x7fff001fef7c = t393;
    *(uint8_t*)0x7fff001fef7b = t394;
    *(uint8_t*)0x7fff001fef7a = t395;
    *(uint8_t*)0x7fff001fef79 = t396;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t397;
    *(uint8_t*)0x7fff001fefbe = t398;
    *(uint8_t*)0x7fff001fefbd = t399;
    *(uint8_t*)0x7fff001fefbc = t400;
    *(uint8_t*)0x7fff001fefbb = t401;
    *(uint8_t*)0x7fff001fefba = t402;
    *(uint8_t*)0x7fff001fefb9 = t403;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d463c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18135f10b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18135f119: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18135f12e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180f6a3eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f6a3fe: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x180f6a40a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t404;
    *(uint8_t*)0x7fff001fedb6 = t405;
    *(uint8_t*)0x7fff001fedb5 = t406;
    *(uint8_t*)0x7fff001fedb4 = t407;
    *(uint8_t*)0x7fff001fedb3 = t408;
    *(uint8_t*)0x7fff001fedb2 = t409;
    *(uint8_t*)0x7fff001fedb1 = t410;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x180f6a435: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdd076979ed77ad9b;

    // 0x180f6a448: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdd076979ed77ad9c;

    // 0x180f6a458: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2879;

    // 0x180f6a476: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v2928;

    // 0x180f6a497: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t411;
    *(uint8_t*)0x7fff001fedc6 = t412;
    *(uint8_t*)0x7fff001fedc5 = t413;
    *(uint8_t*)0x7fff001fedc4 = t414;
    *(uint8_t*)0x7fff001fedc3 = t415;
    *(uint8_t*)0x7fff001fedc2 = t416;
    *(uint8_t*)0x7fff001fedc1 = t417;
    *(uint64_t*)0x7fff001fedc0 = v2966;

    // 0x180f6a4a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbe952c033f47db68;

    // 0x180f6a4b7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x874f66f61f33d470;

    // 0x180f6a4be: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3013;

    // 0x180f6a532: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3146;

    // 0x180f6a53a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3164;

    // 0x180f6a548: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3077;

    // 0x180f6a574: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3115;

    // 0x180f6a587: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3266;

    // 0x180f6a58f: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3284;

    // 0x180f6a5d3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xac067d697d1c8e98;

    // 0x180f6a5da: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3379;

    // 0x180f6a5e2: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3392;

    // 0x180f6a67e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t418;
    *(uint8_t*)0x7fff001fecce = t419;
    *(uint8_t*)0x7fff001feccd = t420;
    *(uint8_t*)0x7fff001feccc = t421;
    *(uint8_t*)0x7fff001feccb = t422;
    *(uint8_t*)0x7fff001fecca = t423;
    *(uint8_t*)0x7fff001fecc9 = t424;
    *(uint64_t*)0x7fff001fecc8 = v3560;

    // 0x180f6a68f: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t425;
    *(uint8_t*)0x7fff001fed1e = t426;
    *(uint8_t*)0x7fff001fed1d = t427;
    *(uint8_t*)0x7fff001fed1c = t428;
    *(uint8_t*)0x7fff001fed1b = t429;
    *(uint8_t*)0x7fff001fed1a = t430;
    *(uint8_t*)0x7fff001fed19 = t431;
    *(uint64_t*)0x7fff001fed18 = v3516;

    // 0x180f6a6c8: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t432;
    *(uint8_t*)0x7fff001fecc6 = t433;
    *(uint8_t*)0x7fff001fecc5 = t434;
    *(uint8_t*)0x7fff001fecc4 = t435;
    *(uint8_t*)0x7fff001fecc3 = t436;
    *(uint8_t*)0x7fff001fecc2 = t437;
    *(uint8_t*)0x7fff001fecc1 = t438;
    *(uint64_t*)0x7fff001fecc0 = v3651;

    // 0x180f6a6e6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t439;
    *(uint8_t*)0x7fff001fecd6 = t440;
    *(uint8_t*)0x7fff001fecd5 = t441;
    *(uint8_t*)0x7fff001fecd4 = t442;
    *(uint8_t*)0x7fff001fecd3 = t443;
    *(uint8_t*)0x7fff001fecd2 = t444;
    *(uint8_t*)0x7fff001fecd1 = t445;
    *(uint64_t*)0x7fff001fecd0 = v3689;

    // 0x180f6a705: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3738;

    // 0x180f6a757: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x180f6a790: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3762;

    // 0x180f6a7b9: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3858;

    // 0x180f6a7d3: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x180f6a826: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7bdd35057ae8a14b;

    // 0x180f6a8a6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdc0011a9bc434881;

    // 0x180f6a8ea: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8f674a52b5f0c060;

    // 0x180f6a8f3: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4310;

    // 0x180f6a93a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb6b20f9cad1ae423;

    // 0x180f6a942: mov dword ptr [rbp - 0xac], edx
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180f6a94f: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4427;

    // 0x180f6a95a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4445;

    // 0x180f6a962: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4458;

    // 0x180f6a96d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4478;

    // 0x180f6a981: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4505;

    // 0x180f6a99c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4543;

    // 0x180f6a9a6: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4568;

    // 0x180f6a9d7: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v4604;

    // 0x180f6a9e1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4619;

    // 0x180f6a9ec: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t446;
    *(uint8_t*)0x7fff001fed46 = t447;
    *(uint8_t*)0x7fff001fed45 = t448;
    *(uint8_t*)0x7fff001fed44 = t449;
    *(uint8_t*)0x7fff001fed43 = t450;
    *(uint8_t*)0x7fff001fed42 = t451;
    *(uint8_t*)0x7fff001fed41 = t452;
    *(uint64_t*)0x7fff001fed40 = v4632;

    // 0x180f6a9f7: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4645;

    // 0x180f6aa02: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t453;
    *(uint8_t*)0x7fff001fed2e = t454;
    *(uint8_t*)0x7fff001fed2d = t455;
    *(uint8_t*)0x7fff001fed2c = t456;
    *(uint8_t*)0x7fff001fed2b = t457;
    *(uint8_t*)0x7fff001fed2a = t458;
    *(uint8_t*)0x7fff001fed29 = t459;
    *(uint64_t*)0x7fff001fed28 = v4658;

    // 0x180f6aa10: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t460;
    *(uint8_t*)0x7fff001fee16 = t461;
    *(uint8_t*)0x7fff001fee15 = t462;
    *(uint8_t*)0x7fff001fee14 = t463;
    *(uint8_t*)0x7fff001fee13 = t464;
    *(uint8_t*)0x7fff001fee12 = t465;
    *(uint8_t*)0x7fff001fee11 = t466;
    *(uint64_t*)0x7fff001fee10 = v4671;

    // 0x180f6aa1b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t467;
    *(uint8_t*)0x7fff001fed7e = t468;
    *(uint8_t*)0x7fff001fed7d = t469;
    *(uint8_t*)0x7fff001fed7c = t470;
    *(uint8_t*)0x7fff001fed7b = t471;
    *(uint8_t*)0x7fff001fed7a = t472;
    *(uint8_t*)0x7fff001fed79 = t473;
    *(uint64_t*)0x7fff001fed78 = v4684;

    // 0x180f6aa29: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t474;
    *(uint8_t*)0x7fff001fed16 = t475;
    *(uint8_t*)0x7fff001fed15 = t476;
    *(uint8_t*)0x7fff001fed14 = t477;
    *(uint8_t*)0x7fff001fed13 = t478;
    *(uint8_t*)0x7fff001fed12 = t479;
    *(uint8_t*)0x7fff001fed11 = t480;
    *(uint64_t*)0x7fff001fed10 = v4697;

    // 0x180f6aa37: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t481;
    *(uint8_t*)0x7fff001fed36 = t482;
    *(uint8_t*)0x7fff001fed35 = t483;
    *(uint8_t*)0x7fff001fed34 = t484;
    *(uint8_t*)0x7fff001fed33 = t485;
    *(uint8_t*)0x7fff001fed32 = t486;
    *(uint8_t*)0x7fff001fed31 = t487;
    *(uint64_t*)0x7fff001fed30 = v4710;

    // 0x180f6aa45: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4723;

    // 0x180f6aa53: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t488;
    *(uint8_t*)0x7fff001fecfe = t489;
    *(uint8_t*)0x7fff001fecfd = t490;
    *(uint8_t*)0x7fff001fecfc = t491;
    *(uint8_t*)0x7fff001fecfb = t492;
    *(uint8_t*)0x7fff001fecfa = t493;
    *(uint8_t*)0x7fff001fecf9 = t494;
    *(uint64_t*)0x7fff001fecf8 = v4736;

    // 0x180f6aa61: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4749;

    // 0x180f6aa6f: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4762;

    // 0x180f6aa88: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = t495;
    *(uint8_t*)0x7fff001ff026 = t496;
    *(uint8_t*)0x7fff001ff025 = t497;
    *(uint8_t*)0x7fff001ff024 = t498;
    *(uint8_t*)0x7fff001ff023 = t499;
    *(uint8_t*)0x7fff001ff022 = t500;
    *(uint8_t*)0x7fff001ff021 = t501;
    *(uint64_t*)0x7fff001ff020 = v4779;

    // 0x180f6aadb: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v4860;

    // 0x180f6aaf2: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4880;

    // 0x180f6aaff: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4903;

    // 0x180f6ab3a: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4965;

    // 0x180f6ab46: mov r8d, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x180f6ab49: and r8d, edx
    *(bytes<0>*)<sym> = t503;

    // 0x180f6ab4c: lea r14d, [r13 + 0x108]
    *(bytes<0>*)<sym> = t504;

    // 0x180f6ab53: and r14d, edx
    *(bytes<0>*)<sym> = t505;

    // 0x180f6ab5d: mov r12d, eax
    *(bytes<0>*)<sym> = t506;

    // 0x180f6ab60: and r12d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x180f6ab63: cmp r14d, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x180f6ab66: adc eax, 0
    *(bytes<0>*)<sym> = t509;

    // 0x180f6ab6c: and r8d, edx
    *(bytes<0>*)<sym> = t510;

    // 0x180f6ab7d: cmp r8d, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x180f6ab8e: adc r14d, 0
    *(bytes<0>*)<sym> = t512;

    // 0x180f6abef: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5209;

    // 0x180f6ac12: movdqu xmmword ptr [rbx + r10], xmm0
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffff36272acc7b8e993c;

    // 0x180f6ac45: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5318;

    // 0x180f6ac61: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v5351;

    // 0x180f6ad2d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5580;

    // 0x180f6ad93: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5704;

    // 0x180f6adb0: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5333;

    // 0x180f6adee: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5808;

    // 0x180f6adf9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t520;
    *(uint8_t*)0x7fff001fede6 = t521;
    *(uint8_t*)0x7fff001fede5 = t522;
    *(uint8_t*)0x7fff001fede4 = t523;
    *(uint8_t*)0x7fff001fede3 = t524;
    *(uint8_t*)0x7fff001fede2 = t525;
    *(uint8_t*)0x7fff001fede1 = t526;
    *(uint64_t*)0x7fff001fede0 = v5830;

    // 0x180f6ae30: cmp rsi, rdx
    *(bytes<0>*)<sym> = t527;

    // 0x180f6ae33: adc r13d, 0
    *(bytes<0>*)<sym> = t528;

    // 0x180f6aebd: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t529;
    *(uint8_t*)0x7fff001fedb6 = t530;
    *(uint8_t*)0x7fff001fedb5 = t531;
    *(uint8_t*)0x7fff001fedb4 = t532;
    *(uint8_t*)0x7fff001fedb3 = t533;
    *(uint8_t*)0x7fff001fedb2 = t534;
    *(uint8_t*)0x7fff001fedb1 = t535;
    *(uint64_t*)0x7fff001fedb0 = v6101;

    // 0x180f6af44: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t536;
    *(uint8_t*)0x7fff001fee16 = t537;
    *(uint8_t*)0x7fff001fee15 = t538;
    *(uint8_t*)0x7fff001fee14 = t539;
    *(uint8_t*)0x7fff001fee13 = t540;
    *(uint8_t*)0x7fff001fee12 = t541;
    *(uint8_t*)0x7fff001fee11 = t542;
    *(uint64_t*)0x7fff001fee10 = v6269;

    // 0x180f6af67: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6160;

    // 0x180f6af7e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t543;
    *(uint8_t*)0x7fff001fedf6 = t544;
    *(uint8_t*)0x7fff001fedf5 = t545;
    *(uint8_t*)0x7fff001fedf4 = t546;
    *(uint8_t*)0x7fff001fedf3 = t547;
    *(uint8_t*)0x7fff001fedf2 = t548;
    *(uint8_t*)0x7fff001fedf1 = t549;
    *(uint64_t*)0x7fff001fedf0 = v6372;

    // 0x180f6b02b: cmp cl, 1
    *(bytes<0>*)<sym> = 0x1b;

    // 0x180f6b274: mov qword ptr [r11], r12
    *(uint64_t*)0x7fff001fee40 = v7206;

    // 0x180f6b27b: mov qword ptr [r11 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t550;
    *(uint8_t*)0x7fff001fee7e = t551;
    *(uint8_t*)0x7fff001fee7d = t552;
    *(uint8_t*)0x7fff001fee7c = t553;
    *(uint8_t*)0x7fff001fee7b = t554;
    *(uint8_t*)0x7fff001fee7a = t555;
    *(uint8_t*)0x7fff001fee79 = t556;
    *(uint64_t*)0x7fff001fee78 = v7219;

    // 0x180f6b283: mov qword ptr [r11 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t557;
    *(uint8_t*)0x7fff001feebe = t558;
    *(uint8_t*)0x7fff001feebd = t559;
    *(uint8_t*)0x7fff001feebc = t560;
    *(uint8_t*)0x7fff001feebb = t561;
    *(uint8_t*)0x7fff001feeba = t562;
    *(uint8_t*)0x7fff001feeb9 = t563;
    *(uint64_t*)0x7fff001feeb8 = v7232;

    // 0x180f6b28b: mov qword ptr [r11 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t564;
    *(uint8_t*)0x7fff001feec6 = t565;
    *(uint8_t*)0x7fff001feec5 = t566;
    *(uint8_t*)0x7fff001feec4 = t567;
    *(uint8_t*)0x7fff001feec3 = t568;
    *(uint8_t*)0x7fff001feec2 = t569;
    *(uint8_t*)0x7fff001feec1 = t570;
    *(uint64_t*)0x7fff001feec0 = v7245;

    // 0x180f6b299: mov qword ptr [r11 + 0x88], r10
    *(uint64_t*)0x7fff001feec8 = v7258;

    // 0x180f6b2a4: mov qword ptr [r11 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t571;
    *(uint8_t*)0x7fff001feee6 = t572;
    *(uint8_t*)0x7fff001feee5 = t573;
    *(uint8_t*)0x7fff001feee4 = t574;
    *(uint8_t*)0x7fff001feee3 = t575;
    *(uint8_t*)0x7fff001feee2 = t576;
    *(uint8_t*)0x7fff001feee1 = t577;
    *(uint64_t*)0x7fff001feee0 = v7271;

    // 0x180f6b2ab: mov qword ptr [r11 + 0xc8], r14
    *(uint64_t*)0x7fff001fef08 = v6443;

    // 0x180f6b2b2: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t578;
    *(uint8_t*)0x7fff001fef36 = t579;
    *(uint8_t*)0x7fff001fef35 = t580;
    *(uint8_t*)0x7fff001fef34 = t581;
    *(uint8_t*)0x7fff001fef33 = t582;
    *(uint8_t*)0x7fff001fef32 = t583;
    *(uint8_t*)0x7fff001fef31 = t584;
    *(uint64_t*)0x7fff001fef30 = v6514;

    // 0x180f6b2b9: mov qword ptr [r11 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v7000;

    // 0x180f6b2c0: mov qword ptr [r11 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7024;

    // 0x180f6b2c7: mov qword ptr [r11 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t585;
    *(uint8_t*)0x7fff001fefbe = t586;
    *(uint8_t*)0x7fff001fefbd = t587;
    *(uint8_t*)0x7fff001fefbc = t588;
    *(uint8_t*)0x7fff001fefbb = t589;
    *(uint8_t*)0x7fff001fefba = t590;
    *(uint8_t*)0x7fff001fefb9 = t591;
    *(uint64_t*)0x7fff001fefb8 = v7078;

    // 0x180f6b2df: movzx ecx, cl
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x180f6b2fe: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t594;
    *(uint8_t*)0x7fff001fefce = t595;
    *(uint8_t*)0x7fff001fefcd = t596;
    *(uint8_t*)0x7fff001fefcc = t597;
    *(uint8_t*)0x7fff001fefcb = t598;
    *(uint8_t*)0x7fff001fefca = t599;
    *(uint8_t*)0x7fff001fefc9 = t600;
    *(uint64_t*)0x7fff001fefc8 = v7409;

    // 0x180f6b305: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t601;
    *(uint8_t*)0x7fff001fefc6 = t602;
    *(uint8_t*)0x7fff001fefc5 = t603;
    *(uint8_t*)0x7fff001fefc4 = t604;
    *(uint8_t*)0x7fff001fefc3 = t605;
    *(uint8_t*)0x7fff001fefc2 = t606;
    *(uint8_t*)0x7fff001fefc1 = t607;
    *(uint64_t*)0x7fff001fefc0 = v7401;

    // 0x180f6b36b: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7529;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t608;

    // 0x1803f9cd9: call 0x1800117e0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9cde;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t609;
    *(uint8_t*)0x7fff001feff6 = t610;
    *(uint8_t*)0x7fff001feff5 = t611;
    *(uint8_t*)0x7fff001feff4 = t612;
    *(uint8_t*)0x7fff001feff3 = t613;
    *(uint8_t*)0x7fff001feff2 = t614;
    *(uint8_t*)0x7fff001feff1 = t615;
    *(uint64_t*)0x7fff001feff0 = v7778;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t616;
    *(uint8_t*)0x7fff001fefee = t617;
    *(uint8_t*)0x7fff001fefed = t618;
    *(uint8_t*)0x7fff001fefec = t619;
    *(uint8_t*)0x7fff001fefeb = t620;
    *(uint8_t*)0x7fff001fefea = t621;
    *(uint8_t*)0x7fff001fefe9 = t622;
    *(uint64_t*)0x7fff001fefe8 = v7782;

    // 0x1800117e4: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7792;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t623;
    *(uint8_t*)0x7fff001fefde = t624;
    *(uint8_t*)0x7fff001fefdd = t625;
    *(uint8_t*)0x7fff001fefdc = t626;
    *(uint8_t*)0x7fff001fefdb = t627;
    *(uint8_t*)0x7fff001fefda = t628;
    *(uint8_t*)0x7fff001fefd9 = t629;
    *(uint64_t*)0x7fff001fefd8 = v7798;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t630;
    *(uint8_t*)0x7fff001fefd6 = t631;
    *(uint8_t*)0x7fff001fefd5 = t632;
    *(uint8_t*)0x7fff001fefd4 = t633;
    *(uint8_t*)0x7fff001fefd3 = t634;
    *(uint8_t*)0x7fff001fefd2 = t635;
    *(uint8_t*)0x7fff001fefd1 = t636;
    *(uint64_t*)0x7fff001fefd0 = v7756;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t637;
    *(uint8_t*)0x7fff001fefce = t638;
    *(uint8_t*)0x7fff001fefcd = t639;
    *(uint8_t*)0x7fff001fefcc = t640;
    *(uint8_t*)0x7fff001fefcb = t641;
    *(uint8_t*)0x7fff001fefca = t642;
    *(uint8_t*)0x7fff001fefc9 = t643;
    *(uint64_t*)0x7fff001fefc8 = v7790;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = t644;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v7915;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x1f = t645;
    *(uint8_t*)0x1e = t646;
    *(uint8_t*)0x1d = t647;
    *(uint8_t*)0x1c = t648;
    *(uint8_t*)0x1b = t649;
    *(uint8_t*)0x1a = t650;
    *(uint8_t*)0x19 = t651;
    *(uint64_t*)0x18 = v8035;

    // 0x180011888: imul r8d, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x18001188c: xor r9d, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x18001189e: call 0x180291f30
    *(uint64_t*)0x7fff001fef98 = 0x1800118a3;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x1803f9ce6: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9ceb;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t654;
    *(uint8_t*)0x7fff001fee4e = t655;
    *(uint8_t*)0x7fff001fee4d = t656;
    *(uint8_t*)0x7fff001fee4c = t657;
    *(uint8_t*)0x7fff001fee4b = t658;
    *(uint8_t*)0x7fff001fee4a = t659;
    *(uint8_t*)0x7fff001fee49 = t660;
    *(uint64_t*)0x7fff001fee48 = v8137;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t661;
    *(uint8_t*)0x7fff001fee36 = t662;
    *(uint8_t*)0x7fff001fee35 = t663;
    *(uint8_t*)0x7fff001fee34 = t664;
    *(uint8_t*)0x7fff001fee33 = t665;
    *(uint8_t*)0x7fff001fee32 = t666;
    *(uint8_t*)0x7fff001fee31 = t667;
    *(uint64_t*)0x7fff001fee30 = v8093;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8203;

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
    *(uint64_t*)0x7fff001fee78 = v8070;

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
    *(uint8_t*)0x7fff001fee2f = t668;
    *(uint8_t*)0x7fff001fee2e = t669;
    *(uint8_t*)0x7fff001fee2d = t670;
    *(uint8_t*)0x7fff001fee2c = t671;
    *(uint8_t*)0x7fff001fee2b = t672;
    *(uint8_t*)0x7fff001fee2a = t673;
    *(uint8_t*)0x7fff001fee29 = t674;
    *(uint64_t*)0x7fff001fee28 = v8217;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t675;
    *(uint8_t*)0x7fff001fee26 = t676;
    *(uint8_t*)0x7fff001fee25 = t677;
    *(uint8_t*)0x7fff001fee24 = t678;
    *(uint8_t*)0x7fff001fee23 = t679;
    *(uint8_t*)0x7fff001fee22 = t680;
    *(uint8_t*)0x7fff001fee21 = t681;
    *(uint64_t*)0x7fff001fee20 = v8134;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8328;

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
    *(uint8_t*)0x7fff001feebf = t682;
    *(uint8_t*)0x7fff001feebe = t683;
    *(uint8_t*)0x7fff001feebd = t684;
    *(uint8_t*)0x7fff001feebc = t685;
    *(uint8_t*)0x7fff001feebb = t686;
    *(uint8_t*)0x7fff001feeba = t687;
    *(uint8_t*)0x7fff001feeb9 = t688;
    *(uint64_t*)0x7fff001feeb8 = v8077;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t689;
    *(uint8_t*)0x7fff001feec6 = t690;
    *(uint8_t*)0x7fff001feec5 = t691;
    *(uint8_t*)0x7fff001feec4 = t692;
    *(uint8_t*)0x7fff001feec3 = t693;
    *(uint8_t*)0x7fff001feec2 = t694;
    *(uint8_t*)0x7fff001feec1 = t695;
    *(uint64_t*)0x7fff001feec0 = v8079;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t696;
    *(uint8_t*)0x7fff001feece = t697;
    *(uint8_t*)0x7fff001feecd = t698;
    *(uint8_t*)0x7fff001feecc = t699;
    *(uint8_t*)0x7fff001feecb = t700;
    *(uint8_t*)0x7fff001feeca = t701;
    *(uint8_t*)0x7fff001feec9 = t702;
    *(uint64_t*)0x7fff001feec8 = v8004;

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
    *(uint8_t*)0x7fff001feee7 = t703;
    *(uint8_t*)0x7fff001feee6 = t704;
    *(uint8_t*)0x7fff001feee5 = t705;
    *(uint8_t*)0x7fff001feee4 = t706;
    *(uint8_t*)0x7fff001feee3 = t707;
    *(uint8_t*)0x7fff001feee2 = t708;
    *(uint8_t*)0x7fff001feee1 = t709;
    *(uint64_t*)0x7fff001feee0 = v8149;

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
    *(uint8_t*)0x7fff001feeff = t710;
    *(uint8_t*)0x7fff001feefe = t711;
    *(uint8_t*)0x7fff001feefd = t712;
    *(uint8_t*)0x7fff001feefc = t713;
    *(uint8_t*)0x7fff001feefb = t714;
    *(uint8_t*)0x7fff001feefa = t715;
    *(uint8_t*)0x7fff001feef9 = t716;
    *(uint64_t*)0x7fff001feef8 = v8146;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t717;
    *(uint8_t*)0x7fff001fee36 = t718;
    *(uint8_t*)0x7fff001fee35 = t719;
    *(uint8_t*)0x7fff001fee34 = t720;
    *(uint8_t*)0x7fff001fee33 = t721;
    *(uint8_t*)0x7fff001fee32 = t722;
    *(uint8_t*)0x7fff001fee31 = t723;
    *(uint64_t*)0x7fff001fee30 = v8344;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8492;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v8109;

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
    *(uint8_t*)0x7fff001fef37 = t724;
    *(uint8_t*)0x7fff001fef36 = t725;
    *(uint8_t*)0x7fff001fef35 = t726;
    *(uint8_t*)0x7fff001fef34 = t727;
    *(uint8_t*)0x7fff001fef33 = t728;
    *(uint8_t*)0x7fff001fef32 = t729;
    *(uint8_t*)0x7fff001fef31 = t730;
    *(uint64_t*)0x7fff001fef30 = v8341;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8143;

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
    *(uint8_t*)0x7fff001fef67 = t731;
    *(uint8_t*)0x7fff001fef66 = t732;
    *(uint8_t*)0x7fff001fef65 = t733;
    *(uint8_t*)0x7fff001fef64 = t734;
    *(uint8_t*)0x7fff001fef63 = t735;
    *(uint8_t*)0x7fff001fef62 = t736;
    *(uint8_t*)0x7fff001fef61 = t737;
    *(uint64_t*)0x7fff001fef60 = v8140;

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
    *(uint8_t*)0x7fff001fef7f = t738;
    *(uint8_t*)0x7fff001fef7e = t739;
    *(uint8_t*)0x7fff001fef7d = t740;
    *(uint8_t*)0x7fff001fef7c = t741;
    *(uint8_t*)0x7fff001fef7b = t742;
    *(uint8_t*)0x7fff001fef7a = t743;
    *(uint8_t*)0x7fff001fef79 = t744;
    *(uint64_t*)0x7fff001fef78 = v7802;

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
    *(uint8_t*)0x7fff001fefb7 = t745;
    *(uint8_t*)0x7fff001fefb6 = t746;
    *(uint8_t*)0x7fff001fefb5 = t747;
    *(uint8_t*)0x7fff001fefb4 = t748;
    *(uint8_t*)0x7fff001fefb3 = t749;
    *(uint8_t*)0x7fff001fefb2 = t750;
    *(uint8_t*)0x7fff001fefb1 = t751;
    *(uint64_t*)0x7fff001fefb0 = v8505;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t752;
    *(uint8_t*)0x7fff001fefbe = t753;
    *(uint8_t*)0x7fff001fefbd = t754;
    *(uint8_t*)0x7fff001fefbc = t755;
    *(uint8_t*)0x7fff001fefbb = t756;
    *(uint8_t*)0x7fff001fefba = t757;
    *(uint8_t*)0x7fff001fefb9 = t758;
    *(uint64_t*)0x7fff001fefb8 = v7812;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = v7418;
    *(uint8_t*)0x7fff001fefce = v7419;
    *(uint8_t*)0x7fff001fefcd = v7420;
    *(uint8_t*)0x7fff001fefcc = v7421;
    *(uint8_t*)0x7fff001fefcb = v7422;
    *(uint8_t*)0x7fff001fefca = v7423;
    *(uint8_t*)0x7fff001fefc9 = v7424;
    *(uint8_t*)0x7fff001fefc7 = v7429;
    *(uint8_t*)0x7fff001fefc6 = v7430;
    *(uint8_t*)0x7fff001fefc5 = v7431;
    *(uint8_t*)0x7fff001fefc4 = v7432;
    *(uint8_t*)0x7fff001fefc3 = v7433;
    *(uint8_t*)0x7fff001fefc2 = v7434;
    *(uint8_t*)0x7fff001fefc1 = v7435;
    *(uint128_t*)0x7fff001fefc0 = v7814;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8095;

    // 0x1803f9cf5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8771;

    // 0x1802056c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8804;

    // 0x1802056d7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xba;
    *(uint8_t*)0x7fff001fefde = 0xf7;
    *(uint8_t*)0x7fff001fefdd = 0xf0;
    *(uint8_t*)0x7fff001fefdc = 0xf6;
    *(uint8_t*)0x7fff001fefdb = 0x9c;
    *(uint8_t*)0x7fff001fefda = 0x49;
    *(uint8_t*)0x7fff001fefd9 = 0xd1;
    *(uint64_t*)0x7fff001fefd8 = v8825;

    // 0x18120019c: push rbp
    *(uint8_t*)0x7fff001fee37 = t752;
    *(uint8_t*)0x7fff001fee36 = t753;
    *(uint8_t*)0x7fff001fee35 = t754;
    *(uint8_t*)0x7fff001fee34 = t755;
    *(uint8_t*)0x7fff001fee33 = t756;
    *(uint8_t*)0x7fff001fee32 = t757;
    *(uint8_t*)0x7fff001fee31 = t758;
    *(uint64_t*)0x7fff001fee30 = v7812;

    // 0x1812001ac: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8886;

    // 0x1812001b8: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v8899;

    // 0x1812001c7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xba;
    *(uint8_t*)0x7fff001fed36 = 0xf7;
    *(uint8_t*)0x7fff001fed35 = 0xf0;
    *(uint8_t*)0x7fff001fed34 = 0xf6;
    *(uint8_t*)0x7fff001fed33 = 0x9c;
    *(uint8_t*)0x7fff001fed32 = 0x49;
    *(uint8_t*)0x7fff001fed31 = 0xd1;
    *(uint64_t*)0x7fff001fed30 = v8912;

    // 0x181200257: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v8946;

    // 0x1812002cf: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v9196;

    // 0x181200322: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8936;

    // 0x18120034a: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200361: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812003a5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9539;

    // 0x1812003c3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x33948bc5bd88f6f2;

    // 0x1812003de: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9583;

    // 0x1812003f8: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0xd5;
    *(uint8_t*)0x7fff001fed7e = 0xb7;
    *(uint8_t*)0x7fff001fed7d = 0xdf;
    *(uint8_t*)0x7fff001fed7c = 0x32;
    *(uint64_t*)0x7fff001fed78 = v9638;

    // 0x1812003ff: movzx ecx, byte ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t759;

    // 0x18120047d: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = t760;
    *(uint8_t*)0x7fff001fec0e = t761;
    *(uint8_t*)0x7fff001fec0d = t762;
    *(uint8_t*)0x7fff001fec0c = t763;
    *(uint8_t*)0x7fff001fec0b = t764;
    *(uint8_t*)0x7fff001fec0a = t765;
    *(uint8_t*)0x7fff001fec09 = t766;
    *(uint64_t*)0x7fff001fec08 = v9664;

    // 0x1812004a6: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t767;
    *(uint8_t*)0x7fff001fed46 = t768;
    *(uint8_t*)0x7fff001fed45 = t769;
    *(uint8_t*)0x7fff001fed44 = t770;
    *(uint8_t*)0x7fff001fed43 = t771;
    *(uint8_t*)0x7fff001fed42 = t772;
    *(uint8_t*)0x7fff001fed41 = t773;
    *(uint64_t*)0x7fff001fed40 = v9749;

    // 0x1812004fe: cmp rdi, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x181200509: and ecx, eax
    *(bytes<0>*)<sym> = t775;

    // 0x18120050e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t776;
    *(uint8_t*)0x7fff001fecee = t777;
    *(uint8_t*)0x7fff001feced = t778;
    *(uint8_t*)0x7fff001fecec = t779;
    *(uint8_t*)0x7fff001feceb = t780;
    *(uint8_t*)0x7fff001fecea = t781;
    *(uint8_t*)0x7fff001fece9 = t782;
    *(uint64_t*)0x7fff001fece8 = v9958;

    // 0x181200595: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t783;
    *(uint8_t*)0x7fff001fec8e = t784;
    *(uint8_t*)0x7fff001fec8d = t785;
    *(uint8_t*)0x7fff001fec8c = t786;
    *(uint8_t*)0x7fff001fec8b = t787;
    *(uint8_t*)0x7fff001fec8a = t788;
    *(uint8_t*)0x7fff001fec89 = t789;
    *(uint64_t*)0x7fff001fec88 = v10026;

    // 0x1812005c1: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t790;
    *(uint8_t*)0x7fff001fecfe = t791;
    *(uint8_t*)0x7fff001fecfd = t792;
    *(uint8_t*)0x7fff001fecfc = t793;
    *(uint8_t*)0x7fff001fecfb = t794;
    *(uint8_t*)0x7fff001fecfa = t795;
    *(uint8_t*)0x7fff001fecf9 = t796;
    *(uint64_t*)0x7fff001fecf8 = v10071;

    // 0x1812005d5: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v9577;

    // 0x181200622: cmp r8, rcx
    *(bytes<0>*)<sym> = t797;

    // 0x18120062e: movzx ecx, dl
    *(bytes<0>*)<sym> = t798;
    *(bytes<0>*)<sym> = t799;

    // 0x181200631: and esi, ecx
    *(bytes<0>*)<sym> = t800;

    // 0x181200633: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t801;
    *(uint8_t*)0x7fff001fed3e = t802;
    *(uint8_t*)0x7fff001fed3d = t803;
    *(uint8_t*)0x7fff001fed3c = t804;
    *(uint8_t*)0x7fff001fed3b = t805;
    *(uint8_t*)0x7fff001fed3a = t806;
    *(uint8_t*)0x7fff001fed39 = t807;
    *(uint64_t*)0x7fff001fed38 = v10304;

    // 0x18120063d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10322;

    // 0x18120064a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t808;
    *(uint8_t*)0x7fff001fecf6 = t809;
    *(uint8_t*)0x7fff001fecf5 = t810;
    *(uint8_t*)0x7fff001fecf4 = t811;
    *(uint8_t*)0x7fff001fecf3 = t812;
    *(uint8_t*)0x7fff001fecf2 = t813;
    *(uint8_t*)0x7fff001fecf1 = t814;
    *(uint64_t*)0x7fff001fecf0 = v10337;

    // 0x181200674: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v10371;

    // 0x18120067e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v10384;

    // 0x18120068c: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v10399;

    // 0x1812006a1: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10416;

    // 0x1812006b6: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10433;

    // 0x1812006c5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t815;
    *(uint8_t*)0x7fff001fed06 = t816;
    *(uint8_t*)0x7fff001fed05 = t817;
    *(uint8_t*)0x7fff001fed04 = t818;
    *(uint8_t*)0x7fff001fed03 = t819;
    *(uint8_t*)0x7fff001fed02 = t820;
    *(uint8_t*)0x7fff001fed01 = t821;
    *(uint64_t*)0x7fff001fed00 = v10456;

    // 0x1812006d5: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t822;
    *(uint8_t*)0x7fff001feb4e = t823;
    *(uint8_t*)0x7fff001feb4d = t824;
    *(uint8_t*)0x7fff001feb4c = t825;
    *(uint8_t*)0x7fff001feb4b = t826;
    *(uint8_t*)0x7fff001feb4a = t827;
    *(uint8_t*)0x7fff001feb49 = t828;
    *(uint64_t*)0x7fff001feb48 = v10475;

    // 0x1812006e0: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0xf2;
    *(uint8_t*)0x7fff001fec06 = 0xb4;
    *(uint8_t*)0x7fff001fec05 = 0x5f;
    *(uint8_t*)0x7fff001fec04 = 0x92;
    *(uint8_t*)0x7fff001fec03 = 0xea;
    *(uint8_t*)0x7fff001fec02 = 0x9d;
    *(uint8_t*)0x7fff001fec01 = 0x1c;
    *(uint64_t*)0x7fff001fec00 = v10490;

    // 0x1812006ec: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t829;
    *(uint8_t*)0x7fff001fed0e = t830;
    *(uint8_t*)0x7fff001fed0d = t831;
    *(uint8_t*)0x7fff001fed0c = t832;
    *(uint8_t*)0x7fff001fed0b = t833;
    *(uint8_t*)0x7fff001fed0a = t834;
    *(uint8_t*)0x7fff001fed09 = t835;
    *(uint64_t*)0x7fff001fed08 = v10503;

    // 0x1812006fb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t836;
    *(uint8_t*)0x7fff001feda6 = t837;
    *(uint8_t*)0x7fff001feda5 = t838;
    *(uint8_t*)0x7fff001feda4 = t839;
    *(uint8_t*)0x7fff001feda3 = t840;
    *(uint8_t*)0x7fff001feda2 = t841;
    *(uint8_t*)0x7fff001feda1 = t842;
    *(uint64_t*)0x7fff001feda0 = v10516;

    // 0x18120070a: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t843;
    *(uint8_t*)0x7fff001fed1e = t844;
    *(uint8_t*)0x7fff001fed1d = t845;
    *(uint8_t*)0x7fff001fed1c = t846;
    *(uint8_t*)0x7fff001fed1b = t847;
    *(uint8_t*)0x7fff001fed1a = t848;
    *(uint8_t*)0x7fff001fed19 = t849;
    *(uint64_t*)0x7fff001fed18 = v10529;

    // 0x181200719: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xf0;
    *(uint64_t*)0x7fff001fec18 = v10542;

    // 0x181200728: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint8_t*)0x7fff001fec2b = 0x80;
    *(uint8_t*)0x7fff001fec2a = 0x29;
    *(uint8_t*)0x7fff001fec29 = 0x1f;
    *(uint64_t*)0x7fff001fec28 = v10555;

    // 0x181200737: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = t850;
    *(uint8_t*)0x7fff001feb46 = t851;
    *(uint8_t*)0x7fff001feb45 = t852;
    *(uint8_t*)0x7fff001feb44 = t853;
    *(uint8_t*)0x7fff001feb43 = t854;
    *(uint8_t*)0x7fff001feb42 = t855;
    *(uint8_t*)0x7fff001feb41 = t856;
    *(uint64_t*)0x7fff001feb40 = v10568;

    // 0x181200746: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t857;
    *(uint8_t*)0x7fff001fed16 = t858;
    *(uint8_t*)0x7fff001fed15 = t859;
    *(uint8_t*)0x7fff001fed14 = t860;
    *(uint8_t*)0x7fff001fed13 = t861;
    *(uint8_t*)0x7fff001fed12 = t862;
    *(uint8_t*)0x7fff001fed11 = t863;
    *(uint64_t*)0x7fff001fed10 = v10581;

    // 0x181200755: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x1;
    *(uint8_t*)0x7fff001feb2b = 0x80;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v10594;

    // 0x181200780: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10635;

    // 0x181200787: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe8;

    // 0x18120078f: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1812007b0: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v10742;

    // 0x1812007c8: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10778;

    // 0x1812007f6: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812007fe: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200828: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10722;

    // 0x181200836: mov dword ptr [rbp - 0xe8], r9d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x181200845: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v10843;

    // 0x181200851: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x7f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xee;
    *(uint64_t*)0x7fff001fec10 = v8767;

    // 0x181200874: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200882: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200899: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812008ab: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812008e8: cmp word ptr [rbp - 0x10], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200902: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200914: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120097f: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812009a2: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812009b0: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812009ef: mov dword ptr [rbp - 0x38], r13d
    *(uint32_t*)0x7fff001fedf8 = 0x2e9;

    // 0x181200a05: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v11593;

    // 0x181200a0c: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200a1a: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200a27: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v11739;

    // 0x181200a6a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v11856;

    // 0x181200a78: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x208;

    // 0x181200a99: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x1bb;

    // 0x181200ac3: cmp word ptr [rbp - 4], r10w
    *(bytes<0>*)<sym> = 0x245;

    // 0x181200ad5: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12013;

    // 0x181200ade: cmp di, ax
    *(bytes<0>*)<sym> = 0xa0;

    // 0x181200b0f: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0xbb;

    // 0x181200b2f: cmp ax, r10w
    *(bytes<0>*)<sym> = 0xbb;

    // 0x181200b98: cmp dword ptr [rbp - 0x3c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200bbe: cmp word ptr [rbp - 0x38], cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x181200be1: cmp r14w, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x181200c18: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x181200c21: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0xfdc0;

    // 0x181200c50: cmp di, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x1e;

    // 0x181200c64: cmp di, cx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x181200c79: cmp ax, word ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200c86: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200ca0: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200ca7: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200cfe: cmp dx, cx
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x181200d24: cmp cx, si
    *(bytes<0>*)<sym> = 0xfcdc;

    // 0x181200d3f: cmp cx, di
    *(bytes<0>*)<sym> = 0x6a;

    // 0x181200d78: cmp rcx, rdx
    *(bytes<0>*)<sym> = v13090;

    // 0x181200d7b: adc eax, 0
    *(bytes<0>*)<sym> = t864;

    // 0x181200dcb: cmp dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200dd6: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1f;

    // 0x181200e0b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13253;

    // 0x181200e26: mov dword ptr [rbp - 0x200], edi
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x20;
    *(uint32_t*)0x7fff001fec30 = 0x20;

    // 0x181200e3a: mov dword ptr [rbp - 0x1fc], r8d
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x40;
    *(uint32_t*)0x7fff001fec34 = 0x40;

    // 0x181200e4a: cmp sil, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x181200e53: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200ea0: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200eac: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200ec8: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200ed4: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200eef: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200ef5: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181200f7d: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x2a5;

    // 0x181200fb5: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13830;

    // 0x181200fc7: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x28e;

    // 0x181200fd1: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0xb0;

    // 0x181200ff9: cmp cx, 1
    *(bytes<0>*)<sym> = 0x2bd;

    // 0x1812010b0: mov qword ptr [rbp - 0x2e0], r8
    *(uint8_t*)0x7fff001feb57 = t865;
    *(uint8_t*)0x7fff001feb56 = t866;
    *(uint8_t*)0x7fff001feb55 = t867;
    *(uint8_t*)0x7fff001feb54 = t868;
    *(uint8_t*)0x7fff001feb53 = t869;
    *(uint8_t*)0x7fff001feb52 = t870;
    *(uint8_t*)0x7fff001feb51 = t871;
    *(uint64_t*)0x7fff001feb50 = v14264;

    // 0x18120118f: mov dword ptr [rcx + r14], edi
    *(uint8_t*)0x7fff001feb1b = 0xa8;
    *(uint8_t*)0x7fff001feb1a = 0xe2;
    *(uint8_t*)0x7fff001feb19 = 0xc2;
    *(uint8_t*)0x7fff001feb18 = 0xa6;
    *(uint32_t*)0x7fff001feb18 = 0xa8e2c2a6;

    // 0x1812011aa: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x48c79a37dc735500;

    // 0x1812011c8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14552;

    // 0x1812011fe: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x70;
    *(uint8_t*)0x7fff001feb5e = 0xbd;
    *(uint8_t*)0x7fff001feb5d = 0x62;
    *(uint8_t*)0x7fff001feb5c = 0x53;
    *(uint8_t*)0x7fff001feb5b = 0x8a;
    *(uint8_t*)0x7fff001feb5a = 0xee;
    *(uint8_t*)0x7fff001feb59 = 0xe6;
    *(uint64_t*)0x7fff001feb58 = v14623;

    // 0x18120130b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd170fd5e61be2e50;

    // 0x18120133d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14995;

    // 0x181201388: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15091;

    // 0x1812013e4: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = t872;
    *(uint8_t*)0x7fff001feb66 = t873;
    *(uint8_t*)0x7fff001feb65 = t874;
    *(uint8_t*)0x7fff001feb64 = t875;
    *(uint8_t*)0x7fff001feb63 = t876;
    *(uint8_t*)0x7fff001feb62 = t877;
    *(uint8_t*)0x7fff001feb61 = t878;
    *(uint64_t*)0x7fff001feb60 = v15200;

    // 0x181201434: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t879;
    *(uint8_t*)0x7fff001fecfe = t880;
    *(uint8_t*)0x7fff001fecfd = t881;
    *(uint8_t*)0x7fff001fecfc = t882;
    *(uint8_t*)0x7fff001fecfb = t883;
    *(uint8_t*)0x7fff001fecfa = t884;
    *(uint8_t*)0x7fff001fecf9 = t885;
    *(uint64_t*)0x7fff001fecf8 = v15304;

    // 0x1812014f8: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v15499;

    // 0x181201501: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15516;

    // 0x181201533: cmp word ptr [rbp - 0x78], di
    *(bytes<0>*)<sym> = 0x1dd;

    // 0x18120155c: cmp word ptr [rbp - 0xb8], bx
    *(bytes<0>*)<sym> = 0xfff2;

    // 0x181201569: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0xe;

    // 0x1812015a5: cmp word ptr [rbp - 0xc0], r8w
    *(bytes<0>*)<sym> = 0x11b;

    // 0x1812015b6: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x2e5;

    // 0x181201674: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = t886;
    *(uint8_t*)0x7fff001feb6e = t887;
    *(uint8_t*)0x7fff001feb6d = t888;
    *(uint8_t*)0x7fff001feb6c = t889;
    *(uint8_t*)0x7fff001feb6b = t890;
    *(uint8_t*)0x7fff001feb6a = t891;
    *(uint8_t*)0x7fff001feb69 = t892;
    *(uint64_t*)0x7fff001feb68 = v16038;

    // 0x181201692: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16059;

    // 0x1812016d1: and r10d, edx
    *(bytes<0>*)<sym> = t893;

    // 0x1812016ec: cmp rsi, r8
    *(bytes<0>*)<sym> = t894;

    // 0x1812016ef: adc eax, edi
    *(bytes<0>*)<sym> = t895;

    // 0x1812016f4: cmp rsi, rcx
    *(bytes<0>*)<sym> = t896;

    // 0x1812016f7: sbb eax, r10d
    *(bytes<0>*)<sym> = t897;

    // 0x181201740: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t898;
    *(uint8_t*)0x7fff001fece6 = t899;
    *(uint8_t*)0x7fff001fece5 = t900;
    *(uint8_t*)0x7fff001fece4 = t901;
    *(uint8_t*)0x7fff001fece3 = t902;
    *(uint8_t*)0x7fff001fece2 = t903;
    *(uint8_t*)0x7fff001fece1 = t904;
    *(uint64_t*)0x7fff001fece0 = v16324;

    // 0x1812017b9: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x6d51e24ee9;

    // 0x1812017eb: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x53;
    *(uint8_t*)0x7fff001feb76 = 0xdc;
    *(uint8_t*)0x7fff001feb75 = 0x8e;
    *(uint8_t*)0x7fff001feb74 = 0x4f;
    *(uint8_t*)0x7fff001feb73 = 0x1a;
    *(uint8_t*)0x7fff001feb72 = 0xe8;
    *(uint8_t*)0x7fff001feb71 = 0x1;
    *(uint64_t*)0x7fff001feb70 = v16481;

    // 0x18120188d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t905;
    *(uint8_t*)0x7fff001fec9e = t906;
    *(uint8_t*)0x7fff001fec9d = t907;
    *(uint8_t*)0x7fff001fec9c = t908;
    *(uint8_t*)0x7fff001fec9b = t909;
    *(uint8_t*)0x7fff001fec9a = t910;
    *(uint8_t*)0x7fff001fec99 = t911;
    *(uint64_t*)0x7fff001fec98 = v16711;

    // 0x181201931: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = t912;
    *(uint8_t*)0x7fff001feb96 = t913;
    *(uint8_t*)0x7fff001feb95 = t914;
    *(uint8_t*)0x7fff001feb94 = t915;
    *(uint8_t*)0x7fff001feb93 = t916;
    *(uint8_t*)0x7fff001feb92 = t917;
    *(uint8_t*)0x7fff001feb91 = t918;
    *(uint64_t*)0x7fff001feb90 = v16887;

    // 0x181201970: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0xbd;
    *(uint8_t*)0x7fff001feb7e = 0xaa;
    *(uint8_t*)0x7fff001feb7d = 0x6c;
    *(uint8_t*)0x7fff001feb7c = 0x4b;
    *(uint8_t*)0x7fff001feb7b = 0xf1;
    *(uint8_t*)0x7fff001feb7a = 0x94;
    *(uint8_t*)0x7fff001feb79 = 0xfc;
    *(uint64_t*)0x7fff001feb78 = v16938;

    // 0x18120199c: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = t919;
    *(uint8_t*)0x7fff001feb8e = t920;
    *(uint8_t*)0x7fff001feb8d = t921;
    *(uint8_t*)0x7fff001feb8c = t922;
    *(uint8_t*)0x7fff001feb8b = t923;
    *(uint8_t*)0x7fff001feb8a = t924;
    *(uint8_t*)0x7fff001feb89 = t925;
    *(uint64_t*)0x7fff001feb88 = v16985;

    // 0x1812019f2: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = t926;
    *(uint8_t*)0x7fff001feb86 = t927;
    *(uint8_t*)0x7fff001feb85 = t928;
    *(uint8_t*)0x7fff001feb84 = t929;
    *(uint8_t*)0x7fff001feb83 = t930;
    *(uint8_t*)0x7fff001feb82 = t931;
    *(uint8_t*)0x7fff001feb81 = t932;
    *(uint64_t*)0x7fff001feb80 = v17077;

    // 0x181201a0f: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201a17: cmp bl, cl
    *(bytes<0>*)<sym> = 0x1d;

    // 0x181201a23: mov qword ptr [rbp - 0x298], r8
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v17183;

    // 0x181201a47: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x2;
    *(uint8_t*)0x7fff001febae = 0x8c;
    *(uint8_t*)0x7fff001febad = 0xe0;
    *(uint8_t*)0x7fff001febac = 0xad;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0xfb;
    *(uint8_t*)0x7fff001feba9 = 0x1f;
    *(uint64_t*)0x7fff001feba8 = v17212;

    // 0x181201aa6: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0xbc;
    *(uint8_t*)0x7fff001feba2 = 0x9d;
    *(uint8_t*)0x7fff001feba1 = 0xf2;
    *(uint64_t*)0x7fff001feba0 = v17321;

    // 0x181201ab6: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1b;
    *(uint8_t*)0x7fff001febb1 = 0x1f;
    *(uint64_t*)0x7fff001febb0 = v17341;

    // 0x181201ac4: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v17359;

    // 0x181201ae6: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v17410;

    // 0x181201af8: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201aff: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x6;

    // 0x181201b0c: cmp sil, al
    *(bytes<0>*)<sym> = 0xe6;

    // 0x181201b18: cmp sil, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x181201b32: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17573;

    // 0x181201b72: cmp word ptr [rbp - 8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201b7d: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201b97: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v17599;

    // 0x181201bbf: cmp word ptr [rbp - 0x50], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201bcd: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201be3: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201bf8: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201c46: cmp word ptr [rbp - 0x10], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201c58: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201c68: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201c7b: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201d0f: cmp word ptr [rbp - 0x20], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201d13: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0xd5;

    // 0x181201d29: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x3ee;

    // 0x181201d4a: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201d54: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201d70: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v18512;

    // 0x181201d9b: mov dword ptr [rbp - 0x1f8], r15d
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x1;
    *(uint8_t*)0x7fff001fec38 = 0xba;
    *(uint32_t*)0x7fff001fec38 = 0x1ba;

    // 0x181201da2: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201db0: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201dc6: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v18651;

    // 0x181201e17: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = 0xe8;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0xe8000000;

    // 0x181201e22: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1b;

    // 0x181201e3f: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x181201e55: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x19;
    *(uint32_t*)0x7fff001fede4 = 0x19;

    // 0x181201e7d: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x5b;
    *(uint8_t*)0x7fff001febba = 0xb9;
    *(uint8_t*)0x7fff001febb9 = 0x53;
    *(uint64_t*)0x7fff001febb8 = v18948;

    // 0x181201e90: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18703;

    // 0x181201eaf: mov dword ptr [rbp - 0x90], r12d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181201ec3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v19069;

    // 0x181201ed4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19096;

    // 0x181201ede: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v19117;

    // 0x181201ee7: cmp di, si
    *(bytes<0>*)<sym> = 0x12;

    // 0x181201ef1: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x181201f13: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19201;

    // 0x181201f17: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181201f3e: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x181201f49: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v19275;

    // 0x181201f52: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19292;

    // 0x181201f65: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v19335;

    // 0x181201f8a: cmp r15w, word ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x278;

    // 0x181201f92: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x181201f9d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19423;

    // 0x181201fac: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v19444;

    // 0x181201fb9: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x14;
    *(uint32_t*)0x7fff001fedf4 = 0x14;

    // 0x181201fd3: cmp word ptr [rbp - 8], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181201fdf: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v19522;

    // 0x181201fed: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v19539;

    // 0x181201ffc: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x12;

    // 0x181202009: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v19591;

    // 0x181202019: cmp r14w, di
    *(bytes<0>*)<sym> = 0xfcc5;

    // 0x181202020: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x18120202a: cmp si, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202036: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19670;

    // 0x181202046: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fecc0 = 0x254;

    // 0x18120204e: cmp word ptr [rbp - 0xe8], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202058: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x181202062: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v19743;

    // 0x1812020b6: mov dword ptr [rbp - 0x1e4], edi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1812020c1: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v19887;

    // 0x1812020cb: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x5;
    *(uint8_t*)0x7fff001fec54 = 0xbb;
    *(uint32_t*)0x7fff001fec54 = 0x5bb;

    // 0x1812020d5: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v19922;

    // 0x1812020f1: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19963;

    // 0x1812020fb: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x181202110: mov dword ptr [rbp - 0x168], r11d
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x181202126: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v20014;

    // 0x181202138: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20042;

    // 0x18120214a: mov dword ptr [rbp - 0x1f0], r11d
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x14;
    *(uint32_t*)0x7fff001fec40 = 0x14;

    // 0x181202155: mov dword ptr [rbp - 0x1f4], ecx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x2;
    *(uint8_t*)0x7fff001fec3c = 0x1c;
    *(uint32_t*)0x7fff001fec3c = 0x21c;

    // 0x181202160: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x43;
    *(uint64_t*)0x7fff001fed70 = v20096;

    // 0x181202187: mov qword ptr [rbp - 0x238], r9
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v20152;

    // 0x181202191: mov dword ptr [rbp - 0x1c8], ebx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x181202199: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x16;
    *(uint8_t*)0x7fff001febc9 = 0xee;
    *(uint64_t*)0x7fff001febc8 = v20185;

    // 0x1812021a4: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x2;
    *(uint64_t*)0x7fff001fed10 = v20206;

    // 0x1812021b4: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v20231;

    // 0x1812021c2: mov dword ptr [rbp - 0x1e8], ecx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1812021d8: cmp word ptr [rbp - 0x18], si
    *(bytes<0>*)<sym> = 0x245;

    // 0x1812021df: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x1;
    *(uint32_t*)0x7fff001fec58 = 0x1;

    // 0x1812021f4: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x1bb;

    // 0x1812021ff: mov dword ptr [rbp - 0x1d4], edi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x181202211: mov dword ptr [rbp - 0x1b8], r9d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x1;
    *(uint32_t*)0x7fff001fec78 = 0x1;

    // 0x18120221a: cmp word ptr [rbp - 0x58], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202222: mov dword ptr [rbp - 0x1ac], ecx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x18120223a: mov dword ptr [rbp - 0x1bc], edx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x181202252: mov dword ptr [rbp - 0x190], edx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x18120225f: mov dword ptr [rbp - 0x188], r12d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x18120226d: mov dword ptr [rbp - 0x1c4], r12d
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x181202284: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120228c: mov qword ptr [rbp - 0x240], r15
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v20526;

    // 0x18120229c: mov dword ptr [rbp - 0x1e0], edx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1812022b6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v20579;

    // 0x1812022c1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20599;

    // 0x1812022cb: cmp word ptr [rbp - 0x78], si
    *(bytes<0>*)<sym> = 0xab;

    // 0x1812022d4: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x1;
    *(uint32_t*)0x7fff001fec60 = 0x1;

    // 0x1812022ea: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0xab;

    // 0x1812022f4: mov dword ptr [rbp - 0x1cc], r15d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x181202306: cmp word ptr [rbp - 4], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120230e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x181202324: cmp r13w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120232b: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x181202341: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x5;
    *(uint64_t*)0x7fff001fedf8 = v20823;

    // 0x18120234b: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x1;
    *(uint32_t*)0x7fff001fedd0 = 0x1bb;

    // 0x181202358: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x1b;

    // 0x18120236c: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120237d: mov dword ptr [rbp - 0x180], ecx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18120238d: mov dword ptr [rbp - 0xa4], edi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0xd;
    *(uint32_t*)0x7fff001fed8c = 0xd;

    // 0x181202396: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1812023a7: cmp r8w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812023c3: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x254;

    // 0x1812023cd: mov dword ptr [rbp - 0x1c0], r11d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1812023df: cmp r12w, bx
    *(bytes<0>*)<sym> = 0xfdac;

    // 0x1812023e9: mov dword ptr [rbp - 0x1b0], edx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1812023f2: mov qword ptr [rbp - 0x248], r10
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v20912;

    // 0x181202402: mov qword ptr [rbp - 0x250], r13
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v20886;

    // 0x18120240f: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v20989;

    // 0x18120241e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v21139;

    // 0x18120242b: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x1;
    *(uint8_t*)0x7fff001fec7c = 0x3b;
    *(uint32_t*)0x7fff001fec7c = 0x13b;

    // 0x181202433: cmp word ptr [rbp - 0x120], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120243d: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x181202445: test dword ptr [rbp - 0x1c8], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202452: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x181202470: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18120249b: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v21302;

    // 0x1812024ab: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21336;

    // 0x1812024d0: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v21381;

    // 0x1812024da: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21400;

    // 0x1812024ed: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21437;

    // 0x181202516: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x46;
    *(uint64_t*)0x7fff001fee18 = v21501;

    // 0x18120252f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x63;
    *(uint8_t*)0x7fff001feda2 = 0xb9;
    *(uint8_t*)0x7fff001feda1 = 0x53;
    *(uint64_t*)0x7fff001feda0 = v21540;

    // 0x18120256d: mov dword ptr [rbp - 0x70], r12d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181202571: and dword ptr [rbp - 0x80], r9d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x181202580: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint32_t*)0x7fff001feda8 = 0x23b;

    // 0x18120259a: cmp si, ax
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x1812025bb: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x2;

    // 0x1812025ca: cmp word ptr [rbp - 0x60], di
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1812025f2: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x181202628: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x1bb;

    // 0x18120263a: cmp r12w, si
    *(bytes<0>*)<sym> = 0x245;

    // 0x181202652: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x300;

    // 0x18120265f: cmp word ptr [rbp - 0x88], si
    *(bytes<0>*)<sym> = 0x100;

    // 0x1812026ad: cmp r13w, word ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812026d6: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x380;

    // 0x1812026f8: cmp word ptr [rbp - 0x190], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202712: cmp r14w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202754: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202760: cmp word ptr [rbp - 0x250], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202775: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202792: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812027b4: cmp si, r10w
    *(bytes<0>*)<sym> = 0xfc80;

    // 0x1812027c0: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0xfc80;

    // 0x1812027ef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22513;

    // 0x18120285f: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfcc5;

    // 0x181202869: cmp di, cx
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x1812028b5: mov dword ptr [rbp - 0x28], r12d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1812028bf: cmp bx, cx
    *(bytes<0>*)<sym> = 0xfdac;

    // 0x1812028cc: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x254;

    // 0x1812028e2: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812028eb: mov dword ptr [rbp - 0x20], r15d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1812028f8: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120295a: cmp word ptr [rbp - 0x28], cx
    *(bytes<0>*)<sym> = 0xfdc5;

    // 0x18120296c: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x23b;

    // 0x18120297d: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202990: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202a32: cmp di, r9w
    *(bytes<0>*)<sym> = 0x7a;

    // 0x181202a62: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xfef0;

    // 0x181202a6c: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x110;

    // 0x181202aa0: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0xb4;

    // 0x181202ab2: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t933;
    *(uint8_t*)0x7fff001fee46 = t934;
    *(uint8_t*)0x7fff001fee45 = t935;
    *(uint8_t*)0x7fff001fee44 = t936;
    *(uint8_t*)0x7fff001fee43 = t937;
    *(uint8_t*)0x7fff001fee42 = t938;
    *(uint8_t*)0x7fff001fee41 = t939;
    *(uint64_t*)0x7fff001fee40 = v23587;

    // 0x181202abc: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t940;
    *(uint8_t*)0x7fff001fee7e = t941;
    *(uint8_t*)0x7fff001fee7d = t942;
    *(uint8_t*)0x7fff001fee7c = t943;
    *(uint8_t*)0x7fff001fee7b = t944;
    *(uint8_t*)0x7fff001fee7a = t945;
    *(uint8_t*)0x7fff001fee79 = t946;
    *(uint64_t*)0x7fff001fee78 = v23600;

    // 0x181202ac7: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t947;
    *(uint8_t*)0x7fff001feebe = t948;
    *(uint8_t*)0x7fff001feebd = t949;
    *(uint8_t*)0x7fff001feebc = t950;
    *(uint8_t*)0x7fff001feebb = t951;
    *(uint8_t*)0x7fff001feeba = t952;
    *(uint8_t*)0x7fff001feeb9 = t953;
    *(uint64_t*)0x7fff001feeb8 = v23613;

    // 0x181202ad2: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t954;
    *(uint8_t*)0x7fff001feec6 = t955;
    *(uint8_t*)0x7fff001feec5 = t956;
    *(uint8_t*)0x7fff001feec4 = t957;
    *(uint8_t*)0x7fff001feec3 = t958;
    *(uint8_t*)0x7fff001feec2 = t959;
    *(uint8_t*)0x7fff001feec1 = t960;
    *(uint64_t*)0x7fff001feec0 = v23626;

    // 0x181202ae0: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t961;
    *(uint8_t*)0x7fff001feece = t962;
    *(uint8_t*)0x7fff001feecd = t963;
    *(uint8_t*)0x7fff001feecc = t964;
    *(uint8_t*)0x7fff001feecb = t965;
    *(uint8_t*)0x7fff001feeca = t966;
    *(uint8_t*)0x7fff001feec9 = t967;
    *(uint64_t*)0x7fff001feec8 = v23639;

    // 0x181202aee: mov qword ptr [r9 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t968;
    *(uint8_t*)0x7fff001feefe = t969;
    *(uint8_t*)0x7fff001feefd = t970;
    *(uint8_t*)0x7fff001feefc = t971;
    *(uint8_t*)0x7fff001feefb = t972;
    *(uint8_t*)0x7fff001feefa = t973;
    *(uint8_t*)0x7fff001feef9 = t974;
    *(uint64_t*)0x7fff001feef8 = v23652;

    // 0x181202afe: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x34c;

    // 0x181202b52: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202b5d: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181202c08: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t975;
    *(uint8_t*)0x7fff001fee0e = t976;
    *(uint8_t*)0x7fff001fee0d = t977;
    *(uint8_t*)0x7fff001fee0c = t978;
    *(uint8_t*)0x7fff001fee0b = t979;
    *(uint8_t*)0x7fff001fee0a = t980;
    *(uint8_t*)0x7fff001fee09 = t981;
    *(uint64_t*)0x7fff001fee08 = v24037;
```
