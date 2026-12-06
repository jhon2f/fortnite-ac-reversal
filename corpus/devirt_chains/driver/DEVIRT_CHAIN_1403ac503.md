# Devirtualized pseudocode — chain driver_1403ac503

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac503` |
| seed | `0xb7403eb39a4b3e2d` |
| insns_emulated | `3511` |
| expected_insns | `1051` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25884` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1025 |
| raw mem_writes | 5989 |
| stmts after lifting | 2376 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 767 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25886
```

## CSE common sub-expressions

```
    t1 = (v4980 ^ v4976)
    t2 = (v4982 * v4976)
    t3 = (v4993 >> 0x3c)
    t4 = (v5002 >> 0x20)
    t5 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
    t6 = (v5011 ^ v4989)
    t7 = (v5027 ^ v5025)
    t8 = (v5029 * v5025)
    t9 = (v5040 >> 0x3c)
   t10 = (v5049 >> 0x20)
   t11 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
   t12 = (v5018 * v4976)
   t13 = (v5058 ^ v5036)
   t14 = (v5069 * v5025)
   t15 = (v5076 ^ v5065)
   t16 = (v5089 ^ v5087)
   t17 = (v5093 * v5087)
   t18 = (v5104 >> 0x3c)
   t19 = (v5113 >> 0x20)
   t20 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t21 = (v5129 + v5080)
   t22 = (v5122 ^ v5100)
   t23 = (v5139 * v5087)
   t24 = (v5146 ^ v5065)
   t25 = (v5157 ^ v5150)
   t26 = (v5168 ^ v5166)
   t27 = (v5170 * v5166)
   t28 = (v5181 >> 0x3c)
   t29 = (v5190 >> 0x20)
   t30 = (v5192 >> (zext<64>(extract<7:0>(v5183)) & 0x3f))
   t31 = (v5199 ^ v5177)
   t32 = (v5206 * v5166)
   t33 = (v5213 ^ v5065)
   t34 = (v5224 ^ v5217)
   t35 = (v5226 | v5159)
   t36 = concat(0x0, ((v5255 == 1) ? 0x1 : 0x0))
   t37 = (v5289 ^ v5287)
   t38 = (v5291 * v5287)
   t39 = (v5302 >> 0x3c)
   t40 = (v5311 >> 0x20)
   t41 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
   t42 = (v5320 ^ v5298)
   t43 = (v5340 * v5287)
   t44 = (v5347 ^ v5065)
   t45 = concat(0x0, ((v5373 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5421)
   t47 = (v5131 * v5429)
   t48 = (v5676 - v5661)
   t49 = (v5699 + v5661)
   t50 = (v5796 - v5788)
   t51 = (v5806 + v5798)
   t52 = (v5915 - v5907)
   t53 = (v5925 + v5917)
   t54 = (v5935 + v5907)
   t55 = (v6071 - v5992)
   t56 = (v6094 + v5992)
   t57 = (v6373 - v6365)
   t58 = (v6423 + v6375)
   t59 = (v6453 - v6365)
   t60 = (v6480 + v6472)
   t61 = (v6365 + v2792)
   t62 = (v6506 + v6498)
   t63 = (v6508 + v6516)
   t64 = (v3028 + v3769)
   t65 = (v6631 - v6625)
   t66 = (v6625 + v3749)
   t67 = (v6657 + v6649)
   t68 = (v6659 + v6707)
   t69 = (v6878 - v6872)
   t70 = (v6902 + v6886)
   t71 = (v6994 | v5422)
   t72 = (v7008 | v6570)
   t73 = (v7015 | v6520)
   t74 = (v7022 * v6984)
   t75 = (v7043 + v7029)
   t76 = zext<?>(v7098)
   t77 = zext<?>(v7106)
   t78 = (v7139 + v7131)
   t79 = zext<?>(v7166)
   t80 = zext<?>(v7174)
   t81 = (v7198 >> 0x1d)
   t82 = zext<?>(v7207)
   t83 = zext<?>(v7210)
   t84 = zext<?>(v7218)
   t85 = zext<?>(v7221)
   t86 = concat(0x0, (((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, (((~(v7255) & ~(v7259)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v7263)
   t89 = zext<?>(v7274)
   t90 = zext<?>(v7282)
   t91 = zext<?>(v7291)
   t92 = zext<?>(v7300)
   t93 = (v7292 << 0x1d)
   t94 = (v7322 >> 0x3a)
   t95 = concat(0x0, extract<7:0>(v7324))
   t96 = concat(extract<63:8>(v7211), (((~(v7349) & ~(v7353)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v7357)
   t98 = concat(extract<63:8>(v7358), ((v7371 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7371 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7371 == 1) ? 0x1 : 0x0)) | (((~(v7349) & ~(v7353)) == 1) ? 0x1 : 0x0)))
  t101 = concat(extract<63:8>(v7275), (((~(v7391) & ~(v7395)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v7464)
  t103 = zext<?>(v7473)
  t104 = concat(extract<63:8>(v7474), ((v7487 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, (extract<7:0>(v7324) + (((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7371 == 1) ? 0x1 : 0x0)) | (((~(v7349) & ~(v7353)) == 1) ? 0x1 : 0x0))))
  t106 = concat(0x0, ((((~(v7255) & ~(v7259)) == 1) ? 0x1 : 0x0) & ((v7487 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, (((((~(v7255) & ~(v7259)) == 1) ? 0x1 : 0x0) & ((v7487 == 1) ? 0x1 : 0x0)) | (((~(v7391) & ~(v7395)) == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, ((((((~(v7255) & ~(v7259)) == 1) ? 0x1 : 0x0) & ((v7487 == 1) ? 0x1 : 0x0)) | (((~(v7391) & ~(v7395)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7324)))
  t109 = concat(0x0, ((extract<7:0>(v7324) + (((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7371 == 1) ? 0x1 : 0x0)) | (((~(v7349) & ~(v7353)) == 1) ? 0x1 : 0x0))) - ((((((~(v7255) & ~(v7259)) == 1) ? 0x1 : 0x0) & ((v7487 == 1) ? 0x1 : 0x0)) | (((~(v7391) & ~(v7395)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7324))))
  t110 = (v7537 & v7315)
  t111 = zext<?>(v7547)
  t112 = (v7548 << 0x3a)
  t113 = (v7539 | v7550)
  t114 = (v7131 - v7564)
  t115 = (v7564 + v7072)
  t116 = (v7584 + v7582)
  t117 = (v7566 + v7557)
  t118 = (v7586 + v7604)
  t119 = (v7727 - v7557)
  t120 = (v7737 + v7557)
  t121 = (v7760 - v7762)
  t122 = (v7772 + v7762)
  t123 = -(v7776)
  t124 = (v7794 + v7776)
  t125 = (v7977 * v7979)
  t126 = (v7985 * v7979)
  t127 = (v7991 + v7987)
  t128 = (v7987 - v8001)
  t129 = (v8013 + v8005)
  t130 = (v8005 - v8023)
  t131 = (v8035 + v8027)
  t132 = (v8027 - v8045)
  t133 = (v8057 + v8049)
  t134 = (v8079 + v8071)
  t135 = (v7981 + v7819)
  t136 = (v8093 + v8001)
  t137 = (v8101 + v8023)
  t138 = (v8109 + v8045)
  t139 = (v8125 + v8089)
  t140 = (v8141 + v8133)
  t141 = (v8143 + v7399)
  t142 = (v8325 * v8323)
  t143 = (v8331 >> 0x20)
  t144 = (v8340 >> 0x3c)
  t145 = (v8333 >> (zext<64>(extract<7:0>(v8342)) & 0x3f))
  t146 = (v8349 ^ v8327)
  t147 = (v8358 * v8323)
  t148 = (v8365 ^ v8319)
  t149 = (v8321 << 0x30)
  t150 = (v8376 | v8215)
  t151 = (v8390 * v8369)
  t152 = -(v8392)
  t153 = (v8408 * v8369)
  t154 = (v8414 ^ v8319)
  t155 = (v8416 ^ v8410)
  t156 = (v8430 * v8369)
  t157 = (v8436 - v8432)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2805)
  t243 = extract<55:48>(v2805)
  t244 = extract<47:40>(v2805)
  t245 = extract<39:32>(v2805)
  t246 = extract<31:24>(v2805)
  t247 = extract<23:16>(v2805)
  t248 = extract<15:8>(v2805)
  t249 = extract<63:56>(v2931)
  t250 = extract<55:48>(v2931)
  t251 = extract<47:40>(v2931)
  t252 = extract<39:32>(v2931)
  t253 = extract<31:24>(v2931)
  t254 = extract<23:16>(v2931)
  t255 = extract<15:8>(v2931)
  t256 = extract<63:56>(v2957)
  t257 = extract<55:48>(v2957)
  t258 = extract<47:40>(v2957)
  t259 = extract<39:32>(v2957)
  t260 = extract<31:24>(v2957)
  t261 = extract<23:16>(v2957)
  t262 = extract<15:8>(v2957)
  t263 = extract<63:56>(v2989)
  t264 = extract<55:48>(v2989)
  t265 = extract<47:40>(v2989)
  t266 = extract<39:32>(v2989)
  t267 = extract<31:24>(v2989)
  t268 = extract<23:16>(v2989)
  t269 = extract<15:8>(v2989)
  t270 = extract<63:56>(v3002)
  t271 = extract<55:48>(v3002)
  t272 = extract<47:40>(v3002)
  t273 = extract<39:32>(v3002)
  t274 = extract<31:24>(v3002)
  t275 = extract<23:16>(v3002)
  t276 = extract<15:8>(v3002)
  t277 = extract<63:56>(v3015)
  t278 = extract<55:48>(v3015)
  t279 = extract<47:40>(v3015)
  t280 = extract<39:32>(v3015)
  t281 = extract<31:24>(v3015)
  t282 = extract<23:16>(v3015)
  t283 = extract<15:8>(v3015)
  t284 = extract<63:56>(v3028)
  t285 = extract<55:48>(v3028)
  t286 = extract<47:40>(v3028)
  t287 = extract<39:32>(v3028)
  t288 = extract<31:24>(v3028)
  t289 = extract<23:16>(v3028)
  t290 = extract<15:8>(v3028)
  t291 = extract<63:56>(v2985)
  t292 = extract<55:48>(v2985)
  t293 = extract<47:40>(v2985)
  t294 = extract<39:32>(v2985)
  t295 = extract<31:24>(v2985)
  t296 = extract<23:16>(v2985)
  t297 = extract<15:8>(v2985)
  t298 = extract<63:56>(v2909)
  t299 = extract<55:48>(v2909)
  t300 = extract<47:40>(v2909)
  t301 = extract<39:32>(v2909)
  t302 = extract<31:24>(v2909)
  t303 = extract<23:16>(v2909)
  t304 = extract<15:8>(v2909)
  t305 = extract<63:56>(v2983)
  t306 = extract<55:48>(v2983)
  t307 = extract<47:40>(v2983)
  t308 = extract<39:32>(v2983)
  t309 = extract<31:24>(v2983)
  t310 = extract<23:16>(v2983)
  t311 = extract<15:8>(v2983)
  t312 = extract<63:56>(v2987)
  t313 = extract<55:48>(v2987)
  t314 = extract<47:40>(v2987)
  t315 = extract<39:32>(v2987)
  t316 = extract<31:24>(v2987)
  t317 = extract<23:16>(v2987)
  t318 = extract<15:8>(v2987)
  t319 = extract<63:56>((v3028 + v3769))
  t320 = extract<55:48>((v3028 + v3769))
  t321 = extract<47:40>((v3028 + v3769))
  t322 = extract<39:32>((v3028 + v3769))
  t323 = extract<31:24>((v3028 + v3769))
  t324 = extract<23:16>((v3028 + v3769))
  t325 = extract<15:8>((v3028 + v3769))
  t326 = extract<63:56>(v4033)
  t327 = extract<55:48>(v4033)
  t328 = extract<47:40>(v4033)
  t329 = extract<39:32>(v4033)
  t330 = extract<31:24>(v4033)
  t331 = extract<23:16>(v4033)
  t332 = extract<15:8>(v4033)
  t333 = (v5351 - v5358)
  t334 = (extract<31:0>(v5377) & extract<31:0>(v5285))
  t335 = extract<63:56>(v5422)
  t336 = extract<55:48>(v5422)
  t337 = extract<47:40>(v5422)
  t338 = extract<39:32>(v5422)
  t339 = extract<31:24>(v5421)
  t340 = extract<23:16>(v5421)
  t341 = extract<15:8>(v5421)
  t342 = extract<63:56>(v6522)
  t343 = extract<55:48>(v6522)
  t344 = extract<47:40>(v6522)
  t345 = extract<39:32>(v6522)
  t346 = extract<31:24>(v6522)
  t347 = extract<23:16>(v6522)
  t348 = extract<15:8>(v6522)
  t349 = extract<63:56>(v6724)
  t350 = extract<55:48>(v6724)
  t351 = extract<47:40>(v6724)
  t352 = extract<39:32>(v6724)
  t353 = extract<31:24>(v6724)
  t354 = extract<23:16>(v6724)
  t355 = extract<15:8>(v6724)
  t356 = extract<63:56>(v7051)
  t357 = extract<55:48>(v7051)
  t358 = extract<47:40>(v7051)
  t359 = extract<39:32>(v7051)
  t360 = extract<31:24>(v7051)
  t361 = extract<23:16>(v7051)
  t362 = extract<15:8>(v7051)
  t363 = extract<31:0>(v7096)
  t364 = extract<63:56>(v7149)
  t365 = extract<55:48>(v7149)
  t366 = extract<47:40>(v7149)
  t367 = extract<39:32>(v7149)
  t368 = extract<31:24>(v7149)
  t369 = extract<23:16>(v7149)
  t370 = extract<15:8>(v7149)
  t371 = (extract<31:0>(v7096) & 0x1fffffff)
  t372 = (v7106 & 0x1fffffff)
  t373 = extract<31:0>(v7200)
  t374 = (v7207 & 0x1fffffff)
  t375 = (v7166 - v7174)
  t376 = -(v7174)
  t377 = (v7218 + extract<31:0>(v7244))
  t378 = (v7263 & 0x1fffffff)
  t379 = (v7263 - v7221)
  t380 = (v7282 - extract<31:0>(v7261))
  t381 = (0x1fffffff & v7291)
  t382 = (v7210 - v7274)
  t383 = extract<31:0>(v7244)
  t384 = (v7357 & 0x1fffffff)
  t385 = (v7300 - v7274)
  t386 = extract<63:56>(v7399)
  t387 = extract<55:48>(v7399)
  t388 = extract<47:40>(v7399)
  t389 = extract<39:32>(v7399)
  t390 = extract<31:24>(v7399)
  t391 = extract<23:16>(v7399)
  t392 = extract<15:8>(v7399)
  t393 = extract<63:56>(v7412)
  t394 = extract<55:48>(v7412)
  t395 = extract<47:40>(v7412)
  t396 = extract<39:32>(v7412)
  t397 = extract<31:24>(v7412)
  t398 = extract<23:16>(v7412)
  t399 = extract<15:8>(v7412)
  t400 = extract<63:56>(v6906)
  t401 = extract<55:48>(v6906)
  t402 = extract<47:40>(v6906)
  t403 = extract<39:32>(v6906)
  t404 = extract<31:24>(v6906)
  t405 = extract<23:16>(v6906)
  t406 = extract<15:8>(v6906)
  t407 = extract<63:56>(v7121)
  t408 = extract<55:48>(v7121)
  t409 = extract<47:40>(v7121)
  t410 = extract<39:32>(v7121)
  t411 = extract<31:24>(v7121)
  t412 = extract<23:16>(v7121)
  t413 = extract<15:8>(v7121)
  t414 = extract<63:56>(v7449)
  t415 = extract<55:48>(v7449)
  t416 = extract<47:40>(v7449)
  t417 = extract<39:32>(v7449)
  t418 = extract<31:24>(v7449)
  t419 = extract<23:16>(v7449)
  t420 = extract<15:8>(v7449)
  t421 = (v7221 + extract<31:0>(v7261))
  t422 = -(v7464)
  t423 = (v7473 & 0x1fffffff)
  t424 = ((extract<7:0>(v7324) + (((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7371 == 1) ? 0x1 : 0x0)) | (((~(v7349) & ~(v7353)) == 1) ? 0x1 : 0x0))) - ((((((~(v7255) & ~(v7259)) == 1) ? 0x1 : 0x0) & ((v7487 == 1) ? 0x1 : 0x0)) | (((~(v7391) & ~(v7395)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7324)))
  t425 = zext<?>(v7546)
  t426 = extract<63:56>(v7608)
  t427 = extract<55:48>(v7608)
  t428 = extract<47:40>(v7608)
  t429 = extract<39:32>(v7608)
  t430 = extract<31:24>(v7608)
  t431 = extract<23:16>(v7608)
  t432 = extract<15:8>(v7608)
  t433 = extract<63:56>(v7741)
  t434 = extract<55:48>(v7741)
  t435 = extract<47:40>(v7741)
  t436 = extract<39:32>(v7741)
  t437 = extract<31:24>(v7741)
  t438 = extract<23:16>(v7741)
  t439 = extract<15:8>(v7741)
  t440 = extract<63:56>(v7798)
  t441 = extract<55:48>(v7798)
  t442 = extract<47:40>(v7798)
  t443 = extract<39:32>(v7798)
  t444 = extract<31:24>(v7798)
  t445 = extract<23:16>(v7798)
  t446 = extract<15:8>(v7798)
  t447 = extract<63:56>(v8197)
  t448 = extract<55:48>(v8197)
  t449 = extract<47:40>(v8197)
  t450 = extract<39:32>(v8197)
  t451 = extract<31:24>(v8197)
  t452 = extract<23:16>(v8197)
  t453 = extract<15:8>(v8197)
  t454 = extract<63:56>(v8205)
  t455 = extract<55:48>(v8205)
  t456 = extract<47:40>(v8205)
  t457 = extract<39:32>(v8205)
  t458 = extract<31:24>(v8205)
  t459 = extract<23:16>(v8205)
  t460 = extract<15:8>(v8205)
  t461 = extract<63:56>(v8237)
  t462 = extract<55:48>(v8237)
  t463 = extract<47:40>(v8237)
  t464 = extract<39:32>(v8237)
  t465 = extract<31:24>(v8237)
  t466 = extract<23:16>(v8237)
  t467 = extract<15:8>(v8237)
  t468 = extract<63:56>(v8235)
  t469 = extract<55:48>(v8235)
  t470 = extract<47:40>(v8235)
  t471 = extract<39:32>(v8235)
  t472 = extract<31:24>(v8235)
  t473 = extract<23:16>(v8235)
  t474 = extract<15:8>(v8235)
  t475 = extract<7:0>(v8383)
  t476 = (0x2 * extract<7:0>(v8383))
  t477 = (0x3 * extract<7:0>(v8383))
  t478 = (0x4 * extract<7:0>(v8383))
  t479 = (0x5 * extract<7:0>(v8383))
  t480 = (0x6 * extract<7:0>(v8383))
  t481 = (0x7 * extract<7:0>(v8383))
  t482 = (0x8 * extract<7:0>(v8383))
  t483 = (0x9 * extract<7:0>(v8383))
  t484 = (0xa * extract<7:0>(v8383))
  t485 = (0xb * extract<7:0>(v8383))
  t486 = (0xc * extract<7:0>(v8383))
  t487 = (0xd * extract<7:0>(v8383))
  t488 = (0xe * extract<7:0>(v8383))
  t489 = (0xf * extract<7:0>(v8383))
  t490 = (0x10 * extract<7:0>(v8383))
  t491 = (0x11 * extract<7:0>(v8383))
  t492 = (0x12 * extract<7:0>(v8383))
  t493 = (0x13 * extract<7:0>(v8383))
  t494 = (0x14 * extract<7:0>(v8383))
  t495 = (0x15 * extract<7:0>(v8383))
  t496 = (0x16 * extract<7:0>(v8383))
  t497 = (0x17 * extract<7:0>(v8383))
  t498 = (0x18 * extract<7:0>(v8383))
  t499 = (0x19 * extract<7:0>(v8383))
  t500 = (0x1a * extract<7:0>(v8383))
  t501 = (0x1b * extract<7:0>(v8383))
  t502 = (0x1c * extract<7:0>(v8383))
  t503 = (0x1d * extract<7:0>(v8383))
  t504 = (0x1e * extract<7:0>(v8383))
  t505 = (0x1f * extract<7:0>(v8383))
  t506 = (0x20 * extract<7:0>(v8383))
  t507 = (0x21 * extract<7:0>(v8383))
  t508 = (0x22 * extract<7:0>(v8383))
  t509 = (0x23 * extract<7:0>(v8383))
  t510 = (0x24 * extract<7:0>(v8383))
  t511 = (0x25 * extract<7:0>(v8383))
  t512 = (0x26 * extract<7:0>(v8383))
  t513 = (0x27 * extract<7:0>(v8383))
  t514 = (0x28 * extract<7:0>(v8383))
  t515 = (0x29 * extract<7:0>(v8383))
  t516 = (0x2a * extract<7:0>(v8383))
  t517 = (0x2b * extract<7:0>(v8383))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425b5e30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14272d12c: mov rbp, rsp
    rbp = v2770;

    // 0x14272d136: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14272d141: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14272d153: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14272d15b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14272d193: mov rdi, rcx
    rdi = v2875;

    // 0x14272d1a0: mov rax, rsi
    rax = v2881;

    // 0x14272d1b3: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x14272d1b8: imul rcx, rdi
    rcx = v2901;

    // 0x14272d1c2: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14272d1d1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14272d1e0: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14272d1ec: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14272d1f8: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14272d200: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x14272d208: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14272d210: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x14272d21f: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x14272d22e: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14272d23d: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14272d261: mov r9, rsi
    r9 = v2881;

    // 0x14272d274: imul r10, rdi
    r10 = v3075;

    // 0x14272d299: mov r8, rsi
    r8 = v2881;

    // 0x14272d2ac: imul r9, rdi
    r9 = v3137;

    // 0x14272d2d1: mov rdx, rsi
    rdx = v2881;

    // 0x14272d2e4: imul r8, rdi
    r8 = v3199;

    // 0x14272d309: mov rdx, rsi
    rdx = v2881;

    // 0x14272d31c: imul r8, rdi
    r8 = v3261;

    // 0x14272d341: mov rdx, rsi
    rdx = v2881;

    // 0x14272d354: imul r8, rdi
    r8 = v3323;

    // 0x14272d379: mov rdx, rsi
    rdx = v2881;

    // 0x14272d38c: imul r8, rdi
    r8 = v3385;

    // 0x14272d3b5: mov rax, rsi
    rax = v2881;

    // 0x14272d3c8: imul rcx, rdi
    rcx = v3458;

    // 0x14272d3f1: mov r11, rax
    r11 = v3508;

    // 0x14272d401: mov r13, qword ptr [rbp - 0x80]
    r13 = v2970;

    // 0x14272d405: mov r15, r13
    r15 = v3539;

    // 0x14272d408: xor r15, r14
    r15 = v3537;

    // 0x14272d40f: mov rcx, r15
    rcx = v3550;

    // 0x14272d416: mov r10, r15
    r10 = v3550;

    // 0x14272d43e: mov r14, r13
    r14 = v3539;

    // 0x14272d441: xor r14, r11
    r14 = v3600;

    // 0x14272d448: mov rcx, r14
    rcx = v3611;

    // 0x14272d44f: mov rdi, r14
    rdi = v3611;

    // 0x14272d456: shr rdi, cl
    rdi = v3626;

    // 0x14272d46d: mov r14, r13
    r14 = v3539;

    // 0x14272d470: xor r14, r11
    r14 = v3658;

    // 0x14272d477: mov rcx, r14
    rcx = v3669;

    // 0x14272d47e: mov r15, r14
    r15 = v3669;

    // 0x14272d485: shr r15, cl
    r15 = v3684;

    // 0x14272d49c: mov r11, rdi
    r11 = v3647;

    // 0x14272d4ed: or r14, rcx
    r14 = v3700;

    // 0x14272d4fe: mov r15, r13
    r15 = v3539;

    // 0x14272d501: xor r15, r14
    r15 = v3841;

    // 0x14272d508: mov rcx, r15
    rcx = v3852;

    // 0x14272d516: mov r12, r15
    r12 = v3852;

    // 0x14272d546: mov r15, qword ptr [rbp - 0x10]
    r15 = v3807;

    // 0x14272d55a: imul r9, rax
    r9 = v3581;

    // 0x14272d561: mov r9, qword ptr [rbp - 8]
    r9 = v2877;

    // 0x14272d565: imul r10, r9
    r10 = v3966;

    // 0x14272d594: mov r11, rax
    r11 = v4027;

    // 0x14272d5a1: mov rax, qword ptr [rbp - 0x98]
    rax = v2989;

    // 0x14272d5fb: imul r8, r9
    r8 = v4126;

    // 0x14272d606: imul rdx, r11
    rdx = v4064;

    // 0x14272d622: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2944;

    // 0x14272d629: mov r15, r13
    r15 = v4208;

    // 0x14272d653: imul rdx, r11
    rdx = v4241;

    // 0x14272d682: mov r12, rax
    r12 = v4253;

    // 0x14272d685: xor r12, r10
    r12 = v4281;

    // 0x14272d68c: mov rcx, r12
    rcx = v4292;

    // 0x14272d693: mov rdi, r12
    rdi = v4292;

    // 0x14272d6bb: mov r10, rax
    r10 = v4253;

    // 0x14272d6be: xor r10, rsi
    r10 = v4342;

    // 0x14272d6c5: mov rcx, r10
    rcx = v4353;

    // 0x14272d6cc: mov r12, r10
    r12 = v4353;

    // 0x14272d6d3: shr r12, cl
    r12 = v4368;

    // 0x14272d6f7: mov rsi, rax
    rsi = v4253;

    // 0x14272d701: xor rax, r11
    rax = v4409;

    // 0x14272d708: mov rcx, rax
    rcx = v4431;

    // 0x14272d70f: mov r12, rax
    r12 = v4431;

    // 0x14272d736: or rax, r10
    rax = v4402;

    // 0x14272d746: xor rsi, rax
    rsi = v4514;

    // 0x14272d74d: mov rcx, rsi
    rcx = v4523;

    // 0x14272d754: mov r12, rsi
    r12 = v4523;

    // 0x14272d78f: imul r9, rax
    r9 = v4323;

    // 0x14272d793: mov rsi, rax
    rsi = v4584;

    // 0x14272d7da: imul r8, rsi
    r8 = v4662;

    // 0x14272d7ee: mov rax, qword ptr [rbp - 0x20]
    rax = v3508;

    // 0x14272d80f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2831;

    // 0x14272d813: mov r9, rdi
    r9 = v4738;

    // 0x14272d82c: imul r8, qword ptr [rbp - 0x30]
    r8 = v4721;

    // 0x14272d844: mov rsi, qword ptr [rbp - 8]
    rsi = v2877;

    // 0x14272d848: imul r10, rsi
    r10 = v4780;

    // 0x14272d862: mov r10, qword ptr [rbp - 0x40]
    r10 = v4029;

    // 0x14272d866: imul r8, r10
    r8 = v4821;

    // 0x14272d8a8: imul r8, rsi
    r8 = v4905;

    // 0x14272d8ac: mov rbx, rsi
    rbx = v4805;

    // 0x14272d8c2: imul rcx, r10
    rcx = v4946;

    // 0x14272d8c6: mov r14, r10
    r14 = v4845;

    // 0x14272d8d6: mov r13, qword ptr [rbp - 0x38]
    r13 = v2957;

    // 0x14272d8da: mov r10, r13
    r10 = v4978;

    // 0x14272d8dd: xor r10, rsi
    r10 = t1;

    // 0x14272d8e0: imul r10, rsi
    r10 = t2;

    // 0x14272d8e4: mov rcx, r10
    rcx = v4989;

    // 0x14272d8e7: shr rcx, 0x3c
    rcx = t3;

    // 0x14272d8eb: mov r9, r10
    r9 = v4989;

    // 0x14272d8ee: shr r9, 0x20
    r9 = t4;

    // 0x14272d8f2: shr r9, cl
    r9 = t5;

    // 0x14272d8f5: xor r9, r10
    r9 = t6;

    // 0x14272d902: mov r12, r13
    r12 = v4978;

    // 0x14272d905: xor r12, r11
    r12 = t7;

    // 0x14272d908: imul r12, r11
    r12 = t8;

    // 0x14272d90c: mov rcx, r12
    rcx = v5036;

    // 0x14272d90f: shr rcx, 0x3c
    rcx = t9;

    // 0x14272d913: mov r10, r12
    r10 = v5036;

    // 0x14272d916: shr r10, 0x20
    r10 = t10;

    // 0x14272d91a: shr r10, cl
    r10 = t11;

    // 0x14272d91d: imul r9, rsi
    r9 = t12;

    // 0x14272d921: xor r10, r12
    r10 = t13;

    // 0x14272d924: imul r10, r11
    r10 = t14;

    // 0x14272d928: xor r10, r9
    r10 = t15;

    // 0x14272d935: mov r12, r13
    r12 = v4978;

    // 0x14272d938: mov rdi, r13
    rdi = v4978;

    // 0x14272d93b: xor r12, r11
    r12 = t16;

    // 0x14272d93e: imul r12, r11
    r12 = t17;

    // 0x14272d942: mov rcx, r12
    rcx = v5100;

    // 0x14272d945: shr rcx, 0x3c
    rcx = t18;

    // 0x14272d949: mov r13, r12
    r13 = v5100;

    // 0x14272d94c: shr r13, 0x20
    r13 = t19;

    // 0x14272d950: shr r13, cl
    r13 = t20;

    // 0x14272d95d: add rsi, r10
    rsi = t21;

    // 0x14272d960: xor r13, r12
    r13 = t22;

    // 0x14272d963: imul r13, r11
    r13 = t23;

    // 0x14272d967: xor r13, r9
    r13 = t24;

    // 0x14272d974: xor r11, r13
    r11 = t25;

    // 0x14272d981: mov r12, rdi
    r12 = v5091;

    // 0x14272d984: xor r12, r10
    r12 = t26;

    // 0x14272d987: imul r12, r10
    r12 = t27;

    // 0x14272d98b: mov rcx, r12
    rcx = v5177;

    // 0x14272d98e: shr rcx, 0x3c
    rcx = t28;

    // 0x14272d992: mov r13, r12
    r13 = v5177;

    // 0x14272d995: shr r13, 0x20
    r13 = t29;

    // 0x14272d999: shr r13, cl
    r13 = t30;

    // 0x14272d99c: xor r13, r12
    r13 = t31;

    // 0x14272d99f: imul r13, r10
    r13 = t32;

    // 0x14272d9a3: xor r13, r9
    r13 = t33;

    // 0x14272d9b0: xor rcx, r13
    rcx = t34;

    // 0x14272d9b3: mov r13, r14
    r13 = v4966;

    // 0x14272d9b6: imul rdx, r14
    rdx = v4626;

    // 0x14272d9ba: imul r15, r14
    r15 = v4692;

    // 0x14272d9c1: or rcx, r11
    rcx = t35;

    // 0x14272d9e1: sete r10b
    r10 = t36;

    // 0x14272d9ef: mov r11, rdi
    r11 = v5091;

    // 0x14272d9f2: xor r11, rdx
    r11 = t37;

    // 0x14272d9f5: imul r11, rdx
    r11 = t38;

    // 0x14272d9f9: mov rcx, r11
    rcx = v5298;

    // 0x14272d9fc: shr rcx, 0x3c
    rcx = t39;

    // 0x14272da00: mov r15, r11
    r15 = v5298;

    // 0x14272da03: shr r15, 0x20
    r15 = t40;

    // 0x14272da07: shr r15, cl
    r15 = t41;

    // 0x14272da18: xor r15, r11
    r15 = t42;

    // 0x14272da1b: imul r15, rdx
    r15 = t43;

    // 0x14272da1f: xor r15, r9
    r15 = t44;

    // 0x14272da31: sete cl
    rcx = t45;

    // 0x14272da34: mov r9, rcx
    r9 = v5375;

    // 0x14272da41: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2818;

    // 0x14272da45: mov r8, rdi
    r8 = v5381;

    // 0x14272da4f: mov rcx, r8
    rcx = v5392;

    // 0x14272da56: mov rax, r8
    rax = v5392;

    // 0x14272da60: and r9d, r10d
    r9 = t46;

    // 0x14272da63: mov r15, r9
    r15 = v5422;

    // 0x14272da7b: mov r8, rdi
    r8 = v5381;

    // 0x14272da85: mov rcx, r8
    rcx = v5464;

    // 0x14272da8c: mov r9, r8
    r9 = v5464;

    // 0x14272dab7: mov r10, rdi
    r10 = v5381;

    // 0x14272dac1: mov rcx, r10
    rcx = v5531;

    // 0x14272dac8: mov r8, r10
    r8 = v5531;

    // 0x14272dacf: shr r8, cl
    r8 = v5546;

    // 0x14272dae6: mov r10, rdi
    r10 = v5381;

    // 0x14272daf0: mov rcx, r10
    rcx = v5589;

    // 0x14272daf7: mov r11, r10
    r11 = v5589;

    // 0x14272db28: imul rsi, r15
    rsi = t47;

    // 0x14272db2f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2833;

    // 0x14272db43: sub rdx, rsi
    rdx = t48;

    // 0x14272db4e: imul rdx, r9
    rdx = v5678;

    // 0x14272db5c: mov r15, r9
    r15 = v5717;

    // 0x14272db70: mov rcx, rdi
    rcx = v5730;

    // 0x14272db77: mov r9, rdi
    r9 = v5730;

    // 0x14272db8f: add rdx, rsi
    rdx = t49;

    // 0x14272db92: mov rax, r9
    rax = v5770;

    // 0x14272db95: sub rax, rdx
    rax = t50;

    // 0x14272dba2: add rsi, rax
    rsi = t51;

    // 0x14272dbaf: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2970;

    // 0x14272dbb3: mov r8, rdi
    r8 = v5818;

    // 0x14272dbb6: xor r8, rax
    r8 = v5816;

    // 0x14272dbbd: mov rcx, r8
    rcx = v5829;

    // 0x14272dbc4: mov r10, r8
    r10 = v5829;

    // 0x14272dbd1: mov r14, qword ptr [rbp - 0x30]
    r14 = v3924;

    // 0x14272dbeb: add rsi, rdx
    rsi = v5788;

    // 0x14272dbee: mov rcx, r10
    rcx = v5885;

    // 0x14272dbf1: sub rcx, rsi
    rcx = t52;

    // 0x14272dbfe: add rax, rcx
    rax = t53;

    // 0x14272dc01: imul rax, r14
    rax = v5927;

    // 0x14272dc13: mov rbx, rdi
    rbx = v5818;

    // 0x14272dc16: mov r8, rdi
    r8 = v5818;

    // 0x14272dc19: xor r8, rdx
    r8 = v5950;

    // 0x14272dc20: mov rcx, r8
    rcx = v5963;

    // 0x14272dc27: mov rdi, r8
    rdi = v5963;

    // 0x14272dc31: add rax, rsi
    rax = t54;

    // 0x14272dc45: mov r8, rbx
    r8 = v5952;

    // 0x14272dc48: xor r8, rsi
    r8 = v6011;

    // 0x14272dc4f: mov rcx, r8
    rcx = v6022;

    // 0x14272dc56: mov rdx, r8
    rdx = v6022;

    // 0x14272dc77: sub rsi, rax
    rsi = t55;

    // 0x14272dc81: imul rsi, rcx
    rsi = v6073;

    // 0x14272dca6: mov r9, rbx
    r9 = v5952;

    // 0x14272dca9: xor r9, rdi
    r9 = v6124;

    // 0x14272dcb0: mov rcx, r9
    rcx = v6135;

    // 0x14272dcb7: mov r10, r9
    r10 = v6135;

    // 0x14272dceb: mov r10, rbx
    r10 = v5952;

    // 0x14272dcee: xor r10, r9
    r10 = v6208;

    // 0x14272dcf5: mov rcx, r10
    rcx = v6219;

    // 0x14272dcfc: mov r11, r10
    r11 = v6219;

    // 0x14272dd27: mov r10, rcx
    r10 = v6280;

    // 0x14272dd34: mov r9, rbx
    r9 = v5952;

    // 0x14272dd37: xor r9, rdi
    r9 = v6289;

    // 0x14272dd3e: mov rcx, r9
    rcx = v6300;

    // 0x14272dd45: mov r11, r9
    r11 = v6300;

    // 0x14272dd63: add rsi, rax
    rsi = t56;

    // 0x14272dd66: mov rax, r11
    rax = v6347;

    // 0x14272dd69: sub rax, rsi
    rax = t57;

    // 0x14272dd76: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4253;

    // 0x14272dd7d: xor rdi, rdx
    rdi = v6383;

    // 0x14272dd84: mov rcx, rdi
    rcx = v6394;

    // 0x14272dd8b: mov r8, rdi
    r8 = v6394;

    // 0x14272dd9f: add rcx, rax
    rcx = t58;

    // 0x14272dda2: mov r9, qword ptr [rbp - 0x88]
    r9 = v4584;

    // 0x14272ddbb: sub r8, rsi
    r8 = t59;

    // 0x14272ddbe: sub r8, rcx
    r8 = v6464;

    // 0x14272ddcb: add rax, r8
    rax = t60;

    // 0x14272ddce: add rsi, qword ptr [rbp - 0xb8]
    rsi = t61;

    // 0x14272ddd5: add rsi, rcx
    rsi = v6490;

    // 0x14272dde2: add rcx, rsi
    rcx = t62;

    // 0x14272dde5: imul rax, r9
    rax = v6482;

    // 0x14272dde9: mov r8, r9
    r8 = v6435;

    // 0x14272ddec: add rcx, rax
    rcx = t63;

    // 0x14272de07: or r15, r14
    r15 = v5867;

    // 0x14272de0d: mov rdi, r12
    rdi = v5667;

    // 0x14272de16: mov rax, qword ptr [rbp - 0xa0]
    rax = v5259;

    // 0x14272de20: or rdx, r15
    rdx = v6570;

    // 0x14272de27: mov rcx, qword ptr [rbp - 0x28]
    rcx = t64;

    // 0x14272de2b: imul rcx, rdx
    rcx = v6623;

    // 0x14272de2f: mov r11, rdx
    r11 = v6605;

    // 0x14272de32: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3769;

    // 0x14272de36: sub rdx, rcx
    rdx = t65;

    // 0x14272de39: add rdx, rax
    rdx = v6633;

    // 0x14272de3c: add rcx, qword ptr [rbp - 0x68]
    rcx = t66;

    // 0x14272de4a: add rsi, rcx
    rsi = t67;

    // 0x14272de4d: mov rax, r8
    rax = v6520;

    // 0x14272de57: or rax, r10
    rax = v6667;

    // 0x14272de5e: mov r14, qword ptr [rbp - 8]
    r14 = v6081;

    // 0x14272de65: imul rdx, rax
    rdx = v6641;

    // 0x14272de69: mov r13, rax
    r13 = v6700;

    // 0x14272de70: add rsi, rdx
    rsi = t68;

    // 0x14272de81: mov rcx, rax
    rcx = v6761;

    // 0x14272de8b: add rcx, rax
    rcx = v6772;

    // 0x14272deb6: or rax, rdx
    rax = v6846;

    // 0x14272deb9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2805;

    // 0x14272debd: sub rcx, rax
    rcx = v6860;

    // 0x14272dec0: mov rsi, r11
    rsi = v6629;

    // 0x14272dec3: imul rcx, r11
    rcx = v6862;

    // 0x14272dec7: mov r12, qword ptr [rbp - 0x98]
    r12 = v2989;

    // 0x14272dece: sub r12, rax
    r12 = v6876;

    // 0x14272ded1: add rax, rcx
    rax = v6872;

    // 0x14272ded4: sub r12, rcx
    r12 = t69;

    // 0x14272ded7: imul r12, r13
    r12 = v6894;

    // 0x14272dedb: add r12, rax
    r12 = t70;

    // 0x14272dede: mov rax, qword ptr [rbp - 0x100]
    rax = v2931;

    // 0x14272dee5: sub rax, rbx
    rax = v6914;

    // 0x14272dee8: mov r9, r14
    r9 = v6698;

    // 0x14272deeb: or r9, r10
    r9 = v6924;

    // 0x14272deee: or r9, r11
    r9 = v6926;

    // 0x14272df02: imul r9, rax
    r9 = v6916;

    // 0x14272df20: mov rdx, r14
    rdx = v6698;

    // 0x14272df27: or rdx, qword ptr [rbp - 0x10]
    rdx = t71;

    // 0x14272df2b: or rdx, r10
    rdx = v7001;

    // 0x14272df2e: or rdx, r15
    rdx = t72;

    // 0x14272df31: or rdx, r8
    rdx = t73;

    // 0x14272df34: imul rdx, rcx
    rdx = t74;

    // 0x14272df49: add rcx, rdx
    rcx = t75;

    // 0x14272df5d: mov rdi, rax
    rdi = v7072;

    // 0x14272df64: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5259;

    // 0x14272df6e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3002;

    // 0x14272df75: or eax, ecx
    rax = t76;

    // 0x14272df77: lea r10d, [rcx + r13]
    r10 = t77;

    // 0x14272df7b: mov rdx, rcx
    rdx = v7096;

    // 0x14272df7e: mov r8d, r10d
    r8 = t77;

    // 0x14272df84: add r9, rbx
    r9 = v6969;

    // 0x14272df94: mov rax, qword ptr [rbp - 0x38]
    rax = v2957;

    // 0x14272df98: add rax, r11
    rax = t78;

    // 0x14272df9b: imul rax, rsi
    rax = v7141;

    // 0x14272dfa8: and ecx, edi
    rcx = t79;

    // 0x14272dfaa: and r8d, edi
    r8 = t80;

    // 0x14272dfb0: mov rsi, r13
    rsi = v7092;

    // 0x14272dfb7: mov rax, rdx
    rax = v7109;

    // 0x14272dfba: shr rax, 0x1d
    rax = t81;

    // 0x14272dfbe: mov r15d, eax
    r15 = t82;

    // 0x14272dfc1: and r15d, edi
    r15 = t83;

    // 0x14272dfc4: lea r14d, [rsi + rax]
    r14 = t84;

    // 0x14272dfc8: or eax, esi
    rax = t85;

    // 0x14272dfcf: seta dl
    rdx = t86;

    // 0x14272dfd7: seta cl
    rcx = t87;

    // 0x14272dfda: add r14d, edx
    r14 = t88;

    // 0x14272dfdd: mov ebx, r14d
    rbx = t88;

    // 0x14272dfe0: and ebx, edi
    rbx = t89;

    // 0x14272dfe2: sub r14d, eax
    r14 = t90;

    // 0x14272dfe5: sub r14d, ecx
    r14 = t91;

    // 0x14272dfe8: and edi, r14d
    rdi = t92;

    // 0x14272dfeb: shl r14, 0x1d
    r14 = t93;

    // 0x14272dfef: or r10, r14
    r10 = v7308;

    // 0x14272dff2: mov r8, qword ptr [rbp - 0x90]
    r8 = v3002;

    // 0x14272dff9: shr r8, 0x3a
    r8 = t94;

    // 0x14272e004: or r14b, r8b
    r14 = t95;

    // 0x14272e00a: seta r15b
    r15 = t96;

    // 0x14272e00e: add esi, edx
    rsi = t97;

    // 0x14272e016: sete sil
    rsi = t98;

    // 0x14272e01a: and dl, sil
    rdx = t99;

    // 0x14272e01d: or dl, r15b
    rdx = t100;

    // 0x14272e022: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2673;

    // 0x14272e029: mov r15, qword ptr [rbp - 0x48]
    r15 = v6522;

    // 0x14272e030: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6724;

    // 0x14272e043: seta bl
    rbx = t101;

    // 0x14272e046: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7051;

    // 0x14272e051: mov r12, rsi
    r12 = v7397;

    // 0x14272e054: add eax, ecx
    rax = t102;

    // 0x14272e056: neg eax
    rax = t103;

    // 0x14272e05d: sete al
    rax = t104;

    // 0x14272e060: add r13b, r8b
    r13 = t95;

    // 0x14272e063: add r13b, dl
    r13 = t105;

    // 0x14272e066: and cl, al
    rcx = t106;

    // 0x14272e068: or cl, bl
    rcx = t107;

    // 0x14272e06a: add cl, r14b
    rcx = t108;

    // 0x14272e06d: sub r13b, cl
    r13 = t109;

    // 0x14272e07a: and rax, r10
    rax = t110;

    // 0x14272e07d: movzx ecx, r13b
    rcx = t111;

    // 0x14272e081: shl rcx, 0x3a
    rcx = t112;

    // 0x14272e085: or rax, rcx
    rax = t113;

    // 0x14272e088: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7149;

    // 0x14272e08c: sub r11, rcx
    r11 = t114;

    // 0x14272e08f: add rcx, qword ptr [rbp - 0x18]
    rcx = t115;

    // 0x14272e093: mov rdx, rcx
    rdx = v7574;

    // 0x14272e0a0: add rcx, rdx
    rcx = t116;

    // 0x14272e0a3: add r11, rax
    r11 = t117;

    // 0x14272e0a6: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6700;

    // 0x14272e0aa: imul r11, rdi
    r11 = v7594;

    // 0x14272e0ae: add rcx, r11
    rcx = t118;

    // 0x14272e0b8: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2970;

    // 0x14272e0bc: mov rcx, rsi
    rcx = v7627;

    // 0x14272e0bf: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4098;

    // 0x14272e0c6: sub rcx, rdx
    rcx = v7629;

    // 0x14272e0c9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6629;

    // 0x14272e0db: sub rsi, rdx
    rsi = v7647;

    // 0x14272e0de: add rdx, rcx
    rdx = v7643;

    // 0x14272e0e1: sub rsi, rcx
    rsi = v7654;

    // 0x14272e0e4: add rsi, qword ptr [rbp - 0xb0]
    rsi = v4253;

    // 0x14272e0ef: add rsi, rdx
    rsi = v7662;

    // 0x14272e0fa: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3997;

    // 0x14272e101: or rcx, qword ptr [rbp - 0x70]
    rcx = v6743;

    // 0x14272e105: or rcx, qword ptr [rbp - 0x28]
    rcx = v6680;

    // 0x14272e109: mov rdx, rcx
    rdx = v7718;

    // 0x14272e10c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3002;

    // 0x14272e113: sub rcx, rax
    rcx = t119;

    // 0x14272e116: imul rcx, rdx
    rcx = v7729;

    // 0x14272e11a: add rcx, rax
    rcx = t120;

    // 0x14272e125: mov rax, qword ptr [rbp - 0x110]
    rax = v3015;

    // 0x14272e12c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2989;

    // 0x14272e133: sub rax, rcx
    rax = t121;

    // 0x14272e136: imul rax, r8
    rax = v7764;

    // 0x14272e13a: add rax, rcx
    rax = t122;

    // 0x14272e13d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5272;

    // 0x14272e144: sub rcx, rax
    rcx = t123;

    // 0x14272e147: imul rcx, rdi
    rcx = v7786;

    // 0x14272e14b: add rcx, rax
    rcx = t124;

    // 0x14272e156: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x14272e15d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2944;

    // 0x14272e175: mov r8, qword ptr [rbp - 0x40]
    r8 = v6570;

    // 0x14272e179: imul rcx, r8
    rcx = v7825;

    // 0x14272e17d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6347;

    // 0x14272e18a: mov rdi, rdx
    rdi = v7849;

    // 0x14272e1aa: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6329;

    // 0x14272e1b5: add rax, rdx
    rax = v7879;

    // 0x14272e1c0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5770;

    // 0x14272e1c4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5885;

    // 0x14272e1d8: imul rax, qword ptr [rbp - 0x30]
    rax = v7926;

    // 0x14272e1e0: mov rdx, rcx
    rdx = v7938;

    // 0x14272e205: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5422;

    // 0x14272e209: imul rax, rcx
    rax = t125;

    // 0x14272e217: imul rdx, rcx
    rdx = t126;

    // 0x14272e225: add rcx, rdx
    rcx = t127;

    // 0x14272e228: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7993;

    // 0x14272e22d: sub rdx, rcx
    rdx = t128;

    // 0x14272e23a: add rsi, rdx
    rsi = t129;

    // 0x14272e23d: imul rsi, r8
    rsi = v8015;

    // 0x14272e241: sub rdx, rsi
    rdx = t130;

    // 0x14272e24e: add rdi, rdx
    rdi = t131;

    // 0x14272e251: imul rdi, qword ptr [rbp - 8]
    rdi = v8037;

    // 0x14272e256: sub rdx, rdi
    rdx = t132;

    // 0x14272e263: add r8, rdx
    r8 = t133;

    // 0x14272e26a: sub rdx, r8
    rdx = v8049;

    // 0x14272e277: add r9, rdx
    r9 = t134;

    // 0x14272e27a: imul r9, qword ptr [rbp - 0x88]
    r9 = v8081;

    // 0x14272e282: add rax, r10
    rax = t135;

    // 0x14272e285: add rax, rcx
    rax = t136;

    // 0x14272e288: add rax, rsi
    rax = t137;

    // 0x14272e28b: add rax, rdi
    rax = t138;

    // 0x14272e28e: add rax, r8
    rax = v8117;

    // 0x14272e291: add rax, r9
    rax = t139;

    // 0x14272e29e: add rcx, rax
    rcx = t140;

    // 0x14272e2a1: add rcx, r15
    rcx = t141;

    // 0x14272e2ab: pop rbp
    rbp = v2057;

    // 0x14039f127: mov rsp, r12
    rsp = v7462;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6906;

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
    rsi = v7121;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7608;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7690;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7741;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7798;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8191;

    // 0x14014ff7b: mov rax, rcx
    rax = v8185;

    // 0x14014ff88: mov r10, rsi
    r10 = v8319;

    // 0x14014ff8b: imul r10, r8
    r10 = t142;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8327;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t143;

    // 0x14014ff96: mov rcx, r10
    rcx = v8327;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t144;

    // 0x14014ff9d: shr rbx, cl
    rbx = t145;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8241;

    // 0x14014ffa3: xor rbx, r10
    rbx = t146;

    // 0x14014ffa6: imul rbx, r8
    rbx = t147;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t148;

    // 0x14014ffad: shl rax, 0x30
    rax = t149;

    // 0x14014ffb1: or rax, r9
    rax = t150;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t151;

    // 0x14014ffc9: neg rcx
    rcx = t152;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t153;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t154;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t155;

    // 0x14014fff8: imul rdx, rbx
    rdx = t156;

    // 0x140150003: sub r9, rdx
    r9 = t157;

    // 0x140150006: mov rdx, rax
    rdx = v8383;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403ac51a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425b5e41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425b5e52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14272d12b: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14272d13a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xdd;
    *(uint8_t*)0x7fff001fed7e = 0x78;
    *(uint8_t*)0x7fff001fed7d = 0xf8;
    *(uint8_t*)0x7fff001fed7c = 0x2;
    *(uint8_t*)0x7fff001fed7b = 0xce;
    *(uint8_t*)0x7fff001fed7a = 0xdb;
    *(uint8_t*)0x7fff001fed79 = 0x2b;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14272d146: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t242;
    *(uint8_t*)0x7fff001fedbe = t243;
    *(uint8_t*)0x7fff001fedbd = t244;
    *(uint8_t*)0x7fff001fedbc = t245;
    *(uint8_t*)0x7fff001fedbb = t246;
    *(uint8_t*)0x7fff001fedba = t247;
    *(uint8_t*)0x7fff001fedb9 = t248;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x14272d14f: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x14272d17a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x631c90ae75664667;

    // 0x14272d18d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x631c90ae75664668;

    // 0x14272d1ca: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t249;
    *(uint8_t*)0x7fff001fed36 = t250;
    *(uint8_t*)0x7fff001fed35 = t251;
    *(uint8_t*)0x7fff001fed34 = t252;
    *(uint8_t*)0x7fff001fed33 = t253;
    *(uint8_t*)0x7fff001fed32 = t254;
    *(uint8_t*)0x7fff001fed31 = t255;
    *(uint64_t*)0x7fff001fed30 = v2931;

    // 0x14272d1d9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2944;

    // 0x14272d1e8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t256;
    *(uint8_t*)0x7fff001fedfe = t257;
    *(uint8_t*)0x7fff001fedfd = t258;
    *(uint8_t*)0x7fff001fedfc = t259;
    *(uint8_t*)0x7fff001fedfb = t260;
    *(uint8_t*)0x7fff001fedfa = t261;
    *(uint8_t*)0x7fff001fedf9 = t262;
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x14272d1f4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2970;

    // 0x14272d218: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t263;
    *(uint8_t*)0x7fff001fed9e = t264;
    *(uint8_t*)0x7fff001fed9d = t265;
    *(uint8_t*)0x7fff001fed9c = t266;
    *(uint8_t*)0x7fff001fed9b = t267;
    *(uint8_t*)0x7fff001fed9a = t268;
    *(uint8_t*)0x7fff001fed99 = t269;
    *(uint64_t*)0x7fff001fed98 = v2989;

    // 0x14272d227: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t270;
    *(uint8_t*)0x7fff001feda6 = t271;
    *(uint8_t*)0x7fff001feda5 = t272;
    *(uint8_t*)0x7fff001feda4 = t273;
    *(uint8_t*)0x7fff001feda3 = t274;
    *(uint8_t*)0x7fff001feda2 = t275;
    *(uint8_t*)0x7fff001feda1 = t276;
    *(uint64_t*)0x7fff001feda0 = v3002;

    // 0x14272d236: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t277;
    *(uint8_t*)0x7fff001fed26 = t278;
    *(uint8_t*)0x7fff001fed25 = t279;
    *(uint8_t*)0x7fff001fed24 = t280;
    *(uint8_t*)0x7fff001fed23 = t281;
    *(uint8_t*)0x7fff001fed22 = t282;
    *(uint8_t*)0x7fff001fed21 = t283;
    *(uint64_t*)0x7fff001fed20 = v3015;

    // 0x14272d242: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t284;
    *(uint8_t*)0x7fff001fee0e = t285;
    *(uint8_t*)0x7fff001fee0d = t286;
    *(uint8_t*)0x7fff001fee0c = t287;
    *(uint8_t*)0x7fff001fee0b = t288;
    *(uint8_t*)0x7fff001fee0a = t289;
    *(uint8_t*)0x7fff001fee09 = t290;
    *(uint64_t*)0x7fff001fee08 = v3028;

    // 0x14272d250: mov qword ptr [r10 + rdx], r9
    *(uint8_t*)0x7fff001fed77 = t291;
    *(uint8_t*)0x7fff001fed76 = t292;
    *(uint8_t*)0x7fff001fed75 = t293;
    *(uint8_t*)0x7fff001fed74 = t294;
    *(uint8_t*)0x7fff001fed73 = t295;
    *(uint8_t*)0x7fff001fed72 = t296;
    *(uint8_t*)0x7fff001fed71 = t297;
    *(uint64_t*)0x7fff001fed70 = v2985;

    // 0x14272d288: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001fed77 = t298;
    *(uint8_t*)0x7fff001fed76 = t299;
    *(uint8_t*)0x7fff001fed75 = t300;
    *(uint8_t*)0x7fff001fed74 = t301;
    *(uint8_t*)0x7fff001fed73 = t302;
    *(uint8_t*)0x7fff001fed72 = t303;
    *(uint8_t*)0x7fff001fed71 = t304;
    *(uint64_t*)0x7fff001fed70 = v2909;

    // 0x14272d2c0: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed77 = t305;
    *(uint8_t*)0x7fff001fed76 = t306;
    *(uint8_t*)0x7fff001fed75 = t307;
    *(uint8_t*)0x7fff001fed74 = t308;
    *(uint8_t*)0x7fff001fed73 = t309;
    *(uint8_t*)0x7fff001fed72 = t310;
    *(uint8_t*)0x7fff001fed71 = t311;
    *(uint64_t*)0x7fff001fed70 = v2983;

    // 0x14272d2f8: mov qword ptr [rdx + rcx], r15
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14272d330: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fed77 = t249;
    *(uint8_t*)0x7fff001fed76 = t250;
    *(uint8_t*)0x7fff001fed75 = t251;
    *(uint8_t*)0x7fff001fed74 = t252;
    *(uint8_t*)0x7fff001fed73 = t253;
    *(uint8_t*)0x7fff001fed72 = t254;
    *(uint8_t*)0x7fff001fed71 = t255;
    *(uint64_t*)0x7fff001fed70 = v2931;

    // 0x14272d368: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fed77 = t270;
    *(uint8_t*)0x7fff001fed76 = t271;
    *(uint8_t*)0x7fff001fed75 = t272;
    *(uint8_t*)0x7fff001fed74 = t273;
    *(uint8_t*)0x7fff001fed73 = t274;
    *(uint8_t*)0x7fff001fed72 = t275;
    *(uint8_t*)0x7fff001fed71 = t276;
    *(uint64_t*)0x7fff001fed70 = v3002;

    // 0x14272d390: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2877;

    // 0x14272d3a4: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed77 = t312;
    *(uint8_t*)0x7fff001fed76 = t313;
    *(uint8_t*)0x7fff001fed75 = t314;
    *(uint8_t*)0x7fff001fed74 = t315;
    *(uint8_t*)0x7fff001fed73 = t316;
    *(uint8_t*)0x7fff001fed72 = t317;
    *(uint8_t*)0x7fff001fed71 = t318;
    *(uint64_t*)0x7fff001fed70 = v2987;

    // 0x14272d3cc: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x14272d3ed: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3508;

    // 0x14272d49f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3647;

    // 0x14272d4c0: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3749;

    // 0x14272d4d1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3769;

    // 0x14272d4d5: add qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t319;
    *(uint8_t*)0x7fff001fee0e = t320;
    *(uint8_t*)0x7fff001fee0d = t321;
    *(uint8_t*)0x7fff001fee0c = t322;
    *(uint8_t*)0x7fff001fee0b = t323;
    *(uint8_t*)0x7fff001fee0a = t324;
    *(uint8_t*)0x7fff001fee09 = t325;
    *(uint64_t*)0x7fff001fee08 = t64;

    // 0x14272d4e6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3807;

    // 0x14272d50f: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14272d534: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14272d542: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3924;

    // 0x14272d575: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x358206636278887;

    // 0x14272d57b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3997;

    // 0x14272d58e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x358206636278888;

    // 0x14272d5a8: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fed77 = t326;
    *(uint8_t*)0x7fff001fed76 = t327;
    *(uint8_t*)0x7fff001fed75 = t328;
    *(uint8_t*)0x7fff001fed74 = t329;
    *(uint8_t*)0x7fff001fed73 = t330;
    *(uint8_t*)0x7fff001fed72 = t331;
    *(uint8_t*)0x7fff001fed71 = t332;
    *(uint64_t*)0x7fff001fed70 = v4033;

    // 0x14272d5d7: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4098;

    // 0x14272d602: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4029;

    // 0x14272d61e: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4148;

    // 0x14272d6fa: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4253;

    // 0x14272d723: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4338;

    // 0x14272d772: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14272d796: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4584;

    // 0x14272d87e: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0xcd;
    *(uint8_t*)0x7fff001fed5e = 0xed;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0xdd;
    *(uint8_t*)0x7fff001fed5b = 0x1d;
    *(uint8_t*)0x7fff001fed5a = 0x3f;
    *(uint8_t*)0x7fff001fed59 = 0xd8;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x14272d9cf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5259;

    // 0x14272d9da: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5272;

    // 0x14272da14: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4968;

    // 0x14272da2e: cmp r15, rax
    *(bytes<0>*)<sym> = t333;

    // 0x14272da60: and r9d, r10d
    *(bytes<0>*)<sym> = t334;

    // 0x14272da66: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v5422;

    // 0x14272db4a: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5686;

    // 0x14272db8b: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xf;
    *(uint8_t*)0x7fff001fedde = 0xed;
    *(uint8_t*)0x7fff001feddd = 0x4b;
    *(uint8_t*)0x7fff001feddc = 0x59;
    *(uint8_t*)0x7fff001feddb = 0xfc;
    *(uint8_t*)0x7fff001fedda = 0xdf;
    *(uint8_t*)0x7fff001fedd9 = 0x99;
    *(uint64_t*)0x7fff001fedd8 = v5770;

    // 0x14272dbe3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xae;
    *(uint8_t*)0x7fff001fede6 = 0x2b;
    *(uint8_t*)0x7fff001fede5 = 0x6a;
    *(uint8_t*)0x7fff001fede4 = 0x94;
    *(uint8_t*)0x7fff001fede3 = 0xe9;
    *(uint8_t*)0x7fff001fede2 = 0x8d;
    *(uint8_t*)0x7fff001fede1 = 0x32;
    *(uint64_t*)0x7fff001fede0 = v5885;

    // 0x14272dc05: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5867;

    // 0x14272dc7d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6081;

    // 0x14272dc95: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe4bc2cef11f91a5c;

    // 0x14272dcda: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5a6b4aa69c7b9409;

    // 0x14272dd1a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8b51074c160f478d;

    // 0x14272dd5c: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xfa;
    *(uint8_t*)0x7fff001fed56 = 0x76;
    *(uint8_t*)0x7fff001fed55 = 0x13;
    *(uint8_t*)0x7fff001fed54 = 0x5a;
    *(uint8_t*)0x7fff001fed53 = 0x19;
    *(uint8_t*)0x7fff001fed52 = 0xb3;
    *(uint8_t*)0x7fff001fed51 = 0xcb;
    *(uint64_t*)0x7fff001fed50 = v6347;

    // 0x14272ddef: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t342;
    *(uint8_t*)0x7fff001fedee = t343;
    *(uint8_t*)0x7fff001feded = t344;
    *(uint8_t*)0x7fff001fedec = t345;
    *(uint8_t*)0x7fff001fedeb = t346;
    *(uint8_t*)0x7fff001fedea = t347;
    *(uint8_t*)0x7fff001fede9 = t348;
    *(uint64_t*)0x7fff001fede8 = v6522;

    // 0x14272de23: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6570;

    // 0x14272de50: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6329;

    // 0x14272de5a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6680;

    // 0x14272de6c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6700;

    // 0x14272de73: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v6724;

    // 0x14272de7b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6743;

    // 0x14272de98: cmp rax, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x14272de9f: cmp rax, rcx
    *(bytes<0>*)<sym> = v6796;

    // 0x14272def1: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6629;

    // 0x14272def8: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6520;

    // 0x14272df4c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t356;
    *(uint8_t*)0x7fff001fedbe = t357;
    *(uint8_t*)0x7fff001fedbd = t358;
    *(uint8_t*)0x7fff001fedbc = t359;
    *(uint8_t*)0x7fff001fedbb = t360;
    *(uint8_t*)0x7fff001fedba = t361;
    *(uint8_t*)0x7fff001fedb9 = t362;
    *(uint64_t*)0x7fff001fedb8 = v7051;

    // 0x14272df60: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x15;
    *(uint8_t*)0x7fff001fee1e = 0x1d;
    *(uint8_t*)0x7fff001fee1d = 0x7a;
    *(uint8_t*)0x7fff001fee1c = 0xeb;
    *(uint8_t*)0x7fff001fee1b = 0x67;
    *(uint8_t*)0x7fff001fee1a = 0xb0;
    *(uint8_t*)0x7fff001fee19 = 0xe5;
    *(uint64_t*)0x7fff001fee18 = v7072;

    // 0x14272df75: or eax, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x14272df77: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t363;

    // 0x14272df9f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t364;
    *(uint8_t*)0x7fff001fedfe = t365;
    *(uint8_t*)0x7fff001fedfd = t366;
    *(uint8_t*)0x7fff001fedfc = t367;
    *(uint8_t*)0x7fff001fedfb = t368;
    *(uint8_t*)0x7fff001fedfa = t369;
    *(uint8_t*)0x7fff001fedf9 = t370;
    *(uint64_t*)0x7fff001fedf8 = v7149;

    // 0x14272dfa8: and ecx, edi
    *(bytes<0>*)<sym> = t371;

    // 0x14272dfaa: and r8d, edi
    *(bytes<0>*)<sym> = t372;

    // 0x14272dfbe: mov r15d, eax
    *(bytes<0>*)<sym> = t373;

    // 0x14272dfc1: and r15d, edi
    *(bytes<0>*)<sym> = t374;

    // 0x14272dfc4: lea r14d, [rsi + rax]
    *(bytes<0>*)<sym> = t373;

    // 0x14272dfc8: or eax, esi
    *(bytes<0>*)<sym> = t373;

    // 0x14272dfcc: cmp ecx, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x14272dfd4: cmp r10d, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x14272dfda: add r14d, edx
    *(bytes<0>*)<sym> = t377;

    // 0x14272dfe0: and ebx, edi
    *(bytes<0>*)<sym> = t378;

    // 0x14272dfe2: sub r14d, eax
    *(bytes<0>*)<sym> = t379;

    // 0x14272dfe5: sub r14d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x14272dfe8: and edi, r14d
    *(bytes<0>*)<sym> = t381;

    // 0x14272e007: cmp r15d, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x14272e00e: add esi, edx
    *(bytes<0>*)<sym> = t383;

    // 0x14272e010: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t384;

    // 0x14272e020: cmp edi, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x14272e02d: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v7399;

    // 0x14272e034: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v7412;

    // 0x14272e038: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v6906;

    // 0x14272e03c: mov qword ptr [rsi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t407;
    *(uint8_t*)0x7fff001feece = t408;
    *(uint8_t*)0x7fff001feecd = t409;
    *(uint8_t*)0x7fff001feecc = t410;
    *(uint8_t*)0x7fff001feecb = t411;
    *(uint8_t*)0x7fff001feeca = t412;
    *(uint8_t*)0x7fff001feec9 = t413;
    *(uint64_t*)0x7fff001feec8 = v7121;

    // 0x14272e04a: mov qword ptr [rsi + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t414;
    *(uint8_t*)0x7fff001feeee = t415;
    *(uint8_t*)0x7fff001feeed = t416;
    *(uint8_t*)0x7fff001feeec = t417;
    *(uint8_t*)0x7fff001feeeb = t418;
    *(uint8_t*)0x7fff001feeea = t419;
    *(uint8_t*)0x7fff001feee9 = t420;
    *(uint64_t*)0x7fff001feee8 = v7449;

    // 0x14272e054: add eax, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x14272e056: neg eax
    *(bytes<0>*)<sym> = t422;

    // 0x14272e058: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t423;

    // 0x14272e07d: movzx ecx, r13b
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x14272e0b1: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t426;
    *(uint8_t*)0x7fff001fef2e = t427;
    *(uint8_t*)0x7fff001fef2d = t428;
    *(uint8_t*)0x7fff001fef2c = t429;
    *(uint8_t*)0x7fff001fef2b = t430;
    *(uint8_t*)0x7fff001fef2a = t431;
    *(uint8_t*)0x7fff001fef29 = t432;
    *(uint64_t*)0x7fff001fef28 = v7608;

    // 0x14272e0f2: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7690;

    // 0x14272e11d: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t433;
    *(uint8_t*)0x7fff001fef9e = t434;
    *(uint8_t*)0x7fff001fef9d = t435;
    *(uint8_t*)0x7fff001fef9c = t436;
    *(uint8_t*)0x7fff001fef9b = t437;
    *(uint8_t*)0x7fff001fef9a = t438;
    *(uint8_t*)0x7fff001fef99 = t439;
    *(uint64_t*)0x7fff001fef98 = v7741;

    // 0x14272e14e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
    *(uint64_t*)0x7fff001fefb0 = v7798;

    // 0x14272e1b8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7893;

    // 0x14272e1f3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7958;

    // 0x14039f12a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14039f12f;

    // 0x14039f137: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x14039f13b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t447;
    *(uint8_t*)0x7fff001feff6 = t448;
    *(uint8_t*)0x7fff001feff5 = t449;
    *(uint8_t*)0x7fff001feff4 = t450;
    *(uint8_t*)0x7fff001feff3 = t451;
    *(uint8_t*)0x7fff001feff2 = t452;
    *(uint8_t*)0x7fff001feff1 = t453;
    *(uint64_t*)0x7fff001feff0 = v8197;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t454;
    *(uint8_t*)0x7fff001fefee = t455;
    *(uint8_t*)0x7fff001fefed = t456;
    *(uint8_t*)0x7fff001fefec = t457;
    *(uint8_t*)0x7fff001fefeb = t458;
    *(uint8_t*)0x7fff001fefea = t459;
    *(uint8_t*)0x7fff001fefe9 = t460;
    *(uint64_t*)0x7fff001fefe8 = v8205;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t461;
    *(uint8_t*)0x7fff001fefe6 = t462;
    *(uint8_t*)0x7fff001fefe5 = t463;
    *(uint8_t*)0x7fff001fefe4 = t464;
    *(uint8_t*)0x7fff001fefe3 = t465;
    *(uint8_t*)0x7fff001fefe2 = t466;
    *(uint8_t*)0x7fff001fefe1 = t467;
    *(uint64_t*)0x7fff001fefe0 = v8237;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t468;
    *(uint8_t*)0x7fff001fefde = t469;
    *(uint8_t*)0x7fff001fefdd = t470;
    *(uint8_t*)0x7fff001fefdc = t471;
    *(uint8_t*)0x7fff001fefdb = t472;
    *(uint8_t*)0x7fff001fefda = t473;
    *(uint8_t*)0x7fff001fefd9 = t474;
    *(uint64_t*)0x7fff001fefd8 = v8235;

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
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;
```
