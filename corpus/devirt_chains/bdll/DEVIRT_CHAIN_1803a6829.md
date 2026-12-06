# Devirtualized pseudocode — chain bdll_1803a6829

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a6829` |
| seed | `0x2eafd06230fb3234` |
| insns_emulated | `3652` |
| expected_insns | `1101` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a58089be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1048 |
| raw mem_writes | 6637 |
| stmts after lifting | 2913 |
| constant-only writes before fold | 1370 |
| constant-only writes after fold  | 1370 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 765 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a58089c0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = (v4042 * v4027)
    t4 = (v4162 * v4147)
    t5 = zext<?>(v4179)
    t6 = (v4193 * v4180)
    t7 = (v4195 + v2054)
    t8 = zext<?>(v4218)
    t9 = (v4232 * v4219)
   t10 = (v4234 + 0x600000000400)
   t11 = (v4572 + v4403)
   t12 = (v4585 + v4565)
   t13 = (v4857 - v4849)
   t14 = (v4859 + v4831)
   t15 = -(v4883)
   t16 = (v4883 + v4849)
   t17 = (v4895 + v4903)
   t18 = (v4923 ^ v4921)
   t19 = (v4925 * v4921)
   t20 = (v4936 >> 0x3c)
   t21 = (v4945 >> 0x20)
   t22 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t23 = (v4963 ^ v4961)
   t24 = (v4965 * v4961)
   t25 = (v4976 >> 0x3c)
   t26 = (v4985 >> 0x20)
   t27 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
   t28 = (v4954 ^ v4932)
   t29 = (v5001 * v4921)
   t30 = (v4994 ^ v4972)
   t31 = (v5012 * v4961)
   t32 = (v5008 ^ v5019)
   t33 = (v5030 + v5023)
   t34 = (v5042 ^ v5040)
   t35 = (v5044 * v5040)
   t36 = (v5055 >> 0x3c)
   t37 = (v5064 >> 0x20)
   t38 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
   t39 = (v5073 ^ v5051)
   t40 = (v5080 * v5040)
   t41 = (v5087 ^ v5019)
   t42 = (v5098 ^ v5091)
   t43 = (v5109 ^ v5107)
   t44 = (v5111 * v5107)
   t45 = (v5122 >> 0x3c)
   t46 = (v5131 >> 0x20)
   t47 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
   t48 = (v5140 ^ v5118)
   t49 = (v5147 * v5107)
   t50 = (v5154 ^ v5019)
   t51 = (v5165 ^ v5158)
   t52 = (v5167 | v5100)
   t53 = concat(0x0, ((v5186 == 1) ? 0x1 : 0x0))
   t54 = (v5192 ^ v5190)
   t55 = (v5194 * v5190)
   t56 = (v5205 >> 0x3c)
   t57 = (v5214 >> 0x20)
   t58 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
   t59 = (v5223 ^ v5201)
   t60 = (v5230 * v5190)
   t61 = (v5237 ^ v5019)
   t62 = concat(0x0, ((v5256 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5262)
   t64 = (v5032 * v5270)
   t65 = (v5407 - v5383)
   t66 = (v5417 + v5383)
   t67 = (v5429 - v5421)
   t68 = (v5439 + v5431)
   t69 = (v5565 - v5506)
   t70 = (v5579 - v5506)
   t71 = (v5581 - v5575)
   t72 = (v5597 + v5589)
   t73 = (v5714 + v5506)
   t74 = (v5703 - v5506)
   t75 = (v5724 - v5575)
   t76 = (v5748 - v5716)
   t77 = (v5740 - v5771)
   t78 = (v5783 + v5775)
   t79 = (v5716 + v4312)
   t80 = (v5793 + v5771)
   t81 = (v5821 + v5813)
   t82 = (v5823 + 0x172d6)
   t83 = (v5907 * v5922)
   t84 = (v5939 * v5941)
   t85 = (v5960 * v5941)
   t86 = (v5981 * v5941)
   t87 = (v5941 * v5979)
   t88 = (v5987 + v4727)
   t89 = (v5999 * v5966)
   t90 = (v5983 + v6001)
   t91 = (v5991 + v6001)
   t92 = (v6043 * v4403)
   t93 = (v6070 + v6062)
   t94 = -(v4919)
   t95 = (v6122 * v5958)
   t96 = (v6130 + v4919)
   t97 = -(v6134)
   t98 = (v6227 | v5958)
   t99 = (v6264 * v4128)
  t100 = -(v6266)
  t101 = (v6302 + v6283)
  t102 = (v6331 * v4147)
  t103 = (v6338 + v5924)
  t104 = (v6342 + v6120)
  t105 = (v6384 * v4418)
  t106 = zext<?>(v6401)
  t107 = (v6415 * v6402)
  t108 = (v6421 * v6423)
  t109 = (v6423 + v6417)
  t110 = (v6257 * v6429)
  t111 = (v6417 - v6448)
  t112 = (v6425 + v6463)
  t113 = (v6494 - v6103)
  t114 = (v6580 - v6180)
  t115 = (v6651 * v6255)
  t116 = (v6659 + v6655)
  t117 = (v6655 - v6671)
  t118 = (v6694 + v6686)
  t119 = (v6729 + v6721)
  t120 = zext<?>(v6798)
  t121 = (v6806 * v6796)
  t122 = zext<?>(v6853)
  t123 = (v6867 * v6653)
  t124 = -(v6875)
  t125 = (v6796 + v6879)
  t126 = (v6912 * v6918)
  t127 = (v6799 + v6920)
  t128 = (v6932 * v6914)
  t129 = (v6914 * v6949)
  t130 = (v6951 + v6924)
  t131 = (v6963 + v6965)
  t132 = (v6975 - v6967)
  t133 = (v6985 * v6987)
  t134 = (v6993 - v6995)
  t135 = (v6997 + v6989)
  t136 = (v7017 + v6342)
  t137 = (v7024 - v6995)
  t138 = (v7063 + v7055)
  t139 = (v7123 + v7121)
  t140 = (v6887 >> 0x9)
  t141 = (v6463 + v7171)
  t142 = (v6879 + v7171)
  t143 = (v7194 * v4418)
  t144 = (v7292 + v4364)
  t145 = (v7294 - v6314)
  t146 = (v6429 - v7125)
  t147 = (v7178 - v7121)
  t148 = (v7186 - v7376)
  t149 = (v6721 - v6739)
  t150 = (v7420 + v7412)
  t151 = (v7459 | v5263)
  t152 = (v7483 * v7476)
  t153 = (v7510 + v4049)
  t154 = (v7269 + v7512)
  t155 = (v7547 + v6314)
  t156 = (v7563 + v7318)
  t157 = (v7590 * v7592)
  t158 = (v7594 + v4164)
  t159 = (v7598 + v6369)
  t160 = (v7614 + v7335)
  t161 = (v7682 * v7684)
  t162 = (v7690 * v7684)
  t163 = (v7692 + v4364)
  t164 = (v7696 * v7476)
  t165 = (v7704 + v7686)
  t166 = (v7727 * v4180)
  t167 = (v7733 * v7476)
  t168 = (v7735 + v7729)
  t169 = (v7758 * v6402)
  t170 = (v7764 + v7760)
  t171 = (v7766 + v6479)
  t172 = (v7782 + v7372)
  t173 = (v7815 + v7376)
  t174 = (v7823 + v7386)
  t175 = (v7850 * v4219)
  t176 = (v7476 * v4238)
  t177 = (v7856 + v7852)
  t178 = concat(extract<63:8>(v7860), 0x2f)
  t179 = concat(extract<63:8>(v7860), 0xd0)
  t180 = (v7946 * v5962)
  t181 = (v7948 + v5943)
  t182 = (v7952 + v7960)
  t183 = (v7970 - v7960)
  t184 = (v7962 + v7980)
  t185 = (v7972 - v7980)
  t186 = (v7998 + v7982)
  t187 = -(v8051)
  t188 = (v8069 + v8053)
  t189 = (v7472 + v6386)
  t190 = (v8164 - v8166)
  t191 = (v8168 - v8176)
  t192 = (v8166 + v6134)
  t193 = (v8190 + v8176)
  t194 = (v8198 + v8186)
  t195 = (v8374 * v5263)
  t196 = (v8390 + v8382)
  t197 = (v8382 - v8400)
  t198 = (v8412 + v8404)
  t199 = (v8376 + v8299)
  t200 = (v8422 + v6671)
  t201 = (v8438 + v5831)
  t202 = (v8446 + v6739)
  t203 = (v8466 + v8400)
  t204 = (v8482 + v8474)
  t205 = (v8702 * v8700)
  t206 = (v8708 >> 0x20)
  t207 = (v8717 >> 0x3c)
  t208 = zext<?>(v8728)
  t209 = (v8726 >> (zext<64>(extract<7:0>(v8719)) & 0x3f))
  t210 = (v8731 ^ v8704)
  t211 = (v8738 * v8700)
  t212 = (v8745 ^ v8698)
  t213 = (v8696 << 0x9)
  t214 = (v8756 | v8532)
  t215 = zext<?>(v8771)
  t216 = (v8710 >> (zext<64>(extract<7:0>(v8719)) & 0x3f))
  t217 = (v8704 ^ v8774)
  t218 = (v8781 * v8700)
  t219 = (v8788 ^ v8698)
  t220 = (v8799 * v8749)
  t221 = -(v8801)
  t222 = (v8817 * v8749)
  t223 = -(v8819)
  t224 = (v8835 * v8749)
  t225 = -(v8837)
  t226 = (v8853 * v8749)
  t227 = -(v8855)
  t228 = (v8871 * v8792)
  t229 = (v8877 ^ v8698)
  t230 = (v8879 ^ v8873)
  t231 = (v8893 * v8749)
  t232 = (v8899 - v8895)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2247)
  t290 = extract<55:48>(v2247)
  t291 = extract<47:40>(v2247)
  t292 = extract<39:32>(v2247)
  t293 = extract<31:24>(v2247)
  t294 = extract<23:16>(v2247)
  t295 = extract<15:8>(v2247)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v4027)
  t318 = extract<55:48>(v4027)
  t319 = extract<47:40>(v4027)
  t320 = extract<39:32>(v4027)
  t321 = extract<31:24>(v4027)
  t322 = extract<23:16>(v4027)
  t323 = extract<15:8>(v4027)
  t324 = extract<63:56>(v4049)
  t325 = extract<55:48>(v4049)
  t326 = extract<47:40>(v4049)
  t327 = extract<39:32>(v4049)
  t328 = extract<31:24>(v4049)
  t329 = extract<23:16>(v4049)
  t330 = extract<15:8>(v4049)
  t331 = extract<63:56>(v4128)
  t332 = extract<55:48>(v4128)
  t333 = extract<47:40>(v4128)
  t334 = extract<39:32>(v4128)
  t335 = extract<31:24>(v4128)
  t336 = extract<23:16>(v4128)
  t337 = extract<15:8>(v4128)
  t338 = extract<63:56>(v4147)
  t339 = extract<55:48>(v4147)
  t340 = extract<47:40>(v4147)
  t341 = extract<39:32>(v4147)
  t342 = extract<31:24>(v4147)
  t343 = extract<23:16>(v4147)
  t344 = extract<15:8>(v4147)
  t345 = extract<63:56>(v4164)
  t346 = extract<55:48>(v4164)
  t347 = extract<47:40>(v4164)
  t348 = extract<39:32>(v4164)
  t349 = extract<31:24>(v4164)
  t350 = extract<23:16>(v4164)
  t351 = extract<15:8>(v4164)
  t352 = extract<31:0>(v4053)
  t353 = extract<63:56>(v4180)
  t354 = extract<55:48>(v4180)
  t355 = extract<47:40>(v4180)
  t356 = extract<39:32>(v4180)
  t357 = extract<31:24>(v4053)
  t358 = extract<23:16>(v4053)
  t359 = extract<15:8>(v4053)
  t360 = extract<63:56>(v4199)
  t361 = extract<55:48>(v4199)
  t362 = extract<47:40>(v4199)
  t363 = extract<39:32>(v4199)
  t364 = extract<31:24>(v4199)
  t365 = extract<23:16>(v4199)
  t366 = extract<15:8>(v4199)
  t367 = extract<31:0>(v4164)
  t368 = extract<63:56>(v4219)
  t369 = extract<55:48>(v4219)
  t370 = extract<47:40>(v4219)
  t371 = extract<39:32>(v4219)
  t372 = extract<63:56>(v4238)
  t373 = extract<55:48>(v4238)
  t374 = extract<47:40>(v4238)
  t375 = extract<39:32>(v4238)
  t376 = extract<31:24>(v4238)
  t377 = extract<23:16>(v4238)
  t378 = extract<15:8>(v4238)
  t379 = extract<63:56>(v4325)
  t380 = extract<55:48>(v4325)
  t381 = extract<47:40>(v4325)
  t382 = extract<39:32>(v4325)
  t383 = extract<31:24>(v4325)
  t384 = extract<23:16>(v4325)
  t385 = extract<15:8>(v4325)
  t386 = extract<63:56>(v4364)
  t387 = extract<55:48>(v4364)
  t388 = extract<47:40>(v4364)
  t389 = extract<39:32>(v4364)
  t390 = extract<31:24>(v4364)
  t391 = extract<23:16>(v4364)
  t392 = extract<15:8>(v4364)
  t393 = extract<63:56>(v4377)
  t394 = extract<55:48>(v4377)
  t395 = extract<47:40>(v4377)
  t396 = extract<39:32>(v4377)
  t397 = extract<31:24>(v4377)
  t398 = extract<23:16>(v4377)
  t399 = extract<15:8>(v4377)
  t400 = extract<63:56>(v4390)
  t401 = extract<55:48>(v4390)
  t402 = extract<47:40>(v4390)
  t403 = extract<39:32>(v4390)
  t404 = extract<31:24>(v4390)
  t405 = extract<23:16>(v4390)
  t406 = extract<15:8>(v4390)
  t407 = extract<63:56>(v4405)
  t408 = extract<55:48>(v4405)
  t409 = extract<47:40>(v4405)
  t410 = extract<39:32>(v4405)
  t411 = extract<31:24>(v4405)
  t412 = extract<23:16>(v4405)
  t413 = extract<15:8>(v4405)
  t414 = extract<63:56>(v4418)
  t415 = extract<55:48>(v4418)
  t416 = extract<47:40>(v4418)
  t417 = extract<39:32>(v4418)
  t418 = extract<31:24>(v4418)
  t419 = extract<23:16>(v4418)
  t420 = extract<15:8>(v4418)
  t421 = extract<63:56>(v4403)
  t422 = extract<55:48>(v4403)
  t423 = extract<47:40>(v4403)
  t424 = extract<39:32>(v4403)
  t425 = extract<31:24>(v4403)
  t426 = extract<23:16>(v4403)
  t427 = extract<15:8>(v4403)
  t428 = extract<63:56>(v4593)
  t429 = extract<55:48>(v4593)
  t430 = extract<47:40>(v4593)
  t431 = extract<39:32>(v4593)
  t432 = extract<31:24>(v4593)
  t433 = extract<23:16>(v4593)
  t434 = extract<15:8>(v4593)
  t435 = extract<63:56>(v4727)
  t436 = extract<55:48>(v4727)
  t437 = extract<47:40>(v4727)
  t438 = extract<39:32>(v4727)
  t439 = extract<31:24>(v4727)
  t440 = extract<23:16>(v4727)
  t441 = extract<15:8>(v4727)
  t442 = extract<63:56>(v4793)
  t443 = extract<55:48>(v4793)
  t444 = extract<47:40>(v4793)
  t445 = extract<39:32>(v4793)
  t446 = extract<31:24>(v4793)
  t447 = extract<23:16>(v4793)
  t448 = extract<15:8>(v4793)
  t449 = (v5241 - v5248)
  t450 = (extract<31:0>(v5260) & extract<31:0>(v5188))
  t451 = extract<63:56>(v5263)
  t452 = extract<55:48>(v5263)
  t453 = extract<47:40>(v5263)
  t454 = extract<39:32>(v5263)
  t455 = extract<31:24>(v5262)
  t456 = extract<23:16>(v5262)
  t457 = extract<15:8>(v5262)
  t458 = extract<63:56>(v5831)
  t459 = extract<55:48>(v5831)
  t460 = extract<47:40>(v5831)
  t461 = extract<39:32>(v5831)
  t462 = extract<31:24>(v5831)
  t463 = extract<23:16>(v5831)
  t464 = extract<15:8>(v5831)
  t465 = extract<63:56>(v5877)
  t466 = extract<55:48>(v5877)
  t467 = extract<47:40>(v5877)
  t468 = extract<39:32>(v5877)
  t469 = extract<31:24>(v5877)
  t470 = extract<23:16>(v5877)
  t471 = extract<15:8>(v5877)
  t472 = extract<63:56>(v5907)
  t473 = extract<55:48>(v5907)
  t474 = extract<47:40>(v5907)
  t475 = extract<39:32>(v5907)
  t476 = extract<31:24>(v5907)
  t477 = extract<23:16>(v5907)
  t478 = extract<15:8>(v5907)
  t479 = extract<63:56>(v5924)
  t480 = extract<55:48>(v5924)
  t481 = extract<47:40>(v5924)
  t482 = extract<39:32>(v5924)
  t483 = extract<31:24>(v5924)
  t484 = extract<23:16>(v5924)
  t485 = extract<15:8>(v5924)
  t486 = extract<63:56>(v5943)
  t487 = extract<55:48>(v5943)
  t488 = extract<47:40>(v5943)
  t489 = extract<39:32>(v5943)
  t490 = extract<31:24>(v5943)
  t491 = extract<23:16>(v5943)
  t492 = extract<15:8>(v5943)
  t493 = extract<63:56>(v5962)
  t494 = extract<55:48>(v5962)
  t495 = extract<47:40>(v5962)
  t496 = extract<39:32>(v5962)
  t497 = extract<31:24>(v5962)
  t498 = extract<23:16>(v5962)
  t499 = extract<15:8>(v5962)
  t500 = extract<63:56>(v6005)
  t501 = extract<55:48>(v6005)
  t502 = extract<47:40>(v6005)
  t503 = extract<39:32>(v6005)
  t504 = extract<31:24>(v6005)
  t505 = extract<23:16>(v6005)
  t506 = extract<15:8>(v6005)
  t507 = extract<63:56>(v6024)
  t508 = extract<55:48>(v6024)
  t509 = extract<47:40>(v6024)
  t510 = extract<39:32>(v6024)
  t511 = extract<31:24>(v6024)
  t512 = extract<23:16>(v6024)
  t513 = extract<15:8>(v6024)
  t514 = extract<63:56>(v6072)
  t515 = extract<55:48>(v6072)
  t516 = extract<47:40>(v6072)
  t517 = extract<39:32>(v6072)
  t518 = extract<31:24>(v6072)
  t519 = extract<23:16>(v6072)
  t520 = extract<15:8>(v6072)
  t521 = extract<63:56>(v6103)
  t522 = extract<55:48>(v6103)
  t523 = extract<47:40>(v6103)
  t524 = extract<39:32>(v6103)
  t525 = extract<31:24>(v6103)
  t526 = extract<23:16>(v6103)
  t527 = extract<15:8>(v6103)
  t528 = extract<63:56>(v6150)
  t529 = extract<55:48>(v6150)
  t530 = extract<47:40>(v6150)
  t531 = extract<39:32>(v6150)
  t532 = extract<31:24>(v6150)
  t533 = extract<23:16>(v6150)
  t534 = extract<15:8>(v6150)
  t535 = extract<63:56>(v6134)
  t536 = extract<55:48>(v6134)
  t537 = extract<47:40>(v6134)
  t538 = extract<39:32>(v6134)
  t539 = extract<31:24>(v6134)
  t540 = extract<23:16>(v6134)
  t541 = extract<15:8>(v6134)
  t542 = extract<63:56>(v6180)
  t543 = extract<55:48>(v6180)
  t544 = extract<47:40>(v6180)
  t545 = extract<39:32>(v6180)
  t546 = extract<31:24>(v6180)
  t547 = extract<23:16>(v6180)
  t548 = extract<15:8>(v6180)
  t549 = extract<63:56>(v6266)
  t550 = extract<55:48>(v6266)
  t551 = extract<47:40>(v6266)
  t552 = extract<39:32>(v6266)
  t553 = extract<31:24>(v6266)
  t554 = extract<23:16>(v6266)
  t555 = extract<15:8>(v6266)
  t556 = extract<63:56>(v6283)
  t557 = extract<55:48>(v6283)
  t558 = extract<47:40>(v6283)
  t559 = extract<39:32>(v6283)
  t560 = extract<31:24>(v6283)
  t561 = extract<23:16>(v6283)
  t562 = extract<15:8>(v6283)
  t563 = extract<63:56>(v6314)
  t564 = extract<55:48>(v6314)
  t565 = extract<47:40>(v6314)
  t566 = extract<39:32>(v6314)
  t567 = extract<31:24>(v6314)
  t568 = extract<23:16>(v6314)
  t569 = extract<15:8>(v6314)
  t570 = extract<63:56>(v6342)
  t571 = extract<55:48>(v6342)
  t572 = extract<47:40>(v6342)
  t573 = extract<39:32>(v6342)
  t574 = extract<31:24>(v6342)
  t575 = extract<23:16>(v6342)
  t576 = extract<15:8>(v6342)
  t577 = extract<63:56>(v6369)
  t578 = extract<55:48>(v6369)
  t579 = extract<47:40>(v6369)
  t580 = extract<39:32>(v6369)
  t581 = extract<31:24>(v6369)
  t582 = extract<23:16>(v6369)
  t583 = extract<15:8>(v6369)
  t584 = extract<63:56>(v6386)
  t585 = extract<55:48>(v6386)
  t586 = extract<47:40>(v6386)
  t587 = extract<39:32>(v6386)
  t588 = extract<31:24>(v6386)
  t589 = extract<23:16>(v6386)
  t590 = extract<15:8>(v6386)
  t591 = extract<31:0>(v6386)
  t592 = extract<63:56>(v6402)
  t593 = extract<55:48>(v6402)
  t594 = extract<47:40>(v6402)
  t595 = extract<39:32>(v6402)
  t596 = extract<63:56>(v6429)
  t597 = extract<55:48>(v6429)
  t598 = extract<47:40>(v6429)
  t599 = extract<39:32>(v6429)
  t600 = extract<31:24>(v6429)
  t601 = extract<23:16>(v6429)
  t602 = extract<15:8>(v6429)
  t603 = extract<63:56>(v6448)
  t604 = extract<55:48>(v6448)
  t605 = extract<47:40>(v6448)
  t606 = extract<39:32>(v6448)
  t607 = extract<31:24>(v6448)
  t608 = extract<23:16>(v6448)
  t609 = extract<15:8>(v6448)
  t610 = extract<63:56>(v6479)
  t611 = extract<55:48>(v6479)
  t612 = extract<47:40>(v6479)
  t613 = extract<39:32>(v6479)
  t614 = extract<31:24>(v6479)
  t615 = extract<23:16>(v6479)
  t616 = extract<15:8>(v6479)
  t617 = extract<63:56>(v6504)
  t618 = extract<55:48>(v6504)
  t619 = extract<47:40>(v6504)
  t620 = extract<39:32>(v6504)
  t621 = extract<31:24>(v6504)
  t622 = extract<23:16>(v6504)
  t623 = extract<15:8>(v6504)
  t624 = extract<63:56>(v6565)
  t625 = extract<55:48>(v6565)
  t626 = extract<47:40>(v6565)
  t627 = extract<39:32>(v6565)
  t628 = extract<31:24>(v6565)
  t629 = extract<23:16>(v6565)
  t630 = extract<15:8>(v6565)
  t631 = extract<63:56>(v6596)
  t632 = extract<55:48>(v6596)
  t633 = extract<47:40>(v6596)
  t634 = extract<39:32>(v6596)
  t635 = extract<31:24>(v6596)
  t636 = extract<23:16>(v6596)
  t637 = extract<15:8>(v6596)
  t638 = extract<63:56>(v6671)
  t639 = extract<55:48>(v6671)
  t640 = extract<47:40>(v6671)
  t641 = extract<39:32>(v6671)
  t642 = extract<31:24>(v6671)
  t643 = extract<23:16>(v6671)
  t644 = extract<15:8>(v6671)
  t645 = extract<63:56>(v6739)
  t646 = extract<55:48>(v6739)
  t647 = extract<47:40>(v6739)
  t648 = extract<39:32>(v6739)
  t649 = extract<31:24>(v6739)
  t650 = extract<23:16>(v6739)
  t651 = extract<15:8>(v6739)
  t652 = (0x1ff & extract<31:0>(v6796))
  t653 = extract<31:0>(v6808)
  t654 = extract<63:56>(v6854)
  t655 = extract<55:48>(v6854)
  t656 = extract<47:40>(v6854)
  t657 = extract<39:32>(v6854)
  t658 = extract<31:24>(v6808)
  t659 = extract<23:16>(v6808)
  t660 = extract<15:8>(v6808)
  t661 = extract<63:56>(v6897)
  t662 = extract<55:48>(v6897)
  t663 = extract<47:40>(v6897)
  t664 = extract<39:32>(v6897)
  t665 = extract<31:24>(v6897)
  t666 = extract<23:16>(v6897)
  t667 = extract<15:8>(v6897)
  t668 = extract<63:56>(v6934)
  t669 = extract<55:48>(v6934)
  t670 = extract<47:40>(v6934)
  t671 = extract<39:32>(v6934)
  t672 = extract<31:24>(v6934)
  t673 = extract<23:16>(v6934)
  t674 = extract<15:8>(v6934)
  t675 = extract<63:56>(v7065)
  t676 = extract<55:48>(v7065)
  t677 = extract<47:40>(v7065)
  t678 = extract<39:32>(v7065)
  t679 = extract<31:24>(v7065)
  t680 = extract<23:16>(v7065)
  t681 = extract<15:8>(v7065)
  t682 = extract<63:56>((v6429 - v7125))
  t683 = extract<55:48>((v6429 - v7125))
  t684 = extract<47:40>((v6429 - v7125))
  t685 = extract<39:32>((v6429 - v7125))
  t686 = extract<31:24>((v6429 - v7125))
  t687 = extract<23:16>((v6429 - v7125))
  t688 = extract<15:8>((v6429 - v7125))
  t689 = extract<63:56>(v7196)
  t690 = extract<55:48>(v7196)
  t691 = extract<47:40>(v7196)
  t692 = extract<39:32>(v7196)
  t693 = extract<31:24>(v7196)
  t694 = extract<23:16>(v7196)
  t695 = extract<15:8>(v7196)
  t696 = extract<63:56>(v7318)
  t697 = extract<55:48>(v7318)
  t698 = extract<47:40>(v7318)
  t699 = extract<39:32>(v7318)
  t700 = extract<31:24>(v7318)
  t701 = extract<23:16>(v7318)
  t702 = extract<15:8>(v7318)
  t703 = extract<63:56>(v7335)
  t704 = extract<55:48>(v7335)
  t705 = extract<47:40>(v7335)
  t706 = extract<39:32>(v7335)
  t707 = extract<31:24>(v7335)
  t708 = extract<23:16>(v7335)
  t709 = extract<15:8>(v7335)
  t710 = extract<63:56>(v7489)
  t711 = extract<55:48>(v7489)
  t712 = extract<47:40>(v7489)
  t713 = extract<39:32>(v7489)
  t714 = extract<31:24>(v7489)
  t715 = extract<23:16>(v7489)
  t716 = extract<15:8>(v7489)
  t717 = extract<63:56>(v7520)
  t718 = extract<55:48>(v7520)
  t719 = extract<47:40>(v7520)
  t720 = extract<39:32>(v7520)
  t721 = extract<31:24>(v7520)
  t722 = extract<23:16>(v7520)
  t723 = extract<15:8>(v7520)
  t724 = extract<63:56>(v7571)
  t725 = extract<55:48>(v7571)
  t726 = extract<47:40>(v7571)
  t727 = extract<39:32>(v7571)
  t728 = extract<31:24>(v7571)
  t729 = extract<23:16>(v7571)
  t730 = extract<15:8>(v7571)
  t731 = extract<63:56>(v7622)
  t732 = extract<55:48>(v7622)
  t733 = extract<47:40>(v7622)
  t734 = extract<39:32>(v7622)
  t735 = extract<31:24>(v7622)
  t736 = extract<23:16>(v7622)
  t737 = extract<15:8>(v7622)
  t738 = extract<63:56>(v7708)
  t739 = extract<55:48>(v7708)
  t740 = extract<47:40>(v7708)
  t741 = extract<39:32>(v7708)
  t742 = extract<31:24>(v7708)
  t743 = extract<23:16>(v7708)
  t744 = extract<15:8>(v7708)
  t745 = extract<63:56>(v7739)
  t746 = extract<55:48>(v7739)
  t747 = extract<47:40>(v7739)
  t748 = extract<39:32>(v7739)
  t749 = extract<31:24>(v7739)
  t750 = extract<23:16>(v7739)
  t751 = extract<15:8>(v7739)
  t752 = extract<63:56>(v7790)
  t753 = extract<55:48>(v7790)
  t754 = extract<47:40>(v7790)
  t755 = extract<39:32>(v7790)
  t756 = extract<31:24>(v7790)
  t757 = extract<23:16>(v7790)
  t758 = extract<15:8>(v7790)
  t759 = extract<63:56>(v7831)
  t760 = extract<55:48>(v7831)
  t761 = extract<47:40>(v7831)
  t762 = extract<39:32>(v7831)
  t763 = extract<31:24>(v7831)
  t764 = extract<23:16>(v7831)
  t765 = extract<15:8>(v7831)
  t766 = extract<63:56>(v7860)
  t767 = extract<55:48>(v7860)
  t768 = extract<47:40>(v7860)
  t769 = extract<39:32>(v7860)
  t770 = extract<31:24>(v7860)
  t771 = extract<23:16>(v7860)
  t772 = extract<15:8>(v7860)
  t773 = extract<63:56>(v7931)
  t774 = extract<55:48>(v7931)
  t775 = extract<47:40>(v7931)
  t776 = extract<39:32>(v7931)
  t777 = extract<31:24>(v7931)
  t778 = extract<23:16>(v7931)
  t779 = extract<15:8>(v7931)
  t780 = extract<63:56>(v8002)
  t781 = extract<55:48>(v8002)
  t782 = extract<47:40>(v8002)
  t783 = extract<39:32>(v8002)
  t784 = extract<31:24>(v8002)
  t785 = extract<23:16>(v8002)
  t786 = extract<15:8>(v8002)
  t787 = extract<63:56>(v8073)
  t788 = extract<55:48>(v8073)
  t789 = extract<47:40>(v8073)
  t790 = extract<39:32>(v8073)
  t791 = extract<31:24>(v8073)
  t792 = extract<23:16>(v8073)
  t793 = extract<15:8>(v8073)
  t794 = extract<63:56>(v8092)
  t795 = extract<55:48>(v8092)
  t796 = extract<47:40>(v8092)
  t797 = extract<39:32>(v8092)
  t798 = extract<31:24>(v8092)
  t799 = extract<23:16>(v8092)
  t800 = extract<15:8>(v8092)
  t801 = extract<63:56>(v8206)
  t802 = extract<55:48>(v8206)
  t803 = extract<47:40>(v8206)
  t804 = extract<39:32>(v8206)
  t805 = extract<31:24>(v8206)
  t806 = extract<23:16>(v8206)
  t807 = extract<15:8>(v8206)
  t808 = extract<63:56>(v8548)
  t809 = extract<55:48>(v8548)
  t810 = extract<47:40>(v8548)
  t811 = extract<39:32>(v8548)
  t812 = extract<31:24>(v8548)
  t813 = extract<23:16>(v8548)
  t814 = extract<15:8>(v8548)
  t815 = extract<63:56>(v8552)
  t816 = extract<55:48>(v8552)
  t817 = extract<47:40>(v8552)
  t818 = extract<39:32>(v8552)
  t819 = extract<31:24>(v8552)
  t820 = extract<23:16>(v8552)
  t821 = extract<15:8>(v8552)
  t822 = extract<63:56>(v8572)
  t823 = extract<55:48>(v8572)
  t824 = extract<47:40>(v8572)
  t825 = extract<39:32>(v8572)
  t826 = extract<31:24>(v8572)
  t827 = extract<23:16>(v8572)
  t828 = extract<15:8>(v8572)
  t829 = extract<63:56>(v8562)
  t830 = extract<55:48>(v8562)
  t831 = extract<47:40>(v8562)
  t832 = extract<39:32>(v8562)
  t833 = extract<31:24>(v8562)
  t834 = extract<23:16>(v8562)
  t835 = extract<15:8>(v8562)
  t836 = extract<63:56>(v8568)
  t837 = extract<55:48>(v8568)
  t838 = extract<47:40>(v8568)
  t839 = extract<39:32>(v8568)
  t840 = extract<31:24>(v8568)
  t841 = extract<23:16>(v8568)
  t842 = extract<15:8>(v8568)
  t843 = extract<63:56>(v8526)
  t844 = extract<55:48>(v8526)
  t845 = extract<47:40>(v8526)
  t846 = extract<39:32>(v8526)
  t847 = extract<31:24>(v8526)
  t848 = extract<23:16>(v8526)
  t849 = extract<15:8>(v8526)
  t850 = extract<63:56>(v8560)
  t851 = extract<55:48>(v8560)
  t852 = extract<47:40>(v8560)
  t853 = extract<39:32>(v8560)
  t854 = extract<31:24>(v8560)
  t855 = extract<23:16>(v8560)
  t856 = extract<15:8>(v8560)
  t857 = extract<31:0>(v8719)
  t858 = extract<7:0>(v8895)
  t859 = (0x2 * extract<7:0>(v8895))
  t860 = (0x3 * extract<7:0>(v8895))
  t861 = (0x4 * extract<7:0>(v8895))
  t862 = (0x5 * extract<7:0>(v8895))
  t863 = (0x6 * extract<7:0>(v8895))
  t864 = (0x7 * extract<7:0>(v8895))
  t865 = (0x8 * extract<7:0>(v8895))
  t866 = (0x9 * extract<7:0>(v8895))
  t867 = (0xa * extract<7:0>(v8895))
  t868 = (0xb * extract<7:0>(v8895))
  t869 = (0xc * extract<7:0>(v8895))
  t870 = (0xd * extract<7:0>(v8895))
  t871 = (0xe * extract<7:0>(v8895))
  t872 = (0xf * extract<7:0>(v8895))
  t873 = (0x10 * extract<7:0>(v8895))
  t874 = (0x11 * extract<7:0>(v8895))
  t875 = (0x12 * extract<7:0>(v8895))
  t876 = (0x13 * extract<7:0>(v8895))
  t877 = (0x14 * extract<7:0>(v8895))
  t878 = (0x15 * extract<7:0>(v8895))
  t879 = (0x16 * extract<7:0>(v8895))
  t880 = (0x17 * extract<7:0>(v8895))
  t881 = (0x18 * extract<7:0>(v8895))
  t882 = (0x19 * extract<7:0>(v8895))
  t883 = (0x1a * extract<7:0>(v8895))
  t884 = (0x1b * extract<7:0>(v8895))
  t885 = (0x1c * extract<7:0>(v8895))
  t886 = (0x1d * extract<7:0>(v8895))
  t887 = (0x1e * extract<7:0>(v8895))
  t888 = (0x1f * extract<7:0>(v8895))
  t889 = (0x20 * extract<7:0>(v8895))
  t890 = (0x21 * extract<7:0>(v8895))
  t891 = (0x22 * extract<7:0>(v8895))
  t892 = (0x23 * extract<7:0>(v8895))
  t893 = (0x24 * extract<7:0>(v8895))
  t894 = (0x25 * extract<7:0>(v8895))
  t895 = (0x26 * extract<7:0>(v8895))
  t896 = (0x27 * extract<7:0>(v8895))
  t897 = (0x28 * extract<7:0>(v8895))
  t898 = (0x29 * extract<7:0>(v8895))
  t899 = (0x2a * extract<7:0>(v8895))
  t900 = (0x2b * extract<7:0>(v8895))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18122cc5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e29eb4: mov rbp, rsp
    rbp = v2770;

    // 0x180e29ebe: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180e29eca: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180e29ed2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180e29f05: mov rax, r14
    rax = v2839;

    // 0x180e29f18: imul rcx, r11
    rcx = v2859;

    // 0x180e29f5e: mov rdx, r10
    rdx = v2805;

    // 0x180e29f61: xor rdx, rax
    rdx = v2958;

    // 0x180e29f68: mov rcx, rdx
    rcx = v2969;

    // 0x180e29f6f: mov rsi, rdx
    rsi = v2969;

    // 0x180e29f7c: mov rdi, rsi
    rdi = v2998;

    // 0x180e29f89: mov rsi, r10
    rsi = v2805;

    // 0x180e29f8c: xor rsi, rdx
    rsi = v3007;

    // 0x180e29f93: mov rcx, rsi
    rcx = v3018;

    // 0x180e29f9a: mov r8, rsi
    r8 = v3018;

    // 0x180e29fd1: mov rdx, r10
    rdx = v2805;

    // 0x180e29fd4: xor rdx, rax
    rdx = v3095;

    // 0x180e29fdb: mov rcx, rdx
    rcx = v3106;

    // 0x180e29fe2: mov rsi, rdx
    rsi = v3106;

    // 0x180e2a018: mov rdx, r10
    rdx = v2805;

    // 0x180e2a01b: xor rdx, rax
    rdx = v3178;

    // 0x180e2a022: mov rcx, rdx
    rcx = v3189;

    // 0x180e2a029: mov rsi, rdx
    rsi = v3189;

    // 0x180e2a05d: mov rdx, r10
    rdx = v2805;

    // 0x180e2a060: xor rdx, rax
    rdx = v3266;

    // 0x180e2a067: mov rcx, rdx
    rcx = v3277;

    // 0x180e2a06e: mov rsi, rdx
    rsi = v3277;

    // 0x180e2a07f: mov rdi, rsi
    rdi = v3313;

    // 0x180e2a08c: mov rdx, r10
    rdx = v2805;

    // 0x180e2a08f: mov r15, r10
    r15 = v2805;

    // 0x180e2a092: xor rdx, rax
    rdx = v3319;

    // 0x180e2a099: mov rcx, rdx
    rcx = v3332;

    // 0x180e2a0a0: mov rsi, rdx
    rsi = v3332;

    // 0x180e2a0cb: mov rsi, r10
    rsi = v2805;

    // 0x180e2a0ce: xor rsi, rdx
    rsi = v3388;

    // 0x180e2a0d5: mov rcx, rsi
    rcx = v3399;

    // 0x180e2a0dc: mov r10, rsi
    r10 = v3399;

    // 0x180e2a0e3: shr r10, cl
    r10 = v3414;

    // 0x180e2a104: sete r9b
    r9 = t1;

    // 0x180e2a112: mov rsi, r15
    rsi = v3323;

    // 0x180e2a115: xor rsi, rdx
    rsi = v3475;

    // 0x180e2a11c: mov rcx, rsi
    rcx = v3486;

    // 0x180e2a123: mov r10, rsi
    r10 = v3486;

    // 0x180e2a134: and r9b, r13b
    r9 = t1;

    // 0x180e2a157: mov rax, r15
    rax = v3323;

    // 0x180e2a15a: mov r10, r15
    r10 = v3323;

    // 0x180e2a15d: xor r10, rdx
    r10 = v3559;

    // 0x180e2a164: mov rcx, r10
    rcx = v3572;

    // 0x180e2a16b: mov rsi, r10
    rsi = v3572;

    // 0x180e2a182: xor r15, r10
    r15 = v3608;

    // 0x180e2a189: mov rcx, r15
    rcx = v3617;

    // 0x180e2a190: mov r8, r12
    r8 = v2673;

    // 0x180e2a193: mov r12, r15
    r12 = v3617;

    // 0x180e2a1c9: mov r15, rax
    r15 = v3561;

    // 0x180e2a1d3: xor r15, rdx
    r15 = v3689;

    // 0x180e2a1da: mov rcx, r15
    rcx = v3711;

    // 0x180e2a1e1: mov r12, r15
    r12 = v3711;

    // 0x180e2a206: sete bl
    rbx = t2;

    // 0x180e2a216: xor rax, rdx
    rax = v3785;

    // 0x180e2a21d: mov rcx, rax
    rcx = v3794;

    // 0x180e2a224: mov r12, rax
    r12 = v3794;

    // 0x180e2a24a: mov rsi, rax
    rsi = v3858;

    // 0x180e2a254: mov r15, qword ptr [rbp - 0x58]
    r15 = v2926;

    // 0x180e2a25e: mov r12, r13
    r12 = v2956;

    // 0x180e2a26e: mov r13, qword ptr [rbp - 0x40]
    r13 = v2807;

    // 0x180e2a275: mov rax, qword ptr [rbp - 0x28]
    rax = v3253;

    // 0x180e2a296: and bl, sil
    rbx = t2;

    // 0x180e2a299: and bl, r15b
    rbx = t2;

    // 0x180e2a2b0: imul rcx, rax
    rcx = v4006;

    // 0x180e2a2be: mul rdx
    rax = v4012;

    // 0x180e2a2c1: add rdx, rcx
    rdx = v4008;

    // 0x180e2a2c4: mov rdi, qword ptr [r8 + 0x38]
    rdi = v2050;

    // 0x180e2a2dc: imul rcx, rdi
    rcx = t3;

    // 0x180e2a2e0: mov rdi, rcx
    rdi = v4049;

    // 0x180e2a328: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x180e2a32c: add rcx, rbx
    rcx = v4126;

    // 0x180e2a336: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x180e2a34f: imul rbx, rcx
    rbx = t4;

    // 0x180e2a35a: mov edi, edi
    rdi = t5;

    // 0x180e2a36d: imul rcx, rdi
    rcx = t6;

    // 0x180e2a371: add rcx, qword ptr [r8 + 0xb8]
    rcx = t7;

    // 0x180e2a37f: mov ecx, ebx
    rcx = t8;

    // 0x180e2a392: imul rdi, rcx
    rdi = t9;

    // 0x180e2a396: add rdi, qword ptr [r8 + 0xf8]
    rdi = t10;

    // 0x180e2a3ae: mov rcx, rax
    rcx = v4014;

    // 0x180e2a3d6: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x180e2a3e0: mov rax, qword ptr [r8 + 8]
    rax = v2059;

    // 0x180e2a3e8: mov rax, qword ptr [r8 + 0x50]
    rax = v2234;

    // 0x180e2a401: mov rax, qword ptr [r8 + 0xa0]
    rax = v2055;

    // 0x180e2a40f: mov rax, qword ptr [r8 + 0xc8]
    rax = v2051;

    // 0x180e2a41d: mov rax, qword ptr [r8 + 0xf0]
    rax = v2247;

    // 0x180e2a42b: mov rbx, qword ptr [r8 + 0x120]
    rbx = v2058;

    // 0x180e2a432: mov rax, qword ptr [r8 + 0x138]
    rax = v2053;

    // 0x180e2a43d: mov rax, qword ptr [r8 + 0x178]
    rax = v2057;

    // 0x180e2a46a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2879;

    // 0x180e2a4aa: mov rax, r14
    rax = v2839;

    // 0x180e2a4bd: mov rax, rsi
    rax = v4499;

    // 0x180e2a4c0: or rax, r15
    rax = v3873;

    // 0x180e2a4c3: imul rdx, rax
    rdx = v4524;

    // 0x180e2a4c7: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x180e2a4ef: add rdi, rbx
    rdi = t11;

    // 0x180e2a4f2: add rdi, rdx
    rdi = t12;

    // 0x180e2a510: mov rdx, r14
    rdx = v2839;

    // 0x180e2a523: imul rdi, rax
    rdi = v4635;

    // 0x180e2a548: mov rdx, r14
    rdx = v2839;

    // 0x180e2a55b: imul rdi, rax
    rdi = v4697;

    // 0x180e2a56f: mov r9, qword ptr [rdx + rcx]
    r9 = v4403;

    // 0x180e2a584: mov rbx, r13
    rbx = v3906;

    // 0x180e2a587: mov rdx, r14
    rdx = v2839;

    // 0x180e2a59a: imul rdi, rax
    rdi = v4763;

    // 0x180e2a5ae: mov rax, qword ptr [rax + rcx]
    rax = v4403;

    // 0x180e2a5d6: mov rdx, r14
    rdx = v4833;

    // 0x180e2a5d9: mov rsi, r11
    rsi = v2835;

    // 0x180e2a5dc: imul rdx, r11
    rdx = v4841;

    // 0x180e2a5e3: mov rdi, r9
    rdi = v4727;

    // 0x180e2a5e6: sub rdi, rax
    rdi = t13;

    // 0x180e2a5e9: add rdi, rcx
    rdi = t14;

    // 0x180e2a5ef: imul rdi, r12
    rdi = v4867;

    // 0x180e2a5f3: sub r14, rdi
    r14 = t15;

    // 0x180e2a5f6: add rdi, rax
    rdi = t16;

    // 0x180e2a5f9: imul r14, r15
    r14 = v4887;

    // 0x180e2a5fd: mov r13, r15
    r13 = v3873;

    // 0x180e2a600: add rdi, r14
    rdi = t17;

    // 0x180e2a60d: mov r12, qword ptr [rax + rdi]
    r12 = v4403;

    // 0x180e2a61b: mov r11, r12
    r11 = v4919;

    // 0x180e2a61e: xor r11, rax
    r11 = t18;

    // 0x180e2a621: imul r11, rax
    r11 = t19;

    // 0x180e2a625: mov rcx, r11
    rcx = v4932;

    // 0x180e2a628: shr rcx, 0x3c
    rcx = t20;

    // 0x180e2a62c: mov rdi, r11
    rdi = v4932;

    // 0x180e2a62f: shr rdi, 0x20
    rdi = t21;

    // 0x180e2a633: shr rdi, cl
    rdi = t22;

    // 0x180e2a640: mov r15, r12
    r15 = v4919;

    // 0x180e2a643: xor r15, r14
    r15 = t23;

    // 0x180e2a646: imul r15, r14
    r15 = t24;

    // 0x180e2a64a: mov rcx, r15
    rcx = v4972;

    // 0x180e2a64d: shr rcx, 0x3c
    rcx = t25;

    // 0x180e2a651: mov rdx, r15
    rdx = v4972;

    // 0x180e2a654: shr rdx, 0x20
    rdx = t26;

    // 0x180e2a658: shr rdx, cl
    rdx = t27;

    // 0x180e2a65b: xor rdi, r11
    rdi = t28;

    // 0x180e2a65e: imul rdi, rax
    rdi = t29;

    // 0x180e2a662: xor rdx, r15
    rdx = t30;

    // 0x180e2a665: imul rdx, r14
    rdx = t31;

    // 0x180e2a669: xor rdi, rdx
    rdi = t32;

    // 0x180e2a676: add rax, rdi
    rax = t33;

    // 0x180e2a683: mov r11, r12
    r11 = v4919;

    // 0x180e2a686: xor r11, rdi
    r11 = t34;

    // 0x180e2a689: imul r11, rdi
    r11 = t35;

    // 0x180e2a68d: mov rcx, r11
    rcx = v5051;

    // 0x180e2a690: shr rcx, 0x3c
    rcx = t36;

    // 0x180e2a694: mov r14, r11
    r14 = v5051;

    // 0x180e2a697: shr r14, 0x20
    r14 = t37;

    // 0x180e2a69b: shr r14, cl
    r14 = t38;

    // 0x180e2a69e: xor r14, r11
    r14 = t39;

    // 0x180e2a6a1: imul r14, rdi
    r14 = t40;

    // 0x180e2a6a5: xor r14, rdx
    r14 = t41;

    // 0x180e2a6b2: xor r11, r14
    r11 = t42;

    // 0x180e2a6bf: mov r14, r12
    r14 = v4919;

    // 0x180e2a6c2: xor r14, rdi
    r14 = t43;

    // 0x180e2a6c5: imul r14, rdi
    r14 = t44;

    // 0x180e2a6c9: mov rcx, r14
    rcx = v5118;

    // 0x180e2a6cc: shr rcx, 0x3c
    rcx = t45;

    // 0x180e2a6d0: mov r15, r14
    r15 = v5118;

    // 0x180e2a6d3: shr r15, 0x20
    r15 = t46;

    // 0x180e2a6d7: shr r15, cl
    r15 = t47;

    // 0x180e2a6da: xor r15, r14
    r15 = t48;

    // 0x180e2a6dd: imul r15, rdi
    r15 = t49;

    // 0x180e2a6e1: xor r15, rdx
    r15 = t50;

    // 0x180e2a6ee: xor rcx, r15
    rcx = t51;

    // 0x180e2a6f3: or rcx, r11
    rcx = t52;

    // 0x180e2a6f6: sete dil
    rdi = t53;

    // 0x180e2a704: mov r14, r12
    r14 = v4919;

    // 0x180e2a707: xor r14, r11
    r14 = t54;

    // 0x180e2a70a: imul r14, r11
    r14 = t55;

    // 0x180e2a70e: mov rcx, r14
    rcx = v5201;

    // 0x180e2a711: shr rcx, 0x3c
    rcx = t56;

    // 0x180e2a715: mov r15, r14
    r15 = v5201;

    // 0x180e2a718: shr r15, 0x20
    r15 = t57;

    // 0x180e2a71c: shr r15, cl
    r15 = t58;

    // 0x180e2a71f: xor r15, r14
    r15 = t59;

    // 0x180e2a722: imul r15, r11
    r15 = t60;

    // 0x180e2a726: xor r15, rdx
    r15 = t61;

    // 0x180e2a73b: sete cl
    rcx = t62;

    // 0x180e2a73e: and ecx, edi
    rcx = t63;

    // 0x180e2a740: mov r8, rcx
    r8 = v5263;

    // 0x180e2a74d: mov r15, rsi
    r15 = v4843;

    // 0x180e2a760: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3561;

    // 0x180e2a767: mov r11, rsi
    r11 = v5305;

    // 0x180e2a76a: xor r11, rdi
    r11 = v5303;

    // 0x180e2a771: mov rcx, r11
    rcx = v5316;

    // 0x180e2a778: mov r9, r11
    r9 = v5316;

    // 0x180e2a782: mov r14, qword ptr [rbp - 0x28]
    r14 = v3253;

    // 0x180e2a79e: imul rax, r8
    rax = t64;

    // 0x180e2a7b5: sub rdx, rax
    rdx = t65;

    // 0x180e2a7b8: imul rdx, rcx
    rdx = v5409;

    // 0x180e2a7bc: add rdx, rax
    rdx = t66;

    // 0x180e2a7bf: mov rcx, r9
    rcx = v5365;

    // 0x180e2a7c2: sub rcx, rdx
    rcx = t67;

    // 0x180e2a7cf: add rax, rcx
    rax = t68;

    // 0x180e2a7e4: mov r9, rsi
    r9 = v5305;

    // 0x180e2a7e7: mov r11, rsi
    r11 = v5305;

    // 0x180e2a7ea: xor r9, rdi
    r9 = v5464;

    // 0x180e2a7f1: mov rcx, r9
    rcx = v5477;

    // 0x180e2a7f8: mov r15, r9
    r15 = v5477;

    // 0x180e2a802: add rax, rdx
    rax = v5421;

    // 0x180e2a817: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2956;

    // 0x180e2a834: sub rdx, rax
    rdx = t69;

    // 0x180e2a837: imul rdx, rcx
    rdx = v5567;

    // 0x180e2a83b: mov rcx, r15
    rcx = v5525;

    // 0x180e2a83e: sub rcx, rax
    rcx = t70;

    // 0x180e2a841: sub rcx, rdx
    rcx = t71;

    // 0x180e2a84e: add rdi, rcx
    rdi = t72;

    // 0x180e2a855: mov rcx, r13
    rcx = v4907;

    // 0x180e2a861: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3858;

    // 0x180e2a87b: mov r9, r11
    r9 = v5468;

    // 0x180e2a87e: xor r9, r8
    r9 = v5652;

    // 0x180e2a885: mov rcx, r9
    rcx = v5663;

    // 0x180e2a88c: mov r10, r9
    r10 = v5663;

    // 0x180e2a8a9: lea rcx, [rdx + rdi]
    rcx = v5575;

    // 0x180e2a8ad: add rcx, rax
    rcx = t73;

    // 0x180e2a8b0: sub r10, rax
    r10 = t74;

    // 0x180e2a8b3: sub r10, rdx
    r10 = t75;

    // 0x180e2a8b6: sub r10, rdi
    r10 = v5732;

    // 0x180e2a8c3: sub rax, rcx
    rax = t76;

    // 0x180e2a8d0: imul rax, rdx
    rax = v5750;

    // 0x180e2a8d4: sub r10, rax
    r10 = t77;

    // 0x180e2a8e1: add rdx, r10
    rdx = t78;

    // 0x180e2a8e4: add rcx, qword ptr [rbp - 0xb0]
    rcx = t79;

    // 0x180e2a8eb: add rcx, rax
    rcx = t80;

    // 0x180e2a8f2: add rcx, rdx
    rcx = v5801;

    // 0x180e2a8ff: add rax, rcx
    rax = t81;

    // 0x180e2a902: add rax, 0x172d6
    rax = t82;

    // 0x180e2a908: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3630;

    // 0x180e2a91c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4450;

    // 0x180e2a939: add rax, qword ptr [rbp - 0x70]
    rax = v4325;

    // 0x180e2a944: mov r9, r14
    r9 = v5347;

    // 0x180e2a947: or r9, qword ptr [rbp - 0x20]
    r9 = v5389;

    // 0x180e2a94b: mov rax, r9
    rax = v5898;

    // 0x180e2a94e: imul rax, qword ptr [rbp - 8]
    rax = v4147;

    // 0x180e2a964: imul rax, rdx
    rax = t83;

    // 0x180e2a976: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4405;

    // 0x180e2a97a: imul rax, rcx
    rax = t84;

    // 0x180e2a985: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5263;

    // 0x180e2a989: mov rax, rbx
    rax = v5958;

    // 0x180e2a98c: imul rax, rcx
    rax = t85;

    // 0x180e2a990: mov rdi, rax
    rdi = v5962;

    // 0x180e2a9a8: imul r8, rcx
    r8 = t86;

    // 0x180e2a9ac: imul rcx, rax
    rcx = t87;

    // 0x180e2a9b0: add rcx, qword ptr [rbp - 0x30]
    rcx = t88;

    // 0x180e2a9be: imul rax, rdi
    rax = t89;

    // 0x180e2a9c2: add r8, rax
    r8 = t90;

    // 0x180e2a9cc: add rcx, rax
    rcx = t91;

    // 0x180e2a9dd: imul rax, qword ptr [rbp - 0x100]
    rax = t92;

    // 0x180e2a9fa: add rdx, rax
    rdx = v6045;

    // 0x180e2aa07: add rax, rdx
    rax = t93;

    // 0x180e2aa1e: add r15, rax
    r15 = v6093;

    // 0x180e2aa21: imul r8, r9
    r8 = v6005;

    // 0x180e2aa2c: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4081;

    // 0x180e2aa33: mov rdi, r12
    rdi = v4919;

    // 0x180e2aa36: sub r11, r12
    r11 = t94;

    // 0x180e2aa39: imul r11, rbx
    r11 = t95;

    // 0x180e2aa3d: add r11, r12
    r11 = t96;

    // 0x180e2aa4a: mov r10, qword ptr [rbp - 0x90]
    r10 = v4066;

    // 0x180e2aa55: sub r10, r11
    r10 = t97;

    // 0x180e2aa66: imul r10, r9
    r10 = v6150;

    // 0x180e2aa71: imul r15, r9
    r15 = v6095;

    // 0x180e2aa86: imul rax, r9
    rax = v6210;

    // 0x180e2aa91: mov r12, r9
    r12 = v5898;

    // 0x180e2aa94: mov rsi, r9
    rsi = v5898;

    // 0x180e2aaa1: imul r9, rax
    r9 = v6231;

    // 0x180e2aab9: mov r9, rbx
    r9 = v5958;

    // 0x180e2aabc: or r12, rbx
    r12 = t98;

    // 0x180e2aabf: mov rax, r12
    rax = v6257;

    // 0x180e2aac2: imul rax, qword ptr [rbp - 0xc0]
    rax = t99;

    // 0x180e2aace: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4111;

    // 0x180e2aad2: sub rbx, rax
    rbx = t100;

    // 0x180e2aad9: mov rax, qword ptr [rbp - 0x18]
    rax = v4793;

    // 0x180e2aadd: add rax, rbx
    rax = t101;

    // 0x180e2aae0: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5552;

    // 0x180e2aae7: imul rax, r14
    rax = v6304;

    // 0x180e2aafc: imul rax, qword ptr [rbp - 8]
    rax = t102;

    // 0x180e2ab01: add rax, qword ptr [rbp - 0x10]
    rax = t103;

    // 0x180e2ab0c: add rax, rdi
    rax = t104;

    // 0x180e2ab0f: imul rax, r14
    rax = v6361;

    // 0x180e2ab21: imul rax, qword ptr [rbp - 0xa0]
    rax = t105;

    // 0x180e2ab30: mov eax, eax
    rax = t106;

    // 0x180e2ab43: imul r13, rax
    r13 = t107;

    // 0x180e2ab51: mov rax, qword ptr [rbp - 0x88]
    rax = v4377;

    // 0x180e2ab58: imul rdi, rax
    rdi = t108;

    // 0x180e2ab5c: add rax, r13
    rax = t109;

    // 0x180e2ab63: imul r12, rax
    r12 = t110;

    // 0x180e2ab6b: sub r13, r12
    r13 = t111;

    // 0x180e2ab6e: add rdi, r13
    rdi = t112;

    // 0x180e2ab71: imul rdi, r14
    rdi = v6471;

    // 0x180e2ab79: mov rax, qword ptr [rbp - 0x48]
    rax = v6024;

    // 0x180e2ab7d: sub rax, r8
    rax = t113;

    // 0x180e2ab80: imul rax, r14
    rax = v6496;

    // 0x180e2ab88: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3561;

    // 0x180e2ab8f: mov rdi, rsi
    rdi = v6229;

    // 0x180e2abb2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6072;

    // 0x180e2abb6: add rsi, rdi
    rsi = v6555;

    // 0x180e2abb9: imul rsi, r14
    rsi = v6557;

    // 0x180e2abc1: sub rcx, r11
    rcx = t97;

    // 0x180e2abc4: sub rcx, r10
    rcx = t114;

    // 0x180e2abc7: imul rcx, r14
    rcx = v6588;

    // 0x180e2abdf: imul rcx, r14
    rcx = v6613;

    // 0x180e2abea: imul rdx, r14
    rdx = v6247;

    // 0x180e2abff: mov rbx, r9
    rbx = v6255;

    // 0x180e2ac02: imul r15, r9
    r15 = t115;

    // 0x180e2ac10: add rsi, r15
    rsi = t116;

    // 0x180e2ac13: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5389;

    // 0x180e2ac17: imul rsi, rdx
    rsi = v6661;

    // 0x180e2ac22: sub r15, rsi
    r15 = t117;

    // 0x180e2ac2f: add rdi, r15
    rdi = t118;

    // 0x180e2ac32: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5347;

    // 0x180e2ac41: sub r15, rdi
    r15 = v6686;

    // 0x180e2ac4e: add rdi, r15
    rdi = t119;

    // 0x180e2ac51: imul rdi, r14
    rdi = v6731;

    // 0x180e2ac59: or r14, rdx
    r14 = v6312;

    // 0x180e2ac5c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3951;

    // 0x180e2ac63: mov rdx, rcx
    rdx = v6761;

    // 0x180e2ac66: or rdx, rsi
    rdx = v6704;

    // 0x180e2ac69: or rdx, r14
    rdx = v6754;

    // 0x180e2ac6c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x180e2ac7c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4390;

    // 0x180e2ac83: and esi, r9d
    rsi = t120;

    // 0x180e2ac90: imul rdi, r9
    rdi = t121;

    // 0x180e2acb9: mov eax, edi
    rax = t122;

    // 0x180e2acc2: add rdi, r10
    rdi = v6808;

    // 0x180e2acc5: imul rdi, rbx
    rdi = t123;

    // 0x180e2acc9: sub r10, rdi
    r10 = t124;

    // 0x180e2accc: mov rax, r9
    rax = v6796;

    // 0x180e2accf: add r9, r10
    r9 = t125;

    // 0x180e2acd2: imul r9, rdx
    r9 = v6889;

    // 0x180e2acdd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4027;

    // 0x180e2ace4: imul rdx, r12
    rdx = v6912;

    // 0x180e2acf2: imul r12, r9
    r12 = t126;

    // 0x180e2acf6: add rsi, r12
    rsi = t127;

    // 0x180e2acfd: imul r8, rdx
    r8 = t128;

    // 0x180e2ad12: imul rdx, r9
    rdx = t129;

    // 0x180e2ad16: add rdx, rsi
    rdx = t130;

    // 0x180e2ad19: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6266;

    // 0x180e2ad1d: mov r9, qword ptr [rbp - 0x18]
    r9 = v6314;

    // 0x180e2ad21: add rsi, r9
    rsi = t131;

    // 0x180e2ad24: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4128;

    // 0x180e2ad2b: sub r12, rsi
    r12 = t132;

    // 0x180e2ad2e: mov rsi, qword ptr [rbp - 8]
    rsi = v4147;

    // 0x180e2ad3c: imul rsi, r9
    rsi = t133;

    // 0x180e2ad40: mov r9, qword ptr [rbp - 0x10]
    r9 = v5924;

    // 0x180e2ad44: mov r11, qword ptr [rbp - 0x58]
    r11 = v6369;

    // 0x180e2ad48: sub r9, r11
    r9 = t134;

    // 0x180e2ad4b: add r9, rsi
    r9 = t135;

    // 0x180e2ad58: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x180e2ad5f: add rsi, qword ptr [rbp - 0xc8]
    rsi = t136;

    // 0x180e2ad6e: sub rsi, r11
    rsi = t137;

    // 0x180e2ad71: sub rsi, r9
    rsi = v7047;

    // 0x180e2ad7e: add rcx, rsi
    rcx = t138;

    // 0x180e2ad85: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4351;

    // 0x180e2adb3: add rsi, rcx
    rsi = v7103;

    // 0x180e2adb6: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6479;

    // 0x180e2adba: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6448;

    // 0x180e2adbe: add rcx, rbx
    rcx = t139;

    // 0x180e2adc5: mov rcx, r8
    rcx = v7015;

    // 0x180e2add5: shr rax, cl
    rax = t140;

    // 0x180e2add8: add r13, rax
    r13 = t141;

    // 0x180e2addb: add r10, rax
    r10 = t142;

    // 0x180e2ade8: imul rax, qword ptr [rbp - 0xa0]
    rax = t143;

    // 0x180e2adf7: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5525;

    // 0x180e2ae20: mov rax, r14
    rax = v6754;

    // 0x180e2ae23: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5758;

    // 0x180e2ae2d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5634;

    // 0x180e2ae34: mov r11, r9
    r11 = v7258;

    // 0x180e2ae37: or r11, rcx
    r11 = v7249;

    // 0x180e2ae3a: imul rdx, r11
    rdx = v6955;

    // 0x180e2ae3e: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3951;

    // 0x180e2ae45: mov rcx, r12
    rcx = v6977;

    // 0x180e2ae53: mov r12, qword ptr [rbp - 0x50]
    r12 = v6283;

    // 0x180e2ae57: add r12, qword ptr [rbp - 0x118]
    r12 = t144;

    // 0x180e2ae5e: sub r12, qword ptr [rbp - 0x18]
    r12 = t145;

    // 0x180e2ae62: sub r12, rcx
    r12 = v7302;

    // 0x180e2ae65: imul r12, r11
    r12 = v7310;

    // 0x180e2ae6d: mov rcx, qword ptr [rbp - 8]
    rcx = v7065;

    // 0x180e2ae71: imul rcx, r11
    rcx = v7333;

    // 0x180e2ae79: mov r12, qword ptr [rbp - 0x70]
    r12 = t146;

    // 0x180e2ae81: sub r13, rbx
    r13 = t147;

    // 0x180e2ae84: sub r13, r12
    r13 = v7356;

    // 0x180e2ae87: imul r13, r11
    r13 = v7364;

    // 0x180e2ae8b: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6897;

    // 0x180e2ae92: sub r10, rbx
    r10 = t148;

    // 0x180e2ae95: imul r10, r11
    r10 = v7378;

    // 0x180e2ae99: or r11, r14
    r11 = v7262;

    // 0x180e2aea7: sub r15, qword ptr [rbp - 0x80]
    r15 = t149;

    // 0x180e2aeb5: add rcx, r15
    rcx = t150;

    // 0x180e2aec0: or r14, r9
    r14 = v7258;

    // 0x180e2aec3: or rax, qword ptr [rbp - 0x28]
    rax = v7251;

    // 0x180e2aec7: or rax, r14
    rax = v7452;

    // 0x180e2aece: mov r8, qword ptr [rbp - 0x128]
    r8 = v7196;

    // 0x180e2aed5: imul r8, rax
    r8 = v7470;

    // 0x180e2aed9: or rax, qword ptr [rbp - 0x38]
    rax = t151;

    // 0x180e2aedd: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v5877;

    // 0x180e2aee4: imul r9, rax
    r9 = t152;

    // 0x180e2aee8: add r9, qword ptr [rbp - 0xd8]
    r9 = v7485;

    // 0x180e2aeef: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3630;

    // 0x180e2aefa: mov r9, qword ptr [rbp - 0x130]
    r9 = v6934;

    // 0x180e2af01: add r9, qword ptr [rbp - 0x1e0]
    r9 = t153;

    // 0x180e2af08: add rdx, r9
    rdx = t154;

    // 0x180e2af21: mov r9, qword ptr [rbp - 0x78]
    r9 = v6266;

    // 0x180e2af25: add r9, rdx
    r9 = v7545;

    // 0x180e2af28: add r9, qword ptr [rbp - 0x18]
    r9 = t155;

    // 0x180e2af2c: add r9, qword ptr [rbp - 0xc0]
    r9 = v7555;

    // 0x180e2af33: add r9, qword ptr [rbp - 0x50]
    r9 = t156;

    // 0x180e2af3b: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v5907;

    // 0x180e2af4c: imul rdx, r9
    rdx = t157;

    // 0x180e2af50: add rdx, qword ptr [rbp - 0x1f0]
    rdx = t158;

    // 0x180e2af57: add rdx, qword ptr [rbp - 0x58]
    rdx = t159;

    // 0x180e2af5b: add rdx, qword ptr [rbp - 0x10]
    rdx = v7606;

    // 0x180e2af5f: add rdx, qword ptr [rbp - 8]
    rdx = t160;

    // 0x180e2af8e: add r9, rdx
    r9 = v7643;

    // 0x180e2af91: add rsi, r9
    rsi = v7653;

    // 0x180e2af94: mov r9, rcx
    r9 = v7497;

    // 0x180e2afa8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6854;

    // 0x180e2afaf: imul rdx, rcx
    rdx = t161;

    // 0x180e2afbd: imul rsi, rcx
    rsi = t162;

    // 0x180e2afc1: add rsi, qword ptr [rbp - 0x118]
    rsi = t163;

    // 0x180e2afc8: imul rsi, rax
    rsi = t164;

    // 0x180e2afcc: add rsi, rdx
    rsi = t165;

    // 0x180e2afe0: imul rdx, qword ptr [rbp - 0x208]
    rdx = t166;

    // 0x180e2afe8: mov rsi, qword ptr [rbp - 0x200]
    rsi = v4199;

    // 0x180e2afef: imul rsi, rax
    rsi = t167;

    // 0x180e2aff3: add rsi, rdx
    rsi = t168;

    // 0x180e2b007: imul rdx, qword ptr [rbp - 0x148]
    rdx = t169;

    // 0x180e2b00f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6448;

    // 0x180e2b013: add rcx, rdx
    rcx = t170;

    // 0x180e2b016: add rcx, qword ptr [rbp - 0x60]
    rcx = t171;

    // 0x180e2b01a: add rcx, r12
    rcx = v7774;

    // 0x180e2b01d: add rcx, r13
    rcx = t172;

    // 0x180e2b039: add rdi, rdx
    rdi = v6875;

    // 0x180e2b03c: add rdi, rbx
    rdi = t173;

    // 0x180e2b03f: add rdi, r10
    rdi = t174;

    // 0x180e2b053: imul rdx, qword ptr [rbp - 0x218]
    rdx = t175;

    // 0x180e2b05b: imul rax, qword ptr [rbp - 0x210]
    rax = t176;

    // 0x180e2b063: add rax, rdx
    rax = t177;

    // 0x180e2b06d: mov al, byte ptr [rbp - 0xe0]
    rax = t178;

    // 0x180e2b073: not al
    rax = t179;

    // 0x180e2b07b: or rax, qword ptr [rbp - 0x1e8]
    rax = v4499;

    // 0x180e2b082: mov r10, qword ptr [rbp - 0x98]
    r10 = v5758;

    // 0x180e2b089: or rax, r10
    rax = v7899;

    // 0x180e2b08c: or rax, r14
    rax = v7901;

    // 0x180e2b099: imul rdx, rax
    rdx = v7915;

    // 0x180e2b0aa: imul rax, qword ptr [rbp - 0x100]
    rax = v4403;

    // 0x180e2b0c3: imul rax, qword ptr [rbp - 0x1b0]
    rax = t180;

    // 0x180e2b0cb: add rax, qword ptr [rbp - 0x1b8]
    rax = t181;

    // 0x180e2b0d2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6103;

    // 0x180e2b0d9: add rax, rdx
    rax = t182;

    // 0x180e2b0dc: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6005;

    // 0x180e2b0e3: sub rcx, rdx
    rcx = t183;

    // 0x180e2b0e6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6504;

    // 0x180e2b0ea: add rax, rdx
    rax = t184;

    // 0x180e2b0ed: sub rcx, rdx
    rcx = t185;

    // 0x180e2b0f0: imul rcx, r11
    rcx = v7990;

    // 0x180e2b0f4: add rcx, rax
    rcx = t186;

    // 0x180e2b108: mov rdx, qword ptr [rbp - 0x158]
    rdx = v6523;

    // 0x180e2b113: add rdx, qword ptr [rbp - 0xd0]
    rdx = v6819;

    // 0x180e2b11a: mov rax, qword ptr [rbp - 0xa8]
    rax = v3561;

    // 0x180e2b125: add rax, qword ptr [rbp - 0x160]
    rax = v6540;

    // 0x180e2b12c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6565;

    // 0x180e2b130: add rdx, rcx
    rdx = v8051;

    // 0x180e2b133: sub rax, rcx
    rax = t187;

    // 0x180e2b136: imul rax, r11
    rax = v8061;

    // 0x180e2b13a: add rax, rdx
    rax = t188;

    // 0x180e2b144: add r8, qword ptr [rbp - 0x188]
    r8 = t189;

    // 0x180e2b152: mov rax, qword ptr [rbp - 0x220]
    rax = v4261;

    // 0x180e2b159: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4433;

    // 0x180e2b163: mov rsi, qword ptr [rbp - 0x230]
    rsi = v4282;

    // 0x180e2b16e: add rdx, rsi
    rdx = v8122;

    // 0x180e2b171: add rdx, qword ptr [rbp - 0x228]
    rdx = v4463;

    // 0x180e2b186: mov rax, qword ptr [rbp - 0x1a8]
    rax = v6150;

    // 0x180e2b18d: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6180;

    // 0x180e2b194: sub rax, rcx
    rax = t190;

    // 0x180e2b197: mov rdx, qword ptr [rbp - 0x170]
    rdx = v6596;

    // 0x180e2b19e: sub rax, rdx
    rax = t191;

    // 0x180e2b1a1: imul rax, r11
    rax = v8178;

    // 0x180e2b1a5: add rcx, qword ptr [rbp - 0xf0]
    rcx = t192;

    // 0x180e2b1ac: add rcx, rdx
    rcx = t193;

    // 0x180e2b1af: add rcx, rax
    rcx = t194;

    // 0x180e2b1b9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6621;

    // 0x180e2b1d4: add rax, qword ptr [rbp - 0xa0]
    rax = v8237;

    // 0x180e2b1e2: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6212;

    // 0x180e2b1f6: add rax, qword ptr [rbp - 0x190]
    rax = v6636;

    // 0x180e2b204: mov r12, r9
    r12 = v7669;

    // 0x180e2b211: mov rsi, qword ptr [rbp - 0x238]
    rsi = v4338;

    // 0x180e2b21b: imul rax, qword ptr [rbp - 0x20]
    rax = v8301;

    // 0x180e2b220: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v5365;

    // 0x180e2b250: add rdx, rcx
    rdx = v8347;

    // 0x180e2b264: imul rax, qword ptr [rbp - 0x38]
    rax = t195;

    // 0x180e2b269: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7430;

    // 0x180e2b26d: sub r15, rdi
    r15 = v7412;

    // 0x180e2b27a: add rcx, r15
    rcx = t196;

    // 0x180e2b27d: imul rcx, r10
    rcx = v8392;

    // 0x180e2b281: sub r15, rcx
    r15 = t197;

    // 0x180e2b28e: add rdx, r15
    rdx = t198;

    // 0x180e2b291: add rax, rsi
    rax = t199;

    // 0x180e2b294: add rax, qword ptr [rbp - 0x180]
    rax = t200;

    // 0x180e2b29b: add rax, qword ptr [rbp - 0x168]
    rax = v8430;

    // 0x180e2b2a2: add rax, qword ptr [r9]
    rax = t201;

    // 0x180e2b2ad: add rax, qword ptr [rbp - 0x80]
    rax = t202;

    // 0x180e2b2b1: add rax, rdi
    rax = v8458;

    // 0x180e2b2b4: add rax, rcx
    rax = t203;

    // 0x180e2b2c1: add rcx, rax
    rcx = t204;

    // 0x180e2b2c4: add rcx, rdx
    rcx = v8484;

    // 0x180e2b2ce: pop rbp
    rbp = v2057;

    // 0x1803dd795: mov rsp, r12
    rsp = v8295;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7489;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7520;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7571;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7622;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7661;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7708;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7739;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7790;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7831;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7860;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7931;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8002;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8073;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8092;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8206;

    // 0x180185f47: mov rsi, r9
    rsi = v8554;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8540;

    // 0x180185f57: mov r15, rcx
    r15 = v8540;

    // 0x180185f5a: imul r15, r14
    r15 = t205;

    // 0x180185f5e: mov r13, r15
    r13 = v8704;

    // 0x180185f61: shr r13, 0x20
    r13 = t206;

    // 0x180185f65: mov rbx, r15
    rbx = v8704;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t207;

    // 0x180185f6c: mov r12, r13
    r12 = v8710;

    // 0x180185f6f: mov ecx, ebx
    rcx = t208;

    // 0x180185f71: shr r12, cl
    r12 = t209;

    // 0x180185f74: xor r12, r15
    r12 = t210;

    // 0x180185f77: imul r12, r14
    r12 = t211;

    // 0x180185f7b: xor r12, rdi
    r12 = t212;

    // 0x180185f7e: shl rsi, 9
    rsi = t213;

    // 0x180185f82: or rsi, r8
    rsi = t214;

    // 0x180185f97: mov ecx, ebx
    rcx = t215;

    // 0x180185f99: shr r13, cl
    r13 = t216;

    // 0x180185f9c: xor r15, r13
    r15 = t217;

    // 0x180185f9f: imul r15, r14
    r15 = t218;

    // 0x180185fa3: xor r15, rdi
    r15 = t219;

    // 0x180185fb0: imul rax, r12
    rax = t220;

    // 0x180185fbb: neg rax
    rax = t221;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t222;

    // 0x180185fd7: neg rax
    rax = t223;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t224;

    // 0x180185ff3: neg rax
    rax = t225;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t226;

    // 0x18018600f: neg rax
    rax = t227;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t228;

    // 0x18018602e: xor r8, rdi
    r8 = t229;

    // 0x180186031: xor r8, rax
    r8 = t230;

    // 0x18018603e: imul rax, r12
    rax = t231;

    // 0x180186049: sub r9, rax
    r9 = t232;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee7f = t240;
    *(uint8_t*)0x7fff001fee7e = t241;
    *(uint8_t*)0x7fff001fee7d = t242;
    *(uint8_t*)0x7fff001fee7c = t243;
    *(uint8_t*)0x7fff001fee7b = t244;
    *(uint8_t*)0x7fff001fee7a = t245;
    *(uint8_t*)0x7fff001fee79 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001feebf = t254;
    *(uint8_t*)0x7fff001feebe = t255;
    *(uint8_t*)0x7fff001feebd = t256;
    *(uint8_t*)0x7fff001feebc = t257;
    *(uint8_t*)0x7fff001feebb = t258;
    *(uint8_t*)0x7fff001feeba = t259;
    *(uint8_t*)0x7fff001feeb9 = t260;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t261;
    *(uint8_t*)0x7fff001feec6 = t262;
    *(uint8_t*)0x7fff001feec5 = t263;
    *(uint8_t*)0x7fff001feec4 = t264;
    *(uint8_t*)0x7fff001feec3 = t265;
    *(uint8_t*)0x7fff001feec2 = t266;
    *(uint8_t*)0x7fff001feec1 = t267;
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
    *(uint8_t*)0x7fff001feee7 = t268;
    *(uint8_t*)0x7fff001feee6 = t269;
    *(uint8_t*)0x7fff001feee5 = t270;
    *(uint8_t*)0x7fff001feee4 = t271;
    *(uint8_t*)0x7fff001feee3 = t272;
    *(uint8_t*)0x7fff001feee2 = t273;
    *(uint8_t*)0x7fff001feee1 = t274;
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
    *(uint8_t*)0x7fff001feeff = t275;
    *(uint8_t*)0x7fff001feefe = t276;
    *(uint8_t*)0x7fff001feefd = t277;
    *(uint8_t*)0x7fff001feefc = t278;
    *(uint8_t*)0x7fff001feefb = t279;
    *(uint8_t*)0x7fff001feefa = t280;
    *(uint8_t*)0x7fff001feef9 = t281;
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
    *(uint8_t*)0x7fff001fef0f = t282;
    *(uint8_t*)0x7fff001fef0e = t283;
    *(uint8_t*)0x7fff001fef0d = t284;
    *(uint8_t*)0x7fff001fef0c = t285;
    *(uint8_t*)0x7fff001fef0b = t286;
    *(uint8_t*)0x7fff001fef0a = t287;
    *(uint8_t*)0x7fff001fef09 = t288;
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
    *(uint8_t*)0x7fff001fef37 = t289;
    *(uint8_t*)0x7fff001fef36 = t290;
    *(uint8_t*)0x7fff001fef35 = t291;
    *(uint8_t*)0x7fff001fef34 = t292;
    *(uint8_t*)0x7fff001fef33 = t293;
    *(uint8_t*)0x7fff001fef32 = t294;
    *(uint8_t*)0x7fff001fef31 = t295;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef7f = t303;
    *(uint8_t*)0x7fff001fef7e = t304;
    *(uint8_t*)0x7fff001fef7d = t305;
    *(uint8_t*)0x7fff001fef7c = t306;
    *(uint8_t*)0x7fff001fef7b = t307;
    *(uint8_t*)0x7fff001fef7a = t308;
    *(uint8_t*)0x7fff001fef79 = t309;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t310;
    *(uint8_t*)0x7fff001fefbe = t311;
    *(uint8_t*)0x7fff001fefbd = t312;
    *(uint8_t*)0x7fff001fefbc = t313;
    *(uint8_t*)0x7fff001fefbb = t314;
    *(uint8_t*)0x7fff001fefba = t315;
    *(uint8_t*)0x7fff001fefb9 = t316;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a6840: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18122cc6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18122cc80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e29eb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e29ec6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180e29ef4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6acd6bdd3a827bde;

    // 0x180e29f22: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2879;

    // 0x180e29f32: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x180e29f36: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x22256c830f23cdc6;

    // 0x180e29f3c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2926;

    // 0x180e29f4d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3f68a24ae7d570b2;

    // 0x180e29fbe: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa04f5bb3adc5f382;

    // 0x180e29fc4: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180e29ff3: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3047;

    // 0x180e2a007: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x265802a8a522e69d;

    // 0x180e2a049: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd03f35fb1b29da11;

    // 0x180e2a04f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3253;

    // 0x180e2a0f0: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3317;

    // 0x180e2a146: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfe94f7aadb7f0847;

    // 0x180e2a1b8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x969994f9bf0d8110;

    // 0x180e2a1cc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3561;

    // 0x180e2a1f5: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3648;

    // 0x180e2a203: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdd252ea99696888b;

    // 0x180e2a244: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2b9805eba1f94d87;

    // 0x180e2a24d: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3858;

    // 0x180e2a261: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v2956;

    // 0x180e2a28f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3951;

    // 0x180e2a2c8: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t317;
    *(uint8_t*)0x7fff001fed56 = t318;
    *(uint8_t*)0x7fff001fed55 = t319;
    *(uint8_t*)0x7fff001fed54 = t320;
    *(uint8_t*)0x7fff001fed53 = t321;
    *(uint8_t*)0x7fff001fed52 = t322;
    *(uint8_t*)0x7fff001fed51 = t323;
    *(uint64_t*)0x7fff001fed50 = v4027;

    // 0x180e2a2e3: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t324;
    *(uint8_t*)0x7fff001fec56 = t325;
    *(uint8_t*)0x7fff001fec55 = t326;
    *(uint8_t*)0x7fff001fec54 = t327;
    *(uint8_t*)0x7fff001fec53 = t328;
    *(uint8_t*)0x7fff001fec52 = t329;
    *(uint8_t*)0x7fff001fec51 = t330;
    *(uint64_t*)0x7fff001fec50 = v4049;

    // 0x180e2a2f1: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4066;

    // 0x180e2a306: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v4081;

    // 0x180e2a30f: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4096;

    // 0x180e2a324: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4111;

    // 0x180e2a32f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t331;
    *(uint8_t*)0x7fff001fed76 = t332;
    *(uint8_t*)0x7fff001fed75 = t333;
    *(uint8_t*)0x7fff001fed74 = t334;
    *(uint8_t*)0x7fff001fed73 = t335;
    *(uint8_t*)0x7fff001fed72 = t336;
    *(uint8_t*)0x7fff001fed71 = t337;
    *(uint64_t*)0x7fff001fed70 = v4128;

    // 0x180e2a33d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t338;
    *(uint8_t*)0x7fff001fee2e = t339;
    *(uint8_t*)0x7fff001fee2d = t340;
    *(uint8_t*)0x7fff001fee2c = t341;
    *(uint8_t*)0x7fff001fee2b = t342;
    *(uint8_t*)0x7fff001fee2a = t343;
    *(uint8_t*)0x7fff001fee29 = t344;
    *(uint64_t*)0x7fff001fee28 = v4147;

    // 0x180e2a353: mov qword ptr [rbp - 0x1f0], rbx
    *(uint8_t*)0x7fff001fec47 = t345;
    *(uint8_t*)0x7fff001fec46 = t346;
    *(uint8_t*)0x7fff001fec45 = t347;
    *(uint8_t*)0x7fff001fec44 = t348;
    *(uint8_t*)0x7fff001fec43 = t349;
    *(uint8_t*)0x7fff001fec42 = t350;
    *(uint8_t*)0x7fff001fec41 = t351;
    *(uint64_t*)0x7fff001fec40 = v4164;

    // 0x180e2a35a: mov edi, edi
    *(bytes<0>*)<sym> = t352;

    // 0x180e2a35c: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t353;
    *(uint8_t*)0x7fff001fec2e = t354;
    *(uint8_t*)0x7fff001fec2d = t355;
    *(uint8_t*)0x7fff001fec2c = t356;
    *(uint8_t*)0x7fff001fec2b = t357;
    *(uint8_t*)0x7fff001fec2a = t358;
    *(uint8_t*)0x7fff001fec29 = t359;
    *(uint64_t*)0x7fff001fec28 = v4180;

    // 0x180e2a378: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t360;
    *(uint8_t*)0x7fff001fec36 = t361;
    *(uint8_t*)0x7fff001fec35 = t362;
    *(uint8_t*)0x7fff001fec34 = t363;
    *(uint8_t*)0x7fff001fec33 = t364;
    *(uint8_t*)0x7fff001fec32 = t365;
    *(uint8_t*)0x7fff001fec31 = t366;
    *(uint64_t*)0x7fff001fec30 = v4199;

    // 0x180e2a37f: mov ecx, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x180e2a381: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t368;
    *(uint8_t*)0x7fff001fec1e = t369;
    *(uint8_t*)0x7fff001fec1d = t370;
    *(uint8_t*)0x7fff001fec1c = t371;
    *(uint8_t*)0x7fff001fec1b = t349;
    *(uint8_t*)0x7fff001fec1a = t350;
    *(uint8_t*)0x7fff001fec19 = t351;
    *(uint64_t*)0x7fff001fec18 = v4219;

    // 0x180e2a39d: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = t372;
    *(uint8_t*)0x7fff001fec26 = t373;
    *(uint8_t*)0x7fff001fec25 = t374;
    *(uint8_t*)0x7fff001fec24 = t375;
    *(uint8_t*)0x7fff001fec23 = t376;
    *(uint8_t*)0x7fff001fec22 = t377;
    *(uint8_t*)0x7fff001fec21 = t378;
    *(uint64_t*)0x7fff001fec20 = v4238;

    // 0x180e2a3b4: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4261;

    // 0x180e2a3c8: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4282;

    // 0x180e2a3cf: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v3630;

    // 0x180e2a3d9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x46;
    *(uint8_t*)0x7fff001fed86 = 0x9f;
    *(uint8_t*)0x7fff001fed85 = 0xc7;
    *(uint8_t*)0x7fff001fed84 = 0xee;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0xf1;
    *(uint8_t*)0x7fff001fed81 = 0x3b;
    *(uint64_t*)0x7fff001fed80 = v4312;

    // 0x180e2a3e4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t379;
    *(uint8_t*)0x7fff001fedc6 = t380;
    *(uint8_t*)0x7fff001fedc5 = t381;
    *(uint8_t*)0x7fff001fedc4 = t382;
    *(uint8_t*)0x7fff001fedc3 = t383;
    *(uint8_t*)0x7fff001fedc2 = t384;
    *(uint8_t*)0x7fff001fedc1 = t385;
    *(uint64_t*)0x7fff001fedc0 = v4325;

    // 0x180e2a3ec: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x7f;
    *(uint8_t*)0x7fff001febfa = 0xff;
    *(uint8_t*)0x7fff001febf9 = 0xb6;
    *(uint64_t*)0x7fff001febf8 = v4338;

    // 0x180e2a3fa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4351;

    // 0x180e2a408: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t386;
    *(uint8_t*)0x7fff001fed1e = t387;
    *(uint8_t*)0x7fff001fed1d = t388;
    *(uint8_t*)0x7fff001fed1c = t389;
    *(uint8_t*)0x7fff001fed1b = t390;
    *(uint8_t*)0x7fff001fed1a = t391;
    *(uint8_t*)0x7fff001fed19 = t392;
    *(uint64_t*)0x7fff001fed18 = v4364;

    // 0x180e2a416: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t393;
    *(uint8_t*)0x7fff001fedae = t394;
    *(uint8_t*)0x7fff001fedad = t395;
    *(uint8_t*)0x7fff001fedac = t396;
    *(uint8_t*)0x7fff001fedab = t397;
    *(uint8_t*)0x7fff001fedaa = t398;
    *(uint8_t*)0x7fff001feda9 = t399;
    *(uint64_t*)0x7fff001feda8 = v4377;

    // 0x180e2a424: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t400;
    *(uint8_t*)0x7fff001fed3e = t401;
    *(uint8_t*)0x7fff001fed3d = t402;
    *(uint8_t*)0x7fff001fed3c = t403;
    *(uint8_t*)0x7fff001fed3b = t404;
    *(uint8_t*)0x7fff001fed3a = t405;
    *(uint8_t*)0x7fff001fed39 = t406;
    *(uint64_t*)0x7fff001fed38 = v4390;

    // 0x180e2a439: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v4405;

    // 0x180e2a444: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t414;
    *(uint8_t*)0x7fff001fed96 = t415;
    *(uint8_t*)0x7fff001fed95 = t416;
    *(uint8_t*)0x7fff001fed94 = t417;
    *(uint8_t*)0x7fff001fed93 = t418;
    *(uint8_t*)0x7fff001fed92 = t419;
    *(uint8_t*)0x7fff001fed91 = t420;
    *(uint64_t*)0x7fff001fed90 = v4418;

    // 0x180e2a459: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4433;

    // 0x180e2a471: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4450;

    // 0x180e2a479: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4463;

    // 0x180e2a497: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3f68a24ae7d570b1;

    // 0x180e2a4a3: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4499;

    // 0x180e2a4e8: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t421;
    *(uint8_t*)0x7fff001fed36 = t422;
    *(uint8_t*)0x7fff001fed35 = t423;
    *(uint8_t*)0x7fff001fed34 = t424;
    *(uint8_t*)0x7fff001fed33 = t425;
    *(uint8_t*)0x7fff001fed32 = t426;
    *(uint8_t*)0x7fff001fed31 = t427;
    *(uint64_t*)0x7fff001fed30 = v4403;

    // 0x180e2a4ff: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001febf7 = t428;
    *(uint8_t*)0x7fff001febf6 = t429;
    *(uint8_t*)0x7fff001febf5 = t430;
    *(uint8_t*)0x7fff001febf4 = t431;
    *(uint8_t*)0x7fff001febf3 = t432;
    *(uint8_t*)0x7fff001febf2 = t433;
    *(uint8_t*)0x7fff001febf1 = t434;
    *(uint64_t*)0x7fff001febf0 = v4593;

    // 0x180e2a537: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001febf7 = t421;
    *(uint8_t*)0x7fff001febf6 = t422;
    *(uint8_t*)0x7fff001febf5 = t423;
    *(uint8_t*)0x7fff001febf4 = t424;
    *(uint8_t*)0x7fff001febf3 = t425;
    *(uint8_t*)0x7fff001febf2 = t426;
    *(uint8_t*)0x7fff001febf1 = t427;
    *(uint64_t*)0x7fff001febf0 = v4403;

    // 0x180e2a573: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t435;
    *(uint8_t*)0x7fff001fee06 = t436;
    *(uint8_t*)0x7fff001fee05 = t437;
    *(uint8_t*)0x7fff001fee04 = t438;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v4727;

    // 0x180e2a5b2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v4793;

    // 0x180e2a733: cmp r15, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x180e2a73e: and ecx, edi
    *(bytes<0>*)<sym> = t450;

    // 0x180e2a743: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t451;
    *(uint8_t*)0x7fff001fedfe = t452;
    *(uint8_t*)0x7fff001fedfd = t453;
    *(uint8_t*)0x7fff001fedfc = t454;
    *(uint8_t*)0x7fff001fedfb = t455;
    *(uint8_t*)0x7fff001fedfa = t456;
    *(uint8_t*)0x7fff001fedf9 = t457;
    *(uint64_t*)0x7fff001fedf8 = v5263;

    // 0x180e2a797: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0xdd;
    *(uint8_t*)0x7fff001fec5e = 0x41;
    *(uint8_t*)0x7fff001fec5d = 0xab;
    *(uint8_t*)0x7fff001fec5c = 0x2e;
    *(uint8_t*)0x7fff001fec5b = 0x6c;
    *(uint8_t*)0x7fff001fec5a = 0x5f;
    *(uint8_t*)0x7fff001fec59 = 0x48;
    *(uint64_t*)0x7fff001fec58 = v5365;

    // 0x180e2a7a7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5389;

    // 0x180e2a7d6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5347;

    // 0x180e2a810: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0xf;
    *(uint8_t*)0x7fff001fec66 = 0x17;
    *(uint8_t*)0x7fff001fec65 = 0x34;
    *(uint8_t*)0x7fff001fec64 = 0x29;
    *(uint8_t*)0x7fff001fec63 = 0x60;
    *(uint8_t*)0x7fff001fec62 = 0xaa;
    *(uint8_t*)0x7fff001fec61 = 0xdc;
    *(uint64_t*)0x7fff001fec60 = v5525;

    // 0x180e2a823: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5552;

    // 0x180e2a86a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5634;

    // 0x180e2a8c9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5758;

    // 0x180e2a90f: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t458;
    *(uint8_t*)0x7fff001fee46 = t459;
    *(uint8_t*)0x7fff001fee45 = t460;
    *(uint8_t*)0x7fff001fee44 = t461;
    *(uint8_t*)0x7fff001fee43 = t462;
    *(uint8_t*)0x7fff001fee42 = t463;
    *(uint8_t*)0x7fff001fee41 = t464;
    *(uint64_t*)0x7fff001fee40 = v5831;

    // 0x180e2a924: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5856;

    // 0x180e2a93d: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t465;
    *(uint8_t*)0x7fff001fec6e = t466;
    *(uint8_t*)0x7fff001fec6d = t467;
    *(uint8_t*)0x7fff001fec6c = t468;
    *(uint8_t*)0x7fff001fec6b = t469;
    *(uint8_t*)0x7fff001fec6a = t470;
    *(uint8_t*)0x7fff001fec69 = t471;
    *(uint64_t*)0x7fff001fec68 = v5877;

    // 0x180e2a953: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t472;
    *(uint8_t*)0x7fff001fec76 = t473;
    *(uint8_t*)0x7fff001fec75 = t474;
    *(uint8_t*)0x7fff001fec74 = t475;
    *(uint8_t*)0x7fff001fec73 = t476;
    *(uint8_t*)0x7fff001fec72 = t477;
    *(uint8_t*)0x7fff001fec71 = t478;
    *(uint64_t*)0x7fff001fec70 = v5907;

    // 0x180e2a968: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
    *(uint64_t*)0x7fff001fee20 = v5924;

    // 0x180e2a97e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t486;
    *(uint8_t*)0x7fff001fec7e = t487;
    *(uint8_t*)0x7fff001fec7d = t488;
    *(uint8_t*)0x7fff001fec7c = t489;
    *(uint8_t*)0x7fff001fec7b = t490;
    *(uint8_t*)0x7fff001fec7a = t491;
    *(uint8_t*)0x7fff001fec79 = t492;
    *(uint64_t*)0x7fff001fec78 = v5943;

    // 0x180e2a993: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t493;
    *(uint8_t*)0x7fff001fec86 = t494;
    *(uint8_t*)0x7fff001fec85 = t495;
    *(uint8_t*)0x7fff001fec84 = t496;
    *(uint8_t*)0x7fff001fec83 = t497;
    *(uint8_t*)0x7fff001fec82 = t498;
    *(uint8_t*)0x7fff001fec81 = t499;
    *(uint64_t*)0x7fff001fec80 = v5962;

    // 0x180e2a9c5: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t500;
    *(uint8_t*)0x7fff001fec9e = t501;
    *(uint8_t*)0x7fff001fec9d = t502;
    *(uint8_t*)0x7fff001fec9c = t503;
    *(uint8_t*)0x7fff001fec9b = t504;
    *(uint8_t*)0x7fff001fec9a = t505;
    *(uint8_t*)0x7fff001fec99 = t506;
    *(uint64_t*)0x7fff001fec98 = v6005;

    // 0x180e2a9cf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t507;
    *(uint8_t*)0x7fff001fedee = t508;
    *(uint8_t*)0x7fff001feded = t509;
    *(uint8_t*)0x7fff001fedec = t510;
    *(uint8_t*)0x7fff001fedeb = t511;
    *(uint8_t*)0x7fff001fedea = t512;
    *(uint8_t*)0x7fff001fede9 = t513;
    *(uint64_t*)0x7fff001fede8 = v6024;

    // 0x180e2aa0a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t514;
    *(uint8_t*)0x7fff001fee06 = t515;
    *(uint8_t*)0x7fff001fee05 = t516;
    *(uint8_t*)0x7fff001fee04 = t517;
    *(uint8_t*)0x7fff001fee03 = t518;
    *(uint8_t*)0x7fff001fee02 = t519;
    *(uint8_t*)0x7fff001fee01 = t520;
    *(uint64_t*)0x7fff001fee00 = v6072;

    // 0x180e2aa25: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t521;
    *(uint8_t*)0x7fff001fece6 = t522;
    *(uint8_t*)0x7fff001fece5 = t523;
    *(uint8_t*)0x7fff001fece4 = t524;
    *(uint8_t*)0x7fff001fece3 = t525;
    *(uint8_t*)0x7fff001fece2 = t526;
    *(uint8_t*)0x7fff001fece1 = t527;
    *(uint64_t*)0x7fff001fece0 = v6103;

    // 0x180e2aa58: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t528;
    *(uint8_t*)0x7fff001fec8e = t529;
    *(uint8_t*)0x7fff001fec8d = t530;
    *(uint8_t*)0x7fff001fec8c = t531;
    *(uint8_t*)0x7fff001fec8b = t532;
    *(uint8_t*)0x7fff001fec8a = t533;
    *(uint8_t*)0x7fff001fec89 = t534;
    *(uint64_t*)0x7fff001fec88 = v6150;

    // 0x180e2aa5f: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t535;
    *(uint8_t*)0x7fff001fed46 = t536;
    *(uint8_t*)0x7fff001fed45 = t537;
    *(uint8_t*)0x7fff001fed44 = t538;
    *(uint8_t*)0x7fff001fed43 = t539;
    *(uint8_t*)0x7fff001fed42 = t540;
    *(uint8_t*)0x7fff001fed41 = t541;
    *(uint64_t*)0x7fff001fed40 = v6134;

    // 0x180e2aa6a: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t542;
    *(uint8_t*)0x7fff001fecbe = t543;
    *(uint8_t*)0x7fff001fecbd = t544;
    *(uint8_t*)0x7fff001fecbc = t545;
    *(uint8_t*)0x7fff001fecbb = t546;
    *(uint8_t*)0x7fff001fecba = t547;
    *(uint8_t*)0x7fff001fecb9 = t548;
    *(uint64_t*)0x7fff001fecb8 = v6180;

    // 0x180e2aa75: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0xc1;
    *(uint8_t*)0x7fff001feda5 = 0x6f;
    *(uint8_t*)0x7fff001feda4 = 0xec;
    *(uint8_t*)0x7fff001feda3 = 0x41;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0x29;
    *(uint64_t*)0x7fff001feda0 = v6195;

    // 0x180e2aa8a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xc9;
    *(uint8_t*)0x7fff001fec96 = 0xf0;
    *(uint8_t*)0x7fff001fec95 = 0x1e;
    *(uint8_t*)0x7fff001fec94 = 0xe8;
    *(uint8_t*)0x7fff001fec93 = 0x63;
    *(uint8_t*)0x7fff001fec92 = 0xf;
    *(uint8_t*)0x7fff001fec91 = 0x8c;
    *(uint64_t*)0x7fff001fec90 = v6212;

    // 0x180e2aaca: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t549;
    *(uint8_t*)0x7fff001fedbe = t550;
    *(uint8_t*)0x7fff001fedbd = t551;
    *(uint8_t*)0x7fff001fedbc = t552;
    *(uint8_t*)0x7fff001fedbb = t553;
    *(uint8_t*)0x7fff001fedba = t554;
    *(uint8_t*)0x7fff001fedb9 = t555;
    *(uint64_t*)0x7fff001fedb8 = v6266;

    // 0x180e2aad5: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t556;
    *(uint8_t*)0x7fff001fede6 = t557;
    *(uint8_t*)0x7fff001fede5 = t558;
    *(uint8_t*)0x7fff001fede4 = t559;
    *(uint8_t*)0x7fff001fede3 = t560;
    *(uint8_t*)0x7fff001fede2 = t561;
    *(uint8_t*)0x7fff001fede1 = t562;
    *(uint64_t*)0x7fff001fede0 = v6283;

    // 0x180e2aaeb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t563;
    *(uint8_t*)0x7fff001fee1e = t564;
    *(uint8_t*)0x7fff001fee1d = t565;
    *(uint8_t*)0x7fff001fee1c = t566;
    *(uint8_t*)0x7fff001fee1b = t567;
    *(uint8_t*)0x7fff001fee1a = t568;
    *(uint8_t*)0x7fff001fee19 = t569;
    *(uint64_t*)0x7fff001fee18 = v6314;

    // 0x180e2ab05: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t570;
    *(uint8_t*)0x7fff001fed6e = t571;
    *(uint8_t*)0x7fff001fed6d = t572;
    *(uint8_t*)0x7fff001fed6c = t573;
    *(uint8_t*)0x7fff001fed6b = t574;
    *(uint8_t*)0x7fff001fed6a = t575;
    *(uint8_t*)0x7fff001fed69 = t576;
    *(uint64_t*)0x7fff001fed68 = v6342;

    // 0x180e2ab13: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v6369;

    // 0x180e2ab29: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t584;
    *(uint8_t*)0x7fff001fecae = t585;
    *(uint8_t*)0x7fff001fecad = t586;
    *(uint8_t*)0x7fff001fecac = t587;
    *(uint8_t*)0x7fff001fecab = t588;
    *(uint8_t*)0x7fff001fecaa = t589;
    *(uint8_t*)0x7fff001feca9 = t590;
    *(uint64_t*)0x7fff001feca8 = v6386;

    // 0x180e2ab30: mov eax, eax
    *(bytes<0>*)<sym> = t591;

    // 0x180e2ab32: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t592;
    *(uint8_t*)0x7fff001fecee = t593;
    *(uint8_t*)0x7fff001feced = t594;
    *(uint8_t*)0x7fff001fecec = t595;
    *(uint8_t*)0x7fff001feceb = t588;
    *(uint8_t*)0x7fff001fecea = t589;
    *(uint8_t*)0x7fff001fece9 = t590;
    *(uint64_t*)0x7fff001fece8 = v6402;

    // 0x180e2ab5f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t596;
    *(uint8_t*)0x7fff001fedc6 = t597;
    *(uint8_t*)0x7fff001fedc5 = t598;
    *(uint8_t*)0x7fff001fedc4 = t599;
    *(uint8_t*)0x7fff001fedc3 = t600;
    *(uint8_t*)0x7fff001fedc2 = t601;
    *(uint8_t*)0x7fff001fedc1 = t602;
    *(uint64_t*)0x7fff001fedc0 = v6429;

    // 0x180e2ab67: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t603;
    *(uint8_t*)0x7fff001fedce = t604;
    *(uint8_t*)0x7fff001fedcd = t605;
    *(uint8_t*)0x7fff001fedcc = t606;
    *(uint8_t*)0x7fff001fedcb = t607;
    *(uint8_t*)0x7fff001fedca = t608;
    *(uint8_t*)0x7fff001fedc9 = t609;
    *(uint64_t*)0x7fff001fedc8 = v6448;

    // 0x180e2ab75: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t610;
    *(uint8_t*)0x7fff001fedd6 = t611;
    *(uint8_t*)0x7fff001fedd5 = t612;
    *(uint8_t*)0x7fff001fedd4 = t613;
    *(uint8_t*)0x7fff001fedd3 = t614;
    *(uint8_t*)0x7fff001fedd2 = t615;
    *(uint8_t*)0x7fff001fedd1 = t616;
    *(uint64_t*)0x7fff001fedd0 = v6479;

    // 0x180e2ab84: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t617;
    *(uint8_t*)0x7fff001fedee = t618;
    *(uint8_t*)0x7fff001feded = t619;
    *(uint8_t*)0x7fff001fedec = t620;
    *(uint8_t*)0x7fff001fedeb = t621;
    *(uint8_t*)0x7fff001fedea = t622;
    *(uint8_t*)0x7fff001fede9 = t623;
    *(uint64_t*)0x7fff001fede8 = v6504;

    // 0x180e2aba0: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6523;

    // 0x180e2abab: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6540;

    // 0x180e2abbd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t624;
    *(uint8_t*)0x7fff001fee06 = t625;
    *(uint8_t*)0x7fff001fee05 = t626;
    *(uint8_t*)0x7fff001fee04 = t627;
    *(uint8_t*)0x7fff001fee03 = t628;
    *(uint8_t*)0x7fff001fee02 = t629;
    *(uint8_t*)0x7fff001fee01 = t630;
    *(uint64_t*)0x7fff001fee00 = v6565;

    // 0x180e2abcb: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t631;
    *(uint8_t*)0x7fff001fecc6 = t632;
    *(uint8_t*)0x7fff001fecc5 = t633;
    *(uint8_t*)0x7fff001fecc4 = t634;
    *(uint8_t*)0x7fff001fecc3 = t635;
    *(uint8_t*)0x7fff001fecc2 = t636;
    *(uint8_t*)0x7fff001fecc1 = t637;
    *(uint64_t*)0x7fff001fecc0 = v6596;

    // 0x180e2abe3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x7f;
    *(uint8_t*)0x7fff001fedae = 0x4a;
    *(uint8_t*)0x7fff001fedad = 0xc1;
    *(uint8_t*)0x7fff001fedac = 0xa3;
    *(uint8_t*)0x7fff001fedab = 0xf1;
    *(uint8_t*)0x7fff001fedaa = 0x4f;
    *(uint8_t*)0x7fff001feda9 = 0xe0;
    *(uint64_t*)0x7fff001feda8 = v6621;

    // 0x180e2abee: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x59;
    *(uint8_t*)0x7fff001feca6 = 0xae;
    *(uint8_t*)0x7fff001feca5 = 0xa9;
    *(uint8_t*)0x7fff001feca4 = 0xf5;
    *(uint8_t*)0x7fff001feca3 = 0xb7;
    *(uint8_t*)0x7fff001feca2 = 0x78;
    *(uint8_t*)0x7fff001feca1 = 0x85;
    *(uint64_t*)0x7fff001feca0 = v6636;

    // 0x180e2ac1b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t638;
    *(uint8_t*)0x7fff001fecb6 = t639;
    *(uint8_t*)0x7fff001fecb5 = t640;
    *(uint8_t*)0x7fff001fecb4 = t641;
    *(uint8_t*)0x7fff001fecb3 = t642;
    *(uint8_t*)0x7fff001fecb2 = t643;
    *(uint8_t*)0x7fff001fecb1 = t644;
    *(uint64_t*)0x7fff001fecb0 = v6671;

    // 0x180e2ac3a: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6706;

    // 0x180e2ac55: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t645;
    *(uint8_t*)0x7fff001fedb6 = t646;
    *(uint8_t*)0x7fff001fedb5 = t647;
    *(uint8_t*)0x7fff001fedb4 = t648;
    *(uint8_t*)0x7fff001fedb3 = t649;
    *(uint8_t*)0x7fff001fedb2 = t650;
    *(uint8_t*)0x7fff001fedb1 = t651;
    *(uint64_t*)0x7fff001fedb0 = v6739;

    // 0x180e2ac83: and esi, r9d
    *(bytes<0>*)<sym> = t652;

    // 0x180e2ac9b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6819;

    // 0x180e2aca4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6834;

    // 0x180e2acb9: mov eax, edi
    *(bytes<0>*)<sym> = t653;

    // 0x180e2acbb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t654;
    *(uint8_t*)0x7fff001fecfe = t655;
    *(uint8_t*)0x7fff001fecfd = t656;
    *(uint8_t*)0x7fff001fecfc = t657;
    *(uint8_t*)0x7fff001fecfb = t658;
    *(uint8_t*)0x7fff001fecfa = t659;
    *(uint8_t*)0x7fff001fecf9 = t660;
    *(uint64_t*)0x7fff001fecf8 = v6854;

    // 0x180e2acd6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t661;
    *(uint8_t*)0x7fff001fed3e = t662;
    *(uint8_t*)0x7fff001fed3d = t663;
    *(uint8_t*)0x7fff001fed3c = t664;
    *(uint8_t*)0x7fff001fed3b = t665;
    *(uint8_t*)0x7fff001fed3a = t666;
    *(uint8_t*)0x7fff001fed39 = t667;
    *(uint64_t*)0x7fff001fed38 = v6897;

    // 0x180e2ad01: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t668;
    *(uint8_t*)0x7fff001fed06 = t669;
    *(uint8_t*)0x7fff001fed05 = t670;
    *(uint8_t*)0x7fff001fed04 = t671;
    *(uint8_t*)0x7fff001fed03 = t672;
    *(uint8_t*)0x7fff001fed02 = t673;
    *(uint8_t*)0x7fff001fed01 = t674;
    *(uint64_t*)0x7fff001fed00 = v6934;

    // 0x180e2ad6a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7032;

    // 0x180e2ad81: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t675;
    *(uint8_t*)0x7fff001fee2e = t676;
    *(uint8_t*)0x7fff001fee2d = t677;
    *(uint8_t*)0x7fff001fee2c = t678;
    *(uint8_t*)0x7fff001fee2b = t679;
    *(uint8_t*)0x7fff001fee2a = t680;
    *(uint8_t*)0x7fff001fee29 = t681;
    *(uint64_t*)0x7fff001fee28 = v7065;

    // 0x180e2ad90: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7086;

    // 0x180e2adc1: sub qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t682;
    *(uint8_t*)0x7fff001fedc6 = t683;
    *(uint8_t*)0x7fff001fedc5 = t684;
    *(uint8_t*)0x7fff001fedc4 = t685;
    *(uint8_t*)0x7fff001fedc3 = t686;
    *(uint8_t*)0x7fff001fedc2 = t687;
    *(uint8_t*)0x7fff001fedc1 = t688;
    *(uint64_t*)0x7fff001fedc0 = t146;

    // 0x180e2adf0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t689;
    *(uint8_t*)0x7fff001fed0e = t690;
    *(uint8_t*)0x7fff001fed0d = t691;
    *(uint8_t*)0x7fff001fed0c = t692;
    *(uint8_t*)0x7fff001fed0b = t693;
    *(uint8_t*)0x7fff001fed0a = t694;
    *(uint8_t*)0x7fff001fed09 = t695;
    *(uint64_t*)0x7fff001fed08 = v7196;

    // 0x180e2ae4c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7277;

    // 0x180e2ae69: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t696;
    *(uint8_t*)0x7fff001fede6 = t697;
    *(uint8_t*)0x7fff001fede5 = t698;
    *(uint8_t*)0x7fff001fede4 = t699;
    *(uint8_t*)0x7fff001fede3 = t700;
    *(uint8_t*)0x7fff001fede2 = t701;
    *(uint8_t*)0x7fff001fede1 = t702;
    *(uint64_t*)0x7fff001fede0 = v7318;

    // 0x180e2ae75: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t703;
    *(uint8_t*)0x7fff001fee2e = t704;
    *(uint8_t*)0x7fff001fee2d = t705;
    *(uint8_t*)0x7fff001fee2c = t706;
    *(uint8_t*)0x7fff001fee2b = t707;
    *(uint8_t*)0x7fff001fee2a = t708;
    *(uint8_t*)0x7fff001fee29 = t709;
    *(uint64_t*)0x7fff001fee28 = v7335;

    // 0x180e2aea0: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7397;

    // 0x180e2aebc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7430;

    // 0x180e2aef6: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t710;
    *(uint8_t*)0x7fff001fee4e = t711;
    *(uint8_t*)0x7fff001fee4d = t712;
    *(uint8_t*)0x7fff001fee4c = t713;
    *(uint8_t*)0x7fff001fee4b = t714;
    *(uint8_t*)0x7fff001fee4a = t715;
    *(uint8_t*)0x7fff001fee49 = t716;
    *(uint64_t*)0x7fff001fee48 = v7489;

    // 0x180e2af0b: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t717;
    *(uint8_t*)0x7fff001fee7e = t718;
    *(uint8_t*)0x7fff001fee7d = t719;
    *(uint8_t*)0x7fff001fee7c = t720;
    *(uint8_t*)0x7fff001fee7b = t721;
    *(uint8_t*)0x7fff001fee7a = t722;
    *(uint8_t*)0x7fff001fee79 = t723;
    *(uint64_t*)0x7fff001fee78 = v7520;

    // 0x180e2af37: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t724;
    *(uint8_t*)0x7fff001feebe = t725;
    *(uint8_t*)0x7fff001feebd = t726;
    *(uint8_t*)0x7fff001feebc = t727;
    *(uint8_t*)0x7fff001feebb = t728;
    *(uint8_t*)0x7fff001feeba = t729;
    *(uint8_t*)0x7fff001feeb9 = t730;
    *(uint64_t*)0x7fff001feeb8 = v7571;

    // 0x180e2af63: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t731;
    *(uint8_t*)0x7fff001feec6 = t732;
    *(uint8_t*)0x7fff001feec5 = t733;
    *(uint8_t*)0x7fff001feec4 = t734;
    *(uint8_t*)0x7fff001feec3 = t735;
    *(uint8_t*)0x7fff001feec2 = t736;
    *(uint8_t*)0x7fff001feec1 = t737;
    *(uint64_t*)0x7fff001feec0 = v7622;

    // 0x180e2af97: mov qword ptr [rcx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7661;

    // 0x180e2afcf: mov qword ptr [r9 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t738;
    *(uint8_t*)0x7fff001feee6 = t739;
    *(uint8_t*)0x7fff001feee5 = t740;
    *(uint8_t*)0x7fff001feee4 = t741;
    *(uint8_t*)0x7fff001feee3 = t742;
    *(uint8_t*)0x7fff001feee2 = t743;
    *(uint8_t*)0x7fff001feee1 = t744;
    *(uint64_t*)0x7fff001feee0 = v7708;

    // 0x180e2aff6: mov qword ptr [r9 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t745;
    *(uint8_t*)0x7fff001feefe = t746;
    *(uint8_t*)0x7fff001feefd = t747;
    *(uint8_t*)0x7fff001feefc = t748;
    *(uint8_t*)0x7fff001feefb = t749;
    *(uint8_t*)0x7fff001feefa = t750;
    *(uint8_t*)0x7fff001feef9 = t751;
    *(uint64_t*)0x7fff001feef8 = v7739;

    // 0x180e2b020: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t752;
    *(uint8_t*)0x7fff001fef0e = t753;
    *(uint8_t*)0x7fff001fef0d = t754;
    *(uint8_t*)0x7fff001fef0c = t755;
    *(uint8_t*)0x7fff001fef0b = t756;
    *(uint8_t*)0x7fff001fef0a = t757;
    *(uint8_t*)0x7fff001fef09 = t758;
    *(uint64_t*)0x7fff001fef08 = v7790;

    // 0x180e2b042: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t759;
    *(uint8_t*)0x7fff001fef36 = t760;
    *(uint8_t*)0x7fff001fef35 = t761;
    *(uint8_t*)0x7fff001fef34 = t762;
    *(uint8_t*)0x7fff001fef33 = t763;
    *(uint8_t*)0x7fff001fef32 = t764;
    *(uint8_t*)0x7fff001fef31 = t765;
    *(uint64_t*)0x7fff001fef30 = v7831;

    // 0x180e2b066: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t766;
    *(uint8_t*)0x7fff001fef3e = t767;
    *(uint8_t*)0x7fff001fef3d = t768;
    *(uint8_t*)0x7fff001fef3c = t769;
    *(uint8_t*)0x7fff001fef3b = t770;
    *(uint8_t*)0x7fff001fef3a = t771;
    *(uint8_t*)0x7fff001fef39 = t772;
    *(uint64_t*)0x7fff001fef38 = v7860;

    // 0x180e2b0b2: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t773;
    *(uint8_t*)0x7fff001fef66 = t774;
    *(uint8_t*)0x7fff001fef65 = t775;
    *(uint8_t*)0x7fff001fef64 = t776;
    *(uint8_t*)0x7fff001fef63 = t777;
    *(uint8_t*)0x7fff001fef62 = t778;
    *(uint8_t*)0x7fff001fef61 = t779;
    *(uint64_t*)0x7fff001fef60 = v7931;

    // 0x180e2b0f7: mov qword ptr [r9 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t780;
    *(uint8_t*)0x7fff001fef7e = t781;
    *(uint8_t*)0x7fff001fef7d = t782;
    *(uint8_t*)0x7fff001fef7c = t783;
    *(uint8_t*)0x7fff001fef7b = t784;
    *(uint8_t*)0x7fff001fef7a = t785;
    *(uint8_t*)0x7fff001fef79 = t786;
    *(uint64_t*)0x7fff001fef78 = v8002;

    // 0x180e2b13d: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t787;
    *(uint8_t*)0x7fff001fefb6 = t788;
    *(uint8_t*)0x7fff001fefb5 = t789;
    *(uint8_t*)0x7fff001fefb4 = t790;
    *(uint8_t*)0x7fff001fefb3 = t791;
    *(uint8_t*)0x7fff001fefb2 = t792;
    *(uint8_t*)0x7fff001fefb1 = t793;
    *(uint64_t*)0x7fff001fefb0 = v8073;

    // 0x180e2b14b: mov qword ptr [r9 + 0x178], r8
    *(uint8_t*)0x7fff001fefbf = t794;
    *(uint8_t*)0x7fff001fefbe = t795;
    *(uint8_t*)0x7fff001fefbd = t796;
    *(uint8_t*)0x7fff001fefbc = t797;
    *(uint8_t*)0x7fff001fefbb = t798;
    *(uint8_t*)0x7fff001fefba = t799;
    *(uint8_t*)0x7fff001fefb9 = t800;
    *(uint64_t*)0x7fff001fefb8 = v8092;

    // 0x180e2b178: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8134;

    // 0x180e2b17f: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8115;

    // 0x180e2b1b2: mov qword ptr [r9 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t801;
    *(uint8_t*)0x7fff001fefd6 = t802;
    *(uint8_t*)0x7fff001fefd5 = t803;
    *(uint8_t*)0x7fff001fefd4 = t804;
    *(uint8_t*)0x7fff001fefd3 = t805;
    *(uint8_t*)0x7fff001fefd2 = t806;
    *(uint8_t*)0x7fff001fefd1 = t807;
    *(uint64_t*)0x7fff001fefd0 = v8206;

    // 0x180e2b1db: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8245;

    // 0x180e2b1fd: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8276;

    // 0x180e2b253: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8355;

    // 0x1803dd798: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd79d;

    // 0x1803dd7a5: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd7aa;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t808;
    *(uint8_t*)0x7fff001feff6 = t809;
    *(uint8_t*)0x7fff001feff5 = t810;
    *(uint8_t*)0x7fff001feff4 = t811;
    *(uint8_t*)0x7fff001feff3 = t812;
    *(uint8_t*)0x7fff001feff2 = t813;
    *(uint8_t*)0x7fff001feff1 = t814;
    *(uint64_t*)0x7fff001feff0 = v8548;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t815;
    *(uint8_t*)0x7fff001fefee = t816;
    *(uint8_t*)0x7fff001fefed = t817;
    *(uint8_t*)0x7fff001fefec = t818;
    *(uint8_t*)0x7fff001fefeb = t819;
    *(uint8_t*)0x7fff001fefea = t820;
    *(uint8_t*)0x7fff001fefe9 = t821;
    *(uint64_t*)0x7fff001fefe8 = v8552;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t822;
    *(uint8_t*)0x7fff001fefe6 = t823;
    *(uint8_t*)0x7fff001fefe5 = t824;
    *(uint8_t*)0x7fff001fefe4 = t825;
    *(uint8_t*)0x7fff001fefe3 = t826;
    *(uint8_t*)0x7fff001fefe2 = t827;
    *(uint8_t*)0x7fff001fefe1 = t828;
    *(uint64_t*)0x7fff001fefe0 = v8572;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t829;
    *(uint8_t*)0x7fff001fefde = t830;
    *(uint8_t*)0x7fff001fefdd = t831;
    *(uint8_t*)0x7fff001fefdc = t832;
    *(uint8_t*)0x7fff001fefdb = t833;
    *(uint8_t*)0x7fff001fefda = t834;
    *(uint8_t*)0x7fff001fefd9 = t835;
    *(uint64_t*)0x7fff001fefd8 = v8562;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t836;
    *(uint8_t*)0x7fff001fefd6 = t837;
    *(uint8_t*)0x7fff001fefd5 = t838;
    *(uint8_t*)0x7fff001fefd4 = t839;
    *(uint8_t*)0x7fff001fefd3 = t840;
    *(uint8_t*)0x7fff001fefd2 = t841;
    *(uint8_t*)0x7fff001fefd1 = t842;
    *(uint64_t*)0x7fff001fefd0 = v8568;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t843;
    *(uint8_t*)0x7fff001fefce = t844;
    *(uint8_t*)0x7fff001fefcd = t845;
    *(uint8_t*)0x7fff001fefcc = t846;
    *(uint8_t*)0x7fff001fefcb = t847;
    *(uint8_t*)0x7fff001fefca = t848;
    *(uint8_t*)0x7fff001fefc9 = t849;
    *(uint64_t*)0x7fff001fefc8 = v8526;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t850;
    *(uint8_t*)0x7fff001fefc6 = t851;
    *(uint8_t*)0x7fff001fefc5 = t852;
    *(uint8_t*)0x7fff001fefc4 = t853;
    *(uint8_t*)0x7fff001fefc3 = t854;
    *(uint8_t*)0x7fff001fefc2 = t855;
    *(uint8_t*)0x7fff001fefc1 = t856;
    *(uint64_t*)0x7fff001fefc0 = v8560;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t857;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t857;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;
```
