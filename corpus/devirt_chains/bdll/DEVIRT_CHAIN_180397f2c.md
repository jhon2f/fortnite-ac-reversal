# Devirtualized pseudocode — chain bdll_180397f2c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180397f2c` |
| seed | `0x808fe32a3ab29753` |
| insns_emulated | `3435` |
| expected_insns | `948` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db68193f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 5989 |
| stmts after lifting | 2315 |
| constant-only writes before fold | 1197 |
| constant-only writes after fold  | 1197 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 653 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681941
```

## CSE common sub-expressions

```
    t1 = (v2901 - v2867)
    t2 = (v2911 - v2798)
    t3 = (v2921 + v2913)
    t4 = (v2798 + v2867)
    t5 = (v2945 ^ v2943)
    t6 = (v2947 * v2943)
    t7 = (v2958 >> 0x3c)
    t8 = (v2967 >> 0x20)
    t9 = (v2969 >> (zext<64>(extract<7:0>(v2960)) & 0x3f))
   t10 = (v2935 + v2931)
   t11 = (v2976 ^ v2954)
   t12 = (v2991 * v2943)
   t13 = (v3004 ^ v3002)
   t14 = (v3006 * v3002)
   t15 = (v3017 >> 0x3c)
   t16 = (v3026 >> 0x20)
   t17 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
   t18 = (v3035 ^ v3013)
   t19 = (v3042 * v3002)
   t20 = (v3049 ^ v2998)
   t21 = (v3060 ^ v3053)
   t22 = (v3071 ^ v3069)
   t23 = (v3086 * v3069)
   t24 = (v3097 >> 0x3c)
   t25 = (v3106 >> 0x20)
   t26 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t27 = (v3115 ^ v3093)
   t28 = (v3122 * v3069)
   t29 = (v3129 ^ v2998)
   t30 = (v3151 ^ v3133)
   t31 = (v3153 | v3062)
   t32 = concat(0x0, ((v3172 == 1) ? 0x1 : 0x0))
   t33 = (v3178 ^ v3176)
   t34 = (v3180 * v3176)
   t35 = (v3191 >> 0x3c)
   t36 = (v3200 >> 0x20)
   t37 = (v3202 >> (zext<64>(extract<7:0>(v3193)) & 0x3f))
   t38 = (v3209 ^ v3187)
   t39 = (v3216 * v3176)
   t40 = (v3223 ^ v2998)
   t41 = concat(0x0, ((v3242 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3248)
   t43 = (v3267 * v3249)
   t44 = (v3269 + v2234)
   t45 = (v2903 - v3454)
   t46 = (v3469 + v3461)
   t47 = (v3454 + v2867)
   t48 = (v3496 + v3479)
   t49 = (v3770 * v3483)
   t50 = (v3792 - v3794)
   t51 = zext<?>(v3867)
   t52 = zext<?>(v4071)
   t53 = concat(v3914, v3915, v3916, v3917, v3933, v3934, v4108, v4109)
   t54 = zext<?>(v4291)
   t55 = zext<?>(v4299)
   t56 = zext<?>(v4306)
   t57 = (v4314 >> 0x1b)
   t58 = zext<?>(v4323)
   t59 = zext<?>(v4326)
   t60 = zext<?>(v4342)
   t61 = zext<?>(v4351)
   t62 = (v4343 << 0x1b)
   t63 = (v4307 | v4359)
   t64 = (v4373 >> 0x36)
   t65 = concat(extract<63:16>(v4375), (extract<15:0>(v4375) + zext<?>(v4384)))
   t66 = (v4398 & v4366)
   t67 = (v4230 + v3409)
   t68 = (v4407 + v4283)
   t69 = zext<?>(v4424)
   t70 = (v4425 << 0x36)
   t71 = (v4434 - v4415)
   t72 = (v4400 + v4436)
   t73 = (v4444 + v4427)
   t74 = zext<?>(v4460)
   t75 = (v4483 >> 0x1a)
   t76 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4509)
   t78 = (v4518 << 0x1a)
   t79 = (v4461 | v4520)
   t80 = (v4534 >> 0x34)
   t81 = concat(0x0, ((v4555 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4559)
   t83 = zext<?>(v4567)
   t84 = (v4576 & v4527)
   t85 = (v4578 + v4436)
   t86 = (v4568 << 0x34)
   t87 = (v4585 + v4593)
   t88 = (v4843 - v4833)
   t89 = (v4853 + v4845)
   t90 = (v4945 ^ v4943)
   t91 = (v4947 * v4943)
   t92 = (v4958 >> 0x3c)
   t93 = (v4967 >> 0x20)
   t94 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t95 = (v4976 ^ v4954)
   t96 = (v4983 * v4943)
   t97 = (v4990 ^ v2998)
   t98 = (v5001 + v4994)
   t99 = (v5003 * v3249)
  t100 = (v5222 - v5198)
  t101 = (v5232 + v5198)
  t102 = (v5443 - v5435)
  t103 = (v5453 + v5445)
  t104 = (v5590 - v5467)
  t105 = (v5941 - v5467)
  t106 = (v5968 ^ v5964)
  t107 = (v5970 * v5964)
  t108 = (v5981 >> 0x3c)
  t109 = (v5990 >> 0x20)
  t110 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
  t111 = (v6006 + v5956)
  t112 = (v5999 ^ v5977)
  t113 = (v6016 * v5964)
  t114 = (v6029 ^ v6027)
  t115 = (v6031 * v6027)
  t116 = (v6042 >> 0x3c)
  t117 = (v6051 >> 0x20)
  t118 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t119 = (v6060 ^ v6038)
  t120 = (v6067 * v6027)
  t121 = (v6023 ^ v6074)
  t122 = (v6085 ^ v6078)
  t123 = (v6096 ^ v6094)
  t124 = (v6098 * v6094)
  t125 = (v6109 >> 0x3c)
  t126 = (v6118 >> 0x20)
  t127 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
  t128 = (v6127 ^ v6105)
  t129 = (v6134 * v6094)
  t130 = (v6141 ^ v6074)
  t131 = (v6152 ^ v6145)
  t132 = (v6186 - v6178)
  t133 = (v6154 | v6087)
  t134 = concat(extract<63:8>(v6087), ((v6218 == 1) ? 0x1 : 0x0))
  t135 = (v6224 ^ v6222)
  t136 = (v6226 * v6222)
  t137 = (v6237 >> 0x3c)
  t138 = (v6246 >> 0x20)
  t139 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t140 = concat(extract<63:8>(v6087), 0x0)
  t141 = (v6255 ^ v6233)
  t142 = (v6269 * v6222)
  t143 = (v6276 ^ v6074)
  t144 = concat(0x0, ((v6302 == 1) ? 0x1 : 0x0))
  t145 = (v5966 ^ v6306)
  t146 = (v6308 * v6306)
  t147 = (v6319 >> 0x3c)
  t148 = (v6328 >> 0x20)
  t149 = (v6330 >> (zext<64>(extract<7:0>(v6321)) & 0x3f))
  t150 = (v6337 ^ v6315)
  t151 = (v6353 * v6306)
  t152 = (v6360 ^ v6074)
  t153 = (v6364 - v5467)
  t154 = (v6403 + v6395)
  t155 = (v6178 + v3303)
  t156 = (v6429 + v6421)
  t157 = (v6453 - v6451)
  t158 = (v6463 + v6455)
  t159 = (v6475 - v6473)
  t160 = (v6495 - v6473)
  t161 = -(v6591)
  t162 = (v6621 + v6591)
  t163 = zext<?>(v6647)
  t164 = zext<?>(v6650)
  t165 = zext<?>(v6658)
  t166 = zext<?>(v6661)
  t167 = (v6669 >> 0x1d)
  t168 = zext<?>(v6678)
  t169 = zext<?>(v6681)
  t170 = zext<?>(v6697)
  t171 = zext<?>(v6706)
  t172 = (v6698 << 0x1d)
  t173 = (v6662 | v6714)
  t174 = (v6451 >> 0x3a)
  t175 = concat(extract<63:8>(v6728), (extract<7:0>(v6728) + zext<?>(v6737)))
  t176 = (v6797 & v6721)
  t177 = zext<?>(v6807)
  t178 = (v6808 << 0x3a)
  t179 = (v6799 | v6810)
  t180 = (v6836 - v6817)
  t181 = (v6826 + v6838)
  t182 = (v6867 - v6834)
  t183 = (v6869 - v6817)
  t184 = (v6817 + v6863)
  t185 = (v6834 - v6899)
  t186 = (v6919 - v6863)
  t187 = (v6935 - v6899)
  t188 = (v7015 * v7017)
  t189 = (v7048 - v7046)
  t190 = (v7058 + v7046)
  t191 = (v7081 * v7083)
  t192 = (v7367 * v7365)
  t193 = (v7438 * v3249)
  t194 = (v7444 + v7440)
  t195 = (v7440 - v7454)
  t196 = (v7466 + v7458)
  t197 = (v7488 + v7480)
  t198 = (v7510 + v7502)
  t199 = (v7532 + v7524)
  t200 = (v7554 + v7546)
  t201 = (v7454 + v3284)
  t202 = (v7616 + v7608)
  t203 = (v7618 + v6443)
  t204 = (v7852 * v7850)
  t205 = (v7858 >> 0x20)
  t206 = (v7867 >> 0x3c)
  t207 = (v7860 >> (zext<64>(extract<7:0>(v7869)) & 0x3f))
  t208 = (v7854 ^ v7876)
  t209 = (v7914 * v7850)
  t210 = (v7921 ^ v7688)
  t211 = (v7976 * v7925)
  t212 = (v7982 ^ v7978)
  t213 = zext<?>(v8004)
  t214 = (v8014 * v7925)
  t215 = (v8020 ^ v8016)
  t216 = (((~(v8069) & ~(v8073)) == 1) ? v8022 : v8065)
  t217 = (v8077 * v7925)
  t218 = (v8083 ^ v7688)
  t219 = (v8096 ^ v8079)
  t220 = (v8110 * v7925)
  t221 = (v8116 - v8112)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2247)
  t279 = extract<55:48>(v2247)
  t280 = extract<47:40>(v2247)
  t281 = extract<39:32>(v2247)
  t282 = extract<31:24>(v2247)
  t283 = extract<23:16>(v2247)
  t284 = extract<15:8>(v2247)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2792)
  t307 = extract<55:48>(v2792)
  t308 = extract<47:40>(v2792)
  t309 = extract<39:32>(v2792)
  t310 = extract<31:24>(v2792)
  t311 = extract<23:16>(v2792)
  t312 = extract<15:8>(v2792)
  t313 = extract<63:56>(v2998)
  t314 = extract<55:48>(v2998)
  t315 = extract<47:40>(v2998)
  t316 = extract<39:32>(v2998)
  t317 = extract<31:24>(v2998)
  t318 = extract<23:16>(v2998)
  t319 = extract<15:8>(v2998)
  t320 = (v3227 - v3234)
  t321 = (extract<31:0>(v3246) & extract<31:0>(v3174))
  t322 = extract<63:56>(v3249)
  t323 = extract<55:48>(v3249)
  t324 = extract<47:40>(v3249)
  t325 = extract<39:32>(v3249)
  t326 = extract<31:24>(v3248)
  t327 = extract<23:16>(v3248)
  t328 = extract<15:8>(v3248)
  t329 = extract<63:56>(v3284)
  t330 = extract<55:48>(v3284)
  t331 = extract<47:40>(v3284)
  t332 = extract<39:32>(v3284)
  t333 = extract<31:24>(v3284)
  t334 = extract<23:16>(v3284)
  t335 = extract<15:8>(v3284)
  t336 = extract<63:56>(v3316)
  t337 = extract<55:48>(v3316)
  t338 = extract<47:40>(v3316)
  t339 = extract<39:32>(v3316)
  t340 = extract<31:24>(v3316)
  t341 = extract<23:16>(v3316)
  t342 = extract<15:8>(v3316)
  t343 = extract<63:56>(v3329)
  t344 = extract<55:48>(v3329)
  t345 = extract<47:40>(v3329)
  t346 = extract<39:32>(v3329)
  t347 = extract<31:24>(v3329)
  t348 = extract<23:16>(v3329)
  t349 = extract<15:8>(v3329)
  t350 = extract<63:56>(v3342)
  t351 = extract<55:48>(v3342)
  t352 = extract<47:40>(v3342)
  t353 = extract<39:32>(v3342)
  t354 = extract<31:24>(v3342)
  t355 = extract<23:16>(v3342)
  t356 = extract<15:8>(v3342)
  t357 = extract<63:56>(v3355)
  t358 = extract<55:48>(v3355)
  t359 = extract<47:40>(v3355)
  t360 = extract<39:32>(v3355)
  t361 = extract<31:24>(v3355)
  t362 = extract<23:16>(v3355)
  t363 = extract<15:8>(v3355)
  t364 = extract<63:56>(v3368)
  t365 = extract<55:48>(v3368)
  t366 = extract<47:40>(v3368)
  t367 = extract<39:32>(v3368)
  t368 = extract<31:24>(v3368)
  t369 = extract<23:16>(v3368)
  t370 = extract<15:8>(v3368)
  t371 = extract<63:56>(v3383)
  t372 = extract<55:48>(v3383)
  t373 = extract<47:40>(v3383)
  t374 = extract<39:32>(v3383)
  t375 = extract<31:24>(v3383)
  t376 = extract<23:16>(v3383)
  t377 = extract<15:8>(v3383)
  t378 = extract<63:56>(v3396)
  t379 = extract<55:48>(v3396)
  t380 = extract<47:40>(v3396)
  t381 = extract<39:32>(v3396)
  t382 = extract<31:24>(v3396)
  t383 = extract<23:16>(v3396)
  t384 = extract<15:8>(v3396)
  t385 = extract<63:56>(v3409)
  t386 = extract<55:48>(v3409)
  t387 = extract<47:40>(v3409)
  t388 = extract<39:32>(v3409)
  t389 = extract<31:24>(v3409)
  t390 = extract<23:16>(v3409)
  t391 = extract<15:8>(v3409)
  t392 = extract<63:56>(v3422)
  t393 = extract<55:48>(v3422)
  t394 = extract<47:40>(v3422)
  t395 = extract<39:32>(v3422)
  t396 = extract<31:24>(v3422)
  t397 = extract<23:16>(v3422)
  t398 = extract<15:8>(v3422)
  t399 = extract<63:56>(v2867)
  t400 = extract<55:48>(v2867)
  t401 = extract<47:40>(v2867)
  t402 = extract<39:32>(v2867)
  t403 = extract<31:24>(v2867)
  t404 = extract<23:16>(v2867)
  t405 = extract<15:8>(v2867)
  t406 = extract<63:56>(v3777)
  t407 = extract<55:48>(v3777)
  t408 = extract<47:40>(v3777)
  t409 = extract<39:32>(v3777)
  t410 = extract<31:24>(v3777)
  t411 = extract<23:16>(v3777)
  t412 = extract<15:8>(v3777)
  t413 = (extract<31:0>(v3342) * 0xf8051c2d)
  t414 = extract<63:56>(v3896)
  t415 = extract<55:48>(v3896)
  t416 = extract<47:40>(v3896)
  t417 = extract<39:32>(v3896)
  t418 = extract<31:24>(v3896)
  t419 = extract<23:16>(v3896)
  t420 = extract<15:8>(v3896)
  t421 = extract<63:56>(v3911)
  t422 = extract<55:48>(v3911)
  t423 = extract<47:40>(v3911)
  t424 = extract<39:32>(v3911)
  t425 = extract<31:24>(v3911)
  t426 = extract<23:16>(v3911)
  t427 = extract<15:8>(v3911)
  t428 = extract<31:24>(v3867)
  t429 = extract<23:16>(v3867)
  t430 = extract<15:8>(v3867)
  t431 = extract<15:0>(v3867)
  t432 = zext<?>(v4070)
  t433 = extract<63:56>(v4072)
  t434 = extract<55:48>(v4072)
  t435 = extract<47:40>(v4072)
  t436 = extract<39:32>(v4072)
  t437 = extract<31:24>(v4071)
  t438 = extract<23:16>(v4071)
  t439 = (extract<31:0>(v4196) & 0x7ffffff)
  t440 = extract<31:0>((0x8 + v4289))
  t441 = (v4299 & 0x7ffffff)
  t442 = extract<31:0>(v4316)
  t443 = (v4323 & 0x7ffffff)
  t444 = (v4306 - v4291)
  t445 = (extract<31:0>(v4316) + zext<?>(v4336))
  t446 = (0x7ffffff & v4342)
  t447 = (v4351 - v4326)
  t448 = (extract<15:0>(v4375) + zext<?>(v4384))
  t449 = zext<?>(v4423)
  t450 = (v4299 & 0x3ffffff)
  t451 = (v4460 - 0x8)
  t452 = (extract<31:0>(v4485) + extract<31:0>(v4507))
  t453 = (v4509 & 0x3ffffff)
  t454 = (extract<31:0>(v4557) & extract<31:0>(v4507))
  t455 = (v4559 + extract<31:0>(v4536))
  t456 = (v6280 - v6287)
  t457 = extract<31:0>(v6451)
  t458 = (v6647 & 0x1fffffff)
  t459 = extract<31:0>((0x20 + v6451))
  t460 = (v6658 & 0x1fffffff)
  t461 = extract<31:0>(v6671)
  t462 = (v6678 & 0x1fffffff)
  t463 = (v6661 - v6650)
  t464 = (extract<31:0>(v6671) + zext<?>(v6691))
  t465 = (0x1fffffff & v6697)
  t466 = (v6706 - v6681)
  t467 = extract<63:56>(v6443)
  t468 = extract<55:48>(v6443)
  t469 = extract<47:40>(v6443)
  t470 = extract<39:32>(v6443)
  t471 = extract<31:24>(v6443)
  t472 = extract<23:16>(v6443)
  t473 = extract<15:8>(v6443)
  t474 = extract<63:56>(v6637)
  t475 = extract<55:48>(v6637)
  t476 = extract<47:40>(v6637)
  t477 = extract<39:32>(v6637)
  t478 = extract<31:24>(v6637)
  t479 = extract<23:16>(v6637)
  t480 = extract<15:8>(v6637)
  t481 = extract<63:56>(v6560)
  t482 = extract<55:48>(v6560)
  t483 = extract<47:40>(v6560)
  t484 = extract<39:32>(v6560)
  t485 = extract<31:24>(v6560)
  t486 = extract<23:16>(v6560)
  t487 = extract<15:8>(v6560)
  t488 = extract<63:56>(v6625)
  t489 = extract<55:48>(v6625)
  t490 = extract<47:40>(v6625)
  t491 = extract<39:32>(v6625)
  t492 = extract<31:24>(v6625)
  t493 = extract<23:16>(v6625)
  t494 = extract<15:8>(v6625)
  t495 = (extract<7:0>(v6728) + zext<?>(v6737))
  t496 = zext<?>(v6806)
  t497 = extract<63:56>(v6985)
  t498 = extract<55:48>(v6985)
  t499 = extract<47:40>(v6985)
  t500 = extract<39:32>(v6985)
  t501 = extract<31:24>(v6985)
  t502 = extract<23:16>(v6985)
  t503 = extract<15:8>(v6985)
  t504 = extract<63:56>(v6883)
  t505 = extract<55:48>(v6883)
  t506 = extract<47:40>(v6883)
  t507 = extract<39:32>(v6883)
  t508 = extract<31:24>(v6883)
  t509 = extract<23:16>(v6883)
  t510 = extract<15:8>(v6883)
  t511 = extract<63:56>(v7027)
  t512 = extract<55:48>(v7027)
  t513 = extract<47:40>(v7027)
  t514 = extract<39:32>(v7027)
  t515 = extract<31:24>(v7027)
  t516 = extract<23:16>(v7027)
  t517 = extract<15:8>(v7027)
  t518 = extract<63:56>(v7062)
  t519 = extract<55:48>(v7062)
  t520 = extract<47:40>(v7062)
  t521 = extract<39:32>(v7062)
  t522 = extract<31:24>(v7062)
  t523 = extract<23:16>(v7062)
  t524 = extract<15:8>(v7062)
  t525 = extract<63:56>(v7093)
  t526 = extract<55:48>(v7093)
  t527 = extract<47:40>(v7093)
  t528 = extract<39:32>(v7093)
  t529 = extract<31:24>(v7093)
  t530 = extract<23:16>(v7093)
  t531 = extract<15:8>(v7093)
  t532 = extract<63:56>(v7377)
  t533 = extract<55:48>(v7377)
  t534 = extract<47:40>(v7377)
  t535 = extract<39:32>(v7377)
  t536 = extract<31:24>(v7377)
  t537 = extract<23:16>(v7377)
  t538 = extract<15:8>(v7377)
  t539 = extract<63:56>(v7682)
  t540 = extract<55:48>(v7682)
  t541 = extract<47:40>(v7682)
  t542 = extract<39:32>(v7682)
  t543 = extract<31:24>(v7682)
  t544 = extract<23:16>(v7682)
  t545 = extract<15:8>(v7682)
  t546 = extract<63:56>(v7686)
  t547 = extract<55:48>(v7686)
  t548 = extract<47:40>(v7686)
  t549 = extract<39:32>(v7686)
  t550 = extract<31:24>(v7686)
  t551 = extract<23:16>(v7686)
  t552 = extract<15:8>(v7686)
  t553 = extract<63:56>(v7706)
  t554 = extract<55:48>(v7706)
  t555 = extract<47:40>(v7706)
  t556 = extract<39:32>(v7706)
  t557 = extract<31:24>(v7706)
  t558 = extract<23:16>(v7706)
  t559 = extract<15:8>(v7706)
  t560 = extract<63:56>(v7702)
  t561 = extract<55:48>(v7702)
  t562 = extract<47:40>(v7702)
  t563 = extract<39:32>(v7702)
  t564 = extract<31:24>(v7702)
  t565 = extract<23:16>(v7702)
  t566 = extract<15:8>(v7702)
  t567 = extract<63:56>(v7660)
  t568 = extract<55:48>(v7660)
  t569 = extract<47:40>(v7660)
  t570 = extract<39:32>(v7660)
  t571 = extract<31:24>(v7660)
  t572 = extract<23:16>(v7660)
  t573 = extract<15:8>(v7660)
  t574 = extract<63:56>(v7716)
  t575 = extract<55:48>(v7716)
  t576 = extract<47:40>(v7716)
  t577 = extract<39:32>(v7716)
  t578 = extract<31:24>(v7716)
  t579 = extract<23:16>(v7716)
  t580 = extract<15:8>(v7716)
  t581 = extract<63:56>(v7694)
  t582 = extract<55:48>(v7694)
  t583 = extract<47:40>(v7694)
  t584 = extract<39:32>(v7694)
  t585 = extract<31:24>(v7694)
  t586 = extract<23:16>(v7694)
  t587 = extract<15:8>(v7694)
  t588 = extract<63:56>(v7842)
  t589 = extract<55:48>(v7842)
  t590 = extract<47:40>(v7842)
  t591 = extract<39:32>(v7842)
  t592 = extract<31:24>(v7842)
  t593 = extract<23:16>(v7842)
  t594 = extract<15:8>(v7842)
  t595 = extract<63:56>(v7844)
  t596 = extract<55:48>(v7844)
  t597 = extract<47:40>(v7844)
  t598 = extract<39:32>(v7844)
  t599 = extract<31:24>(v7844)
  t600 = extract<23:16>(v7844)
  t601 = extract<15:8>(v7844)
  t602 = extract<31:0>(v7984)
  t603 = -(v8031)
  t604 = extract<63:56>(v7688)
  t605 = extract<55:48>(v7688)
  t606 = extract<47:40>(v7688)
  t607 = extract<39:32>(v7688)
  t608 = extract<31:24>(v7688)
  t609 = extract<23:16>(v7688)
  t610 = extract<15:8>(v7688)
  t611 = extract<7:0>(v8112)
  t612 = (0x2 * extract<7:0>(v8112))
  t613 = (0x3 * extract<7:0>(v8112))
  t614 = (0x4 * extract<7:0>(v8112))
  t615 = (0x5 * extract<7:0>(v8112))
  t616 = (0x6 * extract<7:0>(v8112))
  t617 = (0x7 * extract<7:0>(v8112))
  t618 = (0x8 * extract<7:0>(v8112))
  t619 = (0x9 * extract<7:0>(v8112))
  t620 = (0xa * extract<7:0>(v8112))
  t621 = (0xb * extract<7:0>(v8112))
  t622 = (0xc * extract<7:0>(v8112))
  t623 = (0xd * extract<7:0>(v8112))
  t624 = (0xe * extract<7:0>(v8112))
  t625 = (0xf * extract<7:0>(v8112))
  t626 = (0x10 * extract<7:0>(v8112))
  t627 = (0x11 * extract<7:0>(v8112))
  t628 = (0x12 * extract<7:0>(v8112))
  t629 = (0x13 * extract<7:0>(v8112))
  t630 = (0x14 * extract<7:0>(v8112))
  t631 = (0x15 * extract<7:0>(v8112))
  t632 = (0x16 * extract<7:0>(v8112))
  t633 = (0x17 * extract<7:0>(v8112))
  t634 = (0x18 * extract<7:0>(v8112))
  t635 = (0x19 * extract<7:0>(v8112))
  t636 = (0x1a * extract<7:0>(v8112))
  t637 = (0x1b * extract<7:0>(v8112))
  t638 = (0x1c * extract<7:0>(v8112))
  t639 = (0x1d * extract<7:0>(v8112))
  t640 = (0x1e * extract<7:0>(v8112))
  t641 = (0x1f * extract<7:0>(v8112))
  t642 = (0x20 * extract<7:0>(v8112))
  t643 = (0x21 * extract<7:0>(v8112))
  t644 = (0x22 * extract<7:0>(v8112))
  t645 = (0x23 * extract<7:0>(v8112))
  t646 = (0x24 * extract<7:0>(v8112))
  t647 = (0x25 * extract<7:0>(v8112))
  t648 = (0x26 * extract<7:0>(v8112))
  t649 = (0x27 * extract<7:0>(v8112))
  t650 = (0x28 * extract<7:0>(v8112))
  t651 = (0x29 * extract<7:0>(v8112))
  t652 = (0x2a * extract<7:0>(v8112))
  t653 = (0x2b * extract<7:0>(v8112))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180872974: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808c8290: mov rbp, rsp
    rbp = v2770;

    // 0x1808c829a: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1808c829f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1808c82c6: mov r8, rcx
    r8 = v2822;

    // 0x1808c82e3: mov rbx, qword ptr [r12 + 0x178]
    rbx = v2057;

    // 0x1808c8308: or rdi, r8
    rdi = v2881;

    // 0x1808c8312: sub r8, rbx
    r8 = t1;

    // 0x1808c8315: mov rax, r8
    rax = v2903;

    // 0x1808c8318: sub rax, rsi
    rax = t2;

    // 0x1808c8325: add rdx, rax
    rdx = t3;

    // 0x1808c8328: imul rdx, rdi
    rdx = v2923;

    // 0x1808c832c: add rsi, rbx
    rsi = t4;

    // 0x1808c8339: mov r9, r10
    r9 = v2792;

    // 0x1808c833c: xor r9, rax
    r9 = t5;

    // 0x1808c833f: imul r9, rax
    r9 = t6;

    // 0x1808c8343: mov rcx, r9
    rcx = v2954;

    // 0x1808c8346: shr rcx, 0x3c
    rcx = t7;

    // 0x1808c834a: mov r14, r9
    r14 = v2954;

    // 0x1808c834d: shr r14, 0x20
    r14 = t8;

    // 0x1808c8351: shr r14, cl
    r14 = t9;

    // 0x1808c8354: add rsi, rdx
    rsi = t10;

    // 0x1808c8357: xor r14, r9
    r14 = t11;

    // 0x1808c835a: imul r14, rax
    r14 = t12;

    // 0x1808c8368: mov rdx, r10
    rdx = v2792;

    // 0x1808c836b: xor rdx, rax
    rdx = t13;

    // 0x1808c836e: imul rdx, rax
    rdx = t14;

    // 0x1808c8372: mov rcx, rdx
    rcx = v3013;

    // 0x1808c8375: shr rcx, 0x3c
    rcx = t15;

    // 0x1808c8379: mov r9, rdx
    r9 = v3013;

    // 0x1808c837c: shr r9, 0x20
    r9 = t16;

    // 0x1808c8380: shr r9, cl
    r9 = t17;

    // 0x1808c8383: xor r9, rdx
    r9 = t18;

    // 0x1808c8386: imul r9, rax
    r9 = t19;

    // 0x1808c838a: xor r9, r14
    r9 = t20;

    // 0x1808c8397: xor rax, r9
    rax = t21;

    // 0x1808c83a4: mov r9, r10
    r9 = v2792;

    // 0x1808c83a7: mov r15, r10
    r15 = v2792;

    // 0x1808c83ae: xor r9, rdx
    r9 = t22;

    // 0x1808c83b1: imul r9, rdx
    r9 = t23;

    // 0x1808c83b5: mov rcx, r9
    rcx = v3093;

    // 0x1808c83b8: shr rcx, 0x3c
    rcx = t24;

    // 0x1808c83bc: mov r10, r9
    r10 = v3093;

    // 0x1808c83bf: shr r10, 0x20
    r10 = t25;

    // 0x1808c83c3: shr r10, cl
    r10 = t26;

    // 0x1808c83c6: xor r10, r9
    r10 = t27;

    // 0x1808c83c9: imul r10, rdx
    r10 = t28;

    // 0x1808c83cd: xor r10, r14
    r10 = t29;

    // 0x1808c83de: xor rcx, r10
    rcx = t30;

    // 0x1808c83e3: or rcx, rax
    rcx = t31;

    // 0x1808c83e6: sete dl
    rdx = t32;

    // 0x1808c83f3: mov r9, r15
    r9 = v3073;

    // 0x1808c83f6: xor r9, rax
    r9 = t33;

    // 0x1808c83f9: imul r9, rax
    r9 = t34;

    // 0x1808c83fd: mov rcx, r9
    rcx = v3187;

    // 0x1808c8400: shr rcx, 0x3c
    rcx = t35;

    // 0x1808c8404: mov r10, r9
    r10 = v3187;

    // 0x1808c8407: shr r10, 0x20
    r10 = t36;

    // 0x1808c840b: shr r10, cl
    r10 = t37;

    // 0x1808c840e: xor r10, r9
    r10 = t38;

    // 0x1808c8411: imul r10, rax
    r10 = t39;

    // 0x1808c8415: xor r10, r14
    r10 = t40;

    // 0x1808c842a: sete cl
    rcx = t41;

    // 0x1808c842d: and ecx, edx
    rcx = t42;

    // 0x1808c8440: imul rax, rcx
    rax = t43;

    // 0x1808c844b: add rax, qword ptr [r12 + 0x50]
    rax = t44;

    // 0x1808c8457: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808c8462: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808c846b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1808c8474: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1808c8483: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1808c8492: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1808c84a1: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1808c84a9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1808c84b8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1808c84c7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1808c84d3: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1808c84e2: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1808c8509: sub r8, rax
    r8 = t45;

    // 0x1808c8516: add rcx, r8
    rcx = t46;

    // 0x1808c8519: imul rcx, rdi
    rcx = v3471;

    // 0x1808c851d: mov r15, rbx
    r15 = v2867;

    // 0x1808c8527: add rax, rbx
    rax = t47;

    // 0x1808c852a: add rax, rcx
    rax = t48;

    // 0x1808c8547: mov r14, rdx
    r14 = v3381;

    // 0x1808c85e0: mov rdx, rcx
    rdx = v3677;

    // 0x1808c8605: mov r10, qword ptr [rbp - 0x30]
    r10 = v2822;

    // 0x1808c8626: imul rcx, r15
    rcx = t49;

    // 0x1808c8631: mov r15, rcx
    r15 = v3777;

    // 0x1808c863b: sub r15, rsi
    r15 = t50;

    // 0x1808c8642: mov rcx, r10
    rcx = v3743;

    // 0x1808c864a: mov r10, rdx
    r10 = v3685;

    // 0x1808c8650: sub r10, r8
    r10 = v3816;

    // 0x1808c8653: add r8, rsi
    r8 = v3794;

    // 0x1808c8666: imul edx, dword ptr [rbp - 0x88], 0xf8051c2d
    rdx = t51;

    // 0x1808c867a: mov rax, qword ptr [rbp - 0x78]
    rax = v3316;

    // 0x1808c867e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3745;

    // 0x1808c8686: mov rax, qword ptr [rbp - 0x80]
    rax = v3329;

    // 0x1808c86e7: movzx eax, word ptr [r15 + rsi]
    rax = t52;

    // 0x1808c86f3: sub eax, edx
    rax = t52;

    // 0x1808c86f5: mov r9, qword ptr [rbp - 0x30]
    r9 = v2822;

    // 0x1808c870e: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x1808c8735: mov r12, qword ptr [rbp - 0x10]
    r12 = v2854;

    // 0x1808c873d: add rsi, rcx
    rsi = v3794;

    // 0x1808c8740: sub rax, rcx
    rax = v4150;

    // 0x1808c8754: mov r15, r9
    r15 = v4093;

    // 0x1808c8757: mov r8, qword ptr [rcx + rsi]
    r8 = t53;

    // 0x1808c87a7: imul r9, rdi
    r9 = v4275;

    // 0x1808c87b0: mov rcx, r8
    rcx = v4196;

    // 0x1808c87b3: and r8d, ebx
    r8 = t54;

    // 0x1808c87b6: lea edx, [rcx + 8]
    rdx = t55;

    // 0x1808c87b9: mov r11, rcx
    r11 = v4289;

    // 0x1808c87bc: mov ecx, edx
    rcx = t55;

    // 0x1808c87be: and ecx, ebx
    rcx = t56;

    // 0x1808c87c0: mov r10, r11
    r10 = v4302;

    // 0x1808c87c3: shr r10, 0x1b
    r10 = t57;

    // 0x1808c87c7: mov r14d, r10d
    r14 = t58;

    // 0x1808c87ca: and r14d, ebx
    r14 = t59;

    // 0x1808c87d0: adc r10d, 0
    r10 = t60;

    // 0x1808c87d4: and ebx, r10d
    rbx = t61;

    // 0x1808c87d7: shl r10, 0x1b
    r10 = t62;

    // 0x1808c87db: or rcx, r10
    rcx = t63;

    // 0x1808c87de: mov r10, r11
    r10 = v4302;

    // 0x1808c87e1: shr r10, 0x36
    r10 = t64;

    // 0x1808c87e8: adc r10w, 0
    r10 = t65;

    // 0x1808c87f7: and r8, rcx
    r8 = t66;

    // 0x1808c87fa: add rax, qword ptr [rbp - 0x70]
    rax = t67;

    // 0x1808c87fe: add rax, r9
    rax = t68;

    // 0x1808c8801: movzx ecx, r10w
    rcx = t69;

    // 0x1808c8805: shl rcx, 0x36
    rcx = t70;

    // 0x1808c8813: sub r9, rax
    r9 = t71;

    // 0x1808c8816: add r8, r9
    r8 = t72;

    // 0x1808c8819: add r8, rcx
    r8 = t73;

    // 0x1808c881c: and edx, esi
    rdx = t74;

    // 0x1808c8829: mov rcx, r11
    rcx = v4302;

    // 0x1808c882c: shr rcx, 0x1a
    rcx = t75;

    // 0x1808c8835: setb sil
    rsi = t76;

    // 0x1808c8839: add ecx, esi
    rcx = t77;

    // 0x1808c883b: mov r10, rcx
    r10 = v4510;

    // 0x1808c883e: shl r10, 0x1a
    r10 = t78;

    // 0x1808c8842: or rdx, r10
    rdx = t79;

    // 0x1808c8845: mov r10, r11
    r10 = v4302;

    // 0x1808c8848: shr r10, 0x34
    r10 = t80;

    // 0x1808c8854: sete bl
    rbx = t81;

    // 0x1808c8857: and ebx, esi
    rbx = t82;

    // 0x1808c8859: add ebx, r10d
    rbx = t83;

    // 0x1808c8866: and rcx, rdx
    rcx = t84;

    // 0x1808c8869: add rcx, r9
    rcx = t85;

    // 0x1808c886c: shl rbx, 0x34
    rbx = t86;

    // 0x1808c8870: add rcx, rbx
    rcx = t87;

    // 0x1808c8873: sub rcx, r8
    rcx = v4600;

    // 0x1808c8876: add r8, rax
    r8 = v4415;

    // 0x1808c887d: add r8, rcx
    r8 = v4616;

    // 0x1808c88a1: mov rcx, rdx
    rcx = v4647;

    // 0x1808c88b4: imul rdx, rdi
    rdx = v4677;

    // 0x1808c88ec: sub rax, rcx
    rax = v4737;

    // 0x1808c8900: add rdx, rcx
    rdx = v4763;

    // 0x1808c8907: mov rbx, r15
    rbx = v4194;

    // 0x1808c890a: add rdx, rsi
    rdx = v4771;

    // 0x1808c8937: imul rsi, rdi
    rsi = v4821;

    // 0x1808c893e: mov r10, qword ptr [rbp - 0x68]
    r10 = v2792;

    // 0x1808c8942: mov rax, r10
    rax = v4841;

    // 0x1808c8945: sub rax, rsi
    rax = t88;

    // 0x1808c8952: add rcx, rax
    rcx = t89;

    // 0x1808c8970: sub rax, rcx
    rax = v4887;

    // 0x1808c8980: add rcx, rsi
    rcx = v4833;

    // 0x1808c8994: add r15, r9
    r15 = v4923;

    // 0x1808c89a1: mov rsi, r10
    rsi = v4841;

    // 0x1808c89a4: xor rsi, rax
    rsi = t90;

    // 0x1808c89a7: imul rsi, rax
    rsi = t91;

    // 0x1808c89ab: mov rcx, rsi
    rcx = v4954;

    // 0x1808c89ae: shr rcx, 0x3c
    rcx = t92;

    // 0x1808c89b2: mov r9, rsi
    r9 = v4954;

    // 0x1808c89b5: shr r9, 0x20
    r9 = t93;

    // 0x1808c89b9: shr r9, cl
    r9 = t94;

    // 0x1808c89bc: xor r9, rsi
    r9 = t95;

    // 0x1808c89bf: imul r9, rax
    r9 = t96;

    // 0x1808c89c3: xor r9, qword ptr [rbp - 8]
    r9 = t97;

    // 0x1808c89d1: add rax, r9
    rax = t98;

    // 0x1808c89de: mov r11, qword ptr [rbp - 0x60]
    r11 = v3435;

    // 0x1808c89e2: mov r10, r11
    r10 = v5013;

    // 0x1808c89e5: xor r10, r9
    r10 = v5011;

    // 0x1808c89ec: mov rcx, r10
    rcx = v5024;

    // 0x1808c89f3: mov rsi, r10
    rsi = v5024;

    // 0x1808c8a07: mov r14, r11
    r14 = v5013;

    // 0x1808c8a0a: xor r14, rbx
    r14 = v5053;

    // 0x1808c8a11: mov rcx, r14
    rcx = v5064;

    // 0x1808c8a18: mov r12, r14
    r12 = v5064;

    // 0x1808c8a4a: mov rbx, r11
    rbx = v5013;

    // 0x1808c8a4d: xor rbx, r9
    rbx = v5131;

    // 0x1808c8a54: mov rcx, rbx
    rcx = v5142;

    // 0x1808c8a5b: mov r14, rbx
    r14 = v5142;

    // 0x1808c8a7c: imul rax, qword ptr [rbp - 0xa0]
    rax = t99;

    // 0x1808c8a97: sub r9, rax
    r9 = t100;

    // 0x1808c8a9a: imul r9, rbx
    r9 = v5224;

    // 0x1808c8aae: mov r14, r11
    r14 = v5013;

    // 0x1808c8ab1: xor r14, r10
    r14 = v5245;

    // 0x1808c8ab8: mov rcx, r14
    rcx = v5256;

    // 0x1808c8abf: mov r12, r14
    r12 = v5256;

    // 0x1808c8aff: mov rbx, r10
    rbx = v5342;

    // 0x1808c8b0c: mov r10, r11
    r10 = v5013;

    // 0x1808c8b0f: xor r10, r8
    r10 = v5346;

    // 0x1808c8b16: mov rcx, r10
    rcx = v5357;

    // 0x1808c8b1d: mov r14, r10
    r14 = v5357;

    // 0x1808c8b42: add r9, rax
    r9 = t101;

    // 0x1808c8b45: mov rax, r14
    rax = v5417;

    // 0x1808c8b48: sub rax, r9
    rax = t102;

    // 0x1808c8b55: add r13, rax
    r13 = t103;

    // 0x1808c8b5c: add r13, r9
    r13 = v5435;

    // 0x1808c8b69: mov rdi, r11
    rdi = v5013;

    // 0x1808c8b6c: xor rdi, rsi
    rdi = v5475;

    // 0x1808c8b73: mov rcx, rdi
    rcx = v5486;

    // 0x1808c8b7a: mov rax, rdi
    rax = v5486;

    // 0x1808c8b8e: mov r10, r11
    r10 = v5013;

    // 0x1808c8b91: xor r10, r9
    r10 = v5515;

    // 0x1808c8b98: mov rcx, r10
    rcx = v5526;

    // 0x1808c8b9f: mov rbx, r10
    rbx = v5526;

    // 0x1808c8bb7: mov r8, qword ptr [rbp - 0x10]
    r8 = v2854;

    // 0x1808c8bbe: mov r12, qword ptr [rbp - 0x28]
    r12 = v2794;

    // 0x1808c8bcf: sub r10, r13
    r10 = t104;

    // 0x1808c8c00: mov rbx, r11
    rbx = v5013;

    // 0x1808c8c03: xor rbx, rdi
    rbx = v5653;

    // 0x1808c8c0a: mov rcx, rbx
    rcx = v5664;

    // 0x1808c8c11: mov r14, rbx
    r14 = v5664;

    // 0x1808c8c60: mov rdi, r11
    rdi = v5013;

    // 0x1808c8c63: xor rdi, rdx
    rdi = v5769;

    // 0x1808c8c6a: mov rcx, rdi
    rcx = v5780;

    // 0x1808c8c71: mov rbx, rdi
    rbx = v5780;

    // 0x1808c8ca4: mov r8, rdx
    r8 = v5864;

    // 0x1808c8cb1: mov rbx, r11
    rbx = v5013;

    // 0x1808c8cb4: xor rbx, rdi
    rbx = v5868;

    // 0x1808c8cbb: mov rcx, rbx
    rcx = v5879;

    // 0x1808c8cc2: mov rdx, rbx
    rdx = v5879;

    // 0x1808c8cd3: mov r11, r8
    r11 = v5910;

    // 0x1808c8ce7: sub rdx, r13
    rdx = t105;

    // 0x1808c8cea: sub rdx, r10
    rdx = v5948;

    // 0x1808c8cf7: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3777;

    // 0x1808c8cfe: mov rbx, r9
    rbx = v5966;

    // 0x1808c8d01: xor rbx, rax
    rbx = t106;

    // 0x1808c8d04: imul rbx, rax
    rbx = t107;

    // 0x1808c8d08: mov rcx, rbx
    rcx = v5977;

    // 0x1808c8d0b: shr rcx, 0x3c
    rcx = t108;

    // 0x1808c8d0f: mov rsi, rbx
    rsi = v5977;

    // 0x1808c8d12: shr rsi, 0x20
    rsi = t109;

    // 0x1808c8d16: shr rsi, cl
    rsi = t110;

    // 0x1808c8d23: add r8, rdx
    r8 = t111;

    // 0x1808c8d26: xor rsi, rbx
    rsi = t112;

    // 0x1808c8d29: imul rsi, rax
    rsi = t113;

    // 0x1808c8d37: mov rbx, r9
    rbx = v5966;

    // 0x1808c8d3a: xor rbx, rdx
    rbx = t114;

    // 0x1808c8d3d: imul rbx, rdx
    rbx = t115;

    // 0x1808c8d41: mov rcx, rbx
    rcx = v6038;

    // 0x1808c8d44: shr rcx, 0x3c
    rcx = t116;

    // 0x1808c8d48: mov rax, rbx
    rax = v6038;

    // 0x1808c8d4b: shr rax, 0x20
    rax = t117;

    // 0x1808c8d4f: shr rax, cl
    rax = t118;

    // 0x1808c8d52: xor rax, rbx
    rax = t119;

    // 0x1808c8d55: imul rax, rdx
    rax = t120;

    // 0x1808c8d59: xor rsi, rax
    rsi = t121;

    // 0x1808c8d66: xor rbx, rsi
    rbx = t122;

    // 0x1808c8d73: mov rsi, r9
    rsi = v5966;

    // 0x1808c8d76: xor rsi, rdx
    rsi = t123;

    // 0x1808c8d79: imul rsi, rdx
    rsi = t124;

    // 0x1808c8d7d: mov rcx, rsi
    rcx = v6105;

    // 0x1808c8d80: shr rcx, 0x3c
    rcx = t125;

    // 0x1808c8d84: mov r14, rsi
    r14 = v6105;

    // 0x1808c8d87: shr r14, 0x20
    r14 = t126;

    // 0x1808c8d8b: shr r14, cl
    r14 = t127;

    // 0x1808c8d8e: xor r14, rsi
    r14 = t128;

    // 0x1808c8d91: imul r14, rdx
    r14 = t129;

    // 0x1808c8d95: xor r14, rax
    r14 = t130;

    // 0x1808c8da2: xor rcx, r14
    rcx = t131;

    // 0x1808c8da9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2822;

    // 0x1808c8db7: add rsi, r13
    rsi = v5467;

    // 0x1808c8dc4: sub rdi, rsi
    rdi = t132;

    // 0x1808c8dd3: or rcx, rbx
    rcx = t133;

    // 0x1808c8dd6: sete bl
    rbx = t134;

    // 0x1808c8de3: mov r15, r9
    r15 = v5966;

    // 0x1808c8de6: xor r15, r14
    r15 = t135;

    // 0x1808c8de9: imul r15, r14
    r15 = t136;

    // 0x1808c8ded: mov rcx, r15
    rcx = v6233;

    // 0x1808c8df0: shr rcx, 0x3c
    rcx = t137;

    // 0x1808c8df4: mov r12, r15
    r12 = v6233;

    // 0x1808c8df7: shr r12, 0x20
    r12 = t138;

    // 0x1808c8dfb: shr r12, cl
    r12 = t139;

    // 0x1808c8dfe: and bl, dl
    rbx = t140;

    // 0x1808c8e00: xor r12, r15
    r12 = t141;

    // 0x1808c8e03: imul r12, r14
    r12 = t142;

    // 0x1808c8e07: xor r12, rax
    r12 = t143;

    // 0x1808c8e1a: sete r15b
    r15 = t144;

    // 0x1808c8e28: xor r9, r14
    r9 = t145;

    // 0x1808c8e2b: imul r9, r14
    r9 = t146;

    // 0x1808c8e2f: mov rcx, r9
    rcx = v6315;

    // 0x1808c8e32: shr rcx, 0x3c
    rcx = t147;

    // 0x1808c8e36: mov r12, r9
    r12 = v6315;

    // 0x1808c8e39: shr r12, 0x20
    r12 = t148;

    // 0x1808c8e3d: shr r12, cl
    r12 = t149;

    // 0x1808c8e46: xor r12, r9
    r12 = t150;

    // 0x1808c8e49: imul r12, r14
    r12 = t151;

    // 0x1808c8e4d: xor r12, rax
    r12 = t152;

    // 0x1808c8e50: sub r12, r13
    r12 = t153;

    // 0x1808c8e53: sub r12, r10
    r12 = v6371;

    // 0x1808c8e56: sub r12, r8
    r12 = v6379;

    // 0x1808c8e59: sub r12, rdi
    r12 = v6387;

    // 0x1808c8e66: add rax, r12
    rax = t154;

    // 0x1808c8e69: add rsi, qword ptr [rbp - 0x98]
    rsi = t155;

    // 0x1808c8e70: add rsi, rdi
    rsi = v6413;

    // 0x1808c8e7d: add r13, rsi
    r13 = t156;

    // 0x1808c8e84: add r13, rax
    r13 = v6431;

    // 0x1808c8e87: mov r9, qword ptr [rbp - 0x68]
    r9 = v2792;

    // 0x1808c8e8b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4869;

    // 0x1808c8e92: sub rcx, r9
    rcx = t157;

    // 0x1808c8e9f: add rax, rcx
    rax = t158;

    // 0x1808c8ea2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3409;

    // 0x1808c8ea6: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4302;

    // 0x1808c8ead: sub rsi, rcx
    rsi = t159;

    // 0x1808c8eb0: mov rdx, rsi
    rdx = v6477;

    // 0x1808c8eb3: mov r8, rsi
    r8 = v6477;

    // 0x1808c8eb6: mov r10, qword ptr [rbp - 0x58]
    r10 = v5600;

    // 0x1808c8ebe: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3316;

    // 0x1808c8ec2: sub rdi, rcx
    rdi = t160;

    // 0x1808c8ec5: lea rsi, [rdx + rcx]
    rsi = v6473;

    // 0x1808c8ec9: sub rdi, rdx
    rdi = v6497;

    // 0x1808c8ecc: mov rcx, r8
    rcx = v6487;

    // 0x1808c8ecf: sub rcx, rdx
    rcx = v6515;

    // 0x1808c8ed2: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5910;

    // 0x1808c8edd: add rsi, rdi
    rsi = v6505;

    // 0x1808c8ee0: sub rcx, rdi
    rcx = v6517;

    // 0x1808c8ee3: mov rdx, r15
    rdx = v6346;

    // 0x1808c8ee6: or rdx, r11
    rdx = v6196;

    // 0x1808c8eed: add rcx, rsi
    rcx = v6531;

    // 0x1808c8ef0: mov rdi, qword ptr [rbp - 8]
    rdi = v5640;

    // 0x1808c8efb: or rdi, qword ptr [rbp - 0xb8]
    rdi = v6570;

    // 0x1808c8f09: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3329;

    // 0x1808c8f0d: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5329;

    // 0x1808c8f14: sub r11, rsi
    r11 = t161;

    // 0x1808c8f17: or rdi, rdx
    rdi = v6584;

    // 0x1808c8f1e: imul r11, rdi
    r11 = v6595;

    // 0x1808c8f22: add r11, rsi
    r11 = t162;

    // 0x1808c8f29: add rax, r9
    rax = v6451;

    // 0x1808c8f31: mov ebx, r9d
    rbx = t163;

    // 0x1808c8f34: and ebx, edi
    rbx = t164;

    // 0x1808c8f36: lea esi, [r9 + 0x20]
    rsi = t165;

    // 0x1808c8f3a: and esi, edi
    rsi = t166;

    // 0x1808c8f3c: mov r8, r9
    r8 = v6451;

    // 0x1808c8f3f: shr r8, 0x1d
    r8 = t167;

    // 0x1808c8f43: mov r12d, r8d
    r12 = t168;

    // 0x1808c8f46: and r12d, edi
    r12 = t169;

    // 0x1808c8f4b: adc r8d, 0
    r8 = t170;

    // 0x1808c8f4f: and edi, r8d
    rdi = t171;

    // 0x1808c8f52: shl r8, 0x1d
    r8 = t172;

    // 0x1808c8f56: or rsi, r8
    rsi = t173;

    // 0x1808c8f59: shr r9, 0x3a
    r9 = t174;

    // 0x1808c8f60: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1808c8f75: adc r9b, 0
    r9 = t175;

    // 0x1808c8f88: and rax, rsi
    rax = t176;

    // 0x1808c8f8b: movzx esi, r9b
    rsi = t177;

    // 0x1808c8f8f: shl rsi, 0x3a
    rsi = t178;

    // 0x1808c8f93: or rax, rsi
    rax = t179;

    // 0x1808c8fa7: mov r8, qword ptr [rbp - 0x110]
    r8 = v3355;

    // 0x1808c8fae: mov rsi, r8
    rsi = v6834;

    // 0x1808c8fb1: sub rsi, rax
    rsi = t180;

    // 0x1808c8fb4: add rdi, rsi
    rdi = t181;

    // 0x1808c8fb7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5388;

    // 0x1808c8fbb: or rsi, qword ptr [rbp - 0x18]
    rsi = v5204;

    // 0x1808c8fbf: imul rsi, rdi
    rsi = v6846;

    // 0x1808c8fc3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3677;

    // 0x1808c8fca: mov rdi, r9
    rdi = v6867;

    // 0x1808c8fcd: sub r9, r8
    r9 = t182;

    // 0x1808c8fd4: add r9, r8
    r9 = v6834;

    // 0x1808c8fd7: sub rdi, rax
    rdi = t183;

    // 0x1808c8fda: add rax, rsi
    rax = t184;

    // 0x1808c8fdd: sub r8, rax
    r8 = t185;

    // 0x1808c8fe4: sub rdi, r8
    rdi = v6891;

    // 0x1808c8fe7: sub rdi, rsi
    rdi = t186;

    // 0x1808c8fea: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3342;

    // 0x1808c8ff1: sub rsi, rax
    rsi = t187;

    // 0x1808c8ff4: sub rsi, r8
    rsi = v6937;

    // 0x1808c8ff7: add r8, rax
    r8 = v6899;

    // 0x1808c8ffe: sub rdi, rsi
    rdi = v6927;

    // 0x1808c9001: add r8, rsi
    r8 = v6953;

    // 0x1808c9008: add r8, rdi
    r8 = v6973;

    // 0x1808c9025: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3368;

    // 0x1808c902c: imul rax, rsi
    rax = t188;

    // 0x1808c9034: add rax, rsi
    rax = v7017;

    // 0x1808c903f: mov rax, qword ptr [rbp - 0x130]
    rax = v3383;

    // 0x1808c9046: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3396;

    // 0x1808c904d: sub rsi, rax
    rsi = t189;

    // 0x1808c9050: imul rsi, qword ptr [rbp - 8]
    rsi = v7050;

    // 0x1808c9055: add rsi, rax
    rsi = t190;

    // 0x1808c906a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3422;

    // 0x1808c9071: imul rax, rsi
    rax = t191;

    // 0x1808c9079: add rax, rsi
    rax = v7083;

    // 0x1808c90e2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x1808c90e8: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2881;

    // 0x1808c90f9: or rsi, r14
    rsi = v7288;

    // 0x1808c90fc: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3435;

    // 0x1808c9100: sub rdi, rax
    rdi = v7302;

    // 0x1808c9107: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4072;

    // 0x1808c910e: sub rsi, rax
    rsi = v7316;

    // 0x1808c9111: add rax, rdi
    rax = v7312;

    // 0x1808c9114: sub rsi, rdi
    rsi = v7318;

    // 0x1808c911b: add rsi, rax
    rsi = v7326;

    // 0x1808c9126: mov rax, qword ptr [rbp - 0x118]
    rax = v2867;

    // 0x1808c9137: imul rsi, rax
    rsi = t192;

    // 0x1808c913f: add rsi, rax
    rsi = v7365;

    // 0x1808c9186: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t193;

    // 0x1808c9198: add rax, rdx
    rax = t194;

    // 0x1808c919b: imul rax, qword ptr [rbp - 0x18]
    rax = v7446;

    // 0x1808c91a0: sub rdx, rax
    rdx = t195;

    // 0x1808c91ad: add rsi, rdx
    rsi = t196;

    // 0x1808c91b5: sub rdx, rsi
    rdx = v7458;

    // 0x1808c91c2: add rdi, rdx
    rdi = t197;

    // 0x1808c91ca: sub rdx, rdi
    rdx = v7480;

    // 0x1808c91d7: add r8, rdx
    r8 = t198;

    // 0x1808c91de: sub rdx, r8
    rdx = v7502;

    // 0x1808c91eb: add r9, rdx
    r9 = t199;

    // 0x1808c91f3: sub rdx, r9
    rdx = v7524;

    // 0x1808c9200: add r10, rdx
    r10 = t200;

    // 0x1808c9207: add rax, qword ptr [rbp - 0x140]
    rax = t201;

    // 0x1808c920e: add rax, rsi
    rax = v7568;

    // 0x1808c9211: add rax, rdi
    rax = v7576;

    // 0x1808c9214: add rax, r8
    rax = v7584;

    // 0x1808c9217: add rax, r9
    rax = v7592;

    // 0x1808c921a: add rax, r10
    rax = v7600;

    // 0x1808c9227: add rdx, rax
    rdx = t202;

    // 0x1808c922a: add rdx, r13
    rdx = t203;

    // 0x1808c9234: pop rbp
    rbp = v2057;

    // 0x1803e3a54: mov rsp, r12
    rsp = v6743;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6637;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6560;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6625;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6985;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6883;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7027;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7062;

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
    r13 = v7093;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7346;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7377;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7666;

    // 0x180019c53: mov rbp, rdx
    rbp = v7676;

    // 0x180019c56: mov rsi, rcx
    rsi = v7674;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4935;

    // 0x180019c6b: mov rdi, r9
    rdi = v7688;

    // 0x180019c6e: imul rdi, rdx
    rdi = t204;

    // 0x180019c72: mov r8, rdi
    r8 = v7854;

    // 0x180019c75: shr r8, 0x20
    r8 = t205;

    // 0x180019c79: mov rcx, rdi
    rcx = v7854;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t206;

    // 0x180019c80: shr r8, cl
    r8 = t207;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7893;

    // 0x180019c97: sub rcx, r12
    rcx = v7895;

    // 0x180019ca3: xor rdi, r8
    rdi = t208;

    // 0x180019ca6: imul rdi, rdx
    rdi = t209;

    // 0x180019caa: xor rdi, r9
    rdi = t210;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7891;

    // 0x180019cb8: sub rcx, r13
    rcx = v7945;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7848;

    // 0x180019cc4: sub rax, r13
    rax = v7893;

    // 0x180019cd1: imul rcx, rdi
    rcx = t211;

    // 0x180019cdf: xor r15, rcx
    r15 = t212;

    // 0x180019ce7: mov rbp, rax
    rbp = v7968;

    // 0x180019cea: mov ecx, r15d
    rcx = t213;

    // 0x180019cfa: imul rcx, rdi
    rcx = t214;

    // 0x180019d08: xor rdx, rcx
    rdx = t215;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8022;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8029;

    // 0x180019d11: add rbp, rax
    rbp = v7968;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7966;

    // 0x180019d23: cmova rbp, rdx
    rbp = t216;

    // 0x180019d31: imul rax, rdi
    rax = t217;

    // 0x180019d44: xor rcx, r9
    rcx = t218;

    // 0x180019d47: xor rcx, rax
    rcx = t219;

    // 0x180019d54: imul rax, rdi
    rax = t220;

    // 0x180019d5f: sub r8, rax
    r8 = t221;

    // 0x180019d62: mov rdx, rbp
    rdx = v8075;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee7f = t229;
    *(uint8_t*)0x7fff001fee7e = t230;
    *(uint8_t*)0x7fff001fee7d = t231;
    *(uint8_t*)0x7fff001fee7c = t232;
    *(uint8_t*)0x7fff001fee7b = t233;
    *(uint8_t*)0x7fff001fee7a = t234;
    *(uint8_t*)0x7fff001fee79 = t235;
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
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001feebf = t243;
    *(uint8_t*)0x7fff001feebe = t244;
    *(uint8_t*)0x7fff001feebd = t245;
    *(uint8_t*)0x7fff001feebc = t246;
    *(uint8_t*)0x7fff001feebb = t247;
    *(uint8_t*)0x7fff001feeba = t248;
    *(uint8_t*)0x7fff001feeb9 = t249;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t250;
    *(uint8_t*)0x7fff001feec6 = t251;
    *(uint8_t*)0x7fff001feec5 = t252;
    *(uint8_t*)0x7fff001feec4 = t253;
    *(uint8_t*)0x7fff001feec3 = t254;
    *(uint8_t*)0x7fff001feec2 = t255;
    *(uint8_t*)0x7fff001feec1 = t256;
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
    *(uint8_t*)0x7fff001feee7 = t257;
    *(uint8_t*)0x7fff001feee6 = t258;
    *(uint8_t*)0x7fff001feee5 = t259;
    *(uint8_t*)0x7fff001feee4 = t260;
    *(uint8_t*)0x7fff001feee3 = t261;
    *(uint8_t*)0x7fff001feee2 = t262;
    *(uint8_t*)0x7fff001feee1 = t263;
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
    *(uint8_t*)0x7fff001feeff = t264;
    *(uint8_t*)0x7fff001feefe = t265;
    *(uint8_t*)0x7fff001feefd = t266;
    *(uint8_t*)0x7fff001feefc = t267;
    *(uint8_t*)0x7fff001feefb = t268;
    *(uint8_t*)0x7fff001feefa = t269;
    *(uint8_t*)0x7fff001feef9 = t270;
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
    *(uint8_t*)0x7fff001fef0f = t271;
    *(uint8_t*)0x7fff001fef0e = t272;
    *(uint8_t*)0x7fff001fef0d = t273;
    *(uint8_t*)0x7fff001fef0c = t274;
    *(uint8_t*)0x7fff001fef0b = t275;
    *(uint8_t*)0x7fff001fef0a = t276;
    *(uint8_t*)0x7fff001fef09 = t277;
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
    *(uint8_t*)0x7fff001fef37 = t278;
    *(uint8_t*)0x7fff001fef36 = t279;
    *(uint8_t*)0x7fff001fef35 = t280;
    *(uint8_t*)0x7fff001fef34 = t281;
    *(uint8_t*)0x7fff001fef33 = t282;
    *(uint8_t*)0x7fff001fef32 = t283;
    *(uint8_t*)0x7fff001fef31 = t284;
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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef7f = t292;
    *(uint8_t*)0x7fff001fef7e = t293;
    *(uint8_t*)0x7fff001fef7d = t294;
    *(uint8_t*)0x7fff001fef7c = t295;
    *(uint8_t*)0x7fff001fef7b = t296;
    *(uint8_t*)0x7fff001fef7a = t297;
    *(uint8_t*)0x7fff001fef79 = t298;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t299;
    *(uint8_t*)0x7fff001fefbe = t300;
    *(uint8_t*)0x7fff001fefbd = t301;
    *(uint8_t*)0x7fff001fefbc = t302;
    *(uint8_t*)0x7fff001fefbb = t303;
    *(uint8_t*)0x7fff001fefba = t304;
    *(uint8_t*)0x7fff001fefb9 = t305;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180397f43: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180872985: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180872996: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808c828f: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808c82c0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xedc7e31f106eb95a;

    // 0x1808c82c9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x1808c82d9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfdf1f2ee857489e0;

    // 0x1808c82df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x1808c82f5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfdf1f2ee857489df;

    // 0x1808c8301: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2881;

    // 0x1808c83aa: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t306;
    *(uint8_t*)0x7fff001fedce = t307;
    *(uint8_t*)0x7fff001fedcd = t308;
    *(uint8_t*)0x7fff001fedcc = t309;
    *(uint8_t*)0x7fff001fedcb = t310;
    *(uint8_t*)0x7fff001fedca = t311;
    *(uint8_t*)0x7fff001fedc9 = t312;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1808c83d0: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t313;
    *(uint8_t*)0x7fff001fee2e = t314;
    *(uint8_t*)0x7fff001fee2d = t315;
    *(uint8_t*)0x7fff001fee2c = t316;
    *(uint8_t*)0x7fff001fee2b = t317;
    *(uint8_t*)0x7fff001fee2a = t318;
    *(uint8_t*)0x7fff001fee29 = t319;
    *(uint64_t*)0x7fff001fee28 = v2998;

    // 0x1808c8422: cmp r10, rax
    *(bytes<0>*)<sym> = t320;

    // 0x1808c842d: and ecx, edx
    *(bytes<0>*)<sym> = t321;

    // 0x1808c842f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t322;
    *(uint8_t*)0x7fff001fed96 = t323;
    *(uint8_t*)0x7fff001fed95 = t324;
    *(uint8_t*)0x7fff001fed94 = t325;
    *(uint8_t*)0x7fff001fed93 = t326;
    *(uint8_t*)0x7fff001fed92 = t327;
    *(uint8_t*)0x7fff001fed91 = t328;
    *(uint64_t*)0x7fff001fed90 = v3249;

    // 0x1808c8444: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1808c8450: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t329;
    *(uint8_t*)0x7fff001fecf6 = t330;
    *(uint8_t*)0x7fff001fecf5 = t331;
    *(uint8_t*)0x7fff001fecf4 = t332;
    *(uint8_t*)0x7fff001fecf3 = t333;
    *(uint8_t*)0x7fff001fecf2 = t334;
    *(uint8_t*)0x7fff001fecf1 = t335;
    *(uint64_t*)0x7fff001fecf0 = v3284;

    // 0x1808c845b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb3;
    *(uint8_t*)0x7fff001fed9e = 0x3a;
    *(uint8_t*)0x7fff001fed9d = 0x58;
    *(uint8_t*)0x7fff001fed9c = 0xf3;
    *(uint8_t*)0x7fff001fed9b = 0xd2;
    *(uint8_t*)0x7fff001fed9a = 0xc4;
    *(uint8_t*)0x7fff001fed99 = 0x57;
    *(uint64_t*)0x7fff001fed98 = v3303;

    // 0x1808c8467: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t336;
    *(uint8_t*)0x7fff001fedbe = t337;
    *(uint8_t*)0x7fff001fedbd = t338;
    *(uint8_t*)0x7fff001fedbc = t339;
    *(uint8_t*)0x7fff001fedbb = t340;
    *(uint8_t*)0x7fff001fedba = t341;
    *(uint8_t*)0x7fff001fedb9 = t342;
    *(uint64_t*)0x7fff001fedb8 = v3316;

    // 0x1808c8470: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t343;
    *(uint8_t*)0x7fff001fedb6 = t344;
    *(uint8_t*)0x7fff001fedb5 = t345;
    *(uint8_t*)0x7fff001fedb4 = t346;
    *(uint8_t*)0x7fff001fedb3 = t347;
    *(uint8_t*)0x7fff001fedb2 = t348;
    *(uint8_t*)0x7fff001fedb1 = t349;
    *(uint64_t*)0x7fff001fedb0 = v3329;

    // 0x1808c847c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t350;
    *(uint8_t*)0x7fff001fedae = t351;
    *(uint8_t*)0x7fff001fedad = t352;
    *(uint8_t*)0x7fff001fedac = t353;
    *(uint8_t*)0x7fff001fedab = t354;
    *(uint8_t*)0x7fff001fedaa = t355;
    *(uint8_t*)0x7fff001feda9 = t356;
    *(uint64_t*)0x7fff001feda8 = v3342;

    // 0x1808c848b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t357;
    *(uint8_t*)0x7fff001fed26 = t358;
    *(uint8_t*)0x7fff001fed25 = t359;
    *(uint8_t*)0x7fff001fed24 = t360;
    *(uint8_t*)0x7fff001fed23 = t361;
    *(uint8_t*)0x7fff001fed22 = t362;
    *(uint8_t*)0x7fff001fed21 = t363;
    *(uint64_t*)0x7fff001fed20 = v3355;

    // 0x1808c849a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t364;
    *(uint8_t*)0x7fff001fed16 = t365;
    *(uint8_t*)0x7fff001fed15 = t366;
    *(uint8_t*)0x7fff001fed14 = t367;
    *(uint8_t*)0x7fff001fed13 = t368;
    *(uint8_t*)0x7fff001fed12 = t369;
    *(uint8_t*)0x7fff001fed11 = t370;
    *(uint64_t*)0x7fff001fed10 = v3368;

    // 0x1808c84b1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t371;
    *(uint8_t*)0x7fff001fed06 = t372;
    *(uint8_t*)0x7fff001fed05 = t373;
    *(uint8_t*)0x7fff001fed04 = t374;
    *(uint8_t*)0x7fff001fed03 = t375;
    *(uint8_t*)0x7fff001fed02 = t376;
    *(uint8_t*)0x7fff001fed01 = t377;
    *(uint64_t*)0x7fff001fed00 = v3383;

    // 0x1808c84c0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t378;
    *(uint8_t*)0x7fff001fed0e = t379;
    *(uint8_t*)0x7fff001fed0d = t380;
    *(uint8_t*)0x7fff001fed0c = t381;
    *(uint8_t*)0x7fff001fed0b = t382;
    *(uint8_t*)0x7fff001fed0a = t383;
    *(uint8_t*)0x7fff001fed09 = t384;
    *(uint64_t*)0x7fff001fed08 = v3396;

    // 0x1808c84cf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t385;
    *(uint8_t*)0x7fff001fedc6 = t386;
    *(uint8_t*)0x7fff001fedc5 = t387;
    *(uint8_t*)0x7fff001fedc4 = t388;
    *(uint8_t*)0x7fff001fedc3 = t389;
    *(uint8_t*)0x7fff001fedc2 = t390;
    *(uint8_t*)0x7fff001fedc1 = t391;
    *(uint64_t*)0x7fff001fedc0 = v3409;

    // 0x1808c84db: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t392;
    *(uint8_t*)0x7fff001fecfe = t393;
    *(uint8_t*)0x7fff001fecfd = t394;
    *(uint8_t*)0x7fff001fecfc = t395;
    *(uint8_t*)0x7fff001fecfb = t396;
    *(uint8_t*)0x7fff001fecfa = t397;
    *(uint8_t*)0x7fff001fecf9 = t398;
    *(uint64_t*)0x7fff001fecf8 = v3422;

    // 0x1808c84ea: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3435;

    // 0x1808c8520: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t399;
    *(uint8_t*)0x7fff001fed1e = t400;
    *(uint8_t*)0x7fff001fed1d = t401;
    *(uint8_t*)0x7fff001fed1c = t402;
    *(uint8_t*)0x7fff001fed1b = t403;
    *(uint8_t*)0x7fff001fed1a = t404;
    *(uint8_t*)0x7fff001fed19 = t405;
    *(uint64_t*)0x7fff001fed18 = v2867;

    // 0x1808c854a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3381;

    // 0x1808c8592: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xbd;
    *(uint8_t*)0x7fff001fee0e = 0xba;
    *(uint8_t*)0x7fff001fee0d = 0x7;
    *(uint8_t*)0x7fff001fee0c = 0x70;
    *(uint8_t*)0x7fff001fee0b = 0x9d;
    *(uint8_t*)0x7fff001fee0a = 0xea;
    *(uint8_t*)0x7fff001fee09 = 0x41;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1808c85e3: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xe2;
    *(uint8_t*)0x7fff001fed3e = 0x76;
    *(uint8_t*)0x7fff001fed3d = 0x9e;
    *(uint8_t*)0x7fff001fed3c = 0x28;
    *(uint8_t*)0x7fff001fed3b = 0x51;
    *(uint8_t*)0x7fff001fed3a = 0x48;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v3677;

    // 0x1808c860d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3745;

    // 0x1808c862a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t406;
    *(uint8_t*)0x7fff001fed4e = t407;
    *(uint8_t*)0x7fff001fed4d = t408;
    *(uint8_t*)0x7fff001fed4c = t409;
    *(uint8_t*)0x7fff001fed4b = t410;
    *(uint8_t*)0x7fff001fed4a = t411;
    *(uint8_t*)0x7fff001fed49 = t412;
    *(uint64_t*)0x7fff001fed48 = v3777;

    // 0x1808c8666: imul edx, dword ptr [rbp - 0x88], 0xf8051c2d
    *(bytes<0>*)<sym> = t413;

    // 0x1808c8670: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1808c8677: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c8682: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v3896;

    // 0x1808c868a: mov qword ptr [r9 + rsi], rax
    *(uint8_t*)0x7fff001fed8f = t421;
    *(uint8_t*)0x7fff001fed8e = t422;
    *(uint8_t*)0x7fff001fed8d = t423;
    *(uint8_t*)0x7fff001fed8c = t424;
    *(uint8_t*)0x7fff001fed8b = t425;
    *(uint8_t*)0x7fff001fed8a = t426;
    *(uint8_t*)0x7fff001fed89 = t427;
    *(uint64_t*)0x7fff001fed88 = v3911;

    // 0x1808c8693: mov dword ptr [r11 + rsi], edx
    *(uint8_t*)0x7fff001fed8b = t428;
    *(uint8_t*)0x7fff001fed8a = t429;
    *(uint8_t*)0x7fff001fed89 = t430;
    *(uint32_t*)0x7fff001fed88 = v3867;

    // 0x1808c869a: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1808c86b4: mov dword ptr [rbp - 0x3c], r12d
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1808c86bb: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1808c86c4: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1808c86d1: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1808c86de: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1808c86e7: movzx eax, word ptr [r15 + rsi]
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x1808c86ec: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t433;
    *(uint8_t*)0x7fff001fed36 = t434;
    *(uint8_t*)0x7fff001fed35 = t435;
    *(uint8_t*)0x7fff001fed34 = t436;
    *(uint8_t*)0x7fff001fed33 = t437;
    *(uint8_t*)0x7fff001fed32 = t438;
    *(uint8_t*)0x7fff001fed31 = t430;
    *(uint64_t*)0x7fff001fed30 = v4072;

    // 0x1808c86ff: mov word ptr [r10 + r8], ax
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint16_t*)0x7fff001fed88 = 0x0;

    // 0x1808c8762: mov dword ptr [rbp - 0x34], edi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1808c8767: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1808c8783: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x75e624e73c40dcc0;

    // 0x1808c87b3: and r8d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x1808c87b6: lea edx, [rcx + 8]
    *(bytes<0>*)<sym> = t440;

    // 0x1808c87be: and ecx, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x1808c87c7: mov r14d, r10d
    *(bytes<0>*)<sym> = t442;

    // 0x1808c87ca: and r14d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x1808c87cd: cmp ecx, r8d
    *(bytes<0>*)<sym> = t444;

    // 0x1808c87d0: adc r10d, 0
    *(bytes<0>*)<sym> = t445;

    // 0x1808c87d4: and ebx, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x1808c87e5: cmp ebx, r14d
    *(bytes<0>*)<sym> = t447;

    // 0x1808c8801: movzx ecx, r10w
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x1808c881c: and edx, esi
    *(bytes<0>*)<sym> = t450;

    // 0x1808c8822: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = v3914;
    *(uint8_t*)0x7fff001fed56 = v3915;
    *(uint8_t*)0x7fff001fed55 = v3916;
    *(uint8_t*)0x7fff001fed54 = v3917;
    *(uint8_t*)0x7fff001fed53 = v3933;
    *(uint8_t*)0x7fff001fed52 = v3934;
    *(uint8_t*)0x7fff001fed51 = v4108;
    *(uint64_t*)0x7fff001fed50 = v4302;

    // 0x1808c8832: cmp edx, 8
    *(bytes<0>*)<sym> = t451;

    // 0x1808c8839: add ecx, esi
    *(bytes<0>*)<sym> = t452;

    // 0x1808c884e: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t453;

    // 0x1808c8857: and ebx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x1808c8859: add ebx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1808c889a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x4e;
    *(uint8_t*)0x7fff001fed46 = 0xfd;
    *(uint8_t*)0x7fff001fed45 = 0xb2;
    *(uint8_t*)0x7fff001fed44 = 0xee;
    *(uint8_t*)0x7fff001fed43 = 0xa6;
    *(uint8_t*)0x7fff001fed42 = 0xa1;
    *(uint8_t*)0x7fff001fed41 = 0x18;
    *(uint64_t*)0x7fff001fed40 = v4647;

    // 0x1808c8966: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x61;
    *(uint8_t*)0x7fff001fed66 = 0x9f;
    *(uint8_t*)0x7fff001fed65 = 0xa7;
    *(uint8_t*)0x7fff001fed64 = 0x95;
    *(uint8_t*)0x7fff001fed63 = 0x64;
    *(uint8_t*)0x7fff001fed62 = 0x4c;
    *(uint8_t*)0x7fff001fed61 = 0xeb;
    *(uint64_t*)0x7fff001fed60 = v4869;

    // 0x1808c8a89: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5204;

    // 0x1808c8ae3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8932c2331997bb21;

    // 0x1808c8af4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5329;

    // 0x1808c8b2d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5388;

    // 0x1808c8b3b: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xc0;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0xf7;
    *(uint8_t*)0x7fff001fed5c = 0xa6;
    *(uint8_t*)0x7fff001fed5b = 0x7a;
    *(uint8_t*)0x7fff001fed5a = 0x99;
    *(uint8_t*)0x7fff001fed59 = 0x9a;
    *(uint64_t*)0x7fff001fed58 = v5417;

    // 0x1808c8bd5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5600;

    // 0x1808c8bf2: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5640;

    // 0x1808c8c25: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4935;

    // 0x1808c8c45: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5740;

    // 0x1808c8c93: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x12b4906332a4e8e1;

    // 0x1808c8c9a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5851;

    // 0x1808c8cd6: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5910;

    // 0x1808c8dcf: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6196;

    // 0x1808c8e17: cmp r12, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x1808c8f1a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6603;

    // 0x1808c8f31: mov ebx, r9d
    *(bytes<0>*)<sym> = t457;

    // 0x1808c8f34: and ebx, edi
    *(bytes<0>*)<sym> = t458;

    // 0x1808c8f36: lea esi, [r9 + 0x20]
    *(bytes<0>*)<sym> = t459;

    // 0x1808c8f3a: and esi, edi
    *(bytes<0>*)<sym> = t460;

    // 0x1808c8f43: mov r12d, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x1808c8f46: and r12d, edi
    *(bytes<0>*)<sym> = t462;

    // 0x1808c8f49: cmp esi, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x1808c8f4b: adc r8d, 0
    *(bytes<0>*)<sym> = t464;

    // 0x1808c8f4f: and edi, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1808c8f5d: cmp edi, r12d
    *(bytes<0>*)<sym> = t466;

    // 0x1808c8f67: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t467;
    *(uint8_t*)0x7fff001fee46 = t468;
    *(uint8_t*)0x7fff001fee45 = t469;
    *(uint8_t*)0x7fff001fee44 = t470;
    *(uint8_t*)0x7fff001fee43 = t471;
    *(uint8_t*)0x7fff001fee42 = t472;
    *(uint8_t*)0x7fff001fee41 = t473;
    *(uint64_t*)0x7fff001fee40 = v6443;

    // 0x1808c8f6b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v6637;

    // 0x1808c8f70: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t481;
    *(uint8_t*)0x7fff001fee7e = t482;
    *(uint8_t*)0x7fff001fee7d = t483;
    *(uint8_t*)0x7fff001fee7c = t484;
    *(uint8_t*)0x7fff001fee7b = t485;
    *(uint8_t*)0x7fff001fee7a = t486;
    *(uint8_t*)0x7fff001fee79 = t487;
    *(uint64_t*)0x7fff001fee78 = v6560;

    // 0x1808c8f79: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v6625;

    // 0x1808c8f8b: movzx esi, r9b
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x1808c900b: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t497;
    *(uint8_t*)0x7fff001feec6 = t498;
    *(uint8_t*)0x7fff001feec5 = t499;
    *(uint8_t*)0x7fff001feec4 = t500;
    *(uint8_t*)0x7fff001feec3 = t501;
    *(uint8_t*)0x7fff001feec2 = t502;
    *(uint8_t*)0x7fff001feec1 = t503;
    *(uint64_t*)0x7fff001feec0 = v6985;

    // 0x1808c9013: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t504;
    *(uint8_t*)0x7fff001feee6 = t505;
    *(uint8_t*)0x7fff001feee5 = t506;
    *(uint8_t*)0x7fff001feee4 = t507;
    *(uint8_t*)0x7fff001feee3 = t508;
    *(uint8_t*)0x7fff001feee2 = t509;
    *(uint8_t*)0x7fff001feee1 = t510;
    *(uint64_t*)0x7fff001feee0 = v6883;

    // 0x1808c9037: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t511;
    *(uint8_t*)0x7fff001feefe = t512;
    *(uint8_t*)0x7fff001feefd = t513;
    *(uint8_t*)0x7fff001feefc = t514;
    *(uint8_t*)0x7fff001feefb = t515;
    *(uint8_t*)0x7fff001feefa = t516;
    *(uint8_t*)0x7fff001feef9 = t517;
    *(uint64_t*)0x7fff001feef8 = v7027;

    // 0x1808c9058: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t518;
    *(uint8_t*)0x7fff001fef0e = t519;
    *(uint8_t*)0x7fff001fef0d = t520;
    *(uint8_t*)0x7fff001fef0c = t521;
    *(uint8_t*)0x7fff001fef0b = t522;
    *(uint8_t*)0x7fff001fef0a = t523;
    *(uint8_t*)0x7fff001fef09 = t524;
    *(uint64_t*)0x7fff001fef08 = v7062;

    // 0x1808c907c: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t525;
    *(uint8_t*)0x7fff001fef7e = t526;
    *(uint8_t*)0x7fff001fef7d = t527;
    *(uint8_t*)0x7fff001fef7c = t528;
    *(uint8_t*)0x7fff001fef7b = t529;
    *(uint8_t*)0x7fff001fef7a = t530;
    *(uint8_t*)0x7fff001fef79 = t531;
    *(uint64_t*)0x7fff001fef78 = v7093;

    // 0x1808c90ba: cmp dword ptr [rbp - 0x48], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c90c7: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c911e: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7346;

    // 0x1808c9142: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t532;
    *(uint8_t*)0x7fff001fefbe = t533;
    *(uint8_t*)0x7fff001fefbd = t534;
    *(uint8_t*)0x7fff001fefbc = t535;
    *(uint8_t*)0x7fff001fefbb = t536;
    *(uint8_t*)0x7fff001fefba = t537;
    *(uint8_t*)0x7fff001fefb9 = t538;
    *(uint64_t*)0x7fff001fefb8 = v7377;

    // 0x1808c9154: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7396;

    // 0x1808c9174: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7419;

    // 0x1803e3a57: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1803e3a5c;

    // 0x1803e3a64: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x1803e3a69;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t539;
    *(uint8_t*)0x7fff001feff6 = t540;
    *(uint8_t*)0x7fff001feff5 = t541;
    *(uint8_t*)0x7fff001feff4 = t542;
    *(uint8_t*)0x7fff001feff3 = t543;
    *(uint8_t*)0x7fff001feff2 = t544;
    *(uint8_t*)0x7fff001feff1 = t545;
    *(uint64_t*)0x7fff001feff0 = v7682;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t546;
    *(uint8_t*)0x7fff001fefee = t547;
    *(uint8_t*)0x7fff001fefed = t548;
    *(uint8_t*)0x7fff001fefec = t549;
    *(uint8_t*)0x7fff001fefeb = t550;
    *(uint8_t*)0x7fff001fefea = t551;
    *(uint8_t*)0x7fff001fefe9 = t552;
    *(uint64_t*)0x7fff001fefe8 = v7686;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t553;
    *(uint8_t*)0x7fff001fefe6 = t554;
    *(uint8_t*)0x7fff001fefe5 = t555;
    *(uint8_t*)0x7fff001fefe4 = t556;
    *(uint8_t*)0x7fff001fefe3 = t557;
    *(uint8_t*)0x7fff001fefe2 = t558;
    *(uint8_t*)0x7fff001fefe1 = t559;
    *(uint64_t*)0x7fff001fefe0 = v7706;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7696;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t560;
    *(uint8_t*)0x7fff001fefd6 = t561;
    *(uint8_t*)0x7fff001fefd5 = t562;
    *(uint8_t*)0x7fff001fefd4 = t563;
    *(uint8_t*)0x7fff001fefd3 = t564;
    *(uint8_t*)0x7fff001fefd2 = t565;
    *(uint8_t*)0x7fff001fefd1 = t566;
    *(uint64_t*)0x7fff001fefd0 = v7702;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t567;
    *(uint8_t*)0x7fff001fefce = t568;
    *(uint8_t*)0x7fff001fefcd = t569;
    *(uint8_t*)0x7fff001fefcc = t570;
    *(uint8_t*)0x7fff001fefcb = t571;
    *(uint8_t*)0x7fff001fefca = t572;
    *(uint8_t*)0x7fff001fefc9 = t573;
    *(uint64_t*)0x7fff001fefc8 = v7660;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t574;
    *(uint8_t*)0x7fff001fefc6 = t575;
    *(uint8_t*)0x7fff001fefc5 = t576;
    *(uint8_t*)0x7fff001fefc4 = t577;
    *(uint8_t*)0x7fff001fefc3 = t578;
    *(uint8_t*)0x7fff001fefc2 = t579;
    *(uint8_t*)0x7fff001fefc1 = t580;
    *(uint64_t*)0x7fff001fefc0 = v7716;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t581;
    *(uint8_t*)0x7fff001fefbe = t582;
    *(uint8_t*)0x7fff001fefbd = t583;
    *(uint8_t*)0x7fff001fefbc = t584;
    *(uint8_t*)0x7fff001fefbb = t585;
    *(uint8_t*)0x7fff001fefba = t586;
    *(uint8_t*)0x7fff001fefb9 = t587;
    *(uint64_t*)0x7fff001fefb8 = v7694;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7848;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7848;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t588;
    *(uint8_t*)0x7fff001fefb6 = t589;
    *(uint8_t*)0x7fff001fefb5 = t590;
    *(uint8_t*)0x7fff001fefb4 = t591;
    *(uint8_t*)0x7fff001fefb3 = t592;
    *(uint8_t*)0x7fff001fefb2 = t593;
    *(uint8_t*)0x7fff001fefb1 = t594;
    *(uint64_t*)0x7fff001fefb0 = v7842;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7947;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t595;
    *(uint8_t*)0x7fff001fef86 = t596;
    *(uint8_t*)0x7fff001fef85 = t597;
    *(uint8_t*)0x7fff001fef84 = t598;
    *(uint8_t*)0x7fff001fef83 = t599;
    *(uint8_t*)0x7fff001fef82 = t600;
    *(uint8_t*)0x7fff001fef81 = t601;
    *(uint64_t*)0x7fff001fef80 = v7844;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7966;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t604;
    *(uint8_t*)0x7fff001fefa6 = t605;
    *(uint8_t*)0x7fff001fefa5 = t606;
    *(uint8_t*)0x7fff001fefa4 = t607;
    *(uint8_t*)0x7fff001fefa3 = t608;
    *(uint8_t*)0x7fff001fefa2 = t609;
    *(uint8_t*)0x7fff001fefa1 = t610;
    *(uint64_t*)0x7fff001fefa0 = v7688;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;
```
