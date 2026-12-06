# Devirtualized pseudocode — chain driver_1403bf25d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bf25d` |
| seed | `0x17b458e89a8d0853` |
| insns_emulated | `3435` |
| expected_insns | `1002` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001686` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 936 |
| raw mem_writes | 5991 |
| stmts after lifting | 2267 |
| constant-only writes before fold | 1242 |
| constant-only writes after fold  | 1242 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 636 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001688
```

## CSE common sub-expressions

```
    t1 = (v4132 & v4106)
    t2 = (v4130 >> 0x17)
    t3 = (v4141 & v4106)
    t4 = (v4296 >> 0x2e)
    t5 = (v4697 ^ v4693)
    t6 = (v4699 * v4693)
    t7 = (v4710 >> 0x3c)
    t8 = (v4719 >> 0x20)
    t9 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
   t10 = (v4728 ^ v4706)
   t11 = (v4750 * v4693)
   t12 = (v4763 ^ v4761)
   t13 = (v4765 * v4761)
   t14 = (v4776 >> 0x3c)
   t15 = (v4785 >> 0x20)
   t16 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t17 = (v4794 ^ v4772)
   t18 = (v4801 * v4761)
   t19 = (v4757 ^ v4808)
   t20 = (v4886 + v4877)
   t21 = (v4904 ^ v4902)
   t22 = (v4906 * v4902)
   t23 = (v4917 >> 0x3c)
   t24 = (v4926 >> 0x20)
   t25 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t26 = (v4935 ^ v4913)
   t27 = (v4942 * v4902)
   t28 = (v4949 ^ v4808)
   t29 = (v4962 ^ v4960)
   t30 = (v4966 * v4960)
   t31 = (v4977 >> 0x3c)
   t32 = (v4986 >> 0x20)
   t33 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t34 = (v5002 ^ v4953)
   t35 = (v4995 ^ v4973)
   t36 = (v5011 * v4960)
   t37 = (v5018 ^ v4808)
   t38 = (v5029 ^ v5022)
   t39 = (v5031 | v5004)
   t40 = (v5047 ^ v5045)
   t41 = (v5049 * v5045)
   t42 = (v5060 >> 0x3c)
   t43 = (v5069 >> 0x20)
   t44 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t45 = (v5078 ^ v5056)
   t46 = (v5085 * v5045)
   t47 = (v5092 ^ v4808)
   t48 = (v5103 ^ v5096)
   t49 = (v5105 | v5038)
   t50 = concat(0x0, ((v5154 == 1) ? 0x1 : 0x0))
   t51 = (v5164 ^ v5160)
   t52 = (v5166 * v5160)
   t53 = (v5177 >> 0x3c)
   t54 = (v5186 >> 0x20)
   t55 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t56 = zext<?>(v5202)
   t57 = (v5195 ^ v5173)
   t58 = (v5223 * v5160)
   t59 = (v5236 ^ v5234)
   t60 = (v5238 * v5234)
   t61 = (v5249 >> 0x3c)
   t62 = (v5258 >> 0x20)
   t63 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
   t64 = (v5267 ^ v5245)
   t65 = (v5274 * v5234)
   t66 = (v5281 ^ v5230)
   t67 = (v5292 ^ v5285)
   t68 = (v5303 ^ v5301)
   t69 = (v5305 * v5301)
   t70 = (v5316 >> 0x3c)
   t71 = (v5325 >> 0x20)
   t72 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t73 = (v5334 ^ v5312)
   t74 = (v5341 * v5301)
   t75 = (v5348 ^ v5230)
   t76 = (v5361 ^ v5359)
   t77 = (v5363 * v5359)
   t78 = (v5374 >> 0x3c)
   t79 = (v5383 >> 0x20)
   t80 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
   t81 = (v5399 ^ v5352)
   t82 = (v5401 | v5294)
   t83 = (v5392 ^ v5370)
   t84 = (v5415 * v5359)
   t85 = (v5422 ^ v5230)
   t86 = (v5433 ^ v5426)
   t87 = (v4894 * v5210)
   t88 = (v4869 - v5442)
   t89 = (v5467 + v5459)
   t90 = (v5435 | v5408)
   t91 = concat(0x0, ((v5499 == 1) ? 0x1 : 0x0))
   t92 = (v5162 ^ v5525)
   t93 = (v5527 * v5525)
   t94 = (v5538 >> 0x3c)
   t95 = (v5547 >> 0x20)
   t96 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
   t97 = (v5556 ^ v5534)
   t98 = (v5563 * v5525)
   t99 = (v5570 ^ v5230)
  t100 = (v5459 + v5574)
  t101 = (v5602 + v5594)
  t102 = (v5639 + v5631)
  t103 = (v5459 + v6012)
  t104 = (v6062 + v6054)
  t105 = (v6100 + v5442)
  t106 = (v6185 - v6157)
  t107 = (v6211 - v6203)
  t108 = (v6187 - v6225)
  t109 = (v6241 & v6243)
  t110 = (v6245 + v6245)
  t111 = (v6260 + v6243)
  t112 = (v6262 - v6252)
  t113 = (v6233 * v5203)
  t114 = (v6203 + v6221)
  t115 = (v6284 + v6280)
  t116 = (v6296 & v6294)
  t117 = (v6270 & v6294)
  t118 = (v6312 >> 0x22)
  t119 = (v6243 >> 0x21)
  t120 = zext<?>(v6328)
  t121 = zext<?>(v6344)
  t122 = (v6272 & v6294)
  t123 = zext<?>(v6368)
  t124 = zext<?>(v6377)
  t125 = (v6378 << 0x22)
  t126 = (v6386 | v6353)
  t127 = (v6400 * v6183)
  t128 = (v6406 * v6183)
  t129 = (v6412 - v6203)
  t130 = (v6402 - v6203)
  t131 = (v6408 - v6203)
  t132 = (v6414 - v6221)
  t133 = (v6422 - v6221)
  t134 = (v6430 - v6221)
  t135 = (v6438 - v6280)
  t136 = (v6446 - v6280)
  t137 = (v6454 - v6280)
  t138 = (v6600 - v6598)
  t139 = (v6617 | v5203)
  t140 = (v6602 * v6645)
  t141 = (v6663 + v6598)
  t142 = (v6688 >> 0x29)
  t143 = (0x18 + v6686)
  t144 = (v6697 & v6699)
  t145 = zext<?>(v6716)
  t146 = (v6717 << 0x29)
  t147 = (v6725 | v6701)
  t148 = (v6739 - v6732)
  t149 = (v6741 * v6631)
  t150 = (v6753 - v6732)
  t151 = (v6755 - v6749)
  t152 = (v6775 + v6732)
  t153 = -(v6686)
  t154 = (v6830 + v6838)
  t155 = concat(extract<63:8>(v6749), 0x1)
  t156 = concat(extract<63:8>(v6749), 0x49)
  t157 = (v6902 - v6393)
  t158 = (v6916 - v6393)
  t159 = (v6393 + v6912)
  t160 = (v6918 - v6912)
  t161 = (v6965 | v6967)
  t162 = (v6838 + v6967)
  t163 = (v6976 - v6969)
  t164 = (v6990 & v6699)
  t165 = (v6980 & v6699)
  t166 = (v7006 >> 0x29)
  t167 = zext<?>(v7024)
  t168 = zext<?>(v7040)
  t169 = (v6982 & v6699)
  t170 = zext<?>(v7066)
  t171 = (v7067 << 0x29)
  t172 = (v7075 | v7049)
  t173 = (v7089 - v7082)
  t174 = (v7091 * v6645)
  t175 = (v7099 + v7082)
  t176 = (v7138 * v7149)
  t177 = (v7147 + v7157)
  t178 = (v7171 - v7161)
  t179 = (v7188 + v7178)
  t180 = (v7149 - v7202)
  t181 = (v7218 * v6686)
  t182 = (v7220 - v7186)
  t183 = (v7298 - v7300)
  t184 = (v7335 - v7333)
  t185 = (v7370 - v7368)
  t186 = (v7403 - v6967)
  t187 = (v7436 - v7438)
  t188 = (v6686 - v7438)
  t189 = (v7480 + v7486)
  t190 = (v7472 - v7486)
  t191 = (v7464 - v7486)
  t192 = (v7514 + v5574)
  t193 = (v7586 * v7588)
  t194 = (v7604 * v7588)
  t195 = (v7506 - v7590)
  t196 = (v7594 - v7612)
  t197 = (v7638 + v7630)
  t198 = (v7652 + v7658)
  t199 = (v7688 + v7686)
  t200 = (v7490 + v7590)
  t201 = (v7498 - v7590)
  t202 = (v7894 + v7612)
  t203 = (v7934 + v7926)
  t204 = (v7936 + v6164)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2807)
  t290 = extract<55:48>(v2807)
  t291 = extract<47:40>(v2807)
  t292 = extract<39:32>(v2807)
  t293 = extract<31:24>(v2807)
  t294 = extract<23:16>(v2807)
  t295 = extract<15:8>(v2807)
  t296 = extract<63:56>(v2820)
  t297 = extract<55:48>(v2820)
  t298 = extract<47:40>(v2820)
  t299 = extract<39:32>(v2820)
  t300 = extract<31:24>(v2820)
  t301 = extract<23:16>(v2820)
  t302 = extract<15:8>(v2820)
  t303 = extract<63:56>(v2938)
  t304 = extract<55:48>(v2938)
  t305 = extract<47:40>(v2938)
  t306 = extract<39:32>(v2938)
  t307 = extract<31:24>(v2938)
  t308 = extract<23:16>(v2938)
  t309 = extract<15:8>(v2938)
  t310 = extract<63:56>(v2955)
  t311 = extract<55:48>(v2955)
  t312 = extract<47:40>(v2955)
  t313 = extract<39:32>(v2955)
  t314 = extract<31:24>(v2955)
  t315 = extract<23:16>(v2955)
  t316 = extract<15:8>(v2955)
  t317 = extract<63:56>(v2970)
  t318 = extract<55:48>(v2970)
  t319 = extract<47:40>(v2970)
  t320 = extract<39:32>(v2970)
  t321 = extract<31:24>(v2970)
  t322 = extract<23:16>(v2970)
  t323 = extract<15:8>(v2970)
  t324 = extract<63:56>(v2996)
  t325 = extract<55:48>(v2996)
  t326 = extract<47:40>(v2996)
  t327 = extract<39:32>(v2996)
  t328 = extract<31:24>(v2996)
  t329 = extract<23:16>(v2996)
  t330 = extract<15:8>(v2996)
  t331 = extract<63:56>(v3009)
  t332 = extract<55:48>(v3009)
  t333 = extract<47:40>(v3009)
  t334 = extract<39:32>(v3009)
  t335 = extract<31:24>(v3009)
  t336 = extract<23:16>(v3009)
  t337 = extract<15:8>(v3009)
  t338 = extract<63:56>(v3022)
  t339 = extract<55:48>(v3022)
  t340 = extract<47:40>(v3022)
  t341 = extract<39:32>(v3022)
  t342 = extract<31:24>(v3022)
  t343 = extract<23:16>(v3022)
  t344 = extract<15:8>(v3022)
  t345 = extract<63:56>(v3035)
  t346 = extract<55:48>(v3035)
  t347 = extract<47:40>(v3035)
  t348 = extract<39:32>(v3035)
  t349 = extract<31:24>(v3035)
  t350 = extract<23:16>(v3035)
  t351 = extract<15:8>(v3035)
  t352 = extract<63:56>(v3048)
  t353 = extract<55:48>(v3048)
  t354 = extract<47:40>(v3048)
  t355 = extract<39:32>(v3048)
  t356 = extract<31:24>(v3048)
  t357 = extract<23:16>(v3048)
  t358 = extract<15:8>(v3048)
  t359 = extract<63:56>(v3061)
  t360 = extract<55:48>(v3061)
  t361 = extract<47:40>(v3061)
  t362 = extract<39:32>(v3061)
  t363 = extract<31:24>(v3061)
  t364 = extract<23:16>(v3061)
  t365 = extract<15:8>(v3061)
  t366 = (extract<31:0>(v5158) & 0x1)
  t367 = extract<63:56>(v5203)
  t368 = extract<55:48>(v5203)
  t369 = extract<47:40>(v5203)
  t370 = extract<39:32>(v5203)
  t371 = extract<31:24>(v5202)
  t372 = extract<23:16>(v5202)
  t373 = extract<15:8>(v5202)
  t374 = extract<63:56>(v5574)
  t375 = extract<55:48>(v5574)
  t376 = extract<47:40>(v5574)
  t377 = extract<39:32>(v5574)
  t378 = extract<31:24>(v5574)
  t379 = extract<23:16>(v5574)
  t380 = extract<15:8>(v5574)
  t381 = extract<63:56>(v6164)
  t382 = extract<55:48>(v6164)
  t383 = extract<47:40>(v6164)
  t384 = extract<39:32>(v6164)
  t385 = extract<31:24>(v6164)
  t386 = extract<23:16>(v6164)
  t387 = extract<15:8>(v6164)
  t388 = (extract<31:0>(v6321) & 0x126d0029)
  t389 = (v6305 - v6298)
  t390 = (extract<31:0>(v6314) + zext<?>(v6338))
  t391 = (v6305 - v6353)
  t392 = (v6344 - (v6328 + zext<?>(v6362)))
  t393 = (v6368 + 0x9368014)
  t394 = extract<63:56>(v6574)
  t395 = extract<55:48>(v6574)
  t396 = extract<47:40>(v6574)
  t397 = extract<39:32>(v6574)
  t398 = extract<31:24>(v6574)
  t399 = extract<23:16>(v6574)
  t400 = extract<15:8>(v6574)
  t401 = extract<63:56>(v6564)
  t402 = extract<55:48>(v6564)
  t403 = extract<47:40>(v6564)
  t404 = extract<39:32>(v6564)
  t405 = extract<31:24>(v6564)
  t406 = extract<23:16>(v6564)
  t407 = extract<15:8>(v6564)
  t408 = extract<63:56>(v6645)
  t409 = extract<55:48>(v6645)
  t410 = extract<47:40>(v6645)
  t411 = extract<39:32>(v6645)
  t412 = extract<31:24>(v6645)
  t413 = extract<23:16>(v6645)
  t414 = extract<15:8>(v6645)
  t415 = extract<63:56>(v6667)
  t416 = extract<55:48>(v6667)
  t417 = extract<47:40>(v6667)
  t418 = extract<39:32>(v6667)
  t419 = extract<31:24>(v6667)
  t420 = extract<23:16>(v6667)
  t421 = extract<15:8>(v6667)
  t422 = (v6701 - 0x18)
  t423 = (extract<31:0>(v6690) + zext<?>(v6710))
  t424 = extract<63:56>(v6783)
  t425 = extract<55:48>(v6783)
  t426 = extract<47:40>(v6783)
  t427 = extract<39:32>(v6783)
  t428 = extract<31:24>(v6783)
  t429 = extract<23:16>(v6783)
  t430 = extract<15:8>(v6783)
  t431 = extract<63:56>(v6854)
  t432 = extract<55:48>(v6854)
  t433 = extract<47:40>(v6854)
  t434 = extract<39:32>(v6854)
  t435 = extract<31:24>(v6854)
  t436 = extract<23:16>(v6854)
  t437 = extract<15:8>(v6854)
  t438 = extract<63:56>(v6946)
  t439 = extract<55:48>(v6946)
  t440 = extract<47:40>(v6946)
  t441 = extract<39:32>(v6946)
  t442 = extract<31:24>(v6946)
  t443 = extract<23:16>(v6946)
  t444 = extract<15:8>(v6946)
  t445 = (0x5f2c79 | extract<31:0>(v7008))
  t446 = (v6999 - v6992)
  t447 = ((0x5f2c79 + extract<31:0>(v7008)) + zext<?>(v7034))
  t448 = (v6999 - v7049)
  t449 = (v7040 - (v7024 + zext<?>(v7058)))
  t450 = extract<63:56>(v7103)
  t451 = extract<55:48>(v7103)
  t452 = extract<47:40>(v7103)
  t453 = extract<39:32>(v7103)
  t454 = extract<31:24>(v7103)
  t455 = extract<23:16>(v7103)
  t456 = extract<15:8>(v7103)
  t457 = extract<63:56>(v7279)
  t458 = extract<55:48>(v7279)
  t459 = extract<47:40>(v7279)
  t460 = extract<39:32>(v7279)
  t461 = extract<31:24>(v7279)
  t462 = extract<23:16>(v7279)
  t463 = extract<15:8>(v7279)
  t464 = extract<63:56>(v7314)
  t465 = extract<55:48>(v7314)
  t466 = extract<47:40>(v7314)
  t467 = extract<39:32>(v7314)
  t468 = extract<31:24>(v7314)
  t469 = extract<23:16>(v7314)
  t470 = extract<15:8>(v7314)
  t471 = extract<63:56>(v7349)
  t472 = extract<55:48>(v7349)
  t473 = extract<47:40>(v7349)
  t474 = extract<39:32>(v7349)
  t475 = extract<31:24>(v7349)
  t476 = extract<23:16>(v7349)
  t477 = extract<15:8>(v7349)
  t478 = extract<63:56>(v7384)
  t479 = extract<55:48>(v7384)
  t480 = extract<47:40>(v7384)
  t481 = extract<39:32>(v7384)
  t482 = extract<31:24>(v7384)
  t483 = extract<23:16>(v7384)
  t484 = extract<15:8>(v7384)
  t485 = extract<63:56>(v7417)
  t486 = extract<55:48>(v7417)
  t487 = extract<47:40>(v7417)
  t488 = extract<39:32>(v7417)
  t489 = extract<31:24>(v7417)
  t490 = extract<23:16>(v7417)
  t491 = extract<15:8>(v7417)
  t492 = extract<63:56>(v7751)
  t493 = extract<55:48>(v7751)
  t494 = extract<47:40>(v7751)
  t495 = extract<39:32>(v7751)
  t496 = extract<31:24>(v7751)
  t497 = extract<23:16>(v7751)
  t498 = extract<15:8>(v7751)
  t499 = (vip_ctx_200 + extract<7:0>(v8010))
  t500 = ((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t501 = (((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t502 = ((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t503 = (((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t504 = ((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t505 = (((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t506 = ((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t507 = (((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t508 = ((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t509 = (((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t510 = ((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t511 = (((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t512 = ((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t513 = (((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t514 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t515 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t516 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t517 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t518 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t519 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t520 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t521 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t522 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t523 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t524 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t525 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t526 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t527 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t528 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t529 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t530 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t531 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t532 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t533 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t534 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t535 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t536 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t537 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t538 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t539 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
  t540 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010)) + extract<7:0>(v8010))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417cac8c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414132bc: mov rbp, rsp
    rbp = v2770;

    // 0x1414132c6: mov r14, r12
    r14 = v2673;

    // 0x1414132c9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414132d4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414132dd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1414132f5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141413301: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141413323: mov rax, rcx
    rax = v2846;

    // 0x141413360: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141413370: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14141337c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141413384: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141413393: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1414133a2: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1414133b1: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1414133c0: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1414133cf: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1414133de: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1414133ed: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14141341d: mov rsi, rdx
    rsi = v3104;

    // 0x14141343d: mov r11, rdx
    r11 = v3133;

    // 0x14141345d: mov rbx, rdx
    rbx = v3162;

    // 0x14141347d: mov r12, rdx
    r12 = v3191;

    // 0x14141349d: mov r13, rdx
    r13 = v3220;

    // 0x1414134aa: mov rcx, r8
    rcx = v2859;

    // 0x1414134f0: mov rbx, rdi
    rbx = v2878;

    // 0x141413506: mov rsi, rax
    rsi = v3362;

    // 0x141413514: mov r8, r10
    r8 = v2968;

    // 0x141413550: mov r10, rcx
    r10 = v3232;

    // 0x141413557: mov r9, r15
    r9 = v2880;

    // 0x141413560: sub rax, r13
    rax = v3455;

    // 0x141413563: add r13, rdx
    r13 = v3353;

    // 0x141413566: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2846;

    // 0x14141357a: mov rdx, rcx
    rdx = v3481;

    // 0x141413583: imul rax, r11
    rax = v3463;

    // 0x1414135a8: add r13, rsi
    r13 = v3557;

    // 0x1414135cb: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3362;

    // 0x1414135d3: sub rax, r12
    rax = v3604;

    // 0x1414135d6: add r12, rdx
    r12 = v3579;

    // 0x1414135f0: imul rax, r11
    rax = v3618;

    // 0x141413612: add r12, rdx
    r12 = v3700;

    // 0x141413630: mov r12, qword ptr [rbp - 0x10]
    r12 = v2846;

    // 0x141413648: add rdi, rax
    rdi = v3744;

    // 0x14141365b: mov r9, rdi
    r9 = v3785;

    // 0x14141366b: imul rax, r11
    rax = v3814;

    // 0x141413693: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3259;

    // 0x141413697: mov rcx, qword ptr [rcx + r15]
    rcx = v2930;

    // 0x1414136a2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3274;

    // 0x1414136a6: mov rcx, qword ptr [rcx + r15]
    rcx = v2930;

    // 0x1414136b1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3289;

    // 0x1414136b5: mov rcx, qword ptr [rcx + r15]
    rcx = v2930;

    // 0x1414136bd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3304;

    // 0x1414136c1: mov rcx, qword ptr [rcx + r15]
    rcx = v2930;

    // 0x1414136cc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3319;

    // 0x1414136d0: mov rcx, qword ptr [rcx + r15]
    rcx = v2930;

    // 0x1414136d8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3334;

    // 0x1414136dc: mov rcx, qword ptr [rcx + r15]
    rcx = v2930;

    // 0x1414136e8: mov rdi, rsi
    rdi = v3958;

    // 0x1414136f9: mov rcx, qword ptr [rcx + r13]
    rcx = v2930;

    // 0x141413734: sub r15, rsi
    r15 = v4047;

    // 0x141413737: add r9, rsi
    r9 = v4055;

    // 0x14141373e: add r9, r15
    r9 = v4075;

    // 0x141413751: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2983;

    // 0x141413758: mov rcx, rdx
    rcx = v4119;

    // 0x14141375e: mov r11, qword ptr [rbp - 0x88]
    r11 = v2996;

    // 0x141413765: mov rsi, r11
    rsi = v4130;

    // 0x141413768: and rsi, rax
    rsi = t1;

    // 0x14141376b: shr r11, 0x17
    r11 = t2;

    // 0x14141376f: and r11, rax
    r11 = t3;

    // 0x141413772: mov r10, rdx
    r10 = v4119;

    // 0x141413775: mov r14, rdx
    r14 = v4119;

    // 0x141413787: mov r13, rsi
    r13 = v4134;

    // 0x141413792: mov r15, r11
    r15 = v4148;

    // 0x141413799: mov r9, r15
    r9 = v4203;

    // 0x1414137a0: add r9, rsi
    r9 = v4197;

    // 0x1414137a7: mov rax, r13
    rax = v4224;

    // 0x1414137ae: add rax, r9
    rax = v4216;

    // 0x1414137c1: mov rdx, rax
    rdx = v4237;

    // 0x1414137c4: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2833;

    // 0x1414137cb: lea rdi, [rax + rbx]
    rdi = v4263;

    // 0x1414137d2: add rax, rax
    rax = v4267;

    // 0x1414137d5: mov r12, rdi
    r12 = v4265;

    // 0x1414137d8: sub rdi, rax
    rdi = v4265;

    // 0x1414137df: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2996;

    // 0x1414137e6: shr rcx, 0x2e
    rcx = t4;

    // 0x141413814: mov r10, rbx
    r10 = v4263;

    // 0x14141381b: mov rdx, r8
    rdx = v4254;

    // 0x141413880: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3723;

    // 0x141413884: mov rax, qword ptr [rax + rcx]
    rax = v2930;

    // 0x14141389a: mov rax, qword ptr [rbp - 0xc8]
    rax = v3384;

    // 0x1414138a1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4311;

    // 0x1414138a8: mov rcx, rdx
    rcx = v4570;

    // 0x1414138c5: mov r12, qword ptr [rbp - 0x50]
    r12 = v3441;

    // 0x1414138cf: mov r13, qword ptr [rbp - 0x28]
    r13 = v3443;

    // 0x1414138d3: imul rdx, r13
    rdx = v4612;

    // 0x1414138fc: add rax, rsi
    rax = v4673;

    // 0x141413909: mov r9, qword ptr [rbp - 0x98]
    r9 = v2938;

    // 0x141413910: mov rdi, r9
    rdi = v4695;

    // 0x141413913: xor rdi, rdx
    rdi = t5;

    // 0x141413916: imul rdi, rdx
    rdi = t6;

    // 0x14141391a: mov rcx, rdi
    rcx = v4706;

    // 0x14141391d: shr rcx, 0x3c
    rcx = t7;

    // 0x141413921: mov rsi, rdi
    rsi = v4706;

    // 0x141413924: shr rsi, 0x20
    rsi = t8;

    // 0x141413928: shr rsi, cl
    rsi = t9;

    // 0x141413935: mov r10, qword ptr [rbp - 0x10]
    r10 = v4087;

    // 0x14141393d: xor rsi, rdi
    rsi = t10;

    // 0x141413940: imul rsi, rdx
    rsi = t11;

    // 0x14141394e: mov rdi, r9
    rdi = v4695;

    // 0x141413951: xor rdi, rdx
    rdi = t12;

    // 0x141413954: imul rdi, rdx
    rdi = t13;

    // 0x141413958: mov rcx, rdi
    rcx = v4772;

    // 0x14141395b: shr rcx, 0x3c
    rcx = t14;

    // 0x14141395f: mov rax, rdi
    rax = v4772;

    // 0x141413962: shr rax, 0x20
    rax = t15;

    // 0x141413966: shr rax, cl
    rax = t16;

    // 0x141413969: xor rax, rdi
    rax = t17;

    // 0x14141396c: imul rax, rdx
    rax = t18;

    // 0x141413983: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3362;

    // 0x141413995: add rdi, r11
    rdi = v4824;

    // 0x1414139a2: imul rdi, rcx
    rdi = v4826;

    // 0x1414139b0: xor rsi, rax
    rsi = t19;

    // 0x1414139c0: add r15, rsi
    r15 = t20;

    // 0x1414139cd: mov r8, r9
    r8 = v4695;

    // 0x1414139d0: xor r8, rdi
    r8 = t21;

    // 0x1414139d3: imul r8, rdi
    r8 = t22;

    // 0x1414139d7: mov rcx, r8
    rcx = v4913;

    // 0x1414139da: shr rcx, 0x3c
    rcx = t23;

    // 0x1414139de: mov rsi, r8
    rsi = v4913;

    // 0x1414139e1: shr rsi, 0x20
    rsi = t24;

    // 0x1414139e5: shr rsi, cl
    rsi = t25;

    // 0x1414139e8: xor rsi, r8
    rsi = t26;

    // 0x1414139eb: imul rsi, rdi
    rsi = t27;

    // 0x1414139ef: xor rsi, rax
    rsi = t28;

    // 0x1414139fc: mov r8, r9
    r8 = v4695;

    // 0x1414139ff: mov rbx, r9
    rbx = v4695;

    // 0x141413a02: xor r8, rdi
    r8 = t29;

    // 0x141413a05: imul r8, rdi
    r8 = t30;

    // 0x141413a09: mov rcx, r8
    rcx = v4973;

    // 0x141413a0c: shr rcx, 0x3c
    rcx = t31;

    // 0x141413a10: mov r9, r8
    r9 = v4973;

    // 0x141413a13: shr r9, 0x20
    r9 = t32;

    // 0x141413a17: shr r9, cl
    r9 = t33;

    // 0x141413a24: xor rcx, rsi
    rcx = t34;

    // 0x141413a27: xor r9, r8
    r9 = t35;

    // 0x141413a2a: imul r9, rdi
    r9 = t36;

    // 0x141413a2e: xor r9, rax
    r9 = t37;

    // 0x141413a3b: xor rsi, r9
    rsi = t38;

    // 0x141413a3e: or rsi, rcx
    rsi = t39;

    // 0x141413a4b: mov r8, rbx
    r8 = v4964;

    // 0x141413a4e: xor r8, rdi
    r8 = t40;

    // 0x141413a51: imul r8, rdi
    r8 = t41;

    // 0x141413a55: mov rcx, r8
    rcx = v5056;

    // 0x141413a58: shr rcx, 0x3c
    rcx = t42;

    // 0x141413a5c: mov r9, r8
    r9 = v5056;

    // 0x141413a5f: shr r9, 0x20
    r9 = t43;

    // 0x141413a63: shr r9, cl
    r9 = t44;

    // 0x141413a66: xor r9, r8
    r9 = t45;

    // 0x141413a69: imul r9, rdi
    r9 = t46;

    // 0x141413a6d: xor r9, rax
    r9 = t47;

    // 0x141413a7a: xor rax, r9
    rax = t48;

    // 0x141413a9d: or rax, rsi
    rax = t49;

    // 0x141413aa0: sete cl
    rcx = t50;

    // 0x141413aa3: mov r8, rcx
    r8 = v5156;

    // 0x141413ab0: mov r14, qword ptr [rbp - 0x80]
    r14 = v2955;

    // 0x141413ab4: mov rdi, r14
    rdi = v5162;

    // 0x141413ab7: xor rdi, rax
    rdi = t51;

    // 0x141413aba: imul rdi, rax
    rdi = t52;

    // 0x141413abe: mov rcx, rdi
    rcx = v5173;

    // 0x141413ac1: shr rcx, 0x3c
    rcx = t53;

    // 0x141413ac5: mov rsi, rdi
    rsi = v5173;

    // 0x141413ac8: shr rsi, 0x20
    rsi = t54;

    // 0x141413acc: shr rsi, cl
    rsi = t55;

    // 0x141413acf: and r8d, r13d
    r8 = t56;

    // 0x141413ad2: mov rbx, r8
    rbx = v5203;

    // 0x141413ad9: xor rsi, rdi
    rsi = t57;

    // 0x141413adc: imul rsi, rax
    rsi = t58;

    // 0x141413aea: mov rdi, r14
    rdi = v5162;

    // 0x141413aed: xor rdi, rax
    rdi = t59;

    // 0x141413af0: imul rdi, rax
    rdi = t60;

    // 0x141413af4: mov rcx, rdi
    rcx = v5245;

    // 0x141413af7: shr rcx, 0x3c
    rcx = t61;

    // 0x141413afb: mov r8, rdi
    r8 = v5245;

    // 0x141413afe: shr r8, 0x20
    r8 = t62;

    // 0x141413b02: shr r8, cl
    r8 = t63;

    // 0x141413b05: xor r8, rdi
    r8 = t64;

    // 0x141413b08: imul r8, rax
    r8 = t65;

    // 0x141413b0c: xor r8, rsi
    r8 = t66;

    // 0x141413b19: xor rax, r8
    rax = t67;

    // 0x141413b26: mov r9, r14
    r9 = v5162;

    // 0x141413b29: xor r9, r8
    r9 = t68;

    // 0x141413b2c: imul r9, r8
    r9 = t69;

    // 0x141413b30: mov rcx, r9
    rcx = v5312;

    // 0x141413b33: shr rcx, 0x3c
    rcx = t70;

    // 0x141413b37: mov rdi, r9
    rdi = v5312;

    // 0x141413b3a: shr rdi, 0x20
    rdi = t71;

    // 0x141413b3e: shr rdi, cl
    rdi = t72;

    // 0x141413b41: xor rdi, r9
    rdi = t73;

    // 0x141413b44: imul rdi, r8
    rdi = t74;

    // 0x141413b48: xor rdi, rsi
    rdi = t75;

    // 0x141413b55: mov r9, r14
    r9 = v5162;

    // 0x141413b58: xor r9, r8
    r9 = t76;

    // 0x141413b5b: imul r9, r8
    r9 = t77;

    // 0x141413b5f: mov rcx, r9
    rcx = v5370;

    // 0x141413b62: shr rcx, 0x3c
    rcx = t78;

    // 0x141413b66: mov r10, r9
    r10 = v5370;

    // 0x141413b69: shr r10, 0x20
    r10 = t79;

    // 0x141413b6d: shr r10, cl
    r10 = t80;

    // 0x141413b7a: xor rcx, rdi
    rcx = t81;

    // 0x141413b7d: or rcx, rax
    rcx = t82;

    // 0x141413b80: xor r10, r9
    r10 = t83;

    // 0x141413b83: imul r10, r8
    r10 = t84;

    // 0x141413b87: xor r10, rsi
    r10 = t85;

    // 0x141413b94: xor rax, r10
    rax = t86;

    // 0x141413b97: imul r15, rbx
    r15 = t87;

    // 0x141413b9b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3958;

    // 0x141413ba4: mov r13, r12
    r13 = v4622;

    // 0x141413ba7: sub r11, r15
    r11 = t88;

    // 0x141413bb4: add r8, r11
    r8 = t89;

    // 0x141413bc2: or rax, rcx
    rax = t90;

    // 0x141413bca: sete al
    rax = t91;

    // 0x141413bcf: mov r9, rax
    r9 = v5505;

    // 0x141413be3: xor r14, rax
    r14 = t92;

    // 0x141413be6: imul r14, rax
    r14 = t93;

    // 0x141413bea: mov rcx, r14
    rcx = v5534;

    // 0x141413bed: shr rcx, 0x3c
    rcx = t94;

    // 0x141413bf1: mov rdx, r14
    rdx = v5534;

    // 0x141413bf4: shr rdx, 0x20
    rdx = t95;

    // 0x141413bf8: shr rdx, cl
    rdx = t96;

    // 0x141413bfb: xor rdx, r14
    rdx = t97;

    // 0x141413bfe: imul rdx, rax
    rdx = t98;

    // 0x141413c02: xor rdx, rsi
    rdx = t99;

    // 0x141413c09: lea rax, [r11 + rdx]
    rax = t100;

    // 0x141413c0d: sub rax, r8
    rax = v5592;

    // 0x141413c1a: add rsi, rax
    rsi = t101;

    // 0x141413c2c: mov rax, r11
    rax = v5459;

    // 0x141413c2f: sub rax, rcx
    rax = v5629;

    // 0x141413c3c: add rdi, rax
    rdi = t102;

    // 0x141413c49: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3885;

    // 0x141413c50: mov r10, r14
    r10 = v5651;

    // 0x141413c5a: mov rcx, r10
    rcx = v5662;

    // 0x141413c61: mov rdx, r10
    rdx = v5662;

    // 0x141413c75: mov rax, r14
    rax = v5651;

    // 0x141413c7f: mov rcx, rax
    rcx = v5702;

    // 0x141413c86: mov r12, rax
    r12 = v5702;

    // 0x141413cb8: mov r9, r14
    r9 = v5651;

    // 0x141413cc2: mov rcx, r9
    rcx = v5780;

    // 0x141413cc9: mov rbx, r9
    rbx = v5780;

    // 0x141413ced: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2878;

    // 0x141413d10: mov rbx, r14
    rbx = v5651;

    // 0x141413d1a: mov rcx, rbx
    rcx = v5891;

    // 0x141413d21: mov r12, rbx
    r12 = v5891;

    // 0x141413d4f: mov r10, rcx
    r10 = v5954;

    // 0x141413d63: mov rcx, r14
    rcx = v5972;

    // 0x141413d6a: mov r9, r14
    r9 = v5972;

    // 0x141413d85: add r11, r9
    r11 = t103;

    // 0x141413d88: sub r11, r8
    r11 = v6030;

    // 0x141413d8b: sub r11, rsi
    r11 = v6038;

    // 0x141413d8e: sub r11, rdi
    r11 = v6046;

    // 0x141413d9b: add rdx, r11
    rdx = t104;

    // 0x141413d9e: mov rax, qword ptr [rbp - 0x90]
    rax = v2794;

    // 0x141413db8: add rax, qword ptr [rbp - 0xe0]
    rax = v6084;

    // 0x141413dc6: add rax, r15
    rax = t105;

    // 0x141413dc9: add rax, qword ptr [rbp - 0xd0]
    rax = v6108;

    // 0x141413dd0: add rax, rdi
    rax = v6116;

    // 0x141413dd7: mov r9, r10
    r9 = v5961;

    // 0x141413de3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3975;

    // 0x141413dea: add rax, rdx
    rax = v6124;

    // 0x141413df1: mov r10, qword ptr [rbp - 0x68]
    r10 = v2807;

    // 0x141413df5: mov rcx, r10
    rcx = v6183;

    // 0x141413df8: sub rcx, rsi
    rcx = t106;

    // 0x141413dfb: mov rdx, rcx
    rdx = v6187;

    // 0x141413dfe: mov r14, qword ptr [rbp - 0x48]
    r14 = v3362;

    // 0x141413e06: add rsi, rdx
    rsi = v6157;

    // 0x141413e09: mov r13, qword ptr [rbp - 0x110]
    r13 = v3009;

    // 0x141413e10: sub r13, rsi
    r13 = t107;

    // 0x141413e13: imul r13, qword ptr [rbp - 0x30]
    r13 = v6213;

    // 0x141413e18: add rdx, r13
    rdx = v6221;

    // 0x141413e1b: sub rcx, rdx
    rcx = t108;

    // 0x141413e28: mov r12, qword ptr [rbp - 0x80]
    r12 = v2955;

    // 0x141413e2c: and rdx, r12
    rdx = t109;

    // 0x141413e2f: add rdx, rdx
    rdx = t110;

    // 0x141413e3c: add r8, r12
    r8 = t111;

    // 0x141413e3f: mov r11, r8
    r11 = v6262;

    // 0x141413e42: sub r8, rdx
    r8 = t112;

    // 0x141413e45: imul rcx, qword ptr [rbp - 0x10]
    rcx = t113;

    // 0x141413e4a: lea rdi, [rsi + r13]
    rdi = t114;

    // 0x141413e4e: add rdi, rcx
    rdi = t115;

    // 0x141413e5b: mov r15, r12
    r15 = v6243;

    // 0x141413e5e: and r15, rbx
    r15 = t116;

    // 0x141413e61: and r11, rbx
    r11 = t117;

    // 0x141413e64: mov rdx, r12
    rdx = v6243;

    // 0x141413e67: shr rdx, 0x22
    rdx = t118;

    // 0x141413e6b: shr r12, 0x21
    r12 = t119;

    // 0x141413e6f: and r12d, 0x126d0029
    r12 = t120;

    // 0x141413e79: adc edx, 0
    rdx = t121;

    // 0x141413e7c: and r8, rbx
    r8 = t122;

    // 0x141413e82: sbb edx, r12d
    rdx = t123;

    // 0x141413e85: add edx, 0x9368014
    rdx = t124;

    // 0x141413e8b: shl rdx, 0x22
    rdx = t125;

    // 0x141413e8f: or rdx, r8
    rdx = t126;

    // 0x141413e9c: imul r8, r10
    r8 = t127;

    // 0x141413eaa: imul rbx, r10
    rbx = t128;

    // 0x141413eae: mov r11, rdx
    r11 = v6393;

    // 0x141413eb1: sub r11, rsi
    r11 = t129;

    // 0x141413eb4: sub r8, rsi
    r8 = t130;

    // 0x141413eb7: sub rbx, rsi
    rbx = t131;

    // 0x141413eba: sub r11, r13
    r11 = t132;

    // 0x141413ebd: sub r8, r13
    r8 = t133;

    // 0x141413ec0: sub rbx, r13
    rbx = t134;

    // 0x141413ec3: sub r11, rcx
    r11 = t135;

    // 0x141413ec6: sub r8, rcx
    r8 = t136;

    // 0x141413ec9: sub rbx, rcx
    rbx = t137;

    // 0x141413ecc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5477;

    // 0x141413ed4: add rdi, r11
    rdi = v6286;

    // 0x141413ed7: sub r8, r11
    r8 = v6470;

    // 0x141413eda: sub rbx, r11
    rbx = v6478;

    // 0x141413edd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5505;

    // 0x141413ee8: add rdi, r8
    rdi = v6492;

    // 0x141413eeb: sub rbx, r8
    rbx = v6508;

    // 0x141413eee: mov r8, r9
    r8 = v6136;

    // 0x141413ef8: mov r10, qword ptr [rbp - 0x18]
    r10 = v5847;

    // 0x141413efc: or r9, r10
    r9 = v6551;

    // 0x141413f03: add rbx, rdi
    rbx = v6522;

    // 0x141413f06: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2792;

    // 0x141413f0d: mov rax, qword ptr [rbp - 0x38]
    rax = v6164;

    // 0x141413f18: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3035;

    // 0x141413f1f: mov rax, qword ptr [rbp - 0x120]
    rax = v2820;

    // 0x141413f26: sub rax, rdi
    rax = t138;

    // 0x141413f29: or rsi, r14
    rsi = v6197;

    // 0x141413f2c: or rsi, qword ptr [rbp - 0x30]
    rsi = v4836;

    // 0x141413f30: or rsi, qword ptr [rbp - 0x10]
    rsi = t139;

    // 0x141413f34: or rsi, rcx
    rsi = v6624;

    // 0x141413f37: or r10, rsi
    r10 = v6631;

    // 0x141413f3a: or r10, r8
    r10 = v6638;

    // 0x141413f41: imul rax, r10
    rax = t140;

    // 0x141413f45: add rax, rdi
    rax = t141;

    // 0x141413f4c: mov r13, qword ptr [rbp - 0x98]
    r13 = v2938;

    // 0x141413f53: mov rdi, r13
    rdi = v6686;

    // 0x141413f56: shr rdi, 0x29
    rdi = t142;

    // 0x141413f5a: lea r8, [r13 + 0x18]
    r8 = t143;

    // 0x141413f68: and r8, r12
    r8 = t144;

    // 0x141413f6f: adc edi, 0
    rdi = t145;

    // 0x141413f72: shl rdi, 0x29
    rdi = t146;

    // 0x141413f76: or rdi, r8
    rdi = t147;

    // 0x141413f79: mov rax, qword ptr [rbp - 0xa8]
    rax = v2833;

    // 0x141413f80: sub rax, rdi
    rax = t148;

    // 0x141413f83: imul rax, rsi
    rax = t149;

    // 0x141413f87: mov r8, qword ptr [rbp - 0x60]
    r8 = v3930;

    // 0x141413f8b: sub r8, rdi
    r8 = t150;

    // 0x141413f8e: sub r8, rax
    r8 = t151;

    // 0x141413f95: add r8, rax
    r8 = v6749;

    // 0x141413f98: add r8, rdi
    r8 = t152;

    // 0x141413f9f: mov r15, rcx
    r15 = v6516;

    // 0x141413fa2: mov rsi, rcx
    rsi = v6516;

    // 0x141413fc5: add rdi, r13
    rdi = v6686;

    // 0x141413fc8: sub r8, r13
    r8 = t153;

    // 0x141413fcb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3975;

    // 0x141413fcf: add r8, rbx
    r8 = t154;

    // 0x141413fd6: mov r14, r9
    r14 = v6553;

    // 0x141413fd9: add r8, rdi
    r8 = v6822;

    // 0x141413fe0: mov al, byte ptr [rbp - 2]
    rax = t155;

    // 0x141413fe6: or al, cl
    rax = t156;

    // 0x141413fee: or rsi, r15
    rsi = v6886;

    // 0x141413ff1: mov r10, r15
    r10 = v6802;

    // 0x141413ff4: mov rax, qword ptr [rbp - 0x80]
    rax = v2955;

    // 0x141413ff8: sub rax, rdx
    rax = t157;

    // 0x141413ffb: imul rax, rsi
    rax = v6904;

    // 0x141413fff: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3915;

    // 0x141414006: sub rsi, rdx
    rsi = t158;

    // 0x141414009: add rdx, rax
    rdx = t159;

    // 0x14141400c: sub rsi, rax
    rsi = t160;

    // 0x141414013: add rsi, rdx
    rsi = v6926;

    // 0x14141401d: mov rdx, rbx
    rdx = v6838;

    // 0x141414020: mov rax, qword ptr [rbp - 0x128]
    rax = v3048;

    // 0x141414027: or rdx, rax
    rdx = t161;

    // 0x14141402a: lea rsi, [rbx + rax]
    rsi = t162;

    // 0x14141402e: mov r15, rbx
    r15 = v6838;

    // 0x141414031: mov rdi, rsi
    rdi = v6976;

    // 0x141414034: sub rsi, rdx
    rsi = t163;

    // 0x141414037: mov rdx, rax
    rdx = v6967;

    // 0x14141403a: and rdx, r12
    rdx = t164;

    // 0x14141403d: and rdi, r12
    rdi = t165;

    // 0x141414040: mov r8, rax
    r8 = v6967;

    // 0x141414043: shr r8, 0x29
    r8 = t166;

    // 0x14141404e: or ebx, r8d
    rbx = t167;

    // 0x141414054: adc r15d, r8d
    r15 = t168;

    // 0x141414057: and rsi, r12
    rsi = t169;

    // 0x14141405d: mov rdi, r15
    rdi = v7041;

    // 0x141414060: sbb edi, ebx
    rdi = t170;

    // 0x141414062: shl rdi, 0x29
    rdi = t171;

    // 0x141414066: or rdi, rsi
    rdi = t172;

    // 0x141414069: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2970;

    // 0x141414070: sub rdx, rdi
    rdx = t173;

    // 0x141414073: imul rdx, qword ptr [rbp - 0x18]
    rdx = t174;

    // 0x141414078: add rdx, rdi
    rdx = t175;

    // 0x14141408b: or rdx, qword ptr [rbp - 0x10]
    rdx = v5203;

    // 0x14141408f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2983;

    // 0x141414096: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4570;

    // 0x1414140a0: imul rdx, r8
    rdx = t176;

    // 0x1414140a4: add rdi, rdx
    rdi = t177;

    // 0x1414140b5: sub rsi, rdi
    rsi = t178;

    // 0x1414140b8: mov r9, rdi
    r9 = v7161;

    // 0x1414140c5: add rdi, rsi
    rdi = t179;

    // 0x1414140cd: add rdx, rdi
    rdx = v7157;

    // 0x1414140d0: sub r8, rdx
    r8 = t180;

    // 0x1414140dd: imul rdx, r13
    rdx = t181;

    // 0x1414140e1: sub rdx, r9
    rdx = t182;

    // 0x1414140e4: lea rsi, [r9 + rdi]
    rsi = v7186;

    // 0x1414140e8: sub rdx, rdi
    rdx = v7224;

    // 0x1414140eb: mov rdi, r8
    rdi = v7210;

    // 0x1414140f2: add rsi, rdi
    rsi = v7232;

    // 0x1414140f5: sub rdx, rdi
    rdx = v7234;

    // 0x141414100: add rdx, rsi
    rdx = v7248;

    // 0x14141410a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3945;

    // 0x14141410e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2996;

    // 0x141414115: sub rdx, rsi
    rdx = t183;

    // 0x14141411c: add rdx, rsi
    rdx = v7300;

    // 0x141414126: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3022;

    // 0x14141412d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3885;

    // 0x141414134: sub rsi, rdx
    rsi = t184;

    // 0x14141413b: add rsi, rdx
    rsi = v7333;

    // 0x141414145: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3035;

    // 0x14141414c: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3870;

    // 0x141414153: sub rsi, rdx
    rsi = t185;

    // 0x14141415a: add rsi, rdx
    rsi = v7368;

    // 0x141414164: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3900;

    // 0x141414168: sub rdx, rax
    rdx = t186;

    // 0x14141416f: add rdx, rax
    rdx = v6967;

    // 0x141414179: mov rax, qword ptr [rbp - 0x140]
    rax = v3061;

    // 0x141414180: mov r8, qword ptr [rbp - 0x20]
    r8 = v4550;

    // 0x141414184: sub rax, r8
    rax = t187;

    // 0x141414187: mov rdx, rax
    rdx = v7440;

    // 0x14141418a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3362;

    // 0x141414192: sub r13, r8
    r13 = t188;

    // 0x141414195: sub r13, rdx
    r13 = v7456;

    // 0x141414198: sub rax, rdx
    rax = v7440;

    // 0x14141419b: lea rdi, [rdx + r8]
    rdi = v7438;

    // 0x14141419f: mov rsi, r13
    rsi = v7464;

    // 0x1414141a2: mov r9, qword ptr [rbp - 0x30]
    r9 = v4836;

    // 0x1414141a6: imul rsi, r9
    rsi = v7482;

    // 0x1414141aa: add rdi, rsi
    rdi = t189;

    // 0x1414141ad: sub rax, rsi
    rax = t190;

    // 0x1414141b0: sub r13, rsi
    r13 = t191;

    // 0x1414141bd: add rsi, qword ptr [rbp - 0x58]
    rsi = t192;

    // 0x1414141c5: mov rdx, r10
    rdx = v6900;

    // 0x1414141c8: add rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x141414200: add r8, r15
    r8 = v7572;

    // 0x141414203: imul r8, r9
    r8 = v7574;

    // 0x141414207: mov r12, rax
    r12 = v7498;

    // 0x14141420a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5203;

    // 0x14141420e: imul r12, rcx
    r12 = t193;

    // 0x141414222: imul r9, rcx
    r9 = t194;

    // 0x141414226: sub r13, r12
    r13 = t195;

    // 0x141414229: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5477;

    // 0x141414231: sub r15, r9
    r15 = t196;

    // 0x14141423e: add r14, r15
    r14 = t197;

    // 0x141414253: sub r15, r14
    r15 = v7630;

    // 0x141414256: add r11, r15
    r11 = t198;

    // 0x14141425d: sub r15, r11
    r15 = v7658;

    // 0x141414260: mov rcx, r15
    rcx = v7678;

    // 0x14141426d: add r15, rcx
    r15 = t199;

    // 0x141414270: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6852;

    // 0x14141427c: or rcx, rdx
    rcx = v7528;

    // 0x14141427f: add rdi, r12
    rdi = t200;

    // 0x141414282: sub rax, r12
    rax = t201;

    // 0x141414285: add rdi, r13
    rdi = v7715;

    // 0x141414288: sub rax, r13
    rax = v7723;

    // 0x14141428f: add rax, rdi
    rax = v7731;

    // 0x141414292: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2792;

    // 0x1414142ae: add rcx, r10
    rcx = v7774;

    // 0x1414142f5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x1414142fc: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3384;

    // 0x141414313: add rdx, rcx
    rdx = v7859;

    // 0x14141431e: add rbx, rdi
    rbx = v7847;

    // 0x141414324: add rbx, r9
    rbx = t202;

    // 0x141414327: add rbx, r14
    rbx = v7902;

    // 0x14141432a: add rbx, r11
    rbx = v7910;

    // 0x14141432d: add rbx, r15
    rbx = v7918;

    // 0x14141433a: add rcx, rbx
    rcx = t203;

    // 0x14141433d: add rcx, qword ptr [rbp - 0x38]
    rcx = t204;

    // 0x141414348: pop rbp
    rbp = v2057;

    // 0x140466ed6: mov rsp, r12
    rsp = v7759;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6564;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6667;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6783;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6854;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6946;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7103;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7279;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7314;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7349;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7384;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7417;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7751;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140466ee6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x1403bf274: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417cac9d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417cacae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414132bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414132cd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc2;
    *(uint8_t*)0x7fff001feda6 = 0xe4;
    *(uint8_t*)0x7fff001feda5 = 0xd3;
    *(uint8_t*)0x7fff001feda4 = 0x2c;
    *(uint8_t*)0x7fff001feda3 = 0xce;
    *(uint8_t*)0x7fff001feda2 = 0x6b;
    *(uint8_t*)0x7fff001feda1 = 0x84;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1414132d9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t289;
    *(uint8_t*)0x7fff001fedce = t290;
    *(uint8_t*)0x7fff001fedcd = t291;
    *(uint8_t*)0x7fff001fedcc = t292;
    *(uint8_t*)0x7fff001fedcb = t293;
    *(uint8_t*)0x7fff001fedca = t294;
    *(uint8_t*)0x7fff001fedc9 = t295;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x1414132e2: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t296;
    *(uint8_t*)0x7fff001fed16 = t297;
    *(uint8_t*)0x7fff001fed15 = t298;
    *(uint8_t*)0x7fff001fed14 = t299;
    *(uint8_t*)0x7fff001fed13 = t300;
    *(uint8_t*)0x7fff001fed12 = t301;
    *(uint8_t*)0x7fff001fed11 = t302;
    *(uint64_t*)0x7fff001fed10 = v2820;

    // 0x1414132ee: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v2833;

    // 0x1414132fd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x141413315: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc8656644134675c4;

    // 0x141413365: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t303;
    *(uint8_t*)0x7fff001fed9e = t304;
    *(uint8_t*)0x7fff001fed9d = t305;
    *(uint8_t*)0x7fff001fed9c = t306;
    *(uint8_t*)0x7fff001fed9b = t307;
    *(uint8_t*)0x7fff001fed9a = t308;
    *(uint8_t*)0x7fff001fed99 = t309;
    *(uint64_t*)0x7fff001fed98 = v2938;

    // 0x141413378: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t310;
    *(uint8_t*)0x7fff001fedb6 = t311;
    *(uint8_t*)0x7fff001fedb5 = t312;
    *(uint8_t*)0x7fff001fedb4 = t313;
    *(uint8_t*)0x7fff001fedb3 = t314;
    *(uint8_t*)0x7fff001fedb2 = t315;
    *(uint8_t*)0x7fff001fedb1 = t316;
    *(uint64_t*)0x7fff001fedb0 = v2955;

    // 0x14141338c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t317;
    *(uint8_t*)0x7fff001fed06 = t318;
    *(uint8_t*)0x7fff001fed05 = t319;
    *(uint8_t*)0x7fff001fed04 = t320;
    *(uint8_t*)0x7fff001fed03 = t321;
    *(uint8_t*)0x7fff001fed02 = t322;
    *(uint8_t*)0x7fff001fed01 = t323;
    *(uint64_t*)0x7fff001fed00 = v2970;

    // 0x14141339b: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2983;

    // 0x1414133aa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v2996;

    // 0x1414133b9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t331;
    *(uint8_t*)0x7fff001fed26 = t332;
    *(uint8_t*)0x7fff001fed25 = t333;
    *(uint8_t*)0x7fff001fed24 = t334;
    *(uint8_t*)0x7fff001fed23 = t335;
    *(uint8_t*)0x7fff001fed22 = t336;
    *(uint8_t*)0x7fff001fed21 = t337;
    *(uint64_t*)0x7fff001fed20 = v3009;

    // 0x1414133c8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t338;
    *(uint8_t*)0x7fff001fecfe = t339;
    *(uint8_t*)0x7fff001fecfd = t340;
    *(uint8_t*)0x7fff001fecfc = t341;
    *(uint8_t*)0x7fff001fecfb = t342;
    *(uint8_t*)0x7fff001fecfa = t343;
    *(uint8_t*)0x7fff001fecf9 = t344;
    *(uint64_t*)0x7fff001fecf8 = v3022;

    // 0x1414133d7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t345;
    *(uint8_t*)0x7fff001fed76 = t346;
    *(uint8_t*)0x7fff001fed75 = t347;
    *(uint8_t*)0x7fff001fed74 = t348;
    *(uint8_t*)0x7fff001fed73 = t349;
    *(uint8_t*)0x7fff001fed72 = t350;
    *(uint8_t*)0x7fff001fed71 = t351;
    *(uint64_t*)0x7fff001fed70 = v3035;

    // 0x1414133e6: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t352;
    *(uint8_t*)0x7fff001fed0e = t353;
    *(uint8_t*)0x7fff001fed0d = t354;
    *(uint8_t*)0x7fff001fed0c = t355;
    *(uint8_t*)0x7fff001fed0b = t356;
    *(uint8_t*)0x7fff001fed0a = t357;
    *(uint8_t*)0x7fff001fed09 = t358;
    *(uint64_t*)0x7fff001fed08 = v3048;

    // 0x1414133f5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t359;
    *(uint8_t*)0x7fff001fecf6 = t360;
    *(uint8_t*)0x7fff001fecf5 = t361;
    *(uint8_t*)0x7fff001fecf4 = t362;
    *(uint8_t*)0x7fff001fecf3 = t363;
    *(uint8_t*)0x7fff001fecf2 = t364;
    *(uint8_t*)0x7fff001fecf1 = t365;
    *(uint64_t*)0x7fff001fecf0 = v3061;

    // 0x1414133fc: mov qword ptr [rdx + r15], rsi
    *(uint8_t*)0x7fff001fece7 = 0xbe;
    *(uint8_t*)0x7fff001fece6 = 0x58;
    *(uint8_t*)0x7fff001fece5 = 0xf2;
    *(uint8_t*)0x7fff001fece4 = 0xde;
    *(uint8_t*)0x7fff001fece3 = 0x34;
    *(uint8_t*)0x7fff001fece2 = 0x8a;
    *(uint8_t*)0x7fff001fece1 = 0x92;
    *(uint64_t*)0x7fff001fece0 = v2930;

    // 0x1414134c4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3259;

    // 0x1414134cc: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3274;

    // 0x1414134d4: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3289;

    // 0x1414134dc: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v3304;

    // 0x1414134e4: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3319;

    // 0x1414134ec: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3334;

    // 0x141413509: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3362;

    // 0x141413539: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x18ce96a84f565313;

    // 0x14141353c: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14141354d: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x18ce96a84f565314;

    // 0x14141359a: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3384;

    // 0x1414135ec: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3443;

    // 0x14141360a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2878;

    // 0x141413615: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3723;

    // 0x141413679: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd140b85bb8650009;

    // 0x14141367c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14141368c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd140b85bb865000a;

    // 0x14141368f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x7a;
    *(uint8_t*)0x7fff001fede6 = 0xf9;
    *(uint8_t*)0x7fff001fede5 = 0x9d;
    *(uint8_t*)0x7fff001fede4 = 0x65;
    *(uint8_t*)0x7fff001fede3 = 0x62;
    *(uint8_t*)0x7fff001fede2 = 0x5f;
    *(uint8_t*)0x7fff001fede1 = 0xba;
    *(uint64_t*)0x7fff001fede0 = v3441;

    // 0x14141369b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xbe;
    *(uint8_t*)0x7fff001fed1e = 0x58;
    *(uint8_t*)0x7fff001fed1d = 0xf2;
    *(uint8_t*)0x7fff001fed1c = 0xde;
    *(uint8_t*)0x7fff001fed1b = 0x34;
    *(uint8_t*)0x7fff001fed1a = 0x8a;
    *(uint8_t*)0x7fff001fed19 = 0x92;
    *(uint64_t*)0x7fff001fed18 = v3870;

    // 0x1414136aa: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xbe;
    *(uint8_t*)0x7fff001fed96 = 0x58;
    *(uint8_t*)0x7fff001fed95 = 0xf2;
    *(uint8_t*)0x7fff001fed94 = 0xde;
    *(uint8_t*)0x7fff001fed93 = 0x34;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0x92;
    *(uint64_t*)0x7fff001fed90 = v3885;

    // 0x1414136b9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xbe;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0xf2;
    *(uint8_t*)0x7fff001fedbc = 0xde;
    *(uint8_t*)0x7fff001fedbb = 0x34;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0x92;
    *(uint64_t*)0x7fff001fedb8 = v3900;

    // 0x1414136c5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0x58;
    *(uint8_t*)0x7fff001fed2d = 0xf2;
    *(uint8_t*)0x7fff001fed2c = 0xde;
    *(uint8_t*)0x7fff001fed2b = 0x34;
    *(uint8_t*)0x7fff001fed2a = 0x8a;
    *(uint8_t*)0x7fff001fed29 = 0x92;
    *(uint64_t*)0x7fff001fed28 = v3915;

    // 0x1414136d4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xbe;
    *(uint8_t*)0x7fff001fedd6 = 0x58;
    *(uint8_t*)0x7fff001fedd5 = 0xf2;
    *(uint8_t*)0x7fff001fedd4 = 0xde;
    *(uint8_t*)0x7fff001fedd3 = 0x34;
    *(uint8_t*)0x7fff001fedd2 = 0x8a;
    *(uint8_t*)0x7fff001fedd1 = 0x92;
    *(uint64_t*)0x7fff001fedd0 = v3930;

    // 0x1414136e0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xbe;
    *(uint8_t*)0x7fff001fedc6 = 0x58;
    *(uint8_t*)0x7fff001fedc5 = 0xf2;
    *(uint8_t*)0x7fff001fedc4 = 0xde;
    *(uint8_t*)0x7fff001fedc3 = 0x34;
    *(uint8_t*)0x7fff001fedc2 = 0x8a;
    *(uint8_t*)0x7fff001fedc1 = 0x92;
    *(uint64_t*)0x7fff001fedc0 = v3945;

    // 0x1414136eb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3958;

    // 0x1414136fd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xbe;
    *(uint8_t*)0x7fff001fedf6 = 0x58;
    *(uint8_t*)0x7fff001fedf5 = 0xf2;
    *(uint8_t*)0x7fff001fedf4 = 0xde;
    *(uint8_t*)0x7fff001fedf3 = 0x34;
    *(uint8_t*)0x7fff001fedf2 = 0x8a;
    *(uint8_t*)0x7fff001fedf1 = 0x92;
    *(uint64_t*)0x7fff001fedf0 = v3975;

    // 0x141413741: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4087;

    // 0x14141374a: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14141378a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4123;

    // 0x1414137fc: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4311;

    // 0x14141380d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4331;

    // 0x14141382c: cmp rsi, r9
    *(bytes<0>*)<sym> = v4197;

    // 0x14141383e: cmp r8, r9
    *(bytes<0>*)<sym> = v4254;

    // 0x14141385a: cmp r12, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v4349;

    // 0x141413870: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141413888: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xbe;
    *(uint8_t*)0x7fff001fee16 = 0x58;
    *(uint8_t*)0x7fff001fee15 = 0xf2;
    *(uint8_t*)0x7fff001fee14 = 0xde;
    *(uint8_t*)0x7fff001fee13 = 0x34;
    *(uint8_t*)0x7fff001fee12 = 0x8a;
    *(uint8_t*)0x7fff001fee11 = 0x92;
    *(uint64_t*)0x7fff001fee10 = v4550;

    // 0x141413893: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v4570;

    // 0x141413939: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v4685;

    // 0x14141399e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4836;

    // 0x1414139a6: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x4;
    *(uint8_t*)0x7fff001fed46 = 0x5c;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x30;
    *(uint8_t*)0x7fff001fed42 = 0xe2;
    *(uint8_t*)0x7fff001fed41 = 0x9b;
    *(uint64_t*)0x7fff001fed40 = v4854;

    // 0x141413a8b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5114;

    // 0x141413a98: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x48;

    // 0x141413acf: and r8d, r13d
    *(bytes<0>*)<sym> = t366;

    // 0x141413ad5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
    *(uint64_t*)0x7fff001fee20 = v5203;

    // 0x141413bba: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5477;

    // 0x141413bd2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5505;

    // 0x141413c05: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v5574;

    // 0x141413c25: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5616;

    // 0x141413cf6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5847;

    // 0x141413d3f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x409dac41dce2e77b;

    // 0x141413d7e: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xc6;
    *(uint8_t*)0x7fff001fed3e = 0x2;
    *(uint8_t*)0x7fff001fed3d = 0xca;
    *(uint8_t*)0x7fff001fed3c = 0xa;
    *(uint8_t*)0x7fff001fed3b = 0x2f;
    *(uint8_t*)0x7fff001fed3a = 0x8b;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v6012;

    // 0x141413ded: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t381;
    *(uint8_t*)0x7fff001fedfe = t382;
    *(uint8_t*)0x7fff001fedfd = t383;
    *(uint8_t*)0x7fff001fedfc = t384;
    *(uint8_t*)0x7fff001fedfb = t385;
    *(uint8_t*)0x7fff001fedfa = t386;
    *(uint8_t*)0x7fff001fedf9 = t387;
    *(uint64_t*)0x7fff001fedf8 = v6164;

    // 0x141413e6f: and r12d, 0x126d0029
    *(bytes<0>*)<sym> = t388;

    // 0x141413e76: cmp r11, r15
    *(bytes<0>*)<sym> = t389;

    // 0x141413e79: adc edx, 0
    *(bytes<0>*)<sym> = t390;

    // 0x141413e7f: cmp r11, r8
    *(bytes<0>*)<sym> = t391;

    // 0x141413e82: sbb edx, r12d
    *(bytes<0>*)<sym> = t392;

    // 0x141413e85: add edx, 0x9368014
    *(bytes<0>*)<sym> = t393;

    // 0x141413ef1: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6136;

    // 0x141413f11: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v6574;

    // 0x141413f14: mov qword ptr [r11 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v6564;

    // 0x141413f3d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t408;
    *(uint8_t*)0x7fff001fee1e = t409;
    *(uint8_t*)0x7fff001fee1d = t410;
    *(uint8_t*)0x7fff001fee1c = t411;
    *(uint8_t*)0x7fff001fee1b = t412;
    *(uint8_t*)0x7fff001fee1a = t413;
    *(uint8_t*)0x7fff001fee19 = t414;
    *(uint64_t*)0x7fff001fee18 = v6645;

    // 0x141413f48: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
    *(uint64_t*)0x7fff001fee70 = v6667;

    // 0x141413f6b: cmp r8, 0x18
    *(bytes<0>*)<sym> = t422;

    // 0x141413f6f: adc edi, 0
    *(bytes<0>*)<sym> = t423;

    // 0x141413f9b: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t424;
    *(uint8_t*)0x7fff001fee8e = t425;
    *(uint8_t*)0x7fff001fee8d = t426;
    *(uint8_t*)0x7fff001fee8c = t427;
    *(uint8_t*)0x7fff001fee8b = t428;
    *(uint8_t*)0x7fff001fee8a = t429;
    *(uint8_t*)0x7fff001fee89 = t430;
    *(uint64_t*)0x7fff001fee88 = v6783;

    // 0x141413fdc: mov qword ptr [r11 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t431;
    *(uint8_t*)0x7fff001fee96 = t432;
    *(uint8_t*)0x7fff001fee95 = t433;
    *(uint8_t*)0x7fff001fee94 = t434;
    *(uint8_t*)0x7fff001fee93 = t435;
    *(uint8_t*)0x7fff001fee92 = t436;
    *(uint8_t*)0x7fff001fee91 = t437;
    *(uint64_t*)0x7fff001fee90 = v6854;

    // 0x141414016: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t438;
    *(uint8_t*)0x7fff001feece = t439;
    *(uint8_t*)0x7fff001feecd = t440;
    *(uint8_t*)0x7fff001feecc = t441;
    *(uint8_t*)0x7fff001feecb = t442;
    *(uint8_t*)0x7fff001feeca = t443;
    *(uint8_t*)0x7fff001feec9 = t444;
    *(uint64_t*)0x7fff001feec8 = v6946;

    // 0x14141404e: or ebx, r8d
    *(bytes<0>*)<sym> = t445;

    // 0x141414051: cmp rdi, rdx
    *(bytes<0>*)<sym> = t446;

    // 0x141414054: adc r15d, r8d
    *(bytes<0>*)<sym> = t447;

    // 0x14141405a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t448;

    // 0x141414060: sbb edi, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x14141407b: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t450;
    *(uint8_t*)0x7fff001fef2e = t451;
    *(uint8_t*)0x7fff001fef2d = t452;
    *(uint8_t*)0x7fff001fef2c = t453;
    *(uint8_t*)0x7fff001fef2b = t454;
    *(uint8_t*)0x7fff001fef2a = t455;
    *(uint8_t*)0x7fff001fef29 = t456;
    *(uint64_t*)0x7fff001fef28 = v7103;

    // 0x1414140f8: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6852;

    // 0x141414103: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t457;
    *(uint8_t*)0x7fff001fef36 = t458;
    *(uint8_t*)0x7fff001fef35 = t459;
    *(uint8_t*)0x7fff001fef34 = t460;
    *(uint8_t*)0x7fff001fef33 = t461;
    *(uint8_t*)0x7fff001fef32 = t462;
    *(uint8_t*)0x7fff001fef31 = t463;
    *(uint64_t*)0x7fff001fef30 = v7279;

    // 0x14141411f: mov qword ptr [r11 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t464;
    *(uint8_t*)0x7fff001fef3e = t465;
    *(uint8_t*)0x7fff001fef3d = t466;
    *(uint8_t*)0x7fff001fef3c = t467;
    *(uint8_t*)0x7fff001fef3b = t468;
    *(uint8_t*)0x7fff001fef3a = t469;
    *(uint8_t*)0x7fff001fef39 = t470;
    *(uint64_t*)0x7fff001fef38 = v7314;

    // 0x14141413e: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t471;
    *(uint8_t*)0x7fff001fef66 = t472;
    *(uint8_t*)0x7fff001fef65 = t473;
    *(uint8_t*)0x7fff001fef64 = t474;
    *(uint8_t*)0x7fff001fef63 = t475;
    *(uint8_t*)0x7fff001fef62 = t476;
    *(uint8_t*)0x7fff001fef61 = t477;
    *(uint64_t*)0x7fff001fef60 = v7349;

    // 0x14141415d: mov qword ptr [r11 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t478;
    *(uint8_t*)0x7fff001fef96 = t479;
    *(uint8_t*)0x7fff001fef95 = t480;
    *(uint8_t*)0x7fff001fef94 = t481;
    *(uint8_t*)0x7fff001fef93 = t482;
    *(uint8_t*)0x7fff001fef92 = t483;
    *(uint8_t*)0x7fff001fef91 = t484;
    *(uint64_t*)0x7fff001fef90 = v7384;

    // 0x141414172: mov qword ptr [r11 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t485;
    *(uint8_t*)0x7fff001fef9e = t486;
    *(uint8_t*)0x7fff001fef9d = t487;
    *(uint8_t*)0x7fff001fef9c = t488;
    *(uint8_t*)0x7fff001fef9b = t489;
    *(uint8_t*)0x7fff001fef9a = t490;
    *(uint8_t*)0x7fff001fef99 = t491;
    *(uint64_t*)0x7fff001fef98 = v7417;

    // 0x141414299: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t492;
    *(uint8_t*)0x7fff001fefb6 = t493;
    *(uint8_t*)0x7fff001fefb5 = t494;
    *(uint8_t*)0x7fff001fefb4 = t495;
    *(uint8_t*)0x7fff001fefb3 = t496;
    *(uint8_t*)0x7fff001fefb2 = t497;
    *(uint8_t*)0x7fff001fefb1 = t498;
    *(uint64_t*)0x7fff001fefb0 = v7751;

    // 0x1414142b1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xae;
    *(uint8_t*)0x7fff001fefde = 0x76;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0xe4;
    *(uint8_t*)0x7fff001fefdb = 0x74;
    *(uint8_t*)0x7fff001fefda = 0xc3;
    *(uint8_t*)0x7fff001fefd9 = 0x2f;
    *(uint64_t*)0x7fff001fefd8 = v7782;

    // 0x1414142d4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc3;
    *(uint8_t*)0x7fff001fefe6 = 0xa6;
    *(uint8_t*)0x7fff001fefe5 = 0xf3;
    *(uint8_t*)0x7fff001fefe4 = 0x21;
    *(uint8_t*)0x7fff001fefe3 = 0xbb;
    *(uint8_t*)0x7fff001fefe2 = 0x8e;
    *(uint8_t*)0x7fff001fefe1 = 0x9b;
    *(uint64_t*)0x7fff001fefe0 = v7812;

    // 0x141414316: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x44;
    *(uint8_t*)0x7fff001fefe9 = 0x86;
    *(uint64_t*)0x7fff001fefe8 = v7867;

    // 0x140466ed9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x140466ede;

    // 0x140466ee6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x6e;
    *(uint64_t*)0x7fff001feff8 = 0x140466eea;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t499;
    *(uint8_t*)0x600000000400 = t499;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t500;
    *(uint8_t*)0x600000000400 = t500;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t501;
    *(uint8_t*)0x600000000400 = t501;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t502;
    *(uint8_t*)0x600000000400 = t502;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t503;
    *(uint8_t*)0x600000000400 = t503;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t504;
    *(uint8_t*)0x600000000400 = t504;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t505;
    *(uint8_t*)0x600000000400 = t505;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t506;
    *(uint8_t*)0x600000000400 = t506;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t507;
    *(uint8_t*)0x600000000400 = t507;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t508;
    *(uint8_t*)0x600000000400 = t508;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t509;
    *(uint8_t*)0x600000000400 = t509;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t510;
    *(uint8_t*)0x600000000400 = t510;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t511;
    *(uint8_t*)0x600000000400 = t511;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t512;
    *(uint8_t*)0x600000000400 = t512;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t513;
    *(uint8_t*)0x600000000400 = t513;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t514;
    *(uint8_t*)0x600000000400 = t514;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t515;
    *(uint8_t*)0x600000000400 = t515;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t516;
    *(uint8_t*)0x600000000400 = t516;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t517;
    *(uint8_t*)0x600000000400 = t517;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t518;
    *(uint8_t*)0x600000000400 = t518;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t519;
    *(uint8_t*)0x600000000400 = t519;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t520;
    *(uint8_t*)0x600000000400 = t520;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t521;
    *(uint8_t*)0x600000000400 = t521;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t522;
    *(uint8_t*)0x600000000400 = t522;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t523;
    *(uint8_t*)0x600000000400 = t523;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t524;
    *(uint8_t*)0x600000000400 = t524;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t525;
    *(uint8_t*)0x600000000400 = t525;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t526;
    *(uint8_t*)0x600000000400 = t526;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t527;
    *(uint8_t*)0x600000000400 = t527;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t528;
    *(uint8_t*)0x600000000400 = t528;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t529;
    *(uint8_t*)0x600000000400 = t529;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t530;
    *(uint8_t*)0x600000000400 = t530;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t531;
    *(uint8_t*)0x600000000400 = t531;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t532;
    *(uint8_t*)0x600000000400 = t532;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t533;
    *(uint8_t*)0x600000000400 = t533;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t534;
    *(uint8_t*)0x600000000400 = t534;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t535;
    *(uint8_t*)0x600000000400 = t535;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t536;
    *(uint8_t*)0x600000000400 = t536;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t537;
    *(uint8_t*)0x600000000400 = t537;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t538;
    *(uint8_t*)0x600000000400 = t538;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t539;
    *(uint8_t*)0x600000000400 = t539;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t540;
    *(uint8_t*)0x600000000400 = t540;
```
