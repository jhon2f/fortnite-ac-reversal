# Devirtualized pseudocode — chain driver_14043fb27

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043fb27` |
| seed | `0xb57303879f174bd8` |
| insns_emulated | `3804` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfb6a056462ee4c6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1091 |
| raw mem_writes | 6386 |
| stmts after lifting | 2397 |
| constant-only writes before fold | 1287 |
| constant-only writes after fold  | 1287 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 706 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xfb6a056462ee3840
   rcx = 0x20756befa2153d42
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xfb6a056462ee4c6e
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
   t27 = concat(0xce7813, ((v5291 == 1) ? 0x1 : 0x0))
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
   t95 = (v5884 ^ v5862)
   t96 = (v5911 * v5851)
   t97 = (v5918 ^ v5570)
   t98 = (v5940 - v5555)
   t99 = (v6000 + v5950)
  t100 = (v6256 - v6248)
  t101 = (v6404 - v5555)
  t102 = (v6443 + v6435)
  t103 = (v6248 + v4369)
  t104 = (v6469 + v6461)
  t105 = (v6715 - v6926)
  t106 = (v6954 - v6922)
  t107 = (v6934 * v6980)
  t108 = (v6962 + v6982)
  t109 = (v6964 - v6982)
  t110 = (v6972 - v6982)
  t111 = (v7139 - v7141)
  t112 = (v7157 - v7141)
  t113 = (v7167 + v7191)
  t114 = (v7183 - v7191)
  t115 = (v7203 * v7236)
  t116 = (v7254 + v7195)
  t117 = zext<?>(v7350)
  t118 = zext<?>(v7358)
  t119 = zext<?>(v7371)
  t120 = zext<?>(v7376)
  t121 = zext<?>(v7384)
  t122 = (v7410 >> 0x1d)
  t123 = zext<?>(v7419)
  t124 = zext<?>(v7422)
  t125 = zext<?>(v7430)
  t126 = zext<?>(v7433)
  t127 = concat(0x0, (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7502)
  t129 = zext<?>(v7518)
  t130 = zext<?>(v7527)
  t131 = (v7519 << 0x1d)
  t132 = (v7348 >> 0x3a)
  t133 = concat(0x0, extract<7:0>(v7556))
  t134 = concat(extract<63:8>(v7423), 0x0)
  t135 = concat(extract<63:8>(v7503), (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7675)
  t137 = zext<?>(v7684)
  t138 = concat(extract<63:8>(v7660), ((v7698 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0) & ((v7698 == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, (((((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0) & ((v7698 == 1) ? 0x1 : 0x0)) | (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0)))
  t141 = concat(0x0, ((((((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0) & ((v7698 == 1) ? 0x1 : 0x0)) | (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7556)))
  t142 = concat(0x0, (extract<7:0>(v7556) - ((((((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0) & ((v7698 == 1) ? 0x1 : 0x0)) | (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7556))))
  t143 = (v7542 & v7748)
  t144 = zext<?>(v7758)
  t145 = (v7759 << 0x3a)
  t146 = (v7750 | v7761)
  t147 = (v7819 - v7815)
  t148 = (v7827 * v7835)
  t149 = (v7835 | v7813)
  t150 = (v7855 - v7768)
  t151 = (v7857 * v7848)
  t152 = (v7865 + v7768)
  t153 = (v7959 * v7973)
  t154 = (v7994 + v7980)
  t155 = (v7996 - v7980)
  t156 = (v7837 + v8045)
  t157 = (v8076 * v7848)
  t158 = (v8096 & v8098)
  t159 = (v8100 + v8100)
  t160 = (v8115 + v8098)
  t161 = (v8117 - v8107)
  t162 = (v8165 * v8148)
  t163 = (v8180 & v8178)
  t164 = (v8125 & v8178)
  t165 = (v8196 >> 0x22)
  t166 = (v8098 >> 0x21)
  t167 = zext<?>(v8212)
  t168 = zext<?>(v8228)
  t169 = (v8127 & v8178)
  t170 = zext<?>(v8252)
  t171 = zext<?>(v8272)
  t172 = (v8273 << 0x22)
  t173 = (v8281 | v8237)
  t174 = (v8295 - v8174)
  t175 = (v8317 - v8174)
  t176 = (v8368 - v8366)
  t177 = (v8378 + v8370)
  t178 = (v8366 + v4369)
  t179 = (v8404 + v8402)
  t180 = (v8463 * v8172)
  t181 = (v8453 - v8471)
  t182 = (v8483 + v8475)
  t183 = (v8505 + v8497)
  t184 = (v8527 + v8519)
  t185 = (v8541 + v8445)
  t186 = (v8569 + v8471)
  t187 = (v8617 + v8609)
  t188 = (v8619 + v6483)
  t189 = (v8803 * v8801)
  t190 = (v8809 >> 0x20)
  t191 = (v8818 >> 0x3c)
  t192 = (v8811 >> (zext<64>(extract<7:0>(v8820)) & 0x3f))
  t193 = (v8827 ^ v8805)
  t194 = (v8834 * v8801)
  t195 = (v8841 ^ v8717)
  t196 = (v8865 * v8845)
  t197 = (v8871 ^ v8717)
  t198 = (v8873 ^ v8867)
  t199 = (v8845 * v8799)
  t200 = (v8891 - v8887)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v4382)
  t286 = extract<55:48>(v4382)
  t287 = extract<47:40>(v4382)
  t288 = extract<39:32>(v4382)
  t289 = extract<31:24>(v4382)
  t290 = extract<23:16>(v4382)
  t291 = extract<15:8>(v4382)
  t292 = extract<63:56>(v4395)
  t293 = extract<55:48>(v4395)
  t294 = extract<47:40>(v4395)
  t295 = extract<39:32>(v4395)
  t296 = extract<31:24>(v4395)
  t297 = extract<23:16>(v4395)
  t298 = extract<15:8>(v4395)
  t299 = extract<63:56>(v4423)
  t300 = extract<55:48>(v4423)
  t301 = extract<47:40>(v4423)
  t302 = extract<39:32>(v4423)
  t303 = extract<31:24>(v4423)
  t304 = extract<23:16>(v4423)
  t305 = extract<15:8>(v4423)
  t306 = extract<63:56>(v4436)
  t307 = extract<55:48>(v4436)
  t308 = extract<47:40>(v4436)
  t309 = extract<39:32>(v4436)
  t310 = extract<31:24>(v4436)
  t311 = extract<23:16>(v4436)
  t312 = extract<15:8>(v4436)
  t313 = extract<63:56>(v4449)
  t314 = extract<55:48>(v4449)
  t315 = extract<47:40>(v4449)
  t316 = extract<39:32>(v4449)
  t317 = extract<31:24>(v4449)
  t318 = extract<23:16>(v4449)
  t319 = extract<15:8>(v4449)
  t320 = extract<63:56>(v4462)
  t321 = extract<55:48>(v4462)
  t322 = extract<47:40>(v4462)
  t323 = extract<39:32>(v4462)
  t324 = extract<31:24>(v4462)
  t325 = extract<23:16>(v4462)
  t326 = extract<15:8>(v4462)
  t327 = extract<63:56>(v4475)
  t328 = extract<55:48>(v4475)
  t329 = extract<47:40>(v4475)
  t330 = extract<39:32>(v4475)
  t331 = extract<31:24>(v4475)
  t332 = extract<23:16>(v4475)
  t333 = extract<15:8>(v4475)
  t334 = extract<63:56>(v4488)
  t335 = extract<55:48>(v4488)
  t336 = extract<47:40>(v4488)
  t337 = extract<39:32>(v4488)
  t338 = extract<31:24>(v4488)
  t339 = extract<23:16>(v4488)
  t340 = extract<15:8>(v4488)
  t341 = extract<63:56>(v4503)
  t342 = extract<55:48>(v4503)
  t343 = extract<47:40>(v4503)
  t344 = extract<39:32>(v4503)
  t345 = extract<31:24>(v4503)
  t346 = extract<23:16>(v4503)
  t347 = extract<15:8>(v4503)
  t348 = extract<63:56>(v5155)
  t349 = extract<55:48>(v5155)
  t350 = extract<47:40>(v5155)
  t351 = extract<39:32>(v5155)
  t352 = extract<31:24>(v5155)
  t353 = extract<23:16>(v5155)
  t354 = extract<15:8>(v5155)
  t355 = (v5366 - v5373)
  t356 = (0x1 & ((v5291 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v5387)
  t358 = (extract<31:0>(v5385) & v5388)
  t359 = extract<63:56>(v5392)
  t360 = extract<55:48>(v5392)
  t361 = extract<47:40>(v5392)
  t362 = extract<39:32>(v5392)
  t363 = extract<31:24>(v5391)
  t364 = extract<23:16>(v5391)
  t365 = extract<15:8>(v5391)
  t366 = extract<63:56>(v5463)
  t367 = extract<55:48>(v5463)
  t368 = extract<47:40>(v5463)
  t369 = extract<39:32>(v5463)
  t370 = extract<31:24>(v5463)
  t371 = extract<23:16>(v5463)
  t372 = extract<15:8>(v5463)
  t373 = extract<63:56>(v4421)
  t374 = extract<55:48>(v4421)
  t375 = extract<47:40>(v4421)
  t376 = extract<39:32>(v4421)
  t377 = extract<31:24>(v4421)
  t378 = extract<23:16>(v4421)
  t379 = extract<15:8>(v4421)
  t380 = extract<63:56>(v5922)
  t381 = extract<55:48>(v5922)
  t382 = extract<47:40>(v5922)
  t383 = extract<39:32>(v5922)
  t384 = extract<31:24>(v5922)
  t385 = extract<23:16>(v5922)
  t386 = extract<15:8>(v5922)
  t387 = extract<63:56>(v6483)
  t388 = extract<55:48>(v6483)
  t389 = extract<47:40>(v6483)
  t390 = extract<39:32>(v6483)
  t391 = extract<31:24>(v6483)
  t392 = extract<23:16>(v6483)
  t393 = extract<15:8>(v6483)
  t394 = extract<63:56>(v7082)
  t395 = extract<55:48>(v7082)
  t396 = extract<47:40>(v7082)
  t397 = extract<39:32>(v7082)
  t398 = extract<31:24>(v7082)
  t399 = extract<23:16>(v7082)
  t400 = extract<15:8>(v7082)
  t401 = extract<63:56>(v7236)
  t402 = extract<55:48>(v7236)
  t403 = extract<47:40>(v7236)
  t404 = extract<39:32>(v7236)
  t405 = extract<63:56>(v7325)
  t406 = extract<55:48>(v7325)
  t407 = extract<47:40>(v7325)
  t408 = extract<39:32>(v7325)
  t409 = extract<31:24>(v7325)
  t410 = extract<23:16>(v7325)
  t411 = extract<15:8>(v7325)
  t412 = extract<31:0>(v7348)
  t413 = (v7371 & 0x1fffffff)
  t414 = (v7358 & 0x1fffffff)
  t415 = extract<31:0>(v7412)
  t416 = (v7419 & 0x1fffffff)
  t417 = -(v7384)
  t418 = (v7430 & 0x1fffffff)
  t419 = -(extract<31:0>(v7473))
  t420 = (0x1fffffff & v7518)
  t421 = (v7527 - v7502)
  t422 = extract<63:56>(v7623)
  t423 = extract<55:48>(v7623)
  t424 = extract<47:40>(v7623)
  t425 = extract<39:32>(v7623)
  t426 = extract<31:24>(v7623)
  t427 = extract<23:16>(v7623)
  t428 = extract<15:8>(v7623)
  t429 = extract<63:56>(v7636)
  t430 = extract<55:48>(v7636)
  t431 = extract<47:40>(v7636)
  t432 = extract<39:32>(v7636)
  t433 = extract<31:24>(v7636)
  t434 = extract<23:16>(v7636)
  t435 = extract<15:8>(v7636)
  t436 = extract<63:56>(v7258)
  t437 = extract<55:48>(v7258)
  t438 = extract<47:40>(v7258)
  t439 = extract<39:32>(v7258)
  t440 = extract<31:24>(v7258)
  t441 = extract<23:16>(v7258)
  t442 = extract<15:8>(v7258)
  t443 = extract<63:56>(v7660)
  t444 = extract<55:48>(v7660)
  t445 = extract<47:40>(v7660)
  t446 = extract<39:32>(v7660)
  t447 = extract<31:24>(v7660)
  t448 = extract<23:16>(v7660)
  t449 = extract<15:8>(v7660)
  t450 = (v7433 + extract<31:0>(v7473))
  t451 = -(v7675)
  t452 = (v7684 & 0x1fffffff)
  t453 = (extract<7:0>(v7556) - ((((((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0) & ((v7698 == 1) ? 0x1 : 0x0)) | (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7556)))
  t454 = zext<?>(v7757)
  t455 = extract<63:56>(v7869)
  t456 = extract<55:48>(v7869)
  t457 = extract<47:40>(v7869)
  t458 = extract<39:32>(v7869)
  t459 = extract<31:24>(v7869)
  t460 = extract<23:16>(v7869)
  t461 = extract<15:8>(v7869)
  t462 = extract<63:56>(v8024)
  t463 = extract<55:48>(v8024)
  t464 = extract<47:40>(v8024)
  t465 = extract<39:32>(v8024)
  t466 = extract<31:24>(v8024)
  t467 = extract<23:16>(v8024)
  t468 = extract<15:8>(v8024)
  t469 = extract<63:56>(v8053)
  t470 = extract<55:48>(v8053)
  t471 = extract<47:40>(v8053)
  t472 = extract<39:32>(v8053)
  t473 = extract<31:24>(v8053)
  t474 = extract<23:16>(v8053)
  t475 = extract<15:8>(v8053)
  t476 = (extract<31:0>(v8205) & 0x327f9e8b)
  t477 = (v8189 - v8182)
  t478 = (extract<31:0>(v8198) + zext<?>(v8222))
  t479 = (v8189 - v8237)
  t480 = (v8228 - (v8212 + zext<?>(v8246)))
  t481 = extract<63:56>(v8088)
  t482 = extract<55:48>(v8088)
  t483 = extract<47:40>(v8088)
  t484 = extract<39:32>(v8088)
  t485 = extract<31:24>(v8088)
  t486 = extract<23:16>(v8088)
  t487 = extract<15:8>(v8088)
  t488 = (v8252 + 0x193fcf45)
  t489 = extract<63:56>(v8347)
  t490 = extract<55:48>(v8347)
  t491 = extract<47:40>(v8347)
  t492 = extract<39:32>(v8347)
  t493 = extract<31:24>(v8347)
  t494 = extract<23:16>(v8347)
  t495 = extract<15:8>(v8347)
  t496 = extract<63:56>(v8414)
  t497 = extract<55:48>(v8414)
  t498 = extract<47:40>(v8414)
  t499 = extract<39:32>(v8414)
  t500 = extract<31:24>(v8414)
  t501 = extract<23:16>(v8414)
  t502 = extract<15:8>(v8414)
  t503 = extract<63:56>(v8673)
  t504 = extract<55:48>(v8673)
  t505 = extract<47:40>(v8673)
  t506 = extract<39:32>(v8673)
  t507 = extract<31:24>(v8673)
  t508 = extract<23:16>(v8673)
  t509 = extract<15:8>(v8673)
  t510 = extract<63:56>(v8681)
  t511 = extract<55:48>(v8681)
  t512 = extract<47:40>(v8681)
  t513 = extract<39:32>(v8681)
  t514 = extract<31:24>(v8681)
  t515 = extract<23:16>(v8681)
  t516 = extract<15:8>(v8681)
  t517 = extract<63:56>(v8713)
  t518 = extract<55:48>(v8713)
  t519 = extract<47:40>(v8713)
  t520 = extract<39:32>(v8713)
  t521 = extract<31:24>(v8713)
  t522 = extract<23:16>(v8713)
  t523 = extract<15:8>(v8713)
  t524 = extract<63:56>(v8711)
  t525 = extract<55:48>(v8711)
  t526 = extract<47:40>(v8711)
  t527 = extract<39:32>(v8711)
  t528 = extract<31:24>(v8711)
  t529 = extract<23:16>(v8711)
  t530 = extract<15:8>(v8711)
  t531 = extract<63:56>(v8797)
  t532 = extract<55:48>(v8797)
  t533 = extract<47:40>(v8797)
  t534 = extract<39:32>(v8797)
  t535 = extract<31:24>(v8797)
  t536 = extract<23:16>(v8797)
  t537 = extract<15:8>(v8797)
  t538 = extract<7:0>(v8893)
  t539 = (0x2 * extract<7:0>(v8893))
  t540 = (0x3 * extract<7:0>(v8893))
  t541 = (0x4 * extract<7:0>(v8893))
  t542 = (0x5 * extract<7:0>(v8893))
  t543 = (0x6 * extract<7:0>(v8893))
  t544 = (0x7 * extract<7:0>(v8893))
  t545 = (0x8 * extract<7:0>(v8893))
  t546 = (0x9 * extract<7:0>(v8893))
  t547 = (0xa * extract<7:0>(v8893))
  t548 = (0xb * extract<7:0>(v8893))
  t549 = (0xc * extract<7:0>(v8893))
  t550 = (0xd * extract<7:0>(v8893))
  t551 = (0xe * extract<7:0>(v8893))
  t552 = (0xf * extract<7:0>(v8893))
  t553 = (0x10 * extract<7:0>(v8893))
  t554 = (0x11 * extract<7:0>(v8893))
  t555 = (0x12 * extract<7:0>(v8893))
  t556 = (0x13 * extract<7:0>(v8893))
  t557 = (0x14 * extract<7:0>(v8893))
  t558 = (0x15 * extract<7:0>(v8893))
  t559 = (0x16 * extract<7:0>(v8893))
  t560 = (0x17 * extract<7:0>(v8893))
  t561 = (0x18 * extract<7:0>(v8893))
  t562 = (0x19 * extract<7:0>(v8893))
  t563 = (0x1a * extract<7:0>(v8893))
  t564 = (0x1b * extract<7:0>(v8893))
  t565 = (0x1c * extract<7:0>(v8893))
  t566 = (0x1d * extract<7:0>(v8893))
  t567 = (0x1e * extract<7:0>(v8893))
  t568 = (0x1f * extract<7:0>(v8893))
  t569 = (0x20 * extract<7:0>(v8893))
  t570 = (0x21 * extract<7:0>(v8893))
  t571 = (0x22 * extract<7:0>(v8893))
  t572 = (0x23 * extract<7:0>(v8893))
  t573 = (0x24 * extract<7:0>(v8893))
  t574 = (0x25 * extract<7:0>(v8893))
  t575 = (0x26 * extract<7:0>(v8893))
  t576 = (0x27 * extract<7:0>(v8893))
  t577 = (0x28 * extract<7:0>(v8893))
  t578 = (0x29 * extract<7:0>(v8893))
  t579 = (0x2a * extract<7:0>(v8893))
  t580 = (0x2b * extract<7:0>(v8893))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141358b52: mov rax, qword ptr [r12]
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

    // 0x140fb33dc: add r10, rcx
    r10 = v3709;

    // 0x140fb3411: imul rdx, r8
    rdx = v3768;

    // 0x140fb3428: mov rsi, rdx
    rsi = v3791;

    // 0x140fb3452: mov rdi, rdx
    rdi = v3860;

    // 0x140fb3469: sub rax, rcx
    rax = v3884;

    // 0x140fb347c: add rsi, rcx
    rsi = v3910;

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

    // 0x140fb36a3: add rsi, r9
    rsi = v4588;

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

    // 0x140fb3af8: mov rdi, r9
    rdi = v5891;

    // 0x140fb3b02: xor r10, r8
    r10 = t95;

    // 0x140fb3b05: imul r10, rdx
    r10 = t96;

    // 0x140fb3b09: xor r10, rax
    r10 = t97;

    // 0x140fb3b13: mov rax, r10
    rax = v5922;

    // 0x140fb3b16: sub rax, r14
    rax = t98;

    // 0x140fb3b19: sub rax, rsi
    rax = v5942;

    // 0x140fb3b26: mov r11, qword ptr [rbp - 0x10]
    r11 = v4408;

    // 0x140fb3b2a: mov r10, r11
    r10 = v5960;

    // 0x140fb3b34: mov rcx, r10
    rcx = v5971;

    // 0x140fb3b3b: mov r8, r10
    r8 = v5971;

    // 0x140fb3b4f: add rdx, rax
    rdx = t99;

    // 0x140fb3b63: mov r10, r11
    r10 = v5960;

    // 0x140fb3b6d: mov rcx, r10
    rcx = v6032;

    // 0x140fb3b74: mov rax, r10
    rax = v6032;

    // 0x140fb3b92: mov r10, r11
    r10 = v5960;

    // 0x140fb3b9c: mov rcx, r10
    rcx = v6090;

    // 0x140fb3ba3: mov rbx, r10
    rbx = v6090;

    // 0x140fb3bde: mov r9, r11
    r9 = v5960;

    // 0x140fb3be1: mov r13, r11
    r13 = v5960;

    // 0x140fb3beb: mov rcx, r9
    rcx = v6175;

    // 0x140fb3bf2: mov rbx, r9
    rbx = v6175;

    // 0x140fb3c17: mov r11, r15
    r11 = v4634;

    // 0x140fb3c24: add r8, r14
    r8 = v5555;

    // 0x140fb3c31: sub r9, r8
    r9 = t100;

    // 0x140fb3c4e: mov r10, qword ptr [rbp - 0x30]
    r10 = v3502;

    // 0x140fb3c67: mov r10, qword ptr [rbp - 0x28]
    r10 = v3721;

    // 0x140fb3c79: mov r10, rbx
    r10 = v6331;

    // 0x140fb3c86: mov r12, r13
    r12 = v6166;

    // 0x140fb3c90: mov rcx, r12
    rcx = v6346;

    // 0x140fb3c97: mov r13, r12
    r13 = v6346;

    // 0x140fb3cb2: sub r13, r14
    r13 = t101;

    // 0x140fb3cb5: sub r13, rsi
    r13 = v6411;

    // 0x140fb3cb8: sub r13, rdx
    r13 = v6419;

    // 0x140fb3cbb: sub r13, r9
    r13 = v6427;

    // 0x140fb3cc8: add rax, r13
    rax = t102;

    // 0x140fb3ccb: add r8, qword ptr [rbp - 0xa0]
    r8 = t103;

    // 0x140fb3cd2: add r8, r9
    r8 = v6453;

    // 0x140fb3cdf: add rcx, r8
    rcx = t104;

    // 0x140fb3ce6: add rcx, rax
    rcx = v6471;

    // 0x140fb3cf2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x140fb3cf6: mov rdx, rsi
    rdx = v6504;

    // 0x140fb3cfc: mov rcx, rsi
    rcx = v6504;

    // 0x140fb3cff: mov r11, rsi
    r11 = v6504;

    // 0x140fb3d10: mov rax, rdi
    rax = v6533;

    // 0x140fb3d1e: mov r13, rsi
    r13 = v6546;

    // 0x140fb3d2c: add r13, r14
    r13 = v6559;

    // 0x140fb3d2f: mov r8, r13
    r8 = v6563;

    // 0x140fb3d32: add r13, rax
    r13 = v6539;

    // 0x140fb3d3f: add r12, r12
    r12 = v6583;

    // 0x140fb3d4c: add r9, r13
    r9 = v6598;

    // 0x140fb3d4f: mov r10, r9
    r10 = v6600;

    // 0x140fb3d52: sub r9, r12
    r9 = v6600;

    // 0x140fb3d5b: mov r12, r11
    r12 = v6517;

    // 0x140fb3d7c: mov rax, qword ptr [rbp - 0x48]
    rax = v3225;

    // 0x140fb3d88: mov rdx, r15
    rdx = v6301;

    // 0x140fb3d94: mov r11, qword ptr [rbp - 0x58]
    r11 = v4382;

    // 0x140fb3d98: sub r11, rdx
    r11 = v6713;

    // 0x140fb3d9b: mov r15, qword ptr [rbp - 0x38]
    r15 = v5062;

    // 0x140fb3d9f: mov rcx, r15
    rcx = v6723;

    // 0x140fb3da6: add rdx, rcx
    rdx = v6727;

    // 0x140fb3dc9: mov rsi, r12
    rsi = v6748;

    // 0x140fb3e0b: sub r9, rdx
    r9 = v6866;

    // 0x140fb3e11: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5254;

    // 0x140fb3e15: imul r9, rdi
    r9 = v6912;

    // 0x140fb3e19: add rcx, r9
    rcx = v6922;

    // 0x140fb3e1c: sub r11, rcx
    r11 = t105;

    // 0x140fb3e1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4408;

    // 0x140fb3e23: sub rcx, rdx
    rcx = v6942;

    // 0x140fb3e26: mov r8, qword ptr [rbp - 0x78]
    r8 = v4462;

    // 0x140fb3e2a: sub r8, rdx
    r8 = v6952;

    // 0x140fb3e2d: lea rax, [rdx + r9]
    rax = v6922;

    // 0x140fb3e34: sub r8, r9
    r8 = t106;

    // 0x140fb3e37: mov r10, qword ptr [rbp - 0x40]
    r10 = v5392;

    // 0x140fb3e3b: imul r11, r10
    r11 = t107;

    // 0x140fb3e3f: add rax, r11
    rax = t108;

    // 0x140fb3e42: sub rcx, r11
    rcx = t109;

    // 0x140fb3e45: sub r8, r11
    r8 = t110;

    // 0x140fb3e48: mov r9, qword ptr [rbp - 0x88]
    r9 = v5891;

    // 0x140fb3e4f: mov rdx, r9
    rdx = v7010;

    // 0x140fb3e52: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5816;

    // 0x140fb3e59: or rdx, rsi
    rdx = v7014;

    // 0x140fb3e64: add rax, rcx
    rax = v6986;

    // 0x140fb3e67: sub r8, rcx
    r8 = v7002;

    // 0x140fb3e6a: mov r11, qword ptr [rbp - 0x30]
    r11 = v6375;

    // 0x140fb3e6e: mov rcx, r11
    rcx = v7054;

    // 0x140fb3e71: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6266;

    // 0x140fb3e75: or rcx, rbx
    rcx = v7058;

    // 0x140fb3e80: add r8, rax
    r8 = v7038;

    // 0x140fb3eaa: mov r8, qword ptr [rbp - 0x60]
    r8 = v4395;

    // 0x140fb3eae: mov rax, qword ptr [rbp - 0xd8]
    rax = v4475;

    // 0x140fb3eb5: sub r8, rax
    r8 = t111;

    // 0x140fb3eb8: mov rcx, r15
    rcx = v6723;

    // 0x140fb3ebf: mov rdx, r14
    rdx = v7120;

    // 0x140fb3ec2: sub rdx, rax
    rdx = t112;

    // 0x140fb3ec5: add rax, rcx
    rax = v7141;

    // 0x140fb3ec8: sub rdx, rcx
    rdx = v7159;

    // 0x140fb3ecb: sub r8, rcx
    r8 = v7143;

    // 0x140fb3ece: imul rdx, rdi
    rdx = v7175;

    // 0x140fb3ed2: add rax, rdx
    rax = t113;

    // 0x140fb3ed5: sub r8, rdx
    r8 = t114;

    // 0x140fb3ed8: mov rdi, rbx
    rdi = v7058;

    // 0x140fb3edb: or rdi, rsi
    rdi = v7014;

    // 0x140fb3ede: mov rcx, r9
    rcx = v7010;

    // 0x140fb3ee1: or rcx, r11
    rcx = v7054;

    // 0x140fb3ee4: or rdi, r10
    rdi = v6980;

    // 0x140fb3ee7: or rdi, rcx
    rdi = v7229;

    // 0x140fb3eee: imul r8, rdi
    r8 = t115;

    // 0x140fb3ef2: add r8, rax
    r8 = t116;

    // 0x140fb3f00: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3643;

    // 0x140fb3f04: or rsi, rax
    rsi = v7286;

    // 0x140fb3f07: or rsi, rbx
    rsi = v7288;

    // 0x140fb3f0a: or rsi, rcx
    rsi = v7295;

    // 0x140fb3f10: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4421;

    // 0x140fb3f17: sub rcx, rax
    rcx = v7311;

    // 0x140fb3f1a: imul rsi, rcx
    rsi = v7313;

    // 0x140fb3f1e: add rsi, rax
    rsi = v7321;

    // 0x140fb3f25: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6301;

    // 0x140fb3f2e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4449;

    // 0x140fb3f35: or eax, edx
    rax = t117;

    // 0x140fb3f37: lea ebx, [rsi + rdx]
    rbx = t118;

    // 0x140fb3f3a: mov r10d, ebx
    r10 = t118;

    // 0x140fb3f3f: mov eax, edx
    rax = t119;

    // 0x140fb3f46: and eax, ecx
    rax = t120;

    // 0x140fb3f48: and r10d, ecx
    r10 = t121;

    // 0x140fb3f53: mov r9, rsi
    r9 = v7344;

    // 0x140fb3f5a: mov r13, rdx
    r13 = v7348;

    // 0x140fb3f5d: shr r13, 0x1d
    r13 = t122;

    // 0x140fb3f61: mov ecx, r13d
    rcx = t123;

    // 0x140fb3f64: and ecx, r11d
    rcx = t124;

    // 0x140fb3f67: lea r12d, [r9 + r13]
    r12 = t125;

    // 0x140fb3f6b: or r13d, r9d
    r13 = t126;

    // 0x140fb3f7d: seta r14b
    r14 = t127;

    // 0x140fb3f8b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3930;

    // 0x140fb3f92: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4640;

    // 0x140fb3f9d: add r12d, edi
    r12 = t125;

    // 0x140fb3fa0: mov eax, r12d
    rax = t125;

    // 0x140fb3fa3: and eax, r11d
    rax = t128;

    // 0x140fb3fa9: sub r12d, r14d
    r12 = t129;

    // 0x140fb3fac: and r11d, r12d
    r11 = t130;

    // 0x140fb3faf: shl r12, 0x1d
    r12 = t131;

    // 0x140fb3fb3: or rbx, r12
    rbx = v7535;

    // 0x140fb3fba: shr rdx, 0x3a
    rdx = t132;

    // 0x140fb3fc1: or r12b, dl
    r12 = t133;

    // 0x140fb3fc6: seta cl
    rcx = t134;

    // 0x140fb3fe0: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x140fb3fe7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6483;

    // 0x140fb3fee: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7082;

    // 0x140fb3ffa: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7325;

    // 0x140fb4002: seta al
    rax = t135;

    // 0x140fb4005: add r13d, r14d
    r13 = t136;

    // 0x140fb4008: neg r13d
    r13 = t137;

    // 0x140fb4012: sete cl
    rcx = t138;

    // 0x140fb4015: add sil, dl
    rsi = t133;

    // 0x140fb4018: add sil, dil
    rsi = t133;

    // 0x140fb401b: and r14b, cl
    r14 = t139;

    // 0x140fb401e: or r14b, al
    r14 = t140;

    // 0x140fb4021: add r14b, r12b
    r14 = t141;

    // 0x140fb4024: sub sil, r14b
    rsi = t142;

    // 0x140fb4031: and rbx, rax
    rbx = t143;

    // 0x140fb4034: movzx eax, sil
    rax = t144;

    // 0x140fb4038: shl rax, 0x3a
    rax = t145;

    // 0x140fb403c: or rbx, rax
    rbx = t146;

    // 0x140fb403f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4488;

    // 0x140fb4046: mov r15, qword ptr [rbp - 0x100]
    r15 = v4705;

    // 0x140fb404d: sub rsi, r15
    rsi = v7775;

    // 0x140fb4050: mov r11, qword ptr [rbp - 0x38]
    r11 = v5062;

    // 0x140fb4054: mov rdi, r11
    rdi = v7787;

    // 0x140fb405b: mov r13, qword ptr [rbp - 0x50]
    r13 = v7120;

    // 0x140fb405f: sub r13, r15
    r13 = v7795;

    // 0x140fb4062: sub r13, rdi
    r13 = v7797;

    // 0x140fb4065: mov r8, qword ptr [rbp - 0x18]
    r8 = v5254;

    // 0x140fb4069: imul r13, r8
    r13 = v7805;

    // 0x140fb406d: sub rsi, rdi
    rsi = v7779;

    // 0x140fb4070: sub rsi, r13
    rsi = t147;

    // 0x140fb4073: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7236;

    // 0x140fb4077: imul rsi, rcx
    rsi = t148;

    // 0x140fb407b: or rcx, r8
    rcx = t149;

    // 0x140fb407e: or rcx, r11
    rcx = v7841;

    // 0x140fb4081: mov rax, qword ptr [rbp - 0x120]
    rax = v4436;

    // 0x140fb4088: sub rax, rbx
    rax = t150;

    // 0x140fb408b: imul rax, rcx
    rax = t151;

    // 0x140fb408f: add rax, rbx
    rax = t152;

    // 0x140fb4092: mov r12, r9
    r12 = v7621;

    // 0x140fb40aa: mov r10, qword ptr [rbp - 0x70]
    r10 = v2792;

    // 0x140fb40ae: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3334;

    // 0x140fb40b8: mov rdx, r10
    rdx = v7903;

    // 0x140fb40bf: mov r14, r11
    r14 = v7787;

    // 0x140fb40c2: add r9, rdx
    r9 = v7901;

    // 0x140fb40c8: mov r11, r9
    r11 = v7919;

    // 0x140fb40d8: imul r9, r8
    r9 = v7939;

    // 0x140fb40dc: add rdx, r9
    rdx = v7947;

    // 0x140fb40e2: mov r8, qword ptr [rbp - 0x40]
    r8 = v5392;

    // 0x140fb40e6: mov rax, r8
    rax = v7967;

    // 0x140fb40e9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7016;

    // 0x140fb40ed: or rax, rbx
    rax = v7969;

    // 0x140fb40f0: imul r10, rax
    r10 = t153;

    // 0x140fb40f4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4570;

    // 0x140fb4105: add rax, r10
    rax = t154;

    // 0x140fb4108: sub rdx, r10
    rdx = t155;

    // 0x140fb4110: add rdx, rax
    rdx = v8004;

    // 0x140fb411f: add rax, r13
    rax = v7815;

    // 0x140fb4122: add rsi, rax
    rsi = t156;

    // 0x140fb412d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5155;

    // 0x140fb4134: mov rax, qword ptr [rbp - 0x128]
    rax = v4520;

    // 0x140fb413b: sub r11, rax
    r11 = v8072;

    // 0x140fb413e: imul r11, rcx
    r11 = t157;

    // 0x140fb4142: add r11, rax
    r11 = v8084;

    // 0x140fb414f: mov r10, qword ptr [rbp - 0x130]
    r10 = v4423;

    // 0x140fb4156: and rax, r10
    rax = t158;

    // 0x140fb4159: add rax, rax
    rax = t159;

    // 0x140fb4166: add rcx, r10
    rcx = t160;

    // 0x140fb4169: mov rdi, rcx
    rdi = v8117;

    // 0x140fb416c: sub rcx, rax
    rcx = t161;

    // 0x140fb416f: mov rax, qword ptr [rbp - 0x68]
    rax = v7266;

    // 0x140fb4176: mov r9, qword ptr [rbp - 0x138]
    r9 = v4503;

    // 0x140fb417d: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6318;

    // 0x140fb4184: sub r9, r13
    r9 = v8144;

    // 0x140fb418d: or eax, r8d
    rax = t39;

    // 0x140fb4190: mov r15, r8
    r15 = v7967;

    // 0x140fb4193: imul rax, r9
    rax = t162;

    // 0x140fb41a1: mov r8, r10
    r8 = v8098;

    // 0x140fb41a4: and r8, rsi
    r8 = t163;

    // 0x140fb41a7: and rdi, rsi
    rdi = t164;

    // 0x140fb41aa: mov rdx, r10
    rdx = v8098;

    // 0x140fb41ad: shr rdx, 0x22
    rdx = t165;

    // 0x140fb41b1: shr r10, 0x21
    r10 = t166;

    // 0x140fb41b5: and r10d, 0x327f9e8b
    r10 = t167;

    // 0x140fb41bf: adc edx, 0
    rdx = t168;

    // 0x140fb41c2: and rcx, rsi
    rcx = t169;

    // 0x140fb41c8: sbb edx, r10d
    rdx = t170;

    // 0x140fb41d3: add edx, 0x193fcf45
    rdx = t171;

    // 0x140fb41d9: shl rdx, 0x22
    rdx = t172;

    // 0x140fb41dd: or rdx, rcx
    rdx = t173;

    // 0x140fb41e0: sub rdx, r13
    rdx = v8288;

    // 0x140fb41e3: sub rdx, rax
    rdx = t174;

    // 0x140fb41ea: lea rcx, [rax + r13]
    rcx = v8174;

    // 0x140fb41ee: mov rsi, r9
    rsi = v8148;

    // 0x140fb41f1: sub rsi, rax
    rsi = t175;

    // 0x140fb41f4: add rcx, rdx
    rcx = v8315;

    // 0x140fb41f7: sub rsi, rdx
    rsi = v8319;

    // 0x140fb41ff: add rsi, rcx
    rsi = v8327;

    // 0x140fb420a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5463;

    // 0x140fb4211: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5922;

    // 0x140fb4218: sub rdx, rcx
    rdx = t176;

    // 0x140fb4225: add rax, rdx
    rax = t177;

    // 0x140fb4228: mov r10, qword ptr [rbp - 0x88]
    r10 = v5891;

    // 0x140fb4233: add rcx, qword ptr [rbp - 0xa0]
    rcx = t178;

    // 0x140fb423a: mov rdx, rcx
    rdx = v8394;

    // 0x140fb4247: add rcx, rdx
    rcx = t179;

    // 0x140fb424a: add rcx, rax
    rcx = v8406;

    // 0x140fb427b: lea rdx, [rcx + rdi]
    rdx = v8445;

    // 0x140fb427f: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8447;

    // 0x140fb4294: imul rsi, r15
    rsi = t180;

    // 0x140fb4298: sub rcx, rsi
    rcx = t181;

    // 0x140fb42a5: add r8, rcx
    r8 = t182;

    // 0x140fb42b0: sub rcx, r8
    rcx = v8475;

    // 0x140fb42bd: add r9, rcx
    r9 = t183;

    // 0x140fb42c4: sub rcx, r9
    rcx = v8497;

    // 0x140fb42d1: add r10, rcx
    r10 = t184;

    // 0x140fb42d9: sub rcx, r10
    rcx = v8519;

    // 0x140fb42dc: add rcx, rdi
    rcx = t185;

    // 0x140fb42e4: add rax, qword ptr [rbp - 0xb0]
    rax = v3426;

    // 0x140fb42ee: add rax, rsi
    rax = t186;

    // 0x140fb42f1: add rax, r8
    rax = v8577;

    // 0x140fb42f4: add rax, r9
    rax = v8585;

    // 0x140fb42f7: add rax, r10
    rax = v8593;

    // 0x140fb42fa: add rax, rcx
    rax = v8601;

    // 0x140fb4307: add rcx, rax
    rcx = t187;

    // 0x140fb430a: add rcx, qword ptr [rbp - 0x28]
    rcx = t188;

    // 0x140fb4315: pop rbp
    rbp = v2057;

    // 0x14040a280: mov rsp, r12
    rsp = v7877;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7636;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7258;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7660;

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
    r9 = v7869;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8024;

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
    rbx = v8053;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8088;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8347;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v8667;

    // 0x14008fa98: mov rax, rcx
    rax = v8661;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v8717;

    // 0x14008fab2: imul r10, r9
    r10 = t189;

    // 0x14008fab6: mov rbx, r10
    rbx = v8805;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t190;

    // 0x14008fabd: mov rcx, r10
    rcx = v8805;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t191;

    // 0x14008fac4: shr rbx, cl
    rbx = t192;

    // 0x14008fac7: xor rbx, r10
    rbx = t193;

    // 0x14008faca: imul rbx, r9
    rbx = t194;

    // 0x14008face: xor rbx, rdx
    rbx = t195;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t196;

    // 0x14008faf5: xor rdi, rdx
    rdi = t197;

    // 0x14008faf8: xor rdi, rax
    rdi = t198;

    // 0x14008fafb: imul rbx, r8
    rbx = t199;

    // 0x14008fb06: sub rax, rbx
    rax = t200;

    // 0x14008fb09: mov rcx, rdi
    rcx = v8880;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x14043fb3e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141358b63: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141358b74: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fb3123: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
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
    *(bytes<0>*)<sym> = 0x7e2850c39431bf1;

    // 0x140fb32b8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140fb32c9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7e2850c39431bf2;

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
    *(bytes<0>*)<sym> = 0xe378dd2be68a70ed;

    // 0x140fb33a7: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3643;

    // 0x140fb33b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe378dd2be68a70ee;

    // 0x140fb33df: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3721;

    // 0x140fb340d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3383;

    // 0x140fb343c: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3673;

    // 0x140fb344c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9337438231732dac;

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
    *(uint8_t*)0x7fff001fedef = 0x73;
    *(uint8_t*)0x7fff001fedee = 0xc1;
    *(uint8_t*)0x7fff001feded = 0x3d;
    *(uint8_t*)0x7fff001fedec = 0xc5;
    *(uint8_t*)0x7fff001fedeb = 0xce;
    *(uint8_t*)0x7fff001fedea = 0x78;
    *(uint8_t*)0x7fff001fede9 = 0x13;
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
    *(uint8_t*)0x7fff001feddf = t285;
    *(uint8_t*)0x7fff001fedde = t286;
    *(uint8_t*)0x7fff001feddd = t287;
    *(uint8_t*)0x7fff001feddc = t288;
    *(uint8_t*)0x7fff001feddb = t289;
    *(uint8_t*)0x7fff001fedda = t290;
    *(uint8_t*)0x7fff001fedd9 = t291;
    *(uint64_t*)0x7fff001fedd8 = v4382;

    // 0x140fb35e3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t292;
    *(uint8_t*)0x7fff001fedd6 = t293;
    *(uint8_t*)0x7fff001fedd5 = t294;
    *(uint8_t*)0x7fff001fedd4 = t295;
    *(uint8_t*)0x7fff001fedd3 = t296;
    *(uint8_t*)0x7fff001fedd2 = t297;
    *(uint8_t*)0x7fff001fedd1 = t298;
    *(uint64_t*)0x7fff001fedd0 = v4395;

    // 0x140fb35eb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4408;

    // 0x140fb35fa: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t299;
    *(uint8_t*)0x7fff001fed06 = t300;
    *(uint8_t*)0x7fff001fed05 = t301;
    *(uint8_t*)0x7fff001fed04 = t302;
    *(uint8_t*)0x7fff001fed03 = t303;
    *(uint8_t*)0x7fff001fed02 = t304;
    *(uint8_t*)0x7fff001fed01 = t305;
    *(uint64_t*)0x7fff001fed00 = v4423;

    // 0x140fb3608: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t306;
    *(uint8_t*)0x7fff001fed16 = t307;
    *(uint8_t*)0x7fff001fed15 = t308;
    *(uint8_t*)0x7fff001fed14 = t309;
    *(uint8_t*)0x7fff001fed13 = t310;
    *(uint8_t*)0x7fff001fed12 = t311;
    *(uint8_t*)0x7fff001fed11 = t312;
    *(uint64_t*)0x7fff001fed10 = v4436;

    // 0x140fb3616: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t313;
    *(uint8_t*)0x7fff001fed3e = t314;
    *(uint8_t*)0x7fff001fed3d = t315;
    *(uint8_t*)0x7fff001fed3c = t316;
    *(uint8_t*)0x7fff001fed3b = t317;
    *(uint8_t*)0x7fff001fed3a = t318;
    *(uint8_t*)0x7fff001fed39 = t319;
    *(uint64_t*)0x7fff001fed38 = v4449;

    // 0x140fb3624: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t320;
    *(uint8_t*)0x7fff001fedbe = t321;
    *(uint8_t*)0x7fff001fedbd = t322;
    *(uint8_t*)0x7fff001fedbc = t323;
    *(uint8_t*)0x7fff001fedbb = t324;
    *(uint8_t*)0x7fff001fedba = t325;
    *(uint8_t*)0x7fff001fedb9 = t326;
    *(uint64_t*)0x7fff001fedb8 = v4462;

    // 0x140fb362f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t327;
    *(uint8_t*)0x7fff001fed5e = t328;
    *(uint8_t*)0x7fff001fed5d = t329;
    *(uint8_t*)0x7fff001fed5c = t330;
    *(uint8_t*)0x7fff001fed5b = t331;
    *(uint8_t*)0x7fff001fed5a = t332;
    *(uint8_t*)0x7fff001fed59 = t333;
    *(uint64_t*)0x7fff001fed58 = v4475;

    // 0x140fb363d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t334;
    *(uint8_t*)0x7fff001fed2e = t335;
    *(uint8_t*)0x7fff001fed2d = t336;
    *(uint8_t*)0x7fff001fed2c = t337;
    *(uint8_t*)0x7fff001fed2b = t338;
    *(uint8_t*)0x7fff001fed2a = t339;
    *(uint8_t*)0x7fff001fed29 = t340;
    *(uint64_t*)0x7fff001fed28 = v4488;

    // 0x140fb3652: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t341;
    *(uint8_t*)0x7fff001fecfe = t342;
    *(uint8_t*)0x7fff001fecfd = t343;
    *(uint8_t*)0x7fff001fecfc = t344;
    *(uint8_t*)0x7fff001fecfb = t345;
    *(uint8_t*)0x7fff001fecfa = t346;
    *(uint8_t*)0x7fff001fecf9 = t347;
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
    *(uint8_t*)0x7fff001fed4a = 0x8;
    *(uint8_t*)0x7fff001fed49 = 0xfa;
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
    *(uint8_t*)0x7fff001fee2f = 0x68;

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
    *(uint8_t*)0x7fff001fed57 = t348;
    *(uint8_t*)0x7fff001fed56 = t349;
    *(uint8_t*)0x7fff001fed55 = t350;
    *(uint8_t*)0x7fff001fed54 = t351;
    *(uint8_t*)0x7fff001fed53 = t352;
    *(uint8_t*)0x7fff001fed52 = t353;
    *(uint8_t*)0x7fff001fed51 = t354;
    *(uint64_t*)0x7fff001fed50 = v5155;

    // 0x140fb3941: cmp r8, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x140fb394d: movzx ecx, dil
    *(bytes<0>*)<sym> = t356;
    *(bytes<0>*)<sym> = t357;

    // 0x140fb3951: and esi, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x140fb3956: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v5392;

    // 0x140fb3989: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t366;
    *(uint8_t*)0x7fff001fed46 = t367;
    *(uint8_t*)0x7fff001fed45 = t368;
    *(uint8_t*)0x7fff001fed44 = t369;
    *(uint8_t*)0x7fff001fed43 = t370;
    *(uint8_t*)0x7fff001fed42 = t371;
    *(uint8_t*)0x7fff001fed41 = t372;
    *(uint64_t*)0x7fff001fed40 = v5463;

    // 0x140fb3a54: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t373;
    *(uint8_t*)0x7fff001fed76 = t374;
    *(uint8_t*)0x7fff001fed75 = t375;
    *(uint8_t*)0x7fff001fed74 = t376;
    *(uint8_t*)0x7fff001fed73 = t377;
    *(uint8_t*)0x7fff001fed72 = t378;
    *(uint8_t*)0x7fff001fed71 = t379;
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

    // 0x140fb3afb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5891;

    // 0x140fb3b0c: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t380;
    *(uint8_t*)0x7fff001fed66 = t381;
    *(uint8_t*)0x7fff001fed65 = t382;
    *(uint8_t*)0x7fff001fed64 = t383;
    *(uint8_t*)0x7fff001fed63 = t384;
    *(uint8_t*)0x7fff001fed62 = t385;
    *(uint8_t*)0x7fff001fed61 = t386;
    *(uint64_t*)0x7fff001fed60 = v5922;

    // 0x140fb3c37: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6266;

    // 0x140fb3c56: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6301;

    // 0x140fb3c6f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6318;

    // 0x140fb3ca4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6375;

    // 0x140fb3ce9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t387;
    *(uint8_t*)0x7fff001fee0e = t388;
    *(uint8_t*)0x7fff001fee0d = t389;
    *(uint8_t*)0x7fff001fee0c = t390;
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint64_t*)0x7fff001fee08 = v6483;

    // 0x140fb3dd2: cmp r14, r8
    *(bytes<0>*)<sym> = v6559;

    // 0x140fb3dd8: cmp r12, r8
    *(bytes<0>*)<sym> = v6748;

    // 0x140fb3df3: cmp r10, r13
    *(bytes<0>*)<sym> = v6764;

    // 0x140fb3dfb: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3e5c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7016;

    // 0x140fb3e78: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7060;

    // 0x140fb3e83: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t394;
    *(uint8_t*)0x7fff001fedbe = t395;
    *(uint8_t*)0x7fff001fedbd = t396;
    *(uint8_t*)0x7fff001fedbc = t397;
    *(uint8_t*)0x7fff001fedbb = t398;
    *(uint8_t*)0x7fff001fedba = t399;
    *(uint8_t*)0x7fff001fedb9 = t400;
    *(uint64_t*)0x7fff001fedb8 = v7082;

    // 0x140fb3ea6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v7120;

    // 0x140fb3eea: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t401;
    *(uint8_t*)0x7fff001fedd6 = t402;
    *(uint8_t*)0x7fff001fedd5 = t403;
    *(uint8_t*)0x7fff001fedd4 = t404;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v7236;

    // 0x140fb3ef9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7266;

    // 0x140fb3f21: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t405;
    *(uint8_t*)0x7fff001fedb6 = t406;
    *(uint8_t*)0x7fff001fedb5 = t407;
    *(uint8_t*)0x7fff001fedb4 = t408;
    *(uint8_t*)0x7fff001fedb3 = t409;
    *(uint8_t*)0x7fff001fedb2 = t410;
    *(uint8_t*)0x7fff001fedb1 = t411;
    *(uint64_t*)0x7fff001fedb0 = v7325;

    // 0x140fb3f35: or eax, edx
    *(bytes<0>*)<sym> = t412;

    // 0x140fb3f37: lea ebx, [rsi + rdx]
    *(bytes<0>*)<sym> = t412;

    // 0x140fb3f3f: mov eax, edx
    *(bytes<0>*)<sym> = t412;

    // 0x140fb3f46: and eax, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x140fb3f48: and r10d, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x140fb3f61: mov ecx, r13d
    *(bytes<0>*)<sym> = t415;

    // 0x140fb3f64: and ecx, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x140fb3f67: lea r12d, [r9 + r13]
    *(bytes<0>*)<sym> = t415;

    // 0x140fb3f6b: or r13d, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x140fb3f70: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3f7a: cmp ebx, r10d
    *(bytes<0>*)<sym> = t417;

    // 0x140fb3f99: mov qword ptr [rax + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v7479;

    // 0x140fb3fa3: and eax, r11d
    *(bytes<0>*)<sym> = t418;

    // 0x140fb3fa9: sub r12d, r14d
    *(bytes<0>*)<sym> = t419;

    // 0x140fb3fac: and r11d, r12d
    *(bytes<0>*)<sym> = t420;

    // 0x140fb3fc4: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3fcc: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3fdd: cmp r11d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x140fb3feb: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v7623;

    // 0x140fb3ff2: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v7636;

    // 0x140fb3ff6: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v7258;

    // 0x140fb3ffe: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
    *(uint64_t*)0x7fff001fee90 = v7660;

    // 0x140fb4005: add r13d, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x140fb4008: neg r13d
    *(bytes<0>*)<sym> = t451;

    // 0x140fb400b: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t452;

    // 0x140fb4034: movzx eax, sil
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x140fb4095: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t455;
    *(uint8_t*)0x7fff001fef2e = t456;
    *(uint8_t*)0x7fff001fef2d = t457;
    *(uint8_t*)0x7fff001fef2c = t458;
    *(uint8_t*)0x7fff001fef2b = t459;
    *(uint8_t*)0x7fff001fef2a = t460;
    *(uint8_t*)0x7fff001fef29 = t461;
    *(uint64_t*)0x7fff001fef28 = v7869;

    // 0x140fb4113: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t462;
    *(uint8_t*)0x7fff001fef36 = t463;
    *(uint8_t*)0x7fff001fef35 = t464;
    *(uint8_t*)0x7fff001fef34 = t465;
    *(uint8_t*)0x7fff001fef33 = t466;
    *(uint8_t*)0x7fff001fef32 = t467;
    *(uint8_t*)0x7fff001fef31 = t468;
    *(uint64_t*)0x7fff001fef30 = v8024;

    // 0x140fb4125: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v8053;

    // 0x140fb41b5: and r10d, 0x327f9e8b
    *(bytes<0>*)<sym> = t476;

    // 0x140fb41bc: cmp rdi, r8
    *(bytes<0>*)<sym> = t477;

    // 0x140fb41bf: adc edx, 0
    *(bytes<0>*)<sym> = t478;

    // 0x140fb41c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x140fb41c8: sbb edx, r10d
    *(bytes<0>*)<sym> = t480;

    // 0x140fb41cb: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t481;
    *(uint8_t*)0x7fff001fef9e = t482;
    *(uint8_t*)0x7fff001fef9d = t483;
    *(uint8_t*)0x7fff001fef9c = t484;
    *(uint8_t*)0x7fff001fef9b = t485;
    *(uint8_t*)0x7fff001fef9a = t486;
    *(uint8_t*)0x7fff001fef99 = t487;
    *(uint64_t*)0x7fff001fef98 = v8088;

    // 0x140fb41d3: add edx, 0x193fcf45
    *(bytes<0>*)<sym> = t488;

    // 0x140fb4202: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
    *(uint64_t*)0x7fff001fefb0 = v8347;

    // 0x140fb424d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t496;
    *(uint8_t*)0x7fff001fefde = t497;
    *(uint8_t*)0x7fff001fefdd = t498;
    *(uint8_t*)0x7fff001fefdc = t499;
    *(uint8_t*)0x7fff001fefdb = t500;
    *(uint8_t*)0x7fff001fefda = t501;
    *(uint8_t*)0x7fff001fefd9 = t502;
    *(uint64_t*)0x7fff001fefd8 = v8414;

    // 0x14040a283: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x14040a288;

    // 0x14040a290: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x14040a294;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t503;
    *(uint8_t*)0x7fff001feff6 = t504;
    *(uint8_t*)0x7fff001feff5 = t505;
    *(uint8_t*)0x7fff001feff4 = t506;
    *(uint8_t*)0x7fff001feff3 = t507;
    *(uint8_t*)0x7fff001feff2 = t508;
    *(uint8_t*)0x7fff001feff1 = t509;
    *(uint64_t*)0x7fff001feff0 = v8673;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t510;
    *(uint8_t*)0x7fff001fefee = t511;
    *(uint8_t*)0x7fff001fefed = t512;
    *(uint8_t*)0x7fff001fefec = t513;
    *(uint8_t*)0x7fff001fefeb = t514;
    *(uint8_t*)0x7fff001fefea = t515;
    *(uint8_t*)0x7fff001fefe9 = t516;
    *(uint64_t*)0x7fff001fefe8 = v8681;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v8713;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t524;
    *(uint8_t*)0x7fff001fefde = t525;
    *(uint8_t*)0x7fff001fefdd = t526;
    *(uint8_t*)0x7fff001fefdc = t527;
    *(uint8_t*)0x7fff001fefdb = t528;
    *(uint8_t*)0x7fff001fefda = t529;
    *(uint8_t*)0x7fff001fefd9 = t530;
    *(uint64_t*)0x7fff001fefd8 = v8711;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff097 = t531;
    *(uint8_t*)0x7fff001ff096 = t532;
    *(uint8_t*)0x7fff001ff095 = t533;
    *(uint8_t*)0x7fff001ff094 = t534;
    *(uint8_t*)0x7fff001ff093 = t535;
    *(uint8_t*)0x7fff001ff092 = t536;
    *(uint8_t*)0x7fff001ff091 = t537;
    *(uint64_t*)0x7fff001ff090 = v8797;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0xfb6a056462ee3840: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t538;
    *(uint8_t*)0xfb6a056462ee3840 = t538;

    // 0xfb6a056462ee3842: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t539;
    *(uint8_t*)0xfb6a056462ee3840 = t539;

    // 0xfb6a056462ee3844: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t540;
    *(uint8_t*)0xfb6a056462ee3840 = t540;

    // 0xfb6a056462ee3846: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t541;
    *(uint8_t*)0xfb6a056462ee3840 = t541;

    // 0xfb6a056462ee3848: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t542;
    *(uint8_t*)0xfb6a056462ee3840 = t542;

    // 0xfb6a056462ee384a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t543;
    *(uint8_t*)0xfb6a056462ee3840 = t543;

    // 0xfb6a056462ee384c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t544;
    *(uint8_t*)0xfb6a056462ee3840 = t544;

    // 0xfb6a056462ee384e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t545;
    *(uint8_t*)0xfb6a056462ee3840 = t545;

    // 0xfb6a056462ee3850: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t546;
    *(uint8_t*)0xfb6a056462ee3840 = t546;

    // 0xfb6a056462ee3852: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t547;
    *(uint8_t*)0xfb6a056462ee3840 = t547;

    // 0xfb6a056462ee3854: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t548;
    *(uint8_t*)0xfb6a056462ee3840 = t548;

    // 0xfb6a056462ee3856: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t549;
    *(uint8_t*)0xfb6a056462ee3840 = t549;

    // 0xfb6a056462ee3858: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t550;
    *(uint8_t*)0xfb6a056462ee3840 = t550;

    // 0xfb6a056462ee385a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t551;
    *(uint8_t*)0xfb6a056462ee3840 = t551;

    // 0xfb6a056462ee385c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t552;
    *(uint8_t*)0xfb6a056462ee3840 = t552;

    // 0xfb6a056462ee385e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t553;
    *(uint8_t*)0xfb6a056462ee3840 = t553;

    // 0xfb6a056462ee3860: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t554;
    *(uint8_t*)0xfb6a056462ee3840 = t554;

    // 0xfb6a056462ee3862: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t555;
    *(uint8_t*)0xfb6a056462ee3840 = t555;

    // 0xfb6a056462ee3864: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t556;
    *(uint8_t*)0xfb6a056462ee3840 = t556;

    // 0xfb6a056462ee3866: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t557;
    *(uint8_t*)0xfb6a056462ee3840 = t557;

    // 0xfb6a056462ee3868: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t558;
    *(uint8_t*)0xfb6a056462ee3840 = t558;

    // 0xfb6a056462ee386a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t559;
    *(uint8_t*)0xfb6a056462ee3840 = t559;

    // 0xfb6a056462ee386c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t560;
    *(uint8_t*)0xfb6a056462ee3840 = t560;

    // 0xfb6a056462ee386e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t561;
    *(uint8_t*)0xfb6a056462ee3840 = t561;

    // 0xfb6a056462ee3870: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t562;
    *(uint8_t*)0xfb6a056462ee3840 = t562;

    // 0xfb6a056462ee3872: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t563;
    *(uint8_t*)0xfb6a056462ee3840 = t563;

    // 0xfb6a056462ee3874: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t564;
    *(uint8_t*)0xfb6a056462ee3840 = t564;

    // 0xfb6a056462ee3876: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t565;
    *(uint8_t*)0xfb6a056462ee3840 = t565;

    // 0xfb6a056462ee3878: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t566;
    *(uint8_t*)0xfb6a056462ee3840 = t566;

    // 0xfb6a056462ee387a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t567;
    *(uint8_t*)0xfb6a056462ee3840 = t567;

    // 0xfb6a056462ee387c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t568;
    *(uint8_t*)0xfb6a056462ee3840 = t568;

    // 0xfb6a056462ee387e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t569;
    *(uint8_t*)0xfb6a056462ee3840 = t569;

    // 0xfb6a056462ee3880: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t570;
    *(uint8_t*)0xfb6a056462ee3840 = t570;

    // 0xfb6a056462ee3882: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t571;
    *(uint8_t*)0xfb6a056462ee3840 = t571;

    // 0xfb6a056462ee3884: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t572;
    *(uint8_t*)0xfb6a056462ee3840 = t572;

    // 0xfb6a056462ee3886: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t573;
    *(uint8_t*)0xfb6a056462ee3840 = t573;

    // 0xfb6a056462ee3888: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t574;
    *(uint8_t*)0xfb6a056462ee3840 = t574;

    // 0xfb6a056462ee388a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t575;
    *(uint8_t*)0xfb6a056462ee3840 = t575;

    // 0xfb6a056462ee388c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t576;
    *(uint8_t*)0xfb6a056462ee3840 = t576;

    // 0xfb6a056462ee388e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t577;
    *(uint8_t*)0xfb6a056462ee3840 = t577;

    // 0xfb6a056462ee3890: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t578;
    *(uint8_t*)0xfb6a056462ee3840 = t578;

    // 0xfb6a056462ee3892: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t579;
    *(uint8_t*)0xfb6a056462ee3840 = t579;

    // 0xfb6a056462ee3894: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t580;
    *(uint8_t*)0xfb6a056462ee3840 = t580;
```
