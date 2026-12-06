# Devirtualized pseudocode — chain driver_1403b49d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b49d8` |
| seed | `0x31917dfe28521258` |
| insns_emulated | `3385` |
| expected_insns | `896` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x35a11db2d1fef804` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 5931 |
| stmts after lifting | 2107 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 580 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.09 |

## Final register state (meta.final_regs)

```
   rax = 0x35a11db2d1fee54c
   rcx = 0xfd56188178a8715e
   rdx = 0x93ac86566e213664
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x35a11db2d1fef806
```

## CSE common sub-expressions

```
    t1 = (v4929 ^ v4927)
    t2 = (v4931 * v4927)
    t3 = (v4942 >> 0x3c)
    t4 = (v4951 >> 0x20)
    t5 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
    t6 = (v4960 ^ v4938)
    t7 = (v4976 ^ v4974)
    t8 = (v4978 * v4974)
    t9 = (v4989 >> 0x3c)
   t10 = (v4998 >> 0x20)
   t11 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
   t12 = (v4967 * v4927)
   t13 = (v5007 ^ v4985)
   t14 = (v5018 * v4974)
   t15 = (v5014 ^ v5025)
   t16 = (v5038 ^ v5036)
   t17 = (v5040 * v5036)
   t18 = (v5051 >> 0x3c)
   t19 = (v5060 >> 0x20)
   t20 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
   t21 = (v5076 ^ v5029)
   t22 = (v5069 ^ v5047)
   t23 = (v5085 * v5036)
   t24 = (v5092 ^ v5025)
   t25 = (v5103 ^ v5096)
   t26 = (v5105 | v5078)
   t27 = concat(extract<63:8>(v5150), ((v5155 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5150), (((v5155 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v5168 ^ v5166)
   t30 = (v5170 * v5166)
   t31 = (v5181 >> 0x3c)
   t32 = (v5190 >> 0x20)
   t33 = (v5192 >> (zext<64>(extract<7:0>(v5183)) & 0x3f))
   t34 = (v5199 ^ v5177)
   t35 = (v5206 * v5166)
   t36 = (v5213 ^ v5025)
   t37 = concat(0x0, ((v5239 == 1) ? 0x1 : 0x0))
   t38 = (v5247 ^ v5245)
   t39 = (v5260 * v5245)
   t40 = (v5271 >> 0x3c)
   t41 = (v5280 >> 0x20)
   t42 = (v5282 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
   t43 = zext<?>(v5297)
   t44 = zext<?>(v5300)
   t45 = (v5289 ^ v5267)
   t46 = (v5308 * v5245)
   t47 = (v5315 ^ v5025)
   t48 = (v5337 - v4919)
   t49 = (v5339 - v5146)
   t50 = (v5355 + v5347)
   t51 = (v5357 * v5301)
   t52 = (v5146 + v5423)
   t53 = (v5440 + v4919)
   t54 = (v5458 - v5423)
   t55 = (v5485 - v5442)
   t56 = (v5520 + v5512)
   t57 = (v5442 + v4224)
   t58 = (v5546 + v5538)
   t59 = (v5609 - v5645)
   t60 = -(v5641)
   t61 = (v5695 + v5719)
   t62 = (v5711 - v5719)
   t63 = (v5731 * v5748)
   t64 = (v5755 + v5723)
   t65 = (v5814 - v5816)
   t66 = (v6086 - v5816)
   t67 = (v5846 + v5816)
   t68 = (v6088 - v5846)
   t69 = (v6096 + v6118)
   t70 = -(v6118)
   t71 = (v6130 * v5759)
   t72 = (v6138 + v6122)
   t73 = (v6172 | v6179)
   t74 = (v6188 | v4779)
   t75 = (v6195 | v6163)
   t76 = (v6209 * v6202)
   t77 = (v6215 + v6211)
   t78 = (v6217 * v4265)
   t79 = (v6255 & v6265)
   t80 = (v6244 >> 0x28)
   t81 = zext<?>(v6299)
   t82 = zext<?>(v6315)
   t83 = zext<?>(v6339)
   t84 = (v6340 << 0x28)
   t85 = (v6362 * v6364)
   t86 = (v6364 - v6355)
   t87 = (v6366 - v6355)
   t88 = (v6385 + v6355)
   t89 = (v6389 - v6385)
   t90 = (v6370 - v6385)
   t91 = (v6399 * v6179)
   t92 = (v6397 + v6415)
   t93 = (v6407 - v6415)
   t94 = (v6487 * v6481)
   t95 = (v6495 + v6079)
   t96 = (v6518 * v6202)
   t97 = (v6524 + v6520)
   t98 = (v6526 * v4304)
   t99 = -(v6557)
  t100 = (v6573 - v6569)
  t101 = (v6603 * v6557)
  t102 = (v6557 + v6595)
  t103 = (v6605 - v6595)
  t104 = -(v6595)
  t105 = (v6609 + v6635)
  t106 = (v6617 - v6635)
  t107 = (v6625 - v6635)
  t108 = (v6647 * v6179)
  t109 = (v6639 + v6663)
  t110 = (v6655 - v6663)
  t111 = (v6733 * v6719)
  t112 = (v6739 - v6771)
  t113 = (v6725 - v6771)
  t114 = (v6886 - v6882)
  t115 = (v6894 * v6904)
  t116 = (v6904 | v6880)
  t117 = (v6811 * v6912)
  t118 = (v6919 + v6803)
  t119 = (v6910 + v6944)
  t120 = (v6999 - v6997)
  t121 = (v7009 + v7001)
  t122 = (v7011 * v7019)
  t123 = (v6997 + v7021)
  t124 = (v7033 - v7025)
  t125 = (v7051 + v7021)
  t126 = (v7067 + v7059)
  t127 = (v7162 * v7019)
  t128 = (v7152 - v7170)
  t129 = (v7182 + v7174)
  t130 = (v7204 + v7196)
  t131 = (v7242 + v7170)
  t132 = (v7274 + v7266)
  t133 = (v7276 + v5590)
  t134 = (v7460 * v7458)
  t135 = (v7466 >> 0x20)
  t136 = (v7475 >> 0x3c)
  t137 = (v7468 >> (zext<64>(extract<7:0>(v7477)) & 0x3f))
  t138 = (v7484 ^ v7462)
  t139 = (v7491 * v7458)
  t140 = (v7498 ^ v7454)
  t141 = (v7522 * v7502)
  t142 = (v7528 ^ v7454)
  t143 = (v7530 ^ v7524)
  t144 = (v7502 * v7456)
  t145 = (v7548 - v7544)
  t146 = extract<63:56>(v2048)
  t147 = extract<55:48>(v2048)
  t148 = extract<47:40>(v2048)
  t149 = extract<39:32>(v2048)
  t150 = extract<31:24>(v2048)
  t151 = extract<23:16>(v2048)
  t152 = extract<15:8>(v2048)
  t153 = extract<63:56>(v2050)
  t154 = extract<55:48>(v2050)
  t155 = extract<47:40>(v2050)
  t156 = extract<39:32>(v2050)
  t157 = extract<31:24>(v2050)
  t158 = extract<23:16>(v2050)
  t159 = extract<15:8>(v2050)
  t160 = extract<63:56>(v2054)
  t161 = extract<55:48>(v2054)
  t162 = extract<47:40>(v2054)
  t163 = extract<39:32>(v2054)
  t164 = extract<31:24>(v2054)
  t165 = extract<23:16>(v2054)
  t166 = extract<15:8>(v2054)
  t167 = extract<63:56>(v2058)
  t168 = extract<55:48>(v2058)
  t169 = extract<47:40>(v2058)
  t170 = extract<39:32>(v2058)
  t171 = extract<31:24>(v2058)
  t172 = extract<23:16>(v2058)
  t173 = extract<15:8>(v2058)
  t174 = extract<63:56>(v2056)
  t175 = extract<55:48>(v2056)
  t176 = extract<47:40>(v2056)
  t177 = extract<39:32>(v2056)
  t178 = extract<31:24>(v2056)
  t179 = extract<23:16>(v2056)
  t180 = extract<15:8>(v2056)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2053)
  t189 = extract<55:48>(v2053)
  t190 = extract<47:40>(v2053)
  t191 = extract<39:32>(v2053)
  t192 = extract<31:24>(v2053)
  t193 = extract<23:16>(v2053)
  t194 = extract<15:8>(v2053)
  t195 = extract<63:56>(v2055)
  t196 = extract<55:48>(v2055)
  t197 = extract<47:40>(v2055)
  t198 = extract<39:32>(v2055)
  t199 = extract<31:24>(v2055)
  t200 = extract<23:16>(v2055)
  t201 = extract<15:8>(v2055)
  t202 = extract<63:56>(v2057)
  t203 = extract<55:48>(v2057)
  t204 = extract<47:40>(v2057)
  t205 = extract<39:32>(v2057)
  t206 = extract<31:24>(v2057)
  t207 = extract<23:16>(v2057)
  t208 = extract<15:8>(v2057)
  t209 = extract<63:56>(v2403)
  t210 = extract<55:48>(v2403)
  t211 = extract<47:40>(v2403)
  t212 = extract<39:32>(v2403)
  t213 = extract<31:24>(v2403)
  t214 = extract<23:16>(v2403)
  t215 = extract<15:8>(v2403)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v3436)
  t231 = extract<55:48>(v3436)
  t232 = extract<47:40>(v3436)
  t233 = extract<39:32>(v3436)
  t234 = extract<31:24>(v3436)
  t235 = extract<23:16>(v3436)
  t236 = extract<15:8>(v3436)
  t237 = extract<63:56>(v4239)
  t238 = extract<55:48>(v4239)
  t239 = extract<47:40>(v4239)
  t240 = extract<39:32>(v4239)
  t241 = extract<31:24>(v4239)
  t242 = extract<23:16>(v4239)
  t243 = extract<15:8>(v4239)
  t244 = extract<63:56>(v4252)
  t245 = extract<55:48>(v4252)
  t246 = extract<47:40>(v4252)
  t247 = extract<39:32>(v4252)
  t248 = extract<31:24>(v4252)
  t249 = extract<23:16>(v4252)
  t250 = extract<15:8>(v4252)
  t251 = extract<63:56>(v4265)
  t252 = extract<55:48>(v4265)
  t253 = extract<47:40>(v4265)
  t254 = extract<39:32>(v4265)
  t255 = extract<31:24>(v4265)
  t256 = extract<23:16>(v4265)
  t257 = extract<15:8>(v4265)
  t258 = extract<63:56>(v4278)
  t259 = extract<55:48>(v4278)
  t260 = extract<47:40>(v4278)
  t261 = extract<39:32>(v4278)
  t262 = extract<31:24>(v4278)
  t263 = extract<23:16>(v4278)
  t264 = extract<15:8>(v4278)
  t265 = extract<63:56>(v4304)
  t266 = extract<55:48>(v4304)
  t267 = extract<47:40>(v4304)
  t268 = extract<39:32>(v4304)
  t269 = extract<31:24>(v4304)
  t270 = extract<23:16>(v4304)
  t271 = extract<15:8>(v4304)
  t272 = extract<63:56>(v4317)
  t273 = extract<55:48>(v4317)
  t274 = extract<47:40>(v4317)
  t275 = extract<39:32>(v4317)
  t276 = extract<31:24>(v4317)
  t277 = extract<23:16>(v4317)
  t278 = extract<15:8>(v4317)
  t279 = extract<63:56>(v4330)
  t280 = extract<55:48>(v4330)
  t281 = extract<47:40>(v4330)
  t282 = extract<39:32>(v4330)
  t283 = extract<31:24>(v4330)
  t284 = extract<23:16>(v4330)
  t285 = extract<15:8>(v4330)
  t286 = extract<63:56>(v4345)
  t287 = extract<55:48>(v4345)
  t288 = extract<47:40>(v4345)
  t289 = extract<39:32>(v4345)
  t290 = extract<31:24>(v4345)
  t291 = extract<23:16>(v4345)
  t292 = extract<15:8>(v4345)
  t293 = (v5217 - v5224)
  t294 = extract<63:56>(v4343)
  t295 = extract<55:48>(v4343)
  t296 = extract<47:40>(v4343)
  t297 = extract<39:32>(v4343)
  t298 = extract<31:24>(v4343)
  t299 = extract<23:16>(v4343)
  t300 = extract<15:8>(v4343)
  t301 = (((v5155 == 1) ? 0x1 : 0x0) & 0x1)
  t302 = zext<?>(v5296)
  t303 = (extract<31:0>(v5243) & v5297)
  t304 = extract<63:56>(v5319)
  t305 = extract<55:48>(v5319)
  t306 = extract<47:40>(v5319)
  t307 = extract<39:32>(v5319)
  t308 = extract<31:24>(v5319)
  t309 = extract<23:16>(v5319)
  t310 = extract<15:8>(v5319)
  t311 = extract<63:56>(v5301)
  t312 = extract<55:48>(v5301)
  t313 = extract<47:40>(v5301)
  t314 = extract<39:32>(v5301)
  t315 = extract<31:24>(v5300)
  t316 = extract<23:16>(v5300)
  t317 = extract<15:8>(v5300)
  t318 = extract<63:56>(v5590)
  t319 = extract<55:48>(v5590)
  t320 = extract<47:40>(v5590)
  t321 = extract<39:32>(v5590)
  t322 = extract<31:24>(v5590)
  t323 = extract<23:16>(v5590)
  t324 = extract<15:8>(v5590)
  t325 = extract<63:56>(v5748)
  t326 = extract<55:48>(v5748)
  t327 = extract<47:40>(v5748)
  t328 = extract<39:32>(v5748)
  t329 = extract<63:56>(v5818)
  t330 = extract<55:48>(v5818)
  t331 = extract<47:40>(v5818)
  t332 = extract<39:32>(v5818)
  t333 = extract<31:24>(v5818)
  t334 = extract<23:16>(v5818)
  t335 = extract<15:8>(v5818)
  t336 = extract<63:56>(v6024)
  t337 = extract<55:48>(v6024)
  t338 = extract<47:40>(v6024)
  t339 = extract<39:32>(v6024)
  t340 = extract<31:24>(v6024)
  t341 = extract<23:16>(v6024)
  t342 = extract<15:8>(v6024)
  t343 = extract<63:56>(v5772)
  t344 = extract<55:48>(v5772)
  t345 = extract<47:40>(v5772)
  t346 = extract<39:32>(v5772)
  t347 = extract<31:24>(v5772)
  t348 = extract<23:16>(v5772)
  t349 = extract<15:8>(v5772)
  t350 = extract<63:56>(v6142)
  t351 = extract<55:48>(v6142)
  t352 = extract<47:40>(v6142)
  t353 = extract<39:32>(v6142)
  t354 = extract<31:24>(v6142)
  t355 = extract<23:16>(v6142)
  t356 = extract<15:8>(v6142)
  t357 = extract<63:56>(v6225)
  t358 = extract<55:48>(v6225)
  t359 = extract<47:40>(v6225)
  t360 = extract<39:32>(v6225)
  t361 = extract<31:24>(v6225)
  t362 = extract<23:16>(v6225)
  t363 = extract<15:8>(v6225)
  t364 = extract<31:0>(v6290)
  t365 = (extract<31:0>(v6290) + zext<?>(v6309))
  t366 = (v6315 - (v6299 + zext<?>(v6333)))
  t367 = extract<63:56>(v6439)
  t368 = extract<55:48>(v6439)
  t369 = extract<47:40>(v6439)
  t370 = extract<39:32>(v6439)
  t371 = extract<31:24>(v6439)
  t372 = extract<23:16>(v6439)
  t373 = extract<15:8>(v6439)
  t374 = extract<63:56>(v6499)
  t375 = extract<55:48>(v6499)
  t376 = extract<47:40>(v6499)
  t377 = extract<39:32>(v6499)
  t378 = extract<31:24>(v6499)
  t379 = extract<23:16>(v6499)
  t380 = extract<15:8>(v6499)
  t381 = extract<63:56>(v6534)
  t382 = extract<55:48>(v6534)
  t383 = extract<47:40>(v6534)
  t384 = extract<39:32>(v6534)
  t385 = extract<31:24>(v6534)
  t386 = extract<23:16>(v6534)
  t387 = extract<15:8>(v6534)
  t388 = extract<63:56>(v6687)
  t389 = extract<55:48>(v6687)
  t390 = extract<47:40>(v6687)
  t391 = extract<39:32>(v6687)
  t392 = extract<31:24>(v6687)
  t393 = extract<23:16>(v6687)
  t394 = extract<15:8>(v6687)
  t395 = extract<63:56>(v6706)
  t396 = extract<55:48>(v6706)
  t397 = extract<47:40>(v6706)
  t398 = extract<39:32>(v6706)
  t399 = extract<31:24>(v6706)
  t400 = extract<23:16>(v6706)
  t401 = extract<15:8>(v6706)
  t402 = extract<63:56>(v6923)
  t403 = extract<55:48>(v6923)
  t404 = extract<47:40>(v6923)
  t405 = extract<39:32>(v6923)
  t406 = extract<31:24>(v6923)
  t407 = extract<23:16>(v6923)
  t408 = extract<15:8>(v6923)
  t409 = extract<63:56>(v6952)
  t410 = extract<55:48>(v6952)
  t411 = extract<47:40>(v6952)
  t412 = extract<39:32>(v6952)
  t413 = extract<31:24>(v6952)
  t414 = extract<23:16>(v6952)
  t415 = extract<15:8>(v6952)
  t416 = extract<63:56>(v7083)
  t417 = extract<55:48>(v7083)
  t418 = extract<47:40>(v7083)
  t419 = extract<39:32>(v7083)
  t420 = extract<31:24>(v7083)
  t421 = extract<23:16>(v7083)
  t422 = extract<15:8>(v7083)
  t423 = extract<63:56>(v7330)
  t424 = extract<55:48>(v7330)
  t425 = extract<47:40>(v7330)
  t426 = extract<39:32>(v7330)
  t427 = extract<31:24>(v7330)
  t428 = extract<23:16>(v7330)
  t429 = extract<15:8>(v7330)
  t430 = extract<63:56>(v7338)
  t431 = extract<55:48>(v7338)
  t432 = extract<47:40>(v7338)
  t433 = extract<39:32>(v7338)
  t434 = extract<31:24>(v7338)
  t435 = extract<23:16>(v7338)
  t436 = extract<15:8>(v7338)
  t437 = extract<63:56>(v7370)
  t438 = extract<55:48>(v7370)
  t439 = extract<47:40>(v7370)
  t440 = extract<39:32>(v7370)
  t441 = extract<31:24>(v7370)
  t442 = extract<23:16>(v7370)
  t443 = extract<15:8>(v7370)
  t444 = extract<63:56>(v7368)
  t445 = extract<55:48>(v7368)
  t446 = extract<47:40>(v7368)
  t447 = extract<39:32>(v7368)
  t448 = extract<31:24>(v7368)
  t449 = extract<23:16>(v7368)
  t450 = extract<15:8>(v7368)
  t451 = extract<63:56>(v7324)
  t452 = extract<55:48>(v7324)
  t453 = extract<47:40>(v7324)
  t454 = extract<39:32>(v7324)
  t455 = extract<31:24>(v7324)
  t456 = extract<23:16>(v7324)
  t457 = extract<15:8>(v7324)
  t458 = extract<7:0>(v7550)
  t459 = (0x2 * extract<7:0>(v7550))
  t460 = (0x3 * extract<7:0>(v7550))
  t461 = (0x4 * extract<7:0>(v7550))
  t462 = (0x5 * extract<7:0>(v7550))
  t463 = (0x6 * extract<7:0>(v7550))
  t464 = (0x7 * extract<7:0>(v7550))
  t465 = (0x8 * extract<7:0>(v7550))
  t466 = (0x9 * extract<7:0>(v7550))
  t467 = (0xa * extract<7:0>(v7550))
  t468 = (0xb * extract<7:0>(v7550))
  t469 = (0xc * extract<7:0>(v7550))
  t470 = (0xd * extract<7:0>(v7550))
  t471 = (0xe * extract<7:0>(v7550))
  t472 = (0xf * extract<7:0>(v7550))
  t473 = (0x10 * extract<7:0>(v7550))
  t474 = (0x11 * extract<7:0>(v7550))
  t475 = (0x12 * extract<7:0>(v7550))
  t476 = (0x13 * extract<7:0>(v7550))
  t477 = (0x14 * extract<7:0>(v7550))
  t478 = (0x15 * extract<7:0>(v7550))
  t479 = (0x16 * extract<7:0>(v7550))
  t480 = (0x17 * extract<7:0>(v7550))
  t481 = (0x18 * extract<7:0>(v7550))
  t482 = (0x19 * extract<7:0>(v7550))
  t483 = (0x1a * extract<7:0>(v7550))
  t484 = (0x1b * extract<7:0>(v7550))
  t485 = (0x1c * extract<7:0>(v7550))
  t486 = (0x1d * extract<7:0>(v7550))
  t487 = (0x1e * extract<7:0>(v7550))
  t488 = (0x1f * extract<7:0>(v7550))
  t489 = (0x20 * extract<7:0>(v7550))
  t490 = (0x21 * extract<7:0>(v7550))
  t491 = (0x22 * extract<7:0>(v7550))
  t492 = (0x23 * extract<7:0>(v7550))
  t493 = (0x24 * extract<7:0>(v7550))
  t494 = (0x25 * extract<7:0>(v7550))
  t495 = (0x26 * extract<7:0>(v7550))
  t496 = (0x27 * extract<7:0>(v7550))
  t497 = (0x28 * extract<7:0>(v7550))
  t498 = (0x29 * extract<7:0>(v7550))
  t499 = (0x2a * extract<7:0>(v7550))
  t500 = (0x2b * extract<7:0>(v7550))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140224662: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140875a4a: mov rbp, rsp
    rbp = v2770;

    // 0x140875a54: mov r13, r12
    r13 = v2673;

    // 0x140875a5c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140875a6b: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140875aa8: mov rdx, rcx
    rdx = v2867;

    // 0x140875ab6: mov r11, rbx
    r11 = v2882;

    // 0x140875abc: mov rax, r11
    rax = v2886;

    // 0x140875acf: imul rcx, rdx
    rcx = v2906;

    // 0x140875b11: mov rdx, r9
    rdx = v2794;

    // 0x140875b1b: mov rcx, r9
    rcx = v3005;

    // 0x140875b22: mov rdi, r9
    rdi = v3005;

    // 0x140875b39: mov r14, rdx
    r14 = v2996;

    // 0x140875b3c: mov r10, rdx
    r10 = v2996;

    // 0x140875b46: mov rcx, r14
    rcx = v3054;

    // 0x140875b4d: mov rdx, r14
    rdx = v3054;

    // 0x140875b70: mov r9, r10
    r9 = v3045;

    // 0x140875b7a: mov rcx, r9
    rcx = v3120;

    // 0x140875b81: mov r14, r9
    r14 = v3120;

    // 0x140875bac: mov r14, r10
    r14 = v3045;

    // 0x140875bb6: mov rcx, r14
    rcx = v3187;

    // 0x140875bbd: mov r15, r14
    r15 = v3187;

    // 0x140875c23: or rax, rsi
    rax = v2962;

    // 0x140875c26: or rax, rcx
    rax = v3346;

    // 0x140875c33: imul rcx, rax
    rcx = v3360;

    // 0x140875c44: mov r14, rax
    r14 = v3368;

    // 0x140875c61: mov r10, qword ptr [r13 + 0xa8]
    r10 = v2315;

    // 0x140875c68: mov r9, r10
    r9 = v3396;

    // 0x140875c6b: mov r8, qword ptr [rbp - 0x88]
    r8 = v2796;

    // 0x140875c88: imul r14, qword ptr [r13 + 0x120]
    r14 = v2057;

    // 0x140875c97: mov rax, qword ptr [rbp - 0x20]
    rax = v2867;

    // 0x140875c9b: imul r15, rax
    r15 = v3428;

    // 0x140875cf2: imul r9, rdx
    r9 = v3541;

    // 0x140875cf6: mov r14, rdx
    r14 = v3504;

    // 0x140875d12: mov r9, qword ptr [rbp - 8]
    r9 = v2981;

    // 0x140875d1a: add r15, rcx
    r15 = v3597;

    // 0x140875d4b: mov rdx, rax
    rdx = v3451;

    // 0x140875d4e: imul r11, rax
    r11 = v3658;

    // 0x140875d72: imul rsi, r14
    rsi = v3699;

    // 0x140875d9a: add r11, rcx
    r11 = v3764;

    // 0x140875dce: imul r9, rdx
    r9 = v3823;

    // 0x140875dd2: mov r10, rdx
    r10 = v3666;

    // 0x140875e08: mov rdx, rcx
    rdx = v3890;

    // 0x140875e15: mov r13, qword ptr [rbp - 0x28]
    r13 = v3045;

    // 0x140875e19: mov r9, r13
    r9 = v3902;

    // 0x140875e23: mov rcx, r9
    rcx = v3913;

    // 0x140875e2a: mov r8, r9
    r8 = v3913;

    // 0x140875e34: imul rsi, r14
    rsi = v3864;

    // 0x140875e53: mov r9, r13
    r9 = v3902;

    // 0x140875e5d: mov rcx, r9
    rcx = v3987;

    // 0x140875e64: mov rax, r9
    rax = v3987;

    // 0x140875e82: mov r9, r13
    r9 = v3902;

    // 0x140875e8c: mov rcx, r9
    rcx = v4045;

    // 0x140875e93: mov r11, r9
    r11 = v4045;

    // 0x140875eeb: mov r11, r13
    r11 = v3902;

    // 0x140875ef5: mov rcx, r11
    rcx = v4165;

    // 0x140875efc: mov rbx, r11
    rbx = v4165;

    // 0x140875f03: shr rbx, cl
    rbx = v4180;

    // 0x140875f1d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x140875f21: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x140875f28: mov rbx, qword ptr [rcx + 8]
    rbx = v2048;

    // 0x140875f2c: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140875f34: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x140875f3f: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x140875f4d: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x140875f5b: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x140875f66: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x140875f74: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x140875f82: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x140875f90: mov r9, qword ptr [rcx + 0x158]
    r9 = v2059;

    // 0x140875f97: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x140875faf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2926;

    // 0x140875fd3: mov r8, rax
    r8 = v4383;

    // 0x140875fe4: mov r15, rsi
    r15 = v4377;

    // 0x140875fe7: xor r15, r11
    r15 = v4403;

    // 0x140875fee: mov rcx, r15
    rcx = v4414;

    // 0x140875ff5: mov rdi, r15
    rdi = v4414;

    // 0x140875ffc: shr rdi, cl
    rdi = v4429;

    // 0x140876009: mov rax, rsi
    rax = v4377;

    // 0x14087600c: xor rax, r13
    rax = v4443;

    // 0x140876013: mov rcx, rax
    rcx = v4454;

    // 0x14087601a: mov rdx, rax
    rdx = v4454;

    // 0x140876039: mov r8, r10
    r8 = v3835;

    // 0x14087604d: sub r13, r14
    r13 = v4531;

    // 0x140876050: imul r13, rax
    r13 = v4533;

    // 0x14087607a: mov rdi, rsi
    rdi = v4377;

    // 0x14087607d: xor rdi, rax
    rdi = v4581;

    // 0x140876084: mov rcx, rdi
    rcx = v4592;

    // 0x14087608b: mov r15, rdi
    r15 = v4592;

    // 0x1408760c8: mov r11, rsi
    r11 = v4377;

    // 0x1408760cf: xor r11, rdi
    r11 = v4677;

    // 0x1408760d6: mov rcx, r11
    rcx = v4699;

    // 0x1408760dd: mov r15, r11
    r15 = v4699;

    // 0x1408760ee: mov rdi, r10
    rdi = v3835;

    // 0x140876117: mov r8, rcx
    r8 = v4792;

    // 0x140876128: mov r11, rsi
    r11 = v4377;

    // 0x14087612b: xor r11, rdi
    r11 = v4798;

    // 0x140876132: mov rcx, r11
    rcx = v4809;

    // 0x140876139: mov rsi, r11
    rsi = v4809;

    // 0x140876143: mov rcx, r8
    rcx = v4794;

    // 0x14087615d: add r13, r14
    r13 = v4541;

    // 0x140876160: mov rax, rsi
    rax = v4869;

    // 0x140876177: add r8, r13
    r8 = v4887;

    // 0x140876184: mov rax, r9
    rax = v4343;

    // 0x140876187: xor rax, rdi
    rax = t1;

    // 0x14087618a: imul rax, rdi
    rax = t2;

    // 0x14087618e: mov rcx, rax
    rcx = v4938;

    // 0x140876191: shr rcx, 0x3c
    rcx = t3;

    // 0x140876195: mov rsi, rax
    rsi = v4938;

    // 0x140876198: shr rsi, 0x20
    rsi = t4;

    // 0x14087619c: shr rsi, cl
    rsi = t5;

    // 0x14087619f: xor rsi, rax
    rsi = t6;

    // 0x1408761ac: mov r13, r9
    r13 = v4343;

    // 0x1408761af: xor r13, r11
    r13 = t7;

    // 0x1408761b2: imul r13, r11
    r13 = t8;

    // 0x1408761b6: mov rcx, r13
    rcx = v4985;

    // 0x1408761b9: shr rcx, 0x3c
    rcx = t9;

    // 0x1408761bd: mov rdx, r13
    rdx = v4985;

    // 0x1408761c0: shr rdx, 0x20
    rdx = t10;

    // 0x1408761c4: shr rdx, cl
    rdx = t11;

    // 0x1408761c7: imul rsi, rdi
    rsi = t12;

    // 0x1408761cb: xor rdx, r13
    rdx = t13;

    // 0x1408761ce: imul rdx, r11
    rdx = t14;

    // 0x1408761d2: xor rsi, rdx
    rsi = t15;

    // 0x1408761df: mov r11, r9
    r11 = v4343;

    // 0x1408761e2: xor r11, rdi
    r11 = t16;

    // 0x1408761e5: imul r11, rdi
    r11 = t17;

    // 0x1408761e9: mov rcx, r11
    rcx = v5047;

    // 0x1408761ec: shr rcx, 0x3c
    rcx = t18;

    // 0x1408761f0: mov r13, r11
    r13 = v5047;

    // 0x1408761f3: shr r13, 0x20
    r13 = t19;

    // 0x1408761f7: shr r13, cl
    r13 = t20;

    // 0x140876204: xor rcx, rsi
    rcx = t21;

    // 0x140876207: xor r13, r11
    r13 = t22;

    // 0x14087620a: imul r13, rdi
    r13 = t23;

    // 0x14087620e: xor r13, rdx
    r13 = t24;

    // 0x14087621b: xor rdi, r13
    rdi = t25;

    // 0x140876221: mov r15, qword ptr [rbp - 0x18]
    r15 = v3561;

    // 0x14087623d: imul rsi, rax
    rsi = v5125;

    // 0x140876241: or rdi, rcx
    rdi = t26;

    // 0x140876244: sete dil
    rdi = t27;

    // 0x140876248: and dil, r15b
    rdi = t28;

    // 0x140876255: mov rax, r9
    rax = v4343;

    // 0x140876258: xor rax, r11
    rax = t29;

    // 0x14087625b: imul rax, r11
    rax = t30;

    // 0x14087625f: mov rcx, rax
    rcx = v5177;

    // 0x140876262: shr rcx, 0x3c
    rcx = t31;

    // 0x140876266: mov r13, rax
    r13 = v5177;

    // 0x140876269: shr r13, 0x20
    r13 = t32;

    // 0x14087626d: shr r13, cl
    r13 = t33;

    // 0x140876270: xor r13, rax
    r13 = t34;

    // 0x140876273: imul r13, r11
    r13 = t35;

    // 0x140876277: xor r13, rdx
    r13 = t36;

    // 0x140876289: sete cl
    rcx = t37;

    // 0x14087628c: mov r15, rcx
    r15 = v5241;

    // 0x140876299: mov r13, r9
    r13 = v4343;

    // 0x1408762a3: xor r13, rax
    r13 = t38;

    // 0x1408762a6: imul r13, rax
    r13 = t39;

    // 0x1408762aa: mov rcx, r13
    rcx = v5267;

    // 0x1408762ad: shr rcx, 0x3c
    rcx = t40;

    // 0x1408762b1: mov r11, r13
    r11 = v5267;

    // 0x1408762b4: shr r11, 0x20
    r11 = t41;

    // 0x1408762b8: shr r11, cl
    r11 = t42;

    // 0x1408762bb: movzx ecx, dil
    rcx = t43;

    // 0x1408762bf: and r15d, ecx
    r15 = t44;

    // 0x1408762c2: xor r11, r13
    r11 = t45;

    // 0x1408762c5: imul r11, rax
    r11 = t46;

    // 0x1408762c9: xor r11, rdx
    r11 = t47;

    // 0x1408762d3: mov rcx, r11
    rcx = v5319;

    // 0x1408762d6: sub rcx, r8
    rcx = t48;

    // 0x1408762d9: sub rcx, rsi
    rcx = t49;

    // 0x1408762e6: add rax, rcx
    rax = t50;

    // 0x1408762f3: mov r14, qword ptr [rbp - 0x28]
    r14 = v3045;

    // 0x1408762fe: mov rcx, r14
    rcx = v5376;

    // 0x140876305: mov rdi, r14
    rdi = v5376;

    // 0x14087631a: imul rax, r15
    rax = t51;

    // 0x14087631e: mov r10, r15
    r10 = v5301;

    // 0x140876325: lea rcx, [rsi + rax]
    rcx = t52;

    // 0x140876329: add rcx, r8
    rcx = t53;

    // 0x140876332: sub rdi, rax
    rdi = t54;

    // 0x140876335: mov rax, qword ptr [rbp - 8]
    rax = v2981;

    // 0x140876349: sub rax, rcx
    rax = t55;

    // 0x140876350: mov rsi, rdx
    rsi = v5483;

    // 0x140876357: sub rdi, rax
    rdi = v5466;

    // 0x140876364: add rdx, rdi
    rdx = t56;

    // 0x140876367: add rcx, qword ptr [rbp - 0x78]
    rcx = t57;

    // 0x14087636b: add rcx, rax
    rcx = v5530;

    // 0x140876378: add rax, rcx
    rax = t58;

    // 0x14087637b: mov rdi, rax
    rdi = v5548;

    // 0x140876386: mov rax, qword ptr [rbp - 0x50]
    rax = v4362;

    // 0x140876390: mov r15, qword ptr [rbp - 0x60]
    r15 = v3297;

    // 0x140876398: add rdi, rdx
    rdi = v5556;

    // 0x14087639f: sub rbx, rax
    rbx = v4237;

    // 0x1408763a2: mov rcx, rbx
    rcx = v5609;

    // 0x1408763aa: add rax, rcx
    rax = v5619;

    // 0x1408763ad: sub r9, rax
    r9 = v4343;

    // 0x1408763b0: mov r14, qword ptr [rbp - 0x40]
    r14 = v4513;

    // 0x1408763b4: imul r9, r14
    r9 = v5631;

    // 0x1408763b8: add rcx, r9
    rcx = v5641;

    // 0x1408763bb: sub rbx, rcx
    rbx = t59;

    // 0x1408763be: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4377;

    // 0x1408763c2: sub rcx, rax
    rcx = v5661;

    // 0x1408763c5: add rax, r9
    rax = v5641;

    // 0x1408763c8: sub rcx, r9
    rcx = t60;

    // 0x1408763cb: mov r8, qword ptr [rbp - 0x20]
    r8 = v4840;

    // 0x1408763cf: mov rdx, r8
    rdx = v5687;

    // 0x1408763d6: add rax, rdx
    rax = v5671;

    // 0x1408763d9: sub rcx, rdx
    rcx = v5679;

    // 0x1408763dc: sub rbx, rdx
    rbx = v5653;

    // 0x1408763df: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5703;

    // 0x1408763e4: add rax, rcx
    rax = t61;

    // 0x1408763e7: sub rbx, rcx
    rbx = t62;

    // 0x1408763ea: or r15, rsi
    r15 = v5499;

    // 0x1408763ed: mov rcx, r15
    rcx = v5739;

    // 0x1408763f0: or rcx, r10
    rcx = v5427;

    // 0x1408763f3: imul rbx, rcx
    rbx = t63;

    // 0x1408763f7: mov r11, rcx
    r11 = v5748;

    // 0x1408763fe: add rbx, rax
    rbx = t64;

    // 0x140876401: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4291;

    // 0x140876405: mov rcx, rsi
    rcx = v5780;

    // 0x140876416: mov rax, rcx
    rax = v5784;

    // 0x14087641c: mov rdi, rax
    rdi = v5795;

    // 0x140876426: mov rax, qword ptr [rbp - 0x38]
    rax = v4239;

    // 0x14087642a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4330;

    // 0x140876431: sub rax, r9
    rax = t65;

    // 0x140876438: or r8, r14
    r8 = v5639;

    // 0x14087643b: mov rcx, r8
    rcx = v5837;

    // 0x14087643e: imul rcx, rax
    rcx = v5818;

    // 0x14087645c: add rax, rdi
    rax = v5800;

    // 0x14087646c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3946;

    // 0x140876473: mov r10, qword ptr [rbp - 0x90]
    r10 = v3776;

    // 0x140876488: lea rdi, [rax + r10]
    rdi = v5899;

    // 0x14087648f: add r10, r10
    r10 = v5903;

    // 0x140876492: mov r14, rdi
    r14 = v5901;

    // 0x140876495: sub rdi, r10
    rdi = v5901;

    // 0x140876498: mov r10, rax
    r10 = v5866;

    // 0x1408764af: mov r13, rax
    r13 = v5866;

    // 0x1408764d4: mov r12, qword ptr [rbp - 0x58]
    r12 = v2792;

    // 0x1408764d8: mov rax, qword ptr [rbp - 8]
    rax = v5590;

    // 0x1408764f8: mov rax, rdx
    rax = v6079;

    // 0x1408764fb: sub rax, r9
    rax = t66;

    // 0x1408764fe: lea rdi, [rcx + r9]
    rdi = t67;

    // 0x140876502: sub rax, rcx
    rax = t68;

    // 0x140876505: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5818;

    // 0x14087650c: mov r13, qword ptr [rbp - 0x10]
    r13 = v5133;

    // 0x140876510: imul rax, r13
    rax = v6098;

    // 0x140876514: add rdi, rax
    rdi = t69;

    // 0x140876517: sub rsi, rax
    rsi = t70;

    // 0x14087651a: imul rsi, r11
    rsi = t71;

    // 0x14087651e: add rsi, rdi
    rsi = t72;

    // 0x140876526: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4568;

    // 0x140876534: mov rax, qword ptr [rbp - 0x80]
    rax = v2837;

    // 0x140876538: or rax, r13
    rax = v6116;

    // 0x14087653b: mov r11, qword ptr [rbp - 0x18]
    r11 = v5301;

    // 0x14087653f: or rax, r11
    rax = t73;

    // 0x140876542: or rax, r15
    rax = v6181;

    // 0x140876545: or rax, qword ptr [rbp - 0xa8]
    rax = t74;

    // 0x14087654c: or rax, rsi
    rax = t75;

    // 0x140876559: imul rcx, rax
    rcx = t76;

    // 0x140876567: add rdi, rcx
    rdi = t77;

    // 0x14087656a: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t78;

    // 0x14087657a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4362;

    // 0x14087657e: mov rcx, rbx
    rcx = v6240;

    // 0x140876581: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4252;

    // 0x140876588: or rcx, rsi
    rcx = v6244;

    // 0x14087658b: lea rdi, [rbx + rsi]
    rdi = v6244;

    // 0x14087658f: mov r9, rdi
    r9 = v6253;

    // 0x14087659f: mov r10, rbx
    r10 = v6240;

    // 0x1408765a5: and r9, rcx
    r9 = t79;

    // 0x1408765ac: shr rsi, 0x28
    rsi = t80;

    // 0x1408765b3: or r14d, esi
    r14 = t81;

    // 0x1408765b9: adc ebx, esi
    rbx = t82;

    // 0x1408765c1: sbb ebx, r14d
    rbx = t83;

    // 0x1408765c4: shl rbx, 0x28
    rbx = t84;

    // 0x1408765c8: or rbx, rdi
    rbx = v6348;

    // 0x1408765d5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4278;

    // 0x1408765dc: imul rcx, rdi
    rcx = t85;

    // 0x1408765e0: sub rdi, rbx
    rdi = t86;

    // 0x1408765e6: imul r8, rdi
    r8 = v6370;

    // 0x1408765ea: sub rcx, rbx
    rcx = t87;

    // 0x1408765ed: lea r9, [r8 + rbx]
    r9 = t88;

    // 0x1408765f1: sub rcx, r8
    rcx = t89;

    // 0x1408765f4: sub rdi, r8
    rdi = t90;

    // 0x1408765f7: imul rcx, r11
    rcx = t91;

    // 0x1408765fb: add r9, rcx
    r9 = t92;

    // 0x1408765fe: sub rdi, rcx
    rdi = t93;

    // 0x140876605: add rdi, r9
    rdi = v6419;

    // 0x140876610: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3474;

    // 0x140876617: or rcx, qword ptr [rbp - 0x118]
    rcx = v3328;

    // 0x14087661e: or rcx, r11
    rcx = v6179;

    // 0x140876621: or rcx, r15
    rcx = v6467;

    // 0x140876624: mov rsi, rcx
    rsi = v6474;

    // 0x140876627: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4291;

    // 0x14087662b: mov rcx, rdi
    rcx = v6483;

    // 0x140876631: imul rcx, rsi
    rcx = t94;

    // 0x140876635: add rcx, rdx
    rcx = t95;

    // 0x14087664a: imul rcx, rax
    rcx = t96;

    // 0x140876658: add rax, rcx
    rax = t97;

    // 0x14087665b: imul rax, qword ptr [rbp - 0xf0]
    rax = t98;

    // 0x14087667b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4317;

    // 0x140876682: sub rax, rdx
    rax = t99;

    // 0x140876685: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4513;

    // 0x140876689: imul rax, rbx
    rax = v6559;

    // 0x14087668d: sub rcx, rdx
    rcx = t99;

    // 0x140876690: sub rcx, rax
    rcx = t100;

    // 0x140876693: mov r14, qword ptr [rbp - 0x20]
    r14 = v4840;

    // 0x14087669b: add rcx, rax
    rcx = v6569;

    // 0x1408766a8: imul rax, rdx
    rax = t101;

    // 0x1408766ac: add rdx, rcx
    rdx = t102;

    // 0x1408766af: sub rax, rcx
    rax = t103;

    // 0x1408766b2: neg rcx
    rcx = t104;

    // 0x1408766b5: mov rsi, rcx
    rsi = v6625;

    // 0x1408766b8: imul rsi, r13
    rsi = v6633;

    // 0x1408766bc: add rdx, rsi
    rdx = t105;

    // 0x1408766bf: sub rax, rsi
    rax = t106;

    // 0x1408766c2: sub rcx, rsi
    rcx = t107;

    // 0x1408766c5: imul rax, r11
    rax = t108;

    // 0x1408766c9: add rdx, rax
    rdx = t109;

    // 0x1408766cc: sub rcx, rax
    rcx = t110;

    // 0x1408766d3: add rcx, rdx
    rcx = v6667;

    // 0x1408766de: mov rax, qword ptr [rbp - 0x120]
    rax = v3436;

    // 0x1408766ed: mov r9, qword ptr [rbp - 0x98]
    r9 = v4343;

    // 0x1408766f4: mov rdx, r9
    rdx = v6719;

    // 0x1408766f7: mov r8, rdi
    r8 = v6483;

    // 0x1408766fa: sub rdx, rdi
    rdx = v6721;

    // 0x140876707: imul rcx, r9
    rcx = t111;

    // 0x14087670b: sub rcx, rdi
    rcx = v6735;

    // 0x140876718: mov r10, qword ptr [rbp - 0x70]
    r10 = v4383;

    // 0x14087672a: add r11, rsi
    r11 = v6755;

    // 0x14087672d: mov rdi, rbx
    rdi = v6567;

    // 0x140876730: imul r11, rbx
    r11 = v6757;

    // 0x140876734: imul rdi, rdx
    rdi = v6725;

    // 0x140876738: add r8, rdi
    r8 = v6771;

    // 0x14087673b: sub rcx, rdi
    rcx = t112;

    // 0x14087673e: sub rdx, rdi
    rdx = t113;

    // 0x140876745: add r8, rcx
    r8 = v6775;

    // 0x140876748: sub rdx, rcx
    rdx = v6791;

    // 0x14087674b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2837;

    // 0x140876755: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4345;

    // 0x14087675c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4377;

    // 0x140876760: sub rdi, rbx
    rdi = v6828;

    // 0x14087676c: mov r13, r14
    r13 = v6589;

    // 0x140876773: sub r9, rbx
    r9 = v6719;

    // 0x140876776: mov r14, rbx
    r14 = v6830;

    // 0x140876779: sub r9, rcx
    r9 = v6862;

    // 0x14087677c: mov r15, qword ptr [rbp - 0x10]
    r15 = v5133;

    // 0x140876780: imul r9, r15
    r9 = v6872;

    // 0x140876784: sub rdi, rcx
    rdi = v6832;

    // 0x140876787: sub rdi, r9
    rdi = t114;

    // 0x14087678a: mov rbx, r9
    rbx = v6882;

    // 0x14087678d: mov rax, qword ptr [rbp - 0x30]
    rax = v5748;

    // 0x140876791: imul rdi, rax
    rdi = t115;

    // 0x140876795: mov r9, rdi
    r9 = v6906;

    // 0x140876798: or rax, r15
    rax = t116;

    // 0x14087679b: imul rdx, rax
    rdx = t117;

    // 0x14087679f: add rdx, r8
    rdx = t118;

    // 0x1408767ae: add rax, rbx
    rax = v6902;

    // 0x1408767b1: add r9, rax
    r9 = t119;

    // 0x1408767bc: mov r9, qword ptr [rbp - 0x110]
    r9 = v4110;

    // 0x1408767c3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4869;

    // 0x1408767de: lea rcx, [r9 + rax]
    rcx = v6971;

    // 0x1408767e2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5319;

    // 0x1408767e9: sub rdx, rcx
    rdx = t120;

    // 0x1408767f6: add rdi, rdx
    rdi = t121;

    // 0x1408767f9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5301;

    // 0x1408767fd: imul rdi, rbx
    rdi = t122;

    // 0x140876801: add rcx, rdi
    rcx = t123;

    // 0x14087680e: sub r8, rcx
    r8 = t124;

    // 0x140876815: add r9, rax
    r9 = v7043;

    // 0x140876818: add r9, rdi
    r9 = t125;

    // 0x140876825: add rax, r9
    rax = t126;

    // 0x140876828: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5483;

    // 0x140876830: add rax, r8
    rax = v7069;

    // 0x14087685d: sub rsi, rcx
    rsi = v7108;

    // 0x14087686d: imul rdi, r15
    rdi = v7140;

    // 0x140876881: imul r8, rbx
    r8 = t127;

    // 0x140876885: sub rsi, r8
    rsi = t128;

    // 0x140876892: add r9, rsi
    r9 = t129;

    // 0x140876899: sub rsi, r9
    rsi = v7174;

    // 0x1408768a6: add r10, rsi
    r10 = t130;

    // 0x1408768ae: add rax, qword ptr [rbp - 0x88]
    rax = v2796;

    // 0x1408768b8: add rax, rcx
    rax = v7226;

    // 0x1408768be: add rax, r8
    rax = t131;

    // 0x1408768c1: add rax, r9
    rax = v7250;

    // 0x1408768c4: add rax, r10
    rax = v7258;

    // 0x1408768d1: add rcx, rax
    rcx = t132;

    // 0x1408768d4: add rcx, qword ptr [rbp - 8]
    rcx = t133;

    // 0x1408768df: pop rbp
    rbp = v2057;

    // 0x140444d1d: mov rsp, r12
    rsp = v6022;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5772;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6142;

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
    rsi = v6225;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6439;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6499;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6534;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6687;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6706;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6923;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6952;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002569f: mov rsi, rdx
    rsi = v7374;

    // 0x1400256a2: mov rax, rcx
    rax = v7318;

    // 0x1400256a5: movabs rdx, 0x93ac86566e213664
    rdx = 0x93ac86566e213664;

    // 0x1400256af: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1400256b9: mov r10, rcx
    r10 = v7318;

    // 0x1400256bc: imul r10, r9
    r10 = t134;

    // 0x1400256c0: mov rbx, r10
    rbx = v7462;

    // 0x1400256c3: shr rbx, 0x20
    rbx = t135;

    // 0x1400256c7: mov rcx, r10
    rcx = v7462;

    // 0x1400256ca: shr rcx, 0x3c
    rcx = t136;

    // 0x1400256ce: shr rbx, cl
    rbx = t137;

    // 0x1400256d1: xor rbx, r10
    rbx = t138;

    // 0x1400256d4: imul rbx, r9
    rbx = t139;

    // 0x1400256d8: xor rbx, rax
    rbx = t140;

    // 0x1400256de: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400256f1: imul rcx, rbx
    rcx = t141;

    // 0x1400256ff: xor rdi, rax
    rdi = t142;

    // 0x140025702: xor rdi, rcx
    rdi = t143;

    // 0x140025705: imul rbx, rdx
    rbx = t144;

    // 0x140025710: sub rax, rbx
    rax = t145;

    // 0x140025713: mov rcx, rdi
    rcx = v7537;

    // 0x140025716: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t146;
    *(uint8_t*)0x7fff001fee4e = t147;
    *(uint8_t*)0x7fff001fee4d = t148;
    *(uint8_t*)0x7fff001fee4c = t149;
    *(uint8_t*)0x7fff001fee4b = t150;
    *(uint8_t*)0x7fff001fee4a = t151;
    *(uint8_t*)0x7fff001fee49 = t152;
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
    *(uint8_t*)0x7fff001fee77 = t153;
    *(uint8_t*)0x7fff001fee76 = t154;
    *(uint8_t*)0x7fff001fee75 = t155;
    *(uint8_t*)0x7fff001fee74 = t156;
    *(uint8_t*)0x7fff001fee73 = t157;
    *(uint8_t*)0x7fff001fee72 = t158;
    *(uint8_t*)0x7fff001fee71 = t159;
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
    *(uint8_t*)0x7fff001fee97 = t160;
    *(uint8_t*)0x7fff001fee96 = t161;
    *(uint8_t*)0x7fff001fee95 = t162;
    *(uint8_t*)0x7fff001fee94 = t163;
    *(uint8_t*)0x7fff001fee93 = t164;
    *(uint8_t*)0x7fff001fee92 = t165;
    *(uint8_t*)0x7fff001fee91 = t166;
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
    *(uint8_t*)0x7fff001feecf = t167;
    *(uint8_t*)0x7fff001feece = t168;
    *(uint8_t*)0x7fff001feecd = t169;
    *(uint8_t*)0x7fff001feecc = t170;
    *(uint8_t*)0x7fff001feecb = t171;
    *(uint8_t*)0x7fff001feeca = t172;
    *(uint8_t*)0x7fff001feec9 = t173;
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
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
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
    *(uint8_t*)0x7fff001fef2f = t181;
    *(uint8_t*)0x7fff001fef2e = t182;
    *(uint8_t*)0x7fff001fef2d = t183;
    *(uint8_t*)0x7fff001fef2c = t184;
    *(uint8_t*)0x7fff001fef2b = t185;
    *(uint8_t*)0x7fff001fef2a = t186;
    *(uint8_t*)0x7fff001fef29 = t187;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t188;
    *(uint8_t*)0x7fff001fef3e = t189;
    *(uint8_t*)0x7fff001fef3d = t190;
    *(uint8_t*)0x7fff001fef3c = t191;
    *(uint8_t*)0x7fff001fef3b = t192;
    *(uint8_t*)0x7fff001fef3a = t193;
    *(uint8_t*)0x7fff001fef39 = t194;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t195;
    *(uint8_t*)0x7fff001fef46 = t196;
    *(uint8_t*)0x7fff001fef45 = t197;
    *(uint8_t*)0x7fff001fef44 = t198;
    *(uint8_t*)0x7fff001fef43 = t199;
    *(uint8_t*)0x7fff001fef42 = t200;
    *(uint8_t*)0x7fff001fef41 = t201;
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
    *(uint8_t*)0x7fff001fef67 = t202;
    *(uint8_t*)0x7fff001fef66 = t203;
    *(uint8_t*)0x7fff001fef65 = t204;
    *(uint8_t*)0x7fff001fef64 = t205;
    *(uint8_t*)0x7fff001fef63 = t206;
    *(uint8_t*)0x7fff001fef62 = t207;
    *(uint8_t*)0x7fff001fef61 = t208;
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
    *(uint8_t*)0x7fff001fef97 = t209;
    *(uint8_t*)0x7fff001fef96 = t210;
    *(uint8_t*)0x7fff001fef95 = t211;
    *(uint8_t*)0x7fff001fef94 = t212;
    *(uint8_t*)0x7fff001fef93 = t213;
    *(uint8_t*)0x7fff001fef92 = t214;
    *(uint8_t*)0x7fff001fef91 = t215;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t216;
    *(uint8_t*)0x7fff001fef9e = t217;
    *(uint8_t*)0x7fff001fef9d = t218;
    *(uint8_t*)0x7fff001fef9c = t219;
    *(uint8_t*)0x7fff001fef9b = t220;
    *(uint8_t*)0x7fff001fef9a = t221;
    *(uint8_t*)0x7fff001fef99 = t222;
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
    *(uint8_t*)0x7fff001fefb7 = t223;
    *(uint8_t*)0x7fff001fefb6 = t224;
    *(uint8_t*)0x7fff001fefb5 = t225;
    *(uint8_t*)0x7fff001fefb4 = t226;
    *(uint8_t*)0x7fff001fefb3 = t227;
    *(uint8_t*)0x7fff001fefb2 = t228;
    *(uint8_t*)0x7fff001fefb1 = t229;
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

    // 0x1403b49ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140224673: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140224684: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140875a49: push rbp
    *(uint8_t*)0x7fff001fee37 = t202;
    *(uint8_t*)0x7fff001fee36 = t203;
    *(uint8_t*)0x7fff001fee35 = t204;
    *(uint8_t*)0x7fff001fee34 = t205;
    *(uint8_t*)0x7fff001fee33 = t206;
    *(uint8_t*)0x7fff001fee32 = t207;
    *(uint8_t*)0x7fff001fee31 = t208;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140875a64: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x140875a8c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4f68608334b0f46d;

    // 0x140875a92: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2837;

    // 0x140875aa2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4f68608334b0f46e;

    // 0x140875aab: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x140875ad9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x140875ae9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc30ae1307a40766d;

    // 0x140875afc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc30ae1307a40766e;

    // 0x140875b03: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2981;

    // 0x140875b6c: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3045;

    // 0x140875bce: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3094;

    // 0x140875c0a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3297;

    // 0x140875c12: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3315;

    // 0x140875c1c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3328;

    // 0x140875c90: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t230;
    *(uint8_t*)0x7fff001fed16 = t231;
    *(uint8_t*)0x7fff001fed15 = t232;
    *(uint8_t*)0x7fff001fed14 = t233;
    *(uint8_t*)0x7fff001fed13 = t234;
    *(uint8_t*)0x7fff001fed12 = t235;
    *(uint8_t*)0x7fff001fed11 = t236;
    *(uint64_t*)0x7fff001fed10 = v3436;

    // 0x140875cac: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x35531659108dc741;

    // 0x140875cb3: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3474;

    // 0x140875cc6: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x35531659108dc742;

    // 0x140875d3a: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x140875d76: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3561;

    // 0x140875d9d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x33;
    *(uint8_t*)0x7fff001feda6 = 0x52;
    *(uint8_t*)0x7fff001feda5 = 0xcf;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x48;
    *(uint8_t*)0x7fff001feda2 = 0x8b;
    *(uint8_t*)0x7fff001feda1 = 0xac;
    *(uint64_t*)0x7fff001feda0 = v3776;

    // 0x140875e3b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x2;
    *(uint8_t*)0x7fff001fed69 = 0x56;
    *(uint64_t*)0x7fff001fed68 = v3946;

    // 0x140875ec4: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xf3;
    *(uint8_t*)0x7fff001fed26 = 0xbf;
    *(uint8_t*)0x7fff001fed25 = 0xe1;
    *(uint8_t*)0x7fff001fed24 = 0xcc;
    *(uint8_t*)0x7fff001fed23 = 0xdd;
    *(uint8_t*)0x7fff001fed22 = 0xe0;
    *(uint8_t*)0x7fff001fed21 = 0x14;
    *(uint64_t*)0x7fff001fed20 = v4110;

    // 0x140875f1a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x66a8aec62b86c35b;

    // 0x140875f24: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd0;
    *(uint8_t*)0x7fff001fedbe = 0xb2;
    *(uint8_t*)0x7fff001fedbd = 0x7a;
    *(uint8_t*)0x7fff001fedbc = 0x93;
    *(uint8_t*)0x7fff001fedbb = 0x79;
    *(uint8_t*)0x7fff001fedba = 0x4f;
    *(uint8_t*)0x7fff001fedb9 = 0xf7;
    *(uint64_t*)0x7fff001fedb8 = v4224;

    // 0x140875f30: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t237;
    *(uint8_t*)0x7fff001fedfe = t238;
    *(uint8_t*)0x7fff001fedfd = t239;
    *(uint8_t*)0x7fff001fedfc = t240;
    *(uint8_t*)0x7fff001fedfb = t241;
    *(uint8_t*)0x7fff001fedfa = t242;
    *(uint8_t*)0x7fff001fedf9 = t243;
    *(uint64_t*)0x7fff001fedf8 = v4239;

    // 0x140875f38: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t244;
    *(uint8_t*)0x7fff001fed5e = t245;
    *(uint8_t*)0x7fff001fed5d = t246;
    *(uint8_t*)0x7fff001fed5c = t247;
    *(uint8_t*)0x7fff001fed5b = t248;
    *(uint8_t*)0x7fff001fed5a = t249;
    *(uint8_t*)0x7fff001fed59 = t250;
    *(uint64_t*)0x7fff001fed58 = v4252;

    // 0x140875f46: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t251;
    *(uint8_t*)0x7fff001fed66 = t252;
    *(uint8_t*)0x7fff001fed65 = t253;
    *(uint8_t*)0x7fff001fed64 = t254;
    *(uint8_t*)0x7fff001fed63 = t255;
    *(uint8_t*)0x7fff001fed62 = t256;
    *(uint8_t*)0x7fff001fed61 = t257;
    *(uint64_t*)0x7fff001fed60 = v4265;

    // 0x140875f54: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t258;
    *(uint8_t*)0x7fff001fed56 = t259;
    *(uint8_t*)0x7fff001fed55 = t260;
    *(uint8_t*)0x7fff001fed54 = t261;
    *(uint8_t*)0x7fff001fed53 = t262;
    *(uint8_t*)0x7fff001fed52 = t263;
    *(uint8_t*)0x7fff001fed51 = t264;
    *(uint64_t*)0x7fff001fed50 = v4278;

    // 0x140875f62: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4291;

    // 0x140875f6d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t265;
    *(uint8_t*)0x7fff001fed46 = t266;
    *(uint8_t*)0x7fff001fed45 = t267;
    *(uint8_t*)0x7fff001fed44 = t268;
    *(uint8_t*)0x7fff001fed43 = t269;
    *(uint8_t*)0x7fff001fed42 = t270;
    *(uint8_t*)0x7fff001fed41 = t271;
    *(uint64_t*)0x7fff001fed40 = v4304;

    // 0x140875f7b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t272;
    *(uint8_t*)0x7fff001fed3e = t273;
    *(uint8_t*)0x7fff001fed3d = t274;
    *(uint8_t*)0x7fff001fed3c = t275;
    *(uint8_t*)0x7fff001fed3b = t276;
    *(uint8_t*)0x7fff001fed3a = t277;
    *(uint8_t*)0x7fff001fed39 = t278;
    *(uint64_t*)0x7fff001fed38 = v4317;

    // 0x140875f89: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t279;
    *(uint8_t*)0x7fff001fed86 = t280;
    *(uint8_t*)0x7fff001fed85 = t281;
    *(uint8_t*)0x7fff001fed84 = t282;
    *(uint8_t*)0x7fff001fed83 = t283;
    *(uint8_t*)0x7fff001fed82 = t284;
    *(uint8_t*)0x7fff001fed81 = t285;
    *(uint64_t*)0x7fff001fed80 = v4330;

    // 0x140875f9e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t286;
    *(uint8_t*)0x7fff001fed36 = t287;
    *(uint8_t*)0x7fff001fed35 = t288;
    *(uint8_t*)0x7fff001fed34 = t289;
    *(uint8_t*)0x7fff001fed33 = t290;
    *(uint8_t*)0x7fff001fed32 = t291;
    *(uint8_t*)0x7fff001fed31 = t292;
    *(uint64_t*)0x7fff001fed30 = v4345;

    // 0x140875fb7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4362;

    // 0x140875fd6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4383;

    // 0x14087603f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4513;

    // 0x140876069: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4568;

    // 0x1408760b1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4655;

    // 0x1408760cb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4377;

    // 0x140876106: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbb73e6ecb0b7fee5;

    // 0x14087610d: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4779;

    // 0x140876148: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4840;

    // 0x140876156: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x3f;
    *(uint8_t*)0x7fff001fed4e = 0x62;
    *(uint8_t*)0x7fff001fed4d = 0x2e;
    *(uint8_t*)0x7fff001fed4c = 0x36;
    *(uint8_t*)0x7fff001fed4b = 0xfb;
    *(uint8_t*)0x7fff001fed4a = 0xc9;
    *(uint8_t*)0x7fff001fed49 = 0x6c;
    *(uint64_t*)0x7fff001fed48 = v4869;

    // 0x140876239: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5133;

    // 0x140876286: cmp r13, rax
    *(bytes<0>*)<sym> = t293;

    // 0x14087629c: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t294;
    *(uint8_t*)0x7fff001fed9e = t295;
    *(uint8_t*)0x7fff001fed9d = t296;
    *(uint8_t*)0x7fff001fed9c = t297;
    *(uint8_t*)0x7fff001fed9b = t298;
    *(uint8_t*)0x7fff001fed9a = t299;
    *(uint8_t*)0x7fff001fed99 = t300;
    *(uint64_t*)0x7fff001fed98 = v4343;

    // 0x1408762bb: movzx ecx, dil
    *(bytes<0>*)<sym> = t301;
    *(bytes<0>*)<sym> = t302;

    // 0x1408762bf: and r15d, ecx
    *(bytes<0>*)<sym> = t303;

    // 0x1408762cc: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t304;
    *(uint8_t*)0x7fff001fed96 = t305;
    *(uint8_t*)0x7fff001fed95 = t306;
    *(uint8_t*)0x7fff001fed94 = t307;
    *(uint8_t*)0x7fff001fed93 = t308;
    *(uint8_t*)0x7fff001fed92 = t309;
    *(uint8_t*)0x7fff001fed91 = t310;
    *(uint64_t*)0x7fff001fed90 = v5319;

    // 0x140876321: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t311;
    *(uint8_t*)0x7fff001fee1e = t312;
    *(uint8_t*)0x7fff001fee1d = t313;
    *(uint8_t*)0x7fff001fee1c = t314;
    *(uint8_t*)0x7fff001fee1b = t315;
    *(uint8_t*)0x7fff001fee1a = t316;
    *(uint8_t*)0x7fff001fee19 = t317;
    *(uint64_t*)0x7fff001fee18 = v5301;

    // 0x140876353: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5483;

    // 0x14087639b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t318;
    *(uint8_t*)0x7fff001fee2e = t319;
    *(uint8_t*)0x7fff001fee2d = t320;
    *(uint8_t*)0x7fff001fee2c = t321;
    *(uint8_t*)0x7fff001fee2b = t322;
    *(uint8_t*)0x7fff001fee2a = t323;
    *(uint8_t*)0x7fff001fee29 = t324;
    *(uint64_t*)0x7fff001fee28 = v5590;

    // 0x1408763fa: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t325;
    *(uint8_t*)0x7fff001fee06 = t326;
    *(uint8_t*)0x7fff001fee05 = t327;
    *(uint8_t*)0x7fff001fee04 = t328;
    *(uint8_t*)0x7fff001fee03 = t315;
    *(uint8_t*)0x7fff001fee02 = t316;
    *(uint8_t*)0x7fff001fee01 = t317;
    *(uint64_t*)0x7fff001fee00 = v5748;

    // 0x140876434: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t329;
    *(uint8_t*)0x7fff001fedfe = t330;
    *(uint8_t*)0x7fff001fedfd = t331;
    *(uint8_t*)0x7fff001fedfc = t332;
    *(uint8_t*)0x7fff001fedfb = t333;
    *(uint8_t*)0x7fff001fedfa = t334;
    *(uint8_t*)0x7fff001fedf9 = t335;
    *(uint64_t*)0x7fff001fedf8 = v5818;

    // 0x14087647a: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v5884;

    // 0x1408764c7: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408764d1: cmp r14, r13
    *(bytes<0>*)<sym> = v5962;

    // 0x1408764dc: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t336;
    *(uint8_t*)0x7fff001fee46 = t337;
    *(uint8_t*)0x7fff001fee45 = t338;
    *(uint8_t*)0x7fff001fee44 = t339;
    *(uint8_t*)0x7fff001fee43 = t340;
    *(uint8_t*)0x7fff001fee42 = t341;
    *(uint8_t*)0x7fff001fee41 = t342;
    *(uint64_t*)0x7fff001fee40 = v6024;

    // 0x1408764e0: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
    *(uint64_t*)0x7fff001fee48 = v5772;

    // 0x140876521: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
    *(uint64_t*)0x7fff001fee70 = v6142;

    // 0x140876572: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
    *(uint64_t*)0x7fff001feec8 = v6225;

    // 0x1408765b3: or r14d, esi
    *(bytes<0>*)<sym> = t364;

    // 0x1408765b6: cmp r9, r10
    *(bytes<0>*)<sym> = v6276;

    // 0x1408765b9: adc ebx, esi
    *(bytes<0>*)<sym> = t365;

    // 0x1408765be: cmp r9, rdi
    *(bytes<0>*)<sym> = v6276;

    // 0x1408765c1: sbb ebx, r14d
    *(bytes<0>*)<sym> = t366;

    // 0x140876608: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t367;
    *(uint8_t*)0x7fff001fef2e = t368;
    *(uint8_t*)0x7fff001fef2d = t369;
    *(uint8_t*)0x7fff001fef2c = t370;
    *(uint8_t*)0x7fff001fef2b = t371;
    *(uint8_t*)0x7fff001fef2a = t372;
    *(uint8_t*)0x7fff001fef29 = t373;
    *(uint64_t*)0x7fff001fef28 = v6439;

    // 0x140876638: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t374;
    *(uint8_t*)0x7fff001fef36 = t375;
    *(uint8_t*)0x7fff001fef35 = t376;
    *(uint8_t*)0x7fff001fef34 = t377;
    *(uint8_t*)0x7fff001fef33 = t378;
    *(uint8_t*)0x7fff001fef32 = t379;
    *(uint8_t*)0x7fff001fef31 = t380;
    *(uint64_t*)0x7fff001fef30 = v6499;

    // 0x140876663: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t381;
    *(uint8_t*)0x7fff001fef3e = t382;
    *(uint8_t*)0x7fff001fef3d = t383;
    *(uint8_t*)0x7fff001fef3c = t384;
    *(uint8_t*)0x7fff001fef3b = t385;
    *(uint8_t*)0x7fff001fef3a = t386;
    *(uint8_t*)0x7fff001fef39 = t387;
    *(uint64_t*)0x7fff001fef38 = v6534;

    // 0x1408766d6: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
    *(uint64_t*)0x7fff001fef40 = v6687;

    // 0x1408766e5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
    *(uint64_t*)0x7fff001fef60 = v6706;

    // 0x1408767a2: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t402;
    *(uint8_t*)0x7fff001fef9e = t403;
    *(uint8_t*)0x7fff001fef9d = t404;
    *(uint8_t*)0x7fff001fef9c = t405;
    *(uint8_t*)0x7fff001fef9b = t406;
    *(uint8_t*)0x7fff001fef9a = t407;
    *(uint8_t*)0x7fff001fef99 = t408;
    *(uint64_t*)0x7fff001fef98 = v6923;

    // 0x1408767b4: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t409;
    *(uint8_t*)0x7fff001fefb6 = t410;
    *(uint8_t*)0x7fff001fefb5 = t411;
    *(uint8_t*)0x7fff001fefb4 = t412;
    *(uint8_t*)0x7fff001fefb3 = t413;
    *(uint8_t*)0x7fff001fefb2 = t414;
    *(uint8_t*)0x7fff001fefb1 = t415;
    *(uint64_t*)0x7fff001fefb0 = v6952;

    // 0x140876833: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t416;
    *(uint8_t*)0x7fff001fefde = t417;
    *(uint8_t*)0x7fff001fefdd = t418;
    *(uint8_t*)0x7fff001fefdc = t419;
    *(uint8_t*)0x7fff001fefdb = t420;
    *(uint8_t*)0x7fff001fefda = t421;
    *(uint8_t*)0x7fff001fefd9 = t422;
    *(uint64_t*)0x7fff001fefd8 = v7083;

    // 0x140444d20: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x140444d25;

    // 0x140444d2d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x140444d31;

    // 0x140025696: push r14
    *(uint8_t*)0x7fff001feff7 = t423;
    *(uint8_t*)0x7fff001feff6 = t424;
    *(uint8_t*)0x7fff001feff5 = t425;
    *(uint8_t*)0x7fff001feff4 = t426;
    *(uint8_t*)0x7fff001feff3 = t427;
    *(uint8_t*)0x7fff001feff2 = t428;
    *(uint8_t*)0x7fff001feff1 = t429;
    *(uint64_t*)0x7fff001feff0 = v7330;

    // 0x140025698: push rsi
    *(uint8_t*)0x7fff001fefef = t430;
    *(uint8_t*)0x7fff001fefee = t431;
    *(uint8_t*)0x7fff001fefed = t432;
    *(uint8_t*)0x7fff001fefec = t433;
    *(uint8_t*)0x7fff001fefeb = t434;
    *(uint8_t*)0x7fff001fefea = t435;
    *(uint8_t*)0x7fff001fefe9 = t436;
    *(uint64_t*)0x7fff001fefe8 = v7338;

    // 0x140025699: push rdi
    *(uint8_t*)0x7fff001fefe7 = t437;
    *(uint8_t*)0x7fff001fefe6 = t438;
    *(uint8_t*)0x7fff001fefe5 = t439;
    *(uint8_t*)0x7fff001fefe4 = t440;
    *(uint8_t*)0x7fff001fefe3 = t441;
    *(uint8_t*)0x7fff001fefe2 = t442;
    *(uint8_t*)0x7fff001fefe1 = t443;
    *(uint64_t*)0x7fff001fefe0 = v7370;

    // 0x14002569a: push rbx
    *(uint8_t*)0x7fff001fefdf = t444;
    *(uint8_t*)0x7fff001fefde = t445;
    *(uint8_t*)0x7fff001fefdd = t446;
    *(uint8_t*)0x7fff001fefdc = t447;
    *(uint8_t*)0x7fff001fefdb = t448;
    *(uint8_t*)0x7fff001fefda = t449;
    *(uint8_t*)0x7fff001fefd9 = t450;
    *(uint64_t*)0x7fff001fefd8 = v7368;

    // 0x1400256db: mov qword ptr [rsi], r8
    *(uint8_t*)0x7 = t451;
    *(uint8_t*)0x6 = t452;
    *(uint8_t*)0x5 = t453;
    *(uint8_t*)0x4 = t454;
    *(uint8_t*)0x3 = t455;
    *(uint8_t*)0x2 = t456;
    *(uint8_t*)0x1 = t457;
    *(uint64_t*)0x0 = v7324;

    // 0x140025716: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = 0x140025718;

    // 0x35a11db2d1fee54c: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t458;
    *(uint8_t*)0x35a11db2d1fee54c = t458;

    // 0x35a11db2d1fee54e: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t459;
    *(uint8_t*)0x35a11db2d1fee54c = t459;

    // 0x35a11db2d1fee550: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t460;
    *(uint8_t*)0x35a11db2d1fee54c = t460;

    // 0x35a11db2d1fee552: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t461;
    *(uint8_t*)0x35a11db2d1fee54c = t461;

    // 0x35a11db2d1fee554: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t462;
    *(uint8_t*)0x35a11db2d1fee54c = t462;

    // 0x35a11db2d1fee556: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t463;
    *(uint8_t*)0x35a11db2d1fee54c = t463;

    // 0x35a11db2d1fee558: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t464;
    *(uint8_t*)0x35a11db2d1fee54c = t464;

    // 0x35a11db2d1fee55a: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t465;
    *(uint8_t*)0x35a11db2d1fee54c = t465;

    // 0x35a11db2d1fee55c: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t466;
    *(uint8_t*)0x35a11db2d1fee54c = t466;

    // 0x35a11db2d1fee55e: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t467;
    *(uint8_t*)0x35a11db2d1fee54c = t467;

    // 0x35a11db2d1fee560: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t468;
    *(uint8_t*)0x35a11db2d1fee54c = t468;

    // 0x35a11db2d1fee562: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t469;
    *(uint8_t*)0x35a11db2d1fee54c = t469;

    // 0x35a11db2d1fee564: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t470;
    *(uint8_t*)0x35a11db2d1fee54c = t470;

    // 0x35a11db2d1fee566: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t471;
    *(uint8_t*)0x35a11db2d1fee54c = t471;

    // 0x35a11db2d1fee568: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t472;
    *(uint8_t*)0x35a11db2d1fee54c = t472;

    // 0x35a11db2d1fee56a: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t473;
    *(uint8_t*)0x35a11db2d1fee54c = t473;

    // 0x35a11db2d1fee56c: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t474;
    *(uint8_t*)0x35a11db2d1fee54c = t474;

    // 0x35a11db2d1fee56e: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t475;
    *(uint8_t*)0x35a11db2d1fee54c = t475;

    // 0x35a11db2d1fee570: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t476;
    *(uint8_t*)0x35a11db2d1fee54c = t476;

    // 0x35a11db2d1fee572: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t477;
    *(uint8_t*)0x35a11db2d1fee54c = t477;

    // 0x35a11db2d1fee574: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t478;
    *(uint8_t*)0x35a11db2d1fee54c = t478;

    // 0x35a11db2d1fee576: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t479;
    *(uint8_t*)0x35a11db2d1fee54c = t479;

    // 0x35a11db2d1fee578: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t480;
    *(uint8_t*)0x35a11db2d1fee54c = t480;

    // 0x35a11db2d1fee57a: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t481;
    *(uint8_t*)0x35a11db2d1fee54c = t481;

    // 0x35a11db2d1fee57c: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t482;
    *(uint8_t*)0x35a11db2d1fee54c = t482;

    // 0x35a11db2d1fee57e: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t483;
    *(uint8_t*)0x35a11db2d1fee54c = t483;

    // 0x35a11db2d1fee580: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t484;
    *(uint8_t*)0x35a11db2d1fee54c = t484;

    // 0x35a11db2d1fee582: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t485;
    *(uint8_t*)0x35a11db2d1fee54c = t485;

    // 0x35a11db2d1fee584: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t486;
    *(uint8_t*)0x35a11db2d1fee54c = t486;

    // 0x35a11db2d1fee586: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t487;
    *(uint8_t*)0x35a11db2d1fee54c = t487;

    // 0x35a11db2d1fee588: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t488;
    *(uint8_t*)0x35a11db2d1fee54c = t488;

    // 0x35a11db2d1fee58a: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t489;
    *(uint8_t*)0x35a11db2d1fee54c = t489;

    // 0x35a11db2d1fee58c: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t490;
    *(uint8_t*)0x35a11db2d1fee54c = t490;

    // 0x35a11db2d1fee58e: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t491;
    *(uint8_t*)0x35a11db2d1fee54c = t491;

    // 0x35a11db2d1fee590: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t492;
    *(uint8_t*)0x35a11db2d1fee54c = t492;

    // 0x35a11db2d1fee592: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t493;
    *(uint8_t*)0x35a11db2d1fee54c = t493;

    // 0x35a11db2d1fee594: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t494;
    *(uint8_t*)0x35a11db2d1fee54c = t494;

    // 0x35a11db2d1fee596: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t495;
    *(uint8_t*)0x35a11db2d1fee54c = t495;

    // 0x35a11db2d1fee598: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t496;
    *(uint8_t*)0x35a11db2d1fee54c = t496;

    // 0x35a11db2d1fee59a: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t497;
    *(uint8_t*)0x35a11db2d1fee54c = t497;

    // 0x35a11db2d1fee59c: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t498;
    *(uint8_t*)0x35a11db2d1fee54c = t498;

    // 0x35a11db2d1fee59e: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t499;
    *(uint8_t*)0x35a11db2d1fee54c = t499;

    // 0x35a11db2d1fee5a0: add byte ptr [rax], al
    *(uint8_t*)0x35a11db2d1fee54c = t500;
    *(uint8_t*)0x35a11db2d1fee54c = t500;
```
