# Devirtualized pseudocode — chain bdll_1803d2350

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2350` |
| seed | `0x1b3c1a41666e9afa` |
| insns_emulated | `2629` |
| expected_insns | `5800` |
| halt_reason | `cpu_fault=3 (disasm='ucomiss xmm0, xmm1' va=0x180408da2)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180408da2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2323 |
| raw mem_writes | 2254 |
| stmts after lifting | 4577 |
| constant-only writes before fold | 3127 |
| constant-only writes after fold  | 3127 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1949 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x180408d88
   rcx = 0xe19e2b3437f8b65f
   rdx = 0x86b9d4034324264a
   r12 = 0x7fff001fee40
   r13 = 0x82b0c77f0ab37535
   rsp = 0x7fff001fee38
   rip = 0x180408da2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3782)
    t2 = (v6974 ^ v6970)
    t3 = (v6976 * v6970)
    t4 = (v6987 >> 0x3c)
    t5 = (v6996 >> 0x20)
    t6 = (v6998 >> (zext<64>(extract<7:0>(v6989)) & 0x3f))
    t7 = (v7005 ^ v6983)
    t8 = (v7028 * v6970)
    t9 = (v7041 ^ v7039)
   t10 = (v7045 * v7039)
   t11 = (v7056 >> 0x3c)
   t12 = (v7065 >> 0x20)
   t13 = (v7067 >> (zext<64>(extract<7:0>(v7058)) & 0x3f))
   t14 = (v7083 ^ v7081)
   t15 = (v7085 * v7081)
   t16 = (v7096 >> 0x3c)
   t17 = (v7105 >> 0x20)
   t18 = (v7107 >> (zext<64>(extract<7:0>(v7098)) & 0x3f))
   t19 = (v7074 ^ v7052)
   t20 = (v7121 * v7039)
   t21 = (v7114 ^ v7092)
   t22 = (v7132 * v7081)
   t23 = (v7128 ^ v7035)
   t24 = (v7161 + v7143)
   t25 = (v7139 ^ v7035)
   t26 = concat(0x0, ((v7193 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v7197)
   t28 = (v7209 ^ v7207)
   t29 = (v7211 * v7207)
   t30 = (v7222 >> 0x3c)
   t31 = (v7231 >> 0x20)
   t32 = (v7233 >> (zext<64>(extract<7:0>(v7224)) & 0x3f))
   t33 = (v7240 ^ v7218)
   t34 = (v7247 * v7207)
   t35 = (v7254 ^ v7035)
   t36 = concat(0x0, ((v7280 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v7284)
   t38 = (v7043 ^ v7294)
   t39 = (v7296 * v7294)
   t40 = (v7307 >> 0x3c)
   t41 = (v7316 >> 0x20)
   t42 = (v7318 >> (zext<64>(extract<7:0>(v7309)) & 0x3f))
   t43 = (v7325 ^ v7303)
   t44 = (v7332 * v7294)
   t45 = (v7339 ^ v7035)
   t46 = zext<?>(v7352)
   t47 = concat(0x0, ((v7368 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v7389)
   t49 = (v7163 * v7390)
   t50 = (v7423 - v7408)
   t51 = (v7446 + v7408)
   t52 = (v7852 - v7458)
   t53 = (v7902 + v7854)
   t54 = (v8236 + v9019)
   t55 = (v9031 - v9023)
   t56 = (v9358 - v9019)
   t57 = (v9360 - v9021)
   t58 = (v9370 - v9041)
   t59 = (v9386 + v9378)
   t60 = (v9409 + v9023)
   t61 = -(v9419)
   t62 = (v9429 - v9411)
   t63 = (v9431 + 0x4f9df)
   t64 = (v9472 + v9464)
   t65 = (v9580 - v9019)
   t66 = (v9582 - v9368)
   t67 = (v9590 - v9041)
   t68 = (v9647 + v9639)
   t69 = (v9411 + v3678)
   t70 = (v9681 + v9673)
   t71 = (v9745 * v9747)
   t72 = (v9759 * v9755)
   t73 = (v9761 + v9749)
   t74 = (v9773 * v9747)
   t75 = (v9755 * v9743)
   t76 = (v9779 + v9775)
   t77 = (v10255 | v10262)
   t78 = (v10282 | v8247)
   t79 = (v10289 | v8927)
   t80 = -(v10354)
   t81 = (v10296 | v10370)
   t82 = (v10372 | v10379)
   t83 = (v10404 - v10366)
   t84 = (v10420 + v10366)
   t85 = (v10354 + v10424)
   t86 = (v10356 - v10424)
   t87 = -(v10424)
   t88 = (v10432 + v10458)
   t89 = (v10440 - v10458)
   t90 = (v10448 - v10458)
   t91 = (v10576 - v10569)
   t92 = (v10586 + v10578)
   t93 = (v10381 | v10395)
   t94 = (v10596 * v10588)
   t95 = (v10609 + v10603)
   t96 = (v10638 + v10636)
   t97 = (v10640 * v10262)
   t98 = -(v11755)
   t99 = (v11757 + v11765)
  t100 = (v11775 - v11771)
  t101 = (v11787 - v11755)
  t102 = (v11771 + v11755)
  t103 = (v11819 * v11821)
  t104 = (v11821 - v11811)
  t105 = (v11827 - v11807)
  t106 = (v11835 + v11777)
  t107 = (v11779 - v11807)
  t108 = (v11851 + v11757)
  t109 = (v11859 - v11869)
  t110 = (v11843 - v11869)
  t111 = (v11823 + v11789)
  t112 = (v11905 - v11807)
  t113 = (v11811 + v11807)
  t114 = (v11913 - v11869)
  t115 = (v11921 + v11869)
  t116 = (v11977 + v11969)
  t117 = concat(extract<63:8>(v11993), 0x0)
  t118 = (v12403 * v12383)
  t119 = -(v12591)
  t120 = (v12591 + v12612)
  t121 = -(v13608)
  t122 = (v13608 + v13620)
  t123 = (v13620 + v12612)
  t124 = (v13642 - v13634)
  t125 = -(v13634)
  t126 = (v13632 + v13664)
  t127 = (v13644 - v13664)
  t128 = (v13652 - v13664)
  t129 = -(v13743)
  t130 = (v13743 + v13759)
  t131 = -(v13763)
  t132 = (v13763 + v13779)
  t133 = (v13779 + v13759)
  t134 = (v13747 - v13791)
  t135 = -(v13791)
  t136 = (v13783 + v13817)
  t137 = (v13799 - v13817)
  t138 = (v13807 - v13817)
  t139 = (v13950 * v7390)
  t140 = (v13956 - v13952)
  t141 = zext<?>(v13985)
  t142 = zext<?>(v13994)
  t143 = zext<?>(v14014)
  t144 = zext<?>(v14023)
  t145 = (v13966 + v13948)
  t146 = (v13948 - v14034)
  t147 = (v13934 + v14038)
  t148 = (v14046 - v13952)
  t149 = (v13995 + v14054)
  t150 = (v14024 + v14054)
  t151 = (v13966 + v14038)
  t152 = (v14038 + v13940)
  t153 = (v14086 - v13952)
  t154 = (v13952 + v14096)
  t155 = (v14108 + v14034)
  t156 = (v14070 - v14124)
  t157 = (v14078 - v14124)
  t158 = (v14100 - v14124)
  t159 = (v14116 + v14124)
  t160 = (v14136 - v14160)
  t161 = (v14144 - v14160)
  t162 = (v14152 + v14160)
  t163 = (v14210 + v14202)
  t164 = zext<?>(v14390)
  t165 = concat(extract<63:8>(v14391), (((v7368 == 1) ? 0x1 : 0x0) & v7204))
  t166 = zext<?>(v14401)
  t167 = zext<?>(v14404)
  t168 = (v14432 * v14405)
  t169 = (v14405 * v14374)
  t170 = (v14332 - v14438)
  t171 = (v14344 - (v14434 + zext<?>(v14444)))
  t172 = (v14458 + v14414)
  t173 = ((v14468 + v14450) + zext<?>(v14462))
  t174 = (v14478 + v14460)
  t175 = ((v14488 + v14470) + zext<?>(v14482))
  t176 = extract<127:64>(zext<?>(v14480))
  t177 = (v14743 + v14732)
  t178 = (v14450 + zext<?>(v14792))
  t179 = (v14790 - v14741)
  t180 = (v14798 - (v14745 + zext<?>(v14823)))
  t181 = (v14821 + v14837)
  t182 = ((v14829 + v14847) + zext<?>(v14841))
  t183 = (v14374 - v14438)
  t184 = (v14382 - (v14434 + zext<?>(v14869)))
  t185 = (v14867 - v14741)
  t186 = (v14875 - (v14745 + zext<?>(v14898)))
  t187 = (v14904 - zext<?>(v14914))
  t188 = (v14438 + v3072)
  t189 = (v14434 + zext<?>(v14940))
  t190 = (v14938 + v14741)
  t191 = ((v14946 + v14745) + zext<?>(v14971))
  t192 = (v14977 + zext<?>(v15000))
  t193 = (v15006 + zext<?>(v15016))
  t194 = zext<?>(v15211)
  t195 = zext<?>(v15216)
  t196 = zext<?>(v15227)
  t197 = zext<?>(v15343)
  t198 = zext<?>(v15374)
  t199 = zext<?>(v15385)
  t200 = zext<?>(v15394)
  t201 = zext<?>(v15435)
  t202 = zext<?>(v15468)
  t203 = zext<?>(v15535)
  t204 = zext<?>(v15540)
  t205 = zext<?>(v15565)
  t206 = zext<?>(v15580)
  t207 = zext<?>(v15614)
  t208 = zext<?>(v15627)
  t209 = zext<?>(v15630)
  t210 = (v15998 + v16000)
  t211 = -(v16002)
  t212 = (v16020 + v16010)
  t213 = (v16000 + v16041)
  t214 = (v16053 - v16045)
  t215 = (v16077 - v16075)
  t216 = (v16041 + v16018)
  t217 = (v16103 + v16095)
  t218 = (v16204 * v16202)
  t219 = (v16210 + v16206)
  t220 = (v16206 - v16220)
  t221 = (v16232 + v16224)
  t222 = (v16224 - v16242)
  t223 = (v16254 + v16246)
  t224 = (v16202 * v16268)
  t225 = (v16268 + v16274)
  t226 = (v16302 + v16294)
  t227 = (v16270 + v3717)
  t228 = (v16328 + v16220)
  t229 = (v16336 + v12186)
  t230 = (v16344 + v16242)
  t231 = (v16384 + v16376)
  t232 = zext<?>(v16416)
  t233 = zext<?>(v16419)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2050)
  t242 = extract<55:48>(v2050)
  t243 = extract<47:40>(v2050)
  t244 = extract<39:32>(v2050)
  t245 = extract<31:24>(v2050)
  t246 = extract<23:16>(v2050)
  t247 = extract<15:8>(v2050)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2054)
  t277 = extract<55:48>(v2054)
  t278 = extract<47:40>(v2054)
  t279 = extract<39:32>(v2054)
  t280 = extract<31:24>(v2054)
  t281 = extract<23:16>(v2054)
  t282 = extract<15:8>(v2054)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2247)
  t291 = extract<55:48>(v2247)
  t292 = extract<47:40>(v2247)
  t293 = extract<39:32>(v2247)
  t294 = extract<31:24>(v2247)
  t295 = extract<23:16>(v2247)
  t296 = extract<15:8>(v2247)
  t297 = extract<63:56>(v2058)
  t298 = extract<55:48>(v2058)
  t299 = extract<47:40>(v2058)
  t300 = extract<39:32>(v2058)
  t301 = extract<31:24>(v2058)
  t302 = extract<23:16>(v2058)
  t303 = extract<15:8>(v2058)
  t304 = extract<63:56>(v2053)
  t305 = extract<55:48>(v2053)
  t306 = extract<47:40>(v2053)
  t307 = extract<39:32>(v2053)
  t308 = extract<31:24>(v2053)
  t309 = extract<23:16>(v2053)
  t310 = extract<15:8>(v2053)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v3691)
  t319 = extract<55:48>(v3691)
  t320 = extract<47:40>(v3691)
  t321 = extract<39:32>(v3691)
  t322 = extract<31:24>(v3691)
  t323 = extract<23:16>(v3691)
  t324 = extract<15:8>(v3691)
  t325 = extract<63:56>(v3704)
  t326 = extract<55:48>(v3704)
  t327 = extract<47:40>(v3704)
  t328 = extract<39:32>(v3704)
  t329 = extract<31:24>(v3704)
  t330 = extract<23:16>(v3704)
  t331 = extract<15:8>(v3704)
  t332 = extract<63:56>(v3730)
  t333 = extract<55:48>(v3730)
  t334 = extract<47:40>(v3730)
  t335 = extract<39:32>(v3730)
  t336 = extract<31:24>(v3730)
  t337 = extract<23:16>(v3730)
  t338 = extract<15:8>(v3730)
  t339 = extract<63:56>(v3743)
  t340 = extract<55:48>(v3743)
  t341 = extract<47:40>(v3743)
  t342 = extract<39:32>(v3743)
  t343 = extract<31:24>(v3743)
  t344 = extract<23:16>(v3743)
  t345 = extract<15:8>(v3743)
  t346 = extract<63:56>(v3769)
  t347 = extract<55:48>(v3769)
  t348 = extract<47:40>(v3769)
  t349 = extract<39:32>(v3769)
  t350 = extract<31:24>(v3769)
  t351 = extract<23:16>(v3769)
  t352 = extract<15:8>(v3769)
  t353 = extract<31:0>(v2054)
  t354 = extract<63:56>(v3783)
  t355 = extract<55:48>(v3783)
  t356 = extract<47:40>(v3783)
  t357 = extract<39:32>(v3783)
  t358 = extract<63:56>(v3796)
  t359 = extract<55:48>(v3796)
  t360 = extract<47:40>(v3796)
  t361 = extract<39:32>(v3796)
  t362 = extract<31:24>(v3796)
  t363 = extract<23:16>(v3796)
  t364 = extract<15:8>(v3796)
  t365 = extract<63:56>(v3809)
  t366 = extract<55:48>(v3809)
  t367 = extract<47:40>(v3809)
  t368 = extract<39:32>(v3809)
  t369 = extract<31:24>(v3809)
  t370 = extract<23:16>(v3809)
  t371 = extract<15:8>(v3809)
  t372 = extract<63:56>(v3822)
  t373 = extract<55:48>(v3822)
  t374 = extract<47:40>(v3822)
  t375 = extract<39:32>(v3822)
  t376 = extract<31:24>(v3822)
  t377 = extract<23:16>(v3822)
  t378 = extract<15:8>(v3822)
  t379 = extract<63:56>(v3835)
  t380 = extract<55:48>(v3835)
  t381 = extract<47:40>(v3835)
  t382 = extract<39:32>(v3835)
  t383 = extract<31:24>(v3835)
  t384 = extract<23:16>(v3835)
  t385 = extract<15:8>(v3835)
  t386 = extract<63:56>(v3848)
  t387 = extract<55:48>(v3848)
  t388 = extract<47:40>(v3848)
  t389 = extract<39:32>(v3848)
  t390 = extract<31:24>(v3848)
  t391 = extract<23:16>(v3848)
  t392 = extract<15:8>(v3848)
  t393 = extract<63:56>(v4356)
  t394 = extract<55:48>(v4356)
  t395 = extract<47:40>(v4356)
  t396 = extract<39:32>(v4356)
  t397 = extract<31:24>(v4356)
  t398 = extract<23:16>(v4356)
  t399 = extract<15:8>(v4356)
  t400 = extract<63:56>(v7143)
  t401 = extract<55:48>(v7143)
  t402 = extract<47:40>(v7143)
  t403 = extract<39:32>(v7143)
  t404 = extract<31:24>(v7143)
  t405 = extract<23:16>(v7143)
  t406 = extract<15:8>(v7143)
  t407 = (v7171 - v7178)
  t408 = extract<31:0>(v7195)
  t409 = ((v7193 == 1) ? 0x1 : 0x0)
  t410 = (v7258 - v7265)
  t411 = extract<31:0>(v7282)
  t412 = ((v7280 == 1) ? 0x1 : 0x0)
  t413 = (v7284 & v7197)
  t414 = (v7343 - v7360)
  t415 = ((v7368 == 1) ? 0x1 : 0x0)
  t416 = extract<31:0>(v7380)
  t417 = (v7352 & extract<31:0>(v7380))
  t418 = extract<63:56>(v7390)
  t419 = extract<55:48>(v7390)
  t420 = extract<47:40>(v7390)
  t421 = extract<39:32>(v7390)
  t422 = extract<31:24>(v7389)
  t423 = extract<23:16>(v7389)
  t424 = extract<15:8>(v7389)
  t425 = extract<63:56>(v7450)
  t426 = extract<55:48>(v7450)
  t427 = extract<47:40>(v7450)
  t428 = extract<39:32>(v7450)
  t429 = extract<31:24>(v7450)
  t430 = extract<23:16>(v7450)
  t431 = extract<15:8>(v7450)
  t432 = extract<63:56>(v9706)
  t433 = extract<55:48>(v9706)
  t434 = extract<47:40>(v9706)
  t435 = extract<39:32>(v9706)
  t436 = extract<31:24>(v9706)
  t437 = extract<23:16>(v9706)
  t438 = extract<15:8>(v9706)
  t439 = extract<63:56>(v9795)
  t440 = extract<55:48>(v9795)
  t441 = extract<47:40>(v9795)
  t442 = extract<39:32>(v9795)
  t443 = extract<31:24>(v9795)
  t444 = extract<23:16>(v9795)
  t445 = extract<15:8>(v9795)
  t446 = extract<63:56>(v10548)
  t447 = extract<55:48>(v10548)
  t448 = extract<47:40>(v10548)
  t449 = extract<39:32>(v10548)
  t450 = extract<31:24>(v10548)
  t451 = extract<23:16>(v10548)
  t452 = extract<15:8>(v10548)
  t453 = extract<63:56>(v10617)
  t454 = extract<55:48>(v10617)
  t455 = extract<47:40>(v10617)
  t456 = extract<39:32>(v10617)
  t457 = extract<31:24>(v10617)
  t458 = extract<23:16>(v10617)
  t459 = extract<15:8>(v10617)
  t460 = extract<63:56>(v10648)
  t461 = extract<55:48>(v10648)
  t462 = extract<47:40>(v10648)
  t463 = extract<39:32>(v10648)
  t464 = extract<31:24>(v10648)
  t465 = extract<23:16>(v10648)
  t466 = extract<15:8>(v10648)
  t467 = extract<63:56>(v12186)
  t468 = extract<55:48>(v12186)
  t469 = extract<47:40>(v12186)
  t470 = extract<39:32>(v12186)
  t471 = extract<31:24>(v12186)
  t472 = extract<23:16>(v12186)
  t473 = extract<15:8>(v12186)
  t474 = extract<63:56>(v12199)
  t475 = extract<55:48>(v12199)
  t476 = extract<47:40>(v12199)
  t477 = extract<39:32>(v12199)
  t478 = extract<31:24>(v12199)
  t479 = extract<23:16>(v12199)
  t480 = extract<15:8>(v12199)
  t481 = extract<63:56>(v12212)
  t482 = extract<55:48>(v12212)
  t483 = extract<47:40>(v12212)
  t484 = extract<39:32>(v12212)
  t485 = extract<31:24>(v12212)
  t486 = extract<23:16>(v12212)
  t487 = extract<15:8>(v12212)
  t488 = extract<63:56>(v12225)
  t489 = extract<55:48>(v12225)
  t490 = extract<47:40>(v12225)
  t491 = extract<39:32>(v12225)
  t492 = extract<31:24>(v12225)
  t493 = extract<23:16>(v12225)
  t494 = extract<15:8>(v12225)
  t495 = extract<63:56>(v11993)
  t496 = extract<55:48>(v11993)
  t497 = extract<47:40>(v11993)
  t498 = extract<39:32>(v11993)
  t499 = extract<31:24>(v11993)
  t500 = extract<23:16>(v11993)
  t501 = extract<15:8>(v11993)
  t502 = extract<63:56>(v12427)
  t503 = extract<55:48>(v12427)
  t504 = extract<47:40>(v12427)
  t505 = extract<39:32>(v12427)
  t506 = extract<31:24>(v12427)
  t507 = extract<23:16>(v12427)
  t508 = extract<15:8>(v12427)
  t509 = extract<63:56>(v12572)
  t510 = extract<55:48>(v12572)
  t511 = extract<47:40>(v12572)
  t512 = extract<39:32>(v12572)
  t513 = extract<31:24>(v12572)
  t514 = extract<23:16>(v12572)
  t515 = extract<15:8>(v12572)
  t516 = extract<63:56>(v12593)
  t517 = extract<55:48>(v12593)
  t518 = extract<47:40>(v12593)
  t519 = extract<39:32>(v12593)
  t520 = extract<31:24>(v12593)
  t521 = extract<23:16>(v12593)
  t522 = extract<15:8>(v12593)
  t523 = extract<63:56>(v12612)
  t524 = extract<55:48>(v12612)
  t525 = extract<47:40>(v12612)
  t526 = extract<39:32>(v12612)
  t527 = extract<31:24>(v12612)
  t528 = extract<23:16>(v12612)
  t529 = extract<15:8>(v12612)
  t530 = extract<63:56>(v12627)
  t531 = extract<55:48>(v12627)
  t532 = extract<47:40>(v12627)
  t533 = extract<39:32>(v12627)
  t534 = extract<31:24>(v12627)
  t535 = extract<23:16>(v12627)
  t536 = extract<15:8>(v12627)
  t537 = extract<63:56>(v13071)
  t538 = extract<55:48>(v13071)
  t539 = extract<47:40>(v13071)
  t540 = extract<39:32>(v13071)
  t541 = extract<31:24>(v13071)
  t542 = extract<23:16>(v13071)
  t543 = extract<15:8>(v13071)
  t544 = extract<63:56>(v13156)
  t545 = extract<55:48>(v13156)
  t546 = extract<47:40>(v13156)
  t547 = extract<39:32>(v13156)
  t548 = extract<31:24>(v13156)
  t549 = extract<23:16>(v13156)
  t550 = extract<15:8>(v13156)
  t551 = extract<63:56>(v13722)
  t552 = extract<55:48>(v13722)
  t553 = extract<47:40>(v13722)
  t554 = extract<39:32>(v13722)
  t555 = extract<31:24>(v13722)
  t556 = extract<23:16>(v13722)
  t557 = extract<15:8>(v13722)
  t558 = (0x34b49517 + v3782)
  t559 = (v13985 + 0xcb4b6ae8)
  t560 = (0x51e17d3d + v3782)
  t561 = (v14014 + 0xae1e82c2)
  t562 = extract<63:56>(v14224)
  t563 = extract<55:48>(v14224)
  t564 = extract<47:40>(v14224)
  t565 = extract<39:32>(v14224)
  t566 = extract<31:24>(v14224)
  t567 = extract<23:16>(v14224)
  t568 = extract<15:8>(v14224)
  t569 = extract<63:56>(v14309)
  t570 = extract<55:48>(v14309)
  t571 = extract<47:40>(v14309)
  t572 = extract<39:32>(v14309)
  t573 = extract<31:24>(v14309)
  t574 = extract<23:16>(v14309)
  t575 = extract<15:8>(v14309)
  t576 = (((v7368 == 1) ? 0x1 : 0x0) & v7204)
  t577 = zext<?>(v14400)
  t578 = (v14401 & extract<31:0>(v7282))
  t579 = extract<63:56>(v13869)
  t580 = extract<55:48>(v13869)
  t581 = extract<47:40>(v13869)
  t582 = extract<39:32>(v13869)
  t583 = extract<31:24>(v13869)
  t584 = extract<23:16>(v13869)
  t585 = extract<15:8>(v13869)
  t586 = extract<63:56>(v14956)
  t587 = extract<55:48>(v14956)
  t588 = extract<47:40>(v14956)
  t589 = extract<39:32>(v14956)
  t590 = extract<31:24>(v14956)
  t591 = extract<23:16>(v14956)
  t592 = extract<15:8>(v14956)
  t593 = extract<63:56>(v14985)
  t594 = extract<55:48>(v14985)
  t595 = extract<47:40>(v14985)
  t596 = extract<39:32>(v14985)
  t597 = extract<31:24>(v14985)
  t598 = extract<23:16>(v14985)
  t599 = extract<15:8>(v14985)
  t600 = extract<63:56>(v15014)
  t601 = extract<55:48>(v15014)
  t602 = extract<47:40>(v15014)
  t603 = extract<39:32>(v15014)
  t604 = extract<31:24>(v15014)
  t605 = extract<23:16>(v15014)
  t606 = extract<15:8>(v15014)
  t607 = extract<63:56>(v15022)
  t608 = extract<55:48>(v15022)
  t609 = extract<47:40>(v15022)
  t610 = extract<39:32>(v15022)
  t611 = extract<31:24>(v15022)
  t612 = extract<23:16>(v15022)
  t613 = extract<15:8>(v15022)
  t614 = (0xeede0e46 * v7389)
  t615 = (v15211 + 0x469970d9)
  t616 = -(v15216)
  t617 = (v15227 + v15216)
  t618 = (0xec845137 - v15216)
  t619 = (v15385 - v15227)
  t620 = (0x252704a1 - v15374)
  t621 = (0x552353d7 - v15374)
  t622 = extract<31:24>(v15374)
  t623 = extract<23:16>(v15374)
  t624 = extract<15:8>(v15374)
  t625 = (0xf14f0977 * v7389)
  t626 = (v15535 + 0x80257cf3)
  t627 = (0x803f3a10 - v15540)
  t628 = (v15565 + v15540)
  t629 = -(v15580)
  t630 = extract<31:0>((v15581 + v15623))
  t631 = extract<31:24>((v15581 + v15623))
  t632 = extract<23:16>((v15581 + v15623))
  t633 = extract<15:8>((v15581 + v15623))
  t634 = extract<7:0>((v15581 + v15623))
  t635 = extract<63:56>(v16119)
  t636 = extract<55:48>(v16119)
  t637 = extract<47:40>(v16119)
  t638 = extract<39:32>(v16119)
  t639 = extract<31:24>(v16119)
  t640 = extract<23:16>(v16119)
  t641 = extract<15:8>(v16119)
  t642 = concat(v15988, v15989, v15990, v15991, v15910, v15911, v15912, v15913, v15761, v15762, v15763, v15764, v15512, v15513, v15514, v15515)
  t643 = concat(v16181, v16182, v16183, v16184, v16185, v16186, v16187, v16188, v16128, v16129, v16130, v16131, v16132, v16133, v16134, v16135)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18018aa93: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181426b57: mov rbp, rsp
    rbp = v2770;

    // 0x181426b61: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181426b75: mov r11, r12
    r11 = v2673;

    // 0x181426b82: mov r15, rax
    r15 = v2792;

    // 0x181426b85: mov rdx, rax
    rdx = v2792;

    // 0x181426bae: mov rax, rdx
    rax = v2825;

    // 0x181426bd5: mov rsi, qword ptr [r11 + 0x198]
    rsi = v2731;

    // 0x181426c15: imul r13, rdx
    r13 = v3027;

    // 0x181426c55: mov rdi, qword ptr [r11 + 0x170]
    rdi = v2411;

    // 0x181426c85: mov rdx, rdi
    rdx = v3112;

    // 0x181426c88: xor rdx, rax
    rdx = v3153;

    // 0x181426c8f: mov rcx, rdx
    rcx = v3164;

    // 0x181426c96: mov rbx, rdx
    rbx = v3164;

    // 0x181426cad: mov rsi, rdi
    rsi = v3112;

    // 0x181426cb0: xor rsi, rdx
    rsi = v3200;

    // 0x181426cb7: mov rcx, rsi
    rcx = v3211;

    // 0x181426cbe: mov r14, rsi
    r14 = v3211;

    // 0x181426cfb: mov rdx, rdi
    rdx = v3112;

    // 0x181426d05: xor rdx, rax
    rdx = v3290;

    // 0x181426d0c: mov rcx, rdx
    rcx = v3312;

    // 0x181426d13: mov rsi, rdx
    rsi = v3312;

    // 0x181426d50: xor rdi, rax
    rdi = v3396;

    // 0x181426d57: mov rcx, rdi
    rcx = v3405;

    // 0x181426d5e: mov rsi, rdi
    rsi = v3405;

    // 0x181426da1: mov r10, qword ptr [rbp - 0x18]
    r10 = v2963;

    // 0x181426dc2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2982;

    // 0x181426dc6: or rax, rbx
    rax = v3549;

    // 0x181426dd3: or rax, rsi
    rax = v3564;

    // 0x181426de0: imul rcx, rax
    rcx = v3596;

    // 0x181426dee: mul rdx
    rax = v3602;

    // 0x181426df1: add rdx, rcx
    rdx = v3598;

    // 0x181426e01: mov rsi, rax
    rsi = v3619;

    // 0x181426e36: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x181426e40: mov rax, qword ptr [r11 + 8]
    rax = v2059;

    // 0x181426e4b: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x181426e56: mov r8, qword ptr [r11 + 0x50]
    r8 = v2234;

    // 0x181426e61: mov rax, qword ptr [r11 + 0x78]
    rax = v2048;

    // 0x181426e6c: mov rax, qword ptr [r11 + 0x80]
    rax = v2049;

    // 0x181426e88: mov rax, qword ptr [r11 + 0xa0]
    rax = v2055;

    // 0x181426e93: mov ecx, dword ptr [r11 + 0xb8]
    rcx = t1;

    // 0x181426ea1: mov rcx, qword ptr [r11 + 0xc8]
    rcx = v2051;

    // 0x181426eaf: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v2247;

    // 0x181426ebd: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2058;

    // 0x181426ecb: mov rcx, qword ptr [r11 + 0x138]
    rcx = v2053;

    // 0x181426ed9: mov rcx, qword ptr [r11 + 0x178]
    rcx = v2057;

    // 0x181426f37: mov r9, qword ptr [rbp - 0x38]
    r9 = v2792;

    // 0x181426f69: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2906;

    // 0x181426f91: mov rdx, rax
    rdx = v4048;

    // 0x181426f97: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3012;

    // 0x181426f9e: imul rdx, rdi
    rdx = v4052;

    // 0x181426fa2: mov r11, r10
    r11 = v3517;

    // 0x181426fcc: mov rcx, r10
    rcx = v4116;

    // 0x18142700e: mov rdx, rax
    rdx = v4048;

    // 0x181427014: imul rdx, rdi
    rdx = v4215;

    // 0x18142702e: mov rsi, r15
    rsi = v4264;

    // 0x181427053: mov rcx, rax
    rcx = v4048;

    // 0x181427056: mov r10, rax
    r10 = v4048;

    // 0x18142705c: imul rcx, rdi
    rcx = v4344;

    // 0x181427060: mov rax, qword ptr [rbp - 0x30]
    rax = v3769;

    // 0x18142707c: mov rdi, r9
    rdi = v3949;

    // 0x181427093: mov r8, rsi
    r8 = v4382;

    // 0x18142709a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3116;

    // 0x1814270a2: mov r9, r10
    r9 = v4342;

    // 0x1814270af: sub rax, rdx
    rax = v4431;

    // 0x1814270b5: mov r10, rdi
    r10 = v4380;

    // 0x1814270b8: add rcx, rdx
    rcx = v4458;

    // 0x1814270ca: mov rbx, rdx
    rbx = v4485;

    // 0x1814270d1: add rcx, rax
    rcx = v4468;

    // 0x181427106: sub rcx, rdi
    rcx = v4541;

    // 0x18142710c: add rax, rdi
    rax = v4557;

    // 0x181427113: add rax, rcx
    rax = v4565;

    // 0x18142713d: mov r8, rdx
    r8 = v4514;

    // 0x181427185: mov r11, r8
    r11 = v4608;

    // 0x1814271fd: mov rax, r8
    rax = v4889;

    // 0x181427200: xor rax, r15
    rax = v4896;

    // 0x181427207: mov rcx, rax
    rcx = v4907;

    // 0x18142720e: mov r14, rax
    r14 = v4907;

    // 0x181427222: mov r13, r8
    r13 = v4889;

    // 0x181427225: xor r13, r12
    r13 = v4936;

    // 0x18142722c: mov rcx, r13
    rcx = v4947;

    // 0x181427233: mov rbx, r13
    rbx = v4947;

    // 0x181427256: mov r11, qword ptr [rbp - 0x60]
    r11 = v3116;

    // 0x18142725a: or r11, rax
    r11 = v4998;

    // 0x18142727d: mov r14, r8
    r14 = v4889;

    // 0x181427280: xor r14, rax
    r14 = v5043;

    // 0x181427287: mov rcx, r14
    rcx = v5054;

    // 0x18142728e: mov r15, r14
    r15 = v5054;

    // 0x1814272c1: xor r8, rax
    r8 = v5117;

    // 0x1814272c8: mov rcx, r8
    rcx = v5126;

    // 0x1814272cf: mov r14, r8
    r14 = v5126;

    // 0x18142730d: or r8, r11
    r8 = v5205;

    // 0x181427310: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4382;

    // 0x181427318: imul rax, r8
    rax = v5232;

    // 0x18142731c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4423;

    // 0x181427326: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2792;

    // 0x181427330: mov r14, qword ptr [rbp - 0x50]
    r14 = v4485;

    // 0x181427338: add r9, r10
    r9 = v5266;

    // 0x181427353: mov r15, qword ptr [rbp - 0x18]
    r15 = v2963;

    // 0x18142736b: imul r9, r8
    r9 = v5313;

    // 0x18142737f: add rax, rcx
    rax = v5343;

    // 0x1814273ae: mov rdi, rcx
    rdi = v5388;

    // 0x1814273e6: mov rsi, rdx
    rsi = v5290;

    // 0x1814273f2: mov rdx, rax
    rdx = v5365;

    // 0x18142745a: mov r14, rdi
    r14 = v5649;

    // 0x18142745d: xor r14, rax
    r14 = v5656;

    // 0x181427464: mov rcx, r14
    rcx = v5667;

    // 0x18142746b: mov r13, r14
    r13 = v5667;

    // 0x181427482: mov rsi, rdi
    rsi = v5649;

    // 0x181427485: xor rsi, r14
    rsi = v5703;

    // 0x18142748c: mov rcx, rsi
    rcx = v5714;

    // 0x181427493: mov rdx, rsi
    rdx = v5714;

    // 0x1814274d1: mov rdx, rdi
    rdx = v5649;

    // 0x1814274d4: xor rdx, rax
    rdx = v5791;

    // 0x1814274db: mov rcx, rdx
    rcx = v5802;

    // 0x1814274e2: mov rsi, rdx
    rsi = v5802;

    // 0x18142751c: xor rdi, rax
    rdi = v5875;

    // 0x181427523: mov rcx, rdi
    rcx = v5884;

    // 0x18142752a: mov rdx, rdi
    rdx = v5884;

    // 0x18142757d: or rbx, rax
    rbx = v5982;

    // 0x181427580: or r8, rbx
    r8 = v5223;

    // 0x18142758a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4382;

    // 0x181427592: imul rax, r8
    rax = v6029;

    // 0x181427596: mov r9, qword ptr [rbp - 0x70]
    r9 = v4423;

    // 0x1814275a0: mov r14, qword ptr [rbp - 0x38]
    r14 = v2792;

    // 0x1814275aa: mov r12, qword ptr [rbp - 0x50]
    r12 = v4485;

    // 0x1814275b2: add r10, r15
    r10 = v6063;

    // 0x1814275cd: mov r13, qword ptr [rbp - 0x18]
    r13 = v2963;

    // 0x1814275e4: imul rdx, r8
    rdx = v6110;

    // 0x1814275eb: mov r8, r9
    r8 = v6035;

    // 0x1814275fb: add rax, rcx
    rax = v6148;

    // 0x181427630: mov rdx, rcx
    rdx = v6170;

    // 0x181427643: mov rsi, rdx
    rsi = v6207;

    // 0x1814276d8: mov rdx, r14
    rdx = v6459;

    // 0x1814276db: xor rdx, rax
    rdx = v6466;

    // 0x1814276e2: mov rcx, rdx
    rcx = v6477;

    // 0x1814276e9: mov r12, rdx
    r12 = v6477;

    // 0x181427700: mov rsi, r14
    rsi = v6459;

    // 0x181427703: xor rsi, rdx
    rsi = v6513;

    // 0x18142770a: mov rcx, rsi
    rcx = v6524;

    // 0x181427711: mov rdi, rsi
    rdi = v6524;

    // 0x18142774f: mov rdx, r14
    rdx = v6459;

    // 0x181427752: xor rdx, rax
    rdx = v6601;

    // 0x181427759: mov rcx, rdx
    rcx = v6612;

    // 0x181427760: mov rsi, rdx
    rsi = v6612;

    // 0x18142779a: xor r14, rax
    r14 = v6685;

    // 0x1814277a1: mov rcx, r14
    rcx = v6694;

    // 0x1814277a8: mov rdx, r14
    rdx = v6694;

    // 0x1814277ee: mov rcx, rax
    rcx = v6790;

    // 0x1814277f8: or r11, rbx
    r11 = v6002;

    // 0x18142780a: or r11, rax
    r11 = v6817;

    // 0x18142780d: or r11, rcx
    r11 = v6837;

    // 0x181427810: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4382;

    // 0x181427818: imul rax, r11
    rax = v6853;

    // 0x181427822: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x18142782c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4485;

    // 0x181427834: add r9, r15
    r9 = v6885;

    // 0x181427851: mov rax, rdx
    rax = v6851;

    // 0x181427857: imul rax, r11
    rax = v6928;

    // 0x181427861: mov r8, rax
    r8 = v6936;

    // 0x181427875: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3743;

    // 0x18142787c: mov rsi, rdi
    rsi = v6972;

    // 0x18142787f: xor rsi, rax
    rsi = t2;

    // 0x181427882: imul rsi, rax
    rsi = t3;

    // 0x181427886: mov rcx, rsi
    rcx = v6983;

    // 0x181427889: shr rcx, 0x3c
    rcx = t4;

    // 0x18142788d: mov rdx, rsi
    rdx = v6983;

    // 0x181427890: shr rdx, 0x20
    rdx = t5;

    // 0x181427894: shr rdx, cl
    rdx = t6;

    // 0x18142789a: add r15, r10
    r15 = v7012;

    // 0x18142789d: xor rdx, rsi
    rdx = t7;

    // 0x1814278a0: imul rdx, rax
    rdx = t8;

    // 0x1814278ae: mov rsi, rdi
    rsi = v6972;

    // 0x1814278b1: mov r8, rdi
    r8 = v6972;

    // 0x1814278b4: xor rsi, rax
    rsi = t9;

    // 0x1814278b7: imul rsi, rax
    rsi = t10;

    // 0x1814278bb: mov rcx, rsi
    rcx = v7052;

    // 0x1814278be: shr rcx, 0x3c
    rcx = t11;

    // 0x1814278c2: mov r14, rsi
    r14 = v7052;

    // 0x1814278c5: shr r14, 0x20
    r14 = t12;

    // 0x1814278c9: shr r14, cl
    r14 = t13;

    // 0x1814278d6: mov r10, r8
    r10 = v7043;

    // 0x1814278d9: xor r10, rdi
    r10 = t14;

    // 0x1814278dc: imul r10, rdi
    r10 = t15;

    // 0x1814278e0: mov rcx, r10
    rcx = v7092;

    // 0x1814278e3: shr rcx, 0x3c
    rcx = t16;

    // 0x1814278e7: mov r11, r10
    r11 = v7092;

    // 0x1814278ea: shr r11, 0x20
    r11 = t17;

    // 0x1814278ee: shr r11, cl
    r11 = t18;

    // 0x1814278f1: xor r14, rsi
    r14 = t19;

    // 0x1814278f4: imul r14, rax
    r14 = t20;

    // 0x1814278f8: xor r11, r10
    r11 = t21;

    // 0x1814278fb: imul r11, rdi
    r11 = t22;

    // 0x1814278ff: xor r14, rdx
    r14 = t23;

    // 0x181427913: add rax, r14
    rax = t24;

    // 0x181427916: xor r11, rdx
    r11 = t25;

    // 0x181427928: sete sil
    rsi = t26;

    // 0x18142792c: mov r11d, esi
    r11 = t27;

    // 0x18142793f: mov rdi, r8
    rdi = v7043;

    // 0x181427942: xor rdi, rsi
    rdi = t28;

    // 0x181427945: imul rdi, rsi
    rdi = t29;

    // 0x181427949: mov rcx, rdi
    rcx = v7218;

    // 0x18142794c: shr rcx, 0x3c
    rcx = t30;

    // 0x181427950: mov r10, rdi
    r10 = v7218;

    // 0x181427953: shr r10, 0x20
    r10 = t31;

    // 0x181427957: shr r10, cl
    r10 = t32;

    // 0x18142795a: xor r10, rdi
    r10 = t33;

    // 0x18142795d: imul r10, rsi
    r10 = t34;

    // 0x181427961: xor r10, rdx
    r10 = t35;

    // 0x181427973: sete sil
    rsi = t36;

    // 0x181427977: mov r14d, esi
    r14 = t37;

    // 0x18142798a: xor r8, rsi
    r8 = t38;

    // 0x18142798d: imul r8, rsi
    r8 = t39;

    // 0x181427991: mov rcx, r8
    rcx = v7303;

    // 0x181427994: shr rcx, 0x3c
    rcx = t40;

    // 0x181427998: mov r10, r8
    r10 = v7303;

    // 0x18142799b: shr r10, 0x20
    r10 = t41;

    // 0x18142799f: shr r10, cl
    r10 = t42;

    // 0x1814279a2: xor r10, r8
    r10 = t43;

    // 0x1814279a5: imul r10, rsi
    r10 = t44;

    // 0x1814279a9: xor r10, rdx
    r10 = t45;

    // 0x1814279ac: mov edx, r14d
    rdx = t37;

    // 0x1814279af: and edx, r11d
    rdx = t46;

    // 0x1814279e0: sete cl
    rcx = t47;

    // 0x1814279e9: and edx, ecx
    rdx = t48;

    // 0x1814279ef: imul rax, rdx
    rax = t49;

    // 0x1814279f3: mov r12, qword ptr [rbp - 0x128]
    r12 = v3012;

    // 0x181427a0a: sub rdx, rax
    rdx = t50;

    // 0x181427a14: imul rdx, rcx
    rdx = v7425;

    // 0x181427a18: add rdx, rax
    rdx = t51;

    // 0x181427a1b: mov r13, rdx
    r13 = v7450;

    // 0x181427a30: mov rax, qword ptr [rbp - 0x170]
    rax = v6087;

    // 0x181427a3d: mov r15, rdi
    r15 = v7376;

    // 0x181427a8a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4608;

    // 0x181427ade: mov r8, r10
    r8 = v7724;

    // 0x181427ae1: mov rsi, r10
    rsi = v7724;

    // 0x181427ae4: xor r8, rdi
    r8 = v7732;

    // 0x181427aeb: mov rcx, r8
    rcx = v7745;

    // 0x181427af2: mov rdx, r8
    rdx = v7745;

    // 0x181427b06: xor r10, r9
    r10 = v7774;

    // 0x181427b0d: mov rcx, r10
    rcx = v7783;

    // 0x181427b14: mov r11, r10
    r11 = v7783;

    // 0x181427b36: mov rdi, r11
    rdi = v7834;

    // 0x181427b39: sub rdi, r13
    rdi = t52;

    // 0x181427b46: mov r10, rsi
    r10 = v7736;

    // 0x181427b49: xor r10, r8
    r10 = v7862;

    // 0x181427b50: mov rcx, r10
    rcx = v7873;

    // 0x181427b57: mov r11, r10
    r11 = v7873;

    // 0x181427b6b: add rcx, rdi
    rcx = t53;

    // 0x181427b6e: mov r9, rcx
    r9 = v7904;

    // 0x181427bad: mov r8, rsi
    r8 = v7736;

    // 0x181427bb0: xor r8, rdi
    r8 = v7970;

    // 0x181427bb7: mov rcx, r8
    rcx = v7992;

    // 0x181427bbe: mov r10, r8
    r10 = v7992;

    // 0x181427c02: mov r10, rsi
    r10 = v7736;

    // 0x181427c05: xor r10, r8
    r10 = v8086;

    // 0x181427c0c: mov rcx, r10
    rcx = v8097;

    // 0x181427c13: mov r11, r10
    r11 = v8097;

    // 0x181427c53: mov rdi, r14
    rdi = v7372;

    // 0x181427c64: imul r9, rcx
    r9 = v7912;

    // 0x181427c68: mov r13, r9
    r13 = v8232;

    // 0x181427c6b: mov rax, qword ptr [rbp - 0x10]
    rax = v5205;

    // 0x181427c87: mov r10, r14
    r10 = v7372;

    // 0x181427ce3: mov r8, rdx
    r8 = v8420;

    // 0x181427ce6: xor r8, r11
    r8 = v8427;

    // 0x181427ced: mov rcx, r8
    rcx = v8438;

    // 0x181427cf4: mov r10, r8
    r10 = v8438;

    // 0x181427d0b: mov r15, rdx
    r15 = v8420;

    // 0x181427d0e: xor r15, r14
    r15 = v8474;

    // 0x181427d15: mov rcx, r15
    rcx = v8485;

    // 0x181427d1c: mov r8, r15
    r8 = v8485;

    // 0x181427d5d: mov r11, rdx
    r11 = v8420;

    // 0x181427d60: xor r11, r10
    r11 = v8572;

    // 0x181427d67: mov rcx, r11
    rcx = v8583;

    // 0x181427d6e: mov r14, r11
    r14 = v8583;

    // 0x181427dae: xor rdx, r10
    rdx = v8668;

    // 0x181427db5: mov rcx, rdx
    rcx = v8677;

    // 0x181427dbc: mov r11, rdx
    r11 = v8677;

    // 0x181427dfe: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4608;

    // 0x181427e02: mov r10, rsi
    r10 = v8771;

    // 0x181427e05: xor r10, r8
    r10 = v8769;

    // 0x181427e0c: mov rcx, r10
    rcx = v8782;

    // 0x181427e13: mov r11, r10
    r11 = v8782;

    // 0x181427e2e: mov r14, rsi
    r14 = v8771;

    // 0x181427e31: xor r14, r10
    r14 = v8822;

    // 0x181427e38: mov rcx, r14
    rcx = v8833;

    // 0x181427e3f: mov r8, r14
    r8 = v8833;

    // 0x181427e66: mov rdi, rcx
    rdi = v8905;

    // 0x181427e70: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6002;

    // 0x181427e81: mov r9, qword ptr [rbp - 0x120]
    r9 = v6790;

    // 0x181427e99: mov rdx, r12
    rdx = v7412;

    // 0x181427e9c: mov rax, rcx
    rax = v8927;

    // 0x181427eaa: or rax, r9
    rax = v8976;

    // 0x181427ead: or rax, rdi
    rax = v8994;

    // 0x181427eb7: mov r9, qword ptr [rbp - 0x130]
    r9 = v7450;

    // 0x181427ebe: mov r10, r13
    r10 = v8236;

    // 0x181427ec1: add r13, r9
    r13 = t54;

    // 0x181427ece: sub rbx, r13
    rbx = t55;

    // 0x181427ed1: imul rbx, rax
    rbx = v9033;

    // 0x181427efd: mov r15, rsi
    r15 = v8771;

    // 0x181427f00: xor r15, r8
    r15 = v9081;

    // 0x181427f07: mov rcx, r15
    rcx = v9092;

    // 0x181427f0e: mov r12, r15
    r12 = v9092;

    // 0x181427f47: mov rax, rsi
    rax = v8771;

    // 0x181427f4a: xor rax, r15
    rax = v9168;

    // 0x181427f51: mov rcx, rax
    rcx = v9179;

    // 0x181427f58: mov r12, rax
    r12 = v9179;

    // 0x181427f6c: mov rdi, rdx
    rdi = v8972;

    // 0x181427f95: xor rsi, r12
    rsi = v9264;

    // 0x181427f9c: mov rcx, rsi
    rcx = v9273;

    // 0x181427fa3: mov rdx, rsi
    rdx = v9273;

    // 0x181427fb3: mov rcx, rax
    rcx = v9309;

    // 0x181427fcb: mov rax, rdx
    rax = v9340;

    // 0x181427fce: sub rax, r9
    rax = t56;

    // 0x181427fd1: mov rsi, r10
    rsi = v9021;

    // 0x181427fd4: sub rax, r10
    rax = t57;

    // 0x181427fd7: sub rax, rbx
    rax = t58;

    // 0x181427fe4: add r14, rax
    r14 = t59;

    // 0x181427ff0: lea r11, [rbx + r14]
    r11 = v9041;

    // 0x181427ff4: add r11, r13
    r11 = t60;

    // 0x181427ff7: mov rcx, r11
    rcx = v9411;

    // 0x181427ffa: neg rcx
    rcx = t61;

    // 0x181428007: sub r8, r11
    r8 = t62;

    // 0x18142800a: add r8, 0x4f9df
    r8 = t63;

    // 0x18142801c: sub rcx, r8
    rcx = v9421;

    // 0x181428029: add r10, rcx
    r10 = t64;

    // 0x181428053: mov rax, qword ptr [rbp - 0x240]
    rax = v3112;

    // 0x18142805a: xor rax, rdx
    rax = v9511;

    // 0x181428061: mov rcx, rax
    rcx = v9522;

    // 0x181428068: mov r15, rax
    r15 = v9522;

    // 0x181428087: mov rax, r15
    rax = v9562;

    // 0x18142808a: sub rax, r9
    rax = t65;

    // 0x18142808d: sub rax, rsi
    rax = t66;

    // 0x181428090: sub rax, rbx
    rax = t67;

    // 0x181428093: sub rax, r14
    rax = v9598;

    // 0x181428096: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2963;

    // 0x1814280a4: mov r15, rcx
    r15 = v9623;

    // 0x1814280a7: sub rax, r8
    rax = v9606;

    // 0x1814280aa: sub rax, r10
    rax = v9631;

    // 0x1814280b7: add rcx, rax
    rcx = t68;

    // 0x1814280ba: add r11, qword ptr [rbp - 0x1b8]
    r11 = t69;

    // 0x1814280c1: add r11, r8
    r11 = v9657;

    // 0x1814280c4: add r11, r10
    r11 = v9665;

    // 0x1814280d1: add rax, r11
    rax = t70;

    // 0x1814280df: add rax, rcx
    rax = v9683;

    // 0x1814280e9: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3549;

    // 0x181428106: mov r8, qword ptr [rbp - 0x138]
    r8 = v3691;

    // 0x18142810d: imul rsi, r8
    rsi = t71;

    // 0x181428115: imul r9, r8
    r9 = v9747;

    // 0x181428123: imul rax, r9
    rax = t72;

    // 0x181428127: add rax, rsi
    rax = t73;

    // 0x181428134: imul rsi, r8
    rsi = t74;

    // 0x181428138: imul r9, rcx
    r9 = t75;

    // 0x18142813c: add r9, rsi
    r9 = t76;

    // 0x181428143: add r9, rax
    r9 = v9765;

    // 0x181428161: mov rax, qword ptr [rbp - 0x180]
    rax = v7504;

    // 0x18142816a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6207;

    // 0x1814281b6: mov rax, rsi
    rax = v9946;

    // 0x1814281b9: xor rax, r10
    rax = v9953;

    // 0x1814281c0: mov rcx, rax
    rcx = v9964;

    // 0x1814281c7: mov r9, rax
    r9 = v9964;

    // 0x1814281de: mov rbx, rsi
    rbx = v9946;

    // 0x1814281e1: xor rbx, rax
    rbx = v10000;

    // 0x1814281e8: mov rcx, rbx
    rcx = v10011;

    // 0x1814281ef: mov r8, rbx
    r8 = v10011;

    // 0x18142822a: mov r9, rsi
    r9 = v9946;

    // 0x18142822d: xor r9, rax
    r9 = v10085;

    // 0x181428234: mov rcx, r9
    rcx = v10096;

    // 0x18142823b: mov r10, r9
    r10 = v10096;

    // 0x18142826c: xor rsi, rax
    rsi = v10159;

    // 0x181428273: mov rcx, rsi
    rcx = v10168;

    // 0x18142827a: mov r9, rsi
    r9 = v10168;

    // 0x1814282a3: mov r14, qword ptr [rbp - 0x60]
    r14 = v9447;

    // 0x1814282a7: mov rcx, r14
    rcx = v10231;

    // 0x1814282aa: mov r9, qword ptr [rbp - 0x70]
    r9 = v7433;

    // 0x1814282ae: or rcx, r9
    rcx = v10235;

    // 0x1814282b8: or rcx, r15
    rcx = v10237;

    // 0x1814282bb: mov r8, qword ptr [rbp - 0x30]
    r8 = v7390;

    // 0x1814282bf: or rcx, r8
    rcx = t77;

    // 0x1814282c2: mov rbx, qword ptr [rbp - 0x160]
    rbx = v9504;

    // 0x1814282c9: or rcx, rbx
    rcx = v10264;

    // 0x1814282cc: mov r10, qword ptr [rbp - 0x38]
    r10 = v9309;

    // 0x1814282d0: or rcx, r10
    rcx = v10273;

    // 0x1814282d3: or rcx, qword ptr [rbp - 0x10]
    rcx = t78;

    // 0x1814282d7: or rcx, qword ptr [rbp - 0xa0]
    rcx = t79;

    // 0x1814282fe: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3704;

    // 0x181428305: sub rax, r12
    rax = t80;

    // 0x181428308: mov rsi, rax
    rsi = v10356;

    // 0x18142830b: imul rsi, r9
    rsi = v10364;

    // 0x18142830f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8954;

    // 0x181428316: or rcx, rdx
    rcx = t81;

    // 0x181428319: mov r13, qword ptr [rbp - 0x268]
    r13 = v8905;

    // 0x181428320: or rcx, r13
    rcx = t82;

    // 0x181428323: or r13, rdx
    r13 = v10379;

    // 0x181428326: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8184;

    // 0x18142832d: sub r11, r12
    r11 = t80;

    // 0x181428330: sub r11, rsi
    r11 = t83;

    // 0x181428333: imul r11, r13
    r11 = v10412;

    // 0x181428337: add r11, rsi
    r11 = t84;

    // 0x18142833a: add r12, r11
    r12 = t85;

    // 0x18142833d: sub rax, r11
    rax = t86;

    // 0x181428340: neg r11
    r11 = t87;

    // 0x181428343: mov rdx, r11
    rdx = v10448;

    // 0x181428346: imul rdx, qword ptr [rbp - 0xe0]
    rdx = v10456;

    // 0x18142834e: add r12, rdx
    r12 = t88;

    // 0x181428351: sub rax, rdx
    rax = t89;

    // 0x181428354: sub r11, rdx
    r11 = t90;

    // 0x18142835b: add r12, rax
    r12 = v10462;

    // 0x18142835e: sub r11, rax
    r11 = v10478;

    // 0x181428361: or r15, r14
    r15 = v10231;

    // 0x18142836b: mov rax, rbx
    rax = v10271;

    // 0x18142836e: or rax, r15
    rax = v10506;

    // 0x18142837c: add r11, r12
    r11 = v10490;

    // 0x181428394: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3730;

    // 0x18142839b: sub rsi, rax
    rsi = t91;

    // 0x1814283a8: add rdx, rsi
    rdx = t92;

    // 0x1814283ab: or rcx, rdi
    rcx = t93;

    // 0x1814283ae: imul rcx, rdx
    rcx = t94;

    // 0x1814283bf: add rdx, rcx
    rdx = t95;

    // 0x1814283d3: mov rax, qword ptr [rbp - 0xd0]
    rax = v3743;

    // 0x1814283da: add rax, rcx
    rax = t96;

    // 0x1814283dd: imul rax, r8
    rax = t97;

    // 0x1814283e8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4608;

    // 0x1814283f7: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5290;

    // 0x18142840e: mov r15, qword ptr [rbp - 0x188]
    r15 = v5388;

    // 0x18142844d: mov rax, qword ptr [rbp - 0xd8]
    rax = v5365;

    // 0x1814284bd: mov rbx, rsi
    rbx = v10888;

    // 0x1814284c0: xor rbx, rdx
    rbx = v10927;

    // 0x1814284c7: mov rcx, rbx
    rcx = v10938;

    // 0x1814284ce: mov r8, rbx
    r8 = v10938;

    // 0x1814284ef: mov rbx, rsi
    rbx = v10888;

    // 0x1814284f2: xor rbx, rdx
    rbx = v10992;

    // 0x1814284f9: mov rcx, rbx
    rcx = v11003;

    // 0x181428500: mov rax, rbx
    rax = v11003;

    // 0x181428533: mov rdx, rsi
    rdx = v10888;

    // 0x181428536: xor rdx, r8
    rdx = v11069;

    // 0x18142853d: mov rcx, rdx
    rcx = v11080;

    // 0x181428544: mov rbx, rdx
    rbx = v11080;

    // 0x181428572: xor rsi, rdx
    rsi = v11139;

    // 0x181428579: mov rcx, rsi
    rcx = v11148;

    // 0x181428580: mov r8, rsi
    r8 = v11148;

    // 0x181428587: shr r8, cl
    r8 = v11163;

    // 0x18142860a: mov rcx, r15
    rcx = v11365;

    // 0x181428610: mov rdi, qword ptr [rbp - 0x170]
    rdi = v6087;

    // 0x18142861d: mov rdx, qword ptr [rbp - 0x230]
    rdx = v7372;

    // 0x181428626: mov r11, rdi
    r11 = v11383;

    // 0x18142862d: mov r10, qword ptr [rbp - 0x288]
    r10 = v8206;

    // 0x1814286ca: mov rdx, r10
    rdx = v11550;

    // 0x1814286f3: add r15, rcx
    r15 = v11704;

    // 0x1814286fa: add r15, rax
    r15 = v11691;

    // 0x181428707: mov r8, qword ptr [rbp - 0x138]
    r8 = v10648;

    // 0x18142870e: sub rsi, r8
    rsi = t98;

    // 0x18142871b: lea rcx, [rsi + rdx]
    rcx = t99;

    // 0x18142871f: mov r12, qword ptr [rbp - 0x70]
    r12 = v7433;

    // 0x181428723: imul rcx, r12
    rcx = v11767;

    // 0x181428727: mov rax, rdx
    rax = v11765;

    // 0x18142872a: mov r10, rdx
    r10 = v11765;

    // 0x18142872d: sub rax, rcx
    rax = t100;

    // 0x181428730: mov rdi, rax
    rdi = v11779;

    // 0x181428733: sub rdi, r8
    rdi = t101;

    // 0x181428736: mov rdx, r11
    rdx = v11412;

    // 0x181428739: add rdx, rdi
    rdx = v11789;

    // 0x18142873c: imul rdx, r13
    rdx = v11799;

    // 0x181428740: add rcx, r8
    rcx = t102;

    // 0x18142874d: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3743;

    // 0x181428754: imul r8, r9
    r8 = t103;

    // 0x181428758: sub r9, rcx
    r9 = t104;

    // 0x18142875b: sub r9, rdx
    r9 = t105;

    // 0x18142875e: add r9, r10
    r9 = t106;

    // 0x181428761: sub rax, rdx
    rax = t107;

    // 0x181428764: add rax, rsi
    rax = t108;

    // 0x181428767: mov rsi, r9
    rsi = v11843;

    // 0x18142876a: imul rsi, qword ptr [rbp - 0xe0]
    rsi = v11867;

    // 0x181428772: sub rax, rsi
    rax = t109;

    // 0x18142877a: sub r9, rsi
    r9 = t110;

    // 0x18142877d: sub r9, rax
    r9 = v11885;

    // 0x181428788: add r8, rdi
    r8 = t111;

    // 0x18142878b: sub r8, rdx
    r8 = t112;

    // 0x18142878e: add rcx, rdx
    rcx = t113;

    // 0x181428791: sub r8, rsi
    r8 = t114;

    // 0x181428794: add rcx, rsi
    rcx = t115;

    // 0x181428797: sub r8, rax
    r8 = v11929;

    // 0x18142879a: add rcx, rax
    rcx = v11937;

    // 0x18142879d: sub r8, r9
    r8 = v11945;

    // 0x1814287a0: add rcx, r9
    rcx = v11953;

    // 0x1814287ad: add rax, rcx
    rax = t116;

    // 0x1814287b0: mov r15, qword ptr [rbp - 0x160]
    r15 = v9504;

    // 0x1814287bb: add rax, r8
    rax = v11979;

    // 0x1814287be: mov rcx, qword ptr [rbp - 0x270]
    rcx = v9244;

    // 0x1814287cc: mov r10, qword ptr [rbp - 0x190]
    r10 = v3756;

    // 0x1814287d3: mov r11, qword ptr [rbp - 0x118]
    r11 = v5290;

    // 0x1814287da: sub r10, r11
    r10 = v12010;

    // 0x1814287e7: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5851;

    // 0x1814287ee: or rsi, qword ptr [rbp - 0x150]
    rsi = v5767;

    // 0x1814287f5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2963;

    // 0x1814287fb: mov r9, qword ptr [rbp - 0x68]
    r9 = v2982;

    // 0x181428805: or rsi, qword ptr [rbp - 0x2e0]
    rsi = v5942;

    // 0x18142880f: mov r8, qword ptr [rbp - 0x298]
    r8 = v8639;

    // 0x181428816: or r8, qword ptr [rbp - 0x2a0]
    r8 = v8545;

    // 0x18142881d: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5989;

    // 0x181428837: or r8, qword ptr [rbp - 0x290]
    r8 = v8742;

    // 0x181428841: mov r8, qword ptr [rbp - 0x2c0]
    r8 = v6752;

    // 0x181428848: or r8, qword ptr [rbp - 0x2d0]
    r8 = v6577;

    // 0x181428855: or r8, qword ptr [rbp - 0x2c8]
    r8 = v6661;

    // 0x181428860: mov r14, qword ptr [rbp - 0x2a8]
    r14 = v8146;

    // 0x181428867: or r14, qword ptr [rbp - 0x2b0]
    r14 = v8057;

    // 0x18142886e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6824;

    // 0x181428882: or r14, qword ptr [rbp - 0x2b8]
    r14 = v7941;

    // 0x181428889: mov r8, qword ptr [rbp - 0x58]
    r8 = v2812;

    // 0x18142888d: mov r14, qword ptr [rbp - 0x130]
    r14 = v9706;

    // 0x181428897: mov r14, qword ptr [rbp - 0x140]
    r14 = v9795;

    // 0x1814288a2: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10548;

    // 0x1814288ad: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10617;

    // 0x1814288bf: setne al
    rax = t117;

    // 0x1814288c2: or al, r9b
    rax = t117;

    // 0x1814288e8: or rdi, qword ptr [rbp - 0xa0]
    rdi = v12324;

    // 0x1814288ef: mov rax, r10
    rax = v12014;

    // 0x1814288f6: add rax, r11
    rax = v12012;

    // 0x181428900: mov rax, qword ptr [rbp - 0xe8]
    rax = v3796;

    // 0x181428907: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5365;

    // 0x18142890e: sub rax, r9
    rax = v12363;

    // 0x181428911: imul rax, rdi
    rax = v12367;

    // 0x181428915: mov rbx, rax
    rbx = v12375;

    // 0x181428918: mov rax, qword ptr [rbp - 0x110]
    rax = v9629;

    // 0x18142891f: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3809;

    // 0x181428938: add rcx, rsi
    rcx = v12383;

    // 0x181428945: imul rdx, rsi
    rdx = t118;

    // 0x181428957: add rsi, rdx
    rsi = v12405;

    // 0x18142895e: add rsi, rcx
    rsi = v12395;

    // 0x181428972: mov r10, qword ptr [rbp - 0x168]
    r10 = v7736;

    // 0x181428979: mov rax, r10
    rax = v12448;

    // 0x18142897c: xor rax, rdx
    rax = v12446;

    // 0x181428983: mov rcx, rax
    rcx = v12459;

    // 0x18142898a: mov rsi, rax
    rsi = v12459;

    // 0x181428994: mov r11, r10
    r11 = v12448;

    // 0x1814289a1: xor r10, rdi
    r10 = v12490;

    // 0x1814289a8: mov rcx, r10
    rcx = v12499;

    // 0x1814289af: mov r8, r10
    r8 = v12499;

    // 0x1814289b6: shr r8, cl
    r8 = v12514;

    // 0x1814289be: mov rcx, r10
    rcx = v12499;

    // 0x1814289c9: mov rdx, rcx
    rdx = v12552;

    // 0x1814289d3: add rbx, r9
    rbx = v12379;

    // 0x1814289dd: mov rax, qword ptr [rbp - 0xf0]
    rax = v3822;

    // 0x1814289e4: sub r11, rax
    r11 = t119;

    // 0x1814289ee: imul r11, r12
    r11 = v12593;

    // 0x1814289f9: add rax, r11
    rax = t120;

    // 0x181428a22: mov rax, r9
    rax = v12365;

    // 0x181428b00: mov rbx, qword ptr [rbp - 0x190]
    rbx = v12344;

    // 0x181428b07: mov r8, qword ptr [rbp - 0x58]
    r8 = v2812;

    // 0x181428b35: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2812;

    // 0x181428b39: mov rax, qword ptr [rbp - 0xe8]
    rax = v12572;

    // 0x181428b75: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12427;

    // 0x181428b8a: mov rax, qword ptr [rbp - 0x180]
    rax = v7504;

    // 0x181428ba0: mov r8, rax
    r8 = v13183;

    // 0x181428beb: mov r13, r8
    r13 = v13205;

    // 0x181428ca4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12627;

    // 0x181428cab: sub rax, rcx
    rax = t121;

    // 0x181428cae: mov r12, qword ptr [rbp - 0x50]
    r12 = v8184;

    // 0x181428cb2: imul rax, r12
    rax = v13610;

    // 0x181428cb6: add rcx, rax
    rcx = t122;

    // 0x181428cb9: mov rsi, rcx
    rsi = v13624;

    // 0x181428cbc: add rax, qword ptr [rbp - 0xc0]
    rax = t123;

    // 0x181428cc3: mov r9, qword ptr [rbp - 0xc8]
    r9 = v12593;

    // 0x181428cca: sub r9, rax
    r9 = t124;

    // 0x181428ccd: neg rax
    rax = t125;

    // 0x181428cd0: mov rcx, rax
    rcx = v13652;

    // 0x181428cd3: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9001;

    // 0x181428cda: imul rcx, rdx
    rcx = v13660;

    // 0x181428cde: add rsi, rcx
    rsi = t126;

    // 0x181428ce1: sub r9, rcx
    r9 = t127;

    // 0x181428ce4: sub rax, rcx
    rax = t128;

    // 0x181428ce7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9309;

    // 0x181428ceb: mov rcx, r9
    rcx = v13676;

    // 0x181428cf2: add rsi, rcx
    rsi = v13668;

    // 0x181428cf5: sub rax, rcx
    rax = v13684;

    // 0x181428cf8: mov r13, qword ptr [rbp - 0xa0]
    r13 = v10526;

    // 0x181428d03: add rax, rsi
    rax = v13700;

    // 0x181428d06: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2812;

    // 0x181428d11: mov rcx, qword ptr [rbp - 0x308]
    rcx = v3835;

    // 0x181428d18: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v7654;

    // 0x181428d1f: sub rsi, rcx
    rsi = t129;

    // 0x181428d22: mov rax, rsi
    rax = v13747;

    // 0x181428d25: mov r14, qword ptr [rbp - 0x70]
    r14 = v7433;

    // 0x181428d29: imul rax, r14
    rax = v13755;

    // 0x181428d2d: add rcx, rax
    rcx = t130;

    // 0x181428d30: sub r15, rcx
    r15 = t131;

    // 0x181428d33: imul r15, r12
    r15 = v13771;

    // 0x181428d37: add rcx, r15
    rcx = t132;

    // 0x181428d3a: add r15, rax
    r15 = t133;

    // 0x181428d3d: sub rsi, r15
    rsi = t134;

    // 0x181428d40: neg r15
    r15 = t135;

    // 0x181428d43: mov rax, r15
    rax = v13807;

    // 0x181428d46: imul rax, rdx
    rax = v13815;

    // 0x181428d4a: add rcx, rax
    rcx = t136;

    // 0x181428d4d: sub rsi, rax
    rsi = t137;

    // 0x181428d50: sub r15, rax
    r15 = t138;

    // 0x181428d57: add rcx, rsi
    rcx = v13821;

    // 0x181428d5a: sub r15, rsi
    r15 = v13837;

    // 0x181428d61: add r15, rcx
    r15 = v13849;

    // 0x181428d64: mov rax, qword ptr [rbp - 0x310]
    rax = v3619;

    // 0x181428d6b: mov rcx, qword ptr [rbp - 0x238]
    rcx = v3902;

    // 0x181428d79: mov rax, qword ptr [rbp - 0x320]
    rax = v3642;

    // 0x181428d84: add rdx, rax
    rdx = v13899;

    // 0x181428d87: add rdx, qword ptr [rbp - 0x318]
    rdx = v3934;

    // 0x181428d9f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3717;

    // 0x181428daa: mov r11, qword ptr [rbp - 0x240]
    r11 = v3112;

    // 0x181428db1: add r11, r8
    r11 = v13934;

    // 0x181428dc2: imul rcx, qword ptr [rbp - 0x30]
    rcx = t139;

    // 0x181428dc7: mov rdx, r8
    rdx = v13934;

    // 0x181428dca: sub rdx, rcx
    rdx = t140;

    // 0x181428dcd: add rdx, qword ptr [rbp - 0x40]
    rdx = v13958;

    // 0x181428dd1: mov rsi, qword ptr [rbp - 0x168]
    rsi = v12552;

    // 0x181428dde: mov r9, qword ptr [rbp - 0x328]
    r9 = v3783;

    // 0x181428de5: add esi, r9d
    rsi = t141;

    // 0x181428de8: add esi, 0xcb4b6ae8
    rsi = t142;

    // 0x181428dee: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2963;

    // 0x181428dfa: add edi, r9d
    rdi = t143;

    // 0x181428dfd: add edi, 0xae1e82c2
    rdi = t144;

    // 0x181428e03: lea r9, [rdx + rax]
    r9 = t145;

    // 0x181428e07: imul r9, r14
    r9 = v14032;

    // 0x181428e0b: sub rax, r9
    rax = t146;

    // 0x181428e0e: add r8, rax
    r8 = t147;

    // 0x181428e11: sub r8, rcx
    r8 = t148;

    // 0x181428e14: add rsi, r8
    rsi = t149;

    // 0x181428e17: add rdi, r8
    rdi = t150;

    // 0x181428e1a: add rdx, rax
    rdx = t151;

    // 0x181428e1d: add rax, r11
    rax = t152;

    // 0x181428e2e: sub rax, rcx
    rax = t153;

    // 0x181428e31: add rcx, r8
    rcx = t154;

    // 0x181428e34: add rcx, r9
    rcx = t155;

    // 0x181428e37: imul rsi, r12
    rsi = v14062;

    // 0x181428e3b: sub rdi, rsi
    rdi = t156;

    // 0x181428e3e: sub rdx, rsi
    rdx = t157;

    // 0x181428e41: sub rax, rsi
    rax = t158;

    // 0x181428e44: add rcx, rsi
    rcx = t159;

    // 0x181428e47: imul rdi, qword ptr [rbp - 0x178]
    rdi = v14128;

    // 0x181428e4f: sub rdx, rdi
    rdx = t160;

    // 0x181428e52: sub rax, rdi
    rax = t161;

    // 0x181428e55: add rcx, rdi
    rcx = t162;

    // 0x181428e58: mov r9, qword ptr [rbp - 0x38]
    r9 = v9309;

    // 0x181428e60: sub rax, rdx
    rax = v14172;

    // 0x181428e63: add rcx, rdx
    rcx = v14180;

    // 0x181428e70: add rdx, rcx
    rdx = t163;

    // 0x181428e77: add rdx, rax
    rdx = v14212;

    // 0x181428e7e: mov rax, qword ptr [rbp - 0xe0]
    rax = v8976;

    // 0x181428e8b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12272;

    // 0x181428e9a: or rdx, r13
    rdx = v14268;

    // 0x181428ea1: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3848;

    // 0x181428ea8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7504;

    // 0x181428eaf: sub rax, rcx
    rax = v14293;

    // 0x181428eb2: imul rax, rdx
    rax = v14297;

    // 0x181428eb6: add rax, rcx
    rax = v14305;

    // 0x181428ec0: mov rax, qword ptr [rbp - 0x330]
    rax = v3041;

    // 0x181428ec7: mov r10, rax
    r10 = v14328;

    // 0x181428ee0: mov r11, qword ptr [rbp - 0x248]
    r11 = v3874;

    // 0x181428eea: mov rdi, qword ptr [rbp - 0x250]
    rdi = v3861;

    // 0x181428f04: mov eax, dword ptr [rbp - 0x210]
    rax = t164;

    // 0x181428f0a: and al, byte ptr [rbp - 0x214]
    rax = t165;

    // 0x181428f10: movzx r13d, al
    r13 = t166;

    // 0x181428f14: and r13d, dword ptr [rbp - 0x218]
    r13 = t167;

    // 0x181428f2c: mov rbx, rdi
    rbx = v14382;

    // 0x181428f2f: imul rbx, r13
    rbx = t168;

    // 0x181428f33: imul r13, r11
    r13 = t169;

    // 0x181428f37: sub r10, r13
    r10 = t170;

    // 0x181428f3a: sbb r12, rbx
    r12 = t171;

    // 0x181428f3d: mov rax, r10
    rax = v14442;

    // 0x181428f40: add rax, rcx
    rax = t172;

    // 0x181428f4d: adc r8, r12
    r8 = t173;

    // 0x181428f5a: add rdx, rax
    rdx = t174;

    // 0x181428f67: adc rsi, r8
    rsi = t175;

    // 0x181428f6a: mov rax, qword ptr [rbp - 0x58]
    rax = v2812;

    // 0x181428f9d: mov rax, qword ptr [rbp - 0x128]
    rax = v3012;

    // 0x181428fae: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v4998;

    // 0x181428fbc: mov r14, rax
    r14 = v14547;

    // 0x181429031: imul rsi, rax
    rsi = v14490;

    // 0x181429035: mul rdx
    rax = v14480;
    rdx = t176;

    // 0x181429038: mov r9, rax
    r9 = v14736;

    // 0x18142903b: mov r8, rdx
    r8 = v14737;

    // 0x18142903e: add r8, rsi
    r8 = t177;

    // 0x18142904b: mov rax, qword ptr [rbp - 0x248]
    rax = v3874;

    // 0x181429063: add rdx, rsi
    rdx = v14757;

    // 0x181429066: mov rsi, qword ptr [rbp - 0x250]
    rsi = v3861;

    // 0x181429071: add rsi, rdx
    rsi = v14768;

    // 0x181429074: add rax, r10
    rax = v14442;

    // 0x181429077: adc rsi, r12
    rsi = t178;

    // 0x18142907a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2812;

    // 0x18142907e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v13911;

    // 0x18142908c: sub rax, r9
    rax = t179;

    // 0x18142908f: sbb rsi, r8
    rsi = t180;

    // 0x18142909c: add rax, rdx
    rax = t181;

    // 0x1814290a9: adc rsi, rdx
    rsi = t182;

    // 0x1814290ac: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9447;

    // 0x1814290b8: sub r11, r13
    r11 = t183;

    // 0x1814290bb: sbb rdi, rbx
    rdi = t184;

    // 0x1814290be: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13881;

    // 0x1814290c9: sub r11, r9
    r11 = t185;

    // 0x1814290cc: sbb rdi, r8
    rdi = t186;

    // 0x1814290cf: sub r11, rax
    r11 = v14896;

    // 0x1814290d2: sbb rdi, rsi
    rdi = t187;

    // 0x1814290d5: mov rdx, qword ptr [rbp - 0x340]
    rdx = v3571;

    // 0x1814290e4: add r13, qword ptr [rbp - 0x260]
    r13 = t188;

    // 0x1814290eb: adc rbx, qword ptr [rbp - 0x258]
    rbx = t189;

    // 0x1814290f2: mov rdx, rcx
    rdx = v14806;

    // 0x1814290f5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14224;

    // 0x181429100: add r13, r9
    r13 = t190;

    // 0x181429103: adc rbx, r8
    rbx = t191;

    // 0x181429106: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v14309;

    // 0x181429114: add r13, rax
    r13 = v14969;

    // 0x181429117: adc rbx, rsi
    rbx = t192;

    // 0x18142911a: add r13, r11
    r13 = v14998;

    // 0x18142911d: adc rbx, rdi
    rbx = t193;

    // 0x18142912e: mov rax, qword ptr [rbp - 0x338]
    rax = v3887;

    // 0x181429135: mov rcx, qword ptr [rbp - 0x230]
    rcx = v7372;

    // 0x18142913c: sub rax, rcx
    rax = v15052;

    // 0x181429144: add rax, rcx
    rax = v15054;

    // 0x1814291b9: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v3678;

    // 0x1814291ca: mov r13, qword ptr [rbp - 0x30]
    r13 = v7390;

    // 0x1814291ce: imul esi, r13d
    rsi = t194;

    // 0x1814291d2: add esi, eax
    rsi = t195;

    // 0x1814291d4: mov rcx, qword ptr [rbp - 0x188]
    rcx = v11734;

    // 0x1814291db: sub ecx, esi
    rcx = t196;

    // 0x1814291dd: mov edi, ecx
    rdi = t196;

    // 0x1814291df: mov r15, rcx
    r15 = v15228;

    // 0x1814291e2: imul edi, dword ptr [rbp - 0x44]
    rdi = t196;

    // 0x18142923b: sub r8d, esi
    r8 = t197;

    // 0x181429245: lea ebx, [rdi + r8]
    rbx = t196;

    // 0x18142924c: add ebx, esi
    rbx = t198;

    // 0x181429251: sub r9d, esi
    r9 = t199;

    // 0x181429254: sub r9d, edi
    r9 = t200;

    // 0x181429257: sub r9d, r8d
    r9 = t200;

    // 0x18142925a: mov r10, qword ptr [rbp - 0x38]
    r10 = v9309;

    // 0x181429262: add ebx, r15d
    rbx = t198;

    // 0x181429265: sub r9d, r15d
    r9 = t200;

    // 0x18142926d: sub esi, ebx
    rsi = t201;

    // 0x18142926f: mov r15, qword ptr [rbp - 0x60]
    r15 = v9447;

    // 0x181429277: add ebx, esi
    rbx = t198;

    // 0x181429279: sub r9d, esi
    r9 = t200;

    // 0x181429281: sub esi, ebx
    rsi = t202;

    // 0x18142928a: add ebx, esi
    rbx = t198;

    // 0x18142928c: sub r9d, esi
    r9 = t200;

    // 0x181429293: add r9d, ebx
    r9 = t198;

    // 0x181429296: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2812;

    // 0x1814292ac: imul edi, r13d
    rdi = t203;

    // 0x1814292b0: add edi, eax
    rdi = t204;

    // 0x1814292b2: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3717;

    // 0x1814292b9: lea r13, [rax + r14]
    r13 = 0x82b0c77f0ab37535;

    // 0x1814292cd: sub r8d, edi
    r8 = t205;

    // 0x1814292d4: imul r8d, r11d
    r8 = t205;

    // 0x1814292d8: add r8d, edi
    r8 = t206;

    // 0x1814292f3: sub ecx, r8d
    rcx = t207;

    // 0x1814292f6: imul ecx, r12d
    rcx = t207;

    // 0x1814292fa: lea ebx, [r8 + rcx]
    rbx = t208;

    // 0x1814292fe: neg r8d
    r8 = t209;

    // 0x181429308: mov rax, r10
    rax = v15411;

    // 0x18142930e: add ebx, ecx
    rbx = t208;

    // 0x18142931e: add ebx, ecx
    rbx = t208;

    // 0x18142933e: add ebx, r8d
    rbx = t208;

    // 0x181429348: add edx, ebx
    rdx = t208;

    // 0x18142934a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2812;

    // 0x18142936a: mov rcx, r8
    rcx = v15796;

    // 0x181429383: mov rbx, rax
    rbx = v15649;

    // 0x1814293e7: mov r12, r9
    r12 = v15758;

    // 0x1814293f0: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3678;

    // 0x1814293f7: mov rsi, qword ptr [rbp - 0x300]
    rsi = v7143;

    // 0x1814293fe: add rdx, rsi
    rdx = t210;

    // 0x181429401: sub rcx, rdx
    rcx = t211;

    // 0x181429404: mov rdi, rdx
    rdi = v16002;

    // 0x181429411: add rdx, rcx
    rdx = t212;

    // 0x181429414: mov r9, qword ptr [rbp - 0x50]
    r9 = v8184;

    // 0x181429418: mov rax, qword ptr [rbp - 0x178]
    rax = v9001;

    // 0x18142941f: or r9, rax
    r9 = 0x1;

    // 0x181429422: imul rdx, r9
    rdx = v16022;

    // 0x181429426: add rsi, rdx
    rsi = t213;

    // 0x181429433: sub rcx, rsi
    rcx = t214;

    // 0x18142943a: add rsi, rcx
    rsi = v16045;

    // 0x18142943d: mov r8, rsi
    r8 = v16067;

    // 0x18142944a: sub rsi, r8
    rsi = t215;

    // 0x18142944d: add rdx, rdi
    rdx = t216;

    // 0x181429450: add rdx, rcx
    rdx = v16087;

    // 0x18142945d: add rcx, rdx
    rcx = t217;

    // 0x181429460: mov r11, qword ptr [rbp - 0x110]
    r11 = v9629;

    // 0x18142946b: add rcx, rsi
    rcx = v16105;

    // 0x181429480: mov rdx, qword ptr [rbp - 0x2f8]
    rdx = v7834;

    // 0x18142949e: add rax, rcx
    rax = v16164;

    // 0x1814294b5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7390;

    // 0x1814294c3: imul r10, rdx
    r10 = t218;

    // 0x1814294d1: add rax, r10
    rax = t219;

    // 0x1814294d4: imul rax, qword ptr [rbp - 0x70]
    rax = v16212;

    // 0x1814294d9: sub r10, rax
    r10 = t220;

    // 0x1814294e6: add rcx, r10
    rcx = t221;

    // 0x1814294e9: imul rcx, r9
    rcx = v16234;

    // 0x1814294ed: sub r10, rcx
    r10 = t222;

    // 0x1814294fa: add rsi, r10
    rsi = t223;

    // 0x1814294fd: imul rsi, rbx
    rsi = 0x0;

    // 0x18142950b: imul rdx, rdi
    rdx = t224;

    // 0x18142950f: sub r10, rsi
    r10 = v16246;

    // 0x181429512: add rdi, r10
    rdi = t225;

    // 0x181429515: imul rdi, r15
    rdi = 0x0;

    // 0x181429519: sub r10, rdi
    r10 = v16274;

    // 0x181429526: add r8, r10
    r8 = t226;

    // 0x181429529: imul r8, r11
    r8 = 0x0;

    // 0x18142952d: sub r10, r8
    r10 = v16294;

    // 0x181429530: imul r10, qword ptr [rbp - 0x160]
    r10 = 0x0;

    // 0x181429538: add rdx, qword ptr [rbp - 0x1a0]
    rdx = t227;

    // 0x18142953f: add rdx, rax
    rdx = t228;

    // 0x181429542: add rdx, qword ptr [r12]
    rdx = t229;

    // 0x181429546: add rdx, rcx
    rdx = t230;

    // 0x181429549: add rdx, rsi
    rdx = v16352;

    // 0x18142954c: add rdx, rdi
    rdx = v16360;

    // 0x18142954f: add rdx, r8
    rdx = v16368;

    // 0x18142955c: add rax, rdx
    rax = t231;

    // 0x18142955f: add rax, r10
    rax = v16386;

    // 0x181429569: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x180408d88: mov rbp, qword ptr [r12 + 0x1b8]
    rbp = v16172;

    // 0x180408d90: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t232;

    // 0x180408d99: movups xmm1, xmmword ptr [r12 + 0x1a8]
    zmm1 = t233;

    // 0x1803d2358: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1803d235d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t234;
    *(uint8_t*)0x7fff001fee4e = t235;
    *(uint8_t*)0x7fff001fee4d = t236;
    *(uint8_t*)0x7fff001fee4c = t237;
    *(uint8_t*)0x7fff001fee4b = t238;
    *(uint8_t*)0x7fff001fee4a = t239;
    *(uint8_t*)0x7fff001fee49 = t240;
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
    *(uint8_t*)0x7fff001fee7f = t241;
    *(uint8_t*)0x7fff001fee7e = t242;
    *(uint8_t*)0x7fff001fee7d = t243;
    *(uint8_t*)0x7fff001fee7c = t244;
    *(uint8_t*)0x7fff001fee7b = t245;
    *(uint8_t*)0x7fff001fee7a = t246;
    *(uint8_t*)0x7fff001fee79 = t247;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001feebf = t255;
    *(uint8_t*)0x7fff001feebe = t256;
    *(uint8_t*)0x7fff001feebd = t257;
    *(uint8_t*)0x7fff001feebc = t258;
    *(uint8_t*)0x7fff001feebb = t259;
    *(uint8_t*)0x7fff001feeba = t260;
    *(uint8_t*)0x7fff001feeb9 = t261;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t262;
    *(uint8_t*)0x7fff001feec6 = t263;
    *(uint8_t*)0x7fff001feec5 = t264;
    *(uint8_t*)0x7fff001feec4 = t265;
    *(uint8_t*)0x7fff001feec3 = t266;
    *(uint8_t*)0x7fff001feec2 = t267;
    *(uint8_t*)0x7fff001feec1 = t268;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t269;
    *(uint8_t*)0x7fff001feee6 = t270;
    *(uint8_t*)0x7fff001feee5 = t271;
    *(uint8_t*)0x7fff001feee4 = t272;
    *(uint8_t*)0x7fff001feee3 = t273;
    *(uint8_t*)0x7fff001feee2 = t274;
    *(uint8_t*)0x7fff001feee1 = t275;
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
    *(uint8_t*)0x7fff001feeff = t276;
    *(uint8_t*)0x7fff001feefe = t277;
    *(uint8_t*)0x7fff001feefd = t278;
    *(uint8_t*)0x7fff001feefc = t279;
    *(uint8_t*)0x7fff001feefb = t280;
    *(uint8_t*)0x7fff001feefa = t281;
    *(uint8_t*)0x7fff001feef9 = t282;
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
    *(uint8_t*)0x7fff001fef0f = t283;
    *(uint8_t*)0x7fff001fef0e = t284;
    *(uint8_t*)0x7fff001fef0d = t285;
    *(uint8_t*)0x7fff001fef0c = t286;
    *(uint8_t*)0x7fff001fef0b = t287;
    *(uint8_t*)0x7fff001fef0a = t288;
    *(uint8_t*)0x7fff001fef09 = t289;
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
    *(uint8_t*)0x7fff001fef37 = t290;
    *(uint8_t*)0x7fff001fef36 = t291;
    *(uint8_t*)0x7fff001fef35 = t292;
    *(uint8_t*)0x7fff001fef34 = t293;
    *(uint8_t*)0x7fff001fef33 = t294;
    *(uint8_t*)0x7fff001fef32 = t295;
    *(uint8_t*)0x7fff001fef31 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef7f = t304;
    *(uint8_t*)0x7fff001fef7e = t305;
    *(uint8_t*)0x7fff001fef7d = t306;
    *(uint8_t*)0x7fff001fef7c = t307;
    *(uint8_t*)0x7fff001fef7b = t308;
    *(uint8_t*)0x7fff001fef7a = t309;
    *(uint8_t*)0x7fff001fef79 = t310;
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
    *(uint8_t*)0x7fff001fefbf = t311;
    *(uint8_t*)0x7fff001fefbe = t312;
    *(uint8_t*)0x7fff001fefbd = t313;
    *(uint8_t*)0x7fff001fefbc = t314;
    *(uint8_t*)0x7fff001fefbb = t315;
    *(uint8_t*)0x7fff001fefba = t316;
    *(uint8_t*)0x7fff001fefb9 = t317;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d2367: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18018aaa4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18018aab5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181426b56: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181426b88: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x181426b97: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x3ffc00;

    // 0x181426b9a: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xa0;

    // 0x181426bb5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2906;

    // 0x181426bbc: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181426be8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2909a7fd4c9f9105;

    // 0x181426bee: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2982;

    // 0x181426bfe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2909a7fd4c9f9106;

    // 0x181426c04: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3012;

    // 0x181426c26: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0xe0;
    *(uint8_t*)0x7fff001feb06 = 0x88;
    *(uint8_t*)0x7fff001feb05 = 0x83;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0xea;
    *(uint8_t*)0x7fff001feb02 = 0x55;
    *(uint8_t*)0x7fff001feb01 = 0x90;
    *(uint64_t*)0x7fff001feb00 = v3041;

    // 0x181426c2d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2963;

    // 0x181426c3e: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0xaf;
    *(uint8_t*)0x7fff001febd6 = 0xf2;
    *(uint8_t*)0x7fff001febd5 = 0x79;
    *(uint8_t*)0x7fff001febd4 = 0x27;
    *(uint8_t*)0x7fff001febd3 = 0x36;
    *(uint8_t*)0x7fff001febd2 = 0x55;
    *(uint8_t*)0x7fff001febd1 = 0xcd;
    *(uint64_t*)0x7fff001febd0 = v3072;

    // 0x181426c4e: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3093;

    // 0x181426c63: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3116;

    // 0x181426c74: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf0ff4ea26c930fba;

    // 0x181426ce2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe16c430351c933c9;

    // 0x181426ceb: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x181426cfe: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3112;

    // 0x181426d27: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v3240;

    // 0x181426d3b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x46816b80d4b18836;

    // 0x181426d7e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd6a7cc167980a6a;

    // 0x181426d84: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x181426d8a: mov dword ptr [rbp - 0x90], r9d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181426db1: mov dword ptr [rbp - 0x108], r9d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x181426dbb: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3549;

    // 0x181426dcc: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3571;

    // 0x181426e04: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3619;

    // 0x181426e18: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3642;

    // 0x181426e32: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2812;

    // 0x181426e39: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x82;
    *(uint8_t*)0x7fff001fec7e = 0xb0;
    *(uint8_t*)0x7fff001fec7d = 0xc7;
    *(uint8_t*)0x7fff001fec7c = 0x7d;
    *(uint8_t*)0x7fff001fec7b = 0x8a;
    *(uint8_t*)0x7fff001fec7a = 0xb3;
    *(uint8_t*)0x7fff001fec79 = 0xbe;
    *(uint64_t*)0x7fff001fec78 = v3678;

    // 0x181426e44: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t318;
    *(uint8_t*)0x7fff001fecfe = t319;
    *(uint8_t*)0x7fff001fecfd = t320;
    *(uint8_t*)0x7fff001fecfc = t321;
    *(uint8_t*)0x7fff001fecfb = t322;
    *(uint8_t*)0x7fff001fecfa = t323;
    *(uint8_t*)0x7fff001fecf9 = t324;
    *(uint64_t*)0x7fff001fecf8 = v3691;

    // 0x181426e4f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t325;
    *(uint8_t*)0x7fff001fed86 = t326;
    *(uint8_t*)0x7fff001fed85 = t327;
    *(uint8_t*)0x7fff001fed84 = t328;
    *(uint8_t*)0x7fff001fed83 = t329;
    *(uint8_t*)0x7fff001fed82 = t330;
    *(uint8_t*)0x7fff001fed81 = t331;
    *(uint64_t*)0x7fff001fed80 = v3704;

    // 0x181426e5a: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3717;

    // 0x181426e65: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t332;
    *(uint8_t*)0x7fff001fed7e = t333;
    *(uint8_t*)0x7fff001fed7d = t334;
    *(uint8_t*)0x7fff001fed7c = t335;
    *(uint8_t*)0x7fff001fed7b = t336;
    *(uint8_t*)0x7fff001fed7a = t337;
    *(uint8_t*)0x7fff001fed79 = t338;
    *(uint64_t*)0x7fff001fed78 = v3730;

    // 0x181426e73: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t339;
    *(uint8_t*)0x7fff001fed66 = t340;
    *(uint8_t*)0x7fff001fed65 = t341;
    *(uint8_t*)0x7fff001fed64 = t342;
    *(uint8_t*)0x7fff001fed63 = t343;
    *(uint8_t*)0x7fff001fed62 = t344;
    *(uint8_t*)0x7fff001fed61 = t345;
    *(uint64_t*)0x7fff001fed60 = v3743;

    // 0x181426e81: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3756;

    // 0x181426e8f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t346;
    *(uint8_t*)0x7fff001fee06 = t347;
    *(uint8_t*)0x7fff001fee05 = t348;
    *(uint8_t*)0x7fff001fee04 = t349;
    *(uint8_t*)0x7fff001fee03 = t350;
    *(uint8_t*)0x7fff001fee02 = t351;
    *(uint8_t*)0x7fff001fee01 = t352;
    *(uint64_t*)0x7fff001fee00 = v3769;

    // 0x181426e93: mov ecx, dword ptr [r11 + 0xb8]
    *(bytes<0>*)<sym> = t353;

    // 0x181426e9a: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t354;
    *(uint8_t*)0x7fff001feb0e = t355;
    *(uint8_t*)0x7fff001feb0d = t356;
    *(uint8_t*)0x7fff001feb0c = t357;
    *(uint8_t*)0x7fff001feb0b = t280;
    *(uint8_t*)0x7fff001feb0a = t281;
    *(uint8_t*)0x7fff001feb09 = t282;
    *(uint64_t*)0x7fff001feb08 = v3783;

    // 0x181426ea8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t358;
    *(uint8_t*)0x7fff001fed4e = t359;
    *(uint8_t*)0x7fff001fed4d = t360;
    *(uint8_t*)0x7fff001fed4c = t361;
    *(uint8_t*)0x7fff001fed4b = t362;
    *(uint8_t*)0x7fff001fed4a = t363;
    *(uint8_t*)0x7fff001fed49 = t364;
    *(uint64_t*)0x7fff001fed48 = v3796;

    // 0x181426eb6: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t365;
    *(uint8_t*)0x7fff001fecde = t366;
    *(uint8_t*)0x7fff001fecdd = t367;
    *(uint8_t*)0x7fff001fecdc = t368;
    *(uint8_t*)0x7fff001fecdb = t369;
    *(uint8_t*)0x7fff001fecda = t370;
    *(uint8_t*)0x7fff001fecd9 = t371;
    *(uint64_t*)0x7fff001fecd8 = v3809;

    // 0x181426ec4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t372;
    *(uint8_t*)0x7fff001fed46 = t373;
    *(uint8_t*)0x7fff001fed45 = t374;
    *(uint8_t*)0x7fff001fed44 = t375;
    *(uint8_t*)0x7fff001fed43 = t376;
    *(uint8_t*)0x7fff001fed42 = t377;
    *(uint8_t*)0x7fff001fed41 = t378;
    *(uint64_t*)0x7fff001fed40 = v3822;

    // 0x181426ed2: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t379;
    *(uint8_t*)0x7fff001feb2e = t380;
    *(uint8_t*)0x7fff001feb2d = t381;
    *(uint8_t*)0x7fff001feb2c = t382;
    *(uint8_t*)0x7fff001feb2b = t383;
    *(uint8_t*)0x7fff001feb2a = t384;
    *(uint8_t*)0x7fff001feb29 = t385;
    *(uint64_t*)0x7fff001feb28 = v3835;

    // 0x181426ee0: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t386;
    *(uint8_t*)0x7fff001fec86 = t387;
    *(uint8_t*)0x7fff001fec85 = t388;
    *(uint8_t*)0x7fff001fec84 = t389;
    *(uint8_t*)0x7fff001fec83 = t390;
    *(uint8_t*)0x7fff001fec82 = t391;
    *(uint8_t*)0x7fff001fec81 = t392;
    *(uint64_t*)0x7fff001fec80 = v3848;

    // 0x181426eee: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3861;

    // 0x181426efc: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3874;

    // 0x181426f0a: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3887;

    // 0x181426f1f: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3902;

    // 0x181426f26: movups xmmword ptr [r13 + r12], xmm0
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint128_t*)0x7fff001fead0 = 0xaff279273655cd0c;

    // 0x181426f30: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v3934;

    // 0x181426f4b: cmp edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xb0;

    // 0x181426f66: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181426fb4: mov word ptr [rdx + rcx], si
    *(uint16_t*)0x7fff001fead0 = 0xceec;

    // 0x181426fc1: cmp edx, 0x78
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x181426fd8: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x181427018: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fead0 = v4205;

    // 0x181427025: cmp ecx, 0x58
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x18142703a: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x181427064: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fead7 = t393;
    *(uint8_t*)0x7fff001fead6 = t394;
    *(uint8_t*)0x7fff001fead5 = t395;
    *(uint8_t*)0x7fff001fead4 = t396;
    *(uint8_t*)0x7fff001fead3 = t397;
    *(uint8_t*)0x7fff001fead2 = t398;
    *(uint8_t*)0x7fff001fead1 = t399;
    *(uint64_t*)0x7fff001fead0 = v4356;

    // 0x181427096: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4382;

    // 0x1814270ab: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4423;

    // 0x1814270cd: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4485;

    // 0x18142714e: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x181427168: mov dword ptr [rbp - 0x220], eax
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x18142717c: mov dword ptr [rbp - 0x1ec], edi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x181427188: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4608;

    // 0x18142718e: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x181427196: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1814271a0: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814271aa: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814271b4: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1814271cc: mov dword ptr [rbp - 0x1e0], esi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1814271d7: mov dword ptr [rbp - 0x1f4], edx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x18142724f: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4998;

    // 0x18142726a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181427270: mov byte ptr [rbp - 6], dl
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1814272ac: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814272b3: mov byte ptr [rbp - 7], sil
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1814272f1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181427309: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5205;

    // 0x1814273b1: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v5388;

    // 0x1814273d8: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1814273e9: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5290;

    // 0x1814273f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5365;

    // 0x1814273fc: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181427404: mov dword ptr [rbp - 0xe0], r9d
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x181427411: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181427427: mov dword ptr [rbp - 0x1cc], r14d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x181427433: mov dword ptr [rbp - 0x1c0], edx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1814274b8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5767;

    // 0x1814274c3: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x181427503: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5851;

    // 0x18142750e: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x181427550: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v5942;

    // 0x18142755f: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint32_t*)0x7fff001fed34 = 0x1;

    // 0x181427568: mov dword ptr [rbp - 0x228], eax
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x181427576: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5989;

    // 0x181427583: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v6002;

    // 0x18142762a: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181427636: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18142763b: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x181427646: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6207;

    // 0x18142764f: mov dword ptr [rbp - 0x1d4], ecx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x181427677: mov dword ptr [rbp - 0x21c], ecx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x18142767f: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6087;

    // 0x181427688: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x181427690: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814276b0: mov dword ptr [rbp - 0x1c4], esi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x181427736: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v6577;

    // 0x181427741: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181427781: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6661;

    // 0x18142778c: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1814277ce: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6752;

    // 0x1814277dd: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x1;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x1814277e6: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint32_t*)0x7fff001fec0c = 0x1;

    // 0x1814277f1: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6790;

    // 0x181427803: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6824;

    // 0x181427902: mov qword ptr [rbp - 0x300], r14
    *(uint8_t*)0x7fff001feb37 = t400;
    *(uint8_t*)0x7fff001feb36 = t401;
    *(uint8_t*)0x7fff001feb35 = t402;
    *(uint8_t*)0x7fff001feb34 = t403;
    *(uint8_t*)0x7fff001feb33 = t404;
    *(uint8_t*)0x7fff001feb32 = t405;
    *(uint8_t*)0x7fff001feb31 = t406;
    *(uint64_t*)0x7fff001feb30 = v7143;

    // 0x181427925: cmp r11, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x18142792c: mov r11d, esi
    *(bytes<0>*)<sym> = t408;

    // 0x18142792f: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = t409;
    *(uint32_t*)0x7fff001fec1c = t408;

    // 0x181427970: cmp r10, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x181427977: mov r14d, esi
    *(bytes<0>*)<sym> = t411;

    // 0x18142797a: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = t412;
    *(uint32_t*)0x7fff001fec18 = t411;

    // 0x1814279af: and edx, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x1814279bc: cmp r10, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x1814279e3: mov dword ptr [rbp - 0x210], ecx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = t415;
    *(uint32_t*)0x7fff001fec20 = t416;

    // 0x1814279e9: and edx, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x1814279eb: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v7390;

    // 0x181427a10: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7433;

    // 0x181427a1e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t425;
    *(uint8_t*)0x7fff001fed06 = t426;
    *(uint8_t*)0x7fff001fed05 = t427;
    *(uint8_t*)0x7fff001fed04 = t428;
    *(uint8_t*)0x7fff001fed03 = t429;
    *(uint8_t*)0x7fff001fed02 = t430;
    *(uint8_t*)0x7fff001fed01 = t431;
    *(uint64_t*)0x7fff001fed00 = v7450;

    // 0x181427a49: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181427a65: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181427a9a: cmp r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181427aaa: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v7654;

    // 0x181427b2f: mov qword ptr [rbp - 0x2f8], r11
    *(uint8_t*)0x7fff001feb3f = 0xf1;
    *(uint8_t*)0x7fff001feb3e = 0x4;
    *(uint8_t*)0x7fff001feb3d = 0x9e;
    *(uint8_t*)0x7fff001feb3c = 0x71;
    *(uint8_t*)0x7fff001feb3b = 0x34;
    *(uint8_t*)0x7fff001feb3a = 0x51;
    *(uint8_t*)0x7fff001feb39 = 0x50;
    *(uint64_t*)0x7fff001feb38 = v7834;

    // 0x181427b8a: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7941;

    // 0x181427b96: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint32_t*)0x7fff001fec24 = 0x1;

    // 0x181427ba6: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v7736;

    // 0x181427be6: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8057;

    // 0x181427bf2: mov dword ptr [rbp - 0x204], ecx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint32_t*)0x7fff001fec2c = 0x1;

    // 0x181427c34: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8146;

    // 0x181427c43: mov dword ptr [rbp - 0x208], edx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x1;
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x181427c4f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8184;

    // 0x181427c5b: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v8206;

    // 0x181427c78: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8247;

    // 0x181427c8a: mov qword ptr [rbp - 0x230], r14
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v7372;

    // 0x181427c91: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7504;

    // 0x181427c9d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181427cb4: mov dword ptr [rbp - 0x74], esi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x181427cbd: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x181427d43: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8545;

    // 0x181427d4d: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x1;
    *(uint32_t*)0x7fff001fec30 = 0x1;

    // 0x181427d91: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8639;

    // 0x181427d9e: mov dword ptr [rbp - 0x1fc], ecx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint32_t*)0x7fff001fec34 = 0x1;

    // 0x181427de4: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8742;

    // 0x181427dee: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x181427e53: mov dword ptr [rbp - 0x1dc], ecx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint32_t*)0x7fff001fec54 = 0x1;

    // 0x181427e5e: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181427e69: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8905;

    // 0x181427e7a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8927;

    // 0x181427e92: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8954;

    // 0x181427ea3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8976;

    // 0x181427eb0: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9001;

    // 0x181427ee8: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x1a;
    *(uint8_t*)0x7fff001febb6 = 0x81;
    *(uint8_t*)0x7fff001febb5 = 0x13;
    *(uint8_t*)0x7fff001febb4 = 0x5d;
    *(uint8_t*)0x7fff001febb3 = 0x42;
    *(uint8_t*)0x7fff001febb2 = 0x46;
    *(uint8_t*)0x7fff001febb1 = 0xf7;
    *(uint64_t*)0x7fff001febb0 = v9061;

    // 0x181427f32: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x51;
    *(uint8_t*)0x7fff001febbd = 0xfb;
    *(uint8_t*)0x7fff001febbc = 0x62;
    *(uint8_t*)0x7fff001febbb = 0x20;
    *(uint8_t*)0x7fff001febba = 0x12;
    *(uint8_t*)0x7fff001febb9 = 0xbe;
    *(uint64_t*)0x7fff001febb8 = v9148;

    // 0x181427f81: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x3;
    *(uint8_t*)0x7fff001febc6 = 0x4b;
    *(uint8_t*)0x7fff001febc5 = 0x27;
    *(uint8_t*)0x7fff001febc4 = 0x81;
    *(uint8_t*)0x7fff001febc3 = 0x5a;
    *(uint8_t*)0x7fff001febc2 = 0x73;
    *(uint8_t*)0x7fff001febc1 = 0xa7;
    *(uint64_t*)0x7fff001febc0 = v9244;

    // 0x181427fb6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9309;

    // 0x181427fc4: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x6;
    *(uint8_t*)0x7fff001feb46 = 0x67;
    *(uint8_t*)0x7fff001feb45 = 0x37;
    *(uint8_t*)0x7fff001feb44 = 0x61;
    *(uint8_t*)0x7fff001feb43 = 0x4b;
    *(uint8_t*)0x7fff001feb42 = 0x31;
    *(uint8_t*)0x7fff001feb41 = 0x72;
    *(uint64_t*)0x7fff001feb40 = v9340;

    // 0x181428014: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9447;

    // 0x181428080: mov qword ptr [rbp - 0x2d8], r15
    *(uint8_t*)0x7fff001feb5f = 0x72;
    *(uint8_t*)0x7fff001feb5e = 0xdb;
    *(uint8_t*)0x7fff001feb5d = 0xff;
    *(uint8_t*)0x7fff001feb5c = 0xac;
    *(uint8_t*)0x7fff001feb5b = 0x48;
    *(uint8_t*)0x7fff001feb5a = 0x65;
    *(uint8_t*)0x7fff001feb59 = 0x74;
    *(uint64_t*)0x7fff001feb58 = v9562;

    // 0x1814280d4: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9504;

    // 0x1814280e2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t432;
    *(uint8_t*)0x7fff001fed06 = t433;
    *(uint8_t*)0x7fff001fed05 = t434;
    *(uint8_t*)0x7fff001fed04 = t435;
    *(uint8_t*)0x7fff001fed03 = t436;
    *(uint8_t*)0x7fff001fed02 = t437;
    *(uint8_t*)0x7fff001fed01 = t438;
    *(uint64_t*)0x7fff001fed00 = v9706;

    // 0x181428146: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t439;
    *(uint8_t*)0x7fff001fecf6 = t440;
    *(uint8_t*)0x7fff001fecf5 = t441;
    *(uint8_t*)0x7fff001fecf4 = t442;
    *(uint8_t*)0x7fff001fecf3 = t443;
    *(uint8_t*)0x7fff001fecf2 = t444;
    *(uint8_t*)0x7fff001fecf1 = t445;
    *(uint64_t*)0x7fff001fecf0 = v9795;

    // 0x181428156: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x181428178: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x181428182: cmp eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428215: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142821c: mov byte ptr [rbp - 0x74], r12b
    *(uint8_t*)0x7fff001fedbc = 0x0;

    // 0x181428259: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142825f: mov byte ptr [rbp - 0x80], dl
    *(uint8_t*)0x7fff001fedb0 = 0x0;

    // 0x181428298: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142829f: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814282b1: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9629;

    // 0x1814282e2: mov dword ptr [rbp - 0x78], r13d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1814282ef: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x181428364: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10506;

    // 0x181428371: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10526;

    // 0x18142837f: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t446;
    *(uint8_t*)0x7fff001fed6e = t447;
    *(uint8_t*)0x7fff001fed6d = t448;
    *(uint8_t*)0x7fff001fed6c = t449;
    *(uint8_t*)0x7fff001fed6b = t450;
    *(uint8_t*)0x7fff001fed6a = t451;
    *(uint8_t*)0x7fff001fed69 = t452;
    *(uint64_t*)0x7fff001fed68 = v10548;

    // 0x1814283c2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t453;
    *(uint8_t*)0x7fff001fed7e = t454;
    *(uint8_t*)0x7fff001fed7d = t455;
    *(uint8_t*)0x7fff001fed7c = t456;
    *(uint8_t*)0x7fff001fed7b = t457;
    *(uint8_t*)0x7fff001fed7a = t458;
    *(uint8_t*)0x7fff001fed79 = t459;
    *(uint64_t*)0x7fff001fed78 = v10617;

    // 0x1814283e1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t460;
    *(uint8_t*)0x7fff001fecfe = t461;
    *(uint8_t*)0x7fff001fecfd = t462;
    *(uint8_t*)0x7fff001fecfc = t463;
    *(uint8_t*)0x7fff001fecfb = t464;
    *(uint8_t*)0x7fff001fecfa = t465;
    *(uint8_t*)0x7fff001fecf9 = t466;
    *(uint64_t*)0x7fff001fecf8 = v10648;

    // 0x181428419: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181428423: cmp ecx, dword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428489: cmp ecx, dword ptr [rbp - 0x1ec]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428522: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428562: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814285a3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814285e1: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1814285f0: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142863b: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181428645: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814286be: cmp r9d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1814286c8: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814286fd: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v11734;

    // 0x181428894: mov qword ptr [r8], r14
    *(uint8_t*)0x7fff001fee47 = t467;
    *(uint8_t*)0x7fff001fee46 = t468;
    *(uint8_t*)0x7fff001fee45 = t469;
    *(uint8_t*)0x7fff001fee44 = t470;
    *(uint8_t*)0x7fff001fee43 = t471;
    *(uint8_t*)0x7fff001fee42 = t472;
    *(uint8_t*)0x7fff001fee41 = t473;
    *(uint64_t*)0x7fff001fee40 = v12186;

    // 0x18142889e: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v12199;

    // 0x1814288a9: mov qword ptr [r8 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t481;
    *(uint8_t*)0x7fff001fee7e = t482;
    *(uint8_t*)0x7fff001fee7d = t483;
    *(uint8_t*)0x7fff001fee7c = t484;
    *(uint8_t*)0x7fff001fee7b = t485;
    *(uint8_t*)0x7fff001fee7a = t486;
    *(uint8_t*)0x7fff001fee79 = t487;
    *(uint64_t*)0x7fff001fee78 = v12212;

    // 0x1814288b4: mov qword ptr [r8 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v12225;

    // 0x1814288b8: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t495;
    *(uint8_t*)0x7fff001feec6 = t496;
    *(uint8_t*)0x7fff001feec5 = t497;
    *(uint8_t*)0x7fff001feec4 = t498;
    *(uint8_t*)0x7fff001feec3 = t499;
    *(uint8_t*)0x7fff001feec2 = t500;
    *(uint8_t*)0x7fff001feec1 = t501;
    *(uint64_t*)0x7fff001feec0 = v11993;

    // 0x1814288cc: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v12272;

    // 0x1814288d5: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1814288e0: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x1814288f9: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v12344;

    // 0x181428961: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t502;
    *(uint8_t*)0x7fff001fed1e = t503;
    *(uint8_t*)0x7fff001fed1d = t504;
    *(uint8_t*)0x7fff001fed1c = t505;
    *(uint8_t*)0x7fff001fed1b = t506;
    *(uint8_t*)0x7fff001fed1a = t507;
    *(uint8_t*)0x7fff001fed19 = t508;
    *(uint64_t*)0x7fff001fed18 = v12427;

    // 0x1814289cc: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xd4;
    *(uint8_t*)0x7fff001fecca = 0x31;
    *(uint8_t*)0x7fff001fecc9 = 0x61;
    *(uint64_t*)0x7fff001fecc8 = v12552;

    // 0x1814289d6: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t509;
    *(uint8_t*)0x7fff001fed4e = t510;
    *(uint8_t*)0x7fff001fed4d = t511;
    *(uint8_t*)0x7fff001fed4c = t512;
    *(uint8_t*)0x7fff001fed4b = t513;
    *(uint8_t*)0x7fff001fed4a = t514;
    *(uint8_t*)0x7fff001fed49 = t515;
    *(uint64_t*)0x7fff001fed48 = v12572;

    // 0x1814289e7: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t516;
    *(uint8_t*)0x7fff001fed6e = t517;
    *(uint8_t*)0x7fff001fed6d = t518;
    *(uint8_t*)0x7fff001fed6c = t519;
    *(uint8_t*)0x7fff001fed6b = t520;
    *(uint8_t*)0x7fff001fed6a = t521;
    *(uint8_t*)0x7fff001fed69 = t522;
    *(uint64_t*)0x7fff001fed68 = v12593;

    // 0x1814289f2: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t523;
    *(uint8_t*)0x7fff001fed76 = t524;
    *(uint8_t*)0x7fff001fed75 = t525;
    *(uint8_t*)0x7fff001fed74 = t526;
    *(uint8_t*)0x7fff001fed73 = t527;
    *(uint8_t*)0x7fff001fed72 = t528;
    *(uint8_t*)0x7fff001fed71 = t529;
    *(uint64_t*)0x7fff001fed70 = v12612;

    // 0x1814289fc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t530;
    *(uint8_t*)0x7fff001fed46 = t531;
    *(uint8_t*)0x7fff001fed45 = t532;
    *(uint8_t*)0x7fff001fed44 = t533;
    *(uint8_t*)0x7fff001fed43 = t534;
    *(uint8_t*)0x7fff001fed42 = t535;
    *(uint8_t*)0x7fff001fed41 = t536;
    *(uint64_t*)0x7fff001fed40 = v12627;

    // 0x181428a11: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0xffffffff;

    // 0x181428a1b: mov dword ptr [rbp - 0x158], r11d
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x3;

    // 0x181428a2c: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181428a6e: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3;
    *(uint8_t*)0x7fff001feda8 = 0xff;
    *(uint32_t*)0x7fff001feda8 = 0x3ff;

    // 0x181428a89: mov dword ptr [rbp - 0x148], edx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x181428a96: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x3;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint32_t*)0x7fff001feda4 = 0x3ff;

    // 0x181428aa2: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x181428ac7: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint32_t*)0x7fff001fed58 = 0xfff;

    // 0x181428ad8: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3;
    *(uint32_t*)0x7fff001fed78 = 0x3ff;

    // 0x181428afb: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428b0b: mov qword ptr [r8 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12975;

    // 0x181428b2f: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428b40: mov qword ptr [rcx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t537;
    *(uint8_t*)0x7fff001fef0e = t538;
    *(uint8_t*)0x7fff001fef0d = t539;
    *(uint8_t*)0x7fff001fef0c = t540;
    *(uint8_t*)0x7fff001fef0b = t541;
    *(uint8_t*)0x7fff001fef0a = t542;
    *(uint8_t*)0x7fff001fef09 = t543;
    *(uint64_t*)0x7fff001fef08 = v13071;

    // 0x181428b57: mov dword ptr [rbp - 0xe8], r13d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x181428b69: cmp r13d, dword ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428b7c: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t544;
    *(uint8_t*)0x7fff001fef36 = t545;
    *(uint8_t*)0x7fff001fef35 = t546;
    *(uint8_t*)0x7fff001fef34 = t547;
    *(uint8_t*)0x7fff001fef33 = t548;
    *(uint8_t*)0x7fff001fef32 = t549;
    *(uint8_t*)0x7fff001fef31 = t550;
    *(uint64_t*)0x7fff001fef30 = v13156;

    // 0x181428bb3: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x181428c2f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428c4e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428c6c: cmp eax, dword ptr [rbp - 0x21c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181428d0a: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v13722;

    // 0x181428d75: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13881;

    // 0x181428d8e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13911;

    // 0x181428de5: add esi, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x181428de8: add esi, 0xcb4b6ae8
    *(bytes<0>*)<sym> = t559;

    // 0x181428dfa: add edi, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x181428dfd: add edi, 0xae1e82c2
    *(bytes<0>*)<sym> = t561;

    // 0x181428e7a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t562;
    *(uint8_t*)0x7fff001fedf6 = t563;
    *(uint8_t*)0x7fff001fedf5 = t564;
    *(uint8_t*)0x7fff001fedf4 = t565;
    *(uint8_t*)0x7fff001fedf3 = t566;
    *(uint8_t*)0x7fff001fedf2 = t567;
    *(uint8_t*)0x7fff001fedf1 = t568;
    *(uint64_t*)0x7fff001fedf0 = v14224;

    // 0x181428e9d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14275;

    // 0x181428eb9: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t569;
    *(uint8_t*)0x7fff001fec86 = t570;
    *(uint8_t*)0x7fff001fec85 = t571;
    *(uint8_t*)0x7fff001fec84 = t572;
    *(uint8_t*)0x7fff001fec83 = t573;
    *(uint8_t*)0x7fff001fec82 = t574;
    *(uint8_t*)0x7fff001fec81 = t575;
    *(uint64_t*)0x7fff001fec80 = v14309;

    // 0x181428f04: mov eax, dword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = t416;

    // 0x181428f10: movzx r13d, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x181428f14: and r13d, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t578;

    // 0x181428f28: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14414;

    // 0x181428f6e: mov qword ptr [rax + 0x138], r15
    *(uint8_t*)0x7fff001fef7f = t579;
    *(uint8_t*)0x7fff001fef7e = t580;
    *(uint8_t*)0x7fff001fef7d = t581;
    *(uint8_t*)0x7fff001fef7c = t582;
    *(uint8_t*)0x7fff001fef7b = t583;
    *(uint8_t*)0x7fff001fef7a = t584;
    *(uint8_t*)0x7fff001fef79 = t585;
    *(uint64_t*)0x7fff001fef78 = v13869;

    // 0x181428f92: mov dword ptr [rbp - 0x98], r14d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x181428fa7: mov dword ptr [rbp - 0x44], r8d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x181429085: mov qword ptr [rcx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14808;

    // 0x1814290c2: mov qword ptr [rcx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14883;

    // 0x1814290f9: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t586;
    *(uint8_t*)0x7fff001fefb6 = t587;
    *(uint8_t*)0x7fff001fefb5 = t588;
    *(uint8_t*)0x7fff001fefb4 = t589;
    *(uint8_t*)0x7fff001fefb3 = t590;
    *(uint8_t*)0x7fff001fefb2 = t591;
    *(uint8_t*)0x7fff001fefb1 = t592;
    *(uint64_t*)0x7fff001fefb0 = v14956;

    // 0x18142910d: mov qword ptr [rdx + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t593;
    *(uint8_t*)0x7fff001fefbe = t594;
    *(uint8_t*)0x7fff001fefbd = t595;
    *(uint8_t*)0x7fff001fefbc = t596;
    *(uint8_t*)0x7fff001fefbb = t597;
    *(uint8_t*)0x7fff001fefba = t598;
    *(uint8_t*)0x7fff001fefb9 = t599;
    *(uint64_t*)0x7fff001fefb8 = v14985;

    // 0x181429120: mov qword ptr [rdx + 0x180], r13
    *(uint8_t*)0x7fff001fefc7 = t600;
    *(uint8_t*)0x7fff001fefc6 = t601;
    *(uint8_t*)0x7fff001fefc5 = t602;
    *(uint8_t*)0x7fff001fefc4 = t603;
    *(uint8_t*)0x7fff001fefc3 = t604;
    *(uint8_t*)0x7fff001fefc2 = t605;
    *(uint8_t*)0x7fff001fefc1 = t606;
    *(uint64_t*)0x7fff001fefc0 = v15014;

    // 0x181429127: mov qword ptr [rdx + 0x188], rbx
    *(uint8_t*)0x7fff001fefcf = t607;
    *(uint8_t*)0x7fff001fefce = t608;
    *(uint8_t*)0x7fff001fefcd = t609;
    *(uint8_t*)0x7fff001fefcc = t610;
    *(uint8_t*)0x7fff001fefcb = t611;
    *(uint8_t*)0x7fff001fefca = t612;
    *(uint8_t*)0x7fff001fefc9 = t613;
    *(uint64_t*)0x7fff001fefc8 = v15022;

    // 0x181429147: mov qword ptr [rdx + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v15068;

    // 0x1814291ce: imul esi, r13d
    *(bytes<0>*)<sym> = t614;

    // 0x1814291d2: add esi, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1814291db: sub ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1814291fd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v15261;

    // 0x181429201: adc qword ptr [rbp - 0x18], -1
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = 0x0;

    // 0x181429220: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18142923b: sub r8d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x18142924c: add ebx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x181429251: sub r9d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x181429254: sub r9d, edi
    *(bytes<0>*)<sym> = t619;

    // 0x18142926d: sub esi, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x181429281: sub esi, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x18142929a: mov dword ptr [rsi + 0x198], r9d
    *(uint8_t*)0x7fff001fefdb = t622;
    *(uint8_t*)0x7fff001fefda = t623;
    *(uint8_t*)0x7fff001fefd9 = t624;
    *(uint32_t*)0x7fff001fefd8 = v15374;

    // 0x1814292ac: imul edi, r13d
    *(bytes<0>*)<sym> = t625;

    // 0x1814292b0: add edi, eax
    *(bytes<0>*)<sym> = t626;

    // 0x1814292cd: sub r8d, edi
    *(bytes<0>*)<sym> = t627;

    // 0x1814292d8: add r8d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x1814292f3: sub ecx, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x1814292fa: lea ebx, [r8 + rcx]
    *(bytes<0>*)<sym> = t630;

    // 0x1814292fe: neg r8d
    *(bytes<0>*)<sym> = t629;

    // 0x18142934e: mov dword ptr [r9 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint32_t*)0x7fff001fefdc = v15627;

    // 0x1814293ab: mov dword ptr [r9 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x0;
    *(uint32_t*)0x7fff001fefe0 = 0x0;

    // 0x1814293e0: mov dword ptr [r9 + 0x1a4], ecx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint32_t*)0x7fff001fefe4 = 0x0;

    // 0x18142946e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t635;
    *(uint8_t*)0x7fff001fefee = t636;
    *(uint8_t*)0x7fff001fefed = t637;
    *(uint8_t*)0x7fff001fefec = t638;
    *(uint8_t*)0x7fff001fefeb = t639;
    *(uint8_t*)0x7fff001fefea = t640;
    *(uint8_t*)0x7fff001fefe9 = t641;
    *(uint64_t*)0x7fff001fefe8 = v16119;

    // 0x1814294a1: mov qword ptr [r12 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x1814294ad: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = v16172;

    // 0x180408d90: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t642;

    // 0x180408d99: movups xmm1, xmmword ptr [r12 + 0x1a8]
    *(bytes<0>*)<sym> = t643;
```
