# Devirtualized pseudocode — chain bdll_1803d3378

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d3378` |
| seed | `0x570859439d865ce3` |
| insns_emulated | `4000` |
| expected_insns | `4094` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x44e9da344ff8a346` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2073 |
| raw mem_writes | 5263 |
| stmts after lifting | 4024 |
| constant-only writes before fold | 2172 |
| constant-only writes after fold  | 2172 |
| byte-stores coalesced | 185 |
| stmts killed by DCE | 1554 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0x44e9da344ff89606
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x44e9da344ff8a348
```

## CSE common sub-expressions

```
    t1 = (v5172 * v5180)
    t2 = (v5182 & v5196)
    t3 = (v5186 & v5196)
    t4 = (v5194 >> 0x29)
    t5 = zext<?>(v5280)
    t6 = zext<?>(v5299)
    t7 = (v5317 + v5180)
    t8 = (v5319 + v5310)
    t9 = (v5281 << 0x29)
   t10 = (v5335 | v5205)
   t11 = zext<?>(v5349)
   t12 = zext<?>(v5357)
   t13 = zext<?>(v5365)
   t14 = (v5327 >> 0x3f)
   t15 = zext<?>(v5380)
   t16 = concat(extract<63:8>(v5381), (extract<7:0>(v5373) & extract<7:0>(v5365)))
   t17 = (v5392 ^ v5390)
   t18 = (v5394 * v5390)
   t19 = (v5405 >> 0x3c)
   t20 = (v5414 >> 0x20)
   t21 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
   t22 = concat(extract<63:8>(v5381), ((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365)))
   t23 = (v5423 ^ v5401)
   t24 = (v5437 * v5390)
   t25 = (v5450 ^ v5448)
   t26 = (v5452 * v5448)
   t27 = (v5463 >> 0x3c)
   t28 = (v5472 >> 0x20)
   t29 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
   t30 = (v5481 ^ v5459)
   t31 = (v5488 * v5448)
   t32 = (v5495 ^ v5444)
   t33 = (v5506 ^ v5499)
   t34 = (v5517 ^ v5515)
   t35 = (v5519 * v5515)
   t36 = (v5530 >> 0x3c)
   t37 = (v5539 >> 0x20)
   t38 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
   t39 = (v5548 ^ v5526)
   t40 = (v5555 * v5515)
   t41 = (v5562 ^ v5444)
   t42 = (v5573 ^ v5566)
   t43 = (v5342 ^ v5582)
   t44 = (v5584 * v5582)
   t45 = (v5595 >> 0x3c)
   t46 = (v5604 >> 0x20)
   t47 = (v5606 >> (zext<64>(extract<7:0>(v5597)) & 0x3f))
   t48 = (v5575 | v5508)
   t49 = (v5613 ^ v5591)
   t50 = (v5627 * v5582)
   t51 = (v5634 ^ v5444)
   t52 = (v5645 ^ v5638)
   t53 = (v5647 | v5620)
   t54 = concat(extract<63:8>(v5381), ~(((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365))))
   t55 = concat(extract<63:8>(v5654), ((v5659 == 0) ? 0x1 : 0x0))
   t56 = concat(extract<63:8>(v5654), (((v5659 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365)))))
   t57 = concat(extract<63:8>(v5373), (extract<7:0>(v5373) & (((v5659 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365))))))
   t58 = concat(extract<63:8>(v5373), ((extract<7:0>(v5373) & (((v5659 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365))))) ^ (((v5659 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365))))))
   t59 = zext<?>(v5687)
   t60 = (v5151 * v5688)
   t61 = (v5705 + v5701)
   t62 = (v5707 + v5723)
   t63 = (v5880 - v5739)
   t64 = (v5896 + v5739)
   t65 = (v6986 * v7002)
   t66 = (v7004 + v6967)
   t67 = (v7016 + v7008)
   t68 = (v7018 + v7028)
   t69 = (v7169 - v7067)
   t70 = (v7067 + v6994)
   t71 = concat(0x0, (0x1 & v3371))
   t72 = zext<?>(v7564)
   t73 = (v7555 * v7565)
   t74 = (v7582 - v7578)
   t75 = (v7592 + v7584)
   t76 = concat(extract<63:8>(v7611), v5686)
   t77 = zext<?>(v7620)
   t78 = zext<?>(v7623)
   t79 = (v7594 * v7624)
   t80 = (v7584 - v7642)
   t81 = (v7654 + v7646)
   t82 = (v8078 - v7578)
   t83 = (v8086 - v7642)
   t84 = (v8112 + v8104)
   t85 = (v8130 + v7578)
   t86 = (v8138 + v7642)
   t87 = (v8162 + v8154)
   t88 = (v8206 - v8204)
   t89 = (v8788 | v7565)
   t90 = (v8806 | v8813)
   t91 = (v8780 * v8815)
   t92 = (v8847 & v8849)
   t93 = (v8851 + v8851)
   t94 = (v8845 + v8849)
   t95 = (v8866 - v8858)
   t96 = (v8878 >> 0x22)
   t97 = (v8887 >> 0x22)
   t98 = zext<?>(v8896)
   t99 = (v8904 & v8331)
  t100 = (v8868 & v8331)
  t101 = (v8920 >> 0x23)
  t102 = (v8929 >> 0x23)
  t103 = zext<?>(v8946)
  t104 = (v8870 & v8331)
  t105 = zext<?>(v8970)
  t106 = (v8971 << 0x23)
  t107 = (v8979 | v8955)
  t108 = (v8993 - v8986)
  t109 = (v8995 * v8815)
  t110 = (v9003 + v8986)
  t111 = (v9125 - v9078)
  t112 = (v9135 * v8815)
  t113 = (v9151 + v9143)
  t114 = -(v9178)
  t115 = (v9180 * v8790)
  t116 = (v9194 * v9192)
  t117 = (v9196 - v9188)
  t118 = (v9192 + v9200)
  t119 = (v9208 + 0x1)
  t120 = (v9216 * v8813)
  t121 = (v9225 + v9188)
  t122 = (v9178 + v9229)
  t123 = -(v9229)
  t124 = -(v9280)
  t125 = (v9417 * v8815)
  t126 = zext<?>(v9452)
  t127 = concat(extract<63:8>(v9453), ~(extract<7:0>(v8845)))
  t128 = concat(0xfca7e6, (0xa4 & ~(extract<7:0>(v8845))))
  t129 = zext<?>(v9491)
  t130 = zext<?>(v9494)
  t131 = zext<?>(v9502)
  t132 = (v9503 * v9482)
  t133 = (v9516 - v9510)
  t134 = zext<?>(v9602)
  t135 = zext<?>(v9605)
  t136 = zext<?>(v9613)
  t137 = zext<?>(v9616)
  t138 = zext<?>(v9624)
  t139 = zext<?>(v9627)
  t140 = concat(extract<63:16>(v9628), (extract<15:0>(v9627) + zext<?>(v9637)))
  t141 = zext<?>(v9651)
  t142 = zext<?>(v9659)
  t143 = (v9667 * v9660)
  t144 = (v9669 - v8849)
  t145 = (v9683 + v8849)
  t146 = (v9695 * v9660)
  t147 = (v9701 * v9660)
  t148 = (v9697 - v9687)
  t149 = (v9707 * v9715)
  t150 = (v9703 - v9687)
  t151 = (v9729 - v9687)
  t152 = (v9687 + v9717)
  t153 = (v9721 - v9717)
  t154 = (v9731 - v9717)
  t155 = (v9747 * v9223)
  t156 = (v9739 + v9763)
  t157 = (v9755 - v9763)
  t158 = (v9808 - v9810)
  t159 = (v10148 * v10152)
  t160 = (v10158 * v10154)
  t161 = (v10160 + v10152)
  t162 = (v10172 - v10152)
  t163 = (v10182 * v10154)
  t164 = (v10184 + v10174)
  t165 = (v10324 * v10033)
  t166 = (v10316 + v10332)
  t167 = (v10344 - v10336)
  t168 = (v10332 + v10320)
  t169 = (v10346 * v10150)
  t170 = -(v10354)
  t171 = (v10368 - v10362)
  t172 = (v10386 + v10384)
  t173 = (v10354 + v10362)
  t174 = (v10404 + v10396)
  t175 = (v10464 * v10033)
  t176 = (v10456 + v10466)
  t177 = (v10478 * v10033)
  t178 = (v10480 + v10306)
  t179 = (v10492 + v10484)
  t180 = (v10626 * v10033)
  t181 = (v10616 - v10634)
  t182 = (v10646 + v10638)
  t183 = (v10648 * v10150)
  t184 = (v10638 - v10656)
  t185 = (v10670 + v10668)
  t186 = (v10692 + v10634)
  t187 = (v10700 + v8196)
  t188 = (v10708 + v10656)
  t189 = (v10724 + v10716)
  t190 = (v10783 ^ v10781)
  t191 = concat(0x0, (((~(v10803) & ~(v10807)) == 1) ? 0x1 : 0x0))
  t192 = (v10828 - v10785)
  t193 = (v10855 + v10847)
  t194 = (v10857 * v10811)
  t195 = (v10785 + v10813)
  t196 = (v10869 + v10865)
  t197 = (v10887 ^ v10885)
  t198 = (v10889 * v10885)
  t199 = (v10900 >> 0x3c)
  t200 = (v10909 >> 0x20)
  t201 = (v10911 >> (zext<64>(extract<7:0>(v10902)) & 0x3f))
  t202 = (v10918 ^ v10896)
  t203 = (v10936 ^ v10934)
  t204 = (v10938 * v10934)
  t205 = (v10949 >> 0x3c)
  t206 = (v10958 >> 0x20)
  t207 = (v10960 >> (zext<64>(extract<7:0>(v10951)) & 0x3f))
  t208 = (v10932 * v10885)
  t209 = (v10967 ^ v10945)
  t210 = (v10978 * v10934)
  t211 = (v10985 ^ v10974)
  t212 = (v10998 ^ v10996)
  t213 = (v11011 * v10996)
  t214 = (v11022 >> 0x3c)
  t215 = (v11031 >> 0x20)
  t216 = (v11033 >> (zext<64>(extract<7:0>(v11024)) & 0x3f))
  t217 = (v11047 ^ v10989)
  t218 = (v11040 ^ v11018)
  t219 = (v11056 * v10996)
  t220 = (v11063 ^ v10974)
  t221 = (v11085 ^ v11067)
  t222 = (v11087 | v11049)
  t223 = (v11103 ^ v11101)
  t224 = (v11105 * v11101)
  t225 = (v11116 >> 0x3c)
  t226 = (v11125 >> 0x20)
  t227 = (v11127 >> (zext<64>(extract<7:0>(v11118)) & 0x3f))
  t228 = (v11134 ^ v11112)
  t229 = zext<?>(v11148)
  t230 = zext<?>(v11162)
  t231 = (v11141 * v11101)
  t232 = (v11181 ^ v10974)
  t233 = (v11192 ^ v11185)
  t234 = (v11194 | v11094)
  t235 = concat(0x0, ((v11206 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v11214)
  t237 = concat(0xa15e22c444a6a7, (((~(v11237) & ~(v11241)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v11458)
  t239 = concat(extract<63:8>(v11459), (extract<7:0>(v11243) & (((~(v11237) & ~(v11241)) == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, (((~(v11587) & ~(v11591)) == 1) ? 0x1 : 0x0))
  t241 = (v11612 ^ v11610)
  t242 = (v11614 * v11610)
  t243 = (v11625 >> 0x3c)
  t244 = (v11634 >> 0x20)
  t245 = (v11636 >> (zext<64>(extract<7:0>(v11627)) & 0x3f))
  t246 = (v11652 ^ v11650)
  t247 = (v11654 * v11650)
  t248 = (v11665 >> 0x3c)
  t249 = (v11674 >> 0x20)
  t250 = (v11676 >> (zext<64>(extract<7:0>(v11667)) & 0x3f))
  t251 = (v11643 ^ v11621)
  t252 = (v11690 * v11610)
  t253 = (v11683 ^ v11661)
  t254 = (v11701 * v11650)
  t255 = (v11697 ^ v11708)
  t256 = (v11719 ^ v11712)
  t257 = (v11741 ^ v11728)
  t258 = (v11743 * v11728)
  t259 = (v11754 >> 0x3c)
  t260 = (v11763 >> 0x20)
  t261 = (v11765 >> (zext<64>(extract<7:0>(v11756)) & 0x3f))
  t262 = (v11772 ^ v11750)
  t263 = (v11779 * v11728)
  t264 = (v11786 ^ v11708)
  t265 = (v11797 ^ v11790)
  t266 = zext<?>(v11806)
  t267 = zext<?>(v11809)
  t268 = (v11799 | v11721)
  t269 = concat(extract<63:8>(v11721), ((v11822 == 1) ? 0x1 : 0x0))
  t270 = (v11608 ^ v11826)
  t271 = (v11828 * v11826)
  t272 = (v11839 >> 0x3c)
  t273 = (v11848 >> 0x20)
  t274 = (v11850 >> (zext<64>(extract<7:0>(v11841)) & 0x3f))
  t275 = (v11857 ^ v11835)
  t276 = (v11864 * v11826)
  t277 = concat(0x0, ((((~(v11587) & ~(v11591)) == 1) ? 0x1 : 0x0) & ((v11822 == 1) ? 0x1 : 0x0)))
  t278 = (v11871 ^ v11708)
  t279 = concat(0x0, ((v11897 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v11904)
  t281 = zext<?>(v11907)
  t282 = zext<?>(v11929)
  t283 = zext<?>(v11944)
  t284 = (v11958 | v11960)
  t285 = (v11962 | v11930)
  t286 = (v11969 | v11215)
  t287 = (v11994 | v11976)
  t288 = (v12019 * v12001)
  t289 = (v12025 + v12021)
  t290 = (v12027 * v9787)
  t291 = zext<?>(v12173)
  t292 = zext<?>(v12176)
  t293 = zext<?>(v12184)
  t294 = zext<?>(v12187)
  t295 = (v12195 >> 0x1d)
  t296 = zext<?>(v12204)
  t297 = zext<?>(v12207)
  t298 = zext<?>(v12223)
  t299 = (v12224 << 0x1d)
  t300 = (v12188 | v12234)
  t301 = zext<?>(v12248)
  t302 = (v12117 >> 0x3a)
  t303 = concat(extract<63:8>(v12256), (extract<7:0>(v12256) + zext<?>(v12265)))
  t304 = zext<?>(v12280)
  t305 = (v12281 << 0x3a)
  t306 = (v12241 & v12290)
  t307 = (v12292 | v12283)
  t308 = (v12306 - v12299)
  t309 = (v12308 * v12316)
  t310 = (v12335 ^ v12337)
  t311 = (v12346 - v12339)
  t312 = (v12356 + v12348)
  t313 = (v12358 * v12316)
  t314 = (v12339 + v10813)
  t315 = (v12370 + v12366)
  t316 = (v12738 ^ v12736)
  t317 = (v12740 * v12736)
  t318 = (v12751 >> 0x3c)
  t319 = (v12760 >> 0x20)
  t320 = (v12762 >> (zext<64>(extract<7:0>(v12753)) & 0x3f))
  t321 = (v12769 ^ v12747)
  t322 = (v12794 * v12736)
  t323 = (v12801 ^ v10974)
  t324 = (v12818 * v11960)
  t325 = (v12805 - v12830)
  t326 = (v12846 + v12838)
  t327 = (v12848 * v12856)
  t328 = concat(0x0, ((v12875 == 1) ? 0x1 : 0x0))
  t329 = (v12858 + v12830)
  t330 = (v12971 - v12894)
  t331 = (v12973 * v12981)
  t332 = (v12987 - v12894)
  t333 = (v12989 - v12983)
  t334 = (v13009 ^ v13005)
  t335 = (v13011 * v13005)
  t336 = (v13022 >> 0x3c)
  t337 = (v13031 >> 0x20)
  t338 = (v13033 >> (zext<64>(extract<7:0>(v13024)) & 0x3f))
  t339 = (v13047 + v12997)
  t340 = (v13040 ^ v13018)
  t341 = (v13057 * v13005)
  t342 = (v13064 ^ v11708)
  t343 = (v13081 + v12894)
  t344 = (v13068 - v12894)
  t345 = (v13091 - v12983)
  t346 = (v13115 - v13083)
  t347 = (v13117 * v13125)
  t348 = (v13107 - v13127)
  t349 = (v13139 + v13131)
  t350 = (v13083 + v12052)
  t351 = (v13149 + v13127)
  t352 = (v13165 + v13157)
  t353 = (v13141 * v13175)
  t354 = (v13167 + v13177)
  t355 = (v13200 ^ v12871)
  t356 = (v13211 - v13204)
  t357 = (v13221 + v13213)
  t358 = (v13231 + v13204)
  t359 = (v13223 * v13245)
  t360 = (v13233 + v13263)
  t361 = (v13296 | v11163)
  t362 = (v13305 * v13288)
  t363 = (v13318 - v13312)
  t364 = (v13316 - v13312)
  t365 = (v13328 * v12981)
  t366 = (v13326 + v13344)
  t367 = (v13336 - v13344)
  t368 = (v13364 | v13125)
  t369 = (v13356 * v13375)
  t370 = (v13393 + v13348)
  t371 = zext<?>(v13416)
  t372 = concat(extract<63:8>(v13417), ~(extract<7:0>(v13202)))
  t373 = zext<?>(v13422)
  t374 = zext<?>(v13425)
  t375 = (v13426 | v12881)
  t376 = (v13433 | v13125)
  t377 = (v13440 | v11976)
  t378 = (v13456 - v13454)
  t379 = (v13447 * v13458)
  t380 = (v13470 - v13472)
  t381 = (v13474 * v13366)
  t382 = (v13486 + v13472)
  t383 = (v13466 + v13454)
  t384 = (v14153 * v14161)
  t385 = (v14163 + v14144)
  t386 = (v14186 ^ v11243)
  t387 = (v14195 - v14188)
  t388 = (v14205 + v14197)
  t389 = (v14207 * v14161)
  t390 = (v14219 + v14188)
  t391 = (v14221 + v14215)
  t392 = (v14258 + v12052)
  t393 = (v14317 * v11163)
  t394 = -(v14325)
  t395 = (v14337 + v14329)
  t396 = (v14339 * v11215)
  t397 = (v14329 - v14347)
  t398 = (v14359 + v14351)
  t399 = (v14361 * v11945)
  t400 = (v14351 - v14369)
  t401 = (v14381 + v14373)
  t402 = (v14403 + v14395)
  t403 = (v14405 * v13366)
  t404 = (v14325 + v14301)
  t405 = (v14417 + v14347)
  t406 = (v14425 + v14369)
  t407 = (v14441 + v14413)
  t408 = (v14457 + v14449)
  t409 = (v14459 + v13991)
  t410 = extract<63:56>(v2059)
  t411 = extract<55:48>(v2059)
  t412 = extract<47:40>(v2059)
  t413 = extract<39:32>(v2059)
  t414 = extract<31:24>(v2059)
  t415 = extract<23:16>(v2059)
  t416 = extract<15:8>(v2059)
  t417 = extract<63:56>(v2050)
  t418 = extract<55:48>(v2050)
  t419 = extract<47:40>(v2050)
  t420 = extract<39:32>(v2050)
  t421 = extract<31:24>(v2050)
  t422 = extract<23:16>(v2050)
  t423 = extract<15:8>(v2050)
  t424 = extract<63:56>(v2056)
  t425 = extract<55:48>(v2056)
  t426 = extract<47:40>(v2056)
  t427 = extract<39:32>(v2056)
  t428 = extract<31:24>(v2056)
  t429 = extract<23:16>(v2056)
  t430 = extract<15:8>(v2056)
  t431 = extract<63:56>(v2048)
  t432 = extract<55:48>(v2048)
  t433 = extract<47:40>(v2048)
  t434 = extract<39:32>(v2048)
  t435 = extract<31:24>(v2048)
  t436 = extract<23:16>(v2048)
  t437 = extract<15:8>(v2048)
  t438 = extract<63:56>(v2049)
  t439 = extract<55:48>(v2049)
  t440 = extract<47:40>(v2049)
  t441 = extract<39:32>(v2049)
  t442 = extract<31:24>(v2049)
  t443 = extract<23:16>(v2049)
  t444 = extract<15:8>(v2049)
  t445 = extract<63:56>(v2055)
  t446 = extract<55:48>(v2055)
  t447 = extract<47:40>(v2055)
  t448 = extract<39:32>(v2055)
  t449 = extract<31:24>(v2055)
  t450 = extract<23:16>(v2055)
  t451 = extract<15:8>(v2055)
  t452 = extract<63:56>(v2054)
  t453 = extract<55:48>(v2054)
  t454 = extract<47:40>(v2054)
  t455 = extract<39:32>(v2054)
  t456 = extract<31:24>(v2054)
  t457 = extract<23:16>(v2054)
  t458 = extract<15:8>(v2054)
  t459 = extract<63:56>(v2051)
  t460 = extract<55:48>(v2051)
  t461 = extract<47:40>(v2051)
  t462 = extract<39:32>(v2051)
  t463 = extract<31:24>(v2051)
  t464 = extract<23:16>(v2051)
  t465 = extract<15:8>(v2051)
  t466 = extract<63:56>(v2247)
  t467 = extract<55:48>(v2247)
  t468 = extract<47:40>(v2247)
  t469 = extract<39:32>(v2247)
  t470 = extract<31:24>(v2247)
  t471 = extract<23:16>(v2247)
  t472 = extract<15:8>(v2247)
  t473 = extract<63:56>(v2058)
  t474 = extract<55:48>(v2058)
  t475 = extract<47:40>(v2058)
  t476 = extract<39:32>(v2058)
  t477 = extract<31:24>(v2058)
  t478 = extract<23:16>(v2058)
  t479 = extract<15:8>(v2058)
  t480 = extract<63:56>(v2053)
  t481 = extract<55:48>(v2053)
  t482 = extract<47:40>(v2053)
  t483 = extract<39:32>(v2053)
  t484 = extract<31:24>(v2053)
  t485 = extract<23:16>(v2053)
  t486 = extract<15:8>(v2053)
  t487 = extract<63:56>(v2057)
  t488 = extract<55:48>(v2057)
  t489 = extract<47:40>(v2057)
  t490 = extract<39:32>(v2057)
  t491 = extract<31:24>(v2057)
  t492 = extract<23:16>(v2057)
  t493 = extract<15:8>(v2057)
  t494 = extract<63:56>(v3166)
  t495 = extract<55:48>(v3166)
  t496 = extract<47:40>(v3166)
  t497 = extract<39:32>(v3166)
  t498 = extract<31:24>(v3166)
  t499 = extract<23:16>(v3166)
  t500 = extract<15:8>(v3166)
  t501 = extract<63:56>(v3179)
  t502 = extract<55:48>(v3179)
  t503 = extract<47:40>(v3179)
  t504 = extract<39:32>(v3179)
  t505 = extract<31:24>(v3179)
  t506 = extract<23:16>(v3179)
  t507 = extract<15:8>(v3179)
  t508 = extract<63:56>(v3205)
  t509 = extract<55:48>(v3205)
  t510 = extract<47:40>(v3205)
  t511 = extract<39:32>(v3205)
  t512 = extract<31:24>(v3205)
  t513 = extract<23:16>(v3205)
  t514 = extract<15:8>(v3205)
  t515 = extract<63:56>(v3218)
  t516 = extract<55:48>(v3218)
  t517 = extract<47:40>(v3218)
  t518 = extract<39:32>(v3218)
  t519 = extract<31:24>(v3218)
  t520 = extract<23:16>(v3218)
  t521 = extract<15:8>(v3218)
  t522 = extract<63:56>(v3231)
  t523 = extract<55:48>(v3231)
  t524 = extract<47:40>(v3231)
  t525 = extract<39:32>(v3231)
  t526 = extract<31:24>(v3231)
  t527 = extract<23:16>(v3231)
  t528 = extract<15:8>(v3231)
  t529 = extract<63:56>(v3244)
  t530 = extract<55:48>(v3244)
  t531 = extract<47:40>(v3244)
  t532 = extract<39:32>(v3244)
  t533 = extract<31:24>(v3244)
  t534 = extract<23:16>(v3244)
  t535 = extract<15:8>(v3244)
  t536 = extract<63:56>(v3257)
  t537 = extract<55:48>(v3257)
  t538 = extract<47:40>(v3257)
  t539 = extract<39:32>(v3257)
  t540 = extract<31:24>(v3257)
  t541 = extract<23:16>(v3257)
  t542 = extract<15:8>(v3257)
  t543 = extract<63:56>(v3270)
  t544 = extract<55:48>(v3270)
  t545 = extract<47:40>(v3270)
  t546 = extract<39:32>(v3270)
  t547 = extract<31:24>(v3270)
  t548 = extract<23:16>(v3270)
  t549 = extract<15:8>(v3270)
  t550 = extract<63:56>(v3296)
  t551 = extract<55:48>(v3296)
  t552 = extract<47:40>(v3296)
  t553 = extract<39:32>(v3296)
  t554 = extract<31:24>(v3296)
  t555 = extract<23:16>(v3296)
  t556 = extract<15:8>(v3296)
  t557 = extract<63:56>(v3309)
  t558 = extract<55:48>(v3309)
  t559 = extract<47:40>(v3309)
  t560 = extract<39:32>(v3309)
  t561 = extract<31:24>(v3309)
  t562 = extract<23:16>(v3309)
  t563 = extract<15:8>(v3309)
  t564 = extract<63:56>(v3361)
  t565 = extract<55:48>(v3361)
  t566 = extract<47:40>(v3361)
  t567 = extract<39:32>(v3361)
  t568 = extract<31:24>(v3361)
  t569 = extract<23:16>(v3361)
  t570 = extract<15:8>(v3361)
  t571 = (v5205 - v5198)
  t572 = (extract<31:0>(v5265) + zext<?>(v5274))
  t573 = (v5205 - 0x1)
  t574 = (v5280 - (0xffffffff + zext<?>(v5291)))
  t575 = (v5299 - 0x1)
  t576 = (v5349 >> 0x16)
  t577 = (v5357 & 0x1)
  t578 = extract<31:0>(v5373)
  t579 = ((extract<7:0>(v5373) & (((v5659 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365))))) ^ (((v5659 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5373) & extract<7:0>(v5365)) ^ extract<7:0>(v5365)))))
  t580 = zext<?>(v5686)
  t581 = extract<63:56>(v5688)
  t582 = extract<55:48>(v5688)
  t583 = extract<47:40>(v5688)
  t584 = extract<39:32>(v5688)
  t585 = extract<31:24>(v5687)
  t586 = extract<23:16>(v5687)
  t587 = extract<15:8>(v5687)
  t588 = (0x1 & v3371)
  t589 = zext<?>(v7563)
  t590 = extract<63:56>(v7565)
  t591 = extract<55:48>(v7565)
  t592 = extract<47:40>(v7565)
  t593 = extract<39:32>(v7565)
  t594 = extract<31:24>(v7564)
  t595 = extract<23:16>(v7564)
  t596 = extract<15:8>(v7564)
  t597 = (v7620 & 0x1)
  t598 = extract<63:56>(v7624)
  t599 = extract<55:48>(v7624)
  t600 = extract<47:40>(v7624)
  t601 = extract<39:32>(v7624)
  t602 = extract<31:24>(v7623)
  t603 = extract<23:16>(v7623)
  t604 = extract<15:8>(v7623)
  t605 = extract<63:56>(v8196)
  t606 = extract<55:48>(v8196)
  t607 = extract<47:40>(v8196)
  t608 = extract<39:32>(v8196)
  t609 = extract<31:24>(v8196)
  t610 = extract<23:16>(v8196)
  t611 = extract<15:8>(v8196)
  t612 = extract<63:56>(v8238)
  t613 = extract<55:48>(v8238)
  t614 = extract<47:40>(v8238)
  t615 = extract<39:32>(v8238)
  t616 = extract<31:24>(v8238)
  t617 = extract<23:16>(v8238)
  t618 = extract<15:8>(v8238)
  t619 = extract<63:56>(v8826)
  t620 = extract<55:48>(v8826)
  t621 = extract<47:40>(v8826)
  t622 = extract<39:32>(v8826)
  t623 = extract<31:24>(v8826)
  t624 = extract<23:16>(v8826)
  t625 = extract<15:8>(v8826)
  t626 = (extract<31:0>(v8889) & extract<31:0>(v8880))
  t627 = (v8913 - v8906)
  t628 = ((extract<31:0>(v8931) + extract<31:0>(v8922)) + zext<?>(v8940))
  t629 = (v8913 - v8955)
  t630 = (v8946 - (v8896 + zext<?>(v8964)))
  t631 = extract<63:56>(v9007)
  t632 = extract<55:48>(v9007)
  t633 = extract<47:40>(v9007)
  t634 = extract<39:32>(v9007)
  t635 = extract<31:24>(v9007)
  t636 = extract<23:16>(v9007)
  t637 = extract<15:8>(v9007)
  t638 = extract<63:56>(v9155)
  t639 = extract<55:48>(v9155)
  t640 = extract<47:40>(v9155)
  t641 = extract<39:32>(v9155)
  t642 = extract<31:24>(v9155)
  t643 = extract<23:16>(v9155)
  t644 = extract<15:8>(v9155)
  t645 = extract<63:56>(v9259)
  t646 = extract<55:48>(v9259)
  t647 = extract<47:40>(v9259)
  t648 = extract<39:32>(v9259)
  t649 = extract<31:24>(v9259)
  t650 = extract<23:16>(v9259)
  t651 = extract<15:8>(v9259)
  t652 = extract<63:56>(v9294)
  t653 = extract<55:48>(v9294)
  t654 = extract<47:40>(v9294)
  t655 = extract<39:32>(v9294)
  t656 = extract<31:24>(v9294)
  t657 = extract<23:16>(v9294)
  t658 = extract<15:8>(v9294)
  t659 = extract<63:56>(v9429)
  t660 = extract<55:48>(v9429)
  t661 = extract<47:40>(v9429)
  t662 = extract<39:32>(v9429)
  t663 = extract<31:24>(v9429)
  t664 = extract<23:16>(v9429)
  t665 = extract<15:8>(v9429)
  t666 = extract<31:0>(v8845)
  t667 = (0xa4 & ~(extract<7:0>(v8845)))
  t668 = zext<?>(v9490)
  t669 = (v9491 & 0x1)
  t670 = (v9494 | v7623)
  t671 = extract<63:56>(v9546)
  t672 = extract<55:48>(v9546)
  t673 = extract<47:40>(v9546)
  t674 = extract<39:32>(v9546)
  t675 = extract<31:24>(v9546)
  t676 = extract<23:16>(v9546)
  t677 = extract<15:8>(v9546)
  t678 = extract<31:0>(v8849)
  t679 = (v9602 & 0x1fffff)
  t680 = extract<31:0>((0x1 + v8849))
  t681 = (v9613 & 0x1fffff)
  t682 = (v9624 >> 0x15)
  t683 = (v9616 - v9605)
  t684 = (extract<31:0>(v9643) << 0x15)
  t685 = (v9651 | v9616)
  t686 = extract<63:56>(v9787)
  t687 = extract<55:48>(v9787)
  t688 = extract<47:40>(v9787)
  t689 = extract<39:32>(v9787)
  t690 = extract<31:24>(v9787)
  t691 = extract<23:16>(v9787)
  t692 = extract<15:8>(v9787)
  t693 = extract<63:56>(v9824)
  t694 = extract<55:48>(v9824)
  t695 = extract<47:40>(v9824)
  t696 = extract<39:32>(v9824)
  t697 = extract<31:24>(v9824)
  t698 = extract<23:16>(v9824)
  t699 = extract<15:8>(v9824)
  t700 = extract<63:56>(v10200)
  t701 = extract<55:48>(v10200)
  t702 = extract<47:40>(v10200)
  t703 = extract<39:32>(v10200)
  t704 = extract<31:24>(v10200)
  t705 = extract<23:16>(v10200)
  t706 = extract<15:8>(v10200)
  t707 = extract<63:56>(v10418)
  t708 = extract<55:48>(v10418)
  t709 = extract<47:40>(v10418)
  t710 = extract<39:32>(v10418)
  t711 = extract<31:24>(v10418)
  t712 = extract<23:16>(v10418)
  t713 = extract<15:8>(v10418)
  t714 = extract<63:56>(v10506)
  t715 = extract<55:48>(v10506)
  t716 = extract<47:40>(v10506)
  t717 = extract<39:32>(v10506)
  t718 = extract<31:24>(v10506)
  t719 = extract<23:16>(v10506)
  t720 = extract<15:8>(v10506)
  t721 = extract<63:56>(v10752)
  t722 = extract<55:48>(v10752)
  t723 = extract<47:40>(v10752)
  t724 = extract<39:32>(v10752)
  t725 = extract<31:24>(v10752)
  t726 = extract<23:16>(v10752)
  t727 = extract<15:8>(v10752)
  t728 = (v10781 - v10792)
  t729 = extract<63:56>(v10779)
  t730 = extract<55:48>(v10779)
  t731 = extract<47:40>(v10779)
  t732 = extract<39:32>(v10779)
  t733 = extract<31:24>(v10779)
  t734 = extract<23:16>(v10779)
  t735 = extract<15:8>(v10779)
  t736 = extract<63:56>(v10974)
  t737 = extract<55:48>(v10974)
  t738 = extract<47:40>(v10974)
  t739 = extract<39:32>(v10974)
  t740 = extract<31:24>(v10974)
  t741 = extract<23:16>(v10974)
  t742 = extract<15:8>(v10974)
  t743 = extract<31:0>(v10781)
  t744 = (v11148 & extract<31:0>(v10811))
  t745 = extract<63:56>(v11163)
  t746 = extract<55:48>(v11163)
  t747 = extract<47:40>(v11163)
  t748 = extract<39:32>(v11163)
  t749 = extract<31:24>(v11162)
  t750 = extract<23:16>(v11162)
  t751 = extract<15:8>(v11162)
  t752 = (extract<31:0>(v11212) & extract<31:0>(v10811))
  t753 = extract<63:56>(v11215)
  t754 = extract<55:48>(v11215)
  t755 = extract<47:40>(v11215)
  t756 = extract<39:32>(v11215)
  t757 = extract<31:24>(v11214)
  t758 = extract<23:16>(v11214)
  t759 = extract<15:8>(v11214)
  t760 = (v10781 - v11233)
  t761 = extract<31:0>(v11243)
  t762 = (v11243 - v11576)
  t763 = extract<63:56>(v11243)
  t764 = extract<55:48>(v11243)
  t765 = extract<47:40>(v11243)
  t766 = extract<39:32>(v11243)
  t767 = extract<31:24>(v11243)
  t768 = extract<23:16>(v11243)
  t769 = extract<15:8>(v11243)
  t770 = extract<63:56>(v11608)
  t771 = extract<55:48>(v11608)
  t772 = extract<47:40>(v11608)
  t773 = extract<39:32>(v11608)
  t774 = extract<31:24>(v11608)
  t775 = extract<23:16>(v11608)
  t776 = extract<15:8>(v11608)
  t777 = extract<31:0>(v11593)
  t778 = (v11806 & extract<31:0>(v11606))
  t779 = (v11882 - v11889)
  t780 = ((((~(v11587) & ~(v11591)) == 1) ? 0x1 : 0x0) & ((v11822 == 1) ? 0x1 : 0x0))
  t781 = zext<?>(v11903)
  t782 = (extract<31:0>(v11901) & v11904)
  t783 = extract<63:56>(v11908)
  t784 = extract<55:48>(v11908)
  t785 = extract<47:40>(v11908)
  t786 = extract<39:32>(v11908)
  t787 = extract<31:24>(v11907)
  t788 = extract<23:16>(v11907)
  t789 = extract<15:8>(v11907)
  t790 = extract<7:0>(v11809)
  t791 = zext<?>(v11928)
  t792 = extract<63:56>(v11930)
  t793 = extract<55:48>(v11930)
  t794 = extract<47:40>(v11930)
  t795 = extract<39:32>(v11930)
  t796 = extract<31:24>(v11929)
  t797 = extract<23:16>(v11929)
  t798 = extract<15:8>(v11929)
  t799 = (extract<7:0>(v11243) & (((~(v11237) & ~(v11241)) == 1) ? 0x1 : 0x0))
  t800 = zext<?>(v11943)
  t801 = extract<63:56>(v11945)
  t802 = extract<55:48>(v11945)
  t803 = extract<47:40>(v11945)
  t804 = extract<39:32>(v11945)
  t805 = extract<31:24>(v11944)
  t806 = extract<23:16>(v11944)
  t807 = extract<15:8>(v11944)
  t808 = extract<63:56>(v11976)
  t809 = extract<55:48>(v11976)
  t810 = extract<47:40>(v11976)
  t811 = extract<39:32>(v11976)
  t812 = extract<63:56>(v12001)
  t813 = extract<55:48>(v12001)
  t814 = extract<47:40>(v12001)
  t815 = extract<39:32>(v12001)
  t816 = extract<31:24>(v12001)
  t817 = extract<23:16>(v12001)
  t818 = extract<15:8>(v12001)
  t819 = extract<63:56>(v12037)
  t820 = extract<55:48>(v12037)
  t821 = extract<47:40>(v12037)
  t822 = extract<39:32>(v12037)
  t823 = extract<31:24>(v12037)
  t824 = extract<23:16>(v12037)
  t825 = extract<15:8>(v12037)
  t826 = extract<63:56>(v12052)
  t827 = extract<55:48>(v12052)
  t828 = extract<47:40>(v12052)
  t829 = extract<39:32>(v12052)
  t830 = extract<31:24>(v12052)
  t831 = extract<23:16>(v12052)
  t832 = extract<15:8>(v12052)
  t833 = extract<63:56>(v12078)
  t834 = extract<55:48>(v12078)
  t835 = extract<47:40>(v12078)
  t836 = extract<39:32>(v12078)
  t837 = extract<31:24>(v12078)
  t838 = extract<23:16>(v12078)
  t839 = extract<15:8>(v12078)
  t840 = extract<63:56>(v12091)
  t841 = extract<55:48>(v12091)
  t842 = extract<47:40>(v12091)
  t843 = extract<39:32>(v12091)
  t844 = extract<31:24>(v12091)
  t845 = extract<23:16>(v12091)
  t846 = extract<15:8>(v12091)
  t847 = extract<63:56>(v12104)
  t848 = extract<55:48>(v12104)
  t849 = extract<47:40>(v12104)
  t850 = extract<39:32>(v12104)
  t851 = extract<31:24>(v12104)
  t852 = extract<23:16>(v12104)
  t853 = extract<15:8>(v12104)
  t854 = extract<63:56>(v12132)
  t855 = extract<55:48>(v12132)
  t856 = extract<47:40>(v12132)
  t857 = extract<39:32>(v12132)
  t858 = extract<31:24>(v12132)
  t859 = extract<23:16>(v12132)
  t860 = extract<15:8>(v12132)
  t861 = extract<63:56>(v12145)
  t862 = extract<55:48>(v12145)
  t863 = extract<47:40>(v12145)
  t864 = extract<39:32>(v12145)
  t865 = extract<31:24>(v12145)
  t866 = extract<23:16>(v12145)
  t867 = extract<15:8>(v12145)
  t868 = extract<31:0>(v12117)
  t869 = (v12173 & 0x1fffffff)
  t870 = extract<31:0>((0x10 + v12117))
  t871 = (v12184 & 0x1fffffff)
  t872 = extract<31:0>(v12197)
  t873 = (v12204 & 0x1fffffff)
  t874 = (v12187 - v12176)
  t875 = (extract<31:0>(v12197) + zext<?>(v12217))
  t876 = (v12223 & 0x1fffffff)
  t877 = (v12248 - v12207)
  t878 = (extract<7:0>(v12256) + zext<?>(v12265))
  t879 = zext<?>(v12279)
  t880 = (v12337 - v12862)
  t881 = extract<63:56>(v13181)
  t882 = extract<55:48>(v13181)
  t883 = extract<47:40>(v13181)
  t884 = extract<39:32>(v13181)
  t885 = extract<31:24>(v13181)
  t886 = extract<23:16>(v13181)
  t887 = extract<15:8>(v13181)
  t888 = extract<63:56>(v13245)
  t889 = extract<55:48>(v13245)
  t890 = extract<47:40>(v13245)
  t891 = extract<39:32>(v13245)
  t892 = extract<31:24>(v13245)
  t893 = extract<23:16>(v13245)
  t894 = extract<15:8>(v13245)
  t895 = extract<63:56>(v13267)
  t896 = extract<55:48>(v13267)
  t897 = extract<47:40>(v13267)
  t898 = extract<39:32>(v13267)
  t899 = extract<31:24>(v13267)
  t900 = extract<23:16>(v13267)
  t901 = extract<15:8>(v13267)
  t902 = extract<63:56>(v13366)
  t903 = extract<55:48>(v13366)
  t904 = extract<47:40>(v13366)
  t905 = extract<39:32>(v13366)
  t906 = extract<31:24>(v13366)
  t907 = extract<23:16>(v13366)
  t908 = extract<15:8>(v13366)
  t909 = extract<63:56>(v13397)
  t910 = extract<55:48>(v13397)
  t911 = extract<47:40>(v13397)
  t912 = extract<39:32>(v13397)
  t913 = extract<31:24>(v13397)
  t914 = extract<23:16>(v13397)
  t915 = extract<15:8>(v13397)
  t916 = extract<31:0>(v13202)
  t917 = ~(extract<7:0>(v13202))
  t918 = zext<?>(v13421)
  t919 = (v13422 & 0x1)
  t920 = extract<63:56>(v13519)
  t921 = extract<55:48>(v13519)
  t922 = extract<47:40>(v13519)
  t923 = extract<39:32>(v13519)
  t924 = extract<31:24>(v13519)
  t925 = extract<23:16>(v13519)
  t926 = extract<15:8>(v13519)
  t927 = extract<63:56>(v13991)
  t928 = extract<55:48>(v13991)
  t929 = extract<47:40>(v13991)
  t930 = extract<39:32>(v13991)
  t931 = extract<31:24>(v13991)
  t932 = extract<23:16>(v13991)
  t933 = extract<15:8>(v13991)
  t934 = extract<63:56>(v14004)
  t935 = extract<55:48>(v14004)
  t936 = extract<47:40>(v14004)
  t937 = extract<39:32>(v14004)
  t938 = extract<31:24>(v14004)
  t939 = extract<23:16>(v14004)
  t940 = extract<15:8>(v14004)
  t941 = extract<63:56>(v14017)
  t942 = extract<55:48>(v14017)
  t943 = extract<47:40>(v14017)
  t944 = extract<39:32>(v14017)
  t945 = extract<31:24>(v14017)
  t946 = extract<23:16>(v14017)
  t947 = extract<15:8>(v14017)
  t948 = extract<63:56>(v13560)
  t949 = extract<55:48>(v13560)
  t950 = extract<47:40>(v13560)
  t951 = extract<39:32>(v13560)
  t952 = extract<31:24>(v13560)
  t953 = extract<23:16>(v13560)
  t954 = extract<15:8>(v13560)
  t955 = extract<63:56>(v14041)
  t956 = extract<55:48>(v14041)
  t957 = extract<47:40>(v14041)
  t958 = extract<39:32>(v14041)
  t959 = extract<31:24>(v14041)
  t960 = extract<23:16>(v14041)
  t961 = extract<15:8>(v14041)
  t962 = extract<63:56>(v14054)
  t963 = extract<55:48>(v14054)
  t964 = extract<47:40>(v14054)
  t965 = extract<39:32>(v14054)
  t966 = extract<31:24>(v14054)
  t967 = extract<23:16>(v14054)
  t968 = extract<15:8>(v14054)
  t969 = extract<63:56>(v14167)
  t970 = extract<55:48>(v14167)
  t971 = extract<47:40>(v14167)
  t972 = extract<39:32>(v14167)
  t973 = extract<31:24>(v14167)
  t974 = extract<23:16>(v14167)
  t975 = extract<15:8>(v14167)
  t976 = extract<63:56>(v14229)
  t977 = extract<55:48>(v14229)
  t978 = extract<47:40>(v14229)
  t979 = extract<39:32>(v14229)
  t980 = extract<31:24>(v14229)
  t981 = extract<23:16>(v14229)
  t982 = extract<15:8>(v14229)
  t983 = extract<63:56>(v14274)
  t984 = extract<55:48>(v14274)
  t985 = extract<47:40>(v14274)
  t986 = extract<39:32>(v14274)
  t987 = extract<31:24>(v14274)
  t988 = extract<23:16>(v14274)
  t989 = extract<15:8>(v14274)
  t990 = extract<7:0>(v14557)
  t991 = (0x2 * extract<7:0>(v14557))
  t992 = (0x3 * extract<7:0>(v14557))
  t993 = (0x4 * extract<7:0>(v14557))
  t994 = (0x5 * extract<7:0>(v14557))
  t995 = (0x6 * extract<7:0>(v14557))
  t996 = (0x7 * extract<7:0>(v14557))
  t997 = (0x8 * extract<7:0>(v14557))
  t998 = (0x9 * extract<7:0>(v14557))
  t999 = (0xa * extract<7:0>(v14557))
  t1000 = (0xb * extract<7:0>(v14557))
  t1001 = (0xc * extract<7:0>(v14557))
  t1002 = (0xd * extract<7:0>(v14557))
  t1003 = (0xe * extract<7:0>(v14557))
  t1004 = (0xf * extract<7:0>(v14557))
  t1005 = (0x10 * extract<7:0>(v14557))
  t1006 = (0x11 * extract<7:0>(v14557))
  t1007 = (0x12 * extract<7:0>(v14557))
  t1008 = (0x13 * extract<7:0>(v14557))
  t1009 = (0x14 * extract<7:0>(v14557))
  t1010 = (0x15 * extract<7:0>(v14557))
  t1011 = (0x16 * extract<7:0>(v14557))
  t1012 = (0x17 * extract<7:0>(v14557))
  t1013 = (0x18 * extract<7:0>(v14557))
  t1014 = (0x19 * extract<7:0>(v14557))
  t1015 = (0x1a * extract<7:0>(v14557))
  t1016 = (0x1b * extract<7:0>(v14557))
  t1017 = (0x1c * extract<7:0>(v14557))
  t1018 = (0x1d * extract<7:0>(v14557))
  t1019 = (0x1e * extract<7:0>(v14557))
  t1020 = (0x1f * extract<7:0>(v14557))
  t1021 = (0x20 * extract<7:0>(v14557))
  t1022 = (0x21 * extract<7:0>(v14557))
  t1023 = (0x22 * extract<7:0>(v14557))
  t1024 = (0x23 * extract<7:0>(v14557))
  t1025 = (0x24 * extract<7:0>(v14557))
  t1026 = (0x25 * extract<7:0>(v14557))
  t1027 = (0x26 * extract<7:0>(v14557))
  t1028 = (0x27 * extract<7:0>(v14557))
  t1029 = (0x28 * extract<7:0>(v14557))
  t1030 = (0x29 * extract<7:0>(v14557))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18090213a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c834e3: mov rbp, rsp
    rbp = v2770;

    // 0x180c834ed: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180c83525: mov rdi, rdx
    rdi = v2834;

    // 0x180c83528: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180c83541: mov rax, rcx
    rax = v2853;

    // 0x180c83544: mov rdx, rcx
    rdx = v2853;

    // 0x180c8355b: imul rcx, rdi
    rcx = v2886;

    // 0x180c83573: mov r12, r9
    r12 = v2792;

    // 0x180c835a4: imul rbx, rdi
    rbx = v2965;

    // 0x180c835ec: mov rcx, r13
    rcx = v3005;

    // 0x180c83611: mov rsi, r13
    rsi = v3005;

    // 0x180c83621: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x180c83628: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x180c83632: mov rcx, qword ptr [rdx + 8]
    rcx = v2059;

    // 0x180c8363d: mov rcx, qword ptr [rdx + 0x38]
    rcx = v2050;

    // 0x180c83648: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x180c83653: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x180c8365e: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x180c8366c: mov rax, qword ptr [rdx + 0xa0]
    rax = v2055;

    // 0x180c8367a: mov rcx, qword ptr [rdx + 0xb8]
    rcx = v2054;

    // 0x180c83688: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v2051;

    // 0x180c83696: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x180c836b2: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x180c836c0: mov rcx, qword ptr [rdx + 0x138]
    rcx = v2053;

    // 0x180c836ea: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2411;

    // 0x180c836f8: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x180c83757: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2988;

    // 0x180c8375f: add r9, r11
    r9 = v3480;

    // 0x180c8379d: mov r11, rdi
    r11 = v3488;

    // 0x180c837a0: add rcx, rdx
    rcx = v3540;

    // 0x180c837c2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2853;

    // 0x180c837d6: imul rdx, qword ptr [rbp - 0x30]
    rdx = v3607;

    // 0x180c837f0: mov rsi, r13
    rsi = v3005;

    // 0x180c83809: mov r12, qword ptr [rbp - 0x38]
    r12 = v3040;

    // 0x180c83825: mov r13, qword ptr [rbp - 0x18]
    r13 = v3117;

    // 0x180c83852: mov r9, r11
    r9 = v3552;

    // 0x180c83859: mov rdx, rsi
    rdx = v3652;

    // 0x180c83892: mov r8, rdi
    r8 = v3753;

    // 0x180c8389c: mov rdi, r9
    rdi = v3771;

    // 0x180c838a8: mov r15, rdx
    r15 = v3777;

    // 0x180c838ba: mov rdx, rax
    rdx = v3917;

    // 0x180c838ff: mov rdx, rax
    rdx = v4030;

    // 0x180c83929: mov r8, rdi
    r8 = v3885;

    // 0x180c83933: mov rdi, r15
    rdi = v3891;

    // 0x180c839f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2853;

    // 0x180c839fb: imul rsi, qword ptr [rbp - 0x30]
    rsi = v4377;

    // 0x180c83a61: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3117;

    // 0x180c83a80: mov r14, qword ptr [rbp - 0x68]
    r14 = v2838;

    // 0x180c83a9a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2988;

    // 0x180c83aa2: add r13, rax
    r13 = v4582;

    // 0x180c83abd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2927;

    // 0x180c83ac4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2853;

    // 0x180c83ae7: add r10, rcx
    r10 = v4654;

    // 0x180c83af4: mov rdi, r11
    rdi = v4606;

    // 0x180c83afe: mov rcx, rdi
    rcx = v4681;

    // 0x180c83b05: mov rsi, rdi
    rsi = v4681;

    // 0x180c83b19: mov r9, r11
    r9 = v4606;

    // 0x180c83b23: mov rcx, r9
    rcx = v4721;

    // 0x180c83b2a: mov rax, r9
    rax = v4721;

    // 0x180c83b5c: mov rdi, r11
    rdi = v4606;

    // 0x180c83b66: mov rcx, rdi
    rcx = v4799;

    // 0x180c83b6d: mov r8, rdi
    r8 = v4799;

    // 0x180c83b98: mov r8, r11
    r8 = v4606;

    // 0x180c83ba2: mov rcx, r8
    rcx = v4866;

    // 0x180c83ba9: mov r9, r8
    r9 = v4866;

    // 0x180c83bd7: mov r9, rbx
    r9 = v4610;

    // 0x180c83bfe: mov r8, r11
    r8 = v4606;

    // 0x180c83c05: mov rax, r11
    rax = v4606;

    // 0x180c83c53: mov rax, r11
    rax = v4606;

    // 0x180c83c73: mov r8, r15
    r8 = v4953;

    // 0x180c83c93: mov r13, r9
    r13 = v4931;

    // 0x180c83ca3: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3231;

    // 0x180c83caa: imul r9, r12
    r9 = t1;

    // 0x180c83cae: add rcx, r9
    rcx = v5182;

    // 0x180c83cb1: mov r11, r9
    r11 = v5182;

    // 0x180c83cbe: and r9, r8
    r9 = t2;

    // 0x180c83cc1: and rcx, r8
    rcx = t3;

    // 0x180c83cdf: shr r11, 0x29
    r11 = t4;

    // 0x180c83ce6: adc r11d, 0
    r11 = t5;

    // 0x180c83cee: mov esi, r11d
    rsi = t5;

    // 0x180c83cf1: sbb esi, -1
    rsi = t6;

    // 0x180c83d0b: add rbx, r12
    rbx = t7;

    // 0x180c83d0e: add rbx, rax
    rbx = t8;

    // 0x180c83d11: shl r11, 0x29
    r11 = t9;

    // 0x180c83d15: or r11, rcx
    r11 = t10;

    // 0x180c83d18: dec esi
    rsi = t11;

    // 0x180c83d1a: shr esi, 0x16
    rsi = t12;

    // 0x180c83d1d: and esi, 1
    rsi = t13;

    // 0x180c83d20: shr rbx, 0x3f
    rbx = t14;

    // 0x180c83d24: mov r13d, ebx
    r13 = t15;

    // 0x180c83d27: and r13b, sil
    r13 = t16;

    // 0x180c83d34: mov r9, r11
    r9 = v5342;

    // 0x180c83d37: xor r9, r8
    r9 = t17;

    // 0x180c83d3a: imul r9, r8
    r9 = t18;

    // 0x180c83d3e: mov rcx, r9
    rcx = v5401;

    // 0x180c83d41: shr rcx, 0x3c
    rcx = t19;

    // 0x180c83d45: mov rax, r9
    rax = v5401;

    // 0x180c83d48: shr rax, 0x20
    rax = t20;

    // 0x180c83d4c: shr rax, cl
    rax = t21;

    // 0x180c83d4f: xor r13b, sil
    r13 = t22;

    // 0x180c83d52: xor rax, r9
    rax = t23;

    // 0x180c83d55: imul rax, r8
    rax = t24;

    // 0x180c83d63: mov r8, r11
    r8 = v5342;

    // 0x180c83d66: xor r8, rsi
    r8 = t25;

    // 0x180c83d69: imul r8, rsi
    r8 = t26;

    // 0x180c83d6d: mov rcx, r8
    rcx = v5459;

    // 0x180c83d70: shr rcx, 0x3c
    rcx = t27;

    // 0x180c83d74: mov r9, r8
    r9 = v5459;

    // 0x180c83d77: shr r9, 0x20
    r9 = t28;

    // 0x180c83d7b: shr r9, cl
    r9 = t29;

    // 0x180c83d7e: xor r9, r8
    r9 = t30;

    // 0x180c83d81: imul r9, rsi
    r9 = t31;

    // 0x180c83d85: xor r9, rax
    r9 = t32;

    // 0x180c83d92: xor rsi, r9
    rsi = t33;

    // 0x180c83d9f: mov r9, r11
    r9 = v5342;

    // 0x180c83da2: xor r9, r8
    r9 = t34;

    // 0x180c83da5: imul r9, r8
    r9 = t35;

    // 0x180c83da9: mov rcx, r9
    rcx = v5526;

    // 0x180c83dac: shr rcx, 0x3c
    rcx = t36;

    // 0x180c83db0: mov r12, r9
    r12 = v5526;

    // 0x180c83db3: shr r12, 0x20
    r12 = t37;

    // 0x180c83db7: shr r12, cl
    r12 = t38;

    // 0x180c83dba: xor r12, r9
    r12 = t39;

    // 0x180c83dbd: imul r12, r8
    r12 = t40;

    // 0x180c83dc1: xor r12, rax
    r12 = t41;

    // 0x180c83dce: xor r8, r12
    r8 = t42;

    // 0x180c83ddb: xor r11, r9
    r11 = t43;

    // 0x180c83dde: imul r11, r9
    r11 = t44;

    // 0x180c83de2: mov rcx, r11
    rcx = v5591;

    // 0x180c83de5: shr rcx, 0x3c
    rcx = t45;

    // 0x180c83de9: mov r12, r11
    r12 = v5591;

    // 0x180c83dec: shr r12, 0x20
    r12 = t46;

    // 0x180c83df0: shr r12, cl
    r12 = t47;

    // 0x180c83df3: or r8, rsi
    r8 = t48;

    // 0x180c83df6: xor r12, r11
    r12 = t49;

    // 0x180c83df9: imul r12, r9
    r12 = t50;

    // 0x180c83dfd: xor r12, rax
    r12 = t51;

    // 0x180c83e0a: xor rax, r12
    rax = t52;

    // 0x180c83e0d: or rax, r8
    rax = t53;

    // 0x180c83e10: not r13b
    r13 = t54;

    // 0x180c83e13: setne al
    rax = t55;

    // 0x180c83e16: and al, r13b
    rax = t56;

    // 0x180c83e19: and bl, al
    rbx = t57;

    // 0x180c83e1b: xor bl, al
    rbx = t58;

    // 0x180c83e1d: movzx eax, bl
    rax = t59;

    // 0x180c83e24: imul r10, rax
    r10 = t60;

    // 0x180c83e32: add rax, r10
    rax = t61;

    // 0x180c83e35: add rdx, r15
    rdx = v4933;

    // 0x180c83e3b: add rax, r14
    rax = t62;

    // 0x180c83e3e: imul rax, qword ptr [rbp - 0x30]
    rax = v5731;

    // 0x180c83e48: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4117;

    // 0x180c83e5e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3040;

    // 0x180c83e65: mov r9, rsi
    r9 = v5783;

    // 0x180c83e8c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2838;

    // 0x180c83ea1: sub rdi, r15
    rdi = v5872;

    // 0x180c83ea4: sub rdi, rax
    rdi = t63;

    // 0x180c83eaa: add rdx, rax
    rdx = t64;

    // 0x180c83eb2: add rdx, rdi
    rdx = v5904;

    // 0x180c83eca: mov rsi, rcx
    rsi = v5926;

    // 0x180c83edb: add rcx, rax
    rcx = v5948;

    // 0x180c83ef8: mov r9, rsi
    r9 = v5990;

    // 0x180c83f09: mov rax, qword ptr [rbp - 0xa8]
    rax = v4606;

    // 0x180c83f13: mov rcx, r15
    rcx = v6014;

    // 0x180c83f1a: mov rsi, rcx
    rsi = v6023;

    // 0x180c83f2a: mov rcx, rax
    rcx = v6012;

    // 0x180c83f2d: mov r13, rdx
    r13 = v6034;

    // 0x180c83f30: mov r10, rsi
    r10 = v6030;

    // 0x180c83f3f: mov r8, rcx
    r8 = v6041;

    // 0x180c83f48: mov rsi, rdi
    rsi = v6078;

    // 0x180c83f4f: mov r14, rsi
    r14 = v6087;

    // 0x180c83f62: mov rax, r14
    rax = v6137;

    // 0x180c83f69: mov rcx, rdx
    rcx = v6066;

    // 0x180c83f70: mov rbx, r13
    rbx = v6129;

    // 0x180c83f77: mov r11, r8
    r11 = v6076;

    // 0x180c83f7a: mov r10, r8
    r10 = v6076;

    // 0x180c83f99: mov r8, rdx
    r8 = v6197;

    // 0x180c83fb0: mov rsi, r14
    rsi = v6137;

    // 0x180c84012: mov r8, rdx
    r8 = v6360;

    // 0x180c8402e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6030;

    // 0x180c840ae: mov r9, rdx
    r9 = v6360;

    // 0x180c840b8: mov rcx, r9
    rcx = v6659;

    // 0x180c840bf: mov rsi, r9
    rsi = v6659;

    // 0x180c840d3: mov rbx, rdx
    rbx = v6360;

    // 0x180c840dd: mov rcx, rbx
    rcx = v6699;

    // 0x180c840e4: mov rax, rbx
    rax = v6699;

    // 0x180c84116: mov r9, rdx
    r9 = v6360;

    // 0x180c84120: mov rcx, r9
    rcx = v6777;

    // 0x180c84127: mov r11, r9
    r11 = v6777;

    // 0x180c8415c: mov rcx, rdx
    rcx = v6849;

    // 0x180c84163: mov r9, rdx
    r9 = v6849;

    // 0x180c841a1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5240;

    // 0x180c841a5: or rax, rbx
    rax = v6950;

    // 0x180c841b7: mov r11, qword ptr [rbp - 0x40]
    r11 = v2927;

    // 0x180c841be: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4953;

    // 0x180c841d2: add rax, qword ptr [rbp - 0x70]
    rax = v5990;

    // 0x180c841d6: mov r12, qword ptr [rbp - 0x78]
    r12 = v5688;

    // 0x180c841da: imul rdx, r12
    rdx = t65;

    // 0x180c841de: add rdx, rcx
    rdx = t66;

    // 0x180c841eb: add rcx, rdx
    rcx = t67;

    // 0x180c841ee: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2838;

    // 0x180c841f5: add rcx, rdx
    rcx = t68;

    // 0x180c841fd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4117;

    // 0x180c8420a: mov r10, qword ptr [rbp - 0x30]
    r10 = v2836;

    // 0x180c8420e: imul rcx, r10
    rcx = v7036;

    // 0x180c8421a: mov r8, qword ptr [rbp - 0x38]
    r8 = v3040;

    // 0x180c84221: mov rsi, r8
    rsi = v7090;

    // 0x180c84254: sub rdx, rcx
    rdx = t69;

    // 0x180c84257: add rcx, rax
    rcx = t70;

    // 0x180c8426d: mov rsi, r8
    rsi = v7197;

    // 0x180c84270: xor rsi, rax
    rsi = v7199;

    // 0x180c84277: mov rcx, rsi
    rcx = v7210;

    // 0x180c8427e: mov rdx, rsi
    rdx = v7210;

    // 0x180c84299: mov rdi, r8
    rdi = v7197;

    // 0x180c8429c: xor rdi, rsi
    rdi = v7250;

    // 0x180c842a3: mov rcx, rdi
    rcx = v7261;

    // 0x180c842aa: mov rax, rdi
    rax = v7261;

    // 0x180c842c8: mov rdi, r8
    rdi = v7197;

    // 0x180c842cb: mov r14, r8
    r14 = v7197;

    // 0x180c842d2: xor rdi, rsi
    rdi = v7308;

    // 0x180c842d9: mov rcx, rdi
    rcx = v7332;

    // 0x180c842e0: mov r8, rdi
    r8 = v7332;

    // 0x180c8431b: mov rsi, r14
    rsi = v7312;

    // 0x180c8431e: xor rsi, rdx
    rsi = v7404;

    // 0x180c84325: mov rcx, rsi
    rcx = v7415;

    // 0x180c8432c: mov rdi, rsi
    rdi = v7415;

    // 0x180c84360: mov rdi, rbx
    rdi = v6950;

    // 0x180c8436a: mov rdx, r10
    rdx = v7065;

    // 0x180c8438b: add rsi, rdi
    rsi = v7511;

    // 0x180c8438e: imul rsi, rcx
    rsi = v7513;

    // 0x180c84398: and cl, byte ptr [rbp - 0x88]
    rcx = t71;

    // 0x180c843ae: movzx ecx, cl
    rcx = t72;

    // 0x180c843b5: imul r13, rcx
    r13 = t73;

    // 0x180c843b9: mov rcx, rdi
    rcx = v7545;

    // 0x180c843bc: sub rcx, r13
    rcx = t74;

    // 0x180c843c9: add r15, rcx
    r15 = t75;

    // 0x180c843d2: mov rsi, r12
    rsi = v7002;

    // 0x180c843d5: or sil, al
    rsi = t76;

    // 0x180c843d8: movzx eax, sil
    rax = t77;

    // 0x180c843dc: and eax, edx
    rax = t78;

    // 0x180c843e2: imul r15, rax
    r15 = t79;

    // 0x180c843e6: sub rcx, r15
    rcx = t80;

    // 0x180c843f3: add rax, rcx
    rax = t81;

    // 0x180c843f6: mov r10, rax
    r10 = v7656;

    // 0x180c84403: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4488;

    // 0x180c8440a: mov rax, r14
    rax = v7668;

    // 0x180c84414: mov rcx, rax
    rcx = v7679;

    // 0x180c8441b: mov rbx, rax
    rbx = v7679;

    // 0x180c8442f: mov rdx, r14
    rdx = v7668;

    // 0x180c84439: mov rcx, rdx
    rcx = v7719;

    // 0x180c84440: mov rsi, rdx
    rsi = v7719;

    // 0x180c8445b: mov r9, qword ptr [rbp - 0x48]
    r9 = v2988;

    // 0x180c84493: mov rax, r14
    rax = v7668;

    // 0x180c84496: mov rdx, r14
    rdx = v7668;

    // 0x180c844a0: mov rcx, rdx
    rcx = v7834;

    // 0x180c844a7: mov rbx, rdx
    rbx = v7834;

    // 0x180c844dd: mov rdx, r14
    rdx = v7668;

    // 0x180c844e7: mov rcx, rdx
    rcx = v7922;

    // 0x180c844ee: mov r14, rdx
    r14 = v7922;

    // 0x180c84534: mov rcx, rax
    rcx = v8020;

    // 0x180c8453b: mov r9, rax
    r9 = v8020;

    // 0x180c84556: sub rdi, r13
    rdi = t82;

    // 0x180c84559: sub rdi, r15
    rdi = t83;

    // 0x180c8455c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7783;

    // 0x180c84563: sub rdi, rcx
    rdi = v8094;

    // 0x180c84570: add rax, rdi
    rax = t84;

    // 0x180c84573: add r8, qword ptr [rbp - 0xc8]
    r8 = v3153;

    // 0x180c8457e: add r8, r13
    r8 = t85;

    // 0x180c84581: add r8, r15
    r8 = t86;

    // 0x180c84584: add r8, rcx
    r8 = v8146;

    // 0x180c84591: add r10, r8
    r10 = t87;

    // 0x180c845a1: add r10, rax
    r10 = v8164;

    // 0x180c845a4: mov rax, qword ptr [rbp - 0x118]
    rax = v3166;

    // 0x180c845ab: mov r14, qword ptr [rbp - 0x80]
    r14 = v4475;

    // 0x180c845af: sub r14, rax
    r14 = t88;

    // 0x180c845b2: or r12, rcx
    r12 = v8174;

    // 0x180c845bd: add r14, rax
    r14 = v8204;

    // 0x180c845c8: mov rdx, rcx
    rdx = v8246;

    // 0x180c845cb: or rdx, rax
    rdx = v8248;

    // 0x180c845d1: add rdx, rcx
    rdx = v8259;

    // 0x180c845db: add rcx, rax
    rcx = v8248;

    // 0x180c845fe: or rdx, rsi
    rdx = v8324;

    // 0x180c84601: mov r11, qword ptr [rbp - 0x98]
    r11 = v5926;

    // 0x180c8460b: mov rsi, rcx
    rsi = v8349;

    // 0x180c8460e: or rsi, rax
    rsi = v8248;

    // 0x180c84611: add rax, rcx
    rax = v8248;

    // 0x180c84621: lea rdi, [rcx + rsi]
    rdi = v8368;

    // 0x180c8463a: or rdi, r8
    rdi = v8419;

    // 0x180c84647: mov r9, r11
    r9 = v8347;

    // 0x180c8464a: mov r15, r11
    r15 = v8347;

    // 0x180c8464d: xor r9, rsi
    r9 = v8440;

    // 0x180c84654: mov rcx, r9
    rcx = v8453;

    // 0x180c8465b: mov rax, r9
    rax = v8453;

    // 0x180c8466f: xor r11, r8
    r11 = v8482;

    // 0x180c84676: mov rcx, r11
    rcx = v8491;

    // 0x180c8467d: mov rbx, r11
    rbx = v8491;

    // 0x180c846af: mov r9, r15
    r9 = v8444;

    // 0x180c846b2: xor r9, rsi
    r9 = v8558;

    // 0x180c846b9: mov rcx, r9
    rcx = v8569;

    // 0x180c846c0: mov r11, r9
    r11 = v8569;

    // 0x180c846e1: sub rdi, rdx
    rdi = v8433;

    // 0x180c846f7: mov r9, r15
    r9 = v8444;

    // 0x180c846fa: xor r9, r8
    r9 = v8649;

    // 0x180c84701: mov rcx, r9
    rcx = v8660;

    // 0x180c84708: mov r11, r9
    r11 = v8660;

    // 0x180c8470f: shr r11, cl
    r11 = v8675;

    // 0x180c8472b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x180c8473e: or rax, qword ptr [rbp - 0xf0]
    rax = v6937;

    // 0x180c84749: mov r8, qword ptr [rbp - 0x130]
    r8 = v3179;

    // 0x180c84750: sub r8, rdx
    r8 = v8768;

    // 0x180c84757: sub r8, rdi
    r8 = v8770;

    // 0x180c8475a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7487;

    // 0x180c8475e: or rcx, qword ptr [rbp - 0x38]
    rcx = t89;

    // 0x180c84762: mov rdx, r12
    rdx = v8216;

    // 0x180c84765: or rdx, rcx
    rdx = v8790;

    // 0x180c84768: or rdx, qword ptr [rbp - 0x10]
    rdx = v8799;

    // 0x180c8476c: mov r12, qword ptr [rbp - 0x30]
    r12 = v7624;

    // 0x180c84770: or rdx, r12
    rdx = t90;

    // 0x180c84773: imul r8, rdx
    r8 = t91;

    // 0x180c84777: add r8, rsi
    r8 = v8822;

    // 0x180c8477e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3361;

    // 0x180c84785: mov r8, rbx
    r8 = v8845;

    // 0x180c84788: mov r14, qword ptr [rbp - 0x138]
    r14 = v3296;

    // 0x180c8478f: and r8, r14
    r8 = t92;

    // 0x180c84792: add r8, r8
    r8 = t93;

    // 0x180c84795: lea rsi, [rbx + r14]
    rsi = t94;

    // 0x180c84799: mov rdi, rsi
    rdi = v8866;

    // 0x180c8479c: sub rsi, r8
    rsi = t95;

    // 0x180c8479f: mov r8, r14
    r8 = v8849;

    // 0x180c847a2: shr r8, 0x22
    r8 = t96;

    // 0x180c847a6: mov r9, rbx
    r9 = v8845;

    // 0x180c847a9: shr r9, 0x22
    r9 = t97;

    // 0x180c847ad: and r9d, r8d
    r9 = t98;

    // 0x180c847b0: mov r8, r14
    r8 = v8849;

    // 0x180c847b3: and r8, r13
    r8 = t99;

    // 0x180c847b6: and rdi, r13
    rdi = t100;

    // 0x180c847b9: mov r10, r14
    r10 = v8849;

    // 0x180c847bc: shr r10, 0x23
    r10 = t101;

    // 0x180c847c0: mov r11, rbx
    r11 = v8845;

    // 0x180c847c3: shr r11, 0x23
    r11 = t102;

    // 0x180c847ca: adc r11d, r10d
    r11 = t103;

    // 0x180c847cd: and rsi, r13
    rsi = t104;

    // 0x180c847d3: sbb r11d, r9d
    r11 = t105;

    // 0x180c847d6: shl r11, 0x23
    r11 = t106;

    // 0x180c847da: or r11, rsi
    r11 = t107;

    // 0x180c847dd: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3205;

    // 0x180c847e4: sub rsi, r11
    rsi = t108;

    // 0x180c847e7: imul rsi, rdx
    rsi = t109;

    // 0x180c847eb: add rsi, r11
    rsi = t110;

    // 0x180c847f2: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6503;

    // 0x180c847f9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6453;

    // 0x180c8480e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6569;

    // 0x180c84820: mov r8, qword ptr [rbp - 0x108]
    r8 = v6597;

    // 0x180c84839: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3218;

    // 0x180c84840: sub rsi, rdi
    rsi = t111;

    // 0x180c84843: sub rsi, r8
    rsi = v9127;

    // 0x180c84846: add r8, rdi
    r8 = v9078;

    // 0x180c84849: imul rsi, rdx
    rsi = t112;

    // 0x180c8484d: add rsi, r8
    rsi = t113;

    // 0x180c84857: mov r9, qword ptr [rbp - 0x98]
    r9 = v5926;

    // 0x180c8485e: mov rsi, r9
    rsi = v9174;

    // 0x180c84861: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3231;

    // 0x180c84868: sub rsi, r8
    rsi = t114;

    // 0x180c8486b: imul rsi, rcx
    rsi = t115;

    // 0x180c84879: mov rdi, r8
    rdi = v9178;

    // 0x180c8487c: imul rdi, rcx
    rdi = t116;

    // 0x180c84880: sub rdi, rsi
    rdi = t117;

    // 0x180c84883: add rcx, rdi
    rcx = t118;

    // 0x180c84886: inc rcx
    rcx = t119;

    // 0x180c84889: mov r10, r12
    r10 = v8813;

    // 0x180c8488c: imul rcx, r12
    rcx = t120;

    // 0x180c84890: add rcx, rsi
    rcx = t121;

    // 0x180c84893: add r8, rcx
    r8 = t122;

    // 0x180c84896: neg rcx
    rcx = t123;

    // 0x180c84899: mov r12, qword ptr [rbp - 0x80]
    r12 = v8216;

    // 0x180c848a1: add rcx, r8
    rcx = v9237;

    // 0x180c848ab: mov rcx, r9
    rcx = v9174;

    // 0x180c848ae: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3244;

    // 0x180c848b5: sub rcx, rsi
    rcx = t124;

    // 0x180c848bc: add rcx, rsi
    rcx = v9280;

    // 0x180c848d0: mov r8, qword ptr [rbp - 0x68]
    r8 = v2838;

    // 0x180c848dc: mov rdi, rcx
    rdi = v9321;

    // 0x180c848df: mov r13, qword ptr [rbp - 0x40]
    r13 = v2927;

    // 0x180c848ec: mov r11, qword ptr [rbp - 0x18]
    r11 = v7197;

    // 0x180c848f0: mov rsi, r11
    rsi = v9346;

    // 0x180c848f9: add rdi, r8
    rdi = v9315;

    // 0x180c84903: mov rcx, r9
    rcx = v9357;

    // 0x180c84906: sub rcx, rsi
    rcx = v9383;

    // 0x180c8490d: mov r8, rcx
    r8 = v9393;

    // 0x180c84910: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3257;

    // 0x180c84917: sub rdi, rsi
    rdi = v9399;

    // 0x180c8491a: add rcx, rsi
    rcx = v9350;

    // 0x180c8491d: sub rdi, r8
    rdi = v9401;

    // 0x180c84920: imul rdi, rdx
    rdi = t125;

    // 0x180c84924: add rdi, rcx
    rdi = v9425;

    // 0x180c84933: mov edx, ebx
    rdx = t126;

    // 0x180c84935: not dl
    rdx = t127;

    // 0x180c8493b: or dl, sil
    rdx = t127;

    // 0x180c84941: and cl, dl
    rcx = t128;

    // 0x180c84943: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3270;

    // 0x180c8494a: sub rdx, r11
    rdx = v9480;

    // 0x180c8494d: movzx ecx, cl
    rcx = t129;

    // 0x180c84950: and ecx, 1
    rcx = t130;

    // 0x180c84953: or ecx, r10d
    rcx = t131;

    // 0x180c84956: imul rcx, rdx
    rcx = t132;

    // 0x180c8495a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4449;

    // 0x180c84961: sub rdx, r11
    rdx = v9514;

    // 0x180c84964: sub rdx, rcx
    rdx = t133;

    // 0x180c84967: add rcx, r11
    rcx = v9510;

    // 0x180c8496a: mov r13, r12
    r13 = v9253;

    // 0x180c84971: add rdx, rcx
    rdx = v9532;

    // 0x180c8497b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3283;

    // 0x180c84982: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4511;

    // 0x180c84990: add rcx, rdx
    rcx = v9565;

    // 0x180c8499f: mov esi, r14d
    rsi = t134;

    // 0x180c849a2: and esi, ecx
    rsi = t135;

    // 0x180c849a4: lea edi, [r14 + 1]
    rdi = t136;

    // 0x180c849a8: and edi, ecx
    rdi = t137;

    // 0x180c849aa: mov edx, r14d
    rdx = t138;

    // 0x180c849ad: shr edx, 0x15
    rdx = t139;

    // 0x180c849b2: adc dx, 0
    rdx = t140;

    // 0x180c849b6: shl edx, 0x15
    rdx = t141;

    // 0x180c849b9: or edx, edi
    rdx = t142;

    // 0x180c849c5: imul rcx, rdx
    rcx = t143;

    // 0x180c849c9: sub rcx, r14
    rcx = t144;

    // 0x180c849cc: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7487;

    // 0x180c849d0: imul rcx, rbx
    rcx = v9673;

    // 0x180c849d4: add rcx, r14
    rcx = t145;

    // 0x180c849e1: imul rsi, rdx
    rsi = t146;

    // 0x180c849ef: imul rdi, rdx
    rdi = t147;

    // 0x180c849f3: sub rsi, rcx
    rsi = t148;

    // 0x180c849f6: mov r9, qword ptr [rbp - 0x38]
    r9 = v7565;

    // 0x180c849fa: imul rsi, r9
    rsi = t149;

    // 0x180c849fe: sub rdi, rcx
    rdi = t150;

    // 0x180c84a01: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4488;

    // 0x180c84a08: sub rdx, rcx
    rdx = t151;

    // 0x180c84a0b: add rcx, rsi
    rcx = t152;

    // 0x180c84a0e: sub rdi, rsi
    rdi = t153;

    // 0x180c84a11: sub rdx, rsi
    rdx = t154;

    // 0x180c84a14: imul rdi, r10
    rdi = t155;

    // 0x180c84a18: add rcx, rdi
    rcx = t156;

    // 0x180c84a1b: sub rdx, rdi
    rdx = t157;

    // 0x180c84a22: add rdx, rcx
    rdx = v9767;

    // 0x180c84a2c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4606;

    // 0x180c84a33: mov rcx, r14
    rcx = v9806;

    // 0x180c84a36: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3309;

    // 0x180c84a3d: sub rcx, rdx
    rcx = t158;

    // 0x180c84a44: add rcx, rdx
    rcx = v9810;

    // 0x180c84a51: mov r11, qword ptr [rbp - 0x178]
    r11 = v3335;

    // 0x180c84a58: sub rdx, r11
    rdx = v9834;

    // 0x180c84a60: mov r10, qword ptr [rbp - 0x180]
    r10 = v3322;

    // 0x180c84a67: sbb rsi, r10
    rsi = v9846;

    // 0x180c84a74: mov r8, qword ptr [rbp - 0x48]
    r8 = v2988;

    // 0x180c84a7f: mov r12, qword ptr [rbp - 0x78]
    r12 = v7898;

    // 0x180c84a97: add rdx, r11
    rdx = v9836;

    // 0x180c84a9d: mov r8, r15
    r8 = v8724;

    // 0x180c84ab5: mov r10, r14
    r10 = v9806;

    // 0x180c84ab8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9078;

    // 0x180c84ac3: mov rax, qword ptr [rbp - 0x10]
    rax = v5240;

    // 0x180c84ac7: mov r11, rbx
    r11 = v9681;

    // 0x180c84aca: or rax, rbx
    rax = v9681;

    // 0x180c84ad7: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3348;

    // 0x180c84ae2: lea rsi, [rdi + r10]
    rsi = v9964;

    // 0x180c84ae6: mov rbx, rdi
    rbx = v9964;

    // 0x180c84aec: imul rax, rdx
    rax = v10001;

    // 0x180c84afa: mov r14, r9
    r14 = v9715;

    // 0x180c84b00: sub rdx, rcx
    rdx = v10035;

    // 0x180c84b16: add rax, r10
    rax = v9974;

    // 0x180c84b19: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7624;

    // 0x180c84b21: sub rdi, rdx
    rdi = v10063;

    // 0x180c84b24: sub rdi, rcx
    rdi = v10093;

    // 0x180c84b27: add rax, rcx
    rax = v10029;

    // 0x180c84b2a: add rax, rdx
    rax = v10089;

    // 0x180c84b31: add rax, rdi
    rax = v10125;

    // 0x180c84b3b: mov rax, rsi
    rax = v10087;

    // 0x180c84b3e: mov r15, rsi
    r15 = v10087;

    // 0x180c84b41: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3361;

    // 0x180c84b48: imul rax, rdx
    rax = t159;

    // 0x180c84b56: imul rcx, rax
    rcx = t160;

    // 0x180c84b5a: add rcx, rdx
    rcx = t161;

    // 0x180c84b5d: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4462;

    // 0x180c84b64: sub rsi, rdx
    rsi = t162;

    // 0x180c84b71: imul rdx, rax
    rdx = t163;

    // 0x180c84b75: add rdx, rsi
    rdx = t164;

    // 0x180c84b7c: add rdx, rcx
    rdx = v10164;

    // 0x180c84b86: mov r9, qword ptr [rbp - 0x190]
    r9 = v3374;

    // 0x180c84b8d: mov rax, r9
    rax = v10219;

    // 0x180c84baf: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3387;

    // 0x180c84bbe: add rsi, rdx
    rsi = v10236;

    // 0x180c84bc1: add rsi, rcx
    rsi = v10229;

    // 0x180c84bc4: add rax, r9
    rax = v10219;

    // 0x180c84be2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3153;

    // 0x180c84bec: imul rax, r11
    rax = v10308;

    // 0x180c84c01: imul rdx, r14
    rdx = t165;

    // 0x180c84c05: add rax, rdx
    rax = t166;

    // 0x180c84c12: sub rsi, rax
    rsi = t167;

    // 0x180c84c15: add rdx, rcx
    rdx = t168;

    // 0x180c84c18: imul rsi, r15
    rsi = t169;

    // 0x180c84c1c: mov rax, qword ptr [rbp - 0x18]
    rax = v7197;

    // 0x180c84c20: sub rax, rdx
    rax = t170;

    // 0x180c84c23: sub rax, rsi
    rax = t171;

    // 0x180c84c26: mov rcx, rax
    rcx = v10376;

    // 0x180c84c33: add rax, rcx
    rax = t172;

    // 0x180c84c36: add rdx, rsi
    rdx = t173;

    // 0x180c84c43: add rcx, rdx
    rcx = t174;

    // 0x180c84c4a: add rcx, rax
    rcx = v10406;

    // 0x180c84c7c: imul rax, r14
    rax = t175;

    // 0x180c84c80: add rcx, rax
    rcx = t176;

    // 0x180c84c8d: imul rax, r14
    rax = t177;

    // 0x180c84c91: add rax, r9
    rax = t178;

    // 0x180c84c9e: add rdx, rax
    rdx = t179;

    // 0x180c84ca5: add rdx, rcx
    rdx = v10494;

    // 0x180c84cc2: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3192;

    // 0x180c84cd9: add rcx, rax
    rcx = v10551;

    // 0x180c84cf5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5240;

    // 0x180c84d15: add rax, rsi
    rax = v10602;

    // 0x180c84d18: imul rax, r11
    rax = v10604;

    // 0x180c84d2c: imul rcx, r14
    rcx = t180;

    // 0x180c84d30: sub rsi, rcx
    rsi = t181;

    // 0x180c84d3d: add rdx, rsi
    rdx = t182;

    // 0x180c84d40: imul rdx, r15
    rdx = t183;

    // 0x180c84d44: sub rsi, rdx
    rsi = t184;

    // 0x180c84d47: mov r9, rsi
    r9 = v10660;

    // 0x180c84d54: add rsi, r9
    rsi = t185;

    // 0x180c84d5b: add r10, rdi
    r10 = v10539;

    // 0x180c84d61: add r10, rcx
    r10 = t186;

    // 0x180c84d64: add r10, qword ptr [r8]
    r10 = t187;

    // 0x180c84d67: add r10, rdx
    r10 = t188;

    // 0x180c84d74: add rax, r10
    rax = t189;

    // 0x180c84d77: add rax, rsi
    rax = v10726;

    // 0x180c84d7a: mov r12, r8
    r12 = v9927;

    // 0x180c84d84: pop rbp
    rbp = v2057;

    // 0x1811d2253: mov rbp, rsp
    rbp = v10757;

    // 0x1811d225d: mov r14, qword ptr [r12 + 8]
    r14 = v8238;

    // 0x1811d2262: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v10506;

    // 0x1811d2274: xor r11, rdx
    r11 = t190;

    // 0x1811d2286: seta sil
    rsi = t191;

    // 0x1811d228a: mov r9, rsi
    r9 = v10809;

    // 0x1811d228d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v9364;

    // 0x1811d22a7: sub rax, r11
    rax = t192;

    // 0x1811d22b4: add rcx, rax
    rcx = t193;

    // 0x1811d22b7: imul rcx, r9
    rcx = t194;

    // 0x1811d22bb: add r11, rsi
    r11 = t195;

    // 0x1811d22be: add r11, rcx
    r11 = t196;

    // 0x1811d22cb: mov rdi, r14
    rdi = v10779;

    // 0x1811d22ce: xor rdi, rax
    rdi = t197;

    // 0x1811d22d1: imul rdi, rax
    rdi = t198;

    // 0x1811d22d5: mov rcx, rdi
    rcx = v10896;

    // 0x1811d22d8: shr rcx, 0x3c
    rcx = t199;

    // 0x1811d22dc: mov r8, rdi
    r8 = v10896;

    // 0x1811d22df: shr r8, 0x20
    r8 = t200;

    // 0x1811d22e3: shr r8, cl
    r8 = t201;

    // 0x1811d22e6: xor r8, rdi
    r8 = t202;

    // 0x1811d22e9: mov r15, r8
    r15 = v10925;

    // 0x1811d22f6: mov rbx, r14
    rbx = v10779;

    // 0x1811d22f9: xor rbx, r8
    rbx = t203;

    // 0x1811d22fc: imul rbx, r8
    rbx = t204;

    // 0x1811d2300: mov rcx, rbx
    rcx = v10945;

    // 0x1811d2303: shr rcx, 0x3c
    rcx = t205;

    // 0x1811d2307: mov rdi, rbx
    rdi = v10945;

    // 0x1811d230a: shr rdi, 0x20
    rdi = t206;

    // 0x1811d230e: shr rdi, cl
    rdi = t207;

    // 0x1811d2311: imul r15, rax
    r15 = t208;

    // 0x1811d2315: xor rdi, rbx
    rdi = t209;

    // 0x1811d2318: imul rdi, r8
    rdi = t210;

    // 0x1811d231c: xor rdi, r15
    rdi = t211;

    // 0x1811d2329: mov r8, r14
    r8 = v10779;

    // 0x1811d2330: xor r8, rax
    r8 = t212;

    // 0x1811d2333: imul r8, rax
    r8 = t213;

    // 0x1811d2337: mov rcx, r8
    rcx = v11018;

    // 0x1811d233a: shr rcx, 0x3c
    rcx = t214;

    // 0x1811d233e: mov rbx, r8
    rbx = v11018;

    // 0x1811d2341: shr rbx, 0x20
    rbx = t215;

    // 0x1811d2345: shr rbx, cl
    rbx = t216;

    // 0x1811d2352: xor rcx, rdi
    rcx = t217;

    // 0x1811d2355: xor rbx, r8
    rbx = t218;

    // 0x1811d2358: imul rbx, rax
    rbx = t219;

    // 0x1811d235c: xor rbx, r15
    rbx = t220;

    // 0x1811d236d: xor rax, rbx
    rax = t221;

    // 0x1811d2370: or rax, rcx
    rax = t222;

    // 0x1811d237d: mov r8, r14
    r8 = v10779;

    // 0x1811d2380: xor r8, rdi
    r8 = t223;

    // 0x1811d2383: imul r8, rdi
    r8 = t224;

    // 0x1811d2387: mov rcx, r8
    rcx = v11112;

    // 0x1811d238a: shr rcx, 0x3c
    rcx = t225;

    // 0x1811d238e: mov rbx, r8
    rbx = v11112;

    // 0x1811d2391: shr rbx, 0x20
    rbx = t226;

    // 0x1811d2395: shr rbx, cl
    rbx = t227;

    // 0x1811d2398: xor rbx, r8
    rbx = t228;

    // 0x1811d239b: mov ecx, edx
    rcx = t229;

    // 0x1811d23a1: and ecx, r9d
    rcx = t230;

    // 0x1811d23a8: imul rbx, rdi
    rbx = t231;

    // 0x1811d23ac: xor rbx, r15
    rbx = t232;

    // 0x1811d23b9: xor rcx, rbx
    rcx = t233;

    // 0x1811d23bc: or rcx, rax
    rcx = t234;

    // 0x1811d23bf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10129;

    // 0x1811d23cc: sete al
    rax = t235;

    // 0x1811d23cf: and eax, r9d
    rax = t236;

    // 0x1811d23e3: mov r13, rdx
    r13 = v10781;

    // 0x1811d23e6: seta al
    rax = t237;

    // 0x1811d23f3: mov rdx, rcx
    rdx = v11208;

    // 0x1811d23f6: mov rbx, rcx
    rbx = v11208;

    // 0x1811d23f9: xor rbx, rdi
    rbx = v11247;

    // 0x1811d2400: mov rcx, rbx
    rcx = v11260;

    // 0x1811d2407: mov r8, rbx
    r8 = v11260;

    // 0x1811d241b: mov r15, rdx
    r15 = v11249;

    // 0x1811d241e: xor r15, r14
    r15 = v11289;

    // 0x1811d2425: mov rcx, r15
    rcx = v11300;

    // 0x1811d242c: mov rsi, r12
    rsi = v10742;

    // 0x1811d2433: mov r12, r15
    r12 = v11300;

    // 0x1811d246c: mov r14, rdx
    r14 = v11249;

    // 0x1811d246f: xor r14, rbx
    r14 = v11380;

    // 0x1811d2476: mov rcx, r14
    rcx = v11402;

    // 0x1811d247d: mov r15, r14
    r15 = v11402;

    // 0x1811d249e: mov ebx, r13d
    rbx = t238;

    // 0x1811d24a1: and bl, al
    rbx = t239;

    // 0x1811d24b4: mov r15, rdx
    r15 = v11249;

    // 0x1811d24b7: xor r15, r14
    r15 = v11477;

    // 0x1811d24be: mov rcx, r15
    rcx = v11488;

    // 0x1811d24c5: mov r12, r15
    r12 = v11488;

    // 0x1811d24cc: shr r12, cl
    r12 = v11503;

    // 0x1811d250e: mov rdi, r13
    rdi = v11243;

    // 0x1811d2515: seta r14b
    r14 = t240;

    // 0x1811d2519: mov rsi, qword ptr [rsi + 0xf0]
    rsi = v9546;

    // 0x1811d252a: mov r13, rsi
    r13 = v11608;

    // 0x1811d252d: xor r13, r12
    r13 = t241;

    // 0x1811d2530: imul r13, r12
    r13 = t242;

    // 0x1811d2534: mov rcx, r13
    rcx = v11621;

    // 0x1811d2537: shr rcx, 0x3c
    rcx = t243;

    // 0x1811d253b: mov r15, r13
    r15 = v11621;

    // 0x1811d253e: shr r15, 0x20
    r15 = t244;

    // 0x1811d2542: shr r15, cl
    r15 = t245;

    // 0x1811d254f: mov rdx, rsi
    rdx = v11608;

    // 0x1811d2552: xor rdx, rax
    rdx = t246;

    // 0x1811d2555: imul rdx, rax
    rdx = t247;

    // 0x1811d2559: mov rcx, rdx
    rcx = v11661;

    // 0x1811d255c: shr rcx, 0x3c
    rcx = t248;

    // 0x1811d2560: mov r9, rdx
    r9 = v11661;

    // 0x1811d2563: shr r9, 0x20
    r9 = t249;

    // 0x1811d2567: shr r9, cl
    r9 = t250;

    // 0x1811d256a: xor r15, r13
    r15 = t251;

    // 0x1811d256d: imul r15, r12
    r15 = t252;

    // 0x1811d2571: xor r9, rdx
    r9 = t253;

    // 0x1811d2574: imul r9, rax
    r9 = t254;

    // 0x1811d2578: xor r15, r9
    r15 = t255;

    // 0x1811d2585: xor rax, r15
    rax = t256;

    // 0x1811d2599: mov r15, rsi
    r15 = v11608;

    // 0x1811d259c: xor r15, rdx
    r15 = t257;

    // 0x1811d259f: imul r15, rdx
    r15 = t258;

    // 0x1811d25a3: mov rcx, r15
    rcx = v11750;

    // 0x1811d25a6: shr rcx, 0x3c
    rcx = t259;

    // 0x1811d25aa: mov r12, r15
    r12 = v11750;

    // 0x1811d25ad: shr r12, 0x20
    r12 = t260;

    // 0x1811d25b1: shr r12, cl
    r12 = t261;

    // 0x1811d25b4: xor r12, r15
    r12 = t262;

    // 0x1811d25b7: imul r12, rdx
    r12 = t263;

    // 0x1811d25bb: xor r12, r9
    r12 = t264;

    // 0x1811d25c8: xor rcx, r12
    rcx = t265;

    // 0x1811d25cb: mov r15d, edi
    r15 = t266;

    // 0x1811d25ce: and r15d, r14d
    r15 = t267;

    // 0x1811d25d1: or rcx, rax
    rcx = t268;

    // 0x1811d25d4: sete al
    rax = t269;

    // 0x1811d25e1: xor rsi, rdx
    rsi = t270;

    // 0x1811d25e4: imul rsi, rdx
    rsi = t271;

    // 0x1811d25e8: mov rcx, rsi
    rcx = v11835;

    // 0x1811d25eb: shr rcx, 0x3c
    rcx = t272;

    // 0x1811d25ef: mov r13, rsi
    r13 = v11835;

    // 0x1811d25f2: shr r13, 0x20
    r13 = t273;

    // 0x1811d25f6: shr r13, cl
    r13 = t274;

    // 0x1811d25f9: xor r13, rsi
    r13 = t275;

    // 0x1811d25fc: imul r13, rdx
    r13 = t276;

    // 0x1811d2600: and r14b, al
    r14 = t277;

    // 0x1811d2603: xor r13, r9
    r13 = t278;

    // 0x1811d2618: sete cl
    rcx = t279;

    // 0x1811d261b: movzx eax, r14b
    rax = t280;

    // 0x1811d261f: and ecx, eax
    rcx = t281;

    // 0x1811d2621: mov rsi, rcx
    rsi = v11908;

    // 0x1811d2628: movzx edx, r15b
    rdx = t282;

    // 0x1811d2633: movzx eax, bl
    rax = t283;

    // 0x1811d263a: mov rcx, rax
    rcx = v11945;

    // 0x1811d263d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11163;

    // 0x1811d2641: or rcx, rdi
    rcx = t284;

    // 0x1811d2644: or rcx, rdx
    rcx = t285;

    // 0x1811d2647: or r10, rsi
    r10 = v11915;

    // 0x1811d2651: or rcx, qword ptr [rbp - 0x58]
    rcx = t286;

    // 0x1811d2655: or rcx, r10
    rcx = t287;

    // 0x1811d2666: imul rax, rcx
    rax = t288;

    // 0x1811d2674: add rcx, rax
    rcx = t289;

    // 0x1811d2677: mov rax, qword ptr [rbp - 0x80]
    rax = v10742;

    // 0x1811d267b: imul rcx, qword ptr [rax + 0x120]
    rcx = t290;

    // 0x1811d268a: mov rcx, qword ptr [rax]
    rcx = v8196;

    // 0x1811d2694: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x1811d269f: mov rcx, qword ptr [rax + 0x78]
    rcx = v9007;

    // 0x1811d26a7: mov rcx, qword ptr [rax + 0x80]
    rcx = v9155;

    // 0x1811d26b5: mov rcx, qword ptr [rax + 0xa0]
    rcx = v9259;

    // 0x1811d26c3: mov rbx, qword ptr [rax + 0xb8]
    rbx = v9294;

    // 0x1811d26ca: mov rdx, qword ptr [rax + 0xf8]
    rdx = v9581;

    // 0x1811d26d8: mov rdx, qword ptr [rax + 0x178]
    rdx = v10200;

    // 0x1811d26e3: mov rax, qword ptr [rax + 0x198]
    rax = v10418;

    // 0x1811d2702: mov eax, ebx
    rax = t291;

    // 0x1811d2704: and eax, r12d
    rax = t292;

    // 0x1811d2707: lea ecx, [rbx + 0x10]
    rcx = t293;

    // 0x1811d270a: and ecx, r12d
    rcx = t294;

    // 0x1811d270d: mov rdx, rbx
    rdx = v12117;

    // 0x1811d2710: shr rdx, 0x1d
    rdx = t295;

    // 0x1811d2714: mov r11d, edx
    r11 = t296;

    // 0x1811d2717: and r11d, r12d
    r11 = t297;

    // 0x1811d271c: adc edx, 0
    rdx = t298;

    // 0x1811d271f: mov eax, edx
    rax = t298;

    // 0x1811d2721: shl rdx, 0x1d
    rdx = t299;

    // 0x1811d2725: or rcx, rdx
    rcx = t300;

    // 0x1811d2728: and eax, r12d
    rax = t301;

    // 0x1811d272b: shr rbx, 0x3a
    rbx = t302;

    // 0x1811d2732: adc bl, 0
    rbx = t303;

    // 0x1811d2735: movzx eax, bl
    rax = t304;

    // 0x1811d2738: shl rax, 0x3a
    rax = t305;

    // 0x1811d2746: and rcx, rdx
    rcx = t306;

    // 0x1811d2749: or rcx, rax
    rcx = t307;

    // 0x1811d2753: sub rax, rcx
    rax = t308;

    // 0x1811d2756: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10811;

    // 0x1811d275a: imul rax, rsi
    rax = t309;

    // 0x1811d2773: mov r13, qword ptr [rbp - 0x60]
    r13 = v11243;

    // 0x1811d2777: xor rax, r13
    rax = t310;

    // 0x1811d277a: mov rdx, qword ptr [rbp - 8]
    rdx = v10828;

    // 0x1811d277e: sub rdx, rax
    rdx = t311;

    // 0x1811d278b: add rcx, rdx
    rcx = t312;

    // 0x1811d278e: imul rcx, rsi
    rcx = t313;

    // 0x1811d2792: add rax, qword ptr [rbp - 0x20]
    rax = t314;

    // 0x1811d2796: add rax, rcx
    rax = t315;

    // 0x1811d27b1: mov rbx, r14
    rbx = v12388;

    // 0x1811d27b4: xor rbx, rsi
    rbx = v12390;

    // 0x1811d27bb: mov rcx, rbx
    rcx = v12401;

    // 0x1811d27c2: mov r11, rbx
    r11 = v12401;

    // 0x1811d27c9: shr r11, cl
    r11 = v12416;

    // 0x1811d27d6: mov rdx, r14
    rdx = v12388;

    // 0x1811d27d9: xor rdx, rax
    rdx = v12430;

    // 0x1811d27e0: mov rcx, rdx
    rcx = v12441;

    // 0x1811d27e7: mov r10, rdx
    r10 = v12441;

    // 0x1811d27ee: shr r10, cl
    r10 = v12456;

    // 0x1811d2819: mov rdx, r14
    rdx = v12388;

    // 0x1811d281c: xor rdx, rax
    rdx = v12509;

    // 0x1811d2823: mov rcx, rdx
    rcx = v12520;

    // 0x1811d282a: mov r11, rdx
    r11 = v12520;

    // 0x1811d2855: mov r11, r14
    r11 = v12388;

    // 0x1811d2858: xor r11, rdx
    r11 = v12576;

    // 0x1811d285f: mov rcx, r11
    rcx = v12587;

    // 0x1811d2866: mov rbx, r11
    rbx = v12587;

    // 0x1811d2899: mov rdx, r14
    rdx = v12388;

    // 0x1811d289c: xor rdx, rax
    rdx = v12659;

    // 0x1811d28a3: mov rcx, rdx
    rcx = v12670;

    // 0x1811d28aa: mov r11, rdx
    r11 = v12670;

    // 0x1811d28dc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10779;

    // 0x1811d28e0: xor rdx, rax
    rdx = t316;

    // 0x1811d28e3: imul rdx, rax
    rdx = t317;

    // 0x1811d28e7: mov rcx, rdx
    rcx = v12747;

    // 0x1811d28ea: shr rcx, 0x3c
    rcx = t318;

    // 0x1811d28ee: mov r10, rdx
    r10 = v12747;

    // 0x1811d28f1: shr r10, 0x20
    r10 = t319;

    // 0x1811d28f5: shr r10, cl
    r10 = t320;

    // 0x1811d28ff: xor r10, rdx
    r10 = t321;

    // 0x1811d2902: imul r10, rax
    r10 = t322;

    // 0x1811d2906: xor r10, qword ptr [rbp - 0x28]
    r10 = t323;

    // 0x1811d2918: sub rcx, rsi
    rcx = v12816;

    // 0x1811d291b: imul rcx, rdi
    rcx = t324;

    // 0x1811d291f: add rcx, rsi
    rcx = v12826;

    // 0x1811d2922: sub r10, rcx
    r10 = t325;

    // 0x1811d292f: add rsi, r10
    rsi = t326;

    // 0x1811d2932: mov r15, qword ptr [rbp - 0x58]
    r15 = v11215;

    // 0x1811d2936: imul rsi, r15
    rsi = t327;

    // 0x1811d2946: mov r12, r13
    r12 = v12337;

    // 0x1811d294c: setb al
    rax = t328;

    // 0x1811d2953: add rsi, rcx
    rsi = t329;

    // 0x1811d2960: mov r10, qword ptr [rbp - 0x90]
    r10 = v11249;

    // 0x1811d2967: xor r10, rdx
    r10 = v12902;

    // 0x1811d296e: mov rcx, r10
    rcx = v12913;

    // 0x1811d2975: mov rax, r10
    rax = v12913;

    // 0x1811d2997: sub r8, rsi
    r8 = t330;

    // 0x1811d299a: mov r13, qword ptr [rbp - 0x68]
    r13 = v11945;

    // 0x1811d299e: imul r8, r13
    r8 = t331;

    // 0x1811d29a2: mov r10, rax
    r10 = v12953;

    // 0x1811d29a5: sub r10, rsi
    r10 = t332;

    // 0x1811d29a8: sub r10, r8
    r10 = t333;

    // 0x1811d29b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v11608;

    // 0x1811d29bc: mov rbx, rax
    rbx = v13007;

    // 0x1811d29bf: xor rbx, rdx
    rbx = t334;

    // 0x1811d29c2: imul rbx, rdx
    rbx = t335;

    // 0x1811d29c6: mov rcx, rbx
    rcx = v13018;

    // 0x1811d29c9: shr rcx, 0x3c
    rcx = t336;

    // 0x1811d29cd: mov r11, rbx
    r11 = v13018;

    // 0x1811d29d0: shr r11, 0x20
    r11 = t337;

    // 0x1811d29d4: shr r11, cl
    r11 = t338;

    // 0x1811d29e1: add rcx, r10
    rcx = t339;

    // 0x1811d29e4: xor r11, rbx
    r11 = t340;

    // 0x1811d29e7: imul r11, rdx
    r11 = t341;

    // 0x1811d29eb: xor r11, r9
    r11 = t342;

    // 0x1811d29ee: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11558;

    // 0x1811d29f6: lea rdx, [r8 + rcx]
    rdx = v12983;

    // 0x1811d29fa: add rdx, rsi
    rdx = t343;

    // 0x1811d29fd: sub r11, rsi
    r11 = t344;

    // 0x1811d2a00: sub r11, r8
    r11 = t345;

    // 0x1811d2a03: sub r11, rcx
    r11 = v13099;

    // 0x1811d2a10: sub rcx, rdx
    rcx = t346;

    // 0x1811d2a13: mov r9, qword ptr [rbp - 0x98]
    r9 = v11930;

    // 0x1811d2a1a: imul rcx, r9
    rcx = t347;

    // 0x1811d2a1e: sub r11, rcx
    r11 = t348;

    // 0x1811d2a2b: add rsi, r11
    rsi = t349;

    // 0x1811d2a2e: add rdx, qword ptr [rbp - 0x88]
    rdx = t350;

    // 0x1811d2a35: add rdx, rcx
    rdx = t351;

    // 0x1811d2a42: add rcx, rdx
    rcx = t352;

    // 0x1811d2a45: mov r11, qword ptr [rbp - 0x38]
    r11 = v11908;

    // 0x1811d2a49: imul rsi, r11
    rsi = t353;

    // 0x1811d2a4d: add rcx, rsi
    rcx = t354;

    // 0x1811d2a5e: mov rsi, r12
    rsi = v12871;

    // 0x1811d2a61: xor rcx, r12
    rcx = t355;

    // 0x1811d2a64: mov r8, qword ptr [rbp - 0x10]
    r8 = v10779;

    // 0x1811d2a68: sub r8, rcx
    r8 = t356;

    // 0x1811d2a75: add rdx, r8
    rdx = t357;

    // 0x1811d2a82: add rbx, rcx
    rbx = t358;

    // 0x1811d2a85: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12001;

    // 0x1811d2a89: mov r8, qword ptr [rbp - 8]
    r8 = v12776;

    // 0x1811d2a8d: or rcx, r8
    rcx = v13241;

    // 0x1811d2a94: imul rdx, rcx
    rdx = t359;

    // 0x1811d2a98: add rbx, rdx
    rbx = t360;

    // 0x1811d2a9f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12078;

    // 0x1811d2aa3: sub rdx, r14
    rdx = v13286;

    // 0x1811d2aa6: mov rcx, r15
    rcx = v12856;

    // 0x1811d2aa9: or rcx, qword ptr [rbp - 0x50]
    rcx = t361;

    // 0x1811d2aad: or rcx, r8
    rcx = v13298;

    // 0x1811d2ab0: imul rcx, rdx
    rcx = t362;

    // 0x1811d2ab4: mov r15, rdx
    r15 = v13288;

    // 0x1811d2ab7: sub rax, r14
    rax = v13007;

    // 0x1811d2aba: lea rdx, [rcx + r14]
    rdx = v13312;

    // 0x1811d2abe: sub rax, rcx
    rax = t363;

    // 0x1811d2ac1: sub r15, rcx
    r15 = t364;

    // 0x1811d2ac4: imul rax, r13
    rax = t365;

    // 0x1811d2ac8: add rdx, rax
    rdx = t366;

    // 0x1811d2acb: sub r15, rax
    r15 = t367;

    // 0x1811d2ace: mov r8, r11
    r8 = v13175;

    // 0x1811d2ad1: or r8, r9
    r8 = t368;

    // 0x1811d2ad4: mov rcx, rdi
    rcx = v13075;

    // 0x1811d2ad7: or rcx, r8
    rcx = v13366;

    // 0x1811d2ade: imul r15, rcx
    r15 = t369;

    // 0x1811d2ae2: add r15, rdx
    r15 = t370;

    // 0x1811d2ae9: mov ecx, esi
    rcx = t371;

    // 0x1811d2aeb: not cl
    rcx = t372;

    // 0x1811d2aed: movzx r14d, cl
    r14 = t373;

    // 0x1811d2af1: and r14d, 1
    r14 = t374;

    // 0x1811d2af5: or r14, qword ptr [rbp - 0x18]
    r14 = t375;

    // 0x1811d2af9: or r14, r9
    r14 = t376;

    // 0x1811d2afc: or r14, qword ptr [rbp - 0xc0]
    r14 = t377;

    // 0x1811d2b03: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12132;

    // 0x1811d2b07: mov rax, qword ptr [rbp - 0xb8]
    rax = v12091;

    // 0x1811d2b0e: sub rax, rsi
    rax = t378;

    // 0x1811d2b11: imul r14, rax
    r14 = t379;

    // 0x1811d2b15: mov rax, qword ptr [rbp - 0x48]
    rax = v12145;

    // 0x1811d2b19: mov r9, qword ptr [rbp - 0xb0]
    r9 = v12104;

    // 0x1811d2b20: sub rax, r9
    rax = t380;

    // 0x1811d2b23: imul rax, r8
    rax = t381;

    // 0x1811d2b27: mov r10, rax
    r10 = v13482;

    // 0x1811d2b34: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v12322;

    // 0x1811d2b3b: mov rax, rbx
    rax = v13490;

    // 0x1811d2b41: mov r8, qword ptr [rbp - 0xc8]
    r8 = v12119;

    // 0x1811d2b4e: mov rdi, rax
    rdi = v13510;

    // 0x1811d2b51: mov r11, rdx
    r11 = v13511;

    // 0x1811d2b54: add r10, r9
    r10 = t382;

    // 0x1811d2b5b: mov rcx, r8
    rcx = v13501;

    // 0x1811d2b5e: mov r10, r8
    r10 = v13501;

    // 0x1811d2b65: mov rax, rbx
    rax = v13490;

    // 0x1811d2b6b: mov r8, rax
    r8 = v13551;

    // 0x1811d2b6e: mov r9, rdx
    r9 = v13552;

    // 0x1811d2b71: add r14, rsi
    r14 = t383;

    // 0x1811d2b78: mov rax, rbx
    rax = v13568;

    // 0x1811d2b7e: mov rsi, rdx
    rsi = v13578;

    // 0x1811d2b81: mov rdx, rax
    rdx = v13577;

    // 0x1811d2b84: add rdx, r8
    rdx = v13556;

    // 0x1811d2b93: add rdx, rdi
    rdx = v13515;

    // 0x1811d2bd4: mov rcx, rdx
    rcx = v13616;

    // 0x1811d2c8f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10742;

    // 0x1811d2c93: mov r15, qword ptr [rbp - 0x20]
    r15 = v13181;

    // 0x1811d2c9a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13267;

    // 0x1811d2ca2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13397;

    // 0x1811d2cb1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13519;

    // 0x1811d2cbc: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12037;

    // 0x1811d2cca: mov r14, rdx
    r14 = v13989;

    // 0x1811d2cfe: mov rax, qword ptr [rbp - 0x90]
    rax = v11249;

    // 0x1811d2d08: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13245;

    // 0x1811d2d0c: imul rax, rsi
    rax = t384;

    // 0x1811d2d10: add rax, r10
    rax = t385;

    // 0x1811d2d24: xor rax, qword ptr [rbp - 0x60]
    rax = t386;

    // 0x1811d2d28: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12132;

    // 0x1811d2d2c: sub rdx, rax
    rdx = t387;

    // 0x1811d2d39: add rcx, rdx
    rcx = t388;

    // 0x1811d2d3c: imul rcx, rsi
    rcx = t389;

    // 0x1811d2d4a: add rdx, rax
    rdx = t390;

    // 0x1811d2d4d: add rdx, rcx
    rdx = t391;

    // 0x1811d2d6f: add rcx, qword ptr [rbp - 0x88]
    rcx = t392;

    // 0x1811d2d76: mov r9, qword ptr [rbp - 0x70]
    r9 = v11558;

    // 0x1811d2d7e: add rcx, rax
    rcx = v14260;

    // 0x1811d2d92: mov rax, qword ptr [rbp - 8]
    rax = v12776;

    // 0x1811d2d9a: add rcx, qword ptr [rbp - 0xd8]
    rcx = v12065;

    // 0x1811d2db9: add rax, rdx
    rax = v14315;

    // 0x1811d2dbc: imul rax, qword ptr [rbp - 0x50]
    rax = t393;

    // 0x1811d2dc1: sub rdx, rax
    rdx = t394;

    // 0x1811d2dce: add rsi, rdx
    rsi = t395;

    // 0x1811d2dd1: imul rsi, qword ptr [rbp - 0x58]
    rsi = t396;

    // 0x1811d2dd6: sub rdx, rsi
    rdx = t397;

    // 0x1811d2de3: add rdi, rdx
    rdi = t398;

    // 0x1811d2de6: imul rdi, qword ptr [rbp - 0x68]
    rdi = t399;

    // 0x1811d2deb: sub rdx, rdi
    rdx = t400;

    // 0x1811d2df8: add r8, rdx
    r8 = t401;

    // 0x1811d2dff: sub rdx, r8
    rdx = v14373;

    // 0x1811d2e0c: add r9, rdx
    r9 = t402;

    // 0x1811d2e0f: imul r9, qword ptr [rbp - 0x38]
    r9 = t403;

    // 0x1811d2e14: add rax, rcx
    rax = t404;

    // 0x1811d2e17: add rax, rsi
    rax = t405;

    // 0x1811d2e1a: add rax, rdi
    rax = t406;

    // 0x1811d2e1d: add rax, r8
    rax = v14433;

    // 0x1811d2e20: add rax, r9
    rax = t407;

    // 0x1811d2e2d: add rcx, rax
    rcx = t408;

    // 0x1811d2e30: add rcx, r15
    rcx = t409;

    // 0x1811d2e33: mov r12, r14
    r12 = v14067;

    // 0x1811d2e3d: pop rbp
    rbp = v10752;

    // 0x1803e903b: mov rsp, r12
    rsp = v14475;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14004;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8826;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14017;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13560;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14041;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9294;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9429;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9546;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9581;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14054;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9824;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14167;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14229;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e904b: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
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
    *(uint8_t*)0x7fff001fee7f = t417;
    *(uint8_t*)0x7fff001fee7e = t418;
    *(uint8_t*)0x7fff001fee7d = t419;
    *(uint8_t*)0x7fff001fee7c = t420;
    *(uint8_t*)0x7fff001fee7b = t421;
    *(uint8_t*)0x7fff001fee7a = t422;
    *(uint8_t*)0x7fff001fee79 = t423;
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
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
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
    *(uint8_t*)0x7fff001feebf = t431;
    *(uint8_t*)0x7fff001feebe = t432;
    *(uint8_t*)0x7fff001feebd = t433;
    *(uint8_t*)0x7fff001feebc = t434;
    *(uint8_t*)0x7fff001feebb = t435;
    *(uint8_t*)0x7fff001feeba = t436;
    *(uint8_t*)0x7fff001feeb9 = t437;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t438;
    *(uint8_t*)0x7fff001feec6 = t439;
    *(uint8_t*)0x7fff001feec5 = t440;
    *(uint8_t*)0x7fff001feec4 = t441;
    *(uint8_t*)0x7fff001feec3 = t442;
    *(uint8_t*)0x7fff001feec2 = t443;
    *(uint8_t*)0x7fff001feec1 = t444;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t445;
    *(uint8_t*)0x7fff001feee6 = t446;
    *(uint8_t*)0x7fff001feee5 = t447;
    *(uint8_t*)0x7fff001feee4 = t448;
    *(uint8_t*)0x7fff001feee3 = t449;
    *(uint8_t*)0x7fff001feee2 = t450;
    *(uint8_t*)0x7fff001feee1 = t451;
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
    *(uint8_t*)0x7fff001feeff = t452;
    *(uint8_t*)0x7fff001feefe = t453;
    *(uint8_t*)0x7fff001feefd = t454;
    *(uint8_t*)0x7fff001feefc = t455;
    *(uint8_t*)0x7fff001feefb = t456;
    *(uint8_t*)0x7fff001feefa = t457;
    *(uint8_t*)0x7fff001feef9 = t458;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t459;
    *(uint8_t*)0x7fff001fef0e = t460;
    *(uint8_t*)0x7fff001fef0d = t461;
    *(uint8_t*)0x7fff001fef0c = t462;
    *(uint8_t*)0x7fff001fef0b = t463;
    *(uint8_t*)0x7fff001fef0a = t464;
    *(uint8_t*)0x7fff001fef09 = t465;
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
    *(uint8_t*)0x7fff001fef37 = t466;
    *(uint8_t*)0x7fff001fef36 = t467;
    *(uint8_t*)0x7fff001fef35 = t468;
    *(uint8_t*)0x7fff001fef34 = t469;
    *(uint8_t*)0x7fff001fef33 = t470;
    *(uint8_t*)0x7fff001fef32 = t471;
    *(uint8_t*)0x7fff001fef31 = t472;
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
    *(uint8_t*)0x7fff001fef67 = t473;
    *(uint8_t*)0x7fff001fef66 = t474;
    *(uint8_t*)0x7fff001fef65 = t475;
    *(uint8_t*)0x7fff001fef64 = t476;
    *(uint8_t*)0x7fff001fef63 = t477;
    *(uint8_t*)0x7fff001fef62 = t478;
    *(uint8_t*)0x7fff001fef61 = t479;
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
    *(uint8_t*)0x7fff001fef7f = t480;
    *(uint8_t*)0x7fff001fef7e = t481;
    *(uint8_t*)0x7fff001fef7d = t482;
    *(uint8_t*)0x7fff001fef7c = t483;
    *(uint8_t*)0x7fff001fef7b = t484;
    *(uint8_t*)0x7fff001fef7a = t485;
    *(uint8_t*)0x7fff001fef79 = t486;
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
    *(uint8_t*)0x7fff001fefbf = t487;
    *(uint8_t*)0x7fff001fefbe = t488;
    *(uint8_t*)0x7fff001fefbd = t489;
    *(uint8_t*)0x7fff001fefbc = t490;
    *(uint8_t*)0x7fff001fefbb = t491;
    *(uint8_t*)0x7fff001fefba = t492;
    *(uint8_t*)0x7fff001fefb9 = t493;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d338f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18090214b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18090215c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c834e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t487;
    *(uint8_t*)0x7fff001fee36 = t488;
    *(uint8_t*)0x7fff001fee35 = t489;
    *(uint8_t*)0x7fff001fee34 = t490;
    *(uint8_t*)0x7fff001fee33 = t491;
    *(uint8_t*)0x7fff001fee32 = t492;
    *(uint8_t*)0x7fff001fee31 = t493;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c8350c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6c50f38a2c682e9;

    // 0x180c8351f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6c50f38a2c682ea;

    // 0x180c83537: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180c83547: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2853;

    // 0x180c8355f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2836;

    // 0x180c835b4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf7ecf9ded985dd54;

    // 0x180c835ba: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2988;

    // 0x180c835da: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x3a9000;

    // 0x180c835f3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3040;

    // 0x180c835fb: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x134587;

    // 0x180c835fe: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x308;

    // 0x180c83618: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3117;

    // 0x180c8361c: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8362b: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3153;

    // 0x180c83636: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t494;
    *(uint8_t*)0x7fff001fed1e = t495;
    *(uint8_t*)0x7fff001fed1d = t496;
    *(uint8_t*)0x7fff001fed1c = t497;
    *(uint8_t*)0x7fff001fed1b = t498;
    *(uint8_t*)0x7fff001fed1a = t499;
    *(uint8_t*)0x7fff001fed19 = t500;
    *(uint64_t*)0x7fff001fed18 = v3166;

    // 0x180c83641: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t501;
    *(uint8_t*)0x7fff001fed06 = t502;
    *(uint8_t*)0x7fff001fed05 = t503;
    *(uint8_t*)0x7fff001fed04 = t504;
    *(uint8_t*)0x7fff001fed03 = t505;
    *(uint8_t*)0x7fff001fed02 = t506;
    *(uint8_t*)0x7fff001fed01 = t507;
    *(uint64_t*)0x7fff001fed00 = v3179;

    // 0x180c8364c: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3192;

    // 0x180c83657: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t508;
    *(uint8_t*)0x7fff001fecee = t509;
    *(uint8_t*)0x7fff001feced = t510;
    *(uint8_t*)0x7fff001fecec = t511;
    *(uint8_t*)0x7fff001feceb = t512;
    *(uint8_t*)0x7fff001fecea = t513;
    *(uint8_t*)0x7fff001fece9 = t514;
    *(uint64_t*)0x7fff001fece8 = v3205;

    // 0x180c83665: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t515;
    *(uint8_t*)0x7fff001fece6 = t516;
    *(uint8_t*)0x7fff001fece5 = t517;
    *(uint8_t*)0x7fff001fece4 = t518;
    *(uint8_t*)0x7fff001fece3 = t519;
    *(uint8_t*)0x7fff001fece2 = t520;
    *(uint8_t*)0x7fff001fece1 = t521;
    *(uint64_t*)0x7fff001fece0 = v3218;

    // 0x180c83673: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t522;
    *(uint8_t*)0x7fff001fed86 = t523;
    *(uint8_t*)0x7fff001fed85 = t524;
    *(uint8_t*)0x7fff001fed84 = t525;
    *(uint8_t*)0x7fff001fed83 = t526;
    *(uint8_t*)0x7fff001fed82 = t527;
    *(uint8_t*)0x7fff001fed81 = t528;
    *(uint64_t*)0x7fff001fed80 = v3231;

    // 0x180c83681: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t529;
    *(uint8_t*)0x7fff001fecde = t530;
    *(uint8_t*)0x7fff001fecdd = t531;
    *(uint8_t*)0x7fff001fecdc = t532;
    *(uint8_t*)0x7fff001fecdb = t533;
    *(uint8_t*)0x7fff001fecda = t534;
    *(uint8_t*)0x7fff001fecd9 = t535;
    *(uint64_t*)0x7fff001fecd8 = v3244;

    // 0x180c8368f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t536;
    *(uint8_t*)0x7fff001fecd6 = t537;
    *(uint8_t*)0x7fff001fecd5 = t538;
    *(uint8_t*)0x7fff001fecd4 = t539;
    *(uint8_t*)0x7fff001fecd3 = t540;
    *(uint8_t*)0x7fff001fecd2 = t541;
    *(uint8_t*)0x7fff001fecd1 = t542;
    *(uint64_t*)0x7fff001fecd0 = v3257;

    // 0x180c8369d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t543;
    *(uint8_t*)0x7fff001fecce = t544;
    *(uint8_t*)0x7fff001feccd = t545;
    *(uint8_t*)0x7fff001feccc = t546;
    *(uint8_t*)0x7fff001feccb = t547;
    *(uint8_t*)0x7fff001fecca = t548;
    *(uint8_t*)0x7fff001fecc9 = t549;
    *(uint64_t*)0x7fff001fecc8 = v3270;

    // 0x180c836ab: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3283;

    // 0x180c836b9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t550;
    *(uint8_t*)0x7fff001fecfe = t551;
    *(uint8_t*)0x7fff001fecfd = t552;
    *(uint8_t*)0x7fff001fecfc = t553;
    *(uint8_t*)0x7fff001fecfb = t554;
    *(uint8_t*)0x7fff001fecfa = t555;
    *(uint8_t*)0x7fff001fecf9 = t556;
    *(uint64_t*)0x7fff001fecf8 = v3296;

    // 0x180c836c7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t557;
    *(uint8_t*)0x7fff001fecc6 = t558;
    *(uint8_t*)0x7fff001fecc5 = t559;
    *(uint8_t*)0x7fff001fecc4 = t560;
    *(uint8_t*)0x7fff001fecc3 = t561;
    *(uint8_t*)0x7fff001fecc2 = t562;
    *(uint8_t*)0x7fff001fecc1 = t563;
    *(uint64_t*)0x7fff001fecc0 = v3309;

    // 0x180c836d5: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3322;

    // 0x180c836e3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3335;

    // 0x180c836f1: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3348;

    // 0x180c836ff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t564;
    *(uint8_t*)0x7fff001fedae = t565;
    *(uint8_t*)0x7fff001fedad = t566;
    *(uint8_t*)0x7fff001fedac = t567;
    *(uint8_t*)0x7fff001fedab = t568;
    *(uint8_t*)0x7fff001fedaa = t569;
    *(uint8_t*)0x7fff001feda9 = t570;
    *(uint64_t*)0x7fff001feda8 = v3361;

    // 0x180c8370d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3374;

    // 0x180c8371b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3387;

    // 0x180c8372c: mov qword ptr [rcx + r10], r14
    *(uint64_t*)0x7fff001fed50 = v2938;

    // 0x180c83750: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2838;

    // 0x180c837ad: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x6d;
    *(uint8_t*)0x7fff001fed55 = 0x15;
    *(uint8_t*)0x7fff001fed54 = 0xc5;
    *(uint8_t*)0x7fff001fed53 = 0x92;
    *(uint8_t*)0x7fff001fed52 = 0x7f;
    *(uint64_t*)0x7fff001fed50 = v3554;

    // 0x180c837bb: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2927;

    // 0x180c83806: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x510;

    // 0x180c83822: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c83839: mov word ptr [r9 + rax], cx
    *(uint8_t*)0x7fff001fed51 = 0xa;
    *(uint16_t*)0x7fff001fed50 = 0xa8c;

    // 0x180c8386b: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x528;

    // 0x180c8387f: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c838b0: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x3a9000;

    // 0x180c838c6: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x134587;

    // 0x180c838f6: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x3a9000;

    // 0x180c8390b: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x134587;

    // 0x180c83941: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x540;

    // 0x180c83958: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c83989: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4117;

    // 0x180c83995: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x548;

    // 0x180c839ae: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c83a13: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x550;

    // 0x180c83a28: cmp edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c83a3c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x23;
    *(uint8_t*)0x7fff001fed16 = 0x6d;
    *(uint8_t*)0x7fff001fed15 = 0x15;
    *(uint8_t*)0x7fff001fed14 = 0xc5;
    *(uint8_t*)0x7fff001fed13 = 0x92;
    *(uint8_t*)0x7fff001fed12 = 0x7f;
    *(uint8_t*)0x7fff001fed11 = 0xa;
    *(uint64_t*)0x7fff001fed10 = v4449;

    // 0x180c83a47: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x23;
    *(uint8_t*)0x7fff001fecf6 = 0x6d;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0xc5;
    *(uint8_t*)0x7fff001fecf3 = 0x92;
    *(uint8_t*)0x7fff001fecf2 = 0x7f;
    *(uint8_t*)0x7fff001fecf1 = 0xa;
    *(uint64_t*)0x7fff001fecf0 = v4462;

    // 0x180c83a52: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4475;

    // 0x180c83a5a: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4488;

    // 0x180c83a6c: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x23;
    *(uint8_t*)0x7fff001fed0e = 0x6d;
    *(uint8_t*)0x7fff001fed0d = 0x15;
    *(uint8_t*)0x7fff001fed0c = 0xc5;
    *(uint8_t*)0x7fff001fed0b = 0x92;
    *(uint8_t*)0x7fff001fed0a = 0x7f;
    *(uint8_t*)0x7fff001fed09 = 0xa;
    *(uint64_t*)0x7fff001fed08 = v4511;

    // 0x180c83be4: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4940;

    // 0x180c83c20: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4606;

    // 0x180c83c2a: cmp rax, 1
    *(bytes<0>*)<sym> = 0x26d80f573;

    // 0x180c83c40: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x26d80f574;

    // 0x180c83c6f: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4953;

    // 0x180c83cd4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5240;

    // 0x180c83ce3: cmp rcx, r9
    *(bytes<0>*)<sym> = t571;

    // 0x180c83ce6: adc r11d, 0
    *(bytes<0>*)<sym> = t572;

    // 0x180c83cea: cmp rcx, 1
    *(bytes<0>*)<sym> = t573;

    // 0x180c83cf1: sbb esi, -1
    *(bytes<0>*)<sym> = t574;

    // 0x180c83d18: dec esi
    *(bytes<0>*)<sym> = t575;

    // 0x180c83d1a: shr esi, 0x16
    *(bytes<0>*)<sym> = t576;

    // 0x180c83d1d: and esi, 1
    *(bytes<0>*)<sym> = t577;

    // 0x180c83d24: mov r13d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x180c83e1d: movzx eax, bl
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x180c83e20: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t581;
    *(uint8_t*)0x7fff001fedbe = t582;
    *(uint8_t*)0x7fff001fedbd = t583;
    *(uint8_t*)0x7fff001fedbc = t584;
    *(uint8_t*)0x7fff001fedbb = t585;
    *(uint8_t*)0x7fff001fedba = t586;
    *(uint8_t*)0x7fff001fedb9 = t587;
    *(uint64_t*)0x7fff001fedb8 = v5688;

    // 0x180c83e58: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x3a9000;

    // 0x180c83e72: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x134587;

    // 0x180c83ec3: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5926;

    // 0x180c83eeb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c83efb: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5990;

    // 0x180c83f33: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6030;

    // 0x180c83fa9: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffffffff24fc0000;

    // 0x180c83feb: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xfffffffdeae80000;

    // 0x180c8401b: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffe;

    // 0x180c8403c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6453;

    // 0x180c84046: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x324fc0000;

    // 0x180c84054: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x46;
    *(uint8_t*)0x7fff001fed3e = 0xda;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0x88;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6503;

    // 0x180c84062: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x3;
    *(uint8_t*)0x7fff001fed33 = 0x24;
    *(uint8_t*)0x7fff001fed32 = 0xfe;
    *(uint8_t*)0x7fff001fed31 = 0x15;
    *(uint64_t*)0x7fff001fed30 = v6523;

    // 0x180c84074: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x3;
    *(uint8_t*)0x7fff001fed23 = 0x24;
    *(uint8_t*)0x7fff001fed22 = 0xfe;
    *(uint8_t*)0x7fff001fed21 = 0x15;
    *(uint64_t*)0x7fff001fed20 = v6551;

    // 0x180c8407e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6569;

    // 0x180c84082: cmp rdi, 2
    *(bytes<0>*)<sym> = 0x324fe1518;

    // 0x180c8408c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x8;
    *(uint8_t*)0x7fff001fed2a = 0xdb;
    *(uint8_t*)0x7fff001fed29 = 0x45;
    *(uint64_t*)0x7fff001fed28 = v6597;

    // 0x180c8419a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6937;

    // 0x180c84214: cmp edx, esi
    *(bytes<0>*)<sym> = 0x3a9000;

    // 0x180c8422d: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x134587;

    // 0x180c842ce: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7197;

    // 0x180c8436f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7487;

    // 0x180c84392: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7521;

    // 0x180c843ae: movzx ecx, cl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x180c843b1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t590;
    *(uint8_t*)0x7fff001fedfe = t591;
    *(uint8_t*)0x7fff001fedfd = t592;
    *(uint8_t*)0x7fff001fedfc = t593;
    *(uint8_t*)0x7fff001fedfb = t594;
    *(uint8_t*)0x7fff001fedfa = t595;
    *(uint8_t*)0x7fff001fedf9 = t596;
    *(uint64_t*)0x7fff001fedf8 = v7565;

    // 0x180c843d8: movzx eax, sil
    *(bytes<0>*)<sym> = t580;

    // 0x180c843dc: and eax, edx
    *(bytes<0>*)<sym> = t597;

    // 0x180c843de: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t598;
    *(uint8_t*)0x7fff001fee06 = t599;
    *(uint8_t*)0x7fff001fee05 = t600;
    *(uint8_t*)0x7fff001fee04 = t601;
    *(uint8_t*)0x7fff001fee03 = t602;
    *(uint8_t*)0x7fff001fee02 = t603;
    *(uint8_t*)0x7fff001fee01 = t604;
    *(uint64_t*)0x7fff001fee00 = v7624;

    // 0x180c8446a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7783;

    // 0x180c8447e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x269cd316e1e6d6ee;

    // 0x180c844c8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbdc7f9262f847432;

    // 0x180c844cf: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v7898;

    // 0x180c84517: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfc059cd168901b38;

    // 0x180c8451d: mov dword ptr [rbp - 0x8c], edx
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180c8454f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v8060;

    // 0x180c84599: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8174;

    // 0x180c845b9: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v8216;

    // 0x180c845e0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c845e7: cmp rcx, rdx
    *(bytes<0>*)<sym> = v8283;

    // 0x180c8461a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c8462c: cmp rax, rdi
    *(bytes<0>*)<sym> = v8360;

    // 0x180c84728: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd2ec8fa694c24782;

    // 0x180c84732: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v8196;

    // 0x180c84735: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v8238;

    // 0x180c8477a: mov qword ptr [r15 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t619;
    *(uint8_t*)0x7fff001fee7e = t620;
    *(uint8_t*)0x7fff001fee7d = t621;
    *(uint8_t*)0x7fff001fee7c = t622;
    *(uint8_t*)0x7fff001fee7b = t623;
    *(uint8_t*)0x7fff001fee7a = t624;
    *(uint8_t*)0x7fff001fee79 = t625;
    *(uint64_t*)0x7fff001fee78 = v8826;

    // 0x180c847ad: and r9d, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x180c847c7: cmp rdi, r8
    *(bytes<0>*)<sym> = t627;

    // 0x180c847ca: adc r11d, r10d
    *(bytes<0>*)<sym> = t628;

    // 0x180c847d0: cmp rdi, rsi
    *(bytes<0>*)<sym> = t629;

    // 0x180c847d3: sbb r11d, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x180c847ee: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t631;
    *(uint8_t*)0x7fff001feebe = t632;
    *(uint8_t*)0x7fff001feebd = t633;
    *(uint8_t*)0x7fff001feebc = t634;
    *(uint8_t*)0x7fff001feebb = t635;
    *(uint8_t*)0x7fff001feeba = t636;
    *(uint8_t*)0x7fff001feeb9 = t637;
    *(uint64_t*)0x7fff001feeb8 = v9007;

    // 0x180c84807: cmp rsi, qword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = 0x29;

    // 0x180c8481c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9078;

    // 0x180c84850: mov qword ptr [r15 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v9155;

    // 0x180c848a4: mov qword ptr [r15 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t645;
    *(uint8_t*)0x7fff001feee6 = t646;
    *(uint8_t*)0x7fff001feee5 = t647;
    *(uint8_t*)0x7fff001feee4 = t648;
    *(uint8_t*)0x7fff001feee3 = t649;
    *(uint8_t*)0x7fff001feee2 = t650;
    *(uint8_t*)0x7fff001feee1 = t651;
    *(uint64_t*)0x7fff001feee0 = v9259;

    // 0x180c848bf: mov qword ptr [r15 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t652;
    *(uint8_t*)0x7fff001feefe = t653;
    *(uint8_t*)0x7fff001feefd = t654;
    *(uint8_t*)0x7fff001feefc = t655;
    *(uint8_t*)0x7fff001feefb = t656;
    *(uint8_t*)0x7fff001feefa = t657;
    *(uint8_t*)0x7fff001feef9 = t658;
    *(uint64_t*)0x7fff001feef8 = v9294;

    // 0x180c848fc: mov qword ptr [r15 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9364;

    // 0x180c84927: mov qword ptr [r15 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t659;
    *(uint8_t*)0x7fff001fef0e = t660;
    *(uint8_t*)0x7fff001fef0d = t661;
    *(uint8_t*)0x7fff001fef0c = t662;
    *(uint8_t*)0x7fff001fef0b = t663;
    *(uint8_t*)0x7fff001fef0a = t664;
    *(uint8_t*)0x7fff001fef09 = t665;
    *(uint64_t*)0x7fff001fef08 = v9429;

    // 0x180c84933: mov edx, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x180c8494d: movzx ecx, cl
    *(bytes<0>*)<sym> = t667;
    *(bytes<0>*)<sym> = t668;

    // 0x180c84950: and ecx, 1
    *(bytes<0>*)<sym> = t669;

    // 0x180c84953: or ecx, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x180c84974: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t671;
    *(uint8_t*)0x7fff001fef36 = t672;
    *(uint8_t*)0x7fff001fef35 = t673;
    *(uint8_t*)0x7fff001fef34 = t674;
    *(uint8_t*)0x7fff001fef33 = t675;
    *(uint8_t*)0x7fff001fef32 = t676;
    *(uint8_t*)0x7fff001fef31 = t677;
    *(uint64_t*)0x7fff001fef30 = v9546;

    // 0x180c84993: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9581;

    // 0x180c8499f: mov esi, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x180c849a2: and esi, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x180c849a4: lea edi, [r14 + 1]
    *(bytes<0>*)<sym> = t680;

    // 0x180c849a8: and edi, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x180c849aa: mov edx, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x180c849ad: shr edx, 0x15
    *(bytes<0>*)<sym> = t682;

    // 0x180c849b0: cmp edi, esi
    *(bytes<0>*)<sym> = t683;

    // 0x180c849b6: shl edx, 0x15
    *(bytes<0>*)<sym> = t684;

    // 0x180c849b9: or edx, edi
    *(bytes<0>*)<sym> = t685;

    // 0x180c84a25: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t686;
    *(uint8_t*)0x7fff001fef66 = t687;
    *(uint8_t*)0x7fff001fef65 = t688;
    *(uint8_t*)0x7fff001fef64 = t689;
    *(uint8_t*)0x7fff001fef63 = t690;
    *(uint8_t*)0x7fff001fef62 = t691;
    *(uint8_t*)0x7fff001fef61 = t692;
    *(uint64_t*)0x7fff001fef60 = v9787;

    // 0x180c84aa0: mov qword ptr [r15 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t693;
    *(uint8_t*)0x7fff001fef7e = t694;
    *(uint8_t*)0x7fff001fef7d = t695;
    *(uint8_t*)0x7fff001fef7c = t696;
    *(uint8_t*)0x7fff001fef7b = t697;
    *(uint8_t*)0x7fff001fef7a = t698;
    *(uint8_t*)0x7fff001fef79 = t699;
    *(uint64_t*)0x7fff001fef78 = v9824;

    // 0x180c84aa7: mov qword ptr [r15 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9919;

    // 0x180c84aae: mov qword ptr [r15 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9911;

    // 0x180c84b34: mov qword ptr [r15 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v10129;

    // 0x180c84b7f: mov qword ptr [r8 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t700;
    *(uint8_t*)0x7fff001fefbe = t701;
    *(uint8_t*)0x7fff001fefbd = t702;
    *(uint8_t*)0x7fff001fefbc = t703;
    *(uint8_t*)0x7fff001fefbb = t704;
    *(uint8_t*)0x7fff001fefba = t705;
    *(uint8_t*)0x7fff001fefb9 = t706;
    *(uint64_t*)0x7fff001fefb8 = v10200;

    // 0x180c84bca: mov qword ptr [r8 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10274;

    // 0x180c84bd1: mov qword ptr [r8 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10266;

    // 0x180c84c4d: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t707;
    *(uint8_t*)0x7fff001fefde = t708;
    *(uint8_t*)0x7fff001fefdd = t709;
    *(uint8_t*)0x7fff001fefdc = t710;
    *(uint8_t*)0x7fff001fefdb = t711;
    *(uint8_t*)0x7fff001fefda = t712;
    *(uint8_t*)0x7fff001fefd9 = t713;
    *(uint64_t*)0x7fff001fefd8 = v10418;

    // 0x180c84ca8: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t714;
    *(uint8_t*)0x7fff001fefe6 = t715;
    *(uint8_t*)0x7fff001fefe5 = t716;
    *(uint8_t*)0x7fff001fefe4 = t717;
    *(uint8_t*)0x7fff001fefe3 = t718;
    *(uint8_t*)0x7fff001fefe2 = t719;
    *(uint8_t*)0x7fff001fefe1 = t720;
    *(uint64_t*)0x7fff001fefe0 = v10506;

    // 0x180c84cdc: mov qword ptr [r8 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0xbf;
    *(uint64_t*)0x7fff001fefe8 = v10559;

    // 0x1811d2252: push rbp
    *(uint8_t*)0x7fff001fee37 = t721;
    *(uint8_t*)0x7fff001fee36 = t722;
    *(uint8_t*)0x7fff001fee35 = t723;
    *(uint8_t*)0x7fff001fee34 = t724;
    *(uint8_t*)0x7fff001fee33 = t725;
    *(uint8_t*)0x7fff001fee32 = t726;
    *(uint8_t*)0x7fff001fee31 = t727;
    *(uint64_t*)0x7fff001fee30 = v10752;

    // 0x1811d2283: cmp rdx, rax
    *(bytes<0>*)<sym> = t728;

    // 0x1811d2295: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10813;

    // 0x1811d22a3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10828;

    // 0x1811d232c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t729;
    *(uint8_t*)0x7fff001fee26 = t730;
    *(uint8_t*)0x7fff001fee25 = t731;
    *(uint8_t*)0x7fff001fee24 = t732;
    *(uint8_t*)0x7fff001fee23 = t733;
    *(uint8_t*)0x7fff001fee22 = t734;
    *(uint8_t*)0x7fff001fee21 = t735;
    *(uint64_t*)0x7fff001fee20 = v10779;

    // 0x1811d235f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t736;
    *(uint8_t*)0x7fff001fee0e = t737;
    *(uint8_t*)0x7fff001fee0d = t738;
    *(uint8_t*)0x7fff001fee0c = t739;
    *(uint8_t*)0x7fff001fee0b = t740;
    *(uint8_t*)0x7fff001fee0a = t741;
    *(uint8_t*)0x7fff001fee09 = t742;
    *(uint64_t*)0x7fff001fee08 = v10974;

    // 0x1811d239b: mov ecx, edx
    *(bytes<0>*)<sym> = t743;

    // 0x1811d239d: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v10811;

    // 0x1811d23a1: and ecx, r9d
    *(bytes<0>*)<sym> = t744;

    // 0x1811d23a4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t745;
    *(uint8_t*)0x7fff001fede6 = t746;
    *(uint8_t*)0x7fff001fede5 = t747;
    *(uint8_t*)0x7fff001fede4 = t748;
    *(uint8_t*)0x7fff001fede3 = t749;
    *(uint8_t*)0x7fff001fede2 = t750;
    *(uint8_t*)0x7fff001fede1 = t751;
    *(uint64_t*)0x7fff001fede0 = v11163;

    // 0x1811d23cf: and eax, r9d
    *(bytes<0>*)<sym> = t752;

    // 0x1811d23d2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t753;
    *(uint8_t*)0x7fff001fedde = t754;
    *(uint8_t*)0x7fff001feddd = t755;
    *(uint8_t*)0x7fff001feddc = t756;
    *(uint8_t*)0x7fff001feddb = t757;
    *(uint8_t*)0x7fff001fedda = t758;
    *(uint8_t*)0x7fff001fedd9 = t759;
    *(uint64_t*)0x7fff001fedd8 = v11215;

    // 0x1811d23e0: cmp rdx, rax
    *(bytes<0>*)<sym> = t760;

    // 0x1811d242f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v10742;

    // 0x1811d2465: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11249;

    // 0x1811d249e: mov ebx, r13d
    *(bytes<0>*)<sym> = t761;

    // 0x1811d24e6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x48a9056ec6f4741d;

    // 0x1811d24fa: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11558;

    // 0x1811d250b: cmp r13, rax
    *(bytes<0>*)<sym> = t762;

    // 0x1811d2511: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t763;
    *(uint8_t*)0x7fff001fedd6 = t764;
    *(uint8_t*)0x7fff001fedd5 = t765;
    *(uint8_t*)0x7fff001fedd4 = t766;
    *(uint8_t*)0x7fff001fedd3 = t767;
    *(uint8_t*)0x7fff001fedd2 = t768;
    *(uint8_t*)0x7fff001fedd1 = t769;
    *(uint64_t*)0x7fff001fedd0 = v11243;

    // 0x1811d2592: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t770;
    *(uint8_t*)0x7fff001fed96 = t771;
    *(uint8_t*)0x7fff001fed95 = t772;
    *(uint8_t*)0x7fff001fed94 = t773;
    *(uint8_t*)0x7fff001fed93 = t774;
    *(uint8_t*)0x7fff001fed92 = t775;
    *(uint8_t*)0x7fff001fed91 = t776;
    *(uint64_t*)0x7fff001fed90 = v11608;

    // 0x1811d25cb: mov r15d, edi
    *(bytes<0>*)<sym> = t777;

    // 0x1811d25ce: and r15d, r14d
    *(bytes<0>*)<sym> = t778;

    // 0x1811d2610: cmp r13, rax
    *(bytes<0>*)<sym> = t779;

    // 0x1811d261b: movzx eax, r14b
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x1811d261f: and ecx, eax
    *(bytes<0>*)<sym> = t782;

    // 0x1811d2624: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t783;
    *(uint8_t*)0x7fff001fedfe = t784;
    *(uint8_t*)0x7fff001fedfd = t785;
    *(uint8_t*)0x7fff001fedfc = t786;
    *(uint8_t*)0x7fff001fedfb = t787;
    *(uint8_t*)0x7fff001fedfa = t788;
    *(uint8_t*)0x7fff001fedf9 = t789;
    *(uint64_t*)0x7fff001fedf8 = v11908;

    // 0x1811d2628: movzx edx, r15b
    *(bytes<0>*)<sym> = t790;
    *(bytes<0>*)<sym> = t791;

    // 0x1811d262c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t792;
    *(uint8_t*)0x7fff001fed9e = t793;
    *(uint8_t*)0x7fff001fed9d = t794;
    *(uint8_t*)0x7fff001fed9c = t795;
    *(uint8_t*)0x7fff001fed9b = t796;
    *(uint8_t*)0x7fff001fed9a = t797;
    *(uint8_t*)0x7fff001fed99 = t798;
    *(uint64_t*)0x7fff001fed98 = v11930;

    // 0x1811d2633: movzx eax, bl
    *(bytes<0>*)<sym> = t799;
    *(bytes<0>*)<sym> = t800;

    // 0x1811d2636: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t801;
    *(uint8_t*)0x7fff001fedce = t802;
    *(uint8_t*)0x7fff001fedcd = t803;
    *(uint8_t*)0x7fff001fedcc = t804;
    *(uint8_t*)0x7fff001fedcb = t805;
    *(uint8_t*)0x7fff001fedca = t806;
    *(uint8_t*)0x7fff001fedc9 = t807;
    *(uint64_t*)0x7fff001fedc8 = v11945;

    // 0x1811d264a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t808;
    *(uint8_t*)0x7fff001fed76 = t809;
    *(uint8_t*)0x7fff001fed75 = t810;
    *(uint8_t*)0x7fff001fed74 = t811;
    *(uint8_t*)0x7fff001fed73 = t787;
    *(uint8_t*)0x7fff001fed72 = t788;
    *(uint8_t*)0x7fff001fed71 = t789;
    *(uint64_t*)0x7fff001fed70 = v11976;

    // 0x1811d2658: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t812;
    *(uint8_t*)0x7fff001fedf6 = t813;
    *(uint8_t*)0x7fff001fedf5 = t814;
    *(uint8_t*)0x7fff001fedf4 = t815;
    *(uint8_t*)0x7fff001fedf3 = t816;
    *(uint8_t*)0x7fff001fedf2 = t817;
    *(uint8_t*)0x7fff001fedf1 = t818;
    *(uint64_t*)0x7fff001fedf0 = v12001;

    // 0x1811d2683: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t819;
    *(uint8_t*)0x7fff001fed66 = t820;
    *(uint8_t*)0x7fff001fed65 = t821;
    *(uint8_t*)0x7fff001fed64 = t822;
    *(uint8_t*)0x7fff001fed63 = t823;
    *(uint8_t*)0x7fff001fed62 = t824;
    *(uint8_t*)0x7fff001fed61 = t825;
    *(uint64_t*)0x7fff001fed60 = v12037;

    // 0x1811d268d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t826;
    *(uint8_t*)0x7fff001fedae = t827;
    *(uint8_t*)0x7fff001fedad = t828;
    *(uint8_t*)0x7fff001fedac = t829;
    *(uint8_t*)0x7fff001fedab = t830;
    *(uint8_t*)0x7fff001fedaa = t831;
    *(uint8_t*)0x7fff001feda9 = t832;
    *(uint64_t*)0x7fff001feda8 = v12052;

    // 0x1811d2698: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v12065;

    // 0x1811d26a3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t833;
    *(uint8_t*)0x7fff001fee06 = t834;
    *(uint8_t*)0x7fff001fee05 = t835;
    *(uint8_t*)0x7fff001fee04 = t836;
    *(uint8_t*)0x7fff001fee03 = t837;
    *(uint8_t*)0x7fff001fee02 = t838;
    *(uint8_t*)0x7fff001fee01 = t839;
    *(uint64_t*)0x7fff001fee00 = v12078;

    // 0x1811d26ae: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t840;
    *(uint8_t*)0x7fff001fed7e = t841;
    *(uint8_t*)0x7fff001fed7d = t842;
    *(uint8_t*)0x7fff001fed7c = t843;
    *(uint8_t*)0x7fff001fed7b = t844;
    *(uint8_t*)0x7fff001fed7a = t845;
    *(uint8_t*)0x7fff001fed79 = t846;
    *(uint64_t*)0x7fff001fed78 = v12091;

    // 0x1811d26bc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t847;
    *(uint8_t*)0x7fff001fed86 = t848;
    *(uint8_t*)0x7fff001fed85 = t849;
    *(uint8_t*)0x7fff001fed84 = t850;
    *(uint8_t*)0x7fff001fed83 = t851;
    *(uint8_t*)0x7fff001fed82 = t852;
    *(uint8_t*)0x7fff001fed81 = t853;
    *(uint64_t*)0x7fff001fed80 = v12104;

    // 0x1811d26d1: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v12119;

    // 0x1811d26df: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t854;
    *(uint8_t*)0x7fff001fedbe = t855;
    *(uint8_t*)0x7fff001fedbd = t856;
    *(uint8_t*)0x7fff001fedbc = t857;
    *(uint8_t*)0x7fff001fedbb = t858;
    *(uint8_t*)0x7fff001fedba = t859;
    *(uint8_t*)0x7fff001fedb9 = t860;
    *(uint64_t*)0x7fff001fedb8 = v12132;

    // 0x1811d26ea: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t861;
    *(uint8_t*)0x7fff001fedee = t862;
    *(uint8_t*)0x7fff001feded = t863;
    *(uint8_t*)0x7fff001fedec = t864;
    *(uint8_t*)0x7fff001fedeb = t865;
    *(uint8_t*)0x7fff001fedea = t866;
    *(uint8_t*)0x7fff001fede9 = t867;
    *(uint64_t*)0x7fff001fede8 = v12145;

    // 0x1811d26f8: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001ff06f = t847;
    *(uint8_t*)0x7fff001ff06e = t848;
    *(uint8_t*)0x7fff001ff06d = t849;
    *(uint8_t*)0x7fff001ff06c = t850;
    *(uint8_t*)0x7fff001ff06b = t851;
    *(uint8_t*)0x7fff001ff06a = t852;
    *(uint8_t*)0x7fff001ff069 = t853;
    *(uint64_t*)0x7fff001ff068 = v12104;

    // 0x1811d2702: mov eax, ebx
    *(bytes<0>*)<sym> = t868;

    // 0x1811d2704: and eax, r12d
    *(bytes<0>*)<sym> = t869;

    // 0x1811d2707: lea ecx, [rbx + 0x10]
    *(bytes<0>*)<sym> = t870;

    // 0x1811d270a: and ecx, r12d
    *(bytes<0>*)<sym> = t871;

    // 0x1811d2714: mov r11d, edx
    *(bytes<0>*)<sym> = t872;

    // 0x1811d2717: and r11d, r12d
    *(bytes<0>*)<sym> = t873;

    // 0x1811d271a: cmp ecx, eax
    *(bytes<0>*)<sym> = t874;

    // 0x1811d271c: adc edx, 0
    *(bytes<0>*)<sym> = t875;

    // 0x1811d2728: and eax, r12d
    *(bytes<0>*)<sym> = t876;

    // 0x1811d272f: cmp eax, r11d
    *(bytes<0>*)<sym> = t877;

    // 0x1811d2735: movzx eax, bl
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x1811d2762: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12322;

    // 0x1811d28cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdf7d7a6165f62b8f;

    // 0x1811d28fb: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12776;

    // 0x1811d2949: cmp r13, rdx
    *(bytes<0>*)<sym> = t880;

    // 0x1811d294f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12881;

    // 0x1811d2989: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x9;
    *(uint8_t*)0x7fff001fee0e = 0x7d;
    *(uint8_t*)0x7fff001fee0d = 0x35;
    *(uint8_t*)0x7fff001fee0c = 0xa;
    *(uint8_t*)0x7fff001fee0b = 0xa6;
    *(uint8_t*)0x7fff001fee0a = 0xbc;
    *(uint8_t*)0x7fff001fee09 = 0xfd;
    *(uint64_t*)0x7fff001fee08 = v12953;

    // 0x1811d2a50: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t881;
    *(uint8_t*)0x7fff001fee16 = t882;
    *(uint8_t*)0x7fff001fee15 = t883;
    *(uint8_t*)0x7fff001fee14 = t884;
    *(uint8_t*)0x7fff001fee13 = t885;
    *(uint8_t*)0x7fff001fee12 = t886;
    *(uint8_t*)0x7fff001fee11 = t887;
    *(uint64_t*)0x7fff001fee10 = v13181;

    // 0x1811d2a90: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t888;
    *(uint8_t*)0x7fff001fedf6 = t889;
    *(uint8_t*)0x7fff001fedf5 = t890;
    *(uint8_t*)0x7fff001fedf4 = t891;
    *(uint8_t*)0x7fff001fedf3 = t892;
    *(uint8_t*)0x7fff001fedf2 = t893;
    *(uint8_t*)0x7fff001fedf1 = t894;
    *(uint64_t*)0x7fff001fedf0 = v13245;

    // 0x1811d2a9b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t895;
    *(uint8_t*)0x7fff001fee26 = t896;
    *(uint8_t*)0x7fff001fee25 = t897;
    *(uint8_t*)0x7fff001fee24 = t898;
    *(uint8_t*)0x7fff001fee23 = t899;
    *(uint8_t*)0x7fff001fee22 = t900;
    *(uint8_t*)0x7fff001fee21 = t901;
    *(uint64_t*)0x7fff001fee20 = v13267;

    // 0x1811d2ada: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t902;
    *(uint8_t*)0x7fff001fedfe = t903;
    *(uint8_t*)0x7fff001fedfd = t904;
    *(uint8_t*)0x7fff001fedfc = t905;
    *(uint8_t*)0x7fff001fedfb = t906;
    *(uint8_t*)0x7fff001fedfa = t907;
    *(uint8_t*)0x7fff001fedf9 = t908;
    *(uint64_t*)0x7fff001fedf8 = v13366;

    // 0x1811d2ae5: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t909;
    *(uint8_t*)0x7fff001fee06 = t910;
    *(uint8_t*)0x7fff001fee05 = t911;
    *(uint8_t*)0x7fff001fee04 = t912;
    *(uint8_t*)0x7fff001fee03 = t913;
    *(uint8_t*)0x7fff001fee02 = t914;
    *(uint8_t*)0x7fff001fee01 = t915;
    *(uint64_t*)0x7fff001fee00 = v13397;

    // 0x1811d2ae9: mov ecx, esi
    *(bytes<0>*)<sym> = t916;

    // 0x1811d2aed: movzx r14d, cl
    *(bytes<0>*)<sym> = t917;
    *(bytes<0>*)<sym> = t918;

    // 0x1811d2af1: and r14d, 1
    *(bytes<0>*)<sym> = t919;

    // 0x1811d2b57: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t920;
    *(uint8_t*)0x7fff001fedee = t921;
    *(uint8_t*)0x7fff001feded = t922;
    *(uint8_t*)0x7fff001fedec = t923;
    *(uint8_t*)0x7fff001fedeb = t924;
    *(uint8_t*)0x7fff001fedea = t925;
    *(uint8_t*)0x7fff001fede9 = t926;
    *(uint64_t*)0x7fff001fede8 = v13519;

    // 0x1811d2bdd: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d2be9: cmp ebx, 0x1f80d4b9
    *(bytes<0>*)<sym> = 0xf07842bf;

    // 0x1811d2c1f: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xffff7e8e;

    // 0x1811d2c52: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d2c58: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d2c6a: cmp r12d, 0x1a3c10b2
    *(bytes<0>*)<sym> = 0xe5c3ef4f;

    // 0x1811d2c77: cmp ebx, 0x28d3eec
    *(bytes<0>*)<sym> = 0x5c3ef4f;

    // 0x1811d2c8c: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xfefda367;

    // 0x1811d2c97: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = t927;
    *(uint8_t*)0x7fff001fee46 = t928;
    *(uint8_t*)0x7fff001fee45 = t929;
    *(uint8_t*)0x7fff001fee44 = t930;
    *(uint8_t*)0x7fff001fee43 = t931;
    *(uint8_t*)0x7fff001fee42 = t932;
    *(uint8_t*)0x7fff001fee41 = t933;
    *(uint64_t*)0x7fff001fee40 = v13991;

    // 0x1811d2c9e: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t934;
    *(uint8_t*)0x7fff001fee4e = t935;
    *(uint8_t*)0x7fff001fee4d = t936;
    *(uint8_t*)0x7fff001fee4c = t937;
    *(uint8_t*)0x7fff001fee4b = t938;
    *(uint8_t*)0x7fff001fee4a = t939;
    *(uint8_t*)0x7fff001fee49 = t940;
    *(uint64_t*)0x7fff001fee48 = v14004;

    // 0x1811d2ca6: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t941;
    *(uint8_t*)0x7fff001feebe = t942;
    *(uint8_t*)0x7fff001feebd = t943;
    *(uint8_t*)0x7fff001feebc = t944;
    *(uint8_t*)0x7fff001feebb = t945;
    *(uint8_t*)0x7fff001feeba = t946;
    *(uint8_t*)0x7fff001feeb9 = t947;
    *(uint64_t*)0x7fff001feeb8 = v14017;

    // 0x1811d2caa: mov qword ptr [rdx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t948;
    *(uint8_t*)0x7fff001feec6 = t949;
    *(uint8_t*)0x7fff001feec5 = t950;
    *(uint8_t*)0x7fff001feec4 = t951;
    *(uint8_t*)0x7fff001feec3 = t952;
    *(uint8_t*)0x7fff001feec2 = t953;
    *(uint8_t*)0x7fff001feec1 = t954;
    *(uint64_t*)0x7fff001feec0 = v13560;

    // 0x1811d2cb5: mov qword ptr [rdx + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t955;
    *(uint8_t*)0x7fff001feee6 = t956;
    *(uint8_t*)0x7fff001feee5 = t957;
    *(uint8_t*)0x7fff001feee4 = t958;
    *(uint8_t*)0x7fff001feee3 = t959;
    *(uint8_t*)0x7fff001feee2 = t960;
    *(uint8_t*)0x7fff001feee1 = t961;
    *(uint64_t*)0x7fff001feee0 = v14041;

    // 0x1811d2cc3: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t962;
    *(uint8_t*)0x7fff001fef66 = t963;
    *(uint8_t*)0x7fff001fef65 = t964;
    *(uint8_t*)0x7fff001fef64 = t965;
    *(uint8_t*)0x7fff001fef63 = t966;
    *(uint8_t*)0x7fff001fef62 = t967;
    *(uint8_t*)0x7fff001fef61 = t968;
    *(uint64_t*)0x7fff001fef60 = v14054;

    // 0x1811d2d13: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t969;
    *(uint8_t*)0x7fff001fefb6 = t970;
    *(uint8_t*)0x7fff001fefb5 = t971;
    *(uint8_t*)0x7fff001fefb4 = t972;
    *(uint8_t*)0x7fff001fefb3 = t973;
    *(uint8_t*)0x7fff001fefb2 = t974;
    *(uint8_t*)0x7fff001fefb1 = t975;
    *(uint64_t*)0x7fff001fefb0 = v14167;

    // 0x1811d2d50: mov qword ptr [r14 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t976;
    *(uint8_t*)0x7fff001fefbe = t977;
    *(uint8_t*)0x7fff001fefbd = t978;
    *(uint8_t*)0x7fff001fefbc = t979;
    *(uint8_t*)0x7fff001fefbb = t980;
    *(uint8_t*)0x7fff001fefba = t981;
    *(uint8_t*)0x7fff001fefb9 = t982;
    *(uint64_t*)0x7fff001fefb8 = v14229;

    // 0x1811d2d81: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t983;
    *(uint8_t*)0x7fff001fefde = t984;
    *(uint8_t*)0x7fff001fefdd = t985;
    *(uint8_t*)0x7fff001fefdc = t986;
    *(uint8_t*)0x7fff001fefdb = t987;
    *(uint8_t*)0x7fff001fefda = t988;
    *(uint8_t*)0x7fff001fefd9 = t989;
    *(uint64_t*)0x7fff001fefd8 = v14274;

    // 0x1803e903e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1803e9043;

    // 0x1803e904b: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1803e904d;

    // 0x44e9da344ff89606: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t990;
    *(uint8_t*)0x44e9da344ff89606 = t990;

    // 0x44e9da344ff89608: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t991;
    *(uint8_t*)0x44e9da344ff89606 = t991;

    // 0x44e9da344ff8960a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t992;
    *(uint8_t*)0x44e9da344ff89606 = t992;

    // 0x44e9da344ff8960c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t993;
    *(uint8_t*)0x44e9da344ff89606 = t993;

    // 0x44e9da344ff8960e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t994;
    *(uint8_t*)0x44e9da344ff89606 = t994;

    // 0x44e9da344ff89610: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t995;
    *(uint8_t*)0x44e9da344ff89606 = t995;

    // 0x44e9da344ff89612: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t996;
    *(uint8_t*)0x44e9da344ff89606 = t996;

    // 0x44e9da344ff89614: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t997;
    *(uint8_t*)0x44e9da344ff89606 = t997;

    // 0x44e9da344ff89616: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t998;
    *(uint8_t*)0x44e9da344ff89606 = t998;

    // 0x44e9da344ff89618: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t999;
    *(uint8_t*)0x44e9da344ff89606 = t999;

    // 0x44e9da344ff8961a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1000;
    *(uint8_t*)0x44e9da344ff89606 = t1000;

    // 0x44e9da344ff8961c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1001;
    *(uint8_t*)0x44e9da344ff89606 = t1001;

    // 0x44e9da344ff8961e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1002;
    *(uint8_t*)0x44e9da344ff89606 = t1002;

    // 0x44e9da344ff89620: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1003;
    *(uint8_t*)0x44e9da344ff89606 = t1003;

    // 0x44e9da344ff89622: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1004;
    *(uint8_t*)0x44e9da344ff89606 = t1004;

    // 0x44e9da344ff89624: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1005;
    *(uint8_t*)0x44e9da344ff89606 = t1005;

    // 0x44e9da344ff89626: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1006;
    *(uint8_t*)0x44e9da344ff89606 = t1006;

    // 0x44e9da344ff89628: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1007;
    *(uint8_t*)0x44e9da344ff89606 = t1007;

    // 0x44e9da344ff8962a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1008;
    *(uint8_t*)0x44e9da344ff89606 = t1008;

    // 0x44e9da344ff8962c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1009;
    *(uint8_t*)0x44e9da344ff89606 = t1009;

    // 0x44e9da344ff8962e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1010;
    *(uint8_t*)0x44e9da344ff89606 = t1010;

    // 0x44e9da344ff89630: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1011;
    *(uint8_t*)0x44e9da344ff89606 = t1011;

    // 0x44e9da344ff89632: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1012;
    *(uint8_t*)0x44e9da344ff89606 = t1012;

    // 0x44e9da344ff89634: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1013;
    *(uint8_t*)0x44e9da344ff89606 = t1013;

    // 0x44e9da344ff89636: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1014;
    *(uint8_t*)0x44e9da344ff89606 = t1014;

    // 0x44e9da344ff89638: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1015;
    *(uint8_t*)0x44e9da344ff89606 = t1015;

    // 0x44e9da344ff8963a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1016;
    *(uint8_t*)0x44e9da344ff89606 = t1016;

    // 0x44e9da344ff8963c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1017;
    *(uint8_t*)0x44e9da344ff89606 = t1017;

    // 0x44e9da344ff8963e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1018;
    *(uint8_t*)0x44e9da344ff89606 = t1018;

    // 0x44e9da344ff89640: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1019;
    *(uint8_t*)0x44e9da344ff89606 = t1019;

    // 0x44e9da344ff89642: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1020;
    *(uint8_t*)0x44e9da344ff89606 = t1020;

    // 0x44e9da344ff89644: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1021;
    *(uint8_t*)0x44e9da344ff89606 = t1021;

    // 0x44e9da344ff89646: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1022;
    *(uint8_t*)0x44e9da344ff89606 = t1022;

    // 0x44e9da344ff89648: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1023;
    *(uint8_t*)0x44e9da344ff89606 = t1023;

    // 0x44e9da344ff8964a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1024;
    *(uint8_t*)0x44e9da344ff89606 = t1024;

    // 0x44e9da344ff8964c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1025;
    *(uint8_t*)0x44e9da344ff89606 = t1025;

    // 0x44e9da344ff8964e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1026;
    *(uint8_t*)0x44e9da344ff89606 = t1026;

    // 0x44e9da344ff89650: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1027;
    *(uint8_t*)0x44e9da344ff89606 = t1027;

    // 0x44e9da344ff89652: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1028;
    *(uint8_t*)0x44e9da344ff89606 = t1028;

    // 0x44e9da344ff89654: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1029;
    *(uint8_t*)0x44e9da344ff89606 = t1029;

    // 0x44e9da344ff89656: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1030;
    *(uint8_t*)0x44e9da344ff89606 = t1030;
```
