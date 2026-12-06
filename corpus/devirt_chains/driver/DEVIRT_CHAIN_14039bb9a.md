# Devirtualized pseudocode — chain driver_14039bb9a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039bb9a` |
| seed | `0x10e6644efb3de91d` |
| insns_emulated | `10000` |
| expected_insns | `1078` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3a66cb3ece058d7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1963 |
| raw mem_writes | 18067 |
| stmts after lifting | 20030 |
| constant-only writes before fold | 18649 |
| constant-only writes after fold  | 18649 |
| byte-stores coalesced | 240 |
| stmts killed by DCE | 17764 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.47 |

## Final register state (meta.final_regs)

```
   rax = 0x55097919d8078aca
   rcx = 0xbc8a35fd27a3ad7e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3a66cb3ece058d80
```

## CSE common sub-expressions

```
    t1 = (v3390 + v3615)
    t2 = zext<?>(v5112)
    t3 = zext<?>(v5115)
    t4 = zext<?>(v5126)
    t5 = zext<?>(v5136)
    t6 = zext<?>(v5145)
    t7 = zext<?>(v5175)
    t8 = zext<?>(v5180)
    t9 = concat(0x0, ((v5200 == 0) ? 0x1 : 0x0))
   t10 = concat(0x0, (((~(v5213) & ~(v5217)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v5221)
   t12 = zext<?>(v5232)
   t13 = zext<?>(v5241)
   t14 = zext<?>(v5250)
   t15 = zext<?>(v5258)
   t16 = zext<?>(v5267)
   t17 = zext<?>(v5275)
   t18 = zext<?>(v5283)
   t19 = zext<?>(v5302)
   t20 = zext<?>(v5305)
   t21 = zext<?>(v5313)
   t22 = concat(extract<63:8>(v5314), ((v5327 == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, ((((~(v5213) & ~(v5217)) == 1) ? 0x1 : 0x0) & ((v5327 == 1) ? 0x1 : 0x0)))
   t24 = concat(extract<63:8>(v5268), (((~(v5340) & ~(v5344)) == 1) ? 0x1 : 0x0))
   t25 = concat(extract<63:8>(v5268), ((((~(v5340) & ~(v5344)) == 1) ? 0x1 : 0x0) | ((((~(v5213) & ~(v5217)) == 1) ? 0x1 : 0x0) & ((v5327 == 1) ? 0x1 : 0x0))))
   t26 = concat(extract<63:8>(v5251), ((v5360 == 0) ? 0x1 : 0x0))
   t27 = concat(extract<63:8>(v5314), ((v5360 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v5200 == 0) ? 0x1 : 0x0) & ((v5360 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((v5200 == 0) ? 0x1 : 0x0) & ((v5360 == 1) ? 0x1 : 0x0)) | ((v5360 == 0) ? 0x1 : 0x0)))
   t30 = concat(0x0, (((((v5200 == 0) ? 0x1 : 0x0) & ((v5360 == 1) ? 0x1 : 0x0)) | ((v5360 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5305)))
   t31 = concat(0x0, -((((((v5200 == 0) ? 0x1 : 0x0) & ((v5360 == 1) ? 0x1 : 0x0)) | ((v5360 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5305))))
   t32 = concat(0x0, (-((((((v5200 == 0) ? 0x1 : 0x0) & ((v5360 == 1) ? 0x1 : 0x0)) | ((v5360 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5305))) + ((((~(v5340) & ~(v5344)) == 1) ? 0x1 : 0x0) | ((((~(v5213) & ~(v5217)) == 1) ? 0x1 : 0x0) & ((v5327 == 1) ? 0x1 : 0x0)))))
   t33 = zext<?>(v5405)
   t34 = zext<?>(v5408)
   t35 = zext<?>(v5416)
   t36 = zext<?>(v5424)
   t37 = (v6705 ^ v6701)
   t38 = (v6707 * v6701)
   t39 = (v6718 >> 0x3c)
   t40 = (v6727 >> 0x20)
   t41 = (v6729 >> (zext<64>(extract<7:0>(v6720)) & 0x3f))
   t42 = (v6736 ^ v6714)
   t43 = (v6753 * v6701)
   t44 = (v6766 ^ v6764)
   t45 = (v6768 * v6764)
   t46 = (v6779 >> 0x3c)
   t47 = (v6788 >> 0x20)
   t48 = (v6790 >> (zext<64>(extract<7:0>(v6781)) & 0x3f))
   t49 = (v6797 ^ v6775)
   t50 = (v6804 * v6764)
   t51 = (v6760 ^ v6811)
   t52 = concat(0x0, ((v6863 == 1) ? 0x1 : 0x0))
   t53 = (v6869 ^ v6867)
   t54 = (v6871 * v6867)
   t55 = (v6882 >> 0x3c)
   t56 = (v6891 >> 0x20)
   t57 = (v6893 >> (zext<64>(extract<7:0>(v6884)) & 0x3f))
   t58 = (v6900 ^ v6878)
   t59 = (v6914 * v6867)
   t60 = (v6921 ^ v6811)
   t61 = concat(0x0, ((v6947 == 1) ? 0x1 : 0x0))
   t62 = (v6953 ^ v6951)
   t63 = (v6955 * v6951)
   t64 = (v6966 >> 0x3c)
   t65 = (v6975 >> 0x20)
   t66 = (v6977 >> (zext<64>(extract<7:0>(v6968)) & 0x3f))
   t67 = (v6984 ^ v6962)
   t68 = (v6991 * v6951)
   t69 = (v6998 ^ v6811)
   t70 = concat(0x0, ((v7024 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v7028)
   t72 = (v6703 ^ v7043)
   t73 = (v7045 * v7043)
   t74 = (v7056 >> 0x3c)
   t75 = (v7065 >> 0x20)
   t76 = (v7067 >> (zext<64>(extract<7:0>(v7058)) & 0x3f))
   t77 = (v7074 ^ v7052)
   t78 = (v7081 * v7043)
   t79 = (v7088 ^ v6811)
   t80 = (v7131 + v7123)
   t81 = (v7217 - v7210)
   t82 = (v7219 + v7227)
   t83 = (v7626 + v7628)
   t84 = -(v7770)
   t85 = (v7327 - v7770)
   t86 = (v7861 - v7863)
   t87 = (v7877 - v7863)
   t88 = (v8437 * v8435)
   t89 = (v8443 >> 0x20)
   t90 = (v8452 >> 0x3c)
   t91 = (v8445 >> (zext<64>(extract<7:0>(v8454)) & 0x3f))
   t92 = concat(extract<63:8>(v8454), 0x1)
   t93 = (v10740 ^ v10738)
   t94 = (v10742 * v10738)
   t95 = (v10753 >> 0x3c)
   t96 = (v10762 >> 0x20)
   t97 = (v10764 >> (zext<64>(extract<7:0>(v10755)) & 0x3f))
   t98 = (v10771 ^ v10749)
   t99 = (v10787 ^ v10785)
  t100 = (v10789 * v10785)
  t101 = (v10800 >> 0x3c)
  t102 = (v10809 >> 0x20)
  t103 = (v10811 >> (zext<64>(extract<7:0>(v10802)) & 0x3f))
  t104 = (v10778 * v10738)
  t105 = (v10818 ^ v10796)
  t106 = (v10829 * v10785)
  t107 = (v10836 ^ v10825)
  t108 = (v10849 ^ v10847)
  t109 = (v10851 * v10847)
  t110 = (v10862 >> 0x3c)
  t111 = (v10871 >> 0x20)
  t112 = (v10873 >> (zext<64>(extract<7:0>(v10864)) & 0x3f))
  t113 = (v10887 ^ v10840)
  t114 = (v10880 ^ v10858)
  t115 = (v10896 * v10847)
  t116 = (v10903 ^ v10825)
  t117 = (v10914 ^ v10907)
  t118 = (v10916 | v10889)
  t119 = (v10736 ^ v10930)
  t120 = (v10932 * v10930)
  t121 = (v10943 >> 0x3c)
  t122 = (v10952 >> 0x20)
  t123 = (v10954 >> (zext<64>(extract<7:0>(v10945)) & 0x3f))
  t124 = (v10961 ^ v10939)
  t125 = (v10968 * v10930)
  t126 = (v10975 ^ v10825)
  t127 = (v10986 ^ v10979)
  t128 = (v10988 | v10923)
  t129 = concat(0x0, ((v11099 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v11105)
  t131 = (v12481 - v12465)
  t132 = (v12627 - v12620)
  t133 = (v12637 + v12629)
  t134 = (v12671 + v12665)
  t135 = (v13097 - v13099)
  t136 = (v13129 + v13095)
  t137 = (v13095 * v13180)
  t138 = (v13182 + v13129)
  t139 = (v13200 - v13196)
  t140 = (v13146 - v13272)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v3262)
  t226 = extract<55:48>(v3262)
  t227 = extract<47:40>(v3262)
  t228 = extract<39:32>(v3262)
  t229 = extract<31:24>(v3262)
  t230 = extract<23:16>(v3262)
  t231 = extract<15:8>(v3262)
  t232 = extract<63:56>(v3275)
  t233 = extract<55:48>(v3275)
  t234 = extract<47:40>(v3275)
  t235 = extract<39:32>(v3275)
  t236 = extract<31:24>(v3275)
  t237 = extract<23:16>(v3275)
  t238 = extract<15:8>(v3275)
  t239 = extract<63:56>(v3288)
  t240 = extract<55:48>(v3288)
  t241 = extract<47:40>(v3288)
  t242 = extract<39:32>(v3288)
  t243 = extract<31:24>(v3288)
  t244 = extract<23:16>(v3288)
  t245 = extract<15:8>(v3288)
  t246 = extract<63:56>(v3301)
  t247 = extract<55:48>(v3301)
  t248 = extract<47:40>(v3301)
  t249 = extract<39:32>(v3301)
  t250 = extract<31:24>(v3301)
  t251 = extract<23:16>(v3301)
  t252 = extract<15:8>(v3301)
  t253 = extract<63:56>(v3327)
  t254 = extract<55:48>(v3327)
  t255 = extract<47:40>(v3327)
  t256 = extract<39:32>(v3327)
  t257 = extract<31:24>(v3327)
  t258 = extract<23:16>(v3327)
  t259 = extract<15:8>(v3327)
  t260 = extract<63:56>(v3340)
  t261 = extract<55:48>(v3340)
  t262 = extract<47:40>(v3340)
  t263 = extract<39:32>(v3340)
  t264 = extract<31:24>(v3340)
  t265 = extract<23:16>(v3340)
  t266 = extract<15:8>(v3340)
  t267 = extract<63:56>(v3353)
  t268 = extract<55:48>(v3353)
  t269 = extract<47:40>(v3353)
  t270 = extract<39:32>(v3353)
  t271 = extract<31:24>(v3353)
  t272 = extract<23:16>(v3353)
  t273 = extract<15:8>(v3353)
  t274 = extract<63:56>(v3366)
  t275 = extract<55:48>(v3366)
  t276 = extract<47:40>(v3366)
  t277 = extract<39:32>(v3366)
  t278 = extract<31:24>(v3366)
  t279 = extract<23:16>(v3366)
  t280 = extract<15:8>(v3366)
  t281 = extract<63:56>(v3634)
  t282 = extract<55:48>(v3634)
  t283 = extract<47:40>(v3634)
  t284 = extract<39:32>(v3634)
  t285 = extract<31:24>(v3634)
  t286 = extract<23:16>(v3634)
  t287 = extract<15:8>(v3634)
  t288 = extract<7:0>(v4987)
  t289 = extract<31:0>(v5110)
  t290 = -(v5112)
  t291 = (v5115 & 0x3fff)
  t292 = -(extract<31:0>(v5110))
  t293 = (v5136 & 0x3fff)
  t294 = (v5175 >> 0xe)
  t295 = (extract<15:0>(v5126) - extract<15:0>(v5145))
  t296 = (v5180 + extract<31:0>(v5202))
  t297 = -(v5221)
  t298 = (v5241 & 0x3fff)
  t299 = (v5232 + extract<31:0>(v5219))
  t300 = (0x3fff & v5258)
  t301 = (v5258 << 0xe)
  t302 = (v5275 | v5145)
  t303 = extract<31:0>(v5178)
  t304 = (v5302 >> 0x1c)
  t305 = extract<31:0>(v5219)
  t306 = (v5313 & 0x3fff)
  t307 = (extract<15:0>(v5250) - extract<15:0>(v5267))
  t308 = (-((((((v5200 == 0) ? 0x1 : 0x0) & ((v5360 == 1) ? 0x1 : 0x0)) | ((v5360 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5305))) + ((((~(v5340) & ~(v5344)) == 1) ? 0x1 : 0x0) | ((((~(v5213) & ~(v5217)) == 1) ? 0x1 : 0x0) & ((v5327 == 1) ? 0x1 : 0x0))))
  t309 = zext<?>(v5404)
  t310 = (v5405 << 0x1c)
  t311 = (v5283 & 0xfffffff)
  t312 = (v5416 | v5408)
  t313 = extract<63:56>(v5425)
  t314 = extract<55:48>(v5425)
  t315 = extract<47:40>(v5425)
  t316 = extract<39:32>(v5425)
  t317 = extract<31:24>(v5424)
  t318 = extract<23:16>(v5424)
  t319 = extract<15:8>(v5424)
  t320 = extract<7:0>(v5424)
  t321 = extract<63:56>(v5797)
  t322 = extract<55:48>(v5797)
  t323 = extract<47:40>(v5797)
  t324 = extract<39:32>(v5797)
  t325 = extract<31:24>(v5797)
  t326 = extract<23:16>(v5797)
  t327 = extract<15:8>(v5797)
  t328 = extract<63:56>(v6349)
  t329 = extract<55:48>(v6349)
  t330 = extract<47:40>(v6349)
  t331 = extract<39:32>(v6349)
  t332 = extract<31:24>(v6349)
  t333 = extract<23:16>(v6349)
  t334 = extract<15:8>(v6349)
  t335 = (v6841 - v6848)
  t336 = (v6925 - v6932)
  t337 = (v7002 - v7009)
  t338 = (extract<31:0>(v7026) & extract<31:0>(v6949))
  t339 = extract<63:56>(v7842)
  t340 = extract<55:48>(v7842)
  t341 = extract<47:40>(v7842)
  t342 = extract<39:32>(v7842)
  t343 = extract<63:56>(v7935)
  t344 = extract<55:48>(v7935)
  t345 = extract<47:40>(v7935)
  t346 = extract<39:32>(v7935)
  t347 = extract<31:24>(v7935)
  t348 = extract<23:16>(v7935)
  t349 = extract<15:8>(v7935)
  t350 = extract<63:56>(v8283)
  t351 = extract<55:48>(v8283)
  t352 = extract<47:40>(v8283)
  t353 = extract<39:32>(v8283)
  t354 = extract<31:24>(v8283)
  t355 = extract<23:16>(v8283)
  t356 = extract<15:8>(v8283)
  t357 = extract<63:56>(v8259)
  t358 = extract<55:48>(v8259)
  t359 = extract<47:40>(v8259)
  t360 = extract<39:32>(v8259)
  t361 = extract<31:24>(v8259)
  t362 = extract<23:16>(v8259)
  t363 = extract<15:8>(v8259)
  t364 = extract<63:56>(v8281)
  t365 = extract<55:48>(v8281)
  t366 = extract<47:40>(v8281)
  t367 = extract<39:32>(v8281)
  t368 = extract<31:24>(v8281)
  t369 = extract<23:16>(v8281)
  t370 = extract<15:8>(v8281)
  t371 = extract<63:56>(v8299)
  t372 = extract<55:48>(v8299)
  t373 = extract<47:40>(v8299)
  t374 = extract<39:32>(v8299)
  t375 = extract<31:24>(v8299)
  t376 = extract<23:16>(v8299)
  t377 = extract<15:8>(v8299)
  t378 = extract<63:56>(v8289)
  t379 = extract<55:48>(v8289)
  t380 = extract<47:40>(v8289)
  t381 = extract<39:32>(v8289)
  t382 = extract<31:24>(v8289)
  t383 = extract<23:16>(v8289)
  t384 = extract<15:8>(v8289)
  t385 = extract<63:56>(v8297)
  t386 = extract<55:48>(v8297)
  t387 = extract<47:40>(v8297)
  t388 = extract<39:32>(v8297)
  t389 = extract<31:24>(v8297)
  t390 = extract<23:16>(v8297)
  t391 = extract<15:8>(v8297)
  t392 = extract<63:56>(v8454)
  t393 = extract<55:48>(v8454)
  t394 = extract<47:40>(v8454)
  t395 = extract<39:32>(v8454)
  t396 = extract<31:24>(v8454)
  t397 = extract<23:16>(v8454)
  t398 = extract<15:8>(v8454)
  t399 = extract<63:56>(v8461)
  t400 = extract<55:48>(v8461)
  t401 = extract<47:40>(v8461)
  t402 = extract<39:32>(v8461)
  t403 = extract<31:24>(v8461)
  t404 = extract<23:16>(v8461)
  t405 = extract<15:8>(v8461)
  t406 = extract<63:56>(v8533)
  t407 = extract<55:48>(v8533)
  t408 = extract<47:40>(v8533)
  t409 = extract<39:32>(v8533)
  t410 = extract<31:24>(v8533)
  t411 = extract<23:16>(v8533)
  t412 = extract<15:8>(v8533)
  t413 = extract<63:56>(v8515)
  t414 = extract<55:48>(v8515)
  t415 = extract<47:40>(v8515)
  t416 = extract<39:32>(v8515)
  t417 = extract<31:24>(v8515)
  t418 = extract<23:16>(v8515)
  t419 = extract<15:8>(v8515)
  t420 = extract<63:56>(v8530)
  t421 = extract<55:48>(v8530)
  t422 = extract<47:40>(v8530)
  t423 = extract<39:32>(v8530)
  t424 = extract<31:24>(v8530)
  t425 = extract<23:16>(v8530)
  t426 = extract<15:8>(v8530)
  t427 = extract<63:56>(v8536)
  t428 = extract<55:48>(v8536)
  t429 = extract<47:40>(v8536)
  t430 = extract<39:32>(v8536)
  t431 = extract<31:24>(v8536)
  t432 = extract<23:16>(v8536)
  t433 = extract<15:8>(v8536)
  t434 = extract<63:56>(v8518)
  t435 = extract<55:48>(v8518)
  t436 = extract<47:40>(v8518)
  t437 = extract<39:32>(v8518)
  t438 = extract<31:24>(v8518)
  t439 = extract<23:16>(v8518)
  t440 = extract<15:8>(v8518)
  t441 = extract<63:56>(v8884)
  t442 = extract<55:48>(v8884)
  t443 = extract<47:40>(v8884)
  t444 = extract<39:32>(v8884)
  t445 = extract<31:24>(v8884)
  t446 = extract<23:16>(v8884)
  t447 = extract<15:8>(v8884)
  t448 = extract<63:56>(v8521)
  t449 = extract<55:48>(v8521)
  t450 = extract<47:40>(v8521)
  t451 = extract<39:32>(v8521)
  t452 = extract<31:24>(v8521)
  t453 = extract<23:16>(v8521)
  t454 = extract<15:8>(v8521)
  t455 = extract<63:56>(v8303)
  t456 = extract<55:48>(v8303)
  t457 = extract<47:40>(v8303)
  t458 = extract<39:32>(v8303)
  t459 = extract<31:24>(v8303)
  t460 = extract<23:16>(v8303)
  t461 = extract<15:8>(v8303)
  t462 = (extract<31:0>(v11103) | 0x598492)
  t463 = extract<63:56>(v11322)
  t464 = extract<55:48>(v11322)
  t465 = extract<47:40>(v11322)
  t466 = extract<39:32>(v11322)
  t467 = extract<31:24>(v11322)
  t468 = extract<23:16>(v11322)
  t469 = extract<15:8>(v11322)
  t470 = extract<63:56>(v11376)
  t471 = extract<55:48>(v11376)
  t472 = extract<47:40>(v11376)
  t473 = extract<39:32>(v11376)
  t474 = extract<31:24>(v11376)
  t475 = extract<23:16>(v11376)
  t476 = extract<15:8>(v11376)
  t477 = extract<63:56>(v12679)
  t478 = extract<55:48>(v12679)
  t479 = extract<47:40>(v12679)
  t480 = extract<39:32>(v12679)
  t481 = extract<31:24>(v12679)
  t482 = extract<23:16>(v12679)
  t483 = extract<15:8>(v12679)
  t484 = extract<63:56>(v13954)
  t485 = extract<55:48>(v13954)
  t486 = extract<47:40>(v13954)
  t487 = extract<39:32>(v13954)
  t488 = extract<31:24>(v13954)
  t489 = extract<23:16>(v13954)
  t490 = extract<15:8>(v13954)
  t491 = extract<63:56>(v13952)
  t492 = extract<55:48>(v13952)
  t493 = extract<47:40>(v13952)
  t494 = extract<39:32>(v13952)
  t495 = extract<31:24>(v13952)
  t496 = extract<23:16>(v13952)
  t497 = extract<15:8>(v13952)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d1e009: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b056a5: mov rbp, rsp
    rbp = v2770;

    // 0x142b056af: mov r15, r12
    r15 = v2673;

    // 0x142b056b2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142b056ba: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142b056c6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142b056e7: mov r8, rdx
    r8 = v2820;

    // 0x142b056ea: xor r8, rax
    r8 = v2822;

    // 0x142b056f1: mov rcx, r8
    rcx = v2833;

    // 0x142b056f8: mov rdi, r8
    rdi = v2833;

    // 0x142b05717: mov r8, rdx
    r8 = v2820;

    // 0x142b0571a: xor r8, rax
    r8 = v2875;

    // 0x142b05721: mov rcx, r8
    rcx = v2886;

    // 0x142b05728: mov r9, r8
    r9 = v2886;

    // 0x142b0575a: mov r8, rdx
    r8 = v2820;

    // 0x142b0575d: xor r8, r9
    r8 = v2953;

    // 0x142b05764: mov rcx, r8
    rcx = v2964;

    // 0x142b0576b: mov r10, r8
    r10 = v2964;

    // 0x142b057a5: or rcx, rax
    rcx = v2935;

    // 0x142b057b5: xor rdx, r9
    rdx = v3065;

    // 0x142b057bc: mov rcx, rdx
    rcx = v3074;

    // 0x142b057c3: mov r10, rdx
    r10 = v3074;

    // 0x142b057f7: imul rcx, rdi
    rcx = v3157;

    // 0x142b05817: mov rax, r11
    rax = v2794;

    // 0x142b0582d: add rsi, r8
    rsi = v3229;

    // 0x142b05830: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x142b05837: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x142b05842: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x142b0584d: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x142b05855: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x142b05860: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x142b0586b: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x142b05879: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x142b05884: mov rcx, qword ptr [r15 + 0x158]
    rcx = v2059;

    // 0x142b0588f: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x142b058a4: mov r14, qword ptr [r15 + 0xe8]
    r14 = v2051;

    // 0x142b058c6: mov r10, rsi
    r10 = v3396;

    // 0x142b058c9: xor r10, r9
    r10 = v3398;

    // 0x142b058d0: mov rcx, r10
    rcx = v3409;

    // 0x142b058d7: mov r8, r10
    r8 = v3409;

    // 0x142b058ee: mov rbx, rsi
    rbx = v3396;

    // 0x142b058f1: xor rbx, r11
    rbx = v3445;

    // 0x142b058f8: mov rcx, rbx
    rcx = v3456;

    // 0x142b058ff: mov r10, rbx
    r10 = v3456;

    // 0x142b05921: mov r11, rsi
    r11 = v3396;

    // 0x142b05924: xor r11, r9
    r11 = v3507;

    // 0x142b0592b: mov rcx, r11
    rcx = v3518;

    // 0x142b05932: mov rbx, r11
    rbx = v3518;

    // 0x142b05960: mov r11, r9
    r11 = v3576;

    // 0x142b0598e: add r14, r10
    r14 = t1;

    // 0x142b059d5: xor rsi, r11
    rsi = v3718;

    // 0x142b059dc: mov rcx, rsi
    rcx = v3727;

    // 0x142b059e3: mov r14, rsi
    r14 = v3727;

    // 0x142b059ea: shr r14, cl
    r14 = v3742;

    // 0x142b05a19: imul rcx, rsi
    rcx = v3817;

    // 0x142b05a29: mov r15, qword ptr [rbp - 0x10]
    r15 = v3180;

    // 0x142b05a31: add r9, r10
    r9 = v3847;

    // 0x142b05a4d: mov r11, rdi
    r11 = v3871;

    // 0x142b05a50: xor r11, r9
    r11 = v3873;

    // 0x142b05a57: mov rcx, r11
    rcx = v3884;

    // 0x142b05a5e: mov r10, r11
    r10 = v3884;

    // 0x142b05a72: mov r14, rdi
    r14 = v3871;

    // 0x142b05a75: xor r14, rbx
    r14 = v3913;

    // 0x142b05a7c: mov rcx, r14
    rcx = v3924;

    // 0x142b05a83: mov r8, r14
    r8 = v3924;

    // 0x142b05ab5: mov r11, rdi
    r11 = v3871;

    // 0x142b05ab8: xor r11, r10
    r11 = v3991;

    // 0x142b05abf: mov rcx, r11
    rcx = v4002;

    // 0x142b05ac6: mov rbx, r11
    rbx = v4002;

    // 0x142b05af1: mov rbx, rdi
    rbx = v3871;

    // 0x142b05af4: xor rbx, r11
    rbx = v4058;

    // 0x142b05afb: mov rcx, rbx
    rcx = v4069;

    // 0x142b05b02: mov r14, rbx
    r14 = v4069;

    // 0x142b05bbd: mov rdx, rdi
    rdx = v4366;

    // 0x142b05bc0: mov r14, rdi
    r14 = v4366;

    // 0x142b05bca: or rdx, rsi
    rdx = v3810;

    // 0x142b05bd1: imul r12, rdx
    r12 = v4151;

    // 0x142b05bd8: mov rdx, rax
    rdx = v3195;

    // 0x142b05bec: add rcx, r8
    rcx = v4434;

    // 0x142b05c0a: mov r15, rdx
    r15 = v4413;

    // 0x142b05c2e: mov r8, rcx
    r8 = v4456;

    // 0x142b05c31: mov rbx, rcx
    rbx = v4456;

    // 0x142b05c34: xor r8, rax
    r8 = v4497;

    // 0x142b05c3b: mov rcx, r8
    rcx = v4510;

    // 0x142b05c42: mov r9, r8
    r9 = v4510;

    // 0x142b05c4f: mov r10, r9
    r10 = v4539;

    // 0x142b05c5c: mov r9, rbx
    r9 = v4501;

    // 0x142b05c5f: xor r9, r8
    r9 = v4548;

    // 0x142b05c66: mov rcx, r9
    rcx = v4559;

    // 0x142b05c6d: mov r11, r9
    r11 = v4559;

    // 0x142b05cb1: mov r9, rbx
    r9 = v4501;

    // 0x142b05cb4: xor r9, rax
    r9 = v4639;

    // 0x142b05cbb: mov rcx, r9
    rcx = v4661;

    // 0x142b05cc2: mov r11, r9
    r11 = v4661;

    // 0x142b05d00: mov r11, rbx
    r11 = v4501;

    // 0x142b05d03: xor r11, r9
    r11 = v4748;

    // 0x142b05d0a: mov rcx, r11
    rcx = v4759;

    // 0x142b05d11: mov rbx, r11
    rbx = v4759;

    // 0x142b05d18: shr rbx, cl
    rbx = v4774;

    // 0x142b05d44: or r9, rax
    r9 = v4843;

    // 0x142b05d47: or r8, rsi
    r8 = v4637;

    // 0x142b05d4a: or r8, r9
    r8 = v4852;

    // 0x142b05d4d: or r8, r14
    r8 = v4859;

    // 0x142b05d50: imul rdi, r8
    rdi = v4489;

    // 0x142b05d5f: mov rax, rsi
    rax = v4881;

    // 0x142b05d68: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3180;

    // 0x142b05d99: imul rcx, r8
    rcx = v4953;

    // 0x142b05d9d: mov rax, rsi
    rax = v4881;

    // 0x142b05daa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3353;

    // 0x142b05dd3: imul rcx, r8
    rcx = v5023;

    // 0x142b05dd7: mov rax, rsi
    rax = v4881;

    // 0x142b05e05: imul rbx, r8
    rbx = v5078;

    // 0x142b05e13: mov rax, qword ptr [rbp - 0x60]
    rax = v3301;

    // 0x142b05e17: mov r14d, eax
    r14 = t2;

    // 0x142b05e1a: neg r14d
    r14 = t3;

    // 0x142b05e22: and r14d, ecx
    r14 = t4;

    // 0x142b05e28: sub r12d, eax
    r12 = t5;

    // 0x142b05e2b: and r12d, ecx
    r12 = t6;

    // 0x142b05e31: mov rdx, rdi
    rdx = v5057;

    // 0x142b05e3c: mov edi, eax
    rdi = t7;

    // 0x142b05e3e: mov r10, rax
    r10 = v5110;

    // 0x142b05e41: shr edi, 0xe
    rdi = t8;

    // 0x142b05e49: setne al
    rax = t9;

    // 0x142b05e53: seta r11b
    r11 = t10;

    // 0x142b05e57: add edi, eax
    rdi = t11;

    // 0x142b05e5c: sub r14d, edi
    r14 = t12;

    // 0x142b05e5f: neg edi
    rdi = t13;

    // 0x142b05e61: and edi, ecx
    rdi = t14;

    // 0x142b05e63: add r14d, r11d
    r14 = t15;

    // 0x142b05e66: and ecx, r14d
    rcx = t16;

    // 0x142b05e69: shl r14d, 0xe
    r14 = t17;

    // 0x142b05e6d: or r14d, r12d
    r14 = t18;

    // 0x142b05e70: mov r13, r14
    r13 = v5284;

    // 0x142b05e7a: mov r14d, r10d
    r14 = t19;

    // 0x142b05e7d: shr r14d, 0x1c
    r14 = t20;

    // 0x142b05e81: add r9d, r11d
    r9 = t21;

    // 0x142b05e8b: sete r9b
    r9 = t22;

    // 0x142b05e8f: and r11b, r9b
    r11 = t23;

    // 0x142b05e95: seta cl
    rcx = t24;

    // 0x142b05e98: or cl, r11b
    rcx = t25;

    // 0x142b05e9d: setne dil
    rdi = t26;

    // 0x142b05ea1: sete r9b
    r9 = t27;

    // 0x142b05ea5: and al, r9b
    rax = t28;

    // 0x142b05ea8: or al, dil
    rax = t29;

    // 0x142b05eab: add al, r14b
    rax = t30;

    // 0x142b05eae: sub r12b, al
    r12 = t31;

    // 0x142b05eb1: add r12b, cl
    r12 = t32;

    // 0x142b05eb4: movzx eax, r12b
    rax = t33;

    // 0x142b05eb8: shl eax, 0x1c
    rax = t34;

    // 0x142b05ebb: and r13d, 0xfffffff
    r13 = t35;

    // 0x142b05ec2: or r13d, eax
    r13 = t36;

    // 0x142b05ef1: mov r10, qword ptr [rbp - 0x38]
    r10 = v2796;

    // 0x142b05ef5: mov rdi, r10
    rdi = v5472;

    // 0x142b05ef8: xor rdi, rax
    rdi = v5470;

    // 0x142b05eff: mov rcx, rdi
    rcx = v5483;

    // 0x142b05f06: mov r9, rdi
    r9 = v5483;

    // 0x142b05f1d: mov r14, r10
    r14 = v5472;

    // 0x142b05f20: xor r14, r11
    r14 = v5519;

    // 0x142b05f27: mov rcx, r14
    rcx = v5530;

    // 0x142b05f2e: mov rdi, r14
    rdi = v5530;

    // 0x142b05f50: mov r11, r10
    r11 = v5472;

    // 0x142b05f53: mov r13, r10
    r13 = v5472;

    // 0x142b05f56: xor r11, rax
    r11 = v5581;

    // 0x142b05f5d: mov rcx, r11
    rcx = v5594;

    // 0x142b05f64: mov r14, r11
    r14 = v5594;

    // 0x142b05f96: mov rax, rdx
    rax = v5659;

    // 0x142b05fb3: mov r14, r13
    r14 = v5585;

    // 0x142b05fb6: xor r14, r11
    r14 = v5689;

    // 0x142b05fbd: mov rcx, r14
    rcx = v5700;

    // 0x142b05fc4: mov r13, r14
    r13 = v5700;

    // 0x142b05fce: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5425;

    // 0x142b05ffa: mov rdi, rcx
    rdi = v5770;

    // 0x142b05ffd: add r12, rax
    r12 = v5665;

    // 0x142b06000: mov r11, qword ptr [rbp - 0x10]
    r11 = v3180;

    // 0x142b06008: mov rcx, qword ptr [rbp - 8]
    rcx = v3340;

    // 0x142b0601a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2809;

    // 0x142b06039: add rbx, rax
    rbx = v5665;

    // 0x142b06059: imul rcx, r8
    rcx = v5881;

    // 0x142b060cd: mov r14, qword ptr [rbp - 0x50]
    r14 = v5057;

    // 0x142b060d1: mov rdi, r14
    rdi = v6007;

    // 0x142b060d4: xor rdi, rax
    rdi = v6005;

    // 0x142b060db: mov rcx, rdi
    rcx = v6018;

    // 0x142b060e2: mov r8, rdi
    r8 = v6018;

    // 0x142b060f0: add rdx, rsi
    rdx = v5997;

    // 0x142b060fa: mov r15, r8
    r15 = v6066;

    // 0x142b06107: mov r8, r14
    r8 = v6007;

    // 0x142b0610a: xor r8, r10
    r8 = v6072;

    // 0x142b06111: mov rcx, r8
    rcx = v6083;

    // 0x142b06118: mov rsi, r8
    rsi = v6083;

    // 0x142b0612c: mov rax, r14
    rax = v6007;

    // 0x142b0612f: xor rax, rdi
    rax = v6112;

    // 0x142b06136: mov rcx, rax
    rcx = v6123;

    // 0x142b0613d: mov r12, rax
    r12 = v6123;

    // 0x142b0616f: mov r8, r14
    r8 = v6007;

    // 0x142b06172: mov r12, r14
    r12 = v6007;

    // 0x142b06175: xor r8, rax
    r8 = v6190;

    // 0x142b0617c: mov rcx, r8
    rcx = v6203;

    // 0x142b06183: mov r10, r8
    r10 = v6203;

    // 0x142b061d7: xor r12, rdi
    r12 = v6311;

    // 0x142b061de: mov rcx, r12
    rcx = v6320;

    // 0x142b061e5: mov r10, r12
    r10 = v6320;

    // 0x142b061ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3288;

    // 0x142b06227: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4728;

    // 0x142b06243: mov r8, qword ptr [rbp - 0x98]
    r8 = v4501;

    // 0x142b0624a: xor r8, rdi
    r8 = v6436;

    // 0x142b06251: mov rcx, r8
    rcx = v6447;

    // 0x142b06258: mov r12, r8
    r12 = v6447;

    // 0x142b06262: mov rcx, qword ptr [rbp - 8]
    rcx = v5920;

    // 0x142b0626b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4830;

    // 0x142b06283: mov rcx, r12
    rcx = v6520;

    // 0x142b06286: sub rcx, rax
    rcx = v6527;

    // 0x142b0629a: add r10, rax
    r10 = v6414;

    // 0x142b0629d: mov rbx, r10
    rbx = v6551;

    // 0x142b062a3: mov r14, rbx
    r14 = v6561;

    // 0x142b062ab: sub rbx, r14
    rbx = v6561;

    // 0x142b062b8: mov r15, qword ptr [rbp - 0x38]
    r15 = v2796;

    // 0x142b062bc: xor r15, rdx
    r15 = v6583;

    // 0x142b062c3: mov rcx, r15
    rcx = v6594;

    // 0x142b062ca: mov rax, r15
    rax = v6594;

    // 0x142b062d1: shr rax, cl
    rax = v6609;

    // 0x142b062de: add r8, rbx
    r8 = v6623;

    // 0x142b062eb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2809;

    // 0x142b062ef: mov rsi, r11
    rsi = v5791;

    // 0x142b062fc: sub rax, r10
    rax = v6644;

    // 0x142b062ff: sub rax, r14
    rax = v6677;

    // 0x142b06302: sub rax, r8
    rax = v6685;

    // 0x142b0630f: mov r11, qword ptr [rbp - 0x68]
    r11 = v3353;

    // 0x142b06313: mov r15, r11
    r15 = v6703;

    // 0x142b06316: xor r15, rdx
    r15 = t37;

    // 0x142b06319: imul r15, rdx
    r15 = t38;

    // 0x142b0631d: mov rcx, r15
    rcx = v6714;

    // 0x142b06320: shr rcx, 0x3c
    rcx = t39;

    // 0x142b06324: mov r9, r15
    r9 = v6714;

    // 0x142b06327: shr r9, 0x20
    r9 = t40;

    // 0x142b0632b: shr r9, cl
    r9 = t41;

    // 0x142b0633b: xor r9, r15
    r9 = t42;

    // 0x142b0633e: imul r9, rdx
    r9 = t43;

    // 0x142b0634c: mov r15, r11
    r15 = v6703;

    // 0x142b0634f: xor r15, rax
    r15 = t44;

    // 0x142b06352: imul r15, rax
    r15 = t45;

    // 0x142b06356: mov rcx, r15
    rcx = v6775;

    // 0x142b06359: shr rcx, 0x3c
    rcx = t46;

    // 0x142b0635d: mov rdx, r15
    rdx = v6775;

    // 0x142b06360: shr rdx, 0x20
    rdx = t47;

    // 0x142b06364: shr rdx, cl
    rdx = t48;

    // 0x142b06367: xor rdx, r15
    rdx = t49;

    // 0x142b0636a: imul rdx, rax
    rdx = t50;

    // 0x142b0636e: mov rax, qword ptr [rbp - 0x28]
    rax = v5781;

    // 0x142b06378: mov rdi, rsi
    rdi = v6653;

    // 0x142b0637f: xor r9, rdx
    r9 = t51;

    // 0x142b06392: sete r15b
    r15 = t52;

    // 0x142b063a0: mov rax, r11
    rax = v6703;

    // 0x142b063a3: xor rax, rsi
    rax = t53;

    // 0x142b063a6: imul rax, rsi
    rax = t54;

    // 0x142b063aa: mov rcx, rax
    rcx = v6878;

    // 0x142b063ad: shr rcx, 0x3c
    rcx = t55;

    // 0x142b063b1: mov r9, rax
    r9 = v6878;

    // 0x142b063b4: shr r9, 0x20
    r9 = t56;

    // 0x142b063b8: shr r9, cl
    r9 = t57;

    // 0x142b063be: xor r9, rax
    r9 = t58;

    // 0x142b063c1: imul r9, rsi
    r9 = t59;

    // 0x142b063c5: xor r9, rdx
    r9 = t60;

    // 0x142b063d7: sete sil
    rsi = t61;

    // 0x142b063e5: mov rax, r11
    rax = v6703;

    // 0x142b063e8: xor rax, rdi
    rax = t62;

    // 0x142b063eb: imul rax, rdi
    rax = t63;

    // 0x142b063ef: mov rcx, rax
    rcx = v6962;

    // 0x142b063f2: shr rcx, 0x3c
    rcx = t64;

    // 0x142b063f6: mov r9, rax
    r9 = v6962;

    // 0x142b063f9: shr r9, 0x20
    r9 = t65;

    // 0x142b063fd: shr r9, cl
    r9 = t66;

    // 0x142b06400: xor r9, rax
    r9 = t67;

    // 0x142b06403: imul r9, rdi
    r9 = t68;

    // 0x142b06407: xor r9, rdx
    r9 = t69;

    // 0x142b06419: sete bl
    rbx = t70;

    // 0x142b0641c: and ebx, esi
    rbx = t71;

    // 0x142b0642b: xor r11, rax
    r11 = t72;

    // 0x142b0642e: imul r11, rax
    r11 = t73;

    // 0x142b06432: mov rcx, r11
    rcx = v7052;

    // 0x142b06435: shr rcx, 0x3c
    rcx = t74;

    // 0x142b06439: mov rsi, r11
    rsi = v7052;

    // 0x142b0643c: shr rsi, 0x20
    rsi = t75;

    // 0x142b06440: shr rsi, cl
    rsi = t76;

    // 0x142b06443: xor rsi, r11
    rsi = t77;

    // 0x142b06446: imul rsi, rax
    rsi = t78;

    // 0x142b0644a: xor rsi, rdx
    rsi = t79;

    // 0x142b0644d: sub rsi, r10
    rsi = v7092;

    // 0x142b06450: sub rsi, r14
    rsi = v7099;

    // 0x142b06453: sub rsi, r8
    rsi = v7107;

    // 0x142b06456: sub rsi, r13
    rsi = v7115;

    // 0x142b06463: add rax, rsi
    rax = t80;

    // 0x142b06466: add r10, qword ptr [rbp - 0x78]
    r10 = v3249;

    // 0x142b0646a: add r10, r14
    r10 = v7141;

    // 0x142b0646d: add r10, r8
    r10 = v7149;

    // 0x142b06470: add r10, r13
    r10 = v7157;

    // 0x142b06484: add rcx, rax
    rcx = v7175;

    // 0x142b06495: mov r15, qword ptr [rbp - 0x20]
    r15 = v2809;

    // 0x142b0649c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3262;

    // 0x142b064a3: sub r11, rcx
    r11 = t81;

    // 0x142b064b0: add r11, r14
    r11 = t82;

    // 0x142b064b3: mov r10, qword ptr [rbp - 0x18]
    r10 = v6396;

    // 0x142b064b7: mov r13, qword ptr [rbp - 0x30]
    r13 = v6491;

    // 0x142b064c0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3783;

    // 0x142b064d1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3130;

    // 0x142b064d8: or rdx, qword ptr [rbp - 0x108]
    rdx = v2935;

    // 0x142b064e1: or rdx, qword ptr [rbp - 0x110]
    rdx = v3031;

    // 0x142b064ee: mov rax, qword ptr [rbp - 0xb8]
    rax = v4366;

    // 0x142b0653a: mov rdi, qword ptr [rbp - 8]
    rdi = v6655;

    // 0x142b06545: mov r8, rsi
    r8 = v7354;

    // 0x142b0654b: add rcx, r10
    rcx = v7210;

    // 0x142b06554: mov r9, qword ptr [rbp - 0x28]
    r9 = v6817;

    // 0x142b0655c: sub r11, r8
    r11 = v7229;

    // 0x142b0655f: sub r11, r10
    r11 = v7421;

    // 0x142b06562: add r8, rcx
    r8 = v7391;

    // 0x142b06576: add rcx, r11
    rcx = v7447;

    // 0x142b06579: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2792;

    // 0x142b06580: mov r8, qword ptr [rbp - 0x10]
    r8 = v7187;

    // 0x142b0658b: mov r10, qword ptr [rbp - 0x118]
    r10 = v3275;

    // 0x142b06592: mov r8, qword ptr [rbp - 0x50]
    r8 = v5057;

    // 0x142b06596: sub r10, r8
    r10 = v7493;

    // 0x142b065ac: mov rcx, rdx
    rcx = v7512;

    // 0x142b065b3: sub rsi, r8
    rsi = v7536;

    // 0x142b065b6: add r8, rcx
    r8 = v7545;

    // 0x142b065b9: sub rsi, rcx
    rsi = v7549;

    // 0x142b065bc: sub r10, rcx
    r10 = v7497;

    // 0x142b065bf: mov rcx, r10
    rcx = v7573;

    // 0x142b065c6: add r8, rsi
    r8 = v7583;

    // 0x142b065c9: sub rcx, rsi
    rcx = v7581;

    // 0x142b065d0: add rcx, r8
    rcx = v7587;

    // 0x142b065d7: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3615;

    // 0x142b065de: mov r11, qword ptr [rbp - 0x60]
    r11 = v3301;

    // 0x142b065e2: add rsi, r11
    rsi = t83;

    // 0x142b065e5: mov rcx, r9
    rcx = v7415;

    // 0x142b065e8: mov rdi, r9
    rdi = v7415;

    // 0x142b065eb: or rcx, rbx
    rcx = v7036;

    // 0x142b065ee: or rcx, rdx
    rcx = v7512;

    // 0x142b06606: add rcx, rsi
    rcx = v7662;

    // 0x142b06610: mov rcx, rdx
    rcx = v7512;

    // 0x142b06613: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3634;

    // 0x142b0661e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3653;

    // 0x142b06625: sub r10, rcx
    r10 = v7697;

    // 0x142b06628: sub r8, rcx
    r8 = v7691;

    // 0x142b0662b: add rcx, rsi
    rcx = v7662;

    // 0x142b0662e: mov rsi, r10
    rsi = v7699;

    // 0x142b06635: sub r8, rsi
    r8 = v7707;

    // 0x142b06638: add rcx, rsi
    rcx = v7715;

    // 0x142b0663f: add rcx, r8
    rcx = v7737;

    // 0x142b06649: mov r8, qword ptr [rbp - 0x38]
    r8 = v2796;

    // 0x142b0664d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5425;

    // 0x142b06651: sub r8, rsi
    r8 = t84;

    // 0x142b06654: mov rcx, rdx
    rcx = v7512;

    // 0x142b0665b: sub rax, rsi
    rax = t85;

    // 0x142b0665e: add rsi, rcx
    rsi = v7770;

    // 0x142b06661: sub rax, rcx
    rax = v7786;

    // 0x142b06664: sub r8, rcx
    r8 = v7772;

    // 0x142b0666b: add rsi, rax
    rsi = v7794;

    // 0x142b0666e: sub r8, rax
    r8 = v7810;

    // 0x142b06675: add r8, rsi
    r8 = v7822;

    // 0x142b0667f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3366;

    // 0x142b06686: mov rax, qword ptr [rbp - 0x128]
    rax = v3327;

    // 0x142b0668d: sub rsi, rax
    rsi = t86;

    // 0x142b06694: mov rcx, r11
    rcx = v7628;

    // 0x142b06697: sub rcx, rax
    rcx = t87;

    // 0x142b0669a: add rax, rdx
    rax = v7863;

    // 0x142b0669d: sub rcx, rdx
    rcx = v7879;

    // 0x142b066a0: sub rsi, rdx
    rsi = v7865;

    // 0x142b066a7: add rax, rcx
    rax = v7887;

    // 0x142b066aa: sub rsi, rcx
    rsi = v7903;

    // 0x142b066b1: add rsi, rax
    rsi = v7915;

    // 0x142b066bb: mov r10, qword ptr [rbp - 0x80]
    r10 = v3314;

    // 0x142b066bf: mov rax, qword ptr [rbp - 0x88]
    rax = v6267;

    // 0x142b066cc: mov rcx, rax
    rcx = v7958;

    // 0x142b066e0: add rax, rcx
    rax = v7974;

    // 0x142b066f0: mov r9, qword ptr [rbp - 8]
    r9 = v6655;

    // 0x142b06709: add rdx, rcx
    rdx = v8024;

    // 0x142b0671d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6396;

    // 0x142b0673d: lea rdx, [rsi + rcx]
    rdx = v8065;

    // 0x142b06745: sub rsi, rdx
    rsi = v8061;

    // 0x142b06748: mov r8, qword ptr [rbp - 0x70]
    r8 = v4383;

    // 0x142b06750: sub rsi, r8
    rsi = v8073;

    // 0x142b06753: mov r11, r8
    r11 = v8083;

    // 0x142b06756: add rcx, rsi
    rcx = v8065;

    // 0x142b0675d: sub rsi, rcx
    rsi = v8087;

    // 0x142b0676a: add r8, rsi
    r8 = v8117;

    // 0x142b06771: sub rsi, r8
    rsi = v8109;

    // 0x142b0677e: add r9, rsi
    r9 = v8139;

    // 0x142b06785: add rax, r10
    rax = v7954;

    // 0x142b06788: add rax, rdx
    rax = v8153;

    // 0x142b0678b: add rax, r11
    rax = v8161;

    // 0x142b0678e: add rax, rcx
    rax = v8169;

    // 0x142b06791: add rax, r8
    rax = v8177;

    // 0x142b06794: add rax, r9
    rax = v8185;

    // 0x142b067a8: mov r12, r14
    r12 = v7467;

    // 0x142b067b2: pop rbp
    rbp = v2057;

    // 0x14042b875: mov rsp, r12
    rsp = v8219;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7459;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7607;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7670;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7749;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7842;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7935;

    // 0x140198642: mov rsi, r9
    rsi = v8277;

    // 0x140198645: mov r12, r8
    r12 = v8253;

    // 0x140198648: mov rbx, rcx
    rbx = v8247;

    // 0x140198655: mov rdi, rdx
    rdi = v8303;

    // 0x140198658: imul rdi, rax
    rdi = t88;

    // 0x14019865c: mov r8, rdi
    r8 = v8439;

    // 0x14019865f: shr r8, 0x20
    r8 = t89;

    // 0x140198663: mov rcx, rdi
    rcx = v8439;

    // 0x140198666: shr rcx, 0x3c
    rcx = t90;

    // 0x14019866a: shr r8, cl
    r8 = t91;

    // 0x140198670: sete cl
    rcx = t92;

    // 0x140198c13: pop rbx
    rbx = v8297;

    // 0x140198c14: pop rbp
    rbp = v8289;

    // 0x140198c15: pop rdi
    rdi = v8299;

    // 0x140198c16: pop rsi
    rsi = v8267;

    // 0x140198c17: pop r12
    r12 = v8257;

    // 0x140198c19: pop r13
    r13 = v8281;

    // 0x140198c1b: pop r14
    r14 = v8259;

    // 0x140198c1d: pop r15
    r15 = v8283;

    // 0x14038d0ae: pop rax
    rax = v8505;

    // 0x14038d0c9: pop rax
    rax = v8762;

    // 0x14038d18b: pop rbx
    rbx = v8515;

    // 0x14038d18c: pop rax
    rax = v8809;

    // 0x14187f15e: mov rax, qword ptr [r12]
    rax = v9158;

    // 0x141773cda: mov rbp, rsp
    rbp = v9290;

    // 0x141773ce4: mov r14, qword ptr [r12 + 0x88]
    r14 = v8524;

    // 0x141773cec: mov r10, qword ptr [r12 + 0xf0]
    r10 = v8887;

    // 0x141773cf4: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v9251;

    // 0x141773d13: mov r15, rax
    r15 = v9329;

    // 0x141773d31: mov rdi, r10
    rdi = v9314;

    // 0x141773d34: xor rdi, rsi
    rdi = v9360;

    // 0x141773d3b: mov rcx, rdi
    rcx = v9371;

    // 0x141773d42: mov rdx, rdi
    rdx = v9371;

    // 0x141773d59: mov r8, r10
    r8 = v9314;

    // 0x141773d5c: xor r8, rdi
    r8 = v9407;

    // 0x141773d63: mov rcx, r8
    rcx = v9418;

    // 0x141773d6a: mov r11, r8
    r11 = v9418;

    // 0x141773daa: mov rsi, r10
    rsi = v9314;

    // 0x141773dad: xor rsi, rdx
    rsi = v9507;

    // 0x141773db4: mov rcx, rsi
    rcx = v9518;

    // 0x141773dbb: mov rdi, rsi
    rdi = v9518;

    // 0x141773dfc: mov rsi, r10
    rsi = v9314;

    // 0x141773dff: xor rsi, rdx
    rsi = v9614;

    // 0x141773e06: mov rcx, rsi
    rcx = v9625;

    // 0x141773e0d: mov rdi, rsi
    rdi = v9625;

    // 0x141773ec7: sub rax, rcx
    rax = v9869;

    // 0x141773ecd: add r13, rcx
    r13 = v9885;

    // 0x141773ee3: add r13, rax
    r13 = v9893;

    // 0x141773f22: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v9236;

    // 0x141773f34: mov rdx, rcx
    rdx = v10013;

    // 0x141773f37: mov rsi, rcx
    rsi = v10013;

    // 0x141773f41: mov rcx, rdx
    rcx = v10028;

    // 0x141773f48: mov rdi, rdx
    rdi = v10028;

    // 0x141773f59: mov r14, rdi
    r14 = v10064;

    // 0x141773f66: mov rdx, rsi
    rdx = v10019;

    // 0x141773f70: mov rcx, rdx
    rcx = v10081;

    // 0x141773f77: mov r11, rdx
    r11 = v10081;

    // 0x141773f7e: shr r11, cl
    r11 = v10096;

    // 0x141773f8b: mov r8, rsi
    r8 = v10019;

    // 0x141773f99: mov rcx, r8
    rcx = v10132;

    // 0x141773fa0: mov r9, r8
    r9 = v10132;

    // 0x141773fc2: mov rdi, rsi
    rdi = v10019;

    // 0x141773fcc: mov rcx, rdi
    rcx = v10194;

    // 0x141773fd3: mov rsi, rdi
    rsi = v10194;

    // 0x141773fe7: mov r13, r10
    r13 = v9314;

    // 0x141773fea: xor r13, rbx
    r13 = v10223;

    // 0x141773ff1: mov rcx, r13
    rcx = v10234;

    // 0x141773ffc: mov r15, r13
    r15 = v10234;

    // 0x14177401e: mov r13, r10
    r13 = v9314;

    // 0x141774021: xor r13, rbx
    r13 = v10296;

    // 0x141774028: mov rcx, r13
    rcx = v10307;

    // 0x14177402f: mov rdx, r13
    rdx = v10307;

    // 0x141774043: mov rdi, r10
    rdi = v9314;

    // 0x14177404d: xor rdi, r8
    rdi = v10336;

    // 0x141774054: mov rcx, rdi
    rcx = v10358;

    // 0x14177405b: mov rax, rdi
    rax = v10358;

    // 0x14177407d: mov r8, r10
    r8 = v9314;

    // 0x141774080: xor r8, rdi
    r8 = v10409;

    // 0x141774087: mov rcx, r8
    rcx = v10420;

    // 0x14177408e: mov r13, r8
    r13 = v10420;

    // 0x141774120: mov rsi, rdx
    rsi = v10640;

    // 0x141774163: mov rax, qword ptr [r12 + 0x50]
    rax = v8533;

    // 0x141774172: mov r8, rax
    r8 = v10736;

    // 0x141774175: xor r8, rsi
    r8 = t93;

    // 0x141774178: imul r8, rsi
    r8 = t94;

    // 0x14177417c: mov rcx, r8
    rcx = v10749;

    // 0x14177417f: shr rcx, 0x3c
    rcx = t95;

    // 0x141774183: mov rdx, r8
    rdx = v10749;

    // 0x141774186: shr rdx, 0x20
    rdx = t96;

    // 0x14177418a: shr rdx, cl
    rdx = t97;

    // 0x14177418d: xor rdx, r8
    rdx = t98;

    // 0x14177419a: mov r9, rax
    r9 = v10736;

    // 0x14177419d: xor r9, r8
    r9 = t99;

    // 0x1417741a0: imul r9, r8
    r9 = t100;

    // 0x1417741a4: mov rcx, r9
    rcx = v10796;

    // 0x1417741a7: shr rcx, 0x3c
    rcx = t101;

    // 0x1417741ab: mov r11, r9
    r11 = v10796;

    // 0x1417741ae: shr r11, 0x20
    r11 = t102;

    // 0x1417741b2: shr r11, cl
    r11 = t103;

    // 0x1417741b5: imul rdx, rsi
    rdx = t104;

    // 0x1417741b9: xor r11, r9
    r11 = t105;

    // 0x1417741bc: imul r11, r8
    r11 = t106;

    // 0x1417741c0: xor r11, rdx
    r11 = t107;

    // 0x1417741cd: mov r8, rax
    r8 = v10736;

    // 0x1417741d0: xor r8, rsi
    r8 = t108;

    // 0x1417741d3: imul r8, rsi
    r8 = t109;

    // 0x1417741d7: mov rcx, r8
    rcx = v10858;

    // 0x1417741da: shr rcx, 0x3c
    rcx = t110;

    // 0x1417741de: mov r9, r8
    r9 = v10858;

    // 0x1417741e1: shr r9, 0x20
    r9 = t111;

    // 0x1417741e5: shr r9, cl
    r9 = t112;

    // 0x1417741f2: xor rcx, r11
    rcx = t113;

    // 0x1417741f5: xor r9, r8
    r9 = t114;

    // 0x1417741f8: imul r9, rsi
    r9 = t115;

    // 0x1417741fc: xor r9, rdx
    r9 = t116;

    // 0x141774209: xor rsi, r9
    rsi = t117;

    // 0x14177420c: or rsi, rcx
    rsi = t118;

    // 0x141774219: xor rax, r8
    rax = t119;

    // 0x14177421c: imul rax, r8
    rax = t120;

    // 0x141774220: mov rcx, rax
    rcx = v10939;

    // 0x141774223: shr rcx, 0x3c
    rcx = t121;

    // 0x141774227: mov r9, rax
    r9 = v10939;

    // 0x14177422a: shr r9, 0x20
    r9 = t122;

    // 0x14177422e: shr r9, cl
    r9 = t123;

    // 0x141774231: xor r9, rax
    r9 = t124;

    // 0x141774234: imul r9, r8
    r9 = t125;

    // 0x141774238: xor r9, rdx
    r9 = t126;

    // 0x141774245: xor rcx, r9
    rcx = t127;

    // 0x141774248: mov rax, qword ptr [rbp - 0x70]
    rax = v10019;

    // 0x14177425f: mov r15, qword ptr [rbp - 0x48]
    r15 = v9316;

    // 0x141774274: mov r12, qword ptr [rbp - 0xd0]
    r12 = v9716;

    // 0x141774290: or rcx, rsi
    rcx = t128;

    // 0x141774298: sete cl
    rcx = t129;

    // 0x14177429b: or ecx, edx
    rcx = t130;

    // 0x1417742a3: mov rdi, rcx
    rdi = v11120;

    // 0x1417742b4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10718;

    // 0x1417742b8: or rcx, rbx
    rcx = v11008;

    // 0x1417742c2: mov rdx, rcx
    rdx = v11151;

    // 0x1417742c5: or rdx, r10
    rdx = v11041;

    // 0x1417742fd: imul rcx, rax
    rcx = v11257;

    // 0x141774321: mov rax, qword ptr [rbp - 0x50]
    rax = v9154;

    // 0x141774334: mov rcx, qword ptr [rax]
    rcx = v9191;

    // 0x14177433b: mov rcx, qword ptr [rax + 8]
    rcx = v8475;

    // 0x141774346: mov rcx, qword ptr [rax + 0x30]
    rcx = v8461;

    // 0x141774351: mov r10, qword ptr [rax + 0xa8]
    r10 = v8796;

    // 0x141774358: mov rcx, qword ptr [rax + 0xc0]
    rcx = v8871;

    // 0x141774382: mov rcx, qword ptr [rax + 0x170]
    rcx = v8303;

    // 0x141774390: mov rcx, qword ptr [rax + 0x198]
    rcx = v9210;

    // 0x14177439b: mov rdx, qword ptr [rax + 0x1a0]
    rdx = v9223;

    // 0x1417743b3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9927;

    // 0x1417743e5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9329;

    // 0x1417743f1: mov r13, qword ptr [rbp - 0x30]
    r13 = v9850;

    // 0x1417743f9: sub r8, rdi
    r8 = v11477;

    // 0x1417743fc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9312;

    // 0x141774403: add rdi, rbx
    rdi = v11459;

    // 0x141774409: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9910;

    // 0x14177443e: sub r8, r9
    r8 = v11555;

    // 0x141774444: add rdi, r9
    rdi = v11571;

    // 0x14177444b: add rdi, r8
    rdi = v11579;

    // 0x141774482: sub r8, r9
    r8 = v11645;

    // 0x141774488: add rdi, r9
    rdi = v11661;

    // 0x14177448f: add rdi, r8
    rdi = v11669;

    // 0x1417744a5: add rcx, rdx
    rcx = v11487;

    // 0x1417744a8: mov r8, r13
    r8 = v11475;

    // 0x1417744ab: sub r8, rdx
    r8 = v11722;

    // 0x1417744c4: mov r9, rdx
    r9 = v11757;

    // 0x1417744f6: add rdi, r8
    rdi = v11820;

    // 0x141774506: mov r12, r15
    r12 = v11028;

    // 0x141774527: mov r11, qword ptr [rbp - 0x70]
    r11 = v10019;

    // 0x141774532: mov rcx, r11
    rcx = v11876;

    // 0x141774539: mov r13, r11
    r13 = v11876;

    // 0x14177457b: mov r10, r8
    r10 = v11950;

    // 0x14177457e: sub r10, rcx
    r10 = v11952;

    // 0x141774586: add r10, rcx
    r10 = v11946;

    // 0x141774599: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9314;

    // 0x1417745a0: mov r15, rsi
    r15 = v11985;

    // 0x1417745a3: xor r15, r9
    r15 = v11983;

    // 0x1417745aa: mov rcx, r15
    rcx = v11996;

    // 0x1417745b1: mov r14, r15
    r14 = v11996;

    // 0x1417745d7: mov r9, rsi
    r9 = v11985;

    // 0x1417745da: xor r9, rdi
    r9 = v12052;

    // 0x1417745e1: mov rcx, r9
    rcx = v12063;

    // 0x1417745e8: mov r15, r9
    r15 = v12063;

    // 0x14177460e: sub r9, r10
    r9 = v12117;

    // 0x141774611: imul r9, qword ptr [rbp - 0x60]
    r9 = v12119;

    // 0x141774616: mov rcx, r14
    rcx = v12092;

    // 0x141774619: sub rcx, r10
    rcx = v12131;

    // 0x141774630: mov rbx, rax
    rbx = v12034;

    // 0x141774633: sub r15, r10
    r15 = v12110;

    // 0x141774639: sub r15, rcx
    r15 = v12173;

    // 0x141774649: add rcx, r9
    rcx = v12127;

    // 0x141774651: mov rax, qword ptr [rbp - 0x10]
    rax = v9771;

    // 0x14177465b: lea r12, [r10 + rcx]
    r12 = v12199;

    // 0x14177465f: add r12, rdi
    r12 = v12222;

    // 0x141774669: mov r9, r12
    r9 = v12232;

    // 0x141774670: mov rsi, rax
    rsi = v12240;

    // 0x141774673: sub r12, r9
    r12 = v12232;

    // 0x141774679: add r10, qword ptr [rbp - 0x20]
    r10 = v11296;

    // 0x141774680: add r10, rdi
    r10 = v12274;

    // 0x141774683: add r10, r9
    r10 = v12282;

    // 0x141774686: mov r15, qword ptr [rbp - 0xb8]
    r15 = v11120;

    // 0x14177469e: add r10, r12
    r10 = v12306;

    // 0x1417746b2: add rcx, rcx
    rcx = v12335;

    // 0x1417746bf: add rdi, rdx
    rdi = v12350;

    // 0x1417746c2: mov r9, rdi
    r9 = v12352;

    // 0x1417746c5: sub rdi, rcx
    rdi = v12352;

    // 0x1417746d2: mov rax, rdx
    rax = v11787;

    // 0x1417746db: mov rcx, rdx
    rcx = v11787;

    // 0x141774707: mov rax, qword ptr [rbp - 0x138]
    rax = v9683;

    // 0x141774715: mov r8, qword ptr [rbp - 0xc0]
    r8 = v11309;

    // 0x14177471c: sub r8, rcx
    r8 = t131;

    // 0x14177471f: mov r12, r15
    r12 = v12298;

    // 0x141774722: mov rdx, r15
    rdx = v12298;

    // 0x141774725: or rdx, rsi
    rdx = v12248;

    // 0x141774728: mov r11, rsi
    r11 = v12248;

    // 0x14177474b: mov rax, rbx
    rax = v12163;

    // 0x14177475f: or rdi, rdx
    rdi = v12495;

    // 0x141774766: add rdi, rcx
    rdi = v12465;

    // 0x141774769: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9154;

    // 0x141774782: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11322;

    // 0x141774789: sub rsi, rcx
    rsi = t132;

    // 0x141774796: add rdx, rsi
    rdx = t133;

    // 0x141774799: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11223;

    // 0x1417747a3: or rsi, r12
    rsi = v12649;

    // 0x1417747a6: mov r8, r12
    r8 = v12491;

    // 0x1417747a9: imul rsi, rdx
    rsi = v12639;

    // 0x1417747ba: add rdx, rsi
    rdx = t134;

    // 0x1417747c1: mov r10, qword ptr [rbp - 0x88]
    r10 = v9314;

    // 0x1417747c8: mov rdx, r10
    rdx = v12698;

    // 0x1417747cb: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11389;

    // 0x1417747e1: mov rcx, rdi
    rcx = v12702;

    // 0x1417747e4: mov r12, rdi
    r12 = v12702;

    // 0x1417747ef: add r9, rcx
    r9 = v12722;

    // 0x1417747f2: lea rcx, [r9 + r10]
    rcx = v12730;

    // 0x141774804: add r10, r9
    r10 = v12730;

    // 0x141774807: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11171;

    // 0x14177480e: imul rsi, rcx
    rsi = v12738;

    // 0x141774819: add r10, rsi
    r10 = v12756;

    // 0x14177481c: add rdx, r12
    rdx = v12720;

    // 0x141774826: mov rdi, rcx
    rdi = v12792;

    // 0x141774831: lea r9, [r10 + rdi]
    r9 = v12772;

    // 0x141774835: sub rcx, rdi
    rcx = v12792;

    // 0x141774838: add rdx, rdi
    rdx = v12802;

    // 0x141774842: sub rcx, r9
    rcx = v12816;

    // 0x141774845: add rdx, r9
    rdx = v12840;

    // 0x14177484c: mov r11, r8
    r11 = v12663;

    // 0x14177484f: add rdx, rcx
    rdx = v12860;

    // 0x141774852: mov r12, rbx
    r12 = v12594;

    // 0x14177485c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11281;

    // 0x14177486a: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11363;

    // 0x141774882: mov r10, qword ptr [rbp - 0x118]
    r10 = v11350;

    // 0x1417748a0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9771;

    // 0x1417748a4: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9316;

    // 0x1417748aa: or rdx, r15
    rdx = v12940;

    // 0x1417748ad: mov rax, qword ptr [rbp - 0xa0]
    rax = v10540;

    // 0x1417748c3: or rax, rdx
    rax = v12958;

    // 0x1417748c6: mov rdi, rax
    rdi = v12992;

    // 0x1417748cf: mov rax, qword ptr [rbp - 0x160]
    rax = v9703;

    // 0x1417748db: or rax, rdi
    rax = v12999;

    // 0x1417748de: or rax, r8
    rax = v12663;

    // 0x1417748e8: add rdx, r10
    rdx = v13040;

    // 0x1417748eb: add rax, qword ptr [rbp - 0xb0]
    rax = v9975;

    // 0x141774909: mov rsi, qword ptr [rbp - 0x128]
    rsi = v11376;

    // 0x141774910: mov rax, rsi
    rax = v13095;

    // 0x141774913: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11402;

    // 0x14177491a: sub rax, rdx
    rax = t135;

    // 0x14177491d: mov r10, qword ptr [rbp - 0x58]
    r10 = v11008;

    // 0x14177492f: mov rcx, rdx
    rcx = v13099;

    // 0x141774932: mov r8, rdx
    r8 = v13099;

    // 0x14177493d: add r9, rcx
    r9 = v13121;

    // 0x14177494d: lea rdx, [r9 + rsi]
    rdx = t136;

    // 0x141774951: mov r15, qword ptr [rbp - 0x130]
    r15 = v11151;

    // 0x14177495f: sub rdi, r15
    rdi = v13154;

    // 0x141774979: imul rsi, rdi
    rsi = t137;

    // 0x14177497d: add rsi, r9
    rsi = t138;

    // 0x141774980: mov r9, rcx
    r9 = v13172;

    // 0x141774983: imul r9, qword ptr [rbp - 0x60]
    r9 = v13194;

    // 0x141774988: sub rsi, r15
    rsi = v13186;

    // 0x14177498b: sub rsi, r9
    rsi = t139;

    // 0x14177498e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12163;

    // 0x141774996: add rsi, r9
    rsi = v13196;

    // 0x141774999: add rax, r8
    rax = v13119;

    // 0x1417749a3: add rax, r15
    rax = v13238;

    // 0x1417749a6: lea rdi, [rsi + r15]
    rdi = v13222;

    // 0x1417749b2: add rdi, rcx
    rdi = v13258;

    // 0x1417749b5: add rax, rcx
    rax = v13260;

    // 0x1417749b8: sub rdx, rdi
    rdx = t140;

    // 0x1417749be: mov r8, qword ptr [rbp - 0x38]
    r8 = v12248;

    // 0x1417749c6: sub rdx, rdi
    rdx = v13288;

    // 0x1417749c9: add rax, rdi
    rax = v13280;

    // 0x1417749d0: add rax, rdx
    rax = v13318;

    // 0x1417749f6: mov r15, qword ptr [rbp - 0x68]
    r15 = v10718;

    // 0x1417749fe: mov rsi, r14
    rsi = v12092;

    // 0x141774a01: sub rsi, rax
    rsi = v13375;

    // 0x141774a11: mov r13, rbx
    r13 = v13216;

    // 0x141774a18: add rsi, rax
    rsi = v13371;

    // 0x141774a1f: mov r14, rsi
    r14 = v13401;

    // 0x141774a22: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11296;

    // 0x141774a26: add rsi, rdx
    rsi = v13415;

    // 0x141774a2d: sub rdx, rcx
    rdx = v13415;

    // 0x141774a3d: mov rdx, rax
    rdx = v13446;

    // 0x141774a40: mov rdi, r10
    rdi = v13109;

    // 0x141774a47: add rcx, rdx
    rcx = v13458;

    // 0x141774a4a: sub rax, rdx
    rax = v13446;

    // 0x141774a65: lea r10, [rdx + rsi]
    r10 = v13484;

    // 0x141774a6d: sub rdx, r10
    rdx = v13480;

    // 0x141774a7a: lea rbx, [rdx + r9]
    rbx = v13500;

    // 0x141774a7e: imul rbx, qword ptr [rbp - 0x60]
    rbx = v13502;

    // 0x141774a86: mov rdi, rdx
    rdi = v13508;

    // 0x141774a8d: or r13, r8
    r13 = v13304;

    // 0x141774a90: mov r12, rcx
    r12 = v13462;

    // 0x141774a9a: sub rax, r12
    rax = v13470;

    // 0x141774a9d: add r12, rcx
    r12 = v13462;

    // 0x141774aaa: add rcx, r12
    rcx = v13559;

    // 0x141774ab1: add rcx, rax
    rcx = v13561;

    // 0x141774ab4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9154;

    // 0x141774abf: mov rax, qword ptr [rbp - 0x158]
    rax = v10689;

    // 0x141774acd: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10627;

    // 0x141774ad7: or rcx, r13
    rcx = v13605;

    // 0x141774ae4: mov r13, qword ptr [rbp - 0x90]
    r13 = v11402;

    // 0x141774aee: imul rax, rcx
    rax = v13623;

    // 0x141774af2: mov r12, rcx
    r12 = v13612;

    // 0x141774b09: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10019;

    // 0x141774b10: imul rax, r12
    rax = v13660;

    // 0x141774b33: add rax, r14
    rax = v13693;

    // 0x141774b3d: mov r12, rsi
    r12 = v13581;

    // 0x141774b55: sub rdx, rdi
    rdx = v13508;

    // 0x141774b60: sub rdx, r9
    rdx = v13748;

    // 0x141774b67: sub rdx, r8
    rdx = v13768;

    // 0x141774b7b: add rsi, qword ptr [rbp - 0x98]
    rsi = v11337;

    // 0x141774b82: add rsi, r10
    rsi = v13802;

    // 0x141774b88: add rsi, rdi
    rsi = v13818;

    // 0x141774b8b: add rsi, r9
    rsi = v13826;

    // 0x141774b8e: add rsi, r8
    rsi = v13834;

    // 0x141774b91: add rsi, rdx
    rsi = v13842;

    // 0x141774bac: pop rbp
    rbp = v8518;

    // 0x1403af054: mov rsp, r12
    rsp = v13732;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12586;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12679;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8527;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8533;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8524;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8486;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12866;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8530;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8536;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8285;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8518;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12887;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8884;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8521;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13330;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13958;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13902;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13902;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14032;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14032;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0xd5a3d7d02be8aa01;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0xbc8a35fd27a3ad7e;

    // 0x1401b08ed: xor r8, rax
    r8 = 0x85f3ffebf7f4af8e;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x55097919d8078aca;

    // 0x1401b0905: sub r9, rax
    r9 = 0x3a66cb3ece055068;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14039bbb1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d1e01a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d1e02b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b056a4: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b056c2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x142b05749: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2935;

    // 0x142b0579c: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3031;

    // 0x142b057e6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3130;

    // 0x142b05808: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xadcab66b6bc46784;

    // 0x142b0580f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3180;

    // 0x142b05833: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3249;

    // 0x142b0583b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t225;
    *(uint8_t*)0x7fff001fed5e = t226;
    *(uint8_t*)0x7fff001fed5d = t227;
    *(uint8_t*)0x7fff001fed5c = t228;
    *(uint8_t*)0x7fff001fed5b = t229;
    *(uint8_t*)0x7fff001fed5a = t230;
    *(uint8_t*)0x7fff001fed59 = t231;
    *(uint64_t*)0x7fff001fed58 = v3262;

    // 0x142b05846: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t232;
    *(uint8_t*)0x7fff001fed1e = t233;
    *(uint8_t*)0x7fff001fed1d = t234;
    *(uint8_t*)0x7fff001fed1c = t235;
    *(uint8_t*)0x7fff001fed1b = t236;
    *(uint8_t*)0x7fff001fed1a = t237;
    *(uint8_t*)0x7fff001fed19 = t238;
    *(uint64_t*)0x7fff001fed18 = v3275;

    // 0x142b05851: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t239;
    *(uint8_t*)0x7fff001fee1e = t240;
    *(uint8_t*)0x7fff001fee1d = t241;
    *(uint8_t*)0x7fff001fee1c = t242;
    *(uint8_t*)0x7fff001fee1b = t243;
    *(uint8_t*)0x7fff001fee1a = t244;
    *(uint8_t*)0x7fff001fee19 = t245;
    *(uint64_t*)0x7fff001fee18 = v3288;

    // 0x142b0585c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t246;
    *(uint8_t*)0x7fff001fedd6 = t247;
    *(uint8_t*)0x7fff001fedd5 = t248;
    *(uint8_t*)0x7fff001fedd4 = t249;
    *(uint8_t*)0x7fff001fedd3 = t250;
    *(uint8_t*)0x7fff001fedd2 = t251;
    *(uint8_t*)0x7fff001fedd1 = t252;
    *(uint64_t*)0x7fff001fedd0 = v3301;

    // 0x142b05867: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3314;

    // 0x142b05872: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t253;
    *(uint8_t*)0x7fff001fed0e = t254;
    *(uint8_t*)0x7fff001fed0d = t255;
    *(uint8_t*)0x7fff001fed0c = t256;
    *(uint8_t*)0x7fff001fed0b = t257;
    *(uint8_t*)0x7fff001fed0a = t258;
    *(uint8_t*)0x7fff001fed09 = t259;
    *(uint64_t*)0x7fff001fed08 = v3327;

    // 0x142b05880: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t260;
    *(uint8_t*)0x7fff001fee2e = t261;
    *(uint8_t*)0x7fff001fee2d = t262;
    *(uint8_t*)0x7fff001fee2c = t263;
    *(uint8_t*)0x7fff001fee2b = t264;
    *(uint8_t*)0x7fff001fee2a = t265;
    *(uint8_t*)0x7fff001fee29 = t266;
    *(uint64_t*)0x7fff001fee28 = v3340;

    // 0x142b0588b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t267;
    *(uint8_t*)0x7fff001fedce = t268;
    *(uint8_t*)0x7fff001fedcd = t269;
    *(uint8_t*)0x7fff001fedcc = t270;
    *(uint8_t*)0x7fff001fedcb = t271;
    *(uint8_t*)0x7fff001fedca = t272;
    *(uint8_t*)0x7fff001fedc9 = t273;
    *(uint64_t*)0x7fff001fedc8 = v3353;

    // 0x142b05896: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t274;
    *(uint8_t*)0x7fff001fed16 = t275;
    *(uint8_t*)0x7fff001fed15 = t276;
    *(uint8_t*)0x7fff001fed14 = t277;
    *(uint8_t*)0x7fff001fed13 = t278;
    *(uint8_t*)0x7fff001fed12 = t279;
    *(uint8_t*)0x7fff001fed11 = t280;
    *(uint64_t*)0x7fff001fed10 = v3366;

    // 0x142b0589d: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x142b05973: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3594;

    // 0x142b05987: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v3615;

    // 0x142b05991: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t281;
    *(uint8_t*)0x7fff001fed46 = t282;
    *(uint8_t*)0x7fff001fed45 = t283;
    *(uint8_t*)0x7fff001fed44 = t284;
    *(uint8_t*)0x7fff001fed43 = t285;
    *(uint8_t*)0x7fff001fed42 = t286;
    *(uint8_t*)0x7fff001fed41 = t287;
    *(uint64_t*)0x7fff001fed40 = v3634;

    // 0x142b0599b: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v3653;

    // 0x142b059c1: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3698;

    // 0x142b05a06: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3783;

    // 0x142b05b5f: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0xff;

    // 0x142b05b7e: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x142b05bc3: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4366;

    // 0x142b05bcd: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4383;

    // 0x142b05bdb: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3195;

    // 0x142b05c95: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4619;

    // 0x142b05caa: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4501;

    // 0x142b05cd6: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4588;

    // 0x142b05cec: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4728;

    // 0x142b05d35: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5abf5d8010d0c22;

    // 0x142b05d3c: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4830;

    // 0x142b05d79: mov byte ptr [rax + rdi], cl
    *(uint8_t*)0x7fff001ff052 = 0x0;

    // 0x142b05dae: mov byte ptr [rax + rcx], dil
    *(uint8_t*)0x7fff001ff053 = t288;
    *(uint8_t*)0x7fff001ff053 = t288;

    // 0x142b05dbf: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2809;

    // 0x142b05e17: mov r14d, eax
    *(bytes<0>*)<sym> = t289;

    // 0x142b05e1a: neg r14d
    *(bytes<0>*)<sym> = t290;

    // 0x142b05e22: and r14d, ecx
    *(bytes<0>*)<sym> = t291;

    // 0x142b05e28: sub r12d, eax
    *(bytes<0>*)<sym> = t292;

    // 0x142b05e2b: and r12d, ecx
    *(bytes<0>*)<sym> = t293;

    // 0x142b05e34: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5057;

    // 0x142b05e3c: mov edi, eax
    *(bytes<0>*)<sym> = t289;

    // 0x142b05e41: shr edi, 0xe
    *(bytes<0>*)<sym> = t294;

    // 0x142b05e46: test r14d, r14d
    *(bytes<0>*)<sym> = v5126;

    // 0x142b05e4f: cmp r14w, r12w
    *(bytes<0>*)<sym> = t295;

    // 0x142b05e57: add edi, eax
    *(bytes<0>*)<sym> = t296;

    // 0x142b05e5c: sub r14d, edi
    *(bytes<0>*)<sym> = t297;

    // 0x142b05e5f: neg edi
    *(bytes<0>*)<sym> = t297;

    // 0x142b05e61: and edi, ecx
    *(bytes<0>*)<sym> = t298;

    // 0x142b05e63: add r14d, r11d
    *(bytes<0>*)<sym> = t299;

    // 0x142b05e66: and ecx, r14d
    *(bytes<0>*)<sym> = t300;

    // 0x142b05e69: shl r14d, 0xe
    *(bytes<0>*)<sym> = t301;

    // 0x142b05e6d: or r14d, r12d
    *(bytes<0>*)<sym> = t302;

    // 0x142b05e7a: mov r14d, r10d
    *(bytes<0>*)<sym> = t303;

    // 0x142b05e7d: shr r14d, 0x1c
    *(bytes<0>*)<sym> = t304;

    // 0x142b05e81: add r9d, r11d
    *(bytes<0>*)<sym> = t305;

    // 0x142b05e84: test r9d, 0x3fff
    *(bytes<0>*)<sym> = t306;

    // 0x142b05e92: cmp di, cx
    *(bytes<0>*)<sym> = t307;

    // 0x142b05e9b: test edi, edi
    *(bytes<0>*)<sym> = v5250;

    // 0x142b05eb4: movzx eax, r12b
    *(bytes<0>*)<sym> = t308;
    *(bytes<0>*)<sym> = t309;

    // 0x142b05eb8: shl eax, 0x1c
    *(bytes<0>*)<sym> = t310;

    // 0x142b05ebb: and r13d, 0xfffffff
    *(bytes<0>*)<sym> = t311;

    // 0x142b05ec2: or r13d, eax
    *(bytes<0>*)<sym> = t312;

    // 0x142b05ec5: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t313;
    *(uint8_t*)0x7fff001fedde = t314;
    *(uint8_t*)0x7fff001feddd = t315;
    *(uint8_t*)0x7fff001feddc = t316;
    *(uint8_t*)0x7fff001feddb = t317;
    *(uint8_t*)0x7fff001fedda = t318;
    *(uint8_t*)0x7fff001fedd9 = t319;
    *(uint64_t*)0x7fff001fedd8 = v5425;

    // 0x142b05fd2: mov dword ptr [rsi + rbx], ecx
    *(uint8_t*)0x7fff001ff057 = t317;
    *(uint8_t*)0x7fff001ff056 = t318;
    *(uint8_t*)0x7fff001ff055 = t319;
    *(uint8_t*)0x7fff001ff054 = t320;
    *(uint32_t*)0x7fff001ff054 = v5424;

    // 0x142b05fe9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x63dedfc59645c02c;

    // 0x142b0600c: mov qword ptr [r12 + r10], rcx
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v5797;

    // 0x142b06035: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5781;

    // 0x142b0607d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5920;

    // 0x142b061af: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v6267;

    // 0x142b061f7: mov qword ptr [rbx + r14], rcx
    *(uint8_t*)0x7fff001fedef = t328;
    *(uint8_t*)0x7fff001fedee = t329;
    *(uint8_t*)0x7fff001feded = t330;
    *(uint8_t*)0x7fff001fedec = t331;
    *(uint8_t*)0x7fff001fedeb = t332;
    *(uint8_t*)0x7fff001fedea = t333;
    *(uint8_t*)0x7fff001fede9 = t334;
    *(uint64_t*)0x7fff001fede8 = v6349;

    // 0x142b0620f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc7a12d41da2fb7e2;

    // 0x142b0621d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6396;

    // 0x142b06266: mov qword ptr [r13 + rcx], rdx
    *(uint64_t*)0x7fff001ff008 = v6051;

    // 0x142b06271: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6491;

    // 0x142b062f4: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6655;

    // 0x142b06374: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6817;

    // 0x142b0638f: cmp r9, rcx
    *(bytes<0>*)<sym> = t335;

    // 0x142b063d4: cmp r9, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x142b06416: cmp r9, rax
    *(bytes<0>*)<sym> = t337;

    // 0x142b0641c: and ebx, esi
    *(bytes<0>*)<sym> = t338;

    // 0x142b06487: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7187;

    // 0x142b06584: mov qword ptr [r14], r8
    *(uint64_t*)0x7fff001fee40 = v7469;

    // 0x142b06587: mov qword ptr [r14 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v7459;

    // 0x142b065d3: mov qword ptr [r14 + 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v7607;

    // 0x142b06609: mov qword ptr [r14 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v7670;

    // 0x142b06642: mov qword ptr [r14 + 0xe8], rcx
    *(uint64_t*)0x7fff001fef28 = v7749;

    // 0x142b06678: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t339;
    *(uint8_t*)0x7fff001fef36 = t340;
    *(uint8_t*)0x7fff001fef35 = t341;
    *(uint8_t*)0x7fff001fef34 = t342;
    *(uint8_t*)0x7fff001fef33 = t317;
    *(uint8_t*)0x7fff001fef32 = t318;
    *(uint8_t*)0x7fff001fef31 = t319;
    *(uint64_t*)0x7fff001fef30 = v7842;

    // 0x142b066b4: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
    *(uint64_t*)0x7fff001fefb0 = v7935;

    // 0x142b0670c: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8032;

    // 0x14019862f: push r15
    *(uint8_t*)0x7fff001feff7 = t350;
    *(uint8_t*)0x7fff001feff6 = t351;
    *(uint8_t*)0x7fff001feff5 = t352;
    *(uint8_t*)0x7fff001feff4 = t353;
    *(uint8_t*)0x7fff001feff3 = t354;
    *(uint8_t*)0x7fff001feff2 = t355;
    *(uint8_t*)0x7fff001feff1 = t356;
    *(uint64_t*)0x7fff001feff0 = v8283;

    // 0x140198631: push r14
    *(uint8_t*)0x7fff001fefef = t357;
    *(uint8_t*)0x7fff001fefee = t358;
    *(uint8_t*)0x7fff001fefed = t359;
    *(uint8_t*)0x7fff001fefec = t360;
    *(uint8_t*)0x7fff001fefeb = t361;
    *(uint8_t*)0x7fff001fefea = t362;
    *(uint8_t*)0x7fff001fefe9 = t363;
    *(uint64_t*)0x7fff001fefe8 = v8259;

    // 0x140198633: push r13
    *(uint8_t*)0x7fff001fefe7 = t364;
    *(uint8_t*)0x7fff001fefe6 = t365;
    *(uint8_t*)0x7fff001fefe5 = t366;
    *(uint8_t*)0x7fff001fefe4 = t367;
    *(uint8_t*)0x7fff001fefe3 = t368;
    *(uint8_t*)0x7fff001fefe2 = t369;
    *(uint8_t*)0x7fff001fefe1 = t370;
    *(uint64_t*)0x7fff001fefe0 = v8281;

    // 0x140198635: push r12
    *(uint64_t*)0x7fff001fefd8 = v8257;

    // 0x140198637: push rsi
    *(uint64_t*)0x7fff001fefd0 = v8267;

    // 0x140198638: push rdi
    *(uint8_t*)0x7fff001fefcf = t371;
    *(uint8_t*)0x7fff001fefce = t372;
    *(uint8_t*)0x7fff001fefcd = t373;
    *(uint8_t*)0x7fff001fefcc = t374;
    *(uint8_t*)0x7fff001fefcb = t375;
    *(uint8_t*)0x7fff001fefca = t376;
    *(uint8_t*)0x7fff001fefc9 = t377;
    *(uint64_t*)0x7fff001fefc8 = v8299;

    // 0x140198639: push rbp
    *(uint8_t*)0x7fff001fefc7 = t378;
    *(uint8_t*)0x7fff001fefc6 = t379;
    *(uint8_t*)0x7fff001fefc5 = t380;
    *(uint8_t*)0x7fff001fefc4 = t381;
    *(uint8_t*)0x7fff001fefc3 = t382;
    *(uint8_t*)0x7fff001fefc2 = t383;
    *(uint8_t*)0x7fff001fefc1 = t384;
    *(uint64_t*)0x7fff001fefc0 = v8289;

    // 0x14019863a: push rbx
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v8297;

    // 0x14019866d: test r12, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x140198673: test rbx, rbx
    *(bytes<0>*)<sym> = v8433;

    // 0x140198bfe: mov qword ptr [rsp + 0x20], 0
    *(uint64_t*)0x7fff001feee0 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t392;
    *(uint8_t*)0x7fff001fee4e = t393;
    *(uint8_t*)0x7fff001fee4d = t394;
    *(uint8_t*)0x7fff001fee4c = t395;
    *(uint8_t*)0x7fff001fee4b = t396;
    *(uint8_t*)0x7fff001fee4a = t397;
    *(uint8_t*)0x7fff001fee49 = t398;
    *(uint64_t*)0x7fff001fee48 = v8475;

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
    *(uint8_t*)0x7fff001fee77 = t399;
    *(uint8_t*)0x7fff001fee76 = t400;
    *(uint8_t*)0x7fff001fee75 = t401;
    *(uint8_t*)0x7fff001fee74 = t402;
    *(uint8_t*)0x7fff001fee73 = t403;
    *(uint8_t*)0x7fff001fee72 = t404;
    *(uint8_t*)0x7fff001fee71 = t405;
    *(uint64_t*)0x7fff001fee70 = v8461;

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
    *(uint64_t*)0x7fff001fee88 = v8527;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t406;
    *(uint8_t*)0x7fff001fee96 = t407;
    *(uint8_t*)0x7fff001fee95 = t408;
    *(uint8_t*)0x7fff001fee94 = t409;
    *(uint8_t*)0x7fff001fee93 = t410;
    *(uint8_t*)0x7fff001fee92 = t411;
    *(uint8_t*)0x7fff001fee91 = t412;
    *(uint64_t*)0x7fff001fee90 = v8533;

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
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v8524;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8505;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8748;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v8762;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8796;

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
    *(uint64_t*)0x7fff001fee28 = v8809;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
    *(uint64_t*)0x7fff001fee20 = v8515;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8871;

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
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8486;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8887;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v8530;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t427;
    *(uint8_t*)0x7fff001fef46 = t428;
    *(uint8_t*)0x7fff001fef45 = t429;
    *(uint8_t*)0x7fff001fef44 = t430;
    *(uint8_t*)0x7fff001fef43 = t431;
    *(uint8_t*)0x7fff001fef42 = t432;
    *(uint8_t*)0x7fff001fef41 = t433;
    *(uint64_t*)0x7fff001fef40 = v8536;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8285;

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
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
    *(uint64_t*)0x7fff001fef60 = v8518;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v8291;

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
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v8884;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t448;
    *(uint8_t*)0x7fff001fef9e = t449;
    *(uint8_t*)0x7fff001fef9d = t450;
    *(uint8_t*)0x7fff001fef9c = t451;
    *(uint8_t*)0x7fff001fef9b = t452;
    *(uint8_t*)0x7fff001fef9a = t453;
    *(uint8_t*)0x7fff001fef99 = t454;
    *(uint64_t*)0x7fff001fef98 = v8521;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v8303;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042b8a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9158;

    // 0x14187f16f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9191;

    // 0x14187f17d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9210;

    // 0x14187f18f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9223;

    // 0x14187f1a1: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9236;

    // 0x14187f1b6: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v9251;

    // 0x141773cd9: push rbp
    *(uint8_t*)0x7fff001fee37 = t434;
    *(uint8_t*)0x7fff001fee36 = t435;
    *(uint8_t*)0x7fff001fee35 = t436;
    *(uint8_t*)0x7fff001fee34 = t437;
    *(uint8_t*)0x7fff001fee33 = t438;
    *(uint8_t*)0x7fff001fee32 = t439;
    *(uint8_t*)0x7fff001fee31 = t440;
    *(uint64_t*)0x7fff001fee30 = v8518;

    // 0x141773d16: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9329;

    // 0x141773d91: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xf9;
    *(uint8_t*)0x7fff001fecee = 0xe0;
    *(uint8_t*)0x7fff001feced = 0x8;
    *(uint8_t*)0x7fff001fecec = 0x72;
    *(uint8_t*)0x7fff001feceb = 0x35;
    *(uint8_t*)0x7fff001fecea = 0xcc;
    *(uint8_t*)0x7fff001fece9 = 0xeb;
    *(uint64_t*)0x7fff001fece8 = v9478;

    // 0x141773d9d: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141773dcf: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v9458;

    // 0x141773de2: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xf;
    *(uint8_t*)0x7fff001fecf6 = 0x5d;
    *(uint8_t*)0x7fff001fecf5 = 0xa4;
    *(uint8_t*)0x7fff001fecf4 = 0xe7;
    *(uint8_t*)0x7fff001fecf3 = 0x29;
    *(uint8_t*)0x7fff001fecf2 = 0x22;
    *(uint8_t*)0x7fff001fecf1 = 0x91;
    *(uint64_t*)0x7fff001fecf0 = v9585;

    // 0x141773def: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141773e33: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x87;
    *(uint8_t*)0x7fff001fecfe = 0xbb;
    *(uint8_t*)0x7fff001fecfd = 0x3a;
    *(uint8_t*)0x7fff001fecfc = 0xc0;
    *(uint8_t*)0x7fff001fecfb = 0xbc;
    *(uint8_t*)0x7fff001fecfa = 0xef;
    *(uint8_t*)0x7fff001fecf9 = 0xd6;
    *(uint64_t*)0x7fff001fecf8 = v9683;

    // 0x141773e42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9703;

    // 0x141773e4b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9716;

    // 0x141773e64: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf8474ee75bd74315;

    // 0x141773e77: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf8474ee75bd74316;

    // 0x141773e7e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9771;

    // 0x141773e8e: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x22f660d6c9279ae6;

    // 0x141773e95: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x141773ea2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x22f660d6c9279ae5;

    // 0x141773ea5: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xb7;
    *(uint8_t*)0x7fff001fedee = 0x5a;
    *(uint8_t*)0x7fff001feded = 0x75;
    *(uint8_t*)0x7fff001fedec = 0x2f;
    *(uint8_t*)0x7fff001fedeb = 0xc4;
    *(uint8_t*)0x7fff001fedea = 0x26;
    *(uint8_t*)0x7fff001fede9 = 0xb9;
    *(uint64_t*)0x7fff001fede8 = v9316;

    // 0x141773eac: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141773eb6: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v9312;

    // 0x141773ec0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v9850;

    // 0x141773ed8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9910;

    // 0x141773ee6: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0xd7;
    *(uint8_t*)0x7fff001fed46 = 0xc9;
    *(uint8_t*)0x7fff001fed45 = 0xe9;
    *(uint8_t*)0x7fff001fed44 = 0xb;
    *(uint8_t*)0x7fff001fed43 = 0xba;
    *(uint8_t*)0x7fff001fed42 = 0x25;
    *(uint8_t*)0x7fff001fed41 = 0xfd;
    *(uint64_t*)0x7fff001fed40 = v9927;

    // 0x141773efa: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xf;
    *(uint8_t*)0x7fff001fece6 = 0x90;
    *(uint8_t*)0x7fff001fece5 = 0xb4;
    *(uint8_t*)0x7fff001fece4 = 0x59;
    *(uint8_t*)0x7fff001fece3 = 0xc4;
    *(uint8_t*)0x7fff001fece2 = 0x80;
    *(uint8_t*)0x7fff001fece1 = 0xa3;
    *(uint64_t*)0x7fff001fece0 = v9948;

    // 0x141773f10: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9975;

    // 0x141773f1b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9994;

    // 0x141773f8e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xc8;
    *(uint8_t*)0x7fff001fedc6 = 0x70;
    *(uint8_t*)0x7fff001fedc5 = 0x4d;
    *(uint8_t*)0x7fff001fedc4 = 0x6f;
    *(uint8_t*)0x7fff001fedc3 = 0x16;
    *(uint8_t*)0x7fff001fedc2 = 0x61;
    *(uint8_t*)0x7fff001fedc1 = 0x24;
    *(uint64_t*)0x7fff001fedc0 = v10019;

    // 0x141773ff8: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v9154;

    // 0x141774046: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9314;

    // 0x14177409f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xdd;
    *(uint8_t*)0x7fff001fed5e = 0x50;
    *(uint8_t*)0x7fff001fed5d = 0xe0;
    *(uint8_t*)0x7fff001fed5c = 0x2a;
    *(uint8_t*)0x7fff001fed5b = 0x8e;
    *(uint8_t*)0x7fff001fed5a = 0xfb;
    *(uint8_t*)0x7fff001fed59 = 0x87;
    *(uint64_t*)0x7fff001fed58 = v10068;

    // 0x1417740af: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0xb8;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0x84;
    *(uint8_t*)0x7fff001fed54 = 0x21;
    *(uint8_t*)0x7fff001fed53 = 0x63;
    *(uint8_t*)0x7fff001fed52 = 0xe1;
    *(uint8_t*)0x7fff001fed51 = 0x16;
    *(uint64_t*)0x7fff001fed50 = v10292;

    // 0x1417740d1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10540;

    // 0x1417740ea: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1417740ff: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141774110: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb87b7f0311017412;

    // 0x141774116: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10627;

    // 0x141774135: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10660;

    // 0x14177414e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10689;

    // 0x14177415f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10718;

    // 0x141774256: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11008;

    // 0x141774270: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11041;

    // 0x141774281: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11063;

    // 0x14177428c: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x54;

    // 0x14177429b: or ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x1417742a6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11120;

    // 0x1417742bb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11151;

    // 0x1417742c8: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11171;

    // 0x1417742e6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11223;

    // 0x14177432d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11281;

    // 0x141774337: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x45;
    *(uint8_t*)0x7fff001fee16 = 0xef;
    *(uint8_t*)0x7fff001fee15 = 0x4a;
    *(uint8_t*)0x7fff001fee14 = 0xbf;
    *(uint8_t*)0x7fff001fee13 = 0x8c;
    *(uint8_t*)0x7fff001fee12 = 0xcd;
    *(uint8_t*)0x7fff001fee11 = 0x1a;
    *(uint64_t*)0x7fff001fee10 = v11296;

    // 0x14177433f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t392;
    *(uint8_t*)0x7fff001fed76 = t393;
    *(uint8_t*)0x7fff001fed75 = t394;
    *(uint8_t*)0x7fff001fed74 = t395;
    *(uint8_t*)0x7fff001fed73 = t396;
    *(uint8_t*)0x7fff001fed72 = t397;
    *(uint8_t*)0x7fff001fed71 = t398;
    *(uint64_t*)0x7fff001fed70 = v11309;

    // 0x14177434a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t463;
    *(uint8_t*)0x7fff001fed6e = t464;
    *(uint8_t*)0x7fff001fed6d = t465;
    *(uint8_t*)0x7fff001fed6c = t466;
    *(uint8_t*)0x7fff001fed6b = t467;
    *(uint8_t*)0x7fff001fed6a = t468;
    *(uint8_t*)0x7fff001fed69 = t469;
    *(uint64_t*)0x7fff001fed68 = v11322;

    // 0x14177435f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v11337;

    // 0x14177436d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11350;

    // 0x14177437b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11363;

    // 0x141774389: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t470;
    *(uint8_t*)0x7fff001fed0e = t471;
    *(uint8_t*)0x7fff001fed0d = t472;
    *(uint8_t*)0x7fff001fed0c = t473;
    *(uint8_t*)0x7fff001fed0b = t474;
    *(uint8_t*)0x7fff001fed0a = t475;
    *(uint8_t*)0x7fff001fed09 = t476;
    *(uint64_t*)0x7fff001fed08 = v11376;

    // 0x141774397: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x23;
    *(uint8_t*)0x7fff001fedb6 = 0xe0;
    *(uint8_t*)0x7fff001fedb5 = 0xf1;
    *(uint8_t*)0x7fff001fedb4 = 0x48;
    *(uint8_t*)0x7fff001fedb3 = 0x81;
    *(uint8_t*)0x7fff001fedb2 = 0x8c;
    *(uint8_t*)0x7fff001fedb1 = 0xe5;
    *(uint64_t*)0x7fff001fedb0 = v11389;

    // 0x1417743a2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xc1;
    *(uint8_t*)0x7fff001feda6 = 0xd;
    *(uint8_t*)0x7fff001feda5 = 0xdb;
    *(uint8_t*)0x7fff001feda4 = 0xb3;
    *(uint8_t*)0x7fff001feda3 = 0xfa;
    *(uint8_t*)0x7fff001feda2 = 0xc2;
    *(uint8_t*)0x7fff001feda1 = 0x9a;
    *(uint64_t*)0x7fff001feda0 = v11402;

    // 0x1417743ba: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x141774414: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x141774458: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14177449c: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x1417744b2: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x14177454d: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v11857;

    // 0x1417746a1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x32;
    *(uint8_t*)0x7fff001fedf6 = 0xf2;
    *(uint8_t*)0x7fff001fedf5 = 0x95;
    *(uint8_t*)0x7fff001fedf4 = 0x30;
    *(uint8_t*)0x7fff001fedf3 = 0x2;
    *(uint8_t*)0x7fff001fedf2 = 0xd1;
    *(uint8_t*)0x7fff001fedf1 = 0x1c;
    *(uint64_t*)0x7fff001fedf0 = v12314;

    // 0x1417746ec: cmp r9, rax
    *(bytes<0>*)<sym> = v12381;

    // 0x1417746f5: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14177472b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12248;

    // 0x14177474e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12163;

    // 0x14177476d: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x95;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0xd1;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v12314;

    // 0x141774770: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x24;
    *(uint8_t*)0x7fff001fee4e = 0xa2;
    *(uint8_t*)0x7fff001fee4d = 0x23;
    *(uint8_t*)0x7fff001fee4c = 0xee;
    *(uint8_t*)0x7fff001fee4b = 0x7d;
    *(uint8_t*)0x7fff001fee4a = 0x83;
    *(uint8_t*)0x7fff001fee49 = 0x5b;
    *(uint64_t*)0x7fff001fee48 = v12586;

    // 0x1417747bd: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t477;
    *(uint8_t*)0x7fff001fee76 = t478;
    *(uint8_t*)0x7fff001fee75 = t479;
    *(uint8_t*)0x7fff001fee74 = t480;
    *(uint8_t*)0x7fff001fee73 = t481;
    *(uint8_t*)0x7fff001fee72 = t482;
    *(uint8_t*)0x7fff001fee71 = t483;
    *(uint64_t*)0x7fff001fee70 = v12679;

    // 0x141774855: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12866;

    // 0x141774863: mov qword ptr [rbx + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12887;

    // 0x1417748f9: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v13065;

    // 0x141774901: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13057;

    // 0x1417749d3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x3;
    *(uint64_t*)0x7fff001fefb0 = v13330;

    // 0x141774a29: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x45;
    *(uint8_t*)0x7fff001fee26 = 0xef;
    *(uint8_t*)0x7fff001fee25 = 0x4a;
    *(uint8_t*)0x7fff001fee24 = 0xbf;
    *(uint8_t*)0x7fff001fee23 = 0x8c;
    *(uint8_t*)0x7fff001fee22 = 0xcd;
    *(uint8_t*)0x7fff001fee21 = 0x1a;
    *(uint64_t*)0x7fff001fee20 = v13417;

    // 0x141774ab8: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xbd;
    *(uint8_t*)0x7fff001fefde = 0x8b;
    *(uint8_t*)0x7fff001fefdd = 0x7b;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x27;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v13573;

    // 0x141774af8: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13637;

    // 0x141774b17: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13672;

    // 0x141774b36: mov qword ptr [rsi + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v13713;

    // 0x1403af057: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1403af05c;

    // 0x1403af064: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1403af068;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v13922;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t484;
    *(uint8_t*)0x7fff001fefee = t485;
    *(uint8_t*)0x7fff001fefed = t486;
    *(uint8_t*)0x7fff001fefec = t487;
    *(uint8_t*)0x7fff001fefeb = t488;
    *(uint8_t*)0x7fff001fefea = t489;
    *(uint8_t*)0x7fff001fefe9 = t490;
    *(uint64_t*)0x7fff001fefe8 = v13954;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t491;
    *(uint8_t*)0x7fff001fefe6 = t492;
    *(uint8_t*)0x7fff001fefe5 = t493;
    *(uint8_t*)0x7fff001fefe4 = t494;
    *(uint8_t*)0x7fff001fefe3 = t495;
    *(uint8_t*)0x7fff001fefe2 = t496;
    *(uint8_t*)0x7fff001fefe1 = t497;
    *(uint64_t*)0x7fff001fefe0 = v13952;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x3a66cb3ece058d7e: add byte ptr [rax], al
    *(uint8_t*)0x55097919d8078aca = 0x78;
```
