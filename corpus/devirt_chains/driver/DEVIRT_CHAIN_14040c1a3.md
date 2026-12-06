# Devirtualized pseudocode — chain driver_14040c1a3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c1a3` |
| seed | `0x3effced0b859c399` |
| insns_emulated | `4000` |
| expected_insns | `1356` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc255d063594a0a5e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1298 |
| raw mem_writes | 6480 |
| stmts after lifting | 7778 |
| constant-only writes before fold | 6502 |
| constant-only writes after fold  | 6502 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 5907 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x590a58b1401dbed
   rdx = 0xc255d0635949f668
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc255d063594a0a60
```

## CSE common sub-expressions

```
    t1 = (0x20 + v2792)
    t2 = (v2875 >> 0x25)
    t3 = (v2873 & v2884)
    t4 = zext<?>(v2908)
    t5 = (v2909 << 0x25)
    t6 = (v2886 - v2924)
    t7 = (v2926 + v2917)
    t8 = (v3270 - v3231)
    t9 = (v3283 - v3263)
   t10 = (v3299 + v3291)
   t11 = (v3263 + v3231)
   t12 = (v3322 + v3318)
   t13 = (v4536 - v4568)
   t14 = (v4578 - v4457)
   t15 = (v4594 + v4586)
   t16 = (v4654 - v4568)
   t17 = (v4656 - v4647)
   t18 = (v4674 + v4672)
   t19 = (v4633 + v4568)
   t20 = (v5139 ^ v5135)
   t21 = (v5141 * v5135)
   t22 = (v5152 >> 0x3c)
   t23 = (v5161 >> 0x20)
   t24 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
   t25 = (v5170 ^ v5148)
   t26 = (v5186 ^ v5184)
   t27 = (v5188 * v5184)
   t28 = (v5199 >> 0x3c)
   t29 = (v5208 >> 0x20)
   t30 = (v5210 >> (zext<64>(extract<7:0>(v5201)) & 0x3f))
   t31 = (v5177 * v5135)
   t32 = (v5217 ^ v5195)
   t33 = (v5228 * v5184)
   t34 = (v5241 ^ v5239)
   t35 = (v5243 * v5239)
   t36 = (v5254 >> 0x3c)
   t37 = (v5263 >> 0x20)
   t38 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t39 = (v5272 ^ v5250)
   t40 = (v5279 * v5239)
   t41 = (v5286 ^ v5224)
   t42 = (v5297 ^ v5290)
   t43 = (v5321 ^ v5319)
   t44 = (v5323 * v5319)
   t45 = (v5334 >> 0x3c)
   t46 = (v5343 >> 0x20)
   t47 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t48 = (v5352 ^ v5330)
   t49 = (v5359 * v5319)
   t50 = (v5366 ^ v5224)
   t51 = (v5377 ^ v5370)
   t52 = (v5235 ^ v5224)
   t53 = (v5415 + v5397)
   t54 = (v5379 | v5306)
   t55 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
   t56 = (v5443 ^ v5441)
   t57 = (v5445 * v5441)
   t58 = (v5456 >> 0x3c)
   t59 = (v5465 >> 0x20)
   t60 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
   t61 = (v5474 ^ v5452)
   t62 = (v5481 * v5441)
   t63 = (v5488 ^ v5224)
   t64 = (v5499 ^ v5492)
   t65 = concat(0x0, ((v5513 == 1) ? 0x1 : 0x0))
   t66 = (v5534 ^ v5530)
   t67 = (v5536 * v5530)
   t68 = (v5547 >> 0x3c)
   t69 = (v5556 >> 0x20)
   t70 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t71 = zext<?>(v5585)
   t72 = (v5565 ^ v5543)
   t73 = (v5606 * v5530)
   t74 = (v5619 ^ v5617)
   t75 = (v5621 * v5617)
   t76 = (v5632 >> 0x3c)
   t77 = (v5641 >> 0x20)
   t78 = (v5643 >> (zext<64>(extract<7:0>(v5634)) & 0x3f))
   t79 = (v5650 ^ v5628)
   t80 = (v5657 * v5617)
   t81 = (v5613 ^ v5664)
   t82 = (v5677 ^ v5675)
   t83 = (v5679 * v5675)
   t84 = (v5690 >> 0x3c)
   t85 = (v5699 >> 0x20)
   t86 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
   t87 = (v5715 ^ v5668)
   t88 = (v5708 ^ v5686)
   t89 = (v5735 * v5675)
   t90 = (v5742 ^ v5664)
   t91 = (v5753 ^ v5746)
   t92 = (v5417 * v5593)
   t93 = (v5797 - v5773)
   t94 = (v5717 | v5755)
   t95 = concat(extract<63:8>(v5746), ((v5816 == 1) ? 0x1 : 0x0))
   t96 = (v5822 ^ v5820)
   t97 = (v5826 * v5820)
   t98 = (v5837 >> 0x3c)
   t99 = (v5846 >> 0x20)
  t100 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
  t101 = (v5855 ^ v5833)
  t102 = (v5862 * v5820)
  t103 = (v5869 ^ v5664)
  t104 = (v5887 ^ v5880)
  t105 = concat(0x0, ((v5901 == 1) ? 0x1 : 0x0))
  t106 = (v5922 ^ v5920)
  t107 = (v5924 * v5920)
  t108 = (v5935 >> 0x3c)
  t109 = (v5944 >> 0x20)
  t110 = (v5946 >> (zext<64>(extract<7:0>(v5937)) & 0x3f))
  t111 = (v5953 ^ v5931)
  t112 = (v5978 * v5920)
  t113 = (v5985 ^ v5664)
  t114 = (v6015 - v6007)
  t115 = (v6025 + v6017)
  t116 = (v6049 ^ v6047)
  t117 = (v6051 * v6047)
  t118 = (v6062 >> 0x3c)
  t119 = (v6071 >> 0x20)
  t120 = (v6073 >> (zext<64>(extract<7:0>(v6064)) & 0x3f))
  t121 = (v6080 ^ v6058)
  t122 = (v6096 ^ v6094)
  t123 = (v6098 * v6094)
  t124 = (v6109 >> 0x3c)
  t125 = (v6118 >> 0x20)
  t126 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
  t127 = (v6087 * v6047)
  t128 = (v6127 ^ v6105)
  t129 = (v6138 * v6094)
  t130 = (v6145 ^ v6134)
  t131 = (v6158 ^ v6156)
  t132 = (v6160 * v6156)
  t133 = (v6171 >> 0x3c)
  t134 = (v6180 >> 0x20)
  t135 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
  t136 = (v6196 ^ v6149)
  t137 = (v6189 ^ v6167)
  t138 = (v6205 * v6156)
  t139 = (v6212 ^ v6134)
  t140 = (v6223 ^ v6216)
  t141 = (v6225 | v6198)
  t142 = (v6241 ^ v6239)
  t143 = (v6243 * v6239)
  t144 = (v6254 >> 0x3c)
  t145 = (v6263 >> 0x20)
  t146 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
  t147 = (v6272 ^ v6250)
  t148 = (v6279 * v6239)
  t149 = (v6286 ^ v6134)
  t150 = (v6297 ^ v6290)
  t151 = (v6319 - v6039)
  t152 = (v6299 | v6232)
  t153 = concat(0x0, ((v6351 == 1) ? 0x1 : 0x0))
  t154 = (v5137 ^ v6377)
  t155 = (v6379 * v6377)
  t156 = (v6390 >> 0x3c)
  t157 = (v6399 >> 0x20)
  t158 = (v6401 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
  t159 = (v6408 ^ v6386)
  t160 = (v6415 * v6377)
  t161 = (v6422 ^ v6134)
  t162 = (v6444 - v6039)
  t163 = (v6462 + v6454)
  t164 = (v6476 ^ v6472)
  t165 = (v6478 * v6472)
  t166 = (v6489 >> 0x3c)
  t167 = (v6498 >> 0x20)
  t168 = (v6500 >> (zext<64>(extract<7:0>(v6491)) & 0x3f))
  t169 = (v6507 ^ v6485)
  t170 = (v6523 ^ v6521)
  t171 = (v6525 * v6521)
  t172 = (v6536 >> 0x3c)
  t173 = (v6545 >> 0x20)
  t174 = (v6547 >> (zext<64>(extract<7:0>(v6538)) & 0x3f))
  t175 = (v6514 * v6472)
  t176 = (v6554 ^ v6532)
  t177 = (v6565 * v6521)
  t178 = (v6561 ^ v6572)
  t179 = (v6585 ^ v6583)
  t180 = (v6587 * v6583)
  t181 = (v6598 >> 0x3c)
  t182 = (v6607 >> 0x20)
  t183 = (v6609 >> (zext<64>(extract<7:0>(v6600)) & 0x3f))
  t184 = (v6623 ^ v6576)
  t185 = (v6616 ^ v6594)
  t186 = (v6632 * v6583)
  t187 = (v6639 ^ v6572)
  t188 = (v6650 ^ v6643)
  t189 = (v6652 | v6625)
  t190 = (v6668 ^ v6666)
  t191 = (v6670 * v6666)
  t192 = (v6681 >> 0x3c)
  t193 = (v6690 >> 0x20)
  t194 = (v6692 >> (zext<64>(extract<7:0>(v6683)) & 0x3f))
  t195 = (v6699 ^ v6677)
  t196 = (v6706 * v6666)
  t197 = (v6713 ^ v6572)
  t198 = (v6724 ^ v6717)
  t199 = (v6758 - v6750)
  t200 = (v6726 | v6659)
  t201 = concat(extract<63:8>(v6785), ((v6790 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((v6790 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6804)
  t204 = (v6835 - v6827)
  t205 = (v6039 + v3138)
  t206 = (v6877 + v6869)
  t207 = (v6914 & v6910)
  t208 = (v6916 + v6916)
  t209 = (v6912 + v6910)
  t210 = (v6931 - v6923)
  t211 = (v6943 * v6945)
  t212 = (v6953 * v6951)
  t213 = (v6955 + v6945)
  t214 = (v6933 & v6967)
  t215 = (v6976 >> 0x24)
  t216 = (v6912 >> 0x23)
  t217 = zext<?>(v6992)
  t218 = (v6935 & v6967)
  t219 = concat(0x0, (((~(v7016) & ~(v7020)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7024)
  t221 = zext<?>(v7099)
  t222 = zext<?>(v7123)
  t223 = zext<?>(v7132)
  t224 = (v7133 << 0x24)
  t225 = (v7141 | v7000)
  t226 = (v7166 * v6947)
  t227 = (v7168 - v6945)
  t228 = (v7180 * v6474)
  t229 = (v7187 + v7172)
  t230 = (v6474 + v7172)
  t231 = (v7172 + v7148)
  t232 = (v7493 + v3231)
  t233 = (v7510 + v7502)
  t234 = (v7520 * v7522)
  t235 = (v7528 * v7524)
  t236 = (v7534 - v7522)
  t237 = (v7512 + v7536)
  t238 = (v7524 * v7552)
  t239 = (v7554 + v7522)
  t240 = (v7552 * v7522)
  t241 = (v7592 - v7522)
  t242 = (v7588 + v7580)
  t243 = (v7757 - v7755)
  t244 = (v7823 + v7755)
  t245 = (v7846 | v5299)
  t246 = (v7848 | v5379)
  t247 = concat(0x0, ((v7867 == 0) ? 0x1 : 0x0))
  t248 = (v7871 | v5755)
  t249 = zext<?>(v7880)
  t250 = (v7873 | v5717)
  t251 = concat(extract<63:8>(v7888), ((v7893 == 0) ? 0x1 : 0x0))
  t252 = concat(0x0, (0x1 | ((v7893 == 0) ? 0x1 : 0x0)))
  t253 = zext<?>(v7909)
  t254 = zext<?>(v7912)
  t255 = (v7952 * v7934)
  t256 = (v7958 + v7954)
  t257 = (v7960 * v3190)
  t258 = zext<?>(v8030)
  t259 = (v8038 * v8056)
  t260 = (v8062 * v8058)
  t261 = (v8068 * v8058)
  t262 = (v8064 + v8056)
  t263 = (v8082 - v8056)
  t264 = (v8112 + v8084)
  t265 = (v8422 + v8084)
  t266 = (v8754 - v8756)
  t267 = (v8773 + v8756)
  t268 = (v8796 * v7934)
  t269 = (v8802 + v8798)
  t270 = (v8804 * v3231)
  t271 = (v8818 * v8816)
  t272 = (v8824 * v8820)
  t273 = (v8830 * v8820)
  t274 = (v8840 - v8816)
  t275 = (v8850 + v8842)
  t276 = (v9141 + v9133)
  t277 = (v8826 + v3233)
  t278 = (v9321 - v9319)
  t279 = (v9331 + v9323)
  t280 = (v9341 * v9343)
  t281 = (v9349 + v9345)
  t282 = (v9343 * v9379)
  t283 = (v9379 + v9385)
  t284 = (v9556 + v6426)
  t285 = (v9319 + v9554)
  t286 = (v9661 + v9576)
  t287 = (v9698 + v9690)
  t288 = (v9720 + v9712)
  t289 = (v9742 + v9734)
  t290 = (v9764 + v9756)
  t291 = (v9381 + v3203)
  t292 = (v9834 + v9826)
  t293 = (v9836 + v6891)
  t294 = concat(extract<63:8>(v9928), 0x0)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2792)
  t380 = extract<55:48>(v2792)
  t381 = extract<47:40>(v2792)
  t382 = extract<39:32>(v2792)
  t383 = extract<31:24>(v2792)
  t384 = extract<23:16>(v2792)
  t385 = extract<15:8>(v2792)
  t386 = (v2886 - 0x20)
  t387 = (extract<31:0>(v2877) + zext<?>(v2902))
  t388 = extract<63:56>(v3151)
  t389 = extract<55:48>(v3151)
  t390 = extract<47:40>(v3151)
  t391 = extract<39:32>(v3151)
  t392 = extract<31:24>(v3151)
  t393 = extract<23:16>(v3151)
  t394 = extract<15:8>(v3151)
  t395 = extract<63:56>(v3164)
  t396 = extract<55:48>(v3164)
  t397 = extract<47:40>(v3164)
  t398 = extract<39:32>(v3164)
  t399 = extract<31:24>(v3164)
  t400 = extract<23:16>(v3164)
  t401 = extract<15:8>(v3164)
  t402 = extract<63:56>(v3177)
  t403 = extract<55:48>(v3177)
  t404 = extract<47:40>(v3177)
  t405 = extract<39:32>(v3177)
  t406 = extract<31:24>(v3177)
  t407 = extract<23:16>(v3177)
  t408 = extract<15:8>(v3177)
  t409 = extract<63:56>(v3205)
  t410 = extract<55:48>(v3205)
  t411 = extract<47:40>(v3205)
  t412 = extract<39:32>(v3205)
  t413 = extract<31:24>(v3205)
  t414 = extract<23:16>(v3205)
  t415 = extract<15:8>(v3205)
  t416 = extract<63:56>(v3218)
  t417 = extract<55:48>(v3218)
  t418 = extract<47:40>(v3218)
  t419 = extract<39:32>(v3218)
  t420 = extract<31:24>(v3218)
  t421 = extract<23:16>(v3218)
  t422 = extract<15:8>(v3218)
  t423 = extract<63:56>(v3233)
  t424 = extract<55:48>(v3233)
  t425 = extract<47:40>(v3233)
  t426 = extract<39:32>(v3233)
  t427 = extract<31:24>(v3233)
  t428 = extract<23:16>(v3233)
  t429 = extract<15:8>(v3233)
  t430 = extract<63:56>(v3246)
  t431 = extract<55:48>(v3246)
  t432 = extract<47:40>(v3246)
  t433 = extract<39:32>(v3246)
  t434 = extract<31:24>(v3246)
  t435 = extract<23:16>(v3246)
  t436 = extract<15:8>(v3246)
  t437 = extract<63:56>(v3231)
  t438 = extract<55:48>(v3231)
  t439 = extract<47:40>(v3231)
  t440 = extract<39:32>(v3231)
  t441 = extract<31:24>(v3231)
  t442 = extract<23:16>(v3231)
  t443 = extract<15:8>(v3231)
  t444 = extract<63:56>(v3330)
  t445 = extract<55:48>(v3330)
  t446 = extract<47:40>(v3330)
  t447 = extract<39:32>(v3330)
  t448 = extract<31:24>(v3330)
  t449 = extract<23:16>(v3330)
  t450 = extract<15:8>(v3330)
  t451 = extract<63:56>(v4757)
  t452 = extract<55:48>(v4757)
  t453 = extract<47:40>(v4757)
  t454 = extract<39:32>(v4757)
  t455 = extract<31:24>(v4757)
  t456 = extract<23:16>(v4757)
  t457 = extract<15:8>(v4757)
  t458 = extract<63:56>(v5299)
  t459 = extract<55:48>(v5299)
  t460 = extract<47:40>(v5299)
  t461 = extract<39:32>(v5299)
  t462 = extract<31:24>(v5299)
  t463 = extract<23:16>(v5299)
  t464 = extract<15:8>(v5299)
  t465 = extract<63:56>(v5379)
  t466 = extract<55:48>(v5379)
  t467 = extract<47:40>(v5379)
  t468 = extract<39:32>(v5379)
  t469 = extract<31:24>(v5379)
  t470 = extract<23:16>(v5379)
  t471 = extract<15:8>(v5379)
  t472 = extract<63:56>(v5397)
  t473 = extract<55:48>(v5397)
  t474 = extract<47:40>(v5397)
  t475 = extract<39:32>(v5397)
  t476 = extract<31:24>(v5397)
  t477 = extract<23:16>(v5397)
  t478 = extract<15:8>(v5397)
  t479 = extract<63:56>(v5508)
  t480 = extract<55:48>(v5508)
  t481 = extract<47:40>(v5508)
  t482 = extract<39:32>(v5508)
  t483 = extract<31:24>(v5508)
  t484 = extract<23:16>(v5508)
  t485 = extract<15:8>(v5508)
  t486 = (extract<31:0>(v5528) & extract<31:0>(v5439))
  t487 = extract<63:56>(v5586)
  t488 = extract<55:48>(v5586)
  t489 = extract<47:40>(v5586)
  t490 = extract<39:32>(v5586)
  t491 = extract<31:24>(v5585)
  t492 = extract<23:16>(v5585)
  t493 = extract<15:8>(v5585)
  t494 = extract<63:56>(v5717)
  t495 = extract<55:48>(v5717)
  t496 = extract<47:40>(v5717)
  t497 = extract<39:32>(v5717)
  t498 = extract<31:24>(v5717)
  t499 = extract<23:16>(v5717)
  t500 = extract<15:8>(v5717)
  t501 = extract<63:56>(v5755)
  t502 = extract<55:48>(v5755)
  t503 = extract<47:40>(v5755)
  t504 = extract<39:32>(v5755)
  t505 = extract<31:24>(v5755)
  t506 = extract<23:16>(v5755)
  t507 = extract<15:8>(v5755)
  t508 = extract<63:56>(v5896)
  t509 = extract<55:48>(v5896)
  t510 = extract<47:40>(v5896)
  t511 = extract<39:32>(v5896)
  t512 = extract<31:24>(v5896)
  t513 = extract<23:16>(v5896)
  t514 = extract<15:8>(v5896)
  t515 = extract<63:56>(v5989)
  t516 = extract<55:48>(v5989)
  t517 = extract<47:40>(v5989)
  t518 = extract<39:32>(v5989)
  t519 = extract<31:24>(v5989)
  t520 = extract<23:16>(v5989)
  t521 = extract<15:8>(v5989)
  t522 = extract<63:56>(v6426)
  t523 = extract<55:48>(v6426)
  t524 = extract<47:40>(v6426)
  t525 = extract<39:32>(v6426)
  t526 = extract<31:24>(v6426)
  t527 = extract<23:16>(v6426)
  t528 = extract<15:8>(v6426)
  t529 = ((v6790 == 1) ? 0x1 : 0x0)
  t530 = zext<?>(v6803)
  t531 = extract<63:56>(v6891)
  t532 = extract<55:48>(v6891)
  t533 = extract<47:40>(v6891)
  t534 = extract<39:32>(v6891)
  t535 = extract<31:24>(v6891)
  t536 = extract<23:16>(v6891)
  t537 = extract<15:8>(v6891)
  t538 = (extract<31:0>(v6985) & 0xe9833f4)
  t539 = (v7000 - v6969)
  t540 = (extract<31:0>(v7022) | v6992)
  t541 = (v6969 - v6910)
  t542 = (extract<31:0>(v6978) + zext<?>(v7034))
  t543 = (v7099 - v7024)
  t544 = (v7123 + 0x74c19fa)
  t545 = extract<63:56>(v7148)
  t546 = extract<55:48>(v7148)
  t547 = extract<47:40>(v7148)
  t548 = extract<39:32>(v7148)
  t549 = extract<31:24>(v7148)
  t550 = extract<23:16>(v7148)
  t551 = extract<15:8>(v7148)
  t552 = extract<63:56>(v7472)
  t553 = extract<55:48>(v7472)
  t554 = extract<47:40>(v7472)
  t555 = extract<39:32>(v7472)
  t556 = extract<31:24>(v7472)
  t557 = extract<23:16>(v7472)
  t558 = extract<15:8>(v7472)
  t559 = extract<63:56>(v7732)
  t560 = extract<55:48>(v7732)
  t561 = extract<47:40>(v7732)
  t562 = extract<39:32>(v7732)
  t563 = extract<31:24>(v7732)
  t564 = extract<23:16>(v7732)
  t565 = extract<15:8>(v7732)
  t566 = extract<63:56>(v7827)
  t567 = extract<55:48>(v7827)
  t568 = extract<47:40>(v7827)
  t569 = extract<39:32>(v7827)
  t570 = extract<31:24>(v7827)
  t571 = extract<23:16>(v7827)
  t572 = extract<15:8>(v7827)
  t573 = extract<31:0>(v7869)
  t574 = (0x1 | ((v7893 == 0) ? 0x1 : 0x0))
  t575 = zext<?>(v7908)
  t576 = (v7909 & v7880)
  t577 = extract<63:56>(v7934)
  t578 = extract<55:48>(v7934)
  t579 = extract<47:40>(v7934)
  t580 = extract<39:32>(v7934)
  t581 = extract<31:24>(v7912)
  t582 = extract<23:16>(v7912)
  t583 = extract<15:8>(v7912)
  t584 = extract<63:56>(v7968)
  t585 = extract<55:48>(v7968)
  t586 = extract<47:40>(v7968)
  t587 = extract<39:32>(v7968)
  t588 = extract<31:24>(v7968)
  t589 = extract<23:16>(v7968)
  t590 = extract<15:8>(v7968)
  t591 = (0x1 & v5585)
  t592 = extract<63:56>(v8038)
  t593 = extract<55:48>(v8038)
  t594 = extract<47:40>(v8038)
  t595 = extract<39:32>(v8038)
  t596 = extract<31:24>(v8030)
  t597 = extract<23:16>(v8030)
  t598 = extract<15:8>(v8030)
  t599 = extract<63:56>(v8084)
  t600 = extract<55:48>(v8084)
  t601 = extract<47:40>(v8084)
  t602 = extract<39:32>(v8084)
  t603 = extract<31:24>(v8084)
  t604 = extract<23:16>(v8084)
  t605 = extract<15:8>(v8084)
  t606 = extract<63:56>(v8777)
  t607 = extract<55:48>(v8777)
  t608 = extract<47:40>(v8777)
  t609 = extract<39:32>(v8777)
  t610 = extract<31:24>(v8777)
  t611 = extract<23:16>(v8777)
  t612 = extract<15:8>(v8777)
  t613 = extract<63:56>(v8979)
  t614 = extract<55:48>(v8979)
  t615 = extract<47:40>(v8979)
  t616 = extract<39:32>(v8979)
  t617 = extract<31:24>(v8979)
  t618 = extract<23:16>(v8979)
  t619 = extract<15:8>(v8979)
  t620 = extract<63:56>(v8992)
  t621 = extract<55:48>(v8992)
  t622 = extract<47:40>(v8992)
  t623 = extract<39:32>(v8992)
  t624 = extract<31:24>(v8992)
  t625 = extract<23:16>(v8992)
  t626 = extract<15:8>(v8992)
  t627 = extract<63:56>(v9005)
  t628 = extract<55:48>(v9005)
  t629 = extract<47:40>(v9005)
  t630 = extract<39:32>(v9005)
  t631 = extract<31:24>(v9005)
  t632 = extract<23:16>(v9005)
  t633 = extract<15:8>(v9005)
  t634 = extract<63:56>(v9018)
  t635 = extract<55:48>(v9018)
  t636 = extract<47:40>(v9018)
  t637 = extract<39:32>(v9018)
  t638 = extract<31:24>(v9018)
  t639 = extract<23:16>(v9018)
  t640 = extract<15:8>(v9018)
  t641 = extract<63:56>(v9031)
  t642 = extract<55:48>(v9031)
  t643 = extract<47:40>(v9031)
  t644 = extract<39:32>(v9031)
  t645 = extract<31:24>(v9031)
  t646 = extract<23:16>(v9031)
  t647 = extract<15:8>(v9031)
  t648 = extract<63:56>(v8512)
  t649 = extract<55:48>(v8512)
  t650 = extract<47:40>(v8512)
  t651 = extract<39:32>(v8512)
  t652 = extract<31:24>(v8512)
  t653 = extract<23:16>(v8512)
  t654 = extract<15:8>(v8512)
  t655 = extract<63:56>(v9066)
  t656 = extract<55:48>(v9066)
  t657 = extract<47:40>(v9066)
  t658 = extract<39:32>(v9066)
  t659 = extract<31:24>(v9066)
  t660 = extract<23:16>(v9066)
  t661 = extract<15:8>(v9066)
  t662 = extract<63:56>(v8812)
  t663 = extract<55:48>(v8812)
  t664 = extract<47:40>(v8812)
  t665 = extract<39:32>(v8812)
  t666 = extract<31:24>(v8812)
  t667 = extract<23:16>(v8812)
  t668 = extract<15:8>(v8812)
  t669 = extract<63:56>(v9223)
  t670 = extract<55:48>(v9223)
  t671 = extract<47:40>(v9223)
  t672 = extract<39:32>(v9223)
  t673 = extract<31:24>(v9223)
  t674 = extract<23:16>(v9223)
  t675 = extract<15:8>(v9223)
  t676 = extract<63:56>(v9671)
  t677 = extract<55:48>(v9671)
  t678 = extract<47:40>(v9671)
  t679 = extract<39:32>(v9671)
  t680 = extract<31:24>(v9671)
  t681 = extract<23:16>(v9671)
  t682 = extract<15:8>(v9671)
  t683 = extract<63:56>(v9898)
  t684 = extract<55:48>(v9898)
  t685 = extract<47:40>(v9898)
  t686 = extract<39:32>(v9898)
  t687 = extract<31:24>(v9898)
  t688 = extract<23:16>(v9898)
  t689 = extract<15:8>(v9898)
  t690 = extract<63:56>(v9928)
  t691 = extract<55:48>(v9928)
  t692 = extract<47:40>(v9928)
  t693 = extract<39:32>(v9928)
  t694 = extract<31:24>(v9928)
  t695 = extract<23:16>(v9928)
  t696 = extract<15:8>(v9928)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400cb799: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14122d899: mov rbp, rsp
    rbp = v2770;

    // 0x14122d8a3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14122d8af: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14122d8b7: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14122d8d1: mov r11, rcx
    r11 = v2826;

    // 0x14122d8ed: mov rsi, rcx
    rsi = v2858;

    // 0x14122d8f4: lea rax, [rdx + 0x20]
    rax = t1;

    // 0x14122d8f8: mov rcx, rdx
    rcx = v2792;

    // 0x14122d8fb: shr rcx, 0x25
    rcx = t2;

    // 0x14122d909: and rax, r9
    rax = t3;

    // 0x14122d912: adc ecx, edx
    rcx = t4;

    // 0x14122d914: shl rcx, 0x25
    rcx = t5;

    // 0x14122d91f: sub rax, r14
    rax = t6;

    // 0x14122d922: add rax, rcx
    rax = t7;

    // 0x14122d929: add rax, r14
    rax = v2924;

    // 0x14122d93e: mov r10, rdx
    r10 = v2971;

    // 0x14122d94b: mov rdx, rdi
    rdx = v2805;

    // 0x14122d94e: mov r8, rdi
    r8 = v2805;

    // 0x14122d967: mov rdi, rdx
    rdi = v3025;

    // 0x14122d96e: or rcx, rdi
    rcx = v2979;

    // 0x14122d971: mov rdi, r8
    rdi = v2988;

    // 0x14122d99f: add rcx, r8
    rcx = v3105;

    // 0x14122d9a2: mov r8, r10
    r8 = v2973;

    // 0x14122d9ad: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14122d9b8: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14122d9c4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14122d9d0: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14122d9dc: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14122d9e8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14122d9f0: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14122d9ff: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14122da0e: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14122da16: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14122da25: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14122da45: mov rax, r14
    rax = v2924;

    // 0x14122da4f: sub rax, rdi
    rax = t8;

    // 0x14122da52: sub rax, rsi
    rax = t9;

    // 0x14122da5f: add rcx, rax
    rcx = t10;

    // 0x14122da62: mov rax, r11
    rax = v2828;

    // 0x14122da65: or rax, r8
    rax = v3309;

    // 0x14122da68: imul rcx, rax
    rcx = v3301;

    // 0x14122da6c: add rsi, rdi
    rsi = t11;

    // 0x14122da6f: add rsi, rcx
    rsi = t12;

    // 0x14122da87: mov rdi, r10
    rdi = v3259;

    // 0x14122da98: lea rsi, [r10 + rcx]
    rsi = v3382;

    // 0x14122dab3: mov rcx, r14
    rcx = v2924;

    // 0x14122dab9: imul rcx, rax
    rcx = v3436;

    // 0x14122dac1: mov rax, rdx
    rax = v3203;

    // 0x14122db0d: mov rcx, r9
    rcx = v3540;

    // 0x14122db31: mov r12, r10
    r12 = v3259;

    // 0x14122db34: xor r12, r14
    r12 = v3568;

    // 0x14122db3b: mov rcx, r12
    rcx = v3590;

    // 0x14122db42: mov r15, r12
    r15 = v3590;

    // 0x14122db59: mov rax, r10
    rax = v3259;

    // 0x14122db5c: xor rax, r13
    rax = v3626;

    // 0x14122db63: mov rcx, rax
    rcx = v3637;

    // 0x14122db6a: mov r12, rax
    r12 = v3637;

    // 0x14122db8c: mov r14, r10
    r14 = v3259;

    // 0x14122db8f: xor r14, rax
    r14 = v3688;

    // 0x14122db96: mov rcx, r14
    rcx = v3699;

    // 0x14122db9d: mov r13, r14
    r13 = v3699;

    // 0x14122dbd8: mov r12, r10
    r12 = v3259;

    // 0x14122dbdb: xor r12, rax
    r12 = v3771;

    // 0x14122dbe2: mov rcx, r12
    rcx = v3782;

    // 0x14122dbe9: mov r13, r12
    r13 = v3782;

    // 0x14122dc1a: mov rdx, r10
    rdx = v3259;

    // 0x14122dc1d: mov r8, r10
    r8 = v3259;

    // 0x14122dc24: mov rsi, r10
    rsi = v3259;

    // 0x14122dcf4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3472;

    // 0x14122dcfb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3838;

    // 0x14122dcff: sub r11, rdi
    r11 = v4207;

    // 0x14122dd22: mov r10, rax
    r10 = v4263;

    // 0x14122dd25: add rcx, rbx
    rcx = v4227;

    // 0x14122dd28: mov rsi, rcx
    rsi = v4271;

    // 0x14122dd35: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2807;

    // 0x14122dd76: add rdi, rdx
    rdi = v4345;

    // 0x14122dd7d: mov rbx, qword ptr [rbp - 8]
    rbx = v2858;

    // 0x14122dd85: add rdx, rcx
    rdx = v4345;

    // 0x14122dd8c: sub rax, rcx
    rax = v4337;

    // 0x14122dda0: mov r11, r10
    r11 = v4269;

    // 0x14122dda3: add rcx, r8
    rcx = v4401;

    // 0x14122dda6: mov r12, qword ptr [rbp - 0x10]
    r12 = v2973;

    // 0x14122ddee: mov r10, r14
    r10 = v4283;

    // 0x14122ddf5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2805;

    // 0x14122ddfc: mov rcx, rdx
    rcx = v4515;

    // 0x14122de23: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3231;

    // 0x14122de2a: sub rdx, rdi
    rdx = t13;

    // 0x14122de2d: add rdx, rcx
    rdx = v4570;

    // 0x14122de30: sub rdx, rax
    rdx = t14;

    // 0x14122de3d: add rsi, rdx
    rsi = t15;

    // 0x14122de44: add rsi, rax
    rsi = v4457;

    // 0x14122de57: mov r8, rsi
    r8 = v4608;

    // 0x14122de7b: sub rdx, rdi
    rdx = t16;

    // 0x14122de7e: sub rdx, rcx
    rdx = t17;

    // 0x14122de81: mov rsi, rdx
    rsi = v4664;

    // 0x14122de8e: add rdx, rsi
    rdx = t18;

    // 0x14122de98: sub rcx, rax
    rcx = v4688;

    // 0x14122deb0: add rsi, rdx
    rsi = v4706;

    // 0x14122deb3: add r8, rdi
    r8 = t19;

    // 0x14122deb6: add r8, rax
    r8 = v4737;

    // 0x14122debd: add r8, rsi
    r8 = v4745;

    // 0x14122def5: add r14, rcx
    r14 = v4778;

    // 0x14122df22: mov r8, qword ptr [rbp - 0x58]
    r8 = v3190;

    // 0x14122df4b: sub rdx, rcx
    rdx = v4902;

    // 0x14122df5f: add rsi, rdi
    rsi = v4920;

    // 0x14122df65: add r14, rcx
    r14 = v4940;

    // 0x14122df68: mov r8, r12
    r8 = v4423;

    // 0x14122df6f: add r14, rsi
    r14 = v4948;

    // 0x14122df7c: mov r12, r10
    r12 = v4511;

    // 0x14122dfa3: add rcx, rdx
    rcx = v4974;

    // 0x14122dfd7: sub rdx, rsi
    rdx = v5060;

    // 0x14122dfee: add rcx, rsi
    rcx = v5086;

    // 0x14122e002: add rax, rdi
    rax = v5104;

    // 0x14122e016: mov r11, qword ptr [rbp - 0x48]
    r11 = v2792;

    // 0x14122e01a: mov rdx, r11
    rdx = v5137;

    // 0x14122e01d: xor rdx, rsi
    rdx = t20;

    // 0x14122e020: imul rdx, rsi
    rdx = t21;

    // 0x14122e024: mov rcx, rdx
    rcx = v5148;

    // 0x14122e027: shr rcx, 0x3c
    rcx = t22;

    // 0x14122e02b: mov rdi, rdx
    rdi = v5148;

    // 0x14122e02e: shr rdi, 0x20
    rdi = t23;

    // 0x14122e032: shr rdi, cl
    rdi = t24;

    // 0x14122e035: xor rdi, rdx
    rdi = t25;

    // 0x14122e042: mov r8, r11
    r8 = v5137;

    // 0x14122e045: xor r8, rdx
    r8 = t26;

    // 0x14122e048: imul r8, rdx
    r8 = t27;

    // 0x14122e04c: mov rcx, r8
    rcx = v5195;

    // 0x14122e04f: shr rcx, 0x3c
    rcx = t28;

    // 0x14122e053: mov r10, r8
    r10 = v5195;

    // 0x14122e056: shr r10, 0x20
    r10 = t29;

    // 0x14122e05a: shr r10, cl
    r10 = t30;

    // 0x14122e05d: imul rdi, rsi
    rdi = t31;

    // 0x14122e061: xor r10, r8
    r10 = t32;

    // 0x14122e064: imul r10, rdx
    r10 = t33;

    // 0x14122e072: mov rsi, r11
    rsi = v5137;

    // 0x14122e075: xor rsi, rdx
    rsi = t34;

    // 0x14122e078: imul rsi, rdx
    rsi = t35;

    // 0x14122e07c: mov rcx, rsi
    rcx = v5250;

    // 0x14122e07f: shr rcx, 0x3c
    rcx = t36;

    // 0x14122e083: mov r8, rsi
    r8 = v5250;

    // 0x14122e086: shr r8, 0x20
    r8 = t37;

    // 0x14122e08a: shr r8, cl
    r8 = t38;

    // 0x14122e08d: xor r8, rsi
    r8 = t39;

    // 0x14122e090: imul r8, rdx
    r8 = t40;

    // 0x14122e094: xor r8, rdi
    r8 = t41;

    // 0x14122e0a1: xor rcx, r8
    rcx = t42;

    // 0x14122e0a4: mov r15, rcx
    r15 = v5299;

    // 0x14122e0b8: mov rsi, r11
    rsi = v5137;

    // 0x14122e0bb: xor rsi, rdx
    rsi = t43;

    // 0x14122e0be: imul rsi, rdx
    rsi = t44;

    // 0x14122e0c2: mov rcx, rsi
    rcx = v5330;

    // 0x14122e0c5: shr rcx, 0x3c
    rcx = t45;

    // 0x14122e0c9: mov r8, rsi
    r8 = v5330;

    // 0x14122e0cc: shr r8, 0x20
    r8 = t46;

    // 0x14122e0d0: shr r8, cl
    r8 = t47;

    // 0x14122e0d3: xor r8, rsi
    r8 = t48;

    // 0x14122e0d6: imul r8, rdx
    r8 = t49;

    // 0x14122e0da: xor r8, rdi
    r8 = t50;

    // 0x14122e0e7: xor rcx, r8
    rcx = t51;

    // 0x14122e0f1: xor r10, rdi
    r10 = t52;

    // 0x14122e105: add rsi, r10
    rsi = t53;

    // 0x14122e10a: or rcx, r15
    rcx = t54;

    // 0x14122e10d: sete bl
    rbx = t55;

    // 0x14122e11a: mov r8, r11
    r8 = v5137;

    // 0x14122e11d: xor r8, rdx
    r8 = t56;

    // 0x14122e120: imul r8, rdx
    r8 = t57;

    // 0x14122e124: mov rcx, r8
    rcx = v5452;

    // 0x14122e127: shr rcx, 0x3c
    rcx = t58;

    // 0x14122e12b: mov r10, r8
    r10 = v5452;

    // 0x14122e12e: shr r10, 0x20
    r10 = t59;

    // 0x14122e132: shr r10, cl
    r10 = t60;

    // 0x14122e135: xor r10, r8
    r10 = t61;

    // 0x14122e138: imul r10, rdx
    r10 = t62;

    // 0x14122e13c: xor r10, rdi
    r10 = t63;

    // 0x14122e14b: xor rdx, r10
    rdx = t64;

    // 0x14122e155: sete cl
    rcx = t65;

    // 0x14122e158: mov r10, rcx
    r10 = v5526;

    // 0x14122e165: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3233;

    // 0x14122e16c: mov r8, r15
    r8 = v5532;

    // 0x14122e16f: xor r8, rdx
    r8 = t66;

    // 0x14122e172: imul r8, rdx
    r8 = t67;

    // 0x14122e176: mov rcx, r8
    rcx = v5543;

    // 0x14122e179: shr rcx, 0x3c
    rcx = t68;

    // 0x14122e17d: mov rdi, r8
    rdi = v5543;

    // 0x14122e180: shr rdi, 0x20
    rdi = t69;

    // 0x14122e184: shr rdi, cl
    rdi = t70;

    // 0x14122e191: mov rax, qword ptr [rbp - 0x20]
    rax = v3330;

    // 0x14122e19d: and r10d, ebx
    r10 = t71;

    // 0x14122e1a0: mov r13, r10
    r13 = v5586;

    // 0x14122e1a7: xor rdi, r8
    rdi = t72;

    // 0x14122e1aa: imul rdi, rdx
    rdi = t73;

    // 0x14122e1b8: mov r10, r15
    r10 = v5532;

    // 0x14122e1bb: xor r10, r8
    r10 = t74;

    // 0x14122e1be: imul r10, r8
    r10 = t75;

    // 0x14122e1c2: mov rcx, r10
    rcx = v5628;

    // 0x14122e1c5: shr rcx, 0x3c
    rcx = t76;

    // 0x14122e1c9: mov rdx, r10
    rdx = v5628;

    // 0x14122e1cc: shr rdx, 0x20
    rdx = t77;

    // 0x14122e1d0: shr rdx, cl
    rdx = t78;

    // 0x14122e1d3: xor rdx, r10
    rdx = t79;

    // 0x14122e1d6: imul rdx, r8
    rdx = t80;

    // 0x14122e1da: xor rdi, rdx
    rdi = t81;

    // 0x14122e1e7: mov r10, r15
    r10 = v5532;

    // 0x14122e1ea: xor r10, r8
    r10 = t82;

    // 0x14122e1ed: imul r10, r8
    r10 = t83;

    // 0x14122e1f1: mov rcx, r10
    rcx = v5686;

    // 0x14122e1f4: shr rcx, 0x3c
    rcx = t84;

    // 0x14122e1f8: mov rbx, r10
    rbx = v5686;

    // 0x14122e1fb: shr rbx, 0x20
    rbx = t85;

    // 0x14122e1ff: shr rbx, cl
    rbx = t86;

    // 0x14122e20c: xor rax, rdi
    rax = t87;

    // 0x14122e216: xor rbx, r10
    rbx = t88;

    // 0x14122e219: imul rbx, r8
    rbx = t89;

    // 0x14122e21d: xor rbx, rdx
    rbx = t90;

    // 0x14122e22a: xor r8, rbx
    r8 = t91;

    // 0x14122e234: imul rsi, r13
    rsi = t92;

    // 0x14122e24f: sub rdi, rsi
    rdi = t93;

    // 0x14122e256: or rax, r8
    rax = t94;

    // 0x14122e259: sete bl
    rbx = t95;

    // 0x14122e266: mov r10, r15
    r10 = v5532;

    // 0x14122e269: mov r13, r15
    r13 = v5532;

    // 0x14122e26c: xor r10, r8
    r10 = t96;

    // 0x14122e26f: imul r10, r8
    r10 = t97;

    // 0x14122e273: mov rcx, r10
    rcx = v5833;

    // 0x14122e276: shr rcx, 0x3c
    rcx = t98;

    // 0x14122e27a: mov r15, r10
    r15 = v5833;

    // 0x14122e27d: shr r15, 0x20
    r15 = t99;

    // 0x14122e281: shr r15, cl
    r15 = t100;

    // 0x14122e284: xor r15, r10
    r15 = t101;

    // 0x14122e287: imul r15, r8
    r15 = t102;

    // 0x14122e28e: xor r15, rdx
    r15 = t103;

    // 0x14122e29d: xor rax, r15
    rax = t104;

    // 0x14122e2a7: sete cl
    rcx = t105;

    // 0x14122e2aa: mov rax, rcx
    rax = v5914;

    // 0x14122e2bb: mov r9, r13
    r9 = v5824;

    // 0x14122e2be: xor r9, r8
    r9 = t106;

    // 0x14122e2c1: imul r9, r8
    r9 = t107;

    // 0x14122e2c5: mov rcx, r9
    rcx = v5931;

    // 0x14122e2c8: shr rcx, 0x3c
    rcx = t108;

    // 0x14122e2cc: mov r15, r9
    r15 = v5931;

    // 0x14122e2cf: shr r15, 0x20
    r15 = t109;

    // 0x14122e2d3: shr r15, cl
    r15 = t110;

    // 0x14122e2dc: xor r15, r9
    r15 = t111;

    // 0x14122e2df: imul r15, r8
    r15 = t112;

    // 0x14122e2e3: xor r15, rdx
    r15 = t113;

    // 0x14122e2ed: add rdi, rsi
    rdi = v5773;

    // 0x14122e2f0: mov rcx, r15
    rcx = v5989;

    // 0x14122e2f3: sub rcx, rdi
    rcx = t114;

    // 0x14122e300: add rdx, rcx
    rdx = t115;

    // 0x14122e307: add rdx, rdi
    rdx = v6007;

    // 0x14122e314: mov r8, r11
    r8 = v5137;

    // 0x14122e317: xor r8, rsi
    r8 = t116;

    // 0x14122e31a: imul r8, rsi
    r8 = t117;

    // 0x14122e31e: mov rcx, r8
    rcx = v6058;

    // 0x14122e321: shr rcx, 0x3c
    rcx = t118;

    // 0x14122e325: mov rdi, r8
    rdi = v6058;

    // 0x14122e328: shr rdi, 0x20
    rdi = t119;

    // 0x14122e32c: shr rdi, cl
    rdi = t120;

    // 0x14122e32f: xor rdi, r8
    rdi = t121;

    // 0x14122e33c: mov r10, r11
    r10 = v5137;

    // 0x14122e33f: xor r10, r9
    r10 = t122;

    // 0x14122e342: imul r10, r9
    r10 = t123;

    // 0x14122e346: mov rcx, r10
    rcx = v6105;

    // 0x14122e349: shr rcx, 0x3c
    rcx = t124;

    // 0x14122e34d: mov r8, r10
    r8 = v6105;

    // 0x14122e350: shr r8, 0x20
    r8 = t125;

    // 0x14122e354: shr r8, cl
    r8 = t126;

    // 0x14122e357: imul rdi, rsi
    rdi = t127;

    // 0x14122e35b: xor r8, r10
    r8 = t128;

    // 0x14122e35e: imul r8, r9
    r8 = t129;

    // 0x14122e362: xor r8, rdi
    r8 = t130;

    // 0x14122e36f: mov r9, r11
    r9 = v5137;

    // 0x14122e372: xor r9, rsi
    r9 = t131;

    // 0x14122e375: imul r9, rsi
    r9 = t132;

    // 0x14122e379: mov rcx, r9
    rcx = v6167;

    // 0x14122e37c: shr rcx, 0x3c
    rcx = t133;

    // 0x14122e380: mov r10, r9
    r10 = v6167;

    // 0x14122e383: shr r10, 0x20
    r10 = t134;

    // 0x14122e387: shr r10, cl
    r10 = t135;

    // 0x14122e394: xor rcx, r8
    rcx = t136;

    // 0x14122e397: xor r10, r9
    r10 = t137;

    // 0x14122e39a: imul r10, rsi
    r10 = t138;

    // 0x14122e39e: xor r10, rdi
    r10 = t139;

    // 0x14122e3ab: xor r8, r10
    r8 = t140;

    // 0x14122e3ae: or r8, rcx
    r8 = t141;

    // 0x14122e3bb: mov r9, r11
    r9 = v5137;

    // 0x14122e3be: xor r9, rsi
    r9 = t142;

    // 0x14122e3c1: imul r9, rsi
    r9 = t143;

    // 0x14122e3c5: mov rcx, r9
    rcx = v6250;

    // 0x14122e3c8: shr rcx, 0x3c
    rcx = t144;

    // 0x14122e3cc: mov r10, r9
    r10 = v6250;

    // 0x14122e3cf: shr r10, 0x20
    r10 = t145;

    // 0x14122e3d3: shr r10, cl
    r10 = t146;

    // 0x14122e3d6: xor r10, r9
    r10 = t147;

    // 0x14122e3d9: imul r10, rsi
    r10 = t148;

    // 0x14122e3dd: xor r10, rdi
    r10 = t149;

    // 0x14122e3ea: xor rcx, r10
    rcx = t150;

    // 0x14122e3ed: mov r10, qword ptr [rbp - 8]
    r10 = v2858;

    // 0x14122e3f4: mov rax, r12
    rax = v4972;

    // 0x14122e403: sub rsi, rdx
    rsi = t151;

    // 0x14122e412: or rcx, r8
    rcx = t152;

    // 0x14122e41a: sete cl
    rcx = t153;

    // 0x14122e420: mov r12, rcx
    r12 = v6357;

    // 0x14122e431: xor r11, r8
    r11 = t154;

    // 0x14122e434: imul r11, r8
    r11 = t155;

    // 0x14122e438: mov rcx, r11
    rcx = v6386;

    // 0x14122e43b: shr rcx, 0x3c
    rcx = t156;

    // 0x14122e43f: mov r10, r11
    r10 = v6386;

    // 0x14122e442: shr r10, 0x20
    r10 = t157;

    // 0x14122e446: shr r10, cl
    r10 = t158;

    // 0x14122e449: xor r10, r11
    r10 = t159;

    // 0x14122e44c: imul r10, r8
    r10 = t160;

    // 0x14122e450: xor r10, rdi
    r10 = t161;

    // 0x14122e45a: mov rcx, r10
    rcx = v6426;

    // 0x14122e45d: sub rcx, rdx
    rcx = t162;

    // 0x14122e460: sub rcx, rsi
    rcx = v6446;

    // 0x14122e46d: add rdi, rcx
    rdi = t163;

    // 0x14122e47a: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3151;

    // 0x14122e481: mov r8, r13
    r8 = v6474;

    // 0x14122e484: xor r8, r10
    r8 = t164;

    // 0x14122e487: imul r8, r10
    r8 = t165;

    // 0x14122e48b: mov rcx, r8
    rcx = v6485;

    // 0x14122e48e: shr rcx, 0x3c
    rcx = t166;

    // 0x14122e492: mov r9, r8
    r9 = v6485;

    // 0x14122e495: shr r9, 0x20
    r9 = t167;

    // 0x14122e499: shr r9, cl
    r9 = t168;

    // 0x14122e49c: xor r9, r8
    r9 = t169;

    // 0x14122e4a9: mov r15, r13
    r15 = v6474;

    // 0x14122e4ac: xor r15, rbx
    r15 = t170;

    // 0x14122e4af: imul r15, rbx
    r15 = t171;

    // 0x14122e4b3: mov rcx, r15
    rcx = v6532;

    // 0x14122e4b6: shr rcx, 0x3c
    rcx = t172;

    // 0x14122e4ba: mov r8, r15
    r8 = v6532;

    // 0x14122e4bd: shr r8, 0x20
    r8 = t173;

    // 0x14122e4c1: shr r8, cl
    r8 = t174;

    // 0x14122e4c4: imul r9, r10
    r9 = t175;

    // 0x14122e4c8: xor r8, r15
    r8 = t176;

    // 0x14122e4cb: imul r8, rbx
    r8 = t177;

    // 0x14122e4cf: xor r9, r8
    r9 = t178;

    // 0x14122e4dc: mov rbx, r13
    rbx = v6474;

    // 0x14122e4df: xor rbx, r10
    rbx = t179;

    // 0x14122e4e2: imul rbx, r10
    rbx = t180;

    // 0x14122e4e6: mov rcx, rbx
    rcx = v6594;

    // 0x14122e4e9: shr rcx, 0x3c
    rcx = t181;

    // 0x14122e4ed: mov r15, rbx
    r15 = v6594;

    // 0x14122e4f0: shr r15, 0x20
    r15 = t182;

    // 0x14122e4f4: shr r15, cl
    r15 = t183;

    // 0x14122e501: xor rcx, r9
    rcx = t184;

    // 0x14122e504: xor r15, rbx
    r15 = t185;

    // 0x14122e507: imul r15, r10
    r15 = t186;

    // 0x14122e50b: xor r15, r8
    r15 = t187;

    // 0x14122e518: xor r9, r15
    r9 = t188;

    // 0x14122e51b: or r9, rcx
    r9 = t189;

    // 0x14122e528: mov rbx, r13
    rbx = v6474;

    // 0x14122e52b: xor rbx, r10
    rbx = t190;

    // 0x14122e52e: imul rbx, r10
    rbx = t191;

    // 0x14122e532: mov rcx, rbx
    rcx = v6677;

    // 0x14122e535: shr rcx, 0x3c
    rcx = t192;

    // 0x14122e539: mov r15, rbx
    r15 = v6677;

    // 0x14122e53c: shr r15, 0x20
    r15 = t193;

    // 0x14122e540: shr r15, cl
    r15 = t194;

    // 0x14122e543: xor r15, rbx
    r15 = t195;

    // 0x14122e546: imul r15, r10
    r15 = t196;

    // 0x14122e54a: xor r15, r8
    r15 = t197;

    // 0x14122e557: xor rcx, r15
    rcx = t198;

    // 0x14122e55e: mov r11, qword ptr [rbp - 0x10]
    r11 = v2973;

    // 0x14122e567: lea r8, [rdx + rsi]
    r8 = v6039;

    // 0x14122e56b: add r8, rdi
    r8 = v6748;

    // 0x14122e578: sub r10, r8
    r10 = t199;

    // 0x14122e586: or rcx, r9
    rcx = t200;

    // 0x14122e589: sete cl
    rcx = t201;

    // 0x14122e58c: mov r9, qword ptr [rbp - 0x50]
    r9 = v4413;

    // 0x14122e590: or r9b, cl
    r9 = t202;

    // 0x14122e593: movzx ecx, r9b
    rcx = t203;

    // 0x14122e59a: mov r9, rcx
    r9 = v6807;

    // 0x14122e5a1: add r8, r10
    r8 = v6750;

    // 0x14122e5ae: sub rcx, r8
    rcx = t204;

    // 0x14122e5b1: add rdx, qword ptr [rbp - 0xe8]
    rdx = t205;

    // 0x14122e5b8: add rdx, rsi
    rdx = v6845;

    // 0x14122e5bb: add rdx, rdi
    rdx = v6853;

    // 0x14122e5be: add rdx, r10
    rdx = v6861;

    // 0x14122e5cb: add rax, rdx
    rax = t206;

    // 0x14122e5d2: add rax, rcx
    rax = v6879;

    // 0x14122e5e3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3218;

    // 0x14122e5ea: mov rdx, r10
    rdx = v6912;

    // 0x14122e5ed: and rdx, r8
    rdx = t207;

    // 0x14122e5f0: add rdx, rdx
    rdx = t208;

    // 0x14122e5f3: lea rcx, [r10 + r8]
    rcx = t209;

    // 0x14122e5f7: mov r9, rcx
    r9 = v6931;

    // 0x14122e5fa: sub rcx, rdx
    rcx = t210;

    // 0x14122e5fd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5586;

    // 0x14122e601: mov r15, qword ptr [rbp - 0x88]
    r15 = v3177;

    // 0x14122e608: imul rdi, r15
    rdi = t211;

    // 0x14122e616: mov rdx, rdi
    rdx = v6947;

    // 0x14122e619: imul rdx, rsi
    rdx = t212;

    // 0x14122e61d: add rdx, r15
    rdx = t213;

    // 0x14122e62a: and r9, rax
    r9 = t214;

    // 0x14122e62d: mov r12, r10
    r12 = v6912;

    // 0x14122e630: shr r12, 0x24
    r12 = t215;

    // 0x14122e634: shr r10, 0x23
    r10 = t216;

    // 0x14122e638: and r10d, 0xe9833f4
    r10 = t217;

    // 0x14122e63f: and rcx, rax
    rcx = t218;

    // 0x14122e647: seta bl
    rbx = t219;

    // 0x14122e64a: or ebx, r10d
    rbx = t220;

    // 0x14122e650: mov r8, qword ptr [rbp - 0x40]
    r8 = v3444;

    // 0x14122e654: mov rax, qword ptr [rbp - 0x60]
    rax = v3416;

    // 0x14122e663: mov r8, qword ptr [rbp - 0x80]
    r8 = v4347;

    // 0x14122e667: mov r10, qword ptr [rbp - 0x70]
    r10 = v4425;

    // 0x14122e66f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4372;

    // 0x14122e673: mov r10, qword ptr [rbp - 0x68]
    r10 = v4440;

    // 0x14122e689: mov rax, qword ptr [rbp - 0x120]
    rax = v4757;

    // 0x14122e69e: adc r12d, r8d
    r12 = t221;

    // 0x14122e6ab: mov rax, qword ptr [rbp - 0x100]
    rax = v5116;

    // 0x14122e6b6: sub r12d, ebx
    r12 = t222;

    // 0x14122e6b9: add r12d, 0x74c19fa
    r12 = t223;

    // 0x14122e6c0: shl r12, 0x24
    r12 = t224;

    // 0x14122e6c4: or r12, rcx
    r12 = t225;

    // 0x14122e6d5: imul rax, rdi
    rax = t226;

    // 0x14122e6d9: sub rax, r15
    rax = t227;

    // 0x14122e6df: imul rsi, r13
    rsi = t228;

    // 0x14122e6e3: add rsi, rax
    rsi = t229;

    // 0x14122e6e6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2807;

    // 0x14122e6fa: mov rdi, r11
    rdi = v7061;

    // 0x14122e700: add rdi, rax
    rdi = v7172;

    // 0x14122e706: mov r14, r8
    r14 = v7199;

    // 0x14122e70f: mov r8, r11
    r8 = v7061;

    // 0x14122e715: add r13, rax
    r13 = t230;

    // 0x14122e718: add r8, rax
    r8 = v7172;

    // 0x14122e71b: add rax, r12
    rax = t231;

    // 0x14122e71e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5779;

    // 0x14122e729: add rdx, rax
    rdx = v6959;

    // 0x14122e72c: sub rsi, rax
    rsi = v7191;

    // 0x14122e72f: sub rdi, rax
    rdi = v7238;

    // 0x14122e732: sub r13, rax
    r13 = v7274;

    // 0x14122e735: sub r8, rax
    r8 = v7282;

    // 0x14122e738: mov r11, qword ptr [rbp - 0x18]
    r11 = v5960;

    // 0x14122e740: add rdx, rsi
    rdx = v7304;

    // 0x14122e743: sub rdi, rsi
    rdi = v7320;

    // 0x14122e746: sub r13, rsi
    r13 = v7328;

    // 0x14122e749: sub r8, rsi
    r8 = v7336;

    // 0x14122e74c: mov r12, qword ptr [rbp - 0x38]
    r12 = v6329;

    // 0x14122e754: add rdx, rdi
    rdx = v7350;

    // 0x14122e757: sub r13, rdi
    r13 = v7366;

    // 0x14122e75a: sub r8, rdi
    r8 = v7374;

    // 0x14122e75d: mov rax, r13
    rax = v7396;

    // 0x14122e760: mov rbx, qword ptr [rbp - 8]
    rbx = v6357;

    // 0x14122e768: add rdx, rax
    rdx = v7388;

    // 0x14122e76b: sub r8, rax
    r8 = v7404;

    // 0x14122e76e: sub r13, rax
    r13 = v7396;

    // 0x14122e771: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6768;

    // 0x14122e779: add rdx, r8
    rdx = v7420;

    // 0x14122e77c: sub r13, r8
    r13 = v7436;

    // 0x14122e77f: mov r9, qword ptr [rbp - 0x10]
    r9 = v6807;

    // 0x14122e787: add r13, rdx
    r13 = v7450;

    // 0x14122e79e: mov r13, r14
    r13 = v7248;

    // 0x14122e7a1: add rax, qword ptr [rbp - 0xb8]
    rax = t232;

    // 0x14122e7b2: add rcx, rax
    rcx = t233;

    // 0x14122e7b5: mov rax, qword ptr [rbp - 0x20]
    rax = v5586;

    // 0x14122e7b9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3164;

    // 0x14122e7c0: imul rax, rsi
    rax = t234;

    // 0x14122e7ce: imul r15, rax
    r15 = t235;

    // 0x14122e7d2: mov rdx, r15
    rdx = v7530;

    // 0x14122e7d5: sub rdx, rsi
    rdx = t236;

    // 0x14122e7d8: add rcx, rdx
    rcx = t237;

    // 0x14122e7e5: imul rax, rdx
    rax = t238;

    // 0x14122e7e9: add rax, rsi
    rax = t239;

    // 0x14122e7f0: mov r14, r10
    r14 = v7298;

    // 0x14122e7f3: add rax, rcx
    rax = v7558;

    // 0x14122e7f6: sub r15, rcx
    r15 = v7530;

    // 0x14122e7f9: imul rdx, rsi
    rdx = t240;

    // 0x14122e7fd: mov rcx, r15
    rcx = v7580;

    // 0x14122e800: sub rcx, rsi
    rcx = t241;

    // 0x14122e803: add rdx, r15
    rdx = t242;

    // 0x14122e80a: add rax, rdx
    rax = v7572;

    // 0x14122e80d: add rcx, qword ptr [rbp - 0x40]
    rcx = v7594;

    // 0x14122e811: sub rcx, rdx
    rcx = v7622;

    // 0x14122e814: sub r15, rdx
    r15 = v7580;

    // 0x14122e817: mov rdx, rcx
    rdx = v7630;

    // 0x14122e81e: add rax, rdx
    rax = v7614;

    // 0x14122e821: sub r15, rdx
    r15 = v7638;

    // 0x14122e824: sub rcx, rdx
    rcx = v7630;

    // 0x14122e827: mov rdx, r15
    rdx = v7660;

    // 0x14122e82a: mov rsi, rbx
    rsi = v7414;

    // 0x14122e831: add rax, rdx
    rax = v7652;

    // 0x14122e834: sub rcx, rdx
    rcx = v7668;

    // 0x14122e837: sub r15, rdx
    r15 = v7660;

    // 0x14122e83e: add rax, rcx
    rax = v7684;

    // 0x14122e841: sub r15, rcx
    r15 = v7700;

    // 0x14122e848: add r15, rax
    r15 = v7712;

    // 0x14122e857: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3416;

    // 0x14122e85b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2792;

    // 0x14122e85f: sub r10, rcx
    r10 = t243;

    // 0x14122e868: mov r15, rsi
    r15 = v7678;

    // 0x14122e86b: mov r11, rsi
    r11 = v7678;

    // 0x14122e86e: or r15, rdi
    r15 = v7444;

    // 0x14122e871: mov rdx, r15
    rdx = v7780;

    // 0x14122e874: or rdx, rbx
    rdx = v7769;

    // 0x14122e87b: mov rax, qword ptr [rbp - 0xc0]
    rax = v2826;

    // 0x14122e882: or rax, rdx
    rax = v7807;

    // 0x14122e885: or rax, r9
    rax = v7809;

    // 0x14122e888: imul rax, r10
    rax = v7759;

    // 0x14122e88c: add rax, rcx
    rax = t244;

    // 0x14122e896: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5508;

    // 0x14122e89d: or rcx, qword ptr [rbp - 0x130]
    rcx = t245;

    // 0x14122e8a6: or rcx, qword ptr [rbp - 0x138]
    rcx = t246;

    // 0x14122e8ad: setne al
    rax = t247;

    // 0x14122e8b0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5896;

    // 0x14122e8b7: or rcx, qword ptr [rbp - 0x110]
    rcx = t248;

    // 0x14122e8be: or eax, r14d
    rax = t249;

    // 0x14122e8c1: or rcx, qword ptr [rbp - 0x118]
    rcx = t250;

    // 0x14122e8c8: setne cl
    rcx = t251;

    // 0x14122e8cb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4481;

    // 0x14122e8d1: or dl, cl
    rdx = t252;

    // 0x14122e8d3: movzx ecx, dl
    rcx = t253;

    // 0x14122e8d6: and ecx, eax
    rcx = t254;

    // 0x14122e8d8: or r15, r12
    r15 = v7382;

    // 0x14122e8db: or r15, rcx
    r15 = v7913;

    // 0x14122e8de: or r15, r9
    r15 = v7927;

    // 0x14122e8f2: imul rax, r15
    rax = t255;

    // 0x14122e900: add rcx, rax
    rcx = t256;

    // 0x14122e903: imul rcx, qword ptr [rbp - 0x58]
    rcx = t257;

    // 0x14122e90c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7061;

    // 0x14122e910: mov rax, rdi
    rax = v7983;

    // 0x14122e924: or rbx, rsi
    rbx = v7897;

    // 0x14122e929: and ecx, dword ptr [rbp - 0x20]
    rcx = t258;

    // 0x14122e92c: or ecx, dword ptr [rbp - 0x18]
    rcx = t258;

    // 0x14122e933: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3205;

    // 0x14122e93a: imul rcx, rdx
    rcx = t259;

    // 0x14122e948: imul r10, rcx
    r10 = t260;

    // 0x14122e956: imul r13, rcx
    r13 = t261;

    // 0x14122e95a: add r10, rdx
    r10 = t262;

    // 0x14122e95d: mov rsi, r13
    rsi = v8070;

    // 0x14122e960: sub rsi, rdx
    rsi = t263;

    // 0x14122e97b: add rcx, rsi
    rcx = t264;

    // 0x14122e97e: add rcx, rax
    rcx = v8119;

    // 0x14122e989: add r10, rcx
    r10 = v8074;

    // 0x14122e98c: sub r13, rcx
    r13 = v8070;

    // 0x14122e98f: mov r12, r13
    r12 = v8158;

    // 0x14122e996: add r10, r12
    r10 = v8150;

    // 0x14122e999: mov r11, rdi
    r11 = v7983;

    // 0x14122e9a6: mov r14, rdi
    r14 = v7983;

    // 0x14122ea37: add r9, qword ptr [rbp - 0x98]
    r9 = t265;

    // 0x14122ea3e: sub r9, qword ptr [rbp - 0x68]
    r9 = v8429;

    // 0x14122ea4a: add r9, r14
    r9 = v8437;

    // 0x14122ea4d: sub r9, r12
    r9 = v8460;

    // 0x14122ea50: sub r13, r12
    r13 = v8158;

    // 0x14122ea53: mov r14, qword ptr [rbp - 0x30]
    r14 = v6768;

    // 0x14122ea5b: add r10, r9
    r10 = v8172;

    // 0x14122ea5e: sub r13, r9
    r13 = v8476;

    // 0x14122ea61: mov r15, qword ptr [rbp - 0x10]
    r15 = v6807;

    // 0x14122ea69: add r13, r10
    r13 = v8490;

    // 0x14122ea76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2807;

    // 0x14122ea80: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2805;

    // 0x14122ea97: mov r10, qword ptr [rbp - 0x18]
    r10 = v5960;

    // 0x14122ea9b: or rbx, r10
    rbx = v8021;

    // 0x14122ea9e: imul rbx, r8
    rbx = v8543;

    // 0x14122eaa5: mov r9, qword ptr [rbp - 0x158]
    r9 = v3864;

    // 0x14122eaac: mov rcx, r9
    rcx = v8572;

    // 0x14122eab5: mov r11, qword ptr [rbp - 0x38]
    r11 = v6329;

    // 0x14122eabd: add rbx, rcx
    rbx = v8560;

    // 0x14122ead0: mov rsi, r8
    rsi = v8606;

    // 0x14122eadb: sub rdx, rcx
    rdx = v8629;

    // 0x14122eade: sub rdx, rsi
    rdx = v8637;

    // 0x14122eaee: add rcx, rax
    rcx = v8564;

    // 0x14122eaf1: sub r8, rsi
    r8 = v8606;

    // 0x14122eaf4: add rcx, rsi
    rcx = v8663;

    // 0x14122eafb: sub r8, rdi
    r8 = v8671;

    // 0x14122eafe: add rcx, rdi
    rcx = v8679;

    // 0x14122eb12: add rdx, r8
    rdx = v8717;

    // 0x14122eb15: mov r8, qword ptr [rbp - 0x28]
    r8 = v4481;

    // 0x14122eb19: or r8, r11
    r8 = v8729;

    // 0x14122eb1c: mov rdi, r11
    rdi = v8592;

    // 0x14122eb1f: or r8, r10
    r8 = v8731;

    // 0x14122eb22: or r8, qword ptr [rbp - 0x48]
    r8 = v8740;

    // 0x14122eb26: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3218;

    // 0x14122eb2d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7148;

    // 0x14122eb31: sub rcx, rsi
    rcx = t266;

    // 0x14122eb34: or r8, r15
    r8 = v8747;

    // 0x14122eb37: imul r8, rcx
    r8 = v8758;

    // 0x14122eb3b: add r8, rsi
    r8 = t267;

    // 0x14122eb4c: imul rax, qword ptr [rbp - 0x88]
    rax = t268;

    // 0x14122eb5e: add r10, rax
    r10 = t269;

    // 0x14122eb61: imul r10, qword ptr [rbp - 0xb8]
    r10 = t270;

    // 0x14122eb69: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3233;

    // 0x14122eb70: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8038;

    // 0x14122eb74: imul rcx, rbx
    rcx = t271;

    // 0x14122eb82: imul rax, rcx
    rax = t272;

    // 0x14122eb90: imul rsi, rcx
    rsi = t273;

    // 0x14122eb9d: mov r8, rsi
    r8 = v8832;

    // 0x14122eba0: sub r8, rbx
    r8 = t274;

    // 0x14122eba3: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7044;

    // 0x14122ebaa: add r15, r8
    r15 = t275;

    // 0x14122ebb1: sub rsi, r15
    rsi = v8832;

    // 0x14122ebb4: mov r9, rsi
    r9 = v8864;

    // 0x14122ebce: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3877;

    // 0x14122ebfd: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x14122ec04: mov r14, qword ptr [rbp - 0x50]
    r14 = v6891;

    // 0x14122ec0c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7472;

    // 0x14122ec18: mov r14, qword ptr [rbp - 0x90]
    r14 = v7732;

    // 0x14122ec24: mov r14, qword ptr [rbp - 0xc0]
    r14 = v7827;

    // 0x14122ec33: mov r14, qword ptr [rbp - 0x60]
    r14 = v7968;

    // 0x14122ec4f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8777;

    // 0x14122ec69: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3868;

    // 0x14122ec8c: sub r8, r15
    r8 = v8842;

    // 0x14122ec8f: add r8, r11
    r8 = t276;

    // 0x14122ec92: add rax, qword ptr [rbp - 0xa8]
    rax = t277;

    // 0x14122ec99: add rax, r15
    rax = v9157;

    // 0x14122ec9c: sub r8, r9
    r8 = v9149;

    // 0x14122ec9f: sub rsi, r9
    rsi = v8864;

    // 0x14122eca2: add rax, r9
    rax = v9165;

    // 0x14122eca5: mov r14, qword ptr [rbp - 0x30]
    r14 = v6768;

    // 0x14122ecad: sub rsi, r8
    rsi = v9181;

    // 0x14122ecb0: add rax, r8
    rax = v9189;

    // 0x14122ecb8: add rax, rsi
    rax = v9211;

    // 0x14122eccd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7084;

    // 0x14122ecd1: lea rax, [rsi + rcx]
    rax = v9242;

    // 0x14122ece2: mov rdx, rsi
    rdx = v9244;

    // 0x14122ecf6: sub rax, rsi
    rax = v9250;

    // 0x14122ecfc: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5779;

    // 0x14122ed07: add rax, rsi
    rax = v9244;

    // 0x14122ed0a: mov r11, qword ptr [rbp - 0x150]
    r11 = v5397;

    // 0x14122ed11: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5989;

    // 0x14122ed18: sub rcx, r11
    rcx = t278;

    // 0x14122ed25: add r8, rcx
    r8 = t279;

    // 0x14122ed32: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5586;

    // 0x14122ed36: imul rsi, rcx
    rsi = t280;

    // 0x14122ed44: add rdx, rsi
    rdx = t281;

    // 0x14122ed4b: mov r10, qword ptr [rbp - 0x178]
    r10 = v3246;

    // 0x14122ed52: sub r10, rax
    r10 = v9363;

    // 0x14122ed55: mov r9, qword ptr [rbp - 0x18]
    r9 = v5960;

    // 0x14122ed67: imul rcx, rdi
    rcx = t282;

    // 0x14122ed6b: sub rsi, rdx
    rsi = v9345;

    // 0x14122ed6e: add rdi, rsi
    rdi = t283;

    // 0x14122ed79: mov r15, qword ptr [rbp - 0x80]
    r15 = v7067;

    // 0x14122ed7d: sub r15, rax
    r15 = v9409;

    // 0x14122ed80: sub r15, r9
    r15 = v9411;

    // 0x14122ed83: sub r10, r9
    r10 = v9365;

    // 0x14122ed86: add r9, rax
    r9 = v9311;

    // 0x14122ed89: mov rax, r15
    rax = v9419;

    // 0x14122ed8c: mov r13, qword ptr [rbp - 0x38]
    r13 = v6329;

    // 0x14122ed94: sub r10, rax
    r10 = v9427;

    // 0x14122ed97: sub r15, rax
    r15 = v9419;

    // 0x14122ed9a: add r9, rax
    r9 = v9447;

    // 0x14122ed9d: mov rax, r10
    rax = v9451;

    // 0x14122eda0: mov rbx, qword ptr [rbp - 8]
    rbx = v6357;

    // 0x14122eda8: sub r15, rax
    r15 = v9459;

    // 0x14122edab: sub r10, rax
    r10 = v9451;

    // 0x14122edae: add r9, rax
    r9 = v9479;

    // 0x14122edb5: sub r10, r15
    r10 = v9491;

    // 0x14122edb8: add r9, r15
    r9 = v9507;

    // 0x14122edbb: mov r15, qword ptr [rbp - 0x10]
    r15 = v6807;

    // 0x14122edc3: add r9, r10
    r9 = v9529;

    // 0x14122edd8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3138;

    // 0x14122ede2: add rax, qword ptr [rbp - 0x140]
    rax = t284;

    // 0x14122eded: add r11, r9
    r11 = t285;

    // 0x14122edf0: sub r9, rax
    r9 = v9554;

    // 0x14122ee0a: add r9, rax
    r9 = v9602;

    // 0x14122ee11: add r9, r10
    r9 = v9604;

    // 0x14122ee4a: add rax, r11
    rax = t286;

    // 0x14122ee4d: add rax, r8
    rax = v9663;

    // 0x14122ee58: sub rsi, rdi
    rsi = v9385;

    // 0x14122ee65: add rax, rsi
    rax = t287;

    // 0x14122ee6c: sub rsi, rax
    rsi = v9690;

    // 0x14122ee79: add r8, rsi
    r8 = t288;

    // 0x14122ee80: sub rsi, r8
    rsi = v9712;

    // 0x14122ee8d: add r9, rsi
    r9 = t289;

    // 0x14122ee94: sub rsi, r9
    rsi = v9734;

    // 0x14122eea1: add r10, rsi
    r10 = t290;

    // 0x14122eea8: add rcx, qword ptr [rbp - 0xe0]
    rcx = t291;

    // 0x14122eeaf: add rcx, rdx
    rcx = v9778;

    // 0x14122eeb2: add rcx, rdi
    rcx = v9786;

    // 0x14122eeb5: add rcx, rax
    rcx = v9794;

    // 0x14122eeb8: add rcx, r8
    rcx = v9802;

    // 0x14122eebb: add rcx, r9
    rcx = v9810;

    // 0x14122eebe: add rcx, r10
    rcx = v9818;

    // 0x14122eecb: add rax, rcx
    rax = t292;

    // 0x14122eece: add rax, qword ptr [rbp - 0x50]
    rax = t293;

    // 0x14122eed9: pop rbp
    rbp = v2057;

    // 0x1403b3b2a: mov rsp, r12
    rsp = v8977;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8992;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9005;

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
    rsi = v9018;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8512;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8721;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9066;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8812;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9223;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9533;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v9878;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v9934;

    // 0x14000b692: imul r9, r8
    r9 = 0x0;

    // 0x14000b696: mov r10, r9
    r10 = v9994;

    // 0x14000b69d: mov rcx, r9
    rcx = v9994;

    // 0x14000b6a7: xor r10, r9
    r10 = v10016;

    // 0x14000b6ae: xor r10, rdx
    r10 = v10030;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t294;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6d5: xor rcx, rdx
    rcx = v10051;

    // 0x14000b6d8: xor rcx, rax
    rcx = v10053;

    // 0x14000b6e5: imul rax, r10
    rax = 0x0;

    // 0x14000b6f0: sub rdx, rax
    rdx = v10073;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x14040c1ba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400cb7aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400cb7bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14122d898: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14122d8ab: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t379;
    *(uint8_t*)0x7fff001fedee = t380;
    *(uint8_t*)0x7fff001feded = t381;
    *(uint8_t*)0x7fff001fedec = t382;
    *(uint8_t*)0x7fff001fedeb = t383;
    *(uint8_t*)0x7fff001fedea = t384;
    *(uint8_t*)0x7fff001fede9 = t385;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14122d8cb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe368e95906e4d5a7;

    // 0x14122d8d4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2826;

    // 0x14122d8e7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe368e95906e4d5a8;

    // 0x14122d8f0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2858;

    // 0x14122d90e: cmp rax, 0x20
    *(bytes<0>*)<sym> = t386;

    // 0x14122d912: adc ecx, edx
    *(bytes<0>*)<sym> = t387;

    // 0x14122d938: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9cfaab0846b7524a;

    // 0x14122d951: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x14122d95e: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122d97b: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122d9a5: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x14122d9b1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x1c;
    *(uint8_t*)0x7fff001fed4e = 0x69;
    *(uint8_t*)0x7fff001fed4d = 0x6a;
    *(uint8_t*)0x7fff001fed4c = 0x7b;
    *(uint8_t*)0x7fff001fed4b = 0x5f;
    *(uint8_t*)0x7fff001fed4a = 0x1;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v3138;

    // 0x14122d9bd: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t388;
    *(uint8_t*)0x7fff001fed86 = t389;
    *(uint8_t*)0x7fff001fed85 = t390;
    *(uint8_t*)0x7fff001fed84 = t391;
    *(uint8_t*)0x7fff001fed83 = t392;
    *(uint8_t*)0x7fff001fed82 = t393;
    *(uint8_t*)0x7fff001fed81 = t394;
    *(uint64_t*)0x7fff001fed80 = v3151;

    // 0x14122d9c9: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t395;
    *(uint8_t*)0x7fff001feda6 = t396;
    *(uint8_t*)0x7fff001feda5 = t397;
    *(uint8_t*)0x7fff001feda4 = t398;
    *(uint8_t*)0x7fff001feda3 = t399;
    *(uint8_t*)0x7fff001feda2 = t400;
    *(uint8_t*)0x7fff001feda1 = t401;
    *(uint64_t*)0x7fff001feda0 = v3164;

    // 0x14122d9d5: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t402;
    *(uint8_t*)0x7fff001fedae = t403;
    *(uint8_t*)0x7fff001fedad = t404;
    *(uint8_t*)0x7fff001fedac = t405;
    *(uint8_t*)0x7fff001fedab = t406;
    *(uint8_t*)0x7fff001fedaa = t407;
    *(uint8_t*)0x7fff001feda9 = t408;
    *(uint64_t*)0x7fff001feda8 = v3177;

    // 0x14122d9e4: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3190;

    // 0x14122d9f8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t409;
    *(uint8_t*)0x7fff001fed9e = t410;
    *(uint8_t*)0x7fff001fed9d = t411;
    *(uint8_t*)0x7fff001fed9c = t412;
    *(uint8_t*)0x7fff001fed9b = t413;
    *(uint8_t*)0x7fff001fed9a = t414;
    *(uint8_t*)0x7fff001fed99 = t415;
    *(uint64_t*)0x7fff001fed98 = v3205;

    // 0x14122da07: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t416;
    *(uint8_t*)0x7fff001fed66 = t417;
    *(uint8_t*)0x7fff001fed65 = t418;
    *(uint8_t*)0x7fff001fed64 = t419;
    *(uint8_t*)0x7fff001fed63 = t420;
    *(uint8_t*)0x7fff001fed62 = t421;
    *(uint8_t*)0x7fff001fed61 = t422;
    *(uint64_t*)0x7fff001fed60 = v3218;

    // 0x14122da1e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t423;
    *(uint8_t*)0x7fff001fed8e = t424;
    *(uint8_t*)0x7fff001fed8d = t425;
    *(uint8_t*)0x7fff001fed8c = t426;
    *(uint8_t*)0x7fff001fed8b = t427;
    *(uint8_t*)0x7fff001fed8a = t428;
    *(uint8_t*)0x7fff001fed89 = t429;
    *(uint64_t*)0x7fff001fed88 = v3233;

    // 0x14122da2d: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t430;
    *(uint8_t*)0x7fff001fecbe = t431;
    *(uint8_t*)0x7fff001fecbd = t432;
    *(uint8_t*)0x7fff001fecbc = t433;
    *(uint8_t*)0x7fff001fecbb = t434;
    *(uint8_t*)0x7fff001fecba = t435;
    *(uint8_t*)0x7fff001fecb9 = t436;
    *(uint64_t*)0x7fff001fecb8 = v3246;

    // 0x14122da48: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t437;
    *(uint8_t*)0x7fff001fed7e = t438;
    *(uint8_t*)0x7fff001fed7d = t439;
    *(uint8_t*)0x7fff001fed7c = t440;
    *(uint8_t*)0x7fff001fed7b = t441;
    *(uint8_t*)0x7fff001fed7a = t442;
    *(uint8_t*)0x7fff001fed79 = t443;
    *(uint64_t*)0x7fff001fed78 = v3231;

    // 0x14122da72: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t444;
    *(uint8_t*)0x7fff001fee16 = t445;
    *(uint8_t*)0x7fff001fee15 = t446;
    *(uint8_t*)0x7fff001fee14 = t447;
    *(uint8_t*)0x7fff001fee13 = t448;
    *(uint8_t*)0x7fff001fee12 = t449;
    *(uint8_t*)0x7fff001fee11 = t450;
    *(uint64_t*)0x7fff001fee10 = v3330;

    // 0x14122da84: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x8c688e86;

    // 0x14122da9f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122daaf: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3416;

    // 0x14122dabd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3444;

    // 0x14122dac4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3203;

    // 0x14122dace: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3472;

    // 0x14122dadc: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x4d;
    *(uint8_t*)0x7fff001fed96 = 0xf6;
    *(uint8_t*)0x7fff001fed95 = 0xf8;
    *(uint8_t*)0x7fff001fed94 = 0x6c;
    *(uint8_t*)0x7fff001fed93 = 0x84;
    *(uint8_t*)0x7fff001fed92 = 0x2;
    *(uint8_t*)0x7fff001fed91 = 0x1a;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x14122db2a: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x14122dc0f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3838;

    // 0x14122dc52: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3877;

    // 0x14122dc6b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3864;

    // 0x14122dc75: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x441206;

    // 0x14122dc8b: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122dc9b: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3868;

    // 0x14122dca5: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x7798b1;

    // 0x14122dcc8: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x3bedfd;

    // 0x14122dcd6: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x8674e;

    // 0x14122dd79: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4347;

    // 0x14122dd88: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4372;

    // 0x14122ddae: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4425;

    // 0x14122ddb6: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4440;

    // 0x14122ddd3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfd8ca8f470afdc37;

    // 0x14122ddda: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4481;

    // 0x14122ddeb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfd8ca8f470afdc38;

    // 0x14122de14: cmp rdx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122dea8: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4413;

    // 0x14122dec0: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t451;
    *(uint8_t*)0x7fff001fed16 = t452;
    *(uint8_t*)0x7fff001fed15 = t453;
    *(uint8_t*)0x7fff001fed14 = t454;
    *(uint8_t*)0x7fff001fed13 = t455;
    *(uint8_t*)0x7fff001fed12 = t456;
    *(uint8_t*)0x7fff001fed11 = t457;
    *(uint64_t*)0x7fff001fed10 = v4757;

    // 0x14122e005: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v5116;

    // 0x14122e0a7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t458;
    *(uint8_t*)0x7fff001fed06 = t459;
    *(uint8_t*)0x7fff001fed05 = t460;
    *(uint8_t*)0x7fff001fed04 = t461;
    *(uint8_t*)0x7fff001fed03 = t462;
    *(uint8_t*)0x7fff001fed02 = t463;
    *(uint8_t*)0x7fff001fed01 = t464;
    *(uint64_t*)0x7fff001fed00 = v5299;

    // 0x14122e0ea: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t465;
    *(uint8_t*)0x7fff001fecfe = t466;
    *(uint8_t*)0x7fff001fecfd = t467;
    *(uint8_t*)0x7fff001fecfc = t468;
    *(uint8_t*)0x7fff001fecfb = t469;
    *(uint8_t*)0x7fff001fecfa = t470;
    *(uint8_t*)0x7fff001fecf9 = t471;
    *(uint64_t*)0x7fff001fecf8 = v5379;

    // 0x14122e0f4: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t472;
    *(uint8_t*)0x7fff001fece6 = t473;
    *(uint8_t*)0x7fff001fece5 = t474;
    *(uint8_t*)0x7fff001fece4 = t475;
    *(uint8_t*)0x7fff001fece3 = t476;
    *(uint8_t*)0x7fff001fece2 = t477;
    *(uint8_t*)0x7fff001fece1 = t478;
    *(uint64_t*)0x7fff001fece0 = v5397;

    // 0x14122e14e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t479;
    *(uint8_t*)0x7fff001fed0e = t480;
    *(uint8_t*)0x7fff001fed0d = t481;
    *(uint8_t*)0x7fff001fed0c = t482;
    *(uint8_t*)0x7fff001fed0b = t483;
    *(uint8_t*)0x7fff001fed0a = t484;
    *(uint8_t*)0x7fff001fed09 = t485;
    *(uint64_t*)0x7fff001fed08 = v5508;

    // 0x14122e199: mov dword ptr [rcx + rax], r13d
    *(uint8_t*)0x7fff001fecb3 = 0x8c;
    *(uint8_t*)0x7fff001fecb2 = 0x68;
    *(uint8_t*)0x7fff001fecb1 = 0x8e;
    *(uint8_t*)0x7fff001fecb0 = 0x86;
    *(uint32_t*)0x7fff001fecb0 = 0x8c688e86;

    // 0x14122e19d: and r10d, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x14122e1a3: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t487;
    *(uint8_t*)0x7fff001fee16 = t488;
    *(uint8_t*)0x7fff001fee15 = t489;
    *(uint8_t*)0x7fff001fee14 = t490;
    *(uint8_t*)0x7fff001fee13 = t491;
    *(uint8_t*)0x7fff001fee12 = t492;
    *(uint8_t*)0x7fff001fee11 = t493;
    *(uint64_t*)0x7fff001fee10 = v5586;

    // 0x14122e20f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t494;
    *(uint8_t*)0x7fff001fed1e = t495;
    *(uint8_t*)0x7fff001fed1d = t496;
    *(uint8_t*)0x7fff001fed1c = t497;
    *(uint8_t*)0x7fff001fed1b = t498;
    *(uint8_t*)0x7fff001fed1a = t499;
    *(uint8_t*)0x7fff001fed19 = t500;
    *(uint64_t*)0x7fff001fed18 = v5717;

    // 0x14122e22d: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t501;
    *(uint8_t*)0x7fff001fed26 = t502;
    *(uint8_t*)0x7fff001fed25 = t503;
    *(uint8_t*)0x7fff001fed24 = t504;
    *(uint8_t*)0x7fff001fed23 = t505;
    *(uint8_t*)0x7fff001fed22 = t506;
    *(uint8_t*)0x7fff001fed21 = t507;
    *(uint64_t*)0x7fff001fed20 = v5755;

    // 0x14122e23e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5779;

    // 0x14122e2a0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t508;
    *(uint8_t*)0x7fff001fed2e = t509;
    *(uint8_t*)0x7fff001fed2d = t510;
    *(uint8_t*)0x7fff001fed2c = t511;
    *(uint8_t*)0x7fff001fed2b = t512;
    *(uint8_t*)0x7fff001fed2a = t513;
    *(uint8_t*)0x7fff001fed29 = t514;
    *(uint64_t*)0x7fff001fed28 = v5896;

    // 0x14122e2d8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5960;

    // 0x14122e2e6: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t515;
    *(uint8_t*)0x7fff001fecee = t516;
    *(uint8_t*)0x7fff001feced = t517;
    *(uint8_t*)0x7fff001fecec = t518;
    *(uint8_t*)0x7fff001feceb = t519;
    *(uint8_t*)0x7fff001fecea = t520;
    *(uint8_t*)0x7fff001fece9 = t521;
    *(uint64_t*)0x7fff001fece8 = v5989;

    // 0x14122e40a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6329;

    // 0x14122e423: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6357;

    // 0x14122e453: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t522;
    *(uint8_t*)0x7fff001fecf6 = t523;
    *(uint8_t*)0x7fff001fecf5 = t524;
    *(uint8_t*)0x7fff001fecf4 = t525;
    *(uint8_t*)0x7fff001fecf3 = t526;
    *(uint8_t*)0x7fff001fecf2 = t527;
    *(uint8_t*)0x7fff001fecf1 = t528;
    *(uint64_t*)0x7fff001fecf0 = v6426;

    // 0x14122e57e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6768;

    // 0x14122e593: movzx ecx, r9b
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x14122e59d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6807;

    // 0x14122e5d5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t531;
    *(uint8_t*)0x7fff001fede6 = t532;
    *(uint8_t*)0x7fff001fede5 = t533;
    *(uint8_t*)0x7fff001fede4 = t534;
    *(uint8_t*)0x7fff001fede3 = t535;
    *(uint8_t*)0x7fff001fede2 = t536;
    *(uint8_t*)0x7fff001fede1 = t537;
    *(uint64_t*)0x7fff001fede0 = v6891;

    // 0x14122e638: and r10d, 0xe9833f4
    *(bytes<0>*)<sym> = t538;

    // 0x14122e644: cmp rcx, r9
    *(bytes<0>*)<sym> = t539;

    // 0x14122e64a: or ebx, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x14122e64d: cmp r9, r8
    *(bytes<0>*)<sym> = t541;

    // 0x14122e65c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x8c;
    *(uint8_t*)0x7fff001fed3a = 0x68;
    *(uint8_t*)0x7fff001fed39 = 0x8e;
    *(uint64_t*)0x7fff001fed38 = v7044;

    // 0x14122e67b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x8c;
    *(uint8_t*)0x7fff001fedb2 = 0x68;
    *(uint8_t*)0x7fff001fedb1 = 0x8e;
    *(uint64_t*)0x7fff001fedb0 = v7067;

    // 0x14122e694: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7084;

    // 0x14122e69e: adc r12d, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x14122e6b2: mov qword ptr [r8 + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v7110;

    // 0x14122e6b6: sub r12d, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x14122e6b9: add r12d, 0x74c19fa
    *(bytes<0>*)<sym> = t544;

    // 0x14122e6c7: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t545;
    *(uint8_t*)0x7fff001fedbe = t546;
    *(uint8_t*)0x7fff001fedbd = t547;
    *(uint8_t*)0x7fff001fedbc = t548;
    *(uint8_t*)0x7fff001fedbb = t549;
    *(uint8_t*)0x7fff001fedba = t550;
    *(uint8_t*)0x7fff001fedb9 = t551;
    *(uint64_t*)0x7fff001fedb8 = v7148;

    // 0x14122e6f6: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x8c;
    *(uint8_t*)0x7fff001fedc2 = 0x68;
    *(uint8_t*)0x7fff001fedc1 = 0x8e;
    *(uint64_t*)0x7fff001fedc0 = v7061;

    // 0x14122e78a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t552;
    *(uint8_t*)0x7fff001fed86 = t553;
    *(uint8_t*)0x7fff001fed85 = t554;
    *(uint8_t*)0x7fff001fed84 = t555;
    *(uint8_t*)0x7fff001fed83 = t556;
    *(uint8_t*)0x7fff001fed82 = t557;
    *(uint8_t*)0x7fff001fed81 = t558;
    *(uint64_t*)0x7fff001fed80 = v7472;

    // 0x14122e84b: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t559;
    *(uint8_t*)0x7fff001feda6 = t560;
    *(uint8_t*)0x7fff001feda5 = t561;
    *(uint8_t*)0x7fff001feda4 = t562;
    *(uint8_t*)0x7fff001feda3 = t563;
    *(uint8_t*)0x7fff001feda2 = t564;
    *(uint8_t*)0x7fff001feda1 = t565;
    *(uint64_t*)0x7fff001feda0 = v7732;

    // 0x14122e877: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7789;

    // 0x14122e88f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t566;
    *(uint8_t*)0x7fff001fed76 = t567;
    *(uint8_t*)0x7fff001fed75 = t568;
    *(uint8_t*)0x7fff001fed74 = t569;
    *(uint8_t*)0x7fff001fed73 = t570;
    *(uint8_t*)0x7fff001fed72 = t571;
    *(uint8_t*)0x7fff001fed71 = t572;
    *(uint64_t*)0x7fff001fed70 = v7827;

    // 0x14122e8be: or eax, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x14122e8d3: movzx ecx, dl
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x14122e8d6: and ecx, eax
    *(bytes<0>*)<sym> = t576;

    // 0x14122e8e1: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t577;
    *(uint8_t*)0x7fff001fedae = t578;
    *(uint8_t*)0x7fff001fedad = t579;
    *(uint8_t*)0x7fff001fedac = t580;
    *(uint8_t*)0x7fff001fedab = t581;
    *(uint8_t*)0x7fff001fedaa = t582;
    *(uint8_t*)0x7fff001feda9 = t583;
    *(uint64_t*)0x7fff001feda8 = v7934;

    // 0x14122e908: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t584;
    *(uint8_t*)0x7fff001fedd6 = t585;
    *(uint8_t*)0x7fff001fedd5 = t586;
    *(uint8_t*)0x7fff001fedd4 = t587;
    *(uint8_t*)0x7fff001fedd3 = t588;
    *(uint8_t*)0x7fff001fedd2 = t589;
    *(uint8_t*)0x7fff001fedd1 = t590;
    *(uint64_t*)0x7fff001fedd0 = v7968;

    // 0x14122e929: and ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t591;

    // 0x14122e92f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t592;
    *(uint8_t*)0x7fff001fedde = t593;
    *(uint8_t*)0x7fff001feddd = t594;
    *(uint8_t*)0x7fff001feddc = t595;
    *(uint8_t*)0x7fff001feddb = t596;
    *(uint8_t*)0x7fff001fedda = t597;
    *(uint8_t*)0x7fff001fedd9 = t598;
    *(uint64_t*)0x7fff001fedd8 = v8038;

    // 0x14122e963: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t599;
    *(uint8_t*)0x7fff001fed9e = t600;
    *(uint8_t*)0x7fff001fed9d = t601;
    *(uint8_t*)0x7fff001fed9c = t602;
    *(uint8_t*)0x7fff001fed9b = t603;
    *(uint8_t*)0x7fff001fed9a = t604;
    *(uint8_t*)0x7fff001fed99 = t605;
    *(uint64_t*)0x7fff001fed98 = v8084;

    // 0x14122e985: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8135;

    // 0x14122e9b4: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffe88e86;

    // 0x14122e9c1: cmp esi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x14122e9fe: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xff800119;

    // 0x14122ea07: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x119;

    // 0x14122ea18: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122eb3e: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t606;
    *(uint8_t*)0x7fff001fee0e = t607;
    *(uint8_t*)0x7fff001fee0d = t608;
    *(uint8_t*)0x7fff001fee0c = t609;
    *(uint8_t*)0x7fff001fee0b = t610;
    *(uint8_t*)0x7fff001fee0a = t611;
    *(uint8_t*)0x7fff001fee09 = t612;
    *(uint64_t*)0x7fff001fee08 = v8777;

    // 0x14122ebc7: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122ebed: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122ebfa: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122ec08: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v8979;

    // 0x14122ec13: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v8992;

    // 0x14122ec1f: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t627;
    *(uint8_t*)0x7fff001fee76 = t628;
    *(uint8_t*)0x7fff001fee75 = t629;
    *(uint8_t*)0x7fff001fee74 = t630;
    *(uint8_t*)0x7fff001fee73 = t631;
    *(uint8_t*)0x7fff001fee72 = t632;
    *(uint8_t*)0x7fff001fee71 = t633;
    *(uint64_t*)0x7fff001fee70 = v9005;

    // 0x14122ec2b: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t634;
    *(uint8_t*)0x7fff001feece = t635;
    *(uint8_t*)0x7fff001feecd = t636;
    *(uint8_t*)0x7fff001feecc = t637;
    *(uint8_t*)0x7fff001feecb = t638;
    *(uint8_t*)0x7fff001feeca = t639;
    *(uint8_t*)0x7fff001feec9 = t640;
    *(uint64_t*)0x7fff001feec8 = v9018;

    // 0x14122ec37: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t641;
    *(uint8_t*)0x7fff001feeee = t642;
    *(uint8_t*)0x7fff001feeed = t643;
    *(uint8_t*)0x7fff001feeec = t644;
    *(uint8_t*)0x7fff001feeeb = t645;
    *(uint8_t*)0x7fff001feeea = t646;
    *(uint8_t*)0x7fff001feee9 = t647;
    *(uint64_t*)0x7fff001feee8 = v9031;

    // 0x14122ec3f: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t648;
    *(uint8_t*)0x7fff001fef2e = t649;
    *(uint8_t*)0x7fff001fef2d = t650;
    *(uint8_t*)0x7fff001fef2c = t651;
    *(uint8_t*)0x7fff001fef2b = t652;
    *(uint8_t*)0x7fff001fef2a = t653;
    *(uint8_t*)0x7fff001fef29 = t654;
    *(uint64_t*)0x7fff001fef28 = v8512;

    // 0x14122ec47: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8721;

    // 0x14122ec53: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t655;
    *(uint8_t*)0x7fff001fef46 = t656;
    *(uint8_t*)0x7fff001fef45 = t657;
    *(uint8_t*)0x7fff001fef44 = t658;
    *(uint8_t*)0x7fff001fef43 = t659;
    *(uint8_t*)0x7fff001fef42 = t660;
    *(uint8_t*)0x7fff001fef41 = t661;
    *(uint64_t*)0x7fff001fef40 = v9066;

    // 0x14122ec5b: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t662;
    *(uint8_t*)0x7fff001fef66 = t663;
    *(uint8_t*)0x7fff001fef65 = t664;
    *(uint8_t*)0x7fff001fef64 = t665;
    *(uint8_t*)0x7fff001fef63 = t666;
    *(uint8_t*)0x7fff001fef62 = t667;
    *(uint8_t*)0x7fff001fef61 = t668;
    *(uint64_t*)0x7fff001fef60 = v8812;

    // 0x14122ecbb: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t669;
    *(uint8_t*)0x7fff001fef9e = t670;
    *(uint8_t*)0x7fff001fef9d = t671;
    *(uint8_t*)0x7fff001fef9c = t672;
    *(uint8_t*)0x7fff001fef9b = t673;
    *(uint8_t*)0x7fff001fef9a = t674;
    *(uint8_t*)0x7fff001fef99 = t675;
    *(uint64_t*)0x7fff001fef98 = v9223;

    // 0x14122ece9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122edc6: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9533;

    // 0x14122ee14: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x2e;
    *(uint8_t*)0x7fff001fefde = 0x31;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x12;
    *(uint8_t*)0x7fff001fefdb = 0x30;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0xee;
    *(uint64_t*)0x7fff001fefd8 = v9616;

    // 0x14122ee26: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xac;
    *(uint8_t*)0x7fff001fefe6 = 0x5e;
    *(uint8_t*)0x7fff001fefe5 = 0x58;
    *(uint8_t*)0x7fff001fefe4 = 0x20;
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0x7b;
    *(uint8_t*)0x7fff001fefe1 = 0x26;
    *(uint64_t*)0x7fff001fefe0 = v9635;

    // 0x14122ee38: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9648;

    // 0x14122ee50: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t676;
    *(uint8_t*)0x7fff001feff6 = t677;
    *(uint8_t*)0x7fff001feff5 = t678;
    *(uint8_t*)0x7fff001feff4 = t679;
    *(uint8_t*)0x7fff001feff3 = t680;
    *(uint8_t*)0x7fff001feff2 = t681;
    *(uint8_t*)0x7fff001feff1 = t682;
    *(uint64_t*)0x7fff001feff0 = v9671;

    // 0x1403b3b2d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403b3b32;

    // 0x1403b3b3a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3b3e;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t683;
    *(uint8_t*)0x7fff001feff6 = t684;
    *(uint8_t*)0x7fff001feff5 = t685;
    *(uint8_t*)0x7fff001feff4 = t686;
    *(uint8_t*)0x7fff001feff3 = t687;
    *(uint8_t*)0x7fff001feff2 = t688;
    *(uint8_t*)0x7fff001feff1 = t689;
    *(uint64_t*)0x7fff001feff0 = v9898;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t690;
    *(uint8_t*)0x7fff001fefee = t691;
    *(uint8_t*)0x7fff001fefed = t692;
    *(uint8_t*)0x7fff001fefec = t693;
    *(uint8_t*)0x7fff001fefeb = t694;
    *(uint8_t*)0x7fff001fefea = t695;
    *(uint8_t*)0x7fff001fefe9 = t696;
    *(uint64_t*)0x7fff001fefe8 = v9928;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xc255d063594a0a5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
