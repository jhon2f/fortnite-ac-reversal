# Devirtualized pseudocode — chain driver_140423a8b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140423a8b` |
| seed | `0x16ed45a428f6bf31` |
| insns_emulated | `3736` |
| expected_insns | `1052` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a44` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1033 |
| raw mem_writes | 6390 |
| stmts after lifting | 2337 |
| constant-only writes before fold | 1327 |
| constant-only writes after fold  | 1327 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 690 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a46
```

## CSE common sub-expressions

```
    t1 = (v4879 - v4886)
    t2 = (v4907 + v4886)
    t3 = (v4921 ^ v4919)
    t4 = (v4923 * v4919)
    t5 = (v4934 >> 0x3c)
    t6 = (v4943 >> 0x20)
    t7 = (v4945 >> (zext<64>(extract<7:0>(v4936)) & 0x3f))
    t8 = (v4959 + v4899)
    t9 = (v4952 ^ v4930)
   t10 = (v4969 * v4919)
   t11 = (v4982 ^ v4980)
   t12 = (v4984 * v4980)
   t13 = (v4995 >> 0x3c)
   t14 = (v5004 >> 0x20)
   t15 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
   t16 = (v5013 ^ v4991)
   t17 = (v5020 * v4980)
   t18 = (v4976 ^ v5027)
   t19 = (v5040 ^ v5038)
   t20 = (v5042 * v5038)
   t21 = (v5053 >> 0x3c)
   t22 = (v5062 >> 0x20)
   t23 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t24 = (v5078 ^ v5031)
   t25 = (v5071 ^ v5049)
   t26 = (v5087 * v5038)
   t27 = (v5094 ^ v5027)
   t28 = (v5105 ^ v5098)
   t29 = (v5107 | v5080)
   t30 = concat(0x0, ((v5126 == 1) ? 0x1 : 0x0))
   t31 = (v4911 ^ v5130)
   t32 = (v5132 * v5130)
   t33 = (v5143 >> 0x3c)
   t34 = (v5152 >> 0x20)
   t35 = (v5154 >> (zext<64>(extract<7:0>(v5145)) & 0x3f))
   t36 = concat(extract<63:8>(v5098), 0x61)
   t37 = (v5161 ^ v5139)
   t38 = (v5271 * v5130)
   t39 = (v5278 ^ v5027)
   t40 = concat(0x0, ((v5304 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5327)
   t42 = (v5328 * v4961)
   t43 = (v5505 - v5507)
   t44 = (v5509 - v5496)
   t45 = (v5525 + v5517)
   t46 = (v5561 ^ v5559)
   t47 = (v5563 * v5559)
   t48 = (v5574 >> 0x3c)
   t49 = (v5583 >> 0x20)
   t50 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t51 = (v5592 ^ v5570)
   t52 = (v5618 * v5559)
   t53 = (v5631 ^ v5629)
   t54 = (v5635 * v5629)
   t55 = (v5646 >> 0x3c)
   t56 = (v5655 >> 0x20)
   t57 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
   t58 = (v5664 ^ v5642)
   t59 = (v5503 ^ v5680)
   t60 = (v5682 * v5680)
   t61 = (v5693 >> 0x3c)
   t62 = (v5702 >> 0x20)
   t63 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
   t64 = (v5678 * v5629)
   t65 = (v5711 ^ v5689)
   t66 = (v5722 * v5680)
   t67 = (v5729 ^ v5625)
   t68 = (v5742 ^ v5740)
   t69 = (v5744 * v5740)
   t70 = (v5755 >> 0x3c)
   t71 = (v5764 >> 0x20)
   t72 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
   t73 = (v5780 ^ v5733)
   t74 = (v5773 ^ v5751)
   t75 = (v5802 * v5740)
   t76 = (v5809 ^ v5625)
   t77 = (v5820 ^ v5813)
   t78 = (v5335 + v5840)
   t79 = (v5718 ^ v5625)
   t80 = (v5868 + v5850)
   t81 = (v5822 | v5789)
   t82 = concat(0x0, ((v5890 == 1) ? 0x1 : 0x0))
   t83 = (v5896 ^ v5894)
   t84 = (v5898 * v5894)
   t85 = (v5909 >> 0x3c)
   t86 = (v5918 >> 0x20)
   t87 = (v5920 >> (zext<64>(extract<7:0>(v5911)) & 0x3f))
   t88 = (v5927 ^ v5905)
   t89 = (v5949 * v5894)
   t90 = (v5956 ^ v5625)
   t91 = (v5967 ^ v5960)
   t92 = concat(0x0, ((v5974 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5991)
   t94 = (v5870 * v5999)
   t95 = (v6074 - v6070)
   t96 = (v6086 + v6070)
   t97 = (v6063 - v6090)
   t98 = (v6106 + v6098)
   t99 = (v6116 + v6090)
  t100 = (v6199 - v6162)
  t101 = (v6213 - v6162)
  t102 = (v6231 + v6223)
  t103 = (v6290 - v6162)
  t104 = (v6335 - v6303)
  t105 = (v6357 + v6349)
  t106 = (v6303 + v5170)
  t107 = (v6383 + v6375)
  t108 = (v6533 - v5840)
  t109 = (v6551 * v6558)
  t110 = (v6572 * v6570)
  t111 = (v6574 + v6560)
  t112 = (v6676 * v6558)
  t113 = (v6566 * v6829)
  t114 = (v6678 + v6831)
  t115 = (v6558 * v6876)
  t116 = (v6878 + v6831)
  t117 = (v6578 + v6892)
  t118 = (v6882 - v6892)
  t119 = (v6937 | v5782)
  t120 = (v6939 | v5822)
  t121 = concat(0x0, ((v6968 == 0) ? 0x1 : 0x0))
  t122 = (v6970 | v6972)
  t123 = (v7067 - v7050)
  t124 = (v7166 | v6972)
  t125 = (v7168 | v7054)
  t126 = (v7156 * v7186)
  t127 = (v7379 - v7372)
  t128 = (v7389 + v7381)
  t129 = (v7391 * v7186)
  t130 = (v7405 + v7399)
  t131 = (v7434 * v7436)
  t132 = (v6974 * v7436)
  t133 = (v7448 * v7446)
  t134 = (v7450 + v7438)
  t135 = (v7442 * v7432)
  t136 = (v7466 * v7436)
  t137 = (v7470 + v7462)
  t138 = (v7468 * v7446)
  t139 = (v7490 + v7462)
  t140 = (v7454 + v7502)
  t141 = (v7494 - v7502)
  t142 = (v7545 + v5850)
  t143 = (v7547 * v7164)
  t144 = (v7561 + v7557)
  t145 = (v7565 - v7563)
  t146 = (v7563 + v7577)
  t147 = (v7577 + v7557)
  t148 = (v7597 - v7581)
  t149 = (v7621 - v7613)
  t150 = (v7631 + v7623)
  t151 = (v7655 - v7647)
  t152 = (v7681 + v7673)
  t153 = (v7751 * v7555)
  t154 = (v7757 * v7555)
  t155 = (v7763 + v7759)
  t156 = (v7759 - v7773)
  t157 = (v7785 + v7777)
  t158 = (v7777 - v7795)
  t159 = (v7807 + v7799)
  t160 = (v7829 + v7821)
  t161 = (v7851 + v7843)
  t162 = (v7873 + v7865)
  t163 = (v7753 + v2803)
  t164 = (v7887 + v7773)
  t165 = (v7895 + v7795)
  t166 = (v7943 + v7935)
  t167 = (v7945 + v6397)
  t168 = (v8129 * v8127)
  t169 = (v8135 >> 0x20)
  t170 = (v8144 >> 0x3c)
  t171 = (v8137 >> (zext<64>(extract<7:0>(v8146)) & 0x3f))
  t172 = (v8153 ^ v8131)
  t173 = (v8162 * v8127)
  t174 = (v8169 ^ v8123)
  t175 = (v8194 * v8173)
  t176 = -(v8196)
  t177 = (v8212 * v8173)
  t178 = (v8218 ^ v8123)
  t179 = (v8220 ^ v8214)
  t180 = (v8234 * v8173)
  t181 = (v8240 - v8236)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v4886)
  t267 = extract<55:48>(v4886)
  t268 = extract<47:40>(v4886)
  t269 = extract<39:32>(v4886)
  t270 = extract<31:24>(v4886)
  t271 = extract<23:16>(v4886)
  t272 = extract<15:8>(v4886)
  t273 = extract<63:56>(v5183)
  t274 = extract<55:48>(v5183)
  t275 = extract<47:40>(v5183)
  t276 = extract<39:32>(v5183)
  t277 = extract<31:24>(v5183)
  t278 = extract<23:16>(v5183)
  t279 = extract<15:8>(v5183)
  t280 = extract<63:56>(v5196)
  t281 = extract<55:48>(v5196)
  t282 = extract<47:40>(v5196)
  t283 = extract<39:32>(v5196)
  t284 = extract<31:24>(v5196)
  t285 = extract<23:16>(v5196)
  t286 = extract<15:8>(v5196)
  t287 = extract<63:56>(v5209)
  t288 = extract<55:48>(v5209)
  t289 = extract<47:40>(v5209)
  t290 = extract<39:32>(v5209)
  t291 = extract<31:24>(v5209)
  t292 = extract<23:16>(v5209)
  t293 = extract<15:8>(v5209)
  t294 = extract<63:56>(v5222)
  t295 = extract<55:48>(v5222)
  t296 = extract<47:40>(v5222)
  t297 = extract<39:32>(v5222)
  t298 = extract<31:24>(v5222)
  t299 = extract<23:16>(v5222)
  t300 = extract<15:8>(v5222)
  t301 = extract<63:56>(v5235)
  t302 = extract<55:48>(v5235)
  t303 = extract<47:40>(v5235)
  t304 = extract<39:32>(v5235)
  t305 = extract<31:24>(v5235)
  t306 = extract<23:16>(v5235)
  t307 = extract<15:8>(v5235)
  t308 = extract<63:56>(v5248)
  t309 = extract<55:48>(v5248)
  t310 = extract<47:40>(v5248)
  t311 = extract<39:32>(v5248)
  t312 = extract<31:24>(v5248)
  t313 = extract<23:16>(v5248)
  t314 = extract<15:8>(v5248)
  t315 = (v5282 - v5289)
  t316 = (extract<31:0>(v5325) & extract<31:0>(v5128))
  t317 = extract<63:56>(v5782)
  t318 = extract<55:48>(v5782)
  t319 = extract<47:40>(v5782)
  t320 = extract<39:32>(v5782)
  t321 = extract<31:24>(v5782)
  t322 = extract<23:16>(v5782)
  t323 = extract<15:8>(v5782)
  t324 = extract<63:56>(v5822)
  t325 = extract<55:48>(v5822)
  t326 = extract<47:40>(v5822)
  t327 = extract<39:32>(v5822)
  t328 = extract<31:24>(v5822)
  t329 = extract<23:16>(v5822)
  t330 = extract<15:8>(v5822)
  t331 = extract<63:56>(v5850)
  t332 = extract<55:48>(v5850)
  t333 = extract<47:40>(v5850)
  t334 = extract<39:32>(v5850)
  t335 = extract<31:24>(v5850)
  t336 = extract<23:16>(v5850)
  t337 = extract<15:8>(v5850)
  t338 = extract<63:56>(v5842)
  t339 = extract<55:48>(v5842)
  t340 = extract<47:40>(v5842)
  t341 = extract<39:32>(v5842)
  t342 = extract<31:24>(v5842)
  t343 = extract<23:16>(v5842)
  t344 = extract<15:8>(v5842)
  t345 = extract<63:56>(v5969)
  t346 = extract<55:48>(v5969)
  t347 = extract<47:40>(v5969)
  t348 = extract<39:32>(v5969)
  t349 = extract<31:24>(v5969)
  t350 = extract<23:16>(v5969)
  t351 = extract<15:8>(v5969)
  t352 = (extract<31:0>(v5989) & extract<31:0>(v5892))
  t353 = extract<63:56>(v5992)
  t354 = extract<55:48>(v5992)
  t355 = extract<47:40>(v5992)
  t356 = extract<39:32>(v5992)
  t357 = extract<31:24>(v5991)
  t358 = extract<23:16>(v5991)
  t359 = extract<15:8>(v5991)
  t360 = extract<63:56>(v6397)
  t361 = extract<55:48>(v6397)
  t362 = extract<47:40>(v6397)
  t363 = extract<39:32>(v6397)
  t364 = extract<31:24>(v6397)
  t365 = extract<23:16>(v6397)
  t366 = extract<15:8>(v6397)
  t367 = extract<63:56>(v6655)
  t368 = extract<55:48>(v6655)
  t369 = extract<47:40>(v6655)
  t370 = extract<39:32>(v6655)
  t371 = extract<31:24>(v6655)
  t372 = extract<23:16>(v6655)
  t373 = extract<15:8>(v6655)
  t374 = extract<63:56>(v6918)
  t375 = extract<55:48>(v6918)
  t376 = extract<47:40>(v6918)
  t377 = extract<39:32>(v6918)
  t378 = extract<31:24>(v6918)
  t379 = extract<23:16>(v6918)
  t380 = extract<15:8>(v6918)
  t381 = extract<63:56>(v7227)
  t382 = extract<55:48>(v7227)
  t383 = extract<47:40>(v7227)
  t384 = extract<39:32>(v7227)
  t385 = extract<31:24>(v7227)
  t386 = extract<23:16>(v7227)
  t387 = extract<15:8>(v7227)
  t388 = extract<63:56>(v7253)
  t389 = extract<55:48>(v7253)
  t390 = extract<47:40>(v7253)
  t391 = extract<39:32>(v7253)
  t392 = extract<31:24>(v7253)
  t393 = extract<23:16>(v7253)
  t394 = extract<15:8>(v7253)
  t395 = extract<63:56>(v7266)
  t396 = extract<55:48>(v7266)
  t397 = extract<47:40>(v7266)
  t398 = extract<39:32>(v7266)
  t399 = extract<31:24>(v7266)
  t400 = extract<23:16>(v7266)
  t401 = extract<15:8>(v7266)
  t402 = extract<63:56>(v7205)
  t403 = extract<55:48>(v7205)
  t404 = extract<47:40>(v7205)
  t405 = extract<39:32>(v7205)
  t406 = extract<31:24>(v7205)
  t407 = extract<23:16>(v7205)
  t408 = extract<15:8>(v7205)
  t409 = extract<63:56>(v7355)
  t410 = extract<55:48>(v7355)
  t411 = extract<47:40>(v7355)
  t412 = extract<39:32>(v7355)
  t413 = extract<31:24>(v7355)
  t414 = extract<23:16>(v7355)
  t415 = extract<15:8>(v7355)
  t416 = extract<63:56>(v7413)
  t417 = extract<55:48>(v7413)
  t418 = extract<47:40>(v7413)
  t419 = extract<39:32>(v7413)
  t420 = extract<31:24>(v7413)
  t421 = extract<23:16>(v7413)
  t422 = extract<15:8>(v7413)
  t423 = extract<63:56>(v7526)
  t424 = extract<55:48>(v7526)
  t425 = extract<47:40>(v7526)
  t426 = extract<39:32>(v7526)
  t427 = extract<31:24>(v7526)
  t428 = extract<23:16>(v7526)
  t429 = extract<15:8>(v7526)
  t430 = extract<63:56>(v7697)
  t431 = extract<55:48>(v7697)
  t432 = extract<47:40>(v7697)
  t433 = extract<39:32>(v7697)
  t434 = extract<31:24>(v7697)
  t435 = extract<23:16>(v7697)
  t436 = extract<15:8>(v7697)
  t437 = extract<63:56>(v8001)
  t438 = extract<55:48>(v8001)
  t439 = extract<47:40>(v8001)
  t440 = extract<39:32>(v8001)
  t441 = extract<31:24>(v8001)
  t442 = extract<23:16>(v8001)
  t443 = extract<15:8>(v8001)
  t444 = extract<63:56>(v8009)
  t445 = extract<55:48>(v8009)
  t446 = extract<47:40>(v8009)
  t447 = extract<39:32>(v8009)
  t448 = extract<31:24>(v8009)
  t449 = extract<23:16>(v8009)
  t450 = extract<15:8>(v8009)
  t451 = extract<63:56>(v8041)
  t452 = extract<55:48>(v8041)
  t453 = extract<47:40>(v8041)
  t454 = extract<39:32>(v8041)
  t455 = extract<31:24>(v8041)
  t456 = extract<23:16>(v8041)
  t457 = extract<15:8>(v8041)
  t458 = extract<63:56>(v8039)
  t459 = extract<55:48>(v8039)
  t460 = extract<47:40>(v8039)
  t461 = extract<39:32>(v8039)
  t462 = extract<31:24>(v8039)
  t463 = extract<23:16>(v8039)
  t464 = extract<15:8>(v8039)
  t465 = extract<7:0>(v8187)
  t466 = (0x2 * extract<7:0>(v8187))
  t467 = (0x3 * extract<7:0>(v8187))
  t468 = (0x4 * extract<7:0>(v8187))
  t469 = (0x5 * extract<7:0>(v8187))
  t470 = (0x6 * extract<7:0>(v8187))
  t471 = (0x7 * extract<7:0>(v8187))
  t472 = (0x8 * extract<7:0>(v8187))
  t473 = (0x9 * extract<7:0>(v8187))
  t474 = (0xa * extract<7:0>(v8187))
  t475 = (0xb * extract<7:0>(v8187))
  t476 = (0xc * extract<7:0>(v8187))
  t477 = (0xd * extract<7:0>(v8187))
  t478 = (0xe * extract<7:0>(v8187))
  t479 = (0xf * extract<7:0>(v8187))
  t480 = (0x10 * extract<7:0>(v8187))
  t481 = (0x11 * extract<7:0>(v8187))
  t482 = (0x12 * extract<7:0>(v8187))
  t483 = (0x13 * extract<7:0>(v8187))
  t484 = (0x14 * extract<7:0>(v8187))
  t485 = (0x15 * extract<7:0>(v8187))
  t486 = (0x16 * extract<7:0>(v8187))
  t487 = (0x17 * extract<7:0>(v8187))
  t488 = (0x18 * extract<7:0>(v8187))
  t489 = (0x19 * extract<7:0>(v8187))
  t490 = (0x1a * extract<7:0>(v8187))
  t491 = (0x1b * extract<7:0>(v8187))
  t492 = (0x1c * extract<7:0>(v8187))
  t493 = (0x1d * extract<7:0>(v8187))
  t494 = (0x1e * extract<7:0>(v8187))
  t495 = (0x1f * extract<7:0>(v8187))
  t496 = (0x20 * extract<7:0>(v8187))
  t497 = (0x21 * extract<7:0>(v8187))
  t498 = (0x22 * extract<7:0>(v8187))
  t499 = (0x23 * extract<7:0>(v8187))
  t500 = (0x24 * extract<7:0>(v8187))
  t501 = (0x25 * extract<7:0>(v8187))
  t502 = (0x26 * extract<7:0>(v8187))
  t503 = (0x27 * extract<7:0>(v8187))
  t504 = (0x28 * extract<7:0>(v8187))
  t505 = (0x29 * extract<7:0>(v8187))
  t506 = (0x2a * extract<7:0>(v8187))
  t507 = (0x2b * extract<7:0>(v8187))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412399f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426f3ec9: mov rbp, rsp
    rbp = v2770;

    // 0x1426f3ed7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1426f3edf: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1426f3ee7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1426f3f47: imul rdx, r14
    rdx = v2898;

    // 0x1426f3f4e: mov r9, rdi
    r9 = v2910;

    // 0x1426f3f5f: mov rdi, rax
    rdi = v2920;

    // 0x1426f3f62: mov r8, rax
    r8 = v2920;

    // 0x1426f3f65: xor rdi, rsi
    rdi = v2922;

    // 0x1426f3f6c: mov rcx, rdi
    rcx = v2935;

    // 0x1426f3f73: mov rax, rdi
    rax = v2935;

    // 0x1426f3f95: mov rsi, r8
    rsi = v2926;

    // 0x1426f3f98: xor rsi, rdx
    rsi = v2994;

    // 0x1426f3f9f: mov rcx, rsi
    rcx = v3005;

    // 0x1426f3fa6: mov rbx, rsi
    rbx = v3005;

    // 0x1426f3fbd: mov r9, r8
    r9 = v2926;

    // 0x1426f3fc4: xor r8, rsi
    r8 = v3041;

    // 0x1426f3fcb: mov rcx, r8
    rcx = v3063;

    // 0x1426f3fd2: mov rdi, r8
    rdi = v3063;

    // 0x1426f3ff1: mov rdx, r9
    rdx = v3043;

    // 0x1426f3ff4: xor rdx, rsi
    rdx = v3107;

    // 0x1426f3ffb: mov rcx, rdx
    rcx = v3118;

    // 0x1426f4002: mov r8, rdx
    r8 = v3118;

    // 0x1426f4019: mov r10, r11
    r10 = v2805;

    // 0x1426f401c: xor r10, r9
    r10 = v3154;

    // 0x1426f4023: mov rcx, r10
    rcx = v3165;

    // 0x1426f402a: mov rdx, r10
    rdx = v3165;

    // 0x1426f4049: mov r9, r11
    r9 = v2805;

    // 0x1426f404c: xor r9, rsi
    r9 = v3209;

    // 0x1426f4053: mov rcx, r9
    rcx = v3220;

    // 0x1426f405a: mov r10, r9
    r10 = v3220;

    // 0x1426f40fd: or rdi, rcx
    rdi = v3397;

    // 0x1426f4106: mov rbx, r10
    rbx = v3462;

    // 0x1426f4141: mov rdi, r11
    rdi = v2805;

    // 0x1426f4144: xor rdi, rax
    rdi = v3531;

    // 0x1426f414b: mov rcx, rdi
    rcx = v3542;

    // 0x1426f4152: mov r8, rdi
    r8 = v3542;

    // 0x1426f4173: mov r9, rax
    r9 = v3591;

    // 0x1426f4187: mov rdi, r11
    rdi = v2805;

    // 0x1426f418a: xor rdi, rax
    rdi = v3611;

    // 0x1426f4191: mov rcx, rdi
    rcx = v3622;

    // 0x1426f4198: mov r8, rdi
    r8 = v3622;

    // 0x1426f41d7: mov rdx, r11
    rdx = v2805;

    // 0x1426f41da: xor rdx, rax
    rdx = v3712;

    // 0x1426f41e1: mov rcx, rdx
    rcx = v3723;

    // 0x1426f41e8: mov rsi, rdx
    rsi = v3723;

    // 0x1426f41f9: mov rdi, rsi
    rdi = v3759;

    // 0x1426f4206: mov rdx, r11
    rdx = v2805;

    // 0x1426f4209: xor rdx, rax
    rdx = v3765;

    // 0x1426f4210: mov rcx, rdx
    rcx = v3776;

    // 0x1426f4217: mov rsi, rdx
    rsi = v3776;

    // 0x1426f422b: mov r9, rdi
    r9 = v3763;

    // 0x1426f4245: mov rsi, r11
    rsi = v2805;

    // 0x1426f4248: xor rsi, rdx
    rsi = v3834;

    // 0x1426f424f: mov rcx, rsi
    rcx = v3845;

    // 0x1426f4256: mov rdi, rsi
    rdi = v3845;

    // 0x1426f426a: mov r10, r9
    r10 = v3823;

    // 0x1426f4291: mov rbx, rdx
    rbx = v3945;

    // 0x1426f42a5: mov r9, rdx
    r9 = v3978;

    // 0x1426f42bf: mov rsi, r11
    rsi = v2805;

    // 0x1426f42c2: xor rsi, rdx
    rsi = v4007;

    // 0x1426f42c9: mov rcx, rsi
    rcx = v4018;

    // 0x1426f42d0: mov rdi, rsi
    rdi = v4018;

    // 0x1426f42d7: shr rdi, cl
    rdi = v4033;

    // 0x1426f4303: mov r10, rdx
    r10 = v4090;

    // 0x1426f4314: mov rdx, r11
    rdx = v2805;

    // 0x1426f4317: xor rdx, rax
    rdx = v4110;

    // 0x1426f431e: mov rcx, rdx
    rcx = v4121;

    // 0x1426f4325: mov r14, rdx
    r14 = v4121;

    // 0x1426f4339: mov rdi, r11
    rdi = v2805;

    // 0x1426f433c: xor rdi, rsi
    rdi = v4150;

    // 0x1426f4343: mov rcx, rdi
    rcx = v4161;

    // 0x1426f434a: mov r8, rdi
    r8 = v4161;

    // 0x1426f4383: mov rsi, r11
    rsi = v2805;

    // 0x1426f4386: xor rsi, rax
    rsi = v4228;

    // 0x1426f438d: mov rcx, rsi
    rcx = v4250;

    // 0x1426f4394: mov rdi, rsi
    rdi = v4250;

    // 0x1426f439b: shr rdi, cl
    rdi = v4265;

    // 0x1426f43bf: mov r13, qword ptr [rbp - 8]
    r13 = v3518;

    // 0x1426f43d6: mov rdi, r11
    rdi = v2805;

    // 0x1426f43d9: xor rdi, rsi
    rdi = v4337;

    // 0x1426f43e0: mov rcx, rdi
    rcx = v4348;

    // 0x1426f43e7: mov r8, rdi
    r8 = v4348;

    // 0x1426f442a: or r9, rax
    r9 = v4436;

    // 0x1426f4431: or rsi, r10
    rsi = v4097;

    // 0x1426f443b: mov rcx, rsi
    rcx = v4467;

    // 0x1426f443e: or rcx, r9
    rcx = v4449;

    // 0x1426f4448: mov rax, rbx
    rax = v3952;

    // 0x1426f444e: or rax, rcx
    rax = v4507;

    // 0x1426f445b: imul rcx, rax
    rcx = v4521;

    // 0x1426f446c: mov rdx, rax
    rdx = v4529;

    // 0x1426f4476: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2803;

    // 0x1426f447a: mov rax, rdi
    rax = v4541;

    // 0x1426f449d: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1426f44b1: mov r8, qword ptr [rbp - 0x18]
    r8 = v3462;

    // 0x1426f44b5: imul r14, r8
    r14 = v4572;

    // 0x1426f44c9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2835;

    // 0x1426f44d0: mov r13, qword ptr [rbp - 0x10]
    r13 = v3499;

    // 0x1426f44d4: or rdx, r13
    rdx = v4617;

    // 0x1426f44de: mov r11, rsi
    r11 = v4626;

    // 0x1426f4515: imul rax, r8
    rax = v4669;

    // 0x1426f4526: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1426f4538: imul r10, qword ptr [rbp - 0x20]
    r10 = v4712;

    // 0x1426f453d: mov rax, rsi
    rax = v4626;

    // 0x1426f4553: add r9, rdx
    r9 = v4758;

    // 0x1426f4573: mov rax, qword ptr [rbp - 8]
    rax = v3518;

    // 0x1426f457c: imul rdx, rax
    rdx = v4797;

    // 0x1426f45b8: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1426f45c7: sub rsi, rax
    rsi = t1;

    // 0x1426f45ce: add rdx, rax
    rdx = t2;

    // 0x1426f45db: mov r12, rdx
    r12 = v4911;

    // 0x1426f45de: xor r12, rax
    r12 = t3;

    // 0x1426f45e1: imul r12, rax
    r12 = t4;

    // 0x1426f45e5: mov rcx, r12
    rcx = v4930;

    // 0x1426f45e8: shr rcx, 0x3c
    rcx = t5;

    // 0x1426f45ec: mov r15, r12
    r15 = v4930;

    // 0x1426f45ef: shr r15, 0x20
    r15 = t6;

    // 0x1426f45f3: shr r15, cl
    r15 = t7;

    // 0x1426f4600: add r10, rsi
    r10 = t8;

    // 0x1426f4603: xor r15, r12
    r15 = t9;

    // 0x1426f4606: imul r15, rax
    r15 = t10;

    // 0x1426f4614: mov r12, rdx
    r12 = v4911;

    // 0x1426f4617: xor r12, rax
    r12 = t11;

    // 0x1426f461a: imul r12, rax
    r12 = t12;

    // 0x1426f461e: mov rcx, r12
    rcx = v4991;

    // 0x1426f4621: shr rcx, 0x3c
    rcx = t13;

    // 0x1426f4625: mov rsi, r12
    rsi = v4991;

    // 0x1426f4628: shr rsi, 0x20
    rsi = t14;

    // 0x1426f462c: shr rsi, cl
    rsi = t15;

    // 0x1426f462f: xor rsi, r12
    rsi = t16;

    // 0x1426f4632: imul rsi, rax
    rsi = t17;

    // 0x1426f4636: xor r15, rsi
    r15 = t18;

    // 0x1426f4643: mov r13, rdx
    r13 = v4911;

    // 0x1426f4646: xor r13, rax
    r13 = t19;

    // 0x1426f4649: imul r13, rax
    r13 = t20;

    // 0x1426f464d: mov rcx, r13
    rcx = v5049;

    // 0x1426f4650: shr rcx, 0x3c
    rcx = t21;

    // 0x1426f4654: mov r12, r13
    r12 = v5049;

    // 0x1426f4657: shr r12, 0x20
    r12 = t22;

    // 0x1426f465b: shr r12, cl
    r12 = t23;

    // 0x1426f4668: xor rcx, r15
    rcx = t24;

    // 0x1426f466b: xor r12, r13
    r12 = t25;

    // 0x1426f466e: imul r12, rax
    r12 = t26;

    // 0x1426f4672: xor r12, rsi
    r12 = t27;

    // 0x1426f467f: xor r15, r12
    r15 = t28;

    // 0x1426f4684: or r15, rcx
    r15 = t29;

    // 0x1426f4687: sete dil
    rdi = t30;

    // 0x1426f4695: xor rdx, r13
    rdx = t31;

    // 0x1426f4698: imul rdx, r13
    rdx = t32;

    // 0x1426f469c: mov rcx, rdx
    rcx = v5139;

    // 0x1426f469f: shr rcx, 0x3c
    rcx = t33;

    // 0x1426f46a3: mov rax, rdx
    rax = v5139;

    // 0x1426f46a6: shr rax, 0x20
    rax = t34;

    // 0x1426f46aa: shr rax, cl
    rax = t35;

    // 0x1426f46ad: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1426f46b1: mov r15, qword ptr [rcx]
    r15 = v2710;

    // 0x1426f46bb: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x1426f46c3: mov r15, qword ptr [rcx + 0x30]
    r15 = v2050;

    // 0x1426f46cb: mov r15, qword ptr [rcx + 0xe8]
    r15 = v2051;

    // 0x1426f46d6: mov r15, qword ptr [rcx + 0xf8]
    r15 = v2053;

    // 0x1426f46e4: mov r15, qword ptr [rcx + 0x158]
    r15 = v2059;

    // 0x1426f46f2: mov r15, qword ptr [rcx + 0x170]
    r15 = v2049;

    // 0x1426f470a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2964;

    // 0x1426f470e: mov r12b, byte ptr [rbp - 0x30]
    r12 = t36;

    // 0x1426f4716: xor rax, rdx
    rax = t37;

    // 0x1426f4719: imul rax, r13
    rax = t38;

    // 0x1426f471d: xor rax, rsi
    rax = t39;

    // 0x1426f474a: sete r13b
    r13 = t40;

    // 0x1426f474e: and r13d, edi
    r13 = t41;

    // 0x1426f4751: imul r13, r10
    r13 = t42;

    // 0x1426f475f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2807;

    // 0x1426f4769: mov rcx, r8
    rcx = v4700;

    // 0x1426f477f: imul rax, qword ptr [rbp - 0x18]
    rax = v5370;

    // 0x1426f4791: imul rax, qword ptr [rbp - 0x20]
    rax = v5392;

    // 0x1426f47b9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3499;

    // 0x1426f47c1: add r12, rax
    r12 = v5400;

    // 0x1426f47e7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5222;

    // 0x1426f47ee: mov rcx, r8
    rcx = v5503;

    // 0x1426f47f1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2803;

    // 0x1426f47f5: sub rcx, rdx
    rcx = t43;

    // 0x1426f47f8: sub rcx, rax
    rcx = t44;

    // 0x1426f4805: add rsi, rcx
    rsi = t45;

    // 0x1426f481c: mov r9, rcx
    r9 = v5549;

    // 0x1426f4829: mov rdi, r8
    rdi = v5503;

    // 0x1426f482c: xor rdi, rax
    rdi = t46;

    // 0x1426f482f: imul rdi, rax
    rdi = t47;

    // 0x1426f4833: mov rcx, rdi
    rcx = v5570;

    // 0x1426f4836: shr rcx, 0x3c
    rcx = t48;

    // 0x1426f483a: mov rdx, rdi
    rdx = v5570;

    // 0x1426f483d: shr rdx, 0x20
    rdx = t49;

    // 0x1426f4841: shr rdx, cl
    rdx = t50;

    // 0x1426f4844: add r9, rsi
    r9 = v5557;

    // 0x1426f484b: xor rdx, rdi
    rdx = t51;

    // 0x1426f484e: imul rdx, rax
    rdx = t52;

    // 0x1426f485c: mov rsi, r8
    rsi = v5503;

    // 0x1426f485f: mov r10, r8
    r10 = v5503;

    // 0x1426f4862: xor rsi, rax
    rsi = t53;

    // 0x1426f4865: imul rsi, rax
    rsi = t54;

    // 0x1426f4869: mov rcx, rsi
    rcx = v5642;

    // 0x1426f486c: shr rcx, 0x3c
    rcx = t55;

    // 0x1426f4870: mov rdi, rsi
    rdi = v5642;

    // 0x1426f4873: shr rdi, 0x20
    rdi = t56;

    // 0x1426f4877: shr rdi, cl
    rdi = t57;

    // 0x1426f487a: xor rdi, rsi
    rdi = t58;

    // 0x1426f487d: mov r9, rdi
    r9 = v5671;

    // 0x1426f488a: xor r8, rdi
    r8 = t59;

    // 0x1426f488d: imul r8, rdi
    r8 = t60;

    // 0x1426f4891: mov rcx, r8
    rcx = v5689;

    // 0x1426f4894: shr rcx, 0x3c
    rcx = t61;

    // 0x1426f4898: mov rsi, r8
    rsi = v5689;

    // 0x1426f489b: shr rsi, 0x20
    rsi = t62;

    // 0x1426f489f: shr rsi, cl
    rsi = t63;

    // 0x1426f48a2: imul r9, rax
    r9 = t64;

    // 0x1426f48a6: xor rsi, r8
    rsi = t65;

    // 0x1426f48a9: imul rsi, rdi
    rsi = t66;

    // 0x1426f48ad: xor rsi, rdx
    rsi = t67;

    // 0x1426f48ba: mov rdi, r10
    rdi = v5633;

    // 0x1426f48bd: xor rdi, rax
    rdi = t68;

    // 0x1426f48c0: imul rdi, rax
    rdi = t69;

    // 0x1426f48c4: mov rcx, rdi
    rcx = v5751;

    // 0x1426f48c7: shr rcx, 0x3c
    rcx = t70;

    // 0x1426f48cb: mov r8, rdi
    r8 = v5751;

    // 0x1426f48ce: shr r8, 0x20
    r8 = t71;

    // 0x1426f48d2: shr r8, cl
    r8 = t72;

    // 0x1426f48df: xor rcx, rsi
    rcx = t73;

    // 0x1426f48e2: mov r15, rcx
    r15 = v5782;

    // 0x1426f48ec: xor r8, rdi
    r8 = t74;

    // 0x1426f48ef: imul r8, rax
    r8 = t75;

    // 0x1426f48f3: xor r8, rdx
    r8 = t76;

    // 0x1426f4900: xor rcx, r8
    rcx = t77;

    // 0x1426f490a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4886;

    // 0x1426f4911: add r13, rbx
    r13 = t78;

    // 0x1426f4914: xor r9, rdx
    r9 = t79;

    // 0x1426f4925: add rsi, r9
    rsi = t80;

    // 0x1426f492a: or rcx, r15
    rcx = t81;

    // 0x1426f492d: sete al
    rax = t82;

    // 0x1426f493a: mov r8, r10
    r8 = v5633;

    // 0x1426f493d: xor r8, rdi
    r8 = t83;

    // 0x1426f4940: imul r8, rdi
    r8 = t84;

    // 0x1426f4944: mov rcx, r8
    rcx = v5905;

    // 0x1426f4947: shr rcx, 0x3c
    rcx = t85;

    // 0x1426f494b: mov r10, r8
    r10 = v5905;

    // 0x1426f494e: shr r10, 0x20
    r10 = t86;

    // 0x1426f4952: shr r10, cl
    r10 = t87;

    // 0x1426f495f: mov r9, qword ptr [rbp - 0x28]
    r9 = v4828;

    // 0x1426f4967: xor r10, r8
    r10 = t88;

    // 0x1426f496a: imul r10, rdi
    r10 = t89;

    // 0x1426f496e: xor r10, rdx
    r10 = t90;

    // 0x1426f497b: xor rcx, r10
    rcx = t91;

    // 0x1426f4987: sete cl
    rcx = t92;

    // 0x1426f498a: and ecx, eax
    rcx = t93;

    // 0x1426f498c: mov r8, rcx
    r8 = v5992;

    // 0x1426f499d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2926;

    // 0x1426f49a1: xor rdi, rax
    rdi = v6012;

    // 0x1426f49a8: mov rcx, rdi
    rcx = v6023;

    // 0x1426f49af: mov rdx, rdi
    rdx = v6023;

    // 0x1426f49c7: imul rsi, r8
    rsi = t94;

    // 0x1426f49d5: sub rax, rsi
    rax = t95;

    // 0x1426f49d8: mov r9, qword ptr [rbp - 0x60]
    r9 = v3925;

    // 0x1426f49dc: imul rax, r9
    rax = v6076;

    // 0x1426f49e0: add rax, rsi
    rax = t96;

    // 0x1426f49e3: sub rdx, rax
    rdx = t97;

    // 0x1426f49f0: add rsi, rdx
    rsi = t98;

    // 0x1426f49f3: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v6108;

    // 0x1426f4a05: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2805;

    // 0x1426f4a0c: mov rdi, r8
    rdi = v6122;

    // 0x1426f4a0f: xor rdi, rdx
    rdi = v6120;

    // 0x1426f4a16: mov rcx, rdi
    rcx = v6133;

    // 0x1426f4a1d: mov r10, rdi
    r10 = v6133;

    // 0x1426f4a27: add rsi, rax
    rsi = t99;

    // 0x1426f4a46: sub rdi, rsi
    rdi = t100;

    // 0x1426f4a51: mov rcx, r10
    rcx = v6181;

    // 0x1426f4a54: sub rcx, rsi
    rcx = t101;

    // 0x1426f4a57: sub rcx, rdi
    rcx = v6215;

    // 0x1426f4a64: add rax, rcx
    rax = t102;

    // 0x1426f4a71: xor r8, rdx
    r8 = v6241;

    // 0x1426f4a78: mov rcx, r8
    rcx = v6250;

    // 0x1426f4a7f: mov r10, r8
    r10 = v6250;

    // 0x1426f4aa0: add rcx, rsi
    rcx = v6162;

    // 0x1426f4aa3: sub r10, rsi
    r10 = t103;

    // 0x1426f4aa6: sub r10, rdi
    r10 = v6311;

    // 0x1426f4aa9: sub r10, rax
    r10 = v6319;

    // 0x1426f4ab6: sub rax, rcx
    rax = t104;

    // 0x1426f4ac1: sub r10, rax
    r10 = v6327;

    // 0x1426f4ace: add rdx, r10
    rdx = t105;

    // 0x1426f4ad1: add rcx, qword ptr [rbp - 0xd0]
    rcx = t106;

    // 0x1426f4ad8: add rcx, rax
    rcx = v6367;

    // 0x1426f4ae5: add rax, rcx
    rax = t107;

    // 0x1426f4af0: add rax, rdx
    rax = v6385;

    // 0x1426f4af7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4449;

    // 0x1426f4afb: or rsi, qword ptr [rbp - 0xc8]
    rsi = v2835;

    // 0x1426f4b02: mov rax, qword ptr [rbp - 0x130]
    rax = v3404;

    // 0x1426f4b09: or rax, qword ptr [rbp - 0x140]
    rax = v3373;

    // 0x1426f4b10: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3433;

    // 0x1426f4b17: or rdx, rax
    rdx = v6427;

    // 0x1426f4b23: mov r10, r14
    r10 = v5308;

    // 0x1426f4b26: mov rax, r14
    rax = v5308;

    // 0x1426f4b2c: or rsi, qword ptr [rbp - 0xf8]
    rsi = v4467;

    // 0x1426f4b37: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5183;

    // 0x1426f4b3b: sub rdi, rax
    rdi = v6489;

    // 0x1426f4b3e: mov rcx, rdx
    rcx = v6436;

    // 0x1426f4b41: or rcx, rsi
    rcx = v6471;

    // 0x1426f4b48: add rdi, rax
    rdi = v6464;

    // 0x1426f4b4f: mov r8, rbx
    r8 = v5840;

    // 0x1426f4b52: mov rax, qword ptr [rbp - 0x50]
    rax = v5196;

    // 0x1426f4b56: sub rax, rbx
    rax = t108;

    // 0x1426f4b5d: mov rbx, rax
    rbx = v6543;

    // 0x1426f4b6d: mov r15, qword ptr [rbp - 0x58]
    r15 = v5209;

    // 0x1426f4b71: imul rax, r15
    rax = t109;

    // 0x1426f4b75: mov r11, r9
    r11 = v6084;

    // 0x1426f4b78: imul r11, r15
    r11 = v6558;

    // 0x1426f4b86: mov r14, r11
    r14 = v6566;

    // 0x1426f4b89: imul r14, rcx
    r14 = t110;

    // 0x1426f4b8d: add r14, rax
    r14 = t111;

    // 0x1426f4b90: mov rcx, r10
    rcx = v6460;

    // 0x1426f4b93: mov rdx, r10
    rdx = v6460;

    // 0x1426f4bb8: or r13, rax
    r13 = v6626;

    // 0x1426f4bbb: mov rax, r10
    rax = v6460;

    // 0x1426f4bc4: add rbx, r8
    rbx = v6531;

    // 0x1426f4bd9: imul r10, r15
    r10 = t112;

    // 0x1426f4c1f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5463;

    // 0x1426f4c23: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5599;

    // 0x1426f4c42: imul r11, rdx
    r11 = t113;

    // 0x1426f4c46: add r10, r11
    r10 = t114;

    // 0x1426f4c49: add r10, rcx
    r10 = v6835;

    // 0x1426f4c55: add r10, rax
    r10 = v6843;

    // 0x1426f4c62: imul r15, rcx
    r15 = t115;

    // 0x1426f4c66: add r15, r11
    r15 = t116;

    // 0x1426f4c69: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3945;

    // 0x1426f4c70: imul r10, r9
    r10 = v6868;

    // 0x1426f4c74: add r14, r10
    r14 = t117;

    // 0x1426f4c77: sub r15, r10
    r15 = t118;

    // 0x1426f4c7a: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4487;

    // 0x1426f4c85: add r15, r14
    r15 = v6896;

    // 0x1426f4c8c: mov rax, qword ptr [rbp - 0x28]
    rax = v5969;

    // 0x1426f4c90: or rax, qword ptr [rbp - 0xe0]
    rax = t119;

    // 0x1426f4ca5: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2805;

    // 0x1426f4cb2: or rax, qword ptr [rbp - 0xe8]
    rax = t120;

    // 0x1426f4cb9: setne cl
    rcx = t121;

    // 0x1426f4cbc: mov r11, qword ptr [rbp - 0x60]
    r11 = v3925;

    // 0x1426f4cc0: or rcx, r11
    rcx = t122;

    // 0x1426f4cc3: mov rdx, rcx
    rdx = v6974;

    // 0x1426f4cd4: mov rdi, rdx
    rdi = v6983;

    // 0x1426f4cdb: add rdi, r8
    rdi = v6952;

    // 0x1426f4cec: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2807;

    // 0x1426f4d0b: add rsi, rdx
    rsi = v7003;

    // 0x1426f4d0e: add r8, rsi
    r8 = v7020;

    // 0x1426f4d11: imul r8, r9
    r8 = v7042;

    // 0x1426f4d15: mov r14, r9
    r14 = v6890;

    // 0x1426f4d18: mov r9, qword ptr [rbp - 0x80]
    r9 = v4090;

    // 0x1426f4d1c: or r9, qword ptr [rbp - 0x88]
    r9 = v3978;

    // 0x1426f4d23: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5222;

    // 0x1426f4d2a: add rsi, r12
    rsi = v7065;

    // 0x1426f4d2d: sub rsi, r8
    rsi = t123;

    // 0x1426f4d38: add rdi, r8
    rdi = v7050;

    // 0x1426f4d3e: add rdx, r10
    rdx = v7099;

    // 0x1426f4d41: add rdi, rsi
    rdi = v7091;

    // 0x1426f4d44: sub rdx, rsi
    rdx = v7107;

    // 0x1426f4d47: mov rax, qword ptr [rbp - 0x90]
    rax = v4418;

    // 0x1426f4d4e: or rax, qword ptr [rbp - 0x98]
    rax = v4436;

    // 0x1426f4d59: add rdx, rdi
    rdx = v7115;

    // 0x1426f4d5c: mov rax, qword ptr [rbp - 0x38]
    rax = v5312;

    // 0x1426f4d60: mov rsi, r12
    rsi = v7065;

    // 0x1426f4d63: sub rsi, rax
    rsi = v7154;

    // 0x1426f4d66: mov r12, qword ptr [rbp - 0x30]
    r12 = v5992;

    // 0x1426f4d6a: mov rdi, r12
    rdi = v7164;

    // 0x1426f4d6d: or rdi, r11
    rdi = t124;

    // 0x1426f4d70: mov r10, r14
    r10 = v7054;

    // 0x1426f4d73: or rdi, r14
    rdi = t125;

    // 0x1426f4d76: mov r9, rbx
    r9 = v6912;

    // 0x1426f4d79: or rdi, rbx
    rdi = v7177;

    // 0x1426f4d7c: imul rsi, rdi
    rsi = t126;

    // 0x1426f4d80: add rsi, rax
    rsi = v7193;

    // 0x1426f4d83: mov r8, rsi
    r8 = v7197;

    // 0x1426f4d86: mov r11, rax
    r11 = v7152;

    // 0x1426f4d8b: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3671;

    // 0x1426f4d99: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2673;

    // 0x1426f4d9d: mov rsi, qword ptr [rbp - 8]
    rsi = v6397;

    // 0x1426f4da4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6512;

    // 0x1426f4dac: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6655;

    // 0x1426f4db4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6918;

    // 0x1426f4dcd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4582;

    // 0x1426f4dde: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3336;

    // 0x1426f4de7: or rdx, r14
    rdx = v7054;

    // 0x1426f4dea: or rdx, qword ptr [rbp - 0x68]
    rdx = v7325;

    // 0x1426f4df8: imul rax, rdx
    rax = v7339;

    // 0x1426f4e09: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v4886;

    // 0x1426f4e25: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5235;

    // 0x1426f4e2c: sub rsi, rax
    rsi = t127;

    // 0x1426f4e39: add rdx, rsi
    rdx = t128;

    // 0x1426f4e3c: imul rdx, rdi
    rdx = t129;

    // 0x1426f4e4d: add rsi, rdx
    rsi = t130;

    // 0x1426f4e65: mov r8, qword ptr [rbp - 0x110]
    r8 = v5248;

    // 0x1426f4e6c: imul rsi, r8
    rsi = t131;

    // 0x1426f4e70: imul rcx, r8
    rcx = t132;

    // 0x1426f4e7e: mov rax, rcx
    rax = v7442;

    // 0x1426f4e81: imul rax, rdi
    rax = t133;

    // 0x1426f4e85: add rax, rsi
    rax = t134;

    // 0x1426f4e88: imul rcx, rdx
    rcx = t135;

    // 0x1426f4e90: mov rsi, r8
    rsi = v7436;

    // 0x1426f4e93: imul rdx, r8
    rdx = t136;

    // 0x1426f4e97: add rdx, rcx
    rdx = t137;

    // 0x1426f4e9a: add rdx, r11
    rdx = v7474;

    // 0x1426f4e9d: imul rsi, rdi
    rsi = t138;

    // 0x1426f4ea1: add rsi, rcx
    rsi = t139;

    // 0x1426f4ea4: imul rdx, r14
    rdx = v7482;

    // 0x1426f4ea8: add rax, rdx
    rax = t140;

    // 0x1426f4eab: sub rsi, rdx
    rsi = t141;

    // 0x1426f4eb2: add rsi, rax
    rsi = v7506;

    // 0x1426f4ec6: add rdx, qword ptr [rbp - 0x20]
    rdx = t142;

    // 0x1426f4eca: mov r11, r12
    r11 = v7164;

    // 0x1426f4ecd: imul rdx, r12
    rdx = t143;

    // 0x1426f4ed1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5170;

    // 0x1426f4ed8: lea rax, [r8 + rdx]
    rax = t144;

    // 0x1426f4ee6: sub rcx, rax
    rcx = t145;

    // 0x1426f4ee9: mov r12, qword ptr [rbp - 0x60]
    r12 = v3925;

    // 0x1426f4eed: imul rcx, r12
    rcx = v7567;

    // 0x1426f4ef1: add rax, rcx
    rax = t146;

    // 0x1426f4ef4: add rcx, rdx
    rcx = t147;

    // 0x1426f4f01: sub rdx, rax
    rdx = t148;

    // 0x1426f4f04: mov r9, qword ptr [rbp - 0x88]
    r9 = v3978;

    // 0x1426f4f0f: add rcx, rdx
    rcx = v7589;

    // 0x1426f4f12: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6181;

    // 0x1426f4f16: sub rdi, rcx
    rdi = t149;

    // 0x1426f4f23: add rsi, rdi
    rsi = t150;

    // 0x1426f4f26: mov r15, qword ptr [rbp - 0x80]
    r15 = v4090;

    // 0x1426f4f2e: add rcx, rsi
    rcx = v7613;

    // 0x1426f4f3b: sub rdi, rcx
    rdi = t151;

    // 0x1426f4f3e: add rdx, rax
    rdx = v7581;

    // 0x1426f4f41: add rdx, rsi
    rdx = v7665;

    // 0x1426f4f4e: add rax, rdx
    rax = t152;

    // 0x1426f4f51: mov r14, qword ptr [rbp - 0x98]
    r14 = v4436;

    // 0x1426f4f5c: add rax, rdi
    rax = v7683;

    // 0x1426f4f81: add rax, rcx
    rax = v7718;

    // 0x1426f4f95: imul rax, r11
    rax = t153;

    // 0x1426f4fa3: imul rdx, r11
    rdx = t154;

    // 0x1426f4fb1: add rcx, rdx
    rcx = t155;

    // 0x1426f4fb4: imul rcx, r12
    rcx = v7765;

    // 0x1426f4fb8: sub rdx, rcx
    rdx = t156;

    // 0x1426f4fc5: add rsi, rdx
    rsi = t157;

    // 0x1426f4fc8: imul rsi, r10
    rsi = v7787;

    // 0x1426f4fcc: sub rdx, rsi
    rdx = t158;

    // 0x1426f4fd9: add rdi, rdx
    rdi = t159;

    // 0x1426f4fe0: sub rdx, rdi
    rdx = v7799;

    // 0x1426f4fed: add r8, rdx
    r8 = t160;

    // 0x1426f4ff4: sub rdx, r8
    rdx = v7821;

    // 0x1426f5001: add r9, rdx
    r9 = t161;

    // 0x1426f5008: sub rdx, r9
    rdx = v7843;

    // 0x1426f5015: add r10, rdx
    r10 = t162;

    // 0x1426f5020: add rax, qword ptr [rbp - 0x78]
    rax = t163;

    // 0x1426f5024: add rax, rcx
    rax = t164;

    // 0x1426f5027: add rax, rsi
    rax = t165;

    // 0x1426f502a: add rax, rdi
    rax = v7903;

    // 0x1426f502d: add rax, r8
    rax = v7911;

    // 0x1426f5030: add rax, r9
    rax = v7919;

    // 0x1426f5033: add rax, r10
    rax = v7927;

    // 0x1426f5040: add rcx, rax
    rcx = t166;

    // 0x1426f5043: add rcx, qword ptr [rbp - 8]
    rcx = t167;

    // 0x1426f5047: mov r12, rbx
    r12 = v7225;

    // 0x1426f5051: pop rbp
    rbp = v2057;

    // 0x140494656: mov rsp, r12
    rsp = v7961;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7240;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7253;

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
    r9 = v7266;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7144;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7205;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7301;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7355;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7413;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7526;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7995;

    // 0x14014ff7b: mov rax, rcx
    rax = v7989;

    // 0x14014ff88: mov r10, rsi
    r10 = v8123;

    // 0x14014ff8b: imul r10, r8
    r10 = t168;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8131;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t169;

    // 0x14014ff96: mov rcx, r10
    rcx = v8131;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t170;

    // 0x14014ff9d: shr rbx, cl
    rbx = t171;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8045;

    // 0x14014ffa3: xor rbx, r10
    rbx = t172;

    // 0x14014ffa6: imul rbx, r8
    rbx = t173;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t174;

    // 0x14014ffb1: or rax, r9
    rax = v8019;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t175;

    // 0x14014ffc9: neg rcx
    rcx = t176;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t177;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t178;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t179;

    // 0x14014fff8: imul rdx, rbx
    rdx = t180;

    // 0x140150003: sub r9, rdx
    r9 = t181;

    // 0x140150006: mov rdx, rax
    rdx = v8187;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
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
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x140423aa2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141239a06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141239a17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426f3ec8: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426f3ed3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1426f3f08: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3aa6df18f185bbc9;

    // 0x1426f3f0e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2835;

    // 0x1426f3f22: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3aa6df18f185bbca;

    // 0x1426f3f30: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2803;

    // 0x1426f3f80: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x1426f3fc0: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2926;

    // 0x1426f4077: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xbf;
    *(uint8_t*)0x7fff001fed16 = 0xed;
    *(uint8_t*)0x7fff001fed15 = 0xa8;
    *(uint8_t*)0x7fff001fed14 = 0x30;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0xad;
    *(uint8_t*)0x7fff001fed11 = 0x78;
    *(uint64_t*)0x7fff001fed10 = v3092;

    // 0x1426f409c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3336;

    // 0x1426f40b3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426f40ba: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3373;

    // 0x1426f40d9: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3404;

    // 0x1426f40f4: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3433;

    // 0x1426f4109: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3462;

    // 0x1426f411a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf16266ef4a712a68;

    // 0x1426f412d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcde1c79ca745e1f6;

    // 0x1426f4133: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3518;

    // 0x1426f4176: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x80;
    *(uint8_t*)0x7fff001fece6 = 0x83;
    *(uint8_t*)0x7fff001fece5 = 0x14;
    *(uint8_t*)0x7fff001fece4 = 0x7f;
    *(uint8_t*)0x7fff001fece3 = 0x79;
    *(uint8_t*)0x7fff001fece2 = 0xeb;
    *(uint8_t*)0x7fff001fece1 = 0xbd;
    *(uint64_t*)0x7fff001fece0 = v3591;

    // 0x1426f41b9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x84;
    *(uint8_t*)0x7fff001fecee = 0x45;
    *(uint8_t*)0x7fff001feced = 0xd7;
    *(uint8_t*)0x7fff001fecec = 0x77;
    *(uint8_t*)0x7fff001feceb = 0x95;
    *(uint8_t*)0x7fff001fecea = 0x2e;
    *(uint8_t*)0x7fff001fece9 = 0xdd;
    *(uint64_t*)0x7fff001fece8 = v3671;

    // 0x1426f426d: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xce;
    *(uint8_t*)0x7fff001fed36 = 0x5b;
    *(uint8_t*)0x7fff001fed35 = 0xb3;
    *(uint8_t*)0x7fff001fed34 = 0x65;
    *(uint8_t*)0x7fff001fed33 = 0x44;
    *(uint8_t*)0x7fff001fed32 = 0x50;
    *(uint8_t*)0x7fff001fed31 = 0xd4;
    *(uint64_t*)0x7fff001fed30 = v3823;

    // 0x1426f4281: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x1426f4288: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3925;

    // 0x1426f4294: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3945;

    // 0x1426f429e: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3499;

    // 0x1426f42a8: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3978;

    // 0x1426f42f3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xba34de8361c8318;

    // 0x1426f4306: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4090;

    // 0x1426f437c: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1426f43a8: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xc;
    *(uint8_t*)0x7fff001fed46 = 0x65;
    *(uint8_t*)0x7fff001fed45 = 0xbd;
    *(uint8_t*)0x7fff001fed44 = 0xac;
    *(uint8_t*)0x7fff001fed43 = 0x2c;
    *(uint8_t*)0x7fff001fed42 = 0x6e;
    *(uint8_t*)0x7fff001fed41 = 0x6d;
    *(uint64_t*)0x7fff001fed40 = v4197;

    // 0x1426f4408: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa5ccb529b23f76b9;

    // 0x1426f4419: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4418;

    // 0x1426f4423: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4436;

    // 0x1426f442d: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4449;

    // 0x1426f4434: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4467;

    // 0x1426f4441: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4487;

    // 0x1426f44aa: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4582;

    // 0x1426f44c3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf16266ef4a712a67;

    // 0x1426f4586: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4828;

    // 0x1426f4594: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xbe;
    *(uint8_t*)0x7fff001fed8e = 0xde;
    *(uint8_t*)0x7fff001fed8d = 0xb5;
    *(uint8_t*)0x7fff001fed8c = 0x13;
    *(uint8_t*)0x7fff001fed8b = 0xca;
    *(uint8_t*)0x7fff001fed8a = 0x36;
    *(uint8_t*)0x7fff001fed89 = 0xd7;
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x1426f45c0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t266;
    *(uint8_t*)0x7fff001fed86 = t267;
    *(uint8_t*)0x7fff001fed85 = t268;
    *(uint8_t*)0x7fff001fed84 = t269;
    *(uint8_t*)0x7fff001fed83 = t270;
    *(uint8_t*)0x7fff001fed82 = t271;
    *(uint8_t*)0x7fff001fed81 = t272;
    *(uint64_t*)0x7fff001fed80 = v4886;

    // 0x1426f46b4: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0xd;
    *(uint8_t*)0x7fff001fed65 = 0x41;
    *(uint8_t*)0x7fff001fed64 = 0x97;
    *(uint8_t*)0x7fff001fed63 = 0x65;
    *(uint8_t*)0x7fff001fed62 = 0x2e;
    *(uint8_t*)0x7fff001fed61 = 0x87;
    *(uint64_t*)0x7fff001fed60 = v5170;

    // 0x1426f46bf: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t273;
    *(uint8_t*)0x7fff001fedee = t274;
    *(uint8_t*)0x7fff001feded = t275;
    *(uint8_t*)0x7fff001fedec = t276;
    *(uint8_t*)0x7fff001fedeb = t277;
    *(uint8_t*)0x7fff001fedea = t278;
    *(uint8_t*)0x7fff001fede9 = t279;
    *(uint64_t*)0x7fff001fede8 = v5183;

    // 0x1426f46c7: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t280;
    *(uint8_t*)0x7fff001fede6 = t281;
    *(uint8_t*)0x7fff001fede5 = t282;
    *(uint8_t*)0x7fff001fede4 = t283;
    *(uint8_t*)0x7fff001fede3 = t284;
    *(uint8_t*)0x7fff001fede2 = t285;
    *(uint8_t*)0x7fff001fede1 = t286;
    *(uint64_t*)0x7fff001fede0 = v5196;

    // 0x1426f46d2: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v5209;

    // 0x1426f46dd: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t294;
    *(uint8_t*)0x7fff001fed7e = t295;
    *(uint8_t*)0x7fff001fed7d = t296;
    *(uint8_t*)0x7fff001fed7c = t297;
    *(uint8_t*)0x7fff001fed7b = t298;
    *(uint8_t*)0x7fff001fed7a = t299;
    *(uint8_t*)0x7fff001fed79 = t300;
    *(uint64_t*)0x7fff001fed78 = v5222;

    // 0x1426f46eb: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t301;
    *(uint8_t*)0x7fff001fed2e = t302;
    *(uint8_t*)0x7fff001fed2d = t303;
    *(uint8_t*)0x7fff001fed2c = t304;
    *(uint8_t*)0x7fff001fed2b = t305;
    *(uint8_t*)0x7fff001fed2a = t306;
    *(uint8_t*)0x7fff001fed29 = t307;
    *(uint64_t*)0x7fff001fed28 = v5235;

    // 0x1426f46f9: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t308;
    *(uint8_t*)0x7fff001fed26 = t309;
    *(uint8_t*)0x7fff001fed25 = t310;
    *(uint8_t*)0x7fff001fed24 = t311;
    *(uint8_t*)0x7fff001fed23 = t312;
    *(uint8_t*)0x7fff001fed22 = t313;
    *(uint8_t*)0x7fff001fed21 = t314;
    *(uint64_t*)0x7fff001fed20 = v5248;

    // 0x1426f472d: cmp rax, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x1426f4746: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5312;

    // 0x1426f474e: and r13d, edi
    *(bytes<0>*)<sym> = t316;

    // 0x1426f47ce: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v5463;

    // 0x1426f4847: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x14;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v5599;

    // 0x1426f48e5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t317;
    *(uint8_t*)0x7fff001fed56 = t318;
    *(uint8_t*)0x7fff001fed55 = t319;
    *(uint8_t*)0x7fff001fed54 = t320;
    *(uint8_t*)0x7fff001fed53 = t321;
    *(uint8_t*)0x7fff001fed52 = t322;
    *(uint8_t*)0x7fff001fed51 = t323;
    *(uint64_t*)0x7fff001fed50 = v5782;

    // 0x1426f4903: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t324;
    *(uint8_t*)0x7fff001fed4e = t325;
    *(uint8_t*)0x7fff001fed4d = t326;
    *(uint8_t*)0x7fff001fed4c = t327;
    *(uint8_t*)0x7fff001fed4b = t328;
    *(uint8_t*)0x7fff001fed4a = t329;
    *(uint8_t*)0x7fff001fed49 = t330;
    *(uint64_t*)0x7fff001fed48 = v5822;

    // 0x1426f4917: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t331;
    *(uint8_t*)0x7fff001fee16 = t332;
    *(uint8_t*)0x7fff001fee15 = t333;
    *(uint8_t*)0x7fff001fee14 = t334;
    *(uint8_t*)0x7fff001fee13 = t335;
    *(uint8_t*)0x7fff001fee12 = t336;
    *(uint8_t*)0x7fff001fee11 = t337;
    *(uint64_t*)0x7fff001fee10 = v5850;

    // 0x1426f4963: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001fed97 = t338;
    *(uint8_t*)0x7fff001fed96 = t339;
    *(uint8_t*)0x7fff001fed95 = t340;
    *(uint8_t*)0x7fff001fed94 = t341;
    *(uint8_t*)0x7fff001fed93 = t342;
    *(uint8_t*)0x7fff001fed92 = t343;
    *(uint8_t*)0x7fff001fed91 = t344;
    *(uint64_t*)0x7fff001fed90 = v5842;

    // 0x1426f497e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t345;
    *(uint8_t*)0x7fff001fee0e = t346;
    *(uint8_t*)0x7fff001fee0d = t347;
    *(uint8_t*)0x7fff001fee0c = t348;
    *(uint8_t*)0x7fff001fee0b = t349;
    *(uint8_t*)0x7fff001fee0a = t350;
    *(uint8_t*)0x7fff001fee09 = t351;
    *(uint64_t*)0x7fff001fee08 = v5969;

    // 0x1426f498a: and ecx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x1426f498f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t353;
    *(uint8_t*)0x7fff001fee06 = t354;
    *(uint8_t*)0x7fff001fee05 = t355;
    *(uint8_t*)0x7fff001fee04 = t356;
    *(uint8_t*)0x7fff001fee03 = t357;
    *(uint8_t*)0x7fff001fee02 = t358;
    *(uint8_t*)0x7fff001fee01 = t359;
    *(uint64_t*)0x7fff001fee00 = v5992;

    // 0x1426f4a38: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x8d;
    *(uint8_t*)0x7fff001fedf6 = 0x60;
    *(uint8_t*)0x7fff001fedf5 = 0x51;
    *(uint8_t*)0x7fff001fedf4 = 0x9;
    *(uint8_t*)0x7fff001fedf3 = 0x28;
    *(uint8_t*)0x7fff001fedf2 = 0xe0;
    *(uint8_t*)0x7fff001fedf1 = 0xf3;
    *(uint64_t*)0x7fff001fedf0 = v6181;

    // 0x1426f4af3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t360;
    *(uint8_t*)0x7fff001fee2e = t361;
    *(uint8_t*)0x7fff001fee2d = t362;
    *(uint8_t*)0x7fff001fee2c = t363;
    *(uint8_t*)0x7fff001fee2b = t364;
    *(uint8_t*)0x7fff001fee2a = t365;
    *(uint8_t*)0x7fff001fee29 = t366;
    *(uint64_t*)0x7fff001fee28 = v6397;

    // 0x1426f4b33: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6471;

    // 0x1426f4b4b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6512;

    // 0x1426f4bc7: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t367;
    *(uint8_t*)0x7fff001fede6 = t368;
    *(uint8_t*)0x7fff001fede5 = t369;
    *(uint8_t*)0x7fff001fede4 = t370;
    *(uint8_t*)0x7fff001fede3 = t371;
    *(uint8_t*)0x7fff001fede2 = t372;
    *(uint8_t*)0x7fff001fede1 = t373;
    *(uint64_t*)0x7fff001fede0 = v6655;

    // 0x1426f4bf3: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1426f4c04: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1426f4c0c: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1426f4c1b: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1426f4c27: mov qword ptr [r12 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6807;

    // 0x1426f4c88: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v6918;

    // 0x1426f4da1: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t381;
    *(uint8_t*)0x7fff001fee46 = t382;
    *(uint8_t*)0x7fff001fee45 = t383;
    *(uint8_t*)0x7fff001fee44 = t384;
    *(uint8_t*)0x7fff001fee43 = t385;
    *(uint8_t*)0x7fff001fee42 = t386;
    *(uint8_t*)0x7fff001fee41 = t387;
    *(uint64_t*)0x7fff001fee40 = v7227;

    // 0x1426f4da8: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7240;

    // 0x1426f4db0: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
    *(uint64_t*)0x7fff001fee70 = v7253;

    // 0x1426f4db8: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t395;
    *(uint8_t*)0x7fff001fef2e = t396;
    *(uint8_t*)0x7fff001fef2d = t397;
    *(uint8_t*)0x7fff001fef2c = t398;
    *(uint8_t*)0x7fff001fef2b = t399;
    *(uint8_t*)0x7fff001fef2a = t400;
    *(uint8_t*)0x7fff001fef29 = t401;
    *(uint64_t*)0x7fff001fef28 = v7266;

    // 0x1426f4dbf: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7144;

    // 0x1426f4dc6: mov qword ptr [rbx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t402;
    *(uint8_t*)0x7fff001fef3e = t403;
    *(uint8_t*)0x7fff001fef3d = t404;
    *(uint8_t*)0x7fff001fef3c = t405;
    *(uint8_t*)0x7fff001fef3b = t406;
    *(uint8_t*)0x7fff001fef3a = t407;
    *(uint8_t*)0x7fff001fef39 = t408;
    *(uint64_t*)0x7fff001fef38 = v7205;

    // 0x1426f4dd4: mov qword ptr [rbx + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7301;

    // 0x1426f4e11: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t409;
    *(uint8_t*)0x7fff001fef96 = t410;
    *(uint8_t*)0x7fff001fef95 = t411;
    *(uint8_t*)0x7fff001fef94 = t412;
    *(uint8_t*)0x7fff001fef93 = t413;
    *(uint8_t*)0x7fff001fef92 = t414;
    *(uint8_t*)0x7fff001fef91 = t415;
    *(uint64_t*)0x7fff001fef90 = v7355;

    // 0x1426f4e50: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t416;
    *(uint8_t*)0x7fff001fef9e = t417;
    *(uint8_t*)0x7fff001fef9d = t418;
    *(uint8_t*)0x7fff001fef9c = t419;
    *(uint8_t*)0x7fff001fef9b = t420;
    *(uint8_t*)0x7fff001fef9a = t421;
    *(uint8_t*)0x7fff001fef99 = t422;
    *(uint64_t*)0x7fff001fef98 = v7413;

    // 0x1426f4eb5: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
    *(uint64_t*)0x7fff001fefb0 = v7526;

    // 0x1426f4f5f: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t430;
    *(uint8_t*)0x7fff001fefde = t431;
    *(uint8_t*)0x7fff001fefdd = t432;
    *(uint8_t*)0x7fff001fefdc = t433;
    *(uint8_t*)0x7fff001fefdb = t434;
    *(uint8_t*)0x7fff001fefda = t435;
    *(uint8_t*)0x7fff001fefd9 = t436;
    *(uint64_t*)0x7fff001fefd8 = v7697;

    // 0x1426f4f84: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7732;

    // 0x140494659: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x14049465e;

    // 0x140494666: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x14049466a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t437;
    *(uint8_t*)0x7fff001feff6 = t438;
    *(uint8_t*)0x7fff001feff5 = t439;
    *(uint8_t*)0x7fff001feff4 = t440;
    *(uint8_t*)0x7fff001feff3 = t441;
    *(uint8_t*)0x7fff001feff2 = t442;
    *(uint8_t*)0x7fff001feff1 = t443;
    *(uint64_t*)0x7fff001feff0 = v8001;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t444;
    *(uint8_t*)0x7fff001fefee = t445;
    *(uint8_t*)0x7fff001fefed = t446;
    *(uint8_t*)0x7fff001fefec = t447;
    *(uint8_t*)0x7fff001fefeb = t448;
    *(uint8_t*)0x7fff001fefea = t449;
    *(uint8_t*)0x7fff001fefe9 = t450;
    *(uint64_t*)0x7fff001fefe8 = v8009;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t451;
    *(uint8_t*)0x7fff001fefe6 = t452;
    *(uint8_t*)0x7fff001fefe5 = t453;
    *(uint8_t*)0x7fff001fefe4 = t454;
    *(uint8_t*)0x7fff001fefe3 = t455;
    *(uint8_t*)0x7fff001fefe2 = t456;
    *(uint8_t*)0x7fff001fefe1 = t457;
    *(uint64_t*)0x7fff001fefe0 = v8041;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t458;
    *(uint8_t*)0x7fff001fefde = t459;
    *(uint8_t*)0x7fff001fefdd = t460;
    *(uint8_t*)0x7fff001fefdc = t461;
    *(uint8_t*)0x7fff001fefdb = t462;
    *(uint8_t*)0x7fff001fefda = t463;
    *(uint8_t*)0x7fff001fefd9 = t464;
    *(uint64_t*)0x7fff001fefd8 = v8039;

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
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;
```
