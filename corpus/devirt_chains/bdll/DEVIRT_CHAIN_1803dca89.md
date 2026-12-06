# Devirtualized pseudocode — chain bdll_1803dca89

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dca89` |
| seed | `0x5a9cfe87b82e0363` |
| insns_emulated | `3027` |
| expected_insns | `2966` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c42b3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2609 |
| raw mem_writes | 3087 |
| stmts after lifting | 5696 |
| constant-only writes before fold | 4124 |
| constant-only writes after fold  | 4124 |
| byte-stores coalesced | 306 |
| stmts killed by DCE | 2297 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff002003a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4298 - v3909)
    t2 = (v5280 ^ v5276)
    t3 = (v5282 * v5276)
    t4 = (v5293 >> 0x3c)
    t5 = (v5302 >> 0x20)
    t6 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
    t7 = (v5320 ^ v5318)
    t8 = (v5322 * v5318)
    t9 = (v5333 >> 0x3c)
   t10 = (v5342 >> 0x20)
   t11 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t12 = (v5311 ^ v5289)
   t13 = (v5358 * v5276)
   t14 = (v5351 ^ v5329)
   t15 = (v5369 * v5318)
   t16 = (v5365 ^ v5376)
   t17 = concat(0xa75566496b25b7, ((v5395 == 0) ? 0x1 : 0x0))
   t18 = (v5405 ^ v5403)
   t19 = (v5407 * v5403)
   t20 = (v5418 >> 0x3c)
   t21 = (v5427 >> 0x20)
   t22 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
   t23 = (v5436 ^ v5414)
   t24 = (v5443 * v5403)
   t25 = (v5450 ^ v5376)
   t26 = concat(extract<63:8>(v5329), ((v5469 == 0) ? 0x1 : 0x0))
   t27 = (v5278 ^ v5477)
   t28 = (v5479 * v5477)
   t29 = (v5490 >> 0x3c)
   t30 = (v5499 >> 0x20)
   t31 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t32 = (v5508 ^ v5486)
   t33 = (v5515 * v5477)
   t34 = (v5522 ^ v5376)
   t35 = zext<?>(v5533)
   t36 = concat(extract<63:8>(v5534), (((v5469 == 0) ? 0x1 : 0x0) | ((v5395 == 0) ? 0x1 : 0x0)))
   t37 = concat(extract<63:8>(v5486), ((v5551 == 0) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v5534), ((((v5469 == 0) ? 0x1 : 0x0) | ((v5395 == 0) ? 0x1 : 0x0)) | ((v5551 == 0) ? 0x1 : 0x0)))
   t39 = zext<?>(v5567)
   t40 = (v5841 ^ v5837)
   t41 = (v5843 * v5837)
   t42 = (v5854 >> 0x3c)
   t43 = (v5863 >> 0x20)
   t44 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
   t45 = (v5881 ^ v5879)
   t46 = (v5883 * v5879)
   t47 = (v5894 >> 0x3c)
   t48 = (v5903 >> 0x20)
   t49 = (v5905 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
   t50 = (v5872 ^ v5850)
   t51 = (v5919 * v5837)
   t52 = (v5912 ^ v5890)
   t53 = (v5930 * v5879)
   t54 = (v5926 ^ v5937)
   t55 = concat(extract<63:8>(v5329), ((v5984 == 1) ? 0x1 : 0x0))
   t56 = (v5990 ^ v5988)
   t57 = (v5992 * v5988)
   t58 = (v6003 >> 0x3c)
   t59 = (v6012 >> 0x20)
   t60 = (v6014 >> (zext<64>(extract<7:0>(v6005)) & 0x3f))
   t61 = (v6021 ^ v5999)
   t62 = (v6028 * v5988)
   t63 = (v6035 ^ v5937)
   t64 = concat(extract<63:8>(v5999), ((v6054 == 1) ? 0x1 : 0x0))
   t65 = (v6060 ^ v6058)
   t66 = (v6062 * v6058)
   t67 = (v6073 >> 0x3c)
   t68 = (v6082 >> 0x20)
   t69 = (v6084 >> (zext<64>(extract<7:0>(v6075)) & 0x3f))
   t70 = (v6091 ^ v6069)
   t71 = (v6098 * v6058)
   t72 = (v6105 ^ v5937)
   t73 = concat(0x65b951d722aa89, ((v6124 == 1) ? 0x1 : 0x0))
   t74 = (v6130 ^ v6128)
   t75 = (v6132 * v6128)
   t76 = (v6143 >> 0x3c)
   t77 = (v6152 >> 0x20)
   t78 = (v6154 >> (zext<64>(extract<7:0>(v6145)) & 0x3f))
   t79 = (v6161 ^ v6139)
   t80 = (v6168 * v6128)
   t81 = (v6175 ^ v5937)
   t82 = (v6223 + v6215)
   t83 = zext<?>(v6267)
   t84 = concat(extract<63:8>(v6268), (((v6054 == 1) ? 0x1 : 0x0) & ((v5984 == 1) ? 0x1 : 0x0)))
   t85 = concat(extract<63:8>(v6268), ((((v6054 == 1) ? 0x1 : 0x0) & ((v5984 == 1) ? 0x1 : 0x0)) & ((v6124 == 1) ? 0x1 : 0x0)))
   t86 = zext<?>(v6285)
   t87 = concat(extract<63:8>(v5999), (((v6054 == 1) ? 0x1 : 0x0) & ((v6124 == 1) ? 0x1 : 0x0)))
   t88 = concat(extract<63:8>(v5999), ((((v6054 == 1) ? 0x1 : 0x0) & ((v6124 == 1) ? 0x1 : 0x0)) & ((v5984 == 1) ? 0x1 : 0x0)))
   t89 = zext<?>(v6521)
   t90 = concat(0x0, ((v5395 == 0) ? 0x1 : 0x0))
   t91 = concat(0x0, (((v5395 == 0) ? 0x1 : 0x0) | ((v5551 == 0) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((v5395 == 0) ? 0x1 : 0x0) | ((v5551 == 0) ? 0x1 : 0x0)) | ((v5469 == 0) ? 0x1 : 0x0)))
   t93 = zext<?>(v6564)
   t94 = (v6706 - v6704)
   t95 = (v6732 + v6704)
   t96 = (v6764 - v6757)
   t97 = (v6774 + v6766)
   t98 = (v6790 + v6784)
   t99 = (v7813 + v7519)
  t100 = (v7815 - v7766)
  t101 = (v7845 + v7843)
  t102 = zext<?>(v8529)
  t103 = zext<?>(v8590)
  t104 = zext<?>(v8651)
  t105 = zext<?>(v8682)
  t106 = zext<?>(v8803)
  t107 = (v17320 * v17326)
  t108 = (v17328 + v17314)
  t109 = (v17322 + v17342)
  t110 = (v17314 - v17342)
  t111 = (v17326 + v17354)
  t112 = (v17374 + v17354)
  t113 = (v17381 - v17400)
  t114 = (v17412 + v17404)
  t115 = (v17346 + v17400)
  t116 = (v17362 - v17400)
  t117 = (v17541 - v17534)
  t118 = (v17551 + v17543)
  t119 = (v17567 + v17561)
  t120 = concat(extract<63:8>(v17575), 0x0)
  t121 = (v17874 * v17880)
  t122 = (v17882 + v17870)
  t123 = (v17870 + v17880)
  t124 = (v17876 + v17902)
  t125 = (v17894 - v17902)
  t126 = (v17936 + v17906)
  t127 = extract<63:56>(v2059)
  t128 = extract<55:48>(v2059)
  t129 = extract<47:40>(v2059)
  t130 = extract<39:32>(v2059)
  t131 = extract<31:24>(v2059)
  t132 = extract<23:16>(v2059)
  t133 = extract<15:8>(v2059)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2048)
  t149 = extract<55:48>(v2048)
  t150 = extract<47:40>(v2048)
  t151 = extract<39:32>(v2048)
  t152 = extract<31:24>(v2048)
  t153 = extract<23:16>(v2048)
  t154 = extract<15:8>(v2048)
  t155 = extract<63:56>(v2049)
  t156 = extract<55:48>(v2049)
  t157 = extract<47:40>(v2049)
  t158 = extract<39:32>(v2049)
  t159 = extract<31:24>(v2049)
  t160 = extract<23:16>(v2049)
  t161 = extract<15:8>(v2049)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2247)
  t184 = extract<55:48>(v2247)
  t185 = extract<47:40>(v2247)
  t186 = extract<39:32>(v2247)
  t187 = extract<31:24>(v2247)
  t188 = extract<23:16>(v2247)
  t189 = extract<15:8>(v2247)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2057)
  t205 = extract<55:48>(v2057)
  t206 = extract<47:40>(v2057)
  t207 = extract<39:32>(v2057)
  t208 = extract<31:24>(v2057)
  t209 = extract<23:16>(v2057)
  t210 = extract<15:8>(v2057)
  t211 = extract<63:56>(v2820)
  t212 = extract<55:48>(v2820)
  t213 = extract<47:40>(v2820)
  t214 = extract<39:32>(v2820)
  t215 = extract<31:24>(v2820)
  t216 = extract<23:16>(v2820)
  t217 = extract<15:8>(v2820)
  t218 = extract<63:56>(v3000)
  t219 = extract<55:48>(v3000)
  t220 = extract<47:40>(v3000)
  t221 = extract<39:32>(v3000)
  t222 = extract<31:24>(v3000)
  t223 = extract<23:16>(v3000)
  t224 = extract<15:8>(v3000)
  t225 = extract<63:56>(v3013)
  t226 = extract<55:48>(v3013)
  t227 = extract<47:40>(v3013)
  t228 = extract<39:32>(v3013)
  t229 = extract<31:24>(v3013)
  t230 = extract<23:16>(v3013)
  t231 = extract<15:8>(v3013)
  t232 = extract<63:56>(v3026)
  t233 = extract<55:48>(v3026)
  t234 = extract<47:40>(v3026)
  t235 = extract<39:32>(v3026)
  t236 = extract<31:24>(v3026)
  t237 = extract<23:16>(v3026)
  t238 = extract<15:8>(v3026)
  t239 = extract<63:56>(v3039)
  t240 = extract<55:48>(v3039)
  t241 = extract<47:40>(v3039)
  t242 = extract<39:32>(v3039)
  t243 = extract<31:24>(v3039)
  t244 = extract<23:16>(v3039)
  t245 = extract<15:8>(v3039)
  t246 = extract<63:56>(v3065)
  t247 = extract<55:48>(v3065)
  t248 = extract<47:40>(v3065)
  t249 = extract<39:32>(v3065)
  t250 = extract<31:24>(v3065)
  t251 = extract<23:16>(v3065)
  t252 = extract<15:8>(v3065)
  t253 = extract<63:56>(v3078)
  t254 = extract<55:48>(v3078)
  t255 = extract<47:40>(v3078)
  t256 = extract<39:32>(v3078)
  t257 = extract<31:24>(v3078)
  t258 = extract<23:16>(v3078)
  t259 = extract<15:8>(v3078)
  t260 = extract<63:56>(v3130)
  t261 = extract<55:48>(v3130)
  t262 = extract<47:40>(v3130)
  t263 = extract<39:32>(v3130)
  t264 = extract<31:24>(v3130)
  t265 = extract<23:16>(v3130)
  t266 = extract<15:8>(v3130)
  t267 = (v5380 - v5387)
  t268 = ((v5395 == 0) ? 0x1 : 0x0)
  t269 = (v5454 - v5461)
  t270 = ((v5469 == 0) ? 0x1 : 0x0)
  t271 = extract<31:0>(v5471)
  t272 = (v5526 - v5543)
  t273 = ((v5551 == 0) ? 0x1 : 0x0)
  t274 = ((((v5469 == 0) ? 0x1 : 0x0) | ((v5395 == 0) ? 0x1 : 0x0)) | ((v5551 == 0) ? 0x1 : 0x0))
  t275 = zext<?>(v5566)
  t276 = (v5969 - v5976)
  t277 = (v6039 - v6046)
  t278 = (v6109 - v6116)
  t279 = extract<63:56>(v6179)
  t280 = extract<55:48>(v6179)
  t281 = extract<47:40>(v6179)
  t282 = extract<39:32>(v6179)
  t283 = extract<31:24>(v6179)
  t284 = extract<23:16>(v6179)
  t285 = extract<15:8>(v6179)
  t286 = extract<31:0>(v6056)
  t287 = ((((v6054 == 1) ? 0x1 : 0x0) & ((v5984 == 1) ? 0x1 : 0x0)) & ((v6124 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v6284)
  t289 = ((((v6054 == 1) ? 0x1 : 0x0) & ((v6124 == 1) ? 0x1 : 0x0)) & ((v5984 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v6520)
  t291 = ((((v5395 == 0) ? 0x1 : 0x0) | ((v5551 == 0) ? 0x1 : 0x0)) | ((v5469 == 0) ? 0x1 : 0x0))
  t292 = zext<?>(v6563)
  t293 = extract<63:56>(v6736)
  t294 = extract<55:48>(v6736)
  t295 = extract<47:40>(v6736)
  t296 = extract<39:32>(v6736)
  t297 = extract<31:24>(v6736)
  t298 = extract<23:16>(v6736)
  t299 = extract<15:8>(v6736)
  t300 = extract<63:56>(v6798)
  t301 = extract<55:48>(v6798)
  t302 = extract<47:40>(v6798)
  t303 = extract<39:32>(v6798)
  t304 = extract<31:24>(v6798)
  t305 = extract<23:16>(v6798)
  t306 = extract<15:8>(v6798)
  t307 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t308 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t309 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6807, v6808, v6809, v6810, v6811, v6812, v6813, v6814)
  t310 = concat(v6745, v6746, v6747, v6748, v6749, v6750, v6751, v6752, v6685, v6686, v6687, v6688, v6689, v6690, v6691, v6692)
  t311 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t312 = extract<63:56>(v8109)
  t313 = extract<55:48>(v8109)
  t314 = extract<47:40>(v8109)
  t315 = extract<39:32>(v8109)
  t316 = extract<31:24>(v8109)
  t317 = extract<23:16>(v8109)
  t318 = extract<15:8>(v8109)
  t319 = extract<63:56>(v9445)
  t320 = extract<55:48>(v9445)
  t321 = extract<47:40>(v9445)
  t322 = extract<39:32>(v9445)
  t323 = extract<31:24>(v9445)
  t324 = extract<23:16>(v9445)
  t325 = extract<15:8>(v9445)
  t326 = extract<63:56>(v9488)
  t327 = extract<55:48>(v9488)
  t328 = extract<47:40>(v9488)
  t329 = extract<39:32>(v9488)
  t330 = extract<31:24>(v9488)
  t331 = extract<23:16>(v9488)
  t332 = extract<15:8>(v9488)
  t333 = extract<63:56>(v9501)
  t334 = extract<55:48>(v9501)
  t335 = extract<47:40>(v9501)
  t336 = extract<39:32>(v9501)
  t337 = extract<31:24>(v9501)
  t338 = extract<23:16>(v9501)
  t339 = extract<15:8>(v9501)
  t340 = extract<63:56>(v9514)
  t341 = extract<55:48>(v9514)
  t342 = extract<47:40>(v9514)
  t343 = extract<39:32>(v9514)
  t344 = extract<31:24>(v9514)
  t345 = extract<23:16>(v9514)
  t346 = extract<15:8>(v9514)
  t347 = extract<63:56>(v9540)
  t348 = extract<55:48>(v9540)
  t349 = extract<47:40>(v9540)
  t350 = extract<39:32>(v9540)
  t351 = extract<31:24>(v9540)
  t352 = extract<23:16>(v9540)
  t353 = extract<15:8>(v9540)
  t354 = extract<63:56>(v17473)
  t355 = extract<55:48>(v17473)
  t356 = extract<47:40>(v17473)
  t357 = extract<39:32>(v17473)
  t358 = extract<31:24>(v17473)
  t359 = extract<23:16>(v17473)
  t360 = extract<15:8>(v17473)
  t361 = extract<63:56>(v17513)
  t362 = extract<55:48>(v17513)
  t363 = extract<47:40>(v17513)
  t364 = extract<39:32>(v17513)
  t365 = extract<31:24>(v17513)
  t366 = extract<23:16>(v17513)
  t367 = extract<15:8>(v17513)
  t368 = extract<63:56>(v17575)
  t369 = extract<55:48>(v17575)
  t370 = extract<47:40>(v17575)
  t371 = extract<39:32>(v17575)
  t372 = extract<31:24>(v17575)
  t373 = extract<23:16>(v17575)
  t374 = extract<15:8>(v17575)
  t375 = extract<63:56>(v18233)
  t376 = extract<55:48>(v18233)
  t377 = extract<47:40>(v18233)
  t378 = extract<39:32>(v18233)
  t379 = extract<31:24>(v18233)
  t380 = extract<23:16>(v18233)
  t381 = extract<15:8>(v18233)
  t382 = extract<63:56>(v18246)
  t383 = extract<55:48>(v18246)
  t384 = extract<47:40>(v18246)
  t385 = extract<39:32>(v18246)
  t386 = extract<31:24>(v18246)
  t387 = extract<23:16>(v18246)
  t388 = extract<15:8>(v18246)
  t389 = extract<63:56>(v18259)
  t390 = extract<55:48>(v18259)
  t391 = extract<47:40>(v18259)
  t392 = extract<39:32>(v18259)
  t393 = extract<31:24>(v18259)
  t394 = extract<23:16>(v18259)
  t395 = extract<15:8>(v18259)
  t396 = extract<63:56>(v17968)
  t397 = extract<55:48>(v17968)
  t398 = extract<47:40>(v17968)
  t399 = extract<39:32>(v17968)
  t400 = extract<31:24>(v17968)
  t401 = extract<23:16>(v17968)
  t402 = extract<15:8>(v17968)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e10bc2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18098e229: mov rbp, rsp
    rbp = v2783;

    // 0x18098e233: mov r13, r12
    r13 = v2673;

    // 0x18098e236: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18098e241: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18098e24a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18098e256: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18098e25e: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x18098e297: mov r11, r8
    r11 = v2888;

    // 0x18098e2a1: mov rdx, rcx
    rdx = v2892;

    // 0x18098e2a7: mov r8, rdx
    r8 = v2896;

    // 0x18098e2c5: add rdi, r9
    rdi = v2939;

    // 0x18098e2fa: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x18098e306: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x18098e315: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x18098e324: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18098e342: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x18098e351: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x18098e37e: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18098e38d: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18098e399: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x18098e3c3: mov r8, rdx
    r8 = v2896;

    // 0x18098e3dd: add rdi, r9
    rdi = v3202;

    // 0x18098e3fd: mov r8, rdx
    r8 = v2896;

    // 0x18098e417: add rdi, r9
    rdi = v3255;

    // 0x18098e437: mov r8, rdx
    r8 = v2896;

    // 0x18098e451: add rdi, r9
    rdi = v3308;

    // 0x18098e476: mov r8, rdx
    r8 = v2896;

    // 0x18098e490: add rdi, r9
    rdi = v3372;

    // 0x18098e4b5: mov r8, rdx
    r8 = v2896;

    // 0x18098e4cf: add rdi, r9
    rdi = v3436;

    // 0x18098e4f4: mov r8, rdx
    r8 = v2896;

    // 0x18098e50e: add rdi, r9
    rdi = v3500;

    // 0x18098e533: mov r8, rdx
    r8 = v2896;

    // 0x18098e54d: add rdi, r9
    rdi = v3564;

    // 0x18098e572: mov rdi, rdx
    rdi = v2896;

    // 0x18098e58c: add r8, r9
    r8 = v3628;

    // 0x18098e599: mov r9, r10
    r9 = v2848;

    // 0x18098e5ac: mov rbx, r9
    rbx = v3646;

    // 0x18098e600: sub rdx, r9
    rdx = v3736;

    // 0x18098e613: add rdi, r9
    rdi = v3762;

    // 0x18098e61a: add rdi, r8
    rdi = v3770;

    // 0x18098e632: mov rdx, rsi
    rdx = v3792;

    // 0x18098e655: or rdx, rdi
    rdx = v3818;

    // 0x18098e668: imul rcx, rax
    rcx = v3873;

    // 0x18098e687: mov rdx, r14
    rdx = v2846;

    // 0x18098e69a: mov r10, rcx
    r10 = v3887;

    // 0x18098e69d: mov r11, rcx
    r11 = v3887;

    // 0x18098e6a0: xor r10, r9
    r10 = v3929;

    // 0x18098e6a7: mov rcx, r10
    rcx = v3942;

    // 0x18098e6ae: mov rsi, r10
    rsi = v3942;

    // 0x18098e6d6: mov r9, r11
    r9 = v3933;

    // 0x18098e6d9: xor r9, rdx
    r9 = v3992;

    // 0x18098e6e0: mov rcx, r9
    rcx = v4003;

    // 0x18098e6e7: mov r10, r9
    r10 = v4003;

    // 0x18098e6ee: shr r10, cl
    r10 = v4018;

    // 0x18098e705: mov r9, rdi
    r9 = v3909;

    // 0x18098e72f: mov rax, r11
    rax = v3933;

    // 0x18098e739: xor r11, r10
    r11 = v4096;

    // 0x18098e740: mov rcx, r11
    rcx = v4118;

    // 0x18098e747: mov rbx, r11
    rbx = v4118;

    // 0x18098e780: xor rax, r10
    rax = v4198;

    // 0x18098e787: mov rcx, rax
    rcx = v4207;

    // 0x18098e78e: mov rbx, rax
    rbx = v4207;

    // 0x18098e7d0: mov r9, qword ptr [rbp - 0x38]
    r9 = v3130;

    // 0x18098e7d4: sub r9, rdi
    r9 = t1;

    // 0x18098e7d7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3143;

    // 0x18098e7ed: add rcx, r8
    rcx = v4290;

    // 0x18098e7f0: add r9, r8
    r9 = v4290;

    // 0x18098e7f6: mov r15, qword ptr [rbp - 0x60]
    r15 = v2890;

    // 0x18098e7fe: sub r9, rcx
    r9 = v4345;

    // 0x18098e801: add rdx, rcx
    rdx = v4353;

    // 0x18098e808: add rdx, r9
    rdx = v4375;

    // 0x18098e815: mov r11, qword ptr [rbp - 0x98]
    r11 = v3390;

    // 0x18098e81c: mov r8, r11
    r8 = v4397;

    // 0x18098e81f: xor r8, rax
    r8 = v4395;

    // 0x18098e826: mov rcx, r8
    rcx = v4408;

    // 0x18098e82d: mov rdi, r8
    rdi = v4408;

    // 0x18098e844: mov r10, r11
    r10 = v4397;

    // 0x18098e847: xor r10, r9
    r10 = v4444;

    // 0x18098e84e: mov rcx, r10
    rcx = v4455;

    // 0x18098e855: mov r8, r10
    r8 = v4455;

    // 0x18098e877: mov r10, r11
    r10 = v4397;

    // 0x18098e87a: mov rbx, r11
    rbx = v4397;

    // 0x18098e87d: xor r10, r9
    r10 = v4506;

    // 0x18098e884: mov rcx, r10
    rcx = v4519;

    // 0x18098e88b: mov r11, r10
    r11 = v4519;

    // 0x18098e8c3: mov r10, rbx
    r10 = v4510;

    // 0x18098e8c6: mov r14, rbx
    r14 = v4510;

    // 0x18098e8c9: xor r10, r9
    r10 = v4585;

    // 0x18098e8d0: mov rcx, r10
    rcx = v4598;

    // 0x18098e8d7: mov r11, r10
    r11 = v4598;

    // 0x18098e90a: mov r9, r14
    r9 = v4589;

    // 0x18098e90d: xor r9, r8
    r9 = v4670;

    // 0x18098e914: mov rcx, r9
    rcx = v4681;

    // 0x18098e91b: mov r10, r9
    r10 = v4681;

    // 0x18098e95b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3933;

    // 0x18098e962: xor rdi, rdx
    rdi = v4751;

    // 0x18098e969: mov rcx, rdi
    rcx = v4762;

    // 0x18098e970: mov r9, rdi
    r9 = v4762;

    // 0x18098e977: shr r9, cl
    r9 = v4777;

    // 0x18098e98b: mov rdi, r9
    rdi = v4813;

    // 0x18098e9ac: sub r12, r8
    r12 = v4842;

    // 0x18098e9c1: add r12, r8
    r12 = v4798;

    // 0x18098e9c4: sub rdi, r12
    rdi = v4820;

    // 0x18098e9d1: mov r9, r14
    r9 = v4747;

    // 0x18098e9d4: xor r9, r8
    r9 = v4904;

    // 0x18098e9db: mov rcx, r9
    rcx = v4915;

    // 0x18098e9e2: mov rdx, r9
    rdx = v4915;

    // 0x18098ea0a: mov r9, r14
    r9 = v4747;

    // 0x18098ea0d: xor r9, r8
    r9 = v4965;

    // 0x18098ea14: mov rcx, r9
    rcx = v4976;

    // 0x18098ea1b: mov rdi, r9
    rdi = v4976;

    // 0x18098ea66: mov r8, r14
    r8 = v4747;

    // 0x18098ea69: xor r8, rdx
    r8 = v5097;

    // 0x18098ea70: mov rcx, r8
    rcx = v5108;

    // 0x18098ea77: mov r9, r8
    r9 = v5108;

    // 0x18098eaaa: mov r8, r14
    r8 = v4747;

    // 0x18098eab4: xor r8, rdx
    r8 = v5181;

    // 0x18098eabb: mov rcx, r8
    rcx = v5203;

    // 0x18098eac2: mov r9, r8
    r9 = v5203;

    // 0x18098eaf8: mov rax, qword ptr [rbp - 0x38]
    rax = v3130;

    // 0x18098eafc: mov rbx, rax
    rbx = v5278;

    // 0x18098eaff: xor rbx, r9
    rbx = t2;

    // 0x18098eb02: imul rbx, r9
    rbx = t3;

    // 0x18098eb06: mov rcx, rbx
    rcx = v5289;

    // 0x18098eb09: shr rcx, 0x3c
    rcx = t4;

    // 0x18098eb0d: mov r8, rbx
    r8 = v5289;

    // 0x18098eb10: shr r8, 0x20
    r8 = t5;

    // 0x18098eb14: shr r8, cl
    r8 = t6;

    // 0x18098eb21: mov r13, rax
    r13 = v5278;

    // 0x18098eb24: xor r13, r15
    r13 = t7;

    // 0x18098eb27: imul r13, r15
    r13 = t8;

    // 0x18098eb2b: mov rcx, r13
    rcx = v5329;

    // 0x18098eb2e: shr rcx, 0x3c
    rcx = t9;

    // 0x18098eb32: mov rdx, r13
    rdx = v5329;

    // 0x18098eb35: shr rdx, 0x20
    rdx = t10;

    // 0x18098eb39: shr rdx, cl
    rdx = t11;

    // 0x18098eb3c: xor r8, rbx
    r8 = t12;

    // 0x18098eb3f: imul r8, r9
    r8 = t13;

    // 0x18098eb43: xor rdx, r13
    rdx = t14;

    // 0x18098eb46: imul rdx, r15
    rdx = t15;

    // 0x18098eb4a: xor r8, rdx
    r8 = t16;

    // 0x18098eb5a: setne r15b
    r15 = t17;

    // 0x18098eb6c: mov r9, rax
    r9 = v5278;

    // 0x18098eb6f: xor r9, r8
    r9 = t18;

    // 0x18098eb72: imul r9, r8
    r9 = t19;

    // 0x18098eb76: mov rcx, r9
    rcx = v5414;

    // 0x18098eb79: shr rcx, 0x3c
    rcx = t20;

    // 0x18098eb7d: mov rbx, r9
    rbx = v5414;

    // 0x18098eb80: shr rbx, 0x20
    rbx = t21;

    // 0x18098eb84: shr rbx, cl
    rbx = t22;

    // 0x18098eb87: xor rbx, r9
    rbx = t23;

    // 0x18098eb8a: imul rbx, r8
    rbx = t24;

    // 0x18098eb8e: xor rbx, rdx
    rbx = t25;

    // 0x18098eb9e: setne r13b
    r13 = t26;

    // 0x18098ebb0: xor rax, r8
    rax = t27;

    // 0x18098ebb3: imul rax, r8
    rax = t28;

    // 0x18098ebb7: mov rcx, rax
    rcx = v5486;

    // 0x18098ebba: shr rcx, 0x3c
    rcx = t29;

    // 0x18098ebbe: mov rbx, rax
    rbx = v5486;

    // 0x18098ebc1: shr rbx, 0x20
    rbx = t30;

    // 0x18098ebc5: shr rbx, cl
    rbx = t31;

    // 0x18098ebc8: xor rbx, rax
    rbx = t32;

    // 0x18098ebcb: imul rbx, r8
    rbx = t33;

    // 0x18098ebcf: xor rbx, rdx
    rbx = t34;

    // 0x18098ebd2: mov ecx, r13d
    rcx = t35;

    // 0x18098ebd5: or cl, r15b
    rcx = t36;

    // 0x18098ebe5: setne al
    rax = t37;

    // 0x18098ebeb: or cl, al
    rcx = t38;

    // 0x18098ebed: movzx edx, cl
    rdx = t39;

    // 0x18098ebff: xor r14, r8
    r14 = v5584;

    // 0x18098ec06: mov rcx, r14
    rcx = v5593;

    // 0x18098ec0d: mov rsi, r14
    rsi = v5593;

    // 0x18098ec21: mov rbx, rcx
    rbx = v5633;

    // 0x18098ec2b: mov rdx, rsi
    rdx = v5649;

    // 0x18098ec2e: mov rax, qword ptr [rbp - 0x10]
    rax = v3664;

    // 0x18098ec3d: mov r14, qword ptr [rbp - 0x88]
    r14 = v4813;

    // 0x18098ec58: mov rcx, rdx
    rcx = v5691;

    // 0x18098ec5b: sub rcx, r12
    rcx = v5709;

    // 0x18098ec61: sub rcx, r10
    rcx = v5719;

    // 0x18098ec71: add r10, r12
    r10 = v4888;

    // 0x18098ec7f: add r10, rdx
    r10 = v5771;

    // 0x18098ec82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3719;

    // 0x18098ec96: sub rdi, r10
    rdi = v5792;

    // 0x18098ecae: sub r15, r10
    r15 = v5819;

    // 0x18098ecb1: sub r15, rdi
    r15 = v5821;

    // 0x18098ecbe: mov r11, qword ptr [rbp - 0x28]
    r11 = v2820;

    // 0x18098ecc2: mov r9, r11
    r9 = v5839;

    // 0x18098ecc5: xor r9, r8
    r9 = t40;

    // 0x18098ecc8: imul r9, r8
    r9 = t41;

    // 0x18098eccc: mov rcx, r9
    rcx = v5850;

    // 0x18098eccf: shr rcx, 0x3c
    rcx = t42;

    // 0x18098ecd3: mov rdx, r9
    rdx = v5850;

    // 0x18098ecd6: shr rdx, 0x20
    rdx = t43;

    // 0x18098ecda: shr rdx, cl
    rdx = t44;

    // 0x18098ece7: mov rax, r11
    rax = v5839;

    // 0x18098ecea: xor rax, rbx
    rax = t45;

    // 0x18098eced: imul rax, rbx
    rax = t46;

    // 0x18098ecf1: mov rcx, rax
    rcx = v5890;

    // 0x18098ecf4: shr rcx, 0x3c
    rcx = t47;

    // 0x18098ecf8: mov rsi, rax
    rsi = v5890;

    // 0x18098ecfb: shr rsi, 0x20
    rsi = t48;

    // 0x18098ecff: shr rsi, cl
    rsi = t49;

    // 0x18098ed02: xor rdx, r9
    rdx = t50;

    // 0x18098ed05: imul rdx, r8
    rdx = t51;

    // 0x18098ed09: xor rsi, rax
    rsi = t52;

    // 0x18098ed0c: imul rsi, rbx
    rsi = t53;

    // 0x18098ed16: mov r12, r14
    r12 = v5783;

    // 0x18098ed25: xor rdx, rsi
    rdx = t54;

    // 0x18098ed35: sete r13b
    r13 = t55;

    // 0x18098ed43: mov rdx, r11
    rdx = v5839;

    // 0x18098ed46: xor rdx, rax
    rdx = t56;

    // 0x18098ed49: imul rdx, rax
    rdx = t57;

    // 0x18098ed4d: mov rcx, rdx
    rcx = v5999;

    // 0x18098ed50: shr rcx, 0x3c
    rcx = t58;

    // 0x18098ed54: mov r8, rdx
    r8 = v5999;

    // 0x18098ed57: shr r8, 0x20
    r8 = t59;

    // 0x18098ed5b: shr r8, cl
    r8 = t60;

    // 0x18098ed5e: xor r8, rdx
    r8 = t61;

    // 0x18098ed61: imul r8, rax
    r8 = t62;

    // 0x18098ed65: xor r8, rsi
    r8 = t63;

    // 0x18098ed75: sete dl
    rdx = t64;

    // 0x18098ed82: mov r8, r11
    r8 = v5839;

    // 0x18098ed85: xor r8, rax
    r8 = t65;

    // 0x18098ed88: imul r8, rax
    r8 = t66;

    // 0x18098ed8c: mov rcx, r8
    rcx = v6069;

    // 0x18098ed8f: shr rcx, 0x3c
    rcx = t67;

    // 0x18098ed93: mov r9, r8
    r9 = v6069;

    // 0x18098ed96: shr r9, 0x20
    r9 = t68;

    // 0x18098ed9a: shr r9, cl
    r9 = t69;

    // 0x18098ed9d: xor r9, r8
    r9 = t70;

    // 0x18098eda0: imul r9, rax
    r9 = t71;

    // 0x18098eda4: xor r9, rsi
    r9 = t72;

    // 0x18098edb4: sete bl
    rbx = t73;

    // 0x18098edc1: mov r9, r11
    r9 = v5839;

    // 0x18098edc4: xor r9, rax
    r9 = t74;

    // 0x18098edc7: imul r9, rax
    r9 = t75;

    // 0x18098edcb: mov rcx, r9
    rcx = v6139;

    // 0x18098edce: shr rcx, 0x3c
    rcx = t76;

    // 0x18098edd2: mov r8, r9
    r8 = v6139;

    // 0x18098edd5: shr r8, 0x20
    r8 = t77;

    // 0x18098edd9: shr r8, cl
    r8 = t78;

    // 0x18098eddc: xor r8, r9
    r8 = t79;

    // 0x18098eddf: imul r8, rax
    r8 = t80;

    // 0x18098ede3: xor r8, rsi
    r8 = t81;

    // 0x18098eded: mov rax, r8
    rax = v6179;

    // 0x18098edf0: sub rax, r10
    rax = v6197;

    // 0x18098edf3: sub rax, rdi
    rax = v6199;

    // 0x18098edf6: sub rax, r15
    rax = v6207;

    // 0x18098ee03: add rcx, rax
    rcx = t82;

    // 0x18098ee06: add r10, qword ptr [rbp - 0xa8]
    r10 = v2807;

    // 0x18098ee0d: add r10, rdi
    r10 = v6233;

    // 0x18098ee10: add r10, r15
    r10 = v6241;

    // 0x18098ee20: mov eax, edx
    rax = t83;

    // 0x18098ee22: and al, r13b
    rax = t84;

    // 0x18098ee25: and al, bl
    rax = t85;

    // 0x18098ee27: movzx eax, al
    rax = t86;

    // 0x18098ee2a: mov r8, r12
    r8 = v5950;

    // 0x18098ee34: mov rdi, rax
    rdi = v6290;

    // 0x18098ee3b: add rsi, rcx
    rsi = v6259;

    // 0x18098ee45: mov rax, r11
    rax = v5839;

    // 0x18098ee48: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3454;

    // 0x18098ee4f: sub rax, rcx
    rax = v6333;

    // 0x18098ee52: mov r12, qword ptr [rbp - 0x68]
    r12 = v5802;

    // 0x18098ee56: or r12, r14
    r12 = v5952;

    // 0x18098ee59: or r12, rdi
    r12 = v6301;

    // 0x18098ee5c: mov rdi, r12
    rdi = v6354;

    // 0x18098ee5f: or rdi, qword ptr [rbp - 0x80]
    rdi = v4871;

    // 0x18098ee63: or rdi, qword ptr [rbp - 0x78]
    rdi = v5027;

    // 0x18098ee67: or rdi, qword ptr [rbp - 0x50]
    rdi = v5753;

    // 0x18098ee73: add rax, rcx
    rax = v6335;

    // 0x18098ee76: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2805;

    // 0x18098ee8b: mov r9, qword ptr [rbp - 0x100]
    r9 = v2987;

    // 0x18098ee92: sub r9, r14
    r9 = v6435;

    // 0x18098ee9a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2974;

    // 0x18098eea1: sbb rdi, r11
    rdi = v6447;

    // 0x18098eeae: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3664;

    // 0x18098eeb5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2890;

    // 0x18098eec1: mov rcx, r8
    rcx = v6288;

    // 0x18098eec9: and dl, bl
    rdx = t87;

    // 0x18098eecb: and dl, r13b
    rdx = t88;

    // 0x18098eece: movzx edx, dl
    rdx = t89;

    // 0x18098eeda: mov al, byte ptr [rbp - 2]
    rax = t90;

    // 0x18098eedd: or al, byte ptr [rbp - 1]
    rax = t91;

    // 0x18098eee0: or al, byte ptr [rbp - 3]
    rax = t92;

    // 0x18098eee3: movzx r8d, al
    r8 = t93;

    // 0x18098eef5: mov rax, qword ptr [rbp - 0x30]
    rax = v5084;

    // 0x18098ef0e: add rdx, rdi
    rdx = v6638;

    // 0x18098ef11: add rax, r14
    rax = v6433;

    // 0x18098ef17: mov r14, qword ptr [rbp - 0x58]
    r14 = v2805;

    // 0x18098ef2a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3130;

    // 0x18098ef2e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3000;

    // 0x18098ef35: sub rcx, rdx
    rcx = t94;

    // 0x18098ef3f: or rax, qword ptr [rbp - 0x48]
    rax = v6718;

    // 0x18098ef43: imul rcx, rax
    rcx = v6708;

    // 0x18098ef47: add rcx, rdx
    rcx = t95;

    // 0x18098ef5c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3013;

    // 0x18098ef63: sub rcx, rdx
    rcx = t96;

    // 0x18098ef70: add rsi, rcx
    rsi = t97;

    // 0x18098ef73: imul rsi, rax
    rsi = v6776;

    // 0x18098ef84: add rax, rsi
    rax = t98;

    // 0x18098ef8e: mov rax, qword ptr [rbp - 0x138]
    rax = v3026;

    // 0x18098ef95: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3792;

    // 0x18098ef9c: sub rax, r11
    rax = v6817;

    // 0x18098ef9f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6377;

    // 0x18098efa7: add rax, r11
    rax = v6819;

    // 0x18098efb1: mov rax, qword ptr [rbp - 0x140]
    rax = v3039;

    // 0x18098efb8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3326;

    // 0x18098efbf: sub rax, rcx
    rax = v6854;

    // 0x18098efc6: add rax, rcx
    rax = v6856;

    // 0x18098efda: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3052;

    // 0x18098efe5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3582;

    // 0x18098efec: sub rsi, rcx
    rsi = v6891;

    // 0x18098efef: mov r8, qword ptr [rbp - 0x78]
    r8 = v5027;

    // 0x18098eff3: mov rax, r8
    rax = v6907;

    // 0x18098eff6: mov r9, qword ptr [rbp - 0x80]
    r9 = v4871;

    // 0x18098effa: or rax, r9
    rax = v6911;

    // 0x18098effd: mov rdi, rax
    rdi = v6913;

    // 0x18098f004: sub rdx, rcx
    rdx = v6893;

    // 0x18098f00b: sub rdx, rdi
    rdx = v6926;

    // 0x18098f00e: sub rsi, rdi
    rsi = v6899;

    // 0x18098f011: mov r15, qword ptr [rbp - 0x50]
    r15 = v5753;

    // 0x18098f019: add r10, rdx
    r10 = v6954;

    // 0x18098f01c: sub rsi, rdx
    rsi = v6944;

    // 0x18098f023: add rsi, r10
    rsi = v6958;

    // 0x18098f02d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3065;

    // 0x18098f034: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3518;

    // 0x18098f03b: sub rcx, rdi
    rcx = v6997;

    // 0x18098f03e: mov rdx, rcx
    rdx = v7001;

    // 0x18098f045: add rdi, rdx
    rdi = v7011;

    // 0x18098f048: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4747;

    // 0x18098f04f: mov rsi, rbx
    rsi = v7023;

    // 0x18098f052: sub rsi, rdi
    rsi = v7025;

    // 0x18098f055: mov r10, rdi
    r10 = v7015;

    // 0x18098f058: mov rdi, r15
    rdi = v6952;

    // 0x18098f05b: or rdi, r8
    rdi = v6907;

    // 0x18098f062: sub rcx, rdx
    rcx = v7001;

    // 0x18098f065: add r10, rdi
    r10 = v7046;

    // 0x18098f068: sub rcx, rdi
    rcx = v7050;

    // 0x18098f06f: add rcx, r10
    rcx = v7058;

    // 0x18098f079: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3723;

    // 0x18098f080: sub r11, rdx
    r11 = v6819;

    // 0x18098f083: or rax, r15
    rax = v6952;

    // 0x18098f08a: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3078;

    // 0x18098f091: sub rcx, rdx
    rcx = v7118;

    // 0x18098f094: add rdx, rax
    rdx = v7114;

    // 0x18098f097: sub rcx, rax
    rcx = v7120;

    // 0x18098f09e: add rcx, rdx
    rcx = v7128;

    // 0x18098f0a1: mov rax, rcx
    rax = v7148;

    // 0x18098f0ae: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3104;

    // 0x18098f0b5: sub rdx, rcx
    rdx = v7162;

    // 0x18098f0bd: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3091;

    // 0x18098f0c4: sbb rdi, rsi
    rdi = v7174;

    // 0x18098f0ce: mov r10, qword ptr [rbp - 0x30]
    r10 = v6620;

    // 0x18098f0d2: mov rax, r10
    rax = v7195;

    // 0x18098f0dc: add rdx, rdi
    rdx = v7204;

    // 0x18098f0df: add rax, rcx
    rax = v7160;

    // 0x18098f0fd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3933;

    // 0x18098f108: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3117;

    // 0x18098f10f: sub rax, rdx
    rax = v7258;

    // 0x18098f112: mov r13, r9
    r13 = v6911;

    // 0x18098f119: add rdx, rax
    rdx = v7274;

    // 0x18098f12a: sub rsi, rdx
    rsi = v7256;

    // 0x18098f12d: mov r11, r8
    r11 = v6907;

    // 0x18098f134: sub rcx, rdx
    rcx = v7288;

    // 0x18098f137: mov r8, rbx
    r8 = v7023;

    // 0x18098f13a: mov rdi, rbx
    rdi = v7023;

    // 0x18098f13d: sub rdi, rdx
    rdi = v7316;

    // 0x18098f140: add rdx, rsi
    rdx = v7302;

    // 0x18098f143: sub rcx, rsi
    rcx = v7306;

    // 0x18098f146: add rax, rsi
    rax = v7302;

    // 0x18098f149: sub rdi, rsi
    rdi = v7318;

    // 0x18098f150: add rdx, rcx
    rdx = v7358;

    // 0x18098f153: add rax, rcx
    rax = v7358;

    // 0x18098f156: sub rdi, rcx
    rdi = v7350;

    // 0x18098f15c: mov rcx, rax
    rcx = v7386;

    // 0x18098f15f: mov r9, qword ptr [rbp - 0x68]
    r9 = v5802;

    // 0x18098f167: add rdx, rcx
    rdx = v7398;

    // 0x18098f16a: sub rdi, rcx
    rdi = v7378;

    // 0x18098f16d: sub rax, rcx
    rax = v7386;

    // 0x18098f175: add rdx, rdi
    rdx = v7426;

    // 0x18098f178: sub rax, rdi
    rax = v7418;

    // 0x18098f17b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6290;

    // 0x18098f183: add rax, rdx
    rax = v7430;

    // 0x18098f18d: mov rax, qword ptr [rbp - 0x38]
    rax = v3130;

    // 0x18098f191: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3390;

    // 0x18098f198: sub rax, rcx
    rax = v7471;

    // 0x18098f1a0: add rax, rcx
    rax = v7473;

    // 0x18098f1aa: mov rdi, r8
    rdi = v7314;

    // 0x18098f1be: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2807;

    // 0x18098f1c5: mov rdx, r10
    rdx = v7519;

    // 0x18098f1c8: sub rdx, r8
    rdx = v7521;

    // 0x18098f1dc: mov r12, r13
    r12 = v7272;

    // 0x18098f1f2: sub rax, rcx
    rax = v7512;

    // 0x18098f1f5: add rax, rdi
    rax = v7579;

    // 0x18098f1f8: sub rdx, rsi
    rdx = v7523;

    // 0x18098f1fb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5676;

    // 0x18098f210: sub rsi, rax
    rsi = v7613;

    // 0x18098f213: mov rdi, rsi
    rdi = v7625;

    // 0x18098f227: mov r13, r15
    r13 = v6952;

    // 0x18098f22a: sub rdx, rax
    rdx = v7595;

    // 0x18098f22d: sub rdx, rsi
    rdx = v7651;

    // 0x18098f23d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3143;

    // 0x18098f244: sub rdx, rcx
    rdx = v7677;

    // 0x18098f247: add rcx, rax
    rcx = v7621;

    // 0x18098f24a: sub rdx, rax
    rdx = v7679;

    // 0x18098f24d: add rcx, rsi
    rcx = v7645;

    // 0x18098f250: sub rdx, rsi
    rdx = v7695;

    // 0x18098f257: mov r15, r9
    r15 = v7396;

    // 0x18098f25a: add rcx, rdi
    rcx = v7719;

    // 0x18098f25d: sub rdx, rdi
    rdx = v7711;

    // 0x18098f264: add rdx, rcx
    rdx = v7725;

    // 0x18098f27c: mov r9, qword ptr [rbp - 0x178]
    r9 = v2833;

    // 0x18098f2ab: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6179;

    // 0x18098f2b2: add rcx, r10
    rcx = t99;

    // 0x18098f2b9: sub rcx, rax
    rcx = t100;

    // 0x18098f2bc: sub rcx, rsi
    rcx = v7827;

    // 0x18098f2bf: mov r10, rcx
    r10 = v7835;

    // 0x18098f2cc: add rcx, r10
    rcx = t101;

    // 0x18098f2cf: add rsi, rax
    rsi = v7766;

    // 0x18098f2e3: add rax, rcx
    rax = v7865;

    // 0x18098f2ed: add rdx, qword ptr [rbp - 0xe0]
    rdx = v7779;

    // 0x18098f305: mov r8, r12
    r8 = v7545;

    // 0x18098f324: add rcx, r8
    rcx = v7929;

    // 0x18098f32b: sub r8, rcx
    r8 = v7925;

    // 0x18098f338: add rdx, r8
    rdx = v7951;

    // 0x18098f33f: sub r8, rdx
    r8 = v7943;

    // 0x18098f34c: add rsi, r8
    rsi = v7973;

    // 0x18098f353: sub r8, rsi
    r8 = v7965;

    // 0x18098f360: add rdi, r8
    rdi = v7995;

    // 0x18098f368: sub r8, rdi
    r8 = v7987;

    // 0x18098f36b: mov r10, r8
    r10 = v8009;

    // 0x18098f378: add r8, r10
    r8 = v8019;

    // 0x18098f37f: add rax, r9
    rax = v7773;

    // 0x18098f382: add rax, rcx
    rax = v8033;

    // 0x18098f385: add rax, rdx
    rax = v8041;

    // 0x18098f388: add rax, rsi
    rax = v8049;

    // 0x18098f38b: add rax, rdi
    rax = v8057;

    // 0x18098f38e: add rax, r8
    rax = v8065;

    // 0x18098f3a5: mov r12, r14
    r12 = v6671;

    // 0x18098f3af: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7877;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7896;

    // 0x180390c4e: mov rsp, r12
    rsp = v8099;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t102;
    zmm0 = t103;
    zmm0 = t104;
    zmm0 = t105;
    zmm0 = t106;

    // 0x180390c85: mov r12, rsp
    r12 = v8916;

    // 0x181735e2a: mov rbp, rsp
    rbp = v9008;

    // 0x181735e3c: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v8969;

    // 0x181735e67: mov rbx, rcx
    rbx = v9065;

    // 0x181735e79: sub rax, r11
    rax = v9071;

    // 0x181735e8d: mov rdi, r14
    rdi = v9069;

    // 0x181735e90: xor rdi, rdx
    rdi = v9092;

    // 0x181735e97: mov rcx, rdi
    rcx = v9103;

    // 0x181735e9e: mov rsi, rdi
    rsi = v9103;

    // 0x181735ea8: imul rax, rbx
    rax = v9073;

    // 0x181735ebd: mov r8, r14
    r8 = v9069;

    // 0x181735ec0: xor r8, rdi
    r8 = v9147;

    // 0x181735ec7: mov rcx, r8
    rcx = v9158;

    // 0x181735ece: mov rdx, r8
    rdx = v9158;

    // 0x181735ef9: mov r8, r14
    r8 = v9069;

    // 0x181735efc: xor r8, rsi
    r8 = v9214;

    // 0x181735f03: mov rcx, r8
    rcx = v9225;

    // 0x181735f0a: mov r9, r8
    r9 = v9225;

    // 0x181735f2d: or rcx, rdi
    rcx = v9207;

    // 0x181735f3e: mov r8, r14
    r8 = v9069;

    // 0x181735f41: xor r8, rdi
    r8 = v9297;

    // 0x181735f48: mov rcx, r8
    rcx = v9308;

    // 0x181735f4f: mov r9, r8
    r9 = v9308;

    // 0x181735f81: mov r8, r14
    r8 = v9069;

    // 0x181735f84: xor r8, rdi
    r8 = v9374;

    // 0x181735f8b: mov rcx, r8
    rcx = v9385;

    // 0x181735f92: mov r9, r8
    r9 = v9385;

    // 0x181735fb2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181735fda: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6736;

    // 0x181735fe6: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6798;

    // 0x181735ff5: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181736013: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181736040: mov r8, qword ptr [r12]
    r8 = v8948;

    // 0x181736052: mov rsi, r15
    rsi = v9032;

    // 0x181736070: imul rdx, r10
    rdx = v9615;

    // 0x181736084: mov r11, rbx
    r11 = v9067;

    // 0x181736087: imul rcx, rbx
    rcx = v9631;

    // 0x1817360af: mov r9, rsi
    r9 = v9594;

    // 0x1817360bf: mov rsi, rdi
    rsi = v9613;

    // 0x1817360c6: imul rdx, r10
    rdx = v9699;

    // 0x1817360cd: mov rdi, r15
    rdi = v9621;

    // 0x1817360d6: imul rcx, rbx
    rcx = v9715;

    // 0x18173610f: mov r15, rsi
    r15 = v9697;

    // 0x181736112: imul rbx, r10
    rbx = v9777;

    // 0x18173611f: imul rcx, r11
    rcx = v9793;

    // 0x18173614a: imul rsi, r10
    rsi = v9851;

    // 0x181736151: mov rbx, rdi
    rbx = v9713;

    // 0x18173615a: imul rcx, r11
    rcx = v9873;

    // 0x181736172: mov rsi, r9
    rsi = v9685;

    // 0x181736186: imul rdi, r10
    rdi = v9933;

    // 0x181736193: imul rdx, r11
    rdx = v9947;

    // 0x1817361bf: imul rdi, r10
    rdi = v10005;

    // 0x1817361cc: imul rdx, r11
    rdx = v10019;

    // 0x1817361e4: mov rdi, r9
    rdi = v9685;

    // 0x18173620d: add r8, r13
    r8 = v9579;

    // 0x181736217: mov rax, r15
    rax = v9779;

    // 0x18173621a: mov rcx, r14
    rcx = v9069;

    // 0x18173621d: sub rax, r14
    rax = v10135;

    // 0x181736220: imul rax, r10
    rax = v10139;

    // 0x181736224: mov r8, rbx
    r8 = v9871;

    // 0x181736227: mov rdx, rbx
    rdx = v9871;

    // 0x18173622a: sub rdx, r14
    rdx = v10153;

    // 0x181736230: add rax, r14
    rax = v10147;

    // 0x18173623a: mov rsi, r11
    rsi = v9647;

    // 0x18173623d: imul rdx, r11
    rdx = v10163;

    // 0x181736252: mov rax, r14
    rax = v9069;

    // 0x181736258: mov r14, rax
    r14 = v10211;

    // 0x18173625f: mov r9, rcx
    r9 = v10137;

    // 0x18173626a: mov r13, rcx
    r13 = v10137;

    // 0x18173627e: mov rcx, r9
    rcx = v10233;

    // 0x181736289: or r11, rax
    r11 = v10255;

    // 0x181736293: mov rax, r15
    rax = v9779;

    // 0x181736296: mov rbx, r15
    rbx = v9779;

    // 0x18173629c: imul rax, r10
    rax = v10311;

    // 0x1817362a7: mov r9, r10
    r9 = v9414;

    // 0x1817362b1: mov r10, r8
    r10 = v10151;

    // 0x1817362ba: imul r10, rsi
    r10 = v10357;

    // 0x1817362c5: mov r8, rsi
    r8 = v10190;

    // 0x1817362e3: mov r11, rcx
    r11 = v10272;

    // 0x1817362f1: or rdx, rax
    rdx = v10408;

    // 0x1817362f4: mov rdi, rdx
    rdi = v10453;

    // 0x1817362f7: mov r15, qword ptr [rbp - 0x130]
    r15 = v9745;

    // 0x181736301: mov r14, qword ptr [rbp - 0x138]
    r14 = v9663;

    // 0x181736316: mov rcx, r14
    rcx = v10466;

    // 0x181736330: mov r13, rdx
    r13 = v10530;

    // 0x181736358: mov r15, rbx
    r15 = v10309;

    // 0x181736362: imul r15, r9
    r15 = v10612;

    // 0x181736377: imul rax, r8
    rax = v10645;

    // 0x181736382: mov rdi, r8
    rdi = v10380;

    // 0x1817363fe: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10137;

    // 0x18173642a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9813;

    // 0x181736439: or rdx, rax
    rdx = v10897;

    // 0x181736444: mov r11, qword ptr [rbp - 0x10]
    r11 = v10211;

    // 0x181736448: mov rcx, r11
    rcx = v10958;

    // 0x181736464: add rax, rcx
    rax = v10971;

    // 0x181736467: mov rcx, rax
    rcx = v10979;

    // 0x181736479: mov r9, r8
    r9 = v10926;

    // 0x18173647c: mov r8, rcx
    r8 = v10987;

    // 0x181736497: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v11052;

    // 0x1817364b3: imul rcx, rdi
    rcx = v11085;

    // 0x1817364cd: mov rdx, r8
    rdx = v11019;

    // 0x1817364fa: mov r8, rcx
    r8 = v11206;

    // 0x181736504: mov rdi, rdx
    rdi = v11135;

    // 0x181736548: mov r14, rdx
    r14 = v11330;

    // 0x181736570: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9893;

    // 0x181736581: mov rax, qword ptr [rbp - 0x100]
    rax = v9967;

    // 0x1817365a2: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10137;

    // 0x1817365bd: mov r11, qword ptr [rbp - 0x58]
    r11 = v10272;

    // 0x1817365cb: or rsi, rcx
    rsi = v11446;

    // 0x1817365ce: mov r12, rsi
    r12 = v11480;

    // 0x1817365fb: mov rsi, rcx
    rsi = v11551;

    // 0x18173662a: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v11639;

    // 0x181736646: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10380;

    // 0x18173664a: imul rdi, rcx
    rdi = v11672;

    // 0x1817366cb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10039;

    // 0x1817366ff: mov rax, qword ptr [rbp - 0xf8]
    rax = v10082;

    // 0x181736706: mov r9, qword ptr [rbp - 0x88]
    r9 = v10171;

    // 0x18173670d: mov r11, qword ptr [rbp - 0x120]
    r11 = v10192;

    // 0x18173671c: or r8, rdi
    r8 = v11910;

    // 0x18173671f: mov r15, r8
    r15 = v11959;

    // 0x181736722: mov r8, qword ptr [rbp - 0x128]
    r8 = v9030;

    // 0x181736729: mov rdi, r8
    rdi = v11968;

    // 0x181736752: add r8, rdi
    r8 = v11988;

    // 0x181736755: mov rdi, r8
    rdi = v12010;

    // 0x18173675b: mov r11, rbx
    r11 = v11870;

    // 0x18173676b: mov r14, rdi
    r14 = v12018;

    // 0x181736784: mov r12, rax
    r12 = v12083;

    // 0x18173678e: mov rax, r14
    rax = v12050;

    // 0x181736795: mov r9, rax
    r9 = v12105;

    // 0x1817367d4: mov r12, qword ptr [rbp - 0xa0]
    r12 = v9414;

    // 0x1817367db: imul r9, r12
    r9 = v12198;

    // 0x1817367f3: imul rdi, rcx
    rdi = v12233;

    // 0x18173686b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10289;

    // 0x181736872: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10319;

    // 0x181736881: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10365;

    // 0x18173689b: mov rax, qword ptr [rbp - 0xd8]
    rax = v10137;

    // 0x1817368b7: mov r8, qword ptr [rbp - 0x58]
    r8 = v10272;

    // 0x1817368bf: mov rax, qword ptr [rbp - 0x20]
    rax = v10460;

    // 0x1817368c3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10620;

    // 0x1817368d5: or r8, rdi
    r8 = v12472;

    // 0x1817368e6: mov rax, qword ptr [rbp - 0xc8]
    rax = v9921;

    // 0x18173691f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9527;

    // 0x181736941: imul r8, r12
    r8 = v12630;

    // 0x181736969: imul rdi, qword ptr [rbp - 0x28]
    rdi = v12676;

    // 0x181736978: mov r13, qword ptr [rbp - 0x100]
    r13 = v12022;

    // 0x181736982: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11017;

    // 0x1817369a2: mov rax, qword ptr [rbp - 0xe0]
    rax = v11402;

    // 0x1817369de: mov r12, qword ptr [rbp - 0x130]
    r12 = v9745;

    // 0x1817369f2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12050;

    // 0x181736a3b: mov rax, qword ptr [rbp - 0x178]
    rax = v11135;

    // 0x181736a80: mov rax, qword ptr [rbp - 0x58]
    rax = v12527;

    // 0x181736a84: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12586;

    // 0x181736a8e: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v13175;

    // 0x181736a9d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12636;

    // 0x181736aaa: imul rdx, qword ptr [rbp - 0x28]
    rdx = v13208;

    // 0x181736ad6: mov r15, qword ptr [rbp - 0x18]
    r15 = v12934;

    // 0x181736ae4: mov r15, qword ptr [rbp - 0x10]
    r15 = v12993;

    // 0x181736b2b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10510;

    // 0x181736b53: mov r8, r9
    r8 = v13242;

    // 0x181736b5f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10530;

    // 0x181736b66: mov rbx, qword ptr [rbp - 0x98]
    rbx = v11206;

    // 0x181736b6f: mov r9, qword ptr [rbp - 0x40]
    r9 = v11551;

    // 0x181736b78: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12083;

    // 0x181736b99: mov r14, qword ptr [rbp - 0x190]
    r14 = v13258;

    // 0x181736bb5: mov rsi, r14
    rsi = v13614;

    // 0x181736bbe: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10812;

    // 0x181736bc2: mov r10, qword ptr [rbp - 0x38]
    r10 = v10873;

    // 0x181736bf4: mov r15, qword ptr [rbp - 0x18]
    r15 = v13287;

    // 0x181736c12: mov rcx, r9
    rcx = v13533;

    // 0x181736c3e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13319;

    // 0x181736c55: mov rax, qword ptr [rbp - 0x1e0]
    rax = v10653;

    // 0x181736c5c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v12501;

    // 0x181736c7a: mov rax, qword ptr [rbp - 0x90]
    rax = v11531;

    // 0x181736c81: mov r11, qword ptr [rbp - 0x88]
    r11 = v12083;

    // 0x181736c9f: mov rdx, qword ptr [rbp - 0x198]
    rdx = v13626;

    // 0x181736cc7: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v13351;

    // 0x181736cef: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v10935;

    // 0x181736cf6: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v11060;

    // 0x181736d05: mov rax, qword ptr [rbp - 0x40]
    rax = v13923;

    // 0x181736d16: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13319;

    // 0x181736d2a: mov r11, rdx
    r11 = v14005;

    // 0x181736d71: mov r15, qword ptr [rbp - 0xd0]
    r15 = v13569;

    // 0x181736d7e: mov r10, r11
    r10 = v14212;

    // 0x181736dc3: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v11239;

    // 0x181736dca: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v12105;

    // 0x181736dd5: mov rsi, r15
    rsi = v14329;

    // 0x181736ddb: mov r11, rsi
    r11 = v14470;

    // 0x181736e1e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v13397;

    // 0x181736e6f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13136;

    // 0x181736e91: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v11349;

    // 0x181736e98: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v11422;

    // 0x181736eb1: mov rsi, qword ptr [rbp - 0x238]
    rsi = v11093;

    // 0x181736eb8: mov r8, qword ptr [rbp - 0x18]
    r8 = v14123;

    // 0x181736ee2: mov r14, qword ptr [rbp - 0xc8]
    r14 = v9921;

    // 0x181736ef9: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v12601;

    // 0x181736f11: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v14918;

    // 0x181736f1f: mov r8, rcx
    r8 = v14954;

    // 0x181736f22: mov r15, qword ptr [rbp - 0x28]
    r15 = v10380;

    // 0x181736f26: imul rax, r15
    rax = v14946;

    // 0x181736f34: mov r10, qword ptr [rbp - 0xe0]
    r10 = v11402;

    // 0x181736f3b: mov rdi, r10
    rdi = v14972;

    // 0x181736f3e: xor rdi, rsi
    rdi = v14970;

    // 0x181736f45: mov rcx, rdi
    rcx = v14983;

    // 0x181736f4c: mov rdx, rdi
    rdx = v14983;

    // 0x181736f71: mov rdi, r10
    rdi = v14972;

    // 0x181736f74: xor rdi, rsi
    rdi = v15042;

    // 0x181736f7b: mov rcx, rdi
    rcx = v15053;

    // 0x181736f82: mov rax, rdi
    rax = v15053;

    // 0x181736fad: mov rdi, r10
    rdi = v14972;

    // 0x181736fb0: xor rdi, rdx
    rdi = v15109;

    // 0x181736fb7: mov rcx, rdi
    rcx = v15120;

    // 0x181736fbe: mov r8, rdi
    r8 = v15120;

    // 0x181737011: mov rdi, r10
    rdi = v14972;

    // 0x181737014: xor rdi, rsi
    rdi = v15234;

    // 0x18173701b: mov rcx, rdi
    rcx = v15245;

    // 0x181737022: mov r8, rdi
    r8 = v15245;

    // 0x181737046: mov rcx, qword ptr [rbp - 0x230]
    rcx = v11487;

    // 0x18173704d: mov rsi, qword ptr [rbp - 0x228]
    rsi = v11647;

    // 0x181737058: mov rcx, qword ptr [rbp - 0x210]
    rcx = v11824;

    // 0x18173705f: mov rdi, qword ptr [rbp - 0x200]
    rdi = v11888;

    // 0x181737071: mov r11, r9
    r11 = v15321;

    // 0x18173707e: xor r10, r8
    r10 = v15325;

    // 0x181737085: mov rcx, r10
    rcx = v15334;

    // 0x18173708c: mov r9, r10
    r9 = v15334;

    // 0x181737096: mov rcx, qword ptr [rbp - 0x240]
    rcx = v11682;

    // 0x1817370a3: mov rbx, r11
    rbx = v15372;

    // 0x1817370b4: mov r11, qword ptr [rbp - 0x108]
    r11 = v10101;

    // 0x1817370bb: sub r9, r11
    r9 = v15403;

    // 0x1817370d5: mov r9, qword ptr [rbp - 0x180]
    r9 = v9566;

    // 0x1817370dc: mov rsi, r9
    rsi = v15432;

    // 0x1817370df: xor rsi, rdx
    rsi = v15430;

    // 0x1817370e6: mov rcx, rsi
    rcx = v15443;

    // 0x1817370ed: mov rax, rsi
    rax = v15443;

    // 0x181737101: mov r8, r9
    r8 = v15432;

    // 0x181737104: mov r12, r9
    r12 = v15432;

    // 0x181737107: xor r8, rdi
    r8 = v15472;

    // 0x18173710e: mov rcx, r8
    rcx = v15485;

    // 0x181737115: mov r9, r8
    r9 = v15485;

    // 0x18173713d: mov r8, rcx
    r8 = v15545;

    // 0x181737151: mov rsi, r12
    rsi = v15476;

    // 0x181737154: mov r13, r12
    r13 = v15476;

    // 0x181737157: xor rsi, rdx
    rsi = v15565;

    // 0x18173715e: mov rcx, rsi
    rcx = v15578;

    // 0x181737165: mov rdi, rsi
    rdi = v15578;

    // 0x181737186: mov rsi, rcx
    rsi = v15627;

    // 0x181737194: mov rcx, r14
    rcx = v14897;

    // 0x1817371ac: mov r12, r11
    r12 = v15410;

    // 0x1817371b9: sub rbx, rdx
    rbx = v15690;

    // 0x1817371bc: imul rbx, rdi
    rbx = v15692;

    // 0x1817371c0: mov rcx, r8
    rcx = v15552;

    // 0x1817371d4: mov r9, r13
    r9 = v15569;

    // 0x1817371d7: xor r9, r8
    r9 = v15715;

    // 0x1817371de: mov rcx, r9
    rcx = v15726;

    // 0x1817371e5: mov r14, r9
    r14 = v15726;

    // 0x1817371ef: mov rcx, qword ptr [rbp - 0x220]
    rcx = v11966;

    // 0x1817371f6: mov rdi, qword ptr [rbp - 0x218]
    rdi = v12208;

    // 0x181737200: mov rcx, qword ptr [rbp - 0x208]
    rcx = v12373;

    // 0x181737207: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v12448;

    // 0x18173721f: mov rcx, r15
    rcx = v14964;

    // 0x181737247: mov r9, rsi
    r9 = v15840;

    // 0x181737258: mov r8, r13
    r8 = v15569;

    // 0x18173725b: xor r8, rsi
    r8 = v15860;

    // 0x181737262: mov rcx, r8
    rcx = v15871;

    // 0x181737269: mov r14, r8
    r14 = v15871;

    // 0x18173727d: lea rax, [r10 + rbx]
    rax = v15700;

    // 0x181737288: mov r8, r12
    r8 = v15688;

    // 0x18173728b: sub r14, r12
    r14 = v15931;

    // 0x1817372a9: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9921;

    // 0x1817372c8: mov rax, qword ptr [rbp - 0x118]
    rax = v12241;

    // 0x1817372d3: add rbx, r13
    rbx = v15700;

    // 0x1817372da: add rdx, rbx
    rdx = v16000;

    // 0x1817372e7: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10137;

    // 0x1817372ee: mov rbx, rsi
    rbx = v16029;

    // 0x1817372f1: xor rbx, rax
    rbx = v16027;

    // 0x1817372f8: mov rcx, rbx
    rcx = v16040;

    // 0x1817372ff: mov rdi, rbx
    rdi = v16040;

    // 0x181737327: mov rbx, rsi
    rbx = v16029;

    // 0x18173732a: xor rbx, rdx
    rbx = v16090;

    // 0x181737331: mov rcx, rbx
    rcx = v16101;

    // 0x181737338: mov rax, rbx
    rax = v16101;

    // 0x181737359: mov r9, rcx
    r9 = v16150;

    // 0x18173736a: mov rdi, rsi
    rdi = v16029;

    // 0x18173736d: xor rdi, rdx
    rdi = v16170;

    // 0x181737374: mov rcx, rdi
    rcx = v16181;

    // 0x18173737b: mov rbx, rdi
    rbx = v16181;

    // 0x1817373bb: mov rcx, r9
    rcx = v16157;

    // 0x1817373be: or rcx, rdx
    rcx = v16230;

    // 0x1817373ce: mov r12, rsi
    r12 = v16029;

    // 0x1817373d1: mov rbx, rsi
    rbx = v16029;

    // 0x1817373d4: xor rbx, rdi
    rbx = v16291;

    // 0x1817373db: mov rcx, rbx
    rcx = v16304;

    // 0x1817373e2: mov r15, rbx
    r15 = v16304;

    // 0x181737417: xor r12, r15
    r12 = v16376;

    // 0x18173741e: mov rcx, r12
    rcx = v16385;

    // 0x181737425: mov rdi, r12
    rdi = v16385;

    // 0x181737443: sub rdi, r8
    rdi = v16445;

    // 0x18173744d: mov rax, rdi
    rax = v16452;

    // 0x181737454: sub rax, r13
    rax = v16473;

    // 0x181737457: sub rax, r14
    rax = v16481;

    // 0x181737471: mov r9, qword ptr [rbp - 0x128]
    r9 = v9030;

    // 0x181737478: mov r12, r9
    r12 = v16509;

    // 0x18173747b: xor r12, r15
    r12 = v16507;

    // 0x181737482: mov rcx, r12
    rcx = v16520;

    // 0x181737489: mov rsi, r12
    rsi = v16520;

    // 0x18173749d: mov rdx, r9
    rdx = v16509;

    // 0x1817374a0: xor rdx, rdi
    rdx = v16549;

    // 0x1817374a7: mov rcx, rdx
    rcx = v16560;

    // 0x1817374ae: mov rax, rdx
    rax = v16560;

    // 0x1817374e0: mov rdi, r9
    rdi = v16509;

    // 0x1817374e3: xor rdi, rax
    rdi = v16627;

    // 0x1817374ea: mov rcx, rdi
    rcx = v16638;

    // 0x1817374f1: mov r15, rdi
    r15 = v16638;

    // 0x181737527: mov rdx, r9
    rdx = v16509;

    // 0x18173752a: xor rdx, rax
    rdx = v16707;

    // 0x181737531: mov rcx, rdx
    rcx = v16718;

    // 0x181737538: mov rdi, rdx
    rdi = v16718;

    // 0x181737562: mov rdi, rcx
    rdi = v16789;

    // 0x18173756f: xor r9, rax
    r9 = v16793;

    // 0x181737576: mov rcx, r9
    rcx = v16802;

    // 0x18173757d: mov r11, r9
    r11 = v16802;

    // 0x181737597: sub r11, qword ptr [rbp - 0x108]
    r11 = v16851;

    // 0x18173759e: mov rax, r11
    rax = v16858;

    // 0x1817375a5: sub rax, r13
    rax = v16868;

    // 0x1817375a8: sub rax, r14
    rax = v16876;

    // 0x1817375ab: sub rax, r8
    rax = v16884;

    // 0x1817375bb: add r10, qword ptr [rbp - 0x188]
    r10 = v10116;

    // 0x1817375c6: add r10, r14
    r10 = v16918;

    // 0x1817375c9: add r10, r8
    r10 = v16926;

    // 0x1817375dd: mov r13, rdi
    r13 = v16833;

    // 0x1817375e0: add rax, rcx
    rax = v16944;

    // 0x1817375e7: or rbx, qword ptr [rbp - 0x118]
    rbx = v16230;

    // 0x1817375ee: mov rsi, qword ptr [rbp - 0x260]
    rsi = v9428;

    // 0x1817375f5: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10137;

    // 0x1817375fc: sub rsi, r10
    rsi = v16984;

    // 0x181737611: or rbx, qword ptr [rbp - 0x30]
    rbx = v16150;

    // 0x18173762b: mov rbx, rax
    rbx = v17061;

    // 0x181737634: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v11017;

    // 0x18173763b: add rdi, rsi
    rdi = v17069;

    // 0x18173763e: mov rdx, qword ptr [rbp - 0x258]
    rdx = v10991;

    // 0x181737645: add rdx, rdx
    rdx = v17079;

    // 0x181737648: mov rax, rdi
    rax = v17071;

    // 0x18173764b: sub rax, rdx
    rax = v17089;

    // 0x181737658: add r8, r8
    r8 = v17101;

    // 0x18173765b: mov r9, rax
    r9 = v17091;

    // 0x181737663: add rax, rdx
    rax = v17118;

    // 0x181737666: mov r14, rax
    r14 = v17120;

    // 0x181737669: sub rax, r8
    rax = v17120;

    // 0x18173766c: add rbx, r10
    rbx = v16986;

    // 0x181737676: mov rdx, r10
    rdx = v16986;

    // 0x181737689: mov r12, r14
    r12 = v17168;

    // 0x1817376aa: mov r10, qword ptr [rbp - 0x58]
    r10 = v12527;

    // 0x1817376ae: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v13183;

    // 0x1817376c0: mov rsi, qword ptr [rbp - 0x248]
    rsi = v12558;

    // 0x1817376c7: mov r10, qword ptr [rbp - 0xc0]
    r10 = v13216;

    // 0x1817376dc: or r8, rax
    r8 = v17201;

    // 0x1817376df: mov r9, qword ptr [rbp - 0x28]
    r9 = v15840;

    // 0x1817376e3: or r9, qword ptr [rbp - 0x20]
    r9 = v15668;

    // 0x1817376f9: mov rax, r8
    rax = v17285;

    // 0x18173770a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v9445;

    // 0x181737711: imul r8, rsi
    r8 = t107;

    // 0x181737715: add r8, rdi
    r8 = t108;

    // 0x181737718: mov r15, qword ptr [rbp - 0xa0]
    r15 = v9414;

    // 0x18173771f: imul r8, r15
    r8 = v17332;

    // 0x181737723: add rax, r8
    rax = t109;

    // 0x181737726: sub rdi, r8
    rdi = t110;

    // 0x181737729: add rsi, rdi
    rsi = t111;

    // 0x181737736: mov r14, qword ptr [rbp - 0xc8]
    r14 = v9921;

    // 0x181737740: add r8, rdi
    r8 = t112;

    // 0x181737743: mov rdi, r9
    rdi = v17294;

    // 0x181737746: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15372;

    // 0x18173774a: or rdi, rbx
    rdi = v17389;

    // 0x18173774d: imul rdi, rsi
    rdi = v17362;

    // 0x181737751: sub r8, rdi
    r8 = t113;

    // 0x18173775e: add r9, r8
    r9 = t114;

    // 0x181737761: add rax, rdi
    rax = t115;

    // 0x181737764: sub rsi, rdi
    rsi = t116;

    // 0x181737767: mov rdi, qword ptr [rbp - 0x40]
    rdi = v16263;

    // 0x18173776f: add rax, r9
    rax = v17422;

    // 0x181737772: sub rsi, r9
    rsi = v17430;

    // 0x181737775: mov r10, qword ptr [rbp - 0x50]
    r10 = v16416;

    // 0x181737779: or r10, r13
    r10 = v16956;

    // 0x181737780: add rsi, rax
    rsi = v17444;

    // 0x18173778a: mov rax, qword ptr [rbp - 0x148]
    rax = v9488;

    // 0x181737791: sub rax, rdx
    rax = v17492;

    // 0x181737794: or rcx, r10
    rcx = v17011;

    // 0x181737797: imul rax, rcx
    rax = v17494;

    // 0x18173779b: add rax, rdx
    rax = v17509;

    // 0x1817377b2: mov rax, qword ptr [rbp - 0x278]
    rax = v9501;

    // 0x1817377b9: sub rax, r8
    rax = t117;

    // 0x1817377c6: add r9, rax
    r9 = t118;

    // 0x1817377c9: imul r9, rcx
    r9 = v17553;

    // 0x1817377da: add rax, r9
    rax = t119;

    // 0x1817377e1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15816;

    // 0x1817377ec: mov r9, qword ptr [rbp - 0x280]
    r9 = v9514;

    // 0x1817377f3: mov rsi, qword ptr [rbp - 0x180]
    rsi = v9566;

    // 0x1817377fa: sub r9, rsi
    r9 = v17603;

    // 0x1817377fd: mov al, byte ptr [rbp - 1]
    rax = t120;

    // 0x181737816: or r10, rdi
    r10 = v17438;

    // 0x18173781d: or r8, r10
    r8 = v17649;

    // 0x181737824: add r8, rsi
    r8 = v17605;

    // 0x18173782e: mov rax, qword ptr [rbp - 0x100]
    rax = v12022;

    // 0x181737835: add rax, r9
    rax = v17677;

    // 0x181737838: mov rdi, qword ptr [rbp - 0x120]
    rdi = v12024;

    // 0x18173783f: add rdi, rdi
    rdi = v17689;

    // 0x181737842: mov rcx, rax
    rcx = v17681;

    // 0x181737845: mov rsi, rax
    rsi = v17681;

    // 0x181737848: sub rcx, rdi
    rcx = v17699;

    // 0x181737858: mov r12, rcx
    r12 = v17703;

    // 0x181737862: mov r13, rcx
    r13 = v17730;

    // 0x181737865: sub rcx, r14
    rcx = v17730;

    // 0x181737897: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v14766;

    // 0x18173789e: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v15176;

    // 0x1817378ba: mov rdx, qword ptr [rbp - 0x250]
    rdx = v12704;

    // 0x1817378c9: or r14, rcx
    r14 = v17781;

    // 0x1817378e8: mov rcx, qword ptr [rbp - 0x288]
    rcx = v9540;

    // 0x1817378ef: imul rax, rcx
    rax = t121;

    // 0x1817378f3: add rax, r9
    rax = t122;

    // 0x1817378f6: add r9, rcx
    r9 = t123;

    // 0x1817378f9: imul rax, r15
    rax = v17886;

    // 0x1817378fd: add r14, rax
    r14 = t124;

    // 0x181737900: sub r9, rax
    r9 = t125;

    // 0x181737903: or r10, qword ptr [rbp - 0x28]
    r10 = v17294;

    // 0x181737907: or r10, rbx
    r10 = v17922;

    // 0x18173790a: imul r9, r10
    r9 = v17914;

    // 0x18173790e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9921;

    // 0x18173791b: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9030;

    // 0x181737922: mov rax, rsi
    rax = v17957;

    // 0x181737928: add r9, r14
    r9 = t126;

    // 0x18173794b: add r14, rcx
    r14 = v17978;

    // 0x18173794e: add rcx, rsi
    rcx = v17957;

    // 0x181737955: add rax, r14
    rax = v18008;

    // 0x181737958: sub rcx, r14
    rcx = v18000;

    // 0x18173795f: add rcx, rax
    rcx = v18012;

    // 0x181737962: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9745;

    // 0x181737969: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9663;

    // 0x181737970: add rdi, rsi
    rdi = v18042;

    // 0x181737973: mov r12, qword ptr [rbp - 0x270]
    r12 = v10468;

    // 0x18173797a: add r12, r12
    r12 = v18052;

    // 0x18173797d: mov rax, rdi
    rax = v18044;

    // 0x181737980: sub rax, r12
    rax = v18062;

    // 0x18173798d: add r12, r12
    r12 = v18074;

    // 0x181737995: lea r14, [rax + rdx]
    r14 = v18089;

    // 0x1817379a0: mov r13, r14
    r13 = v18093;

    // 0x1817379a3: sub r14, r12
    r14 = v18093;

    // 0x1817379db: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v15012;

    // 0x1817379f0: mov rax, qword ptr [rbp - 0x268]
    rax = v8925;

    // 0x1817379f7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v16958;

    // 0x1817379fe: mov rsi, qword ptr [rbp - 0x108]
    rsi = v17138;

    // 0x181737a09: mov rsi, qword ptr [rbp - 0x140]
    rsi = v17473;

    // 0x181737a14: mov rsi, qword ptr [rbp - 0x148]
    rsi = v17513;

    // 0x181737a1f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v17575;

    // 0x181737a3f: mov r9, rax
    r9 = v18205;

    // 0x181737a49: or rdx, r14
    rdx = v18144;

    // 0x181737a68: mov rsi, qword ptr [rbp - 0x290]
    rsi = v9553;

    // 0x181737a73: add rcx, rax
    rcx = v18331;

    // 0x181737a76: imul rcx, r15
    rcx = v18347;

    // 0x181737a7a: add rax, rsi
    rax = v18331;

    // 0x181737a87: add rax, rdx
    rax = v18367;

    // 0x181737aa2: mov r8, qword ptr [rbp - 0x50]
    r8 = v16416;

    // 0x181737aaa: sub r11, rax
    r11 = v16858;

    // 0x181737aba: add rax, qword ptr [rbp - 0x188]
    rax = v10116;

    // 0x181737ace: mov r10, qword ptr [rbp - 0x38]
    r10 = v16833;

    // 0x181737ad6: add rdx, rcx
    rdx = v18450;

    // 0x181737aea: mov rax, qword ptr [rbp - 0x10]
    rax = v15372;

    // 0x181737af2: add rcx, qword ptr [rbp - 0x298]
    rcx = v9475;

    // 0x181737b11: add rax, rdx
    rax = v18505;

    // 0x181737b14: imul rax, qword ptr [rbp - 0x28]
    rax = v18507;

    // 0x181737b2e: sub rdx, rsi
    rdx = v18519;

    // 0x181737b42: sub rdx, rdi
    rdx = v18541;

    // 0x181737b59: add rax, rsi
    rax = v18585;

    // 0x181737b5c: add rax, rdi
    rax = v18593;

    // 0x181737b5f: add rax, r8
    rax = v18601;

    // 0x181737b72: mov r12, r9
    r12 = v18305;

    // 0x181737b7c: pop rbp
    rbp = v8109;

    // 0x1803c42a3: mov rsp, r12
    rsp = v18635;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18220;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18233;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18246;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18259;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v17669;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v17968;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18032;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v18387;

    // 0x1803c42b3: ret
    rsp = 0x7fff002003a0;

    // 0x1803dca91: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803dca96;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee7f = t134;
    *(uint8_t*)0x7fff001fee7e = t135;
    *(uint8_t*)0x7fff001fee7d = t136;
    *(uint8_t*)0x7fff001fee7c = t137;
    *(uint8_t*)0x7fff001fee7b = t138;
    *(uint8_t*)0x7fff001fee7a = t139;
    *(uint8_t*)0x7fff001fee79 = t140;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t148;
    *(uint8_t*)0x7fff001feebe = t149;
    *(uint8_t*)0x7fff001feebd = t150;
    *(uint8_t*)0x7fff001feebc = t151;
    *(uint8_t*)0x7fff001feebb = t152;
    *(uint8_t*)0x7fff001feeba = t153;
    *(uint8_t*)0x7fff001feeb9 = t154;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t155;
    *(uint8_t*)0x7fff001feec6 = t156;
    *(uint8_t*)0x7fff001feec5 = t157;
    *(uint8_t*)0x7fff001feec4 = t158;
    *(uint8_t*)0x7fff001feec3 = t159;
    *(uint8_t*)0x7fff001feec2 = t160;
    *(uint8_t*)0x7fff001feec1 = t161;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t162;
    *(uint8_t*)0x7fff001feee6 = t163;
    *(uint8_t*)0x7fff001feee5 = t164;
    *(uint8_t*)0x7fff001feee4 = t165;
    *(uint8_t*)0x7fff001feee3 = t166;
    *(uint8_t*)0x7fff001feee2 = t167;
    *(uint8_t*)0x7fff001feee1 = t168;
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
    *(uint8_t*)0x7fff001feeff = t169;
    *(uint8_t*)0x7fff001feefe = t170;
    *(uint8_t*)0x7fff001feefd = t171;
    *(uint8_t*)0x7fff001feefc = t172;
    *(uint8_t*)0x7fff001feefb = t173;
    *(uint8_t*)0x7fff001feefa = t174;
    *(uint8_t*)0x7fff001feef9 = t175;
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
    *(uint8_t*)0x7fff001fef0f = t176;
    *(uint8_t*)0x7fff001fef0e = t177;
    *(uint8_t*)0x7fff001fef0d = t178;
    *(uint8_t*)0x7fff001fef0c = t179;
    *(uint8_t*)0x7fff001fef0b = t180;
    *(uint8_t*)0x7fff001fef0a = t181;
    *(uint8_t*)0x7fff001fef09 = t182;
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
    *(uint8_t*)0x7fff001fef37 = t183;
    *(uint8_t*)0x7fff001fef36 = t184;
    *(uint8_t*)0x7fff001fef35 = t185;
    *(uint8_t*)0x7fff001fef34 = t186;
    *(uint8_t*)0x7fff001fef33 = t187;
    *(uint8_t*)0x7fff001fef32 = t188;
    *(uint8_t*)0x7fff001fef31 = t189;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t190;
    *(uint8_t*)0x7fff001fef66 = t191;
    *(uint8_t*)0x7fff001fef65 = t192;
    *(uint8_t*)0x7fff001fef64 = t193;
    *(uint8_t*)0x7fff001fef63 = t194;
    *(uint8_t*)0x7fff001fef62 = t195;
    *(uint8_t*)0x7fff001fef61 = t196;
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
    *(uint8_t*)0x7fff001fef7f = t197;
    *(uint8_t*)0x7fff001fef7e = t198;
    *(uint8_t*)0x7fff001fef7d = t199;
    *(uint8_t*)0x7fff001fef7c = t200;
    *(uint8_t*)0x7fff001fef7b = t201;
    *(uint8_t*)0x7fff001fef7a = t202;
    *(uint8_t*)0x7fff001fef79 = t203;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t204;
    *(uint8_t*)0x7fff001fefbe = t205;
    *(uint8_t*)0x7fff001fefbd = t206;
    *(uint8_t*)0x7fff001fefbc = t207;
    *(uint8_t*)0x7fff001fefbb = t208;
    *(uint8_t*)0x7fff001fefba = t209;
    *(uint8_t*)0x7fff001fefb9 = t210;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803dcaa0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e10bd3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e10be1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180e10bf6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18098e228: push rbp
    *(uint8_t*)0x7fff001fee37 = t204;
    *(uint8_t*)0x7fff001fee36 = t205;
    *(uint8_t*)0x7fff001fee35 = t206;
    *(uint8_t*)0x7fff001fee34 = t207;
    *(uint8_t*)0x7fff001fee33 = t208;
    *(uint8_t*)0x7fff001fee32 = t209;
    *(uint8_t*)0x7fff001fee31 = t210;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18098e23a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe1;
    *(uint8_t*)0x7fff001fed8e = 0x5;
    *(uint8_t*)0x7fff001fed8d = 0x38;
    *(uint8_t*)0x7fff001fed8c = 0xb8;
    *(uint8_t*)0x7fff001fed8b = 0x1f;
    *(uint8_t*)0x7fff001fed8a = 0x31;
    *(uint8_t*)0x7fff001fed89 = 0xb3;
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x18098e246: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t211;
    *(uint8_t*)0x7fff001fee0e = t212;
    *(uint8_t*)0x7fff001fee0d = t213;
    *(uint8_t*)0x7fff001fee0c = t214;
    *(uint8_t*)0x7fff001fee0b = t215;
    *(uint8_t*)0x7fff001fee0a = t216;
    *(uint8_t*)0x7fff001fee09 = t217;
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x18098e24f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v2833;

    // 0x18098e27d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xebff1a1f8f5ccaf5;

    // 0x18098e290: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xebff1a1f8f5ccaf6;

    // 0x18098e2be: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2890;

    // 0x18098e2e7: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2974;

    // 0x18098e2f3: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2987;

    // 0x18098e2ff: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t218;
    *(uint8_t*)0x7fff001fed0e = t219;
    *(uint8_t*)0x7fff001fed0d = t220;
    *(uint8_t*)0x7fff001fed0c = t221;
    *(uint8_t*)0x7fff001fed0b = t222;
    *(uint8_t*)0x7fff001fed0a = t223;
    *(uint8_t*)0x7fff001fed09 = t224;
    *(uint64_t*)0x7fff001fed08 = v3000;

    // 0x18098e30e: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t225;
    *(uint8_t*)0x7fff001fed06 = t226;
    *(uint8_t*)0x7fff001fed05 = t227;
    *(uint8_t*)0x7fff001fed04 = t228;
    *(uint8_t*)0x7fff001fed03 = t229;
    *(uint8_t*)0x7fff001fed02 = t230;
    *(uint8_t*)0x7fff001fed01 = t231;
    *(uint64_t*)0x7fff001fed00 = v3013;

    // 0x18098e31d: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t232;
    *(uint8_t*)0x7fff001fecfe = t233;
    *(uint8_t*)0x7fff001fecfd = t234;
    *(uint8_t*)0x7fff001fecfc = t235;
    *(uint8_t*)0x7fff001fecfb = t236;
    *(uint8_t*)0x7fff001fecfa = t237;
    *(uint8_t*)0x7fff001fecf9 = t238;
    *(uint64_t*)0x7fff001fecf8 = v3026;

    // 0x18098e32c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t239;
    *(uint8_t*)0x7fff001fecf6 = t240;
    *(uint8_t*)0x7fff001fecf5 = t241;
    *(uint8_t*)0x7fff001fecf4 = t242;
    *(uint8_t*)0x7fff001fecf3 = t243;
    *(uint8_t*)0x7fff001fecf2 = t244;
    *(uint8_t*)0x7fff001fecf1 = t245;
    *(uint64_t*)0x7fff001fecf0 = v3039;

    // 0x18098e33b: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3052;

    // 0x18098e34a: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t246;
    *(uint8_t*)0x7fff001fece6 = t247;
    *(uint8_t*)0x7fff001fece5 = t248;
    *(uint8_t*)0x7fff001fece4 = t249;
    *(uint8_t*)0x7fff001fece3 = t250;
    *(uint8_t*)0x7fff001fece2 = t251;
    *(uint8_t*)0x7fff001fece1 = t252;
    *(uint64_t*)0x7fff001fece0 = v3065;

    // 0x18098e359: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t253;
    *(uint8_t*)0x7fff001fecde = t254;
    *(uint8_t*)0x7fff001fecdd = t255;
    *(uint8_t*)0x7fff001fecdc = t256;
    *(uint8_t*)0x7fff001fecdb = t257;
    *(uint8_t*)0x7fff001fecda = t258;
    *(uint8_t*)0x7fff001fecd9 = t259;
    *(uint64_t*)0x7fff001fecd8 = v3078;

    // 0x18098e368: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3091;

    // 0x18098e377: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3104;

    // 0x18098e386: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3117;

    // 0x18098e395: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t260;
    *(uint8_t*)0x7fff001fedfe = t261;
    *(uint8_t*)0x7fff001fedfd = t262;
    *(uint8_t*)0x7fff001fedfc = t263;
    *(uint8_t*)0x7fff001fedfb = t264;
    *(uint8_t*)0x7fff001fedfa = t265;
    *(uint8_t*)0x7fff001fedf9 = t266;
    *(uint64_t*)0x7fff001fedf8 = v3130;

    // 0x18098e3a1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0xe0;
    *(uint8_t*)0x7fff001fed95 = 0x4e;
    *(uint8_t*)0x7fff001fed94 = 0x29;
    *(uint8_t*)0x7fff001fed93 = 0x54;
    *(uint8_t*)0x7fff001fed92 = 0x65;
    *(uint8_t*)0x7fff001fed91 = 0x5e;
    *(uint64_t*)0x7fff001fed90 = v3143;

    // 0x18098e3b2: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v2966;

    // 0x18098e462: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3326;

    // 0x18098e4a1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3390;

    // 0x18098e4e0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3454;

    // 0x18098e51f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3518;

    // 0x18098e55e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3582;

    // 0x18098e5cd: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xb8860967a6f88d1f;

    // 0x18098e5d0: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18098e5e1: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xb8860967a6f88d20;

    // 0x18098e5f6: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3723;

    // 0x18098e62b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3792;

    // 0x18098e64a: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18098e65b: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3719;

    // 0x18098e679: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x20;
    *(uint8_t*)0x7fff001fee26 = 0xfc;
    *(uint8_t*)0x7fff001fee25 = 0x2d;
    *(uint8_t*)0x7fff001fee24 = 0x27;
    *(uint8_t*)0x7fff001fee23 = 0xa3;
    *(uint8_t*)0x7fff001fee22 = 0xfc;
    *(uint8_t*)0x7fff001fee21 = 0xa5;
    *(uint64_t*)0x7fff001fee20 = v3664;

    // 0x18098e71e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdadff45efd24a97f;

    // 0x18098e732: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3933;

    // 0x18098e768: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x613542eed7d9243a;

    // 0x18098e772: mov dword ptr [rbp - 0x18], r15d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18098e7ac: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa6032d7d836d7c21;

    // 0x18098e7b7: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18098e7e1: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x1;
    *(uint8_t*)0x7fff001fee16 = 0x51;
    *(uint8_t*)0x7fff001fee15 = 0x95;
    *(uint8_t*)0x7fff001fee14 = 0x7a;
    *(uint32_t*)0x7fff001fee14 = 0x151957a;

    // 0x18098e93c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2e1a34a052736a87;

    // 0x18098e98e: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0x56;
    *(uint8_t*)0x7fff001fedad = 0x31;
    *(uint8_t*)0x7fff001fedac = 0x1a;
    *(uint8_t*)0x7fff001fedab = 0x6f;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0xd0;
    *(uint64_t*)0x7fff001feda8 = v4813;

    // 0x18098e9a5: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4798;

    // 0x18098e9b9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4871;

    // 0x18098ea37: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5027;

    // 0x18098ea4c: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x18098ea52: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18098ea58: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5084;

    // 0x18098ea97: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18098ea9d: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x18098eaad: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4747;

    // 0x18098eae3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18098eaea: mov dword ptr [rbp - 0x3c], r11d
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x18098eb57: cmp r8, rcx
    *(bytes<0>*)<sym> = t267;

    // 0x18098eb5e: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t268;
    *(uint8_t*)0x7fff001fee2e = t268;

    // 0x18098eb9b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x18098eba2: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t270;
    *(uint8_t*)0x7fff001fee2d = t270;

    // 0x18098ebd2: mov ecx, r13d
    *(bytes<0>*)<sym> = t271;

    // 0x18098ebe2: cmp rbx, rdx
    *(bytes<0>*)<sym> = t272;

    // 0x18098ebe8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t273;
    *(uint8_t*)0x7fff001fee2f = t273;

    // 0x18098ebed: movzx edx, cl
    *(bytes<0>*)<sym> = t274;
    *(bytes<0>*)<sym> = t275;

    // 0x18098ec47: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x88;
    *(uint8_t*)0x7fff001fed66 = 0xd3;
    *(uint8_t*)0x7fff001fed65 = 0x7a;
    *(uint8_t*)0x7fff001fed64 = 0xae;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0xea;
    *(uint8_t*)0x7fff001fed61 = 0xa;
    *(uint64_t*)0x7fff001fed60 = v5676;

    // 0x18098ec51: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x81;
    *(uint8_t*)0x7fff001fed5e = 0x58;
    *(uint8_t*)0x7fff001fed5d = 0x97;
    *(uint8_t*)0x7fff001fed5c = 0x47;
    *(uint8_t*)0x7fff001fed5b = 0x4d;
    *(uint8_t*)0x7fff001fed5a = 0x2a;
    *(uint8_t*)0x7fff001fed59 = 0x51;
    *(uint64_t*)0x7fff001fed58 = v5691;

    // 0x18098ec77: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5753;

    // 0x18098ec9c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5802;

    // 0x18098ed21: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5952;

    // 0x18098ed32: cmp rdx, rax
    *(bytes<0>*)<sym> = t276;

    // 0x18098ed72: cmp r8, rax
    *(bytes<0>*)<sym> = t277;

    // 0x18098edb1: cmp r9, rax
    *(bytes<0>*)<sym> = t278;

    // 0x18098ede6: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t279;
    *(uint8_t*)0x7fff001fed86 = t280;
    *(uint8_t*)0x7fff001fed85 = t281;
    *(uint8_t*)0x7fff001fed84 = t282;
    *(uint8_t*)0x7fff001fed83 = t283;
    *(uint8_t*)0x7fff001fed82 = t284;
    *(uint8_t*)0x7fff001fed81 = t285;
    *(uint64_t*)0x7fff001fed80 = v6179;

    // 0x18098ee20: mov eax, edx
    *(bytes<0>*)<sym> = t286;

    // 0x18098ee27: movzx eax, al
    *(bytes<0>*)<sym> = t287;
    *(bytes<0>*)<sym> = t288;

    // 0x18098ee37: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6290;

    // 0x18098ee3e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x29;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0x57;
    *(uint8_t*)0x7fff001fed6c = 0x22;
    *(uint8_t*)0x7fff001fed6b = 0xb5;
    *(uint8_t*)0x7fff001fed6a = 0x39;
    *(uint8_t*)0x7fff001fed69 = 0xf;
    *(uint64_t*)0x7fff001fed68 = v6314;

    // 0x18098ee6b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6377;

    // 0x18098ee7a: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0x22;
    *(uint8_t*)0x7fff001fee43 = 0xb5;
    *(uint8_t*)0x7fff001fee42 = 0x39;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v6314;

    // 0x18098ee7d: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6399;

    // 0x18098eece: movzx edx, dl
    *(bytes<0>*)<sym> = t289;
    *(bytes<0>*)<sym> = t290;

    // 0x18098eee3: movzx r8d, al
    *(bytes<0>*)<sym> = t291;
    *(bytes<0>*)<sym> = t292;

    // 0x18098ef03: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6620;

    // 0x18098ef1b: mov qword ptr [r14 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6655;

    // 0x18098ef1f: mov qword ptr [r14 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v6663;

    // 0x18098ef4a: mov qword ptr [r14 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t293;
    *(uint8_t*)0x7fff001feebe = t294;
    *(uint8_t*)0x7fff001feebd = t295;
    *(uint8_t*)0x7fff001feebc = t296;
    *(uint8_t*)0x7fff001feebb = t297;
    *(uint8_t*)0x7fff001feeba = t298;
    *(uint8_t*)0x7fff001feeb9 = t299;
    *(uint64_t*)0x7fff001feeb8 = v6736;

    // 0x18098ef87: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t300;
    *(uint8_t*)0x7fff001feec6 = t301;
    *(uint8_t*)0x7fff001feec5 = t302;
    *(uint8_t*)0x7fff001feec4 = t303;
    *(uint8_t*)0x7fff001feec3 = t304;
    *(uint8_t*)0x7fff001feec2 = t305;
    *(uint8_t*)0x7fff001feec1 = t306;
    *(uint64_t*)0x7fff001feec0 = v6798;

    // 0x18098efaa: mov qword ptr [r14 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6835;

    // 0x18098efc9: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6870;

    // 0x18098f026: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6978;

    // 0x18098f072: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7078;

    // 0x18098f0c7: mov qword ptr [r14 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7156;

    // 0x18098f0e5: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7216;

    // 0x18098f0ec: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7224;

    // 0x18098f186: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7452;

    // 0x18098f1a3: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7487;

    // 0x18098f1e7: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18098f267: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7745;

    // 0x18098f2e6: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x13;
    *(uint64_t*)0x7fff001fefe0 = v7877;

    // 0x18098f2f4: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0x63;
    *(uint64_t*)0x7fff001fefe8 = v7896;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v8113;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff00200368 = 0x0;
    *(uint8_t*)0x7fff00200367 = 0x0;
    *(uint8_t*)0x7fff00200366 = 0x0;
    *(uint8_t*)0x7fff00200365 = 0x0;
    *(uint8_t*)0x7fff00200364 = 0x0;
    *(uint8_t*)0x7fff00200363 = 0x0;
    *(uint8_t*)0x7fff00200362 = 0x0;
    *(uint8_t*)0x7fff00200361 = 0x0;
    *(uint8_t*)0x7fff00200360 = 0x0;
    *(uint8_t*)0x7fff0020035f = 0x0;
    *(uint8_t*)0x7fff0020035e = 0x0;
    *(uint8_t*)0x7fff0020035d = 0x0;
    *(uint8_t*)0x7fff0020035c = 0x0;
    *(uint8_t*)0x7fff0020035b = 0x0;
    *(uint8_t*)0x7fff0020035a = 0x0;
    *(uint8_t*)0x7fff00200359 = 0x0;
    *(uint128_t*)0x7fff00200358 = 0x0;
    *(uint8_t*)0x7fff00200357 = 0x0;
    *(uint8_t*)0x7fff00200356 = 0x0;
    *(uint8_t*)0x7fff00200355 = 0x0;
    *(uint8_t*)0x7fff00200354 = 0x0;
    *(uint8_t*)0x7fff00200353 = 0x0;
    *(uint8_t*)0x7fff00200352 = 0x0;
    *(uint8_t*)0x7fff00200351 = 0x0;
    *(uint8_t*)0x7fff00200350 = 0x0;
    *(uint8_t*)0x7fff0020034f = 0x0;
    *(uint8_t*)0x7fff0020034e = 0x0;
    *(uint8_t*)0x7fff0020034d = 0x0;
    *(uint8_t*)0x7fff0020034c = 0x0;
    *(uint8_t*)0x7fff0020034b = 0x0;
    *(uint8_t*)0x7fff0020034a = 0x0;
    *(uint8_t*)0x7fff00200349 = 0x0;
    *(uint128_t*)0x7fff00200348 = 0x0;
    *(uint8_t*)0x7fff00200347 = 0x0;
    *(uint8_t*)0x7fff00200346 = 0x0;
    *(uint8_t*)0x7fff00200345 = 0x0;
    *(uint8_t*)0x7fff00200344 = 0x0;
    *(uint8_t*)0x7fff00200343 = 0x0;
    *(uint8_t*)0x7fff00200342 = 0x0;
    *(uint8_t*)0x7fff00200341 = 0x0;
    *(uint8_t*)0x7fff00200340 = 0x0;
    *(uint8_t*)0x7fff0020033f = 0x0;
    *(uint8_t*)0x7fff0020033e = 0x0;
    *(uint8_t*)0x7fff0020033d = 0x0;
    *(uint8_t*)0x7fff0020033c = 0x0;
    *(uint8_t*)0x7fff0020033b = 0x0;
    *(uint8_t*)0x7fff0020033a = 0x0;
    *(uint8_t*)0x7fff00200339 = 0x0;
    *(uint128_t*)0x7fff00200338 = 0x0;
    *(uint8_t*)0x7fff00200337 = 0x0;
    *(uint8_t*)0x7fff00200336 = 0x0;
    *(uint8_t*)0x7fff00200335 = 0x0;
    *(uint8_t*)0x7fff00200334 = 0x0;
    *(uint8_t*)0x7fff00200333 = 0x0;
    *(uint8_t*)0x7fff00200332 = 0x0;
    *(uint8_t*)0x7fff00200331 = 0x0;
    *(uint8_t*)0x7fff00200330 = 0x0;
    *(uint8_t*)0x7fff0020032f = 0x0;
    *(uint8_t*)0x7fff0020032e = 0x0;
    *(uint8_t*)0x7fff0020032d = 0x0;
    *(uint8_t*)0x7fff0020032c = 0x0;
    *(uint8_t*)0x7fff0020032b = 0x0;
    *(uint8_t*)0x7fff0020032a = 0x0;
    *(uint8_t*)0x7fff00200329 = 0x0;
    *(uint128_t*)0x7fff00200328 = 0x0;
    *(uint8_t*)0x7fff00200327 = 0x0;
    *(uint8_t*)0x7fff00200326 = 0x0;
    *(uint8_t*)0x7fff00200325 = 0x0;
    *(uint8_t*)0x7fff00200324 = 0x0;
    *(uint8_t*)0x7fff00200323 = 0x0;
    *(uint8_t*)0x7fff00200322 = 0x0;
    *(uint8_t*)0x7fff00200321 = 0x0;
    *(uint8_t*)0x7fff00200320 = 0x0;
    *(uint8_t*)0x7fff0020031f = 0x0;
    *(uint8_t*)0x7fff0020031e = 0x0;
    *(uint8_t*)0x7fff0020031d = 0x0;
    *(uint8_t*)0x7fff0020031c = 0x0;
    *(uint8_t*)0x7fff0020031b = 0x0;
    *(uint8_t*)0x7fff0020031a = 0x0;
    *(uint8_t*)0x7fff00200319 = 0x0;
    *(uint128_t*)0x7fff00200318 = 0x0;
    *(uint8_t*)0x7fff00200317 = 0x0;
    *(uint8_t*)0x7fff00200316 = 0x0;
    *(uint8_t*)0x7fff00200315 = 0x0;
    *(uint8_t*)0x7fff00200314 = 0x0;
    *(uint8_t*)0x7fff00200313 = 0x0;
    *(uint8_t*)0x7fff00200312 = 0x0;
    *(uint8_t*)0x7fff00200311 = 0x0;
    *(uint8_t*)0x7fff00200310 = 0x0;
    *(uint8_t*)0x7fff0020030f = 0x0;
    *(uint8_t*)0x7fff0020030e = 0x0;
    *(uint8_t*)0x7fff0020030d = 0x0;
    *(uint8_t*)0x7fff0020030c = 0x0;
    *(uint8_t*)0x7fff0020030b = 0x0;
    *(uint8_t*)0x7fff0020030a = 0x0;
    *(uint8_t*)0x7fff00200309 = 0x0;
    *(uint128_t*)0x7fff00200308 = 0x0;
    *(uint8_t*)0x7fff00200307 = 0x0;
    *(uint8_t*)0x7fff00200306 = 0x0;
    *(uint8_t*)0x7fff00200305 = 0x0;
    *(uint8_t*)0x7fff00200304 = 0x0;
    *(uint8_t*)0x7fff00200303 = 0x0;
    *(uint8_t*)0x7fff00200302 = 0x0;
    *(uint8_t*)0x7fff00200301 = 0x0;
    *(uint8_t*)0x7fff00200300 = 0x0;
    *(uint128_t*)0x7fff002002f8 = 0x0;
    *(uint8_t*)0x7fff002002f7 = 0x0;
    *(uint8_t*)0x7fff002002f6 = 0x0;
    *(uint8_t*)0x7fff002002f5 = 0x0;
    *(uint8_t*)0x7fff002002f4 = 0x0;
    *(uint8_t*)0x7fff002002f3 = 0x0;
    *(uint8_t*)0x7fff002002f2 = 0x0;
    *(uint8_t*)0x7fff002002f1 = 0x0;
    *(uint8_t*)0x7fff002002f0 = 0x0;
    *(uint8_t*)0x7fff002002ef = 0x0;
    *(uint8_t*)0x7fff002002ee = 0x0;
    *(uint8_t*)0x7fff002002ed = 0x0;
    *(uint8_t*)0x7fff002002ec = 0x0;
    *(uint8_t*)0x7fff002002eb = 0x0;
    *(uint8_t*)0x7fff002002ea = 0x0;
    *(uint8_t*)0x7fff002002e9 = 0x0;
    *(uint128_t*)0x7fff002002e8 = 0x0;
    *(uint8_t*)0x7fff002002e7 = 0x0;
    *(uint8_t*)0x7fff002002e6 = 0x0;
    *(uint8_t*)0x7fff002002e5 = 0x0;
    *(uint8_t*)0x7fff002002e4 = 0x0;
    *(uint8_t*)0x7fff002002e3 = 0x0;
    *(uint8_t*)0x7fff002002e2 = 0x0;
    *(uint8_t*)0x7fff002002e1 = 0x0;
    *(uint8_t*)0x7fff002002e0 = 0x0;
    *(uint8_t*)0x7fff002002df = 0x0;
    *(uint8_t*)0x7fff002002de = 0x0;
    *(uint8_t*)0x7fff002002dd = 0x0;
    *(uint8_t*)0x7fff002002dc = 0x0;
    *(uint8_t*)0x7fff002002db = 0x0;
    *(uint8_t*)0x7fff002002da = 0x0;
    *(uint8_t*)0x7fff002002d9 = 0x0;
    *(uint128_t*)0x7fff002002d8 = 0x0;
    *(uint8_t*)0x7fff002002d7 = 0x0;
    *(uint8_t*)0x7fff002002d6 = 0x0;
    *(uint8_t*)0x7fff002002d5 = 0x0;
    *(uint8_t*)0x7fff002002d4 = 0x0;
    *(uint8_t*)0x7fff002002d3 = 0x0;
    *(uint8_t*)0x7fff002002d2 = 0x0;
    *(uint8_t*)0x7fff002002d1 = 0x0;
    *(uint8_t*)0x7fff002002d0 = 0x0;
    *(uint8_t*)0x7fff002002cf = 0x0;
    *(uint8_t*)0x7fff002002ce = 0x0;
    *(uint8_t*)0x7fff002002cd = 0x0;
    *(uint8_t*)0x7fff002002cc = 0x0;
    *(uint8_t*)0x7fff002002cb = 0x0;
    *(uint8_t*)0x7fff002002ca = 0x0;
    *(uint8_t*)0x7fff002002c9 = 0x0;
    *(uint128_t*)0x7fff002002c8 = 0x0;
    *(uint8_t*)0x7fff002002c7 = 0x0;
    *(uint8_t*)0x7fff002002c6 = 0x0;
    *(uint8_t*)0x7fff002002c5 = 0x0;
    *(uint8_t*)0x7fff002002c4 = 0x0;
    *(uint8_t*)0x7fff002002c3 = 0x0;
    *(uint8_t*)0x7fff002002c2 = 0x0;
    *(uint8_t*)0x7fff002002c1 = 0x0;
    *(uint8_t*)0x7fff002002c0 = 0x0;
    *(uint8_t*)0x7fff002002bf = 0x0;
    *(uint8_t*)0x7fff002002be = 0x0;
    *(uint8_t*)0x7fff002002bd = 0x0;
    *(uint8_t*)0x7fff002002bc = 0x0;
    *(uint8_t*)0x7fff002002bb = 0x0;
    *(uint8_t*)0x7fff002002ba = 0x0;
    *(uint8_t*)0x7fff002002b9 = 0x0;
    *(uint128_t*)0x7fff002002b8 = 0x0;
    *(uint8_t*)0x7fff002002b7 = 0x0;
    *(uint8_t*)0x7fff002002b6 = 0x0;
    *(uint8_t*)0x7fff002002b5 = 0x0;
    *(uint8_t*)0x7fff002002b4 = 0x0;
    *(uint8_t*)0x7fff002002b3 = 0x0;
    *(uint8_t*)0x7fff002002b2 = 0x0;
    *(uint8_t*)0x7fff002002b1 = 0x0;
    *(uint8_t*)0x7fff002002b0 = 0x0;
    *(uint8_t*)0x7fff002002af = 0x0;
    *(uint8_t*)0x7fff002002ae = 0x0;
    *(uint8_t*)0x7fff002002ad = 0x0;
    *(uint8_t*)0x7fff002002ac = 0x0;
    *(uint8_t*)0x7fff002002ab = 0x0;
    *(uint8_t*)0x7fff002002aa = 0x0;
    *(uint8_t*)0x7fff002002a9 = 0x0;
    *(uint128_t*)0x7fff002002a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t307;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff002002a7 = v2415;
    *(uint8_t*)0x7fff002002a6 = v2416;
    *(uint8_t*)0x7fff002002a5 = v2417;
    *(uint8_t*)0x7fff002002a4 = v2418;
    *(uint8_t*)0x7fff002002a3 = v2419;
    *(uint8_t*)0x7fff002002a2 = v2420;
    *(uint8_t*)0x7fff002002a1 = v2421;
    *(uint8_t*)0x7fff0020029f = v2401;
    *(uint8_t*)0x7fff0020029e = v2402;
    *(uint8_t*)0x7fff0020029d = v2403;
    *(uint8_t*)0x7fff0020029c = v2404;
    *(uint8_t*)0x7fff0020029b = v2405;
    *(uint8_t*)0x7fff0020029a = v2406;
    *(uint8_t*)0x7fff00200299 = v2407;
    *(uint128_t*)0x7fff00200298 = v8529;
    *(uint8_t*)0x7fff00200297 = 0x0;
    *(uint8_t*)0x7fff00200296 = 0x0;
    *(uint8_t*)0x7fff00200295 = 0x0;
    *(uint8_t*)0x7fff00200294 = 0x0;
    *(uint8_t*)0x7fff00200293 = 0x0;
    *(uint8_t*)0x7fff00200292 = 0x0;
    *(uint8_t*)0x7fff00200291 = 0x0;
    *(uint8_t*)0x7fff00200290 = 0x0;
    *(uint8_t*)0x7fff0020028f = 0x0;
    *(uint8_t*)0x7fff0020028e = 0x0;
    *(uint8_t*)0x7fff0020028d = 0x0;
    *(uint8_t*)0x7fff0020028c = 0x0;
    *(uint8_t*)0x7fff0020028b = 0x0;
    *(uint8_t*)0x7fff0020028a = 0x0;
    *(uint8_t*)0x7fff00200289 = 0x0;
    *(uint128_t*)0x7fff00200288 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t308;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff00200287 = v2365;
    *(uint8_t*)0x7fff00200286 = v2366;
    *(uint8_t*)0x7fff00200285 = v2367;
    *(uint8_t*)0x7fff00200284 = v2368;
    *(uint8_t*)0x7fff00200283 = v2369;
    *(uint8_t*)0x7fff00200282 = v2370;
    *(uint8_t*)0x7fff00200281 = v2371;
    *(uint8_t*)0x7fff00200280 = v2372;
    *(uint8_t*)0x7fff0020027f = v2346;
    *(uint8_t*)0x7fff0020027e = v2347;
    *(uint8_t*)0x7fff0020027d = v2348;
    *(uint8_t*)0x7fff0020027c = v2349;
    *(uint8_t*)0x7fff0020027b = v2350;
    *(uint8_t*)0x7fff0020027a = v2351;
    *(uint8_t*)0x7fff00200279 = v2352;
    *(uint128_t*)0x7fff00200278 = v8590;
    *(uint8_t*)0x7fff00200277 = 0x0;
    *(uint8_t*)0x7fff00200276 = 0x0;
    *(uint8_t*)0x7fff00200275 = 0x0;
    *(uint8_t*)0x7fff00200274 = 0x0;
    *(uint8_t*)0x7fff00200273 = 0x0;
    *(uint8_t*)0x7fff00200272 = 0x0;
    *(uint8_t*)0x7fff00200271 = 0x0;
    *(uint8_t*)0x7fff00200270 = 0x0;
    *(uint8_t*)0x7fff0020026f = 0x0;
    *(uint8_t*)0x7fff0020026e = 0x0;
    *(uint8_t*)0x7fff0020026d = 0x0;
    *(uint8_t*)0x7fff0020026c = 0x0;
    *(uint8_t*)0x7fff0020026b = 0x0;
    *(uint8_t*)0x7fff0020026a = 0x0;
    *(uint8_t*)0x7fff00200269 = 0x0;
    *(uint128_t*)0x7fff00200268 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t309;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff00200267 = v2316;
    *(uint8_t*)0x7fff00200266 = v2317;
    *(uint8_t*)0x7fff00200265 = v2318;
    *(uint8_t*)0x7fff00200264 = v2319;
    *(uint8_t*)0x7fff00200263 = v2320;
    *(uint8_t*)0x7fff00200262 = v2321;
    *(uint8_t*)0x7fff00200261 = v2322;
    *(uint8_t*)0x7fff00200260 = v2323;
    *(uint8_t*)0x7fff0020025f = v6807;
    *(uint8_t*)0x7fff0020025e = v6808;
    *(uint8_t*)0x7fff0020025d = v6809;
    *(uint8_t*)0x7fff0020025c = v6810;
    *(uint8_t*)0x7fff0020025b = v6811;
    *(uint8_t*)0x7fff0020025a = v6812;
    *(uint8_t*)0x7fff00200259 = v6813;
    *(uint128_t*)0x7fff00200258 = v8651;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t310;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff00200257 = v6745;
    *(uint8_t*)0x7fff00200256 = v6746;
    *(uint8_t*)0x7fff00200255 = v6747;
    *(uint8_t*)0x7fff00200254 = v6748;
    *(uint8_t*)0x7fff00200253 = v6749;
    *(uint8_t*)0x7fff00200252 = v6750;
    *(uint8_t*)0x7fff00200251 = v6751;
    *(uint8_t*)0x7fff0020024f = v6685;
    *(uint8_t*)0x7fff0020024e = v6686;
    *(uint8_t*)0x7fff0020024d = v6687;
    *(uint8_t*)0x7fff0020024c = v6688;
    *(uint8_t*)0x7fff0020024b = v6689;
    *(uint8_t*)0x7fff0020024a = v6690;
    *(uint8_t*)0x7fff00200249 = v6691;
    *(uint128_t*)0x7fff00200248 = v8682;
    *(uint8_t*)0x7fff00200247 = 0x0;
    *(uint8_t*)0x7fff00200246 = 0x0;
    *(uint8_t*)0x7fff00200245 = 0x0;
    *(uint8_t*)0x7fff00200244 = 0x0;
    *(uint8_t*)0x7fff00200243 = 0x0;
    *(uint8_t*)0x7fff00200242 = 0x0;
    *(uint8_t*)0x7fff00200241 = 0x0;
    *(uint8_t*)0x7fff00200240 = 0x0;
    *(uint8_t*)0x7fff0020023f = 0x0;
    *(uint8_t*)0x7fff0020023e = 0x0;
    *(uint8_t*)0x7fff0020023d = 0x0;
    *(uint8_t*)0x7fff0020023c = 0x0;
    *(uint8_t*)0x7fff0020023b = 0x0;
    *(uint8_t*)0x7fff0020023a = 0x0;
    *(uint8_t*)0x7fff00200239 = 0x0;
    *(uint128_t*)0x7fff00200238 = 0x0;
    *(uint8_t*)0x7fff00200237 = 0x0;
    *(uint8_t*)0x7fff00200236 = 0x0;
    *(uint8_t*)0x7fff00200235 = 0x0;
    *(uint8_t*)0x7fff00200234 = 0x0;
    *(uint8_t*)0x7fff00200233 = 0x0;
    *(uint8_t*)0x7fff00200232 = 0x0;
    *(uint8_t*)0x7fff00200231 = 0x0;
    *(uint8_t*)0x7fff00200230 = 0x0;
    *(uint8_t*)0x7fff0020022f = 0x0;
    *(uint8_t*)0x7fff0020022e = 0x0;
    *(uint8_t*)0x7fff0020022d = 0x0;
    *(uint8_t*)0x7fff0020022c = 0x1;
    *(uint8_t*)0x7fff0020022b = 0x7f;
    *(uint8_t*)0x7fff0020022a = 0xff;
    *(uint8_t*)0x7fff00200229 = 0xb6;
    *(uint128_t*)0x7fff00200228 = 0x17fffb669;
    *(uint8_t*)0x7fff00200227 = 0x0;
    *(uint8_t*)0x7fff00200226 = 0x0;
    *(uint8_t*)0x7fff00200225 = 0x0;
    *(uint8_t*)0x7fff00200224 = 0x0;
    *(uint8_t*)0x7fff00200223 = 0x0;
    *(uint8_t*)0x7fff00200222 = 0x0;
    *(uint8_t*)0x7fff00200221 = 0x0;
    *(uint8_t*)0x7fff00200220 = 0x0;
    *(uint8_t*)0x7fff0020021f = 0x0;
    *(uint8_t*)0x7fff0020021e = 0x0;
    *(uint8_t*)0x7fff0020021d = 0x0;
    *(uint8_t*)0x7fff0020021c = 0x0;
    *(uint8_t*)0x7fff0020021b = 0x0;
    *(uint8_t*)0x7fff0020021a = 0x0;
    *(uint8_t*)0x7fff00200219 = 0x0;
    *(uint128_t*)0x7fff00200218 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t311;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff00200217 = v2165;
    *(uint8_t*)0x7fff00200216 = v2166;
    *(uint8_t*)0x7fff00200215 = v2167;
    *(uint8_t*)0x7fff00200214 = v2168;
    *(uint8_t*)0x7fff00200213 = v2169;
    *(uint8_t*)0x7fff00200212 = v2170;
    *(uint8_t*)0x7fff00200211 = v2171;
    *(uint8_t*)0x7fff0020020f = v2146;
    *(uint8_t*)0x7fff0020020e = v2147;
    *(uint8_t*)0x7fff0020020d = v2148;
    *(uint8_t*)0x7fff0020020c = v2149;
    *(uint8_t*)0x7fff0020020b = v2150;
    *(uint8_t*)0x7fff0020020a = v2151;
    *(uint8_t*)0x7fff00200209 = v2152;
    *(uint128_t*)0x7fff00200208 = v8803;
    *(uint8_t*)0x7fff00200207 = 0x0;
    *(uint8_t*)0x7fff00200206 = 0x0;
    *(uint8_t*)0x7fff00200205 = 0x0;
    *(uint8_t*)0x7fff00200204 = 0x0;
    *(uint8_t*)0x7fff00200203 = 0x0;
    *(uint8_t*)0x7fff00200202 = 0x0;
    *(uint8_t*)0x7fff00200201 = 0x0;
    *(uint8_t*)0x7fff00200200 = 0x0;
    *(uint8_t*)0x7fff002001ff = 0x0;
    *(uint8_t*)0x7fff002001fe = 0x0;
    *(uint8_t*)0x7fff002001fd = 0x0;
    *(uint8_t*)0x7fff002001fc = 0x0;
    *(uint8_t*)0x7fff002001fb = 0x0;
    *(uint8_t*)0x7fff002001fa = 0x0;
    *(uint8_t*)0x7fff002001f9 = 0x0;
    *(uint128_t*)0x7fff002001f8 = 0x0;
    *(uint8_t*)0x7fff002001f7 = 0x0;
    *(uint8_t*)0x7fff002001f6 = 0x0;
    *(uint8_t*)0x7fff002001f5 = 0x0;
    *(uint8_t*)0x7fff002001f4 = 0x0;
    *(uint8_t*)0x7fff002001f3 = 0x0;
    *(uint8_t*)0x7fff002001f2 = 0x0;
    *(uint8_t*)0x7fff002001f1 = 0x0;
    *(uint8_t*)0x7fff002001f0 = 0x0;
    *(uint8_t*)0x7fff002001ef = 0x0;
    *(uint8_t*)0x7fff002001ee = 0x0;
    *(uint8_t*)0x7fff002001ed = 0x0;
    *(uint8_t*)0x7fff002001ec = 0x0;
    *(uint8_t*)0x7fff002001eb = 0x0;
    *(uint8_t*)0x7fff002001ea = 0x0;
    *(uint8_t*)0x7fff002001e9 = 0x0;
    *(uint128_t*)0x7fff002001e8 = 0x2;
    *(uint128_t*)0x7fff002001d8 = 0x29ff5722b5390f34;

    // 0x18006f882: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff002001d8 = v8948;

    // 0x18006f893: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff0020037f = 0x96;
    *(uint8_t*)0x7fff0020037e = 0x5a;
    *(uint8_t*)0x7fff0020037d = 0xfa;
    *(uint8_t*)0x7fff0020037c = 0xe3;
    *(uint8_t*)0x7fff0020037b = 0xe5;
    *(uint8_t*)0x7fff0020037a = 0xe3;
    *(uint8_t*)0x7fff00200379 = 0xfe;
    *(uint64_t*)0x7fff00200378 = v8969;

    // 0x181735e29: push rbp
    *(uint8_t*)0x7fff002001c7 = t312;
    *(uint8_t*)0x7fff002001c6 = t313;
    *(uint8_t*)0x7fff002001c5 = t314;
    *(uint8_t*)0x7fff002001c4 = t315;
    *(uint8_t*)0x7fff002001c3 = t316;
    *(uint8_t*)0x7fff002001c2 = t317;
    *(uint8_t*)0x7fff002001c1 = t318;
    *(uint64_t*)0x7fff002001c0 = v8109;

    // 0x181735e4e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x607feba55caa9bc9;

    // 0x181735e51: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff002001bf = 0x0;

    // 0x181735e61: cmp r15, rax
    *(bytes<0>*)<sym> = 0x607feba55caa9bca;

    // 0x181735e7c: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff0020009f = 0x0;
    *(uint8_t*)0x7fff0020009e = 0x0;
    *(uint8_t*)0x7fff0020009d = 0x0;
    *(uint8_t*)0x7fff0020009c = 0x0;
    *(uint8_t*)0x7fff0020009b = 0x0;
    *(uint8_t*)0x7fff0020009a = 0x0;
    *(uint8_t*)0x7fff00200099 = 0x0;
    *(uint64_t*)0x7fff00200098 = v9030;

    // 0x181735f70: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181735fa7: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001fff67 = 0x0;
    *(uint8_t*)0x7fff001fff66 = 0x0;
    *(uint8_t*)0x7fff001fff65 = 0x0;
    *(uint8_t*)0x7fff001fff64 = 0x0;
    *(uint8_t*)0x7fff001fff63 = 0x0;
    *(uint8_t*)0x7fff001fff62 = 0x0;
    *(uint8_t*)0x7fff001fff61 = 0x0;
    *(uint64_t*)0x7fff001fff60 = v9428;

    // 0x181735fb7: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff00200087 = t319;
    *(uint8_t*)0x7fff00200086 = t320;
    *(uint8_t*)0x7fff00200085 = t321;
    *(uint8_t*)0x7fff00200084 = t322;
    *(uint8_t*)0x7fff00200083 = t323;
    *(uint8_t*)0x7fff00200082 = t324;
    *(uint8_t*)0x7fff00200081 = t325;
    *(uint64_t*)0x7fff00200080 = v9445;

    // 0x181735fd3: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001fff2f = 0x0;
    *(uint8_t*)0x7fff001fff2e = 0x0;
    *(uint8_t*)0x7fff001fff2d = 0x0;
    *(uint8_t*)0x7fff001fff2c = 0x1;
    *(uint8_t*)0x7fff001fff2b = 0x7f;
    *(uint8_t*)0x7fff001fff2a = 0xff;
    *(uint8_t*)0x7fff001fff29 = 0xb6;
    *(uint64_t*)0x7fff001fff28 = v9475;

    // 0x181735fdf: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff0020007f = t326;
    *(uint8_t*)0x7fff0020007e = t327;
    *(uint8_t*)0x7fff0020007d = t328;
    *(uint8_t*)0x7fff0020007c = t329;
    *(uint8_t*)0x7fff0020007b = t330;
    *(uint8_t*)0x7fff0020007a = t331;
    *(uint8_t*)0x7fff00200079 = t332;
    *(uint64_t*)0x7fff00200078 = v9488;

    // 0x181735fee: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001fff4f = t333;
    *(uint8_t*)0x7fff001fff4e = t334;
    *(uint8_t*)0x7fff001fff4d = t335;
    *(uint8_t*)0x7fff001fff4c = t336;
    *(uint8_t*)0x7fff001fff4b = t337;
    *(uint8_t*)0x7fff001fff4a = t338;
    *(uint8_t*)0x7fff001fff49 = t339;
    *(uint64_t*)0x7fff001fff48 = v9501;

    // 0x181735ffd: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001fff47 = t340;
    *(uint8_t*)0x7fff001fff46 = t341;
    *(uint8_t*)0x7fff001fff45 = t342;
    *(uint8_t*)0x7fff001fff44 = t343;
    *(uint8_t*)0x7fff001fff43 = t344;
    *(uint8_t*)0x7fff001fff42 = t345;
    *(uint8_t*)0x7fff001fff41 = t346;
    *(uint64_t*)0x7fff001fff40 = v9514;

    // 0x18173600c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff002000d8 = v9527;

    // 0x18173601b: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001fff3f = t347;
    *(uint8_t*)0x7fff001fff3e = t348;
    *(uint8_t*)0x7fff001fff3d = t349;
    *(uint8_t*)0x7fff001fff3c = t350;
    *(uint8_t*)0x7fff001fff3b = t351;
    *(uint8_t*)0x7fff001fff3a = t352;
    *(uint8_t*)0x7fff001fff39 = t353;
    *(uint64_t*)0x7fff001fff38 = v9540;

    // 0x18173602a: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001fff37 = 0x0;
    *(uint8_t*)0x7fff001fff36 = 0x0;
    *(uint8_t*)0x7fff001fff35 = 0x0;
    *(uint8_t*)0x7fff001fff34 = 0x0;
    *(uint8_t*)0x7fff001fff33 = 0x0;
    *(uint8_t*)0x7fff001fff32 = 0x0;
    *(uint8_t*)0x7fff001fff31 = 0x0;
    *(uint64_t*)0x7fff001fff30 = v9553;

    // 0x181736039: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff00200047 = 0x0;
    *(uint8_t*)0x7fff00200046 = 0x0;
    *(uint8_t*)0x7fff00200045 = 0x0;
    *(uint8_t*)0x7fff00200044 = 0x0;
    *(uint8_t*)0x7fff00200043 = 0x0;
    *(uint8_t*)0x7fff00200042 = 0x0;
    *(uint8_t*)0x7fff00200041 = 0x0;
    *(uint64_t*)0x7fff00200040 = v9566;

    // 0x181736044: mov qword ptr [rax + r11], r14
    *(uint64_t*)0x7fff00200118 = v9069;

    // 0x18173609b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff0020008f = 0x0;
    *(uint8_t*)0x7fff0020008e = 0x0;
    *(uint8_t*)0x7fff0020008d = 0x0;
    *(uint8_t*)0x7fff0020008c = 0x0;
    *(uint8_t*)0x7fff0020008b = 0x0;
    *(uint8_t*)0x7fff0020008a = 0x0;
    *(uint8_t*)0x7fff00200089 = 0x0;
    *(uint64_t*)0x7fff00200088 = v9663;

    // 0x1817360ea: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff00200097 = 0x0;
    *(uint8_t*)0x7fff00200096 = 0x0;
    *(uint8_t*)0x7fff00200095 = 0x0;
    *(uint8_t*)0x7fff00200094 = 0x0;
    *(uint8_t*)0x7fff00200093 = 0x0;
    *(uint8_t*)0x7fff00200092 = 0x0;
    *(uint8_t*)0x7fff00200091 = 0x0;
    *(uint64_t*)0x7fff00200090 = v9745;

    // 0x181736126: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff002000d0 = v9813;

    // 0x181736161: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff00200180 = v9893;

    // 0x18173619a: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff002000c0 = v9967;

    // 0x1817361d3: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff0020017f = 0xc;
    *(uint8_t*)0x7fff0020017e = 0x12;
    *(uint8_t*)0x7fff0020017d = 0x11;
    *(uint8_t*)0x7fff0020017c = 0x0;
    *(uint64_t*)0x7fff00200178 = v10039;

    // 0x1817361e7: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff002000ff = 0x96;
    *(uint8_t*)0x7fff002000fe = 0x5a;
    *(uint8_t*)0x7fff002000fd = 0xfa;
    *(uint8_t*)0x7fff002000fc = 0xe3;
    *(uint8_t*)0x7fff002000fb = 0xe5;
    *(uint8_t*)0x7fff002000fa = 0xe3;
    *(uint8_t*)0x7fff002000f9 = 0xfe;
    *(uint64_t*)0x7fff002000f8 = v9921;

    // 0x1817361fb: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff002000c8 = v10082;

    // 0x181736206: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff002000b8 = v10101;

    // 0x181736210: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff0020003f = 0x9;
    *(uint8_t*)0x7fff0020003e = 0xe4;
    *(uint8_t*)0x7fff0020003d = 0x76;
    *(uint8_t*)0x7fff0020003c = 0xe9;
    *(uint8_t*)0x7fff0020003b = 0x64;
    *(uint8_t*)0x7fff0020003a = 0x37;
    *(uint8_t*)0x7fff00200039 = 0xce;
    *(uint64_t*)0x7fff00200038 = v10116;

    // 0x181736233: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff00200138 = v10171;

    // 0x181736241: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff002000a0 = v10192;

    // 0x18173625b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff002001b0 = v10211;

    // 0x18173626d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff002000ef = 0x0;
    *(uint8_t*)0x7fff002000ee = 0x0;
    *(uint8_t*)0x7fff002000ed = 0x0;
    *(uint8_t*)0x7fff002000ec = 0x0;
    *(uint8_t*)0x7fff002000eb = 0x0;
    *(uint8_t*)0x7fff002000ea = 0x0;
    *(uint8_t*)0x7fff002000e9 = 0x0;
    *(uint64_t*)0x7fff002000e8 = v10137;

    // 0x181736277: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173628c: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff00200108 = v10289;

    // 0x1817362a0: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff00200110 = v10319;

    // 0x1817362aa: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff00200127 = 0x0;
    *(uint8_t*)0x7fff00200126 = 0x0;
    *(uint8_t*)0x7fff00200125 = 0x0;
    *(uint8_t*)0x7fff00200124 = 0x0;
    *(uint8_t*)0x7fff00200123 = 0x0;
    *(uint8_t*)0x7fff00200122 = 0x0;
    *(uint8_t*)0x7fff00200121 = 0x0;
    *(uint64_t*)0x7fff00200120 = v9414;

    // 0x1817362be: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff00200100 = v10365;

    // 0x1817362d4: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff002001a8 = 0x10e5ced1;

    // 0x1817362de: cmp rax, r14
    *(bytes<0>*)<sym> = v10408;

    // 0x1817362e6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff00200168 = v10272;

    // 0x18173630b: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001fff57 = 0x0;
    *(uint8_t*)0x7fff001fff56 = 0x0;
    *(uint8_t*)0x7fff001fff55 = 0x0;
    *(uint8_t*)0x7fff001fff54 = 0x0;
    *(uint8_t*)0x7fff001fff53 = 0x0;
    *(uint8_t*)0x7fff001fff52 = 0x0;
    *(uint8_t*)0x7fff001fff51 = 0x0;
    *(uint64_t*)0x7fff001fff50 = v10468;

    // 0x181736327: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff00200170 = v10510;

    // 0x181736333: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff002000f0 = v10530;

    // 0x18173633f: mov dword ptr [rbp - 0x170], edx
    *(uint8_t*)0x7fff00200053 = 0x0;
    *(uint8_t*)0x7fff00200052 = 0x0;
    *(uint8_t*)0x7fff00200051 = 0x0;
    *(uint8_t*)0x7fff00200050 = 0x0;
    *(uint32_t*)0x7fff00200050 = 0x0;

    // 0x18173635b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff002001a0 = v10460;

    // 0x181736366: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff00200190 = v10620;

    // 0x18173637b: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fffe7 = 0x0;
    *(uint8_t*)0x7fff001fffe6 = 0x0;
    *(uint8_t*)0x7fff001fffe5 = 0x0;
    *(uint8_t*)0x7fff001fffe4 = 0x0;
    *(uint8_t*)0x7fff001fffe3 = 0x0;
    *(uint8_t*)0x7fff001fffe2 = 0x0;
    *(uint8_t*)0x7fff001fffe1 = 0x0;
    *(uint64_t*)0x7fff001fffe0 = v10653;

    // 0x181736385: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff00200198 = v10380;

    // 0x181736396: mov qword ptr [rbp - 0x268], r12
    *(uint8_t*)0x7fff001fff5f = 0x0;
    *(uint8_t*)0x7fff001fff5e = 0x0;
    *(uint8_t*)0x7fff001fff5d = 0x7f;
    *(uint8_t*)0x7fff001fff5c = 0xff;
    *(uint8_t*)0x7fff001fff5b = 0x0;
    *(uint8_t*)0x7fff001fff5a = 0x20;
    *(uint8_t*)0x7fff001fff59 = 0x1;
    *(uint64_t*)0x7fff001fff58 = v8925;

    // 0x1817363ba: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817363cb: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817363dc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff0020014f = 0x0;
    *(uint8_t*)0x7fff0020014e = 0x0;
    *(uint8_t*)0x7fff0020014d = 0x0;
    *(uint8_t*)0x7fff0020014c = 0x0;
    *(uint64_t*)0x7fff00200148 = v10812;

    // 0x1817363e3: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817363ea: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xc2e;

    // 0x1817363fa: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff00200188 = v10873;

    // 0x181736416: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173646f: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001fff6f = 0x0;
    *(uint8_t*)0x7fff001fff6e = 0x0;
    *(uint8_t*)0x7fff001fff6d = 0x0;
    *(uint8_t*)0x7fff001fff6c = 0x0;
    *(uint8_t*)0x7fff001fff6b = 0x0;
    *(uint8_t*)0x7fff001fff6a = 0x0;
    *(uint8_t*)0x7fff001fff69 = 0x0;
    *(uint64_t*)0x7fff001fff68 = v10991;

    // 0x18173648d: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001ffff7 = 0x0;
    *(uint8_t*)0x7fff001ffff6 = 0x0;
    *(uint8_t*)0x7fff001ffff5 = 0x0;
    *(uint8_t*)0x7fff001ffff4 = 0x0;
    *(uint8_t*)0x7fff001ffff3 = 0x0;
    *(uint8_t*)0x7fff001ffff2 = 0x0;
    *(uint8_t*)0x7fff001ffff1 = 0x0;
    *(uint64_t*)0x7fff001ffff0 = v10935;

    // 0x18173649f: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fffff = 0x0;
    *(uint8_t*)0x7fff001ffffe = 0x0;
    *(uint8_t*)0x7fff001ffffd = 0x7f;
    *(uint8_t*)0x7fff001ffffc = 0xff;
    *(uint8_t*)0x7fff001ffffb = 0x0;
    *(uint8_t*)0x7fff001ffffa = 0x20;
    *(uint8_t*)0x7fff001ffff9 = 0x0;
    *(uint64_t*)0x7fff001ffff8 = v11060;

    // 0x1817364b7: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001fff8f = 0x0;
    *(uint8_t*)0x7fff001fff8e = 0x0;
    *(uint8_t*)0x7fff001fff8d = 0x0;
    *(uint8_t*)0x7fff001fff8c = 0x0;
    *(uint8_t*)0x7fff001fff8b = 0x0;
    *(uint8_t*)0x7fff001fff8a = 0x0;
    *(uint8_t*)0x7fff001fff89 = 0x0;
    *(uint64_t*)0x7fff001fff88 = v11093;

    // 0x1817364c1: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff002000d7 = 0x0;
    *(uint8_t*)0x7fff002000d6 = 0x0;
    *(uint8_t*)0x7fff002000d5 = 0x0;
    *(uint8_t*)0x7fff002000d4 = 0x0;
    *(uint8_t*)0x7fff002000d3 = 0x0;
    *(uint8_t*)0x7fff002000d2 = 0x0;
    *(uint8_t*)0x7fff002000d1 = 0x0;
    *(uint64_t*)0x7fff002000d0 = v11017;

    // 0x1817364fd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff0020012f = 0x0;
    *(uint8_t*)0x7fff0020012e = 0x0;
    *(uint8_t*)0x7fff0020012d = 0x0;
    *(uint8_t*)0x7fff0020012c = 0x0;
    *(uint64_t*)0x7fff00200128 = v11206;

    // 0x181736507: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff0020004f = 0x0;
    *(uint8_t*)0x7fff0020004e = 0x0;
    *(uint8_t*)0x7fff0020004d = 0x0;
    *(uint8_t*)0x7fff0020004c = 0x0;
    *(uint8_t*)0x7fff0020004b = 0x0;
    *(uint8_t*)0x7fff0020004a = 0x0;
    *(uint8_t*)0x7fff00200049 = 0x0;
    *(uint64_t*)0x7fff00200048 = v11135;

    // 0x181736512: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fffef = 0x0;
    *(uint8_t*)0x7fff001fffee = 0x0;
    *(uint8_t*)0x7fff001fffed = 0x0;
    *(uint8_t*)0x7fff001fffec = 0x0;
    *(uint8_t*)0x7fff001fffeb = 0x0;
    *(uint8_t*)0x7fff001fffea = 0x0;
    *(uint8_t*)0x7fff001fffe9 = 0x0;
    *(uint64_t*)0x7fff001fffe8 = v11239;

    // 0x18173651f: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff00200140 = 0x0;

    // 0x181736525: mov dword ptr [rbp - 0x16c], edx
    *(uint8_t*)0x7fff00200057 = 0x0;
    *(uint8_t*)0x7fff00200056 = 0x0;
    *(uint8_t*)0x7fff00200055 = 0x0;
    *(uint8_t*)0x7fff00200054 = 0x0;
    *(uint32_t*)0x7fff00200054 = 0x0;

    // 0x18173652d: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736534: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736553: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fffd7 = 0x0;
    *(uint8_t*)0x7fff001fffd6 = 0x0;
    *(uint8_t*)0x7fff001fffd5 = 0x0;
    *(uint8_t*)0x7fff001fffd4 = 0x0;
    *(uint8_t*)0x7fff001fffd3 = 0x0;
    *(uint8_t*)0x7fff001fffd2 = 0x0;
    *(uint8_t*)0x7fff001fffd1 = 0xf;
    *(uint64_t*)0x7fff001fffd0 = v11349;

    // 0x18173655c: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736563: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0xf96;

    // 0x18173659b: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fffdf = 0x0;
    *(uint8_t*)0x7fff001fffde = 0x0;
    *(uint8_t*)0x7fff001fffdd = 0x0;
    *(uint8_t*)0x7fff001fffdc = 0x0;
    *(uint8_t*)0x7fff001fffdb = 0x0;
    *(uint8_t*)0x7fff001fffda = 0x0;
    *(uint8_t*)0x7fff001fffd9 = 0x0;
    *(uint64_t*)0x7fff001fffd8 = v11422;

    // 0x1817365ba: cmp rcx, r11
    *(bytes<0>*)<sym> = v11446;

    // 0x1817365e2: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff002000e0 = v11402;

    // 0x1817365ef: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff00200130 = v11531;

    // 0x1817365fe: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff00200180 = v11551;

    // 0x181736620: mov qword ptr [rbp - 0x230], r12
    *(uint8_t*)0x7fff001fff97 = 0x0;
    *(uint8_t*)0x7fff001fff96 = 0x0;
    *(uint8_t*)0x7fff001fff95 = 0x0;
    *(uint8_t*)0x7fff001fff94 = 0x0;
    *(uint8_t*)0x7fff001fff93 = 0x0;
    *(uint8_t*)0x7fff001fff92 = 0x0;
    *(uint8_t*)0x7fff001fff91 = 0x0;
    *(uint64_t*)0x7fff001fff90 = v11487;

    // 0x181736632: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fff9f = 0x0;
    *(uint8_t*)0x7fff001fff9e = 0x0;
    *(uint8_t*)0x7fff001fff9d = 0x7f;
    *(uint8_t*)0x7fff001fff9c = 0xff;
    *(uint8_t*)0x7fff001fff9b = 0x0;
    *(uint8_t*)0x7fff001fff9a = 0x20;
    *(uint8_t*)0x7fff001fff99 = 0x0;
    *(uint64_t*)0x7fff001fff98 = v11647;

    // 0x18173664e: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001fff87 = 0x0;
    *(uint8_t*)0x7fff001fff86 = 0x0;
    *(uint8_t*)0x7fff001fff85 = 0x0;
    *(uint8_t*)0x7fff001fff84 = 0x0;
    *(uint8_t*)0x7fff001fff83 = 0x0;
    *(uint8_t*)0x7fff001fff82 = 0x0;
    *(uint8_t*)0x7fff001fff81 = 0x0;
    *(uint64_t*)0x7fff001fff80 = v11682;

    // 0x181736682: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736690: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817366af: mov qword ptr [rbp - 0x210], r14
    *(uint8_t*)0x7fff001fffb7 = 0x0;
    *(uint8_t*)0x7fff001fffb6 = 0x0;
    *(uint8_t*)0x7fff001fffb5 = 0x0;
    *(uint8_t*)0x7fff001fffb4 = 0x0;
    *(uint8_t*)0x7fff001fffb3 = 0x0;
    *(uint8_t*)0x7fff001fffb2 = 0x1;
    *(uint8_t*)0x7fff001fffb1 = 0x20;
    *(uint64_t*)0x7fff001fffb0 = v11824;

    // 0x1817366b6: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817366be: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x120dc;

    // 0x1817366dc: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fffc7 = 0x0;
    *(uint8_t*)0x7fff001fffc6 = 0x0;
    *(uint8_t*)0x7fff001fffc5 = 0x0;
    *(uint8_t*)0x7fff001fffc4 = 0x0;
    *(uint8_t*)0x7fff001fffc3 = 0x0;
    *(uint8_t*)0x7fff001fffc2 = 0x0;
    *(uint8_t*)0x7fff001fffc1 = 0x0;
    *(uint64_t*)0x7fff001fffc0 = v11888;

    // 0x1817366f4: cmp rdi, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v11910;

    // 0x181736714: mov qword ptr [r11 + r9], rax
    *(uint64_t*)0x7fff00200118 = v11935;

    // 0x181736761: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff002000a7 = 0x0;
    *(uint8_t*)0x7fff002000a6 = 0x0;
    *(uint8_t*)0x7fff002000a5 = 0x0;
    *(uint8_t*)0x7fff002000a4 = 0x0;
    *(uint8_t*)0x7fff002000a3 = 0x0;
    *(uint8_t*)0x7fff002000a2 = 0x0;
    *(uint8_t*)0x7fff002000a1 = 0x0;
    *(uint64_t*)0x7fff002000a0 = v12024;

    // 0x181736777: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff002000c7 = 0x0;
    *(uint8_t*)0x7fff002000c6 = 0x0;
    *(uint8_t*)0x7fff002000c5 = 0x0;
    *(uint8_t*)0x7fff002000c4 = 0x0;
    *(uint8_t*)0x7fff002000c3 = 0x0;
    *(uint8_t*)0x7fff002000c2 = 0x0;
    *(uint8_t*)0x7fff002000c1 = 0x0;
    *(uint64_t*)0x7fff002000c0 = v12022;

    // 0x181736787: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff00200138 = v12083;

    // 0x181736798: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff00200017 = 0x0;
    *(uint8_t*)0x7fff00200016 = 0x0;
    *(uint8_t*)0x7fff00200015 = 0x0;
    *(uint8_t*)0x7fff00200014 = 0x0;
    *(uint8_t*)0x7fff00200013 = 0x0;
    *(uint8_t*)0x7fff00200012 = 0x0;
    *(uint8_t*)0x7fff00200011 = 0x0;
    *(uint64_t*)0x7fff00200010 = v12105;

    // 0x1817367ab: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff002000cf = 0x0;
    *(uint8_t*)0x7fff002000ce = 0x0;
    *(uint8_t*)0x7fff002000cd = 0x0;
    *(uint8_t*)0x7fff002000cc = 0x0;
    *(uint8_t*)0x7fff002000cb = 0x0;
    *(uint8_t*)0x7fff002000ca = 0x0;
    *(uint8_t*)0x7fff002000c9 = 0x0;
    *(uint64_t*)0x7fff002000c8 = v12050;

    // 0x1817367b5: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff0020005b = 0x0;
    *(uint8_t*)0x7fff0020005a = 0x0;
    *(uint8_t*)0x7fff00200059 = 0x0;
    *(uint8_t*)0x7fff00200058 = 0x0;
    *(uint32_t*)0x7fff00200058 = 0x0;

    // 0x1817367ca: mov qword ptr [rbp - 0x220], r15
    *(uint8_t*)0x7fff001fffa7 = 0x0;
    *(uint8_t*)0x7fff001fffa6 = 0x0;
    *(uint8_t*)0x7fff001fffa5 = 0x0;
    *(uint8_t*)0x7fff001fffa4 = 0x0;
    *(uint8_t*)0x7fff001fffa3 = 0x0;
    *(uint8_t*)0x7fff001fffa2 = 0x0;
    *(uint8_t*)0x7fff001fffa1 = 0x0;
    *(uint64_t*)0x7fff001fffa0 = v11966;

    // 0x1817367df: mov qword ptr [rbp - 0x218], r9
    *(uint8_t*)0x7fff001fffaf = 0x0;
    *(uint8_t*)0x7fff001fffae = 0x0;
    *(uint8_t*)0x7fff001fffad = 0x7f;
    *(uint8_t*)0x7fff001fffac = 0xff;
    *(uint8_t*)0x7fff001fffab = 0x0;
    *(uint8_t*)0x7fff001fffaa = 0x20;
    *(uint8_t*)0x7fff001fffa9 = 0x0;
    *(uint64_t*)0x7fff001fffa8 = v12208;

    // 0x1817367f7: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff002000a8 = v12241;

    // 0x181736833: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173683f: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173685a: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fffbf = 0x0;
    *(uint8_t*)0x7fff001fffbe = 0x0;
    *(uint8_t*)0x7fff001fffbd = 0x0;
    *(uint8_t*)0x7fff001fffbc = 0x0;
    *(uint8_t*)0x7fff001fffbb = 0x0;
    *(uint8_t*)0x7fff001fffba = 0x1;
    *(uint8_t*)0x7fff001fffb9 = 0x9a;
    *(uint64_t*)0x7fff001fffb8 = v12373;

    // 0x181736861: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736868: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736894: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fffcf = 0x0;
    *(uint8_t*)0x7fff001fffce = 0x0;
    *(uint8_t*)0x7fff001fffcd = 0x0;
    *(uint8_t*)0x7fff001fffcc = 0x0;
    *(uint8_t*)0x7fff001fffcb = 0x0;
    *(uint8_t*)0x7fff001fffca = 0x0;
    *(uint8_t*)0x7fff001fffc9 = 0x0;
    *(uint64_t*)0x7fff001fffc8 = v12448;

    // 0x1817368b3: cmp rdi, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v12472;

    // 0x1817368ca: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff0020001f = 0x0;
    *(uint8_t*)0x7fff0020001e = 0x0;
    *(uint8_t*)0x7fff0020001d = 0x7f;
    *(uint8_t*)0x7fff0020001c = 0xff;
    *(uint8_t*)0x7fff0020001b = 0x0;
    *(uint8_t*)0x7fff0020001a = 0x20;
    *(uint8_t*)0x7fff00200019 = 0x0;
    *(uint64_t*)0x7fff00200018 = v12501;

    // 0x1817368d8: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff00200168 = v12527;

    // 0x1817368fd: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001fff7f = 0xa5;
    *(uint8_t*)0x7fff001fff7e = 0x6a;
    *(uint8_t*)0x7fff001fff7d = 0xe1;
    *(uint8_t*)0x7fff001fff7c = 0x39;
    *(uint8_t*)0x7fff001fff7b = 0x8f;
    *(uint8_t*)0x7fff001fff7a = 0x60;
    *(uint8_t*)0x7fff001fff79 = 0xe9;
    *(uint64_t*)0x7fff001fff78 = v12558;

    // 0x181736918: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff00200108 = v12586;

    // 0x181736929: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff00200007 = 0x0;
    *(uint8_t*)0x7fff00200006 = 0x0;
    *(uint8_t*)0x7fff00200005 = 0x0;
    *(uint8_t*)0x7fff00200004 = 0x0;
    *(uint8_t*)0x7fff00200003 = 0x0;
    *(uint8_t*)0x7fff00200002 = 0x0;
    *(uint8_t*)0x7fff00200001 = 0x10;
    *(uint64_t*)0x7fff00200000 = v12601;

    // 0x18173694c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff00200100 = v12636;

    // 0x181736956: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff0020000f = 0x0;
    *(uint8_t*)0x7fff0020000e = 0x0;
    *(uint8_t*)0x7fff0020000d = 0x0;
    *(uint8_t*)0x7fff0020000c = 0x0;
    *(uint8_t*)0x7fff0020000b = 0x0;
    *(uint8_t*)0x7fff0020000a = 0x0;
    *(uint8_t*)0x7fff00200009 = 0x11;
    *(uint64_t*)0x7fff00200008 = v12649;

    // 0x181736971: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001fff77 = 0xb2;
    *(uint8_t*)0x7fff001fff76 = 0x7;
    *(uint8_t*)0x7fff001fff75 = 0x46;
    *(uint8_t*)0x7fff001fff74 = 0x47;
    *(uint8_t*)0x7fff001fff73 = 0xf8;
    *(uint8_t*)0x7fff001fff72 = 0x24;
    *(uint8_t*)0x7fff001fff71 = 0x1a;
    *(uint64_t*)0x7fff001fff70 = v12704;

    // 0x181736a06: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff002001a8 = v12934;

    // 0x181736a1e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff002001b0 = v12993;

    // 0x181736a6d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff00200110 = v13136;

    // 0x181736a7c: mov dword ptr [rbp - 0x48], r10d
    *(uint8_t*)0x7fff0020017b = 0x0;
    *(uint8_t*)0x7fff0020017a = 0x0;
    *(uint8_t*)0x7fff00200179 = 0x0;
    *(uint32_t*)0x7fff00200178 = 0x0;

    // 0x181736a96: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff0020010f = 0x0;
    *(uint8_t*)0x7fff0020010e = 0x0;
    *(uint8_t*)0x7fff0020010d = 0x7f;
    *(uint8_t*)0x7fff0020010c = 0xff;
    *(uint8_t*)0x7fff0020010b = 0x0;
    *(uint8_t*)0x7fff0020010a = 0x20;
    *(uint8_t*)0x7fff00200109 = 0x0;
    *(uint64_t*)0x7fff00200108 = v13183;

    // 0x181736aaf: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff00200107 = 0x0;
    *(uint8_t*)0x7fff00200106 = 0x0;
    *(uint8_t*)0x7fff00200105 = 0x0;
    *(uint8_t*)0x7fff00200104 = 0x0;
    *(uint8_t*)0x7fff00200103 = 0x0;
    *(uint8_t*)0x7fff00200102 = 0x0;
    *(uint8_t*)0x7fff00200101 = 0x0;
    *(uint64_t*)0x7fff00200100 = v13216;

    // 0x181736aca: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff00200037 = 0x0;
    *(uint8_t*)0x7fff00200036 = 0x0;
    *(uint8_t*)0x7fff00200035 = 0x0;
    *(uint8_t*)0x7fff00200034 = 0x0;
    *(uint8_t*)0x7fff00200033 = 0x0;
    *(uint8_t*)0x7fff00200032 = 0x0;
    *(uint8_t*)0x7fff00200031 = 0x0;
    *(uint64_t*)0x7fff00200030 = v13258;

    // 0x181736add: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff002001a8 = v13287;

    // 0x181736aeb: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff002001b0 = v13319;

    // 0x181736af2: mov dword ptr [rbp - 0x154], r14d
    *(uint8_t*)0x7fff0020006f = 0x0;
    *(uint8_t*)0x7fff0020006e = 0x0;
    *(uint8_t*)0x7fff0020006d = 0x0;
    *(uint8_t*)0x7fff0020006c = 0x0;
    *(uint32_t*)0x7fff0020006c = 0x0;

    // 0x181736afc: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff00200027 = 0x0;
    *(uint8_t*)0x7fff00200026 = 0x0;
    *(uint8_t*)0x7fff00200025 = 0x0;
    *(uint8_t*)0x7fff00200024 = 0x0;
    *(uint8_t*)0x7fff00200023 = 0x0;
    *(uint8_t*)0x7fff00200022 = 0x0;
    *(uint8_t*)0x7fff00200021 = 0x0;
    *(uint64_t*)0x7fff00200020 = v13351;

    // 0x181736b05: mov dword ptr [rbp - 0x160], ebx
    *(uint8_t*)0x7fff00200063 = 0x0;
    *(uint8_t*)0x7fff00200062 = 0x0;
    *(uint8_t*)0x7fff00200061 = 0x0;
    *(uint8_t*)0x7fff00200060 = 0x0;
    *(uint32_t*)0x7fff00200060 = 0x0;

    // 0x181736b0e: mov dword ptr [rbp - 0x15c], r13d
    *(uint8_t*)0x7fff00200067 = 0x0;
    *(uint8_t*)0x7fff00200066 = 0x0;
    *(uint8_t*)0x7fff00200065 = 0x0;
    *(uint8_t*)0x7fff00200064 = 0x0;
    *(uint32_t*)0x7fff00200064 = 0x0;

    // 0x181736b18: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff00200140 = v13397;

    // 0x181736b1e: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff00200167 = 0x0;
    *(uint8_t*)0x7fff00200166 = 0x0;
    *(uint8_t*)0x7fff00200165 = 0x0;
    *(uint8_t*)0x7fff00200164 = 0x0;
    *(uint32_t*)0x7fff00200164 = 0x0;

    // 0x181736b24: mov dword ptr [rbp - 0x164], r11d
    *(uint8_t*)0x7fff0020005f = 0x0;
    *(uint8_t*)0x7fff0020005e = 0x0;
    *(uint8_t*)0x7fff0020005d = 0xf;
    *(uint8_t*)0x7fff0020005c = 0x73;
    *(uint32_t*)0x7fff0020005c = 0xf73;

    // 0x181736b35: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff00200170 = v13445;

    // 0x181736b3b: cmp dword ptr [rbp - 0x70], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736b44: mov dword ptr [rbp - 0x158], ebx
    *(uint8_t*)0x7fff0020006b = 0x0;
    *(uint8_t*)0x7fff0020006a = 0x0;
    *(uint8_t*)0x7fff00200069 = 0x0;
    *(uint8_t*)0x7fff00200068 = 0x0;
    *(uint32_t*)0x7fff00200068 = 0x0;

    // 0x181736b4d: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736b86: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff002000f0 = v13569;

    // 0x181736b8f: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736ba0: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736ba9: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff0020002f = 0x0;
    *(uint8_t*)0x7fff0020002e = 0x0;
    *(uint8_t*)0x7fff0020002d = 0x0;
    *(uint8_t*)0x7fff0020002c = 0x0;
    *(uint8_t*)0x7fff0020002b = 0x0;
    *(uint8_t*)0x7fff0020002a = 0x0;
    *(uint8_t*)0x7fff00200029 = 0x0;
    *(uint64_t*)0x7fff00200028 = v13626;

    // 0x181736bb2: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736bcf: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff00200073 = 0xe4;
    *(uint8_t*)0x7fff00200072 = 0x18;
    *(uint8_t*)0x7fff00200071 = 0xc;
    *(uint8_t*)0x7fff00200070 = 0x2e;
    *(uint32_t*)0x7fff00200070 = 0xe4180c2e;

    // 0x181736bf8: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736bfe: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff00200163 = 0x0;
    *(uint8_t*)0x7fff00200162 = 0x0;
    *(uint8_t*)0x7fff00200161 = 0x0;
    *(uint8_t*)0x7fff00200160 = 0x0;
    *(uint32_t*)0x7fff00200160 = 0x0;

    // 0x181736c03: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736c0c: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff00200188 = 0x0;

    // 0x181736c28: mov dword ptr [rbp - 0x70], r8d
    *(uint32_t*)0x7fff00200150 = 0x0;

    // 0x181736c42: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736c48: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff0020014b = 0x0;
    *(uint8_t*)0x7fff0020014a = 0x0;
    *(uint8_t*)0x7fff00200149 = 0x0;
    *(uint32_t*)0x7fff00200148 = 0x0;

    // 0x181736c4d: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736c52: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff002001a0 = 0x0;

    // 0x181736c72: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff00200180 = v13923;

    // 0x181736cab: mov dword ptr [rbp - 0x30], r9d
    *(uint32_t*)0x7fff00200190 = 0x0;

    // 0x181736cd5: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736ce3: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736ce9: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff00200130 = 0x0;

    // 0x181736d01: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff002001a8 = v14123;

    // 0x181736d22: mov dword ptr [rbp - 0x14c], ebx
    *(uint8_t*)0x7fff00200077 = 0x0;
    *(uint8_t*)0x7fff00200076 = 0x0;
    *(uint8_t*)0x7fff00200075 = 0x0;
    *(uint8_t*)0x7fff00200074 = 0x0;
    *(uint32_t*)0x7fff00200074 = 0x0;

    // 0x181736d52: mov dword ptr [rbp - 0x68], r10d
    *(uint8_t*)0x7fff0020015b = 0x0;
    *(uint8_t*)0x7fff0020015a = 0x0;
    *(uint8_t*)0x7fff00200159 = 0x0;
    *(uint8_t*)0x7fff00200158 = 0x0;
    *(uint32_t*)0x7fff00200158 = 0x0;

    // 0x181736d63: cmp dword ptr [rbp - 0x80], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736d6a: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff002001b0 = 0x0;

    // 0x181736d9a: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff0020015f = 0x0;
    *(uint8_t*)0x7fff0020015e = 0x0;
    *(uint8_t*)0x7fff0020015d = 0x0;
    *(uint8_t*)0x7fff0020015c = 0x0;
    *(uint32_t*)0x7fff0020015c = 0x0;

    // 0x181736dc0: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff00200170 = 0x0;

    // 0x181736e29: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736e7d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff00200117 = 0x0;
    *(uint8_t*)0x7fff00200116 = 0x0;
    *(uint8_t*)0x7fff00200115 = 0x0;
    *(uint8_t*)0x7fff00200114 = 0x0;
    *(uint8_t*)0x7fff00200113 = 0x0;
    *(uint8_t*)0x7fff00200112 = 0x0;
    *(uint8_t*)0x7fff00200111 = 0xf;
    *(uint64_t*)0x7fff00200110 = v14766;

    // 0x181736e8c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736eaa: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181736ecb: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xf73;

    // 0x181736f59: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff002000df = 0x28;
    *(uint8_t*)0x7fff002000de = 0x4b;
    *(uint8_t*)0x7fff002000dd = 0xe2;
    *(uint8_t*)0x7fff002000dc = 0x72;
    *(uint8_t*)0x7fff002000db = 0x1d;
    *(uint8_t*)0x7fff002000da = 0xfb;
    *(uint8_t*)0x7fff002000d9 = 0x62;
    *(uint64_t*)0x7fff002000d8 = v15012;

    // 0x181736fe3: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff002000f7 = 0x0;
    *(uint8_t*)0x7fff002000f6 = 0x0;
    *(uint8_t*)0x7fff002000f5 = 0x0;
    *(uint8_t*)0x7fff002000f4 = 0x0;
    *(uint8_t*)0x7fff002000f3 = 0x0;
    *(uint8_t*)0x7fff002000f2 = 0x0;
    *(uint8_t*)0x7fff002000f1 = 0x0;
    *(uint64_t*)0x7fff002000f0 = v15176;

    // 0x181736ff9: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff0020012b = 0xf4;
    *(uint8_t*)0x7fff0020012a = 0xb1;
    *(uint8_t*)0x7fff00200129 = 0x40;
    *(uint32_t*)0x7fff00200128 = 0xf4b14090;

    // 0x181737043: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x41f7b1cfaba71be7;

    // 0x1817370a6: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff002001b7 = 0x0;
    *(uint8_t*)0x7fff002001b6 = 0x0;
    *(uint8_t*)0x7fff002001b5 = 0x0;
    *(uint8_t*)0x7fff002001b4 = 0x0;
    *(uint8_t*)0x7fff002001b3 = 0x0;
    *(uint8_t*)0x7fff002001b2 = 0x0;
    *(uint8_t*)0x7fff002001b1 = 0x0;
    *(uint64_t*)0x7fff002001b0 = v15372;

    // 0x181737140: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff002000e7 = 0x4f;
    *(uint8_t*)0x7fff002000e6 = 0x87;
    *(uint8_t*)0x7fff002000e5 = 0xbe;
    *(uint8_t*)0x7fff002000e4 = 0x32;
    *(uint8_t*)0x7fff002000e3 = 0x41;
    *(uint8_t*)0x7fff002000e2 = 0x12;
    *(uint8_t*)0x7fff002000e1 = 0x7b;
    *(uint64_t*)0x7fff002000e0 = v15545;

    // 0x181737189: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff0020013f = 0x9d;
    *(uint8_t*)0x7fff0020013e = 0x11;
    *(uint8_t*)0x7fff0020013d = 0x22;
    *(uint8_t*)0x7fff0020013c = 0x72;
    *(uint8_t*)0x7fff0020013b = 0x6d;
    *(uint8_t*)0x7fff0020013a = 0xb;
    *(uint8_t*)0x7fff00200139 = 0xb8;
    *(uint64_t*)0x7fff00200138 = v15627;

    // 0x1817371a4: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff002001a7 = 0x0;
    *(uint8_t*)0x7fff002001a6 = 0x0;
    *(uint8_t*)0x7fff002001a5 = 0x0;
    *(uint8_t*)0x7fff002001a4 = 0x0;
    *(uint8_t*)0x7fff002001a3 = 0x0;
    *(uint8_t*)0x7fff002001a2 = 0x0;
    *(uint8_t*)0x7fff002001a1 = 0x0;
    *(uint64_t*)0x7fff002001a0 = v15668;

    // 0x181737235: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff00200147 = 0xb5;
    *(uint8_t*)0x7fff00200146 = 0xf3;
    *(uint8_t*)0x7fff00200145 = 0x57;
    *(uint8_t*)0x7fff00200144 = 0x13;
    *(uint8_t*)0x7fff00200143 = 0x1d;
    *(uint8_t*)0x7fff00200142 = 0x2;
    *(uint8_t*)0x7fff00200141 = 0x31;
    *(uint64_t*)0x7fff00200140 = v15816;

    // 0x18173724a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff00200198 = v15840;

    // 0x181737281: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff002001a8 = v15918;

    // 0x1817372b0: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfa3254d5b7353d5d;

    // 0x1817372c1: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfa3254d5b7353d5e;

    // 0x1817372d6: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff00200157 = 0x5c;
    *(uint8_t*)0x7fff00200156 = 0x7b;
    *(uint8_t*)0x7fff00200155 = 0xf2;
    *(uint8_t*)0x7fff00200154 = 0xf1;
    *(uint8_t*)0x7fff00200153 = 0x1e;
    *(uint8_t*)0x7fff00200152 = 0xb3;
    *(uint8_t*)0x7fff00200151 = 0xbc;
    *(uint64_t*)0x7fff00200150 = v16000;

    // 0x18173735c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff00200197 = 0x0;
    *(uint8_t*)0x7fff00200196 = 0x0;
    *(uint8_t*)0x7fff00200195 = 0x0;
    *(uint8_t*)0x7fff00200194 = 0x0;
    *(uint8_t*)0x7fff00200193 = 0x0;
    *(uint8_t*)0x7fff00200192 = 0x0;
    *(uint8_t*)0x7fff00200191 = 0x0;
    *(uint64_t*)0x7fff00200190 = v16150;

    // 0x18173739c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff002000af = 0x0;
    *(uint8_t*)0x7fff002000ae = 0x0;
    *(uint8_t*)0x7fff002000ad = 0x0;
    *(uint8_t*)0x7fff002000ac = 0x0;
    *(uint8_t*)0x7fff002000ab = 0x0;
    *(uint8_t*)0x7fff002000aa = 0x0;
    *(uint8_t*)0x7fff002000a9 = 0x0;
    *(uint64_t*)0x7fff002000a8 = v16230;

    // 0x1817373b3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff00200187 = 0x0;
    *(uint8_t*)0x7fff00200186 = 0x0;
    *(uint8_t*)0x7fff00200185 = 0x0;
    *(uint8_t*)0x7fff00200184 = 0x0;
    *(uint8_t*)0x7fff00200183 = 0x0;
    *(uint8_t*)0x7fff00200182 = 0x0;
    *(uint8_t*)0x7fff00200181 = 0x0;
    *(uint64_t*)0x7fff00200180 = v16263;

    // 0x181737435: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff00200177 = 0x0;
    *(uint8_t*)0x7fff00200176 = 0x0;
    *(uint8_t*)0x7fff00200175 = 0x0;
    *(uint8_t*)0x7fff00200174 = 0x0;
    *(uint8_t*)0x7fff00200173 = 0x0;
    *(uint8_t*)0x7fff00200172 = 0x0;
    *(uint8_t*)0x7fff00200171 = 0x0;
    *(uint64_t*)0x7fff00200170 = v16416;

    // 0x181737446: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff00200137 = 0x12;
    *(uint8_t*)0x7fff00200136 = 0x45;
    *(uint8_t*)0x7fff00200135 = 0xd5;
    *(uint8_t*)0x7fff00200134 = 0xbc;
    *(uint8_t*)0x7fff00200133 = 0x6e;
    *(uint8_t*)0x7fff00200132 = 0x53;
    *(uint8_t*)0x7fff00200131 = 0x8f;
    *(uint64_t*)0x7fff00200130 = v16452;

    // 0x18173755c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xed26bec0e6ca7b14;

    // 0x1817375e3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff002001af = 0xa;
    *(uint8_t*)0x7fff002001ae = 0xc2;
    *(uint8_t*)0x7fff002001ad = 0x1e;
    *(uint8_t*)0x7fff002001ac = 0xc;
    *(uint8_t*)0x7fff002001ab = 0x99;
    *(uint8_t*)0x7fff002001aa = 0xf9;
    *(uint8_t*)0x7fff002001a9 = 0x9a;
    *(uint64_t*)0x7fff002001a8 = v16958;

    // 0x181737623: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff0020018f = 0x0;
    *(uint8_t*)0x7fff0020018e = 0x0;
    *(uint8_t*)0x7fff0020018d = 0x0;
    *(uint8_t*)0x7fff0020018c = 0x0;
    *(uint8_t*)0x7fff0020018b = 0x0;
    *(uint8_t*)0x7fff0020018a = 0x0;
    *(uint8_t*)0x7fff00200189 = 0x0;
    *(uint64_t*)0x7fff00200188 = v16833;

    // 0x18173766f: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff002000bf = 0x0;
    *(uint8_t*)0x7fff002000be = 0x0;
    *(uint8_t*)0x7fff002000bd = 0x0;
    *(uint8_t*)0x7fff002000bc = 0x0;
    *(uint8_t*)0x7fff002000bb = 0x0;
    *(uint8_t*)0x7fff002000ba = 0x0;
    *(uint8_t*)0x7fff002000b9 = 0x0;
    *(uint64_t*)0x7fff002000b8 = v17138;

    // 0x181737692: cmp r12, 0x5c0607cb
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817376a3: cmp rax, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817376b9: cmp rdi, rsi
    *(bytes<0>*)<sym> = v17071;

    // 0x1817376ce: mov qword ptr [r10 + r14], rsi
    *(uint8_t*)0x7fff0020011f = 0xa5;
    *(uint8_t*)0x7fff0020011e = 0x6a;
    *(uint8_t*)0x7fff0020011d = 0xe1;
    *(uint8_t*)0x7fff0020011c = 0x39;
    *(uint64_t*)0x7fff00200118 = v17247;

    // 0x1817376d2: cmp rdi, r9
    *(bytes<0>*)<sym> = v17071;

    // 0x1817376e7: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff0020019f = 0x0;
    *(uint8_t*)0x7fff0020019e = 0x0;
    *(uint8_t*)0x7fff0020019d = 0x0;
    *(uint8_t*)0x7fff0020019c = 0x0;
    *(uint8_t*)0x7fff0020019b = 0x0;
    *(uint8_t*)0x7fff0020019a = 0x0;
    *(uint8_t*)0x7fff00200199 = 0x0;
    *(uint64_t*)0x7fff00200198 = v17294;

    // 0x181737783: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff00200087 = t354;
    *(uint8_t*)0x7fff00200086 = t355;
    *(uint8_t*)0x7fff00200085 = t356;
    *(uint8_t*)0x7fff00200084 = t357;
    *(uint8_t*)0x7fff00200083 = t358;
    *(uint8_t*)0x7fff00200082 = t359;
    *(uint8_t*)0x7fff00200081 = t360;
    *(uint64_t*)0x7fff00200080 = v17473;

    // 0x18173779e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff0020007f = t361;
    *(uint8_t*)0x7fff0020007e = t362;
    *(uint8_t*)0x7fff0020007d = t363;
    *(uint8_t*)0x7fff0020007c = t364;
    *(uint8_t*)0x7fff0020007b = t365;
    *(uint8_t*)0x7fff0020007a = t366;
    *(uint8_t*)0x7fff00200079 = t367;
    *(uint64_t*)0x7fff00200078 = v17513;

    // 0x1817377dd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff0020016f = t368;
    *(uint8_t*)0x7fff0020016e = t369;
    *(uint8_t*)0x7fff0020016d = t370;
    *(uint8_t*)0x7fff0020016c = t371;
    *(uint8_t*)0x7fff0020016b = t372;
    *(uint8_t*)0x7fff0020016a = t373;
    *(uint8_t*)0x7fff00200169 = t374;
    *(uint64_t*)0x7fff00200168 = v17575;

    // 0x18173787b: cmp r12, r13
    *(bytes<0>*)<sym> = 0xffffffffc18e650f;

    // 0x181737887: cmp rcx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173788d: cmp rsi, r9
    *(bytes<0>*)<sym> = v17701;

    // 0x181737894: cmp rsi, r12
    *(bytes<0>*)<sym> = v17701;

    // 0x1817379b8: cmp rax, r13
    *(bytes<0>*)<sym> = 0xffffffff1be7f3d2;

    // 0x1817379c4: cmp r14, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817379cb: cmp rdi, rsi
    *(bytes<0>*)<sym> = v18044;

    // 0x1817379e8: mov dword ptr [r13 + rsi], ebx
    *(uint8_t*)0x7fff0020011b = 0xf4;
    *(uint8_t*)0x7fff0020011a = 0xb1;
    *(uint8_t*)0x7fff00200119 = 0x40;
    *(uint32_t*)0x7fff00200118 = 0xf4b14090;

    // 0x1817379ed: cmp rdi, rax
    *(bytes<0>*)<sym> = v18044;

    // 0x1817379fb: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff002001df = 0xa;
    *(uint8_t*)0x7fff002001de = 0xc2;
    *(uint8_t*)0x7fff002001dd = 0x1e;
    *(uint8_t*)0x7fff002001dc = 0xc;
    *(uint8_t*)0x7fff002001db = 0x99;
    *(uint8_t*)0x7fff002001da = 0xf9;
    *(uint8_t*)0x7fff002001d9 = 0x9a;
    *(uint64_t*)0x7fff002001d8 = v18207;

    // 0x181737a05: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff002001e7 = 0x0;
    *(uint8_t*)0x7fff002001e6 = 0x0;
    *(uint8_t*)0x7fff002001e5 = 0x0;
    *(uint8_t*)0x7fff002001e4 = 0x0;
    *(uint8_t*)0x7fff002001e3 = 0x0;
    *(uint8_t*)0x7fff002001e2 = 0x0;
    *(uint8_t*)0x7fff002001e1 = 0x0;
    *(uint64_t*)0x7fff002001e0 = v18220;

    // 0x181737a10: mov qword ptr [rax + 0x38], rsi
    *(uint8_t*)0x7fff00200217 = t375;
    *(uint8_t*)0x7fff00200216 = t376;
    *(uint8_t*)0x7fff00200215 = t377;
    *(uint8_t*)0x7fff00200214 = t378;
    *(uint8_t*)0x7fff00200213 = t379;
    *(uint8_t*)0x7fff00200212 = t380;
    *(uint8_t*)0x7fff00200211 = t381;
    *(uint64_t*)0x7fff00200210 = v18233;

    // 0x181737a1b: mov qword ptr [rax + 0x78], rsi
    *(uint8_t*)0x7fff00200257 = t382;
    *(uint8_t*)0x7fff00200256 = t383;
    *(uint8_t*)0x7fff00200255 = t384;
    *(uint8_t*)0x7fff00200254 = t385;
    *(uint8_t*)0x7fff00200253 = t386;
    *(uint8_t*)0x7fff00200252 = t387;
    *(uint8_t*)0x7fff00200251 = t388;
    *(uint64_t*)0x7fff00200250 = v18246;

    // 0x181737a23: mov qword ptr [rax + 0x80], rsi
    *(uint8_t*)0x7fff0020025f = t389;
    *(uint8_t*)0x7fff0020025e = t390;
    *(uint8_t*)0x7fff0020025d = t391;
    *(uint8_t*)0x7fff0020025c = t392;
    *(uint8_t*)0x7fff0020025b = t393;
    *(uint8_t*)0x7fff0020025a = t394;
    *(uint8_t*)0x7fff00200259 = t395;
    *(uint64_t*)0x7fff00200258 = v18259;

    // 0x181737a2a: mov qword ptr [rax + 0xa0], r8
    *(uint8_t*)0x7fff0020027f = 0x0;
    *(uint8_t*)0x7fff0020027e = 0x0;
    *(uint8_t*)0x7fff0020027d = 0x0;
    *(uint8_t*)0x7fff0020027c = 0x0;
    *(uint8_t*)0x7fff0020027b = 0x0;
    *(uint8_t*)0x7fff0020027a = 0x0;
    *(uint8_t*)0x7fff00200279 = 0x0;
    *(uint64_t*)0x7fff00200278 = v17669;

    // 0x181737a31: mov qword ptr [rax + 0xc8], r9
    *(uint8_t*)0x7fff002002a7 = t396;
    *(uint8_t*)0x7fff002002a6 = t397;
    *(uint8_t*)0x7fff002002a5 = t398;
    *(uint8_t*)0x7fff002002a4 = t399;
    *(uint8_t*)0x7fff002002a3 = t400;
    *(uint8_t*)0x7fff002002a2 = t401;
    *(uint8_t*)0x7fff002002a1 = t402;
    *(uint64_t*)0x7fff002002a0 = v17968;

    // 0x181737a38: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff002002ff = 0x0;
    *(uint8_t*)0x7fff002002fe = 0x0;
    *(uint8_t*)0x7fff002002fd = 0x0;
    *(uint8_t*)0x7fff002002fc = 0x0;
    *(uint8_t*)0x7fff002002fb = 0x0;
    *(uint8_t*)0x7fff002002fa = 0x0;
    *(uint8_t*)0x7fff002002f9 = 0x0;
    *(uint64_t*)0x7fff002002f8 = v18032;

    // 0x181737a8a: mov qword ptr [r9 + 0x190], rax
    *(uint8_t*)0x7fff0020036f = 0x0;
    *(uint8_t*)0x7fff0020036e = 0x0;
    *(uint8_t*)0x7fff0020036d = 0x0;
    *(uint8_t*)0x7fff0020036c = 0x0;
    *(uint8_t*)0x7fff0020036b = 0x0;
    *(uint8_t*)0x7fff0020036a = 0x0;
    *(uint8_t*)0x7fff00200369 = 0x0;
    *(uint64_t*)0x7fff00200368 = v18387;

    // 0x181737ad9: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff00200377 = 0xb6;
    *(uint8_t*)0x7fff00200376 = 0x1f;
    *(uint8_t*)0x7fff00200375 = 0x81;
    *(uint8_t*)0x7fff00200374 = 0xfb;
    *(uint8_t*)0x7fff00200373 = 0x29;
    *(uint8_t*)0x7fff00200372 = 0xf3;
    *(uint8_t*)0x7fff00200371 = 0xb0;
    *(uint64_t*)0x7fff00200370 = v18464;

    // 0x1803c42a6: call 0x180390039
    *(uint8_t*)0x7fff002001d7 = 0x0;
    *(uint8_t*)0x7fff002001d6 = 0x0;
    *(uint8_t*)0x7fff002001d5 = 0x0;
    *(uint8_t*)0x7fff002001d4 = 0x1;
    *(uint8_t*)0x7fff002001d3 = 0x80;
    *(uint8_t*)0x7fff002001d2 = 0x3c;
    *(uint8_t*)0x7fff002001d1 = 0x42;
    *(uint64_t*)0x7fff002001d0 = 0x1803c42ab;
```
