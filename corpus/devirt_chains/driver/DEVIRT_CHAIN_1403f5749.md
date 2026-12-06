# Devirtualized pseudocode — chain driver_1403f5749

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f5749` |
| seed | `0x2a2955bb069ebdce` |
| insns_emulated | `3754` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a250b10d72eb520` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1088 |
| raw mem_writes | 6268 |
| stmts after lifting | 2368 |
| constant-only writes before fold | 1261 |
| constant-only writes after fold  | 1261 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 697 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x9910d0a4264aca68
   rcx = 0xed13076c074f7b04
   rdx = 0x1a250b10d72ea150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x1a250b10d72eb522
```

## CSE common sub-expressions

```
    t1 = (v5024 ^ v5022)
    t2 = (v5026 * v5022)
    t3 = (v5037 >> 0x3c)
    t4 = (v5046 >> 0x20)
    t5 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
    t6 = (v5055 ^ v5033)
    t7 = (v5082 * v5022)
    t8 = (v5095 ^ v5093)
    t9 = (v5097 * v5093)
   t10 = (v5108 >> 0x3c)
   t11 = (v5117 >> 0x20)
   t12 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t13 = (v5126 ^ v5104)
   t14 = (v5133 * v5093)
   t15 = (v5140 ^ v5089)
   t16 = (v5153 ^ v5151)
   t17 = (v5157 * v5151)
   t18 = (v5168 >> 0x3c)
   t19 = (v5177 >> 0x20)
   t20 = (v5179 >> (zext<64>(extract<7:0>(v5170)) & 0x3f))
   t21 = (v5193 ^ v5144)
   t22 = (v5186 ^ v5164)
   t23 = (v5202 * v5151)
   t24 = (v5209 ^ v5089)
   t25 = (v5220 ^ v5213)
   t26 = (v5222 | v5195)
   t27 = concat(0x8fd728, ((v5291 == 1) ? 0x1 : 0x0))
   t28 = (v5297 ^ v5295)
   t29 = (v5310 * v5295)
   t30 = (v5321 >> 0x3c)
   t31 = (v5330 >> 0x20)
   t32 = (v5332 >> (zext<64>(extract<7:0>(v5323)) & 0x3f))
   t33 = (v5339 ^ v5317)
   t34 = (v5346 * v5295)
   t35 = concat(0x0, (0x1 & ((v5291 == 1) ? 0x1 : 0x0)))
   t36 = (v5353 ^ v5089)
   t37 = concat(0x0, ((v5381 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5388)
   t39 = zext<?>(v5391)
   t40 = (v5414 ^ v5412)
   t41 = (v5416 * v5412)
   t42 = (v5427 >> 0x3c)
   t43 = (v5436 >> 0x20)
   t44 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t45 = (v5445 ^ v5423)
   t46 = (v5452 * v5412)
   t47 = (v5459 ^ v5089)
   t48 = (v5489 - v5481)
   t49 = (v5499 + v5491)
   t50 = (v5501 * v5399)
   t51 = (v5517 ^ v5513)
   t52 = (v5519 * v5513)
   t53 = (v5530 >> 0x3c)
   t54 = (v5539 >> 0x20)
   t55 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
   t56 = (v5509 + v5481)
   t57 = (v5548 ^ v5526)
   t58 = (v5563 * v5513)
   t59 = (v5576 ^ v5574)
   t60 = (v5578 * v5574)
   t61 = (v5589 >> 0x3c)
   t62 = (v5598 >> 0x20)
   t63 = (v5600 >> (zext<64>(extract<7:0>(v5591)) & 0x3f))
   t64 = (v5607 ^ v5585)
   t65 = (v5614 * v5574)
   t66 = (v5621 ^ v5570)
   t67 = (v5632 ^ v5625)
   t68 = (v5643 ^ v5641)
   t69 = (v5645 * v5641)
   t70 = (v5656 >> 0x3c)
   t71 = (v5665 >> 0x20)
   t72 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
   t73 = (v5674 ^ v5652)
   t74 = (v5681 * v5641)
   t75 = (v5688 ^ v5570)
   t76 = (v5701 ^ v5699)
   t77 = (v5714 * v5699)
   t78 = (v5725 >> 0x3c)
   t79 = (v5734 >> 0x20)
   t80 = (v5736 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
   t81 = (v5750 ^ v5692)
   t82 = (v5752 | v5634)
   t83 = (v5743 ^ v5721)
   t84 = (v5766 * v5699)
   t85 = (v5773 ^ v5570)
   t86 = (v5784 ^ v5777)
   t87 = (v5806 - v5555)
   t88 = (v5786 | v5759)
   t89 = concat(0x0, ((v5845 == 1) ? 0x1 : 0x0))
   t90 = (v5853 ^ v5851)
   t91 = (v5855 * v5851)
   t92 = (v5866 >> 0x3c)
   t93 = (v5875 >> 0x20)
   t94 = (v5877 >> (zext<64>(extract<7:0>(v5868)) & 0x3f))
   t95 = zext<?>(v5891)
   t96 = (v5884 ^ v5862)
   t97 = (v5912 * v5851)
   t98 = (v5919 ^ v5570)
   t99 = (v5941 - v5555)
  t100 = (v5943 - v5829)
  t101 = (v6001 + v5951)
  t102 = (v6003 * v5899)
  t103 = (v5829 + v6232)
  t104 = (v6247 + v5555)
  t105 = (v6257 - v6249)
  t106 = (v6405 - v5555)
  t107 = (v6412 - v5829)
  t108 = (v6420 - v6232)
  t109 = (v6444 + v6436)
  t110 = (v6249 + v4369)
  t111 = (v6470 + v6462)
  t112 = (v6716 - v6927)
  t113 = (v6955 - v6923)
  t114 = (v6935 * v6981)
  t115 = (v6963 + v6983)
  t116 = (v6965 - v6983)
  t117 = (v6973 - v6983)
  t118 = (v7013 | v7015)
  t119 = (v6995 * v7017)
  t120 = (v6987 + v7035)
  t121 = (v7003 - v7035)
  t122 = (v7140 - v7142)
  t123 = (v7158 - v7142)
  t124 = (v7168 + v7192)
  t125 = (v7184 - v7192)
  t126 = (v7214 | v6981)
  t127 = (v7230 | v7223)
  t128 = (v7204 * v7237)
  t129 = (v7255 + v7196)
  t130 = (v7303 * v7314)
  t131 = zext<?>(v7351)
  t132 = zext<?>(v7359)
  t133 = zext<?>(v7372)
  t134 = zext<?>(v7377)
  t135 = zext<?>(v7385)
  t136 = (v7411 >> 0x1d)
  t137 = zext<?>(v7420)
  t138 = zext<?>(v7423)
  t139 = zext<?>(v7431)
  t140 = zext<?>(v7434)
  t141 = concat(0x0, (((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7503)
  t143 = zext<?>(v7519)
  t144 = zext<?>(v7528)
  t145 = (v7520 << 0x1d)
  t146 = (v7349 >> 0x3a)
  t147 = concat(0x0, extract<7:0>(v7557))
  t148 = concat(extract<63:8>(v7424), 0x0)
  t149 = concat(extract<63:8>(v7504), (((~(v7616) & ~(v7620)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7676)
  t151 = zext<?>(v7685)
  t152 = concat(extract<63:8>(v7661), ((v7699 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, ((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7699 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7699 == 1) ? 0x1 : 0x0)) | (((~(v7616) & ~(v7620)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7699 == 1) ? 0x1 : 0x0)) | (((~(v7616) & ~(v7620)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7557)))
  t156 = concat(0x0, (extract<7:0>(v7557) - ((((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7699 == 1) ? 0x1 : 0x0)) | (((~(v7616) & ~(v7620)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7557))))
  t157 = (v7543 & v7749)
  t158 = zext<?>(v7759)
  t159 = (v7760 << 0x3a)
  t160 = (v7751 | v7762)
  t161 = (v7820 - v7816)
  t162 = (v7828 * v7836)
  t163 = (v7836 | v7814)
  t164 = (v7856 - v7769)
  t165 = (v7858 * v7849)
  t166 = (v7866 + v7769)
  t167 = (v7970 | v7972)
  t168 = (v7960 * v7974)
  t169 = (v7995 + v7981)
  t170 = (v7997 - v7981)
  t171 = (v7838 + v8046)
  t172 = (v8077 * v7849)
  t173 = (v8097 & v8099)
  t174 = (v8101 + v8101)
  t175 = (v8116 + v8099)
  t176 = (v8118 - v8108)
  t177 = (v8166 * v8149)
  t178 = (v8181 & v8179)
  t179 = (v8126 & v8179)
  t180 = (v8197 >> 0x22)
  t181 = (v8099 >> 0x21)
  t182 = zext<?>(v8213)
  t183 = zext<?>(v8229)
  t184 = (v8128 & v8179)
  t185 = zext<?>(v8253)
  t186 = zext<?>(v8273)
  t187 = (v8274 << 0x22)
  t188 = (v8282 | v8238)
  t189 = (v8296 - v8175)
  t190 = (v8304 * v7972)
  t191 = (v8318 - v8175)
  t192 = (v8316 + v8312)
  t193 = (v8320 - v8312)
  t194 = (v8369 - v8367)
  t195 = (v8379 + v8371)
  t196 = (v8381 * v8389)
  t197 = (v8367 + v4369)
  t198 = (v8405 + v8403)
  t199 = (v8407 + v8391)
  t200 = (v8464 * v8173)
  t201 = (v8454 - v8472)
  t202 = (v8484 + v8476)
  t203 = (v8476 - v8494)
  t204 = (v8506 + v8498)
  t205 = (v8508 * v8389)
  t206 = (v8498 - v8516)
  t207 = (v8528 + v8520)
  t208 = (v8542 + v8446)
  t209 = (v8570 + v8472)
  t210 = (v8578 + v8494)
  t211 = (v8586 + v8516)
  t212 = (v8618 + v8610)
  t213 = (v8620 + v6484)
  t214 = (v8776 * v8774)
  t215 = (v8782 >> 0x20)
  t216 = (v8791 >> 0x3c)
  t217 = (v8784 >> (zext<64>(extract<7:0>(v8793)) & 0x3f))
  t218 = (v8800 ^ v8778)
  t219 = (v8807 * v8774)
  t220 = (v8814 ^ v8718)
  t221 = concat(extract<63:8>(v8712), vip_ctx_208)
  t222 = (v8829 * v8818)
  t223 = (v8835 ^ v8718)
  t224 = (v8837 ^ v8831)
  t225 = (v8851 * v8818)
  t226 = (v8857 - v8853)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v4382)
  t312 = extract<55:48>(v4382)
  t313 = extract<47:40>(v4382)
  t314 = extract<39:32>(v4382)
  t315 = extract<31:24>(v4382)
  t316 = extract<23:16>(v4382)
  t317 = extract<15:8>(v4382)
  t318 = extract<63:56>(v4395)
  t319 = extract<55:48>(v4395)
  t320 = extract<47:40>(v4395)
  t321 = extract<39:32>(v4395)
  t322 = extract<31:24>(v4395)
  t323 = extract<23:16>(v4395)
  t324 = extract<15:8>(v4395)
  t325 = extract<63:56>(v4423)
  t326 = extract<55:48>(v4423)
  t327 = extract<47:40>(v4423)
  t328 = extract<39:32>(v4423)
  t329 = extract<31:24>(v4423)
  t330 = extract<23:16>(v4423)
  t331 = extract<15:8>(v4423)
  t332 = extract<63:56>(v4436)
  t333 = extract<55:48>(v4436)
  t334 = extract<47:40>(v4436)
  t335 = extract<39:32>(v4436)
  t336 = extract<31:24>(v4436)
  t337 = extract<23:16>(v4436)
  t338 = extract<15:8>(v4436)
  t339 = extract<63:56>(v4449)
  t340 = extract<55:48>(v4449)
  t341 = extract<47:40>(v4449)
  t342 = extract<39:32>(v4449)
  t343 = extract<31:24>(v4449)
  t344 = extract<23:16>(v4449)
  t345 = extract<15:8>(v4449)
  t346 = extract<63:56>(v4462)
  t347 = extract<55:48>(v4462)
  t348 = extract<47:40>(v4462)
  t349 = extract<39:32>(v4462)
  t350 = extract<31:24>(v4462)
  t351 = extract<23:16>(v4462)
  t352 = extract<15:8>(v4462)
  t353 = extract<63:56>(v4475)
  t354 = extract<55:48>(v4475)
  t355 = extract<47:40>(v4475)
  t356 = extract<39:32>(v4475)
  t357 = extract<31:24>(v4475)
  t358 = extract<23:16>(v4475)
  t359 = extract<15:8>(v4475)
  t360 = extract<63:56>(v4488)
  t361 = extract<55:48>(v4488)
  t362 = extract<47:40>(v4488)
  t363 = extract<39:32>(v4488)
  t364 = extract<31:24>(v4488)
  t365 = extract<23:16>(v4488)
  t366 = extract<15:8>(v4488)
  t367 = extract<63:56>(v4503)
  t368 = extract<55:48>(v4503)
  t369 = extract<47:40>(v4503)
  t370 = extract<39:32>(v4503)
  t371 = extract<31:24>(v4503)
  t372 = extract<23:16>(v4503)
  t373 = extract<15:8>(v4503)
  t374 = extract<63:56>(v5155)
  t375 = extract<55:48>(v5155)
  t376 = extract<47:40>(v5155)
  t377 = extract<39:32>(v5155)
  t378 = extract<31:24>(v5155)
  t379 = extract<23:16>(v5155)
  t380 = extract<15:8>(v5155)
  t381 = (v5366 - v5373)
  t382 = (0x1 & ((v5291 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v5387)
  t384 = (extract<31:0>(v5385) & v5388)
  t385 = extract<63:56>(v5392)
  t386 = extract<55:48>(v5392)
  t387 = extract<47:40>(v5392)
  t388 = extract<39:32>(v5392)
  t389 = extract<31:24>(v5391)
  t390 = extract<23:16>(v5391)
  t391 = extract<15:8>(v5391)
  t392 = extract<63:56>(v5463)
  t393 = extract<55:48>(v5463)
  t394 = extract<47:40>(v5463)
  t395 = extract<39:32>(v5463)
  t396 = extract<31:24>(v5463)
  t397 = extract<23:16>(v5463)
  t398 = extract<15:8>(v5463)
  t399 = extract<63:56>(v4421)
  t400 = extract<55:48>(v4421)
  t401 = extract<47:40>(v4421)
  t402 = extract<39:32>(v4421)
  t403 = extract<31:24>(v4421)
  t404 = extract<23:16>(v4421)
  t405 = extract<15:8>(v4421)
  t406 = (extract<31:0>(v5849) & 0x1)
  t407 = extract<63:56>(v5892)
  t408 = extract<55:48>(v5892)
  t409 = extract<47:40>(v5892)
  t410 = extract<39:32>(v5892)
  t411 = extract<31:24>(v5891)
  t412 = extract<23:16>(v5891)
  t413 = extract<15:8>(v5891)
  t414 = extract<63:56>(v5923)
  t415 = extract<55:48>(v5923)
  t416 = extract<47:40>(v5923)
  t417 = extract<39:32>(v5923)
  t418 = extract<31:24>(v5923)
  t419 = extract<23:16>(v5923)
  t420 = extract<15:8>(v5923)
  t421 = extract<63:56>(v6484)
  t422 = extract<55:48>(v6484)
  t423 = extract<47:40>(v6484)
  t424 = extract<39:32>(v6484)
  t425 = extract<31:24>(v6484)
  t426 = extract<23:16>(v6484)
  t427 = extract<15:8>(v6484)
  t428 = extract<63:56>(v7017)
  t429 = extract<55:48>(v7017)
  t430 = extract<47:40>(v7017)
  t431 = extract<39:32>(v7017)
  t432 = extract<31:24>(v7017)
  t433 = extract<23:16>(v7017)
  t434 = extract<15:8>(v7017)
  t435 = extract<63:56>(v7083)
  t436 = extract<55:48>(v7083)
  t437 = extract<47:40>(v7083)
  t438 = extract<39:32>(v7083)
  t439 = extract<31:24>(v7083)
  t440 = extract<23:16>(v7083)
  t441 = extract<15:8>(v7083)
  t442 = extract<63:56>(v7237)
  t443 = extract<55:48>(v7237)
  t444 = extract<47:40>(v7237)
  t445 = extract<39:32>(v7237)
  t446 = extract<31:24>(v7237)
  t447 = extract<23:16>(v7237)
  t448 = extract<15:8>(v7237)
  t449 = extract<63:56>(v7326)
  t450 = extract<55:48>(v7326)
  t451 = extract<47:40>(v7326)
  t452 = extract<39:32>(v7326)
  t453 = extract<31:24>(v7326)
  t454 = extract<23:16>(v7326)
  t455 = extract<15:8>(v7326)
  t456 = extract<31:0>(v7349)
  t457 = (v7372 & 0x1fffffff)
  t458 = (v7359 & 0x1fffffff)
  t459 = extract<31:0>(v7413)
  t460 = (v7420 & 0x1fffffff)
  t461 = -(v7385)
  t462 = (v7431 & 0x1fffffff)
  t463 = -(extract<31:0>(v7474))
  t464 = (0x1fffffff & v7519)
  t465 = (v7528 - v7503)
  t466 = extract<63:56>(v7624)
  t467 = extract<55:48>(v7624)
  t468 = extract<47:40>(v7624)
  t469 = extract<39:32>(v7624)
  t470 = extract<31:24>(v7624)
  t471 = extract<23:16>(v7624)
  t472 = extract<15:8>(v7624)
  t473 = extract<63:56>(v7637)
  t474 = extract<55:48>(v7637)
  t475 = extract<47:40>(v7637)
  t476 = extract<39:32>(v7637)
  t477 = extract<31:24>(v7637)
  t478 = extract<23:16>(v7637)
  t479 = extract<15:8>(v7637)
  t480 = extract<63:56>(v7259)
  t481 = extract<55:48>(v7259)
  t482 = extract<47:40>(v7259)
  t483 = extract<39:32>(v7259)
  t484 = extract<31:24>(v7259)
  t485 = extract<23:16>(v7259)
  t486 = extract<15:8>(v7259)
  t487 = extract<63:56>(v7661)
  t488 = extract<55:48>(v7661)
  t489 = extract<47:40>(v7661)
  t490 = extract<39:32>(v7661)
  t491 = extract<31:24>(v7661)
  t492 = extract<23:16>(v7661)
  t493 = extract<15:8>(v7661)
  t494 = (v7434 + extract<31:0>(v7474))
  t495 = -(v7676)
  t496 = (v7685 & 0x1fffffff)
  t497 = (extract<7:0>(v7557) - ((((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7699 == 1) ? 0x1 : 0x0)) | (((~(v7616) & ~(v7620)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7557)))
  t498 = zext<?>(v7758)
  t499 = extract<63:56>(v7870)
  t500 = extract<55:48>(v7870)
  t501 = extract<47:40>(v7870)
  t502 = extract<39:32>(v7870)
  t503 = extract<31:24>(v7870)
  t504 = extract<23:16>(v7870)
  t505 = extract<15:8>(v7870)
  t506 = extract<63:56>(v8025)
  t507 = extract<55:48>(v8025)
  t508 = extract<47:40>(v8025)
  t509 = extract<39:32>(v8025)
  t510 = extract<31:24>(v8025)
  t511 = extract<23:16>(v8025)
  t512 = extract<15:8>(v8025)
  t513 = extract<63:56>(v8054)
  t514 = extract<55:48>(v8054)
  t515 = extract<47:40>(v8054)
  t516 = extract<39:32>(v8054)
  t517 = extract<31:24>(v8054)
  t518 = extract<23:16>(v8054)
  t519 = extract<15:8>(v8054)
  t520 = (extract<31:0>(v8206) & 0x327f9e8b)
  t521 = (v8190 - v8183)
  t522 = (extract<31:0>(v8199) + zext<?>(v8223))
  t523 = (v8190 - v8238)
  t524 = (v8229 - (v8213 + zext<?>(v8247)))
  t525 = extract<63:56>(v8089)
  t526 = extract<55:48>(v8089)
  t527 = extract<47:40>(v8089)
  t528 = extract<39:32>(v8089)
  t529 = extract<31:24>(v8089)
  t530 = extract<23:16>(v8089)
  t531 = extract<15:8>(v8089)
  t532 = (v8253 + 0x193fcf45)
  t533 = extract<63:56>(v8348)
  t534 = extract<55:48>(v8348)
  t535 = extract<47:40>(v8348)
  t536 = extract<39:32>(v8348)
  t537 = extract<31:24>(v8348)
  t538 = extract<23:16>(v8348)
  t539 = extract<15:8>(v8348)
  t540 = extract<63:56>(v8415)
  t541 = extract<55:48>(v8415)
  t542 = extract<47:40>(v8415)
  t543 = extract<39:32>(v8415)
  t544 = extract<31:24>(v8415)
  t545 = extract<23:16>(v8415)
  t546 = extract<15:8>(v8415)
  t547 = extract<63:56>(v8682)
  t548 = extract<55:48>(v8682)
  t549 = extract<47:40>(v8682)
  t550 = extract<39:32>(v8682)
  t551 = extract<31:24>(v8682)
  t552 = extract<23:16>(v8682)
  t553 = extract<15:8>(v8682)
  t554 = extract<63:56>(v8712)
  t555 = extract<55:48>(v8712)
  t556 = extract<47:40>(v8712)
  t557 = extract<39:32>(v8712)
  t558 = extract<31:24>(v8712)
  t559 = extract<23:16>(v8712)
  t560 = extract<15:8>(v8712)
  t561 = extract<7:0>(v8853)
  t562 = (0x2 * extract<7:0>(v8853))
  t563 = (0x3 * extract<7:0>(v8853))
  t564 = (0x4 * extract<7:0>(v8853))
  t565 = (0x5 * extract<7:0>(v8853))
  t566 = (0x6 * extract<7:0>(v8853))
  t567 = (0x7 * extract<7:0>(v8853))
  t568 = (0x8 * extract<7:0>(v8853))
  t569 = (0x9 * extract<7:0>(v8853))
  t570 = (0xa * extract<7:0>(v8853))
  t571 = (0xb * extract<7:0>(v8853))
  t572 = (0xc * extract<7:0>(v8853))
  t573 = (0xd * extract<7:0>(v8853))
  t574 = (0xe * extract<7:0>(v8853))
  t575 = (0xf * extract<7:0>(v8853))
  t576 = (0x10 * extract<7:0>(v8853))
  t577 = (0x11 * extract<7:0>(v8853))
  t578 = (0x12 * extract<7:0>(v8853))
  t579 = (0x13 * extract<7:0>(v8853))
  t580 = (0x14 * extract<7:0>(v8853))
  t581 = (0x15 * extract<7:0>(v8853))
  t582 = (0x16 * extract<7:0>(v8853))
  t583 = (0x17 * extract<7:0>(v8853))
  t584 = (0x18 * extract<7:0>(v8853))
  t585 = (0x19 * extract<7:0>(v8853))
  t586 = (0x1a * extract<7:0>(v8853))
  t587 = (0x1b * extract<7:0>(v8853))
  t588 = (0x1c * extract<7:0>(v8853))
  t589 = (0x1d * extract<7:0>(v8853))
  t590 = (0x1e * extract<7:0>(v8853))
  t591 = (0x1f * extract<7:0>(v8853))
  t592 = (0x20 * extract<7:0>(v8853))
  t593 = (0x21 * extract<7:0>(v8853))
  t594 = (0x22 * extract<7:0>(v8853))
  t595 = (0x23 * extract<7:0>(v8853))
  t596 = (0x24 * extract<7:0>(v8853))
  t597 = (0x25 * extract<7:0>(v8853))
  t598 = (0x26 * extract<7:0>(v8853))
  t599 = (0x27 * extract<7:0>(v8853))
  t600 = (0x28 * extract<7:0>(v8853))
  t601 = (0x29 * extract<7:0>(v8853))
  t602 = (0x2a * extract<7:0>(v8853))
  t603 = (0x2b * extract<7:0>(v8853))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142268983: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fb3124: mov rbp, rsp
    rbp = v2770;

    // 0x140fb312e: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140fb313b: mov r10, r13
    r10 = v2792;

    // 0x140fb314f: mov r8, rdi
    r8 = v2809;

    // 0x140fb3156: add r8, rdx
    r8 = v2805;

    // 0x140fb3163: mov r11, r13
    r11 = v2792;

    // 0x140fb3174: mov rcx, rsi
    rcx = v2848;

    // 0x140fb317b: add rcx, r8
    rcx = v2822;

    // 0x140fb31d4: mov r11, r13
    r11 = v2792;

    // 0x140fb31e8: mov r10, rax
    r10 = v2876;

    // 0x140fb322c: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140fb3260: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140fb32e4: mov rdi, r9
    rdi = v3142;

    // 0x140fb32ea: mov rcx, rdx
    rcx = v3385;

    // 0x140fb32fd: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140fb3305: imul r9, r8
    r9 = v3418;

    // 0x140fb331d: mov rbx, rdx
    rbx = v3385;

    // 0x140fb3323: mov rax, rdx
    rax = v3462;

    // 0x140fb3336: imul rcx, r8
    rcx = v3482;

    // 0x140fb3351: mov rcx, rdi
    rcx = v3396;

    // 0x140fb3354: mov r9, rdi
    r9 = v3396;

    // 0x140fb3388: imul rbx, r8
    rbx = v3599;

    // 0x140fb3390: imul rax, r8
    rax = v3591;

    // 0x140fb33d8: imul rcx, r12
    rcx = v3693;

    // 0x140fb3411: imul rdx, r8
    rdx = v3768;

    // 0x140fb3428: mov rsi, rdx
    rsi = v3791;

    // 0x140fb3438: imul rcx, r12
    rcx = v3820;

    // 0x140fb3452: mov rdi, rdx
    rdi = v3860;

    // 0x140fb3483: add rsi, rdx
    rsi = v3918;

    // 0x140fb34bb: imul rsi, r8
    rsi = v3988;

    // 0x140fb34e4: mov r10, r13
    r10 = v2792;

    // 0x140fb34ea: mov rax, r13
    rax = v2792;

    // 0x140fb34ff: mov rdx, r14
    rdx = v4073;

    // 0x140fb350d: add rdx, r8
    rdx = v4086;

    // 0x140fb3517: mov rdi, rcx
    rdi = v4098;

    // 0x140fb351e: add rdi, rdx
    rdi = v4090;

    // 0x140fb352b: mov rbx, rdi
    rbx = v4111;

    // 0x140fb3531: add rbx, rbx
    rbx = v4123;

    // 0x140fb3534: add r11, rdi
    r11 = v4119;

    // 0x140fb3537: mov r15, r11
    r15 = v4138;

    // 0x140fb353a: sub r11, rbx
    r11 = v4138;

    // 0x140fb354d: imul r9, r12
    r9 = v4027;

    // 0x140fb358e: mov r10, r12
    r10 = v4185;

    // 0x140fb35c6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x140fb35cd: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x140fb35d7: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x140fb35df: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140fb35ef: mov r12, qword ptr [rcx + 0x50]
    r12 = v2054;

    // 0x140fb35f3: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x140fb3601: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x140fb360f: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x140fb361d: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x140fb3628: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x140fb3636: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x140fb3644: mov rbx, qword ptr [rcx + 0x158]
    rbx = v2059;

    // 0x140fb364b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140fb3659: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3334;

    // 0x140fb3660: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3607;

    // 0x140fb3679: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3432;

    // 0x140fb36a6: mov rax, r10
    rax = v4570;

    // 0x140fb36c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v3860;

    // 0x140fb36ce: add rax, rcx
    rax = v4626;

    // 0x140fb36e2: mov r9, rdx
    r9 = v4537;

    // 0x140fb36e5: mov rsi, rdx
    rsi = v4537;

    // 0x140fb36e8: xor rsi, rax
    rsi = v4659;

    // 0x140fb36ef: mov rcx, rsi
    rcx = v4672;

    // 0x140fb36f6: mov rdx, rsi
    rdx = v4672;

    // 0x140fb370a: mov r8, r9
    r8 = v4661;

    // 0x140fb370d: mov r10, r9
    r10 = v4661;

    // 0x140fb3710: xor r8, rdi
    r8 = v4701;

    // 0x140fb3717: mov rcx, r8
    rcx = v4714;

    // 0x140fb371e: mov r9, r8
    r9 = v4714;

    // 0x140fb3750: mov rdi, r10
    rdi = v4705;

    // 0x140fb3753: xor rdi, rsi
    rdi = v4782;

    // 0x140fb375a: mov rcx, rdi
    rcx = v4793;

    // 0x140fb3761: mov r8, rdi
    r8 = v4793;

    // 0x140fb378c: mov r8, r10
    r8 = v4705;

    // 0x140fb3796: xor r8, rdi
    r8 = v4849;

    // 0x140fb379d: mov rcx, r8
    rcx = v4871;

    // 0x140fb37a4: mov r9, r8
    r9 = v4871;

    // 0x140fb37d8: mov r8, r10
    r8 = v4705;

    // 0x140fb37db: xor r8, rsi
    r8 = v4943;

    // 0x140fb37e2: mov rcx, r8
    rcx = v4954;

    // 0x140fb37e9: mov r9, r8
    r9 = v4954;

    // 0x140fb380f: mov r10, rdx
    r10 = v5018;

    // 0x140fb381c: mov r8, rbx
    r8 = v4501;

    // 0x140fb381f: xor r8, rsi
    r8 = t1;

    // 0x140fb3822: imul r8, rsi
    r8 = t2;

    // 0x140fb3826: mov rcx, r8
    rcx = v5033;

    // 0x140fb3829: shr rcx, 0x3c
    rcx = t3;

    // 0x140fb382d: mov rdx, r8
    rdx = v5033;

    // 0x140fb3830: shr rdx, 0x20
    rdx = t4;

    // 0x140fb3834: shr rdx, cl
    rdx = t5;

    // 0x140fb383a: mov r11, r10
    r11 = v5062;

    // 0x140fb3841: xor rdx, r8
    rdx = t6;

    // 0x140fb3844: imul rdx, rsi
    rdx = t7;

    // 0x140fb3852: mov r8, rbx
    r8 = v4501;

    // 0x140fb3855: xor r8, rdi
    r8 = t8;

    // 0x140fb3858: imul r8, rdi
    r8 = t9;

    // 0x140fb385c: mov rcx, r8
    rcx = v5104;

    // 0x140fb385f: shr rcx, 0x3c
    rcx = t10;

    // 0x140fb3863: mov rsi, r8
    rsi = v5104;

    // 0x140fb3866: shr rsi, 0x20
    rsi = t11;

    // 0x140fb386a: shr rsi, cl
    rsi = t12;

    // 0x140fb386d: xor rsi, r8
    rsi = t13;

    // 0x140fb3870: imul rsi, rdi
    rsi = t14;

    // 0x140fb3874: xor rsi, rdx
    rsi = t15;

    // 0x140fb3881: mov r8, rbx
    r8 = v4501;

    // 0x140fb3884: mov r10, rbx
    r10 = v4501;

    // 0x140fb3887: xor r8, rdi
    r8 = t16;

    // 0x140fb388a: imul r8, rdi
    r8 = t17;

    // 0x140fb388e: mov rcx, r8
    rcx = v5164;

    // 0x140fb3891: shr rcx, 0x3c
    rcx = t18;

    // 0x140fb3895: mov r9, r8
    r9 = v5164;

    // 0x140fb3898: shr r9, 0x20
    r9 = t19;

    // 0x140fb389c: shr r9, cl
    r9 = t20;

    // 0x140fb38a9: xor rcx, rsi
    rcx = t21;

    // 0x140fb38ac: xor r9, r8
    r9 = t22;

    // 0x140fb38af: imul r9, rdi
    r9 = t23;

    // 0x140fb38b3: xor r9, rdx
    r9 = t24;

    // 0x140fb38c0: xor rsi, r9
    rsi = t25;

    // 0x140fb38c7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3225;

    // 0x140fb38d6: mov r11, rdi
    r11 = v5233;

    // 0x140fb38d9: mov r14, qword ptr [rbp - 0x40]
    r14 = v3383;

    // 0x140fb38ee: sub r9, rax
    r9 = v5272;

    // 0x140fb38f1: imul r9, r8
    r9 = v5274;

    // 0x140fb38f5: or rsi, rcx
    rsi = t26;

    // 0x140fb38f8: sete bl
    rbx = t27;

    // 0x140fb3905: mov rdi, r10
    rdi = v5155;

    // 0x140fb390f: xor rdi, rsi
    rdi = t28;

    // 0x140fb3912: imul rdi, rsi
    rdi = t29;

    // 0x140fb3916: mov rcx, rdi
    rcx = v5317;

    // 0x140fb3919: shr rcx, 0x3c
    rcx = t30;

    // 0x140fb391d: mov r8, rdi
    r8 = v5317;

    // 0x140fb3920: shr r8, 0x20
    r8 = t31;

    // 0x140fb3924: shr r8, cl
    r8 = t32;

    // 0x140fb3927: xor r8, rdi
    r8 = t33;

    // 0x140fb392a: imul r8, rsi
    r8 = t34;

    // 0x140fb392e: mov rdi, r14
    rdi = v5252;

    // 0x140fb3931: and dil, bl
    rdi = t35;

    // 0x140fb3934: xor r8, rdx
    r8 = t36;

    // 0x140fb3949: sete sil
    rsi = t37;

    // 0x140fb394d: movzx ecx, dil
    rcx = t38;

    // 0x140fb3951: and esi, ecx
    rsi = t39;

    // 0x140fb3953: mov r8, rsi
    r8 = v5392;

    // 0x140fb3964: mov rdi, r10
    rdi = v5155;

    // 0x140fb3967: xor rdi, rsi
    rdi = t40;

    // 0x140fb396a: imul rdi, rsi
    rdi = t41;

    // 0x140fb396e: mov rcx, rdi
    rcx = v5423;

    // 0x140fb3971: shr rcx, 0x3c
    rcx = t42;

    // 0x140fb3975: mov r10, rdi
    r10 = v5423;

    // 0x140fb3978: shr r10, 0x20
    r10 = t43;

    // 0x140fb397c: shr r10, cl
    r10 = t44;

    // 0x140fb397f: xor r10, rdi
    r10 = t45;

    // 0x140fb3982: imul r10, rsi
    r10 = t46;

    // 0x140fb3986: xor r10, rdx
    r10 = t47;

    // 0x140fb3990: add r9, rax
    r9 = v5282;

    // 0x140fb3993: mov rax, r10
    rax = v5463;

    // 0x140fb3996: sub rax, r9
    rax = t48;

    // 0x140fb39a3: add r14, rax
    r14 = t49;

    // 0x140fb39a6: imul r14, r8
    r14 = t50;

    // 0x140fb39b4: mov rdi, r12
    rdi = v4421;

    // 0x140fb39b7: mov rsi, r12
    rsi = v4421;

    // 0x140fb39ba: xor rsi, rdx
    rsi = t51;

    // 0x140fb39bd: imul rsi, rdx
    rsi = t52;

    // 0x140fb39c1: mov rcx, rsi
    rcx = v5526;

    // 0x140fb39c4: shr rcx, 0x3c
    rcx = t53;

    // 0x140fb39c8: mov rax, rsi
    rax = v5526;

    // 0x140fb39cb: shr rax, 0x20
    rax = t54;

    // 0x140fb39cf: shr rax, cl
    rax = t55;

    // 0x140fb39d2: add r14, r9
    r14 = t56;

    // 0x140fb39d5: xor rax, rsi
    rax = t57;

    // 0x140fb39d8: imul rax, rdx
    rax = t58;

    // 0x140fb39e6: mov rsi, r12
    rsi = v4421;

    // 0x140fb39e9: xor rsi, rdx
    rsi = t59;

    // 0x140fb39ec: imul rsi, rdx
    rsi = t60;

    // 0x140fb39f0: mov rcx, rsi
    rcx = v5585;

    // 0x140fb39f3: shr rcx, 0x3c
    rcx = t61;

    // 0x140fb39f7: mov r8, rsi
    r8 = v5585;

    // 0x140fb39fa: shr r8, 0x20
    r8 = t62;

    // 0x140fb39fe: shr r8, cl
    r8 = t63;

    // 0x140fb3a01: xor r8, rsi
    r8 = t64;

    // 0x140fb3a04: imul r8, rdx
    r8 = t65;

    // 0x140fb3a08: xor r8, rax
    r8 = t66;

    // 0x140fb3a15: xor rdx, r8
    rdx = t67;

    // 0x140fb3a22: mov r9, r12
    r9 = v4421;

    // 0x140fb3a25: xor r9, r8
    r9 = t68;

    // 0x140fb3a28: imul r9, r8
    r9 = t69;

    // 0x140fb3a2c: mov rcx, r9
    rcx = v5652;

    // 0x140fb3a2f: shr rcx, 0x3c
    rcx = t70;

    // 0x140fb3a33: mov rsi, r9
    rsi = v5652;

    // 0x140fb3a36: shr rsi, 0x20
    rsi = t71;

    // 0x140fb3a3a: shr rsi, cl
    rsi = t72;

    // 0x140fb3a3d: xor rsi, r9
    rsi = t73;

    // 0x140fb3a40: imul rsi, r8
    rsi = t74;

    // 0x140fb3a44: xor rsi, rax
    rsi = t75;

    // 0x140fb3a51: mov r9, r12
    r9 = v4421;

    // 0x140fb3a5b: xor r9, r8
    r9 = t76;

    // 0x140fb3a5e: imul r9, r8
    r9 = t77;

    // 0x140fb3a62: mov rcx, r9
    rcx = v5721;

    // 0x140fb3a65: shr rcx, 0x3c
    rcx = t78;

    // 0x140fb3a69: mov r10, r9
    r10 = v5721;

    // 0x140fb3a6c: shr r10, 0x20
    r10 = t79;

    // 0x140fb3a70: shr r10, cl
    r10 = t80;

    // 0x140fb3a7d: xor rcx, rsi
    rcx = t81;

    // 0x140fb3a80: or rcx, rdx
    rcx = t82;

    // 0x140fb3a83: xor r10, r9
    r10 = t83;

    // 0x140fb3a86: imul r10, r8
    r10 = t84;

    // 0x140fb3a8a: xor r10, rax
    r10 = t85;

    // 0x140fb3a97: xor rdx, r10
    rdx = t86;

    // 0x140fb3a9a: mov r13, qword ptr [rbp - 0x20]
    r13 = v3673;

    // 0x140fb3aa4: mov r12, r11
    r12 = v5250;

    // 0x140fb3ab1: sub rsi, r14
    rsi = t87;

    // 0x140fb3abf: imul rsi, r8
    rsi = v5808;

    // 0x140fb3ac6: or rdx, rcx
    rdx = t88;

    // 0x140fb3ac9: sete r8b
    r8 = t89;

    // 0x140fb3acd: mov r9, r8
    r9 = v5847;

    // 0x140fb3ada: mov r8, rdi
    r8 = v5515;

    // 0x140fb3add: xor r8, rdx
    r8 = t90;

    // 0x140fb3ae0: imul r8, rdx
    r8 = t91;

    // 0x140fb3ae4: mov rcx, r8
    rcx = v5862;

    // 0x140fb3ae7: shr rcx, 0x3c
    rcx = t92;

    // 0x140fb3aeb: mov r10, r8
    r10 = v5862;

    // 0x140fb3aee: shr r10, 0x20
    r10 = t93;

    // 0x140fb3af2: shr r10, cl
    r10 = t94;

    // 0x140fb3af5: and r9d, r13d
    r9 = t95;

    // 0x140fb3af8: mov rdi, r9
    rdi = v5892;

    // 0x140fb3b02: xor r10, r8
    r10 = t96;

    // 0x140fb3b05: imul r10, rdx
    r10 = t97;

    // 0x140fb3b09: xor r10, rax
    r10 = t98;

    // 0x140fb3b13: mov rax, r10
    rax = v5923;

    // 0x140fb3b16: sub rax, r14
    rax = t99;

    // 0x140fb3b19: sub rax, rsi
    rax = t100;

    // 0x140fb3b26: mov r11, qword ptr [rbp - 0x10]
    r11 = v4408;

    // 0x140fb3b2a: mov r10, r11
    r10 = v5961;

    // 0x140fb3b34: mov rcx, r10
    rcx = v5972;

    // 0x140fb3b3b: mov r8, r10
    r8 = v5972;

    // 0x140fb3b4f: add rdx, rax
    rdx = t101;

    // 0x140fb3b63: mov r10, r11
    r10 = v5961;

    // 0x140fb3b6d: mov rcx, r10
    rcx = v6033;

    // 0x140fb3b74: mov rax, r10
    rax = v6033;

    // 0x140fb3b92: mov r10, r11
    r10 = v5961;

    // 0x140fb3b9c: mov rcx, r10
    rcx = v6091;

    // 0x140fb3ba3: mov rbx, r10
    rbx = v6091;

    // 0x140fb3bde: mov r9, r11
    r9 = v5961;

    // 0x140fb3be1: mov r13, r11
    r13 = v5961;

    // 0x140fb3beb: mov rcx, r9
    rcx = v6176;

    // 0x140fb3bf2: mov rbx, r9
    rbx = v6176;

    // 0x140fb3c13: imul rdx, rdi
    rdx = t102;

    // 0x140fb3c17: mov r11, r15
    r11 = v4634;

    // 0x140fb3c20: lea r8, [rsi + rdx]
    r8 = t103;

    // 0x140fb3c24: add r8, r14
    r8 = t104;

    // 0x140fb3c31: sub r9, r8
    r9 = t105;

    // 0x140fb3c4e: mov r10, qword ptr [rbp - 0x30]
    r10 = v3502;

    // 0x140fb3c67: mov r10, qword ptr [rbp - 0x28]
    r10 = v3721;

    // 0x140fb3c79: mov r10, rbx
    r10 = v6332;

    // 0x140fb3c86: mov r12, r13
    r12 = v6167;

    // 0x140fb3c90: mov rcx, r12
    rcx = v6347;

    // 0x140fb3c97: mov r13, r12
    r13 = v6347;

    // 0x140fb3cb2: sub r13, r14
    r13 = t106;

    // 0x140fb3cb5: sub r13, rsi
    r13 = t107;

    // 0x140fb3cb8: sub r13, rdx
    r13 = t108;

    // 0x140fb3cbb: sub r13, r9
    r13 = v6428;

    // 0x140fb3cc8: add rax, r13
    rax = t109;

    // 0x140fb3ccb: add r8, qword ptr [rbp - 0xa0]
    r8 = t110;

    // 0x140fb3cd2: add r8, r9
    r8 = v6454;

    // 0x140fb3cdf: add rcx, r8
    rcx = t111;

    // 0x140fb3ce6: add rcx, rax
    rcx = v6472;

    // 0x140fb3cf2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x140fb3cf6: mov rdx, rsi
    rdx = v6505;

    // 0x140fb3cfc: mov rcx, rsi
    rcx = v6505;

    // 0x140fb3cff: mov r11, rsi
    r11 = v6505;

    // 0x140fb3d10: mov rax, rdi
    rax = v6534;

    // 0x140fb3d1e: mov r13, rsi
    r13 = v6547;

    // 0x140fb3d2c: add r13, r14
    r13 = v6560;

    // 0x140fb3d2f: mov r8, r13
    r8 = v6564;

    // 0x140fb3d32: add r13, rax
    r13 = v6540;

    // 0x140fb3d3f: add r12, r12
    r12 = v6584;

    // 0x140fb3d4c: add r9, r13
    r9 = v6599;

    // 0x140fb3d4f: mov r10, r9
    r10 = v6601;

    // 0x140fb3d52: sub r9, r12
    r9 = v6601;

    // 0x140fb3d5b: mov r12, r11
    r12 = v6518;

    // 0x140fb3d7c: mov rax, qword ptr [rbp - 0x48]
    rax = v3225;

    // 0x140fb3d88: mov rdx, r15
    rdx = v6302;

    // 0x140fb3d94: mov r11, qword ptr [rbp - 0x58]
    r11 = v4382;

    // 0x140fb3d98: sub r11, rdx
    r11 = v6714;

    // 0x140fb3d9b: mov r15, qword ptr [rbp - 0x38]
    r15 = v5062;

    // 0x140fb3d9f: mov rcx, r15
    rcx = v6724;

    // 0x140fb3da6: add rdx, rcx
    rdx = v6728;

    // 0x140fb3dc9: mov rsi, r12
    rsi = v6749;

    // 0x140fb3e0b: sub r9, rdx
    r9 = v6867;

    // 0x140fb3e11: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5254;

    // 0x140fb3e15: imul r9, rdi
    r9 = v6913;

    // 0x140fb3e19: add rcx, r9
    rcx = v6923;

    // 0x140fb3e1c: sub r11, rcx
    r11 = t112;

    // 0x140fb3e1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4408;

    // 0x140fb3e23: sub rcx, rdx
    rcx = v6943;

    // 0x140fb3e26: mov r8, qword ptr [rbp - 0x78]
    r8 = v4462;

    // 0x140fb3e2a: sub r8, rdx
    r8 = v6953;

    // 0x140fb3e2d: lea rax, [rdx + r9]
    rax = v6923;

    // 0x140fb3e34: sub r8, r9
    r8 = t113;

    // 0x140fb3e37: mov r10, qword ptr [rbp - 0x40]
    r10 = v5392;

    // 0x140fb3e3b: imul r11, r10
    r11 = t114;

    // 0x140fb3e3f: add rax, r11
    rax = t115;

    // 0x140fb3e42: sub rcx, r11
    rcx = t116;

    // 0x140fb3e45: sub r8, r11
    r8 = t117;

    // 0x140fb3e48: mov r9, qword ptr [rbp - 0x88]
    r9 = v5892;

    // 0x140fb3e4f: mov rdx, r9
    rdx = v7011;

    // 0x140fb3e52: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5816;

    // 0x140fb3e59: or rdx, rsi
    rdx = t118;

    // 0x140fb3e60: imul rcx, rdx
    rcx = t119;

    // 0x140fb3e64: add rax, rcx
    rax = t120;

    // 0x140fb3e67: sub r8, rcx
    r8 = t121;

    // 0x140fb3e6a: mov r11, qword ptr [rbp - 0x30]
    r11 = v6376;

    // 0x140fb3e6e: mov rcx, r11
    rcx = v7055;

    // 0x140fb3e71: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6267;

    // 0x140fb3e75: or rcx, rbx
    rcx = v7059;

    // 0x140fb3e80: add r8, rax
    r8 = v7039;

    // 0x140fb3eaa: mov r8, qword ptr [rbp - 0x60]
    r8 = v4395;

    // 0x140fb3eae: mov rax, qword ptr [rbp - 0xd8]
    rax = v4475;

    // 0x140fb3eb5: sub r8, rax
    r8 = t122;

    // 0x140fb3eb8: mov rcx, r15
    rcx = v6724;

    // 0x140fb3ebf: mov rdx, r14
    rdx = v7121;

    // 0x140fb3ec2: sub rdx, rax
    rdx = t123;

    // 0x140fb3ec5: add rax, rcx
    rax = v7142;

    // 0x140fb3ec8: sub rdx, rcx
    rdx = v7160;

    // 0x140fb3ecb: sub r8, rcx
    r8 = v7144;

    // 0x140fb3ece: imul rdx, rdi
    rdx = v7176;

    // 0x140fb3ed2: add rax, rdx
    rax = t124;

    // 0x140fb3ed5: sub r8, rdx
    r8 = t125;

    // 0x140fb3ed8: mov rdi, rbx
    rdi = v7059;

    // 0x140fb3edb: or rdi, rsi
    rdi = v7015;

    // 0x140fb3ede: mov rcx, r9
    rcx = v7011;

    // 0x140fb3ee1: or rcx, r11
    rcx = v7221;

    // 0x140fb3ee4: or rdi, r10
    rdi = t126;

    // 0x140fb3ee7: or rdi, rcx
    rdi = t127;

    // 0x140fb3eee: imul r8, rdi
    r8 = t128;

    // 0x140fb3ef2: add r8, rax
    r8 = t129;

    // 0x140fb3f00: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3643;

    // 0x140fb3f04: or rsi, rax
    rsi = v7280;

    // 0x140fb3f07: or rsi, rbx
    rsi = v7059;

    // 0x140fb3f0a: or rsi, rcx
    rsi = v7223;

    // 0x140fb3f10: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4421;

    // 0x140fb3f17: sub rcx, rax
    rcx = v7312;

    // 0x140fb3f1a: imul rsi, rcx
    rsi = t130;

    // 0x140fb3f1e: add rsi, rax
    rsi = v7322;

    // 0x140fb3f25: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6302;

    // 0x140fb3f2e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4449;

    // 0x140fb3f35: or eax, edx
    rax = t131;

    // 0x140fb3f37: lea ebx, [rsi + rdx]
    rbx = t132;

    // 0x140fb3f3a: mov r10d, ebx
    r10 = t132;

    // 0x140fb3f3f: mov eax, edx
    rax = t133;

    // 0x140fb3f46: and eax, ecx
    rax = t134;

    // 0x140fb3f48: and r10d, ecx
    r10 = t135;

    // 0x140fb3f53: mov r9, rsi
    r9 = v7345;

    // 0x140fb3f5a: mov r13, rdx
    r13 = v7349;

    // 0x140fb3f5d: shr r13, 0x1d
    r13 = t136;

    // 0x140fb3f61: mov ecx, r13d
    rcx = t137;

    // 0x140fb3f64: and ecx, r11d
    rcx = t138;

    // 0x140fb3f67: lea r12d, [r9 + r13]
    r12 = t139;

    // 0x140fb3f6b: or r13d, r9d
    r13 = t140;

    // 0x140fb3f7d: seta r14b
    r14 = t141;

    // 0x140fb3f8b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3930;

    // 0x140fb3f92: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4640;

    // 0x140fb3f9d: add r12d, edi
    r12 = t139;

    // 0x140fb3fa0: mov eax, r12d
    rax = t139;

    // 0x140fb3fa3: and eax, r11d
    rax = t142;

    // 0x140fb3fa9: sub r12d, r14d
    r12 = t143;

    // 0x140fb3fac: and r11d, r12d
    r11 = t144;

    // 0x140fb3faf: shl r12, 0x1d
    r12 = t145;

    // 0x140fb3fb3: or rbx, r12
    rbx = v7536;

    // 0x140fb3fba: shr rdx, 0x3a
    rdx = t146;

    // 0x140fb3fc1: or r12b, dl
    r12 = t147;

    // 0x140fb3fc6: seta cl
    rcx = t148;

    // 0x140fb3fe0: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x140fb3fe7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6484;

    // 0x140fb3fee: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7083;

    // 0x140fb3ffa: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7326;

    // 0x140fb4002: seta al
    rax = t149;

    // 0x140fb4005: add r13d, r14d
    r13 = t150;

    // 0x140fb4008: neg r13d
    r13 = t151;

    // 0x140fb4012: sete cl
    rcx = t152;

    // 0x140fb4015: add sil, dl
    rsi = t147;

    // 0x140fb4018: add sil, dil
    rsi = t147;

    // 0x140fb401b: and r14b, cl
    r14 = t153;

    // 0x140fb401e: or r14b, al
    r14 = t154;

    // 0x140fb4021: add r14b, r12b
    r14 = t155;

    // 0x140fb4024: sub sil, r14b
    rsi = t156;

    // 0x140fb4031: and rbx, rax
    rbx = t157;

    // 0x140fb4034: movzx eax, sil
    rax = t158;

    // 0x140fb4038: shl rax, 0x3a
    rax = t159;

    // 0x140fb403c: or rbx, rax
    rbx = t160;

    // 0x140fb403f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4488;

    // 0x140fb4046: mov r15, qword ptr [rbp - 0x100]
    r15 = v4705;

    // 0x140fb404d: sub rsi, r15
    rsi = v7776;

    // 0x140fb4050: mov r11, qword ptr [rbp - 0x38]
    r11 = v5062;

    // 0x140fb4054: mov rdi, r11
    rdi = v7788;

    // 0x140fb405b: mov r13, qword ptr [rbp - 0x50]
    r13 = v7121;

    // 0x140fb405f: sub r13, r15
    r13 = v7796;

    // 0x140fb4062: sub r13, rdi
    r13 = v7798;

    // 0x140fb4065: mov r8, qword ptr [rbp - 0x18]
    r8 = v5254;

    // 0x140fb4069: imul r13, r8
    r13 = v7806;

    // 0x140fb406d: sub rsi, rdi
    rsi = v7780;

    // 0x140fb4070: sub rsi, r13
    rsi = t161;

    // 0x140fb4073: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7237;

    // 0x140fb4077: imul rsi, rcx
    rsi = t162;

    // 0x140fb407b: or rcx, r8
    rcx = t163;

    // 0x140fb407e: or rcx, r11
    rcx = v7842;

    // 0x140fb4081: mov rax, qword ptr [rbp - 0x120]
    rax = v4436;

    // 0x140fb4088: sub rax, rbx
    rax = t164;

    // 0x140fb408b: imul rax, rcx
    rax = t165;

    // 0x140fb408f: add rax, rbx
    rax = t166;

    // 0x140fb4092: mov r12, r9
    r12 = v7622;

    // 0x140fb40aa: mov r10, qword ptr [rbp - 0x70]
    r10 = v2792;

    // 0x140fb40ae: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3334;

    // 0x140fb40b8: mov rdx, r10
    rdx = v7904;

    // 0x140fb40bf: mov r14, r11
    r14 = v7788;

    // 0x140fb40c2: add r9, rdx
    r9 = v7902;

    // 0x140fb40c8: mov r11, r9
    r11 = v7920;

    // 0x140fb40d8: imul r9, r8
    r9 = v7940;

    // 0x140fb40dc: add rdx, r9
    rdx = v7948;

    // 0x140fb40e2: mov r8, qword ptr [rbp - 0x40]
    r8 = v5392;

    // 0x140fb40e6: mov rax, r8
    rax = v7968;

    // 0x140fb40e9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7017;

    // 0x140fb40ed: or rax, rbx
    rax = t167;

    // 0x140fb40f0: imul r10, rax
    r10 = t168;

    // 0x140fb40f4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4570;

    // 0x140fb4105: add rax, r10
    rax = t169;

    // 0x140fb4108: sub rdx, r10
    rdx = t170;

    // 0x140fb4110: add rdx, rax
    rdx = v8005;

    // 0x140fb411f: add rax, r13
    rax = v7816;

    // 0x140fb4122: add rsi, rax
    rsi = t171;

    // 0x140fb412d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5155;

    // 0x140fb4134: mov rax, qword ptr [rbp - 0x128]
    rax = v4520;

    // 0x140fb413b: sub r11, rax
    r11 = v8073;

    // 0x140fb413e: imul r11, rcx
    r11 = t172;

    // 0x140fb4142: add r11, rax
    r11 = v8085;

    // 0x140fb414f: mov r10, qword ptr [rbp - 0x130]
    r10 = v4423;

    // 0x140fb4156: and rax, r10
    rax = t173;

    // 0x140fb4159: add rax, rax
    rax = t174;

    // 0x140fb4166: add rcx, r10
    rcx = t175;

    // 0x140fb4169: mov rdi, rcx
    rdi = v8118;

    // 0x140fb416c: sub rcx, rax
    rcx = t176;

    // 0x140fb416f: mov rax, qword ptr [rbp - 0x68]
    rax = v7267;

    // 0x140fb4176: mov r9, qword ptr [rbp - 0x138]
    r9 = v4503;

    // 0x140fb417d: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6319;

    // 0x140fb4184: sub r9, r13
    r9 = v8145;

    // 0x140fb418d: or eax, r8d
    rax = t39;

    // 0x140fb4190: mov r15, r8
    r15 = v7968;

    // 0x140fb4193: imul rax, r9
    rax = t177;

    // 0x140fb41a1: mov r8, r10
    r8 = v8099;

    // 0x140fb41a4: and r8, rsi
    r8 = t178;

    // 0x140fb41a7: and rdi, rsi
    rdi = t179;

    // 0x140fb41aa: mov rdx, r10
    rdx = v8099;

    // 0x140fb41ad: shr rdx, 0x22
    rdx = t180;

    // 0x140fb41b1: shr r10, 0x21
    r10 = t181;

    // 0x140fb41b5: and r10d, 0x327f9e8b
    r10 = t182;

    // 0x140fb41bf: adc edx, 0
    rdx = t183;

    // 0x140fb41c2: and rcx, rsi
    rcx = t184;

    // 0x140fb41c8: sbb edx, r10d
    rdx = t185;

    // 0x140fb41d3: add edx, 0x193fcf45
    rdx = t186;

    // 0x140fb41d9: shl rdx, 0x22
    rdx = t187;

    // 0x140fb41dd: or rdx, rcx
    rdx = t188;

    // 0x140fb41e0: sub rdx, r13
    rdx = v8289;

    // 0x140fb41e3: sub rdx, rax
    rdx = t189;

    // 0x140fb41e6: imul rdx, rbx
    rdx = t190;

    // 0x140fb41ea: lea rcx, [rax + r13]
    rcx = v8175;

    // 0x140fb41ee: mov rsi, r9
    rsi = v8149;

    // 0x140fb41f1: sub rsi, rax
    rsi = t191;

    // 0x140fb41f4: add rcx, rdx
    rcx = t192;

    // 0x140fb41f7: sub rsi, rdx
    rsi = t193;

    // 0x140fb41ff: add rsi, rcx
    rsi = v8328;

    // 0x140fb420a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5463;

    // 0x140fb4211: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5923;

    // 0x140fb4218: sub rdx, rcx
    rdx = t194;

    // 0x140fb4225: add rax, rdx
    rax = t195;

    // 0x140fb4228: mov r10, qword ptr [rbp - 0x88]
    r10 = v5892;

    // 0x140fb422f: imul rax, r10
    rax = t196;

    // 0x140fb4233: add rcx, qword ptr [rbp - 0xa0]
    rcx = t197;

    // 0x140fb423a: mov rdx, rcx
    rdx = v8395;

    // 0x140fb4247: add rcx, rdx
    rcx = t198;

    // 0x140fb424a: add rcx, rax
    rcx = t199;

    // 0x140fb427b: lea rdx, [rcx + rdi]
    rdx = v8446;

    // 0x140fb427f: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8448;

    // 0x140fb4294: imul rsi, r15
    rsi = t200;

    // 0x140fb4298: sub rcx, rsi
    rcx = t201;

    // 0x140fb42a5: add r8, rcx
    r8 = t202;

    // 0x140fb42a8: imul r8, qword ptr [rbp - 0x90]
    r8 = v8486;

    // 0x140fb42b0: sub rcx, r8
    rcx = t203;

    // 0x140fb42bd: add r9, rcx
    r9 = t204;

    // 0x140fb42c0: imul r9, r10
    r9 = t205;

    // 0x140fb42c4: sub rcx, r9
    rcx = t206;

    // 0x140fb42d1: add r10, rcx
    r10 = t207;

    // 0x140fb42d9: sub rcx, r10
    rcx = v8520;

    // 0x140fb42dc: add rcx, rdi
    rcx = t208;

    // 0x140fb42e4: add rax, qword ptr [rbp - 0xb0]
    rax = v3426;

    // 0x140fb42ee: add rax, rsi
    rax = t209;

    // 0x140fb42f1: add rax, r8
    rax = t210;

    // 0x140fb42f4: add rax, r9
    rax = t211;

    // 0x140fb42f7: add rax, r10
    rax = v8594;

    // 0x140fb42fa: add rax, rcx
    rax = v8602;

    // 0x140fb4307: add rcx, rax
    rcx = t212;

    // 0x140fb430a: add rcx, qword ptr [rbp - 0x28]
    rcx = t213;

    // 0x140fb4315: pop rbp
    rbp = v2057;

    // 0x14047e88c: mov rsp, r12
    rsp = v7878;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7637;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7259;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7661;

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
    r9 = v7870;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8025;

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
    rbx = v8054;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8089;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8348;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025768: mov rax, rcx
    rax = v8662;

    // 0x14002576b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025775: mov r9, rdx
    r9 = v8718;

    // 0x140025778: imul r9, r8
    r9 = t214;

    // 0x14002577c: mov r10, r9
    r10 = v8778;

    // 0x14002577f: shr r10, 0x20
    r10 = t215;

    // 0x140025783: mov rcx, r9
    rcx = v8778;

    // 0x140025786: shr rcx, 0x3c
    rcx = t216;

    // 0x14002578a: shr r10, cl
    r10 = t217;

    // 0x14002578d: xor r10, r9
    r10 = t218;

    // 0x140025790: imul r10, r8
    r10 = t219;

    // 0x140025794: xor r10, rdx
    r10 = t220;

    // 0x140025797: mov bl, byte ptr [rax + 8]
    rbx = t221;

    // 0x14002579a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400257ad: imul rax, r10
    rax = t222;

    // 0x1400257bb: xor rcx, rdx
    rcx = t223;

    // 0x1400257be: xor rcx, rax
    rcx = t224;

    // 0x1400257cb: imul rax, r10
    rax = t225;

    // 0x1400257d6: sub rdx, rax
    rdx = t226;

    // 0x1400257d9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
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
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x1403f5760: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142268994: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422689a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fb3123: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fb31b9: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb31f8: cmp rdx, r8
    *(bytes<0>*)<sym> = v2805;

    // 0x140fb31ff: cmp rax, r8
    *(bytes<0>*)<sym> = v2876;

    // 0x140fb3222: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x1d3617df;

    // 0x140fb3259: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3268: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140fb3273: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3283: cmp esi, edx
    *(bytes<0>*)<sym> = 0x8889a4b;

    // 0x140fb32a4: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x7d;
    *(uint8_t*)0x7fff001fed8e = 0x11;
    *(uint8_t*)0x7fff001fed8d = 0x13;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0x7d;
    *(uint8_t*)0x7fff001fed8a = 0x36;
    *(uint8_t*)0x7fff001fed89 = 0x17;
    *(uint64_t*)0x7fff001fed88 = v3334;

    // 0x140fb32b5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x64a9a098faa23153;

    // 0x140fb32b8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140fb32c9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x64a9a098faa23154;

    // 0x140fb330c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3432;

    // 0x140fb3340: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3502;

    // 0x140fb3357: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3396;

    // 0x140fb335e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3426;

    // 0x140fb338c: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3607;

    // 0x140fb33a0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x403ff8b8a7e9864f;

    // 0x140fb33a7: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3643;

    // 0x140fb33b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x403ff8b8a7e98650;

    // 0x140fb33df: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3721;

    // 0x140fb340d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3383;

    // 0x140fb343c: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3673;

    // 0x140fb344c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeffe5f0ef2d2430e;

    // 0x140fb3455: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3860;

    // 0x140fb3486: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xb5;
    *(uint8_t*)0x7fff001fed26 = 0x58;
    *(uint8_t*)0x7fff001fed25 = 0x8a;
    *(uint8_t*)0x7fff001fed24 = 0xe6;
    *(uint8_t*)0x7fff001fed23 = 0x5e;
    *(uint8_t*)0x7fff001fed22 = 0x89;
    *(uint8_t*)0x7fff001fed21 = 0x74;
    *(uint64_t*)0x7fff001fed20 = v3930;

    // 0x140fb34a7: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xd0;
    *(uint8_t*)0x7fff001fedee = 0x88;
    *(uint8_t*)0x7fff001feded = 0x59;
    *(uint8_t*)0x7fff001fedec = 0x52;
    *(uint8_t*)0x7fff001fedeb = 0x8f;
    *(uint8_t*)0x7fff001fedea = 0xd7;
    *(uint8_t*)0x7fff001fede9 = 0x28;
    *(uint64_t*)0x7fff001fede8 = v3225;

    // 0x140fb34ed: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140fb3563: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3597: cmp r8, rdx
    *(bytes<0>*)<sym> = v4086;

    // 0x140fb35a2: cmp rdx, r12
    *(bytes<0>*)<sym> = v4178;

    // 0x140fb35c3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb35d0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x7e;
    *(uint8_t*)0x7fff001fed96 = 0x63;
    *(uint8_t*)0x7fff001fed95 = 0xf5;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0xf5;
    *(uint8_t*)0x7fff001fed92 = 0x50;
    *(uint8_t*)0x7fff001fed91 = 0x6b;
    *(uint64_t*)0x7fff001fed90 = v4369;

    // 0x140fb35db: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t311;
    *(uint8_t*)0x7fff001fedde = t312;
    *(uint8_t*)0x7fff001feddd = t313;
    *(uint8_t*)0x7fff001feddc = t314;
    *(uint8_t*)0x7fff001feddb = t315;
    *(uint8_t*)0x7fff001fedda = t316;
    *(uint8_t*)0x7fff001fedd9 = t317;
    *(uint64_t*)0x7fff001fedd8 = v4382;

    // 0x140fb35e3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t318;
    *(uint8_t*)0x7fff001fedd6 = t319;
    *(uint8_t*)0x7fff001fedd5 = t320;
    *(uint8_t*)0x7fff001fedd4 = t321;
    *(uint8_t*)0x7fff001fedd3 = t322;
    *(uint8_t*)0x7fff001fedd2 = t323;
    *(uint8_t*)0x7fff001fedd1 = t324;
    *(uint64_t*)0x7fff001fedd0 = v4395;

    // 0x140fb35eb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4408;

    // 0x140fb35fa: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t325;
    *(uint8_t*)0x7fff001fed06 = t326;
    *(uint8_t*)0x7fff001fed05 = t327;
    *(uint8_t*)0x7fff001fed04 = t328;
    *(uint8_t*)0x7fff001fed03 = t329;
    *(uint8_t*)0x7fff001fed02 = t330;
    *(uint8_t*)0x7fff001fed01 = t331;
    *(uint64_t*)0x7fff001fed00 = v4423;

    // 0x140fb3608: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t332;
    *(uint8_t*)0x7fff001fed16 = t333;
    *(uint8_t*)0x7fff001fed15 = t334;
    *(uint8_t*)0x7fff001fed14 = t335;
    *(uint8_t*)0x7fff001fed13 = t336;
    *(uint8_t*)0x7fff001fed12 = t337;
    *(uint8_t*)0x7fff001fed11 = t338;
    *(uint64_t*)0x7fff001fed10 = v4436;

    // 0x140fb3616: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v4449;

    // 0x140fb3624: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t346;
    *(uint8_t*)0x7fff001fedbe = t347;
    *(uint8_t*)0x7fff001fedbd = t348;
    *(uint8_t*)0x7fff001fedbc = t349;
    *(uint8_t*)0x7fff001fedbb = t350;
    *(uint8_t*)0x7fff001fedba = t351;
    *(uint8_t*)0x7fff001fedb9 = t352;
    *(uint64_t*)0x7fff001fedb8 = v4462;

    // 0x140fb362f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t353;
    *(uint8_t*)0x7fff001fed5e = t354;
    *(uint8_t*)0x7fff001fed5d = t355;
    *(uint8_t*)0x7fff001fed5c = t356;
    *(uint8_t*)0x7fff001fed5b = t357;
    *(uint8_t*)0x7fff001fed5a = t358;
    *(uint8_t*)0x7fff001fed59 = t359;
    *(uint64_t*)0x7fff001fed58 = v4475;

    // 0x140fb363d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t360;
    *(uint8_t*)0x7fff001fed2e = t361;
    *(uint8_t*)0x7fff001fed2d = t362;
    *(uint8_t*)0x7fff001fed2c = t363;
    *(uint8_t*)0x7fff001fed2b = t364;
    *(uint8_t*)0x7fff001fed2a = t365;
    *(uint8_t*)0x7fff001fed29 = t366;
    *(uint64_t*)0x7fff001fed28 = v4488;

    // 0x140fb3652: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t367;
    *(uint8_t*)0x7fff001fecfe = t368;
    *(uint8_t*)0x7fff001fecfd = t369;
    *(uint8_t*)0x7fff001fecfc = t370;
    *(uint8_t*)0x7fff001fecfb = t371;
    *(uint8_t*)0x7fff001fecfa = t372;
    *(uint8_t*)0x7fff001fecf9 = t373;
    *(uint64_t*)0x7fff001fecf8 = v4503;

    // 0x140fb3668: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4520;

    // 0x140fb3695: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x8c;
    *(uint8_t*)0x7fff001fed1e = 0x6;
    *(uint8_t*)0x7fff001fed1d = 0x26;
    *(uint8_t*)0x7fff001fed1c = 0xd6;
    *(uint8_t*)0x7fff001fed1b = 0x46;
    *(uint8_t*)0x7fff001fed1a = 0x2b;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v4570;

    // 0x140fb36d1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x2;
    *(uint8_t*)0x7fff001fed49 = 0x57;
    *(uint64_t*)0x7fff001fed48 = v4640;

    // 0x140fb378f: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4705;

    // 0x140fb3809: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7081f8bf619c8dae;

    // 0x140fb383d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5062;

    // 0x140fb38d0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xca;

    // 0x140fb38e0: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5254;

    // 0x140fb3908: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t374;
    *(uint8_t*)0x7fff001fed56 = t375;
    *(uint8_t*)0x7fff001fed55 = t376;
    *(uint8_t*)0x7fff001fed54 = t377;
    *(uint8_t*)0x7fff001fed53 = t378;
    *(uint8_t*)0x7fff001fed52 = t379;
    *(uint8_t*)0x7fff001fed51 = t380;
    *(uint64_t*)0x7fff001fed50 = v5155;

    // 0x140fb3941: cmp r8, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x140fb394d: movzx ecx, dil
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x140fb3951: and esi, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x140fb3956: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t385;
    *(uint8_t*)0x7fff001fedf6 = t386;
    *(uint8_t*)0x7fff001fedf5 = t387;
    *(uint8_t*)0x7fff001fedf4 = t388;
    *(uint8_t*)0x7fff001fedf3 = t389;
    *(uint8_t*)0x7fff001fedf2 = t390;
    *(uint8_t*)0x7fff001fedf1 = t391;
    *(uint64_t*)0x7fff001fedf0 = v5392;

    // 0x140fb3989: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t392;
    *(uint8_t*)0x7fff001fed46 = t393;
    *(uint8_t*)0x7fff001fed45 = t394;
    *(uint8_t*)0x7fff001fed44 = t395;
    *(uint8_t*)0x7fff001fed43 = t396;
    *(uint8_t*)0x7fff001fed42 = t397;
    *(uint8_t*)0x7fff001fed41 = t398;
    *(uint64_t*)0x7fff001fed40 = v5463;

    // 0x140fb3a54: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t399;
    *(uint8_t*)0x7fff001fed76 = t400;
    *(uint8_t*)0x7fff001fed75 = t401;
    *(uint8_t*)0x7fff001fed74 = t402;
    *(uint8_t*)0x7fff001fed73 = t403;
    *(uint8_t*)0x7fff001fed72 = t404;
    *(uint8_t*)0x7fff001fed71 = t405;
    *(uint64_t*)0x7fff001fed70 = v4421;

    // 0x140fb3ab8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5816;

    // 0x140fb3af5: and r9d, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x140fb3afb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t407;
    *(uint8_t*)0x7fff001fedae = t408;
    *(uint8_t*)0x7fff001fedad = t409;
    *(uint8_t*)0x7fff001fedac = t410;
    *(uint8_t*)0x7fff001fedab = t411;
    *(uint8_t*)0x7fff001fedaa = t412;
    *(uint8_t*)0x7fff001feda9 = t413;
    *(uint64_t*)0x7fff001feda8 = v5892;

    // 0x140fb3b0c: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t414;
    *(uint8_t*)0x7fff001fed66 = t415;
    *(uint8_t*)0x7fff001fed65 = t416;
    *(uint8_t*)0x7fff001fed64 = t417;
    *(uint8_t*)0x7fff001fed63 = t418;
    *(uint8_t*)0x7fff001fed62 = t419;
    *(uint8_t*)0x7fff001fed61 = t420;
    *(uint64_t*)0x7fff001fed60 = v5923;

    // 0x140fb3c37: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6267;

    // 0x140fb3c56: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6302;

    // 0x140fb3c6f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6319;

    // 0x140fb3ca4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6376;

    // 0x140fb3ce9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t421;
    *(uint8_t*)0x7fff001fee0e = t422;
    *(uint8_t*)0x7fff001fee0d = t423;
    *(uint8_t*)0x7fff001fee0c = t424;
    *(uint8_t*)0x7fff001fee0b = t425;
    *(uint8_t*)0x7fff001fee0a = t426;
    *(uint8_t*)0x7fff001fee09 = t427;
    *(uint64_t*)0x7fff001fee08 = v6484;

    // 0x140fb3dd2: cmp r14, r8
    *(bytes<0>*)<sym> = v6560;

    // 0x140fb3dd8: cmp r12, r8
    *(bytes<0>*)<sym> = v6749;

    // 0x140fb3df3: cmp r10, r13
    *(bytes<0>*)<sym> = v6765;

    // 0x140fb3dfb: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3e5c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v7017;

    // 0x140fb3e78: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7061;

    // 0x140fb3e83: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t435;
    *(uint8_t*)0x7fff001fedbe = t436;
    *(uint8_t*)0x7fff001fedbd = t437;
    *(uint8_t*)0x7fff001fedbc = t438;
    *(uint8_t*)0x7fff001fedbb = t439;
    *(uint8_t*)0x7fff001fedba = t440;
    *(uint8_t*)0x7fff001fedb9 = t441;
    *(uint64_t*)0x7fff001fedb8 = v7083;

    // 0x140fb3ea6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x9e;
    *(uint8_t*)0x7fff001fede6 = 0xb7;
    *(uint8_t*)0x7fff001fede5 = 0xdb;
    *(uint8_t*)0x7fff001fede4 = 0x8e;
    *(uint8_t*)0x7fff001fede3 = 0x41;
    *(uint8_t*)0x7fff001fede2 = 0xc1;
    *(uint8_t*)0x7fff001fede1 = 0x8;
    *(uint64_t*)0x7fff001fede0 = v7121;

    // 0x140fb3eea: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t442;
    *(uint8_t*)0x7fff001fedd6 = t443;
    *(uint8_t*)0x7fff001fedd5 = t444;
    *(uint8_t*)0x7fff001fedd4 = t445;
    *(uint8_t*)0x7fff001fedd3 = t446;
    *(uint8_t*)0x7fff001fedd2 = t447;
    *(uint8_t*)0x7fff001fedd1 = t448;
    *(uint64_t*)0x7fff001fedd0 = v7237;

    // 0x140fb3ef9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7267;

    // 0x140fb3f21: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t449;
    *(uint8_t*)0x7fff001fedb6 = t450;
    *(uint8_t*)0x7fff001fedb5 = t451;
    *(uint8_t*)0x7fff001fedb4 = t452;
    *(uint8_t*)0x7fff001fedb3 = t453;
    *(uint8_t*)0x7fff001fedb2 = t454;
    *(uint8_t*)0x7fff001fedb1 = t455;
    *(uint64_t*)0x7fff001fedb0 = v7326;

    // 0x140fb3f35: or eax, edx
    *(bytes<0>*)<sym> = t456;

    // 0x140fb3f37: lea ebx, [rsi + rdx]
    *(bytes<0>*)<sym> = t456;

    // 0x140fb3f3f: mov eax, edx
    *(bytes<0>*)<sym> = t456;

    // 0x140fb3f46: and eax, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x140fb3f48: and r10d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x140fb3f61: mov ecx, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x140fb3f64: and ecx, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x140fb3f67: lea r12d, [r9 + r13]
    *(bytes<0>*)<sym> = t459;

    // 0x140fb3f6b: or r13d, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x140fb3f70: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3f7a: cmp ebx, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x140fb3f99: mov qword ptr [rax + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x57;
    *(uint64_t*)0x7fff001ff008 = v7480;

    // 0x140fb3fa3: and eax, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x140fb3fa9: sub r12d, r14d
    *(bytes<0>*)<sym> = t463;

    // 0x140fb3fac: and r11d, r12d
    *(bytes<0>*)<sym> = t464;

    // 0x140fb3fc4: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3fcc: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3fdd: cmp r11d, eax
    *(bytes<0>*)<sym> = t465;

    // 0x140fb3feb: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t466;
    *(uint8_t*)0x7fff001fee46 = t467;
    *(uint8_t*)0x7fff001fee45 = t468;
    *(uint8_t*)0x7fff001fee44 = t469;
    *(uint8_t*)0x7fff001fee43 = t470;
    *(uint8_t*)0x7fff001fee42 = t471;
    *(uint8_t*)0x7fff001fee41 = t472;
    *(uint64_t*)0x7fff001fee40 = v7624;

    // 0x140fb3ff2: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v7637;

    // 0x140fb3ff6: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v7259;

    // 0x140fb3ffe: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
    *(uint64_t*)0x7fff001fee90 = v7661;

    // 0x140fb4005: add r13d, r14d
    *(bytes<0>*)<sym> = t494;

    // 0x140fb4008: neg r13d
    *(bytes<0>*)<sym> = t495;

    // 0x140fb400b: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t496;

    // 0x140fb4034: movzx eax, sil
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x140fb4095: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t499;
    *(uint8_t*)0x7fff001fef2e = t500;
    *(uint8_t*)0x7fff001fef2d = t501;
    *(uint8_t*)0x7fff001fef2c = t502;
    *(uint8_t*)0x7fff001fef2b = t503;
    *(uint8_t*)0x7fff001fef2a = t504;
    *(uint8_t*)0x7fff001fef29 = t505;
    *(uint64_t*)0x7fff001fef28 = v7870;

    // 0x140fb4113: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t506;
    *(uint8_t*)0x7fff001fef36 = t507;
    *(uint8_t*)0x7fff001fef35 = t508;
    *(uint8_t*)0x7fff001fef34 = t509;
    *(uint8_t*)0x7fff001fef33 = t510;
    *(uint8_t*)0x7fff001fef32 = t511;
    *(uint8_t*)0x7fff001fef31 = t512;
    *(uint64_t*)0x7fff001fef30 = v8025;

    // 0x140fb4125: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v8054;

    // 0x140fb41b5: and r10d, 0x327f9e8b
    *(bytes<0>*)<sym> = t520;

    // 0x140fb41bc: cmp rdi, r8
    *(bytes<0>*)<sym> = t521;

    // 0x140fb41bf: adc edx, 0
    *(bytes<0>*)<sym> = t522;

    // 0x140fb41c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x140fb41c8: sbb edx, r10d
    *(bytes<0>*)<sym> = t524;

    // 0x140fb41cb: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t525;
    *(uint8_t*)0x7fff001fef9e = t526;
    *(uint8_t*)0x7fff001fef9d = t527;
    *(uint8_t*)0x7fff001fef9c = t528;
    *(uint8_t*)0x7fff001fef9b = t529;
    *(uint8_t*)0x7fff001fef9a = t530;
    *(uint8_t*)0x7fff001fef99 = t531;
    *(uint64_t*)0x7fff001fef98 = v8089;

    // 0x140fb41d3: add edx, 0x193fcf45
    *(bytes<0>*)<sym> = t532;

    // 0x140fb4202: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t533;
    *(uint8_t*)0x7fff001fefb6 = t534;
    *(uint8_t*)0x7fff001fefb5 = t535;
    *(uint8_t*)0x7fff001fefb4 = t536;
    *(uint8_t*)0x7fff001fefb3 = t537;
    *(uint8_t*)0x7fff001fefb2 = t538;
    *(uint8_t*)0x7fff001fefb1 = t539;
    *(uint64_t*)0x7fff001fefb0 = v8348;

    // 0x140fb424d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t540;
    *(uint8_t*)0x7fff001fefde = t541;
    *(uint8_t*)0x7fff001fefdd = t542;
    *(uint8_t*)0x7fff001fefdc = t543;
    *(uint8_t*)0x7fff001fefdb = t544;
    *(uint8_t*)0x7fff001fefda = t545;
    *(uint8_t*)0x7fff001fefd9 = t546;
    *(uint64_t*)0x7fff001fefd8 = v8415;

    // 0x14047e88f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x14047e894;

    // 0x14047e89c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x14047e8a0;

    // 0x140025762: push rsi
    *(uint8_t*)0x7fff001feff7 = t547;
    *(uint8_t*)0x7fff001feff6 = t548;
    *(uint8_t*)0x7fff001feff5 = t549;
    *(uint8_t*)0x7fff001feff4 = t550;
    *(uint8_t*)0x7fff001feff3 = t551;
    *(uint8_t*)0x7fff001feff2 = t552;
    *(uint8_t*)0x7fff001feff1 = t553;
    *(uint64_t*)0x7fff001feff0 = v8682;

    // 0x140025763: push rbx
    *(uint8_t*)0x7fff001fefef = t554;
    *(uint8_t*)0x7fff001fefee = t555;
    *(uint8_t*)0x7fff001fefed = t556;
    *(uint8_t*)0x7fff001fefec = t557;
    *(uint8_t*)0x7fff001fefeb = t558;
    *(uint8_t*)0x7fff001fefea = t559;
    *(uint8_t*)0x7fff001fefe9 = t560;
    *(uint64_t*)0x7fff001fefe8 = v8712;

    // 0x1400257d9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x57;
    *(uint64_t*)0x7fff001fefb8 = 0x1400257db;

    // 0x1a250b10d72ea150: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t561;
    *(uint8_t*)0x9910d0a4264aca68 = t561;

    // 0x1a250b10d72ea152: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t562;
    *(uint8_t*)0x9910d0a4264aca68 = t562;

    // 0x1a250b10d72ea154: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t563;
    *(uint8_t*)0x9910d0a4264aca68 = t563;

    // 0x1a250b10d72ea156: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t564;
    *(uint8_t*)0x9910d0a4264aca68 = t564;

    // 0x1a250b10d72ea158: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t565;
    *(uint8_t*)0x9910d0a4264aca68 = t565;

    // 0x1a250b10d72ea15a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t566;
    *(uint8_t*)0x9910d0a4264aca68 = t566;

    // 0x1a250b10d72ea15c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t567;
    *(uint8_t*)0x9910d0a4264aca68 = t567;

    // 0x1a250b10d72ea15e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t568;
    *(uint8_t*)0x9910d0a4264aca68 = t568;

    // 0x1a250b10d72ea160: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t569;
    *(uint8_t*)0x9910d0a4264aca68 = t569;

    // 0x1a250b10d72ea162: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t570;
    *(uint8_t*)0x9910d0a4264aca68 = t570;

    // 0x1a250b10d72ea164: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t571;
    *(uint8_t*)0x9910d0a4264aca68 = t571;

    // 0x1a250b10d72ea166: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t572;
    *(uint8_t*)0x9910d0a4264aca68 = t572;

    // 0x1a250b10d72ea168: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t573;
    *(uint8_t*)0x9910d0a4264aca68 = t573;

    // 0x1a250b10d72ea16a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t574;
    *(uint8_t*)0x9910d0a4264aca68 = t574;

    // 0x1a250b10d72ea16c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t575;
    *(uint8_t*)0x9910d0a4264aca68 = t575;

    // 0x1a250b10d72ea16e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t576;
    *(uint8_t*)0x9910d0a4264aca68 = t576;

    // 0x1a250b10d72ea170: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t577;
    *(uint8_t*)0x9910d0a4264aca68 = t577;

    // 0x1a250b10d72ea172: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t578;
    *(uint8_t*)0x9910d0a4264aca68 = t578;

    // 0x1a250b10d72ea174: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t579;
    *(uint8_t*)0x9910d0a4264aca68 = t579;

    // 0x1a250b10d72ea176: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t580;
    *(uint8_t*)0x9910d0a4264aca68 = t580;

    // 0x1a250b10d72ea178: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t581;
    *(uint8_t*)0x9910d0a4264aca68 = t581;

    // 0x1a250b10d72ea17a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t582;
    *(uint8_t*)0x9910d0a4264aca68 = t582;

    // 0x1a250b10d72ea17c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t583;
    *(uint8_t*)0x9910d0a4264aca68 = t583;

    // 0x1a250b10d72ea17e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t584;
    *(uint8_t*)0x9910d0a4264aca68 = t584;

    // 0x1a250b10d72ea180: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t585;
    *(uint8_t*)0x9910d0a4264aca68 = t585;

    // 0x1a250b10d72ea182: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t586;
    *(uint8_t*)0x9910d0a4264aca68 = t586;

    // 0x1a250b10d72ea184: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t587;
    *(uint8_t*)0x9910d0a4264aca68 = t587;

    // 0x1a250b10d72ea186: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t588;
    *(uint8_t*)0x9910d0a4264aca68 = t588;

    // 0x1a250b10d72ea188: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t589;
    *(uint8_t*)0x9910d0a4264aca68 = t589;

    // 0x1a250b10d72ea18a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t590;
    *(uint8_t*)0x9910d0a4264aca68 = t590;

    // 0x1a250b10d72ea18c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t591;
    *(uint8_t*)0x9910d0a4264aca68 = t591;

    // 0x1a250b10d72ea18e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t592;
    *(uint8_t*)0x9910d0a4264aca68 = t592;

    // 0x1a250b10d72ea190: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t593;
    *(uint8_t*)0x9910d0a4264aca68 = t593;

    // 0x1a250b10d72ea192: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t594;
    *(uint8_t*)0x9910d0a4264aca68 = t594;

    // 0x1a250b10d72ea194: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t595;
    *(uint8_t*)0x9910d0a4264aca68 = t595;

    // 0x1a250b10d72ea196: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t596;
    *(uint8_t*)0x9910d0a4264aca68 = t596;

    // 0x1a250b10d72ea198: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t597;
    *(uint8_t*)0x9910d0a4264aca68 = t597;

    // 0x1a250b10d72ea19a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t598;
    *(uint8_t*)0x9910d0a4264aca68 = t598;

    // 0x1a250b10d72ea19c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t599;
    *(uint8_t*)0x9910d0a4264aca68 = t599;

    // 0x1a250b10d72ea19e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t600;
    *(uint8_t*)0x9910d0a4264aca68 = t600;

    // 0x1a250b10d72ea1a0: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t601;
    *(uint8_t*)0x9910d0a4264aca68 = t601;

    // 0x1a250b10d72ea1a2: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t602;
    *(uint8_t*)0x9910d0a4264aca68 = t602;

    // 0x1a250b10d72ea1a4: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t603;
    *(uint8_t*)0x9910d0a4264aca68 = t603;
```
