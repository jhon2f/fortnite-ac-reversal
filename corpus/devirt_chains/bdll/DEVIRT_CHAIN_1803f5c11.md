# Devirtualized pseudocode — chain bdll_1803f5c11

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5c11` |
| seed | `0xe4201667befc9926` |
| insns_emulated | `4000` |
| expected_insns | `1348` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808a88` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1329 |
| raw mem_writes | 6485 |
| stmts after lifting | 7814 |
| constant-only writes before fold | 6583 |
| constant-only writes after fold  | 6583 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 6019 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808a8a
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2824)
    t2 = (v2893 ^ v2891)
    t3 = (v2895 * v2891)
    t4 = (v2906 >> 0x3c)
    t5 = (v2915 >> 0x20)
    t6 = (v2917 >> (zext<64>(extract<7:0>(v2908)) & 0x3f))
    t7 = (v2924 ^ v2902)
    t8 = (v2931 * v2891)
    t9 = (v2944 ^ v2942)
   t10 = (v2946 * v2942)
   t11 = (v2957 >> 0x3c)
   t12 = (v2966 >> 0x20)
   t13 = (v2968 >> (zext<64>(extract<7:0>(v2959)) & 0x3f))
   t14 = (v2975 ^ v2953)
   t15 = (v2993 - v2857)
   t16 = (v2984 * v2942)
   t17 = (v3013 ^ v2938)
   t18 = (v3024 ^ v3017)
   t19 = concat(0x0, ((v3038 == 1) ? 0x1 : 0x0))
   t20 = (v3055 ^ v3053)
   t21 = (v3057 * v3053)
   t22 = (v3068 >> 0x3c)
   t23 = (v3077 >> 0x20)
   t24 = (v3079 >> (zext<64>(extract<7:0>(v3070)) & 0x3f))
   t25 = (v3086 ^ v3064)
   t26 = (v3093 * v3053)
   t27 = (v3100 ^ v2938)
   t28 = (v3111 ^ v3104)
   t29 = (v2805 ^ v3120)
   t30 = (v3122 * v3120)
   t31 = (v3133 >> 0x3c)
   t32 = (v3142 >> 0x20)
   t33 = (v3144 >> (zext<64>(extract<7:0>(v3135)) & 0x3f))
   t34 = (v3151 ^ v3129)
   t35 = (v3158 * v3120)
   t36 = (v3165 ^ v2938)
   t37 = (v3176 ^ v3169)
   t38 = (v3178 | v3113)
   t39 = (v3033 | v3185)
   t40 = concat(0x0, ((v3215 == 0) ? 0x1 : 0x0))
   t41 = zext<?>(v3219)
   t42 = (v3231 * v3220)
   t43 = (v3233 + v2234)
   t44 = (v2857 + v3256)
   t45 = (v3549 ^ v3547)
   t46 = (v3551 * v3547)
   t47 = (v3562 >> 0x3c)
   t48 = (v3571 >> 0x20)
   t49 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t50 = (v3580 ^ v3558)
   t51 = (v3602 * v3547)
   t52 = (v3615 ^ v3613)
   t53 = (v3617 * v3613)
   t54 = (v3628 >> 0x3c)
   t55 = (v3637 >> 0x20)
   t56 = (v3639 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
   t57 = (v3646 ^ v3624)
   t58 = (v3653 * v3613)
   t59 = (v3660 ^ v3609)
   t60 = (v3673 ^ v3671)
   t61 = (v3675 * v3671)
   t62 = (v3686 >> 0x3c)
   t63 = (v3695 >> 0x20)
   t64 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t65 = (v3711 ^ v3664)
   t66 = (v3704 ^ v3682)
   t67 = (v3720 * v3671)
   t68 = (v3727 ^ v3609)
   t69 = (v3738 ^ v3731)
   t70 = (v3749 * v3220)
   t71 = (v3229 * v3220)
   t72 = (v3802 + v3785)
   t73 = (v3740 | v3713)
   t74 = concat(0x0, ((v3834 == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, (((v3834 == 1) ? 0x1 : 0x0) & 0x1))
   t76 = (v3847 ^ v3845)
   t77 = (v3849 * v3845)
   t78 = (v3860 >> 0x3c)
   t79 = (v3869 >> 0x20)
   t80 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t81 = (v3878 ^ v3856)
   t82 = (v3885 * v3845)
   t83 = (v3892 ^ v3609)
   t84 = concat(0x0, ((v3911 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3918)
   t86 = zext<?>(v3921)
   t87 = (v3299 ^ v3942)
   t88 = (v3944 * v3942)
   t89 = (v3955 >> 0x3c)
   t90 = (v3964 >> 0x20)
   t91 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t92 = (v3973 ^ v3951)
   t93 = (v3980 * v3942)
   t94 = (v3987 ^ v3609)
   t95 = (v3998 + v3991)
   t96 = (v3785 - v3816)
   t97 = (v4000 + v4195)
   t98 = (v4203 * v3929)
   t99 = concat(extract<63:8>(v3929), 0x1)
  t100 = (v4195 - v4211)
  t101 = (v4258 + v4250)
  t102 = (v4250 + v4453)
  t103 = (v4471 - v4281)
  t104 = (v4523 + v4473)
  t105 = (v4550 - v4537)
  t106 = (v4552 + v4560)
  t107 = (v4894 + v4250)
  t108 = (v4901 - v4281)
  t109 = (v4933 + v4925)
  t110 = (v3768 + v3260)
  t111 = (v4943 + v3812)
  t112 = (v4951 + v4211)
  t113 = (v4959 + v4537)
  t114 = (v4983 + v4975)
  t115 = (v5016 - v2807)
  t116 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5058)
  t118 = (v5073 * v5075)
  t119 = (v5077 + v5095)
  t120 = (v5105 | v5112)
  t121 = (v5077 - v5099)
  t122 = (v5121 + v5129)
  t123 = (v5131 * v5112)
  t124 = (v5121 - v5133)
  t125 = (v5156 + v5148)
  t126 = (v5148 - v5166)
  t127 = (v5178 + v5170)
  t128 = (v5095 + v5194)
  t129 = (v5216 + v5129)
  t130 = (v5261 | v5254)
  t131 = (v5275 * v5268)
  t132 = (v5277 + v2807)
  t133 = (v5326 - v5319)
  t134 = (v5336 + v5328)
  t135 = (v5338 * v5268)
  t136 = (v5348 + v5356)
  t137 = (v5421 * v3303)
  t138 = (v5099 + v3237)
  t139 = (v5653 + v5133)
  t140 = (v5661 + v5166)
  t141 = (v5701 + v5693)
  t142 = (v5703 + v4997)
  t143 = (v5882 - v5880)
  t144 = (v5914 + v5892)
  t145 = (v6959 ^ v6957)
  t146 = (v6961 * v6957)
  t147 = (v6972 >> 0x3c)
  t148 = (v6981 >> 0x20)
  t149 = (v6983 >> (zext<64>(extract<7:0>(v6974)) & 0x3f))
  t150 = (v6990 ^ v6968)
  t151 = (v7019 * v6957)
  t152 = (v7030 ^ v7032)
  t153 = (v7034 * v7032)
  t154 = (v7045 >> 0x3c)
  t155 = (v7054 >> 0x20)
  t156 = (v7056 >> (zext<64>(extract<7:0>(v7047)) & 0x3f))
  t157 = (v7063 ^ v7041)
  t158 = (v7070 * v7032)
  t159 = (v7077 ^ v7026)
  t160 = (v7088 ^ v7090)
  t161 = (v7092 * v7090)
  t162 = (v7103 >> 0x3c)
  t163 = (v7112 >> 0x20)
  t164 = (v7114 >> (zext<64>(extract<7:0>(v7105)) & 0x3f))
  t165 = (v7128 ^ v7081)
  t166 = (v7121 ^ v7099)
  t167 = (v7137 * v7090)
  t168 = (v7144 ^ v7026)
  t169 = (v7155 ^ v7148)
  t170 = (v7157 | v7130)
  t171 = (v7171 ^ v7173)
  t172 = (v7175 * v7173)
  t173 = (v7186 >> 0x3c)
  t174 = (v7195 >> 0x20)
  t175 = (v7197 >> (zext<64>(extract<7:0>(v7188)) & 0x3f))
  t176 = (v7204 ^ v7182)
  t177 = (v7211 * v7173)
  t178 = (v7218 ^ v7026)
  t179 = (v7229 ^ v7222)
  t180 = (v7231 | v7164)
  t181 = concat(0x0, ((v7243 == 1) ? 0x1 : 0x0))
  t182 = (v7379 * v5429)
  t183 = (v7851 ^ v7853)
  t184 = (v7855 * v7853)
  t185 = (v7866 >> 0x3c)
  t186 = (v7875 >> 0x20)
  t187 = (v7877 >> (zext<64>(extract<7:0>(v7868)) & 0x3f))
  t188 = (v7884 ^ v7862)
  t189 = (v7891 * v7853)
  t190 = (v7898 ^ v7026)
  t191 = (v7958 + v7950)
  t192 = (v8000 + v7992)
  t193 = (v8065 >> 0x9)
  t194 = (v8085 - v8067)
  t195 = zext<?>(v8140)
  t196 = (v8145 | v8143)
  t197 = -(v8147)
  t198 = (v8154 + v8141)
  t199 = (v8162 + 0x1ff)
  t200 = (v8141 + v8143)
  t201 = concat(0x0, ((v8195 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v8211)
  t203 = (v8220 & v8170)
  t204 = (v8212 << 0x26)
  t205 = (v8222 | v8229)
  t206 = (v7444 - v8236)
  t207 = (v8374 - v8236)
  t208 = (v8397 + v8389)
  t209 = -(v8540)
  t210 = (v8757 - v8750)
  t211 = (v8767 + v8759)
  t212 = (v8966 - v8968)
  t213 = (v9332 + v9330)
  t214 = (v9354 + v9352)
  t215 = (v9431 + v9423)
  t216 = (v9449 + v9441)
  t217 = (v9576 + v8014)
  t218 = (v9790 << 0x9)
  t219 = (v9849 | v9626)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2049)
  t249 = extract<55:48>(v2049)
  t250 = extract<47:40>(v2049)
  t251 = extract<39:32>(v2049)
  t252 = extract<31:24>(v2049)
  t253 = extract<23:16>(v2049)
  t254 = extract<15:8>(v2049)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2051)
  t270 = extract<55:48>(v2051)
  t271 = extract<47:40>(v2051)
  t272 = extract<39:32>(v2051)
  t273 = extract<31:24>(v2051)
  t274 = extract<23:16>(v2051)
  t275 = extract<15:8>(v2051)
  t276 = extract<63:56>(v2247)
  t277 = extract<55:48>(v2247)
  t278 = extract<47:40>(v2247)
  t279 = extract<39:32>(v2247)
  t280 = extract<31:24>(v2247)
  t281 = extract<23:16>(v2247)
  t282 = extract<15:8>(v2247)
  t283 = extract<63:56>(v2058)
  t284 = extract<55:48>(v2058)
  t285 = extract<47:40>(v2058)
  t286 = extract<39:32>(v2058)
  t287 = extract<31:24>(v2058)
  t288 = extract<23:16>(v2058)
  t289 = extract<15:8>(v2058)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2807)
  t305 = extract<55:48>(v2807)
  t306 = extract<47:40>(v2807)
  t307 = extract<39:32>(v2807)
  t308 = extract<31:24>(v2807)
  t309 = extract<23:16>(v2807)
  t310 = extract<15:8>(v2807)
  t311 = extract<63:56>(v3185)
  t312 = extract<55:48>(v3185)
  t313 = extract<47:40>(v3185)
  t314 = extract<39:32>(v3185)
  t315 = extract<31:24>(v3185)
  t316 = extract<23:16>(v3185)
  t317 = extract<15:8>(v3185)
  t318 = (extract<31:0>(v3217) & 0x10cceaf)
  t319 = extract<63:56>(v3237)
  t320 = extract<55:48>(v3237)
  t321 = extract<47:40>(v3237)
  t322 = extract<39:32>(v3237)
  t323 = extract<31:24>(v3237)
  t324 = extract<23:16>(v3237)
  t325 = extract<15:8>(v3237)
  t326 = extract<63:56>(v3273)
  t327 = extract<55:48>(v3273)
  t328 = extract<47:40>(v3273)
  t329 = extract<39:32>(v3273)
  t330 = extract<31:24>(v3273)
  t331 = extract<23:16>(v3273)
  t332 = extract<15:8>(v3273)
  t333 = extract<63:56>(v3286)
  t334 = extract<55:48>(v3286)
  t335 = extract<47:40>(v3286)
  t336 = extract<39:32>(v3286)
  t337 = extract<31:24>(v3286)
  t338 = extract<23:16>(v3286)
  t339 = extract<15:8>(v3286)
  t340 = extract<63:56>(v3303)
  t341 = extract<55:48>(v3303)
  t342 = extract<47:40>(v3303)
  t343 = extract<39:32>(v3303)
  t344 = extract<31:24>(v3303)
  t345 = extract<23:16>(v3303)
  t346 = extract<15:8>(v3303)
  t347 = extract<63:56>(v3589)
  t348 = extract<55:48>(v3589)
  t349 = extract<47:40>(v3589)
  t350 = extract<39:32>(v3589)
  t351 = extract<31:24>(v3589)
  t352 = extract<23:16>(v3589)
  t353 = extract<15:8>(v3589)
  t354 = extract<63:56>(v3220)
  t355 = extract<55:48>(v3220)
  t356 = extract<47:40>(v3220)
  t357 = extract<39:32>(v3220)
  t358 = extract<31:24>(v3219)
  t359 = extract<23:16>(v3219)
  t360 = extract<15:8>(v3219)
  t361 = extract<63:56>(v3812)
  t362 = extract<55:48>(v3812)
  t363 = extract<47:40>(v3812)
  t364 = extract<39:32>(v3812)
  t365 = extract<31:24>(v3812)
  t366 = extract<23:16>(v3812)
  t367 = extract<15:8>(v3812)
  t368 = (v3896 - v3903)
  t369 = (((v3834 == 1) ? 0x1 : 0x0) & 0x1)
  t370 = zext<?>(v3917)
  t371 = (extract<31:0>(v3915) & v3918)
  t372 = extract<63:56>(v3922)
  t373 = extract<55:48>(v3922)
  t374 = extract<47:40>(v3922)
  t375 = extract<39:32>(v3922)
  t376 = extract<31:24>(v3921)
  t377 = extract<23:16>(v3921)
  t378 = extract<15:8>(v3921)
  t379 = extract<63:56>(v4211)
  t380 = extract<55:48>(v4211)
  t381 = extract<47:40>(v4211)
  t382 = extract<39:32>(v4211)
  t383 = extract<31:24>(v4211)
  t384 = extract<23:16>(v4211)
  t385 = extract<15:8>(v4211)
  t386 = extract<63:56>(v4537)
  t387 = extract<55:48>(v4537)
  t388 = extract<47:40>(v4537)
  t389 = extract<39:32>(v4537)
  t390 = extract<31:24>(v4537)
  t391 = extract<23:16>(v4537)
  t392 = extract<15:8>(v4537)
  t393 = extract<63:56>(v4997)
  t394 = extract<55:48>(v4997)
  t395 = extract<47:40>(v4997)
  t396 = extract<39:32>(v4997)
  t397 = extract<31:24>(v4997)
  t398 = extract<23:16>(v4997)
  t399 = extract<15:8>(v4997)
  t400 = (extract<31:0>(v5056) & extract<31:0>(v5054))
  t401 = extract<63:56>(v5133)
  t402 = extract<55:48>(v5133)
  t403 = extract<47:40>(v5133)
  t404 = extract<39:32>(v5133)
  t405 = extract<31:24>(v5133)
  t406 = extract<23:16>(v5133)
  t407 = extract<15:8>(v5133)
  t408 = extract<63:56>(v5291)
  t409 = extract<55:48>(v5291)
  t410 = extract<47:40>(v5291)
  t411 = extract<39:32>(v5291)
  t412 = extract<31:24>(v5291)
  t413 = extract<23:16>(v5291)
  t414 = extract<15:8>(v5291)
  t415 = extract<63:56>(v5281)
  t416 = extract<55:48>(v5281)
  t417 = extract<47:40>(v5281)
  t418 = extract<39:32>(v5281)
  t419 = extract<31:24>(v5281)
  t420 = extract<23:16>(v5281)
  t421 = extract<15:8>(v5281)
  t422 = extract<63:56>(v5360)
  t423 = extract<55:48>(v5360)
  t424 = extract<47:40>(v5360)
  t425 = extract<39:32>(v5360)
  t426 = extract<31:24>(v5360)
  t427 = extract<23:16>(v5360)
  t428 = extract<15:8>(v5360)
  t429 = extract<63:56>(v5429)
  t430 = extract<55:48>(v5429)
  t431 = extract<47:40>(v5429)
  t432 = extract<39:32>(v5429)
  t433 = extract<31:24>(v5429)
  t434 = extract<23:16>(v5429)
  t435 = extract<15:8>(v5429)
  t436 = extract<63:56>(v5727)
  t437 = extract<55:48>(v5727)
  t438 = extract<47:40>(v5727)
  t439 = extract<39:32>(v5727)
  t440 = extract<31:24>(v5727)
  t441 = extract<23:16>(v5727)
  t442 = extract<15:8>(v5727)
  t443 = extract<63:56>(v5756)
  t444 = extract<55:48>(v5756)
  t445 = extract<47:40>(v5756)
  t446 = extract<39:32>(v5756)
  t447 = extract<31:24>(v5756)
  t448 = extract<23:16>(v5756)
  t449 = extract<15:8>(v5756)
  t450 = extract<63:56>(v7389)
  t451 = extract<55:48>(v7389)
  t452 = extract<47:40>(v7389)
  t453 = extract<39:32>(v7389)
  t454 = extract<31:24>(v7389)
  t455 = extract<23:16>(v7389)
  t456 = extract<15:8>(v7389)
  t457 = extract<63:56>(v7431)
  t458 = extract<55:48>(v7431)
  t459 = extract<47:40>(v7431)
  t460 = extract<39:32>(v7431)
  t461 = extract<31:24>(v7431)
  t462 = extract<23:16>(v7431)
  t463 = extract<15:8>(v7431)
  t464 = extract<63:56>(v7446)
  t465 = extract<55:48>(v7446)
  t466 = extract<47:40>(v7446)
  t467 = extract<39:32>(v7446)
  t468 = extract<31:24>(v7446)
  t469 = extract<23:16>(v7446)
  t470 = extract<15:8>(v7446)
  t471 = extract<63:56>(v7459)
  t472 = extract<55:48>(v7459)
  t473 = extract<47:40>(v7459)
  t474 = extract<39:32>(v7459)
  t475 = extract<31:24>(v7459)
  t476 = extract<23:16>(v7459)
  t477 = extract<15:8>(v7459)
  t478 = extract<63:56>(v7472)
  t479 = extract<55:48>(v7472)
  t480 = extract<47:40>(v7472)
  t481 = extract<39:32>(v7472)
  t482 = extract<31:24>(v7472)
  t483 = extract<23:16>(v7472)
  t484 = extract<15:8>(v7472)
  t485 = extract<63:56>(v7902)
  t486 = extract<55:48>(v7902)
  t487 = extract<47:40>(v7902)
  t488 = extract<39:32>(v7902)
  t489 = extract<31:24>(v7902)
  t490 = extract<23:16>(v7902)
  t491 = extract<15:8>(v7902)
  t492 = extract<63:56>(v8014)
  t493 = extract<55:48>(v8014)
  t494 = extract<47:40>(v8014)
  t495 = extract<39:32>(v8014)
  t496 = extract<31:24>(v8014)
  t497 = extract<23:16>(v8014)
  t498 = extract<15:8>(v8014)
  t499 = extract<63:56>(v8067)
  t500 = extract<55:48>(v8067)
  t501 = extract<47:40>(v8067)
  t502 = extract<39:32>(v8067)
  t503 = extract<31:24>(v8067)
  t504 = extract<23:16>(v8067)
  t505 = extract<15:8>(v8067)
  t506 = extract<63:56>(v8121)
  t507 = extract<55:48>(v8121)
  t508 = extract<47:40>(v8121)
  t509 = extract<39:32>(v8121)
  t510 = extract<31:24>(v8121)
  t511 = extract<23:16>(v8121)
  t512 = extract<15:8>(v8121)
  t513 = extract<31:0>(v6955)
  t514 = (v8178 - v8143)
  t515 = (v8178 - v8170)
  t516 = (extract<31:0>(v8201) - zext<?>(v8205))
  t517 = extract<63:56>(v8477)
  t518 = extract<55:48>(v8477)
  t519 = extract<47:40>(v8477)
  t520 = extract<39:32>(v8477)
  t521 = extract<31:24>(v8477)
  t522 = extract<23:16>(v8477)
  t523 = extract<15:8>(v8477)
  t524 = extract<63:56>(v8982)
  t525 = extract<55:48>(v8982)
  t526 = extract<47:40>(v8982)
  t527 = extract<39:32>(v8982)
  t528 = extract<31:24>(v8982)
  t529 = extract<23:16>(v8982)
  t530 = extract<15:8>(v8982)
  t531 = extract<63:56>(v8595)
  t532 = extract<55:48>(v8595)
  t533 = extract<47:40>(v8595)
  t534 = extract<39:32>(v8595)
  t535 = extract<31:24>(v8595)
  t536 = extract<23:16>(v8595)
  t537 = extract<15:8>(v8595)
  t538 = extract<63:56>(v9298)
  t539 = extract<55:48>(v9298)
  t540 = extract<47:40>(v9298)
  t541 = extract<39:32>(v9298)
  t542 = extract<31:24>(v9298)
  t543 = extract<23:16>(v9298)
  t544 = extract<15:8>(v9298)
  t545 = extract<63:56>(v9463)
  t546 = extract<55:48>(v9463)
  t547 = extract<47:40>(v9463)
  t548 = extract<39:32>(v9463)
  t549 = extract<31:24>(v9463)
  t550 = extract<23:16>(v9463)
  t551 = extract<15:8>(v9463)
  t552 = extract<63:56>(v9642)
  t553 = extract<55:48>(v9642)
  t554 = extract<47:40>(v9642)
  t555 = extract<39:32>(v9642)
  t556 = extract<31:24>(v9642)
  t557 = extract<23:16>(v9642)
  t558 = extract<15:8>(v9642)
  t559 = extract<63:56>(v9646)
  t560 = extract<55:48>(v9646)
  t561 = extract<47:40>(v9646)
  t562 = extract<39:32>(v9646)
  t563 = extract<31:24>(v9646)
  t564 = extract<23:16>(v9646)
  t565 = extract<15:8>(v9646)
  t566 = extract<63:56>(v9666)
  t567 = extract<55:48>(v9666)
  t568 = extract<47:40>(v9666)
  t569 = extract<39:32>(v9666)
  t570 = extract<31:24>(v9666)
  t571 = extract<23:16>(v9666)
  t572 = extract<15:8>(v9666)
  t573 = extract<63:56>(v9662)
  t574 = extract<55:48>(v9662)
  t575 = extract<47:40>(v9662)
  t576 = extract<39:32>(v9662)
  t577 = extract<31:24>(v9662)
  t578 = extract<23:16>(v9662)
  t579 = extract<15:8>(v9662)
  t580 = extract<63:56>(v9620)
  t581 = extract<55:48>(v9620)
  t582 = extract<47:40>(v9620)
  t583 = extract<39:32>(v9620)
  t584 = extract<31:24>(v9620)
  t585 = extract<23:16>(v9620)
  t586 = extract<15:8>(v9620)
  t587 = extract<63:56>(v9654)
  t588 = extract<55:48>(v9654)
  t589 = extract<47:40>(v9654)
  t590 = extract<39:32>(v9654)
  t591 = extract<31:24>(v9654)
  t592 = extract<23:16>(v9654)
  t593 = extract<15:8>(v9654)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18155e274: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813429af: mov rbp, rsp
    rbp = v2783;

    // 0x1813429b9: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1813429be: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813429d2: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1813429e1: sub rax, r14
    rax = t1;

    // 0x1813429f1: imul r8, rax
    r8 = v2826;

    // 0x181342a15: mov r9, rsi
    r9 = v2805;

    // 0x181342a18: xor r9, rdi
    r9 = t2;

    // 0x181342a1b: imul r9, rdi
    r9 = t3;

    // 0x181342a1f: mov rcx, r9
    rcx = v2902;

    // 0x181342a22: shr rcx, 0x3c
    rcx = t4;

    // 0x181342a26: mov r10, r9
    r10 = v2902;

    // 0x181342a29: shr r10, 0x20
    r10 = t5;

    // 0x181342a2d: shr r10, cl
    r10 = t6;

    // 0x181342a30: xor r10, r9
    r10 = t7;

    // 0x181342a33: imul r10, rdi
    r10 = t8;

    // 0x181342a41: mov rdi, rsi
    rdi = v2805;

    // 0x181342a44: xor rdi, r11
    rdi = t9;

    // 0x181342a47: imul rdi, r11
    rdi = t10;

    // 0x181342a4b: mov rcx, rdi
    rcx = v2953;

    // 0x181342a4e: shr rcx, 0x3c
    rcx = t11;

    // 0x181342a52: mov rbx, rdi
    rbx = v2953;

    // 0x181342a55: shr rbx, 0x20
    rbx = t12;

    // 0x181342a59: shr rbx, cl
    rbx = t13;

    // 0x181342a63: xor rbx, rdi
    rbx = t14;

    // 0x181342a66: mov rdi, r9
    rdi = v2982;

    // 0x181342a6c: sub rdi, r8
    rdi = t15;

    // 0x181342a6f: imul rdi, rax
    rdi = v3001;

    // 0x181342a73: imul rbx, r11
    rbx = t16;

    // 0x181342a77: xor rbx, r10
    rbx = t17;

    // 0x181342a86: xor r11, rbx
    r11 = t18;

    // 0x181342a89: sete al
    rax = t19;

    // 0x181342a9a: mov r14, rsi
    r14 = v2805;

    // 0x181342a9d: xor r14, rbx
    r14 = t20;

    // 0x181342aa0: imul r14, rbx
    r14 = t21;

    // 0x181342aa4: mov rcx, r14
    rcx = v3064;

    // 0x181342aa7: shr rcx, 0x3c
    rcx = t22;

    // 0x181342aab: mov r15, r14
    r15 = v3064;

    // 0x181342aae: shr r15, 0x20
    r15 = t23;

    // 0x181342ab2: shr r15, cl
    r15 = t24;

    // 0x181342ab5: xor r15, r14
    r15 = t25;

    // 0x181342ab8: imul r15, rbx
    r15 = t26;

    // 0x181342abc: xor r15, r10
    r15 = t27;

    // 0x181342ac9: xor rbx, r15
    rbx = t28;

    // 0x181342ad6: xor rsi, r14
    rsi = t29;

    // 0x181342ad9: imul rsi, r14
    rsi = t30;

    // 0x181342add: mov rcx, rsi
    rcx = v3129;

    // 0x181342ae0: shr rcx, 0x3c
    rcx = t31;

    // 0x181342ae4: mov r15, rsi
    r15 = v3129;

    // 0x181342ae7: shr r15, 0x20
    r15 = t32;

    // 0x181342aeb: shr r15, cl
    r15 = t33;

    // 0x181342aee: xor r15, rsi
    r15 = t34;

    // 0x181342af1: imul r15, r14
    r15 = t35;

    // 0x181342af5: xor r15, r10
    r15 = t36;

    // 0x181342b02: xor rax, r15
    rax = t37;

    // 0x181342b05: or rax, rbx
    rax = t38;

    // 0x181342b12: or r11, rax
    r11 = t39;

    // 0x181342b15: setne r10b
    r10 = t40;

    // 0x181342b19: and r10d, edx
    r10 = t41;

    // 0x181342b30: imul rcx, r10
    rcx = t42;

    // 0x181342b34: add rcx, qword ptr [r12 + 0x50]
    rcx = t43;

    // 0x181342b47: lea rdx, [r8 + rax]
    rdx = t44;

    // 0x181342b4b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181342b53: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181342b5f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181342b6e: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x181342b76: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181342b7e: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x181342b8d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181342bae: mov rcx, r13
    rcx = v2822;

    // 0x181342bea: mov r13, rbx
    r13 = v3400;

    // 0x181342bf7: mov rdi, r9
    rdi = v3415;

    // 0x181342c22: add rdx, rbx
    rdx = v3469;

    // 0x181342c40: mov rax, rcx
    rax = v3344;

    // 0x181342c5a: add rdi, rdx
    rdi = v3531;

    // 0x181342c67: mov rbx, r8
    rbx = v3299;

    // 0x181342c6a: xor rbx, r9
    rbx = t45;

    // 0x181342c6d: imul rbx, r9
    rbx = t46;

    // 0x181342c71: mov rcx, rbx
    rcx = v3558;

    // 0x181342c74: shr rcx, 0x3c
    rcx = t47;

    // 0x181342c78: mov rdx, rbx
    rdx = v3558;

    // 0x181342c7b: shr rdx, 0x20
    rdx = t48;

    // 0x181342c7f: shr rdx, cl
    rdx = t49;

    // 0x181342c8c: mov r11, qword ptr [rbp - 0x30]
    r11 = v2807;

    // 0x181342c94: xor rdx, rbx
    rdx = t50;

    // 0x181342c97: imul rdx, r9
    rdx = t51;

    // 0x181342ca5: mov rbx, r8
    rbx = v3299;

    // 0x181342ca8: xor rbx, r9
    rbx = t52;

    // 0x181342cab: imul rbx, r9
    rbx = t53;

    // 0x181342caf: mov rcx, rbx
    rcx = v3624;

    // 0x181342cb2: shr rcx, 0x3c
    rcx = t54;

    // 0x181342cb6: mov rdi, rbx
    rdi = v3624;

    // 0x181342cb9: shr rdi, 0x20
    rdi = t55;

    // 0x181342cbd: shr rdi, cl
    rdi = t56;

    // 0x181342cc0: xor rdi, rbx
    rdi = t57;

    // 0x181342cc3: imul rdi, r9
    rdi = t58;

    // 0x181342cc7: xor rdi, rdx
    rdi = t59;

    // 0x181342cd4: mov rbx, r8
    rbx = v3299;

    // 0x181342cd7: xor rbx, r9
    rbx = t60;

    // 0x181342cda: imul rbx, r9
    rbx = t61;

    // 0x181342cde: mov rcx, rbx
    rcx = v3682;

    // 0x181342ce1: shr rcx, 0x3c
    rcx = t62;

    // 0x181342ce5: mov r12, rbx
    r12 = v3682;

    // 0x181342ce8: shr r12, 0x20
    r12 = t63;

    // 0x181342cec: shr r12, cl
    r12 = t64;

    // 0x181342cf9: xor rcx, rdi
    rcx = t65;

    // 0x181342cfc: xor r12, rbx
    r12 = t66;

    // 0x181342cff: imul r12, r9
    r12 = t67;

    // 0x181342d03: xor r12, rdx
    r12 = t68;

    // 0x181342d10: xor rdi, r12
    rdi = t69;

    // 0x181342d24: imul r14, r10
    r14 = t70;

    // 0x181342d28: mov r9, qword ptr [rbp - 0x18]
    r9 = v2878;

    // 0x181342d31: mov r11, rax
    r11 = v3507;

    // 0x181342d34: imul r15, r10
    r15 = t71;

    // 0x181342d4c: add rsi, r15
    rsi = t72;

    // 0x181342d4f: imul rsi, rax
    rsi = v3804;

    // 0x181342d53: mov r13, rsi
    r13 = v3812;

    // 0x181342d5a: or rdi, rcx
    rdi = t73;

    // 0x181342d5d: sete bl
    rbx = t74;

    // 0x181342d60: and bl, r9b
    rbx = t75;

    // 0x181342d6d: mov rdi, r8
    rdi = v3299;

    // 0x181342d70: xor rdi, rax
    rdi = t76;

    // 0x181342d73: imul rdi, rax
    rdi = t77;

    // 0x181342d77: mov rcx, rdi
    rcx = v3856;

    // 0x181342d7a: shr rcx, 0x3c
    rcx = t78;

    // 0x181342d7e: mov r9, rdi
    r9 = v3856;

    // 0x181342d81: shr r9, 0x20
    r9 = t79;

    // 0x181342d85: shr r9, cl
    r9 = t80;

    // 0x181342d88: xor r9, rdi
    r9 = t81;

    // 0x181342d8b: imul r9, rax
    r9 = t82;

    // 0x181342d8f: xor r9, rdx
    r9 = t83;

    // 0x181342da4: sete cl
    rcx = t84;

    // 0x181342da7: movzx eax, bl
    rax = t85;

    // 0x181342daa: and ecx, eax
    rcx = t86;

    // 0x181342dac: mov r10, rcx
    r10 = v3922;

    // 0x181342dbd: xor r8, rax
    r8 = t87;

    // 0x181342dc0: imul r8, rax
    r8 = t88;

    // 0x181342dc4: mov rcx, r8
    rcx = v3951;

    // 0x181342dc7: shr rcx, 0x3c
    rcx = t89;

    // 0x181342dcb: mov rdi, r8
    rdi = v3951;

    // 0x181342dce: shr rdi, 0x20
    rdi = t90;

    // 0x181342dd2: shr rdi, cl
    rdi = t91;

    // 0x181342dd5: xor rdi, r8
    rdi = t92;

    // 0x181342dd8: imul rdi, rax
    rdi = t93;

    // 0x181342ddc: xor rdi, rdx
    rdi = t94;

    // 0x181342de9: add rbx, rdi
    rbx = t95;

    // 0x181342df6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3316;

    // 0x181342dfa: mov rdi, rsi
    rdi = v4010;

    // 0x181342dfd: xor rdi, rdx
    rdi = v4008;

    // 0x181342e04: mov rcx, rdi
    rcx = v4021;

    // 0x181342e0b: mov rax, rdi
    rax = v4021;

    // 0x181342e1f: mov r9, rsi
    r9 = v4010;

    // 0x181342e22: xor r9, r8
    r9 = v4050;

    // 0x181342e29: mov rcx, r9
    rcx = v4061;

    // 0x181342e30: mov r12, r9
    r12 = v4061;

    // 0x181342e62: mov r8, rsi
    r8 = v4010;

    // 0x181342e65: xor r8, rdi
    r8 = v4128;

    // 0x181342e6c: mov rcx, r8
    rcx = v4139;

    // 0x181342e73: mov r9, r8
    r9 = v4139;

    // 0x181342e94: sub r15, r13
    r15 = t96;

    // 0x181342e97: add rbx, r15
    rbx = t97;

    // 0x181342e9a: imul rbx, r10
    rbx = t98;

    // 0x181342ea2: mov r12, r11
    r12 = v3783;

    // 0x181342eac: mov r10b, byte ptr [rbp - 8]
    r10 = t99;

    // 0x181342eb3: sub r15, rbx
    r15 = t100;

    // 0x181342ec0: add rbx, r15
    rbx = t101;

    // 0x181342ecb: imul rbx, rdi
    rbx = v4260;

    // 0x181342edf: mov r9, rsi
    r9 = v4010;

    // 0x181342ee2: xor r9, r8
    r9 = v4294;

    // 0x181342ee9: mov rcx, r9
    rcx = v4305;

    // 0x181342ef0: mov r13, r9
    r13 = v4305;

    // 0x181342f1a: mov r9, rdi
    r9 = v4376;

    // 0x181342f27: mov r10, rsi
    r10 = v4010;

    // 0x181342f2a: mov rdi, rsi
    rdi = v4010;

    // 0x181342f2d: xor r10, r8
    r10 = v4380;

    // 0x181342f34: mov rcx, r10
    rcx = v4393;

    // 0x181342f3b: mov rsi, r10
    rsi = v4393;

    // 0x181342f5d: lea r8, [r15 + rsi]
    r8 = t102;

    // 0x181342f61: sub r8, rbx
    r8 = t103;

    // 0x181342f6e: mov rax, rdi
    rax = v4384;

    // 0x181342f71: mov rsi, rdi
    rsi = v4384;

    // 0x181342f74: xor rax, r13
    rax = v4481;

    // 0x181342f7b: mov rcx, rax
    rcx = v4494;

    // 0x181342f82: mov rdx, rax
    rdx = v4494;

    // 0x181342f96: add r11, r8
    r11 = t104;

    // 0x181342f9d: lea rcx, [rbx + r11]
    rcx = v4281;

    // 0x181342fa5: mov r10, r15
    r10 = v4250;

    // 0x181342fa8: sub r10, rcx
    r10 = t105;

    // 0x181342fb5: add r10, rcx
    r10 = t106;

    // 0x181342fc9: mov r13, rdi
    r13 = v4384;

    // 0x181342fcc: xor r13, rax
    r13 = v4581;

    // 0x181342fd3: mov rcx, r13
    rcx = v4592;

    // 0x181342fda: mov r8, r13
    r8 = v4592;

    // 0x181342ff8: mov rax, rsi
    rax = v4485;

    // 0x181342ffb: xor rax, rdi
    rax = v4639;

    // 0x181343002: mov rcx, rax
    rcx = v4650;

    // 0x181343009: mov r13, rax
    r13 = v4650;

    // 0x18134305e: mov r8, rsi
    r8 = v4485;

    // 0x181343061: xor r8, rax
    r8 = v4752;

    // 0x181343068: mov rcx, r8
    rcx = v4763;

    // 0x18134306f: mov rdi, r8
    rdi = v4763;

    // 0x1813430a4: xor rsi, r8
    rsi = v4836;

    // 0x1813430ab: mov rcx, rsi
    rcx = v4845;

    // 0x1813430b2: mov rdi, rsi
    rdi = v4845;

    // 0x1813430cd: add rdi, r15
    rdi = t107;

    // 0x1813430d0: sub rdi, rbx
    rdi = t108;

    // 0x1813430d3: sub rdi, r11
    rdi = v4909;

    // 0x1813430d6: sub rdi, r10
    rdi = v4917;

    // 0x1813430e3: add rax, rdi
    rax = t109;

    // 0x1813430e6: add r14, qword ptr [rbp - 0x48]
    r14 = t110;

    // 0x1813430ea: add r14, qword ptr [rbp - 0x60]
    r14 = t111;

    // 0x1813430ee: add r14, qword ptr [rbp - 0x58]
    r14 = t112;

    // 0x1813430f2: add r14, qword ptr [rbp - 0x50]
    r14 = t113;

    // 0x1813430f6: add r14, r10
    r14 = v4967;

    // 0x181343103: add rcx, r14
    rcx = t114;

    // 0x18134310a: add rcx, rax
    rcx = v4985;

    // 0x181343111: mov r12, qword ptr [rbp - 0x90]
    r12 = v3273;

    // 0x181343118: sub r12, qword ptr [rbp - 0x30]
    r12 = t115;

    // 0x181343131: sete dl
    rdx = t116;

    // 0x181343134: mov r8, qword ptr [rbp - 0x20]
    r8 = v3040;

    // 0x181343138: and r8d, edx
    r8 = t117;

    // 0x18134313b: or r8, rax
    r8 = v5059;

    // 0x18134313e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3220;

    // 0x18134314c: imul rdx, rcx
    rdx = t118;

    // 0x18134315a: mov r13, qword ptr [rbp - 0x88]
    r13 = v3789;

    // 0x181343161: imul rdi, r13
    rdi = v5081;

    // 0x18134316f: imul rbx, r13
    rbx = v5089;

    // 0x18134317d: lea rcx, [rdx + r10]
    rcx = t119;

    // 0x181343181: imul rcx, r13
    rcx = v5097;

    // 0x181343185: mov r14, qword ptr [rbp - 0x18]
    r14 = v4268;

    // 0x181343189: or r13, r14
    r13 = v5083;

    // 0x18134318c: mov r11, qword ptr [rbp - 0x78]
    r11 = v3922;

    // 0x181343190: or r13, r11
    r13 = t120;

    // 0x181343193: sub rdx, rcx
    rdx = t121;

    // 0x1813431a0: lea rax, [rdx + rsi]
    rax = t122;

    // 0x1813431a4: imul rax, r11
    rax = t123;

    // 0x1813431ac: sub rdx, rax
    rdx = t124;

    // 0x1813431b9: add r11, rdx
    r11 = t125;

    // 0x1813431bc: imul r11, r14
    r11 = v5158;

    // 0x1813431c0: sub rdx, r11
    rdx = t126;

    // 0x1813431cd: add r14, rdx
    r14 = t127;

    // 0x1813431d0: mov r15, qword ptr [rbp - 0x70]
    r15 = v4424;

    // 0x1813431d8: sub rdx, r14
    rdx = v5170;

    // 0x1813431db: add r10, rdx
    r10 = t128;

    // 0x1813431de: mov rax, qword ptr [rbp - 8]
    rax = v4726;

    // 0x1813431e6: sub rdx, r10
    rdx = v5194;

    // 0x1813431e9: add rdx, rsi
    rdx = t129;

    // 0x1813431f4: or r9, rax
    r9 = v5210;

    // 0x1813431f7: or r8, r9
    r8 = v5066;

    // 0x1813431fa: or r13, r15
    r13 = v5114;

    // 0x1813431fd: or r13, r8
    r13 = t130;

    // 0x181343200: mov rax, r12
    rax = v5018;

    // 0x181343203: imul rax, r13
    rax = t131;

    // 0x181343207: add rax, qword ptr [rbp - 0x30]
    rax = t132;

    // 0x18134320b: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x181343212: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4997;

    // 0x181343229: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3783;

    // 0x181343230: mov rax, qword ptr [rbp - 0xb8]
    rax = v3286;

    // 0x181343237: sub rax, rsi
    rax = t133;

    // 0x181343244: add r8, rax
    r8 = t134;

    // 0x181343254: imul r8, r13
    r8 = t135;

    // 0x181343258: add rax, r8
    rax = t136;

    // 0x18134326d: or rax, qword ptr [rbp - 0xb0]
    rax = v3400;

    // 0x181343274: or rax, r15
    rax = v5188;

    // 0x181343277: or rax, r9
    rax = v5247;

    // 0x181343292: add rax, rsi
    rax = v5419;

    // 0x181343295: imul rax, qword ptr [rbp - 0xa8]
    rax = t137;

    // 0x1813432a5: mov rax, qword ptr [rbp - 0x40]
    rax = v3316;

    // 0x1813432a9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3329;

    // 0x1813432b0: sub rax, rsi
    rax = v5444;

    // 0x1813432b7: add rax, rsi
    rax = v5446;

    // 0x1813432c2: mov rax, rbx
    rax = v5091;

    // 0x1813432c5: mov r9, qword ptr [rbp - 0x48]
    r9 = v3260;

    // 0x1813432d9: imul rsi, qword ptr [rbp - 0x18]
    rsi = v5493;

    // 0x1813432f5: sub rbx, r8
    rbx = v5527;

    // 0x181343310: add rdi, r8
    rdi = v5565;

    // 0x181343320: add rsi, rax
    rsi = v5583;

    // 0x18134334a: add rsi, rax
    rsi = v5626;

    // 0x181343355: add rcx, qword ptr [rbp - 0xc8]
    rcx = t138;

    // 0x18134335c: add rcx, qword ptr [rbp - 0x20]
    rcx = t139;

    // 0x181343360: add rcx, r11
    rcx = t140;

    // 0x181343363: add rcx, r14
    rcx = v5669;

    // 0x181343366: add rcx, r10
    rcx = v5677;

    // 0x181343369: add rcx, qword ptr [rbp - 0x28]
    rcx = v5685;

    // 0x181343377: add rax, rcx
    rax = t141;

    // 0x18134337a: add rax, qword ptr [rbp - 0x10]
    rax = t142;

    // 0x181343385: pop rbp
    rbp = v2057;

    // 0x1806004c1: mov rbp, rsp
    rbp = v5732;

    // 0x1806004cb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1806004d3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1806004e2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v5634;

    // 0x18060051b: mov rdi, r12
    rdi = v5289;

    // 0x180600528: mov rcx, qword ptr [rdi + 0x198]
    rcx = v5591;

    // 0x18060052f: mov r11, rdi
    r11 = v5812;

    // 0x18060054c: mov rdi, rsi
    rdi = v5756;

    // 0x18060054f: sub rdi, rcx
    rdi = t143;

    // 0x180600552: imul rdi, rdx
    rdi = v5884;

    // 0x180600569: add rcx, rdi
    rcx = t144;

    // 0x18060058e: mov rdx, qword ptr [r11 + 0x170]
    rdx = v5460;

    // 0x180600598: sub rsi, rcx
    rsi = v5965;

    // 0x1806005a2: add r9, rcx
    r9 = v5985;

    // 0x1806005af: mov rdi, rdx
    rdi = v5963;

    // 0x1806005b2: xor rdi, rax
    rdi = v6001;

    // 0x1806005b9: mov rcx, rdi
    rcx = v6012;

    // 0x1806005c0: mov r10, rdi
    r10 = v6012;

    // 0x1806005ca: add r9, rsi
    r9 = v5993;

    // 0x1806005de: mov rsi, rdx
    rsi = v5963;

    // 0x1806005e1: xor rsi, rax
    rsi = v6060;

    // 0x1806005e8: mov rcx, rsi
    rcx = v6071;

    // 0x1806005ef: mov rdi, rsi
    rdi = v6071;

    // 0x18060061a: mov rdi, rdx
    rdi = v5963;

    // 0x18060061d: xor rdi, rax
    rdi = v6127;

    // 0x180600624: mov rcx, rdi
    rcx = v6138;

    // 0x18060062b: mov r11, rdi
    r11 = v6138;

    // 0x180600662: mov rdi, rdx
    rdi = v5963;

    // 0x180600665: xor rdi, rsi
    rdi = v6221;

    // 0x18060066c: mov rcx, rdi
    rcx = v6232;

    // 0x180600673: mov r11, rdi
    r11 = v6232;

    // 0x1806006ac: mov rdi, rdx
    rdi = v5963;

    // 0x1806006af: xor rdi, rsi
    rdi = v6311;

    // 0x1806006b6: mov rcx, rdi
    rcx = v6322;

    // 0x1806006bd: mov rax, rdi
    rax = v6322;

    // 0x1806006d1: mov rbx, rdx
    rbx = v5963;

    // 0x1806006d4: xor rbx, r11
    rbx = v6351;

    // 0x1806006db: mov rcx, rbx
    rcx = v6362;

    // 0x1806006e2: mov r14, rbx
    r14 = v6362;

    // 0x180600714: mov rdi, rdx
    rdi = v5963;

    // 0x180600717: xor rdi, rax
    rdi = v6429;

    // 0x18060071e: mov rcx, rdi
    rcx = v6440;

    // 0x180600725: mov r11, rdi
    r11 = v6440;

    // 0x180600749: mov r10, r8
    r10 = v5769;

    // 0x180600767: mov rdi, rdx
    rdi = v5963;

    // 0x18060076a: xor rdi, rsi
    rdi = v6538;

    // 0x180600771: mov rcx, rdi
    rcx = v6549;

    // 0x180600778: mov r11, rdi
    r11 = v6549;

    // 0x1806007a2: mov r8, rsi
    r8 = v6620;

    // 0x1806007af: mov r11, rdx
    r11 = v5963;

    // 0x1806007b2: xor r11, rdi
    r11 = v6624;

    // 0x1806007b9: mov rcx, r11
    rcx = v6635;

    // 0x1806007c0: mov rsi, r11
    rsi = v6635;

    // 0x1806007e8: mov r11, rdx
    r11 = v5963;

    // 0x1806007eb: xor r11, rax
    r11 = v6695;

    // 0x1806007f2: mov rcx, r11
    rcx = v6706;

    // 0x1806007f9: mov rdi, r11
    rdi = v6706;

    // 0x180600800: shr rdi, cl
    rdi = v6721;

    // 0x180600817: mov r11, rdx
    r11 = v5963;

    // 0x18060081a: xor r11, rax
    r11 = v6753;

    // 0x180600821: mov rcx, r11
    rcx = v6764;

    // 0x180600828: mov rbx, r11
    rbx = v6764;

    // 0x18060085d: mov r10, r15
    r10 = v5951;

    // 0x180600867: or rax, rcx
    rax = v6795;

    // 0x180600878: mov rsi, rdx
    rsi = v5963;

    // 0x18060087b: xor rsi, rax
    rsi = v6867;

    // 0x180600882: mov rcx, rsi
    rcx = v6878;

    // 0x180600889: mov r15, rsi
    r15 = v6878;

    // 0x1806008b2: mov rsi, rcx
    rsi = v6949;

    // 0x1806008b5: mov rax, qword ptr [rbp - 0x10]
    rax = v5812;

    // 0x1806008b9: mov rbx, qword ptr [rax + 8]
    rbx = v2059;

    // 0x1806008c7: mov r13, rbx
    r13 = v6955;

    // 0x1806008ca: xor r13, r15
    r13 = t145;

    // 0x1806008cd: imul r13, r15
    r13 = t146;

    // 0x1806008d1: mov rcx, r13
    rcx = v6968;

    // 0x1806008d4: shr rcx, 0x3c
    rcx = t147;

    // 0x1806008d8: mov rax, r13
    rax = v6968;

    // 0x1806008db: shr rax, 0x20
    rax = t148;

    // 0x1806008df: shr rax, cl
    rax = t149;

    // 0x1806008e8: mov r10, rsi
    r10 = v6999;

    // 0x1806008ef: xor rax, r13
    rax = t150;

    // 0x1806008f2: imul rax, r15
    rax = t151;

    // 0x1806008f6: mov r15, rbx
    r15 = v6955;

    // 0x180600903: xor r15, r13
    r15 = t152;

    // 0x180600906: imul r15, r13
    r15 = t153;

    // 0x18060090a: mov rcx, r15
    rcx = v7041;

    // 0x18060090d: shr rcx, 0x3c
    rcx = t154;

    // 0x180600911: mov r11, r15
    r11 = v7041;

    // 0x180600914: shr r11, 0x20
    r11 = t155;

    // 0x180600918: shr r11, cl
    r11 = t156;

    // 0x18060091b: xor r11, r15
    r11 = t157;

    // 0x18060091e: imul r11, r13
    r11 = t158;

    // 0x180600922: xor r11, rax
    r11 = t159;

    // 0x180600925: mov rsi, rbx
    rsi = v6955;

    // 0x180600932: xor rsi, r13
    rsi = t160;

    // 0x180600935: imul rsi, r13
    rsi = t161;

    // 0x180600939: mov rcx, rsi
    rcx = v7099;

    // 0x18060093c: shr rcx, 0x3c
    rcx = t162;

    // 0x180600940: mov r15, rsi
    r15 = v7099;

    // 0x180600943: shr r15, 0x20
    r15 = t163;

    // 0x180600947: shr r15, cl
    r15 = t164;

    // 0x180600954: xor rcx, r11
    rcx = t165;

    // 0x180600957: xor r15, rsi
    r15 = t166;

    // 0x18060095a: imul r15, r13
    r15 = t167;

    // 0x18060095e: xor r15, rax
    r15 = t168;

    // 0x18060096b: xor r11, r15
    r11 = t169;

    // 0x18060096e: or r11, rcx
    r11 = t170;

    // 0x180600971: mov rsi, rbx
    rsi = v6955;

    // 0x18060097e: xor rsi, r15
    rsi = t171;

    // 0x180600981: imul rsi, r15
    rsi = t172;

    // 0x180600985: mov rcx, rsi
    rcx = v7182;

    // 0x180600988: shr rcx, 0x3c
    rcx = t173;

    // 0x18060098c: mov r13, rsi
    r13 = v7182;

    // 0x18060098f: shr r13, 0x20
    r13 = t174;

    // 0x180600993: shr r13, cl
    r13 = t175;

    // 0x180600996: xor r13, rsi
    r13 = t176;

    // 0x180600999: imul r13, r15
    r13 = t177;

    // 0x18060099d: xor r13, rax
    r13 = t178;

    // 0x1806009aa: xor rcx, r13
    rcx = t179;

    // 0x1806009ad: or rcx, r11
    rcx = t180;

    // 0x1806009b5: sete cl
    rcx = t181;

    // 0x1806009c7: mov r12, qword ptr [rbp - 0x60]
    r12 = v6511;

    // 0x1806009cb: mov r11, r12
    r11 = v7280;

    // 0x1806009ce: or r11, rsi
    r11 = v7267;

    // 0x1806009e0: mov r8, r11
    r8 = v7284;

    // 0x1806009e3: or r8, rsi
    r8 = v7302;

    // 0x1806009e6: mov rsi, r10
    rsi = v7006;

    // 0x1806009e9: or rsi, rcx
    rsi = v7249;

    // 0x1806009f3: mov r10, qword ptr [rbp - 0x88]
    r10 = v6666;

    // 0x1806009fa: or r8, r10
    r8 = v7344;

    // 0x1806009fd: or r8, rsi
    r8 = v7326;

    // 0x180600a1c: add rsi, rcx
    rsi = v7377;

    // 0x180600a1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5812;

    // 0x180600a23: imul rsi, qword ptr [rcx + 0x138]
    rsi = t182;

    // 0x180600a3c: mov r15, qword ptr [rbp - 0x58]
    r15 = v6293;

    // 0x180600a44: add rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x180600a4f: mov rsi, qword ptr [rcx]
    rsi = v5291;

    // 0x180600a56: mov r13, qword ptr [rcx + 0x38]
    r13 = v2050;

    // 0x180600a5a: mov rsi, qword ptr [rcx + 0x78]
    rsi = v5281;

    // 0x180600a65: mov rsi, qword ptr [rcx + 0x80]
    rsi = v5360;

    // 0x180600a73: mov rsi, qword ptr [rcx + 0xc8]
    rsi = v2051;

    // 0x180600aab: mov r11, rdx
    r11 = v5963;

    // 0x180600aae: mov r8, rdx
    r8 = v5963;

    // 0x180600ab1: xor r8, rsi
    r8 = v7513;

    // 0x180600ab8: mov rcx, r8
    rcx = v7526;

    // 0x180600abf: mov r9, r8
    r9 = v7526;

    // 0x180600ade: mov rsi, r11
    rsi = v7515;

    // 0x180600ae8: xor rsi, rdx
    rsi = v7573;

    // 0x180600aef: mov rcx, rsi
    rcx = v7595;

    // 0x180600af6: mov r8, rsi
    r8 = v7595;

    // 0x180600b25: sub rsi, rcx
    rsi = v7656;

    // 0x180600b2c: add rsi, rcx
    rsi = v7652;

    // 0x180600b2f: mov rcx, r8
    rcx = v7645;

    // 0x180600b32: sub rcx, rsi
    rcx = v7678;

    // 0x180600b46: add rdx, rsi
    rdx = v7670;

    // 0x180600b53: mov r15, r11
    r15 = v7515;

    // 0x180600b56: xor r15, rsi
    r15 = v7710;

    // 0x180600b5d: mov rcx, r15
    rcx = v7721;

    // 0x180600b64: mov r12, r15
    r12 = v7721;

    // 0x180600b78: sub r11, rdx
    r11 = v7750;

    // 0x180600b8a: sub r14, rdx
    r14 = v7764;

    // 0x180600b8d: sub r14, r11
    r14 = v7766;

    // 0x180600ba3: mov rcx, r12
    rcx = v7793;

    // 0x180600ba6: sub rcx, rdx
    rcx = v7815;

    // 0x180600ba9: sub rcx, r11
    rcx = v7817;

    // 0x180600bac: sub rcx, r14
    rcx = v7825;

    // 0x180600bbc: mov rsi, rbx
    rsi = v6955;

    // 0x180600bc9: xor rsi, r15
    rsi = t183;

    // 0x180600bcc: imul rsi, r15
    rsi = t184;

    // 0x180600bd0: mov rcx, rsi
    rcx = v7862;

    // 0x180600bd3: shr rcx, 0x3c
    rcx = t185;

    // 0x180600bd7: mov r9, rsi
    r9 = v7862;

    // 0x180600bda: shr r9, 0x20
    r9 = t186;

    // 0x180600bde: shr r9, cl
    r9 = t187;

    // 0x180600be1: xor r9, rsi
    r9 = t188;

    // 0x180600be4: imul r9, r15
    r9 = t189;

    // 0x180600be8: xor r9, rax
    r9 = t190;

    // 0x180600bf7: mov rax, r9
    rax = v7902;

    // 0x180600bfa: sub rax, rdx
    rax = v7924;

    // 0x180600bfd: sub rax, r11
    rax = v7926;

    // 0x180600c00: sub rax, r14
    rax = v7934;

    // 0x180600c03: sub rax, rdi
    rax = v7942;

    // 0x180600c10: add rcx, rax
    rcx = t191;

    // 0x180600c13: add rdx, qword ptr [rbp - 0x70]
    rdx = v7431;

    // 0x180600c17: add rdx, r11
    rdx = v7968;

    // 0x180600c1a: add rdx, r14
    rdx = v7976;

    // 0x180600c1d: add rdx, rdi
    rdx = v7984;

    // 0x180600c2a: add rax, rdx
    rax = t192;

    // 0x180600c32: add rax, rcx
    rax = v8002;

    // 0x180600c3c: mov r9, qword ptr [rbp - 0x10]
    r9 = v5812;

    // 0x180600c43: mov r14, qword ptr [rbp - 0x50]
    r14 = v5769;

    // 0x180600c50: mov rsi, rbx
    rsi = v6955;

    // 0x180600c53: shr rsi, cl
    rsi = t193;

    // 0x180600c5d: mov rax, rbx
    rax = v6955;

    // 0x180600c60: sub rax, rsi
    rax = t194;

    // 0x180600c63: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7353;

    // 0x180600c67: mov r15, qword ptr [rbp - 0x58]
    r15 = v6293;

    // 0x180600c6b: or rcx, r15
    rcx = v8097;

    // 0x180600c76: add rax, rsi
    rax = v8067;

    // 0x180600c7d: mov eax, ebx
    rax = t195;

    // 0x180600c84: mov rdx, rax
    rdx = v8141;

    // 0x180600c87: or rdx, rcx
    rdx = t196;

    // 0x180600c8a: neg rdx
    rdx = t197;

    // 0x180600c8d: add rdx, rax
    rdx = t198;

    // 0x180600c90: add rdx, 0x1ff
    rdx = t199;

    // 0x180600c97: add rax, rcx
    rax = t200;

    // 0x180600c9f: setb sil
    rsi = t201;

    // 0x180600ca6: sbb esi, 0
    rsi = t202;

    // 0x180600cb3: and r11, rdx
    r11 = t203;

    // 0x180600cb6: shl rsi, 0x26
    rsi = t204;

    // 0x180600cba: or r11, rsi
    r11 = t205;

    // 0x180600d00: lea r12, [r8 + rcx]
    r12 = v8299;

    // 0x180600d04: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6511;

    // 0x180600d0c: sub r8, r12
    r8 = v8295;

    // 0x180600d19: add rdx, r8
    rdx = v8317;

    // 0x180600d24: mov rdi, r10
    rdi = v7344;

    // 0x180600d27: or rdi, r15
    rdi = v8097;

    // 0x180600d2a: mov rax, qword ptr [rbp - 0xa0]
    rax = v7284;

    // 0x180600d31: or rax, rdi
    rax = v8344;

    // 0x180600d34: sub r13, r11
    r13 = t206;

    // 0x180600d48: sub r10, r11
    r10 = t207;

    // 0x180600d4b: sub r10, rax
    r10 = v8381;

    // 0x180600d58: add r15, r10
    r15 = t208;

    // 0x180600d5b: lea r10, [rax + r11]
    r10 = v8236;

    // 0x180600d5f: sub r13, rax
    r13 = v8360;

    // 0x180600d62: mov r11, r15
    r11 = v8399;

    // 0x180600d65: mov rdx, qword ptr [rbp - 8]
    rdx = v7302;

    // 0x180600d6d: add r10, r11
    r10 = v8407;

    // 0x180600d70: sub r13, r11
    r13 = v8409;

    // 0x180600d73: sub r15, r11
    r15 = v8399;

    // 0x180600d76: mov r14, qword ptr [rbp - 0x40]
    r14 = v6999;

    // 0x180600d7e: add r10, r13
    r10 = v8425;

    // 0x180600d81: sub r15, r13
    r15 = v8441;

    // 0x180600d84: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7249;

    // 0x180600d8c: add r15, r10
    r15 = v8455;

    // 0x180600d93: or rdi, rcx
    rdi = v8303;

    // 0x180600da1: or rbx, qword ptr [rbp - 0xf8]
    rbx = v5797;

    // 0x180600da8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7515;

    // 0x180600daf: mov r10, rcx
    r10 = v8523;

    // 0x180600db2: mov r15, rcx
    r15 = v8523;

    // 0x180600db9: mov rax, qword ptr [rbp - 0xf0]
    rax = v5756;

    // 0x180600dc0: sub rcx, rax
    rcx = t209;

    // 0x180600dc3: or rbx, rdx
    rbx = v8516;

    // 0x180600dc6: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7326;

    // 0x180600dcd: or rbx, r13
    rbx = v8550;

    // 0x180600dd0: or r13, rdx
    r13 = v8419;

    // 0x180600dd7: mov r9, qword ptr [rbp - 0x68]
    r9 = v7500;

    // 0x180600ddb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7446;

    // 0x180600de2: sub rdx, r9
    rdx = v8579;

    // 0x180600de5: mov rcx, rdi
    rcx = v8496;

    // 0x180600dec: add r13, rax
    r13 = v8540;

    // 0x180600def: sub rax, r9
    rax = v8540;

    // 0x180600df2: sub rax, rcx
    rax = v8603;

    // 0x180600df5: mov r11, qword ptr [rbp - 0x48]
    r11 = v7267;

    // 0x180600dfd: add rax, rcx
    rax = v8591;

    // 0x180600e00: sub r10, r9
    r10 = v8525;

    // 0x180600e07: sub r10, rax
    r10 = v8633;

    // 0x180600e0a: sub rdx, rax
    rdx = v8581;

    // 0x180600e0d: add rax, r9
    rax = v8577;

    // 0x180600e10: mov rcx, r10
    rcx = v8645;

    // 0x180600e13: mov r9, qword ptr [rbp - 8]
    r9 = v7302;

    // 0x180600e1b: add rax, rcx
    rax = v8673;

    // 0x180600e1e: sub rdx, rcx
    rdx = v8653;

    // 0x180600e21: sub r10, rcx
    r10 = v8645;

    // 0x180600e28: add rax, rdx
    rax = v8701;

    // 0x180600e2b: sub r10, rdx
    r10 = v8693;

    // 0x180600e32: add r10, rax
    r10 = v8705;

    // 0x180600e35: mov rax, qword ptr [rbp - 0x10]
    rax = v5812;

    // 0x180600e47: mov r14, qword ptr [rbp - 0x50]
    r14 = v5769;

    // 0x180600e4e: mov rax, qword ptr [rbp - 0xc8]
    rax = v7459;

    // 0x180600e55: sub rax, rsi
    rax = t210;

    // 0x180600e62: add rcx, rax
    rcx = t211;

    // 0x180600e76: add rsi, rdi
    rsi = v8750;

    // 0x180600e9d: sub r10, rax
    r10 = v8829;

    // 0x180600ead: sub rcx, rax
    rcx = v8769;

    // 0x180600eb0: sub rcx, rdi
    rcx = v8855;

    // 0x180600eb3: add rax, rsi
    rax = v8790;

    // 0x180600eb6: mov rsi, rdx
    rsi = v8847;

    // 0x180600ebd: sub rcx, rsi
    rcx = v8863;

    // 0x180600ec0: sub rdx, rsi
    rdx = v8847;

    // 0x180600ec3: add rax, rsi
    rax = v8871;

    // 0x180600ec6: mov r9, qword ptr [rbp - 0x40]
    r9 = v6999;

    // 0x180600ece: sub rdx, rcx
    rdx = v8893;

    // 0x180600ed1: add rax, rcx
    rax = v8901;

    // 0x180600ee6: add rcx, rdx
    rcx = v8933;

    // 0x180600ee9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5812;

    // 0x180600ef4: mov rax, qword ptr [rbp - 0xd0]
    rax = v7472;

    // 0x180600efb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8067;

    // 0x180600f02: sub rax, rcx
    rax = t212;

    // 0x180600f0a: add rax, rcx
    rax = v8968;

    // 0x180600f21: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7485;

    // 0x180600f42: xor r15, rax
    r15 = v9030;

    // 0x180600f49: mov rcx, r15
    rcx = v9039;

    // 0x180600f50: mov rdx, r15
    rdx = v9039;

    // 0x180600f67: mov r11, qword ptr [rbp - 0x18]
    r11 = v8523;

    // 0x180600f6b: xor r11, rsi
    r11 = v9075;

    // 0x180600f72: mov rcx, r11
    rcx = v9086;

    // 0x180600f79: mov rdi, r11
    rdi = v9086;

    // 0x180600fac: mov r15, qword ptr [rbp - 0x78]
    r15 = v8327;

    // 0x180600fb0: sub r8, r15
    r8 = v8309;

    // 0x180600fbd: add rcx, r8
    rcx = v9162;

    // 0x180600fc5: sub r8, rcx
    r8 = v9154;

    // 0x180600fd2: add r11, r8
    r11 = v9184;

    // 0x180600fd5: mov rax, qword ptr [rbp - 8]
    rax = v7302;

    // 0x180600fe1: add r10, rax
    r10 = v9010;

    // 0x180600ff4: sub r14, rax
    r14 = v9022;

    // 0x180600ff7: mov rdx, r9
    rdx = v8909;

    // 0x180600ffe: add r10, rsi
    r10 = v9204;

    // 0x180601001: sub r14, rsi
    r14 = v9230;

    // 0x180601004: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7249;

    // 0x18060100c: add r14, r10
    r14 = v9244;

    // 0x18060100f: mov r10, qword ptr [rbp - 0x10]
    r10 = v5812;

    // 0x180601021: mov rax, qword ptr [rbp - 0xe0]
    rax = v7389;

    // 0x18060102f: add rbx, qword ptr [rbp - 0x68]
    rbx = v7500;

    // 0x18060103a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7431;

    // 0x18060103e: mov rax, qword ptr [rbp - 0x28]
    rax = v7793;

    // 0x180601042: add rax, rbx
    rax = t213;

    // 0x180601045: mov r9, qword ptr [rbp - 0x80]
    r9 = v8263;

    // 0x180601049: sub rax, r9
    rax = v9334;

    // 0x18060104c: mov rsi, rax
    rsi = v9344;

    // 0x180601059: add rax, rsi
    rax = t214;

    // 0x180601060: mov rsi, rdx
    rsi = v9238;

    // 0x180601063: add rax, r9
    rax = v9342;

    // 0x180601070: add rdx, rax
    rdx = v9378;

    // 0x18060107a: add rdx, rax
    rdx = v9380;

    // 0x180601084: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7902;

    // 0x18060108b: mov r9, qword ptr [rbp - 0x30]
    r9 = v8278;

    // 0x18060108f: sub rdx, r9
    rdx = v9419;

    // 0x18060109c: add rax, rdx
    rax = t215;

    // 0x18060109f: add r9, rbx
    r9 = v9330;

    // 0x1806010ac: add rdx, r9
    rdx = t216;

    // 0x1806010b3: add rdx, rax
    rdx = v9451;

    // 0x1806010bd: sub r8, r11
    r8 = v9176;

    // 0x1806010ca: add rax, r8
    rax = v9490;

    // 0x1806010d1: sub r8, rax
    r8 = v9482;

    // 0x1806010de: add r8, rdx
    r8 = v9512;

    // 0x1806010e5: add r12, qword ptr [rbp - 0xe8]
    r12 = v7412;

    // 0x1806010ec: add r12, r15
    r12 = v9526;

    // 0x1806010ef: add r12, rcx
    r12 = v9534;

    // 0x1806010f2: add r12, r11
    r12 = v9542;

    // 0x1806010f5: add r12, rax
    r12 = v9550;

    // 0x1806010f8: add r12, r8
    r12 = v9558;

    // 0x180601108: add rax, qword ptr [rbp - 0xc0]
    rax = t217;

    // 0x18060110f: mov r12, r10
    r12 = v9274;

    // 0x180601119: pop rbp
    rbp = v5727;

    // 0x1803f181c: mov rsp, r12
    rsp = v9592;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8121;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8477;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8725;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8945;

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
    r9 = v8982;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9266;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8595;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9298;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9311;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v9648;

    // 0x180185f4a: mov rdi, rcx
    rdi = v9634;

    // 0x180185f57: mov r15, rcx
    r15 = v9634;

    // 0x180185f5e: mov r13, r15
    r13 = v9798;

    // 0x180185f65: mov rbx, r15
    rbx = v9798;

    // 0x180185f6c: mov r12, r13
    r12 = v9804;

    // 0x180185f74: xor r12, r15
    r12 = v9824;

    // 0x180185f7b: xor r12, rdi
    r12 = v9838;

    // 0x180185f7e: shl rsi, 9
    rsi = t218;

    // 0x180185f82: or rsi, r8
    rsi = t219;

    // 0x180185f99: shr r13, cl
    r13 = 0x0;

    // 0x180185f9c: xor r15, r13
    r15 = v9798;

    // 0x180185fa3: xor r15, rdi
    r15 = v9880;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18018602e: xor r8, rdi
    r8 = v9969;

    // 0x180186031: xor r8, rax
    r8 = v9971;

    // 0x18018603e: imul rax, r12
    rax = 0x0;

    // 0x180186049: sub r9, rax
    r9 = v9991;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee7f = t227;
    *(uint8_t*)0x7fff001fee7e = t228;
    *(uint8_t*)0x7fff001fee7d = t229;
    *(uint8_t*)0x7fff001fee7c = t230;
    *(uint8_t*)0x7fff001fee7b = t231;
    *(uint8_t*)0x7fff001fee7a = t232;
    *(uint8_t*)0x7fff001fee79 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001feebf = t241;
    *(uint8_t*)0x7fff001feebe = t242;
    *(uint8_t*)0x7fff001feebd = t243;
    *(uint8_t*)0x7fff001feebc = t244;
    *(uint8_t*)0x7fff001feebb = t245;
    *(uint8_t*)0x7fff001feeba = t246;
    *(uint8_t*)0x7fff001feeb9 = t247;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t248;
    *(uint8_t*)0x7fff001feec6 = t249;
    *(uint8_t*)0x7fff001feec5 = t250;
    *(uint8_t*)0x7fff001feec4 = t251;
    *(uint8_t*)0x7fff001feec3 = t252;
    *(uint8_t*)0x7fff001feec2 = t253;
    *(uint8_t*)0x7fff001feec1 = t254;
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
    *(uint8_t*)0x7fff001feee7 = t255;
    *(uint8_t*)0x7fff001feee6 = t256;
    *(uint8_t*)0x7fff001feee5 = t257;
    *(uint8_t*)0x7fff001feee4 = t258;
    *(uint8_t*)0x7fff001feee3 = t259;
    *(uint8_t*)0x7fff001feee2 = t260;
    *(uint8_t*)0x7fff001feee1 = t261;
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
    *(uint8_t*)0x7fff001feeff = t262;
    *(uint8_t*)0x7fff001feefe = t263;
    *(uint8_t*)0x7fff001feefd = t264;
    *(uint8_t*)0x7fff001feefc = t265;
    *(uint8_t*)0x7fff001feefb = t266;
    *(uint8_t*)0x7fff001feefa = t267;
    *(uint8_t*)0x7fff001feef9 = t268;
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
    *(uint8_t*)0x7fff001fef0f = t269;
    *(uint8_t*)0x7fff001fef0e = t270;
    *(uint8_t*)0x7fff001fef0d = t271;
    *(uint8_t*)0x7fff001fef0c = t272;
    *(uint8_t*)0x7fff001fef0b = t273;
    *(uint8_t*)0x7fff001fef0a = t274;
    *(uint8_t*)0x7fff001fef09 = t275;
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
    *(uint8_t*)0x7fff001fef37 = t276;
    *(uint8_t*)0x7fff001fef36 = t277;
    *(uint8_t*)0x7fff001fef35 = t278;
    *(uint8_t*)0x7fff001fef34 = t279;
    *(uint8_t*)0x7fff001fef33 = t280;
    *(uint8_t*)0x7fff001fef32 = t281;
    *(uint8_t*)0x7fff001fef31 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef7f = t290;
    *(uint8_t*)0x7fff001fef7e = t291;
    *(uint8_t*)0x7fff001fef7d = t292;
    *(uint8_t*)0x7fff001fef7c = t293;
    *(uint8_t*)0x7fff001fef7b = t294;
    *(uint8_t*)0x7fff001fef7a = t295;
    *(uint8_t*)0x7fff001fef79 = t296;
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
    *(uint8_t*)0x7fff001fefbf = t297;
    *(uint8_t*)0x7fff001fefbe = t298;
    *(uint8_t*)0x7fff001fefbd = t299;
    *(uint8_t*)0x7fff001fefbc = t300;
    *(uint8_t*)0x7fff001fefbb = t301;
    *(uint8_t*)0x7fff001fefba = t302;
    *(uint8_t*)0x7fff001fefb9 = t303;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f5c28: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18155e285: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18155e293: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18155e2a8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1813429ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813429c6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t304;
    *(uint8_t*)0x7fff001fee06 = t305;
    *(uint8_t*)0x7fff001fee05 = t306;
    *(uint8_t*)0x7fff001fee04 = t307;
    *(uint8_t*)0x7fff001fee03 = t308;
    *(uint8_t*)0x7fff001fee02 = t309;
    *(uint8_t*)0x7fff001fee01 = t310;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1813429ea: mov dword ptr [rbp - 0x34], edx
    *(uint32_t*)0x7fff001fedfc = 0x10cceaf;

    // 0x181342a01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5a460da7caa1a5fe;

    // 0x181342a07: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x181342a8c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3040;

    // 0x181342b08: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t311;
    *(uint8_t*)0x7fff001fed9e = t312;
    *(uint8_t*)0x7fff001fed9d = t313;
    *(uint8_t*)0x7fff001fed9c = t314;
    *(uint8_t*)0x7fff001fed9b = t315;
    *(uint8_t*)0x7fff001fed9a = t316;
    *(uint8_t*)0x7fff001fed99 = t317;
    *(uint64_t*)0x7fff001fed98 = v3185;

    // 0x181342b19: and r10d, edx
    *(bytes<0>*)<sym> = t318;

    // 0x181342b39: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v3237;

    // 0x181342b4f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3260;

    // 0x181342b58: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t326;
    *(uint8_t*)0x7fff001feda6 = t327;
    *(uint8_t*)0x7fff001feda5 = t328;
    *(uint8_t*)0x7fff001feda4 = t329;
    *(uint8_t*)0x7fff001feda3 = t330;
    *(uint8_t*)0x7fff001feda2 = t331;
    *(uint8_t*)0x7fff001feda1 = t332;
    *(uint64_t*)0x7fff001feda0 = v3273;

    // 0x181342b67: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t333;
    *(uint8_t*)0x7fff001fed7e = t334;
    *(uint8_t*)0x7fff001fed7d = t335;
    *(uint8_t*)0x7fff001fed7c = t336;
    *(uint8_t*)0x7fff001fed7b = t337;
    *(uint8_t*)0x7fff001fed7a = t338;
    *(uint8_t*)0x7fff001fed79 = t339;
    *(uint64_t*)0x7fff001fed78 = v3286;

    // 0x181342b86: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t340;
    *(uint8_t*)0x7fff001fed8e = t341;
    *(uint8_t*)0x7fff001fed8d = t342;
    *(uint8_t*)0x7fff001fed8c = t343;
    *(uint8_t*)0x7fff001fed8b = t344;
    *(uint8_t*)0x7fff001fed8a = t345;
    *(uint8_t*)0x7fff001fed89 = t346;
    *(uint64_t*)0x7fff001fed88 = v3303;

    // 0x181342b95: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3316;

    // 0x181342b9d: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3329;

    // 0x181342bbe: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xc0e6b920e2807a04;

    // 0x181342bd1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf3614d6ccd3a078;

    // 0x181342be4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf3614d6ccd3a077;

    // 0x181342bed: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3400;

    // 0x181342c10: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x181342c2f: mov qword ptr [rdi + rdx], r11
    *(uint8_t*)0x7fff001ff037 = t340;
    *(uint8_t*)0x7fff001ff036 = t341;
    *(uint8_t*)0x7fff001ff035 = t342;
    *(uint8_t*)0x7fff001ff034 = t343;
    *(uint8_t*)0x7fff001ff033 = t344;
    *(uint8_t*)0x7fff001ff032 = t345;
    *(uint8_t*)0x7fff001ff031 = t346;
    *(uint64_t*)0x7fff001ff030 = v3303;

    // 0x181342c90: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001ff03f = t347;
    *(uint8_t*)0x7fff001ff03e = t348;
    *(uint8_t*)0x7fff001ff03d = t349;
    *(uint8_t*)0x7fff001ff03c = t350;
    *(uint8_t*)0x7fff001ff03b = t351;
    *(uint8_t*)0x7fff001ff03a = t352;
    *(uint8_t*)0x7fff001ff039 = t353;
    *(uint64_t*)0x7fff001ff038 = v3589;

    // 0x181342d20: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v3220;

    // 0x181342d3b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3789;

    // 0x181342d56: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t361;
    *(uint8_t*)0x7fff001fedd6 = t362;
    *(uint8_t*)0x7fff001fedd5 = t363;
    *(uint8_t*)0x7fff001fedd4 = t364;
    *(uint8_t*)0x7fff001fedd3 = t365;
    *(uint8_t*)0x7fff001fedd2 = t366;
    *(uint8_t*)0x7fff001fedd1 = t367;
    *(uint64_t*)0x7fff001fedd0 = v3812;

    // 0x181342d9c: cmp r9, rax
    *(bytes<0>*)<sym> = t368;

    // 0x181342da7: movzx eax, bl
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x181342daa: and ecx, eax
    *(bytes<0>*)<sym> = t371;

    // 0x181342daf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v3922;

    // 0x181342e9e: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v4211;

    // 0x181342ea5: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3783;

    // 0x181342ec7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4268;

    // 0x181342f13: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2aa68fdbce9174e8;

    // 0x181342f4b: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4424;

    // 0x181342f59: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4453;

    // 0x181342fa1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t386;
    *(uint8_t*)0x7fff001fede6 = t387;
    *(uint8_t*)0x7fff001fede5 = t388;
    *(uint8_t*)0x7fff001fede4 = t389;
    *(uint8_t*)0x7fff001fede3 = t390;
    *(uint8_t*)0x7fff001fede2 = t391;
    *(uint8_t*)0x7fff001fede1 = t392;
    *(uint64_t*)0x7fff001fede0 = v4537;

    // 0x181343045: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4726;

    // 0x181343093: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc8ab2ece774e8160;

    // 0x18134310d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v4997;

    // 0x181343129: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v3185;

    // 0x181343138: and r8d, edx
    *(bytes<0>*)<sym> = t400;

    // 0x1813431a8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v5133;

    // 0x1813431f0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5232;

    // 0x181343216: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t408;
    *(uint8_t*)0x7fff001fee46 = t409;
    *(uint8_t*)0x7fff001fee45 = t410;
    *(uint8_t*)0x7fff001fee44 = t411;
    *(uint8_t*)0x7fff001fee43 = t412;
    *(uint8_t*)0x7fff001fee42 = t413;
    *(uint8_t*)0x7fff001fee41 = t414;
    *(uint64_t*)0x7fff001fee40 = v5291;

    // 0x18134321a: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t415;
    *(uint8_t*)0x7fff001feebe = t416;
    *(uint8_t*)0x7fff001feebd = t417;
    *(uint8_t*)0x7fff001feebc = t418;
    *(uint8_t*)0x7fff001feebb = t419;
    *(uint8_t*)0x7fff001feeba = t420;
    *(uint8_t*)0x7fff001feeb9 = t421;
    *(uint64_t*)0x7fff001feeb8 = v5281;

    // 0x18134325b: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t422;
    *(uint8_t*)0x7fff001feec6 = t423;
    *(uint8_t*)0x7fff001feec5 = t424;
    *(uint8_t*)0x7fff001feec4 = t425;
    *(uint8_t*)0x7fff001feec3 = t426;
    *(uint8_t*)0x7fff001feec2 = t427;
    *(uint8_t*)0x7fff001feec1 = t428;
    *(uint64_t*)0x7fff001feec0 = v5360;

    // 0x18134329d: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t429;
    *(uint8_t*)0x7fff001fef7e = t430;
    *(uint8_t*)0x7fff001fef7d = t431;
    *(uint8_t*)0x7fff001fef7c = t432;
    *(uint8_t*)0x7fff001fef7b = t433;
    *(uint8_t*)0x7fff001fef7a = t434;
    *(uint8_t*)0x7fff001fef79 = t435;
    *(uint64_t*)0x7fff001fef78 = v5429;

    // 0x1813432ba: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v5460;

    // 0x181343323: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5591;

    // 0x18134334d: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v5634;

    // 0x1806004c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v5727;

    // 0x1806004db: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t443;
    *(uint8_t*)0x7fff001fed46 = t444;
    *(uint8_t*)0x7fff001fed45 = t445;
    *(uint8_t*)0x7fff001fed44 = t446;
    *(uint8_t*)0x7fff001fed43 = t447;
    *(uint8_t*)0x7fff001fed42 = t448;
    *(uint8_t*)0x7fff001fed41 = t449;
    *(uint64_t*)0x7fff001fed40 = v5756;

    // 0x180600503: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde2f32765d9ac6d5;

    // 0x18060050a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5797;

    // 0x180600521: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde2f32765d9ac6d6;

    // 0x180600532: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v5812;

    // 0x180600536: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5831;

    // 0x18060053d: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x2506b33;

    // 0x18060057d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x7c4806bb95a8a648;

    // 0x18060063f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6056;

    // 0x180600691: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe9e5c0207c470bd;

    // 0x18060069e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6293;

    // 0x18060074c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0xca;
    *(uint8_t*)0x7fff001fede4 = 0x53;
    *(uint8_t*)0x7fff001fede3 = 0x5d;
    *(uint8_t*)0x7fff001fede2 = 0xe7;
    *(uint8_t*)0x7fff001fede1 = 0x4f;
    *(uint64_t*)0x7fff001fede0 = v5769;

    // 0x180600753: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6511;

    // 0x18060079b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x897df2f880f53d2e;

    // 0x1806007d0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6666;

    // 0x180600860: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v5951;

    // 0x1806008ac: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806008eb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6999;

    // 0x1806009bb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7249;

    // 0x1806009c3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7267;

    // 0x1806009d1: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7284;

    // 0x1806009dc: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7302;

    // 0x1806009ec: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7326;

    // 0x180600a00: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v7353;

    // 0x180600a2b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t450;
    *(uint8_t*)0x7fff001fed56 = t451;
    *(uint8_t*)0x7fff001fed55 = t452;
    *(uint8_t*)0x7fff001fed54 = t453;
    *(uint8_t*)0x7fff001fed53 = t454;
    *(uint8_t*)0x7fff001fed52 = t455;
    *(uint8_t*)0x7fff001fed51 = t456;
    *(uint64_t*)0x7fff001fed50 = v7389;

    // 0x180600a48: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v7412;

    // 0x180600a52: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t457;
    *(uint8_t*)0x7fff001fedc6 = t458;
    *(uint8_t*)0x7fff001fedc5 = t459;
    *(uint8_t*)0x7fff001fedc4 = t460;
    *(uint8_t*)0x7fff001fedc3 = t461;
    *(uint8_t*)0x7fff001fedc2 = t462;
    *(uint8_t*)0x7fff001fedc1 = t463;
    *(uint64_t*)0x7fff001fedc0 = v7431;

    // 0x180600a5e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v7446;

    // 0x180600a6c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t471;
    *(uint8_t*)0x7fff001fed6e = t472;
    *(uint8_t*)0x7fff001fed6d = t473;
    *(uint8_t*)0x7fff001fed6c = t474;
    *(uint8_t*)0x7fff001fed6b = t475;
    *(uint8_t*)0x7fff001fed6a = t476;
    *(uint8_t*)0x7fff001fed69 = t477;
    *(uint64_t*)0x7fff001fed68 = v7459;

    // 0x180600a7a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t478;
    *(uint8_t*)0x7fff001fed66 = t479;
    *(uint8_t*)0x7fff001fed65 = t480;
    *(uint8_t*)0x7fff001fed64 = t481;
    *(uint8_t*)0x7fff001fed63 = t482;
    *(uint8_t*)0x7fff001fed62 = t483;
    *(uint8_t*)0x7fff001fed61 = t484;
    *(uint64_t*)0x7fff001fed60 = v7472;

    // 0x180600a88: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v7485;

    // 0x180600a9d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7500;

    // 0x180600ae1: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7515;

    // 0x180600b9a: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x8e;
    *(uint8_t*)0x7fff001fee0e = 0xe7;
    *(uint8_t*)0x7fff001fee0d = 0x66;
    *(uint8_t*)0x7fff001fee0c = 0x27;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x4f;
    *(uint8_t*)0x7fff001fee09 = 0x32;
    *(uint64_t*)0x7fff001fee08 = v7793;

    // 0x180600beb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t485;
    *(uint8_t*)0x7fff001fed86 = t486;
    *(uint8_t*)0x7fff001fed85 = t487;
    *(uint8_t*)0x7fff001fed84 = t488;
    *(uint8_t*)0x7fff001fed83 = t489;
    *(uint8_t*)0x7fff001fed82 = t490;
    *(uint8_t*)0x7fff001fed81 = t491;
    *(uint64_t*)0x7fff001fed80 = v7902;

    // 0x180600c35: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t492;
    *(uint8_t*)0x7fff001fed76 = t493;
    *(uint8_t*)0x7fff001fed75 = t494;
    *(uint8_t*)0x7fff001fed74 = t495;
    *(uint8_t*)0x7fff001fed73 = t496;
    *(uint8_t*)0x7fff001fed72 = t497;
    *(uint8_t*)0x7fff001fed71 = t498;
    *(uint64_t*)0x7fff001fed70 = v8014;

    // 0x180600c40: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v8014;

    // 0x180600c56: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t499;
    *(uint8_t*)0x7fff001feda6 = t500;
    *(uint8_t*)0x7fff001feda5 = t501;
    *(uint8_t*)0x7fff001feda4 = t502;
    *(uint8_t*)0x7fff001feda3 = t503;
    *(uint8_t*)0x7fff001feda2 = t504;
    *(uint8_t*)0x7fff001feda1 = t505;
    *(uint64_t*)0x7fff001feda0 = v8067;

    // 0x180600c6e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8099;

    // 0x180600c79: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t506;
    *(uint8_t*)0x7fff001fee4e = t507;
    *(uint8_t*)0x7fff001fee4d = t508;
    *(uint8_t*)0x7fff001fee4c = t509;
    *(uint8_t*)0x7fff001fee4b = t510;
    *(uint8_t*)0x7fff001fee4a = t511;
    *(uint8_t*)0x7fff001fee49 = t512;
    *(uint64_t*)0x7fff001fee48 = v8121;

    // 0x180600c7d: mov eax, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x180600c9c: cmp rax, rcx
    *(bytes<0>*)<sym> = t514;

    // 0x180600ca3: cmp rax, rdx
    *(bytes<0>*)<sym> = t515;

    // 0x180600ca6: sbb esi, 0
    *(bytes<0>*)<sym> = t516;

    // 0x180600cdc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8263;

    // 0x180600ce4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8278;

    // 0x180600d20: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8327;

    // 0x180600d8f: mov qword ptr [r9 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t517;
    *(uint8_t*)0x7fff001fee7e = t518;
    *(uint8_t*)0x7fff001fee7d = t519;
    *(uint8_t*)0x7fff001fee7c = t520;
    *(uint8_t*)0x7fff001fee7b = t521;
    *(uint8_t*)0x7fff001fee7a = t522;
    *(uint8_t*)0x7fff001fee79 = t523;
    *(uint64_t*)0x7fff001fee78 = v8477;

    // 0x180600db5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8523;

    // 0x180600e39: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8725;

    // 0x180600eed: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x6;
    *(uint8_t*)0x7fff001feec1 = 0x51;
    *(uint64_t*)0x7fff001feec0 = v8945;

    // 0x180600f0d: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t524;
    *(uint8_t*)0x7fff001fef0e = t525;
    *(uint8_t*)0x7fff001fef0d = t526;
    *(uint8_t*)0x7fff001fef0c = t527;
    *(uint8_t*)0x7fff001fef0b = t528;
    *(uint8_t*)0x7fff001fef0a = t529;
    *(uint8_t*)0x7fff001fef09 = t530;
    *(uint64_t*)0x7fff001fef08 = v8982;

    // 0x180601013: mov qword ptr [r10 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9266;

    // 0x18060101a: mov qword ptr [r10 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t531;
    *(uint8_t*)0x7fff001fef66 = t532;
    *(uint8_t*)0x7fff001fef65 = t533;
    *(uint8_t*)0x7fff001fef64 = t534;
    *(uint8_t*)0x7fff001fef63 = t535;
    *(uint8_t*)0x7fff001fef62 = t536;
    *(uint8_t*)0x7fff001fef61 = t537;
    *(uint64_t*)0x7fff001fef60 = v8595;

    // 0x180601028: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t538;
    *(uint8_t*)0x7fff001fef7e = t539;
    *(uint8_t*)0x7fff001fef7d = t540;
    *(uint8_t*)0x7fff001fef7c = t541;
    *(uint8_t*)0x7fff001fef7b = t542;
    *(uint8_t*)0x7fff001fef7a = t543;
    *(uint8_t*)0x7fff001fef79 = t544;
    *(uint64_t*)0x7fff001fef78 = v9298;

    // 0x180601033: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9311;

    // 0x18060107d: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9400;

    // 0x1806010b6: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t545;
    *(uint8_t*)0x7fff001fefe6 = t546;
    *(uint8_t*)0x7fff001fefe5 = t547;
    *(uint8_t*)0x7fff001fefe4 = t548;
    *(uint8_t*)0x7fff001fefe3 = t549;
    *(uint8_t*)0x7fff001fefe2 = t550;
    *(uint8_t*)0x7fff001fefe1 = t551;
    *(uint64_t*)0x7fff001fefe0 = v9463;

    // 0x1803f181f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1824;

    // 0x1803f182c: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1831;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t552;
    *(uint8_t*)0x7fff001feff6 = t553;
    *(uint8_t*)0x7fff001feff5 = t554;
    *(uint8_t*)0x7fff001feff4 = t555;
    *(uint8_t*)0x7fff001feff3 = t556;
    *(uint8_t*)0x7fff001feff2 = t557;
    *(uint8_t*)0x7fff001feff1 = t558;
    *(uint64_t*)0x7fff001feff0 = v9642;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t559;
    *(uint8_t*)0x7fff001fefee = t560;
    *(uint8_t*)0x7fff001fefed = t561;
    *(uint8_t*)0x7fff001fefec = t562;
    *(uint8_t*)0x7fff001fefeb = t563;
    *(uint8_t*)0x7fff001fefea = t564;
    *(uint8_t*)0x7fff001fefe9 = t565;
    *(uint64_t*)0x7fff001fefe8 = v9646;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t566;
    *(uint8_t*)0x7fff001fefe6 = t567;
    *(uint8_t*)0x7fff001fefe5 = t568;
    *(uint8_t*)0x7fff001fefe4 = t569;
    *(uint8_t*)0x7fff001fefe3 = t570;
    *(uint8_t*)0x7fff001fefe2 = t571;
    *(uint8_t*)0x7fff001fefe1 = t572;
    *(uint64_t*)0x7fff001fefe0 = v9666;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9656;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t573;
    *(uint8_t*)0x7fff001fefd6 = t574;
    *(uint8_t*)0x7fff001fefd5 = t575;
    *(uint8_t*)0x7fff001fefd4 = t576;
    *(uint8_t*)0x7fff001fefd3 = t577;
    *(uint8_t*)0x7fff001fefd2 = t578;
    *(uint8_t*)0x7fff001fefd1 = t579;
    *(uint64_t*)0x7fff001fefd0 = v9662;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t580;
    *(uint8_t*)0x7fff001fefce = t581;
    *(uint8_t*)0x7fff001fefcd = t582;
    *(uint8_t*)0x7fff001fefcc = t583;
    *(uint8_t*)0x7fff001fefcb = t584;
    *(uint8_t*)0x7fff001fefca = t585;
    *(uint8_t*)0x7fff001fefc9 = t586;
    *(uint64_t*)0x7fff001fefc8 = v9620;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t587;
    *(uint8_t*)0x7fff001fefc6 = t588;
    *(uint8_t*)0x7fff001fefc5 = t589;
    *(uint8_t*)0x7fff001fefc4 = t590;
    *(uint8_t*)0x7fff001fefc3 = t591;
    *(uint8_t*)0x7fff001fefc2 = t592;
    *(uint8_t*)0x7fff001fefc1 = t593;
    *(uint64_t*)0x7fff001fefc0 = v9654;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a5808a88: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
