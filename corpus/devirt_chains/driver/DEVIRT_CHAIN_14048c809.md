# Devirtualized pseudocode — chain driver_14048c809

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c809` |
| seed | `0x55a15b0d846f2584` |
| insns_emulated | `3819` |
| expected_insns | `1182` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b54f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1115 |
| raw mem_writes | 6317 |
| stmts after lifting | 2366 |
| constant-only writes before fold | 1311 |
| constant-only writes after fold  | 1311 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 738 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.12 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b551
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v2976 ^ v2974)
    t3 = (v2978 * v2974)
    t4 = (v2989 >> 0x3c)
    t5 = (v2998 >> 0x20)
    t6 = (v3000 >> (zext<64>(extract<7:0>(v2991)) & 0x3f))
    t7 = (v3007 ^ v2985)
    t8 = (v3043 * v2974)
    t9 = (v2792 ^ v3054)
   t10 = (v3058 * v3054)
   t11 = (v3069 >> 0x3c)
   t12 = (v3078 >> 0x20)
   t13 = (v3080 >> (zext<64>(extract<7:0>(v3071)) & 0x3f))
   t14 = (v3096 ^ v3094)
   t15 = (v3111 * v3094)
   t16 = (v3122 >> 0x3c)
   t17 = (v3131 >> 0x20)
   t18 = (v3133 >> (zext<64>(extract<7:0>(v3124)) & 0x3f))
   t19 = (v3087 ^ v3065)
   t20 = (v3147 * v3054)
   t21 = (v3140 ^ v3118)
   t22 = (v3158 * v3094)
   t23 = (v3171 ^ v3169)
   t24 = (v3173 * v3169)
   t25 = (v3184 >> 0x3c)
   t26 = (v3193 >> 0x20)
   t27 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t28 = (v3202 ^ v3180)
   t29 = (v3209 * v3169)
   t30 = (v3154 ^ v3050)
   t31 = (v3165 ^ v3050)
   t32 = (v3216 ^ v3050)
   t33 = concat(0x0, ((v3274 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3274 == 1) ? 0x1 : 0x0))
   t35 = (v3291 ^ v3238)
   t36 = concat(0x0, ((v3305 == 0) ? 0x1 : 0x0))
   t37 = (v3320 ^ v3231)
   t38 = concat(0x0, ((v3334 == 0) ? 0x1 : 0x0))
   t39 = (v3329 | v3300)
   t40 = concat(0x0, ((v3361 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3365)
   t42 = (v3478 * v3366)
   t43 = (v3480 + v2390)
   t44 = (v5112 >> 0x21)
   t45 = (v5152 & v5150)
   t46 = (v5651 ^ v5649)
   t47 = (v5653 * v5649)
   t48 = (v5664 >> 0x3c)
   t49 = (v5673 >> 0x20)
   t50 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
   t51 = (v5682 ^ v5660)
   t52 = (v5701 * v5649)
   t53 = (v5716 ^ v5712)
   t54 = (v5718 * v5712)
   t55 = (v5729 >> 0x3c)
   t56 = (v5738 >> 0x20)
   t57 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t58 = (v5708 ^ v3050)
   t59 = (v5747 ^ v5725)
   t60 = (v5774 * v5712)
   t61 = (v5787 ^ v5785)
   t62 = (v5789 * v5785)
   t63 = (v5800 >> 0x3c)
   t64 = (v5809 >> 0x20)
   t65 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t66 = (v5818 ^ v5796)
   t67 = (v5825 * v5785)
   t68 = (v5781 ^ v5832)
   t69 = (v5843 ^ v5836)
   t70 = (v5867 ^ v5865)
   t71 = (v5869 * v5865)
   t72 = (v5880 >> 0x3c)
   t73 = (v5889 >> 0x20)
   t74 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t75 = (v5898 ^ v5876)
   t76 = (v5905 * v5865)
   t77 = (v5912 ^ v5832)
   t78 = (v5923 ^ v5916)
   t79 = (v5945 + v5761)
   t80 = (v5947 * v3366)
   t81 = (v5983 - v5955)
   t82 = (v5997 | v5932)
   t83 = concat(extract<63:8>(v5932), ((v6004 == 1) ? 0x1 : 0x0))
   t84 = (v6010 ^ v6008)
   t85 = (v6012 * v6008)
   t86 = (v6023 >> 0x3c)
   t87 = (v6032 >> 0x20)
   t88 = (v6034 >> (zext<64>(extract<7:0>(v6025)) & 0x3f))
   t89 = (v6041 ^ v6019)
   t90 = (v6063 * v6008)
   t91 = (v6070 ^ v5832)
   t92 = (v6090 ^ v6083)
   t93 = concat(0x0, ((v6097 == 1) ? 0x1 : 0x0))
   t94 = (v5714 ^ v6136)
   t95 = (v6138 * v6136)
   t96 = (v6149 >> 0x3c)
   t97 = (v6158 >> 0x20)
   t98 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
   t99 = (v6167 ^ v6145)
  t100 = (v6174 * v6136)
  t101 = (v6181 ^ v5832)
  t102 = (v6185 - v6192)
  t103 = (v6208 + v6200)
  t104 = (v6347 - v6264)
  t105 = (v6632 - v6264)
  t106 = (v6655 + v6647)
  t107 = (v6669 ^ v6665)
  t108 = (v6671 * v6665)
  t109 = (v6682 >> 0x3c)
  t110 = (v6691 >> 0x20)
  t111 = (v6693 >> (zext<64>(extract<7:0>(v6684)) & 0x3f))
  t112 = (v6709 ^ v6707)
  t113 = (v6711 * v6707)
  t114 = (v6722 >> 0x3c)
  t115 = (v6731 >> 0x20)
  t116 = (v6733 >> (zext<64>(extract<7:0>(v6724)) & 0x3f))
  t117 = (v6700 ^ v6678)
  t118 = (v6747 * v6665)
  t119 = (v6740 ^ v6718)
  t120 = (v6758 * v6707)
  t121 = (v6754 ^ v6765)
  t122 = (v6776 ^ v6769)
  t123 = (v6787 ^ v6785)
  t124 = (v6789 * v6785)
  t125 = (v6800 >> 0x3c)
  t126 = (v6809 >> 0x20)
  t127 = (v6811 >> (zext<64>(extract<7:0>(v6802)) & 0x3f))
  t128 = (v6818 ^ v6796)
  t129 = (v6825 * v6785)
  t130 = (v6832 ^ v6765)
  t131 = (v6843 ^ v6836)
  t132 = (v6879 - v6871)
  t133 = (v6845 | v6778)
  t134 = concat(0x0, ((v6911 == 1) ? 0x1 : 0x0))
  t135 = (v6924 ^ v6922)
  t136 = (v6926 * v6922)
  t137 = (v6937 >> 0x3c)
  t138 = (v6946 >> 0x20)
  t139 = (v6948 >> (zext<64>(extract<7:0>(v6939)) & 0x3f))
  t140 = (v6955 ^ v6933)
  t141 = (v6962 * v6922)
  t142 = (v6969 ^ v6765)
  t143 = concat(0x0, ((v6988 == 1) ? 0x1 : 0x0))
  t144 = (v7005 ^ v7003)
  t145 = (v7007 * v7003)
  t146 = (v7018 >> 0x3c)
  t147 = (v7027 >> 0x20)
  t148 = (v7029 >> (zext<64>(extract<7:0>(v7020)) & 0x3f))
  t149 = (v7036 ^ v7014)
  t150 = (v7043 * v7003)
  t151 = (v7050 ^ v6765)
  t152 = (v7072 - v6264)
  t153 = (v7106 + v7098)
  t154 = (v6871 + v4658)
  t155 = (v7132 + v7124)
  t156 = (v7165 * v7167)
  t157 = (v7169 - v7173)
  t158 = (v7175 * v3366)
  t159 = (v7183 + v7173)
  t160 = (v7204 - v7187)
  t161 = (v7220 - v7187)
  t162 = (v7230 * v7167)
  t163 = (v7236 * v7167)
  t164 = (v7167 - v7187)
  t165 = (v7232 - v7187)
  t166 = (v7238 - v7187)
  t167 = (v7430 - v7432)
  t168 = (v7434 + v7423)
  t169 = (v7450 + v7442)
  t170 = (v7466 - v7432)
  t171 = (v7500 * v7476)
  t172 = (v7506 * v7476)
  t173 = (v7604 - v7611)
  t174 = (v7621 + v7613)
  t175 = (v7650 - v7611)
  t176 = (v7673 + v7665)
  t177 = (v7753 * v3366)
  t178 = (v7765 - v7761)
  t179 = (v7787 - v7779)
  t180 = -(v7779)
  t181 = (v5609 - v7779)
  t182 = (v7751 + v7779)
  t183 = (v7805 - v7829)
  t184 = (v7821 - v7829)
  t185 = (v7962 | v3276)
  t186 = (v7971 | v7964)
  t187 = (v8015 * v8008)
  t188 = (v8021 + v8017)
  t189 = (v8023 * v4723)
  t190 = (v8035 * v8008)
  t191 = (v8041 + v8037)
  t192 = (v8057 - v8055)
  t193 = (v8059 - v8071)
  t194 = (v8086 + v8078)
  t195 = (v8096 | v5845)
  t196 = (v8098 | v5925)
  t197 = concat(extract<63:8>(v8162), ((v8143 == 0) ? 0x1 : 0x0))
  t198 = concat(extract<63:8>(v8162), (((v8143 == 0) ? 0x1 : 0x0) | 0x1))
  t199 = concat(extract<63:8>(v8162), ((((v8143 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1))
  t200 = zext<?>(v8269)
  t201 = (v8281 * v8088)
  t202 = (v8294 + v8288)
  t203 = (v8330 * v8332)
  t204 = (v8334 - v8323)
  t205 = (v8338 + v8346)
  t206 = (v8348 * v8356)
  t207 = (v8358 + v8323)
  t208 = (v8145 - v8362)
  t209 = (v8378 + v8370)
  t210 = (v8346 - v8362)
  t211 = (v8409 + v8401)
  t212 = (v8401 + v8332)
  t213 = (v8394 - v8362)
  t214 = (v8489 + v8481)
  t215 = (v8499 * v8435)
  t216 = (v8501 + v8401)
  t217 = (v8583 + v8575)
  t218 = (v8620 - v8618)
  t219 = (v8630 + v8622)
  t220 = (v8618 + v4658)
  t221 = (v8650 + v8648)
  t222 = (v8683 * v8356)
  t223 = (v8689 + v8685)
  t224 = (v8711 + v8703)
  t225 = (v8733 + v8725)
  t226 = (v8755 + v8747)
  t227 = (v8777 + v8769)
  t228 = (v8799 + v8791)
  t229 = (v8861 + v8853)
  t230 = (v8863 + v7146)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2058)
  t253 = extract<55:48>(v2058)
  t254 = extract<47:40>(v2058)
  t255 = extract<39:32>(v2058)
  t256 = extract<31:24>(v2058)
  t257 = extract<23:16>(v2058)
  t258 = extract<15:8>(v2058)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2051)
  t267 = extract<55:48>(v2051)
  t268 = extract<47:40>(v2051)
  t269 = extract<39:32>(v2051)
  t270 = extract<31:24>(v2051)
  t271 = extract<23:16>(v2051)
  t272 = extract<15:8>(v2051)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v2403)
  t295 = extract<55:48>(v2403)
  t296 = extract<47:40>(v2403)
  t297 = extract<39:32>(v2403)
  t298 = extract<31:24>(v2403)
  t299 = extract<23:16>(v2403)
  t300 = extract<15:8>(v2403)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2049)
  t309 = extract<55:48>(v2049)
  t310 = extract<47:40>(v2049)
  t311 = extract<39:32>(v2049)
  t312 = extract<31:24>(v2049)
  t313 = extract<23:16>(v2049)
  t314 = extract<15:8>(v2049)
  t315 = extract<63:56>(v3056)
  t316 = extract<55:48>(v3056)
  t317 = extract<47:40>(v3056)
  t318 = extract<39:32>(v3056)
  t319 = extract<31:24>(v3056)
  t320 = extract<23:16>(v3056)
  t321 = extract<15:8>(v3056)
  t322 = extract<63:56>(v3050)
  t323 = extract<55:48>(v3050)
  t324 = extract<47:40>(v3050)
  t325 = extract<39:32>(v3050)
  t326 = extract<31:24>(v3050)
  t327 = extract<23:16>(v3050)
  t328 = extract<15:8>(v3050)
  t329 = (v3245 - v3252)
  t330 = (extract<31:0>(v3289) & extract<31:0>(v3363))
  t331 = extract<63:56>(v3366)
  t332 = extract<55:48>(v3366)
  t333 = extract<47:40>(v3366)
  t334 = extract<39:32>(v3366)
  t335 = extract<31:24>(v3365)
  t336 = extract<23:16>(v3365)
  t337 = extract<15:8>(v3365)
  t338 = extract<63:56>(v3484)
  t339 = extract<55:48>(v3484)
  t340 = extract<47:40>(v3484)
  t341 = extract<39:32>(v3484)
  t342 = extract<31:24>(v3484)
  t343 = extract<23:16>(v3484)
  t344 = extract<15:8>(v3484)
  t345 = extract<63:56>(v4671)
  t346 = extract<55:48>(v4671)
  t347 = extract<47:40>(v4671)
  t348 = extract<39:32>(v4671)
  t349 = extract<31:24>(v4671)
  t350 = extract<23:16>(v4671)
  t351 = extract<15:8>(v4671)
  t352 = extract<63:56>(v4684)
  t353 = extract<55:48>(v4684)
  t354 = extract<47:40>(v4684)
  t355 = extract<39:32>(v4684)
  t356 = extract<31:24>(v4684)
  t357 = extract<23:16>(v4684)
  t358 = extract<15:8>(v4684)
  t359 = extract<63:56>(v4697)
  t360 = extract<55:48>(v4697)
  t361 = extract<47:40>(v4697)
  t362 = extract<39:32>(v4697)
  t363 = extract<31:24>(v4697)
  t364 = extract<23:16>(v4697)
  t365 = extract<15:8>(v4697)
  t366 = extract<63:56>(v4710)
  t367 = extract<55:48>(v4710)
  t368 = extract<47:40>(v4710)
  t369 = extract<39:32>(v4710)
  t370 = extract<31:24>(v4710)
  t371 = extract<23:16>(v4710)
  t372 = extract<15:8>(v4710)
  t373 = extract<63:56>(v4738)
  t374 = extract<55:48>(v4738)
  t375 = extract<47:40>(v4738)
  t376 = extract<39:32>(v4738)
  t377 = extract<31:24>(v4738)
  t378 = extract<23:16>(v4738)
  t379 = extract<15:8>(v4738)
  t380 = extract<63:56>(v4751)
  t381 = extract<55:48>(v4751)
  t382 = extract<47:40>(v4751)
  t383 = extract<39:32>(v4751)
  t384 = extract<31:24>(v4751)
  t385 = extract<23:16>(v4751)
  t386 = extract<15:8>(v4751)
  t387 = extract<63:56>(v4764)
  t388 = extract<55:48>(v4764)
  t389 = extract<47:40>(v4764)
  t390 = extract<39:32>(v4764)
  t391 = extract<31:24>(v4764)
  t392 = extract<23:16>(v4764)
  t393 = extract<15:8>(v4764)
  t394 = extract<63:56>(v4723)
  t395 = extract<55:48>(v4723)
  t396 = extract<47:40>(v4723)
  t397 = extract<39:32>(v4723)
  t398 = extract<31:24>(v4723)
  t399 = extract<23:16>(v4723)
  t400 = extract<15:8>(v4723)
  t401 = extract<63:56>(v5754)
  t402 = extract<55:48>(v5754)
  t403 = extract<47:40>(v5754)
  t404 = extract<39:32>(v5754)
  t405 = extract<31:24>(v5754)
  t406 = extract<23:16>(v5754)
  t407 = extract<15:8>(v5754)
  t408 = extract<63:56>(v5845)
  t409 = extract<55:48>(v5845)
  t410 = extract<47:40>(v5845)
  t411 = extract<39:32>(v5845)
  t412 = extract<31:24>(v5845)
  t413 = extract<23:16>(v5845)
  t414 = extract<15:8>(v5845)
  t415 = extract<63:56>(v5925)
  t416 = extract<55:48>(v5925)
  t417 = extract<47:40>(v5925)
  t418 = extract<39:32>(v5925)
  t419 = extract<31:24>(v5925)
  t420 = extract<23:16>(v5925)
  t421 = extract<15:8>(v5925)
  t422 = extract<63:56>(v6092)
  t423 = extract<55:48>(v6092)
  t424 = extract<47:40>(v6092)
  t425 = extract<39:32>(v6092)
  t426 = extract<31:24>(v6092)
  t427 = extract<23:16>(v6092)
  t428 = extract<15:8>(v6092)
  t429 = (v6973 - v6980)
  t430 = extract<63:56>(v7054)
  t431 = extract<55:48>(v7054)
  t432 = extract<47:40>(v7054)
  t433 = extract<39:32>(v7054)
  t434 = extract<31:24>(v7054)
  t435 = extract<23:16>(v7054)
  t436 = extract<15:8>(v7054)
  t437 = extract<63:56>(v7146)
  t438 = extract<55:48>(v7146)
  t439 = extract<47:40>(v7146)
  t440 = extract<39:32>(v7146)
  t441 = extract<31:24>(v7146)
  t442 = extract<23:16>(v7146)
  t443 = extract<15:8>(v7146)
  t444 = extract<63:56>(v7400)
  t445 = extract<55:48>(v7400)
  t446 = extract<47:40>(v7400)
  t447 = extract<39:32>(v7400)
  t448 = extract<31:24>(v7400)
  t449 = extract<23:16>(v7400)
  t450 = extract<15:8>(v7400)
  t451 = extract<63:56>(v8149)
  t452 = extract<55:48>(v8149)
  t453 = extract<47:40>(v8149)
  t454 = extract<39:32>(v8149)
  t455 = extract<31:24>(v8149)
  t456 = extract<23:16>(v8149)
  t457 = extract<15:8>(v8149)
  t458 = extract<63:56>(v8162)
  t459 = extract<55:48>(v8162)
  t460 = extract<47:40>(v8162)
  t461 = extract<39:32>(v8162)
  t462 = extract<31:24>(v8162)
  t463 = extract<23:16>(v8162)
  t464 = extract<15:8>(v8162)
  t465 = extract<63:56>(v7592)
  t466 = extract<55:48>(v7592)
  t467 = extract<47:40>(v7592)
  t468 = extract<39:32>(v7592)
  t469 = extract<31:24>(v7592)
  t470 = extract<23:16>(v7592)
  t471 = extract<15:8>(v7592)
  t472 = extract<63:56>(v7735)
  t473 = extract<55:48>(v7735)
  t474 = extract<47:40>(v7735)
  t475 = extract<39:32>(v7735)
  t476 = extract<31:24>(v7735)
  t477 = extract<23:16>(v7735)
  t478 = extract<15:8>(v7735)
  t479 = extract<63:56>(v7954)
  t480 = extract<55:48>(v7954)
  t481 = extract<47:40>(v7954)
  t482 = extract<39:32>(v7954)
  t483 = extract<31:24>(v7954)
  t484 = extract<23:16>(v7954)
  t485 = extract<15:8>(v7954)
  t486 = extract<63:56>(v8031)
  t487 = extract<55:48>(v8031)
  t488 = extract<47:40>(v8031)
  t489 = extract<39:32>(v8031)
  t490 = extract<31:24>(v8031)
  t491 = extract<23:16>(v8031)
  t492 = extract<15:8>(v8031)
  t493 = ((((v8143 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1)
  t494 = zext<?>(v8268)
  t495 = extract<63:56>(v8302)
  t496 = extract<55:48>(v8302)
  t497 = extract<47:40>(v8302)
  t498 = extract<39:32>(v8302)
  t499 = extract<31:24>(v8302)
  t500 = extract<23:16>(v8302)
  t501 = extract<15:8>(v8302)
  t502 = extract<63:56>(v8599)
  t503 = extract<55:48>(v8599)
  t504 = extract<47:40>(v8599)
  t505 = extract<39:32>(v8599)
  t506 = extract<31:24>(v8599)
  t507 = extract<23:16>(v8599)
  t508 = extract<15:8>(v8599)
  t509 = extract<63:56>(v8664)
  t510 = extract<55:48>(v8664)
  t511 = extract<47:40>(v8664)
  t512 = extract<39:32>(v8664)
  t513 = extract<31:24>(v8664)
  t514 = extract<23:16>(v8664)
  t515 = extract<15:8>(v8664)
  t516 = extract<7:0>(v8939)
  t517 = (0x2 * extract<7:0>(v8939))
  t518 = (0x3 * extract<7:0>(v8939))
  t519 = (0x4 * extract<7:0>(v8939))
  t520 = (0x5 * extract<7:0>(v8939))
  t521 = (0x6 * extract<7:0>(v8939))
  t522 = (0x7 * extract<7:0>(v8939))
  t523 = (0x8 * extract<7:0>(v8939))
  t524 = (0x9 * extract<7:0>(v8939))
  t525 = (0xa * extract<7:0>(v8939))
  t526 = (0xb * extract<7:0>(v8939))
  t527 = (0xc * extract<7:0>(v8939))
  t528 = (0xd * extract<7:0>(v8939))
  t529 = (0xe * extract<7:0>(v8939))
  t530 = (0xf * extract<7:0>(v8939))
  t531 = (0x10 * extract<7:0>(v8939))
  t532 = (0x11 * extract<7:0>(v8939))
  t533 = (0x12 * extract<7:0>(v8939))
  t534 = (0x13 * extract<7:0>(v8939))
  t535 = (0x14 * extract<7:0>(v8939))
  t536 = (0x15 * extract<7:0>(v8939))
  t537 = (0x16 * extract<7:0>(v8939))
  t538 = (0x17 * extract<7:0>(v8939))
  t539 = (0x18 * extract<7:0>(v8939))
  t540 = (0x19 * extract<7:0>(v8939))
  t541 = (0x1a * extract<7:0>(v8939))
  t542 = (0x1b * extract<7:0>(v8939))
  t543 = (0x1c * extract<7:0>(v8939))
  t544 = (0x1d * extract<7:0>(v8939))
  t545 = (0x1e * extract<7:0>(v8939))
  t546 = (0x1f * extract<7:0>(v8939))
  t547 = (0x20 * extract<7:0>(v8939))
  t548 = (0x21 * extract<7:0>(v8939))
  t549 = (0x22 * extract<7:0>(v8939))
  t550 = (0x23 * extract<7:0>(v8939))
  t551 = (0x24 * extract<7:0>(v8939))
  t552 = (0x25 * extract<7:0>(v8939))
  t553 = (0x26 * extract<7:0>(v8939))
  t554 = (0x27 * extract<7:0>(v8939))
  t555 = (0x28 * extract<7:0>(v8939))
  t556 = (0x29 * extract<7:0>(v8939))
  t557 = (0x2a * extract<7:0>(v8939))
  t558 = (0x2b * extract<7:0>(v8939))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14173bda6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419fd996: mov rbp, rsp
    rbp = v2770;

    // 0x1419fd9a0: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1419fd9a5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1419fd9c7: setb bl
    rbx = t1;

    // 0x1419fd9f7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1419fda21: mov rcx, rdi
    rcx = v2906;

    // 0x1419fda34: imul rdx, rax
    rdx = v2926;

    // 0x1419fda59: mov r8, r9
    r8 = v2792;

    // 0x1419fda5c: xor r8, rdx
    r8 = t2;

    // 0x1419fda5f: imul r8, rdx
    r8 = t3;

    // 0x1419fda63: mov rcx, r8
    rcx = v2985;

    // 0x1419fda66: shr rcx, 0x3c
    rcx = t4;

    // 0x1419fda6a: mov rsi, r8
    rsi = v2985;

    // 0x1419fda6d: shr rsi, 0x20
    rsi = t5;

    // 0x1419fda71: shr rsi, cl
    rsi = t6;

    // 0x1419fda88: xor rsi, r8
    rsi = t7;

    // 0x1419fda8b: imul rsi, rdx
    rsi = t8;

    // 0x1419fda99: mov rdx, r9
    rdx = v2792;

    // 0x1419fda9c: xor r9, r8
    r9 = t9;

    // 0x1419fda9f: imul r9, r8
    r9 = t10;

    // 0x1419fdaa3: mov rcx, r9
    rcx = v3065;

    // 0x1419fdaa6: shr rcx, 0x3c
    rcx = t11;

    // 0x1419fdaaa: mov rax, r9
    rax = v3065;

    // 0x1419fdaad: shr rax, 0x20
    rax = t12;

    // 0x1419fdab1: shr rax, cl
    rax = t13;

    // 0x1419fdabe: mov r11, rdx
    r11 = v3056;

    // 0x1419fdac1: mov r13, rdx
    r13 = v3056;

    // 0x1419fdac8: xor r11, r10
    r11 = t14;

    // 0x1419fdacb: imul r11, r10
    r11 = t15;

    // 0x1419fdacf: mov rcx, r11
    rcx = v3118;

    // 0x1419fdad2: shr rcx, 0x3c
    rcx = t16;

    // 0x1419fdad6: mov rdx, r11
    rdx = v3118;

    // 0x1419fdad9: shr rdx, 0x20
    rdx = t17;

    // 0x1419fdadd: shr rdx, cl
    rdx = t18;

    // 0x1419fdae0: xor rax, r9
    rax = t19;

    // 0x1419fdae3: imul rax, r8
    rax = t20;

    // 0x1419fdae7: xor rdx, r11
    rdx = t21;

    // 0x1419fdaea: imul rdx, r10
    rdx = t22;

    // 0x1419fdaf8: mov r9, r13
    r9 = v3098;

    // 0x1419fdafb: xor r9, r8
    r9 = t23;

    // 0x1419fdafe: imul r9, r8
    r9 = t24;

    // 0x1419fdb02: mov rcx, r9
    rcx = v3180;

    // 0x1419fdb05: shr rcx, 0x3c
    rcx = t25;

    // 0x1419fdb09: mov r10, r9
    r10 = v3180;

    // 0x1419fdb0c: shr r10, 0x20
    r10 = t26;

    // 0x1419fdb10: shr r10, cl
    r10 = t27;

    // 0x1419fdb13: xor r10, r9
    r10 = t28;

    // 0x1419fdb16: imul r10, r8
    r10 = t29;

    // 0x1419fdb1e: xor rax, rsi
    rax = t30;

    // 0x1419fdb21: xor rdx, rsi
    rdx = t31;

    // 0x1419fdb24: xor r10, rsi
    r10 = t32;

    // 0x1419fdb3a: setne r9b
    r9 = t33;

    // 0x1419fdb45: sete r8b
    r8 = t34;

    // 0x1419fdb56: xor rcx, rdx
    rcx = t35;

    // 0x1419fdb59: setne r9b
    r9 = t36;

    // 0x1419fdb71: xor rdx, rax
    rdx = t37;

    // 0x1419fdb74: setne r9b
    r9 = t38;

    // 0x1419fdb81: or rdx, rcx
    rdx = t39;

    // 0x1419fdb84: sete al
    rax = t40;

    // 0x1419fdb87: and r8d, eax
    r8 = t41;

    // 0x1419fdb8e: mov rax, r15
    rax = v2877;

    // 0x1419fdbc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v2864;

    // 0x1419fdbd0: sub rcx, rdx
    rcx = v3432;

    // 0x1419fdbe0: mov r11, qword ptr [rbp - 0x18]
    r11 = v2834;

    // 0x1419fdbe8: add r9, rdx
    r9 = v3442;

    // 0x1419fdbf5: imul rax, r8
    rax = t42;

    // 0x1419fdbf9: add rax, qword ptr [r12 + 0xc0]
    rax = t43;

    // 0x1419fdc1a: mov rsi, rcx
    rsi = v3520;

    // 0x1419fdc2a: mov rax, rdi
    rax = v2906;

    // 0x1419fdc3d: or bl, sil
    rbx = t1;

    // 0x1419fdc43: imul rcx, rax
    rcx = v3545;

    // 0x1419fdc6e: imul rcx, rax
    rcx = v3612;

    // 0x1419fdcb1: add r8, rax
    r8 = v3664;

    // 0x1419fdcd1: mov rdi, r11
    rdi = v3464;

    // 0x1419fdce8: sub rax, rcx
    rax = v3752;

    // 0x1419fdcfb: add r8, rcx
    r8 = v3778;

    // 0x1419fdd06: add r8, rdx
    r8 = v3786;

    // 0x1419fdd0d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1419fdd1c: mov rax, rdx
    rax = v3828;

    // 0x1419fdd4c: add r8, rcx
    r8 = v3852;

    // 0x1419fdd4f: lea rax, [r9 + rbp]
    rax = v2782;

    // 0x1419fdd68: mov r11, r14
    r11 = v2794;

    // 0x1419fddbb: mov r15, r8
    r15 = v3871;

    // 0x1419fddc2: mov rcx, r8
    rcx = v3871;

    // 0x1419fde0a: mov rbx, r8
    rbx = v3871;

    // 0x1419fde86: mov r9, qword ptr [rbp - 0x98]
    r9 = v3828;

    // 0x1419fde8d: mov rcx, r9
    rcx = v4359;

    // 0x1419fde93: mov r12, r9
    r12 = v4359;

    // 0x1419fdea4: mov rax, r8
    rax = v4386;

    // 0x1419fdeb2: mov rbx, r14
    rbx = v4399;

    // 0x1419fdec0: add rbx, r10
    rbx = v4412;

    // 0x1419fdec3: mov rdx, rbx
    rdx = v4416;

    // 0x1419fdec6: add rbx, rax
    rbx = v4392;

    // 0x1419fded6: mov rdi, rbx
    rdi = v4426;

    // 0x1419fdf1a: mov rcx, r9
    rcx = v4359;

    // 0x1419fdf40: mov rax, rdi
    rax = v4445;

    // 0x1419fdf57: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1419fdf5e: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1419fdf68: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1419fdf73: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x1419fdf7e: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1419fdf8c: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x1419fdf9a: mov r12, qword ptr [rcx + 0x120]
    r12 = v2057;

    // 0x1419fdfaf: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1419fdfbd: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1419fdfc8: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1419fdfe0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2946;

    // 0x1419fdfe4: mov r8, qword ptr [rbp - 0x80]
    r8 = v3024;

    // 0x1419fe062: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3938;

    // 0x1419fe071: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3881;

    // 0x1419fe075: mov r8, qword ptr [rbp - 0x68]
    r8 = v3908;

    // 0x1419fe09e: mov r13, qword ptr [rbp - 0x90]
    r13 = v4339;

    // 0x1419fe0ab: mov rsi, rcx
    rsi = v5080;

    // 0x1419fe0bc: mov rax, r12
    rax = v4723;

    // 0x1419fe0bf: shr rax, 0x21
    rax = t44;

    // 0x1419fe0c7: mov rdx, r9
    rdx = v4359;

    // 0x1419fe0d2: add r9, rax
    r9 = v5121;

    // 0x1419fe0e4: mov rax, r12
    rax = v4723;

    // 0x1419fe0e7: and rax, rcx
    rax = t45;

    // 0x1419fe0ed: mov r12, rdx
    r12 = v5125;

    // 0x1419fe0f3: mov rcx, r9
    rcx = v5138;

    // 0x1419fe0fe: add r9, rax
    r9 = v5170;

    // 0x1419fe12f: mov rdx, r9
    rdx = v5191;

    // 0x1419fe13a: mov r14, r9
    r14 = v5191;

    // 0x1419fe171: mov r11, r9
    r11 = v5191;

    // 0x1419fe1b1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3574;

    // 0x1419fe1cb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3643;

    // 0x1419fe1ff: sub rcx, rsi
    rcx = v5576;

    // 0x1419fe213: mov rax, r15
    rax = v5609;

    // 0x1419fe216: sub rax, rsi
    rax = v5617;

    // 0x1419fe219: lea rdx, [rsi + r13]
    rdx = v5070;

    // 0x1419fe222: add rdx, rcx
    rdx = v5627;

    // 0x1419fe225: sub rax, rcx
    rax = v5619;

    // 0x1419fe232: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3056;

    // 0x1419fe236: xor rdi, rsi
    rdi = t46;

    // 0x1419fe239: imul rdi, rsi
    rdi = t47;

    // 0x1419fe23d: mov rcx, rdi
    rcx = v5660;

    // 0x1419fe240: shr rcx, 0x3c
    rcx = t48;

    // 0x1419fe244: mov r8, rdi
    r8 = v5660;

    // 0x1419fe247: shr r8, 0x20
    r8 = t49;

    // 0x1419fe24b: shr r8, cl
    r8 = t50;

    // 0x1419fe253: add rax, rdx
    rax = v5633;

    // 0x1419fe256: xor r8, rdi
    r8 = t51;

    // 0x1419fe259: imul r8, rsi
    r8 = t52;

    // 0x1419fe267: mov r14, qword ptr [rbp - 0x38]
    r14 = v4751;

    // 0x1419fe26b: mov rdi, r14
    rdi = v5714;

    // 0x1419fe26e: xor rdi, rdx
    rdi = t53;

    // 0x1419fe271: imul rdi, rdx
    rdi = t54;

    // 0x1419fe275: mov rcx, rdi
    rcx = v5725;

    // 0x1419fe278: shr rcx, 0x3c
    rcx = t55;

    // 0x1419fe27c: mov rsi, rdi
    rsi = v5725;

    // 0x1419fe27f: shr rsi, 0x20
    rsi = t56;

    // 0x1419fe283: shr rsi, cl
    rsi = t57;

    // 0x1419fe286: xor r8, qword ptr [rbp - 0x20]
    r8 = t58;

    // 0x1419fe28a: mov r9, r8
    r9 = v5754;

    // 0x1419fe291: xor rsi, rdi
    rsi = t59;

    // 0x1419fe294: imul rsi, rdx
    rsi = t60;

    // 0x1419fe2a2: mov r8, r14
    r8 = v5714;

    // 0x1419fe2a5: xor r8, rdi
    r8 = t61;

    // 0x1419fe2a8: imul r8, rdi
    r8 = t62;

    // 0x1419fe2ac: mov rcx, r8
    rcx = v5796;

    // 0x1419fe2af: shr rcx, 0x3c
    rcx = t63;

    // 0x1419fe2b3: mov rdx, r8
    rdx = v5796;

    // 0x1419fe2b6: shr rdx, 0x20
    rdx = t64;

    // 0x1419fe2ba: shr rdx, cl
    rdx = t65;

    // 0x1419fe2bd: xor rdx, r8
    rdx = t66;

    // 0x1419fe2c0: imul rdx, rdi
    rdx = t67;

    // 0x1419fe2c4: xor rsi, rdx
    rsi = t68;

    // 0x1419fe2d1: xor rcx, rsi
    rcx = t69;

    // 0x1419fe2d4: mov r10, rcx
    r10 = v5845;

    // 0x1419fe2e5: mov rdi, r14
    rdi = v5714;

    // 0x1419fe2e8: xor rdi, rsi
    rdi = t70;

    // 0x1419fe2eb: imul rdi, rsi
    rdi = t71;

    // 0x1419fe2ef: mov rcx, rdi
    rcx = v5876;

    // 0x1419fe2f2: shr rcx, 0x3c
    rcx = t72;

    // 0x1419fe2f6: mov r8, rdi
    r8 = v5876;

    // 0x1419fe2f9: shr r8, 0x20
    r8 = t73;

    // 0x1419fe2fd: shr r8, cl
    r8 = t74;

    // 0x1419fe300: xor r8, rdi
    r8 = t75;

    // 0x1419fe303: imul r8, rsi
    r8 = t76;

    // 0x1419fe307: xor r8, rdx
    r8 = t77;

    // 0x1419fe314: xor rcx, r8
    rcx = t78;

    // 0x1419fe317: mov rdi, rcx
    rdi = v5925;

    // 0x1419fe328: add rsi, r9
    rsi = t79;

    // 0x1419fe32b: imul rsi, qword ptr [rbp - 0x60]
    rsi = t80;

    // 0x1419fe330: mov r12, qword ptr [rbp - 0x88]
    r12 = v2794;

    // 0x1419fe33a: mov r13, qword ptr [rbp - 0x10]
    r13 = v2864;

    // 0x1419fe34f: sub r9, rsi
    r9 = t81;

    // 0x1419fe356: mov rcx, r10
    rcx = v5852;

    // 0x1419fe359: or rcx, rdi
    rcx = t82;

    // 0x1419fe35c: sete dil
    rdi = t83;

    // 0x1419fe36a: mov r10, r14
    r10 = v5714;

    // 0x1419fe36d: xor r10, r8
    r10 = t84;

    // 0x1419fe370: imul r10, r8
    r10 = t85;

    // 0x1419fe374: mov rcx, r10
    rcx = v6019;

    // 0x1419fe377: shr rcx, 0x3c
    rcx = t86;

    // 0x1419fe37b: mov r11, r10
    r11 = v6019;

    // 0x1419fe37e: shr r11, 0x20
    r11 = t87;

    // 0x1419fe382: shr r11, cl
    r11 = t88;

    // 0x1419fe38f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3809;

    // 0x1419fe397: xor r11, r10
    r11 = t89;

    // 0x1419fe39a: imul r11, r8
    r11 = t90;

    // 0x1419fe39e: mov rax, r13
    rax = v5963;

    // 0x1419fe3a4: xor r11, rdx
    r11 = t91;

    // 0x1419fe3b1: xor rcx, r11
    rcx = t92;

    // 0x1419fe3c0: sete cl
    rcx = t93;

    // 0x1419fe3c8: mov r8, rcx
    r8 = v6116;

    // 0x1419fe3d9: xor r14, rax
    r14 = t94;

    // 0x1419fe3dc: imul r14, rax
    r14 = t95;

    // 0x1419fe3e0: mov rcx, r14
    rcx = v6145;

    // 0x1419fe3e3: shr rcx, 0x3c
    rcx = t96;

    // 0x1419fe3e7: mov r10, r14
    r10 = v6145;

    // 0x1419fe3ea: shr r10, 0x20
    r10 = t97;

    // 0x1419fe3ee: shr r10, cl
    r10 = t98;

    // 0x1419fe3f1: xor r10, r14
    r10 = t99;

    // 0x1419fe3f4: imul r10, rax
    r10 = t100;

    // 0x1419fe3f8: xor r10, rdx
    r10 = t101;

    // 0x1419fe3fb: add r9, rsi
    r9 = v5955;

    // 0x1419fe3fe: sub r10, r9
    r10 = t102;

    // 0x1419fe40b: add r11, r10
    r11 = t103;

    // 0x1419fe41c: mov r8, qword ptr [rbp - 0x48]
    r8 = v5496;

    // 0x1419fe420: mov rdx, r8
    rdx = v6224;

    // 0x1419fe42a: mov rcx, rdx
    rcx = v6235;

    // 0x1419fe431: mov rsi, rdx
    rsi = v6235;

    // 0x1419fe43b: add r11, r9
    r11 = v6192;

    // 0x1419fe44f: mov rdi, r8
    rdi = v6224;

    // 0x1419fe452: mov r9, r8
    r9 = v6224;

    // 0x1419fe45c: mov rcx, rdi
    rcx = v6296;

    // 0x1419fe463: mov rax, rdi
    rax = v6296;

    // 0x1419fe477: mov r8, qword ptr [rbp - 0x18]
    r8 = v2834;

    // 0x1419fe488: sub rbx, r11
    rbx = t104;

    // 0x1419fe4b5: mov rdi, r9
    rdi = v6287;

    // 0x1419fe4bf: mov rcx, rdi
    rcx = v6411;

    // 0x1419fe4c6: mov r10, rdi
    r10 = v6411;

    // 0x1419fe4fa: mov r10, r9
    r10 = v6287;

    // 0x1419fe504: mov rcx, r10
    rcx = v6495;

    // 0x1419fe50b: mov r13, r10
    r13 = v6495;

    // 0x1419fe543: mov rdi, r9
    rdi = v6287;

    // 0x1419fe54d: mov rcx, rdi
    rcx = v6574;

    // 0x1419fe554: mov r10, rdi
    r10 = v6574;

    // 0x1419fe56f: sub r10, r11
    r10 = t105;

    // 0x1419fe572: sub r10, rbx
    r10 = v6639;

    // 0x1419fe57f: add rdi, r10
    rdi = t106;

    // 0x1419fe58c: mov r9, qword ptr [rbp - 0x38]
    r9 = v4751;

    // 0x1419fe590: mov r10, r9
    r10 = v6667;

    // 0x1419fe593: xor r10, r8
    r10 = t107;

    // 0x1419fe596: imul r10, r8
    r10 = t108;

    // 0x1419fe59a: mov rcx, r10
    rcx = v6678;

    // 0x1419fe59d: shr rcx, 0x3c
    rcx = t109;

    // 0x1419fe5a1: mov rdx, r10
    rdx = v6678;

    // 0x1419fe5a4: shr rdx, 0x20
    rdx = t110;

    // 0x1419fe5a8: shr rdx, cl
    rdx = t111;

    // 0x1419fe5b5: mov rax, r9
    rax = v6667;

    // 0x1419fe5b8: xor rax, r13
    rax = t112;

    // 0x1419fe5bb: imul rax, r13
    rax = t113;

    // 0x1419fe5bf: mov rcx, rax
    rcx = v6718;

    // 0x1419fe5c2: shr rcx, 0x3c
    rcx = t114;

    // 0x1419fe5c6: mov rsi, rax
    rsi = v6718;

    // 0x1419fe5c9: shr rsi, 0x20
    rsi = t115;

    // 0x1419fe5cd: shr rsi, cl
    rsi = t116;

    // 0x1419fe5d0: xor rdx, r10
    rdx = t117;

    // 0x1419fe5d3: imul rdx, r8
    rdx = t118;

    // 0x1419fe5d7: xor rsi, rax
    rsi = t119;

    // 0x1419fe5da: imul rsi, r13
    rsi = t120;

    // 0x1419fe5de: xor rdx, rsi
    rdx = t121;

    // 0x1419fe5eb: xor r10, rdx
    r10 = t122;

    // 0x1419fe5f8: mov rdx, r9
    rdx = v6667;

    // 0x1419fe5fb: xor rdx, rax
    rdx = t123;

    // 0x1419fe5fe: imul rdx, rax
    rdx = t124;

    // 0x1419fe602: mov rcx, rdx
    rcx = v6796;

    // 0x1419fe605: shr rcx, 0x3c
    rcx = t125;

    // 0x1419fe609: mov r8, rdx
    r8 = v6796;

    // 0x1419fe60c: shr r8, 0x20
    r8 = t126;

    // 0x1419fe610: shr r8, cl
    r8 = t127;

    // 0x1419fe613: xor r8, rdx
    r8 = t128;

    // 0x1419fe616: imul r8, rax
    r8 = t129;

    // 0x1419fe61a: xor r8, rsi
    r8 = t130;

    // 0x1419fe627: xor rcx, r8
    rcx = t131;

    // 0x1419fe631: mov r14, r12
    r14 = v5959;

    // 0x1419fe634: mov r12, qword ptr [rbp - 0x50]
    r12 = v3522;

    // 0x1419fe63f: add rdx, r11
    rdx = v6264;

    // 0x1419fe64c: sub rax, rdx
    rax = t132;

    // 0x1419fe65b: or rcx, r10
    rcx = t133;

    // 0x1419fe65e: sete r8b
    r8 = t134;

    // 0x1419fe66f: mov r12, r9
    r12 = v6667;

    // 0x1419fe672: xor r12, r10
    r12 = t135;

    // 0x1419fe675: imul r12, r10
    r12 = t136;

    // 0x1419fe679: mov rcx, r12
    rcx = v6933;

    // 0x1419fe67c: shr rcx, 0x3c
    rcx = t137;

    // 0x1419fe680: mov r13, r12
    r13 = v6933;

    // 0x1419fe683: shr r13, 0x20
    r13 = t138;

    // 0x1419fe687: shr r13, cl
    r13 = t139;

    // 0x1419fe68a: xor r13, r12
    r13 = t140;

    // 0x1419fe68d: imul r13, r10
    r13 = t141;

    // 0x1419fe691: xor r13, rsi
    r13 = t142;

    // 0x1419fe6a7: sete r12b
    r12 = t143;

    // 0x1419fe6bc: mov r10, r9
    r10 = v6667;

    // 0x1419fe6bf: xor r10, r8
    r10 = t144;

    // 0x1419fe6c2: imul r10, r8
    r10 = t145;

    // 0x1419fe6c6: mov rcx, r10
    rcx = v7014;

    // 0x1419fe6c9: shr rcx, 0x3c
    rcx = t146;

    // 0x1419fe6cd: mov r9, r10
    r9 = v7014;

    // 0x1419fe6d0: shr r9, 0x20
    r9 = t147;

    // 0x1419fe6d4: shr r9, cl
    r9 = t148;

    // 0x1419fe6d7: xor r9, r10
    r9 = t149;

    // 0x1419fe6da: imul r9, r8
    r9 = t150;

    // 0x1419fe6de: xor r9, rsi
    r9 = t151;

    // 0x1419fe6e5: mov rcx, r9
    rcx = v7054;

    // 0x1419fe6e8: sub rcx, r11
    rcx = t152;

    // 0x1419fe6eb: sub rcx, rbx
    rcx = v7074;

    // 0x1419fe6ee: sub rcx, rdi
    rcx = v7082;

    // 0x1419fe6f1: sub rcx, rax
    rcx = v7090;

    // 0x1419fe6fe: add rsi, rcx
    rsi = t153;

    // 0x1419fe701: add rdx, qword ptr [rbp - 0xb8]
    rdx = t154;

    // 0x1419fe708: add rdx, rax
    rdx = v7116;

    // 0x1419fe715: add rax, rdx
    rax = t155;

    // 0x1419fe71c: add rax, rsi
    rax = v7134;

    // 0x1419fe72d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4671;

    // 0x1419fe734: imul rax, r8
    rax = t156;

    // 0x1419fe738: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3056;

    // 0x1419fe73c: sub rax, rdx
    rax = t157;

    // 0x1419fe73f: imul rax, qword ptr [rbp - 0x60]
    rax = t158;

    // 0x1419fe744: add rax, rdx
    rax = t159;

    // 0x1419fe747: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6116;

    // 0x1419fe74b: or rdx, qword ptr [rbp - 0x20]
    rdx = v5965;

    // 0x1419fe74f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4710;

    // 0x1419fe756: sub rsi, rax
    rsi = t160;

    // 0x1419fe75d: mov rbx, rdx
    rbx = v7197;

    // 0x1419fe760: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4738;

    // 0x1419fe767: sub rdx, rax
    rdx = t161;

    // 0x1419fe774: imul rdi, r8
    rdi = t162;

    // 0x1419fe782: imul r10, r8
    r10 = t163;

    // 0x1419fe786: sub r8, rax
    r8 = t164;

    // 0x1419fe789: sub rdi, rax
    rdi = t165;

    // 0x1419fe78c: sub r10, rax
    r10 = t166;

    // 0x1419fe78f: add rax, rsi
    rax = v7187;

    // 0x1419fe792: sub rdx, rsi
    rdx = v7222;

    // 0x1419fe795: sub r8, rsi
    r8 = v7242;

    // 0x1419fe798: sub rdi, rsi
    rdi = v7250;

    // 0x1419fe79b: sub r10, rsi
    r10 = v7258;

    // 0x1419fe79e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6357;

    // 0x1419fe7a6: add rax, rdx
    rax = v7266;

    // 0x1419fe7a9: sub r8, rdx
    r8 = v7282;

    // 0x1419fe7ac: sub rdi, rdx
    rdi = v7290;

    // 0x1419fe7af: sub r10, rdx
    r10 = v7298;

    // 0x1419fe7b2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6603;

    // 0x1419fe7ba: add rax, r8
    rax = v7312;

    // 0x1419fe7bd: sub rdi, r8
    rdi = v7328;

    // 0x1419fe7c0: sub r10, r8
    r10 = v7336;

    // 0x1419fe7c3: mov r11, qword ptr [rbp - 0x30]
    r11 = v6889;

    // 0x1419fe7cb: add rax, rdi
    rax = v7350;

    // 0x1419fe7ce: sub r10, rdi
    r10 = v7366;

    // 0x1419fe7d5: add r10, rax
    r10 = v7380;

    // 0x1419fe7e6: mov r8, r14
    r8 = v6858;

    // 0x1419fe7ec: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2877;

    // 0x1419fe7f3: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4684;

    // 0x1419fe7fa: sub rdx, rsi
    rdx = t167;

    // 0x1419fe7fd: add rdx, rax
    rdx = t168;

    // 0x1419fe80a: add rax, rdx
    rax = t169;

    // 0x1419fe80d: mov r10, rbx
    r10 = v7218;

    // 0x1419fe814: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5521;

    // 0x1419fe81b: sub rbx, rsi
    rbx = t170;

    // 0x1419fe81e: mov rdx, rsi
    rdx = v7432;

    // 0x1419fe821: sub rbx, rax
    rbx = v7468;

    // 0x1419fe828: mov rsi, r9
    rsi = v7306;

    // 0x1419fe82b: add rbx, rax
    rbx = v7462;

    // 0x1419fe838: imul rax, rdx
    rax = t171;

    // 0x1419fe846: imul r13, rdx
    r13 = t172;

    // 0x1419fe84a: lea rdi, [rbx + rdx]
    rdi = v7476;

    // 0x1419fe84e: sub rax, rbx
    rax = v7502;

    // 0x1419fe851: sub r13, rbx
    r13 = v7508;

    // 0x1419fe85b: mov r14, rcx
    r14 = v7344;

    // 0x1419fe85e: add rdi, rbx
    rdi = v7512;

    // 0x1419fe861: sub rax, rbx
    rax = v7514;

    // 0x1419fe864: sub r13, rbx
    r13 = v7522;

    // 0x1419fe86b: add rdi, rax
    rdi = v7544;

    // 0x1419fe86e: sub r13, rax
    r13 = v7560;

    // 0x1419fe875: add r13, rdi
    r13 = v7572;

    // 0x1419fe882: mov rdx, r8
    rdx = v7421;

    // 0x1419fe888: mov r9, qword ptr [rbp - 0x100]
    r9 = v4697;

    // 0x1419fe88f: sub rax, r9
    rax = t173;

    // 0x1419fe89c: add rdi, rax
    rdi = t174;

    // 0x1419fe89f: mov rcx, r10
    rcx = v7460;

    // 0x1419fe8b7: sub r8, r9
    r8 = t175;

    // 0x1419fe8ba: sub r8, rdi
    r8 = v7657;

    // 0x1419fe8c7: add r10, r8
    r10 = t176;

    // 0x1419fe8ce: add r10, rdi
    r10 = v7644;

    // 0x1419fe8d1: add r9, r10
    r9 = v7611;

    // 0x1419fe8d4: mov rbx, r12
    rbx = v6996;

    // 0x1419fe8d7: mov rax, r11
    rax = v7374;

    // 0x1419fe8da: or rbx, r11
    rbx = v7374;

    // 0x1419fe8dd: mov rdi, rbx
    rdi = v7707;

    // 0x1419fe8e0: or rdi, r14
    rdi = v7542;

    // 0x1419fe8ea: add r10, r9
    r10 = v7695;

    // 0x1419fe8f7: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3828;

    // 0x1419fe902: mov r9, qword ptr [rbp - 0x90]
    r9 = v4339;

    // 0x1419fe90c: imul rdi, qword ptr [rbp - 0x60]
    rdi = t177;

    // 0x1419fe911: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5080;

    // 0x1419fe918: sub r11, rdi
    r11 = t178;

    // 0x1419fe91f: add r11, rdi
    r11 = v7761;

    // 0x1419fe922: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5576;

    // 0x1419fe926: sub rcx, r11
    rcx = t179;

    // 0x1419fe933: mov rdi, rdx
    rdi = v7745;

    // 0x1419fe93a: sub rdi, r11
    rdi = t180;

    // 0x1419fe93d: sub r15, r11
    r15 = t181;

    // 0x1419fe940: sub r8, r11
    r8 = t180;

    // 0x1419fe943: mov rdx, r9
    rdx = v7751;

    // 0x1419fe946: add r9, r11
    r9 = t182;

    // 0x1419fe949: sub rdi, rdx
    rdi = t183;

    // 0x1419fe94c: sub r8, rdx
    r8 = t184;

    // 0x1419fe953: add r9, rcx
    r9 = v7831;

    // 0x1419fe956: sub rdi, rcx
    rdi = v7839;

    // 0x1419fe959: sub r15, rcx
    r15 = v7813;

    // 0x1419fe95c: sub r8, rcx
    r8 = v7847;

    // 0x1419fe963: add r9, rdi
    r9 = v7859;

    // 0x1419fe966: sub r15, rdi
    r15 = v7875;

    // 0x1419fe969: sub r8, rdi
    r8 = v7883;

    // 0x1419fe970: add r9, r15
    r9 = v7895;

    // 0x1419fe973: sub r8, r15
    r8 = v7911;

    // 0x1419fe981: add r8, r9
    r8 = v7923;

    // 0x1419fe984: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3307;

    // 0x1419fe98b: or rdx, qword ptr [rbp - 0x130]
    rdx = t185;

    // 0x1419fe992: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3336;

    // 0x1419fe999: or rcx, rdx
    rcx = t186;

    // 0x1419fe99c: or rcx, rsi
    rcx = v7973;

    // 0x1419fe99f: or rcx, qword ptr [rbp - 0x20]
    rcx = v7980;

    // 0x1419fe9a3: or rcx, rbx
    rcx = v7987;

    // 0x1419fe9a6: or rcx, qword ptr [rbp - 0x10]
    rcx = v7994;

    // 0x1419fe9aa: or rcx, r14
    rcx = v8001;

    // 0x1419fe9b7: imul rdi, rcx
    rdi = t187;

    // 0x1419fe9c5: add r9, rdi
    r9 = t188;

    // 0x1419fe9c8: imul r9, qword ptr [rbp - 0x108]
    r9 = t189;

    // 0x1419fe9da: imul rdi, rcx
    rdi = t190;

    // 0x1419fe9e8: add r14, rdi
    r14 = t191;

    // 0x1419fe9f3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2877;

    // 0x1419fe9fa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4738;

    // 0x1419fea01: sub rdx, rcx
    rdx = t192;

    // 0x1419fea0e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x1419fea18: sub rdx, rdi
    rdx = t193;

    // 0x1419fea25: add r15, rdx
    r15 = t194;

    // 0x1419fea28: mov rax, qword ptr [rbp - 0xe0]
    rax = v6092;

    // 0x1419fea2f: or rax, qword ptr [rbp - 0x68]
    rax = t195;

    // 0x1419fea45: add r11, rcx
    r11 = v8055;

    // 0x1419fea48: mov rdx, rcx
    rdx = v8055;

    // 0x1419fea57: or rax, qword ptr [rbp - 0x70]
    rax = t196;

    // 0x1419fea5f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x1419fea66: mov rax, qword ptr [rbp - 0x18]
    rax = v7146;

    // 0x1419fea6d: mov rax, qword ptr [rbp - 0x58]
    rax = v7400;

    // 0x1419fea9c: mov r10, rdx
    r10 = v8147;

    // 0x1419fea9f: setne al
    rax = t197;

    // 0x1419feaa2: or al, cl
    rax = t198;

    // 0x1419feaa4: and al, r12b
    rax = t199;

    // 0x1419feaa7: mov r11, qword ptr [rbp - 0x40]
    r11 = v6357;

    // 0x1419feaab: or rbx, r11
    rbx = v8259;

    // 0x1419feaae: movzx eax, al
    rax = t200;

    // 0x1419feab1: or rbx, rax
    rbx = v8270;

    // 0x1419feab4: mov r14, qword ptr [rbp - 0x28]
    r14 = v6603;

    // 0x1419feab8: or rbx, r14
    rbx = v8272;

    // 0x1419feabb: imul rbx, r15
    rbx = t201;

    // 0x1419feacc: add rax, rbx
    rax = t202;

    // 0x1419feaed: mov r8, qword ptr [rbp - 0x118]
    r8 = v4764;

    // 0x1419feaf4: imul rax, r8
    rax = t203;

    // 0x1419feaf8: sub rax, rcx
    rax = t204;

    // 0x1419feb05: add rax, rdx
    rax = t205;

    // 0x1419feb08: mov r9, qword ptr [rbp - 0x60]
    r9 = v3366;

    // 0x1419feb0c: imul rax, r9
    rax = t206;

    // 0x1419feb10: add rax, rcx
    rax = t207;

    // 0x1419feb13: sub rdi, rax
    rdi = t208;

    // 0x1419feb20: add rcx, rdi
    rcx = t209;

    // 0x1419feb35: sub rdx, rax
    rdx = t210;

    // 0x1419feb38: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5496;

    // 0x1419feb3c: add rbx, rdx
    rbx = t211;

    // 0x1419feb3f: sub rbx, rcx
    rbx = v8411;

    // 0x1419feb46: mov r15, r11
    r15 = v8259;

    // 0x1419feb49: lea rsi, [rdx + r8]
    rsi = t212;

    // 0x1419feb4d: mov r11, r8
    r11 = v8332;

    // 0x1419feb50: sub rsi, rcx
    rsi = v8433;

    // 0x1419feb53: sub rsi, rbx
    rsi = v8437;

    // 0x1419feb5a: sub rdi, rax
    rdi = t213;

    // 0x1419feb5d: sub rdi, rcx
    rdi = v8457;

    // 0x1419feb60: sub rdi, rbx
    rdi = v8465;

    // 0x1419feb63: sub rdi, rsi
    rdi = v8473;

    // 0x1419feb70: add r8, rdi
    r8 = t214;

    // 0x1419feb7d: imul rdi, r11
    rdi = t215;

    // 0x1419feb81: add rdi, rdx
    rdi = t216;

    // 0x1419feb84: sub rdi, rcx
    rdi = v8505;

    // 0x1419feb87: add rcx, rax
    rcx = v8362;

    // 0x1419feb8a: sub rdi, rbx
    rdi = v8513;

    // 0x1419feb8d: add rcx, rbx
    rcx = v8521;

    // 0x1419feb90: sub rdi, rsi
    rdi = v8529;

    // 0x1419feb93: add rcx, rsi
    rcx = v8537;

    // 0x1419feb96: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6889;

    // 0x1419feb9e: sub rdi, r8
    rdi = v8545;

    // 0x1419feba1: add rcx, r8
    rcx = v8553;

    // 0x1419febae: add rax, rcx
    rax = t217;

    // 0x1419febb1: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6996;

    // 0x1419febbc: add rax, rdi
    rax = v8585;

    // 0x1419febc6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5754;

    // 0x1419febca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7054;

    // 0x1419febce: sub rdx, rcx
    rdx = t218;

    // 0x1419febdb: add rax, rdx
    rax = t219;

    // 0x1419febde: add rcx, qword ptr [rbp - 0xb8]
    rcx = t220;

    // 0x1419febe5: mov rdx, rcx
    rdx = v8640;

    // 0x1419febf2: add rcx, rdx
    rcx = t221;

    // 0x1419febf9: add rcx, rax
    rcx = v8652;

    // 0x1419fec0d: imul rcx, r9
    rcx = t222;

    // 0x1419fec1b: add rax, rcx
    rax = t223;

    // 0x1419fec23: sub rcx, rax
    rcx = v8685;

    // 0x1419fec30: add rdx, rcx
    rdx = t224;

    // 0x1419fec38: sub rcx, rdx
    rcx = v8703;

    // 0x1419fec45: add rsi, rcx
    rsi = t225;

    // 0x1419fec4c: sub rcx, rsi
    rcx = v8725;

    // 0x1419fec59: add rdi, rcx
    rdi = t226;

    // 0x1419fec60: sub rcx, rdi
    rcx = v8747;

    // 0x1419fec6d: add r8, rcx
    r8 = t227;

    // 0x1419fec74: sub rcx, r8
    rcx = v8769;

    // 0x1419fec81: add r9, rcx
    r9 = t228;

    // 0x1419fec88: add rax, qword ptr [rbp - 0x138]
    rax = v3484;

    // 0x1419fec8f: add rax, rdx
    rax = v8813;

    // 0x1419fec92: add rax, rsi
    rax = v8821;

    // 0x1419fec95: add rax, rdi
    rax = v8829;

    // 0x1419fec98: add rax, r8
    rax = v8837;

    // 0x1419fec9b: add rax, r9
    rax = v8845;

    // 0x1419feca8: add rcx, rax
    rcx = t229;

    // 0x1419fecab: add rcx, qword ptr [rbp - 0x18]
    rcx = t230;

    // 0x1419fecaf: mov r12, r10
    r12 = v8241;

    // 0x1419fecb9: pop rbp
    rbp = v2057;

    // 0x140448eed: mov rsp, r12
    rsp = v8879;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8162;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7592;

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
    r9 = v7735;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7954;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8031;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8051;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8302;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8599;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140448efd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee77 = t238;
    *(uint8_t*)0x7fff001fee76 = t239;
    *(uint8_t*)0x7fff001fee75 = t240;
    *(uint8_t*)0x7fff001fee74 = t241;
    *(uint8_t*)0x7fff001fee73 = t242;
    *(uint8_t*)0x7fff001fee72 = t243;
    *(uint8_t*)0x7fff001fee71 = t244;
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
    *(uint8_t*)0x7fff001fee97 = t245;
    *(uint8_t*)0x7fff001fee96 = t246;
    *(uint8_t*)0x7fff001fee95 = t247;
    *(uint8_t*)0x7fff001fee94 = t248;
    *(uint8_t*)0x7fff001fee93 = t249;
    *(uint8_t*)0x7fff001fee92 = t250;
    *(uint8_t*)0x7fff001fee91 = t251;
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
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001fef2f = t266;
    *(uint8_t*)0x7fff001fef2e = t267;
    *(uint8_t*)0x7fff001fef2d = t268;
    *(uint8_t*)0x7fff001fef2c = t269;
    *(uint8_t*)0x7fff001fef2b = t270;
    *(uint8_t*)0x7fff001fef2a = t271;
    *(uint8_t*)0x7fff001fef29 = t272;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t273;
    *(uint8_t*)0x7fff001fef3e = t274;
    *(uint8_t*)0x7fff001fef3d = t275;
    *(uint8_t*)0x7fff001fef3c = t276;
    *(uint8_t*)0x7fff001fef3b = t277;
    *(uint8_t*)0x7fff001fef3a = t278;
    *(uint8_t*)0x7fff001fef39 = t279;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t280;
    *(uint8_t*)0x7fff001fef46 = t281;
    *(uint8_t*)0x7fff001fef45 = t282;
    *(uint8_t*)0x7fff001fef44 = t283;
    *(uint8_t*)0x7fff001fef43 = t284;
    *(uint8_t*)0x7fff001fef42 = t285;
    *(uint8_t*)0x7fff001fef41 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef97 = t294;
    *(uint8_t*)0x7fff001fef96 = t295;
    *(uint8_t*)0x7fff001fef95 = t296;
    *(uint8_t*)0x7fff001fef94 = t297;
    *(uint8_t*)0x7fff001fef93 = t298;
    *(uint8_t*)0x7fff001fef92 = t299;
    *(uint8_t*)0x7fff001fef91 = t300;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t301;
    *(uint8_t*)0x7fff001fef9e = t302;
    *(uint8_t*)0x7fff001fef9d = t303;
    *(uint8_t*)0x7fff001fef9c = t304;
    *(uint8_t*)0x7fff001fef9b = t305;
    *(uint8_t*)0x7fff001fef9a = t306;
    *(uint8_t*)0x7fff001fef99 = t307;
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
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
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

    // 0x14048c820: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14173bdb7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14173bdc8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419fd995: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419fd9c4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb2a66fb51ee71299;

    // 0x1419fd9d6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb2a66fb51ee7129a;

    // 0x1419fd9dc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2834;

    // 0x1419fd9ec: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe09e54d9c6e5400;

    // 0x1419fd9f3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x1419fda09: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe09e54d9c6e53ff;

    // 0x1419fda0f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419fda3e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2946;

    // 0x1419fda84: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3024;

    // 0x1419fdac4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t315;
    *(uint8_t*)0x7fff001fedde = t316;
    *(uint8_t*)0x7fff001feddd = t317;
    *(uint8_t*)0x7fff001feddc = t318;
    *(uint8_t*)0x7fff001feddb = t319;
    *(uint8_t*)0x7fff001fedda = t320;
    *(uint8_t*)0x7fff001fedd9 = t321;
    *(uint64_t*)0x7fff001fedd8 = v3056;

    // 0x1419fdb1a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t322;
    *(uint8_t*)0x7fff001fee16 = t323;
    *(uint8_t*)0x7fff001fee15 = t324;
    *(uint8_t*)0x7fff001fee14 = t325;
    *(uint8_t*)0x7fff001fee13 = t326;
    *(uint8_t*)0x7fff001fee12 = t327;
    *(uint8_t*)0x7fff001fee11 = t328;
    *(uint64_t*)0x7fff001fee10 = v3050;

    // 0x1419fdb37: cmp r10, rcx
    *(bytes<0>*)<sym> = t329;

    // 0x1419fdb3e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3276;

    // 0x1419fdb5d: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3307;

    // 0x1419fdb78: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3336;

    // 0x1419fdb87: and r8d, eax
    *(bytes<0>*)<sym> = t330;

    // 0x1419fdb8a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t331;
    *(uint8_t*)0x7fff001fedd6 = t332;
    *(uint8_t*)0x7fff001fedd5 = t333;
    *(uint8_t*)0x7fff001fedd4 = t334;
    *(uint8_t*)0x7fff001fedd3 = t335;
    *(uint8_t*)0x7fff001fedd2 = t336;
    *(uint8_t*)0x7fff001fedd1 = t337;
    *(uint64_t*)0x7fff001fedd0 = v3366;

    // 0x1419fdc01: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t338;
    *(uint8_t*)0x7fff001fecfe = t339;
    *(uint8_t*)0x7fff001fecfd = t340;
    *(uint8_t*)0x7fff001fecfc = t341;
    *(uint8_t*)0x7fff001fecfb = t342;
    *(uint8_t*)0x7fff001fecfa = t343;
    *(uint8_t*)0x7fff001fecf9 = t344;
    *(uint64_t*)0x7fff001fecf8 = v3484;

    // 0x1419fdc14: cmp r14, rax
    *(bytes<0>*)<sym> = 0x80eed779a278ac52;

    // 0x1419fdc4d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3574;

    // 0x1419fdc75: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2877;

    // 0x1419fdc7f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3643;

    // 0x1419fdcfe: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3522;

    // 0x1419fdd09: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3809;

    // 0x1419fdd15: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3828;

    // 0x1419fdd59: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3881;

    // 0x1419fdd64: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3908;

    // 0x1419fdd6b: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x52;
    *(uint8_t*)0x7fff001fedae = 0x6e;
    *(uint8_t*)0x7fff001fedad = 0x40;
    *(uint8_t*)0x7fff001fedac = 0xd9;
    *(uint8_t*)0x7fff001fedab = 0xfa;
    *(uint8_t*)0x7fff001fedaa = 0x4;
    *(uint8_t*)0x7fff001feda9 = 0xbb;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1419fdd7a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3938;

    // 0x1419fddd1: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fddda: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fddf3: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1419fde1f: cmp r14d, 0x8a20ef
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fde2d: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fde40: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fde7a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd2;
    *(uint8_t*)0x7fff001feda6 = 0x39;
    *(uint8_t*)0x7fff001feda5 = 0x8a;
    *(uint8_t*)0x7fff001feda4 = 0x20;
    *(uint8_t*)0x7fff001feda3 = 0xef;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v4339;

    // 0x1419fdf05: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fdf0e: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fdf4a: cmp r10, rdx
    *(bytes<0>*)<sym> = v4412;

    // 0x1419fdf51: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4445;

    // 0x1419fdf61: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x93;
    *(uint8_t*)0x7fff001fed7e = 0x1b;
    *(uint8_t*)0x7fff001fed7d = 0xb2;
    *(uint8_t*)0x7fff001fed7c = 0x52;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x4a;
    *(uint8_t*)0x7fff001fed79 = 0xf4;
    *(uint64_t*)0x7fff001fed78 = v4658;

    // 0x1419fdf6c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t345;
    *(uint8_t*)0x7fff001fed4e = t346;
    *(uint8_t*)0x7fff001fed4d = t347;
    *(uint8_t*)0x7fff001fed4c = t348;
    *(uint8_t*)0x7fff001fed4b = t349;
    *(uint8_t*)0x7fff001fed4a = t350;
    *(uint8_t*)0x7fff001fed49 = t351;
    *(uint64_t*)0x7fff001fed48 = v4671;

    // 0x1419fdf77: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t352;
    *(uint8_t*)0x7fff001fed3e = t353;
    *(uint8_t*)0x7fff001fed3d = t354;
    *(uint8_t*)0x7fff001fed3c = t355;
    *(uint8_t*)0x7fff001fed3b = t356;
    *(uint8_t*)0x7fff001fed3a = t357;
    *(uint8_t*)0x7fff001fed39 = t358;
    *(uint64_t*)0x7fff001fed38 = v4684;

    // 0x1419fdf85: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t359;
    *(uint8_t*)0x7fff001fed36 = t360;
    *(uint8_t*)0x7fff001fed35 = t361;
    *(uint8_t*)0x7fff001fed34 = t362;
    *(uint8_t*)0x7fff001fed33 = t363;
    *(uint8_t*)0x7fff001fed32 = t364;
    *(uint8_t*)0x7fff001fed31 = t365;
    *(uint64_t*)0x7fff001fed30 = v4697;

    // 0x1419fdf93: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t366;
    *(uint8_t*)0x7fff001fed46 = t367;
    *(uint8_t*)0x7fff001fed45 = t368;
    *(uint8_t*)0x7fff001fed44 = t369;
    *(uint8_t*)0x7fff001fed43 = t370;
    *(uint8_t*)0x7fff001fed42 = t371;
    *(uint8_t*)0x7fff001fed41 = t372;
    *(uint64_t*)0x7fff001fed40 = v4710;

    // 0x1419fdfa8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4725;

    // 0x1419fdfb6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t373;
    *(uint8_t*)0x7fff001fed96 = t374;
    *(uint8_t*)0x7fff001fed95 = t375;
    *(uint8_t*)0x7fff001fed94 = t376;
    *(uint8_t*)0x7fff001fed93 = t377;
    *(uint8_t*)0x7fff001fed92 = t378;
    *(uint8_t*)0x7fff001fed91 = t379;
    *(uint64_t*)0x7fff001fed90 = v4738;

    // 0x1419fdfc4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v4751;

    // 0x1419fdfcf: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t387;
    *(uint8_t*)0x7fff001fed1e = t388;
    *(uint8_t*)0x7fff001fed1d = t389;
    *(uint8_t*)0x7fff001fed1c = t390;
    *(uint8_t*)0x7fff001fed1b = t391;
    *(uint8_t*)0x7fff001fed1a = t392;
    *(uint8_t*)0x7fff001fed19 = t393;
    *(uint64_t*)0x7fff001fed18 = v4764;

    // 0x1419fdfe8: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fed77 = 0x2b;
    *(uint8_t*)0x7fff001fed76 = 0x14;
    *(uint8_t*)0x7fff001fed75 = 0x1b;
    *(uint8_t*)0x7fff001fed74 = 0xb3;
    *(uint64_t*)0x7fff001fed70 = v4781;

    // 0x1419fe03e: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe045: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe053: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe05f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe079: mov dword ptr [r8 + rdi], ecx
    *(uint8_t*)0x7fff001fed73 = 0x75;
    *(uint8_t*)0x7fff001fed72 = 0x62;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint32_t*)0x7fff001fed70 = 0x7562526e;

    // 0x1419fe0ae: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xa;
    *(uint8_t*)0x7fff001fed66 = 0x79;
    *(uint8_t*)0x7fff001fed65 = 0x5d;
    *(uint8_t*)0x7fff001fed64 = 0xc5;
    *(uint8_t*)0x7fff001fed63 = 0x22;
    *(uint8_t*)0x7fff001fed62 = 0x45;
    *(uint8_t*)0x7fff001fed61 = 0xd5;
    *(uint64_t*)0x7fff001fed60 = v5080;

    // 0x1419fe0b5: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t394;
    *(uint8_t*)0x7fff001fed2e = t395;
    *(uint8_t*)0x7fff001fed2d = t396;
    *(uint8_t*)0x7fff001fed2c = t397;
    *(uint8_t*)0x7fff001fed2b = t398;
    *(uint8_t*)0x7fff001fed2a = t399;
    *(uint8_t*)0x7fff001fed29 = t400;
    *(uint64_t*)0x7fff001fed28 = v4723;

    // 0x1419fe14b: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe152: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x1c7281;

    // 0x1419fe187: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe192: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe1a5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x5e7de08;

    // 0x1419fe1b9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x2b;
    *(uint8_t*)0x7fff001fedee = 0x14;
    *(uint8_t*)0x7fff001feded = 0x1b;
    *(uint8_t*)0x7fff001fedec = 0xb3;
    *(uint8_t*)0x7fff001fedeb = 0x75;
    *(uint8_t*)0x7fff001fedea = 0x62;
    *(uint8_t*)0x7fff001fede9 = 0x52;
    *(uint64_t*)0x7fff001fede8 = v5496;

    // 0x1419fe1d2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x75;
    *(uint8_t*)0x7fff001fed5a = 0x62;
    *(uint8_t*)0x7fff001fed59 = 0x52;
    *(uint64_t*)0x7fff001fed58 = v5521;

    // 0x1419fe1fb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xc2;
    *(uint8_t*)0x7fff001fedbe = 0x83;
    *(uint8_t*)0x7fff001fedbd = 0x71;
    *(uint8_t*)0x7fff001fedbc = 0xa0;
    *(uint8_t*)0x7fff001fedbb = 0x10;
    *(uint8_t*)0x7fff001fedba = 0xa8;
    *(uint8_t*)0x7fff001fedb9 = 0xd1;
    *(uint64_t*)0x7fff001fedb8 = v5576;

    // 0x1419fe28d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t401;
    *(uint8_t*)0x7fff001fedb6 = t402;
    *(uint8_t*)0x7fff001fedb5 = t403;
    *(uint8_t*)0x7fff001fedb4 = t404;
    *(uint8_t*)0x7fff001fedb3 = t405;
    *(uint8_t*)0x7fff001fedb2 = t406;
    *(uint8_t*)0x7fff001fedb1 = t407;
    *(uint64_t*)0x7fff001fedb0 = v5754;

    // 0x1419fe2d7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t408;
    *(uint8_t*)0x7fff001fedce = t409;
    *(uint8_t*)0x7fff001fedcd = t410;
    *(uint8_t*)0x7fff001fedcc = t411;
    *(uint8_t*)0x7fff001fedcb = t412;
    *(uint8_t*)0x7fff001fedca = t413;
    *(uint8_t*)0x7fff001fedc9 = t414;
    *(uint64_t*)0x7fff001fedc8 = v5845;

    // 0x1419fe31a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t415;
    *(uint8_t*)0x7fff001fedc6 = t416;
    *(uint8_t*)0x7fff001fedc5 = t417;
    *(uint8_t*)0x7fff001fedc4 = t418;
    *(uint8_t*)0x7fff001fedc3 = t419;
    *(uint8_t*)0x7fff001fedc2 = t420;
    *(uint8_t*)0x7fff001fedc1 = t421;
    *(uint64_t*)0x7fff001fedc0 = v5925;

    // 0x1419fe341: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5965;

    // 0x1419fe393: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = 0xd2;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x20;
    *(uint8_t*)0x7fff001ff00b = 0xef;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0xa1;
    *(uint64_t*)0x7fff001ff008 = v5693;

    // 0x1419fe3b4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t422;
    *(uint8_t*)0x7fff001fed56 = t423;
    *(uint8_t*)0x7fff001fed55 = t424;
    *(uint8_t*)0x7fff001fed54 = t425;
    *(uint8_t*)0x7fff001fed53 = t426;
    *(uint8_t*)0x7fff001fed52 = t427;
    *(uint8_t*)0x7fff001fed51 = t428;
    *(uint64_t*)0x7fff001fed50 = v6092;

    // 0x1419fe3cb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6116;

    // 0x1419fe48e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6357;

    // 0x1419fe4a5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x293f5f19f129331f;

    // 0x1419fe4e9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd12804a34f75b3d3;

    // 0x1419fe529: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf48ab1278f4d8251;

    // 0x1419fe561: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6603;

    // 0x1419fe653: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6889;

    // 0x1419fe69e: cmp r13, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x1419fe6e1: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t430;
    *(uint8_t*)0x7fff001fede6 = t431;
    *(uint8_t*)0x7fff001fede5 = t432;
    *(uint8_t*)0x7fff001fede4 = t433;
    *(uint8_t*)0x7fff001fede3 = t434;
    *(uint8_t*)0x7fff001fede2 = t435;
    *(uint8_t*)0x7fff001fede1 = t436;
    *(uint64_t*)0x7fff001fede0 = v7054;

    // 0x1419fe71f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t437;
    *(uint8_t*)0x7fff001fee1e = t438;
    *(uint8_t*)0x7fff001fee1d = t439;
    *(uint8_t*)0x7fff001fee1c = t440;
    *(uint8_t*)0x7fff001fee1b = t441;
    *(uint8_t*)0x7fff001fee1a = t442;
    *(uint8_t*)0x7fff001fee19 = t443;
    *(uint64_t*)0x7fff001fee18 = v7146;

    // 0x1419fe7d8: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t444;
    *(uint8_t*)0x7fff001fedde = t445;
    *(uint8_t*)0x7fff001feddd = t446;
    *(uint8_t*)0x7fff001feddc = t447;
    *(uint8_t*)0x7fff001feddb = t448;
    *(uint8_t*)0x7fff001fedda = t449;
    *(uint8_t*)0x7fff001fedd9 = t450;
    *(uint64_t*)0x7fff001fedd8 = v7400;

    // 0x1419fe8a2: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7460;

    // 0x1419fe97a: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6996;

    // 0x1419fea6a: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t451;
    *(uint8_t*)0x7fff001fee46 = t452;
    *(uint8_t*)0x7fff001fee45 = t453;
    *(uint8_t*)0x7fff001fee44 = t454;
    *(uint8_t*)0x7fff001fee43 = t455;
    *(uint8_t*)0x7fff001fee42 = t456;
    *(uint8_t*)0x7fff001fee41 = t457;
    *(uint64_t*)0x7fff001fee40 = v8149;

    // 0x1419fea71: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
    *(uint64_t*)0x7fff001fee48 = v8162;

    // 0x1419fea75: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
    *(uint64_t*)0x7fff001fee70 = v7592;

    // 0x1419fea79: mov qword ptr [rdx + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8115;

    // 0x1419fea80: mov qword ptr [rdx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t472;
    *(uint8_t*)0x7fff001fef2e = t473;
    *(uint8_t*)0x7fff001fef2d = t474;
    *(uint8_t*)0x7fff001fef2c = t475;
    *(uint8_t*)0x7fff001fef2b = t476;
    *(uint8_t*)0x7fff001fef2a = t477;
    *(uint8_t*)0x7fff001fef29 = t478;
    *(uint64_t*)0x7fff001fef28 = v7735;

    // 0x1419fea87: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t479;
    *(uint8_t*)0x7fff001fef36 = t480;
    *(uint8_t*)0x7fff001fef35 = t481;
    *(uint8_t*)0x7fff001fef34 = t482;
    *(uint8_t*)0x7fff001fef33 = t483;
    *(uint8_t*)0x7fff001fef32 = t484;
    *(uint8_t*)0x7fff001fef31 = t485;
    *(uint64_t*)0x7fff001fef30 = v7954;

    // 0x1419fea8e: mov qword ptr [rdx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t486;
    *(uint8_t*)0x7fff001fef66 = t487;
    *(uint8_t*)0x7fff001fef65 = t488;
    *(uint8_t*)0x7fff001fef64 = t489;
    *(uint8_t*)0x7fff001fef63 = t490;
    *(uint8_t*)0x7fff001fef62 = t491;
    *(uint8_t*)0x7fff001fef61 = t492;
    *(uint64_t*)0x7fff001fef60 = v8031;

    // 0x1419fea95: mov qword ptr [rdx + 0x128], r14
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8051;

    // 0x1419feaae: movzx eax, al
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x1419feacf: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t495;
    *(uint8_t*)0x7fff001fef96 = t496;
    *(uint8_t*)0x7fff001fef95 = t497;
    *(uint8_t*)0x7fff001fef94 = t498;
    *(uint8_t*)0x7fff001fef93 = t499;
    *(uint8_t*)0x7fff001fef92 = t500;
    *(uint8_t*)0x7fff001fef91 = t501;
    *(uint64_t*)0x7fff001fef90 = v8302;

    // 0x1419febbf: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
    *(uint64_t*)0x7fff001fefb0 = v8599;

    // 0x1419febfc: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t509;
    *(uint8_t*)0x7fff001fefde = t510;
    *(uint8_t*)0x7fff001fefdd = t511;
    *(uint8_t*)0x7fff001fefdc = t512;
    *(uint8_t*)0x7fff001fefdb = t513;
    *(uint8_t*)0x7fff001fefda = t514;
    *(uint8_t*)0x7fff001fefd9 = t515;
    *(uint64_t*)0x7fff001fefd8 = v8664;

    // 0x140448ef0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140448ef5;

    // 0x140448efd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140448f01;

    // 0xd2398a20ef73a131: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t516;
    *(uint8_t*)0xd2398a20ef73a131 = t516;

    // 0xd2398a20ef73a133: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t517;
    *(uint8_t*)0xd2398a20ef73a131 = t517;

    // 0xd2398a20ef73a135: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t518;
    *(uint8_t*)0xd2398a20ef73a131 = t518;

    // 0xd2398a20ef73a137: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t519;
    *(uint8_t*)0xd2398a20ef73a131 = t519;

    // 0xd2398a20ef73a139: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t520;
    *(uint8_t*)0xd2398a20ef73a131 = t520;

    // 0xd2398a20ef73a13b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t521;
    *(uint8_t*)0xd2398a20ef73a131 = t521;

    // 0xd2398a20ef73a13d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t522;
    *(uint8_t*)0xd2398a20ef73a131 = t522;

    // 0xd2398a20ef73a13f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t523;
    *(uint8_t*)0xd2398a20ef73a131 = t523;

    // 0xd2398a20ef73a141: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t524;
    *(uint8_t*)0xd2398a20ef73a131 = t524;

    // 0xd2398a20ef73a143: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t525;
    *(uint8_t*)0xd2398a20ef73a131 = t525;

    // 0xd2398a20ef73a145: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t526;
    *(uint8_t*)0xd2398a20ef73a131 = t526;

    // 0xd2398a20ef73a147: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t527;
    *(uint8_t*)0xd2398a20ef73a131 = t527;

    // 0xd2398a20ef73a149: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t528;
    *(uint8_t*)0xd2398a20ef73a131 = t528;

    // 0xd2398a20ef73a14b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t529;
    *(uint8_t*)0xd2398a20ef73a131 = t529;

    // 0xd2398a20ef73a14d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t530;
    *(uint8_t*)0xd2398a20ef73a131 = t530;

    // 0xd2398a20ef73a14f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t531;
    *(uint8_t*)0xd2398a20ef73a131 = t531;

    // 0xd2398a20ef73a151: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t532;
    *(uint8_t*)0xd2398a20ef73a131 = t532;

    // 0xd2398a20ef73a153: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t533;
    *(uint8_t*)0xd2398a20ef73a131 = t533;

    // 0xd2398a20ef73a155: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t534;
    *(uint8_t*)0xd2398a20ef73a131 = t534;

    // 0xd2398a20ef73a157: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t535;
    *(uint8_t*)0xd2398a20ef73a131 = t535;

    // 0xd2398a20ef73a159: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t536;
    *(uint8_t*)0xd2398a20ef73a131 = t536;

    // 0xd2398a20ef73a15b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t537;
    *(uint8_t*)0xd2398a20ef73a131 = t537;

    // 0xd2398a20ef73a15d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t538;
    *(uint8_t*)0xd2398a20ef73a131 = t538;

    // 0xd2398a20ef73a15f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t539;
    *(uint8_t*)0xd2398a20ef73a131 = t539;

    // 0xd2398a20ef73a161: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t540;
    *(uint8_t*)0xd2398a20ef73a131 = t540;

    // 0xd2398a20ef73a163: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t541;
    *(uint8_t*)0xd2398a20ef73a131 = t541;

    // 0xd2398a20ef73a165: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t542;
    *(uint8_t*)0xd2398a20ef73a131 = t542;

    // 0xd2398a20ef73a167: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t543;
    *(uint8_t*)0xd2398a20ef73a131 = t543;

    // 0xd2398a20ef73a169: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t544;
    *(uint8_t*)0xd2398a20ef73a131 = t544;

    // 0xd2398a20ef73a16b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t545;
    *(uint8_t*)0xd2398a20ef73a131 = t545;

    // 0xd2398a20ef73a16d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t546;
    *(uint8_t*)0xd2398a20ef73a131 = t546;

    // 0xd2398a20ef73a16f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t547;
    *(uint8_t*)0xd2398a20ef73a131 = t547;

    // 0xd2398a20ef73a171: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t548;
    *(uint8_t*)0xd2398a20ef73a131 = t548;

    // 0xd2398a20ef73a173: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t549;
    *(uint8_t*)0xd2398a20ef73a131 = t549;

    // 0xd2398a20ef73a175: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t550;
    *(uint8_t*)0xd2398a20ef73a131 = t550;

    // 0xd2398a20ef73a177: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t551;
    *(uint8_t*)0xd2398a20ef73a131 = t551;

    // 0xd2398a20ef73a179: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t552;
    *(uint8_t*)0xd2398a20ef73a131 = t552;

    // 0xd2398a20ef73a17b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t553;
    *(uint8_t*)0xd2398a20ef73a131 = t553;

    // 0xd2398a20ef73a17d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t554;
    *(uint8_t*)0xd2398a20ef73a131 = t554;

    // 0xd2398a20ef73a17f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t555;
    *(uint8_t*)0xd2398a20ef73a131 = t555;

    // 0xd2398a20ef73a181: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t556;
    *(uint8_t*)0xd2398a20ef73a131 = t556;

    // 0xd2398a20ef73a183: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t557;
    *(uint8_t*)0xd2398a20ef73a131 = t557;

    // 0xd2398a20ef73a185: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t558;
    *(uint8_t*)0xd2398a20ef73a131 = t558;
```
