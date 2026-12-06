# Devirtualized pseudocode — chain driver_140459310

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140459310` |
| seed | `0x8cffbd13563b302b` |
| insns_emulated | `3762` |
| expected_insns | `1040` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c81` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1064 |
| raw mem_writes | 6264 |
| stmts after lifting | 2204 |
| constant-only writes before fold | 1189 |
| constant-only writes after fold  | 1189 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 679 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c83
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
    t9 = zext<?>(v4463)
   t10 = (v4822 ^ v4818)
   t11 = (v4824 * v4818)
   t12 = (v4835 >> 0x3c)
   t13 = (v4844 >> 0x20)
   t14 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t15 = (v4853 ^ v4831)
   t16 = (v4869 ^ v4867)
   t17 = (v4871 * v4867)
   t18 = (v4882 >> 0x3c)
   t19 = (v4891 >> 0x20)
   t20 = (v4893 >> (zext<64>(extract<7:0>(v4884)) & 0x3f))
   t21 = (v4860 * v4818)
   t22 = (v4900 ^ v4878)
   t23 = (v4911 * v4867)
   t24 = (v4924 ^ v4922)
   t25 = (v4926 * v4922)
   t26 = (v4937 >> 0x3c)
   t27 = (v4946 >> 0x20)
   t28 = (v4948 >> (zext<64>(extract<7:0>(v4939)) & 0x3f))
   t29 = (v4955 ^ v4933)
   t30 = (v4962 * v4922)
   t31 = (v4969 ^ v4907)
   t32 = (v4980 ^ v4973)
   t33 = (v4991 ^ v4989)
   t34 = (v4993 * v4989)
   t35 = (v5004 >> 0x3c)
   t36 = (v5013 >> 0x20)
   t37 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t38 = (v5022 ^ v5000)
   t39 = (v5029 * v4989)
   t40 = (v5036 ^ v4907)
   t41 = (v5047 ^ v5040)
   t42 = (v4918 ^ v4907)
   t43 = (v5074 + v5056)
   t44 = (v5049 | v4982)
   t45 = concat(0x0, ((v5096 == 1) ? 0x1 : 0x0))
   t46 = (v5102 ^ v5100)
   t47 = (v5104 * v5100)
   t48 = (v5115 >> 0x3c)
   t49 = (v5124 >> 0x20)
   t50 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t51 = (v5133 ^ v5111)
   t52 = (v5140 * v5100)
   t53 = (v5147 ^ v4907)
   t54 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v5172)
   t56 = (v5195 ^ v5193)
   t57 = (v5197 * v5193)
   t58 = (v5208 >> 0x3c)
   t59 = (v5217 >> 0x20)
   t60 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t61 = (v5226 ^ v5204)
   t62 = (v5242 ^ v5240)
   t63 = (v5244 * v5240)
   t64 = (v5255 >> 0x3c)
   t65 = (v5264 >> 0x20)
   t66 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t67 = (v5233 * v5193)
   t68 = (v5273 ^ v5251)
   t69 = (v5284 * v5240)
   t70 = (v5291 ^ v5280)
   t71 = (v5304 ^ v5302)
   t72 = (v5306 * v5302)
   t73 = (v5317 >> 0x3c)
   t74 = (v5326 >> 0x20)
   t75 = (v5328 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
   t76 = (v5342 ^ v5295)
   t77 = (v5335 ^ v5313)
   t78 = (v5351 * v5302)
   t79 = (v5358 ^ v5280)
   t80 = (v5369 ^ v5362)
   t81 = (v5371 | v5344)
   t82 = (v5387 ^ v5385)
   t83 = (v5389 * v5385)
   t84 = (v5400 >> 0x3c)
   t85 = (v5409 >> 0x20)
   t86 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t87 = (v5418 ^ v5396)
   t88 = (v5425 * v5385)
   t89 = (v5432 ^ v5280)
   t90 = (v5443 ^ v5436)
   t91 = (v5076 * v5180)
   t92 = (v5491 - v5452)
   t93 = (v5445 | v5378)
   t94 = concat(0x0, ((v5510 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5516)
   t96 = (v5537 ^ v5535)
   t97 = (v5539 * v5535)
   t98 = (v5550 >> 0x3c)
   t99 = (v5559 >> 0x20)
  t100 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
  t101 = (v5568 ^ v5546)
  t102 = (v5575 * v5535)
  t103 = (v5582 ^ v5280)
  t104 = (v5501 + v5452)
  t105 = (v5586 - v5593)
  t106 = (v5609 + v5601)
  t107 = (v5611 * v5517)
  t108 = (v5619 + v5593)
  t109 = (v5914 - v5665)
  t110 = (v5937 + v5665)
  t111 = (v5981 - v5979)
  t112 = -(v5979)
  t113 = (v5983 + 0x91a80)
  t114 = (v6019 + v6011)
  t115 = zext<?>(v6405)
  t116 = zext<?>(v6415)
  t117 = zext<?>(v6425)
  t118 = zext<?>(v6442)
  t119 = zext<?>(v6460)
  t120 = (v6470 * v6452)
  t121 = (v6538 - v5665)
  t122 = (v6545 - v5937)
  t123 = (v6577 + v6569)
  t124 = (v5665 + v2792)
  t125 = (v6587 + v5937)
  t126 = (v6619 + v6611)
  t127 = (v6691 - v6689)
  t128 = (v6693 - v6682)
  t129 = (v6709 + v6701)
  t130 = (v6719 * v6403)
  t131 = (v6682 + v6721)
  t132 = (v6727 - v6736)
  t133 = (v6746 + v6738)
  t134 = (v6721 + v6758)
  t135 = (v6711 - v6762)
  t136 = (v6778 * v6413)
  t137 = (v6788 - v6736)
  t138 = (v6795 - v6758)
  t139 = (v6803 - v6782)
  t140 = (v6819 + v6811)
  t141 = (v6831 - v6736)
  t142 = (v6838 - v6758)
  t143 = (v6846 - v6782)
  t144 = (v6782 + v6854)
  t145 = (v6858 - v6854)
  t146 = (v6770 - v6866)
  t147 = (v6900 + v6892)
  t148 = (v6910 + v6762)
  t149 = (v6918 + v6866)
  t150 = (v6970 + v6962)
  t151 = (v7027 - v7020)
  t152 = (v7037 + v7029)
  t153 = (v7047 * v7049)
  t154 = (v7020 + v7051)
  t155 = (v7057 - v7066)
  t156 = (v7082 + v7074)
  t157 = (v7051 + v7092)
  t158 = (v7039 - v7096)
  t159 = (v7112 * v6780)
  t160 = (v7120 - v7066)
  t161 = (v7127 - v7092)
  t162 = (v7135 - v7114)
  t163 = (v7151 + v7143)
  t164 = (v7163 - v7066)
  t165 = (v7176 - v7092)
  t166 = (v7184 - v7114)
  t167 = (v7114 + v7172)
  t168 = (v7192 - v7172)
  t169 = (v7104 - v7200)
  t170 = (v7238 + v7230)
  t171 = (v7092 + v7066)
  t172 = (v7248 + v7200)
  t173 = (v7302 + v7294)
  t174 = (v7359 * v7049)
  t175 = (v7367 - v7361)
  t176 = (v7385 - v7361)
  t177 = (v7397 - v7361)
  t178 = (v7361 + v7377)
  t179 = (v7387 - v7377)
  t180 = (v7399 - v7377)
  t181 = (v7351 - v7407)
  t182 = (v7439 * v7441)
  t183 = (v7415 - v7443)
  t184 = (v7423 - v7443)
  t185 = (v7443 + v7455)
  t186 = (v7459 - v7455)
  t187 = (v7431 - v7467)
  t188 = (v7407 + v7491)
  t189 = (v7493 + v7467)
  t190 = (v7582 - v7339)
  t191 = (v7584 + v7592)
  t192 = (v7602 * v7604)
  t193 = (v7365 - v7606)
  t194 = (v7622 - v7606)
  t195 = (v7395 - v7606)
  t196 = (v7606 + v7618)
  t197 = (v7642 - v7618)
  t198 = (v7632 - v7618)
  t199 = (v7594 - v7640)
  t200 = (v7668 * v7441)
  t201 = (v7644 - v7672)
  t202 = (v7652 - v7672)
  t203 = (v7672 + v7686)
  t204 = (v7690 - v7686)
  t205 = (v7716 + v7640)
  t206 = (v7660 - v7698)
  t207 = (v7718 + v7698)
  t208 = (v7744 * v7604)
  t209 = (v7746 + v7750)
  t210 = (v7746 - v7754)
  t211 = (v7766 + v7758)
  t212 = (v7768 * v7670)
  t213 = (v7758 - v7776)
  t214 = (v7788 + v7780)
  t215 = (v7802 - v7804)
  t216 = (v7742 * v7820)
  t217 = (v7780 - v7798)
  t218 = (v7820 + v7826)
  t219 = (v7804 + v2792)
  t220 = (v7933 + v7925)
  t221 = (v7970 + v7962)
  t222 = (v7984 + v7992)
  t223 = (v7822 + v2844)
  t224 = (v8006 + v7754)
  t225 = (v8014 + v7776)
  t226 = (v8022 + v7798)
  t227 = (v8054 + v6635)
  t228 = (v8070 + v8062)
  t229 = (v8317 * v8315)
  t230 = (v8323 >> 0x20)
  t231 = (v8332 >> 0x3c)
  t232 = (v8325 >> (zext<64>(extract<7:0>(v8334)) & 0x3f))
  t233 = (v8341 ^ v8319)
  t234 = (v8348 * v8315)
  t235 = (v8355 ^ v8309)
  t236 = (v8366 * v8359)
  t237 = (v8372 ^ v8368)
  t238 = (v8374 * v8307)
  t239 = (v8385 * v8359)
  t240 = -(v8387)
  t241 = (v8403 * v8359)
  t242 = -(v8405)
  t243 = (v8421 * v8359)
  t244 = (v8427 ^ v8309)
  t245 = (v8429 ^ v8423)
  t246 = (v8311 * v8359)
  t247 = (v8463 - v8459)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2805)
  t333 = extract<55:48>(v2805)
  t334 = extract<47:40>(v2805)
  t335 = extract<39:32>(v2805)
  t336 = extract<31:24>(v2805)
  t337 = extract<23:16>(v2805)
  t338 = extract<15:8>(v2805)
  t339 = extract<63:56>(v2818)
  t340 = extract<55:48>(v2818)
  t341 = extract<47:40>(v2818)
  t342 = extract<39:32>(v2818)
  t343 = extract<31:24>(v2818)
  t344 = extract<23:16>(v2818)
  t345 = extract<15:8>(v2818)
  t346 = extract<63:56>(v2831)
  t347 = extract<55:48>(v2831)
  t348 = extract<47:40>(v2831)
  t349 = extract<39:32>(v2831)
  t350 = extract<31:24>(v2831)
  t351 = extract<23:16>(v2831)
  t352 = extract<15:8>(v2831)
  t353 = extract<63:56>(v3006)
  t354 = extract<55:48>(v3006)
  t355 = extract<47:40>(v3006)
  t356 = extract<39:32>(v3006)
  t357 = extract<31:24>(v3006)
  t358 = extract<23:16>(v3006)
  t359 = extract<15:8>(v3006)
  t360 = extract<63:56>(v3032)
  t361 = extract<55:48>(v3032)
  t362 = extract<47:40>(v3032)
  t363 = extract<39:32>(v3032)
  t364 = extract<31:24>(v3032)
  t365 = extract<23:16>(v3032)
  t366 = extract<15:8>(v3032)
  t367 = extract<31:0>(v2059)
  t368 = extract<63:56>(v3048)
  t369 = extract<55:48>(v3048)
  t370 = extract<47:40>(v3048)
  t371 = extract<39:32>(v3048)
  t372 = extract<31:24>(v3048)
  t373 = extract<23:16>(v3048)
  t374 = extract<15:8>(v3048)
  t375 = extract<63:56>(v3550)
  t376 = extract<55:48>(v3550)
  t377 = extract<47:40>(v3550)
  t378 = extract<39:32>(v3550)
  t379 = extract<31:24>(v3550)
  t380 = extract<23:16>(v3550)
  t381 = extract<15:8>(v3550)
  t382 = (v3045 - 0x2b9178dd)
  t383 = (v4351 + 0xe293ff97)
  t384 = (0xcba3158f - v4360)
  t385 = (v4360 + 0x2b9178dd)
  t386 = (v4392 + 0xeb71c0ab)
  t387 = -(v4418)
  t388 = (v4409 + v4418)
  t389 = (v4442 + 0x1d6c0069)
  t390 = extract<31:24>(v4463)
  t391 = extract<23:16>(v4463)
  t392 = extract<15:8>(v4463)
  t393 = extract<7:0>(v4463)
  t394 = extract<63:56>(v5056)
  t395 = extract<55:48>(v5056)
  t396 = extract<47:40>(v5056)
  t397 = extract<39:32>(v5056)
  t398 = extract<31:24>(v5056)
  t399 = extract<23:16>(v5056)
  t400 = extract<15:8>(v5056)
  t401 = (v5151 - v5158)
  t402 = (extract<31:0>(v5170) & extract<31:0>(v5098))
  t403 = extract<63:56>(v5173)
  t404 = extract<55:48>(v5173)
  t405 = extract<47:40>(v5173)
  t406 = extract<39:32>(v5173)
  t407 = extract<31:24>(v5172)
  t408 = extract<23:16>(v5172)
  t409 = extract<15:8>(v5172)
  t410 = (extract<31:0>(v5514) & 0x1)
  t411 = extract<63:56>(v5517)
  t412 = extract<55:48>(v5517)
  t413 = extract<47:40>(v5517)
  t414 = extract<39:32>(v5517)
  t415 = extract<31:24>(v5516)
  t416 = extract<23:16>(v5516)
  t417 = extract<15:8>(v5516)
  t418 = (0x96 & v5172)
  t419 = (v6405 | v5516)
  t420 = (0x96 & v6415)
  t421 = (0x97 & v6425)
  t422 = (v6442 & 0x1)
  t423 = extract<63:56>(v6635)
  t424 = extract<55:48>(v6635)
  t425 = extract<47:40>(v6635)
  t426 = extract<39:32>(v6635)
  t427 = extract<31:24>(v6635)
  t428 = extract<23:16>(v6635)
  t429 = extract<15:8>(v6635)
  t430 = extract<63:56>(v6481)
  t431 = extract<55:48>(v6481)
  t432 = extract<47:40>(v6481)
  t433 = extract<39:32>(v6481)
  t434 = extract<31:24>(v6481)
  t435 = extract<23:16>(v6481)
  t436 = extract<15:8>(v6481)
  t437 = extract<63:56>(v6995)
  t438 = extract<55:48>(v6995)
  t439 = extract<47:40>(v6995)
  t440 = extract<39:32>(v6995)
  t441 = extract<31:24>(v6995)
  t442 = extract<23:16>(v6995)
  t443 = extract<15:8>(v6995)
  t444 = extract<63:56>(v7316)
  t445 = extract<55:48>(v7316)
  t446 = extract<47:40>(v7316)
  t447 = extract<39:32>(v7316)
  t448 = extract<31:24>(v7316)
  t449 = extract<23:16>(v7316)
  t450 = extract<15:8>(v7316)
  t451 = extract<63:56>(v7563)
  t452 = extract<55:48>(v7563)
  t453 = extract<47:40>(v7563)
  t454 = extract<39:32>(v7563)
  t455 = extract<31:24>(v7563)
  t456 = extract<23:16>(v7563)
  t457 = extract<15:8>(v7563)
  t458 = extract<63:56>(v7904)
  t459 = extract<55:48>(v7904)
  t460 = extract<47:40>(v7904)
  t461 = extract<39:32>(v7904)
  t462 = extract<31:24>(v7904)
  t463 = extract<23:16>(v7904)
  t464 = extract<15:8>(v7904)
  t465 = extract<63:56>(v7943)
  t466 = extract<55:48>(v7943)
  t467 = extract<47:40>(v7943)
  t468 = extract<39:32>(v7943)
  t469 = extract<31:24>(v7943)
  t470 = extract<23:16>(v7943)
  t471 = extract<15:8>(v7943)
  t472 = extract<63:56>(v8144)
  t473 = extract<55:48>(v8144)
  t474 = extract<47:40>(v8144)
  t475 = extract<39:32>(v8144)
  t476 = extract<31:24>(v8144)
  t477 = extract<23:16>(v8144)
  t478 = extract<15:8>(v8144)
  t479 = extract<63:56>(v8120)
  t480 = extract<55:48>(v8120)
  t481 = extract<47:40>(v8120)
  t482 = extract<39:32>(v8120)
  t483 = extract<31:24>(v8120)
  t484 = extract<23:16>(v8120)
  t485 = extract<15:8>(v8120)
  t486 = extract<63:56>(v8142)
  t487 = extract<55:48>(v8142)
  t488 = extract<47:40>(v8142)
  t489 = extract<39:32>(v8142)
  t490 = extract<31:24>(v8142)
  t491 = extract<23:16>(v8142)
  t492 = extract<15:8>(v8142)
  t493 = extract<63:56>(v8128)
  t494 = extract<55:48>(v8128)
  t495 = extract<47:40>(v8128)
  t496 = extract<39:32>(v8128)
  t497 = extract<31:24>(v8128)
  t498 = extract<23:16>(v8128)
  t499 = extract<15:8>(v8128)
  t500 = extract<63:56>(v8160)
  t501 = extract<55:48>(v8160)
  t502 = extract<47:40>(v8160)
  t503 = extract<39:32>(v8160)
  t504 = extract<31:24>(v8160)
  t505 = extract<23:16>(v8160)
  t506 = extract<15:8>(v8160)
  t507 = extract<63:56>(v8150)
  t508 = extract<55:48>(v8150)
  t509 = extract<47:40>(v8150)
  t510 = extract<39:32>(v8150)
  t511 = extract<31:24>(v8150)
  t512 = extract<23:16>(v8150)
  t513 = extract<15:8>(v8150)
  t514 = extract<63:56>(v8158)
  t515 = extract<55:48>(v8158)
  t516 = extract<47:40>(v8158)
  t517 = extract<39:32>(v8158)
  t518 = extract<31:24>(v8158)
  t519 = extract<23:16>(v8158)
  t520 = extract<15:8>(v8158)
  t521 = extract<63:56>(v8164)
  t522 = extract<55:48>(v8164)
  t523 = extract<47:40>(v8164)
  t524 = extract<39:32>(v8164)
  t525 = extract<31:24>(v8164)
  t526 = extract<23:16>(v8164)
  t527 = extract<15:8>(v8164)
  t528 = extract<7:0>(v8465)
  t529 = (0x2 * extract<7:0>(v8465))
  t530 = (0x3 * extract<7:0>(v8465))
  t531 = (0x4 * extract<7:0>(v8465))
  t532 = (0x5 * extract<7:0>(v8465))
  t533 = (0x6 * extract<7:0>(v8465))
  t534 = (0x7 * extract<7:0>(v8465))
  t535 = (0x8 * extract<7:0>(v8465))
  t536 = (0x9 * extract<7:0>(v8465))
  t537 = (0xa * extract<7:0>(v8465))
  t538 = (0xb * extract<7:0>(v8465))
  t539 = (0xc * extract<7:0>(v8465))
  t540 = (0xd * extract<7:0>(v8465))
  t541 = (0xe * extract<7:0>(v8465))
  t542 = (0xf * extract<7:0>(v8465))
  t543 = (0x10 * extract<7:0>(v8465))
  t544 = (0x11 * extract<7:0>(v8465))
  t545 = (0x12 * extract<7:0>(v8465))
  t546 = (0x13 * extract<7:0>(v8465))
  t547 = (0x14 * extract<7:0>(v8465))
  t548 = (0x15 * extract<7:0>(v8465))
  t549 = (0x16 * extract<7:0>(v8465))
  t550 = (0x17 * extract<7:0>(v8465))
  t551 = (0x18 * extract<7:0>(v8465))
  t552 = (0x19 * extract<7:0>(v8465))
  t553 = (0x1a * extract<7:0>(v8465))
  t554 = (0x1b * extract<7:0>(v8465))
  t555 = (0x1c * extract<7:0>(v8465))
  t556 = (0x1d * extract<7:0>(v8465))
  t557 = (0x1e * extract<7:0>(v8465))
  t558 = (0x1f * extract<7:0>(v8465))
  t559 = (0x20 * extract<7:0>(v8465))
  t560 = (0x21 * extract<7:0>(v8465))
  t561 = (0x22 * extract<7:0>(v8465))
  t562 = (0x23 * extract<7:0>(v8465))
  t563 = (0x24 * extract<7:0>(v8465))
  t564 = (0x25 * extract<7:0>(v8465))
  t565 = (0x26 * extract<7:0>(v8465))
  t566 = (0x27 * extract<7:0>(v8465))
  t567 = (0x28 * extract<7:0>(v8465))
  t568 = (0x29 * extract<7:0>(v8465))
  t569 = (0x2a * extract<7:0>(v8465))
  t570 = (0x2b * extract<7:0>(v8465))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136b930: mov rax, qword ptr [r12]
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

    // 0x141008144: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141008153: add rsi, rdi
    rsi = v2990;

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

    // 0x14100828a: add r11, r14
    r11 = v3316;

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

    // 0x141008340: add r11, r15
    r11 = v3528;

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

    // 0x1410083eb: add r10, r14
    r10 = v3717;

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

    // 0x1410084ac: add r11, r14
    r11 = v3950;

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

    // 0x141008557: add r10, r15
    r10 = v4131;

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

    // 0x141008604: add r10, r14
    r10 = v4322;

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

    // 0x14100864b: add edx, r11d
    rdx = t8;

    // 0x14100864e: add edx, 0x1d6c0069
    rdx = t9;

    // 0x1410086ad: imul r12, r13
    r12 = v4509;

    // 0x1410086c4: add rdx, r11
    rdx = v4570;

    // 0x1410086c7: imul rdx, r15
    rdx = v4578;

    // 0x1410086f1: mov r8, rcx
    r8 = v3324;

    // 0x1410086f8: add r12, rdi
    r12 = v4633;

    // 0x141008725: imul rcx, r13
    rcx = v4683;

    // 0x141008749: imul rsi, r15
    rsi = v4722;

    // 0x141008785: add rdx, rdi
    rdx = v4787;

    // 0x141008796: mov r15, qword ptr [rbp - 0x70]
    r15 = v2831;

    // 0x14100879a: mov rdi, r15
    rdi = v4820;

    // 0x14100879d: xor rdi, rdx
    rdi = t10;

    // 0x1410087a0: imul rdi, rdx
    rdi = t11;

    // 0x1410087a4: mov rcx, rdi
    rcx = v4831;

    // 0x1410087a7: shr rcx, 0x3c
    rcx = t12;

    // 0x1410087ab: mov rsi, rdi
    rsi = v4831;

    // 0x1410087ae: shr rsi, 0x20
    rsi = t13;

    // 0x1410087b2: shr rsi, cl
    rsi = t14;

    // 0x1410087b5: xor rsi, rdi
    rsi = t15;

    // 0x1410087c2: mov r10, r15
    r10 = v4820;

    // 0x1410087c5: xor r10, rdi
    r10 = t16;

    // 0x1410087c8: imul r10, rdi
    r10 = t17;

    // 0x1410087cc: mov rcx, r10
    rcx = v4878;

    // 0x1410087cf: shr rcx, 0x3c
    rcx = t18;

    // 0x1410087d3: mov r8, r10
    r8 = v4878;

    // 0x1410087d6: shr r8, 0x20
    r8 = t19;

    // 0x1410087da: shr r8, cl
    r8 = t20;

    // 0x1410087dd: imul rsi, rdx
    rsi = t21;

    // 0x1410087e1: xor r8, r10
    r8 = t22;

    // 0x1410087e4: imul r8, rdi
    r8 = t23;

    // 0x1410087f2: mov rdi, r15
    rdi = v4820;

    // 0x1410087f5: xor rdi, rdx
    rdi = t24;

    // 0x1410087f8: imul rdi, rdx
    rdi = t25;

    // 0x1410087fc: mov rcx, rdi
    rcx = v4933;

    // 0x1410087ff: shr rcx, 0x3c
    rcx = t26;

    // 0x141008803: mov r11, rdi
    r11 = v4933;

    // 0x141008806: shr r11, 0x20
    r11 = t27;

    // 0x14100880a: shr r11, cl
    r11 = t28;

    // 0x14100880d: xor r11, rdi
    r11 = t29;

    // 0x141008810: imul r11, rdx
    r11 = t30;

    // 0x141008814: xor r11, rsi
    r11 = t31;

    // 0x141008821: xor r10, r11
    r10 = t32;

    // 0x14100882e: mov rdi, r15
    rdi = v4820;

    // 0x141008831: xor rdi, rdx
    rdi = t33;

    // 0x141008834: imul rdi, rdx
    rdi = t34;

    // 0x141008838: mov rcx, rdi
    rcx = v5000;

    // 0x14100883b: shr rcx, 0x3c
    rcx = t35;

    // 0x14100883f: mov r11, rdi
    r11 = v5000;

    // 0x141008842: shr r11, 0x20
    r11 = t36;

    // 0x141008846: shr r11, cl
    r11 = t37;

    // 0x141008849: xor r11, rdi
    r11 = t38;

    // 0x14100884c: imul r11, rdx
    r11 = t39;

    // 0x141008850: xor r11, rsi
    r11 = t40;

    // 0x14100885d: xor rcx, r11
    rcx = t41;

    // 0x141008860: xor r8, rsi
    r8 = t42;

    // 0x141008874: add rdx, r8
    rdx = t43;

    // 0x141008879: or rcx, r10
    rcx = t44;

    // 0x14100887c: sete dil
    rdi = t45;

    // 0x14100888a: mov r11, r15
    r11 = v4820;

    // 0x14100888d: xor r11, r10
    r11 = t46;

    // 0x141008890: imul r11, r10
    r11 = t47;

    // 0x141008894: mov rcx, r11
    rcx = v5111;

    // 0x141008897: shr rcx, 0x3c
    rcx = t48;

    // 0x14100889b: mov r14, r11
    r14 = v5111;

    // 0x14100889e: shr r14, 0x20
    r14 = t49;

    // 0x1410088a2: shr r14, cl
    r14 = t50;

    // 0x1410088a5: xor r14, r11
    r14 = t51;

    // 0x1410088a8: imul r14, r10
    r14 = t52;

    // 0x1410088ac: xor r14, rsi
    r14 = t53;

    // 0x1410088c1: sete cl
    rcx = t54;

    // 0x1410088c4: and ecx, edi
    rcx = t55;

    // 0x1410088c6: mov r8, rcx
    r8 = v5173;

    // 0x1410088d7: mov r10, r15
    r10 = v4820;

    // 0x1410088da: xor r10, rdi
    r10 = t56;

    // 0x1410088dd: imul r10, rdi
    r10 = t57;

    // 0x1410088e1: mov rcx, r10
    rcx = v5204;

    // 0x1410088e4: shr rcx, 0x3c
    rcx = t58;

    // 0x1410088e8: mov rsi, r10
    rsi = v5204;

    // 0x1410088eb: shr rsi, 0x20
    rsi = t59;

    // 0x1410088ef: shr rsi, cl
    rsi = t60;

    // 0x1410088f2: xor rsi, r10
    rsi = t61;

    // 0x1410088ff: mov r14, r15
    r14 = v4820;

    // 0x141008902: xor r14, r11
    r14 = t62;

    // 0x141008905: imul r14, r11
    r14 = t63;

    // 0x141008909: mov rcx, r14
    rcx = v5251;

    // 0x14100890c: shr rcx, 0x3c
    rcx = t64;

    // 0x141008910: mov r10, r14
    r10 = v5251;

    // 0x141008913: shr r10, 0x20
    r10 = t65;

    // 0x141008917: shr r10, cl
    r10 = t66;

    // 0x14100891a: imul rsi, rdi
    rsi = t67;

    // 0x14100891e: xor r10, r14
    r10 = t68;

    // 0x141008921: imul r10, r11
    r10 = t69;

    // 0x141008925: xor r10, rsi
    r10 = t70;

    // 0x141008932: mov r11, r15
    r11 = v4820;

    // 0x141008935: xor r11, rdi
    r11 = t71;

    // 0x141008938: imul r11, rdi
    r11 = t72;

    // 0x14100893c: mov rcx, r11
    rcx = v5313;

    // 0x14100893f: shr rcx, 0x3c
    rcx = t73;

    // 0x141008943: mov r14, r11
    r14 = v5313;

    // 0x141008946: shr r14, 0x20
    r14 = t74;

    // 0x14100894a: shr r14, cl
    r14 = t75;

    // 0x141008957: xor rcx, r10
    rcx = t76;

    // 0x14100895a: xor r14, r11
    r14 = t77;

    // 0x14100895d: imul r14, rdi
    r14 = t78;

    // 0x141008961: xor r14, rsi
    r14 = t79;

    // 0x14100896e: xor r10, r14
    r10 = t80;

    // 0x141008971: or r10, rcx
    r10 = t81;

    // 0x14100897e: mov r11, r15
    r11 = v4820;

    // 0x141008981: xor r11, rdi
    r11 = t82;

    // 0x141008984: imul r11, rdi
    r11 = t83;

    // 0x141008988: mov rcx, r11
    rcx = v5396;

    // 0x14100898b: shr rcx, 0x3c
    rcx = t84;

    // 0x14100898f: mov r14, r11
    r14 = v5396;

    // 0x141008992: shr r14, 0x20
    r14 = t85;

    // 0x141008996: shr r14, cl
    r14 = t86;

    // 0x141008999: xor r14, r11
    r14 = t87;

    // 0x14100899c: imul r14, rdi
    r14 = t88;

    // 0x1410089a0: xor r14, rsi
    r14 = t89;

    // 0x1410089ad: xor rcx, r14
    rcx = t90;

    // 0x1410089b0: imul rdx, r8
    rdx = t91;

    // 0x1410089c1: mov r14, rax
    r14 = v2846;

    // 0x1410089d5: sub rdi, rdx
    rdi = t92;

    // 0x1410089d8: imul rdi, r8
    rdi = v5493;

    // 0x1410089dc: or rcx, r10
    rcx = t93;

    // 0x1410089e4: sete al
    rax = t94;

    // 0x1410089e7: and eax, r13d
    rax = t95;

    // 0x1410089f8: mov r8, r15
    r8 = v4820;

    // 0x1410089fb: xor r8, r10
    r8 = t96;

    // 0x1410089fe: imul r8, r10
    r8 = t97;

    // 0x141008a02: mov rcx, r8
    rcx = v5546;

    // 0x141008a05: shr rcx, 0x3c
    rcx = t98;

    // 0x141008a09: mov r11, r8
    r11 = v5546;

    // 0x141008a0c: shr r11, 0x20
    r11 = t99;

    // 0x141008a10: shr r11, cl
    r11 = t100;

    // 0x141008a13: xor r11, r8
    r11 = t101;

    // 0x141008a16: imul r11, r10
    r11 = t102;

    // 0x141008a1a: xor r11, rsi
    r11 = t103;

    // 0x141008a1d: add rdi, rdx
    rdi = t104;

    // 0x141008a20: sub r11, rdi
    r11 = t105;

    // 0x141008a2d: add r13, r11
    r13 = t106;

    // 0x141008a30: imul r13, rax
    r13 = t107;

    // 0x141008a3e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3063;

    // 0x141008a42: mov rsi, r8
    rsi = v5625;

    // 0x141008a4c: mov rcx, rsi
    rcx = v5636;

    // 0x141008a53: mov rax, rsi
    rax = v5636;

    // 0x141008a5d: add r13, rdi
    r13 = t108;

    // 0x141008a71: mov rsi, r8
    rsi = v5625;

    // 0x141008a7b: mov rcx, rsi
    rcx = v5695;

    // 0x141008a82: mov rdi, rsi
    rdi = v5695;

    // 0x141008aad: mov rdi, r8
    rdi = v5625;

    // 0x141008ab7: mov rcx, rdi
    rcx = v5762;

    // 0x141008abe: mov r10, rdi
    r10 = v5762;

    // 0x141008af0: mov rcx, r8
    rcx = v5827;

    // 0x141008af7: mov r10, r8
    r10 = v5827;

    // 0x141008b1b: mov rdx, rbx
    rdx = v4427;

    // 0x141008b20: mov r11, r14
    r11 = v5471;

    // 0x141008b34: sub rbx, r13
    rbx = t109;

    // 0x141008b3e: imul rbx, rcx
    rbx = v5916;

    // 0x141008b52: mov rcx, rax
    rcx = v5959;

    // 0x141008b59: lea rax, [rbx + r13]
    rax = t110;

    // 0x141008b67: sub r15, rax
    r15 = t111;

    // 0x141008b6a: neg rax
    rax = t112;

    // 0x141008b6d: add r15, 0x91a80
    r15 = t113;

    // 0x141008b78: sub rax, r15
    rax = v5991;

    // 0x141008b85: add r14, rax
    r14 = t114;

    // 0x141008b92: mov r9, qword ptr [rbp - 0x80]
    r9 = v3340;

    // 0x141008b96: mov rsi, r9
    rsi = v6031;

    // 0x141008b99: xor rsi, r10
    rsi = v6029;

    // 0x141008ba0: mov rcx, rsi
    rcx = v6042;

    // 0x141008ba7: mov rax, rsi
    rax = v6042;

    // 0x141008bbe: mov rsi, r9
    rsi = v6031;

    // 0x141008bc1: xor rsi, rdx
    rsi = v6078;

    // 0x141008bc8: mov rcx, rsi
    rcx = v6089;

    // 0x141008bcf: mov r8, rsi
    r8 = v6089;

    // 0x141008be7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2916;

    // 0x141008c18: mov rsi, r9
    rsi = v6031;

    // 0x141008c1b: xor rsi, rax
    rsi = v6187;

    // 0x141008c22: mov rcx, rsi
    rcx = v6198;

    // 0x141008c29: mov r10, rsi
    r10 = v6198;

    // 0x141008c5b: mov rax, r9
    rax = v6031;

    // 0x141008c5e: xor rax, rsi
    rax = v6271;

    // 0x141008c65: mov rcx, rax
    rcx = v6282;

    // 0x141008c6c: mov r10, rax
    r10 = v6282;

    // 0x141008c80: mov r11, qword ptr [rbp - 0x78]
    r11 = v4799;

    // 0x141008cab: mov rsi, rax
    rsi = v6365;

    // 0x141008cc1: mov r12, qword ptr [rbp - 0x20]
    r12 = v5173;

    // 0x141008cc5: and eax, r12d
    rax = t115;

    // 0x141008cc8: mov r11, qword ptr [rbp - 0x50]
    r11 = v5517;

    // 0x141008ccc: or eax, r11d
    rax = t116;

    // 0x141008cd2: and ecx, eax
    rcx = t117;

    // 0x141008cd4: or ecx, dword ptr [rbp - 0x10]
    rcx = t117;

    // 0x141008cda: and eax, ecx
    rax = t118;

    // 0x141008cdc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x141008ce0: sub rcx, r9
    rcx = v6450;

    // 0x141008ce3: and eax, 1
    rax = t119;

    // 0x141008ce6: mov r10, rsi
    r10 = v6372;

    // 0x141008ce9: or eax, r10d
    rax = t119;

    // 0x141008cec: imul rax, rcx
    rax = t120;

    // 0x141008cf0: add rax, r9
    rax = v6477;

    // 0x141008cfd: xor r9, rsi
    r9 = v6489;

    // 0x141008d04: mov rcx, r9
    rcx = v6498;

    // 0x141008d0b: mov rdi, r9
    rdi = v6498;

    // 0x141008d1f: sub rdi, r13
    rdi = t121;

    // 0x141008d22: sub rdi, rbx
    rdi = t122;

    // 0x141008d25: sub rdi, r15
    rdi = v6553;

    // 0x141008d28: sub rdi, r14
    rdi = v6561;

    // 0x141008d35: add rdx, rdi
    rdx = t123;

    // 0x141008d38: add r13, qword ptr [rbp - 0x60]
    r13 = t124;

    // 0x141008d3c: add r13, rbx
    r13 = t125;

    // 0x141008d3f: add r13, r15
    r13 = v6595;

    // 0x141008d42: add r13, r14
    r13 = v6603;

    // 0x141008d4f: add rcx, r13
    rcx = t126;

    // 0x141008d56: mov r13, r10
    r13 = v6468;

    // 0x141008d59: add rcx, rdx
    rcx = v6621;

    // 0x141008d60: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x141008d75: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5471;

    // 0x141008d7c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2844;

    // 0x141008d80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2818;

    // 0x141008d87: sub rcx, r14
    rcx = t127;

    // 0x141008d8a: sub rcx, rax
    rcx = t128;

    // 0x141008d97: add rdx, rcx
    rdx = t129;

    // 0x141008d9a: mov rdi, rdx
    rdi = v6711;

    // 0x141008d9d: imul rdi, r12
    rdi = t130;

    // 0x141008dae: mov rcx, rsi
    rcx = v6680;

    // 0x141008db1: lea rsi, [rax + rdi]
    rsi = t131;

    // 0x141008db5: sub r8, rsi
    r8 = t132;

    // 0x141008dc2: add r9, r8
    r9 = t133;

    // 0x141008dc5: mov r12, qword ptr [rbp - 0x58]
    r12 = v5473;

    // 0x141008dc9: imul r9, r12
    r9 = v6748;

    // 0x141008dcd: add rdi, r9
    rdi = t134;

    // 0x141008dd0: sub rdx, rdi
    rdx = t135;

    // 0x141008dd3: mov r10, rdx
    r10 = v6770;

    // 0x141008dd6: mov r15, r11
    r15 = v6413;

    // 0x141008dd9: imul r10, r11
    r10 = t136;

    // 0x141008dea: sub r8, rsi
    r8 = t137;

    // 0x141008ded: sub r8, r9
    r8 = t138;

    // 0x141008df0: sub r8, r10
    r8 = t139;

    // 0x141008dfd: add rbx, r8
    rbx = t140;

    // 0x141008e0d: sub r8, rsi
    r8 = t141;

    // 0x141008e10: sub r8, r9
    r8 = t142;

    // 0x141008e13: imul rbx, qword ptr [rbp - 0x30]
    rbx = v6821;

    // 0x141008e18: sub r8, r10
    r8 = t143;

    // 0x141008e1b: lea rsi, [r10 + rbx]
    rsi = t144;

    // 0x141008e1f: sub r8, rbx
    r8 = t145;

    // 0x141008e22: sub rdx, rsi
    rdx = t146;

    // 0x141008e25: mov r11, qword ptr [rbp - 0x10]
    r11 = v5959;

    // 0x141008e29: mov r9, r11
    r9 = v6884;

    // 0x141008e30: sub r8, r9
    r8 = v6868;

    // 0x141008e3d: add r10, r8
    r10 = t147;

    // 0x141008e43: add rax, rdi
    rax = t148;

    // 0x141008e46: add rax, rsi
    rax = t149;

    // 0x141008e49: sub rdx, r9
    rdx = v6876;

    // 0x141008e4c: add rax, r9
    rax = v6926;

    // 0x141008e54: sub rdx, r10
    rdx = v6934;

    // 0x141008e57: add rax, r10
    rax = v6942;

    // 0x141008e64: add rsi, rax
    rsi = t150;

    // 0x141008e6f: add rsi, rdx
    rsi = v6972;

    // 0x141008e72: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008e84: mov rdi, rcx
    rdi = v6734;

    // 0x141008e8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3006;

    // 0x141008e91: sub rcx, rdx
    rcx = t151;

    // 0x141008e9e: add rax, rcx
    rax = t152;

    // 0x141008ea1: mov rsi, rax
    rsi = v7039;

    // 0x141008ea4: mov r14, qword ptr [rbp - 0x20]
    r14 = v5173;

    // 0x141008ea8: imul rsi, r14
    rsi = t153;

    // 0x141008eb9: mov rcx, rdi
    rcx = v7018;

    // 0x141008ebc: add rdx, rsi
    rdx = t154;

    // 0x141008ebf: sub r8, rdx
    r8 = t155;

    // 0x141008ecc: add rdi, r8
    rdi = t156;

    // 0x141008ecf: imul rdi, r12
    rdi = v7084;

    // 0x141008ed3: add rsi, rdi
    rsi = t157;

    // 0x141008ed6: sub rax, rsi
    rax = t158;

    // 0x141008ed9: mov rsi, rax
    rsi = v7104;

    // 0x141008edc: imul rsi, r15
    rsi = t159;

    // 0x141008eed: sub r8, rdx
    r8 = t160;

    // 0x141008ef0: sub r8, rdi
    r8 = t161;

    // 0x141008ef3: sub r8, rsi
    r8 = t162;

    // 0x141008f00: add r9, r8
    r9 = t163;

    // 0x141008f10: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5924;

    // 0x141008f14: imul r9, rbx
    r9 = v7153;

    // 0x141008f18: sub r8, rdx
    r8 = t164;

    // 0x141008f1b: sub r8, rdi
    r8 = t165;

    // 0x141008f1e: sub r8, rsi
    r8 = t166;

    // 0x141008f21: add rsi, r9
    rsi = t167;

    // 0x141008f24: sub r8, r9
    r8 = t168;

    // 0x141008f27: sub rax, rsi
    rax = t169;

    // 0x141008f2a: mov r9, r11
    r9 = v6884;

    // 0x141008f31: sub r8, r9
    r8 = v7208;

    // 0x141008f3e: add r10, r8
    r10 = t170;

    // 0x141008f41: add rdi, rdx
    rdi = t171;

    // 0x141008f44: add rdi, rsi
    rdi = t172;

    // 0x141008f47: sub rax, r9
    rax = v7216;

    // 0x141008f4a: add rdi, r9
    rdi = v7256;

    // 0x141008f4d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6144;

    // 0x141008f55: sub rax, r10
    rax = v7264;

    // 0x141008f58: add rdi, r10
    rdi = v7272;

    // 0x141008f65: add rdx, rdi
    rdx = t173;

    // 0x141008f6c: add rdx, rax
    rdx = v7304;

    // 0x141008f6f: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008f7a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3019;

    // 0x141008f81: mov r13, qword ptr [rbp - 0x90]
    r13 = v3763;

    // 0x141008f98: mov rdx, r9
    rdx = v7351;

    // 0x141008f9b: imul rdx, r14
    rdx = t174;

    // 0x141008f9f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3767;

    // 0x141008fa6: mov rdi, rcx
    rdi = v7365;

    // 0x141008fa9: sub rdi, rdx
    rdi = t175;

    // 0x141008fac: imul rdi, r12
    rdi = v7369;

    // 0x141008fb0: mov r15, r12
    r15 = v6756;

    // 0x141008fb3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3807;

    // 0x141008fba: mov r8, r14
    r8 = v7383;

    // 0x141008fbd: sub r8, rdx
    r8 = t176;

    // 0x141008fc0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3858;

    // 0x141008fc7: mov rsi, r12
    rsi = v7395;

    // 0x141008fca: sub rsi, rdx
    rsi = t177;

    // 0x141008fcd: add rdx, rdi
    rdx = t178;

    // 0x141008fd0: sub r8, rdi
    r8 = t179;

    // 0x141008fd3: sub rsi, rdi
    rsi = t180;

    // 0x141008fd6: sub r9, rdx
    r9 = t181;

    // 0x141008fd9: mov rdi, r9
    rdi = v7431;

    // 0x141008fdc: mov r10, qword ptr [rbp - 0x50]
    r10 = v5517;

    // 0x141008fe0: imul rdi, r10
    rdi = t182;

    // 0x141008fe4: sub r8, rdi
    r8 = t183;

    // 0x141008fe7: imul r8, rbx
    r8 = v7447;

    // 0x141008feb: sub rsi, rdi
    rsi = t184;

    // 0x141008fee: add rdi, r8
    rdi = t185;

    // 0x141008ff1: sub rsi, r8
    rsi = t186;

    // 0x141008ff4: sub r9, rdi
    r9 = t187;

    // 0x141008ff7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3915;

    // 0x141008ffe: add rdx, r8
    rdx = t188;

    // 0x141009001: add rdx, rdi
    rdx = t189;

    // 0x141009004: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5959;

    // 0x14100900c: sub rsi, rdi
    rsi = v7475;

    // 0x14100900f: sub r9, rdi
    r9 = v7483;

    // 0x141009012: add rdx, rdi
    rdx = v7501;

    // 0x141009019: sub r9, rsi
    r9 = v7523;

    // 0x14100901c: add rdx, rsi
    rdx = v7531;

    // 0x141009024: add rdx, r9
    rdx = v7551;

    // 0x14100902e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3048;

    // 0x141009035: sub rbx, r13
    rbx = t190;

    // 0x141009042: add rbx, rax
    rbx = t191;

    // 0x141009045: mov rax, rbx
    rax = v7594;

    // 0x141009048: mov r13, qword ptr [rbp - 0x20]
    r13 = v5173;

    // 0x14100904c: imul rax, r13
    rax = t192;

    // 0x141009050: sub rcx, rax
    rcx = t193;

    // 0x141009053: imul rcx, r15
    rcx = v7610;

    // 0x141009057: mov rdi, r14
    rdi = v7383;

    // 0x14100905a: sub rdi, rax
    rdi = t194;

    // 0x14100905d: sub r12, rax
    r12 = t195;

    // 0x141009060: lea rsi, [rax + rcx]
    rsi = t196;

    // 0x141009064: mov rax, rdi
    rax = v7624;

    // 0x141009067: sub rax, rcx
    rax = t197;

    // 0x14100906a: sub r12, rcx
    r12 = t198;

    // 0x14100906d: sub rbx, rsi
    rbx = t199;

    // 0x141009070: mov rdx, rbx
    rdx = v7660;

    // 0x141009073: mov r9, r10
    r9 = v7441;

    // 0x141009076: imul rdx, r10
    rdx = t200;

    // 0x14100907a: sub rax, rdx
    rax = t201;

    // 0x14100907d: mov r10, qword ptr [rbp - 0x30]
    r10 = v5924;

    // 0x141009081: imul rax, r10
    rax = v7676;

    // 0x141009085: sub r12, rdx
    r12 = t202;

    // 0x141009088: add rdx, rax
    rdx = t203;

    // 0x14100908b: sub r12, rax
    r12 = t204;

    // 0x14100908e: mov rax, r12
    rax = v7706;

    // 0x141009091: mov r11, r8
    r11 = v7491;

    // 0x141009094: add r11, rsi
    r11 = t205;

    // 0x141009097: sub rbx, rdx
    rbx = t206;

    // 0x14100909a: add r11, rdx
    r11 = t207;

    // 0x14100909d: mov rdi, r13
    rdi = v7604;

    // 0x1410090aa: imul r15, r13
    r15 = t208;

    // 0x1410090b8: lea r14, [r15 + rcx]
    r14 = t209;

    // 0x1410090bc: imul r14, qword ptr [rbp - 0x58]
    r14 = v7752;

    // 0x1410090c1: sub r15, r14
    r15 = t210;

    // 0x1410090ce: add rdx, r15
    rdx = t211;

    // 0x1410090d1: imul rdx, r9
    rdx = t212;

    // 0x1410090d5: sub r15, rdx
    r15 = t213;

    // 0x1410090e2: add r8, r15
    r8 = t214;

    // 0x1410090e5: imul r8, r10
    r8 = v7790;

    // 0x1410090f3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5056;

    // 0x1410090fa: sub r9, rsi
    r9 = t215;

    // 0x1410090fd: mov r12, qword ptr [rbp - 0x10]
    r12 = v5959;

    // 0x14100910f: imul rdi, r10
    rdi = t216;

    // 0x141009113: sub r15, r8
    r15 = t217;

    // 0x141009116: add r10, r15
    r10 = t218;

    // 0x141009121: sub rax, r12
    rax = v7714;

    // 0x141009124: sub rbx, r12
    rbx = v7726;

    // 0x141009127: add r11, r12
    r11 = v7734;

    // 0x14100912a: mov r13, qword ptr [rbp - 0x28]
    r13 = v6144;

    // 0x141009132: sub rbx, rax
    rbx = v7858;

    // 0x141009135: mov r12, r11
    r12 = v7866;

    // 0x141009138: add r12, rax
    r12 = v7888;

    // 0x14100913b: mov r11, qword ptr [rbp - 0x18]
    r11 = v6633;

    // 0x141009143: add r12, rbx
    r12 = v7890;

    // 0x141009146: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x141009151: add rsi, qword ptr [rbp - 0x60]
    rsi = t219;

    // 0x14100915f: add rbx, rsi
    rbx = t220;

    // 0x141009162: add rbx, r9
    rbx = v7935;

    // 0x14100916c: sub r15, r10
    r15 = v7826;

    // 0x141009179: add r9, r15
    r9 = t221;

    // 0x141009180: sub r15, r9
    r15 = v7962;

    // 0x14100918d: add r15, rax
    r15 = t222;

    // 0x141009194: add rdi, qword ptr [rbp - 0x48]
    rdi = t223;

    // 0x141009198: add rdi, r14
    rdi = t224;

    // 0x14100919b: add rdi, rdx
    rdi = t225;

    // 0x14100919e: add rdi, r8
    rdi = t226;

    // 0x1410091a1: add rdi, r10
    rdi = v8030;

    // 0x1410091a4: add rdi, r9
    rdi = v8038;

    // 0x1410091a7: add rdi, r15
    rdi = v8046;

    // 0x1410091aa: add rdi, qword ptr [rbp - 0x40]
    rdi = t227;

    // 0x1410091b8: add rax, rdi
    rax = t228;

    // 0x1410091bb: mov r12, rcx
    r12 = v7912;

    // 0x1410091c5: pop rbp
    rbp = v2057;

    // 0x14043c82b: mov rsp, r12
    rsp = v8080;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6481;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6995;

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
    r9 = v7316;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7563;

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
    rdx = v7904;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8138;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8114;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8108;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t9;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3550;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8309;

    // 0x1401c0827: imul r8, rdx
    r8 = t229;

    // 0x1401c082b: mov r13, r8
    r13 = v8319;

    // 0x1401c082e: shr r13, 0x20
    r13 = t230;

    // 0x1401c0832: mov rcx, r8
    rcx = v8319;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t231;

    // 0x1401c0839: shr r13, cl
    r13 = t232;

    // 0x1401c083c: xor r13, r8
    r13 = t233;

    // 0x1401c083f: imul r13, rdx
    r13 = t234;

    // 0x1401c0843: xor r13, rbx
    r13 = t235;

    // 0x1401c0850: imul rcx, r13
    rcx = t236;

    // 0x1401c085e: xor r14, rcx
    r14 = t237;

    // 0x1401c0861: imul r14, rax
    r14 = t238;

    // 0x1401c086f: imul rax, r13
    rax = t239;

    // 0x1401c087a: neg rax
    rax = t240;

    // 0x1401c088b: imul rax, r13
    rax = t241;

    // 0x1401c0896: neg rax
    rax = t242;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t243;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t244;

    // 0x1401c08b8: xor rbp, rax
    rbp = t245;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8401;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t246;

    // 0x1401c08d0: sub rax, r12
    rax = t247;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8436;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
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
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140459327: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136b941: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136b952: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141008080: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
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
    *(uint8_t*)0x7fff001fedf7 = t332;
    *(uint8_t*)0x7fff001fedf6 = t333;
    *(uint8_t*)0x7fff001fedf5 = t334;
    *(uint8_t*)0x7fff001fedf4 = t335;
    *(uint8_t*)0x7fff001fedf3 = t336;
    *(uint8_t*)0x7fff001fedf2 = t337;
    *(uint8_t*)0x7fff001fedf1 = t338;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1410080a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t339;
    *(uint8_t*)0x7fff001fed7e = t340;
    *(uint8_t*)0x7fff001fed7d = t341;
    *(uint8_t*)0x7fff001fed7c = t342;
    *(uint8_t*)0x7fff001fed7b = t343;
    *(uint8_t*)0x7fff001fed7a = t344;
    *(uint8_t*)0x7fff001fed79 = t345;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x1410080b0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t346;
    *(uint8_t*)0x7fff001fedc6 = t347;
    *(uint8_t*)0x7fff001fedc5 = t348;
    *(uint8_t*)0x7fff001fedc4 = t349;
    *(uint8_t*)0x7fff001fedc3 = t350;
    *(uint8_t*)0x7fff001fedc2 = t351;
    *(uint8_t*)0x7fff001fedc1 = t352;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x1410080f5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdd22cc398b4978f7;

    // 0x1410080f8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141008108: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdd22cc398b4978f8;

    // 0x14100810f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x141008120: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe1363592d4d3c6;

    // 0x141008131: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe1363592d4d3c5;

    // 0x141008137: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14100814c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2977;

    // 0x14100815e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t353;
    *(uint8_t*)0x7fff001fed76 = t354;
    *(uint8_t*)0x7fff001fed75 = t355;
    *(uint8_t*)0x7fff001fed74 = t356;
    *(uint8_t*)0x7fff001fed73 = t357;
    *(uint8_t*)0x7fff001fed72 = t358;
    *(uint8_t*)0x7fff001fed71 = t359;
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
    *(uint8_t*)0x7fff001fee17 = t360;
    *(uint8_t*)0x7fff001fee16 = t361;
    *(uint8_t*)0x7fff001fee15 = t362;
    *(uint8_t*)0x7fff001fee14 = t363;
    *(uint8_t*)0x7fff001fee13 = t364;
    *(uint8_t*)0x7fff001fee12 = t365;
    *(uint8_t*)0x7fff001fee11 = t366;
    *(uint64_t*)0x7fff001fee10 = v3032;

    // 0x141008180: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t367;

    // 0x141008190: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t368;
    *(uint8_t*)0x7fff001fed66 = t369;
    *(uint8_t*)0x7fff001fed65 = t370;
    *(uint8_t*)0x7fff001fed64 = t371;
    *(uint8_t*)0x7fff001fed63 = t372;
    *(uint8_t*)0x7fff001fed62 = t373;
    *(uint8_t*)0x7fff001fed61 = t374;
    *(uint64_t*)0x7fff001fed60 = v3048;

    // 0x1410081a4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x1410081bf: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x564bf2275d45e523;

    // 0x1410081c2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1410081d3: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x564bf2275d45e524;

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
    *(uint32_t*)0x7fff001fee08 = 0x955ae;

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
    *(uint8_t*)0x7fff001ff03f = t375;
    *(uint8_t*)0x7fff001ff03e = t376;
    *(uint8_t*)0x7fff001ff03d = t377;
    *(uint8_t*)0x7fff001ff03c = t378;
    *(uint8_t*)0x7fff001ff03b = t379;
    *(uint8_t*)0x7fff001ff03a = t380;
    *(uint8_t*)0x7fff001ff039 = t381;
    *(uint64_t*)0x7fff001ff038 = v3550;

    // 0x14100841e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xe9;
    *(uint8_t*)0x7fff001fed9e = 0x9e;
    *(uint8_t*)0x7fff001fed9d = 0x39;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0xcf;
    *(uint8_t*)0x7fff001fed9a = 0x66;
    *(uint8_t*)0x7fff001fed99 = 0xb9;
    *(uint64_t*)0x7fff001fed98 = v3767;

    // 0x141008442: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x1f;
    *(uint8_t*)0x7fff001fed96 = 0xc1;
    *(uint8_t*)0x7fff001fed95 = 0xe3;
    *(uint8_t*)0x7fff001fed94 = 0x58;
    *(uint8_t*)0x7fff001fed93 = 0xb8;
    *(uint8_t*)0x7fff001fed92 = 0xd1;
    *(uint8_t*)0x7fff001fed91 = 0x2d;
    *(uint64_t*)0x7fff001fed90 = v3807;

    // 0x14100845c: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x32;
    *(uint8_t*)0x7fff001feda6 = 0xfb;
    *(uint8_t*)0x7fff001feda5 = 0xba;
    *(uint8_t*)0x7fff001feda4 = 0x16;
    *(uint8_t*)0x7fff001feda3 = 0x98;
    *(uint8_t*)0x7fff001feda2 = 0x3b;
    *(uint8_t*)0x7fff001feda1 = 0x85;
    *(uint64_t*)0x7fff001feda0 = v3763;

    // 0x141008470: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x7d;
    *(uint8_t*)0x7fff001fed8e = 0xa1;
    *(uint8_t*)0x7fff001fed8d = 0x5f;
    *(uint8_t*)0x7fff001fed8c = 0x78;
    *(uint8_t*)0x7fff001fed8b = 0x85;
    *(uint8_t*)0x7fff001fed8a = 0xe8;
    *(uint8_t*)0x7fff001fed89 = 0x7;
    *(uint64_t*)0x7fff001fed88 = v3858;

    // 0x14100849b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xe0;
    *(uint8_t*)0x7fff001fed86 = 0x3e;
    *(uint8_t*)0x7fff001fed85 = 0x1c;
    *(uint8_t*)0x7fff001fed84 = 0xa7;
    *(uint8_t*)0x7fff001fed83 = 0x47;
    *(uint8_t*)0x7fff001fed82 = 0x2e;
    *(uint8_t*)0x7fff001fed81 = 0xd2;
    *(uint64_t*)0x7fff001fed80 = v3915;

    // 0x1410084b9: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3954;

    // 0x141008564: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3954;

    // 0x14100860f: sub edx, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x141008611: add edx, 0xe293ff97
    *(bytes<0>*)<sym> = t383;

    // 0x14100862b: sub r14d, r11d
    *(bytes<0>*)<sym> = t384;

    // 0x141008631: add r11d, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x141008634: add r14d, 0xeb71c0ab
    *(bytes<0>*)<sym> = t386;

    // 0x141008642: sub edx, r14d
    *(bytes<0>*)<sym> = t387;

    // 0x141008645: add r11d, r14d
    *(bytes<0>*)<sym> = t388;

    // 0x14100864e: add edx, 0x1d6c0069
    *(bytes<0>*)<sym> = t389;

    // 0x14100865e: mov dword ptr [r11 + r10], edx
    *(uint8_t*)0x7fff001ff023 = t390;
    *(uint8_t*)0x7fff001ff022 = t391;
    *(uint8_t*)0x7fff001ff021 = t392;
    *(uint8_t*)0x7fff001ff020 = t393;
    *(uint32_t*)0x7fff001ff020 = v4463;

    // 0x141008788: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0x7;
    *(uint64_t*)0x7fff001fedb8 = v4799;

    // 0x141008863: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t394;
    *(uint8_t*)0x7fff001fedae = t395;
    *(uint8_t*)0x7fff001fedad = t396;
    *(uint8_t*)0x7fff001fedac = t397;
    *(uint8_t*)0x7fff001fedab = t398;
    *(uint8_t*)0x7fff001fedaa = t399;
    *(uint8_t*)0x7fff001feda9 = t400;
    *(uint64_t*)0x7fff001feda8 = v5056;

    // 0x1410088b9: cmp r14, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x1410088c4: and ecx, edi
    *(bytes<0>*)<sym> = t402;

    // 0x1410088c9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t403;
    *(uint8_t*)0x7fff001fee16 = t404;
    *(uint8_t*)0x7fff001fee15 = t405;
    *(uint8_t*)0x7fff001fee14 = t406;
    *(uint8_t*)0x7fff001fee13 = t407;
    *(uint8_t*)0x7fff001fee12 = t408;
    *(uint8_t*)0x7fff001fee11 = t409;
    *(uint64_t*)0x7fff001fee10 = v5173;

    // 0x1410089ba: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x96;

    // 0x1410089c7: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5473;

    // 0x1410089e7: and eax, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x1410089ea: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t411;
    *(uint8_t*)0x7fff001fede6 = t412;
    *(uint8_t*)0x7fff001fede5 = t413;
    *(uint8_t*)0x7fff001fede4 = t414;
    *(uint8_t*)0x7fff001fede3 = t415;
    *(uint8_t*)0x7fff001fede2 = t416;
    *(uint8_t*)0x7fff001fede1 = t417;
    *(uint64_t*)0x7fff001fede0 = v5517;

    // 0x141008b23: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x67;
    *(uint8_t*)0x7fff001fedce = 0xd2;
    *(uint8_t*)0x7fff001fedcd = 0xa3;
    *(uint8_t*)0x7fff001fedcc = 0x87;
    *(uint8_t*)0x7fff001fedcb = 0x2c;
    *(uint8_t*)0x7fff001fedca = 0xe9;
    *(uint8_t*)0x7fff001fedc9 = 0x1d;
    *(uint64_t*)0x7fff001fedc8 = v5471;

    // 0x141008b3a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5924;

    // 0x141008b55: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5959;

    // 0x141008bf0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6144;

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
    *(uint64_t*)0x7fff001ff008 = v6313;

    // 0x141008c9c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x92d720967abdc823;

    // 0x141008cc5: and eax, r12d
    *(bytes<0>*)<sym> = t418;

    // 0x141008ccc: or eax, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x141008cd2: and ecx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x141008cda: and eax, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x141008ce3: and eax, 1
    *(bytes<0>*)<sym> = t422;

    // 0x141008d5c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t423;
    *(uint8_t*)0x7fff001fedf6 = t424;
    *(uint8_t*)0x7fff001fedf5 = t425;
    *(uint8_t*)0x7fff001fedf4 = t426;
    *(uint8_t*)0x7fff001fedf3 = t427;
    *(uint8_t*)0x7fff001fedf2 = t428;
    *(uint8_t*)0x7fff001fedf1 = t429;
    *(uint64_t*)0x7fff001fedf0 = v6635;

    // 0x141008d64: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v6635;

    // 0x141008d67: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v6481;

    // 0x141008e67: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6633;

    // 0x141008e76: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
    *(uint64_t*)0x7fff001fee70 = v6995;

    // 0x141008f73: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v7316;

    // 0x141009027: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t451;
    *(uint8_t*)0x7fff001fef36 = t452;
    *(uint8_t*)0x7fff001fef35 = t453;
    *(uint8_t*)0x7fff001fef34 = t454;
    *(uint8_t*)0x7fff001fef33 = t455;
    *(uint8_t*)0x7fff001fef32 = t456;
    *(uint8_t*)0x7fff001fef31 = t457;
    *(uint64_t*)0x7fff001fef30 = v7563;

    // 0x14100914a: mov qword ptr [rcx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t458;
    *(uint8_t*)0x7fff001fefb6 = t459;
    *(uint8_t*)0x7fff001fefb5 = t460;
    *(uint8_t*)0x7fff001fefb4 = t461;
    *(uint8_t*)0x7fff001fefb3 = t462;
    *(uint8_t*)0x7fff001fefb2 = t463;
    *(uint8_t*)0x7fff001fefb1 = t464;
    *(uint64_t*)0x7fff001fefb0 = v7904;

    // 0x141009165: mov qword ptr [rcx + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t465;
    *(uint8_t*)0x7fff001fefde = t466;
    *(uint8_t*)0x7fff001fefdd = t467;
    *(uint8_t*)0x7fff001fefdc = t468;
    *(uint8_t*)0x7fff001fefdb = t469;
    *(uint8_t*)0x7fff001fefda = t470;
    *(uint8_t*)0x7fff001fefd9 = t471;
    *(uint64_t*)0x7fff001fefd8 = v7943;

    // 0x14043c82e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14043c833;

    // 0x14043c83b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14043c83f;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t472;
    *(uint8_t*)0x7fff001feff6 = t473;
    *(uint8_t*)0x7fff001feff5 = t474;
    *(uint8_t*)0x7fff001feff4 = t475;
    *(uint8_t*)0x7fff001feff3 = t476;
    *(uint8_t*)0x7fff001feff2 = t477;
    *(uint8_t*)0x7fff001feff1 = t478;
    *(uint64_t*)0x7fff001feff0 = v8144;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t479;
    *(uint8_t*)0x7fff001fefee = t480;
    *(uint8_t*)0x7fff001fefed = t481;
    *(uint8_t*)0x7fff001fefec = t482;
    *(uint8_t*)0x7fff001fefeb = t483;
    *(uint8_t*)0x7fff001fefea = t484;
    *(uint8_t*)0x7fff001fefe9 = t485;
    *(uint64_t*)0x7fff001fefe8 = v8120;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t486;
    *(uint8_t*)0x7fff001fefe6 = t487;
    *(uint8_t*)0x7fff001fefe5 = t488;
    *(uint8_t*)0x7fff001fefe4 = t489;
    *(uint8_t*)0x7fff001fefe3 = t490;
    *(uint8_t*)0x7fff001fefe2 = t491;
    *(uint8_t*)0x7fff001fefe1 = t492;
    *(uint64_t*)0x7fff001fefe0 = v8142;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8118;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t493;
    *(uint8_t*)0x7fff001fefd6 = t494;
    *(uint8_t*)0x7fff001fefd5 = t495;
    *(uint8_t*)0x7fff001fefd4 = t496;
    *(uint8_t*)0x7fff001fefd3 = t497;
    *(uint8_t*)0x7fff001fefd2 = t498;
    *(uint8_t*)0x7fff001fefd1 = t499;
    *(uint64_t*)0x7fff001fefd0 = v8128;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t500;
    *(uint8_t*)0x7fff001fefce = t501;
    *(uint8_t*)0x7fff001fefcd = t502;
    *(uint8_t*)0x7fff001fefcc = t503;
    *(uint8_t*)0x7fff001fefcb = t504;
    *(uint8_t*)0x7fff001fefca = t505;
    *(uint8_t*)0x7fff001fefc9 = t506;
    *(uint64_t*)0x7fff001fefc8 = v8160;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t507;
    *(uint8_t*)0x7fff001fefc6 = t508;
    *(uint8_t*)0x7fff001fefc5 = t509;
    *(uint8_t*)0x7fff001fefc4 = t510;
    *(uint8_t*)0x7fff001fefc3 = t511;
    *(uint8_t*)0x7fff001fefc2 = t512;
    *(uint8_t*)0x7fff001fefc1 = t513;
    *(uint64_t*)0x7fff001fefc0 = v8150;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t514;
    *(uint8_t*)0x7fff001fefbe = t515;
    *(uint8_t*)0x7fff001fefbd = t516;
    *(uint8_t*)0x7fff001fefbc = t517;
    *(uint8_t*)0x7fff001fefbb = t518;
    *(uint8_t*)0x7fff001fefba = t519;
    *(uint8_t*)0x7fff001fefb9 = t520;
    *(uint64_t*)0x7fff001fefb8 = v8158;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t521;
    *(uint8_t*)0x7fff001fef16 = t522;
    *(uint8_t*)0x7fff001fef15 = t523;
    *(uint8_t*)0x7fff001fef14 = t524;
    *(uint8_t*)0x7fff001fef13 = t525;
    *(uint8_t*)0x7fff001fef12 = t526;
    *(uint8_t*)0x7fff001fef11 = t527;
    *(uint64_t*)0x7fff001fef10 = v8164;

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
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t531;
    *(uint8_t*)0xc7ac146427047829 = t531;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t532;
    *(uint8_t*)0xc7ac146427047829 = t532;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t533;
    *(uint8_t*)0xc7ac146427047829 = t533;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t534;
    *(uint8_t*)0xc7ac146427047829 = t534;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t535;
    *(uint8_t*)0xc7ac146427047829 = t535;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t536;
    *(uint8_t*)0xc7ac146427047829 = t536;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t556;
    *(uint8_t*)0xc7ac146427047829 = t556;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t557;
    *(uint8_t*)0xc7ac146427047829 = t557;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t558;
    *(uint8_t*)0xc7ac146427047829 = t558;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t568;
    *(uint8_t*)0xc7ac146427047829 = t568;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t569;
    *(uint8_t*)0xc7ac146427047829 = t569;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t570;
    *(uint8_t*)0xc7ac146427047829 = t570;
```
