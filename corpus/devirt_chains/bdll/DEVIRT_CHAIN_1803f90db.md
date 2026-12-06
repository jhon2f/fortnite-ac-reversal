# Devirtualized pseudocode — chain bdll_1803f90db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f90db` |
| seed | `0xe2558cfd63110ee2` |
| insns_emulated | `4000` |
| expected_insns | `1389` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd01158ce3b5a0f9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1283 |
| raw mem_writes | 6630 |
| stmts after lifting | 7913 |
| constant-only writes before fold | 6831 |
| constant-only writes after fold  | 6831 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 6020 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xbd01158ce3b58d0f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbd01158ce3b5a0fb
```

## CSE common sub-expressions

```
    t1 = (v3653 - v3111)
    t2 = (v3657 + v3646)
    t3 = (v3665 - v3637)
    t4 = (v3681 + v3673)
    t5 = (v3695 - v3691)
    t6 = (v3711 + v3703)
    t7 = (v3734 + v3691)
    t8 = (v4908 - v4892)
    t9 = (v4910 - v4902)
   t10 = (v5570 ^ v5566)
   t11 = (v5572 * v5566)
   t12 = (v5583 >> 0x3c)
   t13 = (v5592 >> 0x20)
   t14 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
   t15 = (v5601 ^ v5579)
   t16 = (v5608 * v5566)
   t17 = (v5621 ^ v5619)
   t18 = (v5623 * v5619)
   t19 = (v5634 >> 0x3c)
   t20 = (v5643 >> 0x20)
   t21 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
   t22 = (v5652 ^ v5630)
   t23 = (v5659 * v5619)
   t24 = (v5666 ^ v5615)
   t25 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
   t26 = (v5791 ^ v5789)
   t27 = (v5793 * v5789)
   t28 = (v5804 >> 0x3c)
   t29 = (v5813 >> 0x20)
   t30 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
   t31 = (v5822 ^ v5800)
   t32 = (v5829 * v5789)
   t33 = (v5836 ^ v5615)
   t34 = concat(0x0, ((v5855 == 1) ? 0x1 : 0x0))
   t35 = (v5865 ^ v5863)
   t36 = (v5867 * v5863)
   t37 = (v5878 >> 0x3c)
   t38 = (v5887 >> 0x20)
   t39 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t40 = (v5896 ^ v5874)
   t41 = (v5903 * v5863)
   t42 = (v5910 ^ v5615)
   t43 = concat(extract<63:8>(v5630), ((v5929 == 1) ? 0x1 : 0x0))
   t44 = (v5939 ^ v5937)
   t45 = (v5941 * v5937)
   t46 = (v5952 >> 0x3c)
   t47 = (v5961 >> 0x20)
   t48 = (v5963 >> (zext<64>(extract<7:0>(v5954)) & 0x3f))
   t49 = (v5970 ^ v5948)
   t50 = (v5977 * v5937)
   t51 = (v5984 ^ v5615)
   t52 = (v5988 + v5747)
   t53 = (v6022 + v6014)
   t54 = concat(0x0, (((v5855 == 1) ? 0x1 : 0x0) & ((v5781 == 1) ? 0x1 : 0x0)))
   t55 = concat(0x0, ((((v5855 == 1) ? 0x1 : 0x0) & ((v5781 == 1) ? 0x1 : 0x0)) & ((v5929 == 1) ? 0x1 : 0x0)))
   t56 = zext<?>(v6047)
   t57 = (v6109 ^ v6105)
   t58 = (v6111 * v6105)
   t59 = (v6122 >> 0x3c)
   t60 = (v6131 >> 0x20)
   t61 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t62 = (v6140 ^ v6118)
   t63 = (v6156 ^ v6154)
   t64 = (v6160 * v6154)
   t65 = (v6171 >> 0x3c)
   t66 = (v6180 >> 0x20)
   t67 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
   t68 = (v6147 * v6105)
   t69 = (v6189 ^ v6167)
   t70 = (v6200 * v6154)
   t71 = (v6196 ^ v6207)
   t72 = concat(0x0, ((v6261 == 1) ? 0x1 : 0x0))
   t73 = (v6280 ^ v6278)
   t74 = (v6284 * v6278)
   t75 = (v6295 >> 0x3c)
   t76 = (v6304 >> 0x20)
   t77 = (v6306 >> (zext<64>(extract<7:0>(v6297)) & 0x3f))
   t78 = (v6313 ^ v6291)
   t79 = (v6320 * v6278)
   t80 = (v6327 ^ v6207)
   t81 = concat(extract<63:8>(v6158), ((v6346 == 1) ? 0x1 : 0x0))
   t82 = (v6373 ^ v6371)
   t83 = (v6377 * v6371)
   t84 = (v6388 >> 0x3c)
   t85 = (v6397 >> 0x20)
   t86 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
   t87 = (v6406 ^ v6384)
   t88 = (v6430 * v6371)
   t89 = zext<?>(v6441)
   t90 = concat(extract<63:8>(v6442), (((v6261 == 1) ? 0x1 : 0x0) & ((v6346 == 1) ? 0x1 : 0x0)))
   t91 = concat(extract<63:8>(v6442), 0x0)
   t92 = (v6437 ^ v6207)
   t93 = concat(0x0, ((v6480 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6484)
   t95 = (v6496 ^ v6494)
   t96 = (v6500 * v6494)
   t97 = (v6511 >> 0x3c)
   t98 = (v6520 >> 0x20)
   t99 = (v6522 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t100 = (v6529 ^ v6507)
  t101 = (v6553 * v6494)
  t102 = (v6560 ^ v6207)
  t103 = (v6582 + v6564)
  t104 = (v6618 + v6616)
  t105 = (v6775 * v6777)
  t106 = (v6777 + v6767)
  t107 = (v6779 + v6767)
  t108 = (v6783 - v6801)
  t109 = (v6791 - v6801)
  t110 = (v6983 ^ v6981)
  t111 = (v6985 * v6981)
  t112 = (v6996 >> 0x3c)
  t113 = (v7005 >> 0x20)
  t114 = (v7007 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
  t115 = (v7023 ^ v7021)
  t116 = (v7025 * v7021)
  t117 = (v7036 >> 0x3c)
  t118 = (v7045 >> 0x20)
  t119 = (v7047 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t120 = (v7014 ^ v6992)
  t121 = (v7061 * v6981)
  t122 = (v7054 ^ v7032)
  t123 = (v7072 * v7021)
  t124 = (v7068 ^ v7079)
  t125 = (v7090 ^ v7083)
  t126 = (v7101 ^ v7099)
  t127 = (v7103 * v7099)
  t128 = (v7114 >> 0x3c)
  t129 = (v7123 >> 0x20)
  t130 = (v7125 >> (zext<64>(extract<7:0>(v7116)) & 0x3f))
  t131 = (v7132 ^ v7110)
  t132 = (v7139 * v7099)
  t133 = (v7146 ^ v7079)
  t134 = (v7157 ^ v7150)
  t135 = (v7159 | v7092)
  t136 = concat(0x0, ((v7186 == 1) ? 0x1 : 0x0))
  t137 = (v7192 ^ v7190)
  t138 = (v7194 * v7190)
  t139 = (v7205 >> 0x3c)
  t140 = (v7214 >> 0x20)
  t141 = (v7216 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
  t142 = (v7223 ^ v7201)
  t143 = (v7247 * v7190)
  t144 = (v7254 ^ v7079)
  t145 = concat(0x0, ((v7280 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7290)
  t147 = (v7291 | v4347)
  t148 = (v7166 * v7298)
  t149 = -(v7309)
  t150 = (v7329 * v7331)
  t151 = (v7337 * v7331)
  t152 = (v7331 - v7309)
  t153 = (v7343 - v7325)
  t154 = (v7333 - v7309)
  t155 = (v7359 - v7325)
  t156 = (v7339 - v7309)
  t157 = (v7375 - v7325)
  t158 = (v7325 + v7309)
  t159 = zext<?>(v7476)
  t160 = zext<?>(v7484)
  t161 = zext<?>(v7508)
  t162 = (v7541 >> 0x19)
  t163 = zext<?>(v7550)
  t164 = zext<?>(v7553)
  t165 = concat(0x0, (((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, (((~(v7587) & ~(v7591)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7595)
  t168 = zext<?>(v7606)
  t169 = zext<?>(v7614)
  t170 = zext<?>(v7623)
  t171 = zext<?>(v7632)
  t172 = (v7624 << 0x19)
  t173 = (v7654 >> 0x32)
  t174 = zext<?>(v7672)
  t175 = concat(0x0, (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7697)
  t177 = concat(0x0, ((v7718 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7722)
  t179 = zext<?>(v7730)
  t180 = concat(0x0, (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7755)
  t182 = zext<?>(v7764)
  t183 = concat(0x0, ((v7785 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v7789)
  t185 = zext<?>(v7797)
  t186 = zext<?>(v7805)
  t187 = zext<?>(v7814)
  t188 = zext<?>(v7823)
  t189 = zext<?>(v7832)
  t190 = (v7841 & v7647)
  t191 = (v7833 << 0x32)
  t192 = (v7843 | v7850)
  t193 = (v7864 & v7474)
  t194 = (v7866 - v7857)
  t195 = (v7873 * v7298)
  t196 = (v7881 + v7857)
  t197 = (v7904 - v7885)
  t198 = (v7906 + v7897)
  t199 = (v7922 - v7885)
  t200 = (v7938 - v7885)
  t201 = (v7940 - v7934)
  t202 = (v7914 - v7934)
  t203 = (v7984 + v7982)
  t204 = (v7885 + v7972)
  t205 = (v8137 * v7474)
  t206 = (v8143 - v7885)
  t207 = (v8139 - v7885)
  t208 = (v7885 + v8153)
  t209 = (v8157 - v8153)
  t210 = (v8193 * v8195)
  t211 = -(v8195)
  t212 = (v8236 + v8195)
  t213 = (v8248 - v8240)
  t214 = (v8274 - v8262)
  t215 = (v8289 + v8281)
  t216 = -(v8262)
  t217 = (v8321 + v8313)
  t218 = (v8449 - v8445)
  t219 = zext<?>(v8591)
  t220 = concat(extract<63:8>(v8592), (((v6480 == 1) ? 0x1 : 0x0) & ((v6346 == 1) ? 0x1 : 0x0)))
  t221 = concat(extract<63:8>(v8592), 0x0)
  t222 = concat(0x0, ((v5929 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((v5929 == 1) ? 0x1 : 0x0) & ((v5855 == 1) ? 0x1 : 0x0)))
  t224 = concat(0x0, ((((v5929 == 1) ? 0x1 : 0x0) & ((v5855 == 1) ? 0x1 : 0x0)) & ((v5781 == 1) ? 0x1 : 0x0)))
  t225 = zext<?>(v8667)
  t226 = (v9745 - v9729)
  t227 = (v9765 + v9763)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2247)
  t285 = extract<55:48>(v2247)
  t286 = extract<47:40>(v2247)
  t287 = extract<39:32>(v2247)
  t288 = extract<31:24>(v2247)
  t289 = extract<23:16>(v2247)
  t290 = extract<15:8>(v2247)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v3134)
  t313 = extract<55:48>(v3134)
  t314 = extract<47:40>(v3134)
  t315 = extract<39:32>(v3134)
  t316 = extract<31:24>(v3134)
  t317 = extract<23:16>(v3134)
  t318 = extract<15:8>(v3134)
  t319 = extract<63:56>(v3147)
  t320 = extract<55:48>(v3147)
  t321 = extract<47:40>(v3147)
  t322 = extract<39:32>(v3147)
  t323 = extract<31:24>(v3147)
  t324 = extract<23:16>(v3147)
  t325 = extract<15:8>(v3147)
  t326 = extract<63:56>(v3160)
  t327 = extract<55:48>(v3160)
  t328 = extract<47:40>(v3160)
  t329 = extract<39:32>(v3160)
  t330 = extract<31:24>(v3160)
  t331 = extract<23:16>(v3160)
  t332 = extract<15:8>(v3160)
  t333 = extract<63:56>(v3186)
  t334 = extract<55:48>(v3186)
  t335 = extract<47:40>(v3186)
  t336 = extract<39:32>(v3186)
  t337 = extract<31:24>(v3186)
  t338 = extract<23:16>(v3186)
  t339 = extract<15:8>(v3186)
  t340 = extract<63:56>(v3199)
  t341 = extract<55:48>(v3199)
  t342 = extract<47:40>(v3199)
  t343 = extract<39:32>(v3199)
  t344 = extract<31:24>(v3199)
  t345 = extract<23:16>(v3199)
  t346 = extract<15:8>(v3199)
  t347 = extract<63:56>(v3212)
  t348 = extract<55:48>(v3212)
  t349 = extract<47:40>(v3212)
  t350 = extract<39:32>(v3212)
  t351 = extract<31:24>(v3212)
  t352 = extract<23:16>(v3212)
  t353 = extract<15:8>(v3212)
  t354 = extract<63:56>(v3225)
  t355 = extract<55:48>(v3225)
  t356 = extract<47:40>(v3225)
  t357 = extract<39:32>(v3225)
  t358 = extract<31:24>(v3225)
  t359 = extract<23:16>(v3225)
  t360 = extract<15:8>(v3225)
  t361 = extract<63:56>(v3238)
  t362 = extract<55:48>(v3238)
  t363 = extract<47:40>(v3238)
  t364 = extract<39:32>(v3238)
  t365 = extract<31:24>(v3238)
  t366 = extract<23:16>(v3238)
  t367 = extract<15:8>(v3238)
  t368 = extract<63:56>(v3290)
  t369 = extract<55:48>(v3290)
  t370 = extract<47:40>(v3290)
  t371 = extract<39:32>(v3290)
  t372 = extract<31:24>(v3290)
  t373 = extract<23:16>(v3290)
  t374 = extract<15:8>(v3290)
  t375 = (v5766 - v5773)
  t376 = ((v5781 == 1) ? 0x1 : 0x0)
  t377 = (v5840 - v5847)
  t378 = ((v5855 == 1) ? 0x1 : 0x0)
  t379 = (v5914 - v5921)
  t380 = ((v5929 == 1) ? 0x1 : 0x0)
  t381 = ((((v5855 == 1) ? 0x1 : 0x0) & ((v5781 == 1) ? 0x1 : 0x0)) & ((v5929 == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v6046)
  t383 = (v6239 - v6246)
  t384 = (v6331 - v6338)
  t385 = ((v6346 == 1) ? 0x1 : 0x0)
  t386 = extract<31:0>(v6265)
  t387 = (v6458 - v6465)
  t388 = extract<31:0>(v6482)
  t389 = ((v6480 == 1) ? 0x1 : 0x0)
  t390 = extract<63:56>(v6564)
  t391 = extract<55:48>(v6564)
  t392 = extract<47:40>(v6564)
  t393 = extract<39:32>(v6564)
  t394 = extract<31:24>(v6564)
  t395 = extract<23:16>(v6564)
  t396 = extract<15:8>(v6564)
  t397 = (v7258 - v7265)
  t398 = (extract<31:0>(v7288) & extract<31:0>(v7188))
  t399 = extract<63:56>(v7451)
  t400 = extract<55:48>(v7451)
  t401 = extract<47:40>(v7451)
  t402 = extract<39:32>(v7451)
  t403 = extract<31:24>(v7451)
  t404 = extract<23:16>(v7451)
  t405 = extract<15:8>(v7451)
  t406 = extract<31:0>(v7474)
  t407 = (v7484 & 0x1ffffff)
  t408 = extract<31:0>(v7543)
  t409 = -(v7508)
  t410 = (v7550 + extract<31:0>(v7576))
  t411 = (v7595 & 0x1ffffff)
  t412 = (v7595 - v7553)
  t413 = (v7614 - extract<31:0>(v7593))
  t414 = (0x1ffffff & v7623)
  t415 = extract<31:0>(v7656)
  t416 = -(v7606)
  t417 = (extract<31:0>(v7543) + extract<31:0>(v7576))
  t418 = (v7697 & 0x1ffffff)
  t419 = (extract<31:0>(v7720) & extract<31:0>(v7576))
  t420 = (v7722 | extract<31:0>(v7695))
  t421 = (v7632 - v7606)
  t422 = (v7553 + extract<31:0>(v7593))
  t423 = -(v7755)
  t424 = (v7764 & 0x1ffffff)
  t425 = (extract<31:0>(v7787) & extract<31:0>(v7593))
  t426 = (v7789 | extract<31:0>(v7753))
  t427 = (v7797 + v7672)
  t428 = (v7814 + v7730)
  t429 = (v7823 - v7805)
  t430 = extract<63:56>(v8040)
  t431 = extract<55:48>(v8040)
  t432 = extract<47:40>(v8040)
  t433 = extract<39:32>(v8040)
  t434 = extract<31:24>(v8040)
  t435 = extract<23:16>(v8040)
  t436 = extract<15:8>(v8040)
  t437 = extract<63:56>(v8207)
  t438 = extract<55:48>(v8207)
  t439 = extract<47:40>(v8207)
  t440 = extract<39:32>(v8207)
  t441 = extract<31:24>(v8207)
  t442 = extract<23:16>(v8207)
  t443 = extract<15:8>(v8207)
  t444 = extract<63:56>(v8335)
  t445 = extract<55:48>(v8335)
  t446 = extract<47:40>(v8335)
  t447 = extract<39:32>(v8335)
  t448 = extract<31:24>(v8335)
  t449 = extract<23:16>(v8335)
  t450 = extract<15:8>(v8335)
  t451 = extract<63:56>(v8418)
  t452 = extract<55:48>(v8418)
  t453 = extract<47:40>(v8418)
  t454 = extract<39:32>(v8418)
  t455 = extract<31:24>(v8418)
  t456 = extract<23:16>(v8418)
  t457 = extract<15:8>(v8418)
  t458 = ((((v5929 == 1) ? 0x1 : 0x0) & ((v5855 == 1) ? 0x1 : 0x0)) & ((v5781 == 1) ? 0x1 : 0x0))
  t459 = zext<?>(v8666)
  t460 = extract<63:56>(v9054)
  t461 = extract<55:48>(v9054)
  t462 = extract<47:40>(v9054)
  t463 = extract<39:32>(v9054)
  t464 = extract<31:24>(v9054)
  t465 = extract<23:16>(v9054)
  t466 = extract<15:8>(v9054)
  t467 = extract<63:56>(v9067)
  t468 = extract<55:48>(v9067)
  t469 = extract<47:40>(v9067)
  t470 = extract<39:32>(v9067)
  t471 = extract<31:24>(v9067)
  t472 = extract<23:16>(v9067)
  t473 = extract<15:8>(v9067)
  t474 = extract<63:56>(v9093)
  t475 = extract<55:48>(v9093)
  t476 = extract<47:40>(v9093)
  t477 = extract<39:32>(v9093)
  t478 = extract<31:24>(v9093)
  t479 = extract<23:16>(v9093)
  t480 = extract<15:8>(v9093)
  t481 = extract<63:56>(v8185)
  t482 = extract<55:48>(v8185)
  t483 = extract<47:40>(v8185)
  t484 = extract<39:32>(v8185)
  t485 = extract<31:24>(v8185)
  t486 = extract<23:16>(v8185)
  t487 = extract<15:8>(v8185)
  t488 = extract<63:56>(v9117)
  t489 = extract<55:48>(v9117)
  t490 = extract<47:40>(v9117)
  t491 = extract<39:32>(v9117)
  t492 = extract<31:24>(v9117)
  t493 = extract<23:16>(v9117)
  t494 = extract<15:8>(v9117)
  t495 = extract<63:56>(v9130)
  t496 = extract<55:48>(v9130)
  t497 = extract<47:40>(v9130)
  t498 = extract<39:32>(v9130)
  t499 = extract<31:24>(v9130)
  t500 = extract<23:16>(v9130)
  t501 = extract<15:8>(v9130)
  t502 = extract<63:56>(v8477)
  t503 = extract<55:48>(v8477)
  t504 = extract<47:40>(v8477)
  t505 = extract<39:32>(v8477)
  t506 = extract<31:24>(v8477)
  t507 = extract<23:16>(v8477)
  t508 = extract<15:8>(v8477)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801cb4ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18158ef24: mov rbp, rsp
    rbp = v2770;

    // 0x18158ef2e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18158ef4f: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18158efad: mov rax, rbx
    rax = v2916;

    // 0x18158efc0: imul rdx, rdi
    rdx = v2936;

    // 0x18158efd7: mov rax, rbx
    rax = v2916;

    // 0x18158efea: imul rdx, rdi
    rdx = v2985;

    // 0x18158f001: mov rax, rbx
    rax = v2916;

    // 0x18158f033: imul rax, r9
    rax = v3068;

    // 0x18158f043: imul rdx, rdi
    rdx = v3034;

    // 0x18158f04a: mov r9, r11
    r9 = v2824;

    // 0x18158f050: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18158f05b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18158f064: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18158f06d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18158f08b: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18158f09a: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18158f0a6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18158f0b5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18158f0c4: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18158f0f1: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18158f100: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18158f178: mov r11, rbx
    r11 = v2916;

    // 0x18158f192: mov r12, r11
    r12 = v3392;

    // 0x18158f195: imul r12, rdi
    r12 = v3411;

    // 0x18158f1de: mov r14, rbx
    r14 = v2916;

    // 0x18158f1fc: imul r12, rdi
    r12 = v3527;

    // 0x18158f273: mov rsi, rdx
    rsi = v3199;

    // 0x18158f276: mov rdx, r9
    rdx = v3111;

    // 0x18158f279: sub rsi, r9
    rsi = t1;

    // 0x18158f27c: add rsi, r13
    rsi = t2;

    // 0x18158f27f: sub rsi, rcx
    rsi = t3;

    // 0x18158f28c: add r8, rsi
    r8 = t4;

    // 0x18158f28f: imul r8, rdi
    r8 = v3683;

    // 0x18158f296: sub rbx, r8
    rbx = t5;

    // 0x18158f2a3: add r9, rbx
    r9 = t6;

    // 0x18158f2a6: mov rdi, rdx
    rdi = v3655;

    // 0x18158f2b0: add rcx, r8
    rcx = t7;

    // 0x18158f2b3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2873;

    // 0x18158f2bb: add rcx, r9
    rcx = v3742;

    // 0x18158f2d9: mov rbx, rax
    rbx = v3373;

    // 0x18158f2f3: mov r9, r12
    r9 = v3766;

    // 0x18158f2f6: xor r9, r8
    r9 = v3798;

    // 0x18158f2fd: mov rcx, r9
    rcx = v3809;

    // 0x18158f304: mov rdi, r9
    rdi = v3809;

    // 0x18158f31b: mov r14, r12
    r14 = v3766;

    // 0x18158f31e: xor r14, r10
    r14 = v3845;

    // 0x18158f325: mov rcx, r14
    rcx = v3856;

    // 0x18158f32c: mov r9, r14
    r9 = v3856;

    // 0x18158f34e: mov r10, r12
    r10 = v3766;

    // 0x18158f351: xor r10, r8
    r10 = v3907;

    // 0x18158f358: mov rcx, r10
    rcx = v3918;

    // 0x18158f35f: mov r14, r10
    r14 = v3918;

    // 0x18158f39a: mov r10, r12
    r10 = v3766;

    // 0x18158f39d: xor r10, r9
    r10 = v3990;

    // 0x18158f3a4: mov rcx, r10
    rcx = v4001;

    // 0x18158f3ab: mov r14, r10
    r14 = v4001;

    // 0x18158f3d2: mov rax, r12
    rax = v3766;

    // 0x18158f3d5: mov rdi, r12
    rdi = v3766;

    // 0x18158f3dc: mov r9, r12
    r9 = v3766;

    // 0x18158f498: imul rsi, rcx
    rsi = v3790;

    // 0x18158f4ac: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2903;

    // 0x18158f4b3: imul rcx, r10
    rcx = v4374;

    // 0x18158f4f7: mov r11, qword ptr [rbp - 0x38]
    r11 = v3655;

    // 0x18158f512: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2916;

    // 0x18158f516: mov rax, rbx
    rax = v4496;

    // 0x18158f529: mov rax, qword ptr [rbp - 0x60]
    rax = v2843;

    // 0x18158f52d: or rax, rdx
    rax = v3750;

    // 0x18158f530: mov r9, rdx
    r9 = v3750;

    // 0x18158f53a: add rsi, rcx
    rsi = v4533;

    // 0x18158f562: mov rcx, rbx
    rcx = v4496;

    // 0x18158f589: sub rcx, rdx
    rcx = v4631;

    // 0x18158f59c: add r13, rdx
    r13 = v4657;

    // 0x18158f59f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2811;

    // 0x18158f5aa: add r13, rsi
    r13 = v4665;

    // 0x18158f5cd: add r8, rcx
    r8 = v4713;

    // 0x18158f5ee: mov rsi, r15
    rsi = v2792;

    // 0x18158f601: imul r15, r10
    r15 = v4770;

    // 0x18158f608: mov rcx, rbx
    rcx = v4496;

    // 0x18158f62c: mov r13, rsi
    r13 = v4758;

    // 0x18158f632: sub rcx, rdx
    rcx = v4825;

    // 0x18158f645: mov r9, r11
    r9 = v4458;

    // 0x18158f648: add r15, rdx
    r15 = v4851;

    // 0x18158f64f: add r15, rsi
    r15 = v4861;

    // 0x18158f659: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3622;

    // 0x18158f663: imul r14, r10
    r14 = v4894;

    // 0x18158f667: mov r11, r10
    r11 = v4382;

    // 0x18158f66a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3238;

    // 0x18158f671: sub rsi, rdx
    rsi = t8;

    // 0x18158f674: sub rsi, r14
    rsi = t9;

    // 0x18158f67e: mov r10, rdi
    r10 = v4673;

    // 0x18158f681: add rsi, r14
    rsi = v4926;

    // 0x18158f698: mov rsi, rbx
    rsi = v4496;

    // 0x18158f6ba: mov r9, rcx
    r9 = v5007;

    // 0x18158f6c7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3766;

    // 0x18158f6ce: mov rdi, r8
    rdi = v5019;

    // 0x18158f6d1: xor rdi, rsi
    rdi = v5017;

    // 0x18158f6d8: mov rcx, rdi
    rcx = v5030;

    // 0x18158f6df: mov rax, rdi
    rax = v5030;

    // 0x18158f6e9: add r9, rdx
    r9 = v5015;

    // 0x18158f704: mov rsi, r8
    rsi = v5019;

    // 0x18158f707: mov r9, r8
    r9 = v5019;

    // 0x18158f70a: xor rsi, rdx
    rsi = v5089;

    // 0x18158f711: mov rcx, rsi
    rcx = v5102;

    // 0x18158f718: mov rdi, rsi
    rdi = v5102;

    // 0x18158f725: mov r8, rdi
    r8 = v5131;

    // 0x18158f732: mov rdi, r9
    rdi = v5093;

    // 0x18158f735: xor rdi, rsi
    rdi = v5140;

    // 0x18158f73c: mov rcx, rdi
    rcx = v5151;

    // 0x18158f743: mov rbx, rdi
    rbx = v5151;

    // 0x18158f758: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4721;

    // 0x18158f760: add rcx, qword ptr [rbp - 0x28]
    rcx = v4468;

    // 0x18158f77a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3051;

    // 0x18158f77e: imul rdx, rcx
    rdx = v5224;

    // 0x18158f793: imul r14, rcx
    r14 = v5249;

    // 0x18158f7b1: mov r12, rcx
    r12 = v5283;

    // 0x18158f7d6: mov r8, rdx
    r8 = v5337;

    // 0x18158f7ea: mov rsi, r9
    rsi = v5093;

    // 0x18158f7ed: xor rsi, rdx
    rsi = v5352;

    // 0x18158f7f4: mov rcx, rsi
    rcx = v5363;

    // 0x18158f7fb: mov rdi, rsi
    rdi = v5363;

    // 0x18158f838: xor r9, rdx
    r9 = v5446;

    // 0x18158f83f: mov rcx, r9
    rcx = v5455;

    // 0x18158f846: mov rdi, r9
    rdi = v5455;

    // 0x18158f894: mov r8, qword ptr [rbp - 0x58]
    r8 = v3199;

    // 0x18158f898: mov rdi, r8
    rdi = v5568;

    // 0x18158f89b: xor rdi, rsi
    rdi = t10;

    // 0x18158f89e: imul rdi, rsi
    rdi = t11;

    // 0x18158f8a2: mov rcx, rdi
    rcx = v5579;

    // 0x18158f8a5: shr rcx, 0x3c
    rcx = t12;

    // 0x18158f8a9: mov rax, rdi
    rax = v5579;

    // 0x18158f8ac: shr rax, 0x20
    rax = t13;

    // 0x18158f8b0: shr rax, cl
    rax = t14;

    // 0x18158f8b3: xor rax, rdi
    rax = t15;

    // 0x18158f8b6: imul rax, rsi
    rax = t16;

    // 0x18158f8c4: mov rdi, r8
    rdi = v5568;

    // 0x18158f8c7: xor rdi, rsi
    rdi = t17;

    // 0x18158f8ca: imul rdi, rsi
    rdi = t18;

    // 0x18158f8ce: mov rcx, rdi
    rcx = v5630;

    // 0x18158f8d1: shr rcx, 0x3c
    rcx = t19;

    // 0x18158f8d5: mov rbx, rdi
    rbx = v5630;

    // 0x18158f8d8: shr rbx, 0x20
    rbx = t20;

    // 0x18158f8dc: shr rbx, cl
    rbx = t21;

    // 0x18158f8df: xor rbx, rdi
    rbx = t22;

    // 0x18158f8e2: imul rbx, rsi
    rbx = t23;

    // 0x18158f8fb: mov r10, qword ptr [rbp - 0x30]
    r10 = v2873;

    // 0x18158f90c: mov rdx, r14
    rdx = v5251;

    // 0x18158f90f: sub rdx, r12
    rdx = v5727;

    // 0x18158f91f: mov r11, rdx
    r11 = v5729;

    // 0x18158f930: xor rbx, rax
    rbx = t24;

    // 0x18158f940: sete r12b
    r12 = t25;

    // 0x18158f952: mov rsi, r8
    rsi = v5568;

    // 0x18158f955: xor rsi, rdx
    rsi = t26;

    // 0x18158f958: imul rsi, rdx
    rsi = t27;

    // 0x18158f95c: mov rcx, rsi
    rcx = v5800;

    // 0x18158f95f: shr rcx, 0x3c
    rcx = t28;

    // 0x18158f963: mov rbx, rsi
    rbx = v5800;

    // 0x18158f966: shr rbx, 0x20
    rbx = t29;

    // 0x18158f96a: shr rbx, cl
    rbx = t30;

    // 0x18158f96d: xor rbx, rsi
    rbx = t31;

    // 0x18158f970: imul rbx, rdx
    rbx = t32;

    // 0x18158f974: xor rbx, rax
    rbx = t33;

    // 0x18158f984: sete r9b
    r9 = t34;

    // 0x18158f996: mov rsi, r8
    rsi = v5568;

    // 0x18158f999: xor rsi, rdx
    rsi = t35;

    // 0x18158f99c: imul rsi, rdx
    rsi = t36;

    // 0x18158f9a0: mov rcx, rsi
    rcx = v5874;

    // 0x18158f9a3: shr rcx, 0x3c
    rcx = t37;

    // 0x18158f9a7: mov rbx, rsi
    rbx = v5874;

    // 0x18158f9aa: shr rbx, 0x20
    rbx = t38;

    // 0x18158f9ae: shr rbx, cl
    rbx = t39;

    // 0x18158f9b1: xor rbx, rsi
    rbx = t40;

    // 0x18158f9b4: imul rbx, rdx
    rbx = t41;

    // 0x18158f9b8: xor rbx, rax
    rbx = t42;

    // 0x18158f9c8: sete dil
    rdi = t43;

    // 0x18158f9da: mov rsi, r8
    rsi = v5568;

    // 0x18158f9dd: xor rsi, rdx
    rsi = t44;

    // 0x18158f9e0: imul rsi, rdx
    rsi = t45;

    // 0x18158f9e4: mov rcx, rsi
    rcx = v5948;

    // 0x18158f9e7: shr rcx, 0x3c
    rcx = t46;

    // 0x18158f9eb: mov rbx, rsi
    rbx = v5948;

    // 0x18158f9ee: shr rbx, 0x20
    rbx = t47;

    // 0x18158f9f2: shr rbx, cl
    rbx = t48;

    // 0x18158f9f5: xor rbx, rsi
    rbx = t49;

    // 0x18158f9f8: imul rbx, rdx
    rbx = t50;

    // 0x18158f9fc: xor rbx, rax
    rbx = t51;

    // 0x18158fa06: add rbx, r11
    rbx = t52;

    // 0x18158fa09: sub rbx, r15
    rbx = v6006;

    // 0x18158fa16: add r14, rbx
    r14 = t53;

    // 0x18158fa19: and r9b, r12b
    r9 = t54;

    // 0x18158fa1c: and r9b, dil
    r9 = t55;

    // 0x18158fa1f: movzx eax, r9b
    rax = t56;

    // 0x18158fa3c: mov rax, r11
    rax = v5747;

    // 0x18158fa3f: sub rax, rcx
    rax = v6085;

    // 0x18158fa59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3238;

    // 0x18158fa60: mov rax, rdx
    rax = v6107;

    // 0x18158fa63: xor rax, r12
    rax = t57;

    // 0x18158fa66: imul rax, r12
    rax = t58;

    // 0x18158fa6a: mov rcx, rax
    rcx = v6118;

    // 0x18158fa6d: shr rcx, 0x3c
    rcx = t59;

    // 0x18158fa71: mov rbx, rax
    rbx = v6118;

    // 0x18158fa74: shr rbx, 0x20
    rbx = t60;

    // 0x18158fa78: shr rbx, cl
    rbx = t61;

    // 0x18158fa7b: xor rbx, rax
    rbx = t62;

    // 0x18158fa88: mov rax, rdx
    rax = v6107;

    // 0x18158fa8b: mov r10, rdx
    r10 = v6107;

    // 0x18158fa8e: xor rax, rsi
    rax = t63;

    // 0x18158fa91: imul rax, rsi
    rax = t64;

    // 0x18158fa95: mov rcx, rax
    rcx = v6167;

    // 0x18158fa98: shr rcx, 0x3c
    rcx = t65;

    // 0x18158fa9c: mov rdx, rax
    rdx = v6167;

    // 0x18158fa9f: shr rdx, 0x20
    rdx = t66;

    // 0x18158faa3: shr rdx, cl
    rdx = t67;

    // 0x18158faa6: imul rbx, r12
    rbx = t68;

    // 0x18158faaa: xor rdx, rax
    rdx = t69;

    // 0x18158faad: imul rdx, rsi
    rdx = t70;

    // 0x18158fab4: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2811;

    // 0x18158facc: xor rbx, rdx
    rbx = t71;

    // 0x18158fade: sete cl
    rcx = t72;

    // 0x18158fae1: mov r9, rcx
    r9 = v6263;

    // 0x18158faf5: mov rsi, r10
    rsi = v6158;

    // 0x18158faf8: mov r12, r10
    r12 = v6158;

    // 0x18158fafb: xor rsi, rax
    rsi = t73;

    // 0x18158fafe: imul rsi, rax
    rsi = t74;

    // 0x18158fb02: mov rcx, rsi
    rcx = v6291;

    // 0x18158fb05: shr rcx, 0x3c
    rcx = t75;

    // 0x18158fb09: mov rbx, rsi
    rbx = v6291;

    // 0x18158fb0c: shr rbx, 0x20
    rbx = t76;

    // 0x18158fb10: shr rbx, cl
    rbx = t77;

    // 0x18158fb13: xor rbx, rsi
    rbx = t78;

    // 0x18158fb16: imul rbx, rax
    rbx = t79;

    // 0x18158fb1a: xor rbx, rdx
    rbx = t80;

    // 0x18158fb2a: mov rax, qword ptr [rbp - 0x70]
    rax = v4988;

    // 0x18158fb2e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4468;

    // 0x18158fb3c: sete r10b
    r10 = t81;

    // 0x18158fb4e: mov rsi, r12
    rsi = v6282;

    // 0x18158fb51: mov rax, r12
    rax = v6282;

    // 0x18158fb54: xor rsi, rdi
    rsi = t82;

    // 0x18158fb57: imul rsi, rdi
    rsi = t83;

    // 0x18158fb5b: mov rcx, rsi
    rcx = v6384;

    // 0x18158fb5e: shr rcx, 0x3c
    rcx = t84;

    // 0x18158fb62: mov r12, rsi
    r12 = v6384;

    // 0x18158fb65: shr r12, 0x20
    r12 = t85;

    // 0x18158fb69: shr r12, cl
    r12 = t86;

    // 0x18158fb76: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4541;

    // 0x18158fb7a: mov r13, qword ptr [rbp - 0x78]
    r13 = v4579;

    // 0x18158fb82: xor r12, rsi
    r12 = t87;

    // 0x18158fb85: imul r12, rdi
    r12 = t88;

    // 0x18158fb89: mov ebx, r9d
    rbx = t89;

    // 0x18158fb8c: and bl, r10b
    rbx = t90;

    // 0x18158fb8f: and bl, r11b
    rbx = t91;

    // 0x18158fb92: xor r12, rdx
    r12 = t92;

    // 0x18158fba4: sete cl
    rcx = t93;

    // 0x18158fba7: mov r9d, ecx
    r9 = t94;

    // 0x18158fbba: mov rsi, rax
    rsi = v6375;

    // 0x18158fbbd: mov r13, rax
    r13 = v6375;

    // 0x18158fbc0: xor rsi, rdi
    rsi = t95;

    // 0x18158fbc3: imul rsi, rdi
    rsi = t96;

    // 0x18158fbc7: mov rcx, rsi
    rcx = v6507;

    // 0x18158fbca: shr rcx, 0x3c
    rcx = t97;

    // 0x18158fbce: mov r11, rsi
    r11 = v6507;

    // 0x18158fbd1: shr r11, 0x20
    r11 = t98;

    // 0x18158fbd5: shr r11, cl
    r11 = t99;

    // 0x18158fbe2: mov r10, qword ptr [rbp - 0x18]
    r10 = v4679;

    // 0x18158fbe6: mov r12, qword ptr [rbp - 0x10]
    r12 = v5201;

    // 0x18158fbee: xor r11, rsi
    r11 = t100;

    // 0x18158fbf1: imul r11, rdi
    r11 = t101;

    // 0x18158fbf5: xor r11, rdx
    r11 = t102;

    // 0x18158fbfc: mov rax, qword ptr [rbp - 0x100]
    rax = v5747;

    // 0x18158fc03: add rax, r11
    rax = t103;

    // 0x18158fc06: sub rax, r15
    rax = v6584;

    // 0x18158fc09: sub rax, r14
    rax = v6592;

    // 0x18158fc0c: sub rax, r8
    rax = v6600;

    // 0x18158fc0f: mov rcx, rax
    rcx = v6608;

    // 0x18158fc1c: add rax, rcx
    rax = t104;

    // 0x18158fc1f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5234;

    // 0x18158fc2d: add rcx, qword ptr [rbp - 0x118]
    rcx = v6630;

    // 0x18158fc34: add rcx, qword ptr [rbp - 0x108]
    rcx = v6638;

    // 0x18158fc3b: add rcx, r8
    rcx = v6646;

    // 0x18158fc3e: mov rdx, rcx
    rdx = v6654;

    // 0x18158fc58: mov r8, rdx
    r8 = v6676;

    // 0x18158fc5f: add rcx, rax
    rcx = v6666;

    // 0x18158fc70: mov r11, qword ptr [rbp - 0x90]
    r11 = v4823;

    // 0x18158fcb2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3134;

    // 0x18158fcb6: imul rdx, rdi
    rdx = t105;

    // 0x18158fcba: add rdi, rsi
    rdi = t106;

    // 0x18158fcbd: add rdx, rsi
    rdx = t107;

    // 0x18158fcc0: mov r14, qword ptr [rbp - 0x68]
    r14 = v3051;

    // 0x18158fcc4: imul rcx, r14
    rcx = v6757;

    // 0x18158fcc8: sub rdi, rcx
    rdi = t108;

    // 0x18158fccb: sub rdx, rcx
    rdx = t109;

    // 0x18158fcd1: mov rax, qword ptr [rbp - 0xd8]
    rax = v6050;

    // 0x18158fcd8: or rax, qword ptr [rbp - 0xe0]
    rax = v5749;

    // 0x18158fce3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5672;

    // 0x18158fce7: or rsi, rax
    rsi = v6831;

    // 0x18158fcf2: sub rdx, rdi
    rdx = v6813;

    // 0x18158fcf5: add rcx, rdi
    rcx = v6821;

    // 0x18158fd05: mov rax, r8
    rax = v6687;

    // 0x18158fd08: mov r12, qword ptr [rbp - 0x88]
    r12 = v6222;

    // 0x18158fd0f: or rax, r12
    rax = v6901;

    // 0x18158fd1a: add rsi, rdx
    rsi = v6921;

    // 0x18158fd2a: mov rax, qword ptr [rbp - 0x130]
    rax = v4424;

    // 0x18158fd31: mov rsi, rax
    rsi = v6961;

    // 0x18158fd37: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3427;

    // 0x18158fd48: mov r11, r13
    r11 = v6498;

    // 0x18158fd4b: xor r11, r10
    r11 = t110;

    // 0x18158fd4e: imul r11, r10
    r11 = t111;

    // 0x18158fd52: mov rcx, r11
    rcx = v6992;

    // 0x18158fd55: shr rcx, 0x3c
    rcx = t112;

    // 0x18158fd59: mov r9, r11
    r9 = v6992;

    // 0x18158fd5c: shr r9, 0x20
    r9 = t113;

    // 0x18158fd60: shr r9, cl
    r9 = t114;

    // 0x18158fd6d: mov rbx, r13
    rbx = v6498;

    // 0x18158fd70: xor rbx, r8
    rbx = t115;

    // 0x18158fd73: imul rbx, r8
    rbx = t116;

    // 0x18158fd77: mov rcx, rbx
    rcx = v7032;

    // 0x18158fd7a: shr rcx, 0x3c
    rcx = t117;

    // 0x18158fd7e: mov rdi, rbx
    rdi = v7032;

    // 0x18158fd81: shr rdi, 0x20
    rdi = t118;

    // 0x18158fd85: shr rdi, cl
    rdi = t119;

    // 0x18158fd88: xor r9, r11
    r9 = t120;

    // 0x18158fd8b: imul r9, r10
    r9 = t121;

    // 0x18158fd8f: xor rdi, rbx
    rdi = t122;

    // 0x18158fd92: imul rdi, r8
    rdi = t123;

    // 0x18158fd96: xor r9, rdi
    r9 = t124;

    // 0x18158fda3: xor r8, r9
    r8 = t125;

    // 0x18158fdb0: mov r10, r13
    r10 = v6498;

    // 0x18158fdb3: xor r10, r9
    r10 = t126;

    // 0x18158fdb6: imul r10, r9
    r10 = t127;

    // 0x18158fdba: mov rcx, r10
    rcx = v7110;

    // 0x18158fdbd: shr rcx, 0x3c
    rcx = t128;

    // 0x18158fdc1: mov r11, r10
    r11 = v7110;

    // 0x18158fdc4: shr r11, 0x20
    r11 = t129;

    // 0x18158fdc8: shr r11, cl
    r11 = t130;

    // 0x18158fdcb: xor r11, r10
    r11 = t131;

    // 0x18158fdce: imul r11, r9
    r11 = t132;

    // 0x18158fdd2: xor r11, rdi
    r11 = t133;

    // 0x18158fddf: xor rcx, r11
    rcx = t134;

    // 0x18158fde2: sub rdx, rsi
    rdx = v6974;

    // 0x18158fde7: or rcx, r8
    rcx = t135;

    // 0x18158fdea: sete bl
    rbx = t136;

    // 0x18158fdf7: mov r9, r13
    r9 = v6498;

    // 0x18158fdfa: xor r9, r8
    r9 = t137;

    // 0x18158fdfd: imul r9, r8
    r9 = t138;

    // 0x18158fe01: mov rcx, r9
    rcx = v7201;

    // 0x18158fe04: shr rcx, 0x3c
    rcx = t139;

    // 0x18158fe08: mov r10, r9
    r10 = v7201;

    // 0x18158fe0b: shr r10, 0x20
    r10 = t140;

    // 0x18158fe0f: shr r10, cl
    r10 = t141;

    // 0x18158fe1c: mov r11, qword ptr [rbp - 0x140]
    r11 = v4940;

    // 0x18158fe23: mov r15, qword ptr [rbp - 0x110]
    r15 = v4873;

    // 0x18158fe2e: xor r10, r9
    r10 = t142;

    // 0x18158fe31: imul r10, r8
    r10 = t143;

    // 0x18158fe35: xor r10, rdi
    r10 = t144;

    // 0x18158fe52: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5059;

    // 0x18158fe5d: sete r15b
    r15 = t145;

    // 0x18158fe61: and r15d, ebx
    r15 = t146;

    // 0x18158fe64: or r15, qword ptr [rbp - 0x148]
    r15 = t147;

    // 0x18158fe6b: imul rdx, r15
    rdx = t148;

    // 0x18158fe6f: add rdx, rsi
    rdx = v7305;

    // 0x18158fe72: sub rcx, rdx
    rcx = t149;

    // 0x18158fe75: imul rcx, r14
    rcx = v7317;

    // 0x18158fe83: mov r8, qword ptr [rbp - 0x80]
    r8 = v3147;

    // 0x18158fe87: imul rsi, r8
    rsi = t150;

    // 0x18158fe95: imul rdi, r8
    rdi = t151;

    // 0x18158fe99: sub r8, rdx
    r8 = t152;

    // 0x18158fe9c: sub r8, rcx
    r8 = t153;

    // 0x18158fe9f: sub rsi, rdx
    rsi = t154;

    // 0x18158fea2: sub rsi, rcx
    rsi = t155;

    // 0x18158fea5: sub rdi, rdx
    rdi = t156;

    // 0x18158fea8: sub rdi, rcx
    rdi = t157;

    // 0x18158feab: add rcx, rdx
    rcx = t158;

    // 0x18158feb3: sub rsi, r8
    rsi = v7367;

    // 0x18158feb6: sub rdi, r8
    rdi = v7383;

    // 0x18158feb9: add rcx, r8
    rcx = v7391;

    // 0x18158fec0: sub rdi, rsi
    rdi = v7411;

    // 0x18158fec3: add rcx, rsi
    rcx = v7419;

    // 0x18158fecb: add rcx, rdi
    rcx = v7439;

    // 0x18158fed2: mov rcx, rax
    rcx = v6961;

    // 0x18158fed7: mov r13, qword ptr [rbp - 0x58]
    r13 = v3199;

    // 0x18158fedb: or esi, r13d
    rsi = t159;

    // 0x18158fede: lea edx, [rax + r13]
    rdx = t160;

    // 0x18158fee2: mov r10d, edx
    r10 = t160;

    // 0x18158fef0: and r10d, eax
    r10 = t161;

    // 0x18158fef5: mov rsi, rcx
    rsi = v7470;

    // 0x18158ff02: mov r8, r13
    r8 = v7474;

    // 0x18158ff05: shr r8, 0x19
    r8 = t162;

    // 0x18158ff09: lea r14d, [rsi + r8]
    r14 = t163;

    // 0x18158ff0d: or esi, r8d
    rsi = t164;

    // 0x18158ff15: seta bl
    rbx = t165;

    // 0x18158ff1d: seta dil
    rdi = t166;

    // 0x18158ff21: add r14d, ebx
    r14 = t167;

    // 0x18158ff24: mov r11d, r14d
    r11 = t167;

    // 0x18158ff27: and r11d, eax
    r11 = t168;

    // 0x18158ff2a: sub r14d, esi
    r14 = t169;

    // 0x18158ff2d: sub r14d, edi
    r14 = t170;

    // 0x18158ff30: and eax, r14d
    rax = t171;

    // 0x18158ff33: shl r14, 0x19
    r14 = t172;

    // 0x18158ff37: or rdx, r14
    rdx = v7640;

    // 0x18158ff3a: mov r10, r13
    r10 = v7474;

    // 0x18158ff3d: shr r10, 0x32
    r10 = t173;

    // 0x18158ff48: or r12d, r10d
    r12 = t174;

    // 0x18158ff51: seta r14b
    r14 = t175;

    // 0x18158ff55: add r8d, ebx
    r8 = t176;

    // 0x18158ff62: sete r9b
    r9 = t177;

    // 0x18158ff66: and r9d, ebx
    r9 = t178;

    // 0x18158ff69: or r9d, r14d
    r9 = t179;

    // 0x18158ff71: seta bl
    rbx = t180;

    // 0x18158ff74: add esi, edi
    rsi = t181;

    // 0x18158ff76: neg esi
    rsi = t182;

    // 0x18158ff81: sete r8b
    r8 = t183;

    // 0x18158ff85: and r8d, edi
    r8 = t184;

    // 0x18158ff88: or r8d, ebx
    r8 = t185;

    // 0x18158ff8b: add r8d, r12d
    r8 = t186;

    // 0x18158ff8e: add ecx, r10d
    rcx = t187;

    // 0x18158ff91: add ecx, r9d
    rcx = t188;

    // 0x18158ff94: sub ecx, r8d
    rcx = t189;

    // 0x18158ffa1: and rsi, rdx
    rsi = t190;

    // 0x18158ffa4: shl rcx, 0x32
    rcx = t191;

    // 0x18158ffa8: or rsi, rcx
    rsi = t192;

    // 0x18158ffab: mov r8, qword ptr [rbp - 0x40]
    r8 = v3427;

    // 0x18158ffaf: and r8, r13
    r8 = t193;

    // 0x18158ffb2: sub r8, rsi
    r8 = t194;

    // 0x18158ffb5: imul r8, r15
    r8 = t195;

    // 0x18158ffb9: add r8, rsi
    r8 = t196;

    // 0x18158ffc6: mov rax, qword ptr [rbp - 0x90]
    rax = v4823;

    // 0x18158ffd0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3655;

    // 0x18158ffd4: sub rdx, r8
    rdx = t197;

    // 0x18158ffd7: add rdx, rcx
    rdx = t198;

    // 0x18158ffda: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3290;

    // 0x18158ffe1: sub rsi, r8
    rsi = t199;

    // 0x18158ffe4: mov r10, qword ptr [rbp - 0x68]
    r10 = v3051;

    // 0x18158ffe8: imul rsi, r10
    rsi = v7924;

    // 0x18158ffec: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3160;

    // 0x18158fff3: sub rdi, r8
    rdi = t200;

    // 0x18158fff6: sub rdi, rsi
    rdi = t201;

    // 0x18158fff9: mov rcx, rdi
    rcx = v7948;

    // 0x18158fffc: mov r14, qword ptr [rbp - 0x18]
    r14 = v6851;

    // 0x181590004: sub rdx, rsi
    rdx = t202;

    // 0x181590007: mov r9, rsi
    r9 = v7934;

    // 0x18159000a: sub rdx, rcx
    rdx = v7964;

    // 0x18159000d: mov rsi, rdx
    rsi = v7974;

    // 0x18159001a: add rdx, rsi
    rdx = t203;

    // 0x18159001d: lea rsi, [r8 + r9]
    rsi = t204;

    // 0x181590021: add rsi, rcx
    rsi = v7994;

    // 0x181590024: sub rdi, rcx
    rdi = v7948;

    // 0x181590027: mov r11, qword ptr [rbp - 0x88]
    r11 = v6222;

    // 0x181590032: add rsi, rdx
    rsi = v7996;

    // 0x181590035: sub rdi, rdx
    rdi = v8004;

    // 0x181590038: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6676;

    // 0x181590040: add rdi, rsi
    rdi = v8018;

    // 0x181590057: mov rdi, rax
    rdi = v7895;

    // 0x181590067: mov rdx, r12
    rdx = v8072;

    // 0x18159006a: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3173;

    // 0x181590071: sub rdx, rcx
    rdx = v8080;

    // 0x181590074: mov rax, qword ptr [rbp - 0x48]
    rax = v6903;

    // 0x18159007c: add rdx, rcx
    rdx = v8082;

    // 0x181590083: mov r9, qword ptr [rbp - 0x50]
    r9 = v6831;

    // 0x181590087: mov rcx, r9
    rcx = v8117;

    // 0x18159008a: mov rsi, r10
    rsi = v7932;

    // 0x18159008d: or rcx, r10
    rcx = v7932;

    // 0x181590090: or rcx, qword ptr [rbp - 0x20]
    rcx = v8123;

    // 0x18159009e: imul r15, r13
    r15 = t205;

    // 0x1815900a2: mov rdx, r13
    rdx = v7474;

    // 0x1815900a5: sub rdx, r8
    rdx = t206;

    // 0x1815900a8: imul rdx, rcx
    rdx = v8145;

    // 0x1815900ac: sub r15, r8
    r15 = t207;

    // 0x1815900af: add r8, rdx
    r8 = t208;

    // 0x1815900b2: sub r15, rdx
    r15 = t209;

    // 0x1815900b9: add r15, r8
    r15 = v8165;

    // 0x1815900c6: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3186;

    // 0x1815900cd: imul r8, rdx
    r8 = t210;

    // 0x1815900d5: mov r10, rax
    r10 = v8092;

    // 0x1815900d8: add r8, rdx
    r8 = v8195;

    // 0x1815900df: mov rax, qword ptr [rbp - 0x128]
    rax = v6352;

    // 0x1815900e6: sub rax, rdx
    rax = t211;

    // 0x1815900e9: imul rax, rsi
    rax = v8228;

    // 0x1815900ed: add rax, rdx
    rax = t212;

    // 0x1815900f0: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3212;

    // 0x1815900f7: sub rsi, rax
    rsi = t213;

    // 0x1815900fe: add rsi, rax
    rsi = v8240;

    // 0x18159010b: mov r14, rdi
    r14 = v8068;

    // 0x181590111: sub rax, rsi
    rax = t214;

    // 0x18159011e: add rdx, rax
    rdx = t215;

    // 0x181590125: lea rax, [rsi + rdx]
    rax = v8262;

    // 0x181590129: neg rsi
    rsi = t216;

    // 0x18159012c: sub rsi, rdx
    rsi = v8305;

    // 0x181590139: add r8, rsi
    r8 = t217;

    // 0x181590140: add r8, rax
    r8 = v8303;

    // 0x181590147: mov rsi, qword ptr [rbp - 0x160]
    rsi = v5324;

    // 0x181590155: mov rax, qword ptr [rbp - 0x60]
    rax = v2843;

    // 0x181590159: or rax, r11
    rax = v8012;

    // 0x18159015c: or rax, rbx
    rax = v8034;

    // 0x18159015f: or rax, r9
    rax = v8117;

    // 0x181590162: or rax, qword ptr [rbp - 0x150]
    rax = v5542;

    // 0x18159016c: mov rdx, rax
    rdx = v8393;

    // 0x181590179: imul rax, rdx
    rax = v8402;

    // 0x18159018a: imul rdx, qword ptr [rbp - 0x190]
    rdx = v3225;

    // 0x181590196: mov rax, qword ptr [rbp - 0x98]
    rax = v3238;

    // 0x18159019d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3766;

    // 0x1815901a4: sub rax, r8
    rax = v8433;

    // 0x1815901a7: imul rax, rcx
    rax = v8437;

    // 0x1815901ab: sub r12, r8
    r12 = v8072;

    // 0x1815901ae: sub r12, rax
    r12 = t218;

    // 0x1815901b1: add rax, r8
    rax = v8445;

    // 0x1815901b8: add r12, rax
    r12 = v8465;

    // 0x1815901c5: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3264;

    // 0x1815901cc: sub rdx, r10
    rdx = v8489;

    // 0x1815901d4: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3251;

    // 0x1815901db: sbb rdi, rsi
    rdi = v8501;

    // 0x1815901ee: mov rax, qword ptr [rbp - 0xd0]
    rax = v2903;

    // 0x181590201: mov r14, r9
    r14 = v8522;

    // 0x181590204: mov r11, qword ptr [rbp - 0x30]
    r11 = v2873;

    // 0x181590210: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5337;

    // 0x181590221: mov ebx, dword ptr [rbp - 0xbc]
    rbx = t219;

    // 0x181590227: and bl, byte ptr [rbp - 1]
    rbx = t220;

    // 0x18159022a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2811;

    // 0x181590238: and bl, cl
    rbx = t221;

    // 0x18159023d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6263;

    // 0x18159024d: mov cl, byte ptr [rbp - 2]
    rcx = t222;

    // 0x181590250: and cl, byte ptr [rbp - 3]
    rcx = t223;

    // 0x181590253: and cl, byte ptr [rbp - 4]
    rcx = t224;

    // 0x181590256: movzx r13d, cl
    r13 = t225;

    // 0x181590260: mov rax, r14
    rax = v8603;

    // 0x181590263: or rax, rbx
    rax = v8632;

    // 0x181590266: or rax, r13
    rax = v8677;

    // 0x181590269: or rax, r9
    rax = v8693;

    // 0x18159026c: mov rcx, rdi
    rcx = v8503;

    // 0x181590276: mov r14, rdx
    r14 = v8714;

    // 0x181590279: add r14, rcx
    r14 = v8709;

    // 0x18159027c: add rax, r10
    rax = v8487;

    // 0x1815902b4: mov rsi, r8
    rsi = v8435;

    // 0x1815902c1: mov rdx, r8
    rdx = v8435;

    // 0x1815902f4: mov rcx, r8
    rcx = v8435;

    // 0x181590321: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v2673;

    // 0x181590328: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6700;

    // 0x18159032f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6925;

    // 0x181590337: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7451;

    // 0x18159033f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8040;

    // 0x18159034d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8098;

    // 0x181590358: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8207;

    // 0x18159036a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8335;

    // 0x181590375: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8418;

    // 0x181590392: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8728;

    // 0x1815903f7: mov rdx, rsi
    rdx = v9253;

    // 0x1815903fa: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3622;

    // 0x181590404: mov r15, qword ptr [rbp - 0x68]
    r15 = v3051;

    // 0x181590408: imul rdx, r15
    rdx = v9271;

    // 0x181590421: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3277;

    // 0x18159043d: sub rdi, rax
    rdi = v9319;

    // 0x18159044b: add rdx, rax
    rdx = v9285;

    // 0x18159044e: sub rsi, rax
    rsi = v9339;

    // 0x181590451: sub rcx, rax
    rcx = v9347;

    // 0x181590454: add rdx, rdi
    rdx = v9355;

    // 0x181590457: sub rsi, rdi
    rsi = v9363;

    // 0x18159045a: sub rcx, rdi
    rcx = v9371;

    // 0x18159045d: mov r12, qword ptr [rbp - 0x88]
    r12 = v6222;

    // 0x181590468: add rdx, rsi
    rdx = v9379;

    // 0x18159046b: sub rcx, rsi
    rcx = v9395;

    // 0x18159046e: mov r14, qword ptr [rbp - 0x10]
    r14 = v6676;

    // 0x181590476: add rcx, rdx
    rcx = v9409;

    // 0x181590483: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3316;

    // 0x18159048a: sub rbx, r8
    rbx = v9443;

    // 0x181590492: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v3303;

    // 0x181590499: sbb r10, r9
    r10 = v9455;

    // 0x18159049c: or r13, qword ptr [rbp - 0xb0]
    r13 = v8677;

    // 0x1815904a3: mov rsi, r13
    rsi = v9465;

    // 0x1815904aa: mov rax, r13
    rax = v9465;

    // 0x1815904b0: or rdx, rsi
    rdx = v9474;

    // 0x1815904b3: mov rsi, rax
    rsi = v9480;

    // 0x1815904b6: add rsi, r8
    rsi = v9441;

    // 0x1815904b9: mov rdi, rdx
    rdi = v9485;

    // 0x1815904d7: sub rcx, r8
    rcx = v9525;

    // 0x1815904e4: sbb r8, r9
    r8 = v9540;

    // 0x1815904e7: sub rcx, rax
    rcx = v9532;

    // 0x1815904ea: sbb r8, rdx
    r8 = v9542;

    // 0x181590507: mov r8, qword ptr [rbp - 0x38]
    r8 = v8603;

    // 0x181590513: add rsi, r9
    rsi = v9592;

    // 0x181590519: mov r8, rbx
    r8 = v9445;

    // 0x18159051c: sub r8, rax
    r8 = v9612;

    // 0x18159051f: mov rax, r10
    rax = v9457;

    // 0x181590522: sbb rax, rdx
    rax = v9622;

    // 0x181590525: sub r8, r9
    r8 = v9614;

    // 0x181590528: sbb rax, rcx
    rax = v9624;

    // 0x18159052b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8632;

    // 0x18159053a: add r8, rsi
    r8 = v9596;

    // 0x18159054e: mov rax, qword ptr [rbp - 0xf0]
    rax = v3329;

    // 0x181590568: add rcx, rax
    rcx = v9696;

    // 0x18159057c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5255;

    // 0x181590586: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5749;

    // 0x181590591: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6564;

    // 0x181590595: sub rcx, rdx
    rcx = t226;

    // 0x181590598: sub rcx, rax
    rcx = v9747;

    // 0x18159059b: mov rdi, rcx
    rdi = v9755;

    // 0x1815905a8: add rcx, rdi
    rcx = t227;

    // 0x1815905b2: add rdx, rax
    rdx = v9775;

    // 0x1815905c6: add rax, rcx
    rax = v9793;

    // 0x1815905d0: mov rdi, r15
    rdi = v9279;

    // 0x1815905dd: imul rdi, rax
    rdi = v9826;

    // 0x1815905f3: sub rdi, rax
    rdi = v9828;

    // 0x181590607: sub rdi, rcx
    rdi = v9846;

    // 0x18159061f: sub rdi, rdx
    rdi = v9868;

    // 0x181590633: sub rdi, rsi
    rdi = v9890;

    // 0x181590636: mov r8, rdi
    r8 = v9912;

    // 0x18159064a: add rax, qword ptr [rbp - 0x1c8]
    rax = v3080;

    // 0x181590651: add rax, rcx
    rax = v9936;

    // 0x181590654: add rax, rdx
    rax = v9944;

    // 0x181590657: add rax, rsi
    rax = v9952;

    // 0x18159065a: add rax, rdi
    rax = v9960;

    // 0x18159066e: mov r12, r11
    r12 = v9026;

    // 0x181590678: pop rbp
    rbp = v2057;

    // 0x1803df7f7: mov rsp, r12
    rsp = v9994;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9041;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9054;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9067;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9080;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9093;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8185;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9117;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9130;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8477;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9431;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9708;

    // 0x1803df807: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t256;
    *(uint8_t*)0x7fff001feec6 = t257;
    *(uint8_t*)0x7fff001feec5 = t258;
    *(uint8_t*)0x7fff001feec4 = t259;
    *(uint8_t*)0x7fff001feec3 = t260;
    *(uint8_t*)0x7fff001feec2 = t261;
    *(uint8_t*)0x7fff001feec1 = t262;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t263;
    *(uint8_t*)0x7fff001feee6 = t264;
    *(uint8_t*)0x7fff001feee5 = t265;
    *(uint8_t*)0x7fff001feee4 = t266;
    *(uint8_t*)0x7fff001feee3 = t267;
    *(uint8_t*)0x7fff001feee2 = t268;
    *(uint8_t*)0x7fff001feee1 = t269;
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
    *(uint8_t*)0x7fff001feeff = t270;
    *(uint8_t*)0x7fff001feefe = t271;
    *(uint8_t*)0x7fff001feefd = t272;
    *(uint8_t*)0x7fff001feefc = t273;
    *(uint8_t*)0x7fff001feefb = t274;
    *(uint8_t*)0x7fff001feefa = t275;
    *(uint8_t*)0x7fff001feef9 = t276;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t277;
    *(uint8_t*)0x7fff001fef0e = t278;
    *(uint8_t*)0x7fff001fef0d = t279;
    *(uint8_t*)0x7fff001fef0c = t280;
    *(uint8_t*)0x7fff001fef0b = t281;
    *(uint8_t*)0x7fff001fef0a = t282;
    *(uint8_t*)0x7fff001fef09 = t283;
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
    *(uint8_t*)0x7fff001fef37 = t284;
    *(uint8_t*)0x7fff001fef36 = t285;
    *(uint8_t*)0x7fff001fef35 = t286;
    *(uint8_t*)0x7fff001fef34 = t287;
    *(uint8_t*)0x7fff001fef33 = t288;
    *(uint8_t*)0x7fff001fef32 = t289;
    *(uint8_t*)0x7fff001fef31 = t290;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef7f = t298;
    *(uint8_t*)0x7fff001fef7e = t299;
    *(uint8_t*)0x7fff001fef7d = t300;
    *(uint8_t*)0x7fff001fef7c = t301;
    *(uint8_t*)0x7fff001fef7b = t302;
    *(uint8_t*)0x7fff001fef7a = t303;
    *(uint8_t*)0x7fff001fef79 = t304;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t305;
    *(uint8_t*)0x7fff001fefbe = t306;
    *(uint8_t*)0x7fff001fefbd = t307;
    *(uint8_t*)0x7fff001fefbc = t308;
    *(uint8_t*)0x7fff001fefbb = t309;
    *(uint8_t*)0x7fff001fefba = t310;
    *(uint8_t*)0x7fff001fefb9 = t311;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f90f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801cb4fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801cb50f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18158ef23: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18158ef42: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc2f93ab968fbc19c;

    // 0x18158ef48: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2811;

    // 0x18158ef63: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1ab2a3badeea2c17;

    // 0x18158ef69: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2843;

    // 0x18158ef79: cmp r15, rax
    *(bytes<0>*)<sym> = 0xebd8d87162756404;

    // 0x18158ef7f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2873;

    // 0x18158ef8f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1ab2a3badeea2c18;

    // 0x18158f01d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3051;

    // 0x18158f03c: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x43;
    *(uint8_t*)0x7fff001fec6e = 0x51;
    *(uint8_t*)0x7fff001fec6d = 0x5e;
    *(uint8_t*)0x7fff001fec6c = 0x78;
    *(uint8_t*)0x7fff001fec6b = 0x59;
    *(uint8_t*)0x7fff001fec6a = 0x6c;
    *(uint8_t*)0x7fff001fec69 = 0xae;
    *(uint64_t*)0x7fff001fec68 = v3080;

    // 0x18158f054: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x5f;
    *(uint8_t*)0x7fff001fed3e = 0x34;
    *(uint8_t*)0x7fff001fed3d = 0x79;
    *(uint8_t*)0x7fff001fed3c = 0x28;
    *(uint8_t*)0x7fff001fed3b = 0xa4;
    *(uint8_t*)0x7fff001fed3a = 0x1b;
    *(uint8_t*)0x7fff001fed39 = 0xf3;
    *(uint64_t*)0x7fff001fed38 = v3121;

    // 0x18158f060: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t312;
    *(uint8_t*)0x7fff001fede6 = t313;
    *(uint8_t*)0x7fff001fede5 = t314;
    *(uint8_t*)0x7fff001fede4 = t315;
    *(uint8_t*)0x7fff001fede3 = t316;
    *(uint8_t*)0x7fff001fede2 = t317;
    *(uint8_t*)0x7fff001fede1 = t318;
    *(uint64_t*)0x7fff001fede0 = v3134;

    // 0x18158f069: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t319;
    *(uint8_t*)0x7fff001fedb6 = t320;
    *(uint8_t*)0x7fff001fedb5 = t321;
    *(uint8_t*)0x7fff001fedb4 = t322;
    *(uint8_t*)0x7fff001fedb3 = t323;
    *(uint8_t*)0x7fff001fedb2 = t324;
    *(uint8_t*)0x7fff001fedb1 = t325;
    *(uint64_t*)0x7fff001fedb0 = v3147;

    // 0x18158f075: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t326;
    *(uint8_t*)0x7fff001fed7e = t327;
    *(uint8_t*)0x7fff001fed7d = t328;
    *(uint8_t*)0x7fff001fed7c = t329;
    *(uint8_t*)0x7fff001fed7b = t330;
    *(uint8_t*)0x7fff001fed7a = t331;
    *(uint8_t*)0x7fff001fed79 = t332;
    *(uint64_t*)0x7fff001fed78 = v3160;

    // 0x18158f084: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3173;

    // 0x18158f093: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t333;
    *(uint8_t*)0x7fff001fecb6 = t334;
    *(uint8_t*)0x7fff001fecb5 = t335;
    *(uint8_t*)0x7fff001fecb4 = t336;
    *(uint8_t*)0x7fff001fecb3 = t337;
    *(uint8_t*)0x7fff001fecb2 = t338;
    *(uint8_t*)0x7fff001fecb1 = t339;
    *(uint64_t*)0x7fff001fecb0 = v3186;

    // 0x18158f0a2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t340;
    *(uint8_t*)0x7fff001fedde = t341;
    *(uint8_t*)0x7fff001feddd = t342;
    *(uint8_t*)0x7fff001feddc = t343;
    *(uint8_t*)0x7fff001feddb = t344;
    *(uint8_t*)0x7fff001fedda = t345;
    *(uint8_t*)0x7fff001fedd9 = t346;
    *(uint64_t*)0x7fff001fedd8 = v3199;

    // 0x18158f0ae: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t347;
    *(uint8_t*)0x7fff001fecae = t348;
    *(uint8_t*)0x7fff001fecad = t349;
    *(uint8_t*)0x7fff001fecac = t350;
    *(uint8_t*)0x7fff001fecab = t351;
    *(uint8_t*)0x7fff001fecaa = t352;
    *(uint8_t*)0x7fff001feca9 = t353;
    *(uint64_t*)0x7fff001feca8 = v3212;

    // 0x18158f0bd: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t354;
    *(uint8_t*)0x7fff001feca6 = t355;
    *(uint8_t*)0x7fff001feca5 = t356;
    *(uint8_t*)0x7fff001feca4 = t357;
    *(uint8_t*)0x7fff001feca3 = t358;
    *(uint8_t*)0x7fff001feca2 = t359;
    *(uint8_t*)0x7fff001feca1 = t360;
    *(uint64_t*)0x7fff001feca0 = v3225;

    // 0x18158f0cc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t361;
    *(uint8_t*)0x7fff001fed9e = t362;
    *(uint8_t*)0x7fff001fed9d = t363;
    *(uint8_t*)0x7fff001fed9c = t364;
    *(uint8_t*)0x7fff001fed9b = t365;
    *(uint8_t*)0x7fff001fed9a = t366;
    *(uint8_t*)0x7fff001fed99 = t367;
    *(uint64_t*)0x7fff001fed98 = v3238;

    // 0x18158f0db: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3251;

    // 0x18158f0ea: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3264;

    // 0x18158f0f9: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3277;

    // 0x18158f108: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t368;
    *(uint8_t*)0x7fff001fecc6 = t369;
    *(uint8_t*)0x7fff001fecc5 = t370;
    *(uint8_t*)0x7fff001fecc4 = t371;
    *(uint8_t*)0x7fff001fecc3 = t372;
    *(uint8_t*)0x7fff001fecc2 = t373;
    *(uint8_t*)0x7fff001fecc1 = t374;
    *(uint64_t*)0x7fff001fecc0 = v3290;

    // 0x18158f117: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3303;

    // 0x18158f126: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3316;

    // 0x18158f135: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3329;

    // 0x18158f18b: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x18158f1a9: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3427;

    // 0x18158f1ad: movdqu xmmword ptr [r12 + r13], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x18158f1cd: mov qword ptr [r14 + r8], r13
    *(uint64_t*)0x7fff001fec50 = v3476;

    // 0x18158f1e1: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2916;

    // 0x18158f1f5: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2903;

    // 0x18158f22a: mov qword ptr [r14 + r8], r12
    *(uint8_t*)0x7fff001fec57 = 0xc5;
    *(uint8_t*)0x7fff001fec56 = 0x23;
    *(uint8_t*)0x7fff001fec55 = 0xe7;
    *(uint8_t*)0x7fff001fec54 = 0x4d;
    *(uint8_t*)0x7fff001fec53 = 0xf4;
    *(uint8_t*)0x7fff001fec52 = 0xd1;
    *(uint64_t*)0x7fff001fec50 = v3577;

    // 0x18158f249: mov word ptr [r14 + rcx], r8w
    *(uint8_t*)0x7fff001fec51 = 0xc3;
    *(uint16_t*)0x7fff001fec50 = 0xc37a;

    // 0x18158f252: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xc5;
    *(uint8_t*)0x7fff001fed4e = 0x23;
    *(uint8_t*)0x7fff001fed4d = 0xe7;
    *(uint8_t*)0x7fff001fed4c = 0x4d;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0xd1;
    *(uint8_t*)0x7fff001fed49 = 0xc3;
    *(uint64_t*)0x7fff001fed48 = v3622;

    // 0x18158f2a9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3655;

    // 0x18158f3ec: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18158f409: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3766;

    // 0x18158f41c: cmp r14d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18158f42d: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18158f441: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18158f491: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4347;

    // 0x18158f4cc: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4424;

    // 0x18158f501: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4468;

    // 0x18158f53d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4541;

    // 0x18158f55e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4579;

    // 0x18158f5ad: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4679;

    // 0x18158f5d0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4721;

    // 0x18158f652: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0xa4;
    *(uint8_t*)0x7fff001fed26 = 0x54;
    *(uint8_t*)0x7fff001fed25 = 0x3c;
    *(uint8_t*)0x7fff001fed24 = 0x9e;
    *(uint8_t*)0x7fff001fed23 = 0x5a;
    *(uint8_t*)0x7fff001fed22 = 0xc6;
    *(uint8_t*)0x7fff001fed21 = 0xfa;
    *(uint64_t*)0x7fff001fed20 = v4873;

    // 0x18158f684: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4940;

    // 0x18158f6af: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4988;

    // 0x18158f6ec: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x77;
    *(uint8_t*)0x7fff001fecfe = 0x38;
    *(uint8_t*)0x7fff001fecfd = 0x1c;
    *(uint8_t*)0x7fff001fecfc = 0x18;
    *(uint8_t*)0x7fff001fecfb = 0x3f;
    *(uint8_t*)0x7fff001fecfa = 0xb8;
    *(uint8_t*)0x7fff001fecf9 = 0x12;
    *(uint64_t*)0x7fff001fecf8 = v5059;

    // 0x18158f764: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5201;

    // 0x18158f782: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xbc;
    *(uint8_t*)0x7fff001fed16 = 0xae;
    *(uint8_t*)0x7fff001fed15 = 0xa1;
    *(uint8_t*)0x7fff001fed14 = 0x89;
    *(uint8_t*)0x7fff001fed13 = 0x26;
    *(uint8_t*)0x7fff001fed12 = 0x94;
    *(uint8_t*)0x7fff001fed11 = 0x59;
    *(uint64_t*)0x7fff001fed10 = v5234;

    // 0x18158f79a: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x6c;
    *(uint8_t*)0x7fff001fecce = 0x2d;
    *(uint8_t*)0x7fff001feccd = 0xd;
    *(uint8_t*)0x7fff001feccc = 0x64;
    *(uint8_t*)0x7fff001feccb = 0x6f;
    *(uint8_t*)0x7fff001fecca = 0x6e;
    *(uint8_t*)0x7fff001fecc9 = 0x3c;
    *(uint64_t*)0x7fff001fecc8 = v5255;

    // 0x18158f7c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2fcd3e08ce3920ef;

    // 0x18158f7cc: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5324;

    // 0x18158f7d9: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5337;

    // 0x18158f81b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd8f8b61b19d8733a;

    // 0x18158f821: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5427;

    // 0x18158f82b: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18158f870: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xafb65252966a7b70;

    // 0x18158f877: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5542;

    // 0x18158f884: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18158f8ec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5672;

    // 0x18158f8f4: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5690;

    // 0x18158f905: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x6c;
    *(uint8_t*)0x7fff001feda6 = 0x2c;
    *(uint8_t*)0x7fff001feda5 = 0x41;
    *(uint8_t*)0x7fff001feda4 = 0x12;
    *(uint8_t*)0x7fff001feda3 = 0xd0;
    *(uint8_t*)0x7fff001feda2 = 0x2c;
    *(uint8_t*)0x7fff001feda1 = 0xcd;
    *(uint64_t*)0x7fff001feda0 = v4823;

    // 0x18158f925: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5749;

    // 0x18158f93d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x18158f944: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t376;
    *(uint8_t*)0x7fff001fee2c = t376;

    // 0x18158f981: cmp rbx, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x18158f988: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = t378;
    *(uint8_t*)0x7fff001fee2d = t378;

    // 0x18158f9c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t379;

    // 0x18158f9cc: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t380;
    *(uint8_t*)0x7fff001fee2e = t380;

    // 0x18158f9ff: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x43;
    *(uint8_t*)0x7fff001fed36 = 0x51;
    *(uint8_t*)0x7fff001fed35 = 0x5e;
    *(uint8_t*)0x7fff001fed34 = 0x76;
    *(uint8_t*)0x7fff001fed33 = 0xd9;
    *(uint8_t*)0x7fff001fed32 = 0x6b;
    *(uint8_t*)0x7fff001fed31 = 0xa6;
    *(uint64_t*)0x7fff001fed30 = v5747;

    // 0x18158fa1f: movzx eax, r9b
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x18158fa26: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6050;

    // 0x18158fa35: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6072;

    // 0x18158fac1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6222;

    // 0x18158fadb: cmp rbx, rax
    *(bytes<0>*)<sym> = t383;

    // 0x18158fae4: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6263;

    // 0x18158fb27: cmp rbx, rax
    *(bytes<0>*)<sym> = t384;

    // 0x18158fb35: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6352;

    // 0x18158fb40: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t385;
    *(uint8_t*)0x7fff001fee2f = t385;

    // 0x18158fb7e: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf1;
    *(uint64_t*)0x7fff001ff030 = v6417;

    // 0x18158fb89: mov ebx, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x18158fba1: cmp r12, rsi
    *(bytes<0>*)<sym> = t387;

    // 0x18158fba7: mov r9d, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x18158fbaa: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t389;
    *(uint32_t*)0x7fff001fed74 = t388;

    // 0x18158fbea: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf1;
    *(uint64_t*)0x7fff001ff028 = v6540;

    // 0x18158fbf8: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v6564;

    // 0x18158fc5b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6676;

    // 0x18158fc62: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xd;
    *(uint8_t*)0x7fff001fee0e = 0xd1;
    *(uint8_t*)0x7fff001fee0d = 0x78;
    *(uint8_t*)0x7fff001fee0c = 0x29;
    *(uint8_t*)0x7fff001fee0b = 0x20;
    *(uint8_t*)0x7fff001fee0a = 0xbf;
    *(uint8_t*)0x7fff001fee09 = 0x73;
    *(uint64_t*)0x7fff001fee08 = v6700;

    // 0x18158fcdf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6831;

    // 0x18158fcea: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6851;

    // 0x18158fd12: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6903;

    // 0x18158fd1d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6925;

    // 0x18158fe2a: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7232;

    // 0x18158fe45: cmp r10, rdi
    *(bytes<0>*)<sym> = t397;

    // 0x18158fe61: and r15d, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x18158fece: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t399;
    *(uint8_t*)0x7fff001fedb6 = t400;
    *(uint8_t*)0x7fff001fedb5 = t401;
    *(uint8_t*)0x7fff001fedb4 = t402;
    *(uint8_t*)0x7fff001fedb3 = t403;
    *(uint8_t*)0x7fff001fedb2 = t404;
    *(uint8_t*)0x7fff001fedb1 = t405;
    *(uint64_t*)0x7fff001fedb0 = v7451;

    // 0x18158fedb: or esi, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x18158fede: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t406;

    // 0x18158fef0: and r10d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x18158ff09: lea r14d, [rsi + r8]
    *(bytes<0>*)<sym> = t408;

    // 0x18158ff0d: or esi, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x18158ff12: cmp edi, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x18158ff1a: cmp edx, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x18158ff21: add r14d, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x18158ff27: and r11d, eax
    *(bytes<0>*)<sym> = t411;

    // 0x18158ff2a: sub r14d, esi
    *(bytes<0>*)<sym> = t412;

    // 0x18158ff2d: sub r14d, edi
    *(bytes<0>*)<sym> = t413;

    // 0x18158ff30: and eax, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x18158ff48: or r12d, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x18158ff4e: cmp r9d, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x18158ff55: add r8d, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x18158ff5b: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t418;

    // 0x18158ff66: and r9d, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x18158ff69: or r9d, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x18158ff6e: cmp eax, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x18158ff74: add esi, edi
    *(bytes<0>*)<sym> = t422;

    // 0x18158ff76: neg esi
    *(bytes<0>*)<sym> = t423;

    // 0x18158ff7b: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t424;

    // 0x18158ff85: and r8d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x18158ff88: or r8d, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x18158ff8b: add r8d, r12d
    *(bytes<0>*)<sym> = t427;

    // 0x18158ff8e: add ecx, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x18158ff91: add ecx, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x18158ff94: sub ecx, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x181590043: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t430;
    *(uint8_t*)0x7fff001fed7e = t431;
    *(uint8_t*)0x7fff001fed7d = t432;
    *(uint8_t*)0x7fff001fed7c = t433;
    *(uint8_t*)0x7fff001fed7b = t434;
    *(uint8_t*)0x7fff001fed7a = t435;
    *(uint8_t*)0x7fff001fed79 = t436;
    *(uint64_t*)0x7fff001fed78 = v8040;

    // 0x18159007f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8098;

    // 0x1815900db: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t437;
    *(uint8_t*)0x7fff001fedde = t438;
    *(uint8_t*)0x7fff001feddd = t439;
    *(uint8_t*)0x7fff001feddc = t440;
    *(uint8_t*)0x7fff001feddb = t441;
    *(uint8_t*)0x7fff001fedda = t442;
    *(uint8_t*)0x7fff001fedd9 = t443;
    *(uint64_t*)0x7fff001fedd8 = v8207;

    // 0x181590143: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t444;
    *(uint8_t*)0x7fff001fee1e = t445;
    *(uint8_t*)0x7fff001fee1d = t446;
    *(uint8_t*)0x7fff001fee1c = t447;
    *(uint8_t*)0x7fff001fee1b = t448;
    *(uint8_t*)0x7fff001fee1a = t449;
    *(uint8_t*)0x7fff001fee19 = t450;
    *(uint64_t*)0x7fff001fee18 = v8335;

    // 0x181590192: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t451;
    *(uint8_t*)0x7fff001fedd6 = t452;
    *(uint8_t*)0x7fff001fedd5 = t453;
    *(uint8_t*)0x7fff001fedd4 = t454;
    *(uint8_t*)0x7fff001fedd3 = t455;
    *(uint8_t*)0x7fff001fedd2 = t456;
    *(uint8_t*)0x7fff001fedd1 = t457;
    *(uint64_t*)0x7fff001fedd0 = v8418;

    // 0x18159021a: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8573;

    // 0x181590221: mov ebx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t388;

    // 0x181590234: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8603;

    // 0x181590246: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8632;

    // 0x181590256: movzx r13d, cl
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x18159027f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8728;

    // 0x1815902d0: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815902d7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x34c869d;

    // 0x181590309: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159031e: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x42b6462;

    // 0x18159032c: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0xd;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x78;
    *(uint8_t*)0x7fff001fee44 = 0x29;
    *(uint8_t*)0x7fff001fee43 = 0x20;
    *(uint8_t*)0x7fff001fee42 = 0xbf;
    *(uint8_t*)0x7fff001fee41 = 0x73;
    *(uint64_t*)0x7fff001fee40 = v9028;

    // 0x181590333: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9041;

    // 0x18159033b: mov qword ptr [r11 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t460;
    *(uint8_t*)0x7fff001feebe = t461;
    *(uint8_t*)0x7fff001feebd = t462;
    *(uint8_t*)0x7fff001feebc = t463;
    *(uint8_t*)0x7fff001feebb = t464;
    *(uint8_t*)0x7fff001feeba = t465;
    *(uint8_t*)0x7fff001feeb9 = t466;
    *(uint64_t*)0x7fff001feeb8 = v9054;

    // 0x181590346: mov qword ptr [r11 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t467;
    *(uint8_t*)0x7fff001feec6 = t468;
    *(uint8_t*)0x7fff001feec5 = t469;
    *(uint8_t*)0x7fff001feec4 = t470;
    *(uint8_t*)0x7fff001feec3 = t471;
    *(uint8_t*)0x7fff001feec2 = t472;
    *(uint8_t*)0x7fff001feec1 = t473;
    *(uint64_t*)0x7fff001feec0 = v9067;

    // 0x181590351: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9080;

    // 0x18159035c: mov qword ptr [r11 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t474;
    *(uint8_t*)0x7fff001feee6 = t475;
    *(uint8_t*)0x7fff001feee5 = t476;
    *(uint8_t*)0x7fff001feee4 = t477;
    *(uint8_t*)0x7fff001feee3 = t478;
    *(uint8_t*)0x7fff001feee2 = t479;
    *(uint8_t*)0x7fff001feee1 = t480;
    *(uint64_t*)0x7fff001feee0 = v9093;

    // 0x181590363: mov qword ptr [r11 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t481;
    *(uint8_t*)0x7fff001feefe = t482;
    *(uint8_t*)0x7fff001feefd = t483;
    *(uint8_t*)0x7fff001feefc = t484;
    *(uint8_t*)0x7fff001feefb = t485;
    *(uint8_t*)0x7fff001feefa = t486;
    *(uint8_t*)0x7fff001feef9 = t487;
    *(uint64_t*)0x7fff001feef8 = v8185;

    // 0x18159036e: mov qword ptr [r11 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t488;
    *(uint8_t*)0x7fff001fef0e = t489;
    *(uint8_t*)0x7fff001fef0d = t490;
    *(uint8_t*)0x7fff001fef0c = t491;
    *(uint8_t*)0x7fff001fef0b = t492;
    *(uint8_t*)0x7fff001fef0a = t493;
    *(uint8_t*)0x7fff001fef09 = t494;
    *(uint64_t*)0x7fff001fef08 = v9117;

    // 0x181590379: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t495;
    *(uint8_t*)0x7fff001fef36 = t496;
    *(uint8_t*)0x7fff001fef35 = t497;
    *(uint8_t*)0x7fff001fef34 = t498;
    *(uint8_t*)0x7fff001fef33 = t499;
    *(uint8_t*)0x7fff001fef32 = t500;
    *(uint8_t*)0x7fff001fef31 = t501;
    *(uint64_t*)0x7fff001fef30 = v9130;

    // 0x181590380: mov qword ptr [r11 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t502;
    *(uint8_t*)0x7fff001fef66 = t503;
    *(uint8_t*)0x7fff001fef65 = t504;
    *(uint8_t*)0x7fff001fef64 = t505;
    *(uint8_t*)0x7fff001fef63 = t506;
    *(uint8_t*)0x7fff001fef62 = t507;
    *(uint8_t*)0x7fff001fef61 = t508;
    *(uint64_t*)0x7fff001fef60 = v8477;

    // 0x181590387: mov qword ptr [r11 + 0x148], r14
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8747;

    // 0x181590396: mov qword ptr [r11 + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9173;

    // 0x1815904bf: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xbd;
    *(uint8_t*)0x7fff001fefb6 = 0x1;
    *(uint8_t*)0x7fff001fefb5 = 0x15;
    *(uint8_t*)0x7fff001fefb4 = 0x8c;
    *(uint8_t*)0x7fff001fefb3 = 0xe3;
    *(uint8_t*)0x7fff001fefb2 = 0xb5;
    *(uint8_t*)0x7fff001fefb1 = 0x8d;
    *(uint64_t*)0x7fff001fefb0 = v9431;

    // 0x181590540: mov qword ptr [r11 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9666;

    // 0x181590547: mov qword ptr [r11 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9658;

    // 0x18159056b: mov qword ptr [r11 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9708;

    // 0x1815905c9: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0xfd;
    *(uint8_t*)0x7fff001fefdd = 0xe2;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0x1e;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0xe9;
    *(uint64_t*)0x7fff001fefd8 = v9805;

    // 0x1803df7fa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1803df7ff;

    // 0x1803df807: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1803df809;

    // 0xbd01158ce3b5a0f9: add byte ptr [rax], al
    *(uint8_t*)0xbd01158ce3b58d0f = 0x6a;
```
