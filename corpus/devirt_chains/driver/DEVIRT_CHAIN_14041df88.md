# Devirtualized pseudocode — chain driver_14041df88

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041df88` |
| seed | `0xeaba464af524f1bf` |
| insns_emulated | `1190` |
| expected_insns | `1026` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1051 |
| raw mem_writes | 1463 |
| stmts after lifting | 2514 |
| constant-only writes before fold | 1302 |
| constant-only writes after fold  | 1302 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 727 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3553 ^ v3551)
    t2 = (v3557 * v3551)
    t3 = (v3568 >> 0x3c)
    t4 = (v3577 >> 0x20)
    t5 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
    t6 = (v3595 ^ v3593)
    t7 = (v3597 * v3593)
    t8 = (v3608 >> 0x3c)
    t9 = (v3628 >> 0x20)
   t10 = (v3630 >> (zext<64>(extract<7:0>(v3610)) & 0x3f))
   t11 = (v3586 ^ v3564)
   t12 = (v3644 * v3551)
   t13 = (v3637 ^ v3604)
   t14 = (v3655 * v3593)
   t15 = (v3662 ^ v3651)
   t16 = (v3673 ^ v3666)
   t17 = (v3695 ^ v3682)
   t18 = (v3697 * v3682)
   t19 = (v3708 >> 0x3c)
   t20 = (v3717 >> 0x20)
   t21 = (v3719 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
   t22 = (v3726 ^ v3704)
   t23 = (v3733 * v3682)
   t24 = (v3740 ^ v3651)
   t25 = (v3762 ^ v3744)
   t26 = (v3773 ^ v3771)
   t27 = (v3775 * v3771)
   t28 = (v3786 >> 0x3c)
   t29 = (v3795 >> 0x20)
   t30 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t31 = (v3764 | v3675)
   t32 = (v3804 ^ v3782)
   t33 = (v3818 * v3771)
   t34 = (v3825 ^ v3651)
   t35 = (v3836 ^ v3829)
   t36 = (v3838 | v3811)
   t37 = concat(0x0, ((v3871 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4062)
   t39 = (v4249 | v4231)
   t40 = (v4274 * v4256)
   t41 = (v4280 + v4276)
   t42 = (v4294 + v2055)
   t43 = (v4282 * v2059)
   t44 = zext<?>(v4708)
   t45 = zext<?>(v4717)
   t46 = zext<?>(v4732)
   t47 = zext<?>(v4741)
   t48 = (v4425 + v4802)
   t49 = (v5369 ^ v5365)
   t50 = (v5371 * v5365)
   t51 = (v5382 >> 0x3c)
   t52 = (v5391 >> 0x20)
   t53 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
   t54 = (v5400 ^ v5378)
   t55 = (v5425 * v5365)
   t56 = (v5438 ^ v5436)
   t57 = (v5440 * v5436)
   t58 = (v5451 >> 0x3c)
   t59 = (v5460 >> 0x20)
   t60 = (v5462 >> (zext<64>(extract<7:0>(v5453)) & 0x3f))
   t61 = (v5469 ^ v5447)
   t62 = (v5476 * v5436)
   t63 = (v5483 ^ v5432)
   t64 = (v5494 ^ v5487)
   t65 = (v5505 ^ v5503)
   t66 = (v5507 * v5503)
   t67 = (v5518 >> 0x3c)
   t68 = (v5527 >> 0x20)
   t69 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
   t70 = (v5536 ^ v5514)
   t71 = (v5543 * v5503)
   t72 = (v5550 ^ v5432)
   t73 = (v5563 ^ v5561)
   t74 = (v5565 * v5561)
   t75 = (v5576 >> 0x3c)
   t76 = (v5585 >> 0x20)
   t77 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
   t78 = (v5601 ^ v5554)
   t79 = (v5603 | v5496)
   t80 = (v5594 ^ v5572)
   t81 = (v5617 * v5561)
   t82 = (v5624 ^ v5432)
   t83 = (v5635 ^ v5628)
   t84 = (v5637 | v5610)
   t85 = concat(0x0, ((v5714 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5720)
   t87 = (v5743 ^ v5741)
   t88 = (v5745 * v5741)
   t89 = (v5756 >> 0x3c)
   t90 = (v5765 >> 0x20)
   t91 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
   t92 = (v5774 ^ v5752)
   t93 = (v5781 * v5741)
   t94 = (v5788 ^ v5432)
   t95 = (v5818 - v5810)
   t96 = (v5828 + v5820)
   t97 = (v5830 * v5728)
   t98 = (v5844 ^ v5842)
   t99 = (v5846 * v5842)
  t100 = (v5857 >> 0x3c)
  t101 = (v5866 >> 0x20)
  t102 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
  t103 = (v5838 + v5810)
  t104 = (v5875 ^ v5853)
  t105 = (v5890 * v5842)
  t106 = (v5897 ^ v3651)
  t107 = (v5941 - v5882)
  t108 = (v5955 - v5882)
  t109 = (v5957 - v5951)
  t110 = (v6013 + v5965)
  t111 = (v6015 * v6052)
  t112 = (v5951 + v6054)
  t113 = (v6058 + v5882)
  t114 = (v6068 - v5882)
  t115 = (v6070 - v5951)
  t116 = (v6078 - v6054)
  t117 = (v6094 - v6060)
  t118 = (v6086 - v6104)
  t119 = (v6116 + v6108)
  t120 = (v6060 + v4334)
  t121 = (v6126 + v6104)
  t122 = (v6134 + v6146)
  t123 = zext<?>(v6179)
  t124 = zext<?>(v6182)
  t125 = zext<?>(v6192)
  t126 = zext<?>(v6195)
  t127 = zext<?>(v6203)
  t128 = zext<?>(v6212)
  t129 = zext<?>(v6221)
  t130 = zext<?>(v6229)
  t131 = zext<?>(v6238)
  t132 = zext<?>(v6241)
  t133 = zext<?>(v6250)
  t134 = (v6258 >> 0x19)
  t135 = zext<?>(v6267)
  t136 = zext<?>(v6270)
  t137 = (v6278 >> 0x18)
  t138 = zext<?>(v6287)
  t139 = concat(0x0, (((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6328)
  t141 = zext<?>(v6331)
  t142 = zext<?>(v6342)
  t143 = zext<?>(v6351)
  t144 = (v6352 << 0x19)
  t145 = (v6251 | v6362)
  t146 = zext<?>(v6376)
  t147 = zext<?>(v6384)
  t148 = (v6392 >> 0x32)
  t149 = (v6401 >> 0x31)
  t150 = zext<?>(v6410)
  t151 = zext<?>(v6425)
  t152 = concat(0x0, ((v6431 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6435)
  t154 = concat(0x0, (((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6483)
  t156 = zext<?>(v6491)
  t157 = concat(extract<63:16>(v6394), (extract<15:0>(v6394) + zext<?>(v6501)))
  t158 = zext<?>(v6515)
  t159 = (v6524 & v6369)
  t160 = zext<?>(v6533)
  t161 = (v6534 << 0x32)
  t162 = (v6526 | v6542)
  t163 = zext<?>(v6571)
  t164 = zext<?>(v6574)
  t165 = zext<?>(v6582)
  t166 = zext<?>(v6591)
  t167 = zext<?>(v6596)
  t168 = (v6605 >> 0x19)
  t169 = zext<?>(v6614)
  t170 = (v6622 | v5692)
  t171 = (v6642 | v6052)
  t172 = (v6644 | v6624)
  t173 = (v6651 | v3267)
  t174 = (v6676 - v6556)
  t175 = (v6678 * v6658)
  t176 = zext<?>(v6703)
  t177 = zext<?>(v6706)
  t178 = zext<?>(v6714)
  t179 = zext<?>(v6722)
  t180 = (v6730 >> 0x1a)
  t181 = (v6739 >> 0x1a)
  t182 = zext<?>(v6748)
  t183 = zext<?>(v6751)
  t184 = concat(0x0, (((~(v6768) & ~(v6772)) == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((~(v6785) & ~(v6789)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6793)
  t187 = zext<?>(v6804)
  t188 = zext<?>(v6812)
  t189 = zext<?>(v6821)
  t190 = zext<?>(v6830)
  t191 = (v6822 << 0x1a)
  t192 = (v6723 | v6838)
  t193 = (v6569 >> 0x33)
  t194 = (v6177 >> 0x33)
  t195 = zext<?>(v6870)
  t196 = (v6852 >> 0x34)
  t197 = (v6861 >> 0x34)
  t198 = concat(0x0, (((~(v6901) & ~(v6905)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6926)
  t200 = concat(0x0, ((v6947 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6951)
  t202 = zext<?>(v6959)
  t203 = concat(0x0, (((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v6984)
  t205 = zext<?>(v6993)
  t206 = concat(0x0, ((v7014 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7018)
  t208 = zext<?>(v7026)
  t209 = zext<?>(v7034)
  t210 = zext<?>(v7043)
  t211 = zext<?>(v7052)
  t212 = zext<?>(v7061)
  t213 = (v7070 & v6845)
  t214 = (v7062 << 0x34)
  t215 = (v7072 - v7086)
  t216 = (v7088 + v7079)
  t217 = (v7086 + v7104)
  t218 = (v7096 - v7104)
  t219 = (v7124 + v7106)
  t220 = (v7184 - v3109)
  t221 = (v7186 - v7166)
  t222 = (v7202 + v7194)
  t223 = (v7232 - v7225)
  t224 = (v7234 * v6658)
  t225 = (v7295 - v7287)
  t226 = (v7305 + v7297)
  t227 = (v7307 * v7315)
  t228 = (v7323 - v7317)
  t229 = (v7356 - v7287)
  t230 = (v7358 - v7317)
  t231 = (v7366 - v7341)
  t232 = (v7382 + v7374)
  t233 = (v7416 | v7315)
  t234 = (v7442 * v7423)
  t235 = (v7425 | v7122)
  t236 = (v7461 - v7246)
  t237 = (v7122 | v7492)
  t238 = (v7392 * v7492)
  t239 = (v7432 - v7450)
  t240 = (v7524 + v7516)
  t241 = (v7516 - v7534)
  t242 = (v7546 + v7538)
  t243 = (v7548 + 0x4bf91)
  t244 = (v7556 * v7492)
  t245 = (v7492 | v7396)
  t246 = (v7579 | v7454)
  t247 = (v7617 * v7588)
  t248 = (v7609 + v7619)
  t249 = (v7670 - v7663)
  t250 = (v7672 * v7588)
  t251 = (v7680 + v7663)
  t252 = (v7715 | v7586)
  t253 = (v7717 * v7707)
  t254 = (v7705 + v7724)
  t255 = (v7738 - v7728)
  t256 = (v7707 - v7736)
  t257 = (v7728 + v7748)
  t258 = (v7752 - v7748)
  t259 = (v7768 * v7494)
  t260 = (v7776 + v7760)
  t261 = (v7799 + v4300)
  t262 = (v7801 * v4256)
  t263 = (v7821 + v7809)
  t264 = (v7861 + v7242)
  t265 = (v7877 + v7869)
  t266 = (v7879 + v7477)
  t267 = (v7910 - v7317)
  t268 = (v7918 - v7926)
  t269 = (v7928 - v7936)
  t270 = (v7948 + v7946)
  t271 = (v7958 + v7317)
  t272 = (v7966 + v7926)
  t273 = (v7974 + v7936)
  t274 = (v7990 + v7982)
  t275 = (v7538 - v8031)
  t276 = (v8041 + v8033)
  t277 = (v8033 - v8051)
  t278 = (v8063 + v8055)
  t279 = (v8085 + v7450)
  t280 = (v8093 + v7534)
  t281 = (v8101 + v8031)
  t282 = (v8109 + v8051)
  t283 = (v8133 + v8125)
  t284 = (v8135 + v6156)
  t285 = (v8329 * v8327)
  t286 = (v8335 >> 0x20)
  t287 = (v8344 >> 0x3c)
  t288 = (v8353 >> (zext<64>(extract<7:0>(v8346)) & 0x3f))
  t289 = (v8355 ^ v8331)
  t290 = (v8370 * v8327)
  t291 = (v8377 ^ v8325)
  t292 = (v8337 >> (zext<64>(extract<7:0>(v8346)) & 0x3f))
  t293 = (v8388 ^ v8331)
  t294 = (v8395 * v8327)
  t295 = (v8402 ^ v8325)
  t296 = (v8413 * v8406)
  t297 = (v8419 ^ v8415)
  t298 = (v8445 * v8381)
  t299 = -(v8447)
  t300 = (v8478 * v8406)
  t301 = (v8484 ^ v8480)
  t302 = (v8493 * v8381)
  t303 = -(v8495)
  t304 = (v8421 + v8235)
  t305 = (v8530 * v8406)
  t306 = (v8536 ^ v8532)
  t307 = concat(extract<63:8>(v8545), 0x0)
  t308 = concat(extract<63:8>(v8545), 0x8)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2056)
  t338 = extract<55:48>(v2056)
  t339 = extract<47:40>(v2056)
  t340 = extract<39:32>(v2056)
  t341 = extract<31:24>(v2056)
  t342 = extract<23:16>(v2056)
  t343 = extract<15:8>(v2056)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2055)
  t359 = extract<55:48>(v2055)
  t360 = extract<47:40>(v2055)
  t361 = extract<39:32>(v2055)
  t362 = extract<31:24>(v2055)
  t363 = extract<23:16>(v2055)
  t364 = extract<15:8>(v2055)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v2403)
  t373 = extract<55:48>(v2403)
  t374 = extract<47:40>(v2403)
  t375 = extract<39:32>(v2403)
  t376 = extract<31:24>(v2403)
  t377 = extract<23:16>(v2403)
  t378 = extract<15:8>(v2403)
  t379 = extract<63:56>(v2059)
  t380 = extract<55:48>(v2059)
  t381 = extract<47:40>(v2059)
  t382 = extract<39:32>(v2059)
  t383 = extract<31:24>(v2059)
  t384 = extract<23:16>(v2059)
  t385 = extract<15:8>(v2059)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v3555)
  t394 = extract<55:48>(v3555)
  t395 = extract<47:40>(v3555)
  t396 = extract<39:32>(v3555)
  t397 = extract<31:24>(v3555)
  t398 = extract<23:16>(v3555)
  t399 = extract<15:8>(v3555)
  t400 = extract<63:56>(v3651)
  t401 = extract<55:48>(v3651)
  t402 = extract<47:40>(v3651)
  t403 = extract<39:32>(v3651)
  t404 = extract<31:24>(v3651)
  t405 = extract<23:16>(v3651)
  t406 = extract<15:8>(v3651)
  t407 = (extract<31:0>(v3873) & 0x1)
  t408 = extract<63:56>(v4063)
  t409 = extract<55:48>(v4063)
  t410 = extract<47:40>(v4063)
  t411 = extract<39:32>(v4063)
  t412 = extract<31:24>(v4062)
  t413 = extract<23:16>(v4062)
  t414 = extract<15:8>(v4062)
  t415 = extract<63:56>(v4256)
  t416 = extract<55:48>(v4256)
  t417 = extract<47:40>(v4256)
  t418 = extract<39:32>(v4256)
  t419 = extract<31:24>(v4256)
  t420 = extract<23:16>(v4256)
  t421 = extract<15:8>(v4256)
  t422 = extract<63:56>(v4300)
  t423 = extract<55:48>(v4300)
  t424 = extract<47:40>(v4300)
  t425 = extract<39:32>(v4300)
  t426 = extract<31:24>(v4300)
  t427 = extract<23:16>(v4300)
  t428 = extract<15:8>(v4300)
  t429 = extract<63:56>(v4319)
  t430 = extract<55:48>(v4319)
  t431 = extract<47:40>(v4319)
  t432 = extract<39:32>(v4319)
  t433 = extract<31:24>(v4319)
  t434 = extract<23:16>(v4319)
  t435 = extract<15:8>(v4319)
  t436 = extract<63:56>(v4347)
  t437 = extract<55:48>(v4347)
  t438 = extract<47:40>(v4347)
  t439 = extract<39:32>(v4347)
  t440 = extract<31:24>(v4347)
  t441 = extract<23:16>(v4347)
  t442 = extract<15:8>(v4347)
  t443 = extract<63:56>(v4360)
  t444 = extract<55:48>(v4360)
  t445 = extract<47:40>(v4360)
  t446 = extract<39:32>(v4360)
  t447 = extract<31:24>(v4360)
  t448 = extract<23:16>(v4360)
  t449 = extract<15:8>(v4360)
  t450 = extract<63:56>(v4386)
  t451 = extract<55:48>(v4386)
  t452 = extract<47:40>(v4386)
  t453 = extract<39:32>(v4386)
  t454 = extract<31:24>(v4386)
  t455 = extract<23:16>(v4386)
  t456 = extract<15:8>(v4386)
  t457 = extract<63:56>(v4399)
  t458 = extract<55:48>(v4399)
  t459 = extract<47:40>(v4399)
  t460 = extract<39:32>(v4399)
  t461 = extract<31:24>(v4399)
  t462 = extract<23:16>(v4399)
  t463 = extract<15:8>(v4399)
  t464 = extract<63:56>(v4412)
  t465 = extract<55:48>(v4412)
  t466 = extract<47:40>(v4412)
  t467 = extract<39:32>(v4412)
  t468 = extract<31:24>(v4412)
  t469 = extract<23:16>(v4412)
  t470 = extract<15:8>(v4412)
  t471 = (extract<31:0>(v4706) - 0xec73602c)
  t472 = (v4708 + 0xffa10999)
  t473 = (0xec73602c + v4717)
  t474 = (v4732 + 0x5ef667)
  t475 = extract<31:24>(v4741)
  t476 = extract<23:16>(v4741)
  t477 = extract<15:8>(v4741)
  t478 = extract<63:56>(v4823)
  t479 = extract<55:48>(v4823)
  t480 = extract<47:40>(v4823)
  t481 = extract<39:32>(v4823)
  t482 = extract<31:24>(v4823)
  t483 = extract<23:16>(v4823)
  t484 = extract<15:8>(v4823)
  t485 = (extract<31:0>(v5718) & 0x1)
  t486 = extract<63:56>(v5721)
  t487 = extract<55:48>(v5721)
  t488 = extract<47:40>(v5721)
  t489 = extract<39:32>(v5721)
  t490 = extract<31:24>(v5720)
  t491 = extract<23:16>(v5720)
  t492 = extract<15:8>(v5720)
  t493 = extract<63:56>(v5792)
  t494 = extract<55:48>(v5792)
  t495 = extract<47:40>(v5792)
  t496 = extract<39:32>(v5792)
  t497 = extract<31:24>(v5792)
  t498 = extract<23:16>(v5792)
  t499 = extract<15:8>(v5792)
  t500 = extract<63:56>(v5901)
  t501 = extract<55:48>(v5901)
  t502 = extract<47:40>(v5901)
  t503 = extract<39:32>(v5901)
  t504 = extract<31:24>(v5901)
  t505 = extract<23:16>(v5901)
  t506 = extract<15:8>(v5901)
  t507 = extract<63:56>(v6156)
  t508 = extract<55:48>(v6156)
  t509 = extract<47:40>(v6156)
  t510 = extract<39:32>(v6156)
  t511 = extract<31:24>(v6156)
  t512 = extract<23:16>(v6156)
  t513 = extract<15:8>(v6156)
  t514 = extract<31:0>(v6177)
  t515 = (v6179 & 0x1ffffff)
  t516 = (v6192 & 0x4c9df9)
  t517 = (v6195 + v6195)
  t518 = (0x4c9df9 + extract<31:0>(v6177))
  t519 = (v6212 & 0x1ffffff)
  t520 = -(v6203)
  t521 = extract<31:0>((v5367 + v6230))
  t522 = (v6238 + 0x4c9df9)
  t523 = (v6241 & 0x1ffffff)
  t524 = extract<31:0>(v6260)
  t525 = (v6267 & 0x1ffffff)
  t526 = (extract<31:0>(v6280) & 0x5b5152)
  t527 = (v6250 - v6221)
  t528 = (v6221 - v6182)
  t529 = ((v6328 + 0x2da8a9) + zext<?>(v6314))
  t530 = (v6331 - v6287)
  t531 = (v6342 - extract<31:0>(v6310))
  t532 = (v6351 & 0x1ffffff)
  t533 = (v6331 & 0x1ffffff)
  t534 = (extract<31:0>(v6403) & 0xba4)
  t535 = (v6287 | extract<31:0>(v6310))
  t536 = (extract<31:0>(v6433) & extract<31:0>(v6310))
  t537 = (v6376 - v6384)
  t538 = (extract<31:0>(v6460) | v6435)
  t539 = (v6483 | v6410)
  t540 = (v6384 - v6270)
  t541 = (extract<31:0>(v6507) - v6491)
  t542 = (v6515 + 0x25d2)
  t543 = extract<63:56>(v6549)
  t544 = extract<55:48>(v6549)
  t545 = extract<47:40>(v6549)
  t546 = extract<39:32>(v6549)
  t547 = extract<31:24>(v6549)
  t548 = extract<23:16>(v6549)
  t549 = extract<15:8>(v6549)
  t550 = extract<31:0>(v6569)
  t551 = (v6571 & extract<31:0>(v6177))
  t552 = (v6574 + v6574)
  t553 = extract<31:0>((v6569 + v6177))
  t554 = (v6591 - v6582)
  t555 = (extract<31:0>(v6607) & extract<31:0>(v6260))
  t556 = extract<63:56>(v6624)
  t557 = extract<55:48>(v6624)
  t558 = extract<47:40>(v6624)
  t559 = extract<39:32>(v6624)
  t560 = extract<31:24>(v6624)
  t561 = extract<23:16>(v6624)
  t562 = extract<15:8>(v6624)
  t563 = extract<63:56>(v6658)
  t564 = extract<55:48>(v6658)
  t565 = extract<47:40>(v6658)
  t566 = extract<39:32>(v6658)
  t567 = extract<31:24>(v6658)
  t568 = extract<23:16>(v6658)
  t569 = extract<15:8>(v6658)
  t570 = extract<63:56>(v6686)
  t571 = extract<55:48>(v6686)
  t572 = extract<47:40>(v6686)
  t573 = extract<39:32>(v6686)
  t574 = extract<31:24>(v6686)
  t575 = extract<23:16>(v6686)
  t576 = extract<15:8>(v6686)
  t577 = (v6703 & 0x3ffffff)
  t578 = (v6591 & 0x3ffffff)
  t579 = (v6596 & 0x3ffffff)
  t580 = extract<31:0>((v6741 + v6732))
  t581 = (extract<31:0>(v6732) & 0x3ffffff)
  t582 = (v6706 - v6714)
  t583 = (v6722 - v6714)
  t584 = (v6748 + extract<31:0>(v6774))
  t585 = (v6793 & 0x3ffffff)
  t586 = (v6793 - v6614)
  t587 = (v6812 - extract<31:0>(v6791))
  t588 = (0x3ffffff & v6821)
  t589 = (extract<31:0>(v6854) & extract<31:0>(v6863))
  t590 = (v6751 - v6804)
  t591 = (extract<31:0>(v6741) + extract<31:0>(v6774))
  t592 = (v6926 & 0x3ffffff)
  t593 = (extract<31:0>(v6949) & extract<31:0>(v6774))
  t594 = (v6951 | extract<31:0>(v6907))
  t595 = (v6830 - v6804)
  t596 = (v6614 + extract<31:0>(v6791))
  t597 = -(v6984)
  t598 = (v6993 & 0x3ffffff)
  t599 = (extract<31:0>(v7016) & extract<31:0>(v6791))
  t600 = (v7018 | extract<31:0>(v6982))
  t601 = (v7026 + v6870)
  t602 = (extract<31:0>(v6885) + extract<31:0>(v6878))
  t603 = (v7043 + v6959)
  t604 = (v7052 - v7034)
  t605 = extract<63:56>(v7138)
  t606 = extract<55:48>(v7138)
  t607 = extract<47:40>(v7138)
  t608 = extract<39:32>(v7138)
  t609 = extract<31:24>(v7138)
  t610 = extract<23:16>(v7138)
  t611 = extract<15:8>(v7138)
  t612 = extract<63:56>(v7128)
  t613 = extract<55:48>(v7128)
  t614 = extract<47:40>(v7128)
  t615 = extract<39:32>(v7128)
  t616 = extract<31:24>(v7128)
  t617 = extract<23:16>(v7128)
  t618 = extract<15:8>(v7128)
  t619 = extract<63:56>(v7204)
  t620 = extract<55:48>(v7204)
  t621 = extract<47:40>(v7204)
  t622 = extract<39:32>(v7204)
  t623 = extract<31:24>(v7204)
  t624 = extract<23:16>(v7204)
  t625 = extract<15:8>(v7204)
  t626 = extract<63:56>(v7242)
  t627 = extract<55:48>(v7242)
  t628 = extract<47:40>(v7242)
  t629 = extract<39:32>(v7242)
  t630 = extract<31:24>(v7242)
  t631 = extract<23:16>(v7242)
  t632 = extract<15:8>(v7242)
  t633 = extract<63:56>(v7341)
  t634 = extract<55:48>(v7341)
  t635 = extract<47:40>(v7341)
  t636 = extract<39:32>(v7341)
  t637 = extract<31:24>(v7341)
  t638 = extract<23:16>(v7341)
  t639 = extract<15:8>(v7341)
  t640 = extract<63:56>(v7477)
  t641 = extract<55:48>(v7477)
  t642 = extract<47:40>(v7477)
  t643 = extract<39:32>(v7477)
  t644 = extract<31:24>(v7477)
  t645 = extract<23:16>(v7477)
  t646 = extract<15:8>(v7477)
  t647 = extract<63:56>(v7501)
  t648 = extract<55:48>(v7501)
  t649 = extract<47:40>(v7501)
  t650 = extract<39:32>(v7501)
  t651 = extract<31:24>(v7501)
  t652 = extract<23:16>(v7501)
  t653 = extract<15:8>(v7501)
  t654 = extract<63:56>(v7564)
  t655 = extract<55:48>(v7564)
  t656 = extract<47:40>(v7564)
  t657 = extract<39:32>(v7564)
  t658 = extract<31:24>(v7564)
  t659 = extract<23:16>(v7564)
  t660 = extract<15:8>(v7564)
  t661 = extract<63:56>(v7623)
  t662 = extract<55:48>(v7623)
  t663 = extract<47:40>(v7623)
  t664 = extract<39:32>(v7623)
  t665 = extract<31:24>(v7623)
  t666 = extract<23:16>(v7623)
  t667 = extract<15:8>(v7623)
  t668 = extract<63:56>(v7684)
  t669 = extract<55:48>(v7684)
  t670 = extract<47:40>(v7684)
  t671 = extract<39:32>(v7684)
  t672 = extract<31:24>(v7684)
  t673 = extract<23:16>(v7684)
  t674 = extract<15:8>(v7684)
  t675 = extract<63:56>(v7780)
  t676 = extract<55:48>(v7780)
  t677 = extract<47:40>(v7780)
  t678 = extract<39:32>(v7780)
  t679 = extract<31:24>(v7780)
  t680 = extract<23:16>(v7780)
  t681 = extract<15:8>(v7780)
  t682 = extract<63:56>(v7829)
  t683 = extract<55:48>(v7829)
  t684 = extract<47:40>(v7829)
  t685 = extract<39:32>(v7829)
  t686 = extract<31:24>(v7829)
  t687 = extract<23:16>(v7829)
  t688 = extract<15:8>(v7829)
  t689 = extract<63:56>(v7848)
  t690 = extract<55:48>(v7848)
  t691 = extract<47:40>(v7848)
  t692 = extract<39:32>(v7848)
  t693 = extract<31:24>(v7848)
  t694 = extract<23:16>(v7848)
  t695 = extract<15:8>(v7848)
  t696 = extract<63:56>(v7887)
  t697 = extract<55:48>(v7887)
  t698 = extract<47:40>(v7887)
  t699 = extract<39:32>(v7887)
  t700 = extract<31:24>(v7887)
  t701 = extract<23:16>(v7887)
  t702 = extract<15:8>(v7887)
  t703 = extract<63:56>(v8006)
  t704 = extract<55:48>(v8006)
  t705 = extract<47:40>(v8006)
  t706 = extract<39:32>(v8006)
  t707 = extract<31:24>(v8006)
  t708 = extract<23:16>(v8006)
  t709 = extract<15:8>(v8006)
  t710 = extract<63:56>(v8215)
  t711 = extract<55:48>(v8215)
  t712 = extract<47:40>(v8215)
  t713 = extract<39:32>(v8215)
  t714 = extract<31:24>(v8215)
  t715 = extract<23:16>(v8215)
  t716 = extract<15:8>(v8215)
  t717 = extract<63:56>(v8191)
  t718 = extract<55:48>(v8191)
  t719 = extract<47:40>(v8191)
  t720 = extract<39:32>(v8191)
  t721 = extract<31:24>(v8191)
  t722 = extract<23:16>(v8191)
  t723 = extract<15:8>(v8191)
  t724 = extract<63:56>(v8199)
  t725 = extract<55:48>(v8199)
  t726 = extract<47:40>(v8199)
  t727 = extract<39:32>(v8199)
  t728 = extract<31:24>(v8199)
  t729 = extract<23:16>(v8199)
  t730 = extract<15:8>(v8199)
  t731 = extract<63:56>(v8231)
  t732 = extract<55:48>(v8231)
  t733 = extract<47:40>(v8231)
  t734 = extract<39:32>(v8231)
  t735 = extract<31:24>(v8231)
  t736 = extract<23:16>(v8231)
  t737 = extract<15:8>(v8231)
  t738 = extract<63:56>(v8229)
  t739 = extract<55:48>(v8229)
  t740 = extract<47:40>(v8229)
  t741 = extract<39:32>(v8229)
  t742 = extract<31:24>(v8229)
  t743 = extract<23:16>(v8229)
  t744 = extract<15:8>(v8229)
  t745 = extract<63:56>(-(v8486))
  t746 = extract<55:48>(-(v8486))
  t747 = extract<47:40>(-(v8486))
  t748 = extract<39:32>(-(v8486))
  t749 = extract<31:24>(-(v8486))
  t750 = extract<23:16>(-(v8486))
  t751 = extract<15:8>(-(v8486))
  t752 = -(v8486)
  t753 = (v8545 - 0x40)
  t754 = (v8545 - 0x320)
  t755 = extract<63:56>(v8526)
  t756 = extract<55:48>(v8526)
  t757 = extract<47:40>(v8526)
  t758 = extract<39:32>(v8526)
  t759 = extract<31:24>(v8526)
  t760 = extract<23:16>(v8526)
  t761 = extract<15:8>(v8526)
  t762 = extract<63:56>(v8545)
  t763 = extract<55:48>(v8545)
  t764 = extract<47:40>(v8545)
  t765 = extract<39:32>(v8545)
  t766 = extract<31:24>(v8545)
  t767 = extract<23:16>(v8545)
  t768 = extract<15:8>(v8545)
  t769 = extract<63:56>(v8553)
  t770 = extract<55:48>(v8553)
  t771 = extract<47:40>(v8553)
  t772 = extract<39:32>(v8553)
  t773 = extract<31:24>(v8553)
  t774 = extract<23:16>(v8553)
  t775 = extract<15:8>(v8553)
  t776 = extract<63:56>(v8574)
  t777 = extract<55:48>(v8574)
  t778 = extract<47:40>(v8574)
  t779 = extract<39:32>(v8574)
  t780 = extract<31:24>(v8574)
  t781 = extract<23:16>(v8574)
  t782 = extract<15:8>(v8574)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c34920: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f4fb36: mov rbp, rsp
    rbp = v2770;

    // 0x141f4fb40: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141f4fb8a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141f4fbbd: mov rdi, rax
    rdi = v2927;

    // 0x141f4fbc0: mov rdx, rax
    rdx = v2927;

    // 0x141f4fbc3: xor rdi, rsi
    rdi = v2929;

    // 0x141f4fbca: mov rcx, rdi
    rcx = v2942;

    // 0x141f4fbd1: mov rax, rdi
    rax = v2942;

    // 0x141f4fbe8: mov r9, rdx
    r9 = v2933;

    // 0x141f4fbeb: xor r9, r8
    r9 = v2978;

    // 0x141f4fbf2: mov rcx, r9
    rcx = v2989;

    // 0x141f4fbf9: mov rdi, r9
    rdi = v2989;

    // 0x141f4fc00: shr rdi, cl
    rdi = v3004;

    // 0x141f4fc1b: mov r8, rdx
    r8 = v2933;

    // 0x141f4fc1e: mov rbx, rdx
    rbx = v2933;

    // 0x141f4fc25: xor r8, rsi
    r8 = v3040;

    // 0x141f4fc2c: mov rcx, r8
    rcx = v3064;

    // 0x141f4fc33: mov r9, r8
    r9 = v3064;

    // 0x141f4fc4d: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141f4fc84: mov rdi, r8
    rdi = v3153;

    // 0x141f4fc99: or r10, rcx
    r10 = v3095;

    // 0x141f4fcaa: xor rbx, r10
    rbx = v3197;

    // 0x141f4fcb1: mov rcx, rbx
    rcx = v3206;

    // 0x141f4fcb8: mov r15, rbx
    r15 = v3206;

    // 0x141f4fce7: imul rdi, rax
    rdi = v3173;

    // 0x141f4fd13: mov r10, rcx
    r10 = v3320;

    // 0x141f4fd16: imul r10, qword ptr [rbp - 8]
    r10 = v3345;

    // 0x141f4fd3e: mov r10, qword ptr [rbp - 0x38]
    r10 = v2871;

    // 0x141f4fd42: imul rbx, r10
    rbx = v3361;

    // 0x141f4fd4c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3418;

    // 0x141f4fd71: mov rdi, rax
    rdi = v3465;

    // 0x141f4fd88: mov r11, r13
    r11 = v2792;

    // 0x141f4fd8b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141f4fdb7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141f4fdc6: mov r9, rcx
    r9 = v3549;

    // 0x141f4fdc9: mov rsi, rcx
    rsi = v3549;

    // 0x141f4fdcc: xor r9, rdi
    r9 = t1;

    // 0x141f4fdcf: imul r9, rdi
    r9 = t2;

    // 0x141f4fdd3: mov rcx, r9
    rcx = v3564;

    // 0x141f4fdd6: shr rcx, 0x3c
    rcx = t3;

    // 0x141f4fdda: mov rdx, r9
    rdx = v3564;

    // 0x141f4fddd: shr rdx, 0x20
    rdx = t4;

    // 0x141f4fde1: shr rdx, cl
    rdx = t5;

    // 0x141f4fdee: mov r13, rsi
    r13 = v3555;

    // 0x141f4fdf1: xor r13, rbx
    r13 = t6;

    // 0x141f4fdf4: imul r13, rbx
    r13 = t7;

    // 0x141f4fdf8: mov rcx, r13
    rcx = v3604;

    // 0x141f4fdfb: shr rcx, 0x3c
    rcx = t8;

    // 0x141f4fe06: mov r12, r13
    r12 = v3604;

    // 0x141f4fe09: shr r12, 0x20
    r12 = t9;

    // 0x141f4fe0d: shr r12, cl
    r12 = t10;

    // 0x141f4fe10: xor rdx, r9
    rdx = t11;

    // 0x141f4fe13: imul rdx, rdi
    rdx = t12;

    // 0x141f4fe17: xor r12, r13
    r12 = t13;

    // 0x141f4fe1a: imul r12, rbx
    r12 = t14;

    // 0x141f4fe1e: xor r12, rdx
    r12 = t15;

    // 0x141f4fe2b: xor rdi, r12
    rdi = t16;

    // 0x141f4fe3c: mov rbx, rsi
    rbx = v3555;

    // 0x141f4fe3f: xor rbx, r9
    rbx = t17;

    // 0x141f4fe42: imul rbx, r9
    rbx = t18;

    // 0x141f4fe46: mov rcx, rbx
    rcx = v3704;

    // 0x141f4fe49: shr rcx, 0x3c
    rcx = t19;

    // 0x141f4fe4d: mov r12, rbx
    r12 = v3704;

    // 0x141f4fe50: shr r12, 0x20
    r12 = t20;

    // 0x141f4fe54: shr r12, cl
    r12 = t21;

    // 0x141f4fe57: xor r12, rbx
    r12 = t22;

    // 0x141f4fe5a: imul r12, r9
    r12 = t23;

    // 0x141f4fe5e: xor r12, rdx
    r12 = t24;

    // 0x141f4fe6f: xor r9, r12
    r9 = t25;

    // 0x141f4fe7c: mov r12, rsi
    r12 = v3555;

    // 0x141f4fe7f: xor r12, rbx
    r12 = t26;

    // 0x141f4fe82: imul r12, rbx
    r12 = t27;

    // 0x141f4fe86: mov rcx, r12
    rcx = v3782;

    // 0x141f4fe89: shr rcx, 0x3c
    rcx = t28;

    // 0x141f4fe8d: mov r13, r12
    r13 = v3782;

    // 0x141f4fe90: shr r13, 0x20
    r13 = t29;

    // 0x141f4fe94: shr r13, cl
    r13 = t30;

    // 0x141f4fe97: or r9, rdi
    r9 = t31;

    // 0x141f4fe9a: xor r13, r12
    r13 = t32;

    // 0x141f4fe9d: imul r13, rbx
    r13 = t33;

    // 0x141f4fea1: xor r13, rdx
    r13 = t34;

    // 0x141f4feae: xor rcx, r13
    rcx = t35;

    // 0x141f4feb1: mov rsi, r10
    rsi = v3412;

    // 0x141f4feb4: imul r15, r10
    r15 = v3541;

    // 0x141f4febd: or rcx, r9
    rcx = t36;

    // 0x141f4fec0: sete dl
    rdx = t37;

    // 0x141f4fecd: mov rax, qword ptr [rbp - 0x98]
    rax = v2884;

    // 0x141f4fed4: mov rdi, rax
    rdi = v3877;

    // 0x141f4fed7: xor rdi, rbx
    rdi = v3875;

    // 0x141f4fede: mov rcx, rdi
    rcx = v3888;

    // 0x141f4fee5: mov r9, rdi
    r9 = v3888;

    // 0x141f4fefc: mov r13, rax
    r13 = v3877;

    // 0x141f4feff: xor r13, r12
    r13 = v3924;

    // 0x141f4ff06: mov rcx, r13
    rcx = v3935;

    // 0x141f4ff0d: mov r10, r13
    r10 = v3935;

    // 0x141f4ff2f: mov r12, rax
    r12 = v3877;

    // 0x141f4ff32: xor r12, rbx
    r12 = v3986;

    // 0x141f4ff39: mov rcx, r12
    rcx = v3997;

    // 0x141f4ff40: mov r13, r12
    r13 = v3997;

    // 0x141f4ff6e: and edx, esi
    rdx = t38;

    // 0x141f4ff77: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2841;

    // 0x141f4ff91: xor rax, r12
    rax = v4101;

    // 0x141f4ff98: mov rcx, rax
    rcx = v4110;

    // 0x141f4ff9f: mov r13, rax
    r13 = v4110;

    // 0x141f4ffe3: or rsi, qword ptr [rbp - 0x30]
    rsi = v2811;

    // 0x141f4fff1: or rcx, rax
    rcx = v4218;

    // 0x141f4fffb: or rsi, rdx
    rsi = v4063;

    // 0x141f4fffe: or rsi, rcx
    rsi = t39;

    // 0x141f50012: imul rax, rsi
    rax = t40;

    // 0x141f50020: add rcx, rax
    rcx = t41;

    // 0x141f5002d: mov r13, qword ptr [rbp - 0x90]
    r13 = v3109;

    // 0x141f50038: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x141f5003f: add rdx, qword ptr [rax + 0x100]
    rdx = t42;

    // 0x141f5004d: imul rcx, qword ptr [rax + 0x158]
    rcx = t43;

    // 0x141f5005c: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141f50066: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141f5006e: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141f5007e: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141f5008c: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141f5009a: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141f500a8: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x141f500db: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3267;

    // 0x141f500df: imul rdx, rdi
    rdx = v4459;

    // 0x141f500e3: mov r12, qword ptr [rbp - 0x68]
    r12 = v3291;

    // 0x141f500f3: mov r15, qword ptr [rbp - 8]
    r15 = v2914;

    // 0x141f500f7: imul rcx, r15
    rcx = v4477;

    // 0x141f50137: imul r8, rdi
    r8 = v4560;

    // 0x141f5013b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3497;

    // 0x141f50142: mov r9, r14
    r9 = v4572;

    // 0x141f5016b: imul rbx, r15
    rbx = v4619;

    // 0x141f5016f: mov r9, r15
    r9 = v4501;

    // 0x141f5017e: mov r15, r13
    r15 = v4292;

    // 0x141f50187: mov r13, qword ptr [rbp - 0x38]
    r13 = v2871;

    // 0x141f5018b: imul rdx, r13
    rdx = v4649;

    // 0x141f5019a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3555;

    // 0x141f5019e: sub edx, eax
    rdx = t44;

    // 0x141f501a0: add edx, 0xffa10999
    rdx = t45;

    // 0x141f501a6: mov rbx, r9
    rbx = v4631;

    // 0x141f501a9: imul edx, ebx
    rdx = t45;

    // 0x141f501ac: add eax, edx
    rax = t46;

    // 0x141f501ae: add eax, 0x5ef667
    rax = t47;

    // 0x141f501cd: mov rdx, r15
    rdx = v4665;

    // 0x141f501d0: mov rcx, r15
    rcx = v4665;

    // 0x141f501fe: mov r9, rdx
    r9 = v4768;

    // 0x141f50201: add rsi, rax
    rsi = t48;

    // 0x141f50208: mov rsi, rdi
    rsi = v4461;

    // 0x141f5020b: imul r15, rdi
    r15 = v4792;

    // 0x141f5021c: imul rax, rbx
    rax = v4858;

    // 0x141f50224: mov r8, rbx
    r8 = v4726;

    // 0x141f5027c: imul rcx, rsi
    rcx = v4967;

    // 0x141f50280: mov rbx, rsi
    rbx = v4842;

    // 0x141f50297: imul rdx, r8
    rdx = v4993;

    // 0x141f502cb: imul r8, r13
    r8 = v5032;

    // 0x141f502ee: mov r9, qword ptr [rbp - 0x20]
    r9 = v2841;

    // 0x141f502f2: imul rax, r9
    rax = v5079;

    // 0x141f5032b: imul rdx, rbx
    rdx = v5174;

    // 0x141f5032f: mov r14, rbx
    r14 = v4979;

    // 0x141f50332: mov rax, qword ptr [rbp - 0x48]
    rax = v4373;

    // 0x141f50356: mov rbx, r11
    rbx = v3495;

    // 0x141f5035f: imul r8, r13
    r8 = v5208;

    // 0x141f50373: imul rsi, r9
    rsi = v5257;

    // 0x141f50387: mov r8, qword ptr [rbp - 0x10]
    r8 = v2933;

    // 0x141f5038b: xor r8, rax
    r8 = v5285;

    // 0x141f50392: mov rcx, r8
    rcx = v5296;

    // 0x141f50399: mov rdi, r8
    rdi = v5296;

    // 0x141f503cb: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4386;

    // 0x141f503d2: mov rdx, r12
    rdx = v5367;

    // 0x141f503d5: xor rdx, rax
    rdx = t49;

    // 0x141f503d8: imul rdx, rax
    rdx = t50;

    // 0x141f503dc: mov rcx, rdx
    rcx = v5378;

    // 0x141f503df: shr rcx, 0x3c
    rcx = t51;

    // 0x141f503e3: mov r11, rdx
    r11 = v5378;

    // 0x141f503e6: shr r11, 0x20
    r11 = t52;

    // 0x141f503ea: shr r11, cl
    r11 = t53;

    // 0x141f503f8: xor r11, rdx
    r11 = t54;

    // 0x141f503fb: imul r11, rax
    r11 = t55;

    // 0x141f50409: mov rdx, r12
    rdx = v5367;

    // 0x141f5040c: xor rdx, rax
    rdx = t56;

    // 0x141f5040f: imul rdx, rax
    rdx = t57;

    // 0x141f50413: mov rcx, rdx
    rcx = v5447;

    // 0x141f50416: shr rcx, 0x3c
    rcx = t58;

    // 0x141f5041a: mov rsi, rdx
    rsi = v5447;

    // 0x141f5041d: shr rsi, 0x20
    rsi = t59;

    // 0x141f50421: shr rsi, cl
    rsi = t60;

    // 0x141f50424: xor rsi, rdx
    rsi = t61;

    // 0x141f50427: imul rsi, rax
    rsi = t62;

    // 0x141f5042b: xor rsi, r11
    rsi = t63;

    // 0x141f50438: xor rax, rsi
    rax = t64;

    // 0x141f50445: mov r8, r12
    r8 = v5367;

    // 0x141f50448: xor r8, rsi
    r8 = t65;

    // 0x141f5044b: imul r8, rsi
    r8 = t66;

    // 0x141f5044f: mov rcx, r8
    rcx = v5514;

    // 0x141f50452: shr rcx, 0x3c
    rcx = t67;

    // 0x141f50456: mov rdx, r8
    rdx = v5514;

    // 0x141f50459: shr rdx, 0x20
    rdx = t68;

    // 0x141f5045d: shr rdx, cl
    rdx = t69;

    // 0x141f50460: xor rdx, r8
    rdx = t70;

    // 0x141f50463: imul rdx, rsi
    rdx = t71;

    // 0x141f50467: xor rdx, r11
    rdx = t72;

    // 0x141f50474: mov r8, r12
    r8 = v5367;

    // 0x141f50477: xor r8, rsi
    r8 = t73;

    // 0x141f5047a: imul r8, rsi
    r8 = t74;

    // 0x141f5047e: mov rcx, r8
    rcx = v5572;

    // 0x141f50481: shr rcx, 0x3c
    rcx = t75;

    // 0x141f50485: mov r9, r8
    r9 = v5572;

    // 0x141f50488: shr r9, 0x20
    r9 = t76;

    // 0x141f5048c: shr r9, cl
    r9 = t77;

    // 0x141f50499: xor rcx, rdx
    rcx = t78;

    // 0x141f5049c: or rcx, rax
    rcx = t79;

    // 0x141f5049f: xor r9, r8
    r9 = t80;

    // 0x141f504a2: imul r9, rsi
    r9 = t81;

    // 0x141f504a6: xor r9, r11
    r9 = t82;

    // 0x141f504b3: xor rdx, r9
    rdx = t83;

    // 0x141f504c3: imul rax, r14
    rax = v5646;

    // 0x141f504c7: mov rdi, qword ptr [rbp - 8]
    rdi = v2914;

    // 0x141f504cd: mov r8, rbx
    r8 = v5225;

    // 0x141f504ef: imul rbx, rsi
    rbx = v5684;

    // 0x141f504f3: or rdx, rcx
    rdx = t84;

    // 0x141f504fb: sete cl
    rcx = t85;

    // 0x141f504fe: and ecx, edi
    rcx = t86;

    // 0x141f50500: mov rdi, rcx
    rdi = v5721;

    // 0x141f50511: mov rsi, r12
    rsi = v5367;

    // 0x141f50514: xor rsi, rdx
    rsi = t87;

    // 0x141f50517: imul rsi, rdx
    rsi = t88;

    // 0x141f5051b: mov rcx, rsi
    rcx = v5752;

    // 0x141f5051e: shr rcx, 0x3c
    rcx = t89;

    // 0x141f50522: mov r9, rsi
    r9 = v5752;

    // 0x141f50525: shr r9, 0x20
    r9 = t90;

    // 0x141f50529: shr r9, cl
    r9 = t91;

    // 0x141f5052c: xor r9, rsi
    r9 = t92;

    // 0x141f5052f: imul r9, rdx
    r9 = t93;

    // 0x141f50533: xor r9, r11
    r9 = t94;

    // 0x141f50540: mov rcx, r9
    rcx = v5792;

    // 0x141f50543: sub rcx, rbx
    rcx = t95;

    // 0x141f50550: add rax, rcx
    rax = t96;

    // 0x141f50553: imul rax, rdi
    rax = t97;

    // 0x141f50561: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3555;

    // 0x141f50565: xor rsi, rdx
    rsi = t98;

    // 0x141f50568: imul rsi, rdx
    rsi = t99;

    // 0x141f5056c: mov rcx, rsi
    rcx = v5853;

    // 0x141f5056f: shr rcx, 0x3c
    rcx = t100;

    // 0x141f50573: mov rdi, rsi
    rdi = v5853;

    // 0x141f50576: shr rdi, 0x20
    rdi = t101;

    // 0x141f5057a: shr rdi, cl
    rdi = t102;

    // 0x141f5057d: add rax, rbx
    rax = t103;

    // 0x141f50580: xor rdi, rsi
    rdi = t104;

    // 0x141f50583: imul rdi, rdx
    rdi = t105;

    // 0x141f50587: xor rdi, qword ptr [rbp - 0x70]
    rdi = t106;

    // 0x141f5058f: mov rcx, r13
    rcx = v4683;

    // 0x141f505a6: sub rdx, rax
    rdx = t107;

    // 0x141f505a9: imul rdx, rcx
    rdx = v5943;

    // 0x141f505ad: mov rsi, rdi
    rsi = v5901;

    // 0x141f505b0: sub rsi, rax
    rsi = t108;

    // 0x141f505b3: sub rsi, rdx
    rsi = t109;

    // 0x141f505c0: mov r9, qword ptr [rbp - 0x98]
    r9 = v2884;

    // 0x141f505c7: xor r9, r8
    r9 = v5973;

    // 0x141f505ce: mov rcx, r9
    rcx = v5984;

    // 0x141f505d5: mov r11, r9
    r11 = v5984;

    // 0x141f505e9: add rcx, rsi
    rcx = t110;

    // 0x141f505fa: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4063;

    // 0x141f50601: imul rcx, r13
    rcx = t111;

    // 0x141f50605: lea rdi, [rdx + rcx]
    rdi = t112;

    // 0x141f50609: add rdi, rax
    rdi = t113;

    // 0x141f5060c: mov rsi, r11
    rsi = v6034;

    // 0x141f5060f: sub rsi, rax
    rsi = t114;

    // 0x141f50612: sub rsi, rdx
    rsi = t115;

    // 0x141f50615: sub rsi, rcx
    rsi = t116;

    // 0x141f50622: sub rax, rdi
    rax = t117;

    // 0x141f50625: imul rax, qword ptr [rbp - 0xc0]
    rax = v6096;

    // 0x141f5062d: sub rsi, rax
    rsi = t118;

    // 0x141f5063a: add rcx, rsi
    rcx = t119;

    // 0x141f5063d: add rdi, qword ptr [rbp - 0xb8]
    rdi = t120;

    // 0x141f50644: add rdi, rax
    rdi = t121;

    // 0x141f50659: add rdi, rax
    rdi = t122;

    // 0x141f5065c: add rdi, rcx
    rdi = v6148;

    // 0x141f50668: mov r14, r12
    r14 = v5367;

    // 0x141f5066b: mov esi, r14d
    rsi = t123;

    // 0x141f5066e: and esi, edx
    rsi = t124;

    // 0x141f50676: mov eax, r14d
    rax = t125;

    // 0x141f50679: and eax, r8d
    rax = t126;

    // 0x141f5067c: add eax, eax
    rax = t127;

    // 0x141f5067e: add r8d, r14d
    r8 = t128;

    // 0x141f50681: and r8d, edx
    r8 = t129;

    // 0x141f50684: neg eax
    rax = t130;

    // 0x141f50686: lea ecx, [r12 + rax]
    rcx = t131;

    // 0x141f5068a: add ecx, 0x4c9df9
    rcx = t132;

    // 0x141f50690: and ecx, edx
    rcx = t133;

    // 0x141f50692: mov rdi, r12
    rdi = v5367;

    // 0x141f50695: shr rdi, 0x19
    rdi = t134;

    // 0x141f50699: mov eax, edi
    rax = t135;

    // 0x141f5069b: and eax, edx
    rax = t136;

    // 0x141f5069d: mov r9, r12
    r9 = v5367;

    // 0x141f506a0: shr r9, 0x18
    r9 = t137;

    // 0x141f506a4: and r9d, 0x5b5152
    r9 = t138;

    // 0x141f506b0: seta bl
    rbx = t139;

    // 0x141f506ce: mov esi, edi
    rsi = t140;

    // 0x141f506d0: adc esi, 0x2da8a9
    rsi = t141;

    // 0x141f506d6: mov r15d, esi
    r15 = t141;

    // 0x141f506d9: sub r15d, r9d
    r15 = t142;

    // 0x141f506dc: sub r15d, ebx
    r15 = t143;

    // 0x141f506df: mov r10d, r15d
    r10 = t143;

    // 0x141f506e2: shl r15, 0x19
    r15 = t144;

    // 0x141f506e6: or rcx, r15
    rcx = t145;

    // 0x141f506e9: and r10d, edx
    r10 = t146;

    // 0x141f506ec: and esi, edx
    rsi = t147;

    // 0x141f506ee: mov rdx, r12
    rdx = v5367;

    // 0x141f506f1: shr rdx, 0x32
    rdx = t148;

    // 0x141f506f5: mov r15, r12
    r15 = v5367;

    // 0x141f506f8: shr r15, 0x31
    r15 = t149;

    // 0x141f506fc: and r15d, 0xba4
    r15 = t150;

    // 0x141f50706: or r9d, ebx
    r9 = t151;

    // 0x141f50709: sete r12b
    r12 = t152;

    // 0x141f5070d: and r12d, ebx
    r12 = t153;

    // 0x141f50718: seta bl
    rbx = t154;

    // 0x141f5071b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4866;

    // 0x141f50724: or ebx, r12d
    rbx = t155;

    // 0x141f50727: or ebx, r15d
    rbx = t156;

    // 0x141f5072c: adc dx, 0
    rdx = t157;

    // 0x141f50730: sub edx, ebx
    rdx = t158;

    // 0x141f5073c: and rax, rcx
    rax = t159;

    // 0x141f5073f: add edx, 0x25d2
    rdx = t160;

    // 0x141f50745: shl rdx, 0x32
    rdx = t161;

    // 0x141f50749: or rax, rdx
    rax = t162;

    // 0x141f5074c: mov r8, rax
    r8 = v6549;

    // 0x141f50753: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4412;

    // 0x141f5075a: mov eax, r11d
    rax = t163;

    // 0x141f5075d: and eax, r14d
    rax = t164;

    // 0x141f50760: add eax, eax
    rax = t165;

    // 0x141f50762: lea r12d, [r11 + r14]
    r12 = t166;

    // 0x141f50766: mov edx, r12d
    rdx = t166;

    // 0x141f50769: sub r12d, eax
    r12 = t167;

    // 0x141f5076c: mov rsi, r11
    rsi = v6569;

    // 0x141f5076f: shr rsi, 0x19
    rsi = t168;

    // 0x141f50773: and esi, edi
    rsi = t169;

    // 0x141f50775: mov rax, qword ptr [rbp - 0x10]
    rax = v5721;

    // 0x141f50779: or rax, qword ptr [rbp - 0x18]
    rax = t170;

    // 0x141f50781: mov rcx, qword ptr [rbp - 8]
    rcx = v5928;

    // 0x141f50785: or rcx, r13
    rcx = t171;

    // 0x141f50788: or rcx, rax
    rcx = t172;

    // 0x141f5078b: or rcx, qword ptr [rbp - 0x50]
    rcx = t173;

    // 0x141f50793: mov rax, qword ptr [rbp - 0x28]
    rax = v4347;

    // 0x141f50797: sub rax, r8
    rax = t174;

    // 0x141f5079a: imul rax, rcx
    rax = t175;

    // 0x141f507a7: mov r8d, r14d
    r8 = t176;

    // 0x141f507aa: and r8d, edi
    r8 = t177;

    // 0x141f507ad: and edx, edi
    rdx = t178;

    // 0x141f507af: and r12d, edi
    r12 = t179;

    // 0x141f507b2: mov rax, r14
    rax = v6177;

    // 0x141f507b5: shr rax, 0x1a
    rax = t180;

    // 0x141f507b9: mov r10, r11
    r10 = v6569;

    // 0x141f507bc: shr r10, 0x1a
    r10 = t181;

    // 0x141f507c0: lea r9d, [r10 + rax]
    r9 = t182;

    // 0x141f507c4: and eax, edi
    rax = t183;

    // 0x141f507cb: seta bl
    rbx = t184;

    // 0x141f507d4: seta r13b
    r13 = t185;

    // 0x141f507d8: add r9d, ebx
    r9 = t186;

    // 0x141f507db: mov r8d, r9d
    r8 = t186;

    // 0x141f507de: and r8d, edi
    r8 = t187;

    // 0x141f507e1: sub r9d, esi
    r9 = t188;

    // 0x141f507e4: sub r9d, r13d
    r9 = t189;

    // 0x141f507e7: and edi, r9d
    rdi = t190;

    // 0x141f507ea: shl r9, 0x1a
    r9 = t191;

    // 0x141f507ee: or r12, r9
    r12 = t192;

    // 0x141f507f1: mov r9, r11
    r9 = v6569;

    // 0x141f507f4: shr r11, 0x33
    r11 = t193;

    // 0x141f507f8: mov rdx, r14
    rdx = v6177;

    // 0x141f507fb: shr r14, 0x33
    r14 = t194;

    // 0x141f507ff: and r11d, r14d
    r11 = t195;

    // 0x141f50802: shr r9, 0x34
    r9 = t196;

    // 0x141f50806: shr rdx, 0x34
    rdx = t197;

    // 0x141f5080f: seta cl
    rcx = t198;

    // 0x141f5081c: mov r14, qword ptr [rbp - 0x68]
    r14 = v5125;

    // 0x141f50820: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5335;

    // 0x141f5082b: add r10d, ebx
    r10 = t199;

    // 0x141f50837: sete al
    rax = t200;

    // 0x141f5083a: and eax, ebx
    rax = t201;

    // 0x141f5083c: or eax, ecx
    rax = t202;

    // 0x141f50843: seta cl
    rcx = t203;

    // 0x141f50846: add esi, r13d
    rsi = t204;

    // 0x141f50849: neg esi
    rsi = t205;

    // 0x141f50853: sete dil
    rdi = t206;

    // 0x141f50857: and edi, r13d
    rdi = t207;

    // 0x141f5085a: or edi, ecx
    rdi = t208;

    // 0x141f5085c: add edi, r11d
    rdi = t209;

    // 0x141f5085f: add edx, r9d
    rdx = t210;

    // 0x141f50862: add edx, eax
    rdx = t211;

    // 0x141f50864: sub edx, edi
    rdx = t212;

    // 0x141f50870: and rax, r12
    rax = t213;

    // 0x141f50873: shl rdx, 0x34
    rdx = t214;

    // 0x141f50877: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6549;

    // 0x141f5087b: sub rax, rcx
    rax = t215;

    // 0x141f5087e: add rax, rdx
    rax = t216;

    // 0x141f50881: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6686;

    // 0x141f50885: add rcx, rdx
    rcx = t217;

    // 0x141f50888: sub rax, rdx
    rax = t218;

    // 0x141f5088b: mov r10, qword ptr [rbp - 0x100]
    r10 = v4231;

    // 0x141f50892: imul rax, r10
    rax = v7114;

    // 0x141f50896: add rax, rcx
    rax = t219;

    // 0x141f50899: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x141f508a0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6156;

    // 0x141f508b5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5225;

    // 0x141f508c3: mov rax, qword ptr [rbp - 0x78]
    rax = v4360;

    // 0x141f508c7: sub rax, qword ptr [rbp - 0x90]
    rax = t220;

    // 0x141f508ce: sub rax, rdx
    rax = t221;

    // 0x141f508db: add rdx, rax
    rdx = t222;

    // 0x141f508ef: mov rax, qword ptr [rbp - 0x80]
    rax = v4823;

    // 0x141f508f3: sub rax, r12
    rax = t223;

    // 0x141f508f6: imul rax, qword ptr [rbp - 0x60]
    rax = t224;

    // 0x141f508fb: mov r8, rax
    r8 = v7242;

    // 0x141f50902: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4802;

    // 0x141f50914: mov rax, qword ptr [rbp - 0xf0]
    rax = v5407;

    // 0x141f5091e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5692;

    // 0x141f50922: imul r15, rbx
    r15 = v7273;

    // 0x141f50929: mov rax, qword ptr [rbp - 0xe8]
    rax = v5792;

    // 0x141f50930: sub rax, r15
    rax = t225;

    // 0x141f5093d: add r9, rax
    r9 = t226;

    // 0x141f50940: mov r11, qword ptr [rbp - 0x10]
    r11 = v5721;

    // 0x141f50944: imul r9, r11
    r9 = t227;

    // 0x141f50955: sub rdx, r9
    rdx = t228;

    // 0x141f50958: mov rsi, qword ptr [rbp - 8]
    rsi = v5928;

    // 0x141f5095c: imul rdx, rsi
    rdx = v7331;

    // 0x141f50964: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5901;

    // 0x141f50968: sub rcx, r15
    rcx = t229;

    // 0x141f5096b: sub rcx, r9
    rcx = t230;

    // 0x141f5096e: sub rcx, rdx
    rcx = t231;

    // 0x141f5097b: add rdx, rcx
    rdx = t232;

    // 0x141f5097e: mov r14, rdx
    r14 = v7384;

    // 0x141f5098b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3267;

    // 0x141f5098f: imul rdx, rcx
    rdx = v7394;

    // 0x141f509a0: imul r13, rbx
    r13 = v7404;

    // 0x141f509a4: or rbx, rsi
    rbx = v7281;

    // 0x141f509a7: mov rax, r11
    rax = v7315;

    // 0x141f509aa: or rbx, r11
    rbx = t233;

    // 0x141f509bd: imul r11, rax
    r11 = t234;

    // 0x141f509c1: or rbx, r10
    rbx = t235;

    // 0x141f509c7: sub rdi, r8
    rdi = t236;

    // 0x141f509ca: imul rdi, r10
    rdi = v7469;

    // 0x141f509d2: mov rax, qword ptr [rbp - 0xa8]
    rax = v4063;

    // 0x141f509d9: or r10, rax
    r10 = t237;

    // 0x141f509dc: imul r14, rax
    r14 = t238;

    // 0x141f509e4: sub rdx, r11
    rdx = t239;

    // 0x141f509f1: add r14, rdx
    r14 = t240;

    // 0x141f509f4: imul r14, rsi
    r14 = v7526;

    // 0x141f509f8: sub rdx, r14
    rdx = t241;

    // 0x141f50a05: add rsi, rdx
    rsi = t242;

    // 0x141f50a08: add rsi, 0x4bf91
    rsi = t243;

    // 0x141f50a0f: imul rsi, rax
    rsi = t244;

    // 0x141f50a17: or rax, rcx
    rax = t245;

    // 0x141f50a1a: mov rsi, rcx
    rsi = v7396;

    // 0x141f50a1d: or rax, rbx
    rax = t246;

    // 0x141f50a20: mov r8, qword ptr [rbp - 0x90]
    r8 = v3109;

    // 0x141f50a27: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7166;

    // 0x141f50a3b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7204;

    // 0x141f50a3f: imul rdi, rax
    rdi = t247;

    // 0x141f50a43: add rbx, rdi
    rbx = t248;

    // 0x141f50a46: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2673;

    // 0x141f50a51: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5225;

    // 0x141f50a5e: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3465;

    // 0x141f50a68: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4399;

    // 0x141f50a6f: sub rcx, rbx
    rcx = t249;

    // 0x141f50a72: imul rcx, rax
    rcx = t250;

    // 0x141f50a76: add rcx, rbx
    rcx = t251;

    // 0x141f50a80: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2884;

    // 0x141f50a87: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3518;

    // 0x141f50a91: mov rax, qword ptr [rbp - 0x38]
    rax = v6624;

    // 0x141f50a95: or rax, rsi
    rax = t252;

    // 0x141f50a98: imul rax, rcx
    rax = t253;

    // 0x141f50a9c: add rbx, rax
    rbx = t254;

    // 0x141f50a9f: mov rsi, rax
    rsi = v7724;

    // 0x141f50aac: sub rax, rbx
    rax = t255;

    // 0x141f50aaf: imul rax, qword ptr [rbp - 8]
    rax = v7740;

    // 0x141f50ab4: sub rcx, rsi
    rcx = t256;

    // 0x141f50ab7: add rbx, rax
    rbx = t257;

    // 0x141f50aba: sub rcx, rax
    rcx = t258;

    // 0x141f50abd: imul rcx, r10
    rcx = t259;

    // 0x141f50ac1: add rcx, rbx
    rcx = t260;

    // 0x141f50ad5: add rax, qword ptr [rbp - 0x110]
    rax = t261;

    // 0x141f50adc: imul rax, qword ptr [rbp - 0x120]
    rax = t262;

    // 0x141f50aff: add r10, rax
    r10 = t263;

    // 0x141f50b09: mov rax, qword ptr [rbp - 0x118]
    rax = v4319;

    // 0x141f50b1a: add r12, qword ptr [rbp - 0x80]
    r12 = t264;

    // 0x141f50b28: add rax, r12
    rax = t265;

    // 0x141f50b2b: add rax, qword ptr [rbp - 0x30]
    rax = t266;

    // 0x141f50b36: mov r10, rdi
    r10 = v7631;

    // 0x141f50b39: mov rax, qword ptr [rbp - 0x40]
    rax = v6034;

    // 0x141f50b40: sub rax, r9
    rax = t267;

    // 0x141f50b43: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7341;

    // 0x141f50b47: sub rax, rsi
    rax = t268;

    // 0x141f50b4a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7501;

    // 0x141f50b4e: sub rax, rdi
    rax = t269;

    // 0x141f50b51: mov rcx, rax
    rcx = v7938;

    // 0x141f50b5e: add rax, rcx
    rax = t270;

    // 0x141f50b68: add r15, r9
    r15 = t271;

    // 0x141f50b6b: add r15, rsi
    r15 = t272;

    // 0x141f50b6e: add r15, rdi
    r15 = t273;

    // 0x141f50b7b: add rcx, r15
    rcx = t274;

    // 0x141f50b7e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4180;

    // 0x141f50b89: add rcx, rax
    rcx = v7992;

    // 0x141f50b9d: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8025;

    // 0x141f50ba2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7564;

    // 0x141f50ba6: sub rdx, rsi
    rdx = t275;

    // 0x141f50bb3: add rax, rdx
    rax = t276;

    // 0x141f50bb6: imul rax, qword ptr [rbp - 0xc0]
    rax = v8043;

    // 0x141f50bbe: sub rdx, rax
    rdx = t277;

    // 0x141f50bcb: add rdi, rdx
    rdi = t278;

    // 0x141f50bdc: add rcx, r11
    rcx = t279;

    // 0x141f50bdf: add rcx, r14
    rcx = t280;

    // 0x141f50be2: add rcx, rsi
    rcx = t281;

    // 0x141f50be5: add rcx, rax
    rcx = t282;

    // 0x141f50be8: add rcx, rdi
    rcx = v8117;

    // 0x141f50bf5: add rax, rcx
    rax = t283;

    // 0x141f50bf8: add rax, qword ptr [rbp - 0x20]
    rax = t284;

    // 0x141f50bfc: mov r12, r10
    r12 = v7906;

    // 0x141f50c06: pop rbp
    rbp = v2057;

    // 0x1403aee44: mov rsp, r12
    rsp = v8151;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7128;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7623;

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
    r9 = v7684;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7780;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7829;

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
    rdi = v7848;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7887;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v8179;

    // 0x1401b0df3: mov r8, rcx
    r8 = v8179;

    // 0x1401b0df6: imul r8, rax
    r8 = t285;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8331;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t286;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8331;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t287;

    // 0x1401b0e08: mov r15, r14
    r15 = v8337;

    // 0x1401b0e0b: shr r15, cl
    r15 = t288;

    // 0x1401b0e17: xor r15, r8
    r15 = t289;

    // 0x1401b0e1a: imul r15, rax
    r15 = t290;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t291;

    // 0x1401b0e21: shr r14, cl
    r14 = t292;

    // 0x1401b0e24: xor r14, r8
    r14 = t293;

    // 0x1401b0e27: imul r14, rax
    r14 = t294;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t295;

    // 0x1401b0e38: imul rcx, r14
    rcx = t296;

    // 0x1401b0e46: xor rax, rcx
    rax = t297;

    // 0x1401b0e51: sub r8, rcx
    r8 = v8430;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t298;

    // 0x1401b0e69: neg rcx
    rcx = t299;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t300;

    // 0x1401b0e89: xor r8, rcx
    r8 = t301;

    // 0x1401b0e96: imul rcx, r15
    rcx = t302;

    // 0x1401b0ea1: neg rcx
    rcx = t303;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t304;

    // 0x1401b0eba: imul rcx, r14
    rcx = t305;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t306;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v8538;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v8526;

    // 0x14027c200: mov rax, rcx
    rax = v8553;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t307;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t308;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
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
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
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
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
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
    *(uint8_t*)0x7fff001feecf = t330;
    *(uint8_t*)0x7fff001feece = t331;
    *(uint8_t*)0x7fff001feecd = t332;
    *(uint8_t*)0x7fff001feecc = t333;
    *(uint8_t*)0x7fff001feecb = t334;
    *(uint8_t*)0x7fff001feeca = t335;
    *(uint8_t*)0x7fff001feec9 = t336;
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
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t351;
    *(uint8_t*)0x7fff001fef3e = t352;
    *(uint8_t*)0x7fff001fef3d = t353;
    *(uint8_t*)0x7fff001fef3c = t354;
    *(uint8_t*)0x7fff001fef3b = t355;
    *(uint8_t*)0x7fff001fef3a = t356;
    *(uint8_t*)0x7fff001fef39 = t357;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t358;
    *(uint8_t*)0x7fff001fef46 = t359;
    *(uint8_t*)0x7fff001fef45 = t360;
    *(uint8_t*)0x7fff001fef44 = t361;
    *(uint8_t*)0x7fff001fef43 = t362;
    *(uint8_t*)0x7fff001fef42 = t363;
    *(uint8_t*)0x7fff001fef41 = t364;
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
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t379;
    *(uint8_t*)0x7fff001fef9e = t380;
    *(uint8_t*)0x7fff001fef9d = t381;
    *(uint8_t*)0x7fff001fef9c = t382;
    *(uint8_t*)0x7fff001fef9b = t383;
    *(uint8_t*)0x7fff001fef9a = t384;
    *(uint8_t*)0x7fff001fef99 = t385;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041df9f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c34931: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c34942: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f4fb35: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f4fb54: cmp r13, rax
    *(bytes<0>*)<sym> = 0x776a493d7116a0fb;

    // 0x141f4fb5a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x141f4fb6a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x53969045ab8fa680;

    // 0x141f4fb70: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2841;

    // 0x141f4fb80: cmp r13, rax
    *(bytes<0>*)<sym> = 0x776a493d7116a0fc;

    // 0x141f4fb86: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2871;

    // 0x141f4fb92: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2884;

    // 0x141f4fba5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9daf54f909821544;

    // 0x141f4fbab: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x141f4fc21: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x141f4fc5c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3018;

    // 0x141f4fcd6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f4fce3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3267;

    // 0x141f4fcf5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3291;

    // 0x141f4fd2b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3109;

    // 0x141f4fd74: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x35;
    *(uint8_t*)0x7fff001fed06 = 0xfb;
    *(uint8_t*)0x7fff001fed05 = 0x80;
    *(uint8_t*)0x7fff001fed04 = 0x3;
    *(uint8_t*)0x7fff001fed03 = 0x12;
    *(uint8_t*)0x7fff001fed02 = 0x4d;
    *(uint8_t*)0x7fff001fed01 = 0x92;
    *(uint64_t*)0x7fff001fed00 = v3465;

    // 0x141f4fd93: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3497;

    // 0x141f4fda3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x92;
    *(uint64_t*)0x7fff001fed08 = v3518;

    // 0x141f4fdff: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141f4fe38: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t393;
    *(uint8_t*)0x7fff001fedf6 = t394;
    *(uint8_t*)0x7fff001fedf5 = t395;
    *(uint8_t*)0x7fff001fedf4 = t396;
    *(uint8_t*)0x7fff001fedf3 = t397;
    *(uint8_t*)0x7fff001fedf2 = t398;
    *(uint8_t*)0x7fff001fedf1 = t399;
    *(uint64_t*)0x7fff001fedf0 = v3555;

    // 0x141f4fe61: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t400;
    *(uint8_t*)0x7fff001fedc6 = t401;
    *(uint8_t*)0x7fff001fedc5 = t402;
    *(uint8_t*)0x7fff001fedc4 = t403;
    *(uint8_t*)0x7fff001fedc3 = t404;
    *(uint8_t*)0x7fff001fedc2 = t405;
    *(uint8_t*)0x7fff001fedc1 = t406;
    *(uint64_t*)0x7fff001fedc0 = v3651;

    // 0x141f4ff6e: and edx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x141f4ff70: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t408;
    *(uint8_t*)0x7fff001fed8e = t409;
    *(uint8_t*)0x7fff001fed8d = t410;
    *(uint8_t*)0x7fff001fed8c = t411;
    *(uint8_t*)0x7fff001fed8b = t412;
    *(uint8_t*)0x7fff001fed8a = t413;
    *(uint8_t*)0x7fff001fed89 = t414;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x141f4ffc0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4b6616be6ddfdf01;

    // 0x141f4ffd1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4180;

    // 0x141f4ffea: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4218;

    // 0x141f4fff4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4231;

    // 0x141f50001: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t415;
    *(uint8_t*)0x7fff001fed16 = t416;
    *(uint8_t*)0x7fff001fed15 = t417;
    *(uint8_t*)0x7fff001fed14 = t418;
    *(uint8_t*)0x7fff001fed13 = t419;
    *(uint8_t*)0x7fff001fed12 = t420;
    *(uint8_t*)0x7fff001fed11 = t421;
    *(uint64_t*)0x7fff001fed10 = v4256;

    // 0x141f50046: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t422;
    *(uint8_t*)0x7fff001fed26 = t423;
    *(uint8_t*)0x7fff001fed25 = t424;
    *(uint8_t*)0x7fff001fed24 = t425;
    *(uint8_t*)0x7fff001fed23 = t426;
    *(uint8_t*)0x7fff001fed22 = t427;
    *(uint8_t*)0x7fff001fed21 = t428;
    *(uint64_t*)0x7fff001fed20 = v4300;

    // 0x141f50055: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t429;
    *(uint8_t*)0x7fff001fed1e = t430;
    *(uint8_t*)0x7fff001fed1d = t431;
    *(uint8_t*)0x7fff001fed1c = t432;
    *(uint8_t*)0x7fff001fed1b = t433;
    *(uint8_t*)0x7fff001fed1a = t434;
    *(uint8_t*)0x7fff001fed19 = t435;
    *(uint64_t*)0x7fff001fed18 = v4319;

    // 0x141f5005f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0xf;
    *(uint8_t*)0x7fff001fed7d = 0x9f;
    *(uint8_t*)0x7fff001fed7c = 0x3;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x8a;
    *(uint8_t*)0x7fff001fed79 = 0xed;
    *(uint64_t*)0x7fff001fed78 = v4334;

    // 0x141f5006a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v4347;

    // 0x141f50072: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t443;
    *(uint8_t*)0x7fff001fedbe = t444;
    *(uint8_t*)0x7fff001fedbd = t445;
    *(uint8_t*)0x7fff001fedbc = t446;
    *(uint8_t*)0x7fff001fedbb = t447;
    *(uint8_t*)0x7fff001fedba = t448;
    *(uint8_t*)0x7fff001fedb9 = t449;
    *(uint64_t*)0x7fff001fedb8 = v4360;

    // 0x141f5007a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4373;

    // 0x141f50085: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t450;
    *(uint8_t*)0x7fff001fed66 = t451;
    *(uint8_t*)0x7fff001fed65 = t452;
    *(uint8_t*)0x7fff001fed64 = t453;
    *(uint8_t*)0x7fff001fed63 = t454;
    *(uint8_t*)0x7fff001fed62 = t455;
    *(uint8_t*)0x7fff001fed61 = t456;
    *(uint64_t*)0x7fff001fed60 = v4386;

    // 0x141f50093: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t457;
    *(uint8_t*)0x7fff001fed2e = t458;
    *(uint8_t*)0x7fff001fed2d = t459;
    *(uint8_t*)0x7fff001fed2c = t460;
    *(uint8_t*)0x7fff001fed2b = t461;
    *(uint8_t*)0x7fff001fed2a = t462;
    *(uint8_t*)0x7fff001fed29 = t463;
    *(uint64_t*)0x7fff001fed28 = v4399;

    // 0x141f500a1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v4412;

    // 0x141f500b9: mov qword ptr [rax + r14], r15
    *(uint64_t*)0x7fff001fece0 = v3851;

    // 0x141f5019e: sub edx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x141f501a0: add edx, 0xffa10999
    *(bytes<0>*)<sym> = t472;

    // 0x141f501ac: add eax, edx
    *(bytes<0>*)<sym> = t473;

    // 0x141f501ae: add eax, 0x5ef667
    *(bytes<0>*)<sym> = t474;

    // 0x141f501bd: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001fece3 = t475;
    *(uint8_t*)0x7fff001fece2 = t476;
    *(uint8_t*)0x7fff001fece1 = t477;
    *(uint32_t*)0x7fff001fece0 = v4741;

    // 0x141f501fa: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4802;

    // 0x141f50204: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v4823;

    // 0x141f50220: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4866;

    // 0x141f50243: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4901;

    // 0x141f5024b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4920;

    // 0x141f502f9: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x96;
    *(uint8_t*)0x7fff001fedce = 0x2f;
    *(uint8_t*)0x7fff001fedcd = 0xf5;
    *(uint8_t*)0x7fff001fedcc = 0x8a;
    *(uint8_t*)0x7fff001fedcb = 0xe5;
    *(uint8_t*)0x7fff001fedca = 0x7c;
    *(uint8_t*)0x7fff001fedc9 = 0x24;
    *(uint64_t*)0x7fff001fedc8 = v5125;

    // 0x141f503b3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v5335;

    // 0x141f503f1: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xf7;
    *(uint8_t*)0x7fff001fed46 = 0x90;
    *(uint8_t*)0x7fff001fed45 = 0x73;
    *(uint8_t*)0x7fff001fed44 = 0x72;
    *(uint8_t*)0x7fff001fed43 = 0xbc;
    *(uint8_t*)0x7fff001fed42 = 0x21;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v5407;

    // 0x141f504d0: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xef;
    *(uint8_t*)0x7fff001fed96 = 0x95;
    *(uint8_t*)0x7fff001fed95 = 0xe3;
    *(uint8_t*)0x7fff001fed94 = 0xd8;
    *(uint8_t*)0x7fff001fed93 = 0x69;
    *(uint8_t*)0x7fff001fed92 = 0x9;
    *(uint8_t*)0x7fff001fed91 = 0x39;
    *(uint64_t*)0x7fff001fed90 = v5225;

    // 0x141f504eb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5692;

    // 0x141f504fe: and ecx, edi
    *(bytes<0>*)<sym> = t485;

    // 0x141f50503: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v5721;

    // 0x141f50536: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t493;
    *(uint8_t*)0x7fff001fed4e = t494;
    *(uint8_t*)0x7fff001fed4d = t495;
    *(uint8_t*)0x7fff001fed4c = t496;
    *(uint8_t*)0x7fff001fed4b = t497;
    *(uint8_t*)0x7fff001fed4a = t498;
    *(uint8_t*)0x7fff001fed49 = t499;
    *(uint64_t*)0x7fff001fed48 = v5792;

    // 0x141f5058b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t500;
    *(uint8_t*)0x7fff001fedc6 = t501;
    *(uint8_t*)0x7fff001fedc5 = t502;
    *(uint8_t*)0x7fff001fedc4 = t503;
    *(uint8_t*)0x7fff001fedc3 = t504;
    *(uint8_t*)0x7fff001fedc2 = t505;
    *(uint8_t*)0x7fff001fedc1 = t506;
    *(uint64_t*)0x7fff001fedc0 = v5901;

    // 0x141f50598: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5928;

    // 0x141f505f6: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x50;
    *(uint8_t*)0x7fff001fedf6 = 0x99;
    *(uint8_t*)0x7fff001fedf5 = 0x41;
    *(uint8_t*)0x7fff001fedf4 = 0xe8;
    *(uint8_t*)0x7fff001fedf3 = 0x9;
    *(uint8_t*)0x7fff001fedf2 = 0x7a;
    *(uint8_t*)0x7fff001fedf1 = 0xa1;
    *(uint64_t*)0x7fff001fedf0 = v6034;

    // 0x141f5065f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v6156;

    // 0x141f5066b: mov esi, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x141f5066e: and esi, edx
    *(bytes<0>*)<sym> = t515;

    // 0x141f50676: mov eax, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x141f50679: and eax, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x141f5067c: add eax, eax
    *(bytes<0>*)<sym> = t517;

    // 0x141f5067e: add r8d, r14d
    *(bytes<0>*)<sym> = t518;

    // 0x141f50681: and r8d, edx
    *(bytes<0>*)<sym> = t519;

    // 0x141f50684: neg eax
    *(bytes<0>*)<sym> = t520;

    // 0x141f50686: lea ecx, [r12 + rax]
    *(bytes<0>*)<sym> = t521;

    // 0x141f5068a: add ecx, 0x4c9df9
    *(bytes<0>*)<sym> = t522;

    // 0x141f50690: and ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x141f50699: mov eax, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141f5069b: and eax, edx
    *(bytes<0>*)<sym> = t525;

    // 0x141f506a4: and r9d, 0x5b5152
    *(bytes<0>*)<sym> = t526;

    // 0x141f506ad: cmp ecx, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x141f506b3: cmp r8d, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141f506ce: mov esi, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141f506d0: adc esi, 0x2da8a9
    *(bytes<0>*)<sym> = t529;

    // 0x141f506d9: sub r15d, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x141f506dc: sub r15d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x141f506e9: and r10d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x141f506ec: and esi, edx
    *(bytes<0>*)<sym> = t533;

    // 0x141f506fc: and r15d, 0xba4
    *(bytes<0>*)<sym> = t534;

    // 0x141f50706: or r9d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x141f5070d: and r12d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x141f50712: cmp r10d, esi
    *(bytes<0>*)<sym> = t537;

    // 0x141f5071f: movups xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint8_t*)0x7fff001fece8 = 0xff;
    *(uint8_t*)0x7fff001fece7 = 0x35;
    *(uint8_t*)0x7fff001fece6 = 0xf2;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xe4;
    *(uint8_t*)0x7fff001fece3 = 0xc;
    *(uint8_t*)0x7fff001fece2 = 0x51;
    *(uint8_t*)0x7fff001fece1 = 0x98;
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffff35f2ffe40c51988a;

    // 0x141f50724: or ebx, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x141f50727: or ebx, r15d
    *(bytes<0>*)<sym> = t539;

    // 0x141f5072a: cmp esi, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141f50730: sub edx, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x141f5073f: add edx, 0x25d2
    *(bytes<0>*)<sym> = t542;

    // 0x141f5074f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t543;
    *(uint8_t*)0x7fff001fedde = t544;
    *(uint8_t*)0x7fff001feddd = t545;
    *(uint8_t*)0x7fff001feddc = t546;
    *(uint8_t*)0x7fff001feddb = t547;
    *(uint8_t*)0x7fff001fedda = t548;
    *(uint8_t*)0x7fff001fedd9 = t549;
    *(uint64_t*)0x7fff001fedd8 = v6549;

    // 0x141f5075a: mov eax, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x141f5075d: and eax, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x141f50760: add eax, eax
    *(bytes<0>*)<sym> = t552;

    // 0x141f50762: lea r12d, [r11 + r14]
    *(bytes<0>*)<sym> = t553;

    // 0x141f50769: sub r12d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x141f50773: and esi, edi
    *(bytes<0>*)<sym> = t555;

    // 0x141f5077d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t556;
    *(uint8_t*)0x7fff001fedfe = t557;
    *(uint8_t*)0x7fff001fedfd = t558;
    *(uint8_t*)0x7fff001fedfc = t559;
    *(uint8_t*)0x7fff001fedfb = t560;
    *(uint8_t*)0x7fff001fedfa = t561;
    *(uint8_t*)0x7fff001fedf9 = t562;
    *(uint64_t*)0x7fff001fedf8 = v6624;

    // 0x141f5078f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t563;
    *(uint8_t*)0x7fff001fedd6 = t564;
    *(uint8_t*)0x7fff001fedd5 = t565;
    *(uint8_t*)0x7fff001fedd4 = t566;
    *(uint8_t*)0x7fff001fedd3 = t567;
    *(uint8_t*)0x7fff001fedd2 = t568;
    *(uint8_t*)0x7fff001fedd1 = t569;
    *(uint64_t*)0x7fff001fedd0 = v6658;

    // 0x141f5079e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t570;
    *(uint8_t*)0x7fff001fee0e = t571;
    *(uint8_t*)0x7fff001fee0d = t572;
    *(uint8_t*)0x7fff001fee0c = t573;
    *(uint8_t*)0x7fff001fee0b = t574;
    *(uint8_t*)0x7fff001fee0a = t575;
    *(uint8_t*)0x7fff001fee09 = t576;
    *(uint64_t*)0x7fff001fee08 = v6686;

    // 0x141f507a7: mov r8d, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x141f507aa: and r8d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x141f507ad: and edx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x141f507af: and r12d, edi
    *(bytes<0>*)<sym> = t579;

    // 0x141f507c0: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t580;

    // 0x141f507c4: and eax, edi
    *(bytes<0>*)<sym> = t581;

    // 0x141f507c8: cmp r8d, edx
    *(bytes<0>*)<sym> = t582;

    // 0x141f507d1: cmp r12d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x141f507d8: add r9d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x141f507de: and r8d, edi
    *(bytes<0>*)<sym> = t585;

    // 0x141f507e1: sub r9d, esi
    *(bytes<0>*)<sym> = t586;

    // 0x141f507e4: sub r9d, r13d
    *(bytes<0>*)<sym> = t587;

    // 0x141f507e7: and edi, r9d
    *(bytes<0>*)<sym> = t588;

    // 0x141f507ff: and r11d, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x141f5080c: cmp eax, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x141f50827: mov qword ptr [rax + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v6913;

    // 0x141f5082b: add r10d, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x141f50830: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t592;

    // 0x141f5083a: and eax, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x141f5083c: or eax, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x141f50840: cmp edi, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x141f50846: add esi, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x141f50849: neg esi
    *(bytes<0>*)<sym> = t597;

    // 0x141f5084d: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t598;

    // 0x141f50857: and edi, r13d
    *(bytes<0>*)<sym> = t599;

    // 0x141f5085a: or edi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x141f5085c: add edi, r11d
    *(bytes<0>*)<sym> = t601;

    // 0x141f5085f: add edx, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x141f50862: add edx, eax
    *(bytes<0>*)<sym> = t603;

    // 0x141f50864: sub edx, edi
    *(bytes<0>*)<sym> = t604;

    // 0x141f508a4: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v7138;

    // 0x141f508a7: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v7128;

    // 0x141f508bf: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xf6;
    *(uint8_t*)0x7fff001fee0e = 0xe1;
    *(uint8_t*)0x7fff001fee0d = 0xeb;
    *(uint8_t*)0x7fff001fee0c = 0xbf;
    *(uint8_t*)0x7fff001fee0b = 0xb1;
    *(uint8_t*)0x7fff001fee0a = 0xc8;
    *(uint8_t*)0x7fff001fee09 = 0xa4;
    *(uint64_t*)0x7fff001fee08 = v7166;

    // 0x141f508de: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t619;
    *(uint8_t*)0x7fff001fedbe = t620;
    *(uint8_t*)0x7fff001fedbd = t621;
    *(uint8_t*)0x7fff001fedbc = t622;
    *(uint8_t*)0x7fff001fedbb = t623;
    *(uint8_t*)0x7fff001fedba = t624;
    *(uint8_t*)0x7fff001fedb9 = t625;
    *(uint64_t*)0x7fff001fedb8 = v7204;

    // 0x141f508fe: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t626;
    *(uint8_t*)0x7fff001fedb6 = t627;
    *(uint8_t*)0x7fff001fedb5 = t628;
    *(uint8_t*)0x7fff001fedb4 = t629;
    *(uint8_t*)0x7fff001fedb3 = t630;
    *(uint8_t*)0x7fff001fedb2 = t631;
    *(uint8_t*)0x7fff001fedb1 = t632;
    *(uint64_t*)0x7fff001fedb0 = v7242;

    // 0x141f50960: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t633;
    *(uint8_t*)0x7fff001fedee = t634;
    *(uint8_t*)0x7fff001feded = t635;
    *(uint8_t*)0x7fff001fedec = t636;
    *(uint8_t*)0x7fff001fedeb = t637;
    *(uint8_t*)0x7fff001fedea = t638;
    *(uint8_t*)0x7fff001fede9 = t639;
    *(uint64_t*)0x7fff001fede8 = v7341;

    // 0x141f509ce: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t640;
    *(uint8_t*)0x7fff001fee06 = t641;
    *(uint8_t*)0x7fff001fee05 = t642;
    *(uint8_t*)0x7fff001fee04 = t643;
    *(uint8_t*)0x7fff001fee03 = t644;
    *(uint8_t*)0x7fff001fee02 = t645;
    *(uint8_t*)0x7fff001fee01 = t646;
    *(uint64_t*)0x7fff001fee00 = v7477;

    // 0x141f509e0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t647;
    *(uint8_t*)0x7fff001fee26 = t648;
    *(uint8_t*)0x7fff001fee25 = t649;
    *(uint8_t*)0x7fff001fee24 = t650;
    *(uint8_t*)0x7fff001fee23 = t651;
    *(uint8_t*)0x7fff001fee22 = t652;
    *(uint8_t*)0x7fff001fee21 = t653;
    *(uint64_t*)0x7fff001fee20 = v7501;

    // 0x141f50a13: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t654;
    *(uint8_t*)0x7fff001fee1e = t655;
    *(uint8_t*)0x7fff001fee1d = t656;
    *(uint8_t*)0x7fff001fee1c = t657;
    *(uint8_t*)0x7fff001fee1b = t658;
    *(uint8_t*)0x7fff001fee1a = t659;
    *(uint8_t*)0x7fff001fee19 = t660;
    *(uint64_t*)0x7fff001fee18 = v7564;

    // 0x141f50a4d: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t661;
    *(uint8_t*)0x7fff001fee76 = t662;
    *(uint8_t*)0x7fff001fee75 = t663;
    *(uint8_t*)0x7fff001fee74 = t664;
    *(uint8_t*)0x7fff001fee73 = t665;
    *(uint8_t*)0x7fff001fee72 = t666;
    *(uint8_t*)0x7fff001fee71 = t667;
    *(uint64_t*)0x7fff001fee70 = v7623;

    // 0x141f50a79: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t668;
    *(uint8_t*)0x7fff001fef2e = t669;
    *(uint8_t*)0x7fff001fef2d = t670;
    *(uint8_t*)0x7fff001fef2c = t671;
    *(uint8_t*)0x7fff001fef2b = t672;
    *(uint8_t*)0x7fff001fef2a = t673;
    *(uint8_t*)0x7fff001fef29 = t674;
    *(uint64_t*)0x7fff001fef28 = v7684;

    // 0x141f50ac4: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t675;
    *(uint8_t*)0x7fff001fef36 = t676;
    *(uint8_t*)0x7fff001fef35 = t677;
    *(uint8_t*)0x7fff001fef34 = t678;
    *(uint8_t*)0x7fff001fef33 = t679;
    *(uint8_t*)0x7fff001fef32 = t680;
    *(uint8_t*)0x7fff001fef31 = t681;
    *(uint64_t*)0x7fff001fef30 = v7780;

    // 0x141f50b02: mov qword ptr [rdi + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t682;
    *(uint8_t*)0x7fff001fef46 = t683;
    *(uint8_t*)0x7fff001fef45 = t684;
    *(uint8_t*)0x7fff001fef44 = t685;
    *(uint8_t*)0x7fff001fef43 = t686;
    *(uint8_t*)0x7fff001fef42 = t687;
    *(uint8_t*)0x7fff001fef41 = t688;
    *(uint64_t*)0x7fff001fef40 = v7829;

    // 0x141f50b10: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t689;
    *(uint8_t*)0x7fff001fef9e = t690;
    *(uint8_t*)0x7fff001fef9d = t691;
    *(uint8_t*)0x7fff001fef9c = t692;
    *(uint8_t*)0x7fff001fef9b = t693;
    *(uint8_t*)0x7fff001fef9a = t694;
    *(uint8_t*)0x7fff001fef99 = t695;
    *(uint64_t*)0x7fff001fef98 = v7848;

    // 0x141f50b2f: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t696;
    *(uint8_t*)0x7fff001fefb6 = t697;
    *(uint8_t*)0x7fff001fefb5 = t698;
    *(uint8_t*)0x7fff001fefb4 = t699;
    *(uint8_t*)0x7fff001fefb3 = t700;
    *(uint8_t*)0x7fff001fefb2 = t701;
    *(uint8_t*)0x7fff001fefb1 = t702;
    *(uint64_t*)0x7fff001fefb0 = v7887;

    // 0x141f50b8c: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t703;
    *(uint8_t*)0x7fff001fefde = t704;
    *(uint8_t*)0x7fff001fefdd = t705;
    *(uint8_t*)0x7fff001fefdc = t706;
    *(uint8_t*)0x7fff001fefdb = t707;
    *(uint8_t*)0x7fff001fefda = t708;
    *(uint8_t*)0x7fff001fefd9 = t709;
    *(uint64_t*)0x7fff001fefd8 = v8006;

    // 0x1403aee47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1403aee4c;

    // 0x1403aee54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1403aee58;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t710;
    *(uint8_t*)0x7fff001feff6 = t711;
    *(uint8_t*)0x7fff001feff5 = t712;
    *(uint8_t*)0x7fff001feff4 = t713;
    *(uint8_t*)0x7fff001feff3 = t714;
    *(uint8_t*)0x7fff001feff2 = t715;
    *(uint8_t*)0x7fff001feff1 = t716;
    *(uint64_t*)0x7fff001feff0 = v8215;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t717;
    *(uint8_t*)0x7fff001fefee = t718;
    *(uint8_t*)0x7fff001fefed = t719;
    *(uint8_t*)0x7fff001fefec = t720;
    *(uint8_t*)0x7fff001fefeb = t721;
    *(uint8_t*)0x7fff001fefea = t722;
    *(uint8_t*)0x7fff001fefe9 = t723;
    *(uint64_t*)0x7fff001fefe8 = v8191;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v8199;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v8231;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t738;
    *(uint8_t*)0x7fff001fefd6 = t739;
    *(uint8_t*)0x7fff001fefd5 = t740;
    *(uint8_t*)0x7fff001fefd4 = t741;
    *(uint8_t*)0x7fff001fefd3 = t742;
    *(uint8_t*)0x7fff001fefd2 = t743;
    *(uint8_t*)0x7fff001fefd1 = t744;
    *(uint64_t*)0x7fff001fefd0 = v8229;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8235;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v8437;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t745;
    *(uint8_t*)0xbd3692db420d234d = t746;
    *(uint8_t*)0xbd3692db420d234c = t747;
    *(uint8_t*)0xbd3692db420d234b = t748;
    *(uint8_t*)0xbd3692db420d234a = t749;
    *(uint8_t*)0xbd3692db420d2349 = t750;
    *(uint8_t*)0xbd3692db420d2348 = t751;
    *(uint64_t*)0xbd3692db420d2347 = t752;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t753;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t754;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t755;
    *(uint8_t*)0x7fff001fefa6 = t756;
    *(uint8_t*)0x7fff001fefa5 = t757;
    *(uint8_t*)0x7fff001fefa4 = t758;
    *(uint8_t*)0x7fff001fefa3 = t759;
    *(uint8_t*)0x7fff001fefa2 = t760;
    *(uint8_t*)0x7fff001fefa1 = t761;
    *(uint64_t*)0x7fff001fefa0 = v8526;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v8578;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t762;
    *(uint8_t*)0x7fff001fef8e = t763;
    *(uint8_t*)0x7fff001fef8d = t764;
    *(uint8_t*)0x7fff001fef8c = t765;
    *(uint8_t*)0x7fff001fef8b = t766;
    *(uint8_t*)0x7fff001fef8a = t767;
    *(uint8_t*)0x7fff001fef89 = t768;
    *(uint64_t*)0x7fff001fef88 = v8545;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8580;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t769;
    *(uint8_t*)0x7fff001fef7e = t770;
    *(uint8_t*)0x7fff001fef7d = t771;
    *(uint8_t*)0x7fff001fef7c = t772;
    *(uint8_t*)0x7fff001fef7b = t773;
    *(uint8_t*)0x7fff001fef7a = t774;
    *(uint8_t*)0x7fff001fef79 = t775;
    *(uint64_t*)0x7fff001fef78 = v8553;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t776;
    *(uint8_t*)0x7fff001fef76 = t777;
    *(uint8_t*)0x7fff001fef75 = t778;
    *(uint8_t*)0x7fff001fef74 = t779;
    *(uint8_t*)0x7fff001fef73 = t780;
    *(uint8_t*)0x7fff001fef72 = t781;
    *(uint8_t*)0x7fff001fef71 = t782;
    *(uint64_t*)0x7fff001fef70 = v8574;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8528;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
