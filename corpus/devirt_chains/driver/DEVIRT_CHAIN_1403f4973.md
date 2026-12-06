# Devirtualized pseudocode — chain driver_1403f4973

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f4973` |
| seed | `0x3f9a47443766e314` |
| insns_emulated | `3608` |
| expected_insns | `1002` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 6140 |
| stmts after lifting | 2205 |
| constant-only writes before fold | 1195 |
| constant-only writes after fold  | 1195 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259aa
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v3425 - v2792)
    t3 = (v3429 - v3185)
    t4 = (v3185 + v2792)
    t5 = (v3468 + v2403)
    t6 = zext<?>(v3749)
    t7 = zext<?>(v3752)
    t8 = (v3760 >> 0x1c)
    t9 = concat(0x0, ((v3789 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3797)
   t11 = (v3806 << 0x1c)
   t12 = (v3753 | v3808)
   t13 = (v3747 >> 0x38)
   t14 = concat(extract<63:8>(v3798), ((v3834 == 1) ? 0x1 : 0x0))
   t15 = concat(0x0, (((v3789 == 1) ? 0x1 : 0x0) & ((v3834 == 1) ? 0x1 : 0x0)))
   t16 = concat(0x0, ((((v3789 == 1) ? 0x1 : 0x0) & ((v3834 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3822)))
   t17 = (v3853 & v3815)
   t18 = zext<?>(v3863)
   t19 = (v3864 << 0x38)
   t20 = (v3855 | v3866)
   t21 = (v3882 - v3873)
   t22 = (v3894 + v3873)
   t23 = (v3902 - v3653)
   t24 = (v3910 + v3731)
   t25 = (v3918 + v3928)
   t26 = (v4235 * v3558)
   t27 = (v4246 + v4242)
   t28 = (v5010 ^ v5006)
   t29 = (v5012 * v5006)
   t30 = (v5023 >> 0x3c)
   t31 = (v5032 >> 0x20)
   t32 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t33 = (v5041 ^ v5019)
   t34 = (v5057 ^ v5055)
   t35 = (v5061 * v5055)
   t36 = (v5072 >> 0x3c)
   t37 = (v5081 >> 0x20)
   t38 = (v5083 >> (zext<64>(extract<7:0>(v5074)) & 0x3f))
   t39 = (v5048 * v5006)
   t40 = (v5090 ^ v5068)
   t41 = (v5101 * v5055)
   t42 = (v5097 ^ v5108)
   t43 = (v5121 ^ v5119)
   t44 = (v5125 * v5119)
   t45 = (v5136 >> 0x3c)
   t46 = (v5145 >> 0x20)
   t47 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t48 = (v5161 ^ v5112)
   t49 = (v5154 ^ v5132)
   t50 = (v5170 * v5119)
   t51 = (v5177 ^ v5108)
   t52 = (v5188 ^ v5181)
   t53 = (v5190 | v5163)
   t54 = concat(extract<63:8>(v5239), ((v5244 == 1) ? 0x1 : 0x0))
   t55 = (v5250 ^ v5248)
   t56 = (v5252 * v5248)
   t57 = (v5263 >> 0x3c)
   t58 = (v5272 >> 0x20)
   t59 = (v5274 >> (zext<64>(extract<7:0>(v5265)) & 0x3f))
   t60 = (v5281 ^ v5259)
   t61 = (v5288 * v5248)
   t62 = (v5295 ^ v5108)
   t63 = concat(0x0, ((v5330 == 1) ? 0x1 : 0x0))
   t64 = (v5340 ^ v5338)
   t65 = (v5342 * v5338)
   t66 = (v5353 >> 0x3c)
   t67 = (v5362 >> 0x20)
   t68 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
   t69 = (v5371 ^ v5349)
   t70 = (v5396 * v5338)
   t71 = (v5403 ^ v5108)
   t72 = (v5443 + v5435)
   t73 = (v5469 ^ v5465)
   t74 = (v5471 * v5465)
   t75 = (v5482 >> 0x3c)
   t76 = (v5491 >> 0x20)
   t77 = (v5493 >> (zext<64>(extract<7:0>(v5484)) & 0x3f))
   t78 = (v5500 ^ v5478)
   t79 = (v5516 ^ v5514)
   t80 = (v5518 * v5514)
   t81 = (v5529 >> 0x3c)
   t82 = (v5538 >> 0x20)
   t83 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t84 = (v5507 * v5465)
   t85 = (v5547 ^ v5525)
   t86 = (v5558 * v5514)
   t87 = (v5554 ^ v5565)
   t88 = (v5578 ^ v5576)
   t89 = (v5580 * v5576)
   t90 = (v5591 >> 0x3c)
   t91 = (v5600 >> 0x20)
   t92 = (v5602 >> (zext<64>(extract<7:0>(v5593)) & 0x3f))
   t93 = (v5616 ^ v5569)
   t94 = (v5609 ^ v5587)
   t95 = (v5625 * v5576)
   t96 = (v5632 ^ v5565)
   t97 = (v5643 ^ v5636)
   t98 = (v5645 | v5618)
   t99 = (v5674 ^ v5672)
  t100 = (v5676 * v5672)
  t101 = (v5687 >> 0x3c)
  t102 = (v5696 >> 0x20)
  t103 = (v5698 >> (zext<64>(extract<7:0>(v5689)) & 0x3f))
  t104 = (v5705 ^ v5683)
  t105 = (v5712 * v5672)
  t106 = (v5719 ^ v5565)
  t107 = (v5768 ^ v5723)
  t108 = concat(0x0, ((v5782 == 1) ? 0x1 : 0x0))
  t109 = (v5777 | v5659)
  t110 = concat(0x0, ((v5798 == 0) ? 0x1 : 0x0))
  t111 = zext<?>(v5842)
  t112 = (v5927 * v3517)
  t113 = (v5935 ^ v5933)
  t114 = (v5937 * v5933)
  t115 = (v5948 >> 0x3c)
  t116 = (v5957 >> 0x20)
  t117 = (v5959 >> (zext<64>(extract<7:0>(v5950)) & 0x3f))
  t118 = (v5975 ^ v5973)
  t119 = (v5977 * v5973)
  t120 = (v5988 >> 0x3c)
  t121 = (v5997 >> 0x20)
  t122 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t123 = (v5966 ^ v5944)
  t124 = (v6013 * v5933)
  t125 = (v6006 ^ v5984)
  t126 = (v6024 * v5973)
  t127 = (v6031 ^ v6020)
  t128 = (v6042 ^ v6035)
  t129 = (v6053 ^ v6051)
  t130 = (v6055 * v6051)
  t131 = (v6066 >> 0x3c)
  t132 = (v6075 >> 0x20)
  t133 = (v6077 >> (zext<64>(extract<7:0>(v6068)) & 0x3f))
  t134 = (v6084 ^ v6062)
  t135 = (v6091 * v6051)
  t136 = (v6098 ^ v6020)
  t137 = (v6109 ^ v6102)
  t138 = (v6120 ^ v6118)
  t139 = (v6122 * v6118)
  t140 = (v6133 >> 0x3c)
  t141 = (v6142 >> 0x20)
  t142 = (v6144 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
  t143 = (v6111 | v6044)
  t144 = (v6151 ^ v6129)
  t145 = (v6165 * v6118)
  t146 = (v6172 ^ v6020)
  t147 = (v6183 ^ v6176)
  t148 = (v6185 | v6158)
  t149 = concat(0x0, ((v6260 == 1) ? 0x1 : 0x0))
  t150 = (v6275 ^ v6273)
  t151 = (v6277 * v6273)
  t152 = (v6288 >> 0x3c)
  t153 = (v6297 >> 0x20)
  t154 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t155 = (v6306 ^ v6284)
  t156 = (v6313 * v6273)
  t157 = (v6320 ^ v6020)
  t158 = (v6376 + v6368)
  t159 = (v6634 - v6636)
  t160 = -(v6665)
  t161 = (v5929 - v6665)
  t162 = (v6799 & v6797)
  t163 = (v6787 & v6797)
  t164 = (v6776 >> 0x28)
  t165 = zext<?>(v6833)
  t166 = zext<?>(v6849)
  t167 = zext<?>(v6873)
  t168 = (v6874 << 0x28)
  t169 = (v6896 * v6898)
  t170 = (v6898 - v6889)
  t171 = -(v6918)
  t172 = (v6900 - v6918)
  t173 = (v7131 * v7129)
  t174 = (v7237 + v3472)
  t175 = concat(0x0, ((v7260 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7264)
  t177 = (v7286 | v7029)
  t178 = (v7300 * v7239)
  t179 = (v7534 + v5407)
  t180 = (v7592 + v7590)
  t181 = (v7979 * v7977)
  t182 = (v7985 >> 0x20)
  t183 = (v7994 >> 0x3c)
  t184 = (v7987 >> (zext<64>(extract<7:0>(v7996)) & 0x3f))
  t185 = (v8003 ^ v7981)
  t186 = (v8012 * v7977)
  t187 = (v8019 ^ v7973)
  t188 = (v8044 * v8023)
  t189 = -(v8046)
  t190 = (v8062 * v8023)
  t191 = (v8068 ^ v7973)
  t192 = (v8070 ^ v8064)
  t193 = (v8084 * v8023)
  t194 = (v8090 - v8086)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v3472)
  t280 = extract<55:48>(v3472)
  t281 = extract<47:40>(v3472)
  t282 = extract<39:32>(v3472)
  t283 = extract<31:24>(v3472)
  t284 = extract<23:16>(v3472)
  t285 = extract<15:8>(v3472)
  t286 = extract<63:56>(v3504)
  t287 = extract<55:48>(v3504)
  t288 = extract<47:40>(v3504)
  t289 = extract<39:32>(v3504)
  t290 = extract<31:24>(v3504)
  t291 = extract<23:16>(v3504)
  t292 = extract<15:8>(v3504)
  t293 = extract<63:56>(v3517)
  t294 = extract<55:48>(v3517)
  t295 = extract<47:40>(v3517)
  t296 = extract<39:32>(v3517)
  t297 = extract<31:24>(v3517)
  t298 = extract<23:16>(v3517)
  t299 = extract<15:8>(v3517)
  t300 = extract<63:56>(v3545)
  t301 = extract<55:48>(v3545)
  t302 = extract<47:40>(v3545)
  t303 = extract<39:32>(v3545)
  t304 = extract<31:24>(v3545)
  t305 = extract<23:16>(v3545)
  t306 = extract<15:8>(v3545)
  t307 = extract<63:56>(v3558)
  t308 = extract<55:48>(v3558)
  t309 = extract<47:40>(v3558)
  t310 = extract<39:32>(v3558)
  t311 = extract<31:24>(v3558)
  t312 = extract<23:16>(v3558)
  t313 = extract<15:8>(v3558)
  t314 = extract<63:56>(v3571)
  t315 = extract<55:48>(v3571)
  t316 = extract<47:40>(v3571)
  t317 = extract<39:32>(v3571)
  t318 = extract<31:24>(v3571)
  t319 = extract<23:16>(v3571)
  t320 = extract<15:8>(v3571)
  t321 = extract<63:56>(v3584)
  t322 = extract<55:48>(v3584)
  t323 = extract<47:40>(v3584)
  t324 = extract<39:32>(v3584)
  t325 = extract<31:24>(v3584)
  t326 = extract<23:16>(v3584)
  t327 = extract<15:8>(v3584)
  t328 = extract<63:56>(v3610)
  t329 = extract<55:48>(v3610)
  t330 = extract<47:40>(v3610)
  t331 = extract<39:32>(v3610)
  t332 = extract<31:24>(v3610)
  t333 = extract<23:16>(v3610)
  t334 = extract<15:8>(v3610)
  t335 = extract<63:56>(v3623)
  t336 = extract<55:48>(v3623)
  t337 = extract<47:40>(v3623)
  t338 = extract<39:32>(v3623)
  t339 = extract<31:24>(v3623)
  t340 = extract<23:16>(v3623)
  t341 = extract<15:8>(v3623)
  t342 = extract<31:0>((0x8 + v2792))
  t343 = (v3749 & 0xfffffff)
  t344 = extract<63:56>(v2792)
  t345 = extract<55:48>(v2792)
  t346 = extract<47:40>(v2792)
  t347 = extract<39:32>(v2792)
  t348 = extract<31:24>(v2792)
  t349 = extract<23:16>(v2792)
  t350 = extract<15:8>(v2792)
  t351 = (v3752 - 0x8)
  t352 = (extract<31:0>(v3773) + extract<31:0>(v3795))
  t353 = (v3797 & 0xfffffff)
  t354 = ((((v3789 == 1) ? 0x1 : 0x0) & ((v3834 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3822))
  t355 = zext<?>(v3862)
  t356 = (v5308 - v5315)
  t357 = extract<63:56>(v5407)
  t358 = extract<55:48>(v5407)
  t359 = extract<47:40>(v5407)
  t360 = extract<39:32>(v5407)
  t361 = extract<31:24>(v5407)
  t362 = extract<23:16>(v5407)
  t363 = extract<15:8>(v5407)
  t364 = extract<63:56>(v5652)
  t365 = extract<55:48>(v5652)
  t366 = extract<47:40>(v5652)
  t367 = extract<39:32>(v5652)
  t368 = extract<31:24>(v5652)
  t369 = extract<23:16>(v5652)
  t370 = extract<15:8>(v5652)
  t371 = (extract<31:0>(v5800) & 0x1)
  t372 = extract<63:56>(v6324)
  t373 = extract<55:48>(v6324)
  t374 = extract<47:40>(v6324)
  t375 = extract<39:32>(v6324)
  t376 = extract<31:24>(v6324)
  t377 = extract<23:16>(v6324)
  t378 = extract<15:8>(v6324)
  t379 = extract<63:56>(v6755)
  t380 = extract<55:48>(v6755)
  t381 = extract<47:40>(v6755)
  t382 = extract<39:32>(v6755)
  t383 = extract<31:24>(v6755)
  t384 = extract<23:16>(v6755)
  t385 = extract<15:8>(v6755)
  t386 = extract<31:0>(v6824)
  t387 = (v6808 - v6801)
  t388 = (extract<31:0>(v6824) + zext<?>(v6843))
  t389 = (v6849 - (v6833 + zext<?>(v6867)))
  t390 = extract<63:56>(v7004)
  t391 = extract<55:48>(v7004)
  t392 = extract<47:40>(v7004)
  t393 = extract<39:32>(v7004)
  t394 = extract<31:24>(v7004)
  t395 = extract<23:16>(v7004)
  t396 = extract<15:8>(v7004)
  t397 = extract<63:56>(v7141)
  t398 = extract<55:48>(v7141)
  t399 = extract<47:40>(v7141)
  t400 = extract<39:32>(v7141)
  t401 = extract<31:24>(v7141)
  t402 = extract<23:16>(v7141)
  t403 = extract<15:8>(v7141)
  t404 = extract<63:56>(v7181)
  t405 = extract<55:48>(v7181)
  t406 = extract<47:40>(v7181)
  t407 = extract<39:32>(v7181)
  t408 = extract<31:24>(v7181)
  t409 = extract<23:16>(v7181)
  t410 = extract<15:8>(v7181)
  t411 = (extract<31:0>(v5784) & extract<31:0>(v7262))
  t412 = extract<63:56>(v7321)
  t413 = extract<55:48>(v7321)
  t414 = extract<47:40>(v7321)
  t415 = extract<39:32>(v7321)
  t416 = extract<31:24>(v7321)
  t417 = extract<23:16>(v7321)
  t418 = extract<15:8>(v7321)
  t419 = extract<63:56>(v7851)
  t420 = extract<55:48>(v7851)
  t421 = extract<47:40>(v7851)
  t422 = extract<39:32>(v7851)
  t423 = extract<31:24>(v7851)
  t424 = extract<23:16>(v7851)
  t425 = extract<15:8>(v7851)
  t426 = extract<63:56>(v7859)
  t427 = extract<55:48>(v7859)
  t428 = extract<47:40>(v7859)
  t429 = extract<39:32>(v7859)
  t430 = extract<31:24>(v7859)
  t431 = extract<23:16>(v7859)
  t432 = extract<15:8>(v7859)
  t433 = extract<63:56>(v7891)
  t434 = extract<55:48>(v7891)
  t435 = extract<47:40>(v7891)
  t436 = extract<39:32>(v7891)
  t437 = extract<31:24>(v7891)
  t438 = extract<23:16>(v7891)
  t439 = extract<15:8>(v7891)
  t440 = extract<63:56>(v7889)
  t441 = extract<55:48>(v7889)
  t442 = extract<47:40>(v7889)
  t443 = extract<39:32>(v7889)
  t444 = extract<31:24>(v7889)
  t445 = extract<23:16>(v7889)
  t446 = extract<15:8>(v7889)
  t447 = extract<7:0>(v8037)
  t448 = (0x2 * extract<7:0>(v8037))
  t449 = (0x3 * extract<7:0>(v8037))
  t450 = (0x4 * extract<7:0>(v8037))
  t451 = (0x5 * extract<7:0>(v8037))
  t452 = (0x6 * extract<7:0>(v8037))
  t453 = (0x7 * extract<7:0>(v8037))
  t454 = (0x8 * extract<7:0>(v8037))
  t455 = (0x9 * extract<7:0>(v8037))
  t456 = (0xa * extract<7:0>(v8037))
  t457 = (0xb * extract<7:0>(v8037))
  t458 = (0xc * extract<7:0>(v8037))
  t459 = (0xd * extract<7:0>(v8037))
  t460 = (0xe * extract<7:0>(v8037))
  t461 = (0xf * extract<7:0>(v8037))
  t462 = (0x10 * extract<7:0>(v8037))
  t463 = (0x11 * extract<7:0>(v8037))
  t464 = (0x12 * extract<7:0>(v8037))
  t465 = (0x13 * extract<7:0>(v8037))
  t466 = (0x14 * extract<7:0>(v8037))
  t467 = (0x15 * extract<7:0>(v8037))
  t468 = (0x16 * extract<7:0>(v8037))
  t469 = (0x17 * extract<7:0>(v8037))
  t470 = (0x18 * extract<7:0>(v8037))
  t471 = (0x19 * extract<7:0>(v8037))
  t472 = (0x1a * extract<7:0>(v8037))
  t473 = (0x1b * extract<7:0>(v8037))
  t474 = (0x1c * extract<7:0>(v8037))
  t475 = (0x1d * extract<7:0>(v8037))
  t476 = (0x1e * extract<7:0>(v8037))
  t477 = (0x1f * extract<7:0>(v8037))
  t478 = (0x20 * extract<7:0>(v8037))
  t479 = (0x21 * extract<7:0>(v8037))
  t480 = (0x22 * extract<7:0>(v8037))
  t481 = (0x23 * extract<7:0>(v8037))
  t482 = (0x24 * extract<7:0>(v8037))
  t483 = (0x25 * extract<7:0>(v8037))
  t484 = (0x26 * extract<7:0>(v8037))
  t485 = (0x27 * extract<7:0>(v8037))
  t486 = (0x28 * extract<7:0>(v8037))
  t487 = (0x29 * extract<7:0>(v8037))
  t488 = (0x2a * extract<7:0>(v8037))
  t489 = (0x2b * extract<7:0>(v8037))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140174883: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ac3390: mov rbp, rsp
    rbp = v2770;

    // 0x142ac339a: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x142ac339f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142ac33ae: sub rax, r15
    rax = t1;

    // 0x142ac33bb: mov rdi, rcx
    rdi = v2794;

    // 0x142ac33be: mov rdx, rcx
    rdx = v2794;

    // 0x142ac33c1: xor rdi, rsi
    rdi = v2806;

    // 0x142ac33c8: mov rcx, rdi
    rcx = v2819;

    // 0x142ac33cf: mov rbx, rdi
    rbx = v2819;

    // 0x142ac33e3: mov r9, rdx
    r9 = v2810;

    // 0x142ac33e6: mov r11, rdx
    r11 = v2810;

    // 0x142ac33e9: xor r9, r8
    r9 = v2848;

    // 0x142ac33f0: mov rcx, r9
    rcx = v2861;

    // 0x142ac33f7: mov r10, r9
    r10 = v2861;

    // 0x142ac343b: mov r8, r11
    r8 = v2852;

    // 0x142ac343e: xor r8, rdi
    r8 = v2958;

    // 0x142ac3445: mov rcx, r8
    rcx = v2969;

    // 0x142ac344c: mov r9, r8
    r9 = v2969;

    // 0x142ac348d: mov r9, r11
    r9 = v2852;

    // 0x142ac3490: xor r9, r8
    r9 = v3066;

    // 0x142ac3497: mov rcx, r9
    rcx = v3077;

    // 0x142ac349e: mov r10, r9
    r10 = v3077;

    // 0x142ac34c3: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142ac34e3: imul rax, rcx
    rax = v2798;

    // 0x142ac34f9: mov r13, rdx
    r13 = v3206;

    // 0x142ac3539: mov r10, r11
    r10 = v2852;

    // 0x142ac3540: mov r8, r11
    r8 = v2852;

    // 0x142ac3543: xor r8, rsi
    r8 = v3281;

    // 0x142ac354a: mov rcx, r8
    rcx = v3305;

    // 0x142ac3551: mov rdi, r8
    rdi = v3305;

    // 0x142ac3565: xor r10, r9
    r10 = v3334;

    // 0x142ac356c: mov rcx, r10
    rcx = v3343;

    // 0x142ac3573: mov r11, r10
    r11 = v3343;

    // 0x142ac359b: mov rdi, rcx
    rdi = v3403;

    // 0x142ac35ac: mov rsi, rcx
    rsi = v3423;

    // 0x142ac35af: mov r10, rcx
    r10 = v3423;

    // 0x142ac35b2: sub rsi, r15
    rsi = t2;

    // 0x142ac35b5: sub rsi, rax
    rsi = t3;

    // 0x142ac35b8: add rax, r15
    rax = t4;

    // 0x142ac35bb: mov r8, rdx
    r8 = v3268;

    // 0x142ac35be: or r8, r13
    r8 = v3453;

    // 0x142ac35c1: imul rsi, r8
    rsi = v3437;

    // 0x142ac35d3: add rdx, qword ptr [r12 + 0x150]
    rdx = t5;

    // 0x142ac35e2: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142ac35ea: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142ac35f6: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142ac35ff: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142ac360b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142ac3613: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142ac3622: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x142ac362e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x142ac363d: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142ac365b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142ac3667: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142ac3688: mov r14, rbx
    r14 = v3148;

    // 0x142ac36a4: mov rdi, rdx
    rdi = v3543;

    // 0x142ac36aa: mov rsi, r10
    rsi = v3427;

    // 0x142ac36b0: mov r10, rsi
    r10 = v3702;

    // 0x142ac36ca: mov r11, r10
    r11 = v3733;

    // 0x142ac36d1: mov rcx, r15
    rcx = v2792;

    // 0x142ac36d4: lea ebx, [r15 + 8]
    rbx = t6;

    // 0x142ac36d8: and ebx, 0xfffffff
    rbx = t7;

    // 0x142ac36de: mov r13, r15
    r13 = v2792;

    // 0x142ac36e5: shr r13, 0x1c
    r13 = t8;

    // 0x142ac36ef: setb r15b
    r15 = t9;

    // 0x142ac36f3: add r13d, r15d
    r13 = t10;

    // 0x142ac36f6: mov rax, r13
    rax = v3798;

    // 0x142ac36f9: shl rax, 0x1c
    rax = t11;

    // 0x142ac36fd: or rbx, rax
    rbx = t12;

    // 0x142ac3700: shr rcx, 0x38
    rcx = t13;

    // 0x142ac370b: sete r13b
    r13 = t14;

    // 0x142ac370f: and r15b, r13b
    r15 = t15;

    // 0x142ac3712: add r15b, cl
    r15 = t16;

    // 0x142ac371f: and rax, rbx
    rax = t17;

    // 0x142ac3722: movzx ebx, r15b
    rbx = t18;

    // 0x142ac3726: shl rbx, 0x38
    rbx = t19;

    // 0x142ac372a: or rax, rbx
    rax = t20;

    // 0x142ac3734: mov rbx, r13
    rbx = v3880;

    // 0x142ac3737: sub rbx, rax
    rbx = t21;

    // 0x142ac373a: mov r15, rdi
    r15 = v3692;

    // 0x142ac373d: sub r15, r11
    r15 = v3892;

    // 0x142ac3740: add r15, rax
    r15 = t22;

    // 0x142ac3743: sub r15, r9
    r15 = t23;

    // 0x142ac3746: add r15, r12
    r15 = t24;

    // 0x142ac3749: mov r12, qword ptr [rbp - 0x28]
    r12 = v3167;

    // 0x142ac374d: imul rbx, r12
    rbx = v3884;

    // 0x142ac3751: add r15, rbx
    r15 = t25;

    // 0x142ac3754: sub r10, r11
    r10 = v3733;

    // 0x142ac375a: add r9, r11
    r9 = v3948;

    // 0x142ac375d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3238;

    // 0x142ac3765: sub r10, r15
    r10 = v3940;

    // 0x142ac3768: add r9, r15
    r9 = v3956;

    // 0x142ac3770: add r9, r10
    r9 = v3978;

    // 0x142ac3792: mov r11, qword ptr [rbp - 0x58]
    r11 = v3530;

    // 0x142ac37aa: imul r10, r12
    r10 = v4042;

    // 0x142ac37be: imul r9, r8
    r9 = v4066;

    // 0x142ac37d5: mov r9, qword ptr [rbp - 0x70]
    r9 = v3636;

    // 0x142ac37ea: mov rax, r13
    rax = v4024;

    // 0x142ac3813: imul r10, r12
    r10 = v4138;

    // 0x142ac382a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3677;

    // 0x142ac3832: sub r9, rsi
    r9 = v4183;

    // 0x142ac384f: imul r9, qword ptr [rbp - 0x78]
    r9 = t26;

    // 0x142ac3857: add rdi, r9
    rdi = t27;

    // 0x142ac385a: sub rdi, rsi
    rdi = v4254;

    // 0x142ac3860: mov r9, rdx
    r9 = v3543;

    // 0x142ac386a: add r8, rsi
    r8 = v4270;

    // 0x142ac3871: sub rdi, rax
    rdi = v4262;

    // 0x142ac3874: add r8, rax
    r8 = v4291;

    // 0x142ac3877: mov r10, qword ptr [rbp - 8]
    r10 = v3206;

    // 0x142ac387f: add r8, rdi
    r8 = v4311;

    // 0x142ac38d2: add rsi, rax
    rsi = v4350;

    // 0x142ac38e5: imul rdi, r12
    rdi = v4394;

    // 0x142ac3900: sub rcx, rax
    rcx = v4457;

    // 0x142ac3913: add rsi, rax
    rsi = v4483;

    // 0x142ac391a: add rsi, rdx
    rsi = v4491;

    // 0x142ac394b: mov r13, rbx
    r13 = v3964;

    // 0x142ac395e: sub rax, rdx
    rax = v4562;

    // 0x142ac3971: add rcx, rdx
    rcx = v4588;

    // 0x142ac3985: add rax, rdi
    rax = v4606;

    // 0x142ac39a0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4000;

    // 0x142ac39a4: mov rax, rdi
    rax = v4641;

    // 0x142ac39a7: xor rax, rdx
    rax = v4639;

    // 0x142ac39ae: mov rcx, rax
    rcx = v4652;

    // 0x142ac39b5: mov rsi, rax
    rsi = v4652;

    // 0x142ac39cc: mov r8, rdi
    r8 = v4641;

    // 0x142ac39cf: mov r9, rdi
    r9 = v4641;

    // 0x142ac39d2: xor r8, rax
    r8 = v4688;

    // 0x142ac39d9: mov rcx, r8
    rcx = v4701;

    // 0x142ac39e0: mov rdi, r8
    rdi = v4701;

    // 0x142ac3a02: mov r8, r9
    r8 = v4692;

    // 0x142ac3a05: mov r10, r9
    r10 = v4692;

    // 0x142ac3a08: xor r8, rax
    r8 = v4752;

    // 0x142ac3a0f: mov rcx, r8
    rcx = v4765;

    // 0x142ac3a16: mov r9, r8
    r9 = v4765;

    // 0x142ac3a1d: shr r9, cl
    r9 = v4780;

    // 0x142ac3a4e: mov r8, r10
    r8 = v4756;

    // 0x142ac3a51: xor r8, rdi
    r8 = v4831;

    // 0x142ac3a58: mov rcx, r8
    rcx = v4842;

    // 0x142ac3a5f: mov r9, r8
    r9 = v4842;

    // 0x142ac3a93: mov r8, r10
    r8 = v4756;

    // 0x142ac3a96: xor r8, rax
    r8 = v4914;

    // 0x142ac3a9d: mov rcx, r8
    rcx = v4925;

    // 0x142ac3aa4: mov r9, r8
    r9 = v4925;

    // 0x142ac3acf: mov r10, rax
    r10 = v4986;

    // 0x142ac3ae3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3610;

    // 0x142ac3ae7: mov rax, rsi
    rax = v5008;

    // 0x142ac3aea: xor rax, r8
    rax = t28;

    // 0x142ac3aed: imul rax, r8
    rax = t29;

    // 0x142ac3af1: mov rcx, rax
    rcx = v5019;

    // 0x142ac3af4: shr rcx, 0x3c
    rcx = t30;

    // 0x142ac3af8: mov rdi, rax
    rdi = v5019;

    // 0x142ac3afb: shr rdi, 0x20
    rdi = t31;

    // 0x142ac3aff: shr rdi, cl
    rdi = t32;

    // 0x142ac3b02: xor rdi, rax
    rdi = t33;

    // 0x142ac3b0f: mov r9, rsi
    r9 = v5008;

    // 0x142ac3b12: mov r11, rsi
    r11 = v5008;

    // 0x142ac3b15: xor r9, rax
    r9 = t34;

    // 0x142ac3b18: imul r9, rax
    r9 = t35;

    // 0x142ac3b1c: mov rcx, r9
    rcx = v5068;

    // 0x142ac3b1f: shr rcx, 0x3c
    rcx = t36;

    // 0x142ac3b23: mov rsi, r9
    rsi = v5068;

    // 0x142ac3b26: shr rsi, 0x20
    rsi = t37;

    // 0x142ac3b2a: shr rsi, cl
    rsi = t38;

    // 0x142ac3b2d: imul rdi, r8
    rdi = t39;

    // 0x142ac3b31: xor rsi, r9
    rsi = t40;

    // 0x142ac3b34: imul rsi, rax
    rsi = t41;

    // 0x142ac3b38: xor rdi, rsi
    rdi = t42;

    // 0x142ac3b45: mov r8, r11
    r8 = v5059;

    // 0x142ac3b48: mov rbx, r11
    rbx = v5059;

    // 0x142ac3b4b: xor r8, rax
    r8 = t43;

    // 0x142ac3b4e: imul r8, rax
    r8 = t44;

    // 0x142ac3b52: mov rcx, r8
    rcx = v5132;

    // 0x142ac3b55: shr rcx, 0x3c
    rcx = t45;

    // 0x142ac3b59: mov r9, r8
    r9 = v5132;

    // 0x142ac3b5c: shr r9, 0x20
    r9 = t46;

    // 0x142ac3b60: shr r9, cl
    r9 = t47;

    // 0x142ac3b6d: xor rcx, rdi
    rcx = t48;

    // 0x142ac3b70: xor r9, r8
    r9 = t49;

    // 0x142ac3b73: imul r9, rax
    r9 = t50;

    // 0x142ac3b77: xor r9, rsi
    r9 = t51;

    // 0x142ac3b84: xor rax, r9
    rax = t52;

    // 0x142ac3b8b: mov r11, r14
    r11 = v3651;

    // 0x142ac3b91: mov r14, r15
    r14 = v4209;

    // 0x142ac3ba5: sub rdi, rdx
    rdi = v5225;

    // 0x142ac3bac: or rax, rcx
    rax = t53;

    // 0x142ac3baf: sete al
    rax = t54;

    // 0x142ac3bbc: mov r9, rbx
    r9 = v5123;

    // 0x142ac3bbf: xor r9, r8
    r9 = t55;

    // 0x142ac3bc2: imul r9, r8
    r9 = t56;

    // 0x142ac3bc6: mov rcx, r9
    rcx = v5259;

    // 0x142ac3bc9: shr rcx, 0x3c
    rcx = t57;

    // 0x142ac3bcd: mov r10, r9
    r10 = v5259;

    // 0x142ac3bd0: shr r10, 0x20
    r10 = t58;

    // 0x142ac3bd4: shr r10, cl
    r10 = t59;

    // 0x142ac3bd7: xor r10, r9
    r10 = t60;

    // 0x142ac3bda: imul r10, r8
    r10 = t61;

    // 0x142ac3bde: mov r8, r15
    r8 = v4209;

    // 0x142ac3be4: xor r10, rsi
    r10 = t62;

    // 0x142ac3bf6: sete cl
    rcx = t63;

    // 0x142ac3bf9: mov r10, rcx
    r10 = v5332;

    // 0x142ac3c0a: mov r9, rbx
    r9 = v5123;

    // 0x142ac3c0d: xor r9, r8
    r9 = t64;

    // 0x142ac3c10: imul r9, r8
    r9 = t65;

    // 0x142ac3c14: mov rcx, r9
    rcx = v5349;

    // 0x142ac3c17: shr rcx, 0x3c
    rcx = t66;

    // 0x142ac3c1b: mov rbx, r9
    rbx = v5349;

    // 0x142ac3c1e: shr rbx, 0x20
    rbx = t67;

    // 0x142ac3c22: shr rbx, cl
    rbx = t68;

    // 0x142ac3c2c: xor rbx, r9
    rbx = t69;

    // 0x142ac3c2f: imul rbx, r8
    rbx = t70;

    // 0x142ac3c33: xor rbx, rsi
    rbx = t71;

    // 0x142ac3c3d: add rdi, rdx
    rdi = v5197;

    // 0x142ac3c40: mov rax, rbx
    rax = v5407;

    // 0x142ac3c43: sub rax, rdi
    rax = v5433;

    // 0x142ac3c50: add r14, rax
    r14 = t72;

    // 0x142ac3c57: add r14, rdi
    r14 = v5425;

    // 0x142ac3c64: mov r15, qword ptr [rbp - 0x50]
    r15 = v2792;

    // 0x142ac3c68: mov rax, r15
    rax = v5467;

    // 0x142ac3c6b: xor rax, rsi
    rax = t73;

    // 0x142ac3c6e: imul rax, rsi
    rax = t74;

    // 0x142ac3c72: mov rcx, rax
    rcx = v5478;

    // 0x142ac3c75: shr rcx, 0x3c
    rcx = t75;

    // 0x142ac3c79: mov rdx, rax
    rdx = v5478;

    // 0x142ac3c7c: shr rdx, 0x20
    rdx = t76;

    // 0x142ac3c80: shr rdx, cl
    rdx = t77;

    // 0x142ac3c83: xor rdx, rax
    rdx = t78;

    // 0x142ac3c90: mov r8, r15
    r8 = v5467;

    // 0x142ac3c93: xor r8, rdi
    r8 = t79;

    // 0x142ac3c96: imul r8, rdi
    r8 = t80;

    // 0x142ac3c9a: mov rcx, r8
    rcx = v5525;

    // 0x142ac3c9d: shr rcx, 0x3c
    rcx = t81;

    // 0x142ac3ca1: mov rax, r8
    rax = v5525;

    // 0x142ac3ca4: shr rax, 0x20
    rax = t82;

    // 0x142ac3ca8: shr rax, cl
    rax = t83;

    // 0x142ac3cab: imul rdx, rsi
    rdx = t84;

    // 0x142ac3caf: xor rax, r8
    rax = t85;

    // 0x142ac3cb2: imul rax, rdi
    rax = t86;

    // 0x142ac3cb6: xor rdx, rax
    rdx = t87;

    // 0x142ac3cc3: mov rdi, r15
    rdi = v5467;

    // 0x142ac3cc6: xor rdi, rsi
    rdi = t88;

    // 0x142ac3cc9: imul rdi, rsi
    rdi = t89;

    // 0x142ac3ccd: mov rcx, rdi
    rcx = v5587;

    // 0x142ac3cd0: shr rcx, 0x3c
    rcx = t90;

    // 0x142ac3cd4: mov r8, rdi
    r8 = v5587;

    // 0x142ac3cd7: shr r8, 0x20
    r8 = t91;

    // 0x142ac3cdb: shr r8, cl
    r8 = t92;

    // 0x142ac3ce8: xor rcx, rdx
    rcx = t93;

    // 0x142ac3ceb: xor r8, rdi
    r8 = t94;

    // 0x142ac3cee: imul r8, rsi
    r8 = t95;

    // 0x142ac3cf2: xor r8, rax
    r8 = t96;

    // 0x142ac3cff: xor rdx, r8
    rdx = t97;

    // 0x142ac3d02: or rdx, rcx
    rdx = t98;

    // 0x142ac3d05: mov r8, rdx
    r8 = v5652;

    // 0x142ac3d19: mov rsi, r15
    rsi = v5467;

    // 0x142ac3d1c: xor rsi, rdx
    rsi = t99;

    // 0x142ac3d1f: imul rsi, rdx
    rsi = t100;

    // 0x142ac3d23: mov rcx, rsi
    rcx = v5683;

    // 0x142ac3d26: shr rcx, 0x3c
    rcx = t101;

    // 0x142ac3d2a: mov rdi, rsi
    rdi = v5683;

    // 0x142ac3d2d: shr rdi, 0x20
    rdi = t102;

    // 0x142ac3d31: shr rdi, cl
    rdi = t103;

    // 0x142ac3d34: xor rdi, rsi
    rdi = t104;

    // 0x142ac3d37: imul rdi, rdx
    rdi = t105;

    // 0x142ac3d3b: xor rdi, rax
    rdi = t106;

    // 0x142ac3d44: mov r15, r11
    r15 = v5201;

    // 0x142ac3d51: sub r11, r14
    r11 = v5741;

    // 0x142ac3d6e: xor rax, rdi
    rax = t107;

    // 0x142ac3d71: sete bl
    rbx = t108;

    // 0x142ac3d76: or rax, r8
    rax = t109;

    // 0x142ac3d79: setne sil
    rsi = t110;

    // 0x142ac3d87: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2852;

    // 0x142ac3d8b: xor rdx, rax
    rdx = v5802;

    // 0x142ac3d92: mov rcx, rdx
    rcx = v5813;

    // 0x142ac3d99: mov rdi, rdx
    rdi = v5813;

    // 0x142ac3da3: and esi, r12d
    rsi = t111;

    // 0x142ac3da9: mov r10, rsi
    r10 = v5850;

    // 0x142ac3dbf: mov rax, rdi
    rax = v5881;

    // 0x142ac3dc2: sub rax, r14
    rax = v5899;

    // 0x142ac3dc5: sub rax, r11
    rax = v5901;

    // 0x142ac3ddf: imul rdi, qword ptr [rbp - 0x60]
    rdi = t112;

    // 0x142ac3dee: mov rdx, rdi
    rdx = v5929;

    // 0x142ac3df1: xor rdx, rax
    rdx = t113;

    // 0x142ac3df4: imul rdx, rax
    rdx = t114;

    // 0x142ac3df8: mov rcx, rdx
    rcx = v5944;

    // 0x142ac3dfb: shr rcx, 0x3c
    rcx = t115;

    // 0x142ac3dff: mov rsi, rdx
    rsi = v5944;

    // 0x142ac3e02: shr rsi, 0x20
    rsi = t116;

    // 0x142ac3e06: shr rsi, cl
    rsi = t117;

    // 0x142ac3e13: mov r12, rdi
    r12 = v5929;

    // 0x142ac3e16: xor r12, r9
    r12 = t118;

    // 0x142ac3e19: imul r12, r9
    r12 = t119;

    // 0x142ac3e1d: mov rcx, r12
    rcx = v5984;

    // 0x142ac3e20: shr rcx, 0x3c
    rcx = t120;

    // 0x142ac3e24: mov r13, r12
    r13 = v5984;

    // 0x142ac3e27: shr r13, 0x20
    r13 = t121;

    // 0x142ac3e2b: shr r13, cl
    r13 = t122;

    // 0x142ac3e2e: xor rsi, rdx
    rsi = t123;

    // 0x142ac3e31: imul rsi, rax
    rsi = t124;

    // 0x142ac3e35: xor r13, r12
    r13 = t125;

    // 0x142ac3e38: imul r13, r9
    r13 = t126;

    // 0x142ac3e3c: xor r13, rsi
    r13 = t127;

    // 0x142ac3e49: xor rax, r13
    rax = t128;

    // 0x142ac3e56: mov r9, rdi
    r9 = v5929;

    // 0x142ac3e59: xor r9, rdx
    r9 = t129;

    // 0x142ac3e5c: imul r9, rdx
    r9 = t130;

    // 0x142ac3e60: mov rcx, r9
    rcx = v6062;

    // 0x142ac3e63: shr rcx, 0x3c
    rcx = t131;

    // 0x142ac3e67: mov r12, r9
    r12 = v6062;

    // 0x142ac3e6a: shr r12, 0x20
    r12 = t132;

    // 0x142ac3e6e: shr r12, cl
    r12 = t133;

    // 0x142ac3e71: xor r12, r9
    r12 = t134;

    // 0x142ac3e74: imul r12, rdx
    r12 = t135;

    // 0x142ac3e78: xor r12, rsi
    r12 = t136;

    // 0x142ac3e85: xor r9, r12
    r9 = t137;

    // 0x142ac3e92: mov r12, rdi
    r12 = v5929;

    // 0x142ac3e95: xor r12, rdx
    r12 = t138;

    // 0x142ac3e98: imul r12, rdx
    r12 = t139;

    // 0x142ac3e9c: mov rcx, r12
    rcx = v6129;

    // 0x142ac3e9f: shr rcx, 0x3c
    rcx = t140;

    // 0x142ac3ea3: mov r13, r12
    r13 = v6129;

    // 0x142ac3ea6: shr r13, 0x20
    r13 = t141;

    // 0x142ac3eaa: shr r13, cl
    r13 = t142;

    // 0x142ac3ead: or r9, rax
    r9 = t143;

    // 0x142ac3eb0: xor r13, r12
    r13 = t144;

    // 0x142ac3eb3: imul r13, rdx
    r13 = t145;

    // 0x142ac3eb7: xor r13, rsi
    r13 = t146;

    // 0x142ac3ec4: xor rcx, r13
    rcx = t147;

    // 0x142ac3ecb: mov r10, qword ptr [rbp - 8]
    r10 = v3206;

    // 0x142ac3ee0: add rax, r14
    rax = v5457;

    // 0x142ac3eed: sub rdx, rax
    rdx = v6228;

    // 0x142ac3efc: or rcx, r9
    rcx = t148;

    // 0x142ac3f05: sete r12b
    r12 = t149;

    // 0x142ac3f16: mov r9, rdi
    r9 = v5929;

    // 0x142ac3f19: xor r9, r13
    r9 = t150;

    // 0x142ac3f1c: imul r9, r13
    r9 = t151;

    // 0x142ac3f20: mov rcx, r9
    rcx = v6284;

    // 0x142ac3f23: shr rcx, 0x3c
    rcx = t152;

    // 0x142ac3f27: mov r10, r9
    r10 = v6284;

    // 0x142ac3f2a: shr r10, 0x20
    r10 = t153;

    // 0x142ac3f2e: shr r10, cl
    r10 = t154;

    // 0x142ac3f31: xor r10, r9
    r10 = t155;

    // 0x142ac3f34: imul r10, r13
    r10 = t156;

    // 0x142ac3f38: xor r10, rsi
    r10 = t157;

    // 0x142ac3f42: mov rcx, r10
    rcx = v6324;

    // 0x142ac3f45: sub rcx, r14
    rcx = v6342;

    // 0x142ac3f48: sub rcx, r11
    rcx = v6344;

    // 0x142ac3f4b: sub rcx, r8
    rcx = v6352;

    // 0x142ac3f4e: sub rcx, rdx
    rcx = v6360;

    // 0x142ac3f5b: add rsi, rcx
    rsi = t158;

    // 0x142ac3f5e: add rax, qword ptr [rbp - 0x80]
    rax = v3491;

    // 0x142ac3f62: add rax, rdx
    rax = v6386;

    // 0x142ac3f7d: add rcx, rsi
    rcx = v6404;

    // 0x142ac3f80: mov r13, rcx
    r13 = v6427;

    // 0x142ac3f90: mov r11, qword ptr [rbp - 0x48]
    r11 = v4000;

    // 0x142ac3f94: mov rax, r11
    rax = v6465;

    // 0x142ac3f9a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3504;

    // 0x142ac3fa1: sub r8, rax
    r8 = v6476;

    // 0x142ac3fa4: mov r10, qword ptr [rbp - 0x30]
    r10 = v5207;

    // 0x142ac3fa8: or r10, qword ptr [rbp - 0x20]
    r10 = v5378;

    // 0x142ac3fac: mov rcx, r10
    rcx = v6488;

    // 0x142ac3fb3: add rax, rcx
    rax = v6497;

    // 0x142ac3fb6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4335;

    // 0x142ac3fba: sub rdx, rax
    rdx = v6509;

    // 0x142ac3fbd: mov r9, qword ptr [rbp - 0x90]
    r9 = v5751;

    // 0x142ac3fc8: add rcx, rdx
    rcx = v6521;

    // 0x142ac3fcb: sub r8, rcx
    r8 = v6478;

    // 0x142ac3fce: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2792;

    // 0x142ac3fd2: sub rsi, rax
    rsi = v6541;

    // 0x142ac3fd5: sub rsi, rdx
    rsi = v6543;

    // 0x142ac3fd8: add rdx, rax
    rdx = v6501;

    // 0x142ac3fdb: mov rax, r8
    rax = v6533;

    // 0x142ac3fde: mov r8, qword ptr [rbp - 0x10]
    r8 = v5850;

    // 0x142ac3fe6: sub rsi, rax
    rsi = v6551;

    // 0x142ac3fe9: add rdx, rax
    rdx = v6571;

    // 0x142ac3fec: or r12, qword ptr [rbp - 0x18]
    r12 = v6238;

    // 0x142ac3ff4: add rdx, rsi
    rdx = v6598;

    // 0x142ac3ff7: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x142ac4005: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3517;

    // 0x142ac4009: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3571;

    // 0x142ac4010: sub rcx, rsi
    rcx = t159;

    // 0x142ac4013: mov rax, r10
    rax = v6488;

    // 0x142ac4016: mov r13, r10
    r13 = v6488;

    // 0x142ac4021: add rsi, rax
    rsi = v6636;

    // 0x142ac4024: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2852;

    // 0x142ac4028: sub rdx, rsi
    rdx = t160;

    // 0x142ac402f: mov r10, r9
    r10 = v6519;

    // 0x142ac4032: add rax, rdx
    rax = v6683;

    // 0x142ac4035: sub rcx, rax
    rcx = v6638;

    // 0x142ac4038: sub rdi, rsi
    rdi = t161;

    // 0x142ac403b: sub rdi, rdx
    rdi = v6705;

    // 0x142ac403e: add rdx, rsi
    rdx = v6665;

    // 0x142ac4041: mov rax, rcx
    rax = v6697;

    // 0x142ac4048: sub rdi, rax
    rdi = v6713;

    // 0x142ac404b: add rdx, rax
    rdx = v6721;

    // 0x142ac4052: add rdx, rdi
    rdx = v6743;

    // 0x142ac4059: mov rax, r11
    rax = v6465;

    // 0x142ac405c: mov r8, qword ptr [rbp - 0x40]
    r8 = v3610;

    // 0x142ac4060: or rax, r8
    rax = v6776;

    // 0x142ac4063: lea rdx, [r11 + r8]
    rdx = v6776;

    // 0x142ac4067: mov rsi, rdx
    rsi = v6785;

    // 0x142ac4077: mov rcx, r8
    rcx = v6776;

    // 0x142ac407a: and rcx, rdi
    rcx = t162;

    // 0x142ac407d: and rsi, rdi
    rsi = t163;

    // 0x142ac4080: mov rax, r11
    rax = v6465;

    // 0x142ac4087: shr r8, 0x28
    r8 = t164;

    // 0x142ac408e: or r9d, r8d
    r9 = t165;

    // 0x142ac4094: adc eax, r8d
    rax = t166;

    // 0x142ac409d: sbb eax, r9d
    rax = t167;

    // 0x142ac40a0: shl rax, 0x28
    rax = t168;

    // 0x142ac40a4: or rax, rdx
    rax = v6882;

    // 0x142ac40b1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3545;

    // 0x142ac40b8: imul rdx, rsi
    rdx = t169;

    // 0x142ac40bc: sub rsi, rax
    rsi = t170;

    // 0x142ac40bf: mov rdi, rsi
    rdi = v6904;

    // 0x142ac40c6: add rax, rdi
    rax = v6889;

    // 0x142ac40c9: sub r11, rax
    r11 = t171;

    // 0x142ac40d0: add rdi, r11
    rdi = v6934;

    // 0x142ac40d3: sub rsi, rdi
    rsi = v6904;

    // 0x142ac40d6: sub rdx, rax
    rdx = t172;

    // 0x142ac40d9: add rax, r11
    rax = v6918;

    // 0x142ac40dc: sub rdx, r11
    rdx = v6954;

    // 0x142ac40df: mov r13, qword ptr [rbp - 0x10]
    r13 = v5850;

    // 0x142ac40e7: add rax, rsi
    rax = v6962;

    // 0x142ac40ea: sub rdx, rsi
    rdx = v6970;

    // 0x142ac40f1: add rdx, rax
    rdx = v6984;

    // 0x142ac40fb: mov r11, qword ptr [rbp - 0x88]
    r11 = v5739;

    // 0x142ac4107: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3268;

    // 0x142ac4113: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2852;

    // 0x142ac4117: mov rsi, rdi
    rsi = v7040;

    // 0x142ac411a: mov r14, qword ptr [rbp - 0x70]
    r14 = v3636;

    // 0x142ac411e: sub rsi, r14
    rsi = v7042;

    // 0x142ac4127: or rax, r13
    rax = v7056;

    // 0x142ac413c: mov r8, rdi
    r8 = v7040;

    // 0x142ac413f: sub rdx, r14
    rdx = v7076;

    // 0x142ac4142: sub rdx, rsi
    rdx = v7082;

    // 0x142ac4149: add rdx, rsi
    rdx = v7070;

    // 0x142ac414c: add rdx, r14
    rdx = v7044;

    // 0x142ac4156: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3558;

    // 0x142ac4164: imul rcx, rdx
    rcx = t173;

    // 0x142ac416c: add rcx, rdx
    rcx = v7129;

    // 0x142ac4176: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3584;

    // 0x142ac417d: sub rsi, r8
    rsi = v7160;

    // 0x142ac4180: or rax, r12
    rax = v7063;

    // 0x142ac4183: imul rax, rsi
    rax = v7162;

    // 0x142ac4187: add rax, r8
    rax = v7177;

    // 0x142ac419b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3597;

    // 0x142ac41aa: add rax, rdx
    rax = v7202;

    // 0x142ac41d0: add rdx, qword ptr [rbp - 0x108]
    rdx = t174;

    // 0x142ac41e1: sete sil
    rsi = t175;

    // 0x142ac41e5: and ebx, esi
    rbx = t176;

    // 0x142ac41e7: or rbx, qword ptr [rbp - 0x118]
    rbx = v7265;

    // 0x142ac41ee: or rbx, qword ptr [rbp - 0x120]
    rbx = v7272;

    // 0x142ac41f5: or rbx, qword ptr [rbp - 0x128]
    rbx = v7279;

    // 0x142ac41fc: or rbx, r9
    rbx = t177;

    // 0x142ac41ff: or rbx, r12
    rbx = v7293;

    // 0x142ac4202: imul rbx, rdx
    rbx = t178;

    // 0x142ac4213: add rcx, rbx
    rcx = v7307;

    // 0x142ac422e: mov r8, qword ptr [rbp - 0x110]
    r8 = v3623;

    // 0x142ac4235: mov r9, qword ptr [rbp - 0x68]
    r9 = v4335;

    // 0x142ac4239: sub r8, r9
    r8 = v7357;

    // 0x142ac4246: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4986;

    // 0x142ac425b: add rcx, rdx
    rcx = v7377;

    // 0x142ac425e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6488;

    // 0x142ac426a: sub rax, r9
    rax = v7349;

    // 0x142ac426d: sub rax, rsi
    rax = v7397;

    // 0x142ac427d: mov r14, r10
    r14 = v6687;

    // 0x142ac4284: add rdi, rsi
    rdi = v7393;

    // 0x142ac4287: mov rsi, r8
    rsi = v7361;

    // 0x142ac428a: sub rsi, rdi
    rsi = v7437;

    // 0x142ac428d: mov rax, rsi
    rax = v7439;

    // 0x142ac4294: add rdi, rax
    rdi = v7449;

    // 0x142ac4297: sub rsi, rax
    rsi = v7439;

    // 0x142ac429a: mov rax, r9
    rax = v7359;

    // 0x142ac429d: add rax, rdi
    rax = v7453;

    // 0x142ac42a3: mov r9, qword ptr [rbp - 0x18]
    r9 = v6238;

    // 0x142ac42ab: add rax, rdi
    rax = v7489;

    // 0x142ac42ae: sub rsi, rdi
    rsi = v7461;

    // 0x142ac42b1: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6266;

    // 0x142ac42bc: add rsi, rax
    rsi = v7493;

    // 0x142ac42d0: add rax, qword ptr [rbp - 0xb0]
    rax = t179;

    // 0x142ac42dc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5881;

    // 0x142ac42e0: sub rdi, rax
    rdi = v7548;

    // 0x142ac42f4: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6324;

    // 0x142ac42fb: sub rdi, rax
    rdi = v7572;

    // 0x142ac42fe: sub rdi, rsi
    rdi = v7574;

    // 0x142ac4301: mov r10, rdi
    r10 = v7582;

    // 0x142ac430e: add rdi, r10
    rdi = t180;

    // 0x142ac4311: add rax, qword ptr [rbp - 0x80]
    rax = v3491;

    // 0x142ac4315: add rax, rsi
    rax = v7602;

    // 0x142ac4329: add rsi, rdi
    rsi = v7620;

    // 0x142ac4341: sub rdx, rcx
    rdx = v7373;

    // 0x142ac434e: add rsi, rdx
    rsi = v7665;

    // 0x142ac4355: sub rdx, rsi
    rdx = v7657;

    // 0x142ac4362: add rdi, rdx
    rdi = v7687;

    // 0x142ac4369: sub rdx, rdi
    rdx = v7679;

    // 0x142ac4376: add r8, rdx
    r8 = v7709;

    // 0x142ac437d: sub rdx, r8
    rdx = v7701;

    // 0x142ac438a: add r9, rdx
    r9 = v7731;

    // 0x142ac4391: add rax, qword ptr [rbp - 0xd8]
    rax = v3543;

    // 0x142ac4398: add rax, rcx
    rax = v7745;

    // 0x142ac439b: add rax, rsi
    rax = v7753;

    // 0x142ac439e: add rax, rdi
    rax = v7761;

    // 0x142ac43a1: add rax, r8
    rax = v7769;

    // 0x142ac43a4: add rax, r9
    rax = v7777;

    // 0x142ac43b8: mov r12, r15
    r12 = v6610;

    // 0x142ac43c2: pop rbp
    rbp = v2057;

    // 0x1403afb79: mov rsp, r12
    rsp = v7811;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6602;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6755;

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
    r9 = v7004;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7110;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7141;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7181;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7212;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7321;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7515;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7845;

    // 0x14014ff7b: mov rax, rcx
    rax = v7839;

    // 0x14014ff88: mov r10, rsi
    r10 = v7973;

    // 0x14014ff8b: imul r10, r8
    r10 = t181;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7981;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t182;

    // 0x14014ff96: mov rcx, r10
    rcx = v7981;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t183;

    // 0x14014ff9d: shr rbx, cl
    rbx = t184;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7895;

    // 0x14014ffa3: xor rbx, r10
    rbx = t185;

    // 0x14014ffa6: imul rbx, r8
    rbx = t186;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t187;

    // 0x14014ffb1: or rax, r9
    rax = v7869;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t188;

    // 0x14014ffc9: neg rcx
    rcx = t189;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t190;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t191;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t192;

    // 0x14014fff8: imul rdx, rbx
    rdx = t193;

    // 0x140150003: sub r9, rdx
    r9 = t194;

    // 0x140150006: mov rdx, rax
    rdx = v8037;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x1403f498a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140174894: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401748a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ac338f: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ac3420: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac3426: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2943;

    // 0x142ac3460: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x142ac3472: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac3478: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3051;

    // 0x142ac34c0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac34ce: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3150;

    // 0x142ac34df: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3167;

    // 0x142ac34f3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9b2d6b28cefcea32;

    // 0x142ac34fc: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3206;

    // 0x142ac350c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5bbb37f7ca9bc7e;

    // 0x142ac3512: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3238;

    // 0x142ac3522: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5bbb37f7ca9bc7d;

    // 0x142ac3528: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3268;

    // 0x142ac353c: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2852;

    // 0x142ac359e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x31;
    *(uint8_t*)0x7fff001fed36 = 0x1a;
    *(uint8_t*)0x7fff001fed35 = 0xab;
    *(uint8_t*)0x7fff001fed34 = 0x65;
    *(uint8_t*)0x7fff001fed33 = 0xf1;
    *(uint8_t*)0x7fff001fed32 = 0xed;
    *(uint8_t*)0x7fff001fed31 = 0x36;
    *(uint64_t*)0x7fff001fed30 = v3403;

    // 0x142ac35db: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t279;
    *(uint8_t*)0x7fff001fed2e = t280;
    *(uint8_t*)0x7fff001fed2d = t281;
    *(uint8_t*)0x7fff001fed2c = t282;
    *(uint8_t*)0x7fff001fed2b = t283;
    *(uint8_t*)0x7fff001fed2a = t284;
    *(uint8_t*)0x7fff001fed29 = t285;
    *(uint64_t*)0x7fff001fed28 = v3472;

    // 0x142ac35e6: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xf8;
    *(uint8_t*)0x7fff001fedb6 = 0xa6;
    *(uint8_t*)0x7fff001fedb5 = 0x19;
    *(uint8_t*)0x7fff001fedb4 = 0xf2;
    *(uint8_t*)0x7fff001fedb3 = 0xe8;
    *(uint8_t*)0x7fff001fedb2 = 0xaa;
    *(uint8_t*)0x7fff001fedb1 = 0x2b;
    *(uint64_t*)0x7fff001fedb0 = v3491;

    // 0x142ac35ef: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t286;
    *(uint8_t*)0x7fff001fed76 = t287;
    *(uint8_t*)0x7fff001fed75 = t288;
    *(uint8_t*)0x7fff001fed74 = t289;
    *(uint8_t*)0x7fff001fed73 = t290;
    *(uint8_t*)0x7fff001fed72 = t291;
    *(uint8_t*)0x7fff001fed71 = t292;
    *(uint64_t*)0x7fff001fed70 = v3504;

    // 0x142ac35fb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t293;
    *(uint8_t*)0x7fff001fedd6 = t294;
    *(uint8_t*)0x7fff001fedd5 = t295;
    *(uint8_t*)0x7fff001fedd4 = t296;
    *(uint8_t*)0x7fff001fedd3 = t297;
    *(uint8_t*)0x7fff001fedd2 = t298;
    *(uint8_t*)0x7fff001fedd1 = t299;
    *(uint64_t*)0x7fff001fedd0 = v3517;

    // 0x142ac3607: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3530;

    // 0x142ac361b: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t300;
    *(uint8_t*)0x7fff001fed56 = t301;
    *(uint8_t*)0x7fff001fed55 = t302;
    *(uint8_t*)0x7fff001fed54 = t303;
    *(uint8_t*)0x7fff001fed53 = t304;
    *(uint8_t*)0x7fff001fed52 = t305;
    *(uint8_t*)0x7fff001fed51 = t306;
    *(uint64_t*)0x7fff001fed50 = v3545;

    // 0x142ac362a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t307;
    *(uint8_t*)0x7fff001fedbe = t308;
    *(uint8_t*)0x7fff001fedbd = t309;
    *(uint8_t*)0x7fff001fedbc = t310;
    *(uint8_t*)0x7fff001fedbb = t311;
    *(uint8_t*)0x7fff001fedba = t312;
    *(uint8_t*)0x7fff001fedb9 = t313;
    *(uint64_t*)0x7fff001fedb8 = v3558;

    // 0x142ac3636: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t314;
    *(uint8_t*)0x7fff001fed66 = t315;
    *(uint8_t*)0x7fff001fed65 = t316;
    *(uint8_t*)0x7fff001fed64 = t317;
    *(uint8_t*)0x7fff001fed63 = t318;
    *(uint8_t*)0x7fff001fed62 = t319;
    *(uint8_t*)0x7fff001fed61 = t320;
    *(uint64_t*)0x7fff001fed60 = v3571;

    // 0x142ac3645: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t321;
    *(uint8_t*)0x7fff001fed46 = t322;
    *(uint8_t*)0x7fff001fed45 = t323;
    *(uint8_t*)0x7fff001fed44 = t324;
    *(uint8_t*)0x7fff001fed43 = t325;
    *(uint8_t*)0x7fff001fed42 = t326;
    *(uint8_t*)0x7fff001fed41 = t327;
    *(uint64_t*)0x7fff001fed40 = v3584;

    // 0x142ac3654: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3597;

    // 0x142ac3663: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t328;
    *(uint8_t*)0x7fff001fedf6 = t329;
    *(uint8_t*)0x7fff001fedf5 = t330;
    *(uint8_t*)0x7fff001fedf4 = t331;
    *(uint8_t*)0x7fff001fedf3 = t332;
    *(uint8_t*)0x7fff001fedf2 = t333;
    *(uint8_t*)0x7fff001fedf1 = t334;
    *(uint64_t*)0x7fff001fedf0 = v3610;

    // 0x142ac366f: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t335;
    *(uint8_t*)0x7fff001fed26 = t336;
    *(uint8_t*)0x7fff001fed25 = t337;
    *(uint8_t*)0x7fff001fed24 = t338;
    *(uint8_t*)0x7fff001fed23 = t339;
    *(uint8_t*)0x7fff001fed22 = t340;
    *(uint8_t*)0x7fff001fed21 = t341;
    *(uint64_t*)0x7fff001fed20 = v3623;

    // 0x142ac367a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3636;

    // 0x142ac369a: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xf3baa0dda625da7c;

    // 0x142ac36a0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3677;

    // 0x142ac36b6: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x142ac36d4: lea ebx, [r15 + 8]
    *(bytes<0>*)<sym> = t342;

    // 0x142ac36d8: and ebx, 0xfffffff
    *(bytes<0>*)<sym> = t343;

    // 0x142ac36e1: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t344;
    *(uint8_t*)0x7fff001fede6 = t345;
    *(uint8_t*)0x7fff001fede5 = t346;
    *(uint8_t*)0x7fff001fede4 = t347;
    *(uint8_t*)0x7fff001fede3 = t348;
    *(uint8_t*)0x7fff001fede2 = t349;
    *(uint8_t*)0x7fff001fede1 = t350;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x142ac36ec: cmp ebx, 8
    *(bytes<0>*)<sym> = t351;

    // 0x142ac36f3: add r13d, r15d
    *(bytes<0>*)<sym> = t352;

    // 0x142ac3704: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = t353;

    // 0x142ac3722: movzx ebx, r15b
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x142ac3781: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4000;

    // 0x142ac37d9: mov qword ptr [r8 + rax], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4104;

    // 0x142ac3863: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3543;

    // 0x142ac3890: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4335;

    // 0x142ac3992: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4618;

    // 0x142ac3ac2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x751bfbc01166c2d4;

    // 0x142ac3ad2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4986;

    // 0x142ac3b97: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5207;

    // 0x142ac3bf3: cmp r10, rax
    *(bytes<0>*)<sym> = t356;

    // 0x142ac3c28: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5378;

    // 0x142ac3c36: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t357;
    *(uint8_t*)0x7fff001fed86 = t358;
    *(uint8_t*)0x7fff001fed85 = t359;
    *(uint8_t*)0x7fff001fed84 = t360;
    *(uint8_t*)0x7fff001fed83 = t361;
    *(uint8_t*)0x7fff001fed82 = t362;
    *(uint8_t*)0x7fff001fed81 = t363;
    *(uint64_t*)0x7fff001fed80 = v5407;

    // 0x142ac3d08: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v5652;

    // 0x142ac3d57: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5751;

    // 0x142ac3da3: and esi, r12d
    *(bytes<0>*)<sym> = t371;

    // 0x142ac3dac: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5850;

    // 0x142ac3dbb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x41;
    *(uint8_t*)0x7fff001fee0e = 0xaa;
    *(uint8_t*)0x7fff001fee0d = 0x51;
    *(uint8_t*)0x7fff001fee0c = 0xd4;
    *(uint8_t*)0x7fff001fee0b = 0x16;
    *(uint8_t*)0x7fff001fee0a = 0xcf;
    *(uint8_t*)0x7fff001fee09 = 0x5f;
    *(uint64_t*)0x7fff001fee08 = v5881;

    // 0x142ac3ed2: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0x43;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0xf;
    *(uint8_t*)0x7fff001fedab = 0xfa;
    *(uint8_t*)0x7fff001fedaa = 0xf4;
    *(uint8_t*)0x7fff001feda9 = 0xbd;
    *(uint64_t*)0x7fff001feda8 = v5739;

    // 0x142ac3ef4: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6238;

    // 0x142ac3f3b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t372;
    *(uint8_t*)0x7fff001fed96 = t373;
    *(uint8_t*)0x7fff001fed95 = t374;
    *(uint8_t*)0x7fff001fed94 = t375;
    *(uint8_t*)0x7fff001fed93 = t376;
    *(uint8_t*)0x7fff001fed92 = t377;
    *(uint8_t*)0x7fff001fed91 = t378;
    *(uint64_t*)0x7fff001fed90 = v6324;

    // 0x142ac3f72: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6266;

    // 0x142ac3f83: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x21;
    *(uint8_t*)0x7fff001fee2e = 0xe0;
    *(uint8_t*)0x7fff001fee2d = 0xee;
    *(uint8_t*)0x7fff001fee2c = 0x9c;
    *(uint8_t*)0x7fff001fee2b = 0x3e;
    *(uint8_t*)0x7fff001fee2a = 0x72;
    *(uint8_t*)0x7fff001fee29 = 0xfa;
    *(uint64_t*)0x7fff001fee28 = v6427;

    // 0x142ac3ffe: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = 0x21;
    *(uint8_t*)0x7fff001fee46 = 0xe0;
    *(uint8_t*)0x7fff001fee45 = 0xee;
    *(uint8_t*)0x7fff001fee44 = 0x9c;
    *(uint8_t*)0x7fff001fee43 = 0x3e;
    *(uint8_t*)0x7fff001fee42 = 0x72;
    *(uint8_t*)0x7fff001fee41 = 0xfa;
    *(uint64_t*)0x7fff001fee40 = v6435;

    // 0x142ac4001: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6602;

    // 0x142ac4019: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6488;

    // 0x142ac4055: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
    *(uint64_t*)0x7fff001fee70 = v6755;

    // 0x142ac408e: or r9d, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x142ac4091: cmp rsi, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x142ac4094: adc eax, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x142ac409a: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6808;

    // 0x142ac409d: sbb eax, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x142ac40f4: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v7004;

    // 0x142ac414f: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7110;

    // 0x142ac416f: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v7141;

    // 0x142ac418a: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
    *(uint64_t*)0x7fff001fef60 = v7181;

    // 0x142ac41ad: mov qword ptr [r15 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7212;

    // 0x142ac41d9: cmp qword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = v5652;

    // 0x142ac41e5: and ebx, esi
    *(bytes<0>*)<sym> = t411;

    // 0x142ac4216: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t412;
    *(uint8_t*)0x7fff001fef96 = t413;
    *(uint8_t*)0x7fff001fef95 = t414;
    *(uint8_t*)0x7fff001fef94 = t415;
    *(uint8_t*)0x7fff001fef93 = t416;
    *(uint8_t*)0x7fff001fef92 = t417;
    *(uint8_t*)0x7fff001fef91 = t418;
    *(uint64_t*)0x7fff001fef90 = v7321;

    // 0x142ac42bf: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7515;

    // 0x142ac432c: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7632;

    // 0x1403afb7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x1403afb81;

    // 0x1403afb89: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x1403afb8d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t419;
    *(uint8_t*)0x7fff001feff6 = t420;
    *(uint8_t*)0x7fff001feff5 = t421;
    *(uint8_t*)0x7fff001feff4 = t422;
    *(uint8_t*)0x7fff001feff3 = t423;
    *(uint8_t*)0x7fff001feff2 = t424;
    *(uint8_t*)0x7fff001feff1 = t425;
    *(uint64_t*)0x7fff001feff0 = v7851;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t426;
    *(uint8_t*)0x7fff001fefee = t427;
    *(uint8_t*)0x7fff001fefed = t428;
    *(uint8_t*)0x7fff001fefec = t429;
    *(uint8_t*)0x7fff001fefeb = t430;
    *(uint8_t*)0x7fff001fefea = t431;
    *(uint8_t*)0x7fff001fefe9 = t432;
    *(uint64_t*)0x7fff001fefe8 = v7859;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t433;
    *(uint8_t*)0x7fff001fefe6 = t434;
    *(uint8_t*)0x7fff001fefe5 = t435;
    *(uint8_t*)0x7fff001fefe4 = t436;
    *(uint8_t*)0x7fff001fefe3 = t437;
    *(uint8_t*)0x7fff001fefe2 = t438;
    *(uint8_t*)0x7fff001fefe1 = t439;
    *(uint64_t*)0x7fff001fefe0 = v7891;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t440;
    *(uint8_t*)0x7fff001fefde = t441;
    *(uint8_t*)0x7fff001fefdd = t442;
    *(uint8_t*)0x7fff001fefdc = t443;
    *(uint8_t*)0x7fff001fefdb = t444;
    *(uint8_t*)0x7fff001fefda = t445;
    *(uint8_t*)0x7fff001fefd9 = t446;
    *(uint64_t*)0x7fff001fefd8 = v7889;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;
```
