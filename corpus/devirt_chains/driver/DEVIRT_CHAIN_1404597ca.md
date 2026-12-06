# Devirtualized pseudocode — chain driver_1404597ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404597ca` |
| seed | `0xb85b6eaef6cac8ff` |
| insns_emulated | `3835` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x900868e59c244fc7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1093 |
| raw mem_writes | 6565 |
| stmts after lifting | 2524 |
| constant-only writes before fold | 1217 |
| constant-only writes after fold  | 1217 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 649 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x52e41a61a475014e
   rcx = 0x74c3235a5b5021ff
   rdx = 0x899a13dc6ace48d0
   r12 = 0x600000000400
   r13 = 0x14d5a976cc9d3c8a
   rsp = 0x7fff001fedd8
   rip = 0x900868e59c244fc9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3023)
    t2 = zext<?>(v3026)
    t3 = zext<?>(v3035)
    t4 = zext<?>(v3048)
    t5 = zext<?>(v3057)
    t6 = (v3226 - v3219)
    t7 = (v3247 + v3239)
    t8 = (v3588 * v2048)
    t9 = (v3641 + v3272)
   t10 = zext<?>(v3675)
   t11 = zext<?>(v3684)
   t12 = concat(extract<63:8>(v3645), 0x1)
   t13 = concat(extract<63:8>(v3645), 0x0)
   t14 = (v4601 ^ v4597)
   t15 = (v4603 * v4597)
   t16 = (v4614 >> 0x3c)
   t17 = (v4623 >> 0x20)
   t18 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t19 = (v4641 ^ v4639)
   t20 = (v4645 * v4639)
   t21 = (v4656 >> 0x3c)
   t22 = (v4665 >> 0x20)
   t23 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t24 = (v4632 ^ v4610)
   t25 = (v4681 * v4597)
   t26 = (v4674 ^ v4652)
   t27 = (v4692 * v4639)
   t28 = (v4699 ^ v4688)
   t29 = (v4710 + v4703)
   t30 = (v4722 ^ v4720)
   t31 = (v4724 * v4720)
   t32 = (v4735 >> 0x3c)
   t33 = (v4744 >> 0x20)
   t34 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t35 = (v4753 ^ v4731)
   t36 = (v4760 * v4720)
   t37 = (v4767 ^ v4688)
   t38 = (v4778 ^ v4771)
   t39 = (v4789 ^ v4787)
   t40 = (v4791 * v4787)
   t41 = (v4802 >> 0x3c)
   t42 = (v4811 >> 0x20)
   t43 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t44 = (v4820 ^ v4798)
   t45 = (v4827 * v4787)
   t46 = (v4834 ^ v4688)
   t47 = (v4845 ^ v4838)
   t48 = (v4847 | v4780)
   t49 = zext<?>(v4925)
   t50 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t51 = (v4932 ^ v4930)
   t52 = (v4934 * v4930)
   t53 = (v4945 >> 0x3c)
   t54 = (v4954 >> 0x20)
   t55 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t56 = (v4963 ^ v4941)
   t57 = (v4981 * v4930)
   t58 = (v4988 ^ v4688)
   t59 = concat(v4144, v4145, v4146, v4147, v4975, v4976, v4977, v4978)
   t60 = concat(0x0, ((v5014 == 1) ? 0x1 : 0x0))
   t61 = (v5041 ^ v5039)
   t62 = (v5045 * v5039)
   t63 = (v5056 >> 0x3c)
   t64 = (v5065 >> 0x20)
   t65 = (v5067 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t66 = zext<?>(v5081)
   t67 = (v5074 ^ v5052)
   t68 = (v5100 * v5039)
   t69 = (v5113 ^ v5111)
   t70 = (v5115 * v5111)
   t71 = (v5126 >> 0x3c)
   t72 = (v5135 >> 0x20)
   t73 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
   t74 = (v5144 ^ v5122)
   t75 = (v5151 * v5111)
   t76 = (v4712 * v5082)
   t77 = (v5179 - v5162)
   t78 = (v5107 ^ v5158)
   t79 = concat(0x0, ((v5235 == 0) ? 0x1 : 0x0))
   t80 = concat(0x0, ((v5235 == 1) ? 0x1 : 0x0))
   t81 = (v5254 ^ v5252)
   t82 = (v5258 * v5252)
   t83 = (v5269 >> 0x3c)
   t84 = (v5278 >> 0x20)
   t85 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t86 = zext<?>(v5302)
   t87 = (v5287 ^ v5265)
   t88 = (v5310 * v5252)
   t89 = (v5317 ^ v5158)
   t90 = concat(0x0, ((v5350 == 0) ? 0x1 : 0x0))
   t91 = concat(0x0, ((v5350 == 1) ? 0x1 : 0x0))
   t92 = (v5369 ^ v5367)
   t93 = (v5382 * v5367)
   t94 = (v5393 >> 0x3c)
   t95 = (v5402 >> 0x20)
   t96 = (v5404 >> (zext<64>(extract<7:0>(v5395)) & 0x3f))
   t97 = (v5411 ^ v5389)
   t98 = (v5418 * v5367)
   t99 = (v5425 ^ v5158)
  t100 = concat(0x0, ((v5458 == 0) ? 0x1 : 0x0))
  t101 = concat(0x0, ((v5458 == 1) ? 0x1 : 0x0))
  t102 = (v5477 ^ v5475)
  t103 = (v5479 * v5475)
  t104 = (v5490 >> 0x3c)
  t105 = (v5499 >> 0x20)
  t106 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t107 = zext<?>(v5515)
  t108 = zext<?>(v5523)
  t109 = (v5508 ^ v5486)
  t110 = (v5542 * v5475)
  t111 = (v5549 ^ v5158)
  t112 = (v5202 + v5162)
  t113 = (v5579 - v5571)
  t114 = (v5589 + v5581)
  t115 = (v5591 * v5524)
  t116 = (v5599 + v5571)
  t117 = (v5885 - v5603)
  t118 = (v6014 - v5603)
  t119 = (v6016 - v5908)
  t120 = (v6036 ^ v6032)
  t121 = (v6038 * v6032)
  t122 = (v6049 >> 0x3c)
  t123 = (v6058 >> 0x20)
  t124 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
  t125 = (v6074 + v6024)
  t126 = (v6067 ^ v6045)
  t127 = (v6084 * v6032)
  t128 = (v6097 ^ v6095)
  t129 = (v6099 * v6095)
  t130 = (v6110 >> 0x3c)
  t131 = (v6119 >> 0x20)
  t132 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
  t133 = (v6128 ^ v6106)
  t134 = (v6135 * v6095)
  t135 = (v6091 ^ v6142)
  t136 = (v6153 ^ v6146)
  t137 = (v6164 ^ v6162)
  t138 = (v6166 * v6162)
  t139 = (v6177 >> 0x3c)
  t140 = (v6186 >> 0x20)
  t141 = (v6188 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
  t142 = (v6195 ^ v6173)
  t143 = (v6202 * v6162)
  t144 = (v6209 ^ v6142)
  t145 = (v6222 ^ v6220)
  t146 = (v6224 * v6220)
  t147 = (v6235 >> 0x3c)
  t148 = (v6244 >> 0x20)
  t149 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
  t150 = (v6260 ^ v6213)
  t151 = (v6262 | v6155)
  t152 = (v6253 ^ v6231)
  t153 = (v6276 * v6220)
  t154 = (v6283 ^ v6142)
  t155 = (v6294 ^ v6287)
  t156 = (v6338 + v5603)
  t157 = (v6348 - v6340)
  t158 = (v6296 | v6269)
  t159 = concat(0x0, ((v6387 == 1) ? 0x1 : 0x0))
  t160 = (v6034 ^ v6391)
  t161 = (v6393 * v6391)
  t162 = (v6404 >> 0x3c)
  t163 = (v6413 >> 0x20)
  t164 = (v6415 >> (zext<64>(extract<7:0>(v6406)) & 0x3f))
  t165 = (v6422 ^ v6400)
  t166 = (v6429 * v6391)
  t167 = (v6436 ^ v6142)
  t168 = (v6440 - v5603)
  t169 = (v6447 - v5908)
  t170 = (v6479 + v6471)
  t171 = (v6340 + v3731)
  t172 = (v6505 + v6497)
  t173 = (v6577 >> 0xc)
  t174 = (v6603 >> 0x30)
  t175 = (v6612 * v6605)
  t176 = (v6618 - v6579)
  t177 = (v6630 + v6579)
  t178 = (v6614 - v6634)
  t179 = (v6661 * v6669)
  t180 = (v6653 ^ v6675)
  t181 = (v6677 - v6634)
  t182 = (v6692 - v6634)
  t183 = (v6634 + v6671)
  t184 = (v6684 - v6671)
  t185 = (v6694 - v6671)
  t186 = (v6702 + v6746)
  t187 = (v6718 - v6746)
  t188 = (v6791 & v6789)
  t189 = (v6793 + v6793)
  t190 = (v6789 + v6675)
  t191 = (v6808 - v6800)
  t192 = (v6828 & v6826)
  t193 = (v6816 & v6826)
  t194 = (v6844 >> 0x26)
  t195 = (v6675 >> 0x25)
  t196 = zext<?>(v6860)
  t197 = (v6818 & v6826)
  t198 = concat(0x0, (((~(v6884) & ~(v6888)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6892)
  t200 = zext<?>(v6921)
  t201 = zext<?>(v6941)
  t202 = zext<?>(v6950)
  t203 = (v6951 << 0x26)
  t204 = (v6959 | v6868)
  t205 = (v6984 | v6628)
  t206 = (v6995 - v6966)
  t207 = (v6988 * v6997)
  t208 = (v7016 + v6966)
  t209 = (v7028 * v7030)
  t210 = (v7030 - v7020)
  t211 = (v7032 - v7020)
  t212 = (v7050 - v7046)
  t213 = (v7046 + v7020)
  t214 = (v7130 | v6669)
  t215 = (v7146 * v7137)
  t216 = (v7148 + v3272)
  t217 = (v7182 - v7175)
  t218 = (v7192 + v7184)
  t219 = (v7194 * v7137)
  t220 = (v7208 + v7202)
  t221 = (v7235 >> 0x26)
  t222 = zext<?>(v7246)
  t223 = zext<?>(v7249)
  t224 = (0xffffffffffffffff + v6575)
  t225 = (v7257 & v6826)
  t226 = concat(0x0, ((v7279 == 0) ? 0x1 : 0x0))
  t227 = zext<?>(v7283)
  t228 = (v6826 & v6575)
  t229 = zext<?>(v7307)
  t230 = zext<?>(v7316)
  t231 = (v7317 << 0x26)
  t232 = (v7325 | v7292)
  t233 = (v7339 | v7341)
  t234 = (v6575 + v7341)
  t235 = (v7350 - v7343)
  t236 = (v7364 & v7362)
  t237 = (v7352 & v7362)
  t238 = (v7380 >> 0x23)
  t239 = (v6575 >> 0x23)
  t240 = zext<?>(v7396)
  t241 = zext<?>(v7399)
  t242 = zext<?>(v7415)
  t243 = (v7354 & v7362)
  t244 = zext<?>(v7439)
  t245 = (v7440 << 0x23)
  t246 = (v7448 | v7424)
  t247 = (v7462 * v7455)
  t248 = (v7455 - v7332)
  t249 = (v7476 + v7332)
  t250 = (v7464 - v7480)
  t251 = (v7488 * v7144)
  t252 = (v7500 - v7480)
  t253 = (v7480 + v7496)
  t254 = (v7502 - v7496)
  t255 = (v7526 + v7510)
  t256 = (v7763 | v5352)
  t257 = (v7792 * v7341)
  t258 = (v7798 - v7785)
  t259 = (v7800 + v7808)
  t260 = (v7794 - v7820)
  t261 = (v7824 - v7785)
  t262 = (v7832 + v7808)
  t263 = (v7848 * v3835)
  t264 = (v7840 * v7144)
  t265 = (v7810 - v7820)
  t266 = (v7860 - v7856)
  t267 = (v7850 - v7890)
  t268 = (v7892 - v7886)
  t269 = (v7900 * v7854)
  t270 = (v7912 - v7886)
  t271 = (v7914 - v7908)
  t272 = (v7936 | v7943)
  t273 = (v7945 | v7765)
  t274 = (v7959 * v7952)
  t275 = (v7965 + v7961)
  t276 = (v7967 * v3796)
  t277 = (v7992 * v7952)
  t278 = (v7998 + v7994)
  t279 = (v8000 * v3809)
  t280 = (v7820 + v7785)
  t281 = (v8023 + v7856)
  t282 = (v8039 + v8031)
  t283 = (v8041 + v7878)
  t284 = (v7886 + v7890)
  t285 = (v8070 + v7908)
  t286 = (v7930 + v8072)
  t287 = (v8131 | v7943)
  t288 = (v8138 | v7765)
  t289 = (v8152 * v8145)
  t290 = (v8158 * v8160)
  t291 = extract<127:64>((zext<?>(v8158) * 0xeb08bc47834d1bac))
  t292 = (v8163 + v8154)
  t293 = (v8162 + v8175)
  t294 = ((v8185 + v8167) + zext<?>(v8179))
  t295 = (v8261 * v8263)
  t296 = (v8269 + v8265)
  t297 = (v8265 - v8279)
  t298 = (v8291 + v8283)
  t299 = (v8293 * v8301)
  t300 = (v8301 * v8307)
  t301 = (v8313 * v8309)
  t302 = (v8319 * v8309)
  t303 = (v8321 - v8307)
  t304 = (v8325 + v8333)
  t305 = (v8341 * v8333)
  t306 = (v8343 + v8325)
  t307 = (v8315 + v8307)
  t308 = (v8347 - v8337)
  t309 = (v8355 + v8337)
  t310 = (v8406 - v8404)
  t311 = (v8416 + v8408)
  t312 = (v8404 + v3731)
  t313 = (v8436 + v8434)
  t314 = (v8469 * v8263)
  t315 = (v8283 - v8303)
  t316 = (v8483 + v8475)
  t317 = (v8475 - v8493)
  t318 = (v8505 + v8497)
  t319 = (v8527 + v8519)
  t320 = (v8471 + v2805)
  t321 = (v8541 + v8279)
  t322 = (v8549 + v8303)
  t323 = (v8557 + v8493)
  t324 = (v8589 + v8581)
  t325 = (v8591 + v6539)
  t326 = (v8819 * v8817)
  t327 = (v8825 >> 0x20)
  t328 = (v8834 >> 0x3c)
  t329 = (v8827 >> (zext<64>(extract<7:0>(v8836)) & 0x3f))
  t330 = (v8843 ^ v8821)
  t331 = (v8850 * v8817)
  t332 = (v8857 ^ v8815)
  t333 = (v8868 * v8861)
  t334 = (v8874 ^ v8815)
  t335 = (v8876 ^ v8870)
  t336 = (v8890 * v8861)
  t337 = (v8896 ^ v8892)
  t338 = (v8905 * v8861)
  t339 = (v8911 - v8907)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2056)
  t369 = extract<55:48>(v2056)
  t370 = extract<47:40>(v2056)
  t371 = extract<39:32>(v2056)
  t372 = extract<31:24>(v2056)
  t373 = extract<23:16>(v2056)
  t374 = extract<15:8>(v2056)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2055)
  t390 = extract<55:48>(v2055)
  t391 = extract<47:40>(v2055)
  t392 = extract<39:32>(v2055)
  t393 = extract<31:24>(v2055)
  t394 = extract<23:16>(v2055)
  t395 = extract<15:8>(v2055)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v2403)
  t404 = extract<55:48>(v2403)
  t405 = extract<47:40>(v2403)
  t406 = extract<39:32>(v2403)
  t407 = extract<31:24>(v2403)
  t408 = extract<23:16>(v2403)
  t409 = extract<15:8>(v2403)
  t410 = extract<63:56>(v2059)
  t411 = extract<55:48>(v2059)
  t412 = extract<47:40>(v2059)
  t413 = extract<39:32>(v2059)
  t414 = extract<31:24>(v2059)
  t415 = extract<23:16>(v2059)
  t416 = extract<15:8>(v2059)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = extract<63:56>(v2792)
  t425 = extract<55:48>(v2792)
  t426 = extract<47:40>(v2792)
  t427 = extract<39:32>(v2792)
  t428 = extract<31:24>(v2792)
  t429 = extract<23:16>(v2792)
  t430 = extract<15:8>(v2792)
  t431 = extract<31:0>(v2792)
  t432 = (v3023 - 0xe79a43ec)
  t433 = (v3026 + 0x5bd18c87)
  t434 = (0xe79a43ec + v3035)
  t435 = (v3048 + 0xa42e7379)
  t436 = extract<31:24>(v3057)
  t437 = extract<23:16>(v3057)
  t438 = extract<15:8>(v3057)
  t439 = extract<63:56>(v3226)
  t440 = extract<55:48>(v3226)
  t441 = extract<47:40>(v3226)
  t442 = extract<39:32>(v3226)
  t443 = extract<31:24>(v3226)
  t444 = extract<23:16>(v3226)
  t445 = extract<15:8>(v3226)
  t446 = extract<63:56>(v3249)
  t447 = extract<55:48>(v3249)
  t448 = extract<47:40>(v3249)
  t449 = extract<39:32>(v3249)
  t450 = extract<31:24>(v3249)
  t451 = extract<23:16>(v3249)
  t452 = extract<15:8>(v3249)
  t453 = extract<63:56>(v3592)
  t454 = extract<55:48>(v3592)
  t455 = extract<47:40>(v3592)
  t456 = extract<39:32>(v3592)
  t457 = extract<31:24>(v3592)
  t458 = extract<23:16>(v3592)
  t459 = extract<15:8>(v3592)
  t460 = (extract<31:0>(v3673) - 0xb668635e)
  t461 = (v3675 + 0xa23ac3a)
  t462 = extract<63:56>(v3693)
  t463 = extract<55:48>(v3693)
  t464 = extract<47:40>(v3693)
  t465 = extract<39:32>(v3693)
  t466 = extract<31:24>(v3684)
  t467 = extract<23:16>(v3684)
  t468 = extract<15:8>(v3684)
  t469 = extract<63:56>(v3744)
  t470 = extract<55:48>(v3744)
  t471 = extract<47:40>(v3744)
  t472 = extract<39:32>(v3744)
  t473 = extract<31:24>(v3744)
  t474 = extract<23:16>(v3744)
  t475 = extract<15:8>(v3744)
  t476 = extract<63:56>(v3757)
  t477 = extract<55:48>(v3757)
  t478 = extract<47:40>(v3757)
  t479 = extract<39:32>(v3757)
  t480 = extract<31:24>(v3757)
  t481 = extract<23:16>(v3757)
  t482 = extract<15:8>(v3757)
  t483 = extract<63:56>(v3783)
  t484 = extract<55:48>(v3783)
  t485 = extract<47:40>(v3783)
  t486 = extract<39:32>(v3783)
  t487 = extract<31:24>(v3783)
  t488 = extract<23:16>(v3783)
  t489 = extract<15:8>(v3783)
  t490 = extract<63:56>(v3796)
  t491 = extract<55:48>(v3796)
  t492 = extract<47:40>(v3796)
  t493 = extract<39:32>(v3796)
  t494 = extract<31:24>(v3796)
  t495 = extract<23:16>(v3796)
  t496 = extract<15:8>(v3796)
  t497 = extract<63:56>(v3809)
  t498 = extract<55:48>(v3809)
  t499 = extract<47:40>(v3809)
  t500 = extract<39:32>(v3809)
  t501 = extract<31:24>(v3809)
  t502 = extract<23:16>(v3809)
  t503 = extract<15:8>(v3809)
  t504 = extract<63:56>(v3822)
  t505 = extract<55:48>(v3822)
  t506 = extract<47:40>(v3822)
  t507 = extract<39:32>(v3822)
  t508 = extract<31:24>(v3822)
  t509 = extract<23:16>(v3822)
  t510 = extract<15:8>(v3822)
  t511 = extract<63:56>(v3835)
  t512 = extract<55:48>(v3835)
  t513 = extract<47:40>(v3835)
  t514 = extract<39:32>(v3835)
  t515 = extract<31:24>(v3835)
  t516 = extract<23:16>(v3835)
  t517 = extract<15:8>(v3835)
  t518 = extract<63:56>(v3874)
  t519 = extract<55:48>(v3874)
  t520 = extract<47:40>(v3874)
  t521 = extract<39:32>(v3874)
  t522 = extract<31:24>(v3874)
  t523 = extract<23:16>(v3874)
  t524 = extract<15:8>(v3874)
  t525 = extract<63:56>(v3645)
  t526 = extract<55:48>(v3645)
  t527 = extract<47:40>(v3645)
  t528 = extract<39:32>(v3645)
  t529 = extract<31:24>(v3645)
  t530 = extract<23:16>(v3645)
  t531 = extract<15:8>(v3645)
  t532 = extract<31:0>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t533 = extract<31:24>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t534 = extract<23:16>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t535 = extract<15:8>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t536 = (v4992 - v4999)
  t537 = (extract<31:0>(v5037) & extract<31:0>(v4928))
  t538 = extract<63:56>(v5082)
  t539 = extract<55:48>(v5082)
  t540 = extract<47:40>(v5082)
  t541 = extract<39:32>(v5082)
  t542 = extract<31:24>(v5081)
  t543 = extract<23:16>(v5081)
  t544 = extract<15:8>(v5081)
  t545 = (v5206 - v5213)
  t546 = (extract<31:0>(v5250) & 0x1)
  t547 = (v5321 - v5328)
  t548 = (v5429 - v5436)
  t549 = (extract<31:0>(v5473) & extract<31:0>(v5365))
  t550 = (v5515 & v5302)
  t551 = extract<63:56>(v5524)
  t552 = extract<55:48>(v5524)
  t553 = extract<47:40>(v5524)
  t554 = extract<39:32>(v5524)
  t555 = extract<31:24>(v5523)
  t556 = extract<23:16>(v5523)
  t557 = extract<15:8>(v5523)
  t558 = extract<63:56>(v5553)
  t559 = extract<55:48>(v5553)
  t560 = extract<47:40>(v5553)
  t561 = extract<39:32>(v5553)
  t562 = extract<31:24>(v5553)
  t563 = extract<23:16>(v5553)
  t564 = extract<15:8>(v5553)
  t565 = extract<63:56>(v6539)
  t566 = extract<55:48>(v6539)
  t567 = extract<47:40>(v6539)
  t568 = extract<39:32>(v6539)
  t569 = extract<31:24>(v6539)
  t570 = extract<23:16>(v6539)
  t571 = extract<15:8>(v6539)
  t572 = (extract<31:0>(v6853) & 0x1fe84c4)
  t573 = (v6868 - v6837)
  t574 = (extract<31:0>(v6890) | v6860)
  t575 = (v6837 - v6830)
  t576 = (extract<31:0>(v6846) + zext<?>(v6902))
  t577 = extract<63:56>(v6781)
  t578 = extract<55:48>(v6781)
  t579 = extract<47:40>(v6781)
  t580 = extract<39:32>(v6781)
  t581 = extract<31:24>(v6781)
  t582 = extract<23:16>(v6781)
  t583 = extract<15:8>(v6781)
  t584 = (v6921 - v6892)
  t585 = (v6941 + 0xff4262)
  t586 = extract<63:56>(v6966)
  t587 = extract<55:48>(v6966)
  t588 = extract<47:40>(v6966)
  t589 = extract<39:32>(v6966)
  t590 = extract<31:24>(v6966)
  t591 = extract<23:16>(v6966)
  t592 = extract<15:8>(v6966)
  t593 = extract<63:56>(v6997)
  t594 = extract<55:48>(v6997)
  t595 = extract<47:40>(v6997)
  t596 = extract<39:32>(v6997)
  t597 = extract<31:24>(v6997)
  t598 = extract<23:16>(v6997)
  t599 = extract<15:8>(v6997)
  t600 = extract<63:56>(v7089)
  t601 = extract<55:48>(v7089)
  t602 = extract<47:40>(v7089)
  t603 = extract<39:32>(v7089)
  t604 = extract<31:24>(v7089)
  t605 = extract<23:16>(v7089)
  t606 = extract<15:8>(v7089)
  t607 = extract<63:56>(v7152)
  t608 = extract<55:48>(v7152)
  t609 = extract<47:40>(v7152)
  t610 = extract<39:32>(v7152)
  t611 = extract<31:24>(v7152)
  t612 = extract<23:16>(v7152)
  t613 = extract<15:8>(v7152)
  t614 = extract<63:56>(v7216)
  t615 = extract<55:48>(v7216)
  t616 = extract<47:40>(v7216)
  t617 = extract<39:32>(v7216)
  t618 = extract<31:24>(v7216)
  t619 = extract<23:16>(v7216)
  t620 = extract<15:8>(v7216)
  t621 = extract<31:0>(v7237)
  t622 = (v7246 | 0x3ff)
  t623 = (v7259 - v6826)
  t624 = (extract<31:0>(v7281) + extract<31:0>(v7237))
  t625 = (v7259 - v7292)
  t626 = (v7283 - (v7249 + zext<?>(v7301)))
  t627 = (v7307 + 0x3ff)
  t628 = extract<31:0>(v7389)
  t629 = (v7396 | extract<31:0>(v7382))
  t630 = (v7373 - v7366)
  t631 = ((extract<31:0>(v7389) + extract<31:0>(v7382)) + zext<?>(v7409))
  t632 = (v7373 - v7424)
  t633 = (v7415 - (v7399 + zext<?>(v7433)))
  t634 = extract<63:56>(v7530)
  t635 = extract<55:48>(v7530)
  t636 = extract<47:40>(v7530)
  t637 = extract<39:32>(v7530)
  t638 = extract<31:24>(v7530)
  t639 = extract<23:16>(v7530)
  t640 = extract<15:8>(v7530)
  t641 = extract<63:56>(v7765)
  t642 = extract<55:48>(v7765)
  t643 = extract<47:40>(v7765)
  t644 = extract<39:32>(v7765)
  t645 = extract<31:24>(v7765)
  t646 = extract<23:16>(v7765)
  t647 = extract<15:8>(v7765)
  t648 = extract<63:56>(v7975)
  t649 = extract<55:48>(v7975)
  t650 = extract<47:40>(v7975)
  t651 = extract<39:32>(v7975)
  t652 = extract<31:24>(v7975)
  t653 = extract<23:16>(v7975)
  t654 = extract<15:8>(v7975)
  t655 = extract<63:56>(v8008)
  t656 = extract<55:48>(v8008)
  t657 = extract<47:40>(v8008)
  t658 = extract<39:32>(v8008)
  t659 = extract<31:24>(v8008)
  t660 = extract<23:16>(v8008)
  t661 = extract<15:8>(v8008)
  t662 = extract<63:56>(v8049)
  t663 = extract<55:48>(v8049)
  t664 = extract<47:40>(v8049)
  t665 = extract<39:32>(v8049)
  t666 = extract<31:24>(v8049)
  t667 = extract<23:16>(v8049)
  t668 = extract<15:8>(v8049)
  t669 = extract<63:56>(v8080)
  t670 = extract<55:48>(v8080)
  t671 = extract<47:40>(v8080)
  t672 = extract<39:32>(v8080)
  t673 = extract<31:24>(v8080)
  t674 = extract<23:16>(v8080)
  t675 = extract<15:8>(v8080)
  t676 = extract<63:56>(v8385)
  t677 = extract<55:48>(v8385)
  t678 = extract<47:40>(v8385)
  t679 = extract<39:32>(v8385)
  t680 = extract<31:24>(v8385)
  t681 = extract<23:16>(v8385)
  t682 = extract<15:8>(v8385)
  t683 = extract<63:56>(v8450)
  t684 = extract<55:48>(v8450)
  t685 = extract<47:40>(v8450)
  t686 = extract<39:32>(v8450)
  t687 = extract<31:24>(v8450)
  t688 = extract<23:16>(v8450)
  t689 = extract<15:8>(v8450)
  t690 = extract<63:56>(v8669)
  t691 = extract<55:48>(v8669)
  t692 = extract<47:40>(v8669)
  t693 = extract<39:32>(v8669)
  t694 = extract<31:24>(v8669)
  t695 = extract<23:16>(v8669)
  t696 = extract<15:8>(v8669)
  t697 = extract<63:56>(v8645)
  t698 = extract<55:48>(v8645)
  t699 = extract<47:40>(v8645)
  t700 = extract<39:32>(v8645)
  t701 = extract<31:24>(v8645)
  t702 = extract<23:16>(v8645)
  t703 = extract<15:8>(v8645)
  t704 = extract<63:56>(v8667)
  t705 = extract<55:48>(v8667)
  t706 = extract<47:40>(v8667)
  t707 = extract<39:32>(v8667)
  t708 = extract<31:24>(v8667)
  t709 = extract<23:16>(v8667)
  t710 = extract<15:8>(v8667)
  t711 = extract<63:56>(v8653)
  t712 = extract<55:48>(v8653)
  t713 = extract<47:40>(v8653)
  t714 = extract<39:32>(v8653)
  t715 = extract<31:24>(v8653)
  t716 = extract<23:16>(v8653)
  t717 = extract<15:8>(v8653)
  t718 = extract<63:56>(v8685)
  t719 = extract<55:48>(v8685)
  t720 = extract<47:40>(v8685)
  t721 = extract<39:32>(v8685)
  t722 = extract<31:24>(v8685)
  t723 = extract<23:16>(v8685)
  t724 = extract<15:8>(v8685)
  t725 = extract<63:56>(v8675)
  t726 = extract<55:48>(v8675)
  t727 = extract<47:40>(v8675)
  t728 = extract<39:32>(v8675)
  t729 = extract<31:24>(v8675)
  t730 = extract<23:16>(v8675)
  t731 = extract<15:8>(v8675)
  t732 = extract<63:56>(v8683)
  t733 = extract<55:48>(v8683)
  t734 = extract<47:40>(v8683)
  t735 = extract<39:32>(v8683)
  t736 = extract<31:24>(v8683)
  t737 = extract<23:16>(v8683)
  t738 = extract<15:8>(v8683)
  t739 = extract<7:0>(v8907)
  t740 = (0x2 * extract<7:0>(v8907))
  t741 = (0x3 * extract<7:0>(v8907))
  t742 = (0x4 * extract<7:0>(v8907))
  t743 = (0x5 * extract<7:0>(v8907))
  t744 = (0x6 * extract<7:0>(v8907))
  t745 = (0x7 * extract<7:0>(v8907))
  t746 = (0x8 * extract<7:0>(v8907))
  t747 = (0x9 * extract<7:0>(v8907))
  t748 = (0xa * extract<7:0>(v8907))
  t749 = (0xb * extract<7:0>(v8907))
  t750 = (0xc * extract<7:0>(v8907))
  t751 = (0xd * extract<7:0>(v8907))
  t752 = (0xe * extract<7:0>(v8907))
  t753 = (0xf * extract<7:0>(v8907))
  t754 = (0x10 * extract<7:0>(v8907))
  t755 = (0x11 * extract<7:0>(v8907))
  t756 = (0x12 * extract<7:0>(v8907))
  t757 = (0x13 * extract<7:0>(v8907))
  t758 = (0x14 * extract<7:0>(v8907))
  t759 = (0x15 * extract<7:0>(v8907))
  t760 = (0x16 * extract<7:0>(v8907))
  t761 = (0x17 * extract<7:0>(v8907))
  t762 = (0x18 * extract<7:0>(v8907))
  t763 = (0x19 * extract<7:0>(v8907))
  t764 = (0x1a * extract<7:0>(v8907))
  t765 = (0x1b * extract<7:0>(v8907))
  t766 = (0x1c * extract<7:0>(v8907))
  t767 = (0x1d * extract<7:0>(v8907))
  t768 = (0x1e * extract<7:0>(v8907))
  t769 = (0x1f * extract<7:0>(v8907))
  t770 = (0x20 * extract<7:0>(v8907))
  t771 = (0x21 * extract<7:0>(v8907))
  t772 = (0x22 * extract<7:0>(v8907))
  t773 = (0x23 * extract<7:0>(v8907))
  t774 = (0x24 * extract<7:0>(v8907))
  t775 = (0x25 * extract<7:0>(v8907))
  t776 = (0x26 * extract<7:0>(v8907))
  t777 = (0x27 * extract<7:0>(v8907))
  t778 = (0x28 * extract<7:0>(v8907))
  t779 = (0x29 * extract<7:0>(v8907))
  t780 = (0x2a * extract<7:0>(v8907))
  t781 = (0x2b * extract<7:0>(v8907))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401f5448: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14189670c: mov rbp, rsp
    rbp = v2770;

    // 0x141896716: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141896725: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14189672d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141896765: mov r11, r12
    r11 = v2673;

    // 0x141896795: imul rax, rdi
    rax = v2899;

    // 0x1418967bc: mov rsi, rdx
    rsi = v2942;

    // 0x1418967c9: mov rcx, r14
    rcx = v2948;

    // 0x1418967df: imul rdx, rsi
    rdx = v2976;

    // 0x1418967e3: mov r13, rsi
    r13 = v2944;

    // 0x1418967f7: mov ecx, r8d
    rcx = t1;

    // 0x1418967fa: sub ecx, eax
    rcx = t2;

    // 0x1418967fc: add ecx, 0x5bd18c87
    rcx = t3;

    // 0x141896802: imul ecx, edi
    rcx = t3;

    // 0x141896805: add eax, ecx
    rax = t4;

    // 0x141896807: add eax, 0xa42e7379
    rax = t5;

    // 0x141896839: imul r12, rdi
    r12 = v3101;

    // 0x14189686a: imul rdx, rdi
    rdx = v3149;

    // 0x14189686e: mov rcx, r14
    rcx = v2948;

    // 0x14189688a: imul r8, r13
    r8 = v3181;

    // 0x14189689e: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x1418968a6: sub rdx, rcx
    rdx = t6;

    // 0x1418968b3: add rax, rdx
    rax = t7;

    // 0x1418968b6: mov r9, rax
    r9 = v3249;

    // 0x1418968fe: imul rdx, rdi
    rdx = v3319;

    // 0x141896902: mov rcx, r14
    rcx = v2948;

    // 0x141896918: mov r8, rbx
    r8 = v2805;

    // 0x141896928: imul r11, r13
    r11 = v3351;

    // 0x14189695d: imul rdx, rdi
    rdx = v3439;

    // 0x141896961: mov rcx, r14
    rcx = v2948;

    // 0x14189697d: mov rdx, r13
    rdx = v2988;

    // 0x141896984: imul rbx, r13
    rbx = v3471;

    // 0x1418969b5: imul r8, rdi
    r8 = v3548;

    // 0x1418969bc: mov rcx, r14
    rcx = v2948;

    // 0x1418969d9: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x1418969e0: imul rcx, qword ptr [rax + 8]
    rcx = t8;

    // 0x1418969e9: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x1418969f7: mov rbx, r9
    rbx = v3257;

    // 0x1418969fe: imul rbx, rdi
    rbx = v3628;

    // 0x141896a02: add rbx, qword ptr [rbp - 0xb0]
    rbx = t9;

    // 0x141896a17: mov rcx, qword ptr [rbp - 8]
    rcx = v3226;

    // 0x141896a1b: sub ecx, r9d
    rcx = t10;

    // 0x141896a1e: add ecx, 0xa23ac3a
    rcx = t11;

    // 0x141896a24: imul ecx, edi
    rcx = t11;

    // 0x141896a2b: imul r13, rdx
    r13 = v3580;

    // 0x141896a43: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141896a4d: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141896a55: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141896a63: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x141896a6e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141896a79: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141896a87: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x141896a95: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141896aa3: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141896acd: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141896ae5: mov eax, dword ptr [rbp - 0x10]
    rax = t5;

    // 0x141896b00: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2805;

    // 0x141896b0a: mov r10, rcx
    r10 = v3920;

    // 0x141896b2a: add r8, rax
    r8 = v3964;

    // 0x141896b5c: add r10, rax
    r10 = v4026;

    // 0x141896b68: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3770;

    // 0x141896bc5: add rdx, rax
    rdx = v4193;

    // 0x141896bdf: setb bl
    rbx = t12;

    // 0x141896c0a: setb bl
    rbx = t13;

    // 0x141896c3a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2988;

    // 0x141896c3e: imul r14, rdx
    r14 = v4337;

    // 0x141896c56: mov rsi, r9
    rsi = v3729;

    // 0x141896c64: add r14, rdi
    r14 = v4386;

    // 0x141896c99: mov r12, qword ptr [rbp - 0x28]
    r12 = v2878;

    // 0x141896c9d: imul rax, r12
    rax = v4469;

    // 0x141896cc1: imul r9, rdx
    r9 = v4510;

    // 0x141896cf3: add rcx, rdi
    rcx = v4566;

    // 0x141896d04: mov rax, qword ptr [rbp - 0x40]
    rax = v3783;

    // 0x141896d08: mov r13, rax
    r13 = v4599;

    // 0x141896d0b: xor r13, rdi
    r13 = t14;

    // 0x141896d0e: imul r13, rdi
    r13 = t15;

    // 0x141896d12: mov rcx, r13
    rcx = v4610;

    // 0x141896d15: shr rcx, 0x3c
    rcx = t16;

    // 0x141896d19: mov rsi, r13
    rsi = v4610;

    // 0x141896d1c: shr rsi, 0x20
    rsi = t17;

    // 0x141896d20: shr rsi, cl
    rsi = t18;

    // 0x141896d2d: mov rdx, rax
    rdx = v4599;

    // 0x141896d30: mov r14, rax
    r14 = v4599;

    // 0x141896d33: xor rdx, r9
    rdx = t19;

    // 0x141896d36: imul rdx, r9
    rdx = t20;

    // 0x141896d3a: mov rcx, rdx
    rcx = v4652;

    // 0x141896d3d: shr rcx, 0x3c
    rcx = t21;

    // 0x141896d41: mov rax, rdx
    rax = v4652;

    // 0x141896d44: shr rax, 0x20
    rax = t22;

    // 0x141896d48: shr rax, cl
    rax = t23;

    // 0x141896d4b: xor rsi, r13
    rsi = t24;

    // 0x141896d4e: imul rsi, rdi
    rsi = t25;

    // 0x141896d52: xor rax, rdx
    rax = t26;

    // 0x141896d55: imul rax, r9
    rax = t27;

    // 0x141896d59: xor rax, rsi
    rax = t28;

    // 0x141896d66: add rdi, rax
    rdi = t29;

    // 0x141896d73: mov rdx, r14
    rdx = v4643;

    // 0x141896d76: xor rdx, rax
    rdx = t30;

    // 0x141896d79: imul rdx, rax
    rdx = t31;

    // 0x141896d7d: mov rcx, rdx
    rcx = v4731;

    // 0x141896d80: shr rcx, 0x3c
    rcx = t32;

    // 0x141896d84: mov r9, rdx
    r9 = v4731;

    // 0x141896d87: shr r9, 0x20
    r9 = t33;

    // 0x141896d8b: shr r9, cl
    r9 = t34;

    // 0x141896d8e: xor r9, rdx
    r9 = t35;

    // 0x141896d91: imul r9, rax
    r9 = t36;

    // 0x141896d95: xor r9, rsi
    r9 = t37;

    // 0x141896da2: xor r13, r9
    r13 = t38;

    // 0x141896daf: mov rdx, r14
    rdx = v4643;

    // 0x141896db2: xor rdx, rax
    rdx = t39;

    // 0x141896db5: imul rdx, rax
    rdx = t40;

    // 0x141896db9: mov rcx, rdx
    rcx = v4798;

    // 0x141896dbc: shr rcx, 0x3c
    rcx = t41;

    // 0x141896dc0: mov r9, rdx
    r9 = v4798;

    // 0x141896dc3: shr r9, 0x20
    r9 = t42;

    // 0x141896dc7: shr r9, cl
    r9 = t43;

    // 0x141896dca: xor r9, rdx
    r9 = t44;

    // 0x141896dcd: imul r9, rax
    r9 = t45;

    // 0x141896dd1: xor r9, rsi
    r9 = t46;

    // 0x141896dde: xor rcx, r9
    rcx = t47;

    // 0x141896de1: or bl, byte ptr [rbp - 0x58]
    rbx = t13;

    // 0x141896de4: add bl, byte ptr [rbp - 0x60]
    rbx = t13;

    // 0x141896de7: shl bl, 6
    rbx = t13;

    // 0x141896e01: or rcx, r13
    rcx = t48;

    // 0x141896e04: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3655;

    // 0x141896e08: mov rdx, qword ptr [rbp - 8]
    rdx = v3693;

    // 0x141896e0c: lea edx, [rcx + rdx - 0xa23ac3a]
    rdx = t49;

    // 0x141896e13: sete al
    rax = t50;

    // 0x141896e20: mov rbx, r14
    rbx = v4643;

    // 0x141896e23: xor rbx, r9
    rbx = t51;

    // 0x141896e26: imul rbx, r9
    rbx = t52;

    // 0x141896e2a: mov rcx, rbx
    rcx = v4941;

    // 0x141896e2d: shr rcx, 0x3c
    rcx = t53;

    // 0x141896e31: mov r13, rbx
    r13 = v4941;

    // 0x141896e34: shr r13, 0x20
    r13 = t54;

    // 0x141896e38: shr r13, cl
    r13 = t55;

    // 0x141896e45: mov r10, qword ptr [rbp - 0x48]
    r10 = v3392;

    // 0x141896e4d: xor r13, rbx
    r13 = t56;

    // 0x141896e50: imul r13, r9
    r13 = t57;

    // 0x141896e54: xor r13, rsi
    r13 = t58;

    // 0x141896e70: mov rcx, qword ptr [rcx + r11]
    rcx = t59;

    // 0x141896e85: mov rcx, qword ptr [rcx + r8]
    rcx = t59;

    // 0x141896e89: sete dl
    rdx = t60;

    // 0x141896e8c: mov r9, rdx
    r9 = v5035;

    // 0x141896e99: mov rsi, rcx
    rsi = v5033;

    // 0x141896e9c: mov rbx, rcx
    rbx = v5033;

    // 0x141896e9f: xor rsi, rdx
    rsi = t61;

    // 0x141896ea2: imul rsi, rdx
    rsi = t62;

    // 0x141896ea6: mov rcx, rsi
    rcx = v5052;

    // 0x141896ea9: shr rcx, 0x3c
    rcx = t63;

    // 0x141896ead: mov r8, rsi
    r8 = v5052;

    // 0x141896eb0: shr r8, 0x20
    r8 = t64;

    // 0x141896eb4: shr r8, cl
    r8 = t65;

    // 0x141896eb7: and r9d, eax
    r9 = t66;

    // 0x141896ebe: xor r8, rsi
    r8 = t67;

    // 0x141896ec1: imul r8, rdx
    r8 = t68;

    // 0x141896ecf: mov rsi, rbx
    rsi = v5043;

    // 0x141896ed2: xor rsi, rdx
    rsi = t69;

    // 0x141896ed5: imul rsi, rdx
    rsi = t70;

    // 0x141896ed9: mov rcx, rsi
    rcx = v5122;

    // 0x141896edc: shr rcx, 0x3c
    rcx = t71;

    // 0x141896ee0: mov rax, rsi
    rax = v5122;

    // 0x141896ee3: shr rax, 0x20
    rax = t72;

    // 0x141896ee7: shr rax, cl
    rax = t73;

    // 0x141896eea: xor rax, rsi
    rax = t74;

    // 0x141896eed: imul rax, rdx
    rax = t75;

    // 0x141896ef1: imul rdi, r9
    rdi = t76;

    // 0x141896ef5: mov r13, r12
    r13 = v4477;

    // 0x141896efb: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x141896f0c: sub rdx, rdi
    rdx = t77;

    // 0x141896f16: imul rdx, rcx
    rdx = v5181;

    // 0x141896f1a: xor r8, rax
    r8 = t78;

    // 0x141896f2f: setne r9b
    r9 = t79;

    // 0x141896f3a: sete sil
    rsi = t80;

    // 0x141896f48: mov r9, rbx
    r9 = v5043;

    // 0x141896f4b: mov r10, rbx
    r10 = v5043;

    // 0x141896f4e: xor r9, r8
    r9 = t81;

    // 0x141896f51: imul r9, r8
    r9 = t82;

    // 0x141896f55: mov rcx, r9
    rcx = v5265;

    // 0x141896f58: shr rcx, 0x3c
    rcx = t83;

    // 0x141896f5c: mov r14, r9
    r14 = v5265;

    // 0x141896f5f: shr r14, 0x20
    r14 = t84;

    // 0x141896f63: shr r14, cl
    r14 = t85;

    // 0x141896f70: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4034;

    // 0x141896f78: and esi, r13d
    rsi = t86;

    // 0x141896f7b: xor r14, r9
    r14 = t87;

    // 0x141896f7e: imul r14, r8
    r14 = t88;

    // 0x141896f82: xor r14, rax
    r14 = t89;

    // 0x141896f97: setne r8b
    r8 = t90;

    // 0x141896fa2: sete bl
    rbx = t91;

    // 0x141896faf: mov r9, r10
    r9 = v5256;

    // 0x141896fb6: xor r9, r8
    r9 = t92;

    // 0x141896fb9: imul r9, r8
    r9 = t93;

    // 0x141896fbd: mov rcx, r9
    rcx = v5389;

    // 0x141896fc0: shr rcx, 0x3c
    rcx = t94;

    // 0x141896fc4: mov r14, r9
    r14 = v5389;

    // 0x141896fc7: shr r14, 0x20
    r14 = t95;

    // 0x141896fcb: shr r14, cl
    r14 = t96;

    // 0x141896fce: xor r14, r9
    r14 = t97;

    // 0x141896fd1: imul r14, r8
    r14 = t98;

    // 0x141896fd5: xor r14, rax
    r14 = t99;

    // 0x141896feb: setne r8b
    r8 = t100;

    // 0x141896ff3: sete r15b
    r15 = t101;

    // 0x141897001: mov r14, r10
    r14 = v5256;

    // 0x141897004: xor r14, r9
    r14 = t102;

    // 0x141897007: imul r14, r9
    r14 = t103;

    // 0x14189700b: mov rcx, r14
    rcx = v5486;

    // 0x14189700e: shr rcx, 0x3c
    rcx = t104;

    // 0x141897012: mov r8, r14
    r8 = v5486;

    // 0x141897015: shr r8, 0x20
    r8 = t105;

    // 0x141897019: shr r8, cl
    r8 = t106;

    // 0x14189701c: and r15d, ebx
    r15 = t107;

    // 0x14189701f: and r15d, esi
    r15 = t108;

    // 0x141897026: xor r8, r14
    r8 = t109;

    // 0x141897029: imul r8, r9
    r8 = t110;

    // 0x14189702d: xor r8, rax
    r8 = t111;

    // 0x141897034: add rdx, rdi
    rdx = t112;

    // 0x141897037: mov rcx, r8
    rcx = v5553;

    // 0x14189703a: sub rcx, rdx
    rcx = t113;

    // 0x141897047: add r11, rcx
    r11 = t114;

    // 0x14189704a: imul r11, r15
    r11 = t115;

    // 0x14189704e: add r11, rdx
    r11 = t116;

    // 0x14189705b: mov rax, qword ptr [rbp - 0x78]
    rax = v3770;

    // 0x14189705f: mov rdi, rax
    rdi = v5613;

    // 0x141897062: xor rdi, rsi
    rdi = v5611;

    // 0x141897069: mov rcx, rdi
    rcx = v5624;

    // 0x141897070: mov rdx, rdi
    rdx = v5624;

    // 0x141897084: mov rbx, rax
    rbx = v5613;

    // 0x141897087: xor rbx, r9
    rbx = v5653;

    // 0x14189708e: mov rcx, rbx
    rcx = v5664;

    // 0x141897095: mov r14, rbx
    r14 = v5664;

    // 0x1418970c7: mov r9, rax
    r9 = v5613;

    // 0x1418970ca: xor r9, rdi
    r9 = v5731;

    // 0x1418970d1: mov rcx, r9
    rcx = v5742;

    // 0x1418970d8: mov r14, r9
    r14 = v5742;

    // 0x141897103: mov r9, rax
    r9 = v5613;

    // 0x141897106: mov r10, rax
    r10 = v5613;

    // 0x141897109: xor r9, rdi
    r9 = v5798;

    // 0x141897110: mov rcx, r9
    rcx = v5811;

    // 0x141897117: mov r14, r9
    r14 = v5811;

    // 0x14189713b: mov r15, qword ptr [rbp - 0x80]
    r15 = v2988;

    // 0x14189714f: sub r8, r11
    r8 = t117;

    // 0x14189715a: imul r8, rax
    r8 = v5887;

    // 0x141897171: mov rbx, r10
    rbx = v5802;

    // 0x141897174: xor rbx, r9
    rbx = v5928;

    // 0x14189717b: mov rcx, rbx
    rcx = v5939;

    // 0x141897182: mov rax, rbx
    rax = v5939;

    // 0x141897196: mov r10, qword ptr [rbp - 0x18]
    r10 = v4411;

    // 0x14189719a: mov r14, qword ptr [rbp - 0x10]
    r14 = v4578;

    // 0x1418971b3: mov rdx, rax
    rdx = v5996;

    // 0x1418971b6: sub rdx, r11
    rdx = t118;

    // 0x1418971b9: sub rdx, r8
    rdx = t119;

    // 0x1418971c6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x1418971cd: mov rbx, rdi
    rbx = v6034;

    // 0x1418971d0: xor rbx, r10
    rbx = t120;

    // 0x1418971d3: imul rbx, r10
    rbx = t121;

    // 0x1418971d7: mov rcx, rbx
    rcx = v6045;

    // 0x1418971da: shr rcx, 0x3c
    rcx = t122;

    // 0x1418971de: mov r14, rbx
    r14 = v6045;

    // 0x1418971e1: shr r14, 0x20
    r14 = t123;

    // 0x1418971e5: shr r14, cl
    r14 = t124;

    // 0x1418971f2: add r9, rdx
    r9 = t125;

    // 0x1418971f5: xor r14, rbx
    r14 = t126;

    // 0x1418971f8: imul r14, r10
    r14 = t127;

    // 0x141897206: mov r10, rdi
    r10 = v6034;

    // 0x141897209: xor r10, rdx
    r10 = t128;

    // 0x14189720c: imul r10, rdx
    r10 = t129;

    // 0x141897210: mov rcx, r10
    rcx = v6106;

    // 0x141897213: shr rcx, 0x3c
    rcx = t130;

    // 0x141897217: mov rbx, r10
    rbx = v6106;

    // 0x14189721a: shr rbx, 0x20
    rbx = t131;

    // 0x14189721e: shr rbx, cl
    rbx = t132;

    // 0x141897221: xor rbx, r10
    rbx = t133;

    // 0x141897224: imul rbx, rdx
    rbx = t134;

    // 0x141897228: xor r14, rbx
    r14 = t135;

    // 0x141897235: xor rdx, r14
    rdx = t136;

    // 0x141897242: mov r12, rdi
    r12 = v6034;

    // 0x141897245: xor r12, r10
    r12 = t137;

    // 0x141897248: imul r12, r10
    r12 = t138;

    // 0x14189724c: mov rcx, r12
    rcx = v6173;

    // 0x14189724f: shr rcx, 0x3c
    rcx = t139;

    // 0x141897253: mov r14, r12
    r14 = v6173;

    // 0x141897256: shr r14, 0x20
    r14 = t140;

    // 0x14189725a: shr r14, cl
    r14 = t141;

    // 0x14189725d: xor r14, r12
    r14 = t142;

    // 0x141897260: imul r14, r10
    r14 = t143;

    // 0x141897264: xor r14, rbx
    r14 = t144;

    // 0x141897271: mov r12, rdi
    r12 = v6034;

    // 0x141897274: xor r12, r10
    r12 = t145;

    // 0x141897277: imul r12, r10
    r12 = t146;

    // 0x14189727b: mov rcx, r12
    rcx = v6231;

    // 0x14189727e: shr rcx, 0x3c
    rcx = t147;

    // 0x141897282: mov r13, r12
    r13 = v6231;

    // 0x141897285: shr r13, 0x20
    r13 = t148;

    // 0x141897289: shr r13, cl
    r13 = t149;

    // 0x141897296: xor rcx, r14
    rcx = t150;

    // 0x141897299: or rcx, rdx
    rcx = t151;

    // 0x14189729c: xor r13, r12
    r13 = t152;

    // 0x14189729f: imul r13, r10
    r13 = t153;

    // 0x1418972a3: xor r13, rbx
    r13 = t154;

    // 0x1418972b0: xor r10, r13
    r10 = t155;

    // 0x1418972be: mov r15, qword ptr [rbp - 0x50]
    r15 = v2807;

    // 0x1418972c5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3729;

    // 0x1418972cf: lea r14, [r8 + r9]
    r14 = v5908;

    // 0x1418972d3: add r14, r11
    r14 = t156;

    // 0x1418972e0: sub r13, r14
    r13 = t157;

    // 0x1418972f0: or r10, rcx
    r10 = t158;

    // 0x1418972f3: sete dl
    rdx = t159;

    // 0x141897300: xor rdi, r10
    rdi = t160;

    // 0x141897303: imul rdi, r10
    rdi = t161;

    // 0x141897307: mov rcx, rdi
    rcx = v6400;

    // 0x14189730a: shr rcx, 0x3c
    rcx = t162;

    // 0x14189730e: mov r12, rdi
    r12 = v6400;

    // 0x141897311: shr r12, 0x20
    r12 = t163;

    // 0x141897315: shr r12, cl
    r12 = t164;

    // 0x141897318: xor r12, rdi
    r12 = t165;

    // 0x14189731b: imul r12, r10
    r12 = t166;

    // 0x14189731f: xor r12, rbx
    r12 = t167;

    // 0x141897322: sub r12, r11
    r12 = t168;

    // 0x141897325: sub r12, r8
    r12 = t169;

    // 0x141897328: sub r12, r9
    r12 = v6455;

    // 0x14189732b: sub r12, r13
    r12 = v6463;

    // 0x141897338: add rax, r12
    rax = t170;

    // 0x14189733b: add r14, qword ptr [rbp - 0xc0]
    r14 = t171;

    // 0x141897342: add r14, r13
    r14 = v6489;

    // 0x14189734f: add r12, r14
    r12 = t172;

    // 0x141897358: mov r10, rdx
    r10 = v6515;

    // 0x14189735f: add r12, rax
    r12 = v6507;

    // 0x141897372: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5018;

    // 0x141897379: mov rdi, r11
    rdi = v6575;

    // 0x14189737c: shr rdi, cl
    rdi = t173;

    // 0x141897388: mov r8, r11
    r8 = v6575;

    // 0x14189738b: shr r8, cl
    r8 = t174;

    // 0x141897398: imul rax, r8
    rax = t175;

    // 0x14189739c: mov rcx, r8
    rcx = v6605;

    // 0x14189739f: sub rcx, rdi
    rcx = t176;

    // 0x1418973a2: mov r13, qword ptr [rbp - 0x38]
    r13 = v5189;

    // 0x1418973a6: imul rcx, r13
    rcx = v6620;

    // 0x1418973aa: add rcx, rdi
    rcx = t177;

    // 0x1418973c7: sub rax, rcx
    rax = t178;

    // 0x1418973ca: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5524;

    // 0x1418973ce: imul rax, rdx
    rax = t179;

    // 0x1418973d2: mov r9, qword ptr [rbp - 0x40]
    r9 = v3783;

    // 0x1418973d6: xor r8, r9
    r8 = t180;

    // 0x1418973d9: sub r8, rcx
    r8 = t181;

    // 0x1418973dc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3592;

    // 0x1418973e0: sub rsi, rcx
    rsi = t182;

    // 0x1418973e3: add rcx, rax
    rcx = t183;

    // 0x1418973e6: sub r8, rax
    r8 = t184;

    // 0x1418973e9: sub rsi, rax
    rsi = t185;

    // 0x1418973ec: mov rax, qword ptr [rbp - 0x18]
    rax = v6303;

    // 0x1418973f0: or rax, qword ptr [rbp - 0x48]
    rax = v5895;

    // 0x1418973f8: imul r8, rax
    r8 = v6710;

    // 0x1418973fc: add rcx, r8
    rcx = t186;

    // 0x1418973ff: sub rsi, r8
    rsi = t187;

    // 0x141897402: mov rax, r10
    rax = v6526;

    // 0x141897405: or rax, qword ptr [rbp - 0x30]
    rax = v6358;

    // 0x14189740d: mov r10, rax
    r10 = v6768;

    // 0x141897410: add rsi, rcx
    rsi = v6750;

    // 0x14189741d: mov rcx, r9
    rcx = v6675;

    // 0x141897420: and rcx, rax
    rcx = t188;

    // 0x141897423: add rcx, rcx
    rcx = t189;

    // 0x141897426: add rax, r9
    rax = t190;

    // 0x141897429: mov r8, rax
    r8 = v6808;

    // 0x14189742c: sub rax, rcx
    rax = t191;

    // 0x141897439: mov rcx, r9
    rcx = v6675;

    // 0x14189743c: and rcx, rdi
    rcx = t192;

    // 0x14189743f: and r8, rdi
    r8 = t193;

    // 0x141897442: mov r14, r9
    r14 = v6675;

    // 0x141897445: shr r14, 0x26
    r14 = t194;

    // 0x141897449: shr r9, 0x25
    r9 = t195;

    // 0x14189744d: and r9d, 0x1fe84c4
    r9 = t196;

    // 0x141897454: and rax, rdi
    rax = t197;

    // 0x14189745c: seta bl
    rbx = t198;

    // 0x14189745f: or ebx, r9d
    rbx = t199;

    // 0x141897465: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x14189746f: adc r14d, 0
    r14 = t200;

    // 0x141897477: sub r14d, ebx
    r14 = t201;

    // 0x14189747a: add r14d, 0xff4262
    r14 = t202;

    // 0x141897481: shl r14, 0x26
    r14 = t203;

    // 0x141897485: or r14, rax
    r14 = t204;

    // 0x14189748c: mov rax, rdx
    rax = v6669;

    // 0x14189748f: mov r15, r13
    r15 = v6628;

    // 0x141897492: or rax, r13
    rax = t205;

    // 0x141897495: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3835;

    // 0x14189749c: sub rsi, r14
    rsi = t206;

    // 0x1418974a6: imul rax, rsi
    rax = t207;

    // 0x1418974aa: add rax, r14
    rax = t208;

    // 0x1418974b7: mov r9, qword ptr [rbp - 0x68]
    r9 = v3744;

    // 0x1418974bb: imul r8, r9
    r8 = t209;

    // 0x1418974bf: sub r9, rax
    r9 = t210;

    // 0x1418974c2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6728;

    // 0x1418974c6: imul r9, rsi
    r9 = v7036;

    // 0x1418974ca: sub r8, rax
    r8 = t211;

    // 0x1418974cd: sub r8, r9
    r8 = t212;

    // 0x1418974d0: add r9, rax
    r9 = t213;

    // 0x1418974de: add r9, r8
    r9 = v7066;

    // 0x1418974e1: mov rax, rcx
    rax = v6908;

    // 0x1418974e8: or rsi, r10
    rsi = v7044;

    // 0x1418974eb: mov r8, rsi
    r8 = v7110;

    // 0x1418974f5: or r8, rdx
    r8 = t214;

    // 0x1418974f8: mov r14, rdx
    r14 = v6669;

    // 0x1418974fb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3249;

    // 0x141897502: imul rcx, r8
    rcx = t215;

    // 0x141897506: add rcx, qword ptr [rbp - 0xb0]
    rcx = t216;

    // 0x14189751b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x141897522: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x141897529: sub rcx, r9
    rcx = t217;

    // 0x141897536: add r10, rcx
    r10 = t218;

    // 0x141897539: imul r10, r8
    r10 = t219;

    // 0x14189754a: add r8, r10
    r8 = t220;

    // 0x141897554: mov r8, r11
    r8 = v6575;

    // 0x141897557: shr r8, 0x26
    r8 = t221;

    // 0x141897561: mov r10d, r8d
    r10 = t222;

    // 0x141897564: or r10d, r9d
    r10 = t223;

    // 0x141897567: lea r12, [r11 - 1]
    r12 = t224;

    // 0x14189756b: and r12, rdi
    r12 = t225;

    // 0x141897573: setne bl
    rbx = t226;

    // 0x141897576: add ebx, r8d
    rbx = t227;

    // 0x141897579: and rdi, r11
    rdi = t228;

    // 0x14189757f: sbb ebx, r10d
    rbx = t229;

    // 0x141897582: add ebx, r9d
    rbx = t230;

    // 0x141897585: shl rbx, 0x26
    rbx = t231;

    // 0x141897589: or rbx, rdi
    rbx = t232;

    // 0x14189758c: mov rdi, r11
    rdi = v6575;

    // 0x14189758f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3822;

    // 0x141897596: or rdi, rcx
    rdi = t233;

    // 0x141897599: lea r8, [r11 + rcx]
    r8 = t234;

    // 0x14189759d: mov r9, r8
    r9 = v7350;

    // 0x1418975a0: sub r8, rdi
    r8 = t235;

    // 0x1418975ad: mov r10, r11
    r10 = v6575;

    // 0x1418975b0: and r10, rdi
    r10 = t236;

    // 0x1418975b3: and r9, rdi
    r9 = t237;

    // 0x1418975b6: mov r12, rcx
    r12 = v7341;

    // 0x1418975b9: shr r12, 0x23
    r12 = t238;

    // 0x1418975bd: shr r11, 0x23
    r11 = t239;

    // 0x1418975c1: mov r13d, r11d
    r13 = t240;

    // 0x1418975c4: or r13d, r12d
    r13 = t241;

    // 0x1418975ca: adc r11d, r12d
    r11 = t242;

    // 0x1418975cd: and r8, rdi
    r8 = t243;

    // 0x1418975d3: sbb r11d, r13d
    r11 = t244;

    // 0x1418975d6: shl r11, 0x23
    r11 = t245;

    // 0x1418975da: or r11, r8
    r11 = t246;

    // 0x1418975e7: imul rdi, r11
    rdi = t247;

    // 0x1418975eb: sub r11, rbx
    r11 = t248;

    // 0x1418975ee: imul r11, r15
    r11 = v7468;

    // 0x1418975f2: add r11, rbx
    r11 = t249;

    // 0x1418975f5: sub rdi, r11
    rdi = t250;

    // 0x1418975f8: imul rdi, r14
    rdi = t251;

    // 0x1418975fc: mov r8, qword ptr [rbp - 0x118]
    r8 = v3757;

    // 0x141897603: sub r8, r11
    r8 = t252;

    // 0x141897606: add r11, rdi
    r11 = t253;

    // 0x141897609: sub r8, rdi
    r8 = t254;

    // 0x14189760c: imul r8, rsi
    r8 = v7518;

    // 0x141897610: add r8, r11
    r8 = t255;

    // 0x141897628: mov r10, qword ptr [rbp - 0x78]
    r10 = v3770;

    // 0x141897630: mov r11, r15
    r11 = v6986;

    // 0x141897641: mov rdi, r11
    rdi = v7561;

    // 0x141897648: add rdi, r9
    rdi = v7555;

    // 0x14189764f: mov r8, qword ptr [rbp - 0x100]
    r8 = v4197;

    // 0x141897676: add r8, r11
    r8 = v7581;

    // 0x14189767d: add rdi, r8
    rdi = v7618;

    // 0x141897680: sub r11, r8
    r11 = v7581;

    // 0x14189768b: add r8, r11
    r8 = v7630;

    // 0x14189768e: add r13, r8
    r13 = v7596;

    // 0x141897691: add r8, qword ptr [rbp - 0x120]
    r8 = v3900;

    // 0x141897698: imul r13, qword ptr [rbp - 0x20]
    r13 = v7652;

    // 0x1418976b2: mov r8, r10
    r8 = v7553;

    // 0x1418976b9: add r8, r11
    r8 = v7630;

    // 0x1418976bc: add rdi, r13
    rdi = v7668;

    // 0x1418976c2: add rdi, r9
    rdi = v7708;

    // 0x1418976c5: sub r8, r9
    r8 = v7716;

    // 0x1418976cd: add r8, rdi
    r8 = v7724;

    // 0x1418976d7: mov r10, qword ptr [rbp - 8]
    r10 = v5460;

    // 0x1418976db: or r10, qword ptr [rbp - 0xe8]
    r10 = t256;

    // 0x1418976fd: imul rbx, rcx
    rbx = t257;

    // 0x141897701: mov r11, rcx
    r11 = v7341;

    // 0x141897704: sub r11, rdi
    r11 = t258;

    // 0x141897711: add r11, r8
    r11 = t259;

    // 0x141897714: mov r12, r11
    r12 = v7810;

    // 0x141897717: imul r12, r15
    r12 = v7818;

    // 0x14189771b: sub rbx, r12
    rbx = t260;

    // 0x14189771e: sub rbx, rdi
    rbx = t261;

    // 0x141897721: add rbx, r8
    rbx = t262;

    // 0x14189772e: imul r13, qword ptr [rbp - 0xb8]
    r13 = t263;

    // 0x141897736: mov rcx, r14
    rcx = v7144;

    // 0x141897739: imul rbx, r14
    rbx = t264;

    // 0x14189773d: sub r11, r12
    r11 = t265;

    // 0x141897740: sub r11, rbx
    r11 = t266;

    // 0x141897743: mov rax, qword ptr [rbp - 0x68]
    rax = v7110;

    // 0x141897747: imul r11, rax
    r11 = v7868;

    // 0x14189774b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6997;

    // 0x141897752: mov r9, rsi
    r9 = v7882;

    // 0x141897755: imul r9, r15
    r9 = v7884;

    // 0x141897759: mov r14, qword ptr [rbp - 0x40]
    r14 = v6966;

    // 0x14189775d: sub r13, r14
    r13 = t267;

    // 0x141897760: sub r13, r9
    r13 = t268;

    // 0x141897763: imul r13, rcx
    r13 = t269;

    // 0x141897767: mov r15, rsi
    r15 = v7882;

    // 0x14189776a: sub r15, r9
    r15 = t270;

    // 0x14189776d: sub r15, r13
    r15 = t271;

    // 0x141897770: imul r15, rax
    r15 = v7922;

    // 0x141897774: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2835;

    // 0x14189777b: or rax, rdx
    rax = v7876;

    // 0x14189777e: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5237;

    // 0x141897785: or rax, rsi
    rax = t272;

    // 0x141897788: or rax, r10
    rax = t273;

    // 0x141897795: imul r8, rax
    r8 = t274;

    // 0x1418977a3: add r10, r8
    r10 = t275;

    // 0x1418977a6: imul r10, qword ptr [rbp - 0x128]
    r10 = t276;

    // 0x1418977ae: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x1418977c6: imul r8, rax
    r8 = t277;

    // 0x1418977d4: add rax, r8
    rax = t278;

    // 0x1418977d7: imul rax, qword ptr [rbp - 0x130]
    rax = t279;

    // 0x1418977e6: add r12, rdi
    r12 = t280;

    // 0x1418977e9: add r12, rbx
    r12 = t281;

    // 0x1418977f6: add rax, r12
    rax = t282;

    // 0x1418977f9: add rax, r11
    rax = t283;

    // 0x141897803: mov r12, rcx
    r12 = v7979;

    // 0x141897806: lea rax, [r9 + r14]
    rax = t284;

    // 0x14189780a: add rax, r13
    rax = t285;

    // 0x14189780d: add r15, rax
    r15 = t286;

    // 0x141897810: mov rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x141897814: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x14189781a: or rax, rdx
    rax = v8092;

    // 0x14189781d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3729;

    // 0x141897826: or rcx, rax
    rcx = v8099;

    // 0x141897829: or rcx, qword ptr [rbp - 0x10]
    rcx = v8115;

    // 0x14189782d: mov r13, qword ptr [rbp - 0x18]
    r13 = v6303;

    // 0x141897831: or rcx, r13
    rcx = v8122;

    // 0x141897834: or rcx, rsi
    rcx = t287;

    // 0x141897837: or rcx, qword ptr [rbp - 8]
    rcx = t288;

    // 0x141897845: imul rdi, rcx
    rdi = t289;

    // 0x141897849: mov rax, rcx
    rax = v8145;

    // 0x141897856: mul rdx
    rax = t290;
    rdx = t291;

    // 0x141897859: add rdx, rdi
    rdx = t292;

    // 0x141897866: add rax, rdi
    rax = t293;

    // 0x141897873: adc rdi, rdx
    rdi = t294;

    // 0x14189787e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3861;

    // 0x141897889: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3848;

    // 0x141897897: add rdx, rcx
    rdx = v8214;

    // 0x14189789a: add rdx, rdi
    rdx = v8208;

    // 0x1418978b7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5082;

    // 0x1418978bb: imul rdx, rbx
    rdx = t295;

    // 0x1418978c9: add rax, rdx
    rax = t296;

    // 0x1418978cc: imul rax, qword ptr [rbp - 0x38]
    rax = v8271;

    // 0x1418978d1: sub rdx, rax
    rdx = t297;

    // 0x1418978de: add rdi, rdx
    rdi = t298;

    // 0x1418978e1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5524;

    // 0x1418978e5: imul rdi, rcx
    rdi = t299;

    // 0x1418978e9: mov r11, qword ptr [rbp - 0x60]
    r11 = v5256;

    // 0x1418978ed: imul rcx, r11
    rcx = t300;

    // 0x1418978fb: imul r8, rcx
    r8 = t301;

    // 0x141897909: imul r9, rcx
    r9 = t302;

    // 0x14189790d: sub r9, r11
    r9 = t303;

    // 0x141897910: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3874;

    // 0x141897917: lea rcx, [r9 + rsi]
    rcx = t304;

    // 0x14189791b: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8335;

    // 0x14189792a: imul r10, rsi
    r10 = t305;

    // 0x14189792e: add r10, r9
    r10 = t306;

    // 0x141897931: add r8, r11
    r8 = t307;

    // 0x141897934: sub r10, rcx
    r10 = t308;

    // 0x141897937: add r8, rcx
    r8 = t309;

    // 0x14189793a: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6779;

    // 0x141897945: add r8, r10
    r8 = v8371;

    // 0x141897950: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5553;

    // 0x141897954: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5996;

    // 0x14189795b: sub r8, rsi
    r8 = t310;

    // 0x141897968: add rcx, r8
    rcx = t311;

    // 0x14189796b: add rsi, qword ptr [rbp - 0xc0]
    rsi = t312;

    // 0x141897972: mov r8, rsi
    r8 = v8426;

    // 0x14189797f: add rsi, r8
    rsi = t313;

    // 0x141897986: add rsi, rcx
    rsi = v8438;

    // 0x14189799b: imul rcx, rbx
    rcx = t314;

    // 0x14189799f: sub rdx, rdi
    rdx = t315;

    // 0x1418979ac: add rsi, rdx
    rsi = t316;

    // 0x1418979af: imul rsi, qword ptr [rbp - 0x48]
    rsi = v8485;

    // 0x1418979b4: sub rdx, rsi
    rdx = t317;

    // 0x1418979c1: add r8, rdx
    r8 = t318;

    // 0x1418979c8: sub rdx, r8
    rdx = v8497;

    // 0x1418979d5: add r9, rdx
    r9 = t319;

    // 0x1418979dc: add rcx, qword ptr [rbp - 0x90]
    rcx = t320;

    // 0x1418979e3: add rcx, rax
    rcx = t321;

    // 0x1418979e6: add rcx, rdi
    rcx = t322;

    // 0x1418979e9: add rcx, rsi
    rcx = t323;

    // 0x1418979ec: add rcx, r8
    rcx = v8565;

    // 0x1418979ef: add rcx, r9
    rcx = v8573;

    // 0x1418979fc: add rax, rcx
    rax = t324;

    // 0x1418979ff: add rax, qword ptr [rbp - 0xe0]
    rax = t325;

    // 0x141897a0d: pop rbp
    rbp = v2057;

    // 0x1403b3022: mov rsp, r12
    rsp = v8068;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6781;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7089;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7152;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7216;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7530;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7744;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7975;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8008;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8049;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8080;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8385;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400cdbe5: mov rsi, rcx
    rsi = v8633;

    // 0x1400cdbf2: mov rdx, rcx
    rdx = v8633;

    // 0x1400cdbf5: imul rdx, rax
    rdx = t326;

    // 0x1400cdbf9: mov r13, rdx
    r13 = v8821;

    // 0x1400cdbfc: shr r13, 0x20
    r13 = t327;

    // 0x1400cdc00: mov rcx, rdx
    rcx = v8821;

    // 0x1400cdc03: shr rcx, 0x3c
    rcx = t328;

    // 0x1400cdc07: shr r13, cl
    r13 = t329;

    // 0x1400cdc0a: xor r13, rdx
    r13 = t330;

    // 0x1400cdc0d: imul r13, rax
    r13 = t331;

    // 0x1400cdc11: xor r13, rsi
    r13 = t332;

    // 0x1400cdc1e: imul rax, r13
    rax = t333;

    // 0x1400cdc2c: xor rcx, rsi
    rcx = t334;

    // 0x1400cdc2f: xor rcx, rax
    rcx = t335;

    // 0x1400cdc3c: imul rax, r13
    rax = t336;

    // 0x1400cdc4a: xor rdx, rax
    rdx = t337;

    // 0x1400cdc57: imul rax, r13
    rax = t338;

    // 0x1400cdc62: sub r8, rax
    r8 = t339;

    // 0x1400cdc65: call r8
    rsp = 0x7fff001fedd8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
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
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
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
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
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
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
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
    *(uint8_t*)0x7fff001fef2f = t375;
    *(uint8_t*)0x7fff001fef2e = t376;
    *(uint8_t*)0x7fff001fef2d = t377;
    *(uint8_t*)0x7fff001fef2c = t378;
    *(uint8_t*)0x7fff001fef2b = t379;
    *(uint8_t*)0x7fff001fef2a = t380;
    *(uint8_t*)0x7fff001fef29 = t381;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t382;
    *(uint8_t*)0x7fff001fef3e = t383;
    *(uint8_t*)0x7fff001fef3d = t384;
    *(uint8_t*)0x7fff001fef3c = t385;
    *(uint8_t*)0x7fff001fef3b = t386;
    *(uint8_t*)0x7fff001fef3a = t387;
    *(uint8_t*)0x7fff001fef39 = t388;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef97 = t403;
    *(uint8_t*)0x7fff001fef96 = t404;
    *(uint8_t*)0x7fff001fef95 = t405;
    *(uint8_t*)0x7fff001fef94 = t406;
    *(uint8_t*)0x7fff001fef93 = t407;
    *(uint8_t*)0x7fff001fef92 = t408;
    *(uint8_t*)0x7fff001fef91 = t409;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t410;
    *(uint8_t*)0x7fff001fef9e = t411;
    *(uint8_t*)0x7fff001fef9d = t412;
    *(uint8_t*)0x7fff001fef9c = t413;
    *(uint8_t*)0x7fff001fef9b = t414;
    *(uint8_t*)0x7fff001fef9a = t415;
    *(uint8_t*)0x7fff001fef99 = t416;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404597e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401f5459: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401f546a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14189670b: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14189671e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t424;
    *(uint8_t*)0x7fff001fed8e = t425;
    *(uint8_t*)0x7fff001fed8d = t426;
    *(uint8_t*)0x7fff001fed8c = t427;
    *(uint8_t*)0x7fff001fed8b = t428;
    *(uint8_t*)0x7fff001fed8a = t429;
    *(uint8_t*)0x7fff001fed89 = t430;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14189674e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5a1a7fea9cf6f4ef;

    // 0x141896754: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2835;

    // 0x141896768: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141896771: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5a1a7fea9cf6f4f0;

    // 0x1418967a3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9d946e387c80003;

    // 0x1418967b6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9d946e387c80004;

    // 0x1418967f7: mov ecx, r8d
    *(bytes<0>*)<sym> = t431;

    // 0x1418967fa: sub ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x1418967fc: add ecx, 0x5bd18c87
    *(bytes<0>*)<sym> = t433;

    // 0x141896805: add eax, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x141896807: add eax, 0xa42e7379
    *(bytes<0>*)<sym> = t435;

    // 0x14189680c: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint32_t*)0x7fff001fee20 = v3057;

    // 0x1418968a2: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t439;
    *(uint8_t*)0x7fff001fee2e = t440;
    *(uint8_t*)0x7fff001fee2d = t441;
    *(uint8_t*)0x7fff001fee2c = t442;
    *(uint8_t*)0x7fff001fee2b = t443;
    *(uint8_t*)0x7fff001fee2a = t444;
    *(uint8_t*)0x7fff001fee29 = t445;
    *(uint64_t*)0x7fff001fee28 = v3226;

    // 0x1418968b9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t446;
    *(uint8_t*)0x7fff001fed2e = t447;
    *(uint8_t*)0x7fff001fed2d = t448;
    *(uint8_t*)0x7fff001fed2c = t449;
    *(uint8_t*)0x7fff001fed2b = t450;
    *(uint8_t*)0x7fff001fed2a = t451;
    *(uint8_t*)0x7fff001fed29 = t452;
    *(uint64_t*)0x7fff001fed28 = v3249;

    // 0x1418968cd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x9a;
    *(uint8_t*)0x7fff001fed86 = 0xe7;
    *(uint8_t*)0x7fff001fed85 = 0x55;
    *(uint8_t*)0x7fff001fed84 = 0x6f;
    *(uint8_t*)0x7fff001fed83 = 0xa3;
    *(uint8_t*)0x7fff001fed82 = 0xc7;
    *(uint8_t*)0x7fff001fed81 = 0xb3;
    *(uint64_t*)0x7fff001fed80 = v3272;

    // 0x14189691b: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14189692f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3392;

    // 0x141896980: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2988;

    // 0x1418969e5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t453;
    *(uint8_t*)0x7fff001fee16 = t454;
    *(uint8_t*)0x7fff001fee15 = t455;
    *(uint8_t*)0x7fff001fee14 = t456;
    *(uint8_t*)0x7fff001fee13 = t457;
    *(uint8_t*)0x7fff001fee12 = t458;
    *(uint8_t*)0x7fff001fee11 = t459;
    *(uint64_t*)0x7fff001fee10 = v3592;

    // 0x1418969f3: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3609;

    // 0x1418969fa: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2878;

    // 0x141896a13: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3655;

    // 0x141896a1b: sub ecx, r9d
    *(bytes<0>*)<sym> = t460;

    // 0x141896a1e: add ecx, 0xa23ac3a
    *(bytes<0>*)<sym> = t461;

    // 0x141896a27: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t462;
    *(uint8_t*)0x7fff001fee2e = t463;
    *(uint8_t*)0x7fff001fee2d = t464;
    *(uint8_t*)0x7fff001fee2c = t465;
    *(uint8_t*)0x7fff001fee2b = t466;
    *(uint8_t*)0x7fff001fee2a = t467;
    *(uint8_t*)0x7fff001fee29 = t468;
    *(uint64_t*)0x7fff001fee28 = v3693;

    // 0x141896a3c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x911f7dee52cb0a26;

    // 0x141896a46: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x38;
    *(uint8_t*)0x7fff001fed76 = 0x7a;
    *(uint8_t*)0x7fff001fed75 = 0xe8;
    *(uint8_t*)0x7fff001fed74 = 0xd2;
    *(uint8_t*)0x7fff001fed73 = 0x88;
    *(uint8_t*)0x7fff001fed72 = 0xdc;
    *(uint8_t*)0x7fff001fed71 = 0xa0;
    *(uint64_t*)0x7fff001fed70 = v3731;

    // 0x141896a51: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t469;
    *(uint8_t*)0x7fff001fedce = t470;
    *(uint8_t*)0x7fff001fedcd = t471;
    *(uint8_t*)0x7fff001fedcc = t472;
    *(uint8_t*)0x7fff001fedcb = t473;
    *(uint8_t*)0x7fff001fedca = t474;
    *(uint8_t*)0x7fff001fedc9 = t475;
    *(uint64_t*)0x7fff001fedc8 = v3744;

    // 0x141896a5c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t476;
    *(uint8_t*)0x7fff001fed1e = t477;
    *(uint8_t*)0x7fff001fed1d = t478;
    *(uint8_t*)0x7fff001fed1c = t479;
    *(uint8_t*)0x7fff001fed1b = t480;
    *(uint8_t*)0x7fff001fed1a = t481;
    *(uint8_t*)0x7fff001fed19 = t482;
    *(uint64_t*)0x7fff001fed18 = v3757;

    // 0x141896a6a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3770;

    // 0x141896a75: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v3783;

    // 0x141896a80: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t490;
    *(uint8_t*)0x7fff001fed0e = t491;
    *(uint8_t*)0x7fff001fed0d = t492;
    *(uint8_t*)0x7fff001fed0c = t493;
    *(uint8_t*)0x7fff001fed0b = t494;
    *(uint8_t*)0x7fff001fed0a = t495;
    *(uint8_t*)0x7fff001fed09 = t496;
    *(uint64_t*)0x7fff001fed08 = v3796;

    // 0x141896a8e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t497;
    *(uint8_t*)0x7fff001fed06 = t498;
    *(uint8_t*)0x7fff001fed05 = t499;
    *(uint8_t*)0x7fff001fed04 = t500;
    *(uint8_t*)0x7fff001fed03 = t501;
    *(uint8_t*)0x7fff001fed02 = t502;
    *(uint8_t*)0x7fff001fed01 = t503;
    *(uint64_t*)0x7fff001fed00 = v3809;

    // 0x141896a9c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t504;
    *(uint8_t*)0x7fff001fed26 = t505;
    *(uint8_t*)0x7fff001fed25 = t506;
    *(uint8_t*)0x7fff001fed24 = t507;
    *(uint8_t*)0x7fff001fed23 = t508;
    *(uint8_t*)0x7fff001fed22 = t509;
    *(uint8_t*)0x7fff001fed21 = t510;
    *(uint64_t*)0x7fff001fed20 = v3822;

    // 0x141896aaa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t511;
    *(uint8_t*)0x7fff001fed7e = t512;
    *(uint8_t*)0x7fff001fed7d = t513;
    *(uint8_t*)0x7fff001fed7c = t514;
    *(uint8_t*)0x7fff001fed7b = t515;
    *(uint8_t*)0x7fff001fed7a = t516;
    *(uint8_t*)0x7fff001fed79 = t517;
    *(uint64_t*)0x7fff001fed78 = v3835;

    // 0x141896ab8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3848;

    // 0x141896ac6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3861;

    // 0x141896ad4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t518;
    *(uint8_t*)0x7fff001fecee = t519;
    *(uint8_t*)0x7fff001feced = t520;
    *(uint8_t*)0x7fff001fecec = t521;
    *(uint8_t*)0x7fff001feceb = t522;
    *(uint8_t*)0x7fff001fecea = t523;
    *(uint8_t*)0x7fff001fece9 = t524;
    *(uint64_t*)0x7fff001fece8 = v3874;

    // 0x141896ae8: mov dword ptr [rcx + r10], eax
    *(uint8_t*)0x7fff001fecdb = t436;
    *(uint8_t*)0x7fff001fecda = t437;
    *(uint8_t*)0x7fff001fecd9 = t438;
    *(uint32_t*)0x7fff001fecd8 = v3057;

    // 0x141896af9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc7;
    *(uint8_t*)0x7fff001fed16 = 0xfe;
    *(uint8_t*)0x7fff001fed15 = 0xfa;
    *(uint8_t*)0x7fff001fed14 = 0x6;
    *(uint8_t*)0x7fff001fed13 = 0xca;
    *(uint8_t*)0x7fff001fed12 = 0x43;
    *(uint8_t*)0x7fff001fed11 = 0x3b;
    *(uint64_t*)0x7fff001fed10 = v3900;

    // 0x141896b5f: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4034;

    // 0x141896b87: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xffffff1a;

    // 0x141896b8e: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141896b9f: mov qword ptr [rax + rsi], rbx
    *(uint8_t*)0x7fff001fecdf = t525;
    *(uint8_t*)0x7fff001fecde = t526;
    *(uint8_t*)0x7fff001fecdd = t527;
    *(uint8_t*)0x7fff001fecdc = t528;
    *(uint8_t*)0x7fff001fecdb = t529;
    *(uint8_t*)0x7fff001fecda = t530;
    *(uint8_t*)0x7fff001fecd9 = t531;
    *(uint64_t*)0x7fff001fecd8 = v3645;

    // 0x141896bd0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xc2;
    *(uint64_t*)0x7fff001fed30 = v4197;

    // 0x141896bdb: cmp sil, 6
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141896bfc: test al, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141896c06: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x141896c59: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3729;

    // 0x141896c67: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4411;

    // 0x141896c85: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x70;
    *(uint8_t*)0x7fff001fede6 = 0x63;
    *(uint8_t*)0x7fff001fede5 = 0xc6;
    *(uint8_t*)0x7fff001fede4 = 0xd7;
    *(uint8_t*)0x7fff001fede3 = 0x6e;
    *(uint8_t*)0x7fff001fede2 = 0xb0;
    *(uint8_t*)0x7fff001fede1 = 0xa7;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x141896cf6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4578;

    // 0x141896df8: mov dword ptr [rbp - 0x94], r10d
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xf8;
    *(uint8_t*)0x7fff001fed9c = 0x60;
    *(uint32_t*)0x7fff001fed9c = 0x1ffff860;

    // 0x141896e0c: lea edx, [rcx + rdx - 0xa23ac3a]
    *(bytes<0>*)<sym> = t532;

    // 0x141896e49: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001fecdb = t533;
    *(uint8_t*)0x7fff001fecda = t534;
    *(uint8_t*)0x7fff001fecd9 = t535;
    *(uint32_t*)0x7fff001fecd8 = v4925;

    // 0x141896e63: cmp r13, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x141896e74: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = v4144;
    *(uint8_t*)0x7fff001fed6e = v4145;
    *(uint8_t*)0x7fff001fed6d = v4146;
    *(uint8_t*)0x7fff001fed6c = v4147;
    *(uint8_t*)0x7fff001fed6b = v4975;
    *(uint8_t*)0x7fff001fed6a = v4976;
    *(uint8_t*)0x7fff001fed69 = v4977;
    *(uint64_t*)0x7fff001fed68 = v5018;

    // 0x141896eb7: and r9d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141896eba: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t538;
    *(uint8_t*)0x7fff001fedc6 = t539;
    *(uint8_t*)0x7fff001fedc5 = t540;
    *(uint8_t*)0x7fff001fedc4 = t541;
    *(uint8_t*)0x7fff001fedc3 = t542;
    *(uint8_t*)0x7fff001fedc2 = t543;
    *(uint8_t*)0x7fff001fedc1 = t544;
    *(uint64_t*)0x7fff001fedc0 = v5082;

    // 0x141896f12: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5189;

    // 0x141896f2c: cmp r8, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x141896f33: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5237;

    // 0x141896f74: mov byte ptr [rcx + rbx], r15b
    *(uint8_t*)0x140329038 = 0x60;

    // 0x141896f78: and esi, r13d
    *(bytes<0>*)<sym> = t546;

    // 0x141896f94: cmp r14, rcx
    *(bytes<0>*)<sym> = t547;

    // 0x141896f9b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5352;

    // 0x141896fb2: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = v4144;
    *(uint8_t*)0x7fff001fedd6 = v4145;
    *(uint8_t*)0x7fff001fedd5 = v4146;
    *(uint8_t*)0x7fff001fedd4 = v4147;
    *(uint8_t*)0x7fff001fedd3 = v4975;
    *(uint8_t*)0x7fff001fedd2 = v4976;
    *(uint8_t*)0x7fff001fedd1 = v4977;
    *(uint64_t*)0x7fff001fedd0 = v5256;

    // 0x141896fe8: cmp r14, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x141896fef: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5460;

    // 0x14189701c: and r15d, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x14189701f: and r15d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x141897022: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t551;
    *(uint8_t*)0x7fff001fee0e = t552;
    *(uint8_t*)0x7fff001fee0d = t553;
    *(uint8_t*)0x7fff001fee0c = t554;
    *(uint8_t*)0x7fff001fee0b = t555;
    *(uint8_t*)0x7fff001fee0a = t556;
    *(uint8_t*)0x7fff001fee09 = t557;
    *(uint64_t*)0x7fff001fee08 = v5524;

    // 0x141897030: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t558;
    *(uint8_t*)0x7fff001fedde = t559;
    *(uint8_t*)0x7fff001feddd = t560;
    *(uint8_t*)0x7fff001feddc = t561;
    *(uint8_t*)0x7fff001feddb = t562;
    *(uint8_t*)0x7fff001fedda = t563;
    *(uint8_t*)0x7fff001fedd9 = t564;
    *(uint64_t*)0x7fff001fedd8 = v5553;

    // 0x141897156: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5895;

    // 0x14189719e: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xdb;
    *(uint64_t*)0x7fff001ff008 = v5972;

    // 0x1418971ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x39;
    *(uint8_t*)0x7fff001fed46 = 0xa3;
    *(uint8_t*)0x7fff001fed45 = 0x2;
    *(uint8_t*)0x7fff001fed44 = 0x84;
    *(uint8_t*)0x7fff001fed43 = 0x8f;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0x9f;
    *(uint64_t*)0x7fff001fed40 = v5996;

    // 0x1418972b6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6303;

    // 0x1418972e6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6358;

    // 0x14189735b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6515;

    // 0x141897362: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t565;
    *(uint8_t*)0x7fff001fed56 = t566;
    *(uint8_t*)0x7fff001fed55 = t567;
    *(uint8_t*)0x7fff001fed54 = t568;
    *(uint8_t*)0x7fff001fed53 = t569;
    *(uint8_t*)0x7fff001fed52 = t570;
    *(uint8_t*)0x7fff001fed51 = t571;
    *(uint64_t*)0x7fff001fed50 = v6539;

    // 0x1418973f4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6728;

    // 0x14189744d: and r9d, 0x1fe84c4
    *(bytes<0>*)<sym> = t572;

    // 0x141897459: cmp rax, r8
    *(bytes<0>*)<sym> = t573;

    // 0x14189745f: or ebx, r9d
    *(bytes<0>*)<sym> = t574;

    // 0x141897462: cmp r8, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x14189746c: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t565;
    *(uint8_t*)0x7fff001fee46 = t566;
    *(uint8_t*)0x7fff001fee45 = t567;
    *(uint8_t*)0x7fff001fee44 = t568;
    *(uint8_t*)0x7fff001fee43 = t569;
    *(uint8_t*)0x7fff001fee42 = t570;
    *(uint8_t*)0x7fff001fee41 = t571;
    *(uint64_t*)0x7fff001fee40 = v6539;

    // 0x14189746f: adc r14d, 0
    *(bytes<0>*)<sym> = t576;

    // 0x141897473: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t577;
    *(uint8_t*)0x7fff001fee4e = t578;
    *(uint8_t*)0x7fff001fee4d = t579;
    *(uint8_t*)0x7fff001fee4c = t580;
    *(uint8_t*)0x7fff001fee4b = t581;
    *(uint8_t*)0x7fff001fee4a = t582;
    *(uint8_t*)0x7fff001fee49 = t583;
    *(uint64_t*)0x7fff001fee48 = v6781;

    // 0x141897477: sub r14d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x14189747a: add r14d, 0xff4262
    *(bytes<0>*)<sym> = t585;

    // 0x141897488: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t586;
    *(uint8_t*)0x7fff001fedf6 = t587;
    *(uint8_t*)0x7fff001fedf5 = t588;
    *(uint8_t*)0x7fff001fedf4 = t589;
    *(uint8_t*)0x7fff001fedf3 = t590;
    *(uint8_t*)0x7fff001fedf2 = t591;
    *(uint8_t*)0x7fff001fedf1 = t592;
    *(uint64_t*)0x7fff001fedf0 = v6966;

    // 0x14189749f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t593;
    *(uint8_t*)0x7fff001fed66 = t594;
    *(uint8_t*)0x7fff001fed65 = t595;
    *(uint8_t*)0x7fff001fed64 = t596;
    *(uint8_t*)0x7fff001fed63 = t597;
    *(uint8_t*)0x7fff001fed62 = t598;
    *(uint8_t*)0x7fff001fed61 = t599;
    *(uint64_t*)0x7fff001fed60 = v6997;

    // 0x1418974d3: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6779;

    // 0x1418974e4: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
    *(uint64_t*)0x7fff001fee70 = v7089;

    // 0x1418974ee: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7110;

    // 0x14189750d: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t607;
    *(uint8_t*)0x7fff001fee96 = t608;
    *(uint8_t*)0x7fff001fee95 = t609;
    *(uint8_t*)0x7fff001fee94 = t610;
    *(uint8_t*)0x7fff001fee93 = t611;
    *(uint8_t*)0x7fff001fee92 = t612;
    *(uint8_t*)0x7fff001fee91 = t613;
    *(uint64_t*)0x7fff001fee90 = v7152;

    // 0x14189754d: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t614;
    *(uint8_t*)0x7fff001feece = t615;
    *(uint8_t*)0x7fff001feecd = t616;
    *(uint8_t*)0x7fff001feecc = t617;
    *(uint8_t*)0x7fff001feecb = t618;
    *(uint8_t*)0x7fff001feeca = t619;
    *(uint8_t*)0x7fff001feec9 = t620;
    *(uint64_t*)0x7fff001feec8 = v7216;

    // 0x141897561: mov r10d, r8d
    *(bytes<0>*)<sym> = t621;

    // 0x141897564: or r10d, r9d
    *(bytes<0>*)<sym> = t622;

    // 0x141897570: cmp r12, rdi
    *(bytes<0>*)<sym> = t623;

    // 0x141897576: add ebx, r8d
    *(bytes<0>*)<sym> = t624;

    // 0x14189757c: cmp r12, rdi
    *(bytes<0>*)<sym> = t625;

    // 0x14189757f: sbb ebx, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x141897582: add ebx, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x1418975c1: mov r13d, r11d
    *(bytes<0>*)<sym> = t628;

    // 0x1418975c4: or r13d, r12d
    *(bytes<0>*)<sym> = t629;

    // 0x1418975c7: cmp r9, r10
    *(bytes<0>*)<sym> = t630;

    // 0x1418975ca: adc r11d, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x1418975d0: cmp r9, r8
    *(bytes<0>*)<sym> = t632;

    // 0x1418975d3: sbb r11d, r13d
    *(bytes<0>*)<sym> = t633;

    // 0x141897613: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v7530;

    // 0x1418976d0: mov qword ptr [rax + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xc2;
    *(uint64_t*)0x7fff001fef30 = v7744;

    // 0x1418976e2: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t641;
    *(uint8_t*)0x7fff001fee2e = t642;
    *(uint8_t*)0x7fff001fee2d = t643;
    *(uint8_t*)0x7fff001fee2c = t644;
    *(uint8_t*)0x7fff001fee2b = t645;
    *(uint8_t*)0x7fff001fee2a = t646;
    *(uint8_t*)0x7fff001fee29 = t647;
    *(uint64_t*)0x7fff001fee28 = v7765;

    // 0x1418977b5: mov qword ptr [rcx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t648;
    *(uint8_t*)0x7fff001fef46 = t649;
    *(uint8_t*)0x7fff001fef45 = t650;
    *(uint8_t*)0x7fff001fef44 = t651;
    *(uint8_t*)0x7fff001fef43 = t652;
    *(uint8_t*)0x7fff001fef42 = t653;
    *(uint8_t*)0x7fff001fef41 = t654;
    *(uint64_t*)0x7fff001fef40 = v7975;

    // 0x1418977df: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t655;
    *(uint8_t*)0x7fff001fef66 = t656;
    *(uint8_t*)0x7fff001fef65 = t657;
    *(uint8_t*)0x7fff001fef64 = t658;
    *(uint8_t*)0x7fff001fef63 = t659;
    *(uint8_t*)0x7fff001fef62 = t660;
    *(uint8_t*)0x7fff001fef61 = t661;
    *(uint64_t*)0x7fff001fef60 = v8008;

    // 0x1418977fc: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t662;
    *(uint8_t*)0x7fff001fef96 = t663;
    *(uint8_t*)0x7fff001fef95 = t664;
    *(uint8_t*)0x7fff001fef94 = t665;
    *(uint8_t*)0x7fff001fef93 = t666;
    *(uint8_t*)0x7fff001fef92 = t667;
    *(uint8_t*)0x7fff001fef91 = t668;
    *(uint64_t*)0x7fff001fef90 = v8049;

    // 0x141897876: mov qword ptr [r12 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t669;
    *(uint8_t*)0x7fff001fef9e = t670;
    *(uint8_t*)0x7fff001fef9d = t671;
    *(uint8_t*)0x7fff001fef9c = t672;
    *(uint8_t*)0x7fff001fef9b = t673;
    *(uint8_t*)0x7fff001fef9a = t674;
    *(uint8_t*)0x7fff001fef99 = t675;
    *(uint64_t*)0x7fff001fef98 = v8080;

    // 0x14189789d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8218;

    // 0x1418978a5: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8231;

    // 0x141897948: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t676;
    *(uint8_t*)0x7fff001fefb6 = t677;
    *(uint8_t*)0x7fff001fefb5 = t678;
    *(uint8_t*)0x7fff001fefb4 = t679;
    *(uint8_t*)0x7fff001fefb3 = t680;
    *(uint8_t*)0x7fff001fefb2 = t681;
    *(uint8_t*)0x7fff001fefb1 = t682;
    *(uint64_t*)0x7fff001fefb0 = v8385;

    // 0x141897989: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t683;
    *(uint8_t*)0x7fff001fefde = t684;
    *(uint8_t*)0x7fff001fefdd = t685;
    *(uint8_t*)0x7fff001fefdc = t686;
    *(uint8_t*)0x7fff001fefdb = t687;
    *(uint8_t*)0x7fff001fefda = t688;
    *(uint8_t*)0x7fff001fefd9 = t689;
    *(uint64_t*)0x7fff001fefd8 = v8450;

    // 0x1403b3025: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x1403b302a;

    // 0x1403b3032: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3036;

    // 0x1400cdbd2: push r15
    *(uint8_t*)0x7fff001feff7 = t690;
    *(uint8_t*)0x7fff001feff6 = t691;
    *(uint8_t*)0x7fff001feff5 = t692;
    *(uint8_t*)0x7fff001feff4 = t693;
    *(uint8_t*)0x7fff001feff3 = t694;
    *(uint8_t*)0x7fff001feff2 = t695;
    *(uint8_t*)0x7fff001feff1 = t696;
    *(uint64_t*)0x7fff001feff0 = v8669;

    // 0x1400cdbd4: push r14
    *(uint8_t*)0x7fff001fefef = t697;
    *(uint8_t*)0x7fff001fefee = t698;
    *(uint8_t*)0x7fff001fefed = t699;
    *(uint8_t*)0x7fff001fefec = t700;
    *(uint8_t*)0x7fff001fefeb = t701;
    *(uint8_t*)0x7fff001fefea = t702;
    *(uint8_t*)0x7fff001fefe9 = t703;
    *(uint64_t*)0x7fff001fefe8 = v8645;

    // 0x1400cdbd6: push r13
    *(uint8_t*)0x7fff001fefe7 = t704;
    *(uint8_t*)0x7fff001fefe6 = t705;
    *(uint8_t*)0x7fff001fefe5 = t706;
    *(uint8_t*)0x7fff001fefe4 = t707;
    *(uint8_t*)0x7fff001fefe3 = t708;
    *(uint8_t*)0x7fff001fefe2 = t709;
    *(uint8_t*)0x7fff001fefe1 = t710;
    *(uint64_t*)0x7fff001fefe0 = v8667;

    // 0x1400cdbd8: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8643;

    // 0x1400cdbda: push rsi
    *(uint8_t*)0x7fff001fefd7 = t711;
    *(uint8_t*)0x7fff001fefd6 = t712;
    *(uint8_t*)0x7fff001fefd5 = t713;
    *(uint8_t*)0x7fff001fefd4 = t714;
    *(uint8_t*)0x7fff001fefd3 = t715;
    *(uint8_t*)0x7fff001fefd2 = t716;
    *(uint8_t*)0x7fff001fefd1 = t717;
    *(uint64_t*)0x7fff001fefd0 = v8653;

    // 0x1400cdbdb: push rdi
    *(uint8_t*)0x7fff001fefcf = t718;
    *(uint8_t*)0x7fff001fefce = t719;
    *(uint8_t*)0x7fff001fefcd = t720;
    *(uint8_t*)0x7fff001fefcc = t721;
    *(uint8_t*)0x7fff001fefcb = t722;
    *(uint8_t*)0x7fff001fefca = t723;
    *(uint8_t*)0x7fff001fefc9 = t724;
    *(uint64_t*)0x7fff001fefc8 = v8685;

    // 0x1400cdbdc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t725;
    *(uint8_t*)0x7fff001fefc6 = t726;
    *(uint8_t*)0x7fff001fefc5 = t727;
    *(uint8_t*)0x7fff001fefc4 = t728;
    *(uint8_t*)0x7fff001fefc3 = t729;
    *(uint8_t*)0x7fff001fefc2 = t730;
    *(uint8_t*)0x7fff001fefc1 = t731;
    *(uint64_t*)0x7fff001fefc0 = v8675;

    // 0x1400cdbdd: push rbx
    *(uint8_t*)0x7fff001fefbf = t732;
    *(uint8_t*)0x7fff001fefbe = t733;
    *(uint8_t*)0x7fff001fefbd = t734;
    *(uint8_t*)0x7fff001fefbc = t735;
    *(uint8_t*)0x7fff001fefbb = t736;
    *(uint8_t*)0x7fff001fefba = t737;
    *(uint8_t*)0x7fff001fefb9 = t738;
    *(uint64_t*)0x7fff001fefb8 = v8683;

    // 0x1400cdc65: call r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0xc;
    *(uint8_t*)0x7fff001fedd9 = 0xdc;
    *(uint64_t*)0x7fff001fedd8 = 0x1400cdc68;

    // 0x900868e59c243b65: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t739;
    *(uint8_t*)0x52e41a61a475014e = t739;

    // 0x900868e59c243b67: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t740;
    *(uint8_t*)0x52e41a61a475014e = t740;

    // 0x900868e59c243b69: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t741;
    *(uint8_t*)0x52e41a61a475014e = t741;

    // 0x900868e59c243b6b: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t742;
    *(uint8_t*)0x52e41a61a475014e = t742;

    // 0x900868e59c243b6d: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t743;
    *(uint8_t*)0x52e41a61a475014e = t743;

    // 0x900868e59c243b6f: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t744;
    *(uint8_t*)0x52e41a61a475014e = t744;

    // 0x900868e59c243b71: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t745;
    *(uint8_t*)0x52e41a61a475014e = t745;

    // 0x900868e59c243b73: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t746;
    *(uint8_t*)0x52e41a61a475014e = t746;

    // 0x900868e59c243b75: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t747;
    *(uint8_t*)0x52e41a61a475014e = t747;

    // 0x900868e59c243b77: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t748;
    *(uint8_t*)0x52e41a61a475014e = t748;

    // 0x900868e59c243b79: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t749;
    *(uint8_t*)0x52e41a61a475014e = t749;

    // 0x900868e59c243b7b: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t750;
    *(uint8_t*)0x52e41a61a475014e = t750;

    // 0x900868e59c243b7d: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t751;
    *(uint8_t*)0x52e41a61a475014e = t751;

    // 0x900868e59c243b7f: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t752;
    *(uint8_t*)0x52e41a61a475014e = t752;

    // 0x900868e59c243b81: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t753;
    *(uint8_t*)0x52e41a61a475014e = t753;

    // 0x900868e59c243b83: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t754;
    *(uint8_t*)0x52e41a61a475014e = t754;

    // 0x900868e59c243b85: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t755;
    *(uint8_t*)0x52e41a61a475014e = t755;

    // 0x900868e59c243b87: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t756;
    *(uint8_t*)0x52e41a61a475014e = t756;

    // 0x900868e59c243b89: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t757;
    *(uint8_t*)0x52e41a61a475014e = t757;

    // 0x900868e59c243b8b: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t758;
    *(uint8_t*)0x52e41a61a475014e = t758;

    // 0x900868e59c243b8d: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t759;
    *(uint8_t*)0x52e41a61a475014e = t759;

    // 0x900868e59c243b8f: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t760;
    *(uint8_t*)0x52e41a61a475014e = t760;

    // 0x900868e59c243b91: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t761;
    *(uint8_t*)0x52e41a61a475014e = t761;

    // 0x900868e59c243b93: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t762;
    *(uint8_t*)0x52e41a61a475014e = t762;

    // 0x900868e59c243b95: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t763;
    *(uint8_t*)0x52e41a61a475014e = t763;

    // 0x900868e59c243b97: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t764;
    *(uint8_t*)0x52e41a61a475014e = t764;

    // 0x900868e59c243b99: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t765;
    *(uint8_t*)0x52e41a61a475014e = t765;

    // 0x900868e59c243b9b: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t766;
    *(uint8_t*)0x52e41a61a475014e = t766;

    // 0x900868e59c243b9d: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t767;
    *(uint8_t*)0x52e41a61a475014e = t767;

    // 0x900868e59c243b9f: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t768;
    *(uint8_t*)0x52e41a61a475014e = t768;

    // 0x900868e59c243ba1: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t769;
    *(uint8_t*)0x52e41a61a475014e = t769;

    // 0x900868e59c243ba3: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t770;
    *(uint8_t*)0x52e41a61a475014e = t770;

    // 0x900868e59c243ba5: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t771;
    *(uint8_t*)0x52e41a61a475014e = t771;

    // 0x900868e59c243ba7: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t772;
    *(uint8_t*)0x52e41a61a475014e = t772;

    // 0x900868e59c243ba9: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t773;
    *(uint8_t*)0x52e41a61a475014e = t773;

    // 0x900868e59c243bab: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t774;
    *(uint8_t*)0x52e41a61a475014e = t774;

    // 0x900868e59c243bad: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t775;
    *(uint8_t*)0x52e41a61a475014e = t775;

    // 0x900868e59c243baf: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t776;
    *(uint8_t*)0x52e41a61a475014e = t776;

    // 0x900868e59c243bb1: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t777;
    *(uint8_t*)0x52e41a61a475014e = t777;

    // 0x900868e59c243bb3: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t778;
    *(uint8_t*)0x52e41a61a475014e = t778;

    // 0x900868e59c243bb5: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t779;
    *(uint8_t*)0x52e41a61a475014e = t779;

    // 0x900868e59c243bb7: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t780;
    *(uint8_t*)0x52e41a61a475014e = t780;

    // 0x900868e59c243bb9: add byte ptr [rax], al
    *(uint8_t*)0x52e41a61a475014e = t781;
    *(uint8_t*)0x52e41a61a475014e = t781;
```
