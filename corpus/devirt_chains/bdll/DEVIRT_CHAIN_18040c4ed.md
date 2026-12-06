# Devirtualized pseudocode — chain bdll_18040c4ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040c4ed` |
| seed | `0x860aae8a04ff3a42` |
| insns_emulated | `982` |
| expected_insns | `832` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 875 |
| raw mem_writes | 1131 |
| stmts after lifting | 2006 |
| constant-only writes before fold | 1142 |
| constant-only writes after fold  | 1142 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x0
   r13 = 0xbd881e6c10bc282c
   rsp = 0x7fff001fef00
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3008 ^ v3006)
    t2 = (v3010 * v3006)
    t3 = (v3021 >> 0x3c)
    t4 = (v3030 >> 0x20)
    t5 = (v3032 >> (zext<64>(extract<7:0>(v3023)) & 0x3f))
    t6 = (v3039 ^ v3017)
    t7 = (v3052 * v3006)
    t8 = (v3065 ^ v3063)
    t9 = (v3067 * v3063)
   t10 = (v3078 >> 0x3c)
   t11 = (v3087 >> 0x20)
   t12 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t13 = (v3096 ^ v3074)
   t14 = (v3103 * v3063)
   t15 = (v3110 ^ v3059)
   t16 = (v3121 + v3114)
   t17 = (v3133 ^ v3131)
   t18 = (v3135 * v3131)
   t19 = (v3146 >> 0x3c)
   t20 = (v3155 >> 0x20)
   t21 = (v3157 >> (zext<64>(extract<7:0>(v3148)) & 0x3f))
   t22 = (v3164 ^ v3142)
   t23 = (v3171 * v3131)
   t24 = (v3178 ^ v3059)
   t25 = (v3191 ^ v3189)
   t26 = (v3193 * v3189)
   t27 = (v3204 >> 0x3c)
   t28 = (v3213 >> 0x20)
   t29 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t30 = (v3229 ^ v3182)
   t31 = (v3222 ^ v3200)
   t32 = (v3238 * v3189)
   t33 = (v3245 ^ v3059)
   t34 = (v3256 ^ v3249)
   t35 = (v3258 | v3231)
   t36 = concat(0x0, ((v3277 == 1) ? 0x1 : 0x0))
   t37 = (v2805 ^ v3281)
   t38 = (v3283 * v3281)
   t39 = (v3294 >> 0x3c)
   t40 = (v3303 >> 0x20)
   t41 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t42 = (v3312 ^ v3290)
   t43 = (v3319 * v3281)
   t44 = (v3326 ^ v3059)
   t45 = concat(0x0, ((v3345 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3364)
   t47 = (v3365 * v3123)
   t48 = (v3517 - v3454)
   t49 = (v3486 + v3454)
   t50 = (v3533 + v3513)
   t51 = (v3541 + v3549)
   t52 = (v3469 + v3389)
   t53 = (v3775 & v3773)
   t54 = zext<?>(v3869)
   t55 = zext<?>(v3872)
   t56 = zext<?>(v3891)
   t57 = (v4627 - v4629)
   t58 = (v4907 - v4629)
   t59 = (v4933 - v4639)
   t60 = (v4947 ^ v4943)
   t61 = (v4949 * v4943)
   t62 = (v4960 >> 0x3c)
   t63 = (v4969 >> 0x20)
   t64 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t65 = (v4985 + v4935)
   t66 = (v4978 ^ v4956)
   t67 = (v4995 * v4943)
   t68 = (v5008 ^ v5006)
   t69 = (v5010 * v5006)
   t70 = (v5021 >> 0x3c)
   t71 = (v5030 >> 0x20)
   t72 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t73 = (v5039 ^ v5017)
   t74 = (v5046 * v5006)
   t75 = (v5002 ^ v5053)
   t76 = (v5064 ^ v5057)
   t77 = (v5075 ^ v5073)
   t78 = (v5077 * v5073)
   t79 = (v5088 >> 0x3c)
   t80 = (v5097 >> 0x20)
   t81 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t82 = (v5106 ^ v5084)
   t83 = (v5113 * v5073)
   t84 = (v5120 ^ v5053)
   t85 = (v5133 ^ v5131)
   t86 = (v5135 * v5131)
   t87 = (v5146 >> 0x3c)
   t88 = (v5155 >> 0x20)
   t89 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t90 = (v5171 ^ v5124)
   t91 = (v5173 | v5066)
   t92 = (v5164 ^ v5142)
   t93 = (v5187 * v5131)
   t94 = (v5194 ^ v5053)
   t95 = (v5205 ^ v5198)
   t96 = (v4629 + v4639)
   t97 = (v5254 - v5246)
   t98 = (v5207 | v5180)
   t99 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5294)
  t101 = (v5317 ^ v5315)
  t102 = (v5319 * v5315)
  t103 = (v5330 >> 0x3c)
  t104 = (v5339 >> 0x20)
  t105 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
  t106 = (v5348 ^ v5326)
  t107 = (v5355 * v5315)
  t108 = (v5362 ^ v5053)
  t109 = (v5366 - v5264)
  t110 = (v5373 - v5279)
  t111 = (v5402 + v5394)
  t112 = (v5404 * v5302)
  t113 = (v5279 + v5412)
  t114 = (v5501 + v5381)
  t115 = (v5522 - v5514)
  t116 = (v5887 - v5264)
  t117 = (v5889 - v5279)
  t118 = (v5897 - v5412)
  t119 = (v5905 - v5690)
  t120 = (v5921 + v5913)
  t121 = (v4639 + v3693)
  t122 = (v5939 + v5501)
  t123 = (v5947 + v5690)
  t124 = (v5963 + v5955)
  t125 = (v6030 | v6037)
  t126 = (v6039 | v6021)
  t127 = (v6053 * v6013)
  t128 = (v6107 - v6100)
  t129 = (v6117 + v6109)
  t130 = zext<?>(v6182)
  t131 = (v6190 - v6183)
  t132 = (v6192 * v6156)
  t133 = (v6149 - v6183)
  t134 = (v6215 - v6200)
  t135 = (v6231 + v6223)
  t136 = (v6276 >> 0xb)
  t137 = (v6285 - v6278)
  t138 = (v6287 * v6156)
  t139 = (v6180 - v6278)
  t140 = (v6299 - v6295)
  t141 = (v6021 | v6156)
  t142 = (v6323 * v6119)
  t143 = (v6336 + v6330)
  t144 = (v6315 + v6295)
  t145 = (v6365 + v6278)
  t146 = (v6392 + v6183)
  t147 = (v6319 + v6394)
  t148 = (v6578 - v6580)
  t149 = (v6594 - v6590)
  t150 = (v6604 + v6596)
  t151 = (v5880 - v6580)
  t152 = (v6614 - v6590)
  t153 = (v6636 - v6634)
  t154 = (v6652 + v6644)
  t155 = (v6662 + v6634)
  t156 = (v6664 + v6590)
  t157 = (v6688 + v6680)
  t158 = (v6730 | v5266)
  t159 = (v6761 * v6732)
  t160 = (v6755 - v6769)
  t161 = (v6781 + v6773)
  t162 = (v6773 - v6791)
  t163 = (v6805 + v6803)
  t164 = (v6819 + v6769)
  t165 = (v6827 + v6791)
  t166 = (v6851 + v6843)
  t167 = (v6853 + v5988)
  t168 = (v7085 * v7083)
  t169 = (v7091 >> 0x20)
  t170 = (v7100 >> 0x3c)
  t171 = (v7093 >> (zext<64>(extract<7:0>(v7102)) & 0x3f))
  t172 = (v7109 ^ v7087)
  t173 = (v7120 * v7083)
  t174 = (v7127 ^ v7077)
  t175 = (v7164 * v7131)
  t176 = -(v7166)
  t177 = (v7182 * v7131)
  t178 = -(v7184)
  t179 = (v7081 * v7131)
  t180 = -(v7217)
  t181 = (v7229 * v7131)
  t182 = (v7235 ^ v7077)
  t183 = (v7237 ^ v7231)
  t184 = (v7116 * v7131)
  t185 = (v7255 - v7251)
  t186 = (v7332 * v7330)
  t187 = (v7338 >> 0x20)
  t188 = (v7347 >> 0x3c)
  t189 = (v7340 >> (zext<64>(extract<7:0>(v7349)) & 0x3f))
  t190 = (v7356 ^ v7334)
  t191 = (v7363 * v7330)
  t192 = (v7370 ^ v7276)
  t193 = (v7381 * v7374)
  t194 = (v7387 ^ v7383)
  t195 = (v7396 * v7374)
  t196 = (v7402 ^ v7398)
  t197 = (v7411 * v7374)
  t198 = (v7417 ^ v7413)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2247)
  t256 = extract<55:48>(v2247)
  t257 = extract<47:40>(v2247)
  t258 = extract<39:32>(v2247)
  t259 = extract<31:24>(v2247)
  t260 = extract<23:16>(v2247)
  t261 = extract<15:8>(v2247)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = (v3330 - v3337)
  t284 = extract<63:56>(v3347)
  t285 = extract<55:48>(v3347)
  t286 = extract<47:40>(v3347)
  t287 = extract<39:32>(v3347)
  t288 = extract<31:24>(v3347)
  t289 = extract<23:16>(v3347)
  t290 = extract<15:8>(v3347)
  t291 = (extract<31:0>(v3362) & extract<31:0>(v3279))
  t292 = extract<63:56>(v3372)
  t293 = extract<55:48>(v3372)
  t294 = extract<47:40>(v3372)
  t295 = extract<39:32>(v3372)
  t296 = extract<31:24>(v3372)
  t297 = extract<23:16>(v3372)
  t298 = extract<15:8>(v3372)
  t299 = extract<63:56>(v3385)
  t300 = extract<55:48>(v3385)
  t301 = extract<47:40>(v3385)
  t302 = extract<39:32>(v3385)
  t303 = extract<31:24>(v3385)
  t304 = extract<23:16>(v3385)
  t305 = extract<15:8>(v3385)
  t306 = extract<63:56>(v3415)
  t307 = extract<55:48>(v3415)
  t308 = extract<47:40>(v3415)
  t309 = extract<39:32>(v3415)
  t310 = extract<31:24>(v3415)
  t311 = extract<23:16>(v3415)
  t312 = extract<15:8>(v3415)
  t313 = extract<63:56>(v3428)
  t314 = extract<55:48>(v3428)
  t315 = extract<47:40>(v3428)
  t316 = extract<39:32>(v3428)
  t317 = extract<31:24>(v3428)
  t318 = extract<23:16>(v3428)
  t319 = extract<15:8>(v3428)
  t320 = extract<63:56>(v3553)
  t321 = extract<55:48>(v3553)
  t322 = extract<47:40>(v3553)
  t323 = extract<39:32>(v3553)
  t324 = extract<31:24>(v3553)
  t325 = extract<23:16>(v3553)
  t326 = extract<15:8>(v3553)
  t327 = extract<63:56>(v3693)
  t328 = extract<55:48>(v3693)
  t329 = extract<47:40>(v3693)
  t330 = extract<39:32>(v3693)
  t331 = extract<31:24>(v3693)
  t332 = extract<23:16>(v3693)
  t333 = extract<15:8>(v3693)
  t334 = extract<63:56>(v3454)
  t335 = extract<55:48>(v3454)
  t336 = extract<47:40>(v3454)
  t337 = extract<39:32>(v3454)
  t338 = extract<31:24>(v3454)
  t339 = extract<23:16>(v3454)
  t340 = extract<15:8>(v3454)
  t341 = extract<31:0>(v3454)
  t342 = (v3869 >> 0x12)
  t343 = extract<63:56>(v4914)
  t344 = extract<55:48>(v4914)
  t345 = extract<47:40>(v4914)
  t346 = extract<39:32>(v4914)
  t347 = extract<31:24>(v4914)
  t348 = extract<23:16>(v4914)
  t349 = extract<15:8>(v4914)
  t350 = (extract<31:0>(v5292) & 0x1)
  t351 = extract<63:56>(v5295)
  t352 = extract<55:48>(v5295)
  t353 = extract<47:40>(v5295)
  t354 = extract<39:32>(v5295)
  t355 = extract<31:24>(v5294)
  t356 = extract<23:16>(v5294)
  t357 = extract<15:8>(v5294)
  t358 = extract<63:56>(v5264)
  t359 = extract<55:48>(v5264)
  t360 = extract<47:40>(v5264)
  t361 = extract<39:32>(v5264)
  t362 = extract<31:24>(v5264)
  t363 = extract<23:16>(v5264)
  t364 = extract<15:8>(v5264)
  t365 = extract<63:56>(v5501)
  t366 = extract<55:48>(v5501)
  t367 = extract<47:40>(v5501)
  t368 = extract<39:32>(v5501)
  t369 = extract<31:24>(v5501)
  t370 = extract<23:16>(v5501)
  t371 = extract<15:8>(v5501)
  t372 = extract<63:56>(v5988)
  t373 = extract<55:48>(v5988)
  t374 = extract<47:40>(v5988)
  t375 = extract<39:32>(v5988)
  t376 = extract<31:24>(v5988)
  t377 = extract<23:16>(v5988)
  t378 = extract<15:8>(v5988)
  t379 = extract<63:56>(v5996)
  t380 = extract<55:48>(v5996)
  t381 = extract<47:40>(v5996)
  t382 = extract<39:32>(v5996)
  t383 = extract<31:24>(v5996)
  t384 = extract<23:16>(v5996)
  t385 = extract<15:8>(v5996)
  t386 = extract<63:56>(v6064)
  t387 = extract<55:48>(v6064)
  t388 = extract<47:40>(v6064)
  t389 = extract<39:32>(v6064)
  t390 = extract<31:24>(v6064)
  t391 = extract<23:16>(v6064)
  t392 = extract<15:8>(v6064)
  t393 = (0x2e0ec82f & extract<31:0>(v6180))
  t394 = extract<63:56>(v6200)
  t395 = extract<55:48>(v6200)
  t396 = extract<47:40>(v6200)
  t397 = extract<39:32>(v6200)
  t398 = extract<31:24>(v6200)
  t399 = extract<23:16>(v6200)
  t400 = extract<15:8>(v6200)
  t401 = extract<63:56>(v6344)
  t402 = extract<55:48>(v6344)
  t403 = extract<47:40>(v6344)
  t404 = extract<39:32>(v6344)
  t405 = extract<31:24>(v6344)
  t406 = extract<23:16>(v6344)
  t407 = extract<15:8>(v6344)
  t408 = extract<63:56>(v6373)
  t409 = extract<55:48>(v6373)
  t410 = extract<47:40>(v6373)
  t411 = extract<39:32>(v6373)
  t412 = extract<31:24>(v6373)
  t413 = extract<23:16>(v6373)
  t414 = extract<15:8>(v6373)
  t415 = extract<63:56>(v6402)
  t416 = extract<55:48>(v6402)
  t417 = extract<47:40>(v6402)
  t418 = extract<39:32>(v6402)
  t419 = extract<31:24>(v6402)
  t420 = extract<23:16>(v6402)
  t421 = extract<15:8>(v6402)
  t422 = extract<63:56>(v6702)
  t423 = extract<55:48>(v6702)
  t424 = extract<47:40>(v6702)
  t425 = extract<39:32>(v6702)
  t426 = extract<31:24>(v6702)
  t427 = extract<23:16>(v6702)
  t428 = extract<15:8>(v6702)
  t429 = extract<63:56>(v6917)
  t430 = extract<55:48>(v6917)
  t431 = extract<47:40>(v6917)
  t432 = extract<39:32>(v6917)
  t433 = extract<31:24>(v6917)
  t434 = extract<23:16>(v6917)
  t435 = extract<15:8>(v6917)
  t436 = extract<63:56>(v6921)
  t437 = extract<55:48>(v6921)
  t438 = extract<47:40>(v6921)
  t439 = extract<39:32>(v6921)
  t440 = extract<31:24>(v6921)
  t441 = extract<23:16>(v6921)
  t442 = extract<15:8>(v6921)
  t443 = extract<63:56>(v6941)
  t444 = extract<55:48>(v6941)
  t445 = extract<47:40>(v6941)
  t446 = extract<39:32>(v6941)
  t447 = extract<31:24>(v6941)
  t448 = extract<23:16>(v6941)
  t449 = extract<15:8>(v6941)
  t450 = extract<63:56>(v6937)
  t451 = extract<55:48>(v6937)
  t452 = extract<47:40>(v6937)
  t453 = extract<39:32>(v6937)
  t454 = extract<31:24>(v6937)
  t455 = extract<23:16>(v6937)
  t456 = extract<15:8>(v6937)
  t457 = extract<63:56>(v6895)
  t458 = extract<55:48>(v6895)
  t459 = extract<47:40>(v6895)
  t460 = extract<39:32>(v6895)
  t461 = extract<31:24>(v6895)
  t462 = extract<23:16>(v6895)
  t463 = extract<15:8>(v6895)
  t464 = extract<63:56>(v6951)
  t465 = extract<55:48>(v6951)
  t466 = extract<47:40>(v6951)
  t467 = extract<39:32>(v6951)
  t468 = extract<31:24>(v6951)
  t469 = extract<23:16>(v6951)
  t470 = extract<15:8>(v6951)
  t471 = extract<63:56>(v6929)
  t472 = extract<55:48>(v6929)
  t473 = extract<47:40>(v6929)
  t474 = extract<39:32>(v6929)
  t475 = extract<31:24>(v6929)
  t476 = extract<23:16>(v6929)
  t477 = extract<15:8>(v6929)
  t478 = extract<63:56>(v7079)
  t479 = extract<55:48>(v7079)
  t480 = extract<47:40>(v7079)
  t481 = extract<39:32>(v7079)
  t482 = extract<31:24>(v7079)
  t483 = extract<23:16>(v7079)
  t484 = extract<15:8>(v7079)
  t485 = extract<63:56>(v7200)
  t486 = extract<55:48>(v7200)
  t487 = extract<47:40>(v7200)
  t488 = extract<39:32>(v7200)
  t489 = extract<31:24>(v7200)
  t490 = extract<23:16>(v7200)
  t491 = extract<15:8>(v7200)
  t492 = extract<63:56>(v7251)
  t493 = extract<55:48>(v7251)
  t494 = extract<47:40>(v7251)
  t495 = extract<39:32>(v7251)
  t496 = extract<31:24>(v7251)
  t497 = extract<23:16>(v7251)
  t498 = extract<15:8>(v7251)
  t499 = extract<63:56>(v7244)
  t500 = extract<55:48>(v7244)
  t501 = extract<47:40>(v7244)
  t502 = extract<39:32>(v7244)
  t503 = extract<31:24>(v7244)
  t504 = extract<23:16>(v7244)
  t505 = extract<15:8>(v7244)
  t506 = extract<63:56>(v7077)
  t507 = extract<55:48>(v7077)
  t508 = extract<47:40>(v7077)
  t509 = extract<39:32>(v7077)
  t510 = extract<31:24>(v7077)
  t511 = extract<23:16>(v7077)
  t512 = extract<15:8>(v7077)
  t513 = (v7404 & v7389)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a1d5a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f5f829: mov rbp, rsp
    rbp = v2783;

    // 0x180f5f833: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180f5f83b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x180f5f847: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180f5f859: mov rcx, rdi
    rcx = v2807;

    // 0x180f5f866: mov rax, rdi
    rax = v2807;

    // 0x180f5f8a5: mov rdi, rdx
    rdi = v2928;

    // 0x180f5f8d1: mov r13, rdi
    r13 = v2930;

    // 0x180f5f8df: mov r8, rdi
    r8 = v2994;

    // 0x180f5f8ef: mov r11, rsi
    r11 = v2805;

    // 0x180f5f8f2: xor r11, r10
    r11 = t1;

    // 0x180f5f8f5: imul r11, r10
    r11 = t2;

    // 0x180f5f8f9: mov rcx, r11
    rcx = v3017;

    // 0x180f5f8fc: shr rcx, 0x3c
    rcx = t3;

    // 0x180f5f900: mov r9, r11
    r9 = v3017;

    // 0x180f5f903: shr r9, 0x20
    r9 = t4;

    // 0x180f5f907: shr r9, cl
    r9 = t5;

    // 0x180f5f90d: imul r8, rcx
    r8 = v2998;

    // 0x180f5f911: xor r9, r11
    r9 = t6;

    // 0x180f5f914: imul r9, r10
    r9 = t7;

    // 0x180f5f922: mov r10, rsi
    r10 = v2805;

    // 0x180f5f925: xor r10, rdx
    r10 = t8;

    // 0x180f5f928: imul r10, rdx
    r10 = t9;

    // 0x180f5f92c: mov rcx, r10
    rcx = v3074;

    // 0x180f5f92f: shr rcx, 0x3c
    rcx = t10;

    // 0x180f5f933: mov r11, r10
    r11 = v3074;

    // 0x180f5f936: shr r11, 0x20
    r11 = t11;

    // 0x180f5f93a: shr r11, cl
    r11 = t12;

    // 0x180f5f93d: xor r11, r10
    r11 = t13;

    // 0x180f5f940: imul r11, rdx
    r11 = t14;

    // 0x180f5f944: xor r11, r9
    r11 = t15;

    // 0x180f5f951: add r10, r11
    r10 = t16;

    // 0x180f5f95e: mov rbx, rsi
    rbx = v2805;

    // 0x180f5f961: xor rbx, r11
    rbx = t17;

    // 0x180f5f964: imul rbx, r11
    rbx = t18;

    // 0x180f5f968: mov rcx, rbx
    rcx = v3142;

    // 0x180f5f96b: shr rcx, 0x3c
    rcx = t19;

    // 0x180f5f96f: mov rdx, rbx
    rdx = v3142;

    // 0x180f5f972: shr rdx, 0x20
    rdx = t20;

    // 0x180f5f976: shr rdx, cl
    rdx = t21;

    // 0x180f5f979: xor rdx, rbx
    rdx = t22;

    // 0x180f5f97c: imul rdx, r11
    rdx = t23;

    // 0x180f5f980: xor rdx, r9
    rdx = t24;

    // 0x180f5f98d: mov rbx, rsi
    rbx = v2805;

    // 0x180f5f990: xor rbx, r11
    rbx = t25;

    // 0x180f5f993: imul rbx, r11
    rbx = t26;

    // 0x180f5f997: mov rcx, rbx
    rcx = v3200;

    // 0x180f5f99a: shr rcx, 0x3c
    rcx = t27;

    // 0x180f5f99e: mov r14, rbx
    r14 = v3200;

    // 0x180f5f9a1: shr r14, 0x20
    r14 = t28;

    // 0x180f5f9a5: shr r14, cl
    r14 = t29;

    // 0x180f5f9b2: xor rcx, rdx
    rcx = t30;

    // 0x180f5f9b5: xor r14, rbx
    r14 = t31;

    // 0x180f5f9b8: imul r14, r11
    r14 = t32;

    // 0x180f5f9bc: xor r14, r9
    r14 = t33;

    // 0x180f5f9c9: xor r11, r14
    r11 = t34;

    // 0x180f5f9ce: or r11, rcx
    r11 = t35;

    // 0x180f5f9d1: sete dl
    rdx = t36;

    // 0x180f5f9de: xor rsi, r11
    rsi = t37;

    // 0x180f5f9e1: imul rsi, r11
    rsi = t38;

    // 0x180f5f9e5: mov rcx, rsi
    rcx = v3290;

    // 0x180f5f9e8: shr rcx, 0x3c
    rcx = t39;

    // 0x180f5f9ec: mov rbx, rsi
    rbx = v3290;

    // 0x180f5f9ef: shr rbx, 0x20
    rbx = t40;

    // 0x180f5f9f3: shr rbx, cl
    rbx = t41;

    // 0x180f5f9f6: xor rbx, rsi
    rbx = t42;

    // 0x180f5f9f9: imul rbx, r11
    rbx = t43;

    // 0x180f5f9fd: xor rbx, r9
    rbx = t44;

    // 0x180f5fa0d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180f5fa1b: sete cl
    rcx = t45;

    // 0x180f5fa1e: and ecx, edx
    rcx = t46;

    // 0x180f5fa20: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180f5fa2c: imul rcx, r10
    rcx = t47;

    // 0x180f5fa30: mov rbx, rcx
    rbx = v3385;

    // 0x180f5fa37: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180f5fa43: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f5fa4f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f5fa5b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180f5fa6a: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180f5fa72: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f5fa7e: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x180f5faa4: mov rcx, rax
    rcx = v3495;

    // 0x180f5faaa: imul rcx, qword ptr [rbp - 8]
    rcx = v3503;

    // 0x180f5fab2: sub rax, r11
    rax = t48;

    // 0x180f5fab5: add rsi, r11
    rsi = t49;

    // 0x180f5fab8: add rsi, rcx
    rsi = t50;

    // 0x180f5fabb: imul rax, r13
    rax = v3525;

    // 0x180f5fabf: add rsi, rax
    rsi = t51;

    // 0x180f5fac2: mov rdx, rsi
    rdx = v3553;

    // 0x180f5faf5: add rax, rcx
    rax = v3611;

    // 0x180f5fb27: add r10, rbx
    r10 = t52;

    // 0x180f5fb5d: mov r10, rdx
    r10 = v3732;

    // 0x180f5fb6a: mov rdi, r11
    rdi = v3454;

    // 0x180f5fb6d: and rdi, rdx
    rdi = t53;

    // 0x180f5fba0: mov esi, r11d
    rsi = t54;

    // 0x180f5fba3: shr esi, 0x12
    rsi = t55;

    // 0x180f5fbae: mov ecx, r11d
    rcx = t56;

    // 0x180f5fbb5: add r8, rsi
    r8 = v3880;

    // 0x180f5fbbc: add r8, rdx
    r8 = v3854;

    // 0x180f5fbc6: mov rdi, r10
    rdi = v3756;

    // 0x180f5fc49: mov rax, rdi
    rax = v3934;

    // 0x180f5fc89: mov r12, qword ptr [rbp - 0x20]
    r12 = v3629;

    // 0x180f5fcf2: mov r13, qword ptr [rbp - 0x28]
    r13 = v3712;

    // 0x180f5fd0e: mov r9, qword ptr [rbp - 0x78]
    r9 = v2807;

    // 0x180f5fd12: mov rdx, r9
    rdx = v4482;

    // 0x180f5fd1c: mov rcx, rdx
    rcx = v4493;

    // 0x180f5fd23: mov rsi, rdx
    rsi = v4493;

    // 0x180f5fd37: mov r8, r9
    r8 = v4482;

    // 0x180f5fd3a: mov r10, r9
    r10 = v4482;

    // 0x180f5fd44: mov rcx, r8
    rcx = v4535;

    // 0x180f5fd4b: mov r9, r8
    r9 = v4535;

    // 0x180f5fd63: mov rcx, qword ptr [rbp - 8]
    rcx = v2949;

    // 0x180f5fd6f: mov r15, qword ptr [rbp - 0x60]
    r15 = v2820;

    // 0x180f5fd78: mov rbx, rcx
    rbx = v4586;

    // 0x180f5fd89: mov r14, qword ptr [rbp - 0x68]
    r14 = v3385;

    // 0x180f5fd8d: sub r11, r14
    r11 = t57;

    // 0x180f5fd90: imul r11, rax
    r11 = v4631;

    // 0x180f5fdb3: mov r8, r10
    r8 = v4526;

    // 0x180f5fdbd: mov rcx, r8
    rcx = v4680;

    // 0x180f5fdc4: mov r9, r8
    r9 = v4680;

    // 0x180f5fdf6: mov r9, r10
    r9 = v4526;

    // 0x180f5fdf9: mov rbx, r10
    rbx = v4526;

    // 0x180f5fe03: mov rcx, r9
    rcx = v4766;

    // 0x180f5fe0a: mov r10, r9
    r10 = v4766;

    // 0x180f5fe35: mov r10, rcx
    r10 = v4827;

    // 0x180f5fe42: mov r8, rbx
    r8 = v4757;

    // 0x180f5fe4c: mov rcx, r8
    rcx = v4847;

    // 0x180f5fe53: mov r9, r8
    r9 = v4847;

    // 0x180f5fe60: mov rbx, r10
    rbx = v4876;

    // 0x180f5fe71: sub r9, r14
    r9 = t58;

    // 0x180f5fe78: mov rax, r9
    rax = v4914;

    // 0x180f5fe7b: sub rax, r11
    rax = t59;

    // 0x180f5fe88: mov r12, qword ptr [rbp - 0x70]
    r12 = v3347;

    // 0x180f5fe8c: mov r8, r12
    r8 = v4945;

    // 0x180f5fe8f: xor r8, rdx
    r8 = t60;

    // 0x180f5fe92: imul r8, rdx
    r8 = t61;

    // 0x180f5fe96: mov rcx, r8
    rcx = v4956;

    // 0x180f5fe99: shr rcx, 0x3c
    rcx = t62;

    // 0x180f5fe9d: mov rsi, r8
    rsi = v4956;

    // 0x180f5fea0: shr rsi, 0x20
    rsi = t63;

    // 0x180f5fea4: shr rsi, cl
    rsi = t64;

    // 0x180f5feb1: add rdi, rax
    rdi = t65;

    // 0x180f5feb4: xor rsi, r8
    rsi = t66;

    // 0x180f5feb7: imul rsi, rdx
    rsi = t67;

    // 0x180f5fec5: mov r8, r12
    r8 = v4945;

    // 0x180f5fec8: xor r8, rax
    r8 = t68;

    // 0x180f5fecb: imul r8, rax
    r8 = t69;

    // 0x180f5fecf: mov rcx, r8
    rcx = v5017;

    // 0x180f5fed2: shr rcx, 0x3c
    rcx = t70;

    // 0x180f5fed6: mov rdx, r8
    rdx = v5017;

    // 0x180f5fed9: shr rdx, 0x20
    rdx = t71;

    // 0x180f5fedd: shr rdx, cl
    rdx = t72;

    // 0x180f5fee0: xor rdx, r8
    rdx = t73;

    // 0x180f5fee3: imul rdx, rax
    rdx = t74;

    // 0x180f5fee7: xor rsi, rdx
    rsi = t75;

    // 0x180f5fef4: xor rax, rsi
    rax = t76;

    // 0x180f5ff01: mov r9, r12
    r9 = v4945;

    // 0x180f5ff04: xor r9, r8
    r9 = t77;

    // 0x180f5ff07: imul r9, r8
    r9 = t78;

    // 0x180f5ff0b: mov rcx, r9
    rcx = v5084;

    // 0x180f5ff0e: shr rcx, 0x3c
    rcx = t79;

    // 0x180f5ff12: mov rsi, r9
    rsi = v5084;

    // 0x180f5ff15: shr rsi, 0x20
    rsi = t80;

    // 0x180f5ff19: shr rsi, cl
    rsi = t81;

    // 0x180f5ff1c: xor rsi, r9
    rsi = t82;

    // 0x180f5ff1f: imul rsi, r8
    rsi = t83;

    // 0x180f5ff23: xor rsi, rdx
    rsi = t84;

    // 0x180f5ff30: mov r9, r12
    r9 = v4945;

    // 0x180f5ff33: xor r9, r8
    r9 = t85;

    // 0x180f5ff36: imul r9, r8
    r9 = t86;

    // 0x180f5ff3a: mov rcx, r9
    rcx = v5142;

    // 0x180f5ff3d: shr rcx, 0x3c
    rcx = t87;

    // 0x180f5ff41: mov r10, r9
    r10 = v5142;

    // 0x180f5ff44: shr r10, 0x20
    r10 = t88;

    // 0x180f5ff48: shr r10, cl
    r10 = t89;

    // 0x180f5ff55: xor rcx, rsi
    rcx = t90;

    // 0x180f5ff58: or rcx, rax
    rcx = t91;

    // 0x180f5ff5b: xor r10, r9
    r10 = t92;

    // 0x180f5ff5e: imul r10, r8
    r10 = t93;

    // 0x180f5ff62: xor r10, rdx
    r10 = t94;

    // 0x180f5ff6f: xor rax, r10
    rax = t95;

    // 0x180f5ff72: mov r8, rdi
    r8 = v4987;

    // 0x180f5ff7d: mov rdi, r15
    rdi = v4603;

    // 0x180f5ff82: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2930;

    // 0x180f5ff89: lea r9, [r14 + r11]
    r9 = t96;

    // 0x180f5ff8d: add r9, r8
    r9 = v5244;

    // 0x180f5ff9a: sub r15, r9
    r15 = t97;

    // 0x180f5ff9d: mov r10, r9
    r10 = v5246;

    // 0x180f5ffa8: imul r15, r8
    r15 = v5256;

    // 0x180f5ffac: or rax, rcx
    rax = t98;

    // 0x180f5ffb4: sete al
    rax = t99;

    // 0x180f5ffb7: and eax, esi
    rax = t100;

    // 0x180f5ffb9: mov r9, rax
    r9 = v5295;

    // 0x180f5ffca: mov rsi, r12
    rsi = v4945;

    // 0x180f5ffcd: xor rsi, rax
    rsi = t101;

    // 0x180f5ffd0: imul rsi, rax
    rsi = t102;

    // 0x180f5ffd4: mov rcx, rsi
    rcx = v5326;

    // 0x180f5ffd7: shr rcx, 0x3c
    rcx = t103;

    // 0x180f5ffdb: mov r8, rsi
    r8 = v5326;

    // 0x180f5ffde: shr r8, 0x20
    r8 = t104;

    // 0x180f5ffe2: shr r8, cl
    r8 = t105;

    // 0x180f5ffe5: xor r8, rsi
    r8 = t106;

    // 0x180f5ffe8: imul r8, rax
    r8 = t107;

    // 0x180f5ffec: xor r8, rdx
    r8 = t108;

    // 0x180f5ffef: sub r8, r10
    r8 = t109;

    // 0x180f5fff2: mov r14, r10
    r14 = v5264;

    // 0x180f5fffc: sub r8, r15
    r8 = t110;

    // 0x180f60009: add r12, r8
    r12 = t111;

    // 0x180f6000c: imul r12, r9
    r12 = t112;

    // 0x180f6001d: mov rdx, rdi
    rdx = v5231;

    // 0x180f6002d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3456;

    // 0x180f60031: mov r8, rdi
    r8 = v5432;

    // 0x180f60034: xor r8, rsi
    r8 = v5430;

    // 0x180f6003b: mov rcx, r8
    rcx = v5443;

    // 0x180f60042: mov rax, r8
    rax = v5443;

    // 0x180f6004c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4588;

    // 0x180f60063: mov r10, qword ptr [rbp - 0x40]
    r10 = v3553;

    // 0x180f6006b: lea rcx, [r15 + r12]
    rcx = t113;

    // 0x180f60073: add rcx, r14
    rcx = t114;

    // 0x180f60080: sub r9, rcx
    r9 = t115;

    // 0x180f60094: mov r10, rdi
    r10 = v5432;

    // 0x180f60097: mov r8, rdi
    r8 = v5432;

    // 0x180f6009a: xor r10, rsi
    r10 = v5543;

    // 0x180f600a1: mov rcx, r10
    rcx = v5556;

    // 0x180f600a8: mov rdi, r10
    rdi = v5556;

    // 0x180f600c6: mov r10, r8
    r10 = v5547;

    // 0x180f600c9: xor r10, rsi
    r10 = v5603;

    // 0x180f600d0: mov rcx, r10
    rcx = v5614;

    // 0x180f600d7: mov r14, r10
    r14 = v5614;

    // 0x180f6010e: imul r9, rsi
    r9 = v5524;

    // 0x180f60112: mov r14, rsi
    r14 = v5688;

    // 0x180f60129: mov r10, r8
    r10 = v5547;

    // 0x180f6012c: xor r10, rsi
    r10 = v5716;

    // 0x180f60133: mov rcx, r10
    rcx = v5727;

    // 0x180f6013a: mov r13, r10
    r13 = v5727;

    // 0x180f60141: shr r13, cl
    r13 = v5742;

    // 0x180f60182: mov rdx, r8
    rdx = v5547;

    // 0x180f60185: mov rsi, r8
    rsi = v5547;

    // 0x180f60188: xor rdx, rax
    rdx = v5815;

    // 0x180f6018f: mov rcx, rdx
    rcx = v5828;

    // 0x180f60196: mov r8, rdx
    r8 = v5828;

    // 0x180f601a4: add r13, rsi
    r13 = v5819;

    // 0x180f601b1: mov rax, r8
    rax = v5880;

    // 0x180f601b4: sub rax, qword ptr [rbp - 0x90]
    rax = t116;

    // 0x180f601bb: sub rax, r15
    rax = t117;

    // 0x180f601be: sub rax, r12
    rax = t118;

    // 0x180f601c1: sub rax, r9
    rax = t119;

    // 0x180f601ce: add rcx, rax
    rcx = t120;

    // 0x180f601d1: add r11, qword ptr [rbp - 0x88]
    r11 = t121;

    // 0x180f601d8: add r11, qword ptr [rbp - 0x38]
    r11 = v5931;

    // 0x180f601dc: add r11, qword ptr [rbp - 0x40]
    r11 = t122;

    // 0x180f601e0: add r11, r9
    r11 = t123;

    // 0x180f601ed: add rdx, r11
    rdx = t124;

    // 0x180f601f8: add rdx, rcx
    rdx = v5965;

    // 0x180f601fb: mov rsi, rdx
    rsi = v5988;

    // 0x180f60202: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4155;

    // 0x180f60209: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3347;

    // 0x180f6020d: sub rdx, rcx
    rdx = v6011;

    // 0x180f60210: or r10, r14
    r10 = v5694;

    // 0x180f60213: mov rax, qword ptr [rbp - 8]
    rax = v5266;

    // 0x180f6021b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5295;

    // 0x180f6021f: or rax, rdi
    rax = t125;

    // 0x180f60222: or rax, r10
    rax = t126;

    // 0x180f60225: or rax, qword ptr [rbp - 0x18]
    rax = v6046;

    // 0x180f60229: imul rax, rdx
    rax = t127;

    // 0x180f6022d: add rax, rcx
    rax = v6060;

    // 0x180f60230: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x180f60245: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2820;

    // 0x180f6024c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3372;

    // 0x180f60253: sub rax, rbx
    rax = t128;

    // 0x180f60260: add r14, rax
    r14 = t129;

    // 0x180f6026d: or rdx, qword ptr [rbp - 0xc8]
    rdx = v2898;

    // 0x180f60281: or rdx, rdi
    rdx = v6037;

    // 0x180f60295: mov rax, qword ptr [rbp - 0xa0]
    rax = v3454;

    // 0x180f6029c: and r15d, eax
    r15 = t130;

    // 0x180f6029f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3428;

    // 0x180f602a3: sub rdi, r15
    rdi = t131;

    // 0x180f602a6: imul rdi, rdx
    rdi = t132;

    // 0x180f602ae: sub rcx, r15
    rcx = t133;

    // 0x180f602b1: sub rcx, rdi
    rcx = t134;

    // 0x180f602be: add rdi, rcx
    rdi = t135;

    // 0x180f602e3: mov rsi, rax
    rsi = v6180;

    // 0x180f602e6: shr rsi, cl
    rsi = t136;

    // 0x180f602e9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3415;

    // 0x180f602f0: sub r12, rsi
    r12 = t137;

    // 0x180f602f3: imul r12, rdx
    r12 = t138;

    // 0x180f602f7: sub rax, rsi
    rax = t139;

    // 0x180f602fa: sub rax, r12
    rax = t140;

    // 0x180f602fd: imul rax, r10
    rax = v6307;

    // 0x180f60301: imul rdi, r10
    rdi = v6233;

    // 0x180f60305: or r10, rdx
    r10 = t141;

    // 0x180f60308: imul r10, r14
    r10 = t142;

    // 0x180f60319: add rcx, r10
    rcx = t143;

    // 0x180f6031c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x180f60324: add rax, r12
    rax = t144;

    // 0x180f60327: add rax, rsi
    rax = t145;

    // 0x180f6032e: mov rax, qword ptr [rbp - 0x58]
    rax = v6200;

    // 0x180f60332: add rax, r15
    rax = t146;

    // 0x180f60335: add rdi, rax
    rdi = t147;

    // 0x180f60349: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3441;

    // 0x180f60354: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5802;

    // 0x180f6035c: add rax, rcx
    rax = v6423;

    // 0x180f6036d: mov r12, rdx
    r12 = v6352;

    // 0x180f60380: mov r9, qword ptr [rbp - 0x20]
    r9 = v4607;

    // 0x180f60384: imul rax, r9
    rax = v6477;

    // 0x180f6038b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2807;

    // 0x180f6039f: mov r10, qword ptr [rbp - 0x18]
    r10 = v4876;

    // 0x180f603a7: add rcx, rax
    rcx = v6491;

    // 0x180f603c8: mov r11, rsi
    r11 = v6429;

    // 0x180f603cb: add rdx, rax
    rdx = v6545;

    // 0x180f603dd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3385;

    // 0x180f603e1: sub rax, rdx
    rax = t148;

    // 0x180f603e4: imul rax, r9
    rax = v6582;

    // 0x180f603e8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4914;

    // 0x180f603ec: sub rsi, rax
    rsi = t149;

    // 0x180f603f9: add rcx, rsi
    rcx = t150;

    // 0x180f603fc: sub r8, rdx
    r8 = t151;

    // 0x180f60403: sub r8, rax
    r8 = t152;

    // 0x180f60406: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3402;

    // 0x180f6040d: sub r8, rcx
    r8 = v6626;

    // 0x180f60410: sub r8, rdi
    r8 = t153;

    // 0x180f6041d: add rdx, r8
    rdx = t154;

    // 0x180f60420: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3693;

    // 0x180f60427: add rsi, rdi
    rsi = t155;

    // 0x180f6042a: add rsi, rax
    rsi = t156;

    // 0x180f6042d: add rsi, rcx
    rsi = v6672;

    // 0x180f6043a: add rax, rsi
    rax = t157;

    // 0x180f60441: add rax, rdx
    rax = v6690;

    // 0x180f6044c: mov rcx, r10
    rcx = v6519;

    // 0x180f6044f: or rcx, r9
    rcx = v6485;

    // 0x180f60452: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5295;

    // 0x180f60456: or rdx, qword ptr [rbp - 8]
    rdx = t158;

    // 0x180f60464: imul rax, rcx
    rax = v6739;

    // 0x180f60479: imul rsi, rcx
    rsi = v6747;

    // 0x180f6048a: imul rcx, rdx
    rcx = t159;

    // 0x180f6048e: sub rsi, rcx
    rsi = t160;

    // 0x180f6049b: add rdx, rsi
    rdx = t161;

    // 0x180f6049e: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6783;

    // 0x180f604a3: sub rsi, rdx
    rsi = t162;

    // 0x180f604a6: mov r8, rsi
    r8 = v6795;

    // 0x180f604b3: add rsi, r8
    rsi = t163;

    // 0x180f604bd: add rax, rcx
    rax = t164;

    // 0x180f604c0: add rax, rdx
    rax = t165;

    // 0x180f604c3: add rax, rsi
    rax = v6835;

    // 0x180f604d0: add rcx, rax
    rcx = t166;

    // 0x180f604d3: add rcx, qword ptr [rbp - 0x50]
    rcx = t167;

    // 0x180f604de: pop rbp
    rbp = v2057;

    // 0x1803b9f41: mov rsp, r12
    rsp = v6465;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6064;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6344;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6373;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6402;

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

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v5861;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v6911;

    // 0x1801a268a: mov rax, rcx
    rax = v6909;

    // 0x1801a26a1: mov r8, rbx
    r8 = v7077;

    // 0x1801a26a4: imul r8, rdx
    r8 = t168;

    // 0x1801a26a8: mov r13, r8
    r13 = v7087;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t169;

    // 0x1801a26af: mov rcx, r8
    rcx = v7087;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t170;

    // 0x1801a26b6: shr r13, cl
    r13 = t171;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t172;

    // 0x1801a26d0: imul r13, rdx
    r13 = t173;

    // 0x1801a26d4: xor r13, rbx
    r13 = t174;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t175;

    // 0x1801a2706: neg rax
    rax = t176;

    // 0x1801a2717: imul rax, r13
    rax = t177;

    // 0x1801a2722: neg rax
    rax = t178;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t179;

    // 0x1801a2739: mov rdx, r9
    rdx = v7200;

    // 0x1801a273c: neg rdx
    rdx = t180;

    // 0x1801a274d: imul rax, r13
    rax = t181;

    // 0x1801a275b: xor rsi, rbx
    rsi = t182;

    // 0x1801a275e: xor rsi, rax
    rsi = t183;

    // 0x1801a2761: imul r10, r13
    r10 = t184;

    // 0x1801a2774: sub rax, r10
    rax = t185;

    // 0x1801a2777: mov r8, rsi
    r8 = v7244;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef00;

    // 0x18000fb79: mov r11, rdx
    r11 = v7227;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7180;

    // 0x18000fb89: mov rdx, r8
    rdx = v7276;

    // 0x18000fb8c: imul rdx, rax
    rdx = t186;

    // 0x18000fb90: mov r10, rdx
    r10 = v7334;

    // 0x18000fb93: shr r10, 0x20
    r10 = t187;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7334;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t188;

    // 0x18000fb9e: shr r10, cl
    r10 = t189;

    // 0x18000fba1: xor r10, rdx
    r10 = t190;

    // 0x18000fba4: imul r10, rax
    r10 = t191;

    // 0x18000fba8: xor r10, r8
    r10 = t192;

    // 0x18000fbb5: imul rax, r10
    rax = t193;

    // 0x18000fbc3: xor rcx, rax
    rcx = t194;

    // 0x18000fbd0: imul rax, r10
    rax = t195;

    // 0x18000fbde: xor r8, rax
    r8 = t196;

    // 0x18000fbeb: imul rax, r10
    rax = t197;

    // 0x18000fbf9: xor rsi, rax
    rsi = t198;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7389;

    // 0x18000fc04: mov rax, r10
    rax = v7426;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee7f = t206;
    *(uint8_t*)0x7fff001fee7e = t207;
    *(uint8_t*)0x7fff001fee7d = t208;
    *(uint8_t*)0x7fff001fee7c = t209;
    *(uint8_t*)0x7fff001fee7b = t210;
    *(uint8_t*)0x7fff001fee7a = t211;
    *(uint8_t*)0x7fff001fee79 = t212;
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
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001feebf = t220;
    *(uint8_t*)0x7fff001feebe = t221;
    *(uint8_t*)0x7fff001feebd = t222;
    *(uint8_t*)0x7fff001feebc = t223;
    *(uint8_t*)0x7fff001feebb = t224;
    *(uint8_t*)0x7fff001feeba = t225;
    *(uint8_t*)0x7fff001feeb9 = t226;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t227;
    *(uint8_t*)0x7fff001feec6 = t228;
    *(uint8_t*)0x7fff001feec5 = t229;
    *(uint8_t*)0x7fff001feec4 = t230;
    *(uint8_t*)0x7fff001feec3 = t231;
    *(uint8_t*)0x7fff001feec2 = t232;
    *(uint8_t*)0x7fff001feec1 = t233;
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
    *(uint8_t*)0x7fff001feee7 = t234;
    *(uint8_t*)0x7fff001feee6 = t235;
    *(uint8_t*)0x7fff001feee5 = t236;
    *(uint8_t*)0x7fff001feee4 = t237;
    *(uint8_t*)0x7fff001feee3 = t238;
    *(uint8_t*)0x7fff001feee2 = t239;
    *(uint8_t*)0x7fff001feee1 = t240;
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
    *(uint8_t*)0x7fff001feeff = t241;
    *(uint8_t*)0x7fff001feefe = t242;
    *(uint8_t*)0x7fff001feefd = t243;
    *(uint8_t*)0x7fff001feefc = t244;
    *(uint8_t*)0x7fff001feefb = t245;
    *(uint8_t*)0x7fff001feefa = t246;
    *(uint8_t*)0x7fff001feef9 = t247;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t248;
    *(uint8_t*)0x7fff001fef0e = t249;
    *(uint8_t*)0x7fff001fef0d = t250;
    *(uint8_t*)0x7fff001fef0c = t251;
    *(uint8_t*)0x7fff001fef0b = t252;
    *(uint8_t*)0x7fff001fef0a = t253;
    *(uint8_t*)0x7fff001fef09 = t254;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t255;
    *(uint8_t*)0x7fff001fef36 = t256;
    *(uint8_t*)0x7fff001fef35 = t257;
    *(uint8_t*)0x7fff001fef34 = t258;
    *(uint8_t*)0x7fff001fef33 = t259;
    *(uint8_t*)0x7fff001fef32 = t260;
    *(uint8_t*)0x7fff001fef31 = t261;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef7f = t269;
    *(uint8_t*)0x7fff001fef7e = t270;
    *(uint8_t*)0x7fff001fef7d = t271;
    *(uint8_t*)0x7fff001fef7c = t272;
    *(uint8_t*)0x7fff001fef7b = t273;
    *(uint8_t*)0x7fff001fef7a = t274;
    *(uint8_t*)0x7fff001fef79 = t275;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t276;
    *(uint8_t*)0x7fff001fefbe = t277;
    *(uint8_t*)0x7fff001fefbd = t278;
    *(uint8_t*)0x7fff001fefbc = t279;
    *(uint8_t*)0x7fff001fefbb = t280;
    *(uint8_t*)0x7fff001fefba = t281;
    *(uint8_t*)0x7fff001fefb9 = t282;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040c504: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a1d5b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a1d5c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180a1d5da: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180f5f828: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f5f843: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x86;
    *(uint8_t*)0x7fff001fedbe = 0x56;
    *(uint8_t*)0x7fff001fedbd = 0x75;
    *(uint8_t*)0x7fff001fedbc = 0x4c;
    *(uint8_t*)0x7fff001fedbb = 0x61;
    *(uint8_t*)0x7fff001fedba = 0x93;
    *(uint8_t*)0x7fff001fedb9 = 0x5f;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x180f5f86d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x40;

    // 0x180f5f886: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5e76db2fce1ab943;

    // 0x180f5f88c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2898;

    // 0x180f5f89f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5e76db2fce1ab944;

    // 0x180f5f8b4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8beefc09b043f88e;

    // 0x180f5f8ba: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2949;

    // 0x180f5f8c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8beefc09b043f88d;

    // 0x180f5f8d4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x180f5fa0a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t283;

    // 0x180f5fa12: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t284;
    *(uint8_t*)0x7fff001fedc6 = t285;
    *(uint8_t*)0x7fff001fedc5 = t286;
    *(uint8_t*)0x7fff001fedc4 = t287;
    *(uint8_t*)0x7fff001fedc3 = t288;
    *(uint8_t*)0x7fff001fedc2 = t289;
    *(uint8_t*)0x7fff001fedc1 = t290;
    *(uint64_t*)0x7fff001fedc0 = v3347;

    // 0x180f5fa1e: and ecx, edx
    *(bytes<0>*)<sym> = t291;

    // 0x180f5fa25: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t292;
    *(uint8_t*)0x7fff001fed8e = t293;
    *(uint8_t*)0x7fff001fed8d = t294;
    *(uint8_t*)0x7fff001fed8c = t295;
    *(uint8_t*)0x7fff001fed8b = t296;
    *(uint8_t*)0x7fff001fed8a = t297;
    *(uint8_t*)0x7fff001fed89 = t298;
    *(uint64_t*)0x7fff001fed88 = v3372;

    // 0x180f5fa33: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t299;
    *(uint8_t*)0x7fff001fedce = t300;
    *(uint8_t*)0x7fff001fedcd = t301;
    *(uint8_t*)0x7fff001fedcc = t302;
    *(uint8_t*)0x7fff001fedcb = t303;
    *(uint8_t*)0x7fff001fedca = t304;
    *(uint8_t*)0x7fff001fedc9 = t305;
    *(uint64_t*)0x7fff001fedc8 = v3385;

    // 0x180f5fa3c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3402;

    // 0x180f5fa48: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t306;
    *(uint8_t*)0x7fff001fed86 = t307;
    *(uint8_t*)0x7fff001fed85 = t308;
    *(uint8_t*)0x7fff001fed84 = t309;
    *(uint8_t*)0x7fff001fed83 = t310;
    *(uint8_t*)0x7fff001fed82 = t311;
    *(uint8_t*)0x7fff001fed81 = t312;
    *(uint64_t*)0x7fff001fed80 = v3415;

    // 0x180f5fa57: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t313;
    *(uint8_t*)0x7fff001fedde = t314;
    *(uint8_t*)0x7fff001feddd = t315;
    *(uint8_t*)0x7fff001feddc = t316;
    *(uint8_t*)0x7fff001feddb = t317;
    *(uint8_t*)0x7fff001fedda = t318;
    *(uint8_t*)0x7fff001fedd9 = t319;
    *(uint64_t*)0x7fff001fedd8 = v3428;

    // 0x180f5fa63: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3441;

    // 0x180f5fa7a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3456;

    // 0x180f5fa90: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xe1;
    *(uint8_t*)0x7fff001fedd6 = 0xaf;
    *(uint8_t*)0x7fff001fedd5 = 0x14;
    *(uint8_t*)0x7fff001fedd4 = 0xcc;
    *(uint8_t*)0x7fff001fedd3 = 0xfe;
    *(uint8_t*)0x7fff001fedd2 = 0xa1;
    *(uint8_t*)0x7fff001fedd1 = 0xf5;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x180f5fac5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t320;
    *(uint8_t*)0x7fff001fedf6 = t321;
    *(uint8_t*)0x7fff001fedf5 = t322;
    *(uint8_t*)0x7fff001fedf4 = t323;
    *(uint8_t*)0x7fff001fedf3 = t324;
    *(uint8_t*)0x7fff001fedf2 = t325;
    *(uint8_t*)0x7fff001fedf1 = t326;
    *(uint64_t*)0x7fff001fedf0 = v3553;

    // 0x180f5faf8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3629;

    // 0x180f5fb2a: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t327;
    *(uint8_t*)0x7fff001fedae = t328;
    *(uint8_t*)0x7fff001fedad = t329;
    *(uint8_t*)0x7fff001fedac = t330;
    *(uint8_t*)0x7fff001fedab = t331;
    *(uint8_t*)0x7fff001fedaa = t332;
    *(uint8_t*)0x7fff001feda9 = t333;
    *(uint64_t*)0x7fff001feda8 = v3693;

    // 0x180f5fb38: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3712;

    // 0x180f5fb52: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180f5fb75: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5fb84: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180f5fb99: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t334;
    *(uint8_t*)0x7fff001fed96 = t335;
    *(uint8_t*)0x7fff001fed95 = t336;
    *(uint8_t*)0x7fff001fed94 = t337;
    *(uint8_t*)0x7fff001fed93 = t338;
    *(uint8_t*)0x7fff001fed92 = t339;
    *(uint8_t*)0x7fff001fed91 = t340;
    *(uint64_t*)0x7fff001fed90 = v3454;

    // 0x180f5fba0: mov esi, r11d
    *(bytes<0>*)<sym> = t341;

    // 0x180f5fba3: shr esi, 0x12
    *(bytes<0>*)<sym> = t342;

    // 0x180f5fbae: mov ecx, r11d
    *(bytes<0>*)<sym> = t341;

    // 0x180f5fbbf: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x180f5fc34: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x16e0c;

    // 0x180f5fc41: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x6e0c;

    // 0x180f5fc51: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4155;

    // 0x180f5fc6e: cmp dword ptr [rbp - 0x18], edx
    *(bytes<0>*)<sym> = 0xfffe91f4;

    // 0x180f5fc95: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5fc9c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffff6e0c;

    // 0x180f5fca2: cmp r10d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180f5fca9: cmp dword ptr [rbp - 0x38], r11d
    *(bytes<0>*)<sym> = 0x16e0c;

    // 0x180f5fcba: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xffff6e0c;

    // 0x180f5fcc5: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180f5fcde: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5fce5: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x10000;

    // 0x180f5fd6b: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4588;

    // 0x180f5fd7b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4607;

    // 0x180f5fda3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5d25b310a05a56ea;

    // 0x180f5fde6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xca4c37f01933ff82;

    // 0x180f5fe28: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x71433cd251b623b0;

    // 0x180f5fe63: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4876;

    // 0x180f5fe74: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t343;
    *(uint8_t*)0x7fff001fedee = t344;
    *(uint8_t*)0x7fff001feded = t345;
    *(uint8_t*)0x7fff001fedec = t346;
    *(uint8_t*)0x7fff001fedeb = t347;
    *(uint8_t*)0x7fff001fedea = t348;
    *(uint8_t*)0x7fff001fede9 = t349;
    *(uint64_t*)0x7fff001fede8 = v4914;

    // 0x180f5ff79: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5216;

    // 0x180f5ffa4: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5266;

    // 0x180f5ffb7: and eax, esi
    *(bytes<0>*)<sym> = t350;

    // 0x180f5ffbc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v5295;

    // 0x180f5fff5: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t358;
    *(uint8_t*)0x7fff001feda6 = t359;
    *(uint8_t*)0x7fff001feda5 = t360;
    *(uint8_t*)0x7fff001feda4 = t361;
    *(uint8_t*)0x7fff001feda3 = t362;
    *(uint8_t*)0x7fff001feda2 = t363;
    *(uint8_t*)0x7fff001feda1 = t364;
    *(uint64_t*)0x7fff001feda0 = v5264;

    // 0x180f6001a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3553e76b81d75bc;

    // 0x180f60067: mov dword ptr [r9 + r10], ecx
    *(uint8_t*)0x7fff001fed67 = 0x82;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0x6e;
    *(uint8_t*)0x7fff001fed64 = 0xc;
    *(uint32_t*)0x7fff001fed64 = 0x82736e0c;

    // 0x180f6006f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v5501;

    // 0x180f60115: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5688;

    // 0x180f6015d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x503573ec95c9cc01;

    // 0x180f601f0: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5802;

    // 0x180f601fe: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t372;
    *(uint8_t*)0x7fff001fede6 = t373;
    *(uint8_t*)0x7fff001fede5 = t374;
    *(uint8_t*)0x7fff001fede4 = t375;
    *(uint8_t*)0x7fff001fede3 = t376;
    *(uint8_t*)0x7fff001fede2 = t377;
    *(uint8_t*)0x7fff001fede1 = t378;
    *(uint64_t*)0x7fff001fede0 = v5988;

    // 0x180f60234: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v5996;

    // 0x180f60237: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v6064;

    // 0x180f6029c: and r15d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x180f602aa: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t394;
    *(uint8_t*)0x7fff001fedde = t395;
    *(uint8_t*)0x7fff001feddd = t396;
    *(uint8_t*)0x7fff001feddc = t397;
    *(uint8_t*)0x7fff001feddb = t398;
    *(uint8_t*)0x7fff001fedda = t399;
    *(uint8_t*)0x7fff001fedd9 = t400;
    *(uint64_t*)0x7fff001fedd8 = v6200;

    // 0x180f60320: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t401;
    *(uint8_t*)0x7fff001fee7e = t402;
    *(uint8_t*)0x7fff001fee7d = t403;
    *(uint8_t*)0x7fff001fee7c = t404;
    *(uint8_t*)0x7fff001fee7b = t405;
    *(uint8_t*)0x7fff001fee7a = t406;
    *(uint8_t*)0x7fff001fee79 = t407;
    *(uint64_t*)0x7fff001fee78 = v6344;

    // 0x180f6032a: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t408;
    *(uint8_t*)0x7fff001feebe = t409;
    *(uint8_t*)0x7fff001feebd = t410;
    *(uint8_t*)0x7fff001feebc = t411;
    *(uint8_t*)0x7fff001feebb = t412;
    *(uint8_t*)0x7fff001feeba = t413;
    *(uint8_t*)0x7fff001feeb9 = t414;
    *(uint64_t*)0x7fff001feeb8 = v6373;

    // 0x180f60338: mov qword ptr [rdx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t415;
    *(uint8_t*)0x7fff001feec6 = t416;
    *(uint8_t*)0x7fff001feec5 = t417;
    *(uint8_t*)0x7fff001feec4 = t418;
    *(uint8_t*)0x7fff001feec3 = t419;
    *(uint8_t*)0x7fff001feec2 = t420;
    *(uint8_t*)0x7fff001feec1 = t421;
    *(uint64_t*)0x7fff001feec0 = v6402;

    // 0x180f6035f: mov qword ptr [rdx + 0xc0], rax
    *(uint64_t*)0x7fff001fef00 = v6435;

    // 0x180f60366: mov qword ptr [rdx + 0x170], r13
    *(uint64_t*)0x7fff001fefb0 = v5861;

    // 0x180f603ce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6559;

    // 0x180f60444: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t422;
    *(uint8_t*)0x7fff001fefe6 = t423;
    *(uint8_t*)0x7fff001fefe5 = t424;
    *(uint8_t*)0x7fff001fefe4 = t425;
    *(uint8_t*)0x7fff001fefe3 = t426;
    *(uint8_t*)0x7fff001fefe2 = t427;
    *(uint8_t*)0x7fff001fefe1 = t428;
    *(uint64_t*)0x7fff001fefe0 = v6702;

    // 0x1803b9f44: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1803b9f49;

    // 0x1803b9f51: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1803b9f56;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t429;
    *(uint8_t*)0x7fff001feff6 = t430;
    *(uint8_t*)0x7fff001feff5 = t431;
    *(uint8_t*)0x7fff001feff4 = t432;
    *(uint8_t*)0x7fff001feff3 = t433;
    *(uint8_t*)0x7fff001feff2 = t434;
    *(uint8_t*)0x7fff001feff1 = t435;
    *(uint64_t*)0x7fff001feff0 = v6917;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t436;
    *(uint8_t*)0x7fff001fefee = t437;
    *(uint8_t*)0x7fff001fefed = t438;
    *(uint8_t*)0x7fff001fefec = t439;
    *(uint8_t*)0x7fff001fefeb = t440;
    *(uint8_t*)0x7fff001fefea = t441;
    *(uint8_t*)0x7fff001fefe9 = t442;
    *(uint64_t*)0x7fff001fefe8 = v6921;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t443;
    *(uint8_t*)0x7fff001fefe6 = t444;
    *(uint8_t*)0x7fff001fefe5 = t445;
    *(uint8_t*)0x7fff001fefe4 = t446;
    *(uint8_t*)0x7fff001fefe3 = t447;
    *(uint8_t*)0x7fff001fefe2 = t448;
    *(uint8_t*)0x7fff001fefe1 = t449;
    *(uint64_t*)0x7fff001fefe0 = v6941;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6931;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t450;
    *(uint8_t*)0x7fff001fefd6 = t451;
    *(uint8_t*)0x7fff001fefd5 = t452;
    *(uint8_t*)0x7fff001fefd4 = t453;
    *(uint8_t*)0x7fff001fefd3 = t454;
    *(uint8_t*)0x7fff001fefd2 = t455;
    *(uint8_t*)0x7fff001fefd1 = t456;
    *(uint64_t*)0x7fff001fefd0 = v6937;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t457;
    *(uint8_t*)0x7fff001fefce = t458;
    *(uint8_t*)0x7fff001fefcd = t459;
    *(uint8_t*)0x7fff001fefcc = t460;
    *(uint8_t*)0x7fff001fefcb = t461;
    *(uint8_t*)0x7fff001fefca = t462;
    *(uint8_t*)0x7fff001fefc9 = t463;
    *(uint64_t*)0x7fff001fefc8 = v6895;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t464;
    *(uint8_t*)0x7fff001fefc6 = t465;
    *(uint8_t*)0x7fff001fefc5 = t466;
    *(uint8_t*)0x7fff001fefc4 = t467;
    *(uint8_t*)0x7fff001fefc3 = t468;
    *(uint8_t*)0x7fff001fefc2 = t469;
    *(uint8_t*)0x7fff001fefc1 = t470;
    *(uint64_t*)0x7fff001fefc0 = v6951;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t471;
    *(uint8_t*)0x7fff001fefbe = t472;
    *(uint8_t*)0x7fff001fefbd = t473;
    *(uint8_t*)0x7fff001fefbc = t474;
    *(uint8_t*)0x7fff001fefbb = t475;
    *(uint8_t*)0x7fff001fefba = t476;
    *(uint8_t*)0x7fff001fefb9 = t477;
    *(uint64_t*)0x7fff001fefb8 = v6929;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
    *(uint64_t*)0x7fff001fefb0 = v7079;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t485;
    *(uint8_t*)0x7fff001fef5e = t486;
    *(uint8_t*)0x7fff001fef5d = t487;
    *(uint8_t*)0x7fff001fef5c = t488;
    *(uint8_t*)0x7fff001fef5b = t489;
    *(uint8_t*)0x7fff001fef5a = t490;
    *(uint8_t*)0x7fff001fef59 = t491;
    *(uint64_t*)0x7fff001fef58 = v7200;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t492;
    *(uint8_t*)0x7fff001fefa6 = t493;
    *(uint8_t*)0x7fff001fefa5 = t494;
    *(uint8_t*)0x7fff001fefa4 = t495;
    *(uint8_t*)0x7fff001fefa3 = t496;
    *(uint8_t*)0x7fff001fefa2 = t497;
    *(uint8_t*)0x7fff001fefa1 = t498;
    *(uint64_t*)0x7fff001fefa0 = v7251;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef17 = t499;
    *(uint8_t*)0x7fff001fef16 = t500;
    *(uint8_t*)0x7fff001fef15 = t501;
    *(uint8_t*)0x7fff001fef14 = t502;
    *(uint8_t*)0x7fff001fef13 = t503;
    *(uint8_t*)0x7fff001fef12 = t504;
    *(uint8_t*)0x7fff001fef11 = t505;
    *(uint64_t*)0x7fff001fef10 = v7244;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef0f = t457;
    *(uint8_t*)0x7fff001fef0e = t458;
    *(uint8_t*)0x7fff001fef0d = t459;
    *(uint8_t*)0x7fff001fef0c = t460;
    *(uint8_t*)0x7fff001fef0b = t461;
    *(uint8_t*)0x7fff001fef0a = t462;
    *(uint8_t*)0x7fff001fef09 = t463;
    *(uint64_t*)0x7fff001fef08 = v6895;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef07 = t506;
    *(uint8_t*)0x7fff001fef06 = t507;
    *(uint8_t*)0x7fff001fef05 = t508;
    *(uint8_t*)0x7fff001fef04 = t509;
    *(uint8_t*)0x7fff001fef03 = t510;
    *(uint8_t*)0x7fff001fef02 = t511;
    *(uint8_t*)0x7fff001fef01 = t512;
    *(uint64_t*)0x7fff001fef00 = v7077;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t513;
```
