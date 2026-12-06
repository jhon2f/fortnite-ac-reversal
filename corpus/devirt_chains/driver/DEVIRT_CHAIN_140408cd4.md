# Devirtualized pseudocode — chain driver_140408cd4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140408cd4` |
| seed | `0xfedc382fdb67aacf` |
| insns_emulated | `3669` |
| expected_insns | `1027` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25672` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 966 |
| raw mem_writes | 6289 |
| stmts after lifting | 2179 |
| constant-only writes before fold | 1253 |
| constant-only writes after fold  | 1253 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 658 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x14032df28
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25674
```

## CSE common sub-expressions

```
    t1 = (v4814 ^ v4810)
    t2 = (v4816 * v4810)
    t3 = (v4827 >> 0x3c)
    t4 = (v4836 >> 0x20)
    t5 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
    t6 = (v4845 ^ v4823)
    t7 = (v4862 * v4810)
    t8 = (v4875 ^ v4873)
    t9 = (v4877 * v4873)
   t10 = (v4888 >> 0x3c)
   t11 = (v4897 >> 0x20)
   t12 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t13 = (v4906 ^ v4884)
   t14 = (v4913 * v4873)
   t15 = (v4920 ^ v4869)
   t16 = (v5015 ^ v5008)
   t17 = concat(0x0, ((v5029 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5044)
   t19 = (v5056 ^ v5054)
   t20 = (v5060 * v5054)
   t21 = (v5071 >> 0x3c)
   t22 = (v5080 >> 0x20)
   t23 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t24 = (v5089 ^ v5067)
   t25 = (v5096 * v5054)
   t26 = zext<?>(v5109)
   t27 = (v5103 ^ v4869)
   t28 = (v5124 ^ v5117)
   t29 = concat(0x0, ((v5138 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v5153)
   t31 = (v5165 ^ v5163)
   t32 = (v5167 * v5163)
   t33 = (v5178 >> 0x3c)
   t34 = (v5187 >> 0x20)
   t35 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
   t36 = (v5196 ^ v5174)
   t37 = (v5220 * v5163)
   t38 = (v5227 ^ v4869)
   t39 = (v5238 ^ v5231)
   t40 = concat(0x0, ((v5245 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5271)
   t42 = zext<?>(v5279)
   t43 = (v5058 ^ v5300)
   t44 = (v5302 * v5300)
   t45 = (v5313 >> 0x3c)
   t46 = (v5322 >> 0x20)
   t47 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t48 = (v5331 ^ v5309)
   t49 = (v5338 * v5300)
   t50 = (v5345 ^ v4869)
   t51 = (v5367 - v4986)
   t52 = (v5382 - v5004)
   t53 = (v5398 + v5390)
   t54 = (v5400 * v5287)
   t55 = (v5004 + v5448)
   t56 = (v5456 - v5452)
   t57 = (v5839 - v5448)
   t58 = (v5863 + v5855)
   t59 = (v5881 + v5452)
   t60 = (v5905 + v5897)
   t61 = (v5942 * v5944)
   t62 = (v5971 * v5969)
   t63 = (v5973 + v5946)
   t64 = (v5965 * v5940)
   t65 = (v5998 * v5944)
   t66 = (v6004 + v6000)
   t67 = (v6020 + v6012)
   t68 = (v6030 * v5969)
   t69 = (v6022 + v5994)
   t70 = (v6032 + v5994)
   t71 = (v6052 | v4968)
   t72 = (v6036 * v6054)
   t73 = (v5977 + v6061)
   t74 = (v6044 - v6061)
   t75 = (v6121 - v6119)
   t76 = -(v6119)
   t77 = (v6141 - v6133)
   t78 = (v6149 * v6054)
   t79 = (v6157 + v6133)
   t80 = (v6119 + v6161)
   t81 = -(v6161)
   t82 = (v6220 | v5954)
   t83 = (v6222 | v6131)
   t84 = (v6229 * v6214)
   t85 = (v6242 * v6240)
   t86 = (v6244 + v6216)
   t87 = (v6236 * v6210)
   t88 = (v6262 + v6256)
   t89 = (v6266 + v6256)
   t90 = (v6348 * v6350)
   t91 = (v6362 * v6360)
   t92 = (v6364 + v6352)
   t93 = (v6356 * v6346)
   t94 = (v6380 * v6350)
   t95 = (v6382 * v6360)
   t96 = (v6392 + v6376)
   t97 = (v6388 + v6376)
   t98 = (v6400 * v6054)
   t99 = (v6368 + v6416)
  t100 = (v6408 - v6416)
  t101 = concat(extract<63:8>(v6420), 0x0)
  t102 = concat(extract<63:8>(v6420), 0x22)
  t103 = (v6544 * v6054)
  t104 = -(v6552)
  t105 = (v6626 * v6628)
  t106 = (v6642 * v6640)
  t107 = (v6644 + v6630)
  t108 = (v6636 * v6624)
  t109 = (v6780 * v6628)
  t110 = (v6782 + v6656)
  t111 = (v6794 + v6786)
  t112 = (v6796 + v6773)
  t113 = (v6648 + v6812)
  t114 = (v6656 - v6812)
  t115 = (v6640 * v6628)
  t116 = (v6836 * v6628)
  t117 = (v6832 + v6824)
  t118 = (v6838 + v6824)
  t119 = (v6054 * v6842)
  t120 = (v6816 + v6858)
  t121 = (v6850 - v6858)
  t122 = (v6842 - v6858)
  t123 = concat(extract<63:8>(v6628), 0x22)
  t124 = (v6967 - v3171)
  t125 = (v6977 + v6969)
  t126 = (v6987 | v5133)
  t127 = concat(extract<63:8>(v6812), 0x0)
  t128 = (v6989 | v5024)
  t129 = concat(extract<63:8>(v6616), ((v7010 == 0) ? 0x1 : 0x0))
  t130 = concat(extract<63:8>(v6616), (((v7010 == 0) ? 0x1 : 0x0) & 0x22))
  t131 = zext<?>(v7127)
  t132 = (v7130 * v6979)
  t133 = zext<?>(v7199)
  t134 = zext<?>(v7202)
  t135 = zext<?>(v7210)
  t136 = zext<?>(v7213)
  t137 = zext<?>(v7221)
  t138 = (v7233 + v5349)
  t139 = zext<?>(v7306)
  t140 = zext<?>(v7309)
  t141 = zext<?>(v7318)
  t142 = zext<?>(v7336)
  t143 = zext<?>(v7341)
  t144 = zext<?>(v7352)
  t145 = zext<?>(v7373)
  t146 = (v7241 >> 0x20)
  t147 = zext<?>(v7452)
  t148 = zext<?>(v7461)
  t149 = zext<?>(v7470)
  t150 = zext<?>(v7475)
  t151 = zext<?>(v7486)
  t152 = zext<?>(v7507)
  t153 = (v7760 * v5280)
  t154 = (v7750 - v7768)
  t155 = (v7780 + v7772)
  t156 = (v7804 + v7802)
  t157 = (v7834 + v7768)
  t158 = (v7866 + v7858)
  t159 = (v7868 + v7014)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2058)
  t182 = extract<55:48>(v2058)
  t183 = extract<47:40>(v2058)
  t184 = extract<39:32>(v2058)
  t185 = extract<31:24>(v2058)
  t186 = extract<23:16>(v2058)
  t187 = extract<15:8>(v2058)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2403)
  t224 = extract<55:48>(v2403)
  t225 = extract<47:40>(v2403)
  t226 = extract<39:32>(v2403)
  t227 = extract<31:24>(v2403)
  t228 = extract<23:16>(v2403)
  t229 = extract<15:8>(v2403)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2049)
  t238 = extract<55:48>(v2049)
  t239 = extract<47:40>(v2049)
  t240 = extract<39:32>(v2049)
  t241 = extract<31:24>(v2049)
  t242 = extract<23:16>(v2049)
  t243 = extract<15:8>(v2049)
  t244 = extract<63:56>(v4227)
  t245 = extract<55:48>(v4227)
  t246 = extract<47:40>(v4227)
  t247 = extract<39:32>(v4227)
  t248 = extract<31:24>(v4227)
  t249 = extract<23:16>(v4227)
  t250 = extract<15:8>(v4227)
  t251 = extract<63:56>(v4240)
  t252 = extract<55:48>(v4240)
  t253 = extract<47:40>(v4240)
  t254 = extract<39:32>(v4240)
  t255 = extract<31:24>(v4240)
  t256 = extract<23:16>(v4240)
  t257 = extract<15:8>(v4240)
  t258 = extract<63:56>(v4266)
  t259 = extract<55:48>(v4266)
  t260 = extract<47:40>(v4266)
  t261 = extract<39:32>(v4266)
  t262 = extract<31:24>(v4266)
  t263 = extract<23:16>(v4266)
  t264 = extract<15:8>(v4266)
  t265 = extract<63:56>(v4279)
  t266 = extract<55:48>(v4279)
  t267 = extract<47:40>(v4279)
  t268 = extract<39:32>(v4279)
  t269 = extract<31:24>(v4279)
  t270 = extract<23:16>(v4279)
  t271 = extract<15:8>(v4279)
  t272 = extract<63:56>(v4292)
  t273 = extract<55:48>(v4292)
  t274 = extract<47:40>(v4292)
  t275 = extract<39:32>(v4292)
  t276 = extract<31:24>(v4292)
  t277 = extract<23:16>(v4292)
  t278 = extract<15:8>(v4292)
  t279 = extract<63:56>(v4305)
  t280 = extract<55:48>(v4305)
  t281 = extract<47:40>(v4305)
  t282 = extract<39:32>(v4305)
  t283 = extract<31:24>(v4305)
  t284 = extract<23:16>(v4305)
  t285 = extract<15:8>(v4305)
  t286 = extract<63:56>(v4318)
  t287 = extract<55:48>(v4318)
  t288 = extract<47:40>(v4318)
  t289 = extract<39:32>(v4318)
  t290 = extract<31:24>(v4318)
  t291 = extract<23:16>(v4318)
  t292 = extract<15:8>(v4318)
  t293 = extract<63:56>(v5024)
  t294 = extract<55:48>(v5024)
  t295 = extract<47:40>(v5024)
  t296 = extract<39:32>(v5024)
  t297 = extract<31:24>(v5024)
  t298 = extract<23:16>(v5024)
  t299 = extract<15:8>(v5024)
  t300 = extract<31:0>(v5042)
  t301 = ((v5029 == 1) ? 0x1 : 0x0)
  t302 = (v5044 & 0x1)
  t303 = extract<63:56>(v5133)
  t304 = extract<55:48>(v5133)
  t305 = extract<47:40>(v5133)
  t306 = extract<39:32>(v5133)
  t307 = extract<31:24>(v5133)
  t308 = extract<23:16>(v5133)
  t309 = extract<15:8>(v5133)
  t310 = extract<31:0>(v5151)
  t311 = ((v5138 == 1) ? 0x1 : 0x0)
  t312 = extract<63:56>(v5240)
  t313 = extract<55:48>(v5240)
  t314 = extract<47:40>(v5240)
  t315 = extract<39:32>(v5240)
  t316 = extract<31:24>(v5240)
  t317 = extract<23:16>(v5240)
  t318 = extract<15:8>(v5240)
  t319 = ((v5245 == 1) ? 0x1 : 0x0)
  t320 = extract<31:0>(v5260)
  t321 = (v5153 & extract<31:0>(v5260))
  t322 = (v5271 & v5109)
  t323 = extract<63:56>(v5280)
  t324 = extract<55:48>(v5280)
  t325 = extract<47:40>(v5280)
  t326 = extract<39:32>(v5280)
  t327 = extract<31:24>(v5279)
  t328 = extract<23:16>(v5279)
  t329 = extract<15:8>(v5279)
  t330 = extract<63:56>(v5349)
  t331 = extract<55:48>(v5349)
  t332 = extract<47:40>(v5349)
  t333 = extract<39:32>(v5349)
  t334 = extract<31:24>(v5349)
  t335 = extract<23:16>(v5349)
  t336 = extract<15:8>(v5349)
  t337 = extract<63:56>(v5921)
  t338 = extract<55:48>(v5921)
  t339 = extract<47:40>(v5921)
  t340 = extract<39:32>(v5921)
  t341 = extract<31:24>(v5921)
  t342 = extract<23:16>(v5921)
  t343 = extract<15:8>(v5921)
  t344 = extract<63:56>(v6100)
  t345 = extract<55:48>(v6100)
  t346 = extract<47:40>(v6100)
  t347 = extract<39:32>(v6100)
  t348 = extract<31:24>(v6100)
  t349 = extract<23:16>(v6100)
  t350 = extract<15:8>(v6100)
  t351 = extract<63:56>(v6327)
  t352 = extract<55:48>(v6327)
  t353 = extract<47:40>(v6327)
  t354 = extract<39:32>(v6327)
  t355 = extract<31:24>(v6327)
  t356 = extract<23:16>(v6327)
  t357 = extract<15:8>(v6327)
  t358 = extract<63:56>(v6440)
  t359 = extract<55:48>(v6440)
  t360 = extract<47:40>(v6440)
  t361 = extract<39:32>(v6440)
  t362 = extract<31:24>(v6440)
  t363 = extract<23:16>(v6440)
  t364 = extract<15:8>(v6440)
  t365 = extract<63:56>(v7014)
  t366 = extract<55:48>(v7014)
  t367 = extract<47:40>(v7014)
  t368 = extract<39:32>(v7014)
  t369 = extract<31:24>(v7014)
  t370 = extract<23:16>(v7014)
  t371 = extract<15:8>(v7014)
  t372 = extract<63:56>(v7027)
  t373 = extract<55:48>(v7027)
  t374 = extract<47:40>(v7027)
  t375 = extract<39:32>(v7027)
  t376 = extract<31:24>(v7027)
  t377 = extract<23:16>(v7027)
  t378 = extract<15:8>(v7027)
  t379 = extract<63:56>(v6202)
  t380 = extract<55:48>(v6202)
  t381 = extract<47:40>(v6202)
  t382 = extract<39:32>(v6202)
  t383 = extract<31:24>(v6202)
  t384 = extract<23:16>(v6202)
  t385 = extract<15:8>(v6202)
  t386 = extract<63:56>(v7051)
  t387 = extract<55:48>(v7051)
  t388 = extract<47:40>(v7051)
  t389 = extract<39:32>(v7051)
  t390 = extract<31:24>(v7051)
  t391 = extract<23:16>(v7051)
  t392 = extract<15:8>(v7051)
  t393 = extract<63:56>(v7064)
  t394 = extract<55:48>(v7064)
  t395 = extract<47:40>(v7064)
  t396 = extract<39:32>(v7064)
  t397 = extract<31:24>(v7064)
  t398 = extract<23:16>(v7064)
  t399 = extract<15:8>(v7064)
  t400 = extract<63:56>(v6616)
  t401 = extract<55:48>(v6616)
  t402 = extract<47:40>(v6616)
  t403 = extract<39:32>(v6616)
  t404 = extract<31:24>(v6616)
  t405 = extract<23:16>(v6616)
  t406 = extract<15:8>(v6616)
  t407 = extract<63:56>(v6912)
  t408 = extract<55:48>(v6912)
  t409 = extract<47:40>(v6912)
  t410 = extract<39:32>(v6912)
  t411 = extract<31:24>(v6912)
  t412 = extract<23:16>(v6912)
  t413 = extract<15:8>(v6912)
  t414 = extract<63:56>(v6963)
  t415 = extract<55:48>(v6963)
  t416 = extract<47:40>(v6963)
  t417 = extract<39:32>(v6963)
  t418 = extract<31:24>(v6963)
  t419 = extract<23:16>(v6963)
  t420 = extract<15:8>(v6963)
  t421 = (((v7010 == 0) ? 0x1 : 0x0) & 0x22)
  t422 = zext<?>(v7126)
  t423 = extract<63:56>(v7141)
  t424 = extract<55:48>(v7141)
  t425 = extract<47:40>(v7141)
  t426 = extract<39:32>(v7141)
  t427 = extract<31:24>(v7141)
  t428 = extract<23:16>(v7141)
  t429 = extract<15:8>(v7141)
  t430 = (v7199 & 0x1)
  t431 = (v7210 & extract<31:0>(v5151))
  t432 = (v7213 & v7202)
  t433 = extract<31:0>(v7241)
  t434 = (v7306 - 0x88dc6fef)
  t435 = (v7309 + 0x88dc6fe8)
  t436 = (v7318 * v7221)
  t437 = (v7336 + 0x88dc6fef)
  t438 = (0xf4e7f145 - v7341)
  t439 = (v7341 + 0x77239018)
  t440 = extract<31:24>(v7373)
  t441 = extract<23:16>(v7373)
  t442 = extract<15:8>(v7373)
  t443 = (extract<31:0>(v7445) - 0x5cf27731)
  t444 = (v7452 + 0x5cf27731)
  t445 = (v7461 * v7221)
  t446 = (v7470 + 0x5cf27731)
  t447 = (0x53df8a69 - v7475)
  t448 = (v7475 + 0xa30d88cf)
  t449 = extract<31:24>(v7507)
  t450 = extract<23:16>(v7507)
  t451 = extract<15:8>(v7507)
  t452 = extract<7:0>(v7507)
  t453 = extract<7:0>(v7944)
  t454 = (0x2 * extract<7:0>(v7944))
  t455 = (0x3 * extract<7:0>(v7944))
  t456 = (0x4 * extract<7:0>(v7944))
  t457 = (0x5 * extract<7:0>(v7944))
  t458 = (0x6 * extract<7:0>(v7944))
  t459 = (0x7 * extract<7:0>(v7944))
  t460 = (0x8 * extract<7:0>(v7944))
  t461 = (0x9 * extract<7:0>(v7944))
  t462 = (0xa * extract<7:0>(v7944))
  t463 = (0xb * extract<7:0>(v7944))
  t464 = (0xc * extract<7:0>(v7944))
  t465 = (0xd * extract<7:0>(v7944))
  t466 = (0xe * extract<7:0>(v7944))
  t467 = (0xf * extract<7:0>(v7944))
  t468 = (0x10 * extract<7:0>(v7944))
  t469 = (0x11 * extract<7:0>(v7944))
  t470 = (0x12 * extract<7:0>(v7944))
  t471 = (0x13 * extract<7:0>(v7944))
  t472 = (0x14 * extract<7:0>(v7944))
  t473 = (0x15 * extract<7:0>(v7944))
  t474 = (0x16 * extract<7:0>(v7944))
  t475 = (0x17 * extract<7:0>(v7944))
  t476 = (0x18 * extract<7:0>(v7944))
  t477 = (0x19 * extract<7:0>(v7944))
  t478 = (0x1a * extract<7:0>(v7944))
  t479 = (0x1b * extract<7:0>(v7944))
  t480 = (0x1c * extract<7:0>(v7944))
  t481 = (0x1d * extract<7:0>(v7944))
  t482 = (0x1e * extract<7:0>(v7944))
  t483 = (0x1f * extract<7:0>(v7944))
  t484 = (0x20 * extract<7:0>(v7944))
  t485 = (0x21 * extract<7:0>(v7944))
  t486 = (0x22 * extract<7:0>(v7944))
  t487 = (0x23 * extract<7:0>(v7944))
  t488 = (0x24 * extract<7:0>(v7944))
  t489 = (0x25 * extract<7:0>(v7944))
  t490 = (0x26 * extract<7:0>(v7944))
  t491 = (0x27 * extract<7:0>(v7944))
  t492 = (0x28 * extract<7:0>(v7944))
  t493 = (0x29 * extract<7:0>(v7944))
  t494 = (0x2a * extract<7:0>(v7944))
  t495 = (0x2b * extract<7:0>(v7944))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140facdba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140732f13: mov rbp, rsp
    rbp = v2770;

    // 0x140732f1d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140732f25: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140732f2d: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140732f4c: mov rax, rcx
    rax = v2809;

    // 0x140732fc0: add r11, rdx
    r11 = v2943;

    // 0x140732fef: add rsi, rdx
    rsi = v3012;

    // 0x140732ffb: mov r9, r8
    r9 = v2794;

    // 0x140733013: mov r13, rdx
    r13 = v3075;

    // 0x140733028: add r13, r12
    r13 = v3099;

    // 0x140733032: mov r15, rbx
    r15 = v3111;

    // 0x140733039: add r15, r13
    r15 = v3103;

    // 0x140733049: add rax, rax
    rax = v3134;

    // 0x140733056: add rcx, r15
    rcx = v3149;

    // 0x140733059: mov rdi, rcx
    rdi = v3151;

    // 0x14073305c: sub rcx, rax
    rcx = v3151;

    // 0x1407330a4: mov r14, r11
    r14 = v3219;

    // 0x1407330ab: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x14073314a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2794;

    // 0x14073314e: mov rdx, r12
    rdx = v3492;

    // 0x140733151: xor rdx, rax
    rdx = v3490;

    // 0x140733158: mov rcx, rdx
    rcx = v3503;

    // 0x14073315f: mov rdi, rdx
    rdi = v3503;

    // 0x140733176: mov r8, r12
    r8 = v3492;

    // 0x140733179: xor r8, rsi
    r8 = v3539;

    // 0x140733180: mov rcx, r8
    rcx = v3550;

    // 0x140733187: mov rdx, r8
    rdx = v3550;

    // 0x1407331a9: mov rsi, r12
    rsi = v3492;

    // 0x1407331ac: xor rsi, rax
    rsi = v3601;

    // 0x1407331b3: mov rcx, rsi
    rcx = v3612;

    // 0x1407331ba: mov r9, rsi
    r9 = v3612;

    // 0x1407331f2: mov rdi, r12
    rdi = v3492;

    // 0x1407331f5: xor rdi, rax
    rdi = v3678;

    // 0x1407331fc: mov rcx, rdi
    rcx = v3689;

    // 0x140733203: mov r9, rdi
    r9 = v3689;

    // 0x140733236: mov rdi, r12
    rdi = v3492;

    // 0x140733239: xor rdi, rsi
    rdi = v3761;

    // 0x140733240: mov rcx, rdi
    rcx = v3772;

    // 0x140733247: mov r9, rdi
    r9 = v3772;

    // 0x140733280: mov r9, qword ptr [rbp - 0x18]
    r9 = v2796;

    // 0x1407332a9: mov rsi, r12
    rsi = v3492;

    // 0x1407332ac: xor rsi, rax
    rsi = v3884;

    // 0x1407332b3: mov rcx, rsi
    rcx = v3895;

    // 0x1407332ba: mov rdx, rsi
    rdx = v3895;

    // 0x1407332d5: mov rsi, r12
    rsi = v3492;

    // 0x1407332d8: xor rsi, rax
    rsi = v3935;

    // 0x1407332df: mov rcx, rsi
    rcx = v3946;

    // 0x1407332e6: mov r8, rsi
    r8 = v3946;

    // 0x140733317: sub r14, r11
    r14 = v4029;

    // 0x140733321: imul r14, rax
    r14 = v4039;

    // 0x14073334c: mov rsi, r12
    rsi = v3492;

    // 0x14073334f: xor rsi, rax
    rsi = v4086;

    // 0x140733356: mov rcx, rsi
    rcx = v4097;

    // 0x14073335d: mov r8, rsi
    r8 = v4097;

    // 0x140733396: mov rsi, r12
    rsi = v3492;

    // 0x140733399: xor rsi, rax
    rsi = v4172;

    // 0x1407333a0: mov rcx, rsi
    rcx = v4183;

    // 0x1407333a7: mov r8, rsi
    r8 = v4183;

    // 0x1407333b1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1407333b8: mov r15, qword ptr [rcx]
    r15 = v2710;

    // 0x1407333c2: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x1407333ca: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x1407333d5: mov rdi, qword ptr [rcx + 0xc0]
    rdi = v2390;

    // 0x1407333e3: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x1407333ee: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x1407333fc: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x14073340a: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x140733418: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x140733430: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3191;

    // 0x140733434: mov r10, qword ptr [rbp - 0x10]
    r10 = v2951;

    // 0x14073346f: mov r8, rdi
    r8 = v4403;

    // 0x140733472: xor r8, rax
    r8 = v4405;

    // 0x140733479: mov rcx, r8
    rcx = v4416;

    // 0x140733480: mov rsi, r8
    rsi = v4416;

    // 0x140733497: mov r10, rdi
    r10 = v4403;

    // 0x14073349a: xor r10, r9
    r10 = v4452;

    // 0x1407334a1: mov rcx, r10
    rcx = v4463;

    // 0x1407334a8: mov r8, r10
    r8 = v4463;

    // 0x1407334ca: mov r9, rdi
    r9 = v4403;

    // 0x1407334cd: xor r9, rax
    r9 = v4514;

    // 0x1407334d4: mov rcx, r9
    rcx = v4525;

    // 0x1407334db: mov r10, r9
    r10 = v4525;

    // 0x140733512: or r8, rcx
    r8 = v4556;

    // 0x140733522: mov r8, rdi
    r8 = v4403;

    // 0x14073352c: xor r8, rdx
    r8 = v4615;

    // 0x140733533: mov rcx, r8
    rcx = v4637;

    // 0x14073353a: mov r9, r8
    r9 = v4637;

    // 0x140733572: xor rdi, rax
    rdi = v4712;

    // 0x140733579: mov rcx, rdi
    rcx = v4721;

    // 0x140733580: mov r8, rdi
    r8 = v4721;

    // 0x14073359b: lea rax, [r11 + r15]
    rax = v4214;

    // 0x1407335a6: add r11, r14
    r11 = v4047;

    // 0x1407335a9: mov rax, r8
    rax = v4761;

    // 0x1407335b9: mov r9, qword ptr [rbp - 0x98]
    r9 = v4305;

    // 0x1407335c0: mov rsi, r9
    rsi = v4812;

    // 0x1407335c3: xor rsi, rdx
    rsi = t1;

    // 0x1407335c6: imul rsi, rdx
    rsi = t2;

    // 0x1407335ca: mov rcx, rsi
    rcx = v4823;

    // 0x1407335cd: shr rcx, 0x3c
    rcx = t3;

    // 0x1407335d1: mov r8, rsi
    r8 = v4823;

    // 0x1407335d4: shr r8, 0x20
    r8 = t4;

    // 0x1407335d8: shr r8, cl
    r8 = t5;

    // 0x1407335e8: xor r8, rsi
    r8 = t6;

    // 0x1407335eb: imul r8, rdx
    r8 = t7;

    // 0x1407335f9: mov rdx, r9
    rdx = v4812;

    // 0x1407335fc: xor rdx, rax
    rdx = t8;

    // 0x1407335ff: imul rdx, rax
    rdx = t9;

    // 0x140733603: mov rcx, rdx
    rcx = v4884;

    // 0x140733606: shr rcx, 0x3c
    rcx = t10;

    // 0x14073360a: mov rsi, rdx
    rsi = v4884;

    // 0x14073360d: shr rsi, 0x20
    rsi = t11;

    // 0x140733611: shr rsi, cl
    rsi = t12;

    // 0x140733614: xor rsi, rdx
    rsi = t13;

    // 0x140733617: imul rsi, rax
    rsi = t14;

    // 0x140733625: imul r15, r10
    r15 = v4854;

    // 0x14073364c: imul r15, rax
    r15 = v4996;

    // 0x140733650: xor rsi, r8
    rsi = t15;

    // 0x14073365f: xor rcx, rsi
    rcx = t16;

    // 0x140733669: sete al
    rax = t17;

    // 0x14073366c: mov ebx, eax
    rbx = t18;

    // 0x14073367b: mov rdx, r9
    rdx = v4812;

    // 0x14073367e: mov r10, r9
    r10 = v4812;

    // 0x140733681: xor rdx, rax
    rdx = t19;

    // 0x140733684: imul rdx, rax
    rdx = t20;

    // 0x140733688: mov rcx, rdx
    rcx = v5067;

    // 0x14073368b: shr rcx, 0x3c
    rcx = t21;

    // 0x14073368f: mov rsi, rdx
    rsi = v5067;

    // 0x140733692: shr rsi, 0x20
    rsi = t22;

    // 0x140733696: shr rsi, cl
    rsi = t23;

    // 0x140733699: xor rsi, rdx
    rsi = t24;

    // 0x14073369c: imul rsi, rax
    rsi = t25;

    // 0x1407336a0: mov edx, ebx
    rdx = t18;

    // 0x1407336a2: and edx, edi
    rdx = t26;

    // 0x1407336a4: xor rsi, r8
    rsi = t27;

    // 0x1407336b3: xor rcx, rsi
    rcx = t28;

    // 0x1407336bd: sete al
    rax = t29;

    // 0x1407336c0: mov ebx, eax
    rbx = t30;

    // 0x1407336cf: mov rsi, r9
    rsi = v4812;

    // 0x1407336d2: xor rsi, rax
    rsi = t31;

    // 0x1407336d5: imul rsi, rax
    rsi = t32;

    // 0x1407336d9: mov rcx, rsi
    rcx = v5174;

    // 0x1407336dc: shr rcx, 0x3c
    rcx = t33;

    // 0x1407336e0: mov r9, rsi
    r9 = v5174;

    // 0x1407336e3: shr r9, 0x20
    r9 = t34;

    // 0x1407336e7: shr r9, cl
    r9 = t35;

    // 0x1407336f4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3472;

    // 0x1407336fb: mov r13, qword ptr [rbp - 0x30]
    r13 = v3020;

    // 0x140733703: xor r9, rsi
    r9 = t36;

    // 0x140733706: imul r9, rax
    r9 = t37;

    // 0x14073370a: xor r9, r8
    r9 = t38;

    // 0x140733717: xor rax, r9
    rax = t39;

    // 0x140733726: sete cl
    rcx = t40;

    // 0x14073372c: mov eax, ebx
    rax = t30;

    // 0x14073372e: and eax, ecx
    rax = t41;

    // 0x140733730: and eax, edx
    rax = t42;

    // 0x140733732: mov rsi, rax
    rsi = v5280;

    // 0x140733743: xor r10, rax
    r10 = t43;

    // 0x140733746: imul r10, rax
    r10 = t44;

    // 0x14073374a: mov rcx, r10
    rcx = v5309;

    // 0x14073374d: shr rcx, 0x3c
    rcx = t45;

    // 0x140733751: mov rdi, r10
    rdi = v5309;

    // 0x140733754: shr rdi, 0x20
    rdi = t46;

    // 0x140733758: shr rdi, cl
    rdi = t47;

    // 0x14073375b: xor rdi, r10
    rdi = t48;

    // 0x14073375e: imul rdi, rax
    rdi = t49;

    // 0x140733762: xor rdi, r8
    rdi = t50;

    // 0x14073376c: mov rax, rdi
    rax = v5349;

    // 0x14073376f: mov rdi, r11
    rdi = v4986;

    // 0x140733779: sub rax, r11
    rax = t51;

    // 0x14073377c: sub rax, r15
    rax = t52;

    // 0x140733789: add r11, rax
    r11 = t53;

    // 0x140733796: mov rdx, r12
    rdx = v3492;

    // 0x140733799: xor rdx, rax
    rdx = v5408;

    // 0x1407337a0: mov rcx, rdx
    rcx = v5419;

    // 0x1407337a7: mov r8, rdx
    r8 = v5419;

    // 0x1407337b1: imul r11, rsi
    r11 = t54;

    // 0x1407337b5: lea rbx, [r15 + r11]
    rbx = t55;

    // 0x1407337c6: sub r9, rbx
    r9 = t56;

    // 0x1407337da: mov r13, r12
    r13 = v3492;

    // 0x1407337dd: mov rsi, r12
    rsi = v3492;

    // 0x1407337e0: xor r13, rax
    r13 = v5483;

    // 0x1407337e7: mov rcx, r13
    rcx = v5496;

    // 0x1407337ee: mov rdx, r13
    rdx = v5496;

    // 0x1407337ff: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x140733843: mov rax, r12
    rax = v3492;

    // 0x140733846: xor rax, rdi
    rax = v5605;

    // 0x14073384d: mov rcx, rax
    rcx = v5616;

    // 0x140733854: mov r8, rax
    r8 = v5616;

    // 0x140733887: xor r12, r10
    r12 = v5689;

    // 0x14073388e: mov rcx, r12
    rcx = v5698;

    // 0x140733895: mov r8, r12
    r8 = v5698;

    // 0x1407338c0: mov r10, rcx
    r10 = v5759;

    // 0x1407338cd: xor rsi, rax
    rsi = v5768;

    // 0x1407338d4: mov rcx, rsi
    rcx = v5777;

    // 0x1407338db: mov r8, rsi
    r8 = v5777;

    // 0x1407338fc: sub r8, r11
    r8 = t57;

    // 0x1407338ff: sub r8, r9
    r8 = v5847;

    // 0x14073390c: add rax, r8
    rax = t58;

    // 0x14073391a: add r14, rbx
    r14 = t59;

    // 0x14073391d: add r14, r9
    r14 = v5889;

    // 0x14073392a: add rcx, r14
    rcx = t60;

    // 0x140733931: mov rbx, r10
    rbx = v5806;

    // 0x140733934: add rcx, rax
    rcx = v5907;

    // 0x140733949: mov r9, qword ptr [rbp - 0x48]
    r9 = v4227;

    // 0x14073394d: imul r8, r9
    r8 = t61;

    // 0x140733951: mov r11, qword ptr [rbp - 0x10]
    r11 = v4931;

    // 0x140733955: mov rax, r11
    rax = v5950;

    // 0x140733958: mov r10, qword ptr [rbp - 0x50]
    r10 = v4011;

    // 0x14073395f: mov rdx, rax
    rdx = v5956;

    // 0x140733962: imul rdx, r9
    rdx = v5944;

    // 0x140733970: mov rcx, rdx
    rcx = v5965;

    // 0x140733973: imul rcx, rsi
    rcx = t62;

    // 0x140733977: add rcx, r8
    rcx = t63;

    // 0x140733988: imul rdx, rdi
    rdx = t64;

    // 0x140733990: imul rdi, r9
    rdi = t65;

    // 0x14073399b: add r8, rdi
    r8 = t66;

    // 0x1407339a8: add rdi, r8
    rdi = t67;

    // 0x1407339ab: mov r8, r9
    r8 = v5944;

    // 0x1407339ae: imul r8, rsi
    r8 = t68;

    // 0x1407339b2: add rdi, rdx
    rdi = t69;

    // 0x1407339b5: add r8, rdx
    r8 = t70;

    // 0x1407339b8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5280;

    // 0x1407339bc: or rdx, qword ptr [rbp - 0xa0]
    rdx = t71;

    // 0x1407339c3: imul rdi, rdx
    rdi = t72;

    // 0x1407339c7: add rcx, rdi
    rcx = t73;

    // 0x1407339ca: sub r8, rdi
    r8 = t74;

    // 0x1407339cd: mov rsi, rbx
    rsi = v5919;

    // 0x1407339d0: mov r12, rbx
    r12 = v5919;

    // 0x1407339d3: mov r9, qword ptr [rbp - 0x90]
    r9 = v5562;

    // 0x1407339da: or rsi, r9
    rsi = v6085;

    // 0x1407339e1: mov rbx, rsi
    rbx = v6087;

    // 0x1407339e4: add r8, rcx
    r8 = v6065;

    // 0x1407339eb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4240;

    // 0x1407339f2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4292;

    // 0x1407339f9: sub rdi, rsi
    rdi = t75;

    // 0x1407339fc: mov rcx, r11
    rcx = v5950;

    // 0x1407339ff: imul rdi, r11
    rdi = v6123;

    // 0x140733a03: mov r11, qword ptr [rbp - 0x60]
    r11 = v3191;

    // 0x140733a07: mov r14, r11
    r14 = v6137;

    // 0x140733a0a: sub r14, rsi
    r14 = t76;

    // 0x140733a0d: sub r14, rdi
    r14 = t77;

    // 0x140733a10: imul r14, rdx
    r14 = t78;

    // 0x140733a14: add r14, rdi
    r14 = t79;

    // 0x140733a17: add rsi, r14
    rsi = t80;

    // 0x140733a1a: neg r14
    r14 = t81;

    // 0x140733a21: mov r15, rbx
    r15 = v6098;

    // 0x140733a28: add r14, rsi
    r14 = v6169;

    // 0x140733a39: mov r13, qword ptr [rbp - 0x68]
    r13 = v2792;

    // 0x140733a41: mov r8, rdx
    r8 = v6054;

    // 0x140733a44: or r8, r10
    r8 = t82;

    // 0x140733a47: or r8, rcx
    r8 = t83;

    // 0x140733a4a: imul r8, r13
    r8 = t84;

    // 0x140733a58: mov rcx, r8
    rcx = v6236;

    // 0x140733a5b: imul rcx, r10
    rcx = t85;

    // 0x140733a5f: add rcx, rdi
    rcx = t86;

    // 0x140733a62: imul r8, rsi
    r8 = t87;

    // 0x140733a78: add rsi, r8
    rsi = t88;

    // 0x140733a7b: add r13, r8
    r13 = t89;

    // 0x140733a82: mov rbx, r9
    rbx = v6085;

    // 0x140733a85: add rcx, rsi
    rcx = v6248;

    // 0x140733a88: mov rdi, r13
    rdi = v6278;

    // 0x140733a8b: sub rdi, rsi
    rdi = v6300;

    // 0x140733a92: mov r9, r12
    r9 = v6083;

    // 0x140733a9c: add rdi, rcx
    rdi = v6292;

    // 0x140733ab1: mov r13, qword ptr [rbp - 0x58]
    r13 = v4266;

    // 0x140733ab5: imul rdi, r13
    rdi = t90;

    // 0x140733ab9: imul rax, r13
    rax = v6350;

    // 0x140733ac7: mov rcx, rax
    rcx = v6356;

    // 0x140733aca: imul rcx, r8
    rcx = t91;

    // 0x140733ace: add rcx, rdi
    rcx = t92;

    // 0x140733ad1: imul rax, rsi
    rax = t93;

    // 0x140733ad9: mov rdi, r13
    rdi = v6350;

    // 0x140733adc: imul rsi, r13
    rsi = t94;

    // 0x140733ae0: imul rdi, r8
    rdi = t95;

    // 0x140733ae4: add rsi, r11
    rsi = v6384;

    // 0x140733ae7: add rsi, rax
    rsi = t96;

    // 0x140733aea: add rdi, rax
    rdi = t97;

    // 0x140733aed: imul rsi, rdx
    rsi = t98;

    // 0x140733af1: add rcx, rsi
    rcx = t99;

    // 0x140733af4: sub rdi, rsi
    rdi = t100;

    // 0x140733afb: add rdi, rcx
    rdi = v6420;

    // 0x140733b10: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x140733b18: mov cl, byte ptr [rbp - 2]
    rcx = t101;

    // 0x140733b1b: or cl, byte ptr [rbp - 1]
    rcx = t102;

    // 0x140733b24: mov r13, qword ptr [rbp - 0x10]
    r13 = v4931;

    // 0x140733b28: or rcx, r13
    rcx = v6487;

    // 0x140733b39: mov rsi, rcx
    rsi = v6496;

    // 0x140733b40: add rsi, rdi
    rsi = v6465;

    // 0x140733b4f: add rax, qword ptr [rbp - 0xb8]
    rax = v3472;

    // 0x140733b68: add rax, rcx
    rax = v6526;

    // 0x140733b6b: imul rax, rdx
    rax = t103;

    // 0x140733b6f: sub rcx, rax
    rcx = t104;

    // 0x140733b72: add rdi, rcx
    rdi = v6556;

    // 0x140733b75: add r10, rcx
    r10 = v6556;

    // 0x140733b78: mov rcx, r10
    rcx = v6572;

    // 0x140733b7b: add rax, rsi
    rax = v6552;

    // 0x140733b82: mov r12, rbx
    r12 = v6290;

    // 0x140733b85: sub rcx, rdi
    rcx = v6580;

    // 0x140733b88: add rax, rdi
    rax = v6582;

    // 0x140733b8f: add rax, rcx
    rax = v6604;

    // 0x140733ba0: mov r9, qword ptr [rbp - 0x110]
    r9 = v4279;

    // 0x140733ba7: imul rsi, r9
    rsi = t105;

    // 0x140733bab: mov r15, qword ptr [rbp - 0x50]
    r15 = v4011;

    // 0x140733baf: imul r15, r9
    r15 = v6628;

    // 0x140733bbd: mov r11, r15
    r11 = v6636;

    // 0x140733bc0: imul r11, rdi
    r11 = t106;

    // 0x140733bc4: add r11, rsi
    r11 = t107;

    // 0x140733bc7: imul r15, rcx
    r15 = t108;

    // 0x140733bd5: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4403;

    // 0x140733bdc: mov r8, rbx
    r8 = v6662;

    // 0x140733bdf: xor r8, rsi
    r8 = v6660;

    // 0x140733be6: mov rcx, r8
    rcx = v6673;

    // 0x140733bed: mov r10, r8
    r10 = v6673;

    // 0x140733c08: xor rbx, r8
    rbx = v6713;

    // 0x140733c0f: mov rcx, rbx
    rcx = v6722;

    // 0x140733c16: mov rsi, rbx
    rsi = v6722;

    // 0x140733c27: mov rcx, r10
    rcx = v6709;

    // 0x140733c3e: imul rcx, r9
    rcx = t109;

    // 0x140733c42: add rcx, r15
    rcx = t110;

    // 0x140733c4f: add rbx, rcx
    rbx = t111;

    // 0x140733c52: add rbx, r8
    rbx = t112;

    // 0x140733c55: imul rbx, r13
    rbx = v6804;

    // 0x140733c59: add r11, rbx
    r11 = t113;

    // 0x140733c5c: sub r15, rbx
    r15 = t114;

    // 0x140733c5f: imul rdi, r9
    rdi = t115;

    // 0x140733c6d: imul rcx, r9
    rcx = t116;

    // 0x140733c71: add rdi, r15
    rdi = t117;

    // 0x140733c74: add rcx, r15
    rcx = t118;

    // 0x140733c77: imul rdx, rdi
    rdx = t119;

    // 0x140733c7b: add r11, rdx
    r11 = t120;

    // 0x140733c7e: sub rcx, rdx
    rcx = t121;

    // 0x140733c81: sub rdi, rdx
    rdi = t122;

    // 0x140733c88: add r11, rcx
    r11 = v6862;

    // 0x140733c8b: sub rdi, rcx
    rdi = v6878;

    // 0x140733c8e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6083;

    // 0x140733c99: add rdi, r11
    rdi = v6890;

    // 0x140733c9f: mov r9b, byte ptr [rbp - 1]
    r9 = t123;

    // 0x140733cac: or rcx, r12
    rcx = v6933;

    // 0x140733cb9: imul rdx, rcx
    rdx = v6947;

    // 0x140733cca: imul rcx, qword ptr [rbp - 0x98]
    rcx = v4305;

    // 0x140733cd2: mov r8, qword ptr [rbp - 0x120]
    r8 = v4318;

    // 0x140733cd9: sub r8, qword ptr [rbp - 0x130]
    r8 = t124;

    // 0x140733cea: add rdx, r8
    rdx = t125;

    // 0x140733ced: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5240;

    // 0x140733cf4: or r8, qword ptr [rbp - 0xf0]
    r8 = t126;

    // 0x140733cfb: mov bl, byte ptr [rbp - 4]
    rbx = t127;

    // 0x140733cfe: or r9b, bl
    r9 = t123;

    // 0x140733d01: or r8, qword ptr [rbp - 0x108]
    r8 = t128;

    // 0x140733d08: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x140733d0f: mov r13, qword ptr [rbp - 0x38]
    r13 = v5921;

    // 0x140733d16: mov r8, qword ptr [rbp - 0x48]
    r8 = v6100;

    // 0x140733d22: mov r8, qword ptr [rbp - 0x68]
    r8 = v6327;

    // 0x140733d2d: mov r8, qword ptr [rbp - 0x58]
    r8 = v6440;

    // 0x140733d4d: setne al
    rax = t129;

    // 0x140733d50: or al, bl
    rax = t129;

    // 0x140733d52: and al, r9b
    rax = t130;

    // 0x140733d55: movzx eax, al
    rax = t131;

    // 0x140733d58: or rax, qword ptr [rbp - 0x18]
    rax = v7128;

    // 0x140733d5c: imul rax, rdx
    rax = t132;

    // 0x140733d60: add rax, qword ptr [rbp - 0x60]
    rax = v7137;

    // 0x140733d89: mov eax, dword ptr [rbp - 0x6c]
    rax = t133;

    // 0x140733d8c: and eax, dword ptr [rbp - 0x1c]
    rax = t134;

    // 0x140733d8f: mov r10d, dword ptr [rbp - 0x74]
    r10 = t135;

    // 0x140733d93: and r10d, dword ptr [rbp - 0x70]
    r10 = t136;

    // 0x140733d97: and r10d, eax
    r10 = t137;

    // 0x140733da4: mov r15, qword ptr [rbp - 0x118]
    r15 = v4214;

    // 0x140733dae: add rax, qword ptr [rbp - 0x100]
    rax = t138;

    // 0x140733dca: mov r8, qword ptr [rbp - 0x50]
    r8 = v4011;

    // 0x140733de8: mov edi, eax
    rdi = t139;

    // 0x140733dea: sub edi, ebx
    rdi = t140;

    // 0x140733dec: add edi, edx
    rdi = t141;

    // 0x140733df6: imul edi, r10d
    rdi = t142;

    // 0x140733dfa: add edi, ebx
    rdi = t143;

    // 0x140733e01: sub edx, edi
    rdx = t144;

    // 0x140733e07: add edx, edi
    rdx = t143;

    // 0x140733e09: add edx, 0x77239018
    rdx = t145;

    // 0x140733e39: shr rax, 0x20
    rax = t146;

    // 0x140733e3d: sub eax, esi
    rax = t147;

    // 0x140733e3f: add eax, edx
    rax = t148;

    // 0x140733e41: imul eax, r10d
    rax = t149;

    // 0x140733e45: add eax, esi
    rax = t150;

    // 0x140733e4c: sub ecx, eax
    rcx = t151;

    // 0x140733e52: add eax, ecx
    rax = t150;

    // 0x140733e54: add eax, 0xa30d88cf
    rax = t152;

    // 0x140733e60: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4253;

    // 0x140733efc: mov rcx, r8
    rcx = v7263;

    // 0x140733eff: imul rax, r8
    rax = v7700;

    // 0x140733f0d: imul r8, rcx
    r8 = v7708;

    // 0x140733f1e: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7716;

    // 0x140733f33: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7738;

    // 0x140733f4b: imul rsi, qword ptr [rbp - 0x30]
    rsi = t153;

    // 0x140733f50: sub r8, rsi
    r8 = t154;

    // 0x140733f5d: add rdi, r8
    rdi = t155;

    // 0x140733f68: sub r8, rdi
    r8 = v7772;

    // 0x140733f6b: mov r9, r8
    r9 = v7794;

    // 0x140733f78: add r8, r9
    r8 = t156;

    // 0x140733f88: add rax, rsi
    rax = t157;

    // 0x140733f8b: add rax, rdi
    rax = v7842;

    // 0x140733f8e: add rax, r8
    rax = v7850;

    // 0x140733f9b: add rcx, rax
    rcx = t158;

    // 0x140733f9e: add rcx, r13
    rcx = t159;

    // 0x140733fa1: mov r12, r11
    r12 = v7012;

    // 0x140733fab: pop rbp
    rbp = v2057;

    // 0x14045bf61: mov rsp, r12
    rsp = v7884;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7027;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6202;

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
    r9 = v7064;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6616;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6912;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6963;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7141;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045bf71: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee77 = t167;
    *(uint8_t*)0x7fff001fee76 = t168;
    *(uint8_t*)0x7fff001fee75 = t169;
    *(uint8_t*)0x7fff001fee74 = t170;
    *(uint8_t*)0x7fff001fee73 = t171;
    *(uint8_t*)0x7fff001fee72 = t172;
    *(uint8_t*)0x7fff001fee71 = t173;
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
    *(uint8_t*)0x7fff001fee97 = t174;
    *(uint8_t*)0x7fff001fee96 = t175;
    *(uint8_t*)0x7fff001fee95 = t176;
    *(uint8_t*)0x7fff001fee94 = t177;
    *(uint8_t*)0x7fff001fee93 = t178;
    *(uint8_t*)0x7fff001fee92 = t179;
    *(uint8_t*)0x7fff001fee91 = t180;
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
    *(uint8_t*)0x7fff001feecf = t181;
    *(uint8_t*)0x7fff001feece = t182;
    *(uint8_t*)0x7fff001feecd = t183;
    *(uint8_t*)0x7fff001feecc = t184;
    *(uint8_t*)0x7fff001feecb = t185;
    *(uint8_t*)0x7fff001feeca = t186;
    *(uint8_t*)0x7fff001feec9 = t187;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001fef2f = t195;
    *(uint8_t*)0x7fff001fef2e = t196;
    *(uint8_t*)0x7fff001fef2d = t197;
    *(uint8_t*)0x7fff001fef2c = t198;
    *(uint8_t*)0x7fff001fef2b = t199;
    *(uint8_t*)0x7fff001fef2a = t200;
    *(uint8_t*)0x7fff001fef29 = t201;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t202;
    *(uint8_t*)0x7fff001fef3e = t203;
    *(uint8_t*)0x7fff001fef3d = t204;
    *(uint8_t*)0x7fff001fef3c = t205;
    *(uint8_t*)0x7fff001fef3b = t206;
    *(uint8_t*)0x7fff001fef3a = t207;
    *(uint8_t*)0x7fff001fef39 = t208;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t209;
    *(uint8_t*)0x7fff001fef46 = t210;
    *(uint8_t*)0x7fff001fef45 = t211;
    *(uint8_t*)0x7fff001fef44 = t212;
    *(uint8_t*)0x7fff001fef43 = t213;
    *(uint8_t*)0x7fff001fef42 = t214;
    *(uint8_t*)0x7fff001fef41 = t215;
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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint8_t*)0x7fff001fef97 = t223;
    *(uint8_t*)0x7fff001fef96 = t224;
    *(uint8_t*)0x7fff001fef95 = t225;
    *(uint8_t*)0x7fff001fef94 = t226;
    *(uint8_t*)0x7fff001fef93 = t227;
    *(uint8_t*)0x7fff001fef92 = t228;
    *(uint8_t*)0x7fff001fef91 = t229;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t230;
    *(uint8_t*)0x7fff001fef9e = t231;
    *(uint8_t*)0x7fff001fef9d = t232;
    *(uint8_t*)0x7fff001fef9c = t233;
    *(uint8_t*)0x7fff001fef9b = t234;
    *(uint8_t*)0x7fff001fef9a = t235;
    *(uint8_t*)0x7fff001fef99 = t236;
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
    *(uint8_t*)0x7fff001fefb7 = t237;
    *(uint8_t*)0x7fff001fefb6 = t238;
    *(uint8_t*)0x7fff001fefb5 = t239;
    *(uint8_t*)0x7fff001fefb4 = t240;
    *(uint8_t*)0x7fff001fefb3 = t241;
    *(uint8_t*)0x7fff001fefb2 = t242;
    *(uint8_t*)0x7fff001fefb1 = t243;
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

    // 0x140408ceb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140facdcb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140facddc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140732f12: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140732f69: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd7eaf46cd57615db;

    // 0x140732f6c: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140732f7c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd7eaf46cd57615dc;

    // 0x140732f83: mov dword ptr [rbp - 0x24], esi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x140732f92: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2dcd62cc632532fc;

    // 0x140732f99: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x140732fa6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2dcd62cc632532fb;

    // 0x140732fac: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140732fb9: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140732fc3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x140732fd4: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x140732ff2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3020;

    // 0x140732ffe: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x14073301a: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14073306c: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xa2;
    *(uint8_t*)0x7fff001fed06 = 0x8b;
    *(uint8_t*)0x7fff001fed05 = 0x69;
    *(uint8_t*)0x7fff001fed04 = 0xf2;
    *(uint8_t*)0x7fff001fed03 = 0xd3;
    *(uint8_t*)0x7fff001fed02 = 0x79;
    *(uint8_t*)0x7fff001fed01 = 0xcc;
    *(uint64_t*)0x7fff001fed00 = v3171;

    // 0x140733080: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3191;

    // 0x1407330d0: cmp r12, r13
    *(bytes<0>*)<sym> = v3099;

    // 0x1407330f7: cmp r11, r13
    *(bytes<0>*)<sym> = v3219;

    // 0x140733112: cmp rdi, r15
    *(bytes<0>*)<sym> = v3235;

    // 0x140733125: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140733139: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x13;
    *(uint8_t*)0x7fff001fed7e = 0xd7;
    *(uint8_t*)0x7fff001fed7d = 0x55;
    *(uint8_t*)0x7fff001fed7c = 0x1e;
    *(uint8_t*)0x7fff001fed7b = 0x38;
    *(uint8_t*)0x7fff001fed7a = 0xd2;
    *(uint8_t*)0x7fff001fed79 = 0x42;
    *(uint64_t*)0x7fff001fed78 = v3472;

    // 0x140733268: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2de88fa9c17764c;

    // 0x140733284: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7a858fef87308f17;

    // 0x140733287: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140733298: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7a858fef87308f18;

    // 0x1407332fd: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x1;
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140733303: mov dword ptr [rbp - 0x7c], r13d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x140733309: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4011;

    // 0x140733334: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbe52bc299020c775;

    // 0x14073333c: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14073337d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5473f00a7f09f5b1;

    // 0x140733386: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1407333bb: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xe8;
    *(uint8_t*)0x7fff001fed1e = 0x6e;
    *(uint8_t*)0x7fff001fed1d = 0xae;
    *(uint8_t*)0x7fff001fed1c = 0x8d;
    *(uint8_t*)0x7fff001fed1b = 0x53;
    *(uint8_t*)0x7fff001fed1a = 0x5c;
    *(uint8_t*)0x7fff001fed19 = 0x19;
    *(uint64_t*)0x7fff001fed18 = v4214;

    // 0x1407333c6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t244;
    *(uint8_t*)0x7fff001fedee = t245;
    *(uint8_t*)0x7fff001feded = t246;
    *(uint8_t*)0x7fff001fedec = t247;
    *(uint8_t*)0x7fff001fedeb = t248;
    *(uint8_t*)0x7fff001fedea = t249;
    *(uint8_t*)0x7fff001fede9 = t250;
    *(uint64_t*)0x7fff001fede8 = v4227;

    // 0x1407333ce: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t251;
    *(uint8_t*)0x7fff001fed56 = t252;
    *(uint8_t*)0x7fff001fed55 = t253;
    *(uint8_t*)0x7fff001fed54 = t254;
    *(uint8_t*)0x7fff001fed53 = t255;
    *(uint8_t*)0x7fff001fed52 = t256;
    *(uint8_t*)0x7fff001fed51 = t257;
    *(uint64_t*)0x7fff001fed50 = v4240;

    // 0x1407333dc: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v4253;

    // 0x1407333ea: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t258;
    *(uint8_t*)0x7fff001fedde = t259;
    *(uint8_t*)0x7fff001feddd = t260;
    *(uint8_t*)0x7fff001feddc = t261;
    *(uint8_t*)0x7fff001feddb = t262;
    *(uint8_t*)0x7fff001fedda = t263;
    *(uint8_t*)0x7fff001fedd9 = t264;
    *(uint64_t*)0x7fff001fedd8 = v4266;

    // 0x1407333f5: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t265;
    *(uint8_t*)0x7fff001fed26 = t266;
    *(uint8_t*)0x7fff001fed25 = t267;
    *(uint8_t*)0x7fff001fed24 = t268;
    *(uint8_t*)0x7fff001fed23 = t269;
    *(uint8_t*)0x7fff001fed22 = t270;
    *(uint8_t*)0x7fff001fed21 = t271;
    *(uint64_t*)0x7fff001fed20 = v4279;

    // 0x140733403: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t272;
    *(uint8_t*)0x7fff001fed5e = t273;
    *(uint8_t*)0x7fff001fed5d = t274;
    *(uint8_t*)0x7fff001fed5c = t275;
    *(uint8_t*)0x7fff001fed5b = t276;
    *(uint8_t*)0x7fff001fed5a = t277;
    *(uint8_t*)0x7fff001fed59 = t278;
    *(uint64_t*)0x7fff001fed58 = v4292;

    // 0x140733411: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t279;
    *(uint8_t*)0x7fff001fed9e = t280;
    *(uint8_t*)0x7fff001fed9d = t281;
    *(uint8_t*)0x7fff001fed9c = t282;
    *(uint8_t*)0x7fff001fed9b = t283;
    *(uint8_t*)0x7fff001fed9a = t284;
    *(uint8_t*)0x7fff001fed99 = t285;
    *(uint64_t*)0x7fff001fed98 = v4305;

    // 0x14073341f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t286;
    *(uint8_t*)0x7fff001fed16 = t287;
    *(uint8_t*)0x7fff001fed15 = t288;
    *(uint8_t*)0x7fff001fed14 = t289;
    *(uint8_t*)0x7fff001fed13 = t290;
    *(uint8_t*)0x7fff001fed12 = t291;
    *(uint8_t*)0x7fff001fed11 = t292;
    *(uint64_t*)0x7fff001fed10 = v4318;

    // 0x140733438: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4333;

    // 0x140733457: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd0315d7a83b3b524;

    // 0x14073345f: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140733525: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4403;

    // 0x140733558: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140733565: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x140733594: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xbb;
    *(uint8_t*)0x7fff001fed0e = 0x47;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0xa9;
    *(uint8_t*)0x7fff001fed0b = 0xb2;
    *(uint8_t*)0x7fff001fed0a = 0xbe;
    *(uint8_t*)0x7fff001fed09 = 0xc6;
    *(uint64_t*)0x7fff001fed08 = v4761;

    // 0x14073359f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xe8;
    *(uint8_t*)0x7fff001fed86 = 0x6e;
    *(uint8_t*)0x7fff001fed85 = 0xae;
    *(uint8_t*)0x7fff001fed84 = 0x8d;
    *(uint8_t*)0x7fff001fed83 = 0x53;
    *(uint8_t*)0x7fff001fed82 = 0x5c;
    *(uint8_t*)0x7fff001fed81 = 0x19;
    *(uint64_t*)0x7fff001fed80 = v4779;

    // 0x140733621: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4931;

    // 0x140733629: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4949;

    // 0x140733635: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4968;

    // 0x140733662: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t293;
    *(uint8_t*)0x7fff001fed2e = t294;
    *(uint8_t*)0x7fff001fed2d = t295;
    *(uint8_t*)0x7fff001fed2c = t296;
    *(uint8_t*)0x7fff001fed2b = t297;
    *(uint8_t*)0x7fff001fed2a = t298;
    *(uint8_t*)0x7fff001fed29 = t299;
    *(uint64_t*)0x7fff001fed28 = v5024;

    // 0x14073366c: mov ebx, eax
    *(bytes<0>*)<sym> = t300;

    // 0x14073366e: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t301;
    *(uint32_t*)0x7fff001fedbc = t300;

    // 0x1407336a2: and edx, edi
    *(bytes<0>*)<sym> = t302;

    // 0x1407336b6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t303;
    *(uint8_t*)0x7fff001fed46 = t304;
    *(uint8_t*)0x7fff001fed45 = t305;
    *(uint8_t*)0x7fff001fed44 = t306;
    *(uint8_t*)0x7fff001fed43 = t307;
    *(uint8_t*)0x7fff001fed42 = t308;
    *(uint8_t*)0x7fff001fed41 = t309;
    *(uint64_t*)0x7fff001fed40 = v5133;

    // 0x1407336c0: mov ebx, eax
    *(bytes<0>*)<sym> = t310;

    // 0x1407336c2: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t311;
    *(uint32_t*)0x7fff001fedc0 = t310;

    // 0x1407336ff: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v5205;

    // 0x14073371a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t312;
    *(uint8_t*)0x7fff001fed4e = t313;
    *(uint8_t*)0x7fff001fed4d = t314;
    *(uint8_t*)0x7fff001fed4c = t315;
    *(uint8_t*)0x7fff001fed4b = t316;
    *(uint8_t*)0x7fff001fed4a = t317;
    *(uint8_t*)0x7fff001fed49 = t318;
    *(uint64_t*)0x7fff001fed48 = v5240;

    // 0x140733729: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t319;
    *(uint32_t*)0x7fff001fedc4 = t320;

    // 0x14073372e: and eax, ecx
    *(bytes<0>*)<sym> = t321;

    // 0x140733730: and eax, edx
    *(bytes<0>*)<sym> = t322;

    // 0x140733735: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t323;
    *(uint8_t*)0x7fff001fee06 = t324;
    *(uint8_t*)0x7fff001fee05 = t325;
    *(uint8_t*)0x7fff001fee04 = t326;
    *(uint8_t*)0x7fff001fee03 = t327;
    *(uint8_t*)0x7fff001fee02 = t328;
    *(uint8_t*)0x7fff001fee01 = t329;
    *(uint64_t*)0x7fff001fee00 = v5280;

    // 0x140733765: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t330;
    *(uint8_t*)0x7fff001fed36 = t331;
    *(uint8_t*)0x7fff001fed35 = t332;
    *(uint8_t*)0x7fff001fed34 = t333;
    *(uint8_t*)0x7fff001fed33 = t334;
    *(uint8_t*)0x7fff001fed32 = t335;
    *(uint8_t*)0x7fff001fed31 = t336;
    *(uint64_t*)0x7fff001fed30 = v5349;

    // 0x140733772: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x58;
    *(uint8_t*)0x7fff001fed66 = 0x56;
    *(uint8_t*)0x7fff001fed65 = 0x87;
    *(uint8_t*)0x7fff001fed64 = 0x1d;
    *(uint8_t*)0x7fff001fed63 = 0x3b;
    *(uint8_t*)0x7fff001fed62 = 0x7d;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v4986;

    // 0x140733808: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x140733817: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5562;

    // 0x140733832: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b40085ac6791b68;

    // 0x140733877: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe6b0786af3264c45;

    // 0x1407338b3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6841dd218631fa49;

    // 0x140733937: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t337;
    *(uint8_t*)0x7fff001fedfe = t338;
    *(uint8_t*)0x7fff001fedfd = t339;
    *(uint8_t*)0x7fff001fedfc = t340;
    *(uint8_t*)0x7fff001fedfb = t341;
    *(uint8_t*)0x7fff001fedfa = t342;
    *(uint8_t*)0x7fff001fedf9 = t343;
    *(uint64_t*)0x7fff001fedf8 = v5921;

    // 0x1407339e7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v6100;

    // 0x140733a24: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6098;

    // 0x140733a95: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6083;

    // 0x140733a9f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t351;
    *(uint8_t*)0x7fff001fedce = t352;
    *(uint8_t*)0x7fff001fedcd = t353;
    *(uint8_t*)0x7fff001fedcc = t354;
    *(uint8_t*)0x7fff001fedcb = t355;
    *(uint8_t*)0x7fff001fedca = t356;
    *(uint8_t*)0x7fff001fedc9 = t357;
    *(uint64_t*)0x7fff001fedc8 = v6327;

    // 0x140733afe: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t358;
    *(uint8_t*)0x7fff001fedde = t359;
    *(uint8_t*)0x7fff001feddd = t360;
    *(uint8_t*)0x7fff001feddc = t361;
    *(uint8_t*)0x7fff001feddb = t362;
    *(uint8_t*)0x7fff001fedda = t363;
    *(uint8_t*)0x7fff001fedd9 = t364;
    *(uint64_t*)0x7fff001fedd8 = v6440;

    // 0x140733d13: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v7014;

    // 0x140733d1a: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v7027;

    // 0x140733d1e: mov qword ptr [r11 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
    *(uint64_t*)0x7fff001fee70 = v6202;

    // 0x140733d26: mov qword ptr [r11 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t386;
    *(uint8_t*)0x7fff001feeee = t387;
    *(uint8_t*)0x7fff001feeed = t388;
    *(uint8_t*)0x7fff001feeec = t389;
    *(uint8_t*)0x7fff001feeeb = t390;
    *(uint8_t*)0x7fff001feeea = t391;
    *(uint8_t*)0x7fff001feee9 = t392;
    *(uint64_t*)0x7fff001feee8 = v7051;

    // 0x140733d31: mov qword ptr [r11 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t393;
    *(uint8_t*)0x7fff001fef2e = t394;
    *(uint8_t*)0x7fff001fef2d = t395;
    *(uint8_t*)0x7fff001fef2c = t396;
    *(uint8_t*)0x7fff001fef2b = t397;
    *(uint8_t*)0x7fff001fef2a = t398;
    *(uint8_t*)0x7fff001fef29 = t399;
    *(uint64_t*)0x7fff001fef28 = v7064;

    // 0x140733d38: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t400;
    *(uint8_t*)0x7fff001fef36 = t401;
    *(uint8_t*)0x7fff001fef35 = t402;
    *(uint8_t*)0x7fff001fef34 = t403;
    *(uint8_t*)0x7fff001fef33 = t404;
    *(uint8_t*)0x7fff001fef32 = t405;
    *(uint8_t*)0x7fff001fef31 = t406;
    *(uint64_t*)0x7fff001fef30 = v6616;

    // 0x140733d3f: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t407;
    *(uint8_t*)0x7fff001fef46 = t408;
    *(uint8_t*)0x7fff001fef45 = t409;
    *(uint8_t*)0x7fff001fef44 = t410;
    *(uint8_t*)0x7fff001fef43 = t411;
    *(uint8_t*)0x7fff001fef42 = t412;
    *(uint8_t*)0x7fff001fef41 = t413;
    *(uint64_t*)0x7fff001fef40 = v6912;

    // 0x140733d46: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
    *(uint64_t*)0x7fff001fef98 = v6963;

    // 0x140733d55: movzx eax, al
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x140733d64: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
    *(uint64_t*)0x7fff001fefb0 = v7141;

    // 0x140733d89: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t320;

    // 0x140733d8c: and eax, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t430;

    // 0x140733d8f: mov r10d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t300;

    // 0x140733d93: and r10d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t431;

    // 0x140733d97: and r10d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x140733de8: mov edi, eax
    *(bytes<0>*)<sym> = t433;

    // 0x140733dea: sub edi, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x140733dec: add edi, edx
    *(bytes<0>*)<sym> = t435;

    // 0x140733df6: imul edi, r10d
    *(bytes<0>*)<sym> = t436;

    // 0x140733dfa: add edi, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x140733e01: sub edx, edi
    *(bytes<0>*)<sym> = t438;

    // 0x140733e09: add edx, 0x77239018
    *(bytes<0>*)<sym> = t439;

    // 0x140733e0f: mov dword ptr [r11 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = t440;
    *(uint8_t*)0x7fff001fefda = t441;
    *(uint8_t*)0x7fff001fefd9 = t442;
    *(uint32_t*)0x7fff001fefd8 = v7373;

    // 0x140733e3d: sub eax, esi
    *(bytes<0>*)<sym> = t443;

    // 0x140733e3f: add eax, edx
    *(bytes<0>*)<sym> = t444;

    // 0x140733e41: imul eax, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x140733e45: add eax, esi
    *(bytes<0>*)<sym> = t446;

    // 0x140733e4c: sub ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x140733e54: add eax, 0xa30d88cf
    *(bytes<0>*)<sym> = t448;

    // 0x140733e59: mov dword ptr [r11 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint32_t*)0x7fff001fefdc = v7507;

    // 0x140733eaa: mov dword ptr [r11 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0x38;
    *(uint8_t*)0x7fff001fefe0 = 0x2;
    *(uint32_t*)0x7fff001fefe0 = 0x403f3802;

    // 0x140733ed3: mov dword ptr [r11 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x140733eeb: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x16;
    *(uint8_t*)0x7fff001fefee = 0x97;
    *(uint8_t*)0x7fff001fefed = 0x1a;
    *(uint8_t*)0x7fff001fefec = 0x4a;
    *(uint8_t*)0x7fff001fefeb = 0x2b;
    *(uint8_t*)0x7fff001fefea = 0xd0;
    *(uint8_t*)0x7fff001fefe9 = 0xdf;
    *(uint64_t*)0x7fff001fefe8 = v7681;

    // 0x14045bf64: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x14045bf69;

    // 0x14045bf71: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x14045bf75;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t453;
    *(uint8_t*)0x13d7551e38d2424a = t453;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t454;
    *(uint8_t*)0x13d7551e38d2424a = t454;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t455;
    *(uint8_t*)0x13d7551e38d2424a = t455;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t456;
    *(uint8_t*)0x13d7551e38d2424a = t456;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t457;
    *(uint8_t*)0x13d7551e38d2424a = t457;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t458;
    *(uint8_t*)0x13d7551e38d2424a = t458;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t459;
    *(uint8_t*)0x13d7551e38d2424a = t459;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t460;
    *(uint8_t*)0x13d7551e38d2424a = t460;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t461;
    *(uint8_t*)0x13d7551e38d2424a = t461;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t462;
    *(uint8_t*)0x13d7551e38d2424a = t462;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t463;
    *(uint8_t*)0x13d7551e38d2424a = t463;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t464;
    *(uint8_t*)0x13d7551e38d2424a = t464;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t465;
    *(uint8_t*)0x13d7551e38d2424a = t465;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t466;
    *(uint8_t*)0x13d7551e38d2424a = t466;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t467;
    *(uint8_t*)0x13d7551e38d2424a = t467;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t468;
    *(uint8_t*)0x13d7551e38d2424a = t468;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t469;
    *(uint8_t*)0x13d7551e38d2424a = t469;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t470;
    *(uint8_t*)0x13d7551e38d2424a = t470;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t471;
    *(uint8_t*)0x13d7551e38d2424a = t471;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t472;
    *(uint8_t*)0x13d7551e38d2424a = t472;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t473;
    *(uint8_t*)0x13d7551e38d2424a = t473;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t474;
    *(uint8_t*)0x13d7551e38d2424a = t474;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t475;
    *(uint8_t*)0x13d7551e38d2424a = t475;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t476;
    *(uint8_t*)0x13d7551e38d2424a = t476;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t477;
    *(uint8_t*)0x13d7551e38d2424a = t477;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t478;
    *(uint8_t*)0x13d7551e38d2424a = t478;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t479;
    *(uint8_t*)0x13d7551e38d2424a = t479;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t480;
    *(uint8_t*)0x13d7551e38d2424a = t480;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t481;
    *(uint8_t*)0x13d7551e38d2424a = t481;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t482;
    *(uint8_t*)0x13d7551e38d2424a = t482;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t483;
    *(uint8_t*)0x13d7551e38d2424a = t483;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t484;
    *(uint8_t*)0x13d7551e38d2424a = t484;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t485;
    *(uint8_t*)0x13d7551e38d2424a = t485;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t486;
    *(uint8_t*)0x13d7551e38d2424a = t486;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t487;
    *(uint8_t*)0x13d7551e38d2424a = t487;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t488;
    *(uint8_t*)0x13d7551e38d2424a = t488;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t489;
    *(uint8_t*)0x13d7551e38d2424a = t489;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t490;
    *(uint8_t*)0x13d7551e38d2424a = t490;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t491;
    *(uint8_t*)0x13d7551e38d2424a = t491;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t492;
    *(uint8_t*)0x13d7551e38d2424a = t492;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t493;
    *(uint8_t*)0x13d7551e38d2424a = t493;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t494;
    *(uint8_t*)0x13d7551e38d2424a = t494;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t495;
    *(uint8_t*)0x13d7551e38d2424a = t495;
```
