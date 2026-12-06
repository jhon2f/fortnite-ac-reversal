# Devirtualized pseudocode — chain driver_14045dea0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045dea0` |
| seed | `0xdf4f0f5792055ed8` |
| insns_emulated | `4000` |
| expected_insns | `1053` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe2695f294a155264` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1011 |
| raw mem_writes | 6868 |
| stmts after lifting | 7879 |
| constant-only writes before fold | 6866 |
| constant-only writes after fold  | 6866 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 6347 |
| CSE duplicate RHS avoided | 47 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xe2695f294a153bda
   rcx = 0x14032bb50
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe2695f294a155266
```

## CSE common sub-expressions

```
    t1 = (v3001 ^ v2999)
    t2 = (v3003 * v2999)
    t3 = (v3014 >> 0x3c)
    t4 = (v3023 >> 0x20)
    t5 = (v3025 >> (zext<64>(extract<7:0>(v3016)) & 0x3f))
    t6 = (v3041 ^ v3039)
    t7 = (v3043 * v3039)
    t8 = (v3054 >> 0x3c)
    t9 = (v3063 >> 0x20)
   t10 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t11 = (v3032 ^ v3010)
   t12 = (v3079 * v2999)
   t13 = (v3072 ^ v3050)
   t14 = (v3090 * v3039)
   t15 = (v3097 ^ v3086)
   t16 = (v3108 ^ v3101)
   t17 = (v3130 ^ v3117)
   t18 = (v3132 * v3117)
   t19 = (v3143 >> 0x3c)
   t20 = (v3152 >> 0x20)
   t21 = (v3154 >> (zext<64>(extract<7:0>(v3145)) & 0x3f))
   t22 = (v3161 ^ v3139)
   t23 = (v3168 * v3117)
   t24 = (v3175 ^ v3086)
   t25 = (v3197 ^ v3190)
   t26 = (v3199 | v3110)
   t27 = concat(0x0, ((v3218 == 1) ? 0x1 : 0x0))
   t28 = (v3224 ^ v3222)
   t29 = (v3226 * v3222)
   t30 = (v3237 >> 0x3c)
   t31 = (v3246 >> 0x20)
   t32 = (v3248 >> (zext<64>(extract<7:0>(v3239)) & 0x3f))
   t33 = (v3255 ^ v3233)
   t34 = (v3262 * v3222)
   t35 = (v3269 ^ v3086)
   t36 = concat(0x0, ((v3288 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3294)
   t38 = (v3614 * v3601)
   t39 = (v3622 ^ v3620)
   t40 = (v3624 * v3620)
   t41 = (v3635 >> 0x3c)
   t42 = (v3644 >> 0x20)
   t43 = (v3646 >> (zext<64>(extract<7:0>(v3637)) & 0x3f))
   t44 = (v3653 ^ v3631)
   t45 = (v3660 * v3620)
   t46 = (v3673 ^ v3671)
   t47 = (v3675 * v3671)
   t48 = (v3686 >> 0x3c)
   t49 = (v3695 >> 0x20)
   t50 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t51 = (v3704 ^ v3682)
   t52 = (v3711 * v3671)
   t53 = (v3718 ^ v3667)
   t54 = (v3729 ^ v3722)
   t55 = (v3740 ^ v3738)
   t56 = (v3753 * v3738)
   t57 = (v3764 >> 0x3c)
   t58 = (v3773 >> 0x20)
   t59 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t60 = (v3782 ^ v3760)
   t61 = (v3789 * v3738)
   t62 = (v3796 ^ v3667)
   t63 = (v3820 ^ v3818)
   t64 = (v3822 * v3818)
   t65 = (v3833 >> 0x3c)
   t66 = (v3855 >> 0x20)
   t67 = (v3857 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t68 = (v3871 ^ v3800)
   t69 = (v3873 | v3731)
   t70 = (v3864 ^ v3829)
   t71 = (v3887 * v3818)
   t72 = (v3894 ^ v3667)
   t73 = (v3905 ^ v3898)
   t74 = (v3907 | v3880)
   t75 = concat(extract<63:8>(v3800), ((v3919 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3973)
   t77 = zext<?>(v3976)
   t78 = (v4738 | v3295)
   t79 = (v4745 | v3977)
   t80 = (v4759 * v4752)
   t81 = (v4765 + v4761)
   t82 = (v4775 * v2267)
   t83 = (v4905 * v3601)
   t84 = zext<?>(v4911)
   t85 = zext<?>(v4914)
   t86 = zext<?>(v4922)
   t87 = zext<?>(v4927)
   t88 = (v4944 >> 0x1c)
   t89 = zext<?>(v4953)
   t90 = zext<?>(v4956)
   t91 = concat(0x0, (((~(v4973) & ~(v4977)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4981)
   t93 = zext<?>(v4990)
   t94 = (v4991 << 0x1c)
   t95 = (v4928 | v4995)
   t96 = zext<?>(v5009)
   t97 = (v5024 >> 0x38)
   t98 = concat(0x0, extract<7:0>(v5026))
   t99 = concat(extract<63:8>(v4957), (((~(v5043) & ~(v5047)) == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v4982), ((v5056 == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, ((((~(v4973) & ~(v4977)) == 1) ? 0x1 : 0x0) & ((v5056 == 1) ? 0x1 : 0x0)))
  t102 = concat(0x0, (((((~(v4973) & ~(v4977)) == 1) ? 0x1 : 0x0) & ((v5056 == 1) ? 0x1 : 0x0)) | (((~(v5043) & ~(v5047)) == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, ((((((~(v4973) & ~(v4977)) == 1) ? 0x1 : 0x0) & ((v5056 == 1) ? 0x1 : 0x0)) | (((~(v5043) & ~(v5047)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5026)))
  t104 = zext<?>(v5083)
  t105 = (v5084 << 0x38)
  t106 = (v5002 & v5093)
  t107 = (v5095 | v5086)
  t108 = (v5111 - v5102)
  t109 = zext<?>(v5193)
  t110 = zext<?>(v5196)
  t111 = concat(0x0, (((~(v5231) & ~(v5235)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5239)
  t113 = zext<?>(v5256)
  t114 = (v5248 << 0x1c)
  t115 = (v5197 | v5264)
  t116 = concat(extract<63:8>(v5257), (((~(v5295) & ~(v5299)) == 1) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v5026), ((v5308 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, ((((~(v5231) & ~(v5235)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, (((((~(v5231) & ~(v5235)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)) | (((~(v5295) & ~(v5299)) == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, ((((((~(v5231) & ~(v5235)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)) | (((~(v5295) & ~(v5299)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5026)))
  t121 = (v5271 & v5093)
  t122 = zext<?>(v5342)
  t123 = (v5343 << 0x38)
  t124 = (v5334 | v5345)
  t125 = (v5109 - v5352)
  t126 = (v5384 * v5386)
  t127 = zext<?>(v5392)
  t128 = zext<?>(v5395)
  t129 = zext<?>(v5403)
  t130 = zext<?>(v5406)
  t131 = zext<?>(v5414)
  t132 = (v5422 >> 0x7)
  t133 = zext<?>(v5431)
  t134 = zext<?>(v5436)
  t135 = zext<?>(v5446)
  t136 = zext<?>(v5454)
  t137 = zext<?>(v5462)
  t138 = zext<?>(v5474)
  t139 = zext<?>(v5492)
  t140 = zext<?>(v5520)
  t141 = zext<?>(v5523)
  t142 = zext<?>(v5531)
  t143 = zext<?>(v5534)
  t144 = zext<?>(v5542)
  t145 = zext<?>(v5550)
  t146 = zext<?>(v5553)
  t147 = zext<?>(v5561)
  t148 = zext<?>(v5564)
  t149 = zext<?>(v5572)
  t150 = zext<?>(v5580)
  t151 = zext<?>(v5588)
  t152 = zext<?>(v5591)
  t153 = zext<?>(v5599)
  t154 = zext<?>(v5602)
  t155 = zext<?>(v5610)
  t156 = zext<?>(v5613)
  t157 = zext<?>(v5621)
  t158 = zext<?>(v5629)
  t159 = zext<?>(v5637)
  t160 = zext<?>(v5645)
  t161 = zext<?>(v5653)
  t162 = zext<?>(v5656)
  t163 = zext<?>(v5664)
  t164 = zext<?>(v5667)
  t165 = zext<?>(v5675)
  t166 = zext<?>(v5683)
  t167 = zext<?>(v5697)
  t168 = zext<?>(v5705)
  t169 = zext<?>(v5708)
  t170 = zext<?>(v5716)
  t171 = zext<?>(v5724)
  t172 = zext<?>(v5732)
  t173 = zext<?>(v5735)
  t174 = zext<?>(v5743)
  t175 = zext<?>(v5746)
  t176 = zext<?>(v5754)
  t177 = zext<?>(v5762)
  t178 = zext<?>(v5770)
  t179 = zext<?>(v5778)
  t180 = zext<?>(v5781)
  t181 = zext<?>(v5789)
  t182 = zext<?>(v5792)
  t183 = zext<?>(v5800)
  t184 = zext<?>(v5808)
  t185 = zext<?>(v5825)
  t186 = zext<?>(v5835)
  t187 = zext<?>(v5843)
  t188 = zext<?>(v5851)
  t189 = zext<?>(v5890)
  t190 = zext<?>(v5917)
  t191 = zext<?>(v5925)
  t192 = (v6414 ^ v6412)
  t193 = (v6416 * v6412)
  t194 = (v6427 >> 0x3c)
  t195 = (v6436 >> 0x20)
  t196 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t197 = (v6445 ^ v6423)
  t198 = (v6452 * v6412)
  t199 = (v6459 ^ v3086)
  t200 = (v6474 ^ v6470)
  t201 = (v6476 * v6470)
  t202 = (v6487 >> 0x3c)
  t203 = (v6496 >> 0x20)
  t204 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t205 = (v6512 + v6463)
  t206 = (v6505 ^ v6483)
  t207 = (v6522 * v6470)
  t208 = (v6529 ^ v3667)
  t209 = (v6514 * v3295)
  t210 = (v6544 - v6540)
  t211 = (v6556 + v6540)
  t212 = (v6587 + v6533)
  t213 = (v6533 - v6560)
  t214 = (v6622 + v6614)
  t215 = (v6624 * v6632)
  t216 = (v6634 + v6560)
  t217 = (v6706 - v6638)
  t218 = (v6699 - v6638)
  t219 = (v6753 - v6718)
  t220 = (v6809 + v6761)
  t221 = (v6841 + v6638)
  t222 = (v6830 - v6638)
  t223 = (v6851 - v6718)
  t224 = (v6875 - v6843)
  t225 = (v6897 + v6889)
  t226 = (v6843 + v6724)
  t227 = (v6931 ^ v6927)
  t228 = (v6933 * v6927)
  t229 = (v6944 >> 0x3c)
  t230 = (v6953 >> 0x20)
  t231 = (v6955 >> (zext<64>(extract<7:0>(v6946)) & 0x3f))
  t232 = (v6929 ^ v6977)
  t233 = (v6979 * v6977)
  t234 = (v6990 >> 0x3c)
  t235 = (v6999 >> 0x20)
  t236 = (v7001 >> (zext<64>(extract<7:0>(v6992)) & 0x3f))
  t237 = (v6962 ^ v6940)
  t238 = (v7015 * v6927)
  t239 = (v7008 ^ v6986)
  t240 = (v7026 * v6977)
  t241 = (v7033 ^ v7022)
  t242 = (v7044 ^ v7037)
  t243 = (v7046 + v2792)
  t244 = (v7061 * v7053)
  t245 = (v7069 + v7073)
  t246 = (v7091 - v7073)
  t247 = (v7101 + v7093)
  t248 = (v7103 + v7063)
  t249 = (v7128 + v7093)
  t250 = (v7111 * v6632)
  t251 = (v7136 - v7146)
  t252 = (v7158 + v7150)
  t253 = (v7075 + v7146)
  t254 = (v7085 - v7146)
  t255 = (v7168 + v7186)
  t256 = (v7176 - v7186)
  t257 = (v7206 * v7208)
  t258 = (v7214 * v7208)
  t259 = (v7208 | v7089)
  t260 = (v7396 + v6969)
  t261 = (v7398 + 0xf639c)
  t262 = zext<?>(v7549)
  t263 = zext<?>(v7552)
  t264 = zext<?>(v7560)
  t265 = zext<?>(v7587)
  t266 = zext<?>(v7595)
  t267 = zext<?>(v7622)
  t268 = zext<?>(v7654)
  t269 = zext<?>(v7662)
  t270 = (v7665 * v7663)
  t271 = (v7667 - v7671)
  t272 = (v7687 * v7671)
  t273 = (v7689 - v7683)
  t274 = (v7693 * v7701)
  t275 = (v7703 + v7683)
  t276 = (v7671 + v7707)
  t277 = -(v7707)
  t278 = (v7740 + v7715)
  t279 = (v7763 * v7701)
  t280 = (v7769 - v7765)
  t281 = (v7781 - v7783)
  t282 = (v7793 + v7785)
  t283 = (v7815 + v7807)
  t284 = (v7831 + v7779)
  t285 = (v7855 + v7847)
  t286 = (v7396 + v7216)
  t287 = (v7216 - v7911)
  t288 = (v7923 + v7915)
  t289 = (v7925 * v7701)
  t290 = (v7915 - v7933)
  t291 = (v7945 + v7937)
  t292 = (v7937 - v7955)
  t293 = (v7967 + v7959)
  t294 = (v7989 + v7981)
  t295 = (v8011 + v8003)
  t296 = (v7210 + v4886)
  t297 = (v8025 + v7911)
  t298 = (v8033 + v7933)
  t299 = (v8041 + v7955)
  t300 = (v8081 + v8073)
  t301 = (v8083 + v7400)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v2403)
  t366 = extract<55:48>(v2403)
  t367 = extract<47:40>(v2403)
  t368 = extract<39:32>(v2403)
  t369 = extract<31:24>(v2403)
  t370 = extract<23:16>(v2403)
  t371 = extract<15:8>(v2403)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v2877)
  t387 = extract<55:48>(v2877)
  t388 = extract<47:40>(v2877)
  t389 = extract<39:32>(v2877)
  t390 = extract<31:24>(v2877)
  t391 = extract<23:16>(v2877)
  t392 = extract<15:8>(v2877)
  t393 = extract<63:56>(v3086)
  t394 = extract<55:48>(v3086)
  t395 = extract<47:40>(v3086)
  t396 = extract<39:32>(v3086)
  t397 = extract<31:24>(v3086)
  t398 = extract<23:16>(v3086)
  t399 = extract<15:8>(v3086)
  t400 = (v3273 - v3280)
  t401 = (extract<31:0>(v3292) & extract<31:0>(v3220))
  t402 = extract<63:56>(v3295)
  t403 = extract<55:48>(v3295)
  t404 = extract<47:40>(v3295)
  t405 = extract<39:32>(v3295)
  t406 = extract<31:24>(v3294)
  t407 = extract<23:16>(v3294)
  t408 = extract<15:8>(v3294)
  t409 = extract<63:56>(v3601)
  t410 = extract<55:48>(v3601)
  t411 = extract<47:40>(v3601)
  t412 = extract<39:32>(v3601)
  t413 = extract<31:24>(v3601)
  t414 = extract<23:16>(v3601)
  t415 = extract<15:8>(v3601)
  t416 = extract<63:56>(v3616)
  t417 = extract<55:48>(v3616)
  t418 = extract<47:40>(v3616)
  t419 = extract<39:32>(v3616)
  t420 = extract<31:24>(v3616)
  t421 = extract<23:16>(v3616)
  t422 = extract<15:8>(v3616)
  t423 = extract<63:56>(v3667)
  t424 = extract<55:48>(v3667)
  t425 = extract<47:40>(v3667)
  t426 = extract<39:32>(v3667)
  t427 = extract<31:24>(v3667)
  t428 = extract<23:16>(v3667)
  t429 = extract<15:8>(v3667)
  t430 = ((v3919 == 1) ? 0x1 : 0x0)
  t431 = zext<?>(v3972)
  t432 = (v3973 & 0x1)
  t433 = extract<63:56>(v3977)
  t434 = extract<55:48>(v3977)
  t435 = extract<47:40>(v3977)
  t436 = extract<39:32>(v3977)
  t437 = extract<31:24>(v3976)
  t438 = extract<23:16>(v3976)
  t439 = extract<15:8>(v3976)
  t440 = extract<63:56>(v4813)
  t441 = extract<55:48>(v4813)
  t442 = extract<47:40>(v4813)
  t443 = extract<39:32>(v4813)
  t444 = extract<31:24>(v4813)
  t445 = extract<23:16>(v4813)
  t446 = extract<15:8>(v4813)
  t447 = extract<63:56>(v4828)
  t448 = extract<55:48>(v4828)
  t449 = extract<47:40>(v4828)
  t450 = extract<39:32>(v4828)
  t451 = extract<31:24>(v4828)
  t452 = extract<23:16>(v4828)
  t453 = extract<15:8>(v4828)
  t454 = extract<63:56>(v4843)
  t455 = extract<55:48>(v4843)
  t456 = extract<47:40>(v4843)
  t457 = extract<39:32>(v4843)
  t458 = extract<31:24>(v4843)
  t459 = extract<23:16>(v4843)
  t460 = extract<15:8>(v4843)
  t461 = extract<63:56>(v4858)
  t462 = extract<55:48>(v4858)
  t463 = extract<47:40>(v4858)
  t464 = extract<39:32>(v4858)
  t465 = extract<31:24>(v4858)
  t466 = extract<23:16>(v4858)
  t467 = extract<15:8>(v4858)
  t468 = extract<31:0>(v4907)
  t469 = (v4911 & 0xffffffc)
  t470 = (v4922 & 0xfffffff)
  t471 = extract<31:0>(v4946)
  t472 = (v4953 & 0xfffffff)
  t473 = (v4914 - v4927)
  t474 = extract<31:0>(v4979)
  t475 = extract<31:0>((v4982 + v4946))
  t476 = (v4990 & 0xfffffff)
  t477 = (v4956 - v5009)
  t478 = (v4981 & 0xfffffff)
  t479 = ((((((~(v4973) & ~(v4977)) == 1) ? 0x1 : 0x0) & ((v5056 == 1) ? 0x1 : 0x0)) | (((~(v5043) & ~(v5047)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5026))
  t480 = zext<?>(v5082)
  t481 = (v5193 & 0xfffffff)
  t482 = -(v5196)
  t483 = (extract<31:0>(v4946) + extract<31:0>(v5237))
  t484 = (0xfffffff & v5239)
  t485 = -(v5256)
  t486 = (v5239 & 0xfffffff)
  t487 = ((((((~(v5231) & ~(v5235)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)) | (((~(v5295) & ~(v5299)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5026))
  t488 = zext<?>(v5341)
  t489 = extract<63:56>(v5367)
  t490 = extract<55:48>(v5367)
  t491 = extract<47:40>(v5367)
  t492 = extract<39:32>(v5367)
  t493 = extract<31:24>(v5367)
  t494 = extract<23:16>(v5367)
  t495 = extract<15:8>(v5367)
  t496 = extract<31:0>(v5388)
  t497 = (v5392 << 0x6)
  t498 = (v5403 << 0xd)
  t499 = (v5406 ^ v5395)
  t500 = (v5431 ^ extract<31:0>(v5424))
  t501 = (v5436 ^ v5414)
  t502 = (v5436 << 0x11)
  t503 = (v5446 ^ v5454)
  t504 = (v5462 ^ 0xfffff)
  t505 = ~(v5462)
  t506 = extract<31:0>(v5434)
  t507 = (v5520 >> 0x3)
  t508 = (v5531 >> 0x14)
  t509 = (v5534 ^ v5523)
  t510 = (v5550 << 0xa)
  t511 = (v5561 >> 0xe)
  t512 = (v5564 & 0x1f)
  t513 = (v5572 ^ v5553)
  t514 = (v5588 >> 0x1b)
  t515 = extract<31:0>((v5434 * 0x8))
  t516 = (v5591 ^ v5599)
  t517 = (v5610 >> 0xa)
  t518 = (v5613 ^ extract<31:0>(v5424))
  t519 = (v5621 ^ v5542)
  t520 = (v5629 ^ v5580)
  t521 = (v5637 ^ v5602)
  t522 = (v5653 >> 0x9)
  t523 = (v5664 >> 0x13)
  t524 = (v5667 ^ v5656)
  t525 = extract<63:56>(v5434)
  t526 = extract<55:48>(v5434)
  t527 = extract<47:40>(v5434)
  t528 = extract<39:32>(v5434)
  t529 = extract<31:24>(v5434)
  t530 = extract<23:16>(v5434)
  t531 = extract<15:8>(v5434)
  t532 = (v5683 >> 0x2)
  t533 = (v5705 >> 0x6)
  t534 = (v5708 ^ v5697)
  t535 = (v5716 ^ v5675)
  t536 = (v5732 << 0x4)
  t537 = (v5743 >> 0xd)
  t538 = (v5746 & 0x3f)
  t539 = (v5754 ^ v5735)
  t540 = (v5762 ^ v5724)
  t541 = (v5778 << 0xb)
  t542 = (v5789 >> 0x1a)
  t543 = (v5792 ^ v5781)
  t544 = (v5800 ^ v5770)
  t545 = ~(v5808)
  t546 = (v5474 & 0xfffff)
  t547 = ~(v5645)
  t548 = (v5890 << 0x14)
  t549 = (v5917 | v5851)
  t550 = extract<31:24>(v5925)
  t551 = extract<23:16>(v5925)
  t552 = extract<15:8>(v5925)
  t553 = extract<7:0>(v5925)
  t554 = extract<63:56>(v6595)
  t555 = extract<55:48>(v6595)
  t556 = extract<47:40>(v6595)
  t557 = extract<39:32>(v6595)
  t558 = extract<31:24>(v6595)
  t559 = extract<23:16>(v6595)
  t560 = extract<15:8>(v6595)
  t561 = extract<63:56>(v7400)
  t562 = extract<55:48>(v7400)
  t563 = extract<47:40>(v7400)
  t564 = extract<39:32>(v7400)
  t565 = extract<31:24>(v7400)
  t566 = extract<23:16>(v7400)
  t567 = extract<15:8>(v7400)
  t568 = extract<63:56>(v7388)
  t569 = extract<55:48>(v7388)
  t570 = extract<47:40>(v7388)
  t571 = extract<39:32>(v7388)
  t572 = extract<31:24>(v7388)
  t573 = extract<23:16>(v7388)
  t574 = extract<15:8>(v7388)
  t575 = extract<63:56>(v7443)
  t576 = extract<55:48>(v7443)
  t577 = extract<47:40>(v7443)
  t578 = extract<39:32>(v7443)
  t579 = extract<31:24>(v7443)
  t580 = extract<23:16>(v7443)
  t581 = extract<15:8>(v7443)
  t582 = extract<63:56>(v7456)
  t583 = extract<55:48>(v7456)
  t584 = extract<47:40>(v7456)
  t585 = extract<39:32>(v7456)
  t586 = extract<31:24>(v7456)
  t587 = extract<23:16>(v7456)
  t588 = extract<15:8>(v7456)
  t589 = extract<63:56>(v7469)
  t590 = extract<55:48>(v7469)
  t591 = extract<47:40>(v7469)
  t592 = extract<39:32>(v7469)
  t593 = extract<31:24>(v7469)
  t594 = extract<23:16>(v7469)
  t595 = extract<15:8>(v7469)
  t596 = extract<31:0>(v7547)
  t597 = (v7549 << 0x13)
  t598 = (v7552 ^ extract<31:0>(v7547))
  t599 = (v7560 >> 0x19)
  t600 = (v7587 ^ v7560)
  t601 = (v7595 << 0x7)
  t602 = extract<63:56>(v7641)
  t603 = extract<55:48>(v7641)
  t604 = extract<47:40>(v7641)
  t605 = extract<39:32>(v7641)
  t606 = extract<31:24>(v7641)
  t607 = extract<23:16>(v7641)
  t608 = extract<15:8>(v7641)
  t609 = (v7622 ^ v7595)
  t610 = ~(v7654)
  t611 = extract<63:56>(v7744)
  t612 = extract<55:48>(v7744)
  t613 = extract<47:40>(v7744)
  t614 = extract<39:32>(v7744)
  t615 = extract<31:24>(v7744)
  t616 = extract<23:16>(v7744)
  t617 = extract<15:8>(v7744)
  t618 = extract<63:56>(v7871)
  t619 = extract<55:48>(v7871)
  t620 = extract<47:40>(v7871)
  t621 = extract<39:32>(v7871)
  t622 = extract<31:24>(v7871)
  t623 = extract<23:16>(v7871)
  t624 = extract<15:8>(v7871)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14100f515: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14074983e: mov rbp, rsp
    rbp = v2770;

    // 0x140749848: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140749854: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1407498a2: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x1407498b7: mov rdx, rcx
    rdx = v2805;

    // 0x1407498e6: imul rcx, r8
    rcx = v2944;

    // 0x140749901: mov r13, rdx
    r13 = v2889;

    // 0x140749912: mov rdx, r14
    rdx = v2877;

    // 0x140749915: xor rdx, rax
    rdx = t1;

    // 0x140749918: imul rdx, rax
    rdx = t2;

    // 0x14074991c: mov rcx, rdx
    rcx = v3010;

    // 0x14074991f: shr rcx, 0x3c
    rcx = t3;

    // 0x140749923: mov r8, rdx
    r8 = v3010;

    // 0x140749926: shr r8, 0x20
    r8 = t4;

    // 0x14074992a: shr r8, cl
    r8 = t5;

    // 0x140749937: mov r9, r14
    r9 = v2877;

    // 0x14074993a: xor r9, rsi
    r9 = t6;

    // 0x14074993d: imul r9, rsi
    r9 = t7;

    // 0x140749941: mov rcx, r9
    rcx = v3050;

    // 0x140749944: shr rcx, 0x3c
    rcx = t8;

    // 0x140749948: mov r10, r9
    r10 = v3050;

    // 0x14074994b: shr r10, 0x20
    r10 = t9;

    // 0x14074994f: shr r10, cl
    r10 = t10;

    // 0x140749952: xor r8, rdx
    r8 = t11;

    // 0x140749955: imul r8, rax
    r8 = t12;

    // 0x140749959: xor r10, r9
    r10 = t13;

    // 0x14074995c: imul r10, rsi
    r10 = t14;

    // 0x140749960: xor r10, r8
    r10 = t15;

    // 0x14074996d: xor rdx, r10
    rdx = t16;

    // 0x14074997e: mov rsi, r14
    rsi = v2877;

    // 0x140749981: xor rsi, rax
    rsi = t17;

    // 0x140749984: imul rsi, rax
    rsi = t18;

    // 0x140749988: mov rcx, rsi
    rcx = v3139;

    // 0x14074998b: shr rcx, 0x3c
    rcx = t19;

    // 0x14074998f: mov r9, rsi
    r9 = v3139;

    // 0x140749992: shr r9, 0x20
    r9 = t20;

    // 0x140749996: shr r9, cl
    r9 = t21;

    // 0x140749999: xor r9, rsi
    r9 = t22;

    // 0x14074999c: imul r9, rax
    r9 = t23;

    // 0x1407499a7: xor r9, r8
    r9 = t24;

    // 0x1407499b4: xor rcx, r9
    rcx = t25;

    // 0x1407499b9: or rcx, rdx
    rcx = t26;

    // 0x1407499bc: sete al
    rax = t27;

    // 0x1407499c9: mov rsi, r14
    rsi = v2877;

    // 0x1407499cc: xor rsi, rdx
    rsi = t28;

    // 0x1407499cf: imul rsi, rdx
    rsi = t29;

    // 0x1407499d3: mov rcx, rsi
    rcx = v3233;

    // 0x1407499d6: shr rcx, 0x3c
    rcx = t30;

    // 0x1407499da: mov r9, rsi
    r9 = v3233;

    // 0x1407499dd: shr r9, 0x20
    r9 = t31;

    // 0x1407499e1: shr r9, cl
    r9 = t32;

    // 0x1407499e4: xor r9, rsi
    r9 = t33;

    // 0x1407499e7: imul r9, rdx
    r9 = t34;

    // 0x1407499eb: xor r9, r8
    r9 = t35;

    // 0x140749a00: sete cl
    rcx = t36;

    // 0x140749a03: and ecx, eax
    rcx = t37;

    // 0x140749a18: mov r10, rax
    r10 = v3313;

    // 0x140749a22: mov rcx, r10
    rcx = v3326;

    // 0x140749a29: mov rdx, r10
    rdx = v3326;

    // 0x140749a3d: mov r14, rax
    r14 = v3313;

    // 0x140749a47: mov rcx, r14
    rcx = v3366;

    // 0x140749a4e: mov r15, r14
    r15 = v3366;

    // 0x140749a80: mov r14, rax
    r14 = v3313;

    // 0x140749a8a: mov rcx, r14
    rcx = v3444;

    // 0x140749a91: mov r15, r14
    r15 = v3444;

    // 0x140749ac6: mov rcx, rax
    rcx = v3516;

    // 0x140749acd: mov r14, rax
    r14 = v3516;

    // 0x140749afd: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140749b13: imul r10, rcx
    r10 = t38;

    // 0x140749b21: mov r9, r10
    r9 = v3616;

    // 0x140749b24: xor r9, rdx
    r9 = t39;

    // 0x140749b27: imul r9, rdx
    r9 = t40;

    // 0x140749b2b: mov rcx, r9
    rcx = v3631;

    // 0x140749b2e: shr rcx, 0x3c
    rcx = t41;

    // 0x140749b32: mov r8, r9
    r8 = v3631;

    // 0x140749b35: shr r8, 0x20
    r8 = t42;

    // 0x140749b39: shr r8, cl
    r8 = t43;

    // 0x140749b3c: xor r8, r9
    r8 = t44;

    // 0x140749b3f: imul r8, rdx
    r8 = t45;

    // 0x140749b4d: mov r9, r10
    r9 = v3616;

    // 0x140749b50: xor r9, rdx
    r9 = t46;

    // 0x140749b53: imul r9, rdx
    r9 = t47;

    // 0x140749b57: mov rcx, r9
    rcx = v3682;

    // 0x140749b5a: shr rcx, 0x3c
    rcx = t48;

    // 0x140749b5e: mov r14, r9
    r14 = v3682;

    // 0x140749b61: shr r14, 0x20
    r14 = t49;

    // 0x140749b65: shr r14, cl
    r14 = t50;

    // 0x140749b68: xor r14, r9
    r14 = t51;

    // 0x140749b6b: imul r14, rdx
    r14 = t52;

    // 0x140749b6f: xor r14, r8
    r14 = t53;

    // 0x140749b7c: xor rdx, r14
    rdx = t54;

    // 0x140749b89: mov r15, r10
    r15 = v3616;

    // 0x140749b93: xor r15, r14
    r15 = t55;

    // 0x140749b96: imul r15, r14
    r15 = t56;

    // 0x140749b9a: mov rcx, r15
    rcx = v3760;

    // 0x140749b9d: shr rcx, 0x3c
    rcx = t57;

    // 0x140749ba1: mov r9, r15
    r9 = v3760;

    // 0x140749ba4: shr r9, 0x20
    r9 = t58;

    // 0x140749ba8: shr r9, cl
    r9 = t59;

    // 0x140749bab: xor r9, r15
    r9 = t60;

    // 0x140749bae: imul r9, r14
    r9 = t61;

    // 0x140749bb2: xor r9, r8
    r9 = t62;

    // 0x140749bc6: mov r15, r10
    r15 = v3616;

    // 0x140749bc9: xor r15, r14
    r15 = t63;

    // 0x140749bcc: imul r15, r14
    r15 = t64;

    // 0x140749bd0: mov rcx, r15
    rcx = v3829;

    // 0x140749bd3: shr rcx, 0x3c
    rcx = t65;

    // 0x140749bd7: mov rsi, r12
    rsi = v2673;

    // 0x140749be1: mov r12, r15
    r12 = v3829;

    // 0x140749be4: shr r12, 0x20
    r12 = t66;

    // 0x140749be8: shr r12, cl
    r12 = t67;

    // 0x140749bf5: xor rcx, r9
    rcx = t68;

    // 0x140749bf8: or rcx, rdx
    rcx = t69;

    // 0x140749bfb: xor r12, r15
    r12 = t70;

    // 0x140749bfe: imul r12, r14
    r12 = t71;

    // 0x140749c02: xor r12, r8
    r12 = t72;

    // 0x140749c0f: xor rdx, r12
    rdx = t73;

    // 0x140749c12: or rdx, rcx
    rdx = t74;

    // 0x140749c15: sete r9b
    r9 = t75;

    // 0x140749c19: or r9b, al
    r9 = t75;

    // 0x140749c1c: mov rsi, qword ptr [rsi + 0xf0]
    rsi = v2406;

    // 0x140749c2d: mov r14, rsi
    r14 = v3930;

    // 0x140749c30: xor r14, rax
    r14 = v3932;

    // 0x140749c37: mov rcx, r14
    rcx = v3943;

    // 0x140749c3e: mov rdx, r14
    rdx = v3943;

    // 0x140749c48: movzx ecx, r9b
    rcx = t76;

    // 0x140749c4c: and ecx, ebx
    rcx = t77;

    // 0x140749c63: mov r9, rsi
    r9 = v3930;

    // 0x140749c66: xor r9, rax
    r9 = v4006;

    // 0x140749c6d: mov rcx, r9
    rcx = v4017;

    // 0x140749c74: mov r8, r9
    r8 = v4017;

    // 0x140749cb6: mov r14, rsi
    r14 = v3930;

    // 0x140749cb9: xor r14, rdx
    r14 = v4108;

    // 0x140749cc0: mov rcx, r14
    rcx = v4119;

    // 0x140749cc7: mov r15, r14
    r15 = v4119;

    // 0x140749cfa: mov r14, rsi
    r14 = v3930;

    // 0x140749cfd: xor r14, rdi
    r14 = v3355;

    // 0x140749d04: mov rcx, r14
    rcx = v4213;

    // 0x140749d0b: mov r15, r14
    r15 = v4213;

    // 0x140749d55: mov r9, rsi
    r9 = v3930;

    // 0x140749d58: xor r9, rdi
    r9 = v4310;

    // 0x140749d5f: mov rcx, r9
    rcx = v4321;

    // 0x140749d66: mov rdx, r9
    rdx = v4321;

    // 0x140749d7a: mov r15, rsi
    r15 = v3930;

    // 0x140749d7d: xor r15, r14
    r15 = v4350;

    // 0x140749d84: mov rcx, r15
    rcx = v4361;

    // 0x140749d8b: mov r12, r15
    r12 = v4361;

    // 0x140749dc1: mov r14, rsi
    r14 = v3930;

    // 0x140749dc4: xor r14, rdi
    r14 = v4428;

    // 0x140749dcb: mov rcx, r14
    rcx = v4450;

    // 0x140749dd2: mov r15, r14
    r15 = v4450;

    // 0x140749e14: xor rsi, r14
    rsi = v4537;

    // 0x140749e1b: mov rcx, rsi
    rcx = v4546;

    // 0x140749e22: mov r12, rsi
    r12 = v4546;

    // 0x140749e5e: or r8, qword ptr [rbp - 0x18]
    r8 = v4284;

    // 0x140749e65: or r10, r11
    r10 = v4106;

    // 0x140749e73: or r14, rcx
    r14 = v4655;

    // 0x140749e76: or r10, r14
    r10 = v4648;

    // 0x140749e8a: imul rcx, r10
    rcx = v4693;

    // 0x140749ea3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3574;

    // 0x140749eaa: or rcx, r14
    rcx = v4724;

    // 0x140749ead: or rcx, rbx
    rcx = v4731;

    // 0x140749eb0: or rcx, qword ptr [rbp - 8]
    rcx = t78;

    // 0x140749eb4: or rcx, qword ptr [rbp - 0x58]
    rcx = t79;

    // 0x140749ec2: imul rdx, rcx
    rdx = t80;

    // 0x140749ed0: add rcx, rdx
    rcx = t81;

    // 0x140749ed3: mov rsi, rcx
    rsi = v4767;

    // 0x140749ee0: imul rcx, r10
    rcx = v4777;

    // 0x140749ef1: mov rdi, rdx
    rdi = v4785;

    // 0x140749efe: imul rcx, r10
    rcx = v4795;

    // 0x140749f0f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x140749f16: imul rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x140749f25: imul rsi, qword ptr [rcx + 0x90]
    rsi = t82;

    // 0x140749f34: imul rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x140749f43: imul rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x140749f52: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x140749f59: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x140749f6e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2964;

    // 0x140749f80: imul rax, qword ptr [rbp - 0xa8]
    rax = t83;

    // 0x140749f88: mov ebx, eax
    rbx = t84;

    // 0x140749f8a: and ebx, 0xffffffc
    rbx = t85;

    // 0x140749f90: lea ecx, [rdi + rax]
    rcx = t86;

    // 0x140749f98: and ecx, edx
    rcx = t87;

    // 0x140749f9a: mov r9, rdi
    r9 = v4903;

    // 0x140749fa1: mov rsi, rax
    rsi = v4907;

    // 0x140749fa4: shr rsi, 0x1c
    rsi = t88;

    // 0x140749fa8: mov r14d, esi
    r14 = t89;

    // 0x140749fab: and r14d, edx
    r14 = t90;

    // 0x140749fb3: seta r8b
    r8 = t91;

    // 0x140749fb7: add r9d, r8d
    r9 = t92;

    // 0x140749fba: lea ebx, [r9 + rsi]
    rbx = t93;

    // 0x140749fbe: mov r15d, ebx
    r15 = t93;

    // 0x140749fc1: shl rbx, 0x1c
    rbx = t94;

    // 0x140749fc5: or rcx, rbx
    rcx = t95;

    // 0x140749fc8: and r15d, edx
    r15 = t96;

    // 0x140749fcf: mov rbx, rax
    rbx = v4907;

    // 0x140749fd2: shr rbx, 0x38
    rbx = t97;

    // 0x140749fd6: add dil, bl
    rdi = t98;

    // 0x140749fdc: seta r14b
    r14 = t99;

    // 0x140749fe7: sete r9b
    r9 = t100;

    // 0x140749feb: and r8b, r9b
    r8 = t101;

    // 0x140749fee: or r8b, r14b
    r8 = t102;

    // 0x140749ff1: add r8b, dil
    r8 = t103;

    // 0x140749ff4: movzx edi, r8b
    rdi = t104;

    // 0x140749ff8: shl rdi, 0x38
    rdi = t105;

    // 0x14074a006: and rcx, r13
    rcx = t106;

    // 0x14074a009: or rcx, rdi
    rcx = t107;

    // 0x14074a013: mov rdi, r8
    rdi = v5109;

    // 0x14074a016: sub rdi, rcx
    rdi = t108;

    // 0x14074a019: mov r11, qword ptr [rbp - 0x40]
    r11 = v2900;

    // 0x14074a01d: imul rdi, r11
    rdi = v5113;

    // 0x14074a032: mov r9, qword ptr [rbp - 0x10]
    r9 = v2915;

    // 0x14074a046: imul r14, r11
    r14 = v5150;

    // 0x14074a04a: mov r10, qword ptr [rbp - 0x70]
    r10 = v2792;

    // 0x14074a068: lea ecx, [r9 + rax]
    rcx = t109;

    // 0x14074a06c: and ecx, edx
    rcx = t110;

    // 0x14074a06e: mov r15, r9
    r15 = v5182;

    // 0x14074a080: seta al
    rax = t111;

    // 0x14074a083: add esi, eax
    rsi = t112;

    // 0x14074a085: add r15d, esi
    r15 = t112;

    // 0x14074a088: and edx, r15d
    rdx = t113;

    // 0x14074a08b: shl r15, 0x1c
    r15 = t114;

    // 0x14074a08f: or rcx, r15
    rcx = t115;

    // 0x14074a096: add r9b, bl
    r9 = t98;

    // 0x14074a09c: seta dl
    rdx = t116;

    // 0x14074a0a5: sete bl
    rbx = t117;

    // 0x14074a0a8: and al, bl
    rax = t118;

    // 0x14074a0aa: or al, dl
    rax = t119;

    // 0x14074a0ac: add al, r9b
    rax = t120;

    // 0x14074a0af: and rcx, r13
    rcx = t121;

    // 0x14074a0b2: movzx eax, al
    rax = t122;

    // 0x14074a0b5: shl rax, 0x38
    rax = t123;

    // 0x14074a0b9: or rcx, rax
    rcx = t124;

    // 0x14074a0bc: sub r8, rcx
    r8 = t125;

    // 0x14074a0bf: imul r8, r11
    r8 = v5359;

    // 0x14074a0d5: mov r13, qword ptr [rbp - 0x68]
    r13 = v2877;

    // 0x14074a0d9: imul rsi, r13
    rsi = t126;

    // 0x14074a0dd: mov eax, esi
    rax = t127;

    // 0x14074a0df: shl eax, 6
    rax = t128;

    // 0x14074a0e2: mov edx, esi
    rdx = t129;

    // 0x14074a0e4: shl edx, 0xd
    rdx = t130;

    // 0x14074a0e7: xor edx, eax
    rdx = t131;

    // 0x14074a0e9: mov r8, rsi
    r8 = v5388;

    // 0x14074a0ec: shr r8, 7
    r8 = t132;

    // 0x14074a0f0: mov eax, esi
    rax = t133;

    // 0x14074a0f2: mov r11, rsi
    r11 = v5388;

    // 0x14074a0f5: xor eax, r8d
    rax = t134;

    // 0x14074a0f8: mov esi, eax
    rsi = t134;

    // 0x14074a0fa: xor eax, edx
    rax = t135;

    // 0x14074a0fc: shl esi, 0x11
    rsi = t136;

    // 0x14074a0ff: xor eax, esi
    rax = t137;

    // 0x14074a107: mov edx, eax
    rdx = t137;

    // 0x14074a109: xor edx, r14d
    rdx = t138;

    // 0x14074a10c: mov ebx, edx
    rbx = t138;

    // 0x14074a10e: add edx, edi
    rdx = t138;

    // 0x14074a110: not eax
    rax = t139;

    // 0x14074a116: mov esi, edx
    rsi = t138;

    // 0x14074a118: sub edx, eax
    rdx = t138;

    // 0x14074a11a: mov eax, r11d
    rax = t140;

    // 0x14074a11d: shr eax, 3
    rax = t141;

    // 0x14074a120: mov r9d, r11d
    r9 = t142;

    // 0x14074a123: shr r9d, 0x14
    r9 = t143;

    // 0x14074a127: xor r9d, eax
    r9 = t144;

    // 0x14074a12a: mov eax, r11d
    rax = t145;

    // 0x14074a12d: shl eax, 0xa
    rax = t146;

    // 0x14074a130: mov r15d, r11d
    r15 = t147;

    // 0x14074a133: shr r15d, 0xe
    r15 = t148;

    // 0x14074a137: and r15d, 0x1f
    r15 = t149;

    // 0x14074a13b: xor r15d, eax
    r15 = t150;

    // 0x14074a13e: mov r12d, r11d
    r12 = t151;

    // 0x14074a141: shr r12d, 0x1b
    r12 = t152;

    // 0x14074a145: lea eax, [r11*8]
    rax = t153;

    // 0x14074a14d: xor r12d, eax
    r12 = t154;

    // 0x14074a150: mov eax, r11d
    rax = t155;

    // 0x14074a153: shr eax, 0xa
    rax = t156;

    // 0x14074a156: xor eax, r8d
    rax = t157;

    // 0x14074a159: xor eax, r9d
    rax = t158;

    // 0x14074a15c: xor eax, r15d
    rax = t159;

    // 0x14074a15f: xor eax, r12d
    rax = t160;

    // 0x14074a162: mov r8d, r11d
    r8 = t161;

    // 0x14074a165: shr r8d, 9
    r8 = t162;

    // 0x14074a169: mov r9d, r11d
    r9 = t163;

    // 0x14074a16c: shr r9d, 0x13
    r9 = t164;

    // 0x14074a170: xor r9d, r8d
    r9 = t165;

    // 0x14074a173: mov r8d, r11d
    r8 = t166;

    // 0x14074a17a: shr r8d, 2
    r8 = t167;

    // 0x14074a17e: mov r15d, r11d
    r15 = t168;

    // 0x14074a181: shr r15d, 6
    r15 = t169;

    // 0x14074a185: xor r15d, r8d
    r15 = t170;

    // 0x14074a188: xor r15d, r9d
    r15 = t171;

    // 0x14074a18b: mov r8d, r11d
    r8 = t172;

    // 0x14074a18e: shl r8d, 4
    r8 = t173;

    // 0x14074a192: mov r9d, r11d
    r9 = t174;

    // 0x14074a195: shr r9d, 0xd
    r9 = t175;

    // 0x14074a199: and r9d, 0x3f
    r9 = t176;

    // 0x14074a19d: xor r9d, r8d
    r9 = t177;

    // 0x14074a1a0: xor r9d, r15d
    r9 = t178;

    // 0x14074a1a3: mov r15d, r11d
    r15 = t179;

    // 0x14074a1a6: shl r15d, 0xb
    r15 = t180;

    // 0x14074a1aa: mov r8d, r11d
    r8 = t181;

    // 0x14074a1ad: shr r8d, 0x1a
    r8 = t182;

    // 0x14074a1b1: xor r8d, r15d
    r8 = t183;

    // 0x14074a1b4: xor r8d, r9d
    r8 = t184;

    // 0x14074a1bd: not r8d
    r8 = t185;

    // 0x14074a1c3: and ebx, r14d
    rbx = t186;

    // 0x14074a1c6: and esi, r14d
    rsi = t187;

    // 0x14074a1c9: and edx, r14d
    rdx = t188;

    // 0x14074a1d9: not eax
    rax = t189;

    // 0x14074a1e0: add r9d, eax
    r9 = t189;

    // 0x14074a1e3: sub r9d, r8d
    r9 = t189;

    // 0x14074a1e6: shl r9d, 0x14
    r9 = t190;

    // 0x14074a1ea: or r9d, edx
    r9 = t191;

    // 0x14074a1ed: mov rax, qword ptr [rbp - 0x38]
    rax = v5367;

    // 0x14074a203: mov rax, qword ptr [rbp - 0x10]
    rax = v2915;

    // 0x14074a217: mov rax, qword ptr [rbp - 0x18]
    rax = v2833;

    // 0x14074a228: mov r8, qword ptr [rbp - 0x60]
    r8 = v3930;

    // 0x14074a22c: mov rcx, r8
    rcx = v5994;

    // 0x14074a23d: mov rax, rcx
    rax = v5998;

    // 0x14074a243: mov rdi, rax
    rdi = v6009;

    // 0x14074a246: add rbx, rsi
    rbx = v5986;

    // 0x14074a26b: add rax, rdi
    rax = v6014;

    // 0x14074a29f: mov rsi, rax
    rsi = v6052;

    // 0x14074a2ab: mov rcx, rax
    rcx = v6052;

    // 0x14074a2de: mov r15, rax
    r15 = v6052;

    // 0x14074a34b: mov rsi, r13
    rsi = v5386;

    // 0x14074a34e: xor rsi, rdx
    rsi = t192;

    // 0x14074a351: imul rsi, rdx
    rsi = t193;

    // 0x14074a355: mov rcx, rsi
    rcx = v6423;

    // 0x14074a358: shr rcx, 0x3c
    rcx = t194;

    // 0x14074a35c: mov rax, rsi
    rax = v6423;

    // 0x14074a35f: shr rax, 0x20
    rax = t195;

    // 0x14074a363: shr rax, cl
    rax = t196;

    // 0x14074a366: xor rax, rsi
    rax = t197;

    // 0x14074a369: imul rax, rdx
    rax = t198;

    // 0x14074a36d: xor rax, qword ptr [rbp - 0xc0]
    rax = t199;

    // 0x14074a37e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3616;

    // 0x14074a385: mov rdi, r9
    rdi = v6472;

    // 0x14074a388: xor rdi, rsi
    rdi = t200;

    // 0x14074a38b: imul rdi, rsi
    rdi = t201;

    // 0x14074a38f: mov rcx, rdi
    rcx = v6483;

    // 0x14074a392: shr rcx, 0x3c
    rcx = t202;

    // 0x14074a396: mov rdx, rdi
    rdx = v6483;

    // 0x14074a399: shr rdx, 0x20
    rdx = t203;

    // 0x14074a39d: shr rdx, cl
    rdx = t204;

    // 0x14074a3aa: add r8, rax
    r8 = t205;

    // 0x14074a3ad: xor rdx, rdi
    rdx = t206;

    // 0x14074a3b0: imul rdx, rsi
    rdx = t207;

    // 0x14074a3b4: xor rdx, qword ptr [rbp - 0xb0]
    rdx = t208;

    // 0x14074a3bb: imul r8, qword ptr [rbp - 8]
    r8 = t209;

    // 0x14074a3ca: sub rcx, r8
    rcx = t210;

    // 0x14074a3cd: mov r11, qword ptr [rbp - 0x50]
    r11 = v3574;

    // 0x14074a3d1: imul rcx, r11
    rcx = v6546;

    // 0x14074a3d5: add rcx, r8
    rcx = t211;

    // 0x14074a3e2: imul rax, r11
    rax = v6568;

    // 0x14074a3f7: add rsi, rdx
    rsi = t212;

    // 0x14074a3fe: sub rdx, rcx
    rdx = t213;

    // 0x14074a40b: add r10, rdx
    r10 = t214;

    // 0x14074a40e: mov r15, qword ptr [rbp - 0x58]
    r15 = v3977;

    // 0x14074a412: imul r10, r15
    r10 = t215;

    // 0x14074a416: add r10, rcx
    r10 = t216;

    // 0x14074a423: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3930;

    // 0x14074a427: mov rsi, rbx
    rsi = v6648;

    // 0x14074a42a: xor rsi, rdx
    rsi = v6646;

    // 0x14074a431: mov rcx, rsi
    rcx = v6659;

    // 0x14074a438: mov rax, rsi
    rax = v6659;

    // 0x14074a457: sub rsi, r10
    rsi = t217;

    // 0x14074a45a: mov r13, qword ptr [rbp - 0x80]
    r13 = v4709;

    // 0x14074a45e: imul rsi, r13
    rsi = v6708;

    // 0x14074a46c: mov r12, qword ptr [rbp - 0x78]
    r12 = v4873;

    // 0x14074a47a: sub rax, r10
    rax = t218;

    // 0x14074a47d: sub rax, rsi
    rax = t219;

    // 0x14074a48a: mov rdi, rbx
    rdi = v6648;

    // 0x14074a48d: xor rdi, rdx
    rdi = v6769;

    // 0x14074a494: mov rcx, rdi
    rcx = v6780;

    // 0x14074a49b: mov r8, rdi
    r8 = v6780;

    // 0x14074a4af: add rcx, rax
    rcx = t220;

    // 0x14074a4c8: lea r14, [rsi + rcx]
    r14 = v6718;

    // 0x14074a4cc: add r14, r10
    r14 = t221;

    // 0x14074a4cf: sub r8, r10
    r8 = t222;

    // 0x14074a4d2: sub r8, rsi
    r8 = t223;

    // 0x14074a4d5: sub r8, rcx
    r8 = v6859;

    // 0x14074a4e2: sub rax, r14
    rax = t224;

    // 0x14074a4ed: sub r8, rax
    r8 = v6867;

    // 0x14074a4fa: add rdx, r8
    rdx = t225;

    // 0x14074a4fd: add r14, r12
    r14 = t226;

    // 0x14074a500: add r14, rax
    r14 = v6907;

    // 0x14074a515: mov rdi, r9
    rdi = v6472;

    // 0x14074a518: mov rsi, r9
    rsi = v6472;

    // 0x14074a51b: xor rsi, rax
    rsi = t227;

    // 0x14074a51e: imul rsi, rax
    rsi = t228;

    // 0x14074a522: mov rcx, rsi
    rcx = v6940;

    // 0x14074a525: shr rcx, 0x3c
    rcx = t229;

    // 0x14074a529: mov r8, rsi
    r8 = v6940;

    // 0x14074a52c: shr r8, 0x20
    r8 = t230;

    // 0x14074a530: shr r8, cl
    r8 = t231;

    // 0x14074a533: add r14, rdx
    r14 = v6915;

    // 0x14074a540: xor rdi, rdx
    rdi = t232;

    // 0x14074a543: imul rdi, rdx
    rdi = t233;

    // 0x14074a547: mov rcx, rdi
    rcx = v6986;

    // 0x14074a54a: shr rcx, 0x3c
    rcx = t234;

    // 0x14074a54e: mov r10, rdi
    r10 = v6986;

    // 0x14074a551: shr r10, 0x20
    r10 = t235;

    // 0x14074a555: shr r10, cl
    r10 = t236;

    // 0x14074a558: xor r8, rsi
    r8 = t237;

    // 0x14074a55b: imul r8, rax
    r8 = t238;

    // 0x14074a55f: xor r10, rdi
    r10 = t239;

    // 0x14074a562: imul r10, rdx
    r10 = t240;

    // 0x14074a566: xor r10, r8
    r10 = t241;

    // 0x14074a573: xor rax, r10
    rax = t242;

    // 0x14074a576: add rax, qword ptr [rbp - 0x70]
    rax = t243;

    // 0x14074a584: imul rdx, rax
    rdx = t244;

    // 0x14074a592: imul r9, r11
    r9 = v7067;

    // 0x14074a596: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3601;

    // 0x14074a59d: add r9, rcx
    r9 = t245;

    // 0x14074a5aa: imul rsi, r11
    rsi = v7083;

    // 0x14074a5ae: mov rdi, r11
    rdi = v6554;

    // 0x14074a5b1: mov rax, rsi
    rax = v7085;

    // 0x14074a5b4: sub rax, rcx
    rax = t246;

    // 0x14074a5c1: add r8, rax
    r8 = t247;

    // 0x14074a5c4: add r8, rdx
    r8 = t248;

    // 0x14074a5d9: add rdx, rax
    rdx = t249;

    // 0x14074a5dc: mov rcx, r15
    rcx = v6632;

    // 0x14074a5df: imul r8, r15
    r8 = t250;

    // 0x14074a5e3: sub rdx, r8
    rdx = t251;

    // 0x14074a5f0: add rax, rdx
    rax = t252;

    // 0x14074a5f3: add r9, r8
    r9 = t253;

    // 0x14074a5f6: sub rsi, r8
    rsi = t254;

    // 0x14074a5f9: mov r12, r13
    r12 = v6716;

    // 0x14074a5fc: imul rax, r13
    rax = v7160;

    // 0x14074a600: add r9, rax
    r9 = t255;

    // 0x14074a603: sub rsi, rax
    rsi = t256;

    // 0x14074a610: mov r8, qword ptr [rbp - 8]
    r8 = v3295;

    // 0x14074a614: imul r10, r8
    r10 = t257;

    // 0x14074a622: imul r11, r8
    r11 = t258;

    // 0x14074a626: or r8, rdi
    r8 = t259;

    // 0x14074a629: mov r15, rbx
    r15 = v6648;

    // 0x14074a648: mov rbx, r8
    rbx = v7229;

    // 0x14074a64f: add rdx, r8
    rdx = v7243;

    // 0x14074a667: sub r8, rdx
    r8 = v7243;

    // 0x14074a66a: add rax, r8
    rax = v7272;

    // 0x14074a677: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6381;

    // 0x14074a67f: add rdi, rax
    rdi = v7290;

    // 0x14074a682: add rcx, rax
    rcx = v7292;

    // 0x14074a69a: add r15, r8
    r15 = v7272;

    // 0x14074a69d: imul rdi, r12
    rdi = v7296;

    // 0x14074a6a4: mov r12, qword ptr [rbp - 0x90]
    r12 = v4292;

    // 0x14074a6b2: sub r15, rcx
    r15 = v7355;

    // 0x14074a6b5: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4668;

    // 0x14074a6c0: or r8, r12
    r8 = v7349;

    // 0x14074a6c7: add rsi, r9
    rsi = v7190;

    // 0x14074a6d4: lea rax, [r9 + r14]
    rax = t260;

    // 0x14074a6d8: add rax, 0xf639c
    rax = t261;

    // 0x14074a6e2: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x14074a6f0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4813;

    // 0x14074a6fe: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4828;

    // 0x14074a70c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4843;

    // 0x14074a728: add rbx, r13
    rbx = v7319;

    // 0x14074a72b: add rbx, rdx
    rbx = v7255;

    // 0x14074a72e: add rbx, rdi
    rbx = v7337;

    // 0x14074a731: add rbx, rcx
    rbx = v7504;

    // 0x14074a734: add r15, rbx
    r15 = v7512;

    // 0x14074a737: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2993;

    // 0x14074a743: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5434;

    // 0x14074a747: mov eax, edx
    rax = t262;

    // 0x14074a749: shl eax, cl
    rax = t263;

    // 0x14074a74b: xor eax, edx
    rax = t264;

    // 0x14074a755: mov edx, eax
    rdx = t264;

    // 0x14074a757: shr edx, cl
    rdx = t265;

    // 0x14074a759: xor edx, eax
    rdx = t266;

    // 0x14074a763: mov rcx, rsi
    rcx = v7610;

    // 0x14074a766: mov eax, edx
    rax = t266;

    // 0x14074a768: shl eax, cl
    rax = t267;

    // 0x14074a771: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4858;

    // 0x14074a77f: xor eax, edx
    rax = t268;

    // 0x14074a781: not eax
    rax = t269;

    // 0x14074a78d: imul rcx, rax
    rcx = t270;

    // 0x14074a791: mov rax, qword ptr [rbp - 0x68]
    rax = v2877;

    // 0x14074a795: sub rcx, rax
    rcx = t271;

    // 0x14074a798: mov r15, qword ptr [rbp - 0x50]
    r15 = v3574;

    // 0x14074a79c: imul rcx, r15
    rcx = v7673;

    // 0x14074a7aa: imul rdx, rax
    rdx = t272;

    // 0x14074a7ae: sub rdx, rcx
    rdx = t273;

    // 0x14074a7b1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3977;

    // 0x14074a7b5: imul rdx, rsi
    rdx = t274;

    // 0x14074a7b9: add rdx, rcx
    rdx = t275;

    // 0x14074a7bc: add rax, rdx
    rax = t276;

    // 0x14074a7bf: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4709;

    // 0x14074a7c3: or r8, rbx
    r8 = v7723;

    // 0x14074a7c6: neg rdx
    rdx = t277;

    // 0x14074a7c9: imul rdx, r8
    rdx = v7732;

    // 0x14074a7cd: add rdx, rax
    rdx = t278;

    // 0x14074a7d7: mov rax, qword ptr [rbp - 0x10]
    rax = v6595;

    // 0x14074a7db: imul rax, rsi
    rax = t279;

    // 0x14074a7df: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6570;

    // 0x14074a7e3: sub rdx, rax
    rdx = t280;

    // 0x14074a7e6: mov r8, rax
    r8 = v7765;

    // 0x14074a7e9: mov rax, rdx
    rax = v7771;

    // 0x14074a7ec: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4873;

    // 0x14074a7f0: sub rax, rdi
    rax = t281;

    // 0x14074a7fd: add rcx, rax
    rcx = t282;

    // 0x14074a804: sub rdx, rcx
    rdx = v7771;

    // 0x14074a811: add rax, rdx
    rax = t283;

    // 0x14074a81e: imul rdx, r15
    rdx = v7825;

    // 0x14074a825: add rdx, r8
    rdx = t284;

    // 0x14074a828: add rdx, rcx
    rdx = v7839;

    // 0x14074a835: add rcx, rdx
    rcx = t285;

    // 0x14074a838: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4655;

    // 0x14074a843: add rcx, rax
    rcx = v7857;

    // 0x14074a84d: mov rax, qword ptr [rbp - 0x48]
    rax = v6734;

    // 0x14074a858: add r9, r11
    r9 = t286;

    // 0x14074a85b: imul r9, r15
    r9 = v7903;

    // 0x14074a85f: sub r11, r9
    r11 = t287;

    // 0x14074a86c: add rax, r11
    rax = t288;

    // 0x14074a86f: imul rax, rsi
    rax = t289;

    // 0x14074a873: sub r11, rax
    r11 = t290;

    // 0x14074a880: add rcx, r11
    rcx = t291;

    // 0x14074a883: imul rcx, rbx
    rcx = v7947;

    // 0x14074a887: sub r11, rcx
    r11 = t292;

    // 0x14074a894: add rdx, r11
    rdx = t293;

    // 0x14074a89b: sub r11, rdx
    r11 = v7959;

    // 0x14074a8a8: add rsi, r11
    rsi = t294;

    // 0x14074a8af: sub r11, rsi
    r11 = v7981;

    // 0x14074a8bc: add rdi, r11
    rdi = t295;

    // 0x14074a8c7: add r10, qword ptr [rbp - 0x20]
    r10 = t296;

    // 0x14074a8cb: add r10, r9
    r10 = t297;

    // 0x14074a8ce: add r10, rax
    r10 = t298;

    // 0x14074a8d1: add r10, rcx
    r10 = t299;

    // 0x14074a8d4: add r10, rdx
    r10 = v8049;

    // 0x14074a8d7: add r10, rsi
    r10 = v8057;

    // 0x14074a8da: add r10, rdi
    r10 = v8065;

    // 0x14074a8e7: add rax, r10
    rax = t300;

    // 0x14074a8ea: add rax, qword ptr [rbp - 8]
    rax = t301;

    // 0x14074a8ee: mov r12, r14
    r12 = v7419;

    // 0x14074a8f8: pop rbp
    rbp = v2057;

    // 0x140499c51: mov rsp, r12
    rsp = v8099;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7388;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7443;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7469;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7520;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7641;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7744;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140499c61: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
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
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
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
    *(uint8_t*)0x7fff001fee97 = t316;
    *(uint8_t*)0x7fff001fee96 = t317;
    *(uint8_t*)0x7fff001fee95 = t318;
    *(uint8_t*)0x7fff001fee94 = t319;
    *(uint8_t*)0x7fff001fee93 = t320;
    *(uint8_t*)0x7fff001fee92 = t321;
    *(uint8_t*)0x7fff001fee91 = t322;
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
    *(uint8_t*)0x7fff001feecf = t323;
    *(uint8_t*)0x7fff001feece = t324;
    *(uint8_t*)0x7fff001feecd = t325;
    *(uint8_t*)0x7fff001feecc = t326;
    *(uint8_t*)0x7fff001feecb = t327;
    *(uint8_t*)0x7fff001feeca = t328;
    *(uint8_t*)0x7fff001feec9 = t329;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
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
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t344;
    *(uint8_t*)0x7fff001fef3e = t345;
    *(uint8_t*)0x7fff001fef3d = t346;
    *(uint8_t*)0x7fff001fef3c = t347;
    *(uint8_t*)0x7fff001fef3b = t348;
    *(uint8_t*)0x7fff001fef3a = t349;
    *(uint8_t*)0x7fff001fef39 = t350;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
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
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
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
    *(uint8_t*)0x7fff001fef97 = t365;
    *(uint8_t*)0x7fff001fef96 = t366;
    *(uint8_t*)0x7fff001fef95 = t367;
    *(uint8_t*)0x7fff001fef94 = t368;
    *(uint8_t*)0x7fff001fef93 = t369;
    *(uint8_t*)0x7fff001fef92 = t370;
    *(uint8_t*)0x7fff001fef91 = t371;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t372;
    *(uint8_t*)0x7fff001fef9e = t373;
    *(uint8_t*)0x7fff001fef9d = t374;
    *(uint8_t*)0x7fff001fef9c = t375;
    *(uint8_t*)0x7fff001fef9b = t376;
    *(uint8_t*)0x7fff001fef9a = t377;
    *(uint8_t*)0x7fff001fef99 = t378;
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
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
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

    // 0x14045deb7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14100f526: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14100f537: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14074983d: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140749850: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140749875: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1be6f3484e803369;

    // 0x14074987b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x140749889: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1be6f3484e80336a;

    // 0x14074989c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x672c5fe456bb337e;

    // 0x1407498b4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x672c5fe456bb337d;

    // 0x1407498c4: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2900;

    // 0x1407498d2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2915;

    // 0x1407498f0: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x1407498fe: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xef38fea6559b5602;

    // 0x14074997a: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v2877;

    // 0x1407499a0: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t393;
    *(uint8_t*)0x7fff001fed76 = t394;
    *(uint8_t*)0x7fff001fed75 = t395;
    *(uint8_t*)0x7fff001fed74 = t396;
    *(uint8_t*)0x7fff001fed73 = t397;
    *(uint8_t*)0x7fff001fed72 = t398;
    *(uint8_t*)0x7fff001fed71 = t399;
    *(uint64_t*)0x7fff001fed70 = v3086;

    // 0x1407499f8: cmp r9, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x140749a03: and ecx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x140749a05: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t402;
    *(uint8_t*)0x7fff001fee2e = t403;
    *(uint8_t*)0x7fff001fee2d = t404;
    *(uint8_t*)0x7fff001fee2c = t405;
    *(uint8_t*)0x7fff001fee2b = t406;
    *(uint8_t*)0x7fff001fee2a = t407;
    *(uint8_t*)0x7fff001fee29 = t408;
    *(uint64_t*)0x7fff001fee28 = v3295;

    // 0x140749af3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3574;

    // 0x140749b02: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t409;
    *(uint8_t*)0x7fff001fed8e = t410;
    *(uint8_t*)0x7fff001fed8d = t411;
    *(uint8_t*)0x7fff001fed8c = t412;
    *(uint8_t*)0x7fff001fed8b = t413;
    *(uint8_t*)0x7fff001fed8a = t414;
    *(uint8_t*)0x7fff001fed89 = t415;
    *(uint64_t*)0x7fff001fed88 = v3601;

    // 0x140749b8c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t416;
    *(uint8_t*)0x7fff001fed7e = t417;
    *(uint8_t*)0x7fff001fed7d = t418;
    *(uint8_t*)0x7fff001fed7c = t419;
    *(uint8_t*)0x7fff001fed7b = t420;
    *(uint8_t*)0x7fff001fed7a = t421;
    *(uint8_t*)0x7fff001fed79 = t422;
    *(uint64_t*)0x7fff001fed78 = v3616;

    // 0x140749bb5: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t423;
    *(uint8_t*)0x7fff001fed86 = t424;
    *(uint8_t*)0x7fff001fed85 = t425;
    *(uint8_t*)0x7fff001fed84 = t426;
    *(uint8_t*)0x7fff001fed83 = t427;
    *(uint8_t*)0x7fff001fed82 = t428;
    *(uint8_t*)0x7fff001fed81 = t429;
    *(uint64_t*)0x7fff001fed80 = v3667;

    // 0x140749bda: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x140749c48: movzx ecx, r9b
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x140749c4c: and ecx, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x140749c4e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v3977;

    // 0x140749c88: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xdb;
    *(uint8_t*)0x7fff001fee06 = 0xd4;
    *(uint8_t*)0x7fff001fee05 = 0xe5;
    *(uint8_t*)0x7fff001fee04 = 0xa1;
    *(uint8_t*)0x7fff001fee03 = 0xb5;
    *(uint8_t*)0x7fff001fee02 = 0x2b;
    *(uint8_t*)0x7fff001fee01 = 0xe4;
    *(uint64_t*)0x7fff001fee00 = v2993;

    // 0x140749cdb: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4053;

    // 0x140749d2f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcf186ccadbab7e3b;

    // 0x140749d44: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4292;

    // 0x140749dbd: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3930;

    // 0x140749de6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x96;
    *(uint8_t*)0x7fff001fed6e = 0xb5;
    *(uint8_t*)0x7fff001fed6d = 0x74;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0xd8;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0x92;
    *(uint64_t*)0x7fff001fed68 = v4397;

    // 0x140749e43: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5be3fe415eacc0c7;

    // 0x140749e57: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4616;

    // 0x140749e6c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4655;

    // 0x140749e79: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4668;

    // 0x140749e9f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4709;

    // 0x140749f1e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t440;
    *(uint8_t*)0x7fff001fed56 = t441;
    *(uint8_t*)0x7fff001fed55 = t442;
    *(uint8_t*)0x7fff001fed54 = t443;
    *(uint8_t*)0x7fff001fed53 = t444;
    *(uint8_t*)0x7fff001fed52 = t445;
    *(uint8_t*)0x7fff001fed51 = t446;
    *(uint64_t*)0x7fff001fed50 = v4813;

    // 0x140749f2d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t447;
    *(uint8_t*)0x7fff001fed5e = t448;
    *(uint8_t*)0x7fff001fed5d = t449;
    *(uint8_t*)0x7fff001fed5c = t450;
    *(uint8_t*)0x7fff001fed5b = t451;
    *(uint8_t*)0x7fff001fed5a = t452;
    *(uint8_t*)0x7fff001fed59 = t453;
    *(uint64_t*)0x7fff001fed58 = v4828;

    // 0x140749f3c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t454;
    *(uint8_t*)0x7fff001fed66 = t455;
    *(uint8_t*)0x7fff001fed65 = t456;
    *(uint8_t*)0x7fff001fed64 = t457;
    *(uint8_t*)0x7fff001fed63 = t458;
    *(uint8_t*)0x7fff001fed62 = t459;
    *(uint8_t*)0x7fff001fed61 = t460;
    *(uint64_t*)0x7fff001fed60 = v4843;

    // 0x140749f4b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t461;
    *(uint8_t*)0x7fff001fed46 = t462;
    *(uint8_t*)0x7fff001fed45 = t463;
    *(uint8_t*)0x7fff001fed44 = t464;
    *(uint8_t*)0x7fff001fed43 = t465;
    *(uint8_t*)0x7fff001fed42 = t466;
    *(uint8_t*)0x7fff001fed41 = t467;
    *(uint64_t*)0x7fff001fed40 = v4858;

    // 0x140749f55: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xdc;
    *(uint8_t*)0x7fff001fedbe = 0xf7;
    *(uint8_t*)0x7fff001fedbd = 0x6c;
    *(uint8_t*)0x7fff001fedbc = 0x54;
    *(uint8_t*)0x7fff001fedbb = 0x84;
    *(uint8_t*)0x7fff001fedba = 0xf5;
    *(uint8_t*)0x7fff001fedb9 = 0xae;
    *(uint64_t*)0x7fff001fedb8 = v4873;

    // 0x140749f60: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v4886;

    // 0x140749f88: mov ebx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x140749f8a: and ebx, 0xffffffc
    *(bytes<0>*)<sym> = t469;

    // 0x140749f90: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t468;

    // 0x140749f98: and ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x140749fa8: mov r14d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x140749fab: and r14d, edx
    *(bytes<0>*)<sym> = t472;

    // 0x140749fb1: cmp ebx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x140749fb7: add r9d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x140749fba: lea ebx, [r9 + rsi]
    *(bytes<0>*)<sym> = t475;

    // 0x140749fc8: and r15d, edx
    *(bytes<0>*)<sym> = t476;

    // 0x140749fd9: cmp r14d, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x140749fe0: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t478;

    // 0x140749ff4: movzx edi, r8b
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x14074a068: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t468;

    // 0x14074a06c: and ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14074a07d: cmp r14d, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x14074a083: add esi, eax
    *(bytes<0>*)<sym> = t483;

    // 0x14074a088: and edx, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x14074a099: cmp r12d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x14074a09f: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t486;

    // 0x14074a0b2: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x14074a0c3: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t489;
    *(uint8_t*)0x7fff001fedfe = t490;
    *(uint8_t*)0x7fff001fedfd = t491;
    *(uint8_t*)0x7fff001fedfc = t492;
    *(uint8_t*)0x7fff001fedfb = t493;
    *(uint8_t*)0x7fff001fedfa = t494;
    *(uint8_t*)0x7fff001fedf9 = t495;
    *(uint64_t*)0x7fff001fedf8 = v5367;

    // 0x14074a0dd: mov eax, esi
    *(bytes<0>*)<sym> = t496;

    // 0x14074a0df: shl eax, 6
    *(bytes<0>*)<sym> = t497;

    // 0x14074a0e2: mov edx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x14074a0e4: shl edx, 0xd
    *(bytes<0>*)<sym> = t498;

    // 0x14074a0e7: xor edx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x14074a0f0: mov eax, esi
    *(bytes<0>*)<sym> = t496;

    // 0x14074a0f5: xor eax, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x14074a0fa: xor eax, edx
    *(bytes<0>*)<sym> = t501;

    // 0x14074a0fc: shl esi, 0x11
    *(bytes<0>*)<sym> = t502;

    // 0x14074a0ff: xor eax, esi
    *(bytes<0>*)<sym> = t503;

    // 0x14074a109: xor edx, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x14074a110: not eax
    *(bytes<0>*)<sym> = t505;

    // 0x14074a11a: mov eax, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a11d: shr eax, 3
    *(bytes<0>*)<sym> = t507;

    // 0x14074a120: mov r9d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a123: shr r9d, 0x14
    *(bytes<0>*)<sym> = t508;

    // 0x14074a127: xor r9d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x14074a12a: mov eax, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a12d: shl eax, 0xa
    *(bytes<0>*)<sym> = t510;

    // 0x14074a130: mov r15d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a133: shr r15d, 0xe
    *(bytes<0>*)<sym> = t511;

    // 0x14074a137: and r15d, 0x1f
    *(bytes<0>*)<sym> = t512;

    // 0x14074a13b: xor r15d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x14074a13e: mov r12d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a141: shr r12d, 0x1b
    *(bytes<0>*)<sym> = t514;

    // 0x14074a145: lea eax, [r11*8]
    *(bytes<0>*)<sym> = t515;

    // 0x14074a14d: xor r12d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x14074a150: mov eax, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a153: shr eax, 0xa
    *(bytes<0>*)<sym> = t517;

    // 0x14074a156: xor eax, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x14074a159: xor eax, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x14074a15c: xor eax, r15d
    *(bytes<0>*)<sym> = t520;

    // 0x14074a15f: xor eax, r12d
    *(bytes<0>*)<sym> = t521;

    // 0x14074a162: mov r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a165: shr r8d, 9
    *(bytes<0>*)<sym> = t522;

    // 0x14074a169: mov r9d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a16c: shr r9d, 0x13
    *(bytes<0>*)<sym> = t523;

    // 0x14074a170: xor r9d, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x14074a173: mov r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a176: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t525;
    *(uint8_t*)0x7fff001fedf6 = t526;
    *(uint8_t*)0x7fff001fedf5 = t527;
    *(uint8_t*)0x7fff001fedf4 = t528;
    *(uint8_t*)0x7fff001fedf3 = t529;
    *(uint8_t*)0x7fff001fedf2 = t530;
    *(uint8_t*)0x7fff001fedf1 = t531;
    *(uint64_t*)0x7fff001fedf0 = v5434;

    // 0x14074a17a: shr r8d, 2
    *(bytes<0>*)<sym> = t532;

    // 0x14074a17e: mov r15d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a181: shr r15d, 6
    *(bytes<0>*)<sym> = t533;

    // 0x14074a185: xor r15d, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x14074a188: xor r15d, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x14074a18b: mov r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a18e: shl r8d, 4
    *(bytes<0>*)<sym> = t536;

    // 0x14074a192: mov r9d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a195: shr r9d, 0xd
    *(bytes<0>*)<sym> = t537;

    // 0x14074a199: and r9d, 0x3f
    *(bytes<0>*)<sym> = t538;

    // 0x14074a19d: xor r9d, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x14074a1a0: xor r9d, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x14074a1a3: mov r15d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a1a6: shl r15d, 0xb
    *(bytes<0>*)<sym> = t541;

    // 0x14074a1aa: mov r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14074a1ad: shr r8d, 0x1a
    *(bytes<0>*)<sym> = t542;

    // 0x14074a1b1: xor r8d, r15d
    *(bytes<0>*)<sym> = t543;

    // 0x14074a1b4: xor r8d, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x14074a1bd: not r8d
    *(bytes<0>*)<sym> = t545;

    // 0x14074a1c3: and ebx, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x14074a1c6: and esi, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x14074a1c9: and edx, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x14074a1d0: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074a1d7: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074a1d9: not eax
    *(bytes<0>*)<sym> = t547;

    // 0x14074a1e6: shl r9d, 0x14
    *(bytes<0>*)<sym> = t548;

    // 0x14074a1ea: or r9d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x14074a1f1: mov dword ptr [rax + rcx], r9d
    *(uint8_t*)0x7fff001fed3b = t550;
    *(uint8_t*)0x7fff001fed3a = t551;
    *(uint8_t*)0x7fff001fed39 = t552;
    *(uint8_t*)0x7fff001fed38 = t553;
    *(uint32_t*)0x7fff001fed38 = v5925;

    // 0x14074a2bb: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074a2c2: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0xa153bda;

    // 0x14074a2f7: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074a30d: cmp esi, edi
    *(bytes<0>*)<sym> = 0x134af94a;

    // 0x14074a32f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xe2;
    *(uint8_t*)0x7fff001fee0e = 0x69;
    *(uint8_t*)0x7fff001fee0d = 0x5f;
    *(uint8_t*)0x7fff001fee0c = 0x29;
    *(uint8_t*)0x7fff001fee0b = 0x4a;
    *(uint8_t*)0x7fff001fee0a = 0x15;
    *(uint8_t*)0x7fff001fee09 = 0x3b;
    *(uint64_t*)0x7fff001fee08 = v6381;

    // 0x14074a33d: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0xe2;
    *(uint8_t*)0x7fff001ff00e = 0x69;
    *(uint8_t*)0x7fff001ff00d = 0x5f;
    *(uint8_t*)0x7fff001ff00c = 0x29;
    *(uint8_t*)0x7fff001ff00b = 0x4a;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v6381;

    // 0x14074a3e6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xb9;
    *(uint8_t*)0x7fff001fee1e = 0xfb;
    *(uint8_t*)0x7fff001fee1d = 0xa4;
    *(uint8_t*)0x7fff001fee1c = 0xe2;
    *(uint8_t*)0x7fff001fee1b = 0x4a;
    *(uint8_t*)0x7fff001fee1a = 0xd6;
    *(uint8_t*)0x7fff001fee19 = 0xb7;
    *(uint64_t*)0x7fff001fee18 = v6570;

    // 0x14074a3fa: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t554;
    *(uint8_t*)0x7fff001fee26 = t555;
    *(uint8_t*)0x7fff001fee25 = t556;
    *(uint8_t*)0x7fff001fee24 = t557;
    *(uint8_t*)0x7fff001fee23 = t558;
    *(uint8_t*)0x7fff001fee22 = t559;
    *(uint8_t*)0x7fff001fee21 = t560;
    *(uint64_t*)0x7fff001fee20 = v6595;

    // 0x14074a476: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x5c;
    *(uint8_t*)0x7fff001fedee = 0xb8;
    *(uint8_t*)0x7fff001feded = 0x3d;
    *(uint8_t*)0x7fff001fedec = 0x3;
    *(uint8_t*)0x7fff001fedeb = 0x7e;
    *(uint8_t*)0x7fff001fedea = 0xc;
    *(uint8_t*)0x7fff001fede9 = 0xa0;
    *(uint64_t*)0x7fff001fede8 = v6734;

    // 0x14074a6de: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t561;
    *(uint8_t*)0x7fff001fee2e = t562;
    *(uint8_t*)0x7fff001fee2d = t563;
    *(uint8_t*)0x7fff001fee2c = t564;
    *(uint8_t*)0x7fff001fee2b = t565;
    *(uint8_t*)0x7fff001fee2a = t566;
    *(uint8_t*)0x7fff001fee29 = t567;
    *(uint64_t*)0x7fff001fee28 = v7400;

    // 0x14074a6e9: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t561;
    *(uint8_t*)0x7fff001fee46 = t562;
    *(uint8_t*)0x7fff001fee45 = t563;
    *(uint8_t*)0x7fff001fee44 = t564;
    *(uint8_t*)0x7fff001fee43 = t565;
    *(uint8_t*)0x7fff001fee42 = t566;
    *(uint8_t*)0x7fff001fee41 = t567;
    *(uint64_t*)0x7fff001fee40 = v7400;

    // 0x14074a6ec: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t568;
    *(uint8_t*)0x7fff001fee4e = t569;
    *(uint8_t*)0x7fff001fee4d = t570;
    *(uint8_t*)0x7fff001fee4c = t571;
    *(uint8_t*)0x7fff001fee4b = t572;
    *(uint8_t*)0x7fff001fee4a = t573;
    *(uint8_t*)0x7fff001fee49 = t574;
    *(uint64_t*)0x7fff001fee48 = v7388;

    // 0x14074a6f7: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t575;
    *(uint8_t*)0x7fff001feece = t576;
    *(uint8_t*)0x7fff001feecd = t577;
    *(uint8_t*)0x7fff001feecc = t578;
    *(uint8_t*)0x7fff001feecb = t579;
    *(uint8_t*)0x7fff001feeca = t580;
    *(uint8_t*)0x7fff001feec9 = t581;
    *(uint64_t*)0x7fff001feec8 = v7443;

    // 0x14074a705: mov qword ptr [r14 + 0x90], rsi
    *(uint8_t*)0x7fff001feed7 = t582;
    *(uint8_t*)0x7fff001feed6 = t583;
    *(uint8_t*)0x7fff001feed5 = t584;
    *(uint8_t*)0x7fff001feed4 = t585;
    *(uint8_t*)0x7fff001feed3 = t586;
    *(uint8_t*)0x7fff001feed2 = t587;
    *(uint8_t*)0x7fff001feed1 = t588;
    *(uint64_t*)0x7fff001feed0 = v7456;

    // 0x14074a713: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v7469;

    // 0x14074a747: mov eax, edx
    *(bytes<0>*)<sym> = t596;

    // 0x14074a749: shl eax, cl
    *(bytes<0>*)<sym> = t597;

    // 0x14074a74b: xor eax, edx
    *(bytes<0>*)<sym> = t598;

    // 0x14074a757: shr edx, cl
    *(bytes<0>*)<sym> = t599;

    // 0x14074a759: xor edx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x14074a768: shl eax, cl
    *(bytes<0>*)<sym> = t601;

    // 0x14074a76a: mov qword ptr [r14 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0xe2;
    *(uint8_t*)0x7fff001fef36 = 0x69;
    *(uint8_t*)0x7fff001fef35 = 0x5f;
    *(uint8_t*)0x7fff001fef34 = 0x29;
    *(uint8_t*)0x7fff001fef33 = 0x4a;
    *(uint8_t*)0x7fff001fef32 = 0x15;
    *(uint8_t*)0x7fff001fef31 = 0x3b;
    *(uint64_t*)0x7fff001fef30 = v7520;

    // 0x14074a778: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t602;
    *(uint8_t*)0x7fff001fef46 = t603;
    *(uint8_t*)0x7fff001fef45 = t604;
    *(uint8_t*)0x7fff001fef44 = t605;
    *(uint8_t*)0x7fff001fef43 = t606;
    *(uint8_t*)0x7fff001fef42 = t607;
    *(uint8_t*)0x7fff001fef41 = t608;
    *(uint64_t*)0x7fff001fef40 = v7641;

    // 0x14074a77f: xor eax, edx
    *(bytes<0>*)<sym> = t609;

    // 0x14074a781: not eax
    *(bytes<0>*)<sym> = t610;

    // 0x14074a7d0: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t611;
    *(uint8_t*)0x7fff001fefb6 = t612;
    *(uint8_t*)0x7fff001fefb5 = t613;
    *(uint8_t*)0x7fff001fefb4 = t614;
    *(uint8_t*)0x7fff001fefb3 = t615;
    *(uint8_t*)0x7fff001fefb2 = t616;
    *(uint8_t*)0x7fff001fefb1 = t617;
    *(uint64_t*)0x7fff001fefb0 = v7744;

    // 0x14074a846: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t618;
    *(uint8_t*)0x7fff001fefde = t619;
    *(uint8_t*)0x7fff001fefdd = t620;
    *(uint8_t*)0x7fff001fefdc = t621;
    *(uint8_t*)0x7fff001fefdb = t622;
    *(uint8_t*)0x7fff001fefda = t623;
    *(uint8_t*)0x7fff001fefd9 = t624;
    *(uint64_t*)0x7fff001fefd8 = v7871;

    // 0x14074a851: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x5c;
    *(uint8_t*)0x7fff001fefe6 = 0xb8;
    *(uint8_t*)0x7fff001fefe5 = 0x3d;
    *(uint8_t*)0x7fff001fefe4 = 0x3;
    *(uint8_t*)0x7fff001fefe3 = 0x7e;
    *(uint8_t*)0x7fff001fefe2 = 0xc;
    *(uint8_t*)0x7fff001fefe1 = 0xa0;
    *(uint64_t*)0x7fff001fefe0 = v7890;

    // 0x140499c54: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140499c59;

    // 0x140499c61: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x140499c65;

    // 0xe2695f294a155264: add byte ptr [rax], al
    *(uint8_t*)0xe2695f294a153bda = 0x9c;
```
