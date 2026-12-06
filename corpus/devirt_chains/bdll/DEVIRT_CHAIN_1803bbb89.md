# Devirtualized pseudocode — chain bdll_1803bbb89

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bbb89` |
| seed | `0xef86faa21a039040` |
| insns_emulated | `3671` |
| expected_insns | `1024` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1432` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 6474 |
| stmts after lifting | 2338 |
| constant-only writes before fold | 1449 |
| constant-only writes after fold  | 1449 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 731 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1434
```

## CSE common sub-expressions

```
    t1 = (v2926 ^ v2924)
    t2 = (v2928 * v2924)
    t3 = (v2939 >> 0x3c)
    t4 = (v2948 >> 0x20)
    t5 = (v2950 >> (zext<64>(extract<7:0>(v2941)) & 0x3f))
    t6 = (v2966 ^ v2964)
    t7 = (v2968 * v2964)
    t8 = (v2979 >> 0x3c)
    t9 = (v2988 >> 0x20)
   t10 = (v2990 >> (zext<64>(extract<7:0>(v2981)) & 0x3f))
   t11 = (v2957 ^ v2935)
   t12 = (v3004 * v2924)
   t13 = (v2997 ^ v2975)
   t14 = (v3015 * v2964)
   t15 = (v3022 ^ v3011)
   t16 = concat(0x8e34ceb9635b4b, ((v3041 == 1) ? 0x1 : 0x0))
   t17 = (v3062 ^ v3049)
   t18 = (v3064 * v3049)
   t19 = (v3075 >> 0x3c)
   t20 = (v3084 >> 0x20)
   t21 = (v3086 >> (zext<64>(extract<7:0>(v3077)) & 0x3f))
   t22 = (v3093 ^ v3071)
   t23 = (v3100 * v3049)
   t24 = (v3107 ^ v3011)
   t25 = concat(0x0, ((v3133 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3137)
   t27 = (v2794 ^ v3147)
   t28 = (v3149 * v3147)
   t29 = (v3160 >> 0x3c)
   t30 = (v3169 >> 0x20)
   t31 = (v3171 >> (zext<64>(extract<7:0>(v3162)) & 0x3f))
   t32 = (v3178 ^ v3156)
   t33 = (v3185 * v3147)
   t34 = concat(extract<63:8>(v3196), (((v3133 == 1) ? 0x1 : 0x0) & ((v3041 == 1) ? 0x1 : 0x0)))
   t35 = (v3192 ^ v3011)
   t36 = concat(0x0, ((v3222 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3242)
   t38 = zext<?>(v3245)
   t39 = (v3347 * v3253)
   t40 = (v3349 + v2234)
   t41 = (v4539 + v4546)
   t42 = (v4556 - v4548)
   t43 = (v4566 + v4558)
   t44 = (v4546 ^ v4658)
   t45 = (v4660 * v4658)
   t46 = (v4671 >> 0x3c)
   t47 = (v4680 >> 0x20)
   t48 = (v4682 >> (zext<64>(extract<7:0>(v4673)) & 0x3f))
   t49 = (v4689 ^ v4667)
   t50 = (v4696 * v4658)
   t51 = (v4703 ^ v3212)
   t52 = (v4714 + v4707)
   t53 = (v4716 * v3246)
   t54 = (v4878 - v4843)
   t55 = (v4888 + v4843)
   t56 = (v5204 - v5196)
   t57 = (v5214 + v5206)
   t58 = (v5371 - v5248)
   t59 = (v5748 - v5248)
   t60 = (v5750 - v5398)
   t61 = (v5777 + v5769)
   t62 = (v5791 + v5248)
   t63 = (v5801 - v5793)
   t64 = (v5815 ^ v5811)
   t65 = (v5817 * v5811)
   t66 = (v5828 >> 0x3c)
   t67 = (v5837 >> 0x20)
   t68 = (v5839 >> (zext<64>(extract<7:0>(v5830)) & 0x3f))
   t69 = (v5855 ^ v5853)
   t70 = (v5857 * v5853)
   t71 = (v5868 >> 0x3c)
   t72 = (v5877 >> 0x20)
   t73 = (v5879 >> (zext<64>(extract<7:0>(v5870)) & 0x3f))
   t74 = (v5846 ^ v5824)
   t75 = (v5893 * v5811)
   t76 = (v5886 ^ v5864)
   t77 = (v5904 * v5853)
   t78 = (v5911 ^ v5900)
   t79 = concat(0x0, ((v5985 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5989)
   t81 = (v6001 ^ v5999)
   t82 = (v6003 * v5999)
   t83 = (v6014 >> 0x3c)
   t84 = (v6023 >> 0x20)
   t85 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
   t86 = (v6032 ^ v6010)
   t87 = (v6039 * v5999)
   t88 = (v6046 ^ v5900)
   t89 = concat(0x0, ((v6081 == 1) ? 0x1 : 0x0))
   t90 = (v6100 ^ v6098)
   t91 = (v6102 * v6098)
   t92 = (v6113 >> 0x3c)
   t93 = (v6122 >> 0x20)
   t94 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
   t95 = (v6131 ^ v6109)
   t96 = (v6155 * v6098)
   t97 = (v6162 ^ v5900)
   t98 = concat(0x0, ((v6181 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6194)
  t100 = zext<?>(v6197)
  t101 = (v6216 ^ v6214)
  t102 = (v6218 * v6214)
  t103 = (v6229 >> 0x3c)
  t104 = (v6238 >> 0x20)
  t105 = (v6240 >> (zext<64>(extract<7:0>(v6231)) & 0x3f))
  t106 = (v6247 ^ v6225)
  t107 = (v6254 * v6214)
  t108 = (v6261 ^ v5900)
  t109 = (v6265 - v5248)
  t110 = (v6272 - v6280)
  t111 = (v6306 + v6298)
  t112 = (v5248 + v3372)
  t113 = (v6316 + v6280)
  t114 = (v6348 + v6340)
  t115 = (v6401 - v6394)
  t116 = (v6411 + v6403)
  t117 = (v6600 * v6602)
  t118 = (v6630 * v6628)
  t119 = (v6632 + v6604)
  t120 = (v6624 * v6598)
  t121 = (v6648 * v6602)
  t122 = (v6650 + v6644)
  t123 = (v6628 * v6602)
  t124 = (v6662 + v6644)
  t125 = (v6602 & v6706)
  t126 = (v6728 >> 0x19)
  t127 = (v6730 & v6706)
  t128 = (v6719 >> 0x32)
  t129 = (v6856 + v6866)
  t130 = (v6856 & v6866)
  t131 = (v6870 + v6870)
  t132 = (v6868 - v6877)
  t133 = (v6864 & v6963)
  t134 = (v6990 & v6963)
  t135 = (v6854 >> 0x28)
  t136 = (v7006 >> 0x28)
  t137 = (v6866 >> 0x27)
  t138 = (v7119 >> 0x27)
  t139 = zext<?>(v7136)
  t140 = zext<?>(v7160)
  t141 = zext<?>(v7163)
  t142 = zext<?>(v7179)
  t143 = (v6896 & v7196)
  t144 = zext<?>(v7213)
  t145 = (v7214 << 0x28)
  t146 = (v7233 | v7198)
  t147 = (v7247 * v7240)
  t148 = (v7269 - v7265)
  t149 = -(v7291)
  t150 = zext<?>(v7378)
  t151 = concat(extract<63:8>(v7379), (((v3222 == 1) ? 0x1 : 0x0) & ((v3041 == 1) ? 0x1 : 0x0)))
  t152 = zext<?>(v7389)
  t153 = zext<?>(v7392)
  t154 = zext<?>(v7395)
  t155 = zext<?>(v7439)
  t156 = (v7370 * v7497)
  t157 = (v7497 * v7362)
  t158 = extract<127:64>((zext<?>(v7497) * 0x20c9408690b798e6))
  t159 = (v7509 | v7504)
  t160 = zext<?>(v7529)
  t161 = zext<?>(v7541)
  t162 = (v7565 - v7508)
  t163 = (v7575 - (v7513 + zext<?>(v7569)))
  t164 = (v7593 + v7508)
  t165 = (v7513 + zext<?>(v7597))
  t166 = (v7603 + zext<?>(v7613))
  t167 = (v7827 * v3246)
  t168 = (v7833 + v7829)
  t169 = (v7829 - v7843)
  t170 = (v7855 + v7847)
  t171 = (v7877 + v7869)
  t172 = (v7869 - v7887)
  t173 = (v7899 + v7891)
  t174 = (v7921 + v7913)
  t175 = (v7943 + v7935)
  t176 = (v7843 + v3353)
  t177 = (v7965 + v7887)
  t178 = (v8005 + v7997)
  t179 = (v8007 + v6373)
  t180 = zext<?>(v8109)
  t181 = extract<63:56>(v2059)
  t182 = extract<55:48>(v2059)
  t183 = extract<47:40>(v2059)
  t184 = extract<39:32>(v2059)
  t185 = extract<31:24>(v2059)
  t186 = extract<23:16>(v2059)
  t187 = extract<15:8>(v2059)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2056)
  t196 = extract<55:48>(v2056)
  t197 = extract<47:40>(v2056)
  t198 = extract<39:32>(v2056)
  t199 = extract<31:24>(v2056)
  t200 = extract<23:16>(v2056)
  t201 = extract<15:8>(v2056)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2049)
  t210 = extract<55:48>(v2049)
  t211 = extract<47:40>(v2049)
  t212 = extract<39:32>(v2049)
  t213 = extract<31:24>(v2049)
  t214 = extract<23:16>(v2049)
  t215 = extract<15:8>(v2049)
  t216 = extract<63:56>(v2055)
  t217 = extract<55:48>(v2055)
  t218 = extract<47:40>(v2055)
  t219 = extract<39:32>(v2055)
  t220 = extract<31:24>(v2055)
  t221 = extract<23:16>(v2055)
  t222 = extract<15:8>(v2055)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2247)
  t238 = extract<55:48>(v2247)
  t239 = extract<47:40>(v2247)
  t240 = extract<39:32>(v2247)
  t241 = extract<31:24>(v2247)
  t242 = extract<23:16>(v2247)
  t243 = extract<15:8>(v2247)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = (v3026 - v3033)
  t266 = ((v3041 == 1) ? 0x1 : 0x0)
  t267 = extract<63:56>(v2794)
  t268 = extract<55:48>(v2794)
  t269 = extract<47:40>(v2794)
  t270 = extract<39:32>(v2794)
  t271 = extract<31:24>(v2794)
  t272 = extract<23:16>(v2794)
  t273 = extract<15:8>(v2794)
  t274 = (v3111 - v3118)
  t275 = extract<31:0>(v3135)
  t276 = ((v3133 == 1) ? 0x1 : 0x0)
  t277 = (v3205 - v3214)
  t278 = ((v3222 == 1) ? 0x1 : 0x0)
  t279 = extract<31:0>(v3232)
  t280 = (((v3133 == 1) ? 0x1 : 0x0) & ((v3041 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v3241)
  t282 = (v3242 & extract<31:0>(v3232))
  t283 = extract<63:56>(v3246)
  t284 = extract<55:48>(v3246)
  t285 = extract<47:40>(v3246)
  t286 = extract<39:32>(v3246)
  t287 = extract<31:24>(v3245)
  t288 = extract<23:16>(v3245)
  t289 = extract<15:8>(v3245)
  t290 = extract<63:56>(v3309)
  t291 = extract<55:48>(v3309)
  t292 = extract<47:40>(v3309)
  t293 = extract<39:32>(v3309)
  t294 = extract<31:24>(v3309)
  t295 = extract<23:16>(v3309)
  t296 = extract<15:8>(v3309)
  t297 = extract<63:56>(v3328)
  t298 = extract<55:48>(v3328)
  t299 = extract<47:40>(v3328)
  t300 = extract<39:32>(v3328)
  t301 = extract<31:24>(v3328)
  t302 = extract<23:16>(v3328)
  t303 = extract<15:8>(v3328)
  t304 = extract<63:56>(v3353)
  t305 = extract<55:48>(v3353)
  t306 = extract<47:40>(v3353)
  t307 = extract<39:32>(v3353)
  t308 = extract<31:24>(v3353)
  t309 = extract<23:16>(v3353)
  t310 = extract<15:8>(v3353)
  t311 = extract<63:56>(v3385)
  t312 = extract<55:48>(v3385)
  t313 = extract<47:40>(v3385)
  t314 = extract<39:32>(v3385)
  t315 = extract<31:24>(v3385)
  t316 = extract<23:16>(v3385)
  t317 = extract<15:8>(v3385)
  t318 = extract<63:56>(v3398)
  t319 = extract<55:48>(v3398)
  t320 = extract<47:40>(v3398)
  t321 = extract<39:32>(v3398)
  t322 = extract<31:24>(v3398)
  t323 = extract<23:16>(v3398)
  t324 = extract<15:8>(v3398)
  t325 = extract<63:56>(v3411)
  t326 = extract<55:48>(v3411)
  t327 = extract<47:40>(v3411)
  t328 = extract<39:32>(v3411)
  t329 = extract<31:24>(v3411)
  t330 = extract<23:16>(v3411)
  t331 = extract<15:8>(v3411)
  t332 = extract<63:56>(v3424)
  t333 = extract<55:48>(v3424)
  t334 = extract<47:40>(v3424)
  t335 = extract<39:32>(v3424)
  t336 = extract<31:24>(v3424)
  t337 = extract<23:16>(v3424)
  t338 = extract<15:8>(v3424)
  t339 = extract<63:56>(v3450)
  t340 = extract<55:48>(v3450)
  t341 = extract<47:40>(v3450)
  t342 = extract<39:32>(v3450)
  t343 = extract<31:24>(v3450)
  t344 = extract<23:16>(v3450)
  t345 = extract<15:8>(v3450)
  t346 = extract<63:56>(v5398)
  t347 = extract<55:48>(v5398)
  t348 = extract<47:40>(v5398)
  t349 = extract<39:32>(v5398)
  t350 = extract<31:24>(v5398)
  t351 = extract<23:16>(v5398)
  t352 = extract<15:8>(v5398)
  t353 = (v5963 - v5970)
  t354 = extract<31:0>(v5987)
  t355 = ((v5985 == 1) ? 0x1 : 0x0)
  t356 = (v6059 - v6066)
  t357 = (v6166 - v6173)
  t358 = extract<31:0>(v6185)
  t359 = extract<31:0>(v6085)
  t360 = (v6194 & extract<31:0>(v6185))
  t361 = extract<63:56>(v6373)
  t362 = extract<55:48>(v6373)
  t363 = extract<47:40>(v6373)
  t364 = extract<39:32>(v6373)
  t365 = extract<31:24>(v6373)
  t366 = extract<23:16>(v6373)
  t367 = extract<15:8>(v6373)
  t368 = extract<63:56>(v6868)
  t369 = extract<55:48>(v6868)
  t370 = extract<47:40>(v6868)
  t371 = extract<39:32>(v6868)
  t372 = extract<31:24>(v6868)
  t373 = extract<23:16>(v6868)
  t374 = extract<15:8>(v6868)
  t375 = extract<63:56>(v7051)
  t376 = extract<55:48>(v7051)
  t377 = extract<47:40>(v7051)
  t378 = extract<39:32>(v7051)
  t379 = extract<31:24>(v7051)
  t380 = extract<23:16>(v7051)
  t381 = extract<15:8>(v7051)
  t382 = (extract<31:0>(v6999) + zext<?>(v7130))
  t383 = extract<31:0>((v7121 + (v7158 * 0x2)))
  t384 = (v7160 & extract<31:0>(v7112))
  t385 = (v6992 - v6983)
  t386 = ((v7136 + extract<31:0>(v7008)) + zext<?>(v7173))
  t387 = (v6992 - v7198)
  t388 = (v7179 - (v7163 + zext<?>(v7207)))
  t389 = extract<63:56>(v6698)
  t390 = extract<55:48>(v6698)
  t391 = extract<47:40>(v6698)
  t392 = extract<39:32>(v6698)
  t393 = extract<31:24>(v6698)
  t394 = extract<23:16>(v6698)
  t395 = extract<15:8>(v6698)
  t396 = extract<63:56>(v7319)
  t397 = extract<55:48>(v7319)
  t398 = extract<47:40>(v7319)
  t399 = extract<39:32>(v7319)
  t400 = extract<31:24>(v7319)
  t401 = extract<23:16>(v7319)
  t402 = extract<15:8>(v7319)
  t403 = (((v3222 == 1) ? 0x1 : 0x0) & ((v3041 == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v7388)
  t405 = (v7392 & v7389)
  t406 = (v7395 | 0x1)
  t407 = (extract<31:0>(v7539) & extract<31:0>(v5987))
  t408 = extract<63:56>(v7611)
  t409 = extract<55:48>(v7611)
  t410 = extract<47:40>(v7611)
  t411 = extract<39:32>(v7611)
  t412 = extract<31:24>(v7611)
  t413 = extract<23:16>(v7611)
  t414 = extract<15:8>(v7611)
  t415 = extract<63:56>(v7619)
  t416 = extract<55:48>(v7619)
  t417 = extract<47:40>(v7619)
  t418 = extract<39:32>(v7619)
  t419 = extract<31:24>(v7619)
  t420 = extract<23:16>(v7619)
  t421 = extract<15:8>(v7619)
  t422 = concat(v7639, v7640, v7641, v7642, v7643, v7644, v7645, v7646, v7628, v7629, v7630, v7631, v7632, v7633, v7634, v7635)
  t423 = extract<7:0>(v8105)
  t424 = (0x2 * extract<7:0>(v8105))
  t425 = (0x3 * extract<7:0>(v8105))
  t426 = (0x4 * extract<7:0>(v8105))
  t427 = (0x5 * extract<7:0>(v8105))
  t428 = (0x6 * extract<7:0>(v8105))
  t429 = (0x7 * extract<7:0>(v8105))
  t430 = (0x8 * extract<7:0>(v8105))
  t431 = (0x9 * extract<7:0>(v8105))
  t432 = (0xa * extract<7:0>(v8105))
  t433 = (0xb * extract<7:0>(v8105))
  t434 = (0xc * extract<7:0>(v8105))
  t435 = (0xd * extract<7:0>(v8105))
  t436 = (0xe * extract<7:0>(v8105))
  t437 = (0xf * extract<7:0>(v8105))
  t438 = (0x10 * extract<7:0>(v8105))
  t439 = (0x11 * extract<7:0>(v8105))
  t440 = (0x12 * extract<7:0>(v8105))
  t441 = (0x13 * extract<7:0>(v8105))
  t442 = (0x14 * extract<7:0>(v8105))
  t443 = (0x15 * extract<7:0>(v8105))
  t444 = (0x16 * extract<7:0>(v8105))
  t445 = (0x17 * extract<7:0>(v8105))
  t446 = (0x18 * extract<7:0>(v8105))
  t447 = (0x19 * extract<7:0>(v8105))
  t448 = (0x1a * extract<7:0>(v8105))
  t449 = (0x1b * extract<7:0>(v8105))
  t450 = (0x1c * extract<7:0>(v8105))
  t451 = (0x1d * extract<7:0>(v8105))
  t452 = (0x1e * extract<7:0>(v8105))
  t453 = (0x1f * extract<7:0>(v8105))
  t454 = (0x20 * extract<7:0>(v8105))
  t455 = (0x21 * extract<7:0>(v8105))
  t456 = (0x22 * extract<7:0>(v8105))
  t457 = (0x23 * extract<7:0>(v8105))
  t458 = (0x24 * extract<7:0>(v8105))
  t459 = (0x25 * extract<7:0>(v8105))
  t460 = (0x26 * extract<7:0>(v8105))
  t461 = (0x27 * extract<7:0>(v8105))
  t462 = (0x28 * extract<7:0>(v8105))
  t463 = (0x29 * extract<7:0>(v8105))
  t464 = (0x2a * extract<7:0>(v8105))
  t465 = (0x2b * extract<7:0>(v8105))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dbb07b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18160d08f: mov rbp, rsp
    rbp = v2770;

    // 0x18160d099: mov rdi, r12
    rdi = v2673;

    // 0x18160d09c: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18160d0a4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18160d0b0: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18160d0ca: mov r8, rax
    r8 = v2828;

    // 0x18160d12d: mov r14, rsi
    r14 = v2794;

    // 0x18160d130: xor r14, r9
    r14 = t1;

    // 0x18160d133: imul r14, r9
    r14 = t2;

    // 0x18160d137: mov rcx, r14
    rcx = v2935;

    // 0x18160d13a: shr rcx, 0x3c
    rcx = t3;

    // 0x18160d13e: mov rdx, r14
    rdx = v2935;

    // 0x18160d141: shr rdx, 0x20
    rdx = t4;

    // 0x18160d145: shr rdx, cl
    rdx = t5;

    // 0x18160d152: mov rax, rsi
    rax = v2794;

    // 0x18160d155: xor rax, r15
    rax = t6;

    // 0x18160d158: imul rax, r15
    rax = t7;

    // 0x18160d15c: mov rcx, rax
    rcx = v2975;

    // 0x18160d15f: shr rcx, 0x3c
    rcx = t8;

    // 0x18160d163: mov r13, rax
    r13 = v2975;

    // 0x18160d166: shr r13, 0x20
    r13 = t9;

    // 0x18160d16a: shr r13, cl
    r13 = t10;

    // 0x18160d16d: xor rdx, r14
    rdx = t11;

    // 0x18160d170: imul rdx, r9
    rdx = t12;

    // 0x18160d174: xor r13, rax
    r13 = t13;

    // 0x18160d177: imul r13, r15
    r13 = t14;

    // 0x18160d17b: xor r13, rdx
    r13 = t15;

    // 0x18160d18b: sete r15b
    r15 = t16;

    // 0x18160d1a1: mov r9, rsi
    r9 = v2794;

    // 0x18160d1a4: xor r9, rax
    r9 = t17;

    // 0x18160d1a7: imul r9, rax
    r9 = t18;

    // 0x18160d1ab: mov rcx, r9
    rcx = v3071;

    // 0x18160d1ae: shr rcx, 0x3c
    rcx = t19;

    // 0x18160d1b2: mov r14, r9
    r14 = v3071;

    // 0x18160d1b5: shr r14, 0x20
    r14 = t20;

    // 0x18160d1b9: shr r14, cl
    r14 = t21;

    // 0x18160d1bc: xor r14, r9
    r14 = t22;

    // 0x18160d1bf: imul r14, rax
    r14 = t23;

    // 0x18160d1c3: xor r14, rdx
    r14 = t24;

    // 0x18160d1d5: sete cl
    rcx = t25;

    // 0x18160d1d8: mov r13d, ecx
    r13 = t26;

    // 0x18160d1eb: xor rsi, rax
    rsi = t27;

    // 0x18160d1ee: imul rsi, rax
    rsi = t28;

    // 0x18160d1f2: mov rcx, rsi
    rcx = v3156;

    // 0x18160d1f5: shr rcx, 0x3c
    rcx = t29;

    // 0x18160d1f9: mov r14, rsi
    r14 = v3156;

    // 0x18160d1fc: shr r14, 0x20
    r14 = t30;

    // 0x18160d200: shr r14, cl
    r14 = t31;

    // 0x18160d203: xor r14, rsi
    r14 = t32;

    // 0x18160d206: imul r14, rax
    r14 = t33;

    // 0x18160d20a: mov eax, r13d
    rax = t26;

    // 0x18160d20d: and al, r15b
    rax = t34;

    // 0x18160d210: xor r14, rdx
    r14 = t35;

    // 0x18160d213: mov r15, rdx
    r15 = v3011;

    // 0x18160d236: sete cl
    rcx = t36;

    // 0x18160d23f: movzx eax, al
    rax = t37;

    // 0x18160d242: and eax, ecx
    rax = t38;

    // 0x18160d244: mov rcx, rax
    rcx = v3246;

    // 0x18160d273: mov r9, qword ptr [rdi + 0x78]
    r9 = v2048;

    // 0x18160d277: add r9, rax
    r9 = v3307;

    // 0x18160d27e: add rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x18160d293: imul rax, rcx
    rax = t39;

    // 0x18160d297: add rax, qword ptr [rdi + 0x50]
    rax = t40;

    // 0x18160d2a2: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x18160d2ac: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x18160d2b4: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x18160d2c2: mov rax, qword ptr [rdi + 0xf0]
    rax = v2247;

    // 0x18160d2d0: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x18160d2db: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x18160d2e9: mov rax, qword ptr [rdi + 0x178]
    rax = v2057;

    // 0x18160d34d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2796;

    // 0x18160d354: mov rax, rdx
    rax = v3554;

    // 0x18160d367: imul r9, rcx
    r9 = v3574;

    // 0x18160d36b: mov r14, rcx
    r14 = v3550;

    // 0x18160d394: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2828;

    // 0x18160d39c: add r10, r11
    r10 = v3631;

    // 0x18160d3f5: mov rax, r8
    rax = v3716;

    // 0x18160d3fc: mov r8, r9
    r8 = v3695;

    // 0x18160d427: add r8, r9
    r8 = v3749;

    // 0x18160d458: mov rax, rdx
    rax = v3554;

    // 0x18160d46b: imul r9, r14
    r9 = v3853;

    // 0x18160d499: add r8, r10
    r8 = v3908;

    // 0x18160d4b9: mov rax, rdx
    rax = v3554;

    // 0x18160d4cc: imul r9, r14
    r9 = v3970;

    // 0x18160d4fa: add r8, r10
    r8 = v4025;

    // 0x18160d51a: mov rax, rdx
    rax = v3554;

    // 0x18160d52d: imul r9, r14
    r9 = v4087;

    // 0x18160d55b: add r8, r10
    r8 = v4142;

    // 0x18160d57b: mov rax, rdx
    rax = v3554;

    // 0x18160d58e: imul r8, r14
    r8 = v4204;

    // 0x18160d5c2: imul r8, r14
    r8 = v4251;

    // 0x18160d623: imul rcx, rdx
    rcx = v4349;

    // 0x18160d651: add r8, r9
    r8 = v4415;

    // 0x18160d6ab: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x18160d6af: add rax, rdx
    rax = t41;

    // 0x18160d6b9: sub rcx, rax
    rcx = t42;

    // 0x18160d6c6: add rdi, rcx
    rdi = t43;

    // 0x18160d6d5: add r13, rax
    r13 = v4548;

    // 0x18160d6f6: mov r8, rcx
    r8 = v4618;

    // 0x18160d721: xor rdx, rax
    rdx = t44;

    // 0x18160d724: imul rdx, rax
    rdx = t45;

    // 0x18160d728: mov rcx, rdx
    rcx = v4667;

    // 0x18160d72b: shr rcx, 0x3c
    rcx = t46;

    // 0x18160d72f: mov rdi, rdx
    rdi = v4667;

    // 0x18160d732: shr rdi, 0x20
    rdi = t47;

    // 0x18160d736: shr rdi, cl
    rdi = t48;

    // 0x18160d739: xor rdi, rdx
    rdi = t49;

    // 0x18160d73c: imul rdi, rax
    rdi = t50;

    // 0x18160d740: xor rdi, r15
    rdi = t51;

    // 0x18160d74d: add r15, rdi
    r15 = t52;

    // 0x18160d75a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3437;

    // 0x18160d761: mov rdi, rax
    rdi = v4726;

    // 0x18160d764: xor rdi, rsi
    rdi = v4724;

    // 0x18160d76b: mov rcx, rdi
    rcx = v4737;

    // 0x18160d772: mov rdx, rdi
    rdx = v4737;

    // 0x18160d786: mov r10, rax
    r10 = v4726;

    // 0x18160d789: xor r10, r9
    r10 = v4766;

    // 0x18160d790: mov rcx, r10
    rcx = v4777;

    // 0x18160d797: mov r11, r10
    r11 = v4777;

    // 0x18160d7b7: imul r15, qword ptr [rbp - 0xc0]
    r15 = t53;

    // 0x18160d7dd: sub rdi, r15
    rdi = t54;

    // 0x18160d7e0: imul rdi, rcx
    rdi = v4880;

    // 0x18160d7fa: mov r11, rsi
    r11 = v4916;

    // 0x18160d80e: mov r9, rax
    r9 = v4726;

    // 0x18160d811: mov rbx, rax
    rbx = v4726;

    // 0x18160d814: xor r9, rsi
    r9 = v4931;

    // 0x18160d81b: mov rcx, r9
    rcx = v4944;

    // 0x18160d822: mov r10, r9
    r10 = v4944;

    // 0x18160d85b: mov r9, rbx
    r9 = v4935;

    // 0x18160d85e: mov rsi, rbx
    rsi = v4935;

    // 0x18160d861: xor r9, r8
    r9 = v5019;

    // 0x18160d868: mov rcx, r9
    rcx = v5032;

    // 0x18160d86f: mov r10, r9
    r10 = v5032;

    // 0x18160d8c0: xor rsi, rax
    rsi = v5129;

    // 0x18160d8c7: mov rcx, rsi
    rcx = v5138;

    // 0x18160d8ce: mov r9, rsi
    r9 = v5138;

    // 0x18160d8e9: add rdi, r15
    rdi = t55;

    // 0x18160d8ec: mov rax, r9
    rax = v5178;

    // 0x18160d8ef: sub rax, rdi
    rax = t56;

    // 0x18160d8fc: add rsi, rax
    rsi = t57;

    // 0x18160d90d: add rsi, rdi
    rsi = v5196;

    // 0x18160d91a: mov rdi, r11
    rdi = v5116;

    // 0x18160d91d: xor rdi, rax
    rdi = v5256;

    // 0x18160d924: mov rcx, rdi
    rcx = v5267;

    // 0x18160d92b: mov rdx, rdi
    rdx = v5267;

    // 0x18160d93f: mov r9, r11
    r9 = v5116;

    // 0x18160d942: mov r14, r11
    r14 = v5116;

    // 0x18160d945: xor r9, r8
    r9 = v5296;

    // 0x18160d94c: mov rcx, r9
    rcx = v5309;

    // 0x18160d953: mov r10, r9
    r10 = v5309;

    // 0x18160d96b: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4313;

    // 0x18160d982: sub rcx, rsi
    rcx = t58;

    // 0x18160d98c: imul rcx, rax
    rcx = v5373;

    // 0x18160d990: mov r8, rcx
    r8 = v5394;

    // 0x18160d9be: mov rdi, r14
    rdi = v5300;

    // 0x18160d9c1: xor rdi, rax
    rdi = v5445;

    // 0x18160d9c8: mov rcx, rdi
    rcx = v5456;

    // 0x18160d9cf: mov r9, rdi
    r9 = v5456;

    // 0x18160da0d: mov r9, r14
    r9 = v5300;

    // 0x18160da17: xor r9, rdi
    r9 = v5550;

    // 0x18160da1e: mov rcx, r9
    rcx = v5572;

    // 0x18160da25: mov r11, r9
    r11 = v5572;

    // 0x18160da5f: mov r9, rcx
    r9 = v5659;

    // 0x18160da73: mov rdi, r14
    rdi = v5300;

    // 0x18160da76: xor rdi, rax
    rdi = v5679;

    // 0x18160da7d: mov rcx, rdi
    rcx = v5690;

    // 0x18160da84: mov r11, rdi
    r11 = v5690;

    // 0x18160da9f: mov rax, r11
    rax = v5730;

    // 0x18160daa2: sub rax, rsi
    rax = t59;

    // 0x18160daac: sub rax, r8
    rax = t60;

    // 0x18160dab9: add rdx, rax
    rdx = t61;

    // 0x18160dac0: lea rax, [r8 + rdx]
    rax = v5398;

    // 0x18160dac4: add rax, rsi
    rax = t62;

    // 0x18160dad1: sub rdi, rax
    rdi = t63;

    // 0x18160dade: mov r13, qword ptr [rbp - 0x18]
    r13 = v3450;

    // 0x18160dae2: mov r11, r13
    r11 = v5813;

    // 0x18160dae5: xor r11, r9
    r11 = t64;

    // 0x18160dae8: imul r11, r9
    r11 = t65;

    // 0x18160daec: mov rcx, r11
    rcx = v5824;

    // 0x18160daef: shr rcx, 0x3c
    rcx = t66;

    // 0x18160daf3: mov rax, r11
    rax = v5824;

    // 0x18160daf6: shr rax, 0x20
    rax = t67;

    // 0x18160dafa: shr rax, cl
    rax = t68;

    // 0x18160db07: mov r14, r13
    r14 = v5813;

    // 0x18160db0a: xor r14, rbx
    r14 = t69;

    // 0x18160db0d: imul r14, rbx
    r14 = t70;

    // 0x18160db11: mov rcx, r14
    rcx = v5864;

    // 0x18160db14: shr rcx, 0x3c
    rcx = t71;

    // 0x18160db18: mov r15, r14
    r15 = v5864;

    // 0x18160db1b: shr r15, 0x20
    r15 = t72;

    // 0x18160db1f: shr r15, cl
    r15 = t73;

    // 0x18160db22: xor rax, r11
    rax = t74;

    // 0x18160db25: imul rax, r9
    rax = t75;

    // 0x18160db29: xor r15, r14
    r15 = t76;

    // 0x18160db2c: imul r15, rbx
    r15 = t77;

    // 0x18160db40: mov r12, qword ptr [rbp - 0x68]
    r12 = v2828;

    // 0x18160db52: xor r15, rax
    r15 = t78;

    // 0x18160db65: sete r9b
    r9 = t79;

    // 0x18160db69: mov r15d, r9d
    r15 = t80;

    // 0x18160db7a: mov r11, r13
    r11 = v5813;

    // 0x18160db7d: xor r11, r9
    r11 = t81;

    // 0x18160db80: imul r11, r9
    r11 = t82;

    // 0x18160db84: mov rcx, r11
    rcx = v6010;

    // 0x18160db87: shr rcx, 0x3c
    rcx = t83;

    // 0x18160db8b: mov r14, r11
    r14 = v6010;

    // 0x18160db8e: shr r14, 0x20
    r14 = t84;

    // 0x18160db92: shr r14, cl
    r14 = t85;

    // 0x18160db95: xor r14, r11
    r14 = t86;

    // 0x18160db98: imul r14, r9
    r14 = t87;

    // 0x18160db9c: mov r9d, r15d
    r9 = t80;

    // 0x18160dba2: xor r14, rax
    r14 = t88;

    // 0x18160dbb5: sete r11b
    r11 = t89;

    // 0x18160dbb9: mov r12, r11
    r12 = v6083;

    // 0x18160dbcd: mov r14, r13
    r14 = v5813;

    // 0x18160dbd0: xor r14, r11
    r14 = t90;

    // 0x18160dbd3: imul r14, r11
    r14 = t91;

    // 0x18160dbd7: mov rcx, r14
    rcx = v6109;

    // 0x18160dbda: shr rcx, 0x3c
    rcx = t92;

    // 0x18160dbde: mov r15, r14
    r15 = v6109;

    // 0x18160dbe1: shr r15, 0x20
    r15 = t93;

    // 0x18160dbe5: shr r15, cl
    r15 = t94;

    // 0x18160dbef: mov r10, qword ptr [rbp - 0x48]
    r10 = v4639;

    // 0x18160dbf3: mov r8, qword ptr [rbp - 0x40]
    r8 = v4828;

    // 0x18160dbfb: xor r15, r14
    r15 = t95;

    // 0x18160dbfe: imul r15, r11
    r15 = t96;

    // 0x18160dc02: xor r15, rax
    r15 = t97;

    // 0x18160dc18: sete r10b
    r10 = t98;

    // 0x18160dc20: mov ecx, r12d
    rcx = t99;

    // 0x18160dc23: and ecx, r10d
    rcx = t100;

    // 0x18160dc29: mov r15, rcx
    r15 = v6205;

    // 0x18160dc36: mov r14, r13
    r14 = v5813;

    // 0x18160dc39: xor r14, r9
    r14 = t101;

    // 0x18160dc3c: imul r14, r9
    r14 = t102;

    // 0x18160dc40: mov rcx, r14
    rcx = v6225;

    // 0x18160dc43: shr rcx, 0x3c
    rcx = t103;

    // 0x18160dc47: mov r11, r14
    r11 = v6225;

    // 0x18160dc4a: shr r11, 0x20
    r11 = t104;

    // 0x18160dc4e: shr r11, cl
    r11 = t105;

    // 0x18160dc51: xor r11, r14
    r11 = t106;

    // 0x18160dc54: imul r11, r9
    r11 = t107;

    // 0x18160dc58: xor r11, rax
    r11 = t108;

    // 0x18160dc5b: sub r11, rsi
    r11 = t109;

    // 0x18160dc5e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5398;

    // 0x18160dc65: sub r11, rcx
    r11 = t110;

    // 0x18160dc68: sub r11, rdi
    r11 = v6282;

    // 0x18160dc6b: sub r11, rdx
    r11 = v6290;

    // 0x18160dc78: add rax, r11
    rax = t111;

    // 0x18160dc7b: add rsi, qword ptr [rbp - 0xc8]
    rsi = t112;

    // 0x18160dc82: add rsi, rcx
    rsi = t113;

    // 0x18160dc85: add rsi, rdx
    rsi = v6324;

    // 0x18160dc88: add rsi, rdi
    rsi = v6332;

    // 0x18160dc95: add rcx, rsi
    rcx = t114;

    // 0x18160dca0: add rcx, rax
    rcx = v6350;

    // 0x18160dcb8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3385;

    // 0x18160dcbc: sub rdx, rcx
    rdx = t115;

    // 0x18160dcc9: add rax, rdx
    rax = t116;

    // 0x18160dccc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5621;

    // 0x18160dcd7: or r15, qword ptr [rbp - 0x20]
    r15 = v5946;

    // 0x18160dd05: or rdx, r15
    rdx = v6430;

    // 0x18160dd10: add r8, rax
    r8 = v6459;

    // 0x18160dd25: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3309;

    // 0x18160dd32: add rcx, rax
    rcx = v6526;

    // 0x18160dd39: add rdx, rax
    rdx = v6526;

    // 0x18160dd43: mov rax, qword ptr [rbp - 0x28]
    rax = v5381;

    // 0x18160dd57: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3424;

    // 0x18160dd5b: imul rdx, rdi
    rdx = t117;

    // 0x18160dd65: or rax, qword ptr [rbp - 0x30]
    rax = v6610;

    // 0x18160dd69: imul rax, rdi
    rax = v6602;

    // 0x18160dd77: mov rsi, rax
    rsi = v6624;

    // 0x18160dd7a: imul rsi, r13
    rsi = t118;

    // 0x18160dd7e: add rsi, rdx
    rsi = t119;

    // 0x18160dd81: imul rax, rcx
    rax = t120;

    // 0x18160dd8f: imul rcx, rdi
    rcx = t121;

    // 0x18160dd93: add rcx, rax
    rcx = t122;

    // 0x18160dd96: imul r13, rdi
    r13 = t123;

    // 0x18160dd9a: add r13, rax
    r13 = t124;

    // 0x18160dda5: add rsi, rcx
    rsi = v6636;

    // 0x18160dda8: sub r13, rcx
    r13 = v6666;

    // 0x18160ddaf: add r13, rsi
    r13 = v6678;

    // 0x18160ddb7: mov r10, qword ptr [rbp - 0x98]
    r10 = v5300;

    // 0x18160ddbe: mov r15, r10
    r15 = v6708;

    // 0x18160ddc4: mov rdx, rdi
    rdx = v6602;

    // 0x18160ddc7: and rdi, rax
    rdi = t125;

    // 0x18160ddca: mov r8, rdx
    r8 = v6719;

    // 0x18160ddcd: shr r8, 0x19
    r8 = t126;

    // 0x18160ddd1: and r8, rax
    r8 = t127;

    // 0x18160dddb: shr rdx, 0x32
    rdx = t128;

    // 0x18160dde7: mov rax, r15
    rax = v6712;

    // 0x18160ddf2: mov rdx, rax
    rdx = v6786;

    // 0x18160ddfd: mov rcx, r10
    rcx = v6751;

    // 0x18160de04: mov rsi, rcx
    rsi = v6805;

    // 0x18160de0b: add rsi, r15
    rsi = v6782;

    // 0x18160de0e: mov r11, rsi
    r11 = v6818;

    // 0x18160de11: add rsi, rdx
    rsi = v6792;

    // 0x18160de24: mov r9, rsi
    r9 = v6828;

    // 0x18160de27: mov r12, qword ptr [rbp - 0x138]
    r12 = v3398;

    // 0x18160de2e: add rsi, r12
    rsi = v6854;

    // 0x18160de31: mov rbx, rsi
    rbx = v6856;

    // 0x18160de34: mov r14, qword ptr [rbp - 0x140]
    r14 = v3411;

    // 0x18160de3b: lea r10, [rsi + r14]
    r10 = t129;

    // 0x18160de3f: and rsi, r14
    rsi = t130;

    // 0x18160de42: add rsi, rsi
    rsi = t131;

    // 0x18160de49: sub r10, rsi
    r10 = t132;

    // 0x18160de4c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5300;

    // 0x18160de7d: and rbx, rcx
    rbx = t133;

    // 0x18160de80: mov r9, qword ptr [rbp - 0x58]
    r9 = v6868;

    // 0x18160de84: and r9, rcx
    r9 = t134;

    // 0x18160de87: shr r12, 0x28
    r12 = t135;

    // 0x18160de8b: mov r8, r14
    r8 = v6866;

    // 0x18160de8e: shr r8, 0x28
    r8 = t136;

    // 0x18160de92: mov rcx, rdx
    rcx = v6845;

    // 0x18160dea5: mov r15, qword ptr [rbp - 0x130]
    r15 = v2792;

    // 0x18160deac: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6373;

    // 0x18160deb3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6505;

    // 0x18160debb: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6544;

    // 0x18160deca: shr r14, 0x27
    r14 = t137;

    // 0x18160dece: mov rax, rbx
    rax = v6983;

    // 0x18160ded1: shr rax, 0x27
    rax = t138;

    // 0x18160ded9: adc r12d, 0
    r12 = t139;

    // 0x18160dedd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6563;

    // 0x18160dee8: lea edx, [r12 + rcx]
    rdx = t139;

    // 0x18160deec: lea eax, [rax + rdx*2]
    rax = t140;

    // 0x18160deef: and eax, r14d
    rax = t141;

    // 0x18160def5: adc r12d, r8d
    r12 = t142;

    // 0x18160def8: add r12d, ecx
    r12 = t142;

    // 0x18160df05: and r10, rcx
    r10 = t143;

    // 0x18160df0b: sbb r12d, eax
    r12 = t144;

    // 0x18160df15: shl r12, 0x28
    r12 = t145;

    // 0x18160df19: or r12, r10
    r12 = t146;

    // 0x18160df26: imul rax, r12
    rax = t147;

    // 0x18160df2a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3437;

    // 0x18160df31: sub r12, rdx
    r12 = v7240;

    // 0x18160df34: mov r10, qword ptr [rbp - 0x28]
    r10 = v5381;

    // 0x18160df38: imul r12, r10
    r12 = v7255;

    // 0x18160df3c: sub rax, rdx
    rax = v7249;

    // 0x18160df3f: sub rax, r12
    rax = t148;

    // 0x18160df42: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5659;

    // 0x18160df4d: add rax, r12
    rax = v7265;

    // 0x18160df50: add rdx, rax
    rdx = v7291;

    // 0x18160df53: neg rax
    rax = t149;

    // 0x18160df5b: add rax, rdx
    rax = v7299;

    // 0x18160df65: mov rax, qword ptr [rbp - 0x150]
    rax = v3476;

    // 0x18160df73: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3463;

    // 0x18160df97: mov eax, dword ptr [rbp - 0x8c]
    rax = t150;

    // 0x18160df9d: and al, byte ptr [rbp - 3]
    rax = t151;

    // 0x18160dfa0: movzx eax, al
    rax = t152;

    // 0x18160dfa3: mov edx, dword ptr [rbp - 0x90]
    rdx = t153;

    // 0x18160dfa9: and edx, eax
    rdx = t154;

    // 0x18160dfab: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2809;

    // 0x18160dfb6: mov rax, qword ptr [rbp - 0x110]
    rax = v3586;

    // 0x18160dfc5: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4313;

    // 0x18160dfd1: or edx, eax
    rdx = t155;

    // 0x18160dfe5: mov rax, qword ptr [rbp - 0x118]
    rax = v4916;

    // 0x18160dff4: or eax, edx
    rax = t155;

    // 0x18160dff6: or eax, edi
    rax = t155;

    // 0x18160dff8: imul rsi, rax
    rsi = t156;

    // 0x18160dffc: mul rcx
    rax = t157;
    rdx = t158;

    // 0x18160dfff: or rdx, rsi
    rdx = t159;

    // 0x18160e002: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2828;

    // 0x18160e009: mov esi, dword ptr [rbp - 0x40]
    rsi = t160;

    // 0x18160e00e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6083;

    // 0x18160e015: and ecx, dword ptr [rbp - 0x74]
    rcx = t161;

    // 0x18160e01d: mov rdi, rcx
    rdi = v7556;

    // 0x18160e020: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3695;

    // 0x18160e027: sub rcx, rax
    rcx = t162;

    // 0x18160e02a: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3716;

    // 0x18160e031: sbb rsi, rdx
    rsi = t163;

    // 0x18160e03c: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3749;

    // 0x18160e043: add rdi, rax
    rdi = t164;

    // 0x18160e046: adc rdx, qword ptr [rbp - 0x170]
    rdx = t165;

    // 0x18160e04d: add rdi, rcx
    rdi = v7595;

    // 0x18160e050: adc rdx, rsi
    rdx = t166;

    // 0x18160e06b: mov r8, qword ptr [rbp - 0x128]
    r8 = v4860;

    // 0x18160e072: imul rax, r8
    rax = v7649;

    // 0x18160e08a: mov r9, qword ptr [rbp - 0x30]
    r9 = v5226;

    // 0x18160e092: sub rax, rcx
    rax = v7653;

    // 0x18160e095: mov rdx, rax
    rdx = v7681;

    // 0x18160e098: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3372;

    // 0x18160e0b3: sub rax, rsi
    rax = v7681;

    // 0x18160e0cd: imul rax, r8
    rax = v7733;

    // 0x18160e0d4: add rax, rcx
    rax = v7739;

    // 0x18160e0d7: add rax, rsi
    rax = v7747;

    // 0x18160e0e7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5946;

    // 0x18160e0ef: add rcx, rdx
    rcx = v7765;

    // 0x18160e11e: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t167;

    // 0x18160e130: add rax, rcx
    rax = t168;

    // 0x18160e133: imul rax, r8
    rax = v7835;

    // 0x18160e137: sub rcx, rax
    rcx = t169;

    // 0x18160e144: add rdx, rcx
    rdx = t170;

    // 0x18160e14b: sub rcx, rdx
    rcx = v7847;

    // 0x18160e158: add rsi, rcx
    rsi = t171;

    // 0x18160e15b: imul rsi, r10
    rsi = v7879;

    // 0x18160e15f: sub rcx, rsi
    rcx = t172;

    // 0x18160e16c: add rdi, rcx
    rdi = t173;

    // 0x18160e173: sub rcx, rdi
    rcx = v7891;

    // 0x18160e180: add r8, rcx
    r8 = t174;

    // 0x18160e187: sub rcx, r8
    rcx = v7913;

    // 0x18160e194: add r9, rcx
    r9 = t175;

    // 0x18160e19c: add rax, qword ptr [rbp - 0x180]
    rax = t176;

    // 0x18160e1a3: add rax, rdx
    rax = v7957;

    // 0x18160e1a6: add rax, rsi
    rax = t177;

    // 0x18160e1a9: add rax, rdi
    rax = v7973;

    // 0x18160e1ac: add rax, r8
    rax = v7981;

    // 0x18160e1af: add rax, r9
    rax = v7989;

    // 0x18160e1bc: add rcx, rax
    rcx = t178;

    // 0x18160e1bf: add rcx, qword ptr [rbp - 0x18]
    rcx = t179;

    // 0x18160e1c3: mov r12, r15
    r12 = v7049;

    // 0x18160e1cd: pop rbp
    rbp = v2057;

    // 0x1803fa3c3: mov rsp, r12
    rsp = v8023;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7064;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7077;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7145;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6698;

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
    rax = v7319;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t180;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803fa3d3: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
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
    *(uint8_t*)0x7fff001fee7f = t188;
    *(uint8_t*)0x7fff001fee7e = t189;
    *(uint8_t*)0x7fff001fee7d = t190;
    *(uint8_t*)0x7fff001fee7c = t191;
    *(uint8_t*)0x7fff001fee7b = t192;
    *(uint8_t*)0x7fff001fee7a = t193;
    *(uint8_t*)0x7fff001fee79 = t194;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t195;
    *(uint8_t*)0x7fff001fee26 = t196;
    *(uint8_t*)0x7fff001fee25 = t197;
    *(uint8_t*)0x7fff001fee24 = t198;
    *(uint8_t*)0x7fff001fee23 = t199;
    *(uint8_t*)0x7fff001fee22 = t200;
    *(uint8_t*)0x7fff001fee21 = t201;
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
    *(uint8_t*)0x7fff001feebf = t202;
    *(uint8_t*)0x7fff001feebe = t203;
    *(uint8_t*)0x7fff001feebd = t204;
    *(uint8_t*)0x7fff001feebc = t205;
    *(uint8_t*)0x7fff001feebb = t206;
    *(uint8_t*)0x7fff001feeba = t207;
    *(uint8_t*)0x7fff001feeb9 = t208;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t209;
    *(uint8_t*)0x7fff001feec6 = t210;
    *(uint8_t*)0x7fff001feec5 = t211;
    *(uint8_t*)0x7fff001feec4 = t212;
    *(uint8_t*)0x7fff001feec3 = t213;
    *(uint8_t*)0x7fff001feec2 = t214;
    *(uint8_t*)0x7fff001feec1 = t215;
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
    *(uint8_t*)0x7fff001feee7 = t216;
    *(uint8_t*)0x7fff001feee6 = t217;
    *(uint8_t*)0x7fff001feee5 = t218;
    *(uint8_t*)0x7fff001feee4 = t219;
    *(uint8_t*)0x7fff001feee3 = t220;
    *(uint8_t*)0x7fff001feee2 = t221;
    *(uint8_t*)0x7fff001feee1 = t222;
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
    *(uint8_t*)0x7fff001feeff = t223;
    *(uint8_t*)0x7fff001feefe = t224;
    *(uint8_t*)0x7fff001feefd = t225;
    *(uint8_t*)0x7fff001feefc = t226;
    *(uint8_t*)0x7fff001feefb = t227;
    *(uint8_t*)0x7fff001feefa = t228;
    *(uint8_t*)0x7fff001feef9 = t229;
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
    *(uint8_t*)0x7fff001fef0f = t230;
    *(uint8_t*)0x7fff001fef0e = t231;
    *(uint8_t*)0x7fff001fef0d = t232;
    *(uint8_t*)0x7fff001fef0c = t233;
    *(uint8_t*)0x7fff001fef0b = t234;
    *(uint8_t*)0x7fff001fef0a = t235;
    *(uint8_t*)0x7fff001fef09 = t236;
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
    *(uint8_t*)0x7fff001fef37 = t237;
    *(uint8_t*)0x7fff001fef36 = t238;
    *(uint8_t*)0x7fff001fef35 = t239;
    *(uint8_t*)0x7fff001fef34 = t240;
    *(uint8_t*)0x7fff001fef33 = t241;
    *(uint8_t*)0x7fff001fef32 = t242;
    *(uint8_t*)0x7fff001fef31 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef7f = t251;
    *(uint8_t*)0x7fff001fef7e = t252;
    *(uint8_t*)0x7fff001fef7d = t253;
    *(uint8_t*)0x7fff001fef7c = t254;
    *(uint8_t*)0x7fff001fef7b = t255;
    *(uint8_t*)0x7fff001fef7a = t256;
    *(uint8_t*)0x7fff001fef79 = t257;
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
    *(uint8_t*)0x7fff001fefbf = t258;
    *(uint8_t*)0x7fff001fefbe = t259;
    *(uint8_t*)0x7fff001fefbd = t260;
    *(uint8_t*)0x7fff001fefbc = t261;
    *(uint8_t*)0x7fff001fefbb = t262;
    *(uint8_t*)0x7fff001fefba = t263;
    *(uint8_t*)0x7fff001fefb9 = t264;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803bbba0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dbb08c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dbb09d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18160d08e: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18160d0ac: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x18160d0c4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf2d55c5f03fb72ba;

    // 0x18160d0cd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2828;

    // 0x18160d0e8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2854;

    // 0x18160d188: cmp r13, rax
    *(bytes<0>*)<sym> = t265;

    // 0x18160d18f: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t266;
    *(uint8_t*)0x7fff001fee2d = t266;

    // 0x18160d19d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t267;
    *(uint8_t*)0x7fff001fee0e = t268;
    *(uint8_t*)0x7fff001fee0d = t269;
    *(uint8_t*)0x7fff001fee0c = t270;
    *(uint8_t*)0x7fff001fee0b = t271;
    *(uint8_t*)0x7fff001fee0a = t272;
    *(uint8_t*)0x7fff001fee09 = t273;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x18160d1d2: cmp r14, rax
    *(bytes<0>*)<sym> = t274;

    // 0x18160d1d8: mov r13d, ecx
    *(bytes<0>*)<sym> = t275;

    // 0x18160d1db: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t276;
    *(uint32_t*)0x7fff001feda0 = t275;

    // 0x18160d220: cmp r14, rcx
    *(bytes<0>*)<sym> = t277;

    // 0x18160d239: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t278;
    *(uint32_t*)0x7fff001feda4 = t279;

    // 0x18160d23f: movzx eax, al
    *(bytes<0>*)<sym> = t280;
    *(bytes<0>*)<sym> = t281;

    // 0x18160d242: and eax, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x18160d247: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t283;
    *(uint8_t*)0x7fff001fed76 = t284;
    *(uint8_t*)0x7fff001fed75 = t285;
    *(uint8_t*)0x7fff001fed74 = t286;
    *(uint8_t*)0x7fff001fed73 = t287;
    *(uint8_t*)0x7fff001fed72 = t288;
    *(uint8_t*)0x7fff001fed71 = t289;
    *(uint64_t*)0x7fff001fed70 = v3246;

    // 0x18160d25b: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3268;

    // 0x18160d26c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x18160d27a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t290;
    *(uint8_t*)0x7fff001fedc6 = t291;
    *(uint8_t*)0x7fff001fedc5 = t292;
    *(uint8_t*)0x7fff001fedc4 = t293;
    *(uint8_t*)0x7fff001fedc3 = t294;
    *(uint8_t*)0x7fff001fedc2 = t295;
    *(uint8_t*)0x7fff001fedc1 = t296;
    *(uint64_t*)0x7fff001fedc0 = v3309;

    // 0x18160d285: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t297;
    *(uint8_t*)0x7fff001fedd6 = t298;
    *(uint8_t*)0x7fff001fedd5 = t299;
    *(uint8_t*)0x7fff001fedd4 = t300;
    *(uint8_t*)0x7fff001fedd3 = t301;
    *(uint8_t*)0x7fff001fedd2 = t302;
    *(uint8_t*)0x7fff001fedd1 = t303;
    *(uint64_t*)0x7fff001fedd0 = v3328;

    // 0x18160d29b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t304;
    *(uint8_t*)0x7fff001fecb6 = t305;
    *(uint8_t*)0x7fff001fecb5 = t306;
    *(uint8_t*)0x7fff001fecb4 = t307;
    *(uint8_t*)0x7fff001fecb3 = t308;
    *(uint8_t*)0x7fff001fecb2 = t309;
    *(uint8_t*)0x7fff001fecb1 = t310;
    *(uint64_t*)0x7fff001fecb0 = v3353;

    // 0x18160d2a5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x75;
    *(uint8_t*)0x7fff001fed6e = 0xeb;
    *(uint8_t*)0x7fff001fed6d = 0x34;
    *(uint8_t*)0x7fff001fed6c = 0xea;
    *(uint8_t*)0x7fff001fed6b = 0xb9;
    *(uint8_t*)0x7fff001fed6a = 0xc7;
    *(uint8_t*)0x7fff001fed69 = 0x5b;
    *(uint64_t*)0x7fff001fed68 = v3372;

    // 0x18160d2b0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t311;
    *(uint8_t*)0x7fff001fede6 = t312;
    *(uint8_t*)0x7fff001fede5 = t313;
    *(uint8_t*)0x7fff001fede4 = t314;
    *(uint8_t*)0x7fff001fede3 = t315;
    *(uint8_t*)0x7fff001fede2 = t316;
    *(uint8_t*)0x7fff001fede1 = t317;
    *(uint64_t*)0x7fff001fede0 = v3385;

    // 0x18160d2bb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t318;
    *(uint8_t*)0x7fff001fecfe = t319;
    *(uint8_t*)0x7fff001fecfd = t320;
    *(uint8_t*)0x7fff001fecfc = t321;
    *(uint8_t*)0x7fff001fecfb = t322;
    *(uint8_t*)0x7fff001fecfa = t323;
    *(uint8_t*)0x7fff001fecf9 = t324;
    *(uint64_t*)0x7fff001fecf8 = v3398;

    // 0x18160d2c9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t325;
    *(uint8_t*)0x7fff001fecf6 = t326;
    *(uint8_t*)0x7fff001fecf5 = t327;
    *(uint8_t*)0x7fff001fecf4 = t328;
    *(uint8_t*)0x7fff001fecf3 = t329;
    *(uint8_t*)0x7fff001fecf2 = t330;
    *(uint8_t*)0x7fff001fecf1 = t331;
    *(uint64_t*)0x7fff001fecf0 = v3411;

    // 0x18160d2d7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v3424;

    // 0x18160d2e2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3437;

    // 0x18160d2f0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t339;
    *(uint8_t*)0x7fff001fee1e = t340;
    *(uint8_t*)0x7fff001fee1d = t341;
    *(uint8_t*)0x7fff001fee1c = t342;
    *(uint8_t*)0x7fff001fee1b = t343;
    *(uint8_t*)0x7fff001fee1a = t344;
    *(uint8_t*)0x7fff001fee19 = t345;
    *(uint64_t*)0x7fff001fee18 = v3450;

    // 0x18160d2fb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3463;

    // 0x18160d309: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3476;

    // 0x18160d334: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7d93f0de7f5a79a1;

    // 0x18160d337: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18160d347: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7d93f0de7f5a79a2;

    // 0x18160d3af: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xf5;
    *(uint8_t*)0x7fff001fecee = 0x5c;
    *(uint8_t*)0x7fff001feced = 0x44;
    *(uint8_t*)0x7fff001fecec = 0x4;
    *(uint8_t*)0x7fff001feceb = 0xe8;
    *(uint8_t*)0x7fff001fecea = 0xe5;
    *(uint8_t*)0x7fff001fece9 = 0x46;
    *(uint64_t*)0x7fff001fece8 = v3655;

    // 0x18160d3da: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x4d;
    *(uint8_t*)0x7fff001fecce = 0xa4;
    *(uint8_t*)0x7fff001feccd = 0x29;
    *(uint8_t*)0x7fff001feccc = 0xac;
    *(uint8_t*)0x7fff001feccb = 0x54;
    *(uint8_t*)0x7fff001fecca = 0xfc;
    *(uint8_t*)0x7fff001fecc9 = 0x77;
    *(uint64_t*)0x7fff001fecc8 = v3695;

    // 0x18160d3ee: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v3716;

    // 0x18160d410: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xdf;
    *(uint8_t*)0x7fff001fecd6 = 0x36;
    *(uint8_t*)0x7fff001fecd5 = 0xbf;
    *(uint8_t*)0x7fff001fecd4 = 0x79;
    *(uint8_t*)0x7fff001fecd3 = 0x6f;
    *(uint8_t*)0x7fff001fecd2 = 0x48;
    *(uint8_t*)0x7fff001fecd1 = 0x67;
    *(uint64_t*)0x7fff001fecd0 = v3749;

    // 0x18160d420: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3770;

    // 0x18160d568: movdqu xmmword ptr [rax + r8], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0xdf36bf796f48671a;

    // 0x18160d5d0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6b1697441f7b86a5;

    // 0x18160d5d7: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18160d5e7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6b1697441f7b86a6;

    // 0x18160d5f7: mov word ptr [rcx + r9], ax
    *(uint16_t*)0x7fff001fed50 = 0x793e;

    // 0x18160d61c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4313;

    // 0x18160d69a: mov dword ptr [rcx + r8], eax
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint32_t*)0x7fff001ff070 = 0x0;

    // 0x18160d713: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4639;

    // 0x18160d7b3: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4828;

    // 0x18160d7c2: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3586;

    // 0x18160d7cc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4860;

    // 0x18160d7f3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d0360a200c34d4e;

    // 0x18160d7fd: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4916;

    // 0x18160d842: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3425bea655126ba4;

    // 0x18160d84b: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18160d899: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8c99f5331495f259;

    // 0x18160d8b0: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x18160d8e2: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x4f;
    *(uint8_t*)0x7fff001fed16 = 0x35;
    *(uint8_t*)0x7fff001fed15 = 0x38;
    *(uint8_t*)0x7fff001fed14 = 0x24;
    *(uint8_t*)0x7fff001fed13 = 0x70;
    *(uint8_t*)0x7fff001fed12 = 0xe3;
    *(uint8_t*)0x7fff001fed11 = 0x73;
    *(uint64_t*)0x7fff001fed10 = v5178;

    // 0x18160d905: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5226;

    // 0x18160d988: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5381;

    // 0x18160d9a5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xcb;
    *(uint8_t*)0x7fff001fed3e = 0xd2;
    *(uint8_t*)0x7fff001fed3d = 0x6f;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0xfa;
    *(uint8_t*)0x7fff001fed3a = 0xc0;
    *(uint8_t*)0x7fff001fed39 = 0x39;
    *(uint64_t*)0x7fff001fed38 = v5416;

    // 0x18160d9b1: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18160d9f7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5521;

    // 0x18160da00: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18160da10: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5300;

    // 0x18160da46: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xc2;
    *(uint8_t*)0x7fff001fed46 = 0xe6;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0x92;
    *(uint8_t*)0x7fff001fed43 = 0x28;
    *(uint8_t*)0x7fff001fed42 = 0x50;
    *(uint8_t*)0x7fff001fed41 = 0x89;
    *(uint64_t*)0x7fff001fed40 = v5621;

    // 0x18160da56: mov dword ptr [rbp - 0x7c], edi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x18160da62: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5659;

    // 0x18160da98: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xd;
    *(uint8_t*)0x7fff001fed2e = 0xc5;
    *(uint8_t*)0x7fff001fed2d = 0xec;
    *(uint8_t*)0x7fff001fed2c = 0x72;
    *(uint8_t*)0x7fff001fed2b = 0x5f;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xca;
    *(uint64_t*)0x7fff001fed28 = v5730;

    // 0x18160daa5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t346;
    *(uint8_t*)0x7fff001fed4e = t347;
    *(uint8_t*)0x7fff001fed4d = t348;
    *(uint8_t*)0x7fff001fed4c = t349;
    *(uint8_t*)0x7fff001fed4b = t350;
    *(uint8_t*)0x7fff001fed4a = t351;
    *(uint8_t*)0x7fff001fed49 = t352;
    *(uint64_t*)0x7fff001fed48 = v5398;

    // 0x18160db30: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xc2;
    *(uint8_t*)0x7fff001fed96 = 0x62;
    *(uint8_t*)0x7fff001fed95 = 0x25;
    *(uint8_t*)0x7fff001fed94 = 0xd3;
    *(uint8_t*)0x7fff001fed93 = 0x79;
    *(uint8_t*)0x7fff001fed92 = 0x87;
    *(uint8_t*)0x7fff001fed91 = 0x7d;
    *(uint64_t*)0x7fff001fed90 = v2809;

    // 0x18160db4a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5946;

    // 0x18160db62: cmp r15, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x18160db69: mov r15d, r9d
    *(bytes<0>*)<sym> = t354;

    // 0x18160db6c: mov dword ptr [rbp - 0x74], r9d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t355;
    *(uint32_t*)0x7fff001fedbc = t354;

    // 0x18160dbb2: cmp r14, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x18160dbbc: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6083;

    // 0x18160dbf7: mov qword ptr [r8 + rcx], r10
    *(uint8_t*)0x7fff001fed57 = 0x1a;
    *(uint8_t*)0x7fff001fed56 = 0xa6;
    *(uint8_t*)0x7fff001fed55 = 0xe9;
    *(uint8_t*)0x7fff001fed54 = 0x6a;
    *(uint8_t*)0x7fff001fed53 = 0xbd;
    *(uint8_t*)0x7fff001fed52 = 0x3c;
    *(uint8_t*)0x7fff001fed51 = 0x25;
    *(uint64_t*)0x7fff001fed50 = v6140;

    // 0x18160dc0f: cmp r15, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x18160dc1c: mov dword ptr [rbp - 0x40], r10d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t358;

    // 0x18160dc20: mov ecx, r12d
    *(bytes<0>*)<sym> = t359;

    // 0x18160dc23: and ecx, r10d
    *(bytes<0>*)<sym> = t360;

    // 0x18160dc98: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6212;

    // 0x18160dca3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t361;
    *(uint8_t*)0x7fff001fee1e = t362;
    *(uint8_t*)0x7fff001fee1d = t363;
    *(uint8_t*)0x7fff001fee1c = t364;
    *(uint8_t*)0x7fff001fee1b = t365;
    *(uint8_t*)0x7fff001fee1a = t366;
    *(uint8_t*)0x7fff001fee19 = t367;
    *(uint64_t*)0x7fff001fee18 = v6373;

    // 0x18160dd08: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6430;

    // 0x18160dd13: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6505;

    // 0x18160dd35: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6544;

    // 0x18160dd3c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6563;

    // 0x18160dde3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6765;

    // 0x18160de45: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t368;
    *(uint8_t*)0x7fff001fedde = t369;
    *(uint8_t*)0x7fff001feddd = t370;
    *(uint8_t*)0x7fff001feddc = t371;
    *(uint8_t*)0x7fff001feddb = t372;
    *(uint8_t*)0x7fff001fedda = t373;
    *(uint8_t*)0x7fff001fedd9 = t374;
    *(uint64_t*)0x7fff001fedd8 = v6868;

    // 0x18160de79: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6965;

    // 0x18160de9b: cmp r15, r11
    *(bytes<0>*)<sym> = v6782;

    // 0x18160dea2: cmp rdx, r11
    *(bytes<0>*)<sym> = v6845;

    // 0x18160deb0: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t375;
    *(uint8_t*)0x7fff001fee46 = t376;
    *(uint8_t*)0x7fff001fee45 = t377;
    *(uint8_t*)0x7fff001fee44 = t378;
    *(uint8_t*)0x7fff001fee43 = t379;
    *(uint8_t*)0x7fff001fee42 = t380;
    *(uint8_t*)0x7fff001fee41 = t381;
    *(uint64_t*)0x7fff001fee40 = v7051;

    // 0x18160deb7: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7064;

    // 0x18160debf: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7077;

    // 0x18160ded5: cmp rbx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v6983;

    // 0x18160ded9: adc r12d, 0
    *(bytes<0>*)<sym> = t382;

    // 0x18160dee1: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7145;

    // 0x18160deec: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t383;

    // 0x18160deef: and eax, r14d
    *(bytes<0>*)<sym> = t384;

    // 0x18160def2: cmp r9, rbx
    *(bytes<0>*)<sym> = t385;

    // 0x18160def5: adc r12d, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x18160df08: cmp r9, r10
    *(bytes<0>*)<sym> = t387;

    // 0x18160df0b: sbb r12d, eax
    *(bytes<0>*)<sym> = t388;

    // 0x18160df0e: mov qword ptr [r15 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v6698;

    // 0x18160df5e: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v7319;

    // 0x18160df97: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t279;

    // 0x18160dfa0: movzx eax, al
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x18160dfa3: mov edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t275;

    // 0x18160dfa9: and edx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x18160dfd1: or edx, eax
    *(bytes<0>*)<sym> = t406;

    // 0x18160e009: mov esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t358;

    // 0x18160e015: and ecx, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t407;

    // 0x18160e053: mov qword ptr [r15 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = t408;
    *(uint8_t*)0x7fff001fefc6 = t409;
    *(uint8_t*)0x7fff001fefc5 = t410;
    *(uint8_t*)0x7fff001fefc4 = t411;
    *(uint8_t*)0x7fff001fefc3 = t412;
    *(uint8_t*)0x7fff001fefc2 = t413;
    *(uint8_t*)0x7fff001fefc1 = t414;
    *(uint64_t*)0x7fff001fefc0 = v7611;

    // 0x18160e05a: mov qword ptr [r15 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t415;
    *(uint8_t*)0x7fff001fefce = t416;
    *(uint8_t*)0x7fff001fefcd = t417;
    *(uint8_t*)0x7fff001fefcc = t418;
    *(uint8_t*)0x7fff001fefcb = t419;
    *(uint8_t*)0x7fff001fefca = t420;
    *(uint8_t*)0x7fff001fefc9 = t421;
    *(uint64_t*)0x7fff001fefc8 = v7619;

    // 0x18160e0f2: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd7;
    *(uint8_t*)0x7fff001fefde = 0xf;
    *(uint8_t*)0x7fff001fefdd = 0xbc;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0xef;
    *(uint8_t*)0x7fff001fefda = 0x7c;
    *(uint8_t*)0x7fff001fefd9 = 0xc0;
    *(uint64_t*)0x7fff001fefd8 = v7779;

    // 0x18160e10d: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x76;
    *(uint8_t*)0x7fff001fefe6 = 0x8e;
    *(uint8_t*)0x7fff001fefe5 = 0x1f;
    *(uint8_t*)0x7fff001fefe4 = 0xf7;
    *(uint8_t*)0x7fff001fefe3 = 0x96;
    *(uint8_t*)0x7fff001fefe2 = 0xaa;
    *(uint8_t*)0x7fff001fefe1 = 0x17;
    *(uint64_t*)0x7fff001fefe0 = v7808;

    // 0x1803fa3c6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1803fa3cb;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t422;

    // 0x1803fa3d3: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1803fa3d5;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;
```
