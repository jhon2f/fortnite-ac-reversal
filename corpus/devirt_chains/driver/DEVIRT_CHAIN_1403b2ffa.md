# Devirtualized pseudocode — chain driver_1403b2ffa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b2ffa` |
| seed | `0xb73234ff7c74bb3d` |
| insns_emulated | `4000` |
| expected_insns | `1581` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb4fc480018d3611c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1512 |
| raw mem_writes | 6134 |
| stmts after lifting | 3066 |
| constant-only writes before fold | 1787 |
| constant-only writes after fold  | 1787 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 1027 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0xd3e975e30a426f8
   rcx = 0x223230af4705476b
   rdx = 0xb4fc480018d34ee8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb4fc480018d3611e
```

## CSE common sub-expressions

```
    t1 = (v2918 ^ v2916)
    t2 = (v2920 * v2916)
    t3 = (v2931 >> 0x3c)
    t4 = (v2955 >> 0x2c)
    t5 = zext<?>(v2966)
    t6 = (v2959 >> (zext<64>(extract<7:0>(v2933)) & 0x3f))
    t7 = (v2969 ^ v2927)
    t8 = (v2976 * v2916)
    t9 = (v2989 ^ v2987)
   t10 = (v2991 * v2987)
   t11 = (v3002 >> 0x3c)
   t12 = (v3011 >> 0x2c)
   t13 = zext<?>(v3022)
   t14 = (v3015 >> (zext<64>(extract<7:0>(v3004)) & 0x3f))
   t15 = (v3025 ^ v2998)
   t16 = (v3032 * v2987)
   t17 = (v2983 ^ v3039)
   t18 = (v3050 ^ v3043)
   t19 = (v3074 ^ v3072)
   t20 = (v3076 * v3072)
   t21 = (v3087 >> 0x3c)
   t22 = (v3096 >> 0x2c)
   t23 = zext<?>(v3111)
   t24 = (v3104 >> (zext<64>(extract<7:0>(v3089)) & 0x3f))
   t25 = (v3114 ^ v3083)
   t26 = (v3121 * v3072)
   t27 = (v3128 ^ v3039)
   t28 = (v3150 ^ v3143)
   t29 = (v3152 | v3059)
   t30 = concat(0x0, ((v3196 == 1) ? 0x1 : 0x0))
   t31 = (v3202 ^ v3200)
   t32 = (v3204 * v3200)
   t33 = (v3215 >> 0x3c)
   t34 = (v3235 >> 0x2c)
   t35 = zext<?>(v3246)
   t36 = (v3239 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t37 = (v3249 ^ v3211)
   t38 = (v3256 * v3200)
   t39 = (v3263 ^ v3039)
   t40 = (v3274 ^ v3267)
   t41 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3298)
   t43 = (v2908 * v3299)
   t44 = (v3318 + v3326)
   t45 = (v3360 - v2794)
   t46 = (v3370 - v3342)
   t47 = (v3380 + v3372)
   t48 = (v3390 - v3182)
   t49 = (v3342 + v3392)
   t50 = (v3408 + v3400)
   t51 = (v3382 * v3306)
   t52 = (v3410 + v3418)
   t53 = (v3639 * v3306)
   t54 = (v3657 + v3676)
   t55 = (v3362 * v3306)
   t56 = (v3688 + v3392)
   t57 = (v6317 ^ v6315)
   t58 = (v6319 * v6315)
   t59 = (v6330 >> 0x3c)
   t60 = (v6339 >> 0x2c)
   t61 = zext<?>(v6350)
   t62 = (v6343 >> (zext<64>(extract<7:0>(v6332)) & 0x3f))
   t63 = (v6353 ^ v6326)
   t64 = (v6360 * v6315)
   t65 = (v6367 ^ v3039)
   t66 = (v6459 + v6417)
   t67 = (v6407 + v6444)
   t68 = (v6497 + v6489)
   t69 = (v6395 + v6509)
   t70 = (v6629 + v6621)
   t71 = zext<?>(v6716)
   t72 = zext<?>(v6719)
   t73 = zext<?>(v6727)
   t74 = zext<?>(v6736)
   t75 = zext<?>(v6741)
   t76 = zext<?>(v6749)
   t77 = zext<?>(v6758)
   t78 = zext<?>(v6767)
   t79 = zext<?>(v6776)
   t80 = (v6784 >> 0x1a)
   t81 = (v6793 >> 0x19)
   t82 = zext<?>(v6802)
   t83 = concat(0x0, ((v6819 == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((~(v6836) & ~(v6840)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6844)
   t86 = zext<?>(v6855)
   t87 = zext<?>(v6860)
   t88 = zext<?>(v6868)
   t89 = zext<?>(v6877)
   t90 = zext<?>(v6886)
   t91 = (v6878 << 0x1a)
   t92 = (v6777 | v6894)
   t93 = (v6908 >> 0x34)
   t94 = (v6917 >> 0x33)
   t95 = zext<?>(v6926)
   t96 = concat(0x0, ((v6943 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v6963 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6967)
   t99 = zext<?>(v6975)
  t100 = concat(0x0, (((~(v6992) & ~(v6996)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7007)
  t102 = concat(0x0, ((v7013 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v7017)
  t104 = zext<?>(v7025)
  t105 = zext<?>(v7033)
  t106 = zext<?>(v7042)
  t107 = zext<?>(v7051)
  t108 = (v7060 & v6901)
  t109 = zext<?>(v7069)
  t110 = (v7070 << 0x34)
  t111 = (v7062 | v7078)
  t112 = (v7092 - v7085)
  t113 = zext<?>(v7110)
  t114 = zext<?>(v7115)
  t115 = zext<?>(v7125)
  t116 = zext<?>(v7128)
  t117 = zext<?>(v7136)
  t118 = zext<?>(v7145)
  t119 = zext<?>(v7154)
  t120 = zext<?>(v7162)
  t121 = zext<?>(v7171)
  t122 = zext<?>(v7180)
  t123 = zext<?>(v7189)
  t124 = (v7197 >> 0x1d)
  t125 = zext<?>(v7206)
  t126 = zext<?>(v7209)
  t127 = (v7219 >> 0x1c)
  t128 = zext<?>(v7228)
  t129 = concat(0x0, (((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v7261)
  t131 = zext<?>(v7272)
  t132 = zext<?>(v7281)
  t133 = (v7282 << 0x1d)
  t134 = (v7190 | v7292)
  t135 = zext<?>(v7306)
  t136 = (v7314 >> 0x3a)
  t137 = (v7108 >> 0x39)
  t138 = concat(extract<63:8>(v7323), (extract<7:0>(v7323) & 0x26))
  t139 = zext<?>(v7337)
  t140 = concat(extract<63:8>(v7307), (((~(v7347) & ~(v7351)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7355)
  t142 = zext<?>(v7363)
  t143 = concat(extract<63:8>(v7364), ((v7377 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0) & ((v7377 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, (((((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0) & ((v7377 == 1) ? 0x1 : 0x0)) | (((~(v7347) & ~(v7351)) == 1) ? 0x1 : 0x0)))
  t146 = concat(0x0, ((((((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0) & ((v7377 == 1) ? 0x1 : 0x0)) | (((~(v7347) & ~(v7351)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7323) & 0x26)))
  t147 = concat(extract<63:8>(v7316), (extract<7:0>(v7316) + zext<?>(v7404)))
  t148 = concat(extract<63:8>(v7316), ((extract<7:0>(v7316) + zext<?>(v7404)) - ((((((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0) & ((v7377 == 1) ? 0x1 : 0x0)) | (((~(v7347) & ~(v7351)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7323) & 0x26))))
  t149 = (v7426 & v7299)
  t150 = concat(extract<63:8>(v7316), (((extract<7:0>(v7316) + zext<?>(v7404)) - ((((((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0) & ((v7377 == 1) ? 0x1 : 0x0)) | (((~(v7347) & ~(v7351)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7323) & 0x26))) + 0x33))
  t151 = zext<?>(v7446)
  t152 = (v7447 << 0x3a)
  t153 = (v7435 | v7449)
  t154 = (v7832 - v7834)
  t155 = (v8079 * v8073)
  t156 = (v8075 - v8087)
  t157 = (v8081 - v8087)
  t158 = (v8288 - v8295)
  t159 = (v8305 + v8297)
  t160 = -(v8295)
  t161 = (v8453 | v3052)
  t162 = (v8455 | v3152)
  t163 = concat(extract<63:8>(v8472), ((v8477 == 0) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v8472), (((v8477 == 0) ? 0x1 : 0x0) | 0x1))
  t165 = zext<?>(v8529)
  t166 = zext<?>(v8539)
  t167 = (v8565 * v8547)
  t168 = -(v8592)
  t169 = (v8775 + v8787)
  t170 = (v8825 + v8817)
  t171 = (v9064 - v9057)
  t172 = (v9074 + v9066)
  t173 = zext<?>(v9174)
  t174 = zext<?>(v9182)
  t175 = (v9190 * v9076)
  t176 = (v9203 + v9197)
  t177 = (v9888 - v9890)
  t178 = (v9892 * v8547)
  t179 = (v9900 + v9890)
  t180 = (v9970 - v9977)
  t181 = (v9987 + v9979)
  t182 = (v10006 - v9977)
  t183 = (v10045 - v9977)
  t184 = (v10096 - v10100)
  t185 = (v10110 + v10102)
  t186 = (v10129 - v10100)
  t187 = (v10179 + v10171)
  t188 = (v10563 - v10499)
  t189 = (v10585 + v10573)
  t190 = (v10605 + v10603)
  t191 = (v10573 + v6509)
  t192 = (v10645 + v10643)
  t193 = (v11000 * v10998)
  t194 = (v11006 >> 0x20)
  t195 = (v11015 >> 0x3c)
  t196 = (v11008 >> (zext<64>(extract<7:0>(v11017)) & 0x3f))
  t197 = (v11024 ^ v11002)
  t198 = (v11031 * v10998)
  t199 = (v11038 ^ v10996)
  t200 = concat(extract<63:8>(v10936), 0x0)
  t201 = (v11053 * v11042)
  t202 = (v11059 ^ v10996)
  t203 = (v11061 ^ v11055)
  t204 = (v11075 * v11042)
  t205 = (v11081 - v11077)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<31:0>(v2933)
  t291 = extract<31:0>(v3004)
  t292 = extract<63:56>(v3052)
  t293 = extract<55:48>(v3052)
  t294 = extract<47:40>(v3052)
  t295 = extract<39:32>(v3052)
  t296 = extract<31:24>(v3052)
  t297 = extract<23:16>(v3052)
  t298 = extract<15:8>(v3052)
  t299 = extract<31:0>(v3089)
  t300 = extract<63:56>(v3039)
  t301 = extract<55:48>(v3039)
  t302 = extract<47:40>(v3039)
  t303 = extract<39:32>(v3039)
  t304 = extract<31:24>(v3039)
  t305 = extract<23:16>(v3039)
  t306 = extract<15:8>(v3039)
  t307 = extract<63:56>(v3152)
  t308 = extract<55:48>(v3152)
  t309 = extract<47:40>(v3152)
  t310 = extract<39:32>(v3152)
  t311 = extract<31:24>(v3152)
  t312 = extract<23:16>(v3152)
  t313 = extract<15:8>(v3152)
  t314 = extract<31:0>(v3217)
  t315 = extract<63:56>(v3276)
  t316 = extract<55:48>(v3276)
  t317 = extract<47:40>(v3276)
  t318 = extract<39:32>(v3276)
  t319 = extract<31:24>(v3276)
  t320 = extract<23:16>(v3276)
  t321 = extract<15:8>(v3276)
  t322 = (extract<31:0>(v3296) & extract<31:0>(v3198))
  t323 = extract<63:56>(v2794)
  t324 = extract<55:48>(v2794)
  t325 = extract<47:40>(v2794)
  t326 = extract<39:32>(v2794)
  t327 = extract<31:24>(v2794)
  t328 = extract<23:16>(v2794)
  t329 = extract<15:8>(v2794)
  t330 = extract<63:56>(v3451)
  t331 = extract<55:48>(v3451)
  t332 = extract<47:40>(v3451)
  t333 = extract<39:32>(v3451)
  t334 = extract<31:24>(v3451)
  t335 = extract<23:16>(v3451)
  t336 = extract<15:8>(v3451)
  t337 = extract<63:56>(v3464)
  t338 = extract<55:48>(v3464)
  t339 = extract<47:40>(v3464)
  t340 = extract<39:32>(v3464)
  t341 = extract<31:24>(v3464)
  t342 = extract<23:16>(v3464)
  t343 = extract<15:8>(v3464)
  t344 = extract<63:56>(v3490)
  t345 = extract<55:48>(v3490)
  t346 = extract<47:40>(v3490)
  t347 = extract<39:32>(v3490)
  t348 = extract<31:24>(v3490)
  t349 = extract<23:16>(v3490)
  t350 = extract<15:8>(v3490)
  t351 = extract<63:56>(v3503)
  t352 = extract<55:48>(v3503)
  t353 = extract<47:40>(v3503)
  t354 = extract<39:32>(v3503)
  t355 = extract<31:24>(v3503)
  t356 = extract<23:16>(v3503)
  t357 = extract<15:8>(v3503)
  t358 = extract<63:56>(v3529)
  t359 = extract<55:48>(v3529)
  t360 = extract<47:40>(v3529)
  t361 = extract<39:32>(v3529)
  t362 = extract<31:24>(v3529)
  t363 = extract<23:16>(v3529)
  t364 = extract<15:8>(v3529)
  t365 = extract<63:56>(v3568)
  t366 = extract<55:48>(v3568)
  t367 = extract<47:40>(v3568)
  t368 = extract<39:32>(v3568)
  t369 = extract<31:24>(v3568)
  t370 = extract<23:16>(v3568)
  t371 = extract<15:8>(v3568)
  t372 = extract<63:56>(v3581)
  t373 = extract<55:48>(v3581)
  t374 = extract<47:40>(v3581)
  t375 = extract<39:32>(v3581)
  t376 = extract<31:24>(v3581)
  t377 = extract<23:16>(v3581)
  t378 = extract<15:8>(v3581)
  t379 = extract<63:56>(v3594)
  t380 = extract<55:48>(v3594)
  t381 = extract<47:40>(v3594)
  t382 = extract<39:32>(v3594)
  t383 = extract<31:24>(v3594)
  t384 = extract<23:16>(v3594)
  t385 = extract<15:8>(v3594)
  t386 = extract<63:56>(v3306)
  t387 = extract<55:48>(v3306)
  t388 = extract<47:40>(v3306)
  t389 = extract<39:32>(v3306)
  t390 = extract<31:24>(v3298)
  t391 = extract<23:16>(v3298)
  t392 = extract<15:8>(v3298)
  t393 = extract<31:0>(v6332)
  t394 = extract<63:56>(v6371)
  t395 = extract<55:48>(v6371)
  t396 = extract<47:40>(v6371)
  t397 = extract<39:32>(v6371)
  t398 = extract<31:24>(v6371)
  t399 = extract<23:16>(v6371)
  t400 = extract<15:8>(v6371)
  t401 = extract<31:0>(v6714)
  t402 = (v6716 & 0x70c2c6)
  t403 = (v6719 + v6719)
  t404 = extract<31:0>((v6714 + v6712))
  t405 = (v6736 & 0x3ffffff)
  t406 = -(v6727)
  t407 = (v6749 + extract<31:0>(v6714))
  t408 = (v6758 + 0x70c2c6)
  t409 = (v6767 & 0x3ffffff)
  t410 = (extract<31:0>(v6795) & 0xef99f8)
  t411 = (v6741 - 0x70c2c6)
  t412 = (v6776 - v6741)
  t413 = (extract<31:0>(v6786) + extract<31:0>(v6825))
  t414 = extract<31:0>((v6845 + v6853))
  t415 = (v6855 & 0x3ffffff)
  t416 = (v6855 - v6802)
  t417 = (v6868 - extract<31:0>(v6842))
  t418 = (0x3ffffff & v6877)
  t419 = (extract<31:0>(v6919) & 0xf81)
  t420 = (v6860 - 0x277ccfc)
  t421 = (v6844 & 0x3ffffff)
  t422 = (extract<31:0>(v6965) & extract<31:0>(v6825))
  t423 = (v6967 | extract<31:0>(v6949))
  t424 = (v6886 - v6860)
  t425 = (v6802 | extract<31:0>(v6842))
  t426 = (extract<31:0>(v7015) & extract<31:0>(v6842))
  t427 = (v7017 | extract<31:0>(v6998))
  t428 = (v7025 + v6926)
  t429 = (v6975 + extract<31:0>(v6910))
  t430 = (v7042 - v7033)
  t431 = (v7051 + 0xfc0)
  t432 = extract<31:0>(v7108)
  t433 = (v7110 & 0x1fffffff)
  t434 = (v7125 & 0xbf92c51)
  t435 = (v7128 + v7128)
  t436 = (0xbf92c51 + extract<31:0>(v7108))
  t437 = (v7145 & 0x1fffffff)
  t438 = -(v7136)
  t439 = (v7162 + extract<31:0>(v6714))
  t440 = (v7171 + 0xbf92c51)
  t441 = (v7180 & 0x1fffffff)
  t442 = extract<31:0>(v7199)
  t443 = (v7206 & 0x1fffffff)
  t444 = (extract<31:0>(v7221) & 0x9965a54)
  t445 = (v7189 - v7154)
  t446 = (v7154 - v7115)
  t447 = ((extract<31:0>(v7199) + 0x4cb2d2a) + zext<?>(v7255))
  t448 = (v7261 - v7228)
  t449 = (v7272 - extract<31:0>(v7251))
  t450 = (v7281 & 0x1fffffff)
  t451 = (v7261 & 0x1fffffff)
  t452 = (v7306 - v7337)
  t453 = (v7228 | extract<31:0>(v7251))
  t454 = -(v7355)
  t455 = (v7363 & 0x1fffffff)
  t456 = (v7337 - v7209)
  t457 = (((extract<7:0>(v7316) + zext<?>(v7404)) - ((((((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0) & ((v7377 == 1) ? 0x1 : 0x0)) | (((~(v7347) & ~(v7351)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7323) & 0x26))) + 0x33)
  t458 = zext<?>(v7445)
  t459 = extract<63:56>(v7504)
  t460 = extract<55:48>(v7504)
  t461 = extract<47:40>(v7504)
  t462 = extract<39:32>(v7504)
  t463 = extract<31:24>(v7504)
  t464 = extract<23:16>(v7504)
  t465 = extract<15:8>(v7504)
  t466 = extract<63:56>(v7524)
  t467 = extract<55:48>(v7524)
  t468 = extract<47:40>(v7524)
  t469 = extract<39:32>(v7524)
  t470 = extract<31:24>(v7524)
  t471 = extract<23:16>(v7524)
  t472 = extract<15:8>(v7524)
  t473 = extract<63:56>(v8265)
  t474 = extract<55:48>(v8265)
  t475 = extract<47:40>(v8265)
  t476 = extract<39:32>(v8265)
  t477 = extract<31:24>(v8265)
  t478 = extract<23:16>(v8265)
  t479 = extract<15:8>(v8265)
  t480 = (((v8477 == 0) ? 0x1 : 0x0) | 0x1)
  t481 = zext<?>(v8528)
  t482 = extract<31:24>(v8529)
  t483 = extract<23:16>(v8529)
  t484 = extract<15:8>(v8529)
  t485 = (0x1 & v8529)
  t486 = extract<63:56>(v8547)
  t487 = extract<55:48>(v8547)
  t488 = extract<47:40>(v8547)
  t489 = extract<39:32>(v8547)
  t490 = extract<31:24>(v8539)
  t491 = extract<23:16>(v8539)
  t492 = extract<15:8>(v8539)
  t493 = extract<63:56>(v8571)
  t494 = extract<55:48>(v8571)
  t495 = extract<47:40>(v8571)
  t496 = extract<39:32>(v8571)
  t497 = extract<31:24>(v8571)
  t498 = extract<23:16>(v8571)
  t499 = extract<15:8>(v8571)
  t500 = extract<63:56>(v9115)
  t501 = extract<55:48>(v9115)
  t502 = extract<47:40>(v9115)
  t503 = extract<39:32>(v9115)
  t504 = extract<31:24>(v9115)
  t505 = extract<23:16>(v9115)
  t506 = extract<15:8>(v9115)
  t507 = extract<63:56>(v8445)
  t508 = extract<55:48>(v8445)
  t509 = extract<47:40>(v8445)
  t510 = extract<39:32>(v8445)
  t511 = extract<31:24>(v8445)
  t512 = extract<23:16>(v8445)
  t513 = extract<15:8>(v8445)
  t514 = extract<63:56>(v9139)
  t515 = extract<55:48>(v9139)
  t516 = extract<47:40>(v9139)
  t517 = extract<39:32>(v9139)
  t518 = extract<31:24>(v9139)
  t519 = extract<23:16>(v9139)
  t520 = extract<15:8>(v9139)
  t521 = extract<63:56>(v8969)
  t522 = extract<55:48>(v8969)
  t523 = extract<47:40>(v8969)
  t524 = extract<39:32>(v8969)
  t525 = extract<31:24>(v8969)
  t526 = extract<23:16>(v8969)
  t527 = extract<15:8>(v8969)
  t528 = (0x1 & v9174)
  t529 = extract<63:56>(v9211)
  t530 = extract<55:48>(v9211)
  t531 = extract<47:40>(v9211)
  t532 = extract<39:32>(v9211)
  t533 = extract<31:24>(v9211)
  t534 = extract<23:16>(v9211)
  t535 = extract<15:8>(v9211)
  t536 = extract<63:56>(v9904)
  t537 = extract<55:48>(v9904)
  t538 = extract<47:40>(v9904)
  t539 = extract<39:32>(v9904)
  t540 = extract<31:24>(v9904)
  t541 = extract<23:16>(v9904)
  t542 = extract<15:8>(v9904)
  t543 = extract<63:56>(v10008)
  t544 = extract<55:48>(v10008)
  t545 = extract<47:40>(v10008)
  t546 = extract<39:32>(v10008)
  t547 = extract<31:24>(v10008)
  t548 = extract<23:16>(v10008)
  t549 = extract<15:8>(v10008)
  t550 = extract<63:56>(v10343)
  t551 = extract<55:48>(v10343)
  t552 = extract<47:40>(v10343)
  t553 = extract<39:32>(v10343)
  t554 = extract<31:24>(v10343)
  t555 = extract<23:16>(v10343)
  t556 = extract<15:8>(v10343)
  t557 = extract<63:56>(v10480)
  t558 = extract<55:48>(v10480)
  t559 = extract<47:40>(v10480)
  t560 = extract<39:32>(v10480)
  t561 = extract<31:24>(v10480)
  t562 = extract<23:16>(v10480)
  t563 = extract<15:8>(v10480)
  t564 = extract<63:56>(v10906)
  t565 = extract<55:48>(v10906)
  t566 = extract<47:40>(v10906)
  t567 = extract<39:32>(v10906)
  t568 = extract<31:24>(v10906)
  t569 = extract<23:16>(v10906)
  t570 = extract<15:8>(v10906)
  t571 = extract<63:56>(v10936)
  t572 = extract<55:48>(v10936)
  t573 = extract<47:40>(v10936)
  t574 = extract<39:32>(v10936)
  t575 = extract<31:24>(v10936)
  t576 = extract<23:16>(v10936)
  t577 = extract<15:8>(v10936)
  t578 = extract<7:0>(v11077)
  t579 = (0x2 * extract<7:0>(v11077))
  t580 = (0x3 * extract<7:0>(v11077))
  t581 = (0x4 * extract<7:0>(v11077))
  t582 = (0x5 * extract<7:0>(v11077))
  t583 = (0x6 * extract<7:0>(v11077))
  t584 = (0x7 * extract<7:0>(v11077))
  t585 = (0x8 * extract<7:0>(v11077))
  t586 = (0x9 * extract<7:0>(v11077))
  t587 = (0xa * extract<7:0>(v11077))
  t588 = (0xb * extract<7:0>(v11077))
  t589 = (0xc * extract<7:0>(v11077))
  t590 = (0xd * extract<7:0>(v11077))
  t591 = (0xe * extract<7:0>(v11077))
  t592 = (0xf * extract<7:0>(v11077))
  t593 = (0x10 * extract<7:0>(v11077))
  t594 = (0x11 * extract<7:0>(v11077))
  t595 = (0x12 * extract<7:0>(v11077))
  t596 = (0x13 * extract<7:0>(v11077))
  t597 = (0x14 * extract<7:0>(v11077))
  t598 = (0x15 * extract<7:0>(v11077))
  t599 = (0x16 * extract<7:0>(v11077))
  t600 = (0x17 * extract<7:0>(v11077))
  t601 = (0x18 * extract<7:0>(v11077))
  t602 = (0x19 * extract<7:0>(v11077))
  t603 = (0x1a * extract<7:0>(v11077))
  t604 = (0x1b * extract<7:0>(v11077))
  t605 = (0x1c * extract<7:0>(v11077))
  t606 = (0x1d * extract<7:0>(v11077))
  t607 = (0x1e * extract<7:0>(v11077))
  t608 = (0x1f * extract<7:0>(v11077))
  t609 = (0x20 * extract<7:0>(v11077))
  t610 = (0x21 * extract<7:0>(v11077))
  t611 = (0x22 * extract<7:0>(v11077))
  t612 = (0x23 * extract<7:0>(v11077))
  t613 = (0x24 * extract<7:0>(v11077))
  t614 = (0x25 * extract<7:0>(v11077))
  t615 = (0x26 * extract<7:0>(v11077))
  t616 = (0x27 * extract<7:0>(v11077))
  t617 = (0x28 * extract<7:0>(v11077))
  t618 = (0x29 * extract<7:0>(v11077))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14266a7b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b52ce6: mov rbp, rsp
    rbp = v2770;

    // 0x141b52cf0: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b52cf8: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141b52d00: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141b52d3d: mov rax, rdx
    rax = v2796;

    // 0x141b52d59: mov rcx, rdx
    rcx = v2866;

    // 0x141b52d76: mov rbx, rsi
    rbx = v2794;

    // 0x141b52d79: xor rbx, r9
    rbx = t1;

    // 0x141b52d7c: imul rbx, r9
    rbx = t2;

    // 0x141b52d80: mov rdx, rbx
    rdx = v2927;

    // 0x141b52d83: shr rdx, 0x3c
    rdx = t3;

    // 0x141b52d8b: mov r8, rbx
    r8 = v2927;

    // 0x141b52d90: shr r8, cl
    r8 = t4;

    // 0x141b52d93: mov ecx, edx
    rcx = t5;

    // 0x141b52d95: shr r8, cl
    r8 = t6;

    // 0x141b52d98: xor r8, rbx
    r8 = t7;

    // 0x141b52d9b: imul r8, r9
    r8 = t8;

    // 0x141b52da9: mov rbx, rsi
    rbx = v2794;

    // 0x141b52dac: xor rbx, r9
    rbx = t9;

    // 0x141b52daf: imul rbx, r9
    rbx = t10;

    // 0x141b52db3: mov rdx, rbx
    rdx = v2998;

    // 0x141b52db6: shr rdx, 0x3c
    rdx = t11;

    // 0x141b52dba: mov r10, rbx
    r10 = v2998;

    // 0x141b52dbf: shr r10, cl
    r10 = t12;

    // 0x141b52dc2: mov ecx, edx
    rcx = t13;

    // 0x141b52dc4: shr r10, cl
    r10 = t14;

    // 0x141b52dc7: xor r10, rbx
    r10 = t15;

    // 0x141b52dca: imul r10, r9
    r10 = t16;

    // 0x141b52dce: xor r8, r10
    r8 = t17;

    // 0x141b52ddb: xor rcx, r8
    rcx = t18;

    // 0x141b52dde: mov r14, rcx
    r14 = v3052;

    // 0x141b52df2: mov r9, rsi
    r9 = v2794;

    // 0x141b52df5: xor r9, r8
    r9 = t19;

    // 0x141b52df8: imul r9, r8
    r9 = t20;

    // 0x141b52dfc: mov rdx, r9
    rdx = v3083;

    // 0x141b52dff: shr rdx, 0x3c
    rdx = t21;

    // 0x141b52e03: mov rbx, r9
    rbx = v3083;

    // 0x141b52e0b: shr rbx, cl
    rbx = t22;

    // 0x141b52e0e: mov ecx, edx
    rcx = t23;

    // 0x141b52e10: shr rbx, cl
    rbx = t24;

    // 0x141b52e13: xor rbx, r9
    rbx = t25;

    // 0x141b52e16: imul rbx, r8
    rbx = t26;

    // 0x141b52e21: xor rbx, r10
    rbx = t27;

    // 0x141b52e2e: xor rcx, rbx
    rcx = t28;

    // 0x141b52e3f: mov r9, r13
    r9 = v2792;

    // 0x141b52e45: mov r13, rdx
    r13 = v3170;

    // 0x141b52e4a: or rcx, r14
    rcx = t29;

    // 0x141b52e4d: sete bl
    rbx = t30;

    // 0x141b52e5a: mov r15, rsi
    r15 = v2794;

    // 0x141b52e5d: xor r15, r14
    r15 = t31;

    // 0x141b52e60: imul r15, r14
    r15 = t32;

    // 0x141b52e64: mov rdx, r15
    rdx = v3211;

    // 0x141b52e67: shr rdx, 0x3c
    rdx = t33;

    // 0x141b52e6f: mov r12, r15
    r12 = v3211;

    // 0x141b52e74: shr r12, cl
    r12 = t34;

    // 0x141b52e77: mov ecx, edx
    rcx = t35;

    // 0x141b52e79: shr r12, cl
    r12 = t36;

    // 0x141b52e7c: xor r12, r15
    r12 = t37;

    // 0x141b52e7f: imul r12, r14
    r12 = t38;

    // 0x141b52e83: xor r12, r10
    r12 = t39;

    // 0x141b52e90: xor rcx, r12
    rcx = t40;

    // 0x141b52e9f: sete cl
    rcx = t41;

    // 0x141b52ea2: and ecx, ebx
    rcx = t42;

    // 0x141b52ea4: mov r10, rcx
    r10 = v3299;

    // 0x141b52eb7: imul r11, rcx
    r11 = t43;

    // 0x141b52ebb: add rdx, r11
    rdx = t44;

    // 0x141b52ec8: mov r12, qword ptr [rbp - 0x20]
    r12 = v2796;

    // 0x141b52edd: sub r14, rsi
    r14 = t45;

    // 0x141b52ee0: mov rcx, r14
    rcx = v3362;

    // 0x141b52ee3: sub rcx, rdi
    rcx = t46;

    // 0x141b52ef0: add r11, rcx
    r11 = t47;

    // 0x141b52ef3: mov rcx, rsi
    rcx = v2794;

    // 0x141b52ef6: sub rcx, r13
    rcx = t48;

    // 0x141b52ef9: add rdi, rcx
    rdi = t49;

    // 0x141b52f06: add rbx, rdi
    rbx = t50;

    // 0x141b52f09: imul r11, r10
    r11 = t51;

    // 0x141b52f0d: add rbx, r11
    rbx = t52;

    // 0x141b52f10: mov r8, qword ptr [rbp - 0x10]
    r8 = v2829;

    // 0x141b52f18: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141b52f1c: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x141b52f26: mov rsi, qword ptr [rax + 8]
    rsi = v2048;

    // 0x141b52f2e: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x141b52f44: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x141b52f4f: mov rsi, qword ptr [rax + 0x88]
    rsi = v2058;

    // 0x141b52f5a: mov rsi, qword ptr [rax + 0xc0]
    rsi = v2390;

    // 0x141b52f68: mov rdi, qword ptr [rax + 0xe8]
    rdi = v2051;

    // 0x141b52f76: mov r15, qword ptr [rax + 0xf0]
    r15 = v2406;

    // 0x141b52f92: mov rdi, qword ptr [rax + 0x150]
    rdi = v2403;

    // 0x141b52fa0: mov rdi, qword ptr [rax + 0x158]
    rdi = v2059;

    // 0x141b52fae: mov rdi, qword ptr [rax + 0x170]
    rdi = v2049;

    // 0x141b52fd7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2866;

    // 0x141b52fff: imul r11, r10
    r11 = t53;

    // 0x141b53003: add r8, r11
    r8 = t54;

    // 0x141b53006: imul r14, r10
    r14 = t55;

    // 0x141b5300a: add r14, rcx
    r14 = t56;

    // 0x141b53066: mov r13, rax
    r13 = v3789;

    // 0x141b53069: xor r13, rdi
    r13 = v3791;

    // 0x141b53070: mov rdx, r13
    rdx = v3802;

    // 0x141b53077: mov r15, r13
    r15 = v3802;

    // 0x141b53086: shr r15, cl
    r15 = v3821;

    // 0x141b53096: mov rdx, rax
    rdx = v3789;

    // 0x141b53099: xor rdx, rsi
    rdx = v3844;

    // 0x141b530a0: mov rbx, rdx
    rbx = v3855;

    // 0x141b530a7: mov r13, rdx
    r13 = v3855;

    // 0x141b530cd: mov rsi, rax
    rsi = v3789;

    // 0x141b530d0: mov rdi, rax
    rdi = v3789;

    // 0x141b530da: xor rsi, r10
    rsi = v3910;

    // 0x141b530e1: mov rdx, rsi
    rdx = v3934;

    // 0x141b530e8: mov rbx, rsi
    rbx = v3934;

    // 0x141b5311a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2829;

    // 0x141b5313c: xor rdi, rax
    rdi = v4033;

    // 0x141b53143: mov rdx, rdi
    rdx = v4042;

    // 0x141b5314a: mov rsi, rdi
    rsi = v4042;

    // 0x141b5318f: mov rdx, rax
    rdx = v4129;

    // 0x141b53196: mov rax, qword ptr [rbp - 0xc0]
    rax = v3516;

    // 0x141b531b5: add rcx, r12
    rcx = v4169;

    // 0x141b531d5: mov rax, qword ptr [rbp - 0x20]
    rax = v2796;

    // 0x141b531dc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2866;

    // 0x141b532d6: mov r9, rcx
    r9 = v4580;

    // 0x141b532d9: mov rsi, rcx
    rsi = v4580;

    // 0x141b532e3: mov rdx, r9
    rdx = v4595;

    // 0x141b532ea: mov r11, r9
    r11 = v4595;

    // 0x141b5330b: mov r9, rsi
    r9 = v4586;

    // 0x141b53315: mov rdx, r9
    rdx = v4652;

    // 0x141b5331c: mov r10, r9
    r10 = v4652;

    // 0x141b5334e: mov rdx, rsi
    rdx = v4586;

    // 0x141b53358: mov r12, rdx
    r12 = v4734;

    // 0x141b5335f: mov r10, rdx
    r10 = v4734;

    // 0x141b533a3: mov r9, rsi
    r9 = v4586;

    // 0x141b533ad: mov rdx, r9
    rdx = v4837;

    // 0x141b533b4: mov r10, r9
    r10 = v4837;

    // 0x141b533ff: add rcx, rax
    rcx = v4943;

    // 0x141b53402: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2829;

    // 0x141b53411: add r14, rcx
    r14 = v4965;

    // 0x141b53425: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2796;

    // 0x141b53461: add rcx, rdx
    rcx = v5040;

    // 0x141b53475: mov r10, qword ptr [rbp - 0x88]
    r10 = v3477;

    // 0x141b5347c: mov rax, r10
    rax = v5073;

    // 0x141b53486: mov rsi, rax
    rsi = v5084;

    // 0x141b5348f: mov r15, rdi
    r15 = v4994;

    // 0x141b53498: mov rdi, rax
    rdi = v5084;

    // 0x141b534a2: shr rdi, cl
    rdi = v5120;

    // 0x141b534a8: mov rax, rdi
    rax = v5136;

    // 0x141b534b5: mov r8, r10
    r8 = v5073;

    // 0x141b534b8: mov r14, r10
    r14 = v5073;

    // 0x141b534c2: mov rsi, r8
    rsi = v5158;

    // 0x141b534c9: mov rdi, r8
    rdi = v5158;

    // 0x141b534eb: mov rsi, r10
    rsi = v5204;

    // 0x141b534f2: mov r12, r10
    r12 = v5204;

    // 0x141b5350d: mov rcx, rax
    rcx = v5191;

    // 0x141b5354d: mov r10, r14
    r10 = v5149;

    // 0x141b53557: mov rsi, r10
    rsi = v5336;

    // 0x141b5355e: mov r12, r10
    r12 = v5336;

    // 0x141b535a3: mov r10, r14
    r10 = v5149;

    // 0x141b535ad: mov rsi, r10
    rsi = v5443;

    // 0x141b535b4: mov r12, r10
    r12 = v5443;

    // 0x141b535fa: mov r10, qword ptr [rbp - 0x10]
    r10 = v2829;

    // 0x141b5360e: sub rsi, rax
    rsi = v5561;

    // 0x141b53626: mov r8, qword ptr [rbp - 0x50]
    r8 = v4586;

    // 0x141b53631: mov rdx, r8
    rdx = v5599;

    // 0x141b53638: mov r9, r8
    r9 = v5599;

    // 0x141b53648: add rsi, rax
    rsi = v5546;

    // 0x141b5365c: mov rax, r9
    rax = v5653;

    // 0x141b5365f: sub rax, rsi
    rax = v5671;

    // 0x141b53679: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3789;

    // 0x141b53680: xor rdi, rax
    rdi = v5691;

    // 0x141b53687: mov rdx, rdi
    rdx = v5702;

    // 0x141b5368e: mov r8, rdi
    r8 = v5702;

    // 0x141b536ac: mov rax, qword ptr [rbp - 0x18]
    rax = v4902;

    // 0x141b536bb: mov rdi, r8
    rdi = v5746;

    // 0x141b536be: sub rdi, rsi
    rdi = v5788;

    // 0x141b536c1: sub rdi, r12
    rdi = v5790;

    // 0x141b536ce: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4189;

    // 0x141b536d5: mov r13, r14
    r13 = v5808;

    // 0x141b536d8: xor r13, r9
    r13 = v5806;

    // 0x141b536df: mov rdx, r13
    rdx = v5819;

    // 0x141b536e6: mov r8, r13
    r8 = v5819;

    // 0x141b5370a: mov r11, r14
    r11 = v5808;

    // 0x141b5370d: mov r15, r14
    r15 = v5808;

    // 0x141b53710: xor r11, r10
    r11 = v5862;

    // 0x141b53717: mov rdx, r11
    rdx = v5875;

    // 0x141b5371e: mov rdi, r11
    rdi = v5875;

    // 0x141b53746: mov r10, r14
    r10 = v5808;

    // 0x141b53749: xor r10, r9
    r10 = v5937;

    // 0x141b53750: mov rdx, r10
    rdx = v5948;

    // 0x141b53757: mov r11, r10
    r11 = v5948;

    // 0x141b53774: mov rdx, rcx
    rdx = v5985;

    // 0x141b5379c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4129;

    // 0x141b537a2: mov r13, qword ptr [rbp - 0x10]
    r13 = v2829;

    // 0x141b537b1: mov rcx, rdx
    rcx = v5992;

    // 0x141b537c5: mov r10, r15
    r10 = v5866;

    // 0x141b537c8: xor r10, r9
    r10 = v6082;

    // 0x141b537cf: mov rdx, r10
    rdx = v6093;

    // 0x141b537d6: mov r11, r10
    r11 = v6093;

    // 0x141b53813: mov r11, rdx
    r11 = v6177;

    // 0x141b53824: mov r9, r15
    r9 = v5866;

    // 0x141b53827: xor r9, r8
    r9 = v6197;

    // 0x141b5382e: mov rdx, r9
    rdx = v6208;

    // 0x141b53835: mov r10, r9
    r10 = v6208;

    // 0x141b53854: mov rcx, r10
    rcx = v6252;

    // 0x141b53857: sub rcx, rsi
    rcx = v6270;

    // 0x141b5385a: sub rcx, r12
    rcx = v6272;

    // 0x141b5385d: sub rcx, rax
    rcx = v6280;

    // 0x141b5386d: mov r15, qword ptr [rbp - 0x38]
    r15 = v3306;

    // 0x141b5387e: mov r9, qword ptr [rbp - 0x120]
    r9 = v2794;

    // 0x141b53885: xor r9, r8
    r9 = t57;

    // 0x141b53888: imul r9, r8
    r9 = t58;

    // 0x141b5388c: mov rdx, r9
    rdx = v6326;

    // 0x141b5388f: shr rdx, 0x3c
    rdx = t59;

    // 0x141b53893: mov r10, r9
    r10 = v6326;

    // 0x141b53899: shr r10, cl
    r10 = t60;

    // 0x141b5389c: mov ecx, edx
    rcx = t61;

    // 0x141b5389e: shr r10, cl
    r10 = t62;

    // 0x141b538a1: xor r10, r9
    r10 = t63;

    // 0x141b538a4: imul r10, r8
    r10 = t64;

    // 0x141b538a8: xor r10, qword ptr [rbp - 0x98]
    r10 = t65;

    // 0x141b538ba: mov r8, r10
    r8 = v6371;

    // 0x141b538bd: sub r8, rsi
    r8 = v6393;

    // 0x141b538c4: mov r13, r8
    r13 = v6395;

    // 0x141b538c7: sub r13, rdx
    r13 = v6405;

    // 0x141b538ca: mov r9, r13
    r9 = v6407;

    // 0x141b538cd: sub r9, rdi
    r9 = v6415;

    // 0x141b538d0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2796;

    // 0x141b538dd: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5653;

    // 0x141b538f8: add r10, r9
    r10 = t66;

    // 0x141b538ff: add r13, r11
    r13 = t67;

    // 0x141b53902: sub r13, rdi
    r13 = v6473;

    // 0x141b53905: sub r13, r10
    r13 = v6481;

    // 0x141b53912: add r9, r13
    r9 = t68;

    // 0x141b53915: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5746;

    // 0x141b53926: mov rcx, r15
    rcx = v6308;

    // 0x141b53937: add r8, r14
    r8 = t69;

    // 0x141b5393a: sub r8, r12
    r8 = v6557;

    // 0x141b5393d: sub r8, rax
    r8 = v6565;

    // 0x141b53940: mov rax, qword ptr [rbp - 0x18]
    rax = v4902;

    // 0x141b5394e: sub r8, rdi
    r8 = v6573;

    // 0x141b53951: sub r8, r10
    r8 = v6605;

    // 0x141b53954: sub r8, r9
    r8 = v6613;

    // 0x141b53961: add rax, r8
    rax = t70;

    // 0x141b53964: add rsi, qword ptr [rbp - 0x128]
    rsi = v3438;

    // 0x141b5396b: add rsi, rdx
    rsi = v6639;

    // 0x141b5396e: add rsi, rdi
    rsi = v6647;

    // 0x141b53971: add rsi, r10
    rsi = v6655;

    // 0x141b53974: add rsi, r9
    rsi = v6663;

    // 0x141b53988: add rcx, rax
    rcx = v6681;

    // 0x141b53994: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3503;

    // 0x141b53998: mov ecx, ebx
    rcx = t71;

    // 0x141b5399a: and ecx, esi
    rcx = t72;

    // 0x141b5399c: add ecx, ecx
    rcx = t73;

    // 0x141b5399e: lea r9d, [rbx + rsi]
    r9 = t74;

    // 0x141b539a7: and r9d, eax
    r9 = t75;

    // 0x141b539aa: neg ecx
    rcx = t76;

    // 0x141b539ac: add ecx, ebx
    rcx = t77;

    // 0x141b539ae: add ecx, 0x70c2c6
    rcx = t78;

    // 0x141b539b4: and ecx, eax
    rcx = t79;

    // 0x141b539b6: mov rdi, rbx
    rdi = v6714;

    // 0x141b539b9: shr rdi, 0x1a
    rdi = t80;

    // 0x141b539bd: mov rdx, rbx
    rdx = v6714;

    // 0x141b539c0: shr rdx, 0x19
    rdx = t81;

    // 0x141b539c4: and edx, 0xef99f8
    rdx = t82;

    // 0x141b539d0: setb r8b
    r8 = t83;

    // 0x141b539d9: seta sil
    rsi = t84;

    // 0x141b539dd: add edi, r8d
    rdi = t85;

    // 0x141b539e6: lea r10d, [rdi + r9]
    r10 = t86;

    // 0x141b539ea: mov r15d, r10d
    r15 = t86;

    // 0x141b539ed: and r15d, eax
    r15 = t87;

    // 0x141b539f0: sub r10d, edx
    r10 = t88;

    // 0x141b539f3: sub r10d, esi
    r10 = t89;

    // 0x141b539f6: and eax, r10d
    rax = t90;

    // 0x141b539f9: shl r10, 0x1a
    r10 = t91;

    // 0x141b539fd: or rcx, r10
    rcx = t92;

    // 0x141b53a00: mov r10, rbx
    r10 = v6714;

    // 0x141b53a03: shr r10, 0x34
    r10 = t93;

    // 0x141b53a07: mov r12, rbx
    r12 = v6714;

    // 0x141b53a0a: shr r12, 0x33
    r12 = t94;

    // 0x141b53a0e: and r12d, 0xf81
    r12 = t95;

    // 0x141b53a1b: setb r11b
    r11 = t96;

    // 0x141b53a28: sete r9b
    r9 = t97;

    // 0x141b53a2c: and r9d, r8d
    r9 = t98;

    // 0x141b53a2f: or r9d, r11d
    r9 = t99;

    // 0x141b53a37: seta dil
    rdi = t100;

    // 0x141b53a3d: or edx, esi
    rdx = t101;

    // 0x141b53a3f: sete al
    rax = t102;

    // 0x141b53a42: and eax, esi
    rax = t103;

    // 0x141b53a44: or eax, edi
    rax = t104;

    // 0x141b53a46: add eax, r12d
    rax = t105;

    // 0x141b53a49: add r9d, r10d
    r9 = t106;

    // 0x141b53a4c: sub r9d, eax
    r9 = t107;

    // 0x141b53a59: and rax, rcx
    rax = t108;

    // 0x141b53a5c: add r9d, 0xfc0
    r9 = t109;

    // 0x141b53a63: shl r9, 0x34
    r9 = t110;

    // 0x141b53a67: or rax, r9
    rax = t111;

    // 0x141b53a6a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3451;

    // 0x141b53a6e: sub rcx, rax
    rcx = t112;

    // 0x141b53a79: mov r14, rcx
    r14 = v7102;

    // 0x141b53a7c: mov r11, rbx
    r11 = v6714;

    // 0x141b53a7f: mov r9d, r11d
    r9 = t113;

    // 0x141b53a87: and r9d, edi
    r9 = t114;

    // 0x141b53a90: mov ecx, r11d
    rcx = t115;

    // 0x141b53a93: and ecx, r10d
    rcx = t116;

    // 0x141b53a96: add ecx, ecx
    rcx = t117;

    // 0x141b53a98: add r10d, r11d
    r10 = t118;

    // 0x141b53a9b: and r10d, edi
    r10 = t119;

    // 0x141b53a9e: neg ecx
    rcx = t120;

    // 0x141b53aa0: add ecx, ebx
    rcx = t121;

    // 0x141b53aa2: add ecx, 0xbf92c51
    rcx = t122;

    // 0x141b53aa8: and ecx, edi
    rcx = t123;

    // 0x141b53aaa: mov rdx, rbx
    rdx = v6714;

    // 0x141b53aad: shr rdx, 0x1d
    rdx = t124;

    // 0x141b53ab1: mov esi, edx
    rsi = t125;

    // 0x141b53ab3: and esi, edi
    rsi = t126;

    // 0x141b53aba: mov r8, r11
    r8 = v7108;

    // 0x141b53abd: shr r8, 0x1c
    r8 = t127;

    // 0x141b53ac1: and r8d, 0x9965a54
    r8 = t128;

    // 0x141b53acd: seta dil
    rdi = t129;

    // 0x141b53ad4: adc edx, 0x4cb2d2a
    rdx = t130;

    // 0x141b53ada: mov r9d, edx
    r9 = t130;

    // 0x141b53add: sub r9d, r8d
    r9 = t131;

    // 0x141b53ae0: sub r9d, edi
    r9 = t132;

    // 0x141b53ae3: mov r10d, r9d
    r10 = t132;

    // 0x141b53ae6: shl r9, 0x1d
    r9 = t133;

    // 0x141b53aea: or rcx, r9
    rcx = t134;

    // 0x141b53aed: and r10d, ebx
    r10 = t135;

    // 0x141b53af0: mov r9, r11
    r9 = v7108;

    // 0x141b53af3: shr r9, 0x3a
    r9 = t136;

    // 0x141b53af7: shr r11, 0x39
    r11 = t137;

    // 0x141b53afb: and r11b, 0x26
    r11 = t138;

    // 0x141b53aff: and edx, ebx
    rdx = t139;

    // 0x141b53b04: seta r10b
    r10 = t140;

    // 0x141b53b08: or r8d, edi
    r8 = t141;

    // 0x141b53b0b: neg r8d
    r8 = t142;

    // 0x141b53b15: sete r8b
    r8 = t143;

    // 0x141b53b19: and dil, r8b
    rdi = t144;

    // 0x141b53b1c: or dil, r10b
    rdi = t145;

    // 0x141b53b1f: or dil, r11b
    rdi = t146;

    // 0x141b53b24: adc r9b, 0
    r9 = t147;

    // 0x141b53b28: sub r9b, dil
    r9 = t148;

    // 0x141b53b35: and rdx, rcx
    rdx = t149;

    // 0x141b53b38: mov r11, rdx
    r11 = v7428;

    // 0x141b53b3b: add r9b, 0x33
    r9 = t150;

    // 0x141b53b3f: movzx r9d, r9b
    r9 = t151;

    // 0x141b53b43: shl r9, 0x3a
    r9 = t152;

    // 0x141b53b51: mov r10, qword ptr [rbp - 0x50]
    r10 = v4586;

    // 0x141b53b55: mov rdi, r10
    rdi = v7458;

    // 0x141b53b5f: mov rdx, rdi
    rdx = v7469;

    // 0x141b53b66: mov r8, rdi
    r8 = v7469;

    // 0x141b53b76: or r11, r9
    r11 = t153;

    // 0x141b53b79: mov r13, r11
    r13 = v7504;

    // 0x141b53b83: add r14, rax
    r14 = v7085;

    // 0x141b53b97: mov rcx, r10
    rcx = v7458;

    // 0x141b53ba1: mov rdx, rcx
    rdx = v7554;

    // 0x141b53ba8: mov r10, rcx
    r10 = v7554;

    // 0x141b53bab: mov r9, rcx
    r9 = v7554;

    // 0x141b53c04: mov rax, qword ptr [rbp - 0x40]
    rax = v4206;

    // 0x141b53c3d: mov r10, r12
    r10 = v7640;

    // 0x141b53c73: mov rcx, r13
    rcx = v7511;

    // 0x141b53c76: mov r15, qword ptr [rbp - 0x138]
    r15 = v7524;

    // 0x141b53c7d: sub rcx, r15
    rcx = t154;

    // 0x141b53c80: mov r10, rcx
    r10 = v7836;

    // 0x141b53c83: mov r13, qword ptr [rbp - 0x78]
    r13 = v5571;

    // 0x141b53d00: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4973;

    // 0x141b53d07: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5052;

    // 0x141b53d2b: mov r8, qword ptr [rbp - 0x48]
    r8 = v3451;

    // 0x141b53d2f: imul r8, rdx
    r8 = t155;

    // 0x141b53d33: mov rdi, r15
    rdi = v7834;

    // 0x141b53d36: lea rdx, [r15 + r10]
    rdx = v7834;

    // 0x141b53d3a: sub rax, rdx
    rax = t156;

    // 0x141b53d3d: sub r8, rdx
    r8 = t157;

    // 0x141b53d40: mov rdx, rax
    rdx = v8089;

    // 0x141b53d43: mov r14, qword ptr [rbp - 0x80]
    r14 = v5766;

    // 0x141b53d4b: sub r8, rdx
    r8 = v8097;

    // 0x141b53d4e: mov rsi, r8
    rsi = v8113;

    // 0x141b53d51: mov r9, r8
    r9 = v8113;

    // 0x141b53d54: mov r8, qword ptr [rbp - 0x30]
    r8 = v6049;

    // 0x141b53d5c: add r10, rdx
    r10 = v8109;

    // 0x141b53d5f: add rdx, rsi
    rdx = v8127;

    // 0x141b53d62: sub rax, rdx
    rax = v8089;

    // 0x141b53d65: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6177;

    // 0x141b53d69: or rdx, qword ptr [rbp - 0x38]
    rdx = v6308;

    // 0x141b53d6d: sub rcx, r10
    rcx = v7836;

    // 0x141b53d70: sub rcx, rsi
    rcx = v8164;

    // 0x141b53d77: mov r15, rdx
    r15 = v8157;

    // 0x141b53d7e: sub rax, rcx
    rax = v8147;

    // 0x141b53d81: add rcx, rsi
    rcx = v8127;

    // 0x141b53d84: add r10, rdi
    r10 = v8085;

    // 0x141b53d87: sub r9, rcx
    r9 = v8123;

    // 0x141b53d8a: add r10, rcx
    r10 = v8213;

    // 0x141b53d8d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6583;

    // 0x141b53d95: sub r9, rax
    r9 = v8221;

    // 0x141b53d98: add r10, rax
    r10 = v8229;

    // 0x141b53d9b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6539;

    // 0x141b53da3: add r10, r9
    r10 = v8251;

    // 0x141b53db7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2796;

    // 0x141b53dbe: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3464;

    // 0x141b53dc5: sub rcx, r10
    rcx = t158;

    // 0x141b53dd2: add rax, rcx
    rax = t159;

    // 0x141b53dd5: mov rdx, r13
    rdx = v7846;

    // 0x141b53ddc: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4189;

    // 0x141b53de3: mov r9, r13
    r9 = v8321;

    // 0x141b53de6: sub r9, r10
    r9 = t160;

    // 0x141b53de9: lea rcx, [rdx + r10]
    rcx = v8295;

    // 0x141b53ded: sub r9, rdx
    r9 = v8325;

    // 0x141b53df0: sub rax, rdx
    rax = v8307;

    // 0x141b53df3: or r14, r8
    r14 = v8125;

    // 0x141b53df6: mov rdx, r14
    rdx = v8351;

    // 0x141b53df9: mov r12, r14
    r12 = v8351;

    // 0x141b53e04: add rcx, rdx
    rcx = v8333;

    // 0x141b53e07: sub rax, rdx
    rax = v8343;

    // 0x141b53e0a: sub r9, rdx
    r9 = v8335;

    // 0x141b53e11: add rcx, rax
    rcx = v8377;

    // 0x141b53e14: sub r9, rax
    r9 = v8393;

    // 0x141b53e17: or rdi, rsi
    rdi = v8259;

    // 0x141b53e1e: mov r8, rdi
    r8 = v8421;

    // 0x141b53e25: add r9, rcx
    r9 = v8405;

    // 0x141b53e28: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3276;

    // 0x141b53e2f: or rax, qword ptr [rbp - 0xa0]
    rax = t161;

    // 0x141b53e36: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3477;

    // 0x141b53e3d: sub rdi, r13
    rdi = v8462;

    // 0x141b53e40: or rax, qword ptr [rbp - 0xa8]
    rax = t162;

    // 0x141b53e47: setne al
    rax = t163;

    // 0x141b53e4d: or al, dl
    rax = t164;

    // 0x141b53e51: mov r14, rbx
    r14 = v8286;

    // 0x141b53e63: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6177;

    // 0x141b53e6a: movzx eax, al
    rax = t165;

    // 0x141b53e73: and ecx, eax
    rcx = t166;

    // 0x141b53e75: or rcx, r8
    rcx = v8540;

    // 0x141b53e7f: mov rax, rdi
    rax = v8464;

    // 0x141b53e82: imul rax, rcx
    rax = t167;

    // 0x141b53e86: add rax, r13
    rax = v8567;

    // 0x141b53e90: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5528;

    // 0x141b53e97: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3490;

    // 0x141b53ec8: mov rax, qword ptr [rbp - 0xf0]
    rax = v3789;

    // 0x141b53ecf: mov r15, rax
    r15 = v8612;

    // 0x141b53ed2: xor r15, r8
    r15 = v8610;

    // 0x141b53ed9: mov rdx, r15
    rdx = v8623;

    // 0x141b53ee0: mov rsi, r15
    rsi = v8623;

    // 0x141b53f03: mov rcx, rax
    rcx = v8612;

    // 0x141b53f06: xor rcx, r8
    rcx = v8669;

    // 0x141b53f0d: mov rdx, rcx
    rdx = v8680;

    // 0x141b53f14: mov rax, rcx
    rax = v8680;

    // 0x141b53f17: mov r15, rcx
    r15 = v8680;

    // 0x141b53f2f: mov r8, rax
    r8 = v8726;

    // 0x141b53f36: sub rdi, rbx
    rdi = t168;

    // 0x141b53f39: mov r15, rbx
    r15 = v8592;

    // 0x141b53f42: lea rsi, [rdi + rcx]
    rsi = v8746;

    // 0x141b53f65: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5571;

    // 0x141b53f69: mov r8, rbx
    r8 = v8779;

    // 0x141b53f70: sub rdi, r8
    rdi = v8746;

    // 0x141b53f73: add rcx, rdi
    rcx = v8787;

    // 0x141b53f76: add rax, rdi
    rax = t169;

    // 0x141b53f79: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5766;

    // 0x141b53f81: sub rax, rdx
    rax = v8803;

    // 0x141b53f8e: add rdi, rax
    rdi = t170;

    // 0x141b53f91: sub rsi, r8
    rsi = v8758;

    // 0x141b53f94: sub rsi, rdx
    rsi = v8835;

    // 0x141b53f97: mov rax, rdi
    rax = v8827;

    // 0x141b53f9f: sub rsi, rax
    rsi = v8843;

    // 0x141b53fa2: add rdx, rax
    rdx = v8853;

    // 0x141b53fa5: sub rdi, rax
    rdi = v8827;

    // 0x141b53fa8: add r13, r15
    r13 = v8754;

    // 0x141b53fab: add r13, r8
    r13 = v8881;

    // 0x141b53fae: sub rcx, rdx
    rcx = v8795;

    // 0x141b53fb1: add r13, rdx
    r13 = v8889;

    // 0x141b53fb9: sub rcx, rsi
    rcx = v8897;

    // 0x141b53fbc: sub rdi, rsi
    rdi = v8873;

    // 0x141b53fbf: add r13, rsi
    r13 = v8905;

    // 0x141b53fc2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6583;

    // 0x141b53fca: sub rdi, rcx
    rdi = v8925;

    // 0x141b53fcd: add r13, rcx
    r13 = v8933;

    // 0x141b53fd0: mov rax, qword ptr [rbp - 0x10]
    rax = v6539;

    // 0x141b53fd8: add r13, rdi
    r13 = v8955;

    // 0x141b53fdb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5511;

    // 0x141b53fe2: or rcx, rbx
    rcx = v8977;

    // 0x141b53fec: or rcx, qword ptr [rbp - 0x178]
    rcx = v8986;

    // 0x141b53ff3: or rcx, qword ptr [rbp - 0x38]
    rcx = v8993;

    // 0x141b53ff7: or rcx, qword ptr [rbp - 0x60]
    rcx = v9000;

    // 0x141b53ffb: or rcx, rax
    rcx = v9007;

    // 0x141b53ffe: or rcx, rdx
    rcx = v9014;

    // 0x141b54001: or rcx, qword ptr [rbp - 0x40]
    rcx = v9021;

    // 0x141b5400f: imul rax, rcx
    rax = v9035;

    // 0x141b54020: imul r15, qword ptr [rbp - 0x110]
    r15 = v2792;

    // 0x141b54035: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3529;

    // 0x141b5403c: sub rcx, rax
    rcx = t171;

    // 0x141b54049: add rsi, rcx
    rsi = t172;

    // 0x141b5404c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6153;

    // 0x141b54061: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x141b54065: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6693;

    // 0x141b5406c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8265;

    // 0x141b5407b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8571;

    // 0x141b54094: and r12d, dword ptr [rbp - 0xa0]
    r12 = t173;

    // 0x141b5409b: and r10d, r12d
    r10 = t174;

    // 0x141b5409e: or r10, qword ptr [rbp - 0x48]
    r10 = v9183;

    // 0x141b540a2: imul r10, rsi
    r10 = t175;

    // 0x141b540b3: add rsi, r10
    rsi = t176;

    // 0x141b540c7: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4536;

    // 0x141b5416b: mov r10, qword ptr [rbp - 0x108]
    r10 = v3542;

    // 0x141b54172: sub rcx, r10
    rcx = v9270;

    // 0x141b54175: mov rax, rcx
    rax = v9462;

    // 0x141b54185: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x141b541f0: sub r11, rdi
    r11 = v9650;

    // 0x141b541f3: mov rsi, r11
    rsi = v9656;

    // 0x141b541fb: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v4105;

    // 0x141b54206: add rax, rsi
    rax = v9666;

    // 0x141b5420c: mov r8, rax
    r8 = v9684;

    // 0x141b5420f: sub r8, r10
    r8 = v9692;

    // 0x141b54212: add r8, rbx
    r8 = v9672;

    // 0x141b5421a: sub r11, rsi
    r11 = v9656;

    // 0x141b5421d: sub r11, r8
    r11 = v9714;

    // 0x141b54227: add rsi, rdi
    rsi = v9654;

    // 0x141b5422a: sub rax, r8
    rax = v9684;

    // 0x141b5422d: add rsi, r8
    rsi = v9710;

    // 0x141b54230: add rcx, rax
    rcx = v9462;

    // 0x141b54233: add rdx, rax
    rdx = v9749;

    // 0x141b5423b: sub rcx, rax
    rcx = v9765;

    // 0x141b5423e: sub r11, rax
    r11 = v9722;

    // 0x141b54241: sub rdx, rax
    rdx = v9773;

    // 0x141b54244: add rsi, rax
    rsi = v9781;

    // 0x141b5424c: sub r11, rcx
    r11 = v9793;

    // 0x141b5424f: sub rdx, rcx
    rdx = v9801;

    // 0x141b54252: add rsi, rcx
    rsi = v9817;

    // 0x141b5425a: sub rdx, r11
    rdx = v9829;

    // 0x141b5425d: add rsi, r11
    rsi = v9845;

    // 0x141b54265: add rsi, rdx
    rsi = v9865;

    // 0x141b5426f: mov rax, qword ptr [rbp - 0x120]
    rax = v2794;

    // 0x141b54276: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7504;

    // 0x141b5427d: sub rax, rcx
    rax = t177;

    // 0x141b54280: imul rax, qword ptr [rbp - 0xa8]
    rax = t178;

    // 0x141b54288: add rax, rcx
    rax = t179;

    // 0x141b54296: or r12, qword ptr [rbp - 0x48]
    r12 = v8421;

    // 0x141b542a4: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3555;

    // 0x141b542b3: add rax, rdx
    rax = v9939;

    // 0x141b542cb: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3581;

    // 0x141b542d2: sub rcx, rbx
    rcx = t180;

    // 0x141b542df: add rax, rcx
    rax = t181;

    // 0x141b542f0: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3594;

    // 0x141b542f7: sub rdi, rbx
    rdi = t182;

    // 0x141b5430b: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5528;

    // 0x141b54328: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3568;

    // 0x141b5432f: sub rdi, rbx
    rdi = t183;

    // 0x141b54332: sub rdi, r9
    rdi = v10047;

    // 0x141b54335: mov r10, rdi
    r10 = v10055;

    // 0x141b54338: mov r14, qword ptr [rbp - 0x78]
    r14 = v5571;

    // 0x141b5434a: lea r11, [rsi + r8]
    r11 = v10071;

    // 0x141b54368: lea r11, [r14 + rbx]
    r11 = v9977;

    // 0x141b5436c: sub rcx, r11
    rcx = t184;

    // 0x141b54379: add rbx, rcx
    rbx = t185;

    // 0x141b5438e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5653;

    // 0x141b543a9: mov r15, qword ptr [rbp - 0x80]
    r15 = v5766;

    // 0x141b543b5: sub r13, r11
    r13 = t186;

    // 0x141b543b8: sub r13, r15
    r13 = v10163;

    // 0x141b543c5: add r12, r13
    r12 = t187;

    // 0x141b543c8: add r11, r15
    r11 = v10100;

    // 0x141b543cb: mov r13, r12
    r13 = v10181;

    // 0x141b543d3: add r15, r13
    r15 = v10199;

    // 0x141b543d6: add r14, r15
    r14 = v10203;

    // 0x141b543d9: sub rbx, r15
    rbx = v10112;

    // 0x141b543dc: sub rax, r14
    rax = v9989;

    // 0x141b543e2: mov r15, qword ptr [rbp - 0x60]
    r15 = v6177;

    // 0x141b543ea: add r13, r14
    r13 = v10245;

    // 0x141b543ed: sub rax, r14
    rax = v10227;

    // 0x141b543f0: sub rbx, r14
    rbx = v10219;

    // 0x141b543f3: add r11, r13
    r11 = v10189;

    // 0x141b543f6: sub r12, r13
    r12 = v10181;

    // 0x141b543fe: add r11, rax
    r11 = v10273;

    // 0x141b54401: sub rbx, rax
    rbx = v10265;

    // 0x141b54404: sub r12, rax
    r12 = v10281;

    // 0x141b54407: mov r13, qword ptr [rbp - 0x18]
    r13 = v6583;

    // 0x141b5440f: add r11, rbx
    r11 = v10293;

    // 0x141b54412: sub r12, rbx
    r12 = v10309;

    // 0x141b5441a: add r12, r11
    r12 = v10323;

    // 0x141b5441d: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x141b54428: mov rax, qword ptr [rbp - 0x118]
    rax = v3581;

    // 0x141b5442f: lea r11, [r9 + rax]
    r11 = v10364;

    // 0x141b54433: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10008;

    // 0x141b5443a: sub rbx, r9
    rbx = v10368;

    // 0x141b5443d: add r11, r10
    r11 = v10366;

    // 0x141b54440: sub rbx, r10
    rbx = v10370;

    // 0x141b54443: sub rdi, r10
    rdi = v10055;

    // 0x141b54446: sub rsi, qword ptr [rbp - 0x20]
    rsi = v10037;

    // 0x141b54454: add rax, rsi
    rax = v10410;

    // 0x141b54457: mov r10, qword ptr [rbp - 0x40]
    r10 = v8351;

    // 0x141b54463: sub rdi, r10
    rdi = v10394;

    // 0x141b5446b: add r11, r10
    r11 = v10378;

    // 0x141b5446e: sub rbx, r10
    rbx = v10386;

    // 0x141b54471: add r11, rdi
    r11 = v10442;

    // 0x141b54474: sub rbx, rdi
    rbx = v10450;

    // 0x141b54477: mov r9, qword ptr [rbp - 0x48]
    r9 = v8421;

    // 0x141b5447f: add rbx, r11
    rbx = v10458;

    // 0x141b54489: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5261;

    // 0x141b54490: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5746;

    // 0x141b5449a: sub r11, rcx
    r11 = v10503;

    // 0x141b544b3: mov r14, qword ptr [rbp - 0x198]
    r14 = v6252;

    // 0x141b544ba: sub r14, r11
    r14 = v10535;

    // 0x141b544cd: mov r14, qword ptr [rbp - 0x98]
    r14 = v6371;

    // 0x141b544d4: sub r14, rdi
    r14 = t188;

    // 0x141b544d7: sub r14, r11
    r14 = v10565;

    // 0x141b544de: mov r11, qword ptr [rbp - 0x190]
    r11 = v6444;

    // 0x141b544e5: add r11, r14
    r11 = t189;

    // 0x141b544e8: sub r11, rbx
    r11 = v10587;

    // 0x141b544eb: mov r12, r11
    r12 = v10595;

    // 0x141b544f8: add r11, r12
    r11 = t190;

    // 0x141b544ff: add r14, qword ptr [rbp - 0x188]
    r14 = t191;

    // 0x141b54506: sub r14, rbx
    r14 = v10619;

    // 0x141b54509: sub r14, r11
    r14 = v10627;

    // 0x141b5450c: mov r12, r14
    r12 = v10635;

    // 0x141b54519: add r14, r12
    r14 = t192;

    // 0x141b54528: add rdi, rcx
    rdi = v10659;

    // 0x141b5452b: add rdi, r10
    rdi = v10667;

    // 0x141b5452e: add rdi, rbx
    rdi = v10675;

    // 0x141b54531: add rdi, r11
    rdi = v10683;

    // 0x141b54541: add rcx, r14
    rcx = v10701;

    // 0x141b54544: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x141b54550: sub rsi, rax
    rsi = v10402;

    // 0x141b5455d: add rcx, rsi
    rcx = v10738;

    // 0x141b54564: sub rsi, rcx
    rsi = v10730;

    // 0x141b54567: add r8, rsi
    r8 = v10071;

    // 0x141b5456f: sub rsi, r8
    rsi = v10752;

    // 0x141b5457c: add rsi, rdi
    rsi = v10780;

    // 0x141b54583: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3516;

    // 0x141b5458a: add rdx, qword ptr [rbp - 0x20]
    rdx = v10794;

    // 0x141b5458e: add rdx, rax
    rdx = v10802;

    // 0x141b54591: add rdx, rcx
    rdx = v10810;

    // 0x141b54594: add rdx, r8
    rdx = v10818;

    // 0x141b54597: add rdx, rsi
    rdx = v10826;

    // 0x141b545b2: pop rbp
    rbp = v2057;

    // 0x1404528e1: mov rsp, r12
    rsp = v10717;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9115;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8445;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9139;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8969;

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
    r9 = v9211;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9869;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9904;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9949;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10343;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10480;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v10886;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v10886;

    // 0x140016112: imul r9, r8
    r9 = t193;

    // 0x140016116: mov r10, r9
    r10 = v11002;

    // 0x140016119: shr r10, 0x20
    r10 = t194;

    // 0x14001611d: mov rcx, r9
    rcx = v11002;

    // 0x140016120: shr rcx, 0x3c
    rcx = t195;

    // 0x140016124: shr r10, cl
    r10 = t196;

    // 0x140016127: xor r10, r9
    r10 = t197;

    // 0x14001612a: imul r10, r8
    r10 = t198;

    // 0x14001612e: xor r10, rax
    r10 = t199;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t200;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t201;

    // 0x140016155: xor rcx, rax
    rcx = t202;

    // 0x140016158: xor rcx, rdx
    rcx = t203;

    // 0x140016165: imul rax, r10
    rax = t204;

    // 0x140016170: sub rdx, rax
    rdx = t205;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x1403b3011: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14266a7c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14266a7da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b52ce5: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b52d12: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfad8bbc489442cb7;

    // 0x141b52d15: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141b52d25: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfad8bbc489442cb8;

    // 0x141b52d2c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x141b52d40: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x141b52d4e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x141b52d52: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141b52d93: mov ecx, edx
    *(bytes<0>*)<sym> = t290;

    // 0x141b52dc2: mov ecx, edx
    *(bytes<0>*)<sym> = t291;

    // 0x141b52de1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t292;
    *(uint8_t*)0x7fff001fed96 = t293;
    *(uint8_t*)0x7fff001fed95 = t294;
    *(uint8_t*)0x7fff001fed94 = t295;
    *(uint8_t*)0x7fff001fed93 = t296;
    *(uint8_t*)0x7fff001fed92 = t297;
    *(uint8_t*)0x7fff001fed91 = t298;
    *(uint64_t*)0x7fff001fed90 = v3052;

    // 0x141b52e0e: mov ecx, edx
    *(bytes<0>*)<sym> = t299;

    // 0x141b52e1a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t300;
    *(uint8_t*)0x7fff001fed9e = t301;
    *(uint8_t*)0x7fff001fed9d = t302;
    *(uint8_t*)0x7fff001fed9c = t303;
    *(uint8_t*)0x7fff001fed9b = t304;
    *(uint8_t*)0x7fff001fed9a = t305;
    *(uint8_t*)0x7fff001fed99 = t306;
    *(uint64_t*)0x7fff001fed98 = v3039;

    // 0x141b52e31: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t307;
    *(uint8_t*)0x7fff001fed8e = t308;
    *(uint8_t*)0x7fff001fed8d = t309;
    *(uint8_t*)0x7fff001fed8c = t310;
    *(uint8_t*)0x7fff001fed8b = t311;
    *(uint8_t*)0x7fff001fed8a = t312;
    *(uint8_t*)0x7fff001fed89 = t313;
    *(uint64_t*)0x7fff001fed88 = v3152;

    // 0x141b52e6b: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141b52e77: mov ecx, edx
    *(bytes<0>*)<sym> = t314;

    // 0x141b52e93: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t315;
    *(uint8_t*)0x7fff001fec76 = t316;
    *(uint8_t*)0x7fff001fec75 = t317;
    *(uint8_t*)0x7fff001fec74 = t318;
    *(uint8_t*)0x7fff001fec73 = t319;
    *(uint8_t*)0x7fff001fec72 = t320;
    *(uint8_t*)0x7fff001fec71 = t321;
    *(uint64_t*)0x7fff001fec70 = v3276;

    // 0x141b52ea2: and ecx, ebx
    *(bytes<0>*)<sym> = t322;

    // 0x141b52ecf: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t323;
    *(uint8_t*)0x7fff001fed16 = t324;
    *(uint8_t*)0x7fff001fed15 = t325;
    *(uint8_t*)0x7fff001fed14 = t326;
    *(uint8_t*)0x7fff001fed13 = t327;
    *(uint8_t*)0x7fff001fed12 = t328;
    *(uint8_t*)0x7fff001fed11 = t329;
    *(uint64_t*)0x7fff001fed10 = v2794;

    // 0x141b52f1f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x72;
    *(uint8_t*)0x7fff001fed0e = 0xd1;
    *(uint8_t*)0x7fff001fed0d = 0x5a;
    *(uint8_t*)0x7fff001fed0c = 0x23;
    *(uint8_t*)0x7fff001fed0b = 0x75;
    *(uint8_t*)0x7fff001fed0a = 0x70;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3438;

    // 0x141b52f2a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t330;
    *(uint8_t*)0x7fff001fedee = t331;
    *(uint8_t*)0x7fff001feded = t332;
    *(uint8_t*)0x7fff001fedec = t333;
    *(uint8_t*)0x7fff001fedeb = t334;
    *(uint8_t*)0x7fff001fedea = t335;
    *(uint8_t*)0x7fff001fede9 = t336;
    *(uint64_t*)0x7fff001fede8 = v3451;

    // 0x141b52f32: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t337;
    *(uint8_t*)0x7fff001fec8e = t338;
    *(uint8_t*)0x7fff001fec8d = t339;
    *(uint8_t*)0x7fff001fec8c = t340;
    *(uint8_t*)0x7fff001fec8b = t341;
    *(uint8_t*)0x7fff001fec8a = t342;
    *(uint8_t*)0x7fff001fec89 = t343;
    *(uint64_t*)0x7fff001fec88 = v3464;

    // 0x141b52f3d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3477;

    // 0x141b52f48: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t344;
    *(uint8_t*)0x7fff001fec7e = t345;
    *(uint8_t*)0x7fff001fec7d = t346;
    *(uint8_t*)0x7fff001fec7c = t347;
    *(uint8_t*)0x7fff001fec7b = t348;
    *(uint8_t*)0x7fff001fec7a = t349;
    *(uint8_t*)0x7fff001fec79 = t350;
    *(uint64_t*)0x7fff001fec78 = v3490;

    // 0x141b52f56: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v3503;

    // 0x141b52f61: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3516;

    // 0x141b52f6f: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t358;
    *(uint8_t*)0x7fff001fec6e = t359;
    *(uint8_t*)0x7fff001fec6d = t360;
    *(uint8_t*)0x7fff001fec6c = t361;
    *(uint8_t*)0x7fff001fec6b = t362;
    *(uint8_t*)0x7fff001fec6a = t363;
    *(uint8_t*)0x7fff001fec69 = t364;
    *(uint64_t*)0x7fff001fec68 = v3529;

    // 0x141b52f7d: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3542;

    // 0x141b52f8b: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3555;

    // 0x141b52f99: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t365;
    *(uint8_t*)0x7fff001fec56 = t366;
    *(uint8_t*)0x7fff001fec55 = t367;
    *(uint8_t*)0x7fff001fec54 = t368;
    *(uint8_t*)0x7fff001fec53 = t369;
    *(uint8_t*)0x7fff001fec52 = t370;
    *(uint8_t*)0x7fff001fec51 = t371;
    *(uint64_t*)0x7fff001fec50 = v3568;

    // 0x141b52fa7: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t372;
    *(uint8_t*)0x7fff001fed1e = t373;
    *(uint8_t*)0x7fff001fed1d = t374;
    *(uint8_t*)0x7fff001fed1c = t375;
    *(uint8_t*)0x7fff001fed1b = t376;
    *(uint8_t*)0x7fff001fed1a = t377;
    *(uint8_t*)0x7fff001fed19 = t378;
    *(uint64_t*)0x7fff001fed18 = v3581;

    // 0x141b52fb5: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t379;
    *(uint8_t*)0x7fff001fed7e = t380;
    *(uint8_t*)0x7fff001fed7d = t381;
    *(uint8_t*)0x7fff001fed7c = t382;
    *(uint8_t*)0x7fff001fed7b = t383;
    *(uint8_t*)0x7fff001fed7a = t384;
    *(uint8_t*)0x7fff001fed79 = t385;
    *(uint64_t*)0x7fff001fed78 = v3594;

    // 0x141b52fc5: mov word ptr [rbx + r13], dx
    *(uint16_t*)0x7fff001fec48 = 0x0;

    // 0x141b52ffb: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v3306;

    // 0x141b53037: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3729;

    // 0x141b530d3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3789;

    // 0x141b5316c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x618424569fdc9d9c;

    // 0x141b5317a: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4105;

    // 0x141b53181: mov dword ptr [r14 + rsi], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x141b53192: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4129;

    // 0x141b531bc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4189;

    // 0x141b53219: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x97;
    *(uint32_t*)0x7fff001fed5c = 0x97;

    // 0x141b5326c: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5327a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4206;

    // 0x141b53287: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffffff69;

    // 0x141b5328d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b53293: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4473;

    // 0x141b532b3: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b532b8: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4536;

    // 0x141b5334a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4586;

    // 0x141b5338b: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x2b;
    *(uint8_t*)0x7fff001fed60 = 0xf;
    *(uint32_t*)0x7fff001fed60 = 0x2b0f;

    // 0x141b533d5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x15ad968560fb3361;

    // 0x141b533e2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4902;

    // 0x141b53414: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4973;

    // 0x141b53464: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x1;
    *(uint8_t*)0x7fff001fecd9 = 0x60;
    *(uint64_t*)0x7fff001fecd8 = v5052;

    // 0x141b53513: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x5f;
    *(uint8_t*)0x7fff001fed36 = 0xd1;
    *(uint8_t*)0x7fff001fed35 = 0x71;
    *(uint8_t*)0x7fff001fed34 = 0x35;
    *(uint8_t*)0x7fff001fed33 = 0x11;
    *(uint8_t*)0x7fff001fed32 = 0x2a;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5261;

    // 0x141b5353c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5312;

    // 0x141b53588: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5403;

    // 0x141b535d7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x44b1919aaaea95de;

    // 0x141b535dd: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5511;

    // 0x141b535ef: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5528;

    // 0x141b53614: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5571;

    // 0x141b53655: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x96;
    *(uint8_t*)0x7fff001fed3e = 0x30;
    *(uint8_t*)0x7fff001fed3d = 0x6c;
    *(uint8_t*)0x7fff001fed3c = 0xcf;
    *(uint8_t*)0x7fff001fed3b = 0x81;
    *(uint8_t*)0x7fff001fed3a = 0xc6;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v5653;

    // 0x141b536a5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xc2;
    *(uint8_t*)0x7fff001fed4e = 0x31;
    *(uint8_t*)0x7fff001fed4d = 0xcf;
    *(uint8_t*)0x7fff001fed4c = 0x1e;
    *(uint8_t*)0x7fff001fed4b = 0xf8;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb;
    *(uint64_t*)0x7fff001fed48 = v5746;

    // 0x141b536b3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5766;

    // 0x141b53777: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x30;
    *(uint8_t*)0x7fff001fecce = 0xc7;
    *(uint8_t*)0x7fff001feccd = 0x80;
    *(uint8_t*)0x7fff001feccc = 0xdb;
    *(uint8_t*)0x7fff001feccb = 0x8;
    *(uint8_t*)0x7fff001fecca = 0xa;
    *(uint8_t*)0x7fff001fecc9 = 0xb4;
    *(uint64_t*)0x7fff001fecc8 = v5985;

    // 0x141b53795: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x1;
    *(uint8_t*)0x7fff001fecd6 = 0x10;
    *(uint8_t*)0x7fff001fecd5 = 0x95;
    *(uint8_t*)0x7fff001fecd4 = 0x4c;
    *(uint8_t*)0x7fff001fecd3 = 0xe4;
    *(uint8_t*)0x7fff001fecd2 = 0x7b;
    *(uint8_t*)0x7fff001fecd1 = 0x18;
    *(uint64_t*)0x7fff001fecd0 = v6025;

    // 0x141b537a9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6049;

    // 0x141b537fe: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xeb;
    *(uint8_t*)0x7fff001fece6 = 0x65;
    *(uint8_t*)0x7fff001fece5 = 0xb4;
    *(uint8_t*)0x7fff001fece4 = 0x93;
    *(uint8_t*)0x7fff001fece3 = 0x1b;
    *(uint8_t*)0x7fff001fece2 = 0xc8;
    *(uint8_t*)0x7fff001fece1 = 0x1c;
    *(uint64_t*)0x7fff001fece0 = v6153;

    // 0x141b53816: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6177;

    // 0x141b5384d: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x68;
    *(uint8_t*)0x7fff001fec9e = 0x48;
    *(uint8_t*)0x7fff001fec9d = 0xdf;
    *(uint8_t*)0x7fff001fec9c = 0x1f;
    *(uint8_t*)0x7fff001fec9b = 0x72;
    *(uint8_t*)0x7fff001fec9a = 0x49;
    *(uint8_t*)0x7fff001fec99 = 0x2b;
    *(uint64_t*)0x7fff001fec98 = v6252;

    // 0x141b5389c: mov ecx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x141b538af: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t394;
    *(uint8_t*)0x7fff001fed9e = t395;
    *(uint8_t*)0x7fff001fed9d = t396;
    *(uint8_t*)0x7fff001fed9c = t397;
    *(uint8_t*)0x7fff001fed9b = t398;
    *(uint8_t*)0x7fff001fed9a = t399;
    *(uint8_t*)0x7fff001fed99 = t400;
    *(uint64_t*)0x7fff001fed98 = v6371;

    // 0x141b538e7: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x99;
    *(uint8_t*)0x7fff001feca6 = 0xf0;
    *(uint8_t*)0x7fff001feca5 = 0x38;
    *(uint8_t*)0x7fff001feca4 = 0xdc;
    *(uint8_t*)0x7fff001feca3 = 0xbb;
    *(uint8_t*)0x7fff001feca2 = 0x92;
    *(uint8_t*)0x7fff001feca1 = 0xc6;
    *(uint64_t*)0x7fff001feca0 = v6444;

    // 0x141b5391f: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0xe3;
    *(uint8_t*)0x7fff001fecae = 0xdf;
    *(uint8_t*)0x7fff001fecad = 0x1f;
    *(uint8_t*)0x7fff001fecac = 0xe1;
    *(uint8_t*)0x7fff001fecab = 0x64;
    *(uint8_t*)0x7fff001fecaa = 0xd8;
    *(uint8_t*)0x7fff001feca9 = 0x46;
    *(uint64_t*)0x7fff001feca8 = v6509;

    // 0x141b53929: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6308;

    // 0x141b53933: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6539;

    // 0x141b53946: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6583;

    // 0x141b5398b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xa;
    *(uint8_t*)0x7fff001fedde = 0xdd;
    *(uint8_t*)0x7fff001feddd = 0x6c;
    *(uint8_t*)0x7fff001feddc = 0x63;
    *(uint8_t*)0x7fff001feddb = 0xe8;
    *(uint8_t*)0x7fff001fedda = 0x41;
    *(uint8_t*)0x7fff001fedd9 = 0x4b;
    *(uint64_t*)0x7fff001fedd8 = v6693;

    // 0x141b53998: mov ecx, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x141b5399a: and ecx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x141b5399c: add ecx, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x141b5399e: lea r9d, [rbx + rsi]
    *(bytes<0>*)<sym> = t404;

    // 0x141b539a7: and r9d, eax
    *(bytes<0>*)<sym> = t405;

    // 0x141b539aa: neg ecx
    *(bytes<0>*)<sym> = t406;

    // 0x141b539ac: add ecx, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x141b539ae: add ecx, 0x70c2c6
    *(bytes<0>*)<sym> = t408;

    // 0x141b539b4: and ecx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x141b539c4: and edx, 0xef99f8
    *(bytes<0>*)<sym> = t410;

    // 0x141b539cd: cmp r9d, esi
    *(bytes<0>*)<sym> = t411;

    // 0x141b539d6: cmp ecx, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x141b539dd: add edi, r8d
    *(bytes<0>*)<sym> = t413;

    // 0x141b539e6: lea r10d, [rdi + r9]
    *(bytes<0>*)<sym> = t414;

    // 0x141b539ed: and r15d, eax
    *(bytes<0>*)<sym> = t415;

    // 0x141b539f0: sub r10d, edx
    *(bytes<0>*)<sym> = t416;

    // 0x141b539f3: sub r10d, esi
    *(bytes<0>*)<sym> = t417;

    // 0x141b539f6: and eax, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x141b53a0e: and r12d, 0xf81
    *(bytes<0>*)<sym> = t419;

    // 0x141b53a18: cmp r15d, r9d
    *(bytes<0>*)<sym> = t420;

    // 0x141b53a22: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t421;

    // 0x141b53a2c: and r9d, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x141b53a2f: or r9d, r11d
    *(bytes<0>*)<sym> = t423;

    // 0x141b53a34: cmp eax, r15d
    *(bytes<0>*)<sym> = t424;

    // 0x141b53a3d: or edx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x141b53a42: and eax, esi
    *(bytes<0>*)<sym> = t426;

    // 0x141b53a44: or eax, edi
    *(bytes<0>*)<sym> = t427;

    // 0x141b53a46: add eax, r12d
    *(bytes<0>*)<sym> = t428;

    // 0x141b53a49: add r9d, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x141b53a4c: sub r9d, eax
    *(bytes<0>*)<sym> = t430;

    // 0x141b53a5c: add r9d, 0xfc0
    *(bytes<0>*)<sym> = t431;

    // 0x141b53a7f: mov r9d, r11d
    *(bytes<0>*)<sym> = t432;

    // 0x141b53a87: and r9d, edi
    *(bytes<0>*)<sym> = t433;

    // 0x141b53a90: mov ecx, r11d
    *(bytes<0>*)<sym> = t432;

    // 0x141b53a93: and ecx, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x141b53a96: add ecx, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x141b53a98: add r10d, r11d
    *(bytes<0>*)<sym> = t436;

    // 0x141b53a9b: and r10d, edi
    *(bytes<0>*)<sym> = t437;

    // 0x141b53a9e: neg ecx
    *(bytes<0>*)<sym> = t438;

    // 0x141b53aa0: add ecx, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x141b53aa2: add ecx, 0xbf92c51
    *(bytes<0>*)<sym> = t440;

    // 0x141b53aa8: and ecx, edi
    *(bytes<0>*)<sym> = t441;

    // 0x141b53ab1: mov esi, edx
    *(bytes<0>*)<sym> = t442;

    // 0x141b53ab3: and esi, edi
    *(bytes<0>*)<sym> = t443;

    // 0x141b53ac1: and r8d, 0x9965a54
    *(bytes<0>*)<sym> = t444;

    // 0x141b53aca: cmp ecx, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x141b53ad1: cmp r10d, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x141b53ad4: adc edx, 0x4cb2d2a
    *(bytes<0>*)<sym> = t447;

    // 0x141b53add: sub r9d, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x141b53ae0: sub r9d, edi
    *(bytes<0>*)<sym> = t449;

    // 0x141b53aed: and r10d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x141b53aff: and edx, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x141b53b01: cmp r10d, edx
    *(bytes<0>*)<sym> = t452;

    // 0x141b53b08: or r8d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x141b53b0b: neg r8d
    *(bytes<0>*)<sym> = t454;

    // 0x141b53b0e: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t455;

    // 0x141b53b22: cmp edx, esi
    *(bytes<0>*)<sym> = t456;

    // 0x141b53b3f: movzx r9d, r9b
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x141b53b7c: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t459;
    *(uint8_t*)0x7fff001fecee = t460;
    *(uint8_t*)0x7fff001feced = t461;
    *(uint8_t*)0x7fff001fecec = t462;
    *(uint8_t*)0x7fff001feceb = t463;
    *(uint8_t*)0x7fff001fecea = t464;
    *(uint8_t*)0x7fff001fece9 = t465;
    *(uint64_t*)0x7fff001fece8 = v7504;

    // 0x141b53b86: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t466;
    *(uint8_t*)0x7fff001fecfe = t467;
    *(uint8_t*)0x7fff001fecfd = t468;
    *(uint8_t*)0x7fff001fecfc = t469;
    *(uint8_t*)0x7fff001fecfb = t470;
    *(uint8_t*)0x7fff001fecfa = t471;
    *(uint8_t*)0x7fff001fecf9 = t472;
    *(uint64_t*)0x7fff001fecf8 = v7524;

    // 0x141b53bd6: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x6d;
    *(uint8_t*)0x7fff001fedc6 = 0x70;
    *(uint8_t*)0x7fff001fedc5 = 0xdb;
    *(uint8_t*)0x7fff001fedc4 = 0xbe;
    *(uint8_t*)0x7fff001fedc3 = 0xef;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0x8f;
    *(uint64_t*)0x7fff001fedc0 = v7611;

    // 0x141b53c33: mov dword ptr [rbp - 0xcc], r11d
    *(uint8_t*)0x7fff001fed67 = 0xd;
    *(uint8_t*)0x7fff001fed66 = 0xa4;
    *(uint8_t*)0x7fff001fed65 = 0xeb;
    *(uint8_t*)0x7fff001fed64 = 0x89;
    *(uint32_t*)0x7fff001fed64 = 0xda4eb89;

    // 0x141b53ca3: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0xa6;
    *(uint8_t*)0x7fff001fed69 = 0xbd;
    *(uint8_t*)0x7fff001fed68 = 0x53;
    *(uint32_t*)0x7fff001fed68 = 0xcca6bd53;

    // 0x141b53cbc: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xf7c000;

    // 0x141b53cce: cmp edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0xda4eb89;

    // 0x141b53cd5: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b53cdc: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x1d;
    *(uint8_t*)0x7fff001fecf2 = 0xa3;
    *(uint8_t*)0x7fff001fecf1 = 0xa6;
    *(uint64_t*)0x7fff001fecf0 = v7984;

    // 0x141b53ceb: mov dword ptr [rbp - 0xc4], ebx
    *(uint8_t*)0x7fff001fed6f = 0xc;
    *(uint8_t*)0x7fff001fed6e = 0xa6;
    *(uint8_t*)0x7fff001fed6d = 0xbd;
    *(uint8_t*)0x7fff001fed6c = 0x53;
    *(uint32_t*)0x7fff001fed6c = 0xca6bd53;

    // 0x141b53cf1: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x859c000;

    // 0x141b53d0e: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v8036;

    // 0x141b53d7a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8157;

    // 0x141b53da6: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t473;
    *(uint8_t*)0x7fff001feda6 = t474;
    *(uint8_t*)0x7fff001feda5 = t475;
    *(uint8_t*)0x7fff001feda4 = t476;
    *(uint8_t*)0x7fff001feda3 = t477;
    *(uint8_t*)0x7fff001feda2 = t478;
    *(uint8_t*)0x7fff001feda1 = t479;
    *(uint64_t*)0x7fff001feda0 = v8265;

    // 0x141b53dfc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8351;

    // 0x141b53e21: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8421;

    // 0x141b53e6a: movzx eax, al
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x141b53e6d: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t482;
    *(uint8_t*)0x7fff001fed92 = t483;
    *(uint8_t*)0x7fff001fed91 = t484;
    *(uint32_t*)0x7fff001fed90 = v8529;

    // 0x141b53e73: and ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x141b53e78: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t486;
    *(uint8_t*)0x7fff001fed8e = t487;
    *(uint8_t*)0x7fff001fed8d = t488;
    *(uint8_t*)0x7fff001fed8c = t489;
    *(uint8_t*)0x7fff001fed8b = t490;
    *(uint8_t*)0x7fff001fed8a = t491;
    *(uint8_t*)0x7fff001fed89 = t492;
    *(uint64_t*)0x7fff001fed88 = v8547;

    // 0x141b53e89: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t493;
    *(uint8_t*)0x7fff001fedae = t494;
    *(uint8_t*)0x7fff001fedad = t495;
    *(uint8_t*)0x7fff001fedac = t496;
    *(uint8_t*)0x7fff001fedab = t497;
    *(uint8_t*)0x7fff001fedaa = t498;
    *(uint8_t*)0x7fff001feda9 = t499;
    *(uint64_t*)0x7fff001feda8 = v8571;

    // 0x141b53f32: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xea;
    *(uint8_t*)0x7fff001fee0e = 0xdf;
    *(uint8_t*)0x7fff001fee0d = 0x58;
    *(uint8_t*)0x7fff001fee0c = 0x3f;
    *(uint8_t*)0x7fff001fee0b = 0xc1;
    *(uint8_t*)0x7fff001fee0a = 0xd1;
    *(uint8_t*)0x7fff001fee09 = 0x8b;
    *(uint64_t*)0x7fff001fee08 = v8726;

    // 0x141b54069: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xa;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0x6c;
    *(uint8_t*)0x7fff001fee44 = 0x63;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x41;
    *(uint8_t*)0x7fff001fee41 = 0x4b;
    *(uint64_t*)0x7fff001fee40 = v9102;

    // 0x141b54073: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v9115;

    // 0x141b54077: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
    *(uint64_t*)0x7fff001fee70 = v8445;

    // 0x141b54082: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t514;
    *(uint8_t*)0x7fff001fee8e = t515;
    *(uint8_t*)0x7fff001fee8d = t516;
    *(uint8_t*)0x7fff001fee8c = t517;
    *(uint8_t*)0x7fff001fee8b = t518;
    *(uint8_t*)0x7fff001fee8a = t519;
    *(uint8_t*)0x7fff001fee89 = t520;
    *(uint64_t*)0x7fff001fee88 = v9139;

    // 0x141b54086: mov qword ptr [rcx + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t521;
    *(uint8_t*)0x7fff001fee96 = t522;
    *(uint8_t*)0x7fff001fee95 = t523;
    *(uint8_t*)0x7fff001fee94 = t524;
    *(uint8_t*)0x7fff001fee93 = t525;
    *(uint8_t*)0x7fff001fee92 = t526;
    *(uint8_t*)0x7fff001fee91 = t527;
    *(uint64_t*)0x7fff001fee90 = v8969;

    // 0x141b54094: and r12d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t485;

    // 0x141b5409b: and r10d, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x141b540be: cmp dword ptr [rbp - 0xd4], edi
    *(bytes<0>*)<sym> = 0xffffd588;

    // 0x141b5417f: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xf84f0000;

    // 0x141b54189: mov qword ptr [r14 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9051;

    // 0x141b54190: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xfdff0000;

    // 0x141b54196: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v9211;

    // 0x141b541c4: cmp esi, edx
    *(bytes<0>*)<sym> = 0x125b1477;

    // 0x141b54268: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9869;

    // 0x141b5428b: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t536;
    *(uint8_t*)0x7fff001fef46 = t537;
    *(uint8_t*)0x7fff001fef45 = t538;
    *(uint8_t*)0x7fff001fef44 = t539;
    *(uint8_t*)0x7fff001fef43 = t540;
    *(uint8_t*)0x7fff001fef42 = t541;
    *(uint8_t*)0x7fff001fef41 = t542;
    *(uint64_t*)0x7fff001fef40 = v9904;

    // 0x141b542b6: mov qword ptr [r14 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9949;

    // 0x141b542fa: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t543;
    *(uint8_t*)0x7fff001fed7e = t544;
    *(uint8_t*)0x7fff001fed7d = t545;
    *(uint8_t*)0x7fff001fed7c = t546;
    *(uint8_t*)0x7fff001fed7b = t547;
    *(uint8_t*)0x7fff001fed7a = t548;
    *(uint8_t*)0x7fff001fed79 = t549;
    *(uint64_t*)0x7fff001fed78 = v10008;

    // 0x141b54352: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10075;

    // 0x141b54421: mov qword ptr [r14 + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t550;
    *(uint8_t*)0x7fff001fef9e = t551;
    *(uint8_t*)0x7fff001fef9d = t552;
    *(uint8_t*)0x7fff001fef9c = t553;
    *(uint8_t*)0x7fff001fef9b = t554;
    *(uint8_t*)0x7fff001fef9a = t555;
    *(uint8_t*)0x7fff001fef99 = t556;
    *(uint64_t*)0x7fff001fef98 = v10343;

    // 0x141b54482: mov qword ptr [r14 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v10480;

    // 0x141b54548: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe4;
    *(uint8_t*)0x7fff001fefde = 0x1a;
    *(uint8_t*)0x7fff001fefdd = 0xd6;
    *(uint8_t*)0x7fff001fefdc = 0x99;
    *(uint8_t*)0x7fff001fefdb = 0x1e;
    *(uint8_t*)0x7fff001fefda = 0x17;
    *(uint8_t*)0x7fff001fefd9 = 0x5d;
    *(uint64_t*)0x7fff001fefd8 = v10709;

    // 0x1404528e4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1404528e9;

    // 0x1404528f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1404528f5;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t564;
    *(uint8_t*)0x7fff001feff6 = t565;
    *(uint8_t*)0x7fff001feff5 = t566;
    *(uint8_t*)0x7fff001feff4 = t567;
    *(uint8_t*)0x7fff001feff3 = t568;
    *(uint8_t*)0x7fff001feff2 = t569;
    *(uint8_t*)0x7fff001feff1 = t570;
    *(uint64_t*)0x7fff001feff0 = v10906;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t571;
    *(uint8_t*)0x7fff001fefee = t572;
    *(uint8_t*)0x7fff001fefed = t573;
    *(uint8_t*)0x7fff001fefec = t574;
    *(uint8_t*)0x7fff001fefeb = t575;
    *(uint8_t*)0x7fff001fefea = t576;
    *(uint8_t*)0x7fff001fefe9 = t577;
    *(uint64_t*)0x7fff001fefe8 = v10936;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xb4fc480018d34ee8: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t578;
    *(uint8_t*)0xd3e975e30a426f8 = t578;

    // 0xb4fc480018d34eea: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t579;
    *(uint8_t*)0xd3e975e30a426f8 = t579;

    // 0xb4fc480018d34eec: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t580;
    *(uint8_t*)0xd3e975e30a426f8 = t580;

    // 0xb4fc480018d34eee: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t581;
    *(uint8_t*)0xd3e975e30a426f8 = t581;

    // 0xb4fc480018d34ef0: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t582;
    *(uint8_t*)0xd3e975e30a426f8 = t582;

    // 0xb4fc480018d34ef2: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t583;
    *(uint8_t*)0xd3e975e30a426f8 = t583;

    // 0xb4fc480018d34ef4: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t584;
    *(uint8_t*)0xd3e975e30a426f8 = t584;

    // 0xb4fc480018d34ef6: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t585;
    *(uint8_t*)0xd3e975e30a426f8 = t585;

    // 0xb4fc480018d34ef8: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t586;
    *(uint8_t*)0xd3e975e30a426f8 = t586;

    // 0xb4fc480018d34efa: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t587;
    *(uint8_t*)0xd3e975e30a426f8 = t587;

    // 0xb4fc480018d34efc: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t588;
    *(uint8_t*)0xd3e975e30a426f8 = t588;

    // 0xb4fc480018d34efe: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t589;
    *(uint8_t*)0xd3e975e30a426f8 = t589;

    // 0xb4fc480018d34f00: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t590;
    *(uint8_t*)0xd3e975e30a426f8 = t590;

    // 0xb4fc480018d34f02: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t591;
    *(uint8_t*)0xd3e975e30a426f8 = t591;

    // 0xb4fc480018d34f04: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t592;
    *(uint8_t*)0xd3e975e30a426f8 = t592;

    // 0xb4fc480018d34f06: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t593;
    *(uint8_t*)0xd3e975e30a426f8 = t593;

    // 0xb4fc480018d34f08: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t594;
    *(uint8_t*)0xd3e975e30a426f8 = t594;

    // 0xb4fc480018d34f0a: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t595;
    *(uint8_t*)0xd3e975e30a426f8 = t595;

    // 0xb4fc480018d34f0c: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t596;
    *(uint8_t*)0xd3e975e30a426f8 = t596;

    // 0xb4fc480018d34f0e: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t597;
    *(uint8_t*)0xd3e975e30a426f8 = t597;

    // 0xb4fc480018d34f10: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t598;
    *(uint8_t*)0xd3e975e30a426f8 = t598;

    // 0xb4fc480018d34f12: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t599;
    *(uint8_t*)0xd3e975e30a426f8 = t599;

    // 0xb4fc480018d34f14: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t600;
    *(uint8_t*)0xd3e975e30a426f8 = t600;

    // 0xb4fc480018d34f16: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t601;
    *(uint8_t*)0xd3e975e30a426f8 = t601;

    // 0xb4fc480018d34f18: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t602;
    *(uint8_t*)0xd3e975e30a426f8 = t602;

    // 0xb4fc480018d34f1a: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t603;
    *(uint8_t*)0xd3e975e30a426f8 = t603;

    // 0xb4fc480018d34f1c: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t604;
    *(uint8_t*)0xd3e975e30a426f8 = t604;

    // 0xb4fc480018d34f1e: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t605;
    *(uint8_t*)0xd3e975e30a426f8 = t605;

    // 0xb4fc480018d34f20: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t606;
    *(uint8_t*)0xd3e975e30a426f8 = t606;

    // 0xb4fc480018d34f22: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t607;
    *(uint8_t*)0xd3e975e30a426f8 = t607;

    // 0xb4fc480018d34f24: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t608;
    *(uint8_t*)0xd3e975e30a426f8 = t608;

    // 0xb4fc480018d34f26: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t609;
    *(uint8_t*)0xd3e975e30a426f8 = t609;

    // 0xb4fc480018d34f28: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t610;
    *(uint8_t*)0xd3e975e30a426f8 = t610;

    // 0xb4fc480018d34f2a: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t611;
    *(uint8_t*)0xd3e975e30a426f8 = t611;

    // 0xb4fc480018d34f2c: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t612;
    *(uint8_t*)0xd3e975e30a426f8 = t612;

    // 0xb4fc480018d34f2e: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t613;
    *(uint8_t*)0xd3e975e30a426f8 = t613;

    // 0xb4fc480018d34f30: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t614;
    *(uint8_t*)0xd3e975e30a426f8 = t614;

    // 0xb4fc480018d34f32: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t615;
    *(uint8_t*)0xd3e975e30a426f8 = t615;

    // 0xb4fc480018d34f34: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t616;
    *(uint8_t*)0xd3e975e30a426f8 = t616;

    // 0xb4fc480018d34f36: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t617;
    *(uint8_t*)0xd3e975e30a426f8 = t617;

    // 0xb4fc480018d34f38: add byte ptr [rax], al
    *(uint8_t*)0xd3e975e30a426f8 = t618;
    *(uint8_t*)0xd3e975e30a426f8 = t618;
```
