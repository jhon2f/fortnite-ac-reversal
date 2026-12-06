# Devirtualized pseudocode — chain driver_1403b11d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b11d1` |
| seed | `0xea2eb3eeaf608c7d` |
| insns_emulated | `3437` |
| expected_insns | `1026` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735308` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 963 |
| raw mem_writes | 5818 |
| stmts after lifting | 2167 |
| constant-only writes before fold | 1161 |
| constant-only writes after fold  | 1161 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 623 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f9573530a
```

## CSE common sub-expressions

```
    t1 = (v4058 >> 0x24)
    t2 = zext<?>(v4139)
    t3 = zext<?>(v4142)
    t4 = (v4064 & v4150)
    t5 = zext<?>(v4220)
    t6 = (v4233 >> 0x15)
    t7 = zext<?>(v4258)
    t8 = zext<?>(v4266)
    t9 = (v4274 >> 0x16)
   t10 = zext<?>(v4292)
   t11 = zext<?>(v4295)
   t12 = zext<?>(v4347)
   t13 = zext<?>(v4371)
   t14 = (v4363 << 0x16)
   t15 = (v4267 | v4379)
   t16 = (v4135 >> 0x2b)
   t17 = (v4418 >> 0x2c)
   t18 = concat(0x0, (((~(v4457) & ~(v4461)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4496)
   t20 = zext<?>(v4708)
   t21 = zext<?>(v4717)
   t22 = (v4386 & v4734)
   t23 = (v4726 << 0x2c)
   t24 = (v4736 | v4743)
   t25 = (v4110 + v4750)
   t26 = (v4768 - v4776)
   t27 = (v5205 ^ v5203)
   t28 = (v5207 * v5203)
   t29 = (v5218 >> 0x3c)
   t30 = (v5227 >> 0x20)
   t31 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
   t32 = (v5236 ^ v5214)
   t33 = (v5263 * v5203)
   t34 = (v5276 ^ v5274)
   t35 = (v5278 * v5274)
   t36 = (v5289 >> 0x3c)
   t37 = (v5298 >> 0x20)
   t38 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
   t39 = (v5307 ^ v5285)
   t40 = (v5314 * v5274)
   t41 = (v5270 ^ v5321)
   t42 = (v5334 ^ v5332)
   t43 = (v5336 * v5332)
   t44 = (v5347 >> 0x3c)
   t45 = (v5356 >> 0x20)
   t46 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
   t47 = (v5372 ^ v5325)
   t48 = (v5365 ^ v5343)
   t49 = (v5394 * v5332)
   t50 = (v5401 ^ v5321)
   t51 = (v5412 ^ v5405)
   t52 = (v5474 | v5414)
   t53 = concat(extract<63:8>(v5414), ((v5481 == 1) ? 0x1 : 0x0))
   t54 = (v5487 ^ v5485)
   t55 = (v5489 * v5485)
   t56 = (v5500 >> 0x3c)
   t57 = (v5509 >> 0x20)
   t58 = (v5511 >> (zext<64>(extract<7:0>(v5502)) & 0x3f))
   t59 = (v5518 ^ v5496)
   t60 = (v5525 * v5485)
   t61 = concat(0x0, (0x1 & ((v5481 == 1) ? 0x1 : 0x0)))
   t62 = (v5532 ^ v5321)
   t63 = (v5552 ^ v5545)
   t64 = concat(0x0, ((v5559 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5577)
   t66 = zext<?>(v5580)
   t67 = (v4614 ^ v5601)
   t68 = (v5603 * v5601)
   t69 = (v5614 >> 0x3c)
   t70 = (v5623 >> 0x20)
   t71 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t72 = (v5632 ^ v5610)
   t73 = (v5639 * v5601)
   t74 = (v5646 ^ v5321)
   t75 = (v5676 - v5668)
   t76 = (v5686 + v5678)
   t77 = (v5698 ^ v5696)
   t78 = (v5700 * v5696)
   t79 = (v5711 >> 0x3c)
   t80 = (v5720 >> 0x20)
   t81 = (v5722 >> (zext<64>(extract<7:0>(v5713)) & 0x3f))
   t82 = (v5688 * v5588)
   t83 = (v5736 + v5668)
   t84 = (v5729 ^ v5707)
   t85 = (v5748 * v5696)
   t86 = (v5761 ^ v5759)
   t87 = (v5763 * v5759)
   t88 = (v5774 >> 0x3c)
   t89 = (v5783 >> 0x20)
   t90 = (v5785 >> (zext<64>(extract<7:0>(v5776)) & 0x3f))
   t91 = (v5792 ^ v5770)
   t92 = (v5799 * v5759)
   t93 = (v5806 ^ v5755)
   t94 = (v5819 ^ v5817)
   t95 = (v5821 * v5817)
   t96 = (v5832 >> 0x3c)
   t97 = (v5841 >> 0x20)
   t98 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
   t99 = (v5857 ^ v5810)
  t100 = (v5850 ^ v5828)
  t101 = (v5866 * v5817)
  t102 = (v5873 ^ v5755)
  t103 = (v5884 ^ v5877)
  t104 = (v5906 - v5740)
  t105 = (v5886 | v5859)
  t106 = concat(extract<63:8>(v5933), ((v5938 == 1) ? 0x1 : 0x0))
  t107 = concat(extract<63:8>(v5933), 0x0)
  t108 = (v5962 ^ v5949)
  t109 = (v5964 * v5949)
  t110 = (v5975 >> 0x3c)
  t111 = (v5984 >> 0x20)
  t112 = (v5986 >> (zext<64>(extract<7:0>(v5977)) & 0x3f))
  t113 = (v5993 ^ v5971)
  t114 = (v6000 * v5949)
  t115 = (v6007 ^ v5755)
  t116 = concat(0x0, ((v6026 == 1) ? 0x1 : 0x0))
  t117 = (v6056 ^ v6054)
  t118 = (v6058 * v6054)
  t119 = (v6069 >> 0x3c)
  t120 = (v6078 >> 0x20)
  t121 = (v6080 >> (zext<64>(extract<7:0>(v6071)) & 0x3f))
  t122 = (v6087 ^ v6065)
  t123 = (v6094 * v6054)
  t124 = (v6101 ^ v5755)
  t125 = (v6123 - v5740)
  t126 = (v6141 + v6133)
  t127 = (v6155 ^ v6151)
  t128 = (v6157 * v6151)
  t129 = (v6168 >> 0x3c)
  t130 = (v6177 >> 0x20)
  t131 = (v6179 >> (zext<64>(extract<7:0>(v6170)) & 0x3f))
  t132 = (v6195 ^ v6193)
  t133 = (v6199 * v6193)
  t134 = (v6210 >> 0x3c)
  t135 = (v6219 >> 0x20)
  t136 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t137 = (v6186 ^ v6164)
  t138 = (v6235 * v6151)
  t139 = (v6228 ^ v6206)
  t140 = (v6246 * v6193)
  t141 = (v6253 ^ v6242)
  t142 = (v6264 ^ v6257)
  t143 = (v6275 ^ v6273)
  t144 = (v6277 * v6273)
  t145 = (v6288 >> 0x3c)
  t146 = (v6297 >> 0x20)
  t147 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t148 = (v6306 ^ v6284)
  t149 = (v6313 * v6273)
  t150 = (v6320 ^ v6242)
  t151 = (v6331 ^ v6324)
  t152 = (v6342 ^ v6340)
  t153 = (v6346 * v6340)
  t154 = (v6357 >> 0x3c)
  t155 = (v6366 >> 0x20)
  t156 = (v6368 >> (zext<64>(extract<7:0>(v6359)) & 0x3f))
  t157 = (v6333 | v6266)
  t158 = (v6375 ^ v6353)
  t159 = (v6389 * v6340)
  t160 = (v6396 ^ v6242)
  t161 = (v6407 ^ v6400)
  t162 = (v6441 - v6433)
  t163 = (v6409 | v6382)
  t164 = concat(0x0, ((v6475 == 1) ? 0x1 : 0x0))
  t165 = (v6490 ^ v6488)
  t166 = (v6492 * v6488)
  t167 = (v6503 >> 0x3c)
  t168 = (v6512 >> 0x20)
  t169 = (v6514 >> (zext<64>(extract<7:0>(v6505)) & 0x3f))
  t170 = (v6521 ^ v6499)
  t171 = (v6528 * v6488)
  t172 = (v6535 ^ v6242)
  t173 = (v6539 - v5740)
  t174 = (v6578 + v6570)
  t175 = (v6433 + v4521)
  t176 = (v6604 + v6596)
  t177 = (v6688 | v5442)
  t178 = (v6680 * v6690)
  t179 = (v6703 - v6697)
  t180 = (v6780 - v6782)
  t181 = (v6784 * v6773)
  t182 = (v6792 + v6782)
  t183 = (v7178 * v6773)
  t184 = (v7202 * v6773)
  t185 = (v7222 | v5414)
  t186 = (v7224 | v5374)
  t187 = concat(extract<63:8>(v7253), ((v7258 == 0) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v7253), (((v7258 == 0) ? 0x1 : 0x0) & 0x2e))
  t189 = zext<?>(v7277)
  t190 = (v7291 * v7280)
  t191 = (v7303 - v7289)
  t192 = (v7299 + v7289)
  t193 = (v7305 - v7299)
  t194 = zext<?>(v7346)
  t195 = zext<?>(v7349)
  t196 = zext<?>(v7357)
  t197 = zext<?>(v7360)
  t198 = (v7368 >> 0x1c)
  t199 = zext<?>(v7379)
  t200 = zext<?>(v7382)
  t201 = zext<?>(v7398)
  t202 = zext<?>(v7407)
  t203 = (v7399 << 0x1c)
  t204 = (v7361 | v7415)
  t205 = (v7370 >> 0x38)
  t206 = concat(extract<63:8>(v7429), (extract<7:0>(v7429) + zext<?>(v7438)))
  t207 = (v7422 & v7526)
  t208 = zext<?>(v7536)
  t209 = (v7537 << 0x38)
  t210 = (v7528 | v7539)
  t211 = (v7553 - v7546)
  t212 = (v7555 * v6773)
  t213 = (v7563 + v7546)
  t214 = (v7590 * v6773)
  t215 = (v7640 * v7642)
  t216 = (v7632 + v7644)
  t217 = (v7656 * v7642)
  t218 = (v7662 + v7658)
  t219 = (v7697 - v7695)
  t220 = (v7707 + v7699)
  t221 = (v7709 * v7642)
  t222 = (v7753 - v7717)
  t223 = (v7763 + v7755)
  t224 = (v7745 + v6105)
  t225 = (v7777 - v7717)
  t226 = (v7801 + v7793)
  t227 = (v7817 + v7717)
  t228 = (v7841 + v7833)
  t229 = (v7892 * v7642)
  t230 = (v7884 - v7900)
  t231 = (v7912 + v7904)
  t232 = (v7934 + v7926)
  t233 = (v7956 + v7948)
  t234 = (v7970 + v7900)
  t235 = (v8010 + v8002)
  t236 = (v8012 + v7446)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<31:0>(v4135)
  t322 = (v4139 & 0x3fffff)
  t323 = (v4220 & 0x3fffff)
  t324 = extract<31:0>(v4276)
  t325 = (extract<31:0>(v4276) & 0x3fffff)
  t326 = (v4292 & 0x3fffff)
  t327 = (0x3fffff & v4292)
  t328 = (v4295 - v4347)
  t329 = extract<31:0>(v4463)
  t330 = extract<63:56>(v4534)
  t331 = extract<55:48>(v4534)
  t332 = extract<47:40>(v4534)
  t333 = extract<39:32>(v4534)
  t334 = extract<31:24>(v4534)
  t335 = extract<23:16>(v4534)
  t336 = extract<15:8>(v4534)
  t337 = extract<63:56>(v4547)
  t338 = extract<55:48>(v4547)
  t339 = extract<47:40>(v4547)
  t340 = extract<39:32>(v4547)
  t341 = extract<31:24>(v4547)
  t342 = extract<23:16>(v4547)
  t343 = extract<15:8>(v4547)
  t344 = extract<63:56>(v4573)
  t345 = extract<55:48>(v4573)
  t346 = extract<47:40>(v4573)
  t347 = extract<39:32>(v4573)
  t348 = extract<31:24>(v4573)
  t349 = extract<23:16>(v4573)
  t350 = extract<15:8>(v4573)
  t351 = extract<63:56>(v4588)
  t352 = extract<55:48>(v4588)
  t353 = extract<47:40>(v4588)
  t354 = extract<39:32>(v4588)
  t355 = extract<31:24>(v4588)
  t356 = extract<23:16>(v4588)
  t357 = extract<15:8>(v4588)
  t358 = extract<63:56>(v4601)
  t359 = extract<55:48>(v4601)
  t360 = extract<47:40>(v4601)
  t361 = extract<39:32>(v4601)
  t362 = extract<31:24>(v4601)
  t363 = extract<23:16>(v4601)
  t364 = extract<15:8>(v4601)
  t365 = extract<63:56>(v4616)
  t366 = extract<55:48>(v4616)
  t367 = extract<47:40>(v4616)
  t368 = extract<39:32>(v4616)
  t369 = extract<31:24>(v4616)
  t370 = extract<23:16>(v4616)
  t371 = extract<15:8>(v4616)
  t372 = extract<31:0>(v4441)
  t373 = (v4708 + v4496)
  t374 = extract<63:56>(v4750)
  t375 = extract<55:48>(v4750)
  t376 = extract<47:40>(v4750)
  t377 = extract<39:32>(v4750)
  t378 = extract<31:24>(v4750)
  t379 = extract<23:16>(v4750)
  t380 = extract<15:8>(v4750)
  t381 = extract<63:56>(v5374)
  t382 = extract<55:48>(v5374)
  t383 = extract<47:40>(v5374)
  t384 = extract<39:32>(v5374)
  t385 = extract<31:24>(v5374)
  t386 = extract<23:16>(v5374)
  t387 = extract<15:8>(v5374)
  t388 = extract<63:56>(v5414)
  t389 = extract<55:48>(v5414)
  t390 = extract<47:40>(v5414)
  t391 = extract<39:32>(v5414)
  t392 = extract<31:24>(v5414)
  t393 = extract<23:16>(v5414)
  t394 = extract<15:8>(v5414)
  t395 = extract<63:56>(v5554)
  t396 = extract<55:48>(v5554)
  t397 = extract<47:40>(v5554)
  t398 = extract<39:32>(v5554)
  t399 = extract<31:24>(v5554)
  t400 = extract<23:16>(v5554)
  t401 = extract<15:8>(v5554)
  t402 = (0x1 & ((v5481 == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v5576)
  t404 = (extract<31:0>(v5574) & v5577)
  t405 = extract<63:56>(v5581)
  t406 = extract<55:48>(v5581)
  t407 = extract<47:40>(v5581)
  t408 = extract<39:32>(v5581)
  t409 = extract<31:24>(v5580)
  t410 = extract<23:16>(v5580)
  t411 = extract<15:8>(v5580)
  t412 = extract<63:56>(v5650)
  t413 = extract<55:48>(v5650)
  t414 = extract<47:40>(v5650)
  t415 = extract<39:32>(v5650)
  t416 = extract<31:24>(v5650)
  t417 = extract<23:16>(v5650)
  t418 = extract<15:8>(v5650)
  t419 = extract<63:56>(v4586)
  t420 = extract<55:48>(v4586)
  t421 = extract<47:40>(v4586)
  t422 = extract<39:32>(v4586)
  t423 = extract<31:24>(v4586)
  t424 = extract<23:16>(v4586)
  t425 = extract<15:8>(v4586)
  t426 = (v6011 - v6018)
  t427 = extract<63:56>(v6105)
  t428 = extract<55:48>(v6105)
  t429 = extract<47:40>(v6105)
  t430 = extract<39:32>(v6105)
  t431 = extract<31:24>(v6105)
  t432 = extract<23:16>(v6105)
  t433 = extract<15:8>(v6105)
  t434 = extract<63:56>(v6659)
  t435 = extract<55:48>(v6659)
  t436 = extract<47:40>(v6659)
  t437 = extract<39:32>(v6659)
  t438 = extract<31:24>(v6659)
  t439 = extract<23:16>(v6659)
  t440 = extract<15:8>(v6659)
  t441 = extract<63:56>(v6754)
  t442 = extract<55:48>(v6754)
  t443 = extract<47:40>(v6754)
  t444 = extract<39:32>(v6754)
  t445 = extract<31:24>(v6754)
  t446 = extract<23:16>(v6754)
  t447 = extract<15:8>(v6754)
  t448 = extract<63:56>(v6796)
  t449 = extract<55:48>(v6796)
  t450 = extract<47:40>(v6796)
  t451 = extract<39:32>(v6796)
  t452 = extract<31:24>(v6796)
  t453 = extract<23:16>(v6796)
  t454 = extract<15:8>(v6796)
  t455 = (((v7258 == 0) ? 0x1 : 0x0) & 0x2e)
  t456 = zext<?>(v7276)
  t457 = extract<31:0>(v7344)
  t458 = (v7346 & 0xfffffff)
  t459 = extract<31:0>((0x18 + v7344))
  t460 = (v7357 & 0xfffffff)
  t461 = extract<31:0>(v7372)
  t462 = (v7379 & 0xfffffff)
  t463 = (v7360 - v7349)
  t464 = (extract<31:0>(v7372) + zext<?>(v7392))
  t465 = (0xfffffff & v7398)
  t466 = (v7407 - v7382)
  t467 = extract<63:56>(v7446)
  t468 = extract<55:48>(v7446)
  t469 = extract<47:40>(v7446)
  t470 = extract<39:32>(v7446)
  t471 = extract<31:24>(v7446)
  t472 = extract<23:16>(v7446)
  t473 = extract<15:8>(v7446)
  t474 = extract<63:56>(v7459)
  t475 = extract<55:48>(v7459)
  t476 = extract<47:40>(v7459)
  t477 = extract<39:32>(v7459)
  t478 = extract<31:24>(v7459)
  t479 = extract<23:16>(v7459)
  t480 = extract<15:8>(v7459)
  t481 = extract<63:56>(v7472)
  t482 = extract<55:48>(v7472)
  t483 = extract<47:40>(v7472)
  t484 = extract<39:32>(v7472)
  t485 = extract<31:24>(v7472)
  t486 = extract<23:16>(v7472)
  t487 = extract<15:8>(v7472)
  t488 = extract<63:56>(v7198)
  t489 = extract<55:48>(v7198)
  t490 = extract<47:40>(v7198)
  t491 = extract<39:32>(v7198)
  t492 = extract<31:24>(v7198)
  t493 = extract<23:16>(v7198)
  t494 = extract<15:8>(v7198)
  t495 = extract<63:56>(v7214)
  t496 = extract<55:48>(v7214)
  t497 = extract<47:40>(v7214)
  t498 = extract<39:32>(v7214)
  t499 = extract<31:24>(v7214)
  t500 = extract<23:16>(v7214)
  t501 = extract<15:8>(v7214)
  t502 = extract<63:56>(v7336)
  t503 = extract<55:48>(v7336)
  t504 = extract<47:40>(v7336)
  t505 = extract<39:32>(v7336)
  t506 = extract<31:24>(v7336)
  t507 = extract<23:16>(v7336)
  t508 = extract<15:8>(v7336)
  t509 = (extract<7:0>(v7429) + zext<?>(v7438))
  t510 = zext<?>(v7535)
  t511 = extract<63:56>(v7567)
  t512 = extract<55:48>(v7567)
  t513 = extract<47:40>(v7567)
  t514 = extract<39:32>(v7567)
  t515 = extract<31:24>(v7567)
  t516 = extract<23:16>(v7567)
  t517 = extract<15:8>(v7567)
  t518 = extract<63:56>(v7602)
  t519 = extract<55:48>(v7602)
  t520 = extract<47:40>(v7602)
  t521 = extract<39:32>(v7602)
  t522 = extract<31:24>(v7602)
  t523 = extract<23:16>(v7602)
  t524 = extract<15:8>(v7602)
  t525 = extract<63:56>(v7676)
  t526 = extract<55:48>(v7676)
  t527 = extract<47:40>(v7676)
  t528 = extract<39:32>(v7676)
  t529 = extract<31:24>(v7676)
  t530 = extract<23:16>(v7676)
  t531 = extract<15:8>(v7676)
  t532 = extract<63:56>(v7851)
  t533 = extract<55:48>(v7851)
  t534 = extract<47:40>(v7851)
  t535 = extract<39:32>(v7851)
  t536 = extract<31:24>(v7851)
  t537 = extract<23:16>(v7851)
  t538 = extract<15:8>(v7851)
  t539 = extract<7:0>(v8086)
  t540 = (0x2 * extract<7:0>(v8086))
  t541 = (0x3 * extract<7:0>(v8086))
  t542 = (0x4 * extract<7:0>(v8086))
  t543 = (0x5 * extract<7:0>(v8086))
  t544 = (0x6 * extract<7:0>(v8086))
  t545 = (0x7 * extract<7:0>(v8086))
  t546 = (0x8 * extract<7:0>(v8086))
  t547 = (0x9 * extract<7:0>(v8086))
  t548 = (0xa * extract<7:0>(v8086))
  t549 = (0xb * extract<7:0>(v8086))
  t550 = (0xc * extract<7:0>(v8086))
  t551 = (0xd * extract<7:0>(v8086))
  t552 = (0xe * extract<7:0>(v8086))
  t553 = (0xf * extract<7:0>(v8086))
  t554 = (0x10 * extract<7:0>(v8086))
  t555 = (0x11 * extract<7:0>(v8086))
  t556 = (0x12 * extract<7:0>(v8086))
  t557 = (0x13 * extract<7:0>(v8086))
  t558 = (0x14 * extract<7:0>(v8086))
  t559 = (0x15 * extract<7:0>(v8086))
  t560 = (0x16 * extract<7:0>(v8086))
  t561 = (0x17 * extract<7:0>(v8086))
  t562 = (0x18 * extract<7:0>(v8086))
  t563 = (0x19 * extract<7:0>(v8086))
  t564 = (0x1a * extract<7:0>(v8086))
  t565 = (0x1b * extract<7:0>(v8086))
  t566 = (0x1c * extract<7:0>(v8086))
  t567 = (0x1d * extract<7:0>(v8086))
  t568 = (0x1e * extract<7:0>(v8086))
  t569 = (0x1f * extract<7:0>(v8086))
  t570 = (0x20 * extract<7:0>(v8086))
  t571 = (0x21 * extract<7:0>(v8086))
  t572 = (0x22 * extract<7:0>(v8086))
  t573 = (0x23 * extract<7:0>(v8086))
  t574 = (0x24 * extract<7:0>(v8086))
  t575 = (0x25 * extract<7:0>(v8086))
  t576 = (0x26 * extract<7:0>(v8086))
  t577 = (0x27 * extract<7:0>(v8086))
  t578 = (0x28 * extract<7:0>(v8086))
  t579 = (0x29 * extract<7:0>(v8086))
  t580 = (0x2a * extract<7:0>(v8086))
  t581 = (0x2b * extract<7:0>(v8086))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418abadd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427f8fbb: mov rbp, rsp
    rbp = v2770;

    // 0x1427f8fc5: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1427f8fcd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1427f8fdc: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1427f9015: mov r10, rsi
    r10 = v2849;

    // 0x1427f901f: mov rdx, rcx
    rdx = v2853;

    // 0x1427f9025: mov rsi, rdx
    rsi = v2857;

    // 0x1427f9038: imul rdi, r10
    rdi = v2877;

    // 0x1427f9063: imul rsi, r10
    rsi = v2935;

    // 0x1427f909f: imul rdi, r10
    rdi = v3013;

    // 0x1427f90e8: mov r8, rsi
    r8 = v3110;

    // 0x1427f9103: sub rcx, rdx
    rcx = v3145;

    // 0x1427f9116: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1427f9122: add rdi, rdx
    rdi = v3171;

    // 0x1427f9125: add rdi, rsi
    rdi = v3185;

    // 0x1427f9138: mov rdx, rcx
    rdx = v3179;

    // 0x1427f914c: mov rsi, r15
    rsi = v3248;

    // 0x1427f915a: mov r11, r8
    r11 = v3261;

    // 0x1427f9170: add r11, rax
    r11 = v3285;

    // 0x1427f9173: mov r13, r11
    r13 = v3300;

    // 0x1427f9176: add r11, rsi
    r11 = v3254;

    // 0x1427f9197: mov rsi, r11
    rsi = v3310;

    // 0x1427f91c9: mov r14, rsi
    r14 = v3349;

    // 0x1427f9226: mov rax, qword ptr [rbp - 0x70]
    rax = v3179;

    // 0x1427f9244: mov r8, rsi
    r8 = v3349;

    // 0x1427f92e5: mov r8, qword ptr [rbp - 0x60]
    r8 = v2807;

    // 0x1427f9348: btr r9, 0x3f
    r9 = v3840;

    // 0x1427f9357: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3179;

    // 0x1427f935b: mov rcx, rdx
    rcx = v4045;

    // 0x1427f9362: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2673;

    // 0x1427f9366: mov r14, qword ptr [rsi + 0x150]
    r14 = v2403;

    // 0x1427f9371: mov rax, r14
    rax = v4058;

    // 0x1427f9374: shr r14, 0x24
    r14 = t1;

    // 0x1427f937c: mov rdi, rdx
    rdi = v4045;

    // 0x1427f937f: add r14, rcx
    r14 = v4060;

    // 0x1427f9382: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3320;

    // 0x1427f93a2: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4118;

    // 0x1427f93ab: mov r11, qword ptr [rsi + 0x88]
    r11 = v2058;

    // 0x1427f93b7: mov ebx, r11d
    rbx = t2;

    // 0x1427f93ba: and ebx, esi
    rbx = t3;

    // 0x1427f93c6: and rax, rdx
    rax = t4;

    // 0x1427f93cf: mov r12, r14
    r12 = v4079;

    // 0x1427f93da: add r12, rax
    r12 = v4166;

    // 0x1427f93e8: lea ecx, [r12 + r11]
    rcx = t5;

    // 0x1427f93ec: mov edx, ecx
    rdx = t5;

    // 0x1427f93ee: sub ecx, eax
    rcx = t5;

    // 0x1427f93f0: mov rax, r11
    rax = v4135;

    // 0x1427f93f3: shr rax, 0x15
    rax = t6;

    // 0x1427f93f7: mov r13, r12
    r13 = v4187;

    // 0x1427f9401: and edx, esi
    rdx = t7;

    // 0x1427f9403: and ecx, esi
    rcx = t8;

    // 0x1427f9405: mov r9, r11
    r9 = v4135;

    // 0x1427f9408: shr r9, 0x16
    r9 = t9;

    // 0x1427f940c: mov r8, r12
    r8 = v4187;

    // 0x1427f9413: lea edi, [r8 + r9]
    rdi = t10;

    // 0x1427f9417: and r9d, esi
    r9 = t11;

    // 0x1427f9428: add edi, eax
    rdi = t10;

    // 0x1427f942a: mov r10d, edi
    r10 = t10;

    // 0x1427f942d: and r10d, esi
    r10 = t12;

    // 0x1427f9430: sub edi, r13d
    rdi = t10;

    // 0x1427f9433: sub edi, ebx
    rdi = t10;

    // 0x1427f9435: and esi, edi
    rsi = t13;

    // 0x1427f9437: shl rdi, 0x16
    rdi = t14;

    // 0x1427f943b: or rcx, rdi
    rcx = t15;

    // 0x1427f9442: mov rdx, r12
    rdx = v4187;

    // 0x1427f944e: mov rdx, r11
    rdx = v4135;

    // 0x1427f9451: shr r11, 0x2b
    r11 = t16;

    // 0x1427f945c: shr rdx, 0x2c
    rdx = t17;

    // 0x1427f9466: seta r11b
    r11 = t18;

    // 0x1427f947e: or r9d, r11d
    r9 = t19;

    // 0x1427f9487: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2673;

    // 0x1427f948b: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1427f9492: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1427f949a: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1427f94ad: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x1427f94b5: mov r14, qword ptr [rsi + 0xe8]
    r14 = v2051;

    // 0x1427f94bc: mov rax, qword ptr [rsi + 0xf8]
    rax = v2053;

    // 0x1427f94ca: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x1427f94d5: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x1427f94dc: mov r10, qword ptr [rsi + 0x170]
    r10 = v2049;

    // 0x1427f94f4: mov r10, qword ptr [rbp - 0x48]
    r10 = v2897;

    // 0x1427f950d: mov r10, qword ptr [rbp - 0x40]
    r10 = v2966;

    // 0x1427f9534: add edi, edx
    rdi = t20;

    // 0x1427f9536: add edi, r9d
    rdi = t21;

    // 0x1427f9539: sub edi, esi
    rdi = t21;

    // 0x1427f9545: and rcx, rdx
    rcx = t22;

    // 0x1427f9548: shl rdi, 0x2c
    rdi = t23;

    // 0x1427f954c: or rcx, rdi
    rcx = t24;

    // 0x1427f9556: add r15, rcx
    r15 = t25;

    // 0x1427f9559: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4120;

    // 0x1427f955d: sub r15, rcx
    r15 = t26;

    // 0x1427f9564: mov rdx, rcx
    rdx = v4786;

    // 0x1427f9579: add rcx, r15
    rcx = v4798;

    // 0x1427f958d: mov r8, r10
    r8 = v4650;

    // 0x1427f9590: mov rsi, r10
    rsi = v4650;

    // 0x1427f9593: xor rsi, rdx
    rsi = v4829;

    // 0x1427f959a: mov rcx, rsi
    rcx = v4842;

    // 0x1427f95a1: mov r10, rsi
    r10 = v4842;

    // 0x1427f95b5: mov r9, r8
    r9 = v4831;

    // 0x1427f95b8: mov r11, r8
    r11 = v4831;

    // 0x1427f95bb: xor r9, rdi
    r9 = v4871;

    // 0x1427f95c2: mov rcx, r9
    rcx = v4884;

    // 0x1427f95c9: mov r8, r9
    r8 = v4884;

    // 0x1427f95eb: mov rdi, r11
    rdi = v4875;

    // 0x1427f95ee: xor rdi, rsi
    rdi = v4935;

    // 0x1427f95f5: mov rcx, rdi
    rcx = v4946;

    // 0x1427f95fc: mov rdx, rdi
    rdx = v4946;

    // 0x1427f961a: mov rdi, r11
    rdi = v4875;

    // 0x1427f9624: xor rdi, rsi
    rdi = v4993;

    // 0x1427f962b: mov rcx, rdi
    rcx = v5015;

    // 0x1427f9632: mov r9, rdi
    r9 = v5015;

    // 0x1427f9686: mov r9, r11
    r9 = v4875;

    // 0x1427f9689: xor r9, rsi
    r9 = v5124;

    // 0x1427f9690: mov rcx, r9
    rcx = v5135;

    // 0x1427f9697: mov r10, r9
    r10 = v5135;

    // 0x1427f96be: mov r10, rsi
    r10 = v5199;

    // 0x1427f96cb: mov r9, rax
    r9 = v4614;

    // 0x1427f96ce: xor r9, r8
    r9 = t27;

    // 0x1427f96d1: imul r9, r8
    r9 = t28;

    // 0x1427f96d5: mov rcx, r9
    rcx = v5214;

    // 0x1427f96d8: shr rcx, 0x3c
    rcx = t29;

    // 0x1427f96dc: mov rsi, r9
    rsi = v5214;

    // 0x1427f96df: shr rsi, 0x20
    rsi = t30;

    // 0x1427f96e3: shr rsi, cl
    rsi = t31;

    // 0x1427f96e9: mov r11, r10
    r11 = v5243;

    // 0x1427f96f3: xor rsi, r9
    rsi = t32;

    // 0x1427f96f6: imul rsi, r8
    rsi = t33;

    // 0x1427f9704: mov r9, rax
    r9 = v4614;

    // 0x1427f9707: xor r9, rdx
    r9 = t34;

    // 0x1427f970a: imul r9, rdx
    r9 = t35;

    // 0x1427f970e: mov rcx, r9
    rcx = v5285;

    // 0x1427f9711: shr rcx, 0x3c
    rcx = t36;

    // 0x1427f9715: mov r8, r9
    r8 = v5285;

    // 0x1427f9718: shr r8, 0x20
    r8 = t37;

    // 0x1427f971c: shr r8, cl
    r8 = t38;

    // 0x1427f971f: xor r8, r9
    r8 = t39;

    // 0x1427f9722: imul r8, rdx
    r8 = t40;

    // 0x1427f9726: xor rsi, r8
    rsi = t41;

    // 0x1427f9733: mov r9, rax
    r9 = v4614;

    // 0x1427f9736: xor r9, rdx
    r9 = t42;

    // 0x1427f9739: imul r9, rdx
    r9 = t43;

    // 0x1427f973d: mov rcx, r9
    rcx = v5343;

    // 0x1427f9740: shr rcx, 0x3c
    rcx = t44;

    // 0x1427f9744: mov r10, r9
    r10 = v5343;

    // 0x1427f9747: shr r10, 0x20
    r10 = t45;

    // 0x1427f974b: shr r10, cl
    r10 = t46;

    // 0x1427f9758: xor rcx, rsi
    rcx = t47;

    // 0x1427f975b: mov rsi, rcx
    rsi = v5374;

    // 0x1427f9765: xor r10, r9
    r10 = t48;

    // 0x1427f9768: imul r10, rdx
    r10 = t49;

    // 0x1427f976c: xor r10, r8
    r10 = t50;

    // 0x1427f9779: xor rdx, r10
    rdx = t51;

    // 0x1427f9787: mov r11, qword ptr [rbp - 0x60]
    r11 = v2807;

    // 0x1427f978e: mov r15, qword ptr [rbp - 0x18]
    r15 = v2851;

    // 0x1427f97a3: sub rbx, rdi
    rbx = v5460;

    // 0x1427f97a6: imul rbx, rcx
    rbx = v5462;

    // 0x1427f97aa: mov rcx, rsi
    rcx = v5381;

    // 0x1427f97ad: or rcx, rdx
    rcx = t52;

    // 0x1427f97b0: sete dl
    rdx = t53;

    // 0x1427f97bd: mov r9, rax
    r9 = v4614;

    // 0x1427f97c0: xor r9, rsi
    r9 = t54;

    // 0x1427f97c3: imul r9, rsi
    r9 = t55;

    // 0x1427f97c7: mov rcx, r9
    rcx = v5496;

    // 0x1427f97ca: shr rcx, 0x3c
    rcx = t56;

    // 0x1427f97ce: mov r10, r9
    r10 = v5496;

    // 0x1427f97d1: shr r10, 0x20
    r10 = t57;

    // 0x1427f97d5: shr r10, cl
    r10 = t58;

    // 0x1427f97d8: xor r10, r9
    r10 = t59;

    // 0x1427f97db: imul r10, rsi
    r10 = t60;

    // 0x1427f97df: mov rcx, r15
    rcx = v5440;

    // 0x1427f97e2: and cl, dl
    rcx = t61;

    // 0x1427f97e4: xor r10, r8
    r10 = t62;

    // 0x1427f97f1: xor rdx, r10
    rdx = t63;

    // 0x1427f9800: sete dl
    rdx = t64;

    // 0x1427f9803: movzx ecx, cl
    rcx = t65;

    // 0x1427f9806: and edx, ecx
    rdx = t66;

    // 0x1427f9808: mov r10, rdx
    r10 = v5581;

    // 0x1427f9819: xor rax, rdx
    rax = t67;

    // 0x1427f981c: imul rax, rdx
    rax = t68;

    // 0x1427f9820: mov rcx, rax
    rcx = v5610;

    // 0x1427f9823: shr rcx, 0x3c
    rcx = t69;

    // 0x1427f9827: mov rsi, rax
    rsi = v5610;

    // 0x1427f982a: shr rsi, 0x20
    rsi = t70;

    // 0x1427f982e: shr rsi, cl
    rsi = t71;

    // 0x1427f9831: xor rsi, rax
    rsi = t72;

    // 0x1427f9834: imul rsi, rdx
    rsi = t73;

    // 0x1427f9838: xor rsi, r8
    rsi = t74;

    // 0x1427f9842: add rbx, rdi
    rbx = v5470;

    // 0x1427f9845: mov rax, rsi
    rax = v5650;

    // 0x1427f9848: sub rax, rbx
    rax = t75;

    // 0x1427f9855: add r8, rax
    r8 = t76;

    // 0x1427f9862: mov rdx, r14
    rdx = v4586;

    // 0x1427f9865: xor rdx, rax
    rdx = t77;

    // 0x1427f9868: imul rdx, rax
    rdx = t78;

    // 0x1427f986c: mov rcx, rdx
    rcx = v5707;

    // 0x1427f986f: shr rcx, 0x3c
    rcx = t79;

    // 0x1427f9873: mov r9, rdx
    r9 = v5707;

    // 0x1427f9876: shr r9, 0x20
    r9 = t80;

    // 0x1427f987a: shr r9, cl
    r9 = t81;

    // 0x1427f987d: imul r8, r10
    r8 = t82;

    // 0x1427f9881: add r8, rbx
    r8 = t83;

    // 0x1427f9884: xor r9, rdx
    r9 = t84;

    // 0x1427f9887: imul r9, rax
    r9 = t85;

    // 0x1427f9895: mov rsi, r14
    rsi = v4586;

    // 0x1427f9898: xor rsi, rdx
    rsi = t86;

    // 0x1427f989b: imul rsi, rdx
    rsi = t87;

    // 0x1427f989f: mov rcx, rsi
    rcx = v5770;

    // 0x1427f98a2: shr rcx, 0x3c
    rcx = t88;

    // 0x1427f98a6: mov rax, rsi
    rax = v5770;

    // 0x1427f98a9: shr rax, 0x20
    rax = t89;

    // 0x1427f98ad: shr rax, cl
    rax = t90;

    // 0x1427f98b0: xor rax, rsi
    rax = t91;

    // 0x1427f98b3: imul rax, rdx
    rax = t92;

    // 0x1427f98b7: xor rax, r9
    rax = t93;

    // 0x1427f98c4: mov rsi, r14
    rsi = v4586;

    // 0x1427f98c7: xor rsi, rdx
    rsi = t94;

    // 0x1427f98ca: imul rsi, rdx
    rsi = t95;

    // 0x1427f98ce: mov rcx, rsi
    rcx = v5828;

    // 0x1427f98d1: shr rcx, 0x3c
    rcx = t96;

    // 0x1427f98d5: mov rdi, rsi
    rdi = v5828;

    // 0x1427f98d8: shr rdi, 0x20
    rdi = t97;

    // 0x1427f98dc: shr rdi, cl
    rdi = t98;

    // 0x1427f98e9: xor rcx, rax
    rcx = t99;

    // 0x1427f98ec: xor rdi, rsi
    rdi = t100;

    // 0x1427f98ef: imul rdi, rdx
    rdi = t101;

    // 0x1427f98f3: xor rdi, r9
    rdi = t102;

    // 0x1427f9900: xor rdx, rdi
    rdx = t103;

    // 0x1427f9903: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3042;

    // 0x1427f990c: mov r10, r11
    r10 = v5436;

    // 0x1427f9919: sub rax, r8
    rax = t104;

    // 0x1427f9927: or rdx, rcx
    rdx = t105;

    // 0x1427f992a: sete dl
    rdx = t106;

    // 0x1427f992d: and dl, sil
    rdx = t107;

    // 0x1427f9941: mov rdi, r14
    rdi = v4586;

    // 0x1427f9944: xor rdi, rsi
    rdi = t108;

    // 0x1427f9947: imul rdi, rsi
    rdi = t109;

    // 0x1427f994b: mov rcx, rdi
    rcx = v5971;

    // 0x1427f994e: shr rcx, 0x3c
    rcx = t110;

    // 0x1427f9952: mov r11, rdi
    r11 = v5971;

    // 0x1427f9955: shr r11, 0x20
    r11 = t111;

    // 0x1427f9959: shr r11, cl
    r11 = t112;

    // 0x1427f995c: xor r11, rdi
    r11 = t113;

    // 0x1427f995f: imul r11, rsi
    r11 = t114;

    // 0x1427f9963: xor r11, r9
    r11 = t115;

    // 0x1427f9978: sete sil
    rsi = t116;

    // 0x1427f9981: mov rbx, rsi
    rbx = v6034;

    // 0x1427f9992: mov rsi, r14
    rsi = v4586;

    // 0x1427f9995: xor rsi, rdx
    rsi = t117;

    // 0x1427f9998: imul rsi, rdx
    rsi = t118;

    // 0x1427f999c: mov rcx, rsi
    rcx = v6065;

    // 0x1427f999f: shr rcx, 0x3c
    rcx = t119;

    // 0x1427f99a3: mov rdi, rsi
    rdi = v6065;

    // 0x1427f99a6: shr rdi, 0x20
    rdi = t120;

    // 0x1427f99aa: shr rdi, cl
    rdi = t121;

    // 0x1427f99ad: xor rdi, rsi
    rdi = t122;

    // 0x1427f99b0: imul rdi, rdx
    rdi = t123;

    // 0x1427f99b4: xor rdi, r9
    rdi = t124;

    // 0x1427f99be: mov rcx, rdi
    rcx = v6105;

    // 0x1427f99c1: sub rcx, r8
    rcx = t125;

    // 0x1427f99c4: sub rcx, rax
    rcx = v6125;

    // 0x1427f99d1: add r12, rcx
    r12 = t126;

    // 0x1427f99de: mov r11, qword ptr [rbp - 0x78]
    r11 = v4573;

    // 0x1427f99e2: mov rsi, r11
    rsi = v6153;

    // 0x1427f99e5: xor rsi, rdx
    rsi = t127;

    // 0x1427f99e8: imul rsi, rdx
    rsi = t128;

    // 0x1427f99ec: mov rcx, rsi
    rcx = v6164;

    // 0x1427f99ef: shr rcx, 0x3c
    rcx = t129;

    // 0x1427f99f3: mov r13, rsi
    r13 = v6164;

    // 0x1427f99f6: shr r13, 0x20
    r13 = t130;

    // 0x1427f99fa: shr r13, cl
    r13 = t131;

    // 0x1427f9a07: mov r9, r11
    r9 = v6153;

    // 0x1427f9a0a: mov r14, r11
    r14 = v6153;

    // 0x1427f9a0d: xor r9, rdi
    r9 = t132;

    // 0x1427f9a10: imul r9, rdi
    r9 = t133;

    // 0x1427f9a14: mov rcx, r9
    rcx = v6206;

    // 0x1427f9a17: shr rcx, 0x3c
    rcx = t134;

    // 0x1427f9a1b: mov r11, r9
    r11 = v6206;

    // 0x1427f9a1e: shr r11, 0x20
    r11 = t135;

    // 0x1427f9a22: shr r11, cl
    r11 = t136;

    // 0x1427f9a25: xor r13, rsi
    r13 = t137;

    // 0x1427f9a28: imul r13, rdx
    r13 = t138;

    // 0x1427f9a2c: xor r11, r9
    r11 = t139;

    // 0x1427f9a2f: imul r11, rdi
    r11 = t140;

    // 0x1427f9a33: xor r11, r13
    r11 = t141;

    // 0x1427f9a40: xor rdx, r11
    rdx = t142;

    // 0x1427f9a4d: mov rdi, r14
    rdi = v6197;

    // 0x1427f9a50: xor rdi, rsi
    rdi = t143;

    // 0x1427f9a53: imul rdi, rsi
    rdi = t144;

    // 0x1427f9a57: mov rcx, rdi
    rcx = v6284;

    // 0x1427f9a5a: shr rcx, 0x3c
    rcx = t145;

    // 0x1427f9a5e: mov r9, rdi
    r9 = v6284;

    // 0x1427f9a61: shr r9, 0x20
    r9 = t146;

    // 0x1427f9a65: shr r9, cl
    r9 = t147;

    // 0x1427f9a68: xor r9, rdi
    r9 = t148;

    // 0x1427f9a6b: imul r9, rsi
    r9 = t149;

    // 0x1427f9a6f: xor r9, r13
    r9 = t150;

    // 0x1427f9a7c: xor rdi, r9
    rdi = t151;

    // 0x1427f9a89: mov r9, r14
    r9 = v6197;

    // 0x1427f9a8c: mov r15, r14
    r15 = v6197;

    // 0x1427f9a8f: xor r9, rsi
    r9 = t152;

    // 0x1427f9a92: imul r9, rsi
    r9 = t153;

    // 0x1427f9a96: mov rcx, r9
    rcx = v6353;

    // 0x1427f9a99: shr rcx, 0x3c
    rcx = t154;

    // 0x1427f9a9d: mov r11, r9
    r11 = v6353;

    // 0x1427f9aa0: shr r11, 0x20
    r11 = t155;

    // 0x1427f9aa4: shr r11, cl
    r11 = t156;

    // 0x1427f9aa7: or rdi, rdx
    rdi = t157;

    // 0x1427f9aaa: xor r11, r9
    r11 = t158;

    // 0x1427f9aad: imul r11, rsi
    r11 = t159;

    // 0x1427f9ab1: xor r11, r13
    r11 = t160;

    // 0x1427f9abe: xor rcx, r11
    rcx = t161;

    // 0x1427f9ac5: mov r9, qword ptr [rbp - 0x20]
    r9 = v3110;

    // 0x1427f9ad3: add rdx, r8
    rdx = v5740;

    // 0x1427f9ae0: sub rsi, rdx
    rsi = t162;

    // 0x1427f9aeb: mov rbx, r11
    rbx = v6451;

    // 0x1427f9af2: or rcx, rdi
    rcx = t163;

    // 0x1427f9afb: sete r14b
    r14 = t164;

    // 0x1427f9b0c: mov r9, r15
    r9 = v6344;

    // 0x1427f9b0f: xor r9, rdi
    r9 = t165;

    // 0x1427f9b12: imul r9, rdi
    r9 = t166;

    // 0x1427f9b16: mov rcx, r9
    rcx = v6499;

    // 0x1427f9b19: shr rcx, 0x3c
    rcx = t167;

    // 0x1427f9b1d: mov r11, r9
    r11 = v6499;

    // 0x1427f9b20: shr r11, 0x20
    r11 = t168;

    // 0x1427f9b24: shr r11, cl
    r11 = t169;

    // 0x1427f9b27: xor r11, r9
    r11 = t170;

    // 0x1427f9b2a: imul r11, rdi
    r11 = t171;

    // 0x1427f9b2e: xor r11, r13
    r11 = t172;

    // 0x1427f9b31: sub r11, r8
    r11 = t173;

    // 0x1427f9b34: sub r11, rax
    r11 = v6546;

    // 0x1427f9b37: sub r11, r12
    r11 = v6554;

    // 0x1427f9b3a: sub r11, rsi
    r11 = v6562;

    // 0x1427f9b47: add rax, r11
    rax = t174;

    // 0x1427f9b4a: add rdx, qword ptr [rbp - 0x50]
    rdx = t175;

    // 0x1427f9b4e: add rdx, rsi
    rdx = v6588;

    // 0x1427f9b5b: add rcx, rdx
    rcx = t176;

    // 0x1427f9b5e: mov rsi, rcx
    rsi = v6606;

    // 0x1427f9b6a: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4633;

    // 0x1427f9b71: mov rdx, r15
    rdx = v6633;

    // 0x1427f9b7f: add rsi, rax
    rsi = v6614;

    // 0x1427f9b89: mov rax, qword ptr [rbp - 0x80]
    rax = v4601;

    // 0x1427f9b8d: sub rax, rdx
    rax = v6678;

    // 0x1427f9b90: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5581;

    // 0x1427f9b94: or rcx, qword ptr [rbp - 0x48]
    rcx = t177;

    // 0x1427f9b98: imul rax, rcx
    rax = t178;

    // 0x1427f9b9c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4534;

    // 0x1427f9ba0: sub rsi, rdx
    rsi = v6701;

    // 0x1427f9ba3: add rdx, rax
    rdx = v6697;

    // 0x1427f9ba6: sub rsi, rax
    rsi = t179;

    // 0x1427f9ba9: mov r10, rbx
    r10 = v6457;

    // 0x1427f9bac: or r10, qword ptr [rbp - 0x40]
    r10 = v5916;

    // 0x1427f9bb0: or r10, qword ptr [rbp - 0x10]
    r10 = v6034;

    // 0x1427f9bb4: or r10, r14
    r10 = v6481;

    // 0x1427f9bbb: add rsi, rdx
    rsi = v6711;

    // 0x1427f9bc2: or r10, rcx
    r10 = v6690;

    // 0x1427f9bc5: mov rax, qword ptr [rbp - 0x30]
    rax = v4547;

    // 0x1427f9bc9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4588;

    // 0x1427f9bd0: sub rax, rcx
    rax = t180;

    // 0x1427f9bd3: imul rax, r10
    rax = t181;

    // 0x1427f9bd7: add rax, rcx
    rax = t182;

    // 0x1427f9be1: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4560;

    // 0x1427f9c07: mov r13, r14
    r13 = v6817;

    // 0x1427f9c14: mov r11, r15
    r11 = v6633;

    // 0x1427f9c40: or r12, rsi
    r12 = v6961;

    // 0x1427f9c49: mov rsi, r14
    rsi = v6817;

    // 0x1427f9c84: mov r9, qword ptr [rbp - 0x110]
    r9 = v3193;

    // 0x1427f9c8b: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4810;

    // 0x1427f9ccc: or r12, rax
    r12 = v7155;

    // 0x1427f9ccf: sub r14, r12
    r14 = v6817;

    // 0x1427f9cd2: imul r14, r10
    r14 = t183;

    // 0x1427f9cd6: add r14, r12
    r14 = v7186;

    // 0x1427f9cd9: mov r13, r14
    r13 = v7190;

    // 0x1427f9cdc: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4586;

    // 0x1427f9ce3: sub rbx, r12
    rbx = v7200;

    // 0x1427f9ce6: imul rbx, r10
    rbx = t184;

    // 0x1427f9cea: add rbx, r12
    rbx = v7210;

    // 0x1427f9ced: mov rax, qword ptr [rbp - 0xa0]
    rax = v5554;

    // 0x1427f9cf4: or rax, qword ptr [rbp - 0xa8]
    rax = t185;

    // 0x1427f9cfb: mov r9, qword ptr [rbp - 0x10]
    r9 = v6034;

    // 0x1427f9cff: mov r15, qword ptr [rbp - 0x40]
    r15 = v5916;

    // 0x1427f9d03: or r9, r15
    r9 = v7233;

    // 0x1427f9d0e: or rax, qword ptr [rbp - 0xb0]
    rax = t186;

    // 0x1427f9d15: setne al
    rax = t187;

    // 0x1427f9d18: or al, cl
    rax = t187;

    // 0x1427f9d1a: and al, dl
    rax = t188;

    // 0x1427f9d1c: movzx eax, al
    rax = t189;

    // 0x1427f9d1f: or rax, r9
    rax = v7278;

    // 0x1427f9d22: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3179;

    // 0x1427f9d26: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4027;

    // 0x1427f9d30: imul rcx, rax
    rcx = t190;

    // 0x1427f9d34: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4750;

    // 0x1427f9d3b: sub rdi, rdx
    rdi = t191;

    // 0x1427f9d3e: lea rax, [rcx + rdx]
    rax = t192;

    // 0x1427f9d42: sub rdi, rcx
    rdi = t193;

    // 0x1427f9d45: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6481;

    // 0x1427f9d49: or rcx, qword ptr [rbp - 0x38]
    rcx = v6451;

    // 0x1427f9d51: add rdi, rax
    rdi = v7313;

    // 0x1427f9d54: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4573;

    // 0x1427f9d58: mov ecx, esi
    rcx = t194;

    // 0x1427f9d5a: and ecx, r8d
    rcx = t195;

    // 0x1427f9d5d: lea eax, [rsi + 0x18]
    rax = t196;

    // 0x1427f9d60: and eax, r8d
    rax = t197;

    // 0x1427f9d63: mov rdx, rsi
    rdx = v7344;

    // 0x1427f9d66: mov r11, rsi
    r11 = v7344;

    // 0x1427f9d69: shr rdx, 0x1c
    rdx = t198;

    // 0x1427f9d6d: mov esi, edx
    rsi = t199;

    // 0x1427f9d6f: and esi, r8d
    rsi = t200;

    // 0x1427f9d74: adc edx, 0
    rdx = t201;

    // 0x1427f9d77: and r8d, edx
    r8 = t202;

    // 0x1427f9d7a: shl rdx, 0x1c
    rdx = t203;

    // 0x1427f9d7e: or rax, rdx
    rax = t204;

    // 0x1427f9d81: shr r11, 0x38
    r11 = t205;

    // 0x1427f9d88: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x1427f9d8c: mov r14, qword ptr [rbp - 0x90]
    r14 = v6659;

    // 0x1427f9d97: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6754;

    // 0x1427f9da0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6796;

    // 0x1427f9db6: adc r11b, 0
    r11 = t206;

    // 0x1427f9dcc: and rax, rcx
    rax = t207;

    // 0x1427f9dcf: movzx ecx, r11b
    rcx = t208;

    // 0x1427f9dd3: shl rcx, 0x38
    rcx = t209;

    // 0x1427f9dd7: or rax, rcx
    rax = t210;

    // 0x1427f9dda: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4601;

    // 0x1427f9dde: sub rcx, rax
    rcx = t211;

    // 0x1427f9de1: imul rcx, r10
    rcx = t212;

    // 0x1427f9de5: add rcx, rax
    rcx = t213;

    // 0x1427f9df0: mov rax, qword ptr [rbp - 0x100]
    rax = v4616;

    // 0x1427f9df7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4875;

    // 0x1427f9dfe: sub rax, rcx
    rax = v7586;

    // 0x1427f9e01: imul rax, r10
    rax = t214;

    // 0x1427f9e05: add rax, rcx
    rax = v7598;

    // 0x1427f9e35: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5581;

    // 0x1427f9e39: imul rax, rbx
    rax = t215;

    // 0x1427f9e3d: add rcx, rax
    rcx = t216;

    // 0x1427f9e4a: imul rax, rbx
    rax = t217;

    // 0x1427f9e58: add rdx, rax
    rdx = t218;

    // 0x1427f9e5f: add rdx, rcx
    rdx = v7664;

    // 0x1427f9e6a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5080;

    // 0x1427f9e6e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5650;

    // 0x1427f9e75: sub rcx, r11
    rcx = t219;

    // 0x1427f9e82: add rax, rcx
    rax = t220;

    // 0x1427f9e85: imul rax, rbx
    rax = t221;

    // 0x1427f9e93: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5243;

    // 0x1427f9eac: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x1427f9eb3: add rcx, rsi
    rcx = v7735;

    // 0x1427f9eb9: mov rdi, rsi
    rdi = v7745;

    // 0x1427f9ebc: sub rdi, rax
    rdi = t222;

    // 0x1427f9ec9: add r8, rdi
    r8 = t223;

    // 0x1427f9ed0: add rsi, qword ptr [rbp - 0xb8]
    rsi = t224;

    // 0x1427f9ed7: sub rsi, rax
    rsi = t225;

    // 0x1427f9eda: sub rsi, r8
    rsi = v7785;

    // 0x1427f9ee7: add rdi, rsi
    rdi = t226;

    // 0x1427f9eef: mov rsi, r11
    rsi = v7695;

    // 0x1427f9ef6: add rsi, rax
    rsi = t227;

    // 0x1427f9ef9: add rsi, r8
    rsi = v7825;

    // 0x1427f9f06: add rax, rsi
    rax = t228;

    // 0x1427f9f09: add rax, rdi
    rax = v7843;

    // 0x1427f9f1e: add rax, r10
    rax = v7870;

    // 0x1427f9f21: imul rax, qword ptr [rbp - 0x48]
    rax = v7872;

    // 0x1427f9f2c: imul rdx, rbx
    rdx = t229;

    // 0x1427f9f30: sub r10, rdx
    r10 = t230;

    // 0x1427f9f3d: add rsi, r10
    rsi = t231;

    // 0x1427f9f44: sub r10, rsi
    r10 = v7904;

    // 0x1427f9f51: add rdi, r10
    rdi = t232;

    // 0x1427f9f59: sub r10, rdi
    r10 = v7926;

    // 0x1427f9f66: add r8, r10
    r8 = t233;

    // 0x1427f9f71: add rcx, rdx
    rcx = t234;

    // 0x1427f9f74: add rcx, rsi
    rcx = v7978;

    // 0x1427f9f77: add rcx, rdi
    rcx = v7986;

    // 0x1427f9f7a: add rcx, r8
    rcx = v7994;

    // 0x1427f9f87: add rax, rcx
    rax = t235;

    // 0x1427f9f8a: add rax, r14
    rax = t236;

    // 0x1427f9f94: pop rbp
    rbp = v2057;

    // 0x1403dee70: mov rsp, r12
    rsp = v7444;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7459;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7472;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7198;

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
    r9 = v7214;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7336;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7567;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7602;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dee80: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x1403b11e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418abaee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418abaff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427f8fba: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427f8fd5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1427f8ffb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x39b3630439e3479;

    // 0x1427f8ffe: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1427f900e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x39b3630439e347a;

    // 0x1427f9042: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2897;

    // 0x1427f9067: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x1427f9071: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2966;

    // 0x1427f90b0: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xd89db9865852cb4c;

    // 0x1427f90b7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3042;

    // 0x1427f90e1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbc3318ca71d77202;

    // 0x1427f90eb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3110;

    // 0x1427f90fc: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x3c;
    *(uint8_t*)0x7fff001fedd6 = 0x98;
    *(uint8_t*)0x7fff001fedd5 = 0x48;
    *(uint8_t*)0x7fff001fedd4 = 0xc1;
    *(uint8_t*)0x7fff001fedd3 = 0x95;
    *(uint8_t*)0x7fff001fedd2 = 0x4a;
    *(uint8_t*)0x7fff001fedd1 = 0xe2;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1427f9128: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xdb;
    *(uint8_t*)0x7fff001fed26 = 0x79;
    *(uint8_t*)0x7fff001fed25 = 0xe2;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0xfe;
    *(uint8_t*)0x7fff001fed22 = 0x56;
    *(uint8_t*)0x7fff001fed21 = 0xd9;
    *(uint64_t*)0x7fff001fed20 = v3193;

    // 0x1427f9134: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3179;

    // 0x1427f9161: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1427f916c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3285;

    // 0x1427f9186: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3320;

    // 0x1427f91de: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f91e7: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f91f0: mov dword ptr [rbp - 0x28], r12d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1427f924e: cmp qword ptr [rbp - 0x30], r13
    *(bytes<0>*)<sym> = v3285;

    // 0x1427f9256: cmp rsi, r13
    *(bytes<0>*)<sym> = v3349;

    // 0x1427f925e: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9275: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9296: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1427f92a9: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f92ed: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x2e;

    // 0x1427f9301: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f930b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9328: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9335: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9350: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xe5;
    *(uint8_t*)0x7fff001fed2e = 0xed;
    *(uint8_t*)0x7fff001fed2d = 0x4c;
    *(uint8_t*)0x7fff001fed2c = 0xf;
    *(uint8_t*)0x7fff001fed2b = 0x95;
    *(uint8_t*)0x7fff001fed2a = 0x73;
    *(uint8_t*)0x7fff001fed29 = 0x40;
    *(uint64_t*)0x7fff001fed28 = v4027;

    // 0x1427f938d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4089;

    // 0x1427f93a7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4120;

    // 0x1427f93b7: mov ebx, r11d
    *(bytes<0>*)<sym> = t321;

    // 0x1427f93ba: and ebx, esi
    *(bytes<0>*)<sym> = t322;

    // 0x1427f93e8: lea ecx, [r12 + r11]
    *(bytes<0>*)<sym> = t321;

    // 0x1427f9401: and edx, esi
    *(bytes<0>*)<sym> = t323;

    // 0x1427f9403: and ecx, esi
    *(bytes<0>*)<sym> = t323;

    // 0x1427f9413: lea edi, [r8 + r9]
    *(bytes<0>*)<sym> = t324;

    // 0x1427f9417: and r9d, esi
    *(bytes<0>*)<sym> = t325;

    // 0x1427f941c: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9423: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f942d: and r10d, esi
    *(bytes<0>*)<sym> = t326;

    // 0x1427f9435: and esi, edi
    *(bytes<0>*)<sym> = t327;

    // 0x1427f9463: cmp r9d, r10d
    *(bytes<0>*)<sym> = t328;

    // 0x1427f9470: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f947e: or r9d, r11d
    *(bytes<0>*)<sym> = t329;

    // 0x1427f9484: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f948e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xf4;
    *(uint8_t*)0x7fff001fede6 = 0x3b;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0xd;
    *(uint8_t*)0x7fff001fede3 = 0xe4;
    *(uint8_t*)0x7fff001fede2 = 0x56;
    *(uint8_t*)0x7fff001fede1 = 0xeb;
    *(uint64_t*)0x7fff001fede0 = v4521;

    // 0x1427f9496: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t330;
    *(uint8_t*)0x7fff001fee0e = t331;
    *(uint8_t*)0x7fff001fee0d = t332;
    *(uint8_t*)0x7fff001fee0c = t333;
    *(uint8_t*)0x7fff001fee0b = t334;
    *(uint8_t*)0x7fff001fee0a = t335;
    *(uint8_t*)0x7fff001fee09 = t336;
    *(uint64_t*)0x7fff001fee08 = v4534;

    // 0x1427f949e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t337;
    *(uint8_t*)0x7fff001fee06 = t338;
    *(uint8_t*)0x7fff001fee05 = t339;
    *(uint8_t*)0x7fff001fee04 = t340;
    *(uint8_t*)0x7fff001fee03 = t341;
    *(uint8_t*)0x7fff001fee02 = t342;
    *(uint8_t*)0x7fff001fee01 = t343;
    *(uint64_t*)0x7fff001fee00 = v4547;

    // 0x1427f94a6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4560;

    // 0x1427f94b1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t344;
    *(uint8_t*)0x7fff001fedbe = t345;
    *(uint8_t*)0x7fff001fedbd = t346;
    *(uint8_t*)0x7fff001fedbc = t347;
    *(uint8_t*)0x7fff001fedbb = t348;
    *(uint8_t*)0x7fff001fedba = t349;
    *(uint8_t*)0x7fff001fedb9 = t350;
    *(uint64_t*)0x7fff001fedb8 = v4573;

    // 0x1427f94c3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t351;
    *(uint8_t*)0x7fff001fed66 = t352;
    *(uint8_t*)0x7fff001fed65 = t353;
    *(uint8_t*)0x7fff001fed64 = t354;
    *(uint8_t*)0x7fff001fed63 = t355;
    *(uint8_t*)0x7fff001fed62 = t356;
    *(uint8_t*)0x7fff001fed61 = t357;
    *(uint64_t*)0x7fff001fed60 = v4588;

    // 0x1427f94d1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t358;
    *(uint8_t*)0x7fff001fedb6 = t359;
    *(uint8_t*)0x7fff001fedb5 = t360;
    *(uint8_t*)0x7fff001fedb4 = t361;
    *(uint8_t*)0x7fff001fedb3 = t362;
    *(uint8_t*)0x7fff001fedb2 = t363;
    *(uint8_t*)0x7fff001fedb1 = t364;
    *(uint64_t*)0x7fff001fedb0 = v4601;

    // 0x1427f94e3: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t365;
    *(uint8_t*)0x7fff001fed36 = t366;
    *(uint8_t*)0x7fff001fed35 = t367;
    *(uint8_t*)0x7fff001fed34 = t368;
    *(uint8_t*)0x7fff001fed33 = t369;
    *(uint8_t*)0x7fff001fed32 = t370;
    *(uint8_t*)0x7fff001fed31 = t371;
    *(uint64_t*)0x7fff001fed30 = v4616;

    // 0x1427f94fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4633;

    // 0x1427f9521: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9534: add edi, edx
    *(bytes<0>*)<sym> = t372;

    // 0x1427f9536: add edi, r9d
    *(bytes<0>*)<sym> = t373;

    // 0x1427f954f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t374;
    *(uint8_t*)0x7fff001fed3e = t375;
    *(uint8_t*)0x7fff001fed3d = t376;
    *(uint8_t*)0x7fff001fed3c = t377;
    *(uint8_t*)0x7fff001fed3b = t378;
    *(uint8_t*)0x7fff001fed3a = t379;
    *(uint8_t*)0x7fff001fed39 = t380;
    *(uint64_t*)0x7fff001fed38 = v4750;

    // 0x1427f957c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xe5;
    *(uint8_t*)0x7fff001fed56 = 0xed;
    *(uint8_t*)0x7fff001fed55 = 0x4c;
    *(uint8_t*)0x7fff001fed54 = 0xf;
    *(uint8_t*)0x7fff001fed53 = 0x95;
    *(uint8_t*)0x7fff001fed52 = 0x73;
    *(uint8_t*)0x7fff001fed51 = 0x40;
    *(uint64_t*)0x7fff001fed50 = v4810;

    // 0x1427f961d: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4875;

    // 0x1427f9663: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x4e;
    *(uint8_t*)0x7fff001fedde = 0x56;
    *(uint8_t*)0x7fff001feddd = 0xbe;
    *(uint8_t*)0x7fff001feddc = 0x34;
    *(uint8_t*)0x7fff001feddb = 0xf0;
    *(uint8_t*)0x7fff001fedda = 0x43;
    *(uint8_t*)0x7fff001fedd9 = 0x94;
    *(uint64_t*)0x7fff001fedd8 = v5080;

    // 0x1427f96b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x861751c00e1591f1;

    // 0x1427f96ec: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5243;

    // 0x1427f975e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t381;
    *(uint8_t*)0x7fff001fed86 = t382;
    *(uint8_t*)0x7fff001fed85 = t383;
    *(uint8_t*)0x7fff001fed84 = t384;
    *(uint8_t*)0x7fff001fed83 = t385;
    *(uint8_t*)0x7fff001fed82 = t386;
    *(uint8_t*)0x7fff001fed81 = t387;
    *(uint64_t*)0x7fff001fed80 = v5374;

    // 0x1427f977c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t388;
    *(uint8_t*)0x7fff001fed8e = t389;
    *(uint8_t*)0x7fff001fed8d = t390;
    *(uint8_t*)0x7fff001fed8c = t391;
    *(uint8_t*)0x7fff001fed8b = t392;
    *(uint8_t*)0x7fff001fed8a = t393;
    *(uint8_t*)0x7fff001fed89 = t394;
    *(uint64_t*)0x7fff001fed88 = v5414;

    // 0x1427f9795: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5442;

    // 0x1427f97f4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t395;
    *(uint8_t*)0x7fff001fed96 = t396;
    *(uint8_t*)0x7fff001fed95 = t397;
    *(uint8_t*)0x7fff001fed94 = t398;
    *(uint8_t*)0x7fff001fed93 = t399;
    *(uint8_t*)0x7fff001fed92 = t400;
    *(uint8_t*)0x7fff001fed91 = t401;
    *(uint64_t*)0x7fff001fed90 = v5554;

    // 0x1427f9803: movzx ecx, cl
    *(bytes<0>*)<sym> = t402;
    *(bytes<0>*)<sym> = t403;

    // 0x1427f9806: and edx, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x1427f980b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t405;
    *(uint8_t*)0x7fff001fee1e = t406;
    *(uint8_t*)0x7fff001fee1d = t407;
    *(uint8_t*)0x7fff001fee1c = t408;
    *(uint8_t*)0x7fff001fee1b = t409;
    *(uint8_t*)0x7fff001fee1a = t410;
    *(uint8_t*)0x7fff001fee19 = t411;
    *(uint64_t*)0x7fff001fee18 = v5581;

    // 0x1427f983b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t412;
    *(uint8_t*)0x7fff001fed76 = t413;
    *(uint8_t*)0x7fff001fed75 = t414;
    *(uint8_t*)0x7fff001fed74 = t415;
    *(uint8_t*)0x7fff001fed73 = t416;
    *(uint8_t*)0x7fff001fed72 = t417;
    *(uint8_t*)0x7fff001fed71 = t418;
    *(uint64_t*)0x7fff001fed70 = v5650;

    // 0x1427f991f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5916;

    // 0x1427f993a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v4586;

    // 0x1427f9970: cmp r11, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x1427f9984: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6034;

    // 0x1427f99b7: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t427;
    *(uint8_t*)0x7fff001fed7e = t428;
    *(uint8_t*)0x7fff001fed7d = t429;
    *(uint8_t*)0x7fff001fed7c = t430;
    *(uint8_t*)0x7fff001fed7b = t431;
    *(uint8_t*)0x7fff001fed7a = t432;
    *(uint8_t*)0x7fff001fed79 = t433;
    *(uint64_t*)0x7fff001fed78 = v6105;

    // 0x1427f9aee: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6451;

    // 0x1427f9b77: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6481;

    // 0x1427f9b82: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t434;
    *(uint8_t*)0x7fff001feda6 = t435;
    *(uint8_t*)0x7fff001feda5 = t436;
    *(uint8_t*)0x7fff001feda4 = t437;
    *(uint8_t*)0x7fff001feda3 = t438;
    *(uint8_t*)0x7fff001feda2 = t439;
    *(uint8_t*)0x7fff001feda1 = t440;
    *(uint64_t*)0x7fff001feda0 = v6659;

    // 0x1427f9bbe: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t441;
    *(uint8_t*)0x7fff001fee0e = t442;
    *(uint8_t*)0x7fff001fee0d = t443;
    *(uint8_t*)0x7fff001fee0c = t444;
    *(uint8_t*)0x7fff001fee0b = t445;
    *(uint8_t*)0x7fff001fee0a = t446;
    *(uint8_t*)0x7fff001fee09 = t447;
    *(uint64_t*)0x7fff001fee08 = v6754;

    // 0x1427f9bda: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v6796;

    // 0x1427f9c24: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9c2b: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1427f9c5a: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9c64: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f9c75: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffa0000;

    // 0x1427f9c92: mov qword ptr [rdi + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v7069;

    // 0x1427f9c9c: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0xffa0000;

    // 0x1427f9d1c: movzx eax, al
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x1427f9d58: mov ecx, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1427f9d5a: and ecx, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x1427f9d5d: lea eax, [rsi + 0x18]
    *(bytes<0>*)<sym> = t459;

    // 0x1427f9d60: and eax, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x1427f9d6d: mov esi, edx
    *(bytes<0>*)<sym> = t461;

    // 0x1427f9d6f: and esi, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x1427f9d72: cmp eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1427f9d74: adc edx, 0
    *(bytes<0>*)<sym> = t464;

    // 0x1427f9d77: and r8d, edx
    *(bytes<0>*)<sym> = t465;

    // 0x1427f9d85: cmp r8d, esi
    *(bytes<0>*)<sym> = t466;

    // 0x1427f9d93: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t467;
    *(uint8_t*)0x7fff001fee46 = t468;
    *(uint8_t*)0x7fff001fee45 = t469;
    *(uint8_t*)0x7fff001fee44 = t470;
    *(uint8_t*)0x7fff001fee43 = t471;
    *(uint8_t*)0x7fff001fee42 = t472;
    *(uint8_t*)0x7fff001fee41 = t473;
    *(uint64_t*)0x7fff001fee40 = v7446;

    // 0x1427f9d9b: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v7459;

    // 0x1427f9da4: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t481;
    *(uint8_t*)0x7fff001fee76 = t482;
    *(uint8_t*)0x7fff001fee75 = t483;
    *(uint8_t*)0x7fff001fee74 = t484;
    *(uint8_t*)0x7fff001fee73 = t485;
    *(uint8_t*)0x7fff001fee72 = t486;
    *(uint8_t*)0x7fff001fee71 = t487;
    *(uint64_t*)0x7fff001fee70 = v7472;

    // 0x1427f9da9: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t488;
    *(uint8_t*)0x7fff001fee8e = t489;
    *(uint8_t*)0x7fff001fee8d = t490;
    *(uint8_t*)0x7fff001fee8c = t491;
    *(uint8_t*)0x7fff001fee8b = t492;
    *(uint8_t*)0x7fff001fee8a = t493;
    *(uint8_t*)0x7fff001fee89 = t494;
    *(uint64_t*)0x7fff001fee88 = v7198;

    // 0x1427f9dae: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t495;
    *(uint8_t*)0x7fff001fef2e = t496;
    *(uint8_t*)0x7fff001fef2d = t497;
    *(uint8_t*)0x7fff001fef2c = t498;
    *(uint8_t*)0x7fff001fef2b = t499;
    *(uint8_t*)0x7fff001fef2a = t500;
    *(uint8_t*)0x7fff001fef29 = t501;
    *(uint64_t*)0x7fff001fef28 = v7214;

    // 0x1427f9dba: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t502;
    *(uint8_t*)0x7fff001fef36 = t503;
    *(uint8_t*)0x7fff001fef35 = t504;
    *(uint8_t*)0x7fff001fef34 = t505;
    *(uint8_t*)0x7fff001fef33 = t506;
    *(uint8_t*)0x7fff001fef32 = t507;
    *(uint8_t*)0x7fff001fef31 = t508;
    *(uint64_t*)0x7fff001fef30 = v7336;

    // 0x1427f9dcf: movzx ecx, r11b
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x1427f9de8: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
    *(uint64_t*)0x7fff001fef60 = v7567;

    // 0x1427f9e08: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v7602;

    // 0x1427f9e62: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t525;
    *(uint8_t*)0x7fff001fefde = t526;
    *(uint8_t*)0x7fff001fefdd = t527;
    *(uint8_t*)0x7fff001fefdc = t528;
    *(uint8_t*)0x7fff001fefdb = t529;
    *(uint8_t*)0x7fff001fefda = t530;
    *(uint8_t*)0x7fff001fefd9 = t531;
    *(uint64_t*)0x7fff001fefd8 = v7676;

    // 0x1427f9f0c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t532;
    *(uint8_t*)0x7fff001fefe6 = t533;
    *(uint8_t*)0x7fff001fefe5 = t534;
    *(uint8_t*)0x7fff001fefe4 = t535;
    *(uint8_t*)0x7fff001fefe3 = t536;
    *(uint8_t*)0x7fff001fefe2 = t537;
    *(uint8_t*)0x7fff001fefe1 = t538;
    *(uint64_t*)0x7fff001fefe0 = v7851;

    // 0x1403dee73: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1403dee78;

    // 0x1403dee80: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1403dee84;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t539;
    *(uint8_t*)0xe5ed4c0f957340ae = t539;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t540;
    *(uint8_t*)0xe5ed4c0f957340ae = t540;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t541;
    *(uint8_t*)0xe5ed4c0f957340ae = t541;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t542;
    *(uint8_t*)0xe5ed4c0f957340ae = t542;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t543;
    *(uint8_t*)0xe5ed4c0f957340ae = t543;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t544;
    *(uint8_t*)0xe5ed4c0f957340ae = t544;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t545;
    *(uint8_t*)0xe5ed4c0f957340ae = t545;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t546;
    *(uint8_t*)0xe5ed4c0f957340ae = t546;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t547;
    *(uint8_t*)0xe5ed4c0f957340ae = t547;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t548;
    *(uint8_t*)0xe5ed4c0f957340ae = t548;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t549;
    *(uint8_t*)0xe5ed4c0f957340ae = t549;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t550;
    *(uint8_t*)0xe5ed4c0f957340ae = t550;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t551;
    *(uint8_t*)0xe5ed4c0f957340ae = t551;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t552;
    *(uint8_t*)0xe5ed4c0f957340ae = t552;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t553;
    *(uint8_t*)0xe5ed4c0f957340ae = t553;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t554;
    *(uint8_t*)0xe5ed4c0f957340ae = t554;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t555;
    *(uint8_t*)0xe5ed4c0f957340ae = t555;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t556;
    *(uint8_t*)0xe5ed4c0f957340ae = t556;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t557;
    *(uint8_t*)0xe5ed4c0f957340ae = t557;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t558;
    *(uint8_t*)0xe5ed4c0f957340ae = t558;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t559;
    *(uint8_t*)0xe5ed4c0f957340ae = t559;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t560;
    *(uint8_t*)0xe5ed4c0f957340ae = t560;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t561;
    *(uint8_t*)0xe5ed4c0f957340ae = t561;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t562;
    *(uint8_t*)0xe5ed4c0f957340ae = t562;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t563;
    *(uint8_t*)0xe5ed4c0f957340ae = t563;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t564;
    *(uint8_t*)0xe5ed4c0f957340ae = t564;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t565;
    *(uint8_t*)0xe5ed4c0f957340ae = t565;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t566;
    *(uint8_t*)0xe5ed4c0f957340ae = t566;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t567;
    *(uint8_t*)0xe5ed4c0f957340ae = t567;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t568;
    *(uint8_t*)0xe5ed4c0f957340ae = t568;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t569;
    *(uint8_t*)0xe5ed4c0f957340ae = t569;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t570;
    *(uint8_t*)0xe5ed4c0f957340ae = t570;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t571;
    *(uint8_t*)0xe5ed4c0f957340ae = t571;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t572;
    *(uint8_t*)0xe5ed4c0f957340ae = t572;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t573;
    *(uint8_t*)0xe5ed4c0f957340ae = t573;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t574;
    *(uint8_t*)0xe5ed4c0f957340ae = t574;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t575;
    *(uint8_t*)0xe5ed4c0f957340ae = t575;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t576;
    *(uint8_t*)0xe5ed4c0f957340ae = t576;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t577;
    *(uint8_t*)0xe5ed4c0f957340ae = t577;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t578;
    *(uint8_t*)0xe5ed4c0f957340ae = t578;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t579;
    *(uint8_t*)0xe5ed4c0f957340ae = t579;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t580;
    *(uint8_t*)0xe5ed4c0f957340ae = t580;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t581;
    *(uint8_t*)0xe5ed4c0f957340ae = t581;
```
