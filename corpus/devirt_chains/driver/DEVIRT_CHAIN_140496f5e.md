# Devirtualized pseudocode — chain driver_140496f5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496f5e` |
| seed | `0x9623f356561c70cd` |
| insns_emulated | `3664` |
| expected_insns | `765` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x214a8921632f2f68` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 744 |
| raw mem_writes | 6782 |
| stmts after lifting | 1990 |
| constant-only writes before fold | 977 |
| constant-only writes after fold  | 977 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 444 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.11 |

## Final register state (meta.final_regs)

```
   rax = 0xabbaffa6d1946a3e
   rcx = 0xf41c97df787945d1
   rdx = 0x214a8921632f1974
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x214a8921632f2f6a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2807)
    t4 = zext<?>(v2810)
    t5 = (v2818 >> 0x18)
    t6 = zext<?>(v2840)
    t7 = zext<?>(v2843)
    t8 = zext<?>(v2859)
    t9 = zext<?>(v2868)
   t10 = (v2860 << 0x18)
   t11 = (v2811 | v2876)
   t12 = (v2890 >> 0x30)
   t13 = concat(extract<63:16>(v2892), (extract<15:0>(v2892) + zext<?>(v2901)))
   t14 = zext<?>(v2918)
   t15 = (v2919 << 0x30)
   t16 = (v2928 & v2883)
   t17 = (v2930 | v2921)
   t18 = (v3006 - v2937)
   t19 = (v3050 - v2937)
   t20 = (v3052 - v3016)
   t21 = (v3117 ^ v3115)
   t22 = (v3119 * v3115)
   t23 = (v3130 >> 0x3c)
   t24 = (v3139 >> 0x20)
   t25 = (v3141 >> (zext<64>(extract<7:0>(v3132)) & 0x3f))
   t26 = (v3148 ^ v3126)
   t27 = (v3164 ^ v3162)
   t28 = (v3166 * v3162)
   t29 = (v3177 >> 0x3c)
   t30 = (v3186 >> 0x20)
   t31 = (v3188 >> (zext<64>(extract<7:0>(v3179)) & 0x3f))
   t32 = (v3155 * v3115)
   t33 = (v3195 ^ v3173)
   t34 = (v3206 * v3162)
   t35 = (v3213 ^ v3202)
   t36 = (v3226 ^ v3217)
   t37 = concat(0x0, ((v3240 == 0) ? 0x1 : 0x0))
   t38 = (v3279 ^ v3266)
   t39 = (v3281 * v3266)
   t40 = (v3292 >> 0x3c)
   t41 = (v3301 >> 0x20)
   t42 = (v3303 >> (zext<64>(extract<7:0>(v3294)) & 0x3f))
   t43 = (v3310 ^ v3288)
   t44 = (v3317 * v3266)
   t45 = (v3324 ^ v3224)
   t46 = (v3346 ^ v3339)
   t47 = concat(0x0, ((v3360 == 0) ? 0x1 : 0x0))
   t48 = (v3388 ^ v3386)
   t49 = (v3390 * v3386)
   t50 = (v3401 >> 0x3c)
   t51 = (v3410 >> 0x20)
   t52 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t53 = (v3419 ^ v3397)
   t54 = (v3426 * v3386)
   t55 = (v3433 ^ v3224)
   t56 = concat(0x0, ((v3466 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v3466 == 0) ? 0x1 : 0x0))
   t58 = (v3788 ^ v3786)
   t59 = (v3790 * v3786)
   t60 = (v3801 >> 0x3c)
   t61 = (v3810 >> 0x20)
   t62 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t63 = (v3819 ^ v3797)
   t64 = (v3835 ^ v3833)
   t65 = (v3837 * v3833)
   t66 = (v3848 >> 0x3c)
   t67 = (v3857 >> 0x20)
   t68 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t69 = (v3826 * v3786)
   t70 = (v3866 ^ v3844)
   t71 = (v3877 * v3833)
   t72 = (v3884 ^ v3873)
   t73 = concat(extract<63:8>(v3908), ((v3923 == 1) ? 0x1 : 0x0))
   t74 = (v3944 ^ v3931)
   t75 = (v3946 * v3931)
   t76 = (v3957 >> 0x3c)
   t77 = (v3966 >> 0x20)
   t78 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t79 = (v3975 ^ v3953)
   t80 = (v3982 * v3931)
   t81 = (v3989 ^ v3873)
   t82 = concat(0x0, ((v4008 == 1) ? 0x1 : 0x0))
   t83 = (v3784 ^ v4016)
   t84 = (v4018 * v4016)
   t85 = (v4029 >> 0x3c)
   t86 = (v4038 >> 0x20)
   t87 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t88 = (v4047 ^ v4025)
   t89 = (v4054 * v4016)
   t90 = (v4061 ^ v3873)
   t91 = (v3016 + v2937)
   t92 = concat(extract<63:8>(v4065), ((v4080 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4305)
   t94 = concat(extract<63:8>(v4306), (((v4080 == 1) ? 0x1 : 0x0) & ((v4008 == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v4306), ((((v4080 == 1) ? 0x1 : 0x0) & ((v4008 == 1) ? 0x1 : 0x0)) & ((v3923 == 1) ? 0x1 : 0x0)))
   t96 = zext<?>(v4323)
   t97 = zext<?>(v4326)
   t98 = (v4327 | v3253)
   t99 = (v4341 | v4334)
  t100 = (v4355 | v3373)
  t101 = (v4357 | v4348)
  t102 = (v4371 * v4364)
  t103 = (v4364 * v4377)
  t104 = extract<127:64>((zext<?>(v4364) * 0x72f403f38db4eae0))
  t105 = (v4380 + v4373)
  t106 = (v4379 + v4392)
  t107 = ((v4415 + v4384) + zext<?>(v4396))
  t108 = (v5030 | v3235)
  t109 = concat(extract<63:8>(v5032), ((v5037 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (0x1 & ((v5037 == 1) ? 0x1 : 0x0)))
  t111 = zext<?>(v5049)
  t112 = zext<?>(v5054)
  t113 = (v5075 ^ v5073)
  t114 = (v5077 * v5073)
  t115 = (v5088 >> 0x3c)
  t116 = (v5097 >> 0x20)
  t117 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
  t118 = (v5106 ^ v5084)
  t119 = (v5113 * v5073)
  t120 = (v5120 ^ v3224)
  t121 = (v5150 - v5142)
  t122 = (v5160 + v5152)
  t123 = (v5162 * v5055)
  t124 = (v5170 + v5142)
  t125 = (v5260 - v5174)
  t126 = (v5274 - v5174)
  t127 = (v5276 - v5270)
  t128 = (v5292 + v5284)
  t129 = concat(extract<63:8>(v5284), ((v4008 == 1) ? 0x1 : 0x0))
  t130 = concat(extract<63:8>(v5284), (((v4008 == 1) ? 0x1 : 0x0) & ((v3923 == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v5284), ((((v4008 == 1) ? 0x1 : 0x0) & ((v3923 == 1) ? 0x1 : 0x0)) & ((v4080 == 1) ? 0x1 : 0x0)))
  t132 = zext<?>(v5319)
  t133 = zext<?>(v5324)
  t134 = (v5347 ^ v5343)
  t135 = (v5349 * v5343)
  t136 = (v5360 >> 0x3c)
  t137 = (v5369 >> 0x20)
  t138 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
  t139 = (v5378 ^ v5356)
  t140 = (v5385 * v5343)
  t141 = (v5392 ^ v3873)
  t142 = (v5409 + v5174)
  t143 = (v5396 - v5174)
  t144 = (v5419 - v5270)
  t145 = (v5443 - v5411)
  t146 = (v5435 - v5455)
  t147 = (v5480 + v5472)
  t148 = (v5411 + v4086)
  t149 = (v5490 + v5455)
  t150 = (v5506 + v5498)
  t151 = (v5482 * v5332)
  t152 = (v5508 + v5527)
  t153 = (v5550 | v3253)
  t154 = (v5552 | v3373)
  t155 = (v5332 | v5459)
  t156 = (v5586 | v5566)
  t157 = (v5559 | v5593)
  t158 = (v5607 * v5600)
  t159 = (v5613 + v5609)
  t160 = (v5625 - v5623)
  t161 = (v5615 * v5648)
  t162 = (v5648 - v5623)
  t163 = (v5623 + v5644)
  t164 = (v5665 - v5644)
  t165 = (v5681 * v5566)
  t166 = (v5700 + v5673)
  t167 = -(v5712)
  t168 = (v5716 * v5566)
  t169 = (v5724 + v5712)
  t170 = (v5791 - v4192)
  t171 = zext<?>(v5818)
  t172 = zext<?>(v5821)
  t173 = zext<?>(v5829)
  t174 = zext<?>(v5840)
  t175 = zext<?>(v5845)
  t176 = zext<?>(v5853)
  t177 = zext<?>(v5862)
  t178 = zext<?>(v5871)
  t179 = zext<?>(v5880)
  t180 = (v5888 >> 0x1b)
  t181 = (v5897 >> 0x1a)
  t182 = zext<?>(v5906)
  t183 = concat(0x0, ((v5923 == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((~(v5940) & ~(v5944)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v5948)
  t186 = zext<?>(v5959)
  t187 = zext<?>(v5964)
  t188 = zext<?>(v5972)
  t189 = zext<?>(v5981)
  t190 = zext<?>(v5990)
  t191 = (v5982 << 0x1b)
  t192 = (v5881 | v5998)
  t193 = (v6012 >> 0x36)
  t194 = (v5816 >> 0x35)
  t195 = zext<?>(v6028)
  t196 = concat(0x0, ((v6045 == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, ((v6065 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6069)
  t199 = zext<?>(v6077)
  t200 = zext<?>(v6085)
  t201 = zext<?>(v6094)
  t202 = concat(0x0, ((v6115 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6119)
  t204 = concat(0x0, (((~(v6136) & ~(v6140)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6220)
  t206 = zext<?>(v6228)
  t207 = zext<?>(v6236)
  t208 = zext<?>(v6245)
  t209 = (v6254 & v6005)
  t210 = zext<?>(v6263)
  t211 = (v6264 << 0x36)
  t212 = (v6256 - v6279)
  t213 = (v6281 + v6272)
  t214 = (v6279 + v6297)
  t215 = (v6289 - v6297)
  t216 = (v6307 * v5566)
  t217 = (v6315 + v6299)
  t218 = (v6348 + v5124)
  t219 = (v6356 * v6372)
  t220 = (v6364 - v6374)
  t221 = (v6386 + v6378)
  t222 = (v6402 + v6374)
  t223 = (v6424 + v6416)
  t224 = (v6491 * v6372)
  t225 = (v6481 - v6499)
  t226 = (v6503 + v6511)
  t227 = (v6503 - v6515)
  t228 = (v6527 + v6519)
  t229 = (v6549 + v6541)
  t230 = (v6541 - v6559)
  t231 = (v6563 + v6511)
  t232 = (v6571 * v5332)
  t233 = (v6591 + v6499)
  t234 = (v6599 + v6515)
  t235 = (v6615 + v6559)
  t236 = (v6623 + v6579)
  t237 = (v6639 + v6631)
  t238 = (v6641 + v6144)
  t239 = (v6799 * v6797)
  t240 = (v6805 >> 0x20)
  t241 = (v6814 >> 0x3c)
  t242 = (v6807 >> (zext<64>(extract<7:0>(v6816)) & 0x3f))
  t243 = (v6823 ^ v6801)
  t244 = (v6830 * v6797)
  t245 = (v6837 ^ v6741)
  t246 = concat(extract<63:8>(v6735), 0x0)
  t247 = (v6852 * v6841)
  t248 = (v6858 ^ v6741)
  t249 = (v6860 ^ v6854)
  t250 = (v6874 * v6841)
  t251 = (v6880 - v6876)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<31:0>(v2792)
  t337 = (v2796 & 0xffffff)
  t338 = extract<31:0>((0x10 + v2792))
  t339 = (v2807 & 0xffffff)
  t340 = extract<63:56>(v2792)
  t341 = extract<55:48>(v2792)
  t342 = extract<47:40>(v2792)
  t343 = extract<39:32>(v2792)
  t344 = extract<31:24>(v2792)
  t345 = extract<23:16>(v2792)
  t346 = extract<15:8>(v2792)
  t347 = extract<31:0>(v2833)
  t348 = (v2840 & 0xffffff)
  t349 = (v2810 - v2799)
  t350 = (extract<31:0>(v2833) + zext<?>(v2853))
  t351 = (0xffffff & v2859)
  t352 = (v2868 - v2843)
  t353 = (extract<15:0>(v2892) + zext<?>(v2901))
  t354 = zext<?>(v2917)
  t355 = extract<63:56>(v3068)
  t356 = extract<55:48>(v3068)
  t357 = extract<47:40>(v3068)
  t358 = extract<39:32>(v3068)
  t359 = extract<31:24>(v3068)
  t360 = extract<23:16>(v3068)
  t361 = extract<15:8>(v3068)
  t362 = extract<63:56>(v3235)
  t363 = extract<55:48>(v3235)
  t364 = extract<47:40>(v3235)
  t365 = extract<39:32>(v3235)
  t366 = extract<31:24>(v3235)
  t367 = extract<23:16>(v3235)
  t368 = extract<15:8>(v3235)
  t369 = extract<63:56>(v2915)
  t370 = extract<55:48>(v2915)
  t371 = extract<47:40>(v2915)
  t372 = extract<39:32>(v2915)
  t373 = extract<31:24>(v2915)
  t374 = extract<23:16>(v2915)
  t375 = extract<15:8>(v2915)
  t376 = extract<63:56>(v3224)
  t377 = extract<55:48>(v3224)
  t378 = extract<47:40>(v3224)
  t379 = extract<39:32>(v3224)
  t380 = extract<31:24>(v3224)
  t381 = extract<23:16>(v3224)
  t382 = extract<15:8>(v3224)
  t383 = extract<63:56>(v3355)
  t384 = extract<55:48>(v3355)
  t385 = extract<47:40>(v3355)
  t386 = extract<39:32>(v3355)
  t387 = extract<31:24>(v3355)
  t388 = extract<23:16>(v3355)
  t389 = extract<15:8>(v3355)
  t390 = (v3437 - v3444)
  t391 = (v3908 - v3915)
  t392 = ((v3923 == 1) ? 0x1 : 0x0)
  t393 = extract<63:56>(v3784)
  t394 = extract<55:48>(v3784)
  t395 = extract<47:40>(v3784)
  t396 = extract<39:32>(v3784)
  t397 = extract<31:24>(v3784)
  t398 = extract<23:16>(v3784)
  t399 = extract<15:8>(v3784)
  t400 = (v3993 - v4000)
  t401 = ((v4008 == 1) ? 0x1 : 0x0)
  t402 = (v4065 - v4072)
  t403 = extract<63:56>(v4099)
  t404 = extract<55:48>(v4099)
  t405 = extract<47:40>(v4099)
  t406 = extract<39:32>(v4099)
  t407 = extract<31:24>(v4099)
  t408 = extract<23:16>(v4099)
  t409 = extract<15:8>(v4099)
  t410 = extract<63:56>(v4140)
  t411 = extract<55:48>(v4140)
  t412 = extract<47:40>(v4140)
  t413 = extract<39:32>(v4140)
  t414 = extract<31:24>(v4140)
  t415 = extract<23:16>(v4140)
  t416 = extract<15:8>(v4140)
  t417 = extract<63:56>(v4153)
  t418 = extract<55:48>(v4153)
  t419 = extract<47:40>(v4153)
  t420 = extract<39:32>(v4153)
  t421 = extract<31:24>(v4153)
  t422 = extract<23:16>(v4153)
  t423 = extract<15:8>(v4153)
  t424 = extract<63:56>(v4166)
  t425 = extract<55:48>(v4166)
  t426 = extract<47:40>(v4166)
  t427 = extract<39:32>(v4166)
  t428 = extract<31:24>(v4166)
  t429 = extract<23:16>(v4166)
  t430 = extract<15:8>(v4166)
  t431 = extract<63:56>(v4192)
  t432 = extract<55:48>(v4192)
  t433 = extract<47:40>(v4192)
  t434 = extract<39:32>(v4192)
  t435 = extract<31:24>(v4192)
  t436 = extract<23:16>(v4192)
  t437 = extract<15:8>(v4192)
  t438 = ((v4080 == 1) ? 0x1 : 0x0)
  t439 = extract<31:0>(v4250)
  t440 = ((((v4080 == 1) ? 0x1 : 0x0) & ((v4008 == 1) ? 0x1 : 0x0)) & ((v3923 == 1) ? 0x1 : 0x0))
  t441 = zext<?>(v4322)
  t442 = (v4323 & 0x1)
  t443 = extract<63:56>(v4394)
  t444 = extract<55:48>(v4394)
  t445 = extract<47:40>(v4394)
  t446 = extract<39:32>(v4394)
  t447 = extract<31:24>(v4394)
  t448 = extract<23:16>(v4394)
  t449 = extract<15:8>(v4394)
  t450 = extract<63:56>(v4417)
  t451 = extract<55:48>(v4417)
  t452 = extract<47:40>(v4417)
  t453 = extract<39:32>(v4417)
  t454 = extract<31:24>(v4417)
  t455 = extract<23:16>(v4417)
  t456 = extract<15:8>(v4417)
  t457 = (0x1 & ((v5037 == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v5048)
  t459 = (extract<31:0>(v5052) & v5049)
  t460 = extract<63:56>(v5055)
  t461 = extract<55:48>(v5055)
  t462 = extract<47:40>(v5055)
  t463 = extract<39:32>(v5055)
  t464 = extract<31:24>(v5054)
  t465 = extract<23:16>(v5054)
  t466 = extract<15:8>(v5054)
  t467 = extract<63:56>(v5124)
  t468 = extract<55:48>(v5124)
  t469 = extract<47:40>(v5124)
  t470 = extract<39:32>(v5124)
  t471 = extract<31:24>(v5124)
  t472 = extract<23:16>(v5124)
  t473 = extract<15:8>(v5124)
  t474 = ((((v4008 == 1) ? 0x1 : 0x0) & ((v3923 == 1) ? 0x1 : 0x0)) & ((v4080 == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v5318)
  t476 = (v5319 & 0x1)
  t477 = extract<63:56>(v5332)
  t478 = extract<55:48>(v5332)
  t479 = extract<47:40>(v5332)
  t480 = extract<39:32>(v5332)
  t481 = extract<31:24>(v5324)
  t482 = extract<23:16>(v5324)
  t483 = extract<15:8>(v5324)
  t484 = extract<63:56>(v5531)
  t485 = extract<55:48>(v5531)
  t486 = extract<47:40>(v5531)
  t487 = extract<39:32>(v5531)
  t488 = extract<31:24>(v5531)
  t489 = extract<23:16>(v5531)
  t490 = extract<15:8>(v5531)
  t491 = extract<63:56>(v5650)
  t492 = extract<55:48>(v5650)
  t493 = extract<47:40>(v5650)
  t494 = extract<39:32>(v5650)
  t495 = extract<31:24>(v5650)
  t496 = extract<23:16>(v5650)
  t497 = extract<15:8>(v5650)
  t498 = extract<63:56>(v5566)
  t499 = extract<55:48>(v5566)
  t500 = extract<47:40>(v5566)
  t501 = extract<39:32>(v5566)
  t502 = extract<31:24>(v5566)
  t503 = extract<23:16>(v5566)
  t504 = extract<15:8>(v5566)
  t505 = extract<63:56>(v5728)
  t506 = extract<55:48>(v5728)
  t507 = extract<47:40>(v5728)
  t508 = extract<39:32>(v5728)
  t509 = extract<31:24>(v5728)
  t510 = extract<23:16>(v5728)
  t511 = extract<15:8>(v5728)
  t512 = extract<63:56>(v5801)
  t513 = extract<55:48>(v5801)
  t514 = extract<47:40>(v5801)
  t515 = extract<39:32>(v5801)
  t516 = extract<31:24>(v5801)
  t517 = extract<23:16>(v5801)
  t518 = extract<15:8>(v5801)
  t519 = extract<31:0>(v5816)
  t520 = (v5818 & 0xd559e8)
  t521 = (v5821 + v5821)
  t522 = extract<31:0>((v5345 + v5838))
  t523 = (v5840 & 0x7ffffff)
  t524 = -(v5829)
  t525 = (extract<31:0>(v5345) + v5853)
  t526 = (v5862 + 0x4d559e8)
  t527 = (v5871 & 0x7ffffff)
  t528 = (extract<31:0>(v5899) & 0x297b2dd)
  t529 = (v5845 - 0x4d559e8)
  t530 = (v5880 - v5845)
  t531 = (extract<31:0>(v5890) + extract<31:0>(v5929))
  t532 = extract<31:0>((v5949 + v5957))
  t533 = (v5959 & 0x7ffffff)
  t534 = (v5959 - v5906)
  t535 = (v5972 - extract<31:0>(v5946))
  t536 = (0x7ffffff & v5981)
  t537 = (extract<31:0>(v6021) & 0x306)
  t538 = (v5964 - 0x14bd96e)
  t539 = (v5948 & 0x7ffffff)
  t540 = (extract<31:0>(v6067) & extract<31:0>(v5929))
  t541 = (v6069 | extract<31:0>(v6051))
  t542 = (v5906 + extract<31:0>(v5946))
  t543 = -(v6085)
  t544 = (v6094 & 0x7ffffff)
  t545 = (extract<31:0>(v6117) & extract<31:0>(v5946))
  t546 = (v5990 - v5964)
  t547 = extract<63:56>(v6144)
  t548 = extract<55:48>(v6144)
  t549 = extract<47:40>(v6144)
  t550 = extract<39:32>(v6144)
  t551 = extract<31:24>(v6144)
  t552 = extract<23:16>(v6144)
  t553 = extract<15:8>(v6144)
  t554 = extract<63:56>(v5704)
  t555 = extract<55:48>(v5704)
  t556 = extract<47:40>(v5704)
  t557 = extract<39:32>(v5704)
  t558 = extract<31:24>(v5704)
  t559 = extract<23:16>(v5704)
  t560 = extract<15:8>(v5704)
  t561 = extract<63:56>(v6168)
  t562 = extract<55:48>(v6168)
  t563 = extract<47:40>(v6168)
  t564 = extract<39:32>(v6168)
  t565 = extract<31:24>(v6168)
  t566 = extract<23:16>(v6168)
  t567 = extract<15:8>(v6168)
  t568 = extract<63:56>(v6181)
  t569 = extract<55:48>(v6181)
  t570 = extract<47:40>(v6181)
  t571 = extract<39:32>(v6181)
  t572 = extract<31:24>(v6181)
  t573 = extract<23:16>(v6181)
  t574 = extract<15:8>(v6181)
  t575 = (extract<31:0>(v6205) | v6119)
  t576 = (v6220 | v6028)
  t577 = (v6077 + extract<31:0>(v6014))
  t578 = (v6236 - v6228)
  t579 = (v6245 + 0x183)
  t580 = extract<63:56>(v6319)
  t581 = extract<55:48>(v6319)
  t582 = extract<47:40>(v6319)
  t583 = extract<39:32>(v6319)
  t584 = extract<31:24>(v6319)
  t585 = extract<23:16>(v6319)
  t586 = extract<15:8>(v6319)
  t587 = extract<63:56>(v6434)
  t588 = extract<55:48>(v6434)
  t589 = extract<47:40>(v6434)
  t590 = extract<39:32>(v6434)
  t591 = extract<31:24>(v6434)
  t592 = extract<23:16>(v6434)
  t593 = extract<15:8>(v6434)
  t594 = extract<63:56>(v6705)
  t595 = extract<55:48>(v6705)
  t596 = extract<47:40>(v6705)
  t597 = extract<39:32>(v6705)
  t598 = extract<31:24>(v6705)
  t599 = extract<23:16>(v6705)
  t600 = extract<15:8>(v6705)
  t601 = extract<63:56>(v6735)
  t602 = extract<55:48>(v6735)
  t603 = extract<47:40>(v6735)
  t604 = extract<39:32>(v6735)
  t605 = extract<31:24>(v6735)
  t606 = extract<23:16>(v6735)
  t607 = extract<15:8>(v6735)
  t608 = extract<7:0>(v6876)
  t609 = (0x2 * extract<7:0>(v6876))
  t610 = (0x3 * extract<7:0>(v6876))
  t611 = (0x4 * extract<7:0>(v6876))
  t612 = (0x5 * extract<7:0>(v6876))
  t613 = (0x6 * extract<7:0>(v6876))
  t614 = (0x7 * extract<7:0>(v6876))
  t615 = (0x8 * extract<7:0>(v6876))
  t616 = (0x9 * extract<7:0>(v6876))
  t617 = (0xa * extract<7:0>(v6876))
  t618 = (0xb * extract<7:0>(v6876))
  t619 = (0xc * extract<7:0>(v6876))
  t620 = (0xd * extract<7:0>(v6876))
  t621 = (0xe * extract<7:0>(v6876))
  t622 = (0xf * extract<7:0>(v6876))
  t623 = (0x10 * extract<7:0>(v6876))
  t624 = (0x11 * extract<7:0>(v6876))
  t625 = (0x12 * extract<7:0>(v6876))
  t626 = (0x13 * extract<7:0>(v6876))
  t627 = (0x14 * extract<7:0>(v6876))
  t628 = (0x15 * extract<7:0>(v6876))
  t629 = (0x16 * extract<7:0>(v6876))
  t630 = (0x17 * extract<7:0>(v6876))
  t631 = (0x18 * extract<7:0>(v6876))
  t632 = (0x19 * extract<7:0>(v6876))
  t633 = (0x1a * extract<7:0>(v6876))
  t634 = (0x1b * extract<7:0>(v6876))
  t635 = (0x1c * extract<7:0>(v6876))
  t636 = (0x1d * extract<7:0>(v6876))
  t637 = (0x1e * extract<7:0>(v6876))
  t638 = (0x1f * extract<7:0>(v6876))
  t639 = (0x20 * extract<7:0>(v6876))
  t640 = (0x21 * extract<7:0>(v6876))
  t641 = (0x22 * extract<7:0>(v6876))
  t642 = (0x23 * extract<7:0>(v6876))
  t643 = (0x24 * extract<7:0>(v6876))
  t644 = (0x25 * extract<7:0>(v6876))
  t645 = (0x26 * extract<7:0>(v6876))
  t646 = (0x27 * extract<7:0>(v6876))
  t647 = (0x28 * extract<7:0>(v6876))
  t648 = (0x29 * extract<7:0>(v6876))
  t649 = (0x2a * extract<7:0>(v6876))
  t650 = (0x2b * extract<7:0>(v6876))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142793c33: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a3fa7b: mov rbp, rsp
    rbp = v2770;

    // 0x140a3fa85: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140a3fa92: mov edx, edi
    rdx = t1;

    // 0x140a3fa94: and edx, ecx
    rdx = t2;

    // 0x140a3fa96: lea eax, [rdi + 0x10]
    rax = t3;

    // 0x140a3fa99: and eax, ecx
    rax = t4;

    // 0x140a3fa9b: mov rsi, rdi
    rsi = v2792;

    // 0x140a3fa9e: mov r8, rdi
    r8 = v2792;

    // 0x140a3faa8: shr rsi, 0x18
    rsi = t5;

    // 0x140a3faac: mov edi, esi
    rdi = t6;

    // 0x140a3faae: and edi, ecx
    rdi = t7;

    // 0x140a3fab2: adc esi, 0
    rsi = t8;

    // 0x140a3fab5: and ecx, esi
    rcx = t9;

    // 0x140a3fab7: shl rsi, 0x18
    rsi = t10;

    // 0x140a3fabb: or rax, rsi
    rax = t11;

    // 0x140a3fabe: mov rdx, r8
    rdx = v2820;

    // 0x140a3fac1: shr rdx, 0x30
    rdx = t12;

    // 0x140a3fac7: adc dx, 0
    rdx = t13;

    // 0x140a3facb: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140a3fad3: movzx ecx, dx
    rcx = t14;

    // 0x140a3fad6: shl rcx, 0x30
    rcx = t15;

    // 0x140a3fae4: and rdx, rax
    rdx = t16;

    // 0x140a3fae7: or rdx, rcx
    rdx = t17;

    // 0x140a3faea: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140a3fb1e: mov r10, r9
    r10 = v2915;

    // 0x140a3fb21: sub r10, rdx
    r10 = t18;

    // 0x140a3fb24: imul r10, rcx
    r10 = v3008;

    // 0x140a3fb48: sub rax, rdx
    rax = t19;

    // 0x140a3fb4b: sub rax, r10
    rax = t20;

    // 0x140a3fb4e: imul rax, rcx
    rax = v3060;

    // 0x140a3fb56: mov r13, rcx
    r13 = v3048;

    // 0x140a3fb7c: mov rdi, r9
    rdi = v2915;

    // 0x140a3fb7f: xor rdi, rsi
    rdi = t21;

    // 0x140a3fb82: imul rdi, rsi
    rdi = t22;

    // 0x140a3fb86: mov rcx, rdi
    rcx = v3126;

    // 0x140a3fb89: shr rcx, 0x3c
    rcx = t23;

    // 0x140a3fb8d: mov rax, rdi
    rax = v3126;

    // 0x140a3fb90: shr rax, 0x20
    rax = t24;

    // 0x140a3fb94: shr rax, cl
    rax = t25;

    // 0x140a3fb97: xor rax, rdi
    rax = t26;

    // 0x140a3fba4: mov r8, r9
    r8 = v2915;

    // 0x140a3fba7: xor r8, rdi
    r8 = t27;

    // 0x140a3fbaa: imul r8, rdi
    r8 = t28;

    // 0x140a3fbae: mov rcx, r8
    rcx = v3173;

    // 0x140a3fbb1: shr rcx, 0x3c
    rcx = t29;

    // 0x140a3fbb5: mov r11, r8
    r11 = v3173;

    // 0x140a3fbb8: shr r11, 0x20
    r11 = t30;

    // 0x140a3fbbc: shr r11, cl
    r11 = t31;

    // 0x140a3fbbf: imul rax, rsi
    rax = t32;

    // 0x140a3fbc3: xor r11, r8
    r11 = t33;

    // 0x140a3fbc6: imul r11, rdi
    r11 = t34;

    // 0x140a3fbca: xor r11, rax
    r11 = t35;

    // 0x140a3fbcd: mov rbx, rax
    rbx = v3202;

    // 0x140a3fbdc: xor rax, r11
    rax = t36;

    // 0x140a3fbe3: setne cl
    rcx = t37;

    // 0x140a3fbf8: mov rdi, r9
    rdi = v2915;

    // 0x140a3fbfb: xor rdi, rsi
    rdi = t38;

    // 0x140a3fbfe: imul rdi, rsi
    rdi = t39;

    // 0x140a3fc02: mov rcx, rdi
    rcx = v3288;

    // 0x140a3fc05: shr rcx, 0x3c
    rcx = t40;

    // 0x140a3fc09: mov r8, rdi
    r8 = v3288;

    // 0x140a3fc0c: shr r8, 0x20
    r8 = t41;

    // 0x140a3fc10: shr r8, cl
    r8 = t42;

    // 0x140a3fc13: xor r8, rdi
    r8 = t43;

    // 0x140a3fc16: imul r8, rsi
    r8 = t44;

    // 0x140a3fc1e: xor r8, rbx
    r8 = t45;

    // 0x140a3fc2d: xor rax, r8
    rax = t46;

    // 0x140a3fc34: setne cl
    rcx = t47;

    // 0x140a3fc45: mov rdi, r9
    rdi = v2915;

    // 0x140a3fc48: xor rdi, rsi
    rdi = t48;

    // 0x140a3fc4b: imul rdi, rsi
    rdi = t49;

    // 0x140a3fc4f: mov rcx, rdi
    rcx = v3397;

    // 0x140a3fc52: shr rcx, 0x3c
    rcx = t50;

    // 0x140a3fc56: mov r8, rdi
    r8 = v3397;

    // 0x140a3fc59: shr r8, 0x20
    r8 = t51;

    // 0x140a3fc5d: shr r8, cl
    r8 = t52;

    // 0x140a3fc60: xor r8, rdi
    r8 = t53;

    // 0x140a3fc63: imul r8, rsi
    r8 = t54;

    // 0x140a3fc67: xor r8, rbx
    r8 = t55;

    // 0x140a3fc7b: sete al
    rax = t56;

    // 0x140a3fc82: setne dil
    rdi = t57;

    // 0x140a3fc9c: mov r8, r11
    r8 = v3494;

    // 0x140a3fca6: mov rcx, r8
    rcx = v3507;

    // 0x140a3fcad: mov rax, r8
    rax = v3507;

    // 0x140a3fcc8: mov r8, r11
    r8 = v3494;

    // 0x140a3fcd2: mov rcx, r8
    rcx = v3558;

    // 0x140a3fcd9: mov r15, r8
    r15 = v3558;

    // 0x140a3fd04: mov r9, r12
    r9 = v2673;

    // 0x140a3fd07: mov r12, r11
    r12 = v3494;

    // 0x140a3fd11: mov rcx, r12
    rcx = v3627;

    // 0x140a3fd18: mov r8, r12
    r8 = v3627;

    // 0x140a3fd3d: mov rsi, r11
    rsi = v3494;

    // 0x140a3fd47: mov rcx, rsi
    rcx = v3696;

    // 0x140a3fd4e: mov r12, rsi
    r12 = v3696;

    // 0x140a3fd88: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140a3fd99: mov rsi, rax
    rsi = v3784;

    // 0x140a3fd9c: xor rsi, r8
    rsi = t58;

    // 0x140a3fd9f: imul rsi, r8
    rsi = t59;

    // 0x140a3fda3: mov rcx, rsi
    rcx = v3797;

    // 0x140a3fda6: shr rcx, 0x3c
    rcx = t60;

    // 0x140a3fdaa: mov r14, rsi
    r14 = v3797;

    // 0x140a3fdad: shr r14, 0x20
    r14 = t61;

    // 0x140a3fdb1: shr r14, cl
    r14 = t62;

    // 0x140a3fdb4: xor r14, rsi
    r14 = t63;

    // 0x140a3fdc1: mov r15, rax
    r15 = v3784;

    // 0x140a3fdc4: xor r15, rsi
    r15 = t64;

    // 0x140a3fdc7: imul r15, rsi
    r15 = t65;

    // 0x140a3fdcb: mov rcx, r15
    rcx = v3844;

    // 0x140a3fdce: shr rcx, 0x3c
    rcx = t66;

    // 0x140a3fdd2: mov r12, r15
    r12 = v3844;

    // 0x140a3fdd5: shr r12, 0x20
    r12 = t67;

    // 0x140a3fdd9: shr r12, cl
    r12 = t68;

    // 0x140a3fddc: imul r14, r8
    r14 = t69;

    // 0x140a3fde0: xor r12, r15
    r12 = t70;

    // 0x140a3fde3: imul r12, rsi
    r12 = t71;

    // 0x140a3fde7: mov rbx, r13
    rbx = v3083;

    // 0x140a3fdf0: xor r12, r14
    r12 = t72;

    // 0x140a3fe00: sete r12b
    r12 = t73;

    // 0x140a3fe19: mov r8, rax
    r8 = v3784;

    // 0x140a3fe1c: xor r8, rsi
    r8 = t74;

    // 0x140a3fe1f: imul r8, rsi
    r8 = t75;

    // 0x140a3fe23: mov rcx, r8
    rcx = v3953;

    // 0x140a3fe26: shr rcx, 0x3c
    rcx = t76;

    // 0x140a3fe2a: mov r15, r8
    r15 = v3953;

    // 0x140a3fe2d: shr r15, 0x20
    r15 = t77;

    // 0x140a3fe31: shr r15, cl
    r15 = t78;

    // 0x140a3fe34: xor r15, r8
    r15 = t79;

    // 0x140a3fe37: imul r15, rsi
    r15 = t80;

    // 0x140a3fe3b: xor r15, r14
    r15 = t81;

    // 0x140a3fe4b: sete dil
    rdi = t82;

    // 0x140a3fe5d: xor rax, rsi
    rax = t83;

    // 0x140a3fe60: imul rax, rsi
    rax = t84;

    // 0x140a3fe64: mov rcx, rax
    rcx = v4025;

    // 0x140a3fe67: shr rcx, 0x3c
    rcx = t85;

    // 0x140a3fe6b: mov r15, rax
    r15 = v4025;

    // 0x140a3fe6e: shr r15, 0x20
    r15 = t86;

    // 0x140a3fe72: shr r15, cl
    r15 = t87;

    // 0x140a3fe75: xor r15, rax
    r15 = t88;

    // 0x140a3fe78: imul r15, rsi
    r15 = t89;

    // 0x140a3fe7c: xor r15, r14
    r15 = t90;

    // 0x140a3fe8c: lea rdx, [r10 + rdx]
    rdx = t91;

    // 0x140a3fe98: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x140a3fea2: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x140a3fead: mov rcx, qword ptr [r9 + 0xa8]
    rcx = v2315;

    // 0x140a3feb4: mov r8, qword ptr [r9 + 0xc0]
    r8 = v2390;

    // 0x140a3fecd: mov rax, qword ptr [r9 + 0xf8]
    rax = v2053;

    // 0x140a3fedb: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x140a3fee9: mov rax, qword ptr [r9 + 0x120]
    rax = v2057;

    // 0x140a3ff02: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x140a3ff1f: mov rax, qword ptr [rbp - 0x10]
    rax = v3068;

    // 0x140a3ff27: sete r15b
    r15 = t92;

    // 0x140a3ff2f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2944;

    // 0x140a3ff39: mov r10, rbx
    r10 = v3888;

    // 0x140a3ff46: or rax, qword ptr [rbp - 0x30]
    rax = v4273;

    // 0x140a3ff4d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3102;

    // 0x140a3ff59: mov eax, r15d
    rax = t93;

    // 0x140a3ff5c: and al, dil
    rax = t94;

    // 0x140a3ff5f: and al, r12b
    rax = t95;

    // 0x140a3ff62: movzx esi, al
    rsi = t96;

    // 0x140a3ff65: and esi, ebx
    rsi = t97;

    // 0x140a3ff67: or rdx, qword ptr [rbp - 0x60]
    rdx = v4298;

    // 0x140a3ff6b: or rsi, qword ptr [rbp - 0x28]
    rsi = t98;

    // 0x140a3ff6f: or rsi, rdx
    rsi = t99;

    // 0x140a3ff72: mov rax, qword ptr [rbp - 0x88]
    rax = v3481;

    // 0x140a3ff79: or rax, qword ptr [rbp - 0x20]
    rax = t100;

    // 0x140a3ff7d: or rax, rsi
    rax = t101;

    // 0x140a3ff8a: imul rsi, rax
    rsi = t102;

    // 0x140a3ff98: mul rdx
    rax = t103;
    rdx = t104;

    // 0x140a3ff9b: add rdx, rsi
    rdx = t105;

    // 0x140a3ffa8: add rax, rsi
    rax = t106;

    // 0x140a3ffab: mov rdi, rax
    rdi = v4394;

    // 0x140a3ffbf: adc rax, rdx
    rax = t107;

    // 0x140a40000: imul rdx, r10
    rdx = v4465;

    // 0x140a4005f: mov rsi, r11
    rsi = v3494;

    // 0x140a40069: mov rcx, rsi
    rcx = v4596;

    // 0x140a40070: mov r8, rsi
    r8 = v4596;

    // 0x140a4007a: imul rdx, rbx
    rdx = v4559;

    // 0x140a40092: mov rsi, r11
    rsi = v3494;

    // 0x140a4009c: mov rcx, rsi
    rcx = v4659;

    // 0x140a400a3: mov rax, rsi
    rax = v4659;

    // 0x140a400c1: mov r9, r11
    r9 = v3494;

    // 0x140a400cb: mov rcx, r9
    rcx = v4717;

    // 0x140a400d2: mov r12, r9
    r12 = v4717;

    // 0x140a400d9: shr r12, cl
    r12 = v4732;

    // 0x140a400fd: mov r8, r11
    r8 = v3494;

    // 0x140a40107: mov rcx, r8
    rcx = v4785;

    // 0x140a4010e: mov r9, r8
    r9 = v4785;

    // 0x140a4013c: mov r8, qword ptr [rbp - 0x58]
    r8 = v4216;

    // 0x140a40148: imul r10, rbx
    r10 = v4523;

    // 0x140a40160: mov r9, r11
    r9 = v3494;

    // 0x140a4016a: mov rcx, r9
    rcx = v4898;

    // 0x140a40171: mov r12, r9
    r12 = v4898;

    // 0x140a4017b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4494;

    // 0x140a401b0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2993;

    // 0x140a401c7: sub rax, rdx
    rax = v5016;

    // 0x140a401ca: imul rax, rcx
    rax = v5018;

    // 0x140a401ce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3355;

    // 0x140a401d2: or rcx, qword ptr [rbp - 0x50]
    rcx = t108;

    // 0x140a401d6: sete cl
    rcx = t109;

    // 0x140a401d9: and sil, cl
    rsi = t110;

    // 0x140a401dc: movzx ecx, sil
    rcx = t111;

    // 0x140a401e0: mov r8, qword ptr [rbp - 0x68]
    r8 = v3468;

    // 0x140a401e4: and r8d, ecx
    r8 = t112;

    // 0x140a401f5: mov r9, qword ptr [rbp - 0x48]
    r9 = v2915;

    // 0x140a401f9: xor r9, rsi
    r9 = t113;

    // 0x140a401fc: imul r9, rsi
    r9 = t114;

    // 0x140a40200: mov rcx, r9
    rcx = v5084;

    // 0x140a40203: shr rcx, 0x3c
    rcx = t115;

    // 0x140a40207: mov rdi, r9
    rdi = v5084;

    // 0x140a4020a: shr rdi, 0x20
    rdi = t116;

    // 0x140a4020e: shr rdi, cl
    rdi = t117;

    // 0x140a40211: xor rdi, r9
    rdi = t118;

    // 0x140a40214: imul rdi, rsi
    rdi = t119;

    // 0x140a40218: xor rdi, qword ptr [rbp - 0x38]
    rdi = t120;

    // 0x140a40220: add rax, rdx
    rax = v5026;

    // 0x140a40223: mov rcx, rdi
    rcx = v5124;

    // 0x140a40226: sub rcx, rax
    rcx = t121;

    // 0x140a40233: add rdx, rcx
    rdx = t122;

    // 0x140a40236: imul rdx, r8
    rdx = t123;

    // 0x140a4023a: add rdx, rax
    rdx = t124;

    // 0x140a4024e: mov rcx, r11
    rcx = v5191;

    // 0x140a40255: mov r15, r11
    r15 = v5191;

    // 0x140a4026d: mov rax, qword ptr [rbp - 0x98]
    rax = v3888;

    // 0x140a40288: sub rax, rdx
    rax = t125;

    // 0x140a4028b: imul rax, rcx
    rax = v5262;

    // 0x140a4028f: mov rcx, r15
    rcx = v5231;

    // 0x140a40292: sub rcx, rdx
    rcx = t126;

    // 0x140a40295: sub rcx, rax
    rcx = t127;

    // 0x140a402a2: add rsi, rcx
    rsi = t128;

    // 0x140a402a5: mov cl, byte ptr [rbp - 2]
    rcx = t129;

    // 0x140a402a8: and cl, byte ptr [rbp - 1]
    rcx = t130;

    // 0x140a402ab: and cl, byte ptr [rbp - 3]
    rcx = t131;

    // 0x140a402ae: movzx ecx, cl
    rcx = t132;

    // 0x140a402b1: mov rdi, rbx
    rdi = v4289;

    // 0x140a402b4: and ecx, edi
    rcx = t133;

    // 0x140a402b6: mov rbx, rcx
    rbx = v5325;

    // 0x140a402c9: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3784;

    // 0x140a402d0: mov r10, r12
    r10 = v5345;

    // 0x140a402d3: xor r10, r9
    r10 = t134;

    // 0x140a402d6: imul r10, r9
    r10 = t135;

    // 0x140a402da: mov rcx, r10
    rcx = v5356;

    // 0x140a402dd: shr rcx, 0x3c
    rcx = t136;

    // 0x140a402e1: mov r11, r10
    r11 = v5356;

    // 0x140a402e4: shr r11, 0x20
    r11 = t137;

    // 0x140a402e8: shr r11, cl
    r11 = t138;

    // 0x140a402eb: xor r11, r10
    r11 = t139;

    // 0x140a402ee: imul r11, r9
    r11 = t140;

    // 0x140a402f2: xor r11, r14
    r11 = t141;

    // 0x140a402f5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3890;

    // 0x140a402fd: lea rcx, [rax + rsi]
    rcx = v5270;

    // 0x140a40301: add rcx, rdx
    rcx = t142;

    // 0x140a40304: sub r11, rdx
    r11 = t143;

    // 0x140a40307: sub r11, rax
    r11 = t144;

    // 0x140a4030a: sub r11, rsi
    r11 = v5427;

    // 0x140a40317: sub rax, rcx
    rax = t145;

    // 0x140a4031e: imul rax, rdx
    rax = v5445;

    // 0x140a40322: mov rsi, rdx
    rsi = v5453;

    // 0x140a40329: sub r11, rax
    r11 = t146;

    // 0x140a40336: add rdx, r11
    rdx = t147;

    // 0x140a40339: add rcx, qword ptr [rbp - 0x90]
    rcx = t148;

    // 0x140a40340: add rcx, rax
    rcx = t149;

    // 0x140a4034d: add rax, rcx
    rax = t150;

    // 0x140a40354: imul rdx, rbx
    rdx = t151;

    // 0x140a40358: add rax, rdx
    rax = t152;

    // 0x140a4035f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3481;

    // 0x140a40366: or rcx, qword ptr [rbp - 0x28]
    rcx = t153;

    // 0x140a4036a: or rcx, qword ptr [rbp - 0x20]
    rcx = t154;

    // 0x140a4036e: or rbx, rsi
    rbx = t155;

    // 0x140a40371: mov rax, qword ptr [rbp - 0x30]
    rax = v2963;

    // 0x140a40375: mov r8, qword ptr [rbp - 0x18]
    r8 = v5247;

    // 0x140a40379: or rax, r8
    rax = v5575;

    // 0x140a4037c: mov rdx, rdi
    rdx = v5403;

    // 0x140a4037f: or rax, rdi
    rax = v5577;

    // 0x140a40382: or rax, rbx
    rax = t156;

    // 0x140a40385: or rcx, rax
    rcx = t157;

    // 0x140a40392: imul rax, rcx
    rax = t158;

    // 0x140a403a0: add rdi, rax
    rdi = t159;

    // 0x140a403a3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4099;

    // 0x140a403aa: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4140;

    // 0x140a403b1: sub rsi, rax
    rsi = t160;

    // 0x140a403b4: mov rcx, rdx
    rcx = v5584;

    // 0x140a403b7: or rcx, r8
    rcx = v5575;

    // 0x140a403ba: imul rsi, rcx
    rsi = v5627;

    // 0x140a403be: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4153;

    // 0x140a403c5: imul rdi, r13
    rdi = t161;

    // 0x140a403cd: sub r13, rax
    r13 = t162;

    // 0x140a403d0: add rax, rsi
    rax = t163;

    // 0x140a403d3: sub r13, rsi
    r13 = t164;

    // 0x140a403da: imul r13, rbx
    r13 = t165;

    // 0x140a403de: add r13, rax
    r13 = t166;

    // 0x140a403e1: mov rax, qword ptr [rbp - 0x108]
    rax = v2792;

    // 0x140a403e8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4127;

    // 0x140a403ec: sub rdx, rax
    rdx = t167;

    // 0x140a403ef: imul rdx, rbx
    rdx = t168;

    // 0x140a403f3: add rdx, rax
    rdx = t169;

    // 0x140a403fa: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4179;

    // 0x140a40401: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4417;

    // 0x140a4040c: mov rax, qword ptr [rbp - 0xa0]
    rax = v4394;

    // 0x140a4041a: mov r14, rdx
    r14 = v5758;

    // 0x140a4041d: add r14, rsi
    r14 = v5751;

    // 0x140a40420: add r14, qword ptr [rbp - 0x58]
    r14 = v4852;

    // 0x140a40424: mov rax, qword ptr [rbp - 0x78]
    rax = v4166;

    // 0x140a40428: sub rax, qword ptr [rbp - 0x80]
    rax = t170;

    // 0x140a4042c: imul rax, rcx
    rax = v5793;

    // 0x140a40434: mov r10, r12
    r10 = v5345;

    // 0x140a40437: mov eax, r10d
    rax = t171;

    // 0x140a4043a: and eax, 0xd559e8
    rax = t172;

    // 0x140a4043f: add eax, eax
    rax = t173;

    // 0x140a40446: lea edx, [r12 + rsi]
    rdx = t174;

    // 0x140a4044f: and edx, ebx
    rdx = t175;

    // 0x140a40451: neg eax
    rax = t176;

    // 0x140a40453: add r12d, eax
    r12 = t177;

    // 0x140a40456: add r12d, 0x4d559e8
    r12 = t178;

    // 0x140a4045d: and r12d, ebx
    r12 = t179;

    // 0x140a40460: mov rcx, r10
    rcx = v5816;

    // 0x140a40463: shr rcx, 0x1b
    rcx = t180;

    // 0x140a40467: mov r11, r10
    r11 = v5816;

    // 0x140a4046a: shr r11, 0x1a
    r11 = t181;

    // 0x140a4046e: and r11d, 0x297b2dd
    r11 = t182;

    // 0x140a40479: setb dil
    rdi = t183;

    // 0x140a40482: seta sil
    rsi = t184;

    // 0x140a40486: add ecx, edi
    rcx = t185;

    // 0x140a4048e: lea r9d, [rcx + r8]
    r9 = t186;

    // 0x140a40492: mov edx, r9d
    rdx = t186;

    // 0x140a40495: and edx, ebx
    rdx = t187;

    // 0x140a40497: sub r9d, r11d
    r9 = t188;

    // 0x140a4049a: sub r9d, esi
    r9 = t189;

    // 0x140a4049d: and ebx, r9d
    rbx = t190;

    // 0x140a404a0: shl r9, 0x1b
    r9 = t191;

    // 0x140a404a4: or r12, r9
    r12 = t192;

    // 0x140a404a7: mov r9, r10
    r9 = v5816;

    // 0x140a404aa: shr r9, 0x36
    r9 = t193;

    // 0x140a404ae: shr r10, 0x35
    r10 = t194;

    // 0x140a404b2: and r10d, 0x306
    r10 = t195;

    // 0x140a404be: setb al
    rax = t196;

    // 0x140a404ca: sete r8b
    r8 = t197;

    // 0x140a404ce: and r8d, edi
    r8 = t198;

    // 0x140a404d1: or r8d, eax
    r8 = t199;

    // 0x140a404d4: add r11d, esi
    r11 = t200;

    // 0x140a404d7: neg r11d
    r11 = t201;

    // 0x140a404e3: sete al
    rax = t202;

    // 0x140a404e6: and eax, esi
    rax = t203;

    // 0x140a404ec: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3616;

    // 0x140a404f3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5531;

    // 0x140a404fe: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5650;

    // 0x140a40509: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5728;

    // 0x140a4051b: seta cl
    rcx = t204;

    // 0x140a4051e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5757;

    // 0x140a40529: or ecx, eax
    rcx = t205;

    // 0x140a4052b: or ecx, r10d
    rcx = t206;

    // 0x140a4052e: add r8d, r9d
    r8 = t207;

    // 0x140a40531: sub r8d, ecx
    r8 = t208;

    // 0x140a4053e: and rax, r12
    rax = t209;

    // 0x140a40541: add r8d, 0x183
    r8 = t210;

    // 0x140a40548: shl r8, 0x36
    r8 = t211;

    // 0x140a4054c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4192;

    // 0x140a40550: sub rax, rcx
    rax = t212;

    // 0x140a40553: add rax, r8
    rax = t213;

    // 0x140a40556: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5801;

    // 0x140a4055a: add rcx, rdx
    rcx = t214;

    // 0x140a4055d: sub rax, rdx
    rax = t215;

    // 0x140a40560: imul rax, qword ptr [rbp - 0x28]
    rax = t216;

    // 0x140a40565: add rax, rcx
    rax = t217;

    // 0x140a40579: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4998;

    // 0x140a40580: imul rax, rsi
    rax = v6338;

    // 0x140a40591: add rcx, qword ptr [rbp - 0x50]
    rcx = t218;

    // 0x140a40598: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5055;

    // 0x140a4059c: imul rcx, rdi
    rcx = t219;

    // 0x140a405a0: sub rax, rcx
    rax = t220;

    // 0x140a405ad: add rdx, rax
    rdx = t221;

    // 0x140a405ba: imul rax, rsi
    rax = v6396;

    // 0x140a405c5: mov r10, qword ptr [rbp - 0x60]
    r10 = v3890;

    // 0x140a405cd: add rax, rcx
    rax = t222;

    // 0x140a405da: add rcx, rax
    rcx = t223;

    // 0x140a405dd: add rcx, rdx
    rcx = v6426;

    // 0x140a405f1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4972;

    // 0x140a40611: add rdx, rcx
    rdx = v6467;

    // 0x140a40614: imul rdx, rsi
    rdx = v6469;

    // 0x140a40628: imul rsi, rdi
    rsi = t224;

    // 0x140a4062c: sub rcx, rsi
    rcx = t225;

    // 0x140a40639: lea rdi, [rcx + r8]
    rdi = t226;

    // 0x140a4063d: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6513;

    // 0x140a40642: sub rcx, rdi
    rcx = t227;

    // 0x140a4064f: add r9, rcx
    r9 = t228;

    // 0x140a40656: sub rcx, r9
    rcx = v6519;

    // 0x140a40663: add r10, rcx
    r10 = t229;

    // 0x140a40666: imul r10, qword ptr [rbp - 0x40]
    r10 = v6551;

    // 0x140a4066b: sub rcx, r10
    rcx = t230;

    // 0x140a4066e: add rcx, r8
    rcx = t231;

    // 0x140a40671: imul rcx, qword ptr [rbp - 0x48]
    rcx = t232;

    // 0x140a40676: add rax, qword ptr [rbp - 0x100]
    rax = v4114;

    // 0x140a40680: add rax, rsi
    rax = t233;

    // 0x140a40683: add rax, rdi
    rax = t234;

    // 0x140a40686: add rax, r9
    rax = v6607;

    // 0x140a40689: add rax, r10
    rax = t235;

    // 0x140a4068c: add rax, rcx
    rax = t236;

    // 0x140a40699: add rcx, rax
    rcx = t237;

    // 0x140a4069c: add rcx, rbx
    rcx = t238;

    // 0x140a4069f: mov r12, r11
    r12 = v6142;

    // 0x140a406a9: pop rbp
    rbp = v2057;

    // 0x1404904f1: mov rsp, r12
    rsp = v6657;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5704;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6168;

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
    rbx = v6181;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6319;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e5c2: mov rax, rcx
    rax = v6685;

    // 0x14010e5c5: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14010e5cf: mov r9, rdx
    r9 = v6741;

    // 0x14010e5d2: imul r9, r8
    r9 = t239;

    // 0x14010e5d6: mov r10, r9
    r10 = v6801;

    // 0x14010e5d9: shr r10, 0x20
    r10 = t240;

    // 0x14010e5dd: mov rcx, r9
    rcx = v6801;

    // 0x14010e5e0: shr rcx, 0x3c
    rcx = t241;

    // 0x14010e5e4: shr r10, cl
    r10 = t242;

    // 0x14010e5e7: xor r10, r9
    r10 = t243;

    // 0x14010e5ea: imul r10, r8
    r10 = t244;

    // 0x14010e5ee: xor r10, rdx
    r10 = t245;

    // 0x14010e5f1: mov bl, byte ptr [rax + 8]
    rbx = t246;

    // 0x14010e5f4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14010e607: imul rax, r10
    rax = t247;

    // 0x14010e615: xor rcx, rdx
    rcx = t248;

    // 0x14010e618: xor rcx, rax
    rcx = t249;

    // 0x14010e625: imul rax, r10
    rax = t250;

    // 0x14010e630: sub rdx, rax
    rdx = t251;

    // 0x14010e633: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x140496f75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142793c44: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142793c55: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a3fa7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a3fa92: mov edx, edi
    *(bytes<0>*)<sym> = t336;

    // 0x140a3fa94: and edx, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x140a3fa96: lea eax, [rdi + 0x10]
    *(bytes<0>*)<sym> = t338;

    // 0x140a3fa99: and eax, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x140a3faa1: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t340;
    *(uint8_t*)0x7fff001fed2e = t341;
    *(uint8_t*)0x7fff001fed2d = t342;
    *(uint8_t*)0x7fff001fed2c = t343;
    *(uint8_t*)0x7fff001fed2b = t344;
    *(uint8_t*)0x7fff001fed2a = t345;
    *(uint8_t*)0x7fff001fed29 = t346;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140a3faac: mov edi, esi
    *(bytes<0>*)<sym> = t347;

    // 0x140a3faae: and edi, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x140a3fab0: cmp eax, edx
    *(bytes<0>*)<sym> = t349;

    // 0x140a3fab2: adc esi, 0
    *(bytes<0>*)<sym> = t350;

    // 0x140a3fab5: and ecx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x140a3fac5: cmp ecx, edi
    *(bytes<0>*)<sym> = t352;

    // 0x140a3fad3: movzx ecx, dx
    *(bytes<0>*)<sym> = t353;
    *(bytes<0>*)<sym> = t354;

    // 0x140a3fafe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8aa50d26ec751ad7;

    // 0x140a3fb04: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2963;

    // 0x140a3fb14: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8aa50d26ec751ad8;

    // 0x140a3fb1a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2993;

    // 0x140a3fb34: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x29931a830cf14970;

    // 0x140a3fb37: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xfa;
    *(uint8_t*)0x7fff001fed86 = 0x96;
    *(uint8_t*)0x7fff001fed85 = 0x5d;
    *(uint8_t*)0x7fff001fed84 = 0xb0;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0x58;
    *(uint8_t*)0x7fff001fed81 = 0x7c;
    *(uint64_t*)0x7fff001fed80 = v2944;

    // 0x140a3fb52: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
    *(uint64_t*)0x7fff001fee20 = v3068;

    // 0x140a3fb65: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9ba502b0e57b278;

    // 0x140a3fb6b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3102;

    // 0x140a3fbdf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t362;
    *(uint8_t*)0x7fff001fede6 = t363;
    *(uint8_t*)0x7fff001fede5 = t364;
    *(uint8_t*)0x7fff001fede4 = t365;
    *(uint8_t*)0x7fff001fede3 = t366;
    *(uint8_t*)0x7fff001fede2 = t367;
    *(uint8_t*)0x7fff001fede1 = t368;
    *(uint64_t*)0x7fff001fede0 = v3235;

    // 0x140a3fbe6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3253;

    // 0x140a3fbf4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t369;
    *(uint8_t*)0x7fff001fedee = t370;
    *(uint8_t*)0x7fff001feded = t371;
    *(uint8_t*)0x7fff001fedec = t372;
    *(uint8_t*)0x7fff001fedeb = t373;
    *(uint8_t*)0x7fff001fedea = t374;
    *(uint8_t*)0x7fff001fede9 = t375;
    *(uint64_t*)0x7fff001fede8 = v2915;

    // 0x140a3fc1a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t376;
    *(uint8_t*)0x7fff001fedfe = t377;
    *(uint8_t*)0x7fff001fedfd = t378;
    *(uint8_t*)0x7fff001fedfc = t379;
    *(uint8_t*)0x7fff001fedfb = t380;
    *(uint8_t*)0x7fff001fedfa = t381;
    *(uint8_t*)0x7fff001fedf9 = t382;
    *(uint64_t*)0x7fff001fedf8 = v3224;

    // 0x140a3fc30: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t383;
    *(uint8_t*)0x7fff001fedf6 = t384;
    *(uint8_t*)0x7fff001fedf5 = t385;
    *(uint8_t*)0x7fff001fedf4 = t386;
    *(uint8_t*)0x7fff001fedf3 = t387;
    *(uint8_t*)0x7fff001fedf2 = t388;
    *(uint8_t*)0x7fff001fedf1 = t389;
    *(uint64_t*)0x7fff001fedf0 = v3355;

    // 0x140a3fc37: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3373;

    // 0x140a3fc78: cmp r8, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x140a3fc7e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3468;

    // 0x140a3fc86: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3481;

    // 0x140a3fd2c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x57;
    *(uint8_t*)0x7fff001fed8e = 0x8c;
    *(uint8_t*)0x7fff001fed8d = 0x72;
    *(uint8_t*)0x7fff001fed8c = 0x6a;
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0x4d;
    *(uint8_t*)0x7fff001fed89 = 0xb1;
    *(uint64_t*)0x7fff001fed88 = v3543;

    // 0x140a3fdec: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3890;

    // 0x140a3fdfd: cmp r12, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x140a3fe04: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t392;
    *(uint8_t*)0x7fff001fee2f = t392;

    // 0x140a3fe12: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t393;
    *(uint8_t*)0x7fff001fed66 = t394;
    *(uint8_t*)0x7fff001fed65 = t395;
    *(uint8_t*)0x7fff001fed64 = t396;
    *(uint8_t*)0x7fff001fed63 = t397;
    *(uint8_t*)0x7fff001fed62 = t398;
    *(uint8_t*)0x7fff001fed61 = t399;
    *(uint64_t*)0x7fff001fed60 = v3784;

    // 0x140a3fe48: cmp r15, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x140a3fe4f: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t401;
    *(uint8_t*)0x7fff001fee2e = t401;

    // 0x140a3fe89: cmp r15, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x140a3fe9b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xc7;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0x91;
    *(uint8_t*)0x7fff001feda4 = 0xfd;
    *(uint8_t*)0x7fff001feda3 = 0x8a;
    *(uint8_t*)0x7fff001feda2 = 0xf6;
    *(uint8_t*)0x7fff001feda1 = 0xe6;
    *(uint64_t*)0x7fff001feda0 = v4086;

    // 0x140a3fea6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t403;
    *(uint8_t*)0x7fff001fed4e = t404;
    *(uint8_t*)0x7fff001fed4d = t405;
    *(uint8_t*)0x7fff001fed4c = t406;
    *(uint8_t*)0x7fff001fed4b = t407;
    *(uint8_t*)0x7fff001fed4a = t408;
    *(uint8_t*)0x7fff001fed49 = t409;
    *(uint64_t*)0x7fff001fed48 = v4099;

    // 0x140a3febb: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v4114;

    // 0x140a3fec9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4127;

    // 0x140a3fed4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v4140;

    // 0x140a3fee2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t417;
    *(uint8_t*)0x7fff001fed56 = t418;
    *(uint8_t*)0x7fff001fed55 = t419;
    *(uint8_t*)0x7fff001fed54 = t420;
    *(uint8_t*)0x7fff001fed53 = t421;
    *(uint8_t*)0x7fff001fed52 = t422;
    *(uint8_t*)0x7fff001fed51 = t423;
    *(uint64_t*)0x7fff001fed50 = v4153;

    // 0x140a3fef0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t424;
    *(uint8_t*)0x7fff001fedbe = t425;
    *(uint8_t*)0x7fff001fedbd = t426;
    *(uint8_t*)0x7fff001fedbc = t427;
    *(uint8_t*)0x7fff001fedbb = t428;
    *(uint8_t*)0x7fff001fedba = t429;
    *(uint8_t*)0x7fff001fedb9 = t430;
    *(uint64_t*)0x7fff001fedb8 = v4166;

    // 0x140a3fefb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4179;

    // 0x140a3ff09: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t431;
    *(uint8_t*)0x7fff001fedb6 = t432;
    *(uint8_t*)0x7fff001fedb5 = t433;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint8_t*)0x7fff001fedb3 = t435;
    *(uint8_t*)0x7fff001fedb2 = t436;
    *(uint8_t*)0x7fff001fedb1 = t437;
    *(uint64_t*)0x7fff001fedb0 = v4192;

    // 0x140a3ff0d: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v3616;

    // 0x140a3ff1b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4216;

    // 0x140a3ff23: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x140a3ff2b: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t438;
    *(uint8_t*)0x7fff001fee2d = t438;

    // 0x140a3ff3c: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3888;

    // 0x140a3ff59: mov eax, r15d
    *(bytes<0>*)<sym> = t439;

    // 0x140a3ff62: movzx esi, al
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x140a3ff65: and esi, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x140a3ffae: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t443;
    *(uint8_t*)0x7fff001fed96 = t444;
    *(uint8_t*)0x7fff001fed95 = t445;
    *(uint8_t*)0x7fff001fed94 = t446;
    *(uint8_t*)0x7fff001fed93 = t447;
    *(uint8_t*)0x7fff001fed92 = t448;
    *(uint8_t*)0x7fff001fed91 = t449;
    *(uint64_t*)0x7fff001fed90 = v4394;

    // 0x140a3ffc2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t450;
    *(uint8_t*)0x7fff001fed6e = t451;
    *(uint8_t*)0x7fff001fed6d = t452;
    *(uint8_t*)0x7fff001fed6c = t453;
    *(uint8_t*)0x7fff001fed6b = t454;
    *(uint8_t*)0x7fff001fed6a = t455;
    *(uint8_t*)0x7fff001fed69 = t456;
    *(uint64_t*)0x7fff001fed68 = v4417;

    // 0x140a40007: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4494;

    // 0x140a40144: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4852;

    // 0x140a4017f: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v4629;

    // 0x140a40197: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6d84498c05390a55;

    // 0x140a401a5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4972;

    // 0x140a401b6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4998;

    // 0x140a401dc: movzx ecx, sil
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x140a401e4: and r8d, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x140a401e7: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t460;
    *(uint8_t*)0x7fff001fedce = t461;
    *(uint8_t*)0x7fff001fedcd = t462;
    *(uint8_t*)0x7fff001fedcc = t463;
    *(uint8_t*)0x7fff001fedcb = t464;
    *(uint8_t*)0x7fff001fedca = t465;
    *(uint8_t*)0x7fff001fedc9 = t466;
    *(uint64_t*)0x7fff001fedc8 = v5055;

    // 0x140a4021c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t467;
    *(uint8_t*)0x7fff001fede6 = t468;
    *(uint8_t*)0x7fff001fede5 = t469;
    *(uint8_t*)0x7fff001fede4 = t470;
    *(uint8_t*)0x7fff001fede3 = t471;
    *(uint8_t*)0x7fff001fede2 = t472;
    *(uint8_t*)0x7fff001fede1 = t473;
    *(uint64_t*)0x7fff001fede0 = v5124;

    // 0x140a4027a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5247;

    // 0x140a402ae: movzx ecx, cl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x140a402b4: and ecx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x140a40325: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5453;

    // 0x140a40350: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t477;
    *(uint8_t*)0x7fff001fedee = t478;
    *(uint8_t*)0x7fff001feded = t479;
    *(uint8_t*)0x7fff001fedec = t480;
    *(uint8_t*)0x7fff001fedeb = t481;
    *(uint8_t*)0x7fff001fedea = t482;
    *(uint8_t*)0x7fff001fede9 = t483;
    *(uint64_t*)0x7fff001fede8 = v5332;

    // 0x140a4035b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t484;
    *(uint8_t*)0x7fff001fedfe = t485;
    *(uint8_t*)0x7fff001fedfd = t486;
    *(uint8_t*)0x7fff001fedfc = t487;
    *(uint8_t*)0x7fff001fedfb = t488;
    *(uint8_t*)0x7fff001fedfa = t489;
    *(uint8_t*)0x7fff001fedf9 = t490;
    *(uint64_t*)0x7fff001fedf8 = v5531;

    // 0x140a403c9: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t491;
    *(uint8_t*)0x7fff001fee06 = t492;
    *(uint8_t*)0x7fff001fee05 = t493;
    *(uint8_t*)0x7fff001fee04 = t494;
    *(uint8_t*)0x7fff001fee03 = t495;
    *(uint8_t*)0x7fff001fee02 = t496;
    *(uint8_t*)0x7fff001fee01 = t497;
    *(uint64_t*)0x7fff001fee00 = v5650;

    // 0x140a403d6: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t498;
    *(uint8_t*)0x7fff001fee0e = t499;
    *(uint8_t*)0x7fff001fee0d = t500;
    *(uint8_t*)0x7fff001fee0c = t501;
    *(uint8_t*)0x7fff001fee0b = t502;
    *(uint8_t*)0x7fff001fee0a = t503;
    *(uint8_t*)0x7fff001fee09 = t504;
    *(uint64_t*)0x7fff001fee08 = v5566;

    // 0x140a403f6: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t505;
    *(uint8_t*)0x7fff001fedc6 = t506;
    *(uint8_t*)0x7fff001fedc5 = t507;
    *(uint8_t*)0x7fff001fedc4 = t508;
    *(uint8_t*)0x7fff001fedc3 = t509;
    *(uint8_t*)0x7fff001fedc2 = t510;
    *(uint8_t*)0x7fff001fedc1 = t511;
    *(uint64_t*)0x7fff001fedc0 = v5728;

    // 0x140a40416: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5757;

    // 0x140a40430: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t512;
    *(uint8_t*)0x7fff001fedbe = t513;
    *(uint8_t*)0x7fff001fedbd = t514;
    *(uint8_t*)0x7fff001fedbc = t515;
    *(uint8_t*)0x7fff001fedbb = t516;
    *(uint8_t*)0x7fff001fedba = t517;
    *(uint8_t*)0x7fff001fedb9 = t518;
    *(uint64_t*)0x7fff001fedb8 = v5801;

    // 0x140a40437: mov eax, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x140a4043a: and eax, 0xd559e8
    *(bytes<0>*)<sym> = t520;

    // 0x140a4043f: add eax, eax
    *(bytes<0>*)<sym> = t521;

    // 0x140a40446: lea edx, [r12 + rsi]
    *(bytes<0>*)<sym> = t522;

    // 0x140a4044f: and edx, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x140a40451: neg eax
    *(bytes<0>*)<sym> = t524;

    // 0x140a40453: add r12d, eax
    *(bytes<0>*)<sym> = t525;

    // 0x140a40456: add r12d, 0x4d559e8
    *(bytes<0>*)<sym> = t526;

    // 0x140a4045d: and r12d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x140a4046e: and r11d, 0x297b2dd
    *(bytes<0>*)<sym> = t528;

    // 0x140a40477: cmp edx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x140a4047f: cmp r12d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x140a40486: add ecx, edi
    *(bytes<0>*)<sym> = t531;

    // 0x140a4048e: lea r9d, [rcx + r8]
    *(bytes<0>*)<sym> = t532;

    // 0x140a40495: and edx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x140a40497: sub r9d, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x140a4049a: sub r9d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x140a4049d: and ebx, r9d
    *(bytes<0>*)<sym> = t536;

    // 0x140a404b2: and r10d, 0x306
    *(bytes<0>*)<sym> = t537;

    // 0x140a404bb: cmp edx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x140a404c4: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t539;

    // 0x140a404ce: and r8d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x140a404d1: or r8d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140a404d4: add r11d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x140a404d7: neg r11d
    *(bytes<0>*)<sym> = t543;

    // 0x140a404dc: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t544;

    // 0x140a404e6: and eax, esi
    *(bytes<0>*)<sym> = t545;

    // 0x140a404ea: cmp ebx, edx
    *(bytes<0>*)<sym> = t546;

    // 0x140a404f7: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t547;
    *(uint8_t*)0x7fff001fee46 = t548;
    *(uint8_t*)0x7fff001fee45 = t549;
    *(uint8_t*)0x7fff001fee44 = t550;
    *(uint8_t*)0x7fff001fee43 = t551;
    *(uint8_t*)0x7fff001fee42 = t552;
    *(uint8_t*)0x7fff001fee41 = t553;
    *(uint64_t*)0x7fff001fee40 = v6144;

    // 0x140a404fa: mov qword ptr [r11 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
    *(uint64_t*)0x7fff001fee48 = v5704;

    // 0x140a40502: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v6168;

    // 0x140a4050d: mov qword ptr [r11 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v6181;

    // 0x140a40514: mov qword ptr [r11 + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5783;

    // 0x140a40522: mov qword ptr [r11 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6207;

    // 0x140a40529: or ecx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x140a4052b: or ecx, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x140a4052e: add r8d, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x140a40531: sub r8d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x140a40541: add r8d, 0x183
    *(bytes<0>*)<sym> = t579;

    // 0x140a40568: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t580;
    *(uint8_t*)0x7fff001fefb6 = t581;
    *(uint8_t*)0x7fff001fefb5 = t582;
    *(uint8_t*)0x7fff001fefb4 = t583;
    *(uint8_t*)0x7fff001fefb3 = t584;
    *(uint8_t*)0x7fff001fefb2 = t585;
    *(uint8_t*)0x7fff001fefb1 = t586;
    *(uint64_t*)0x7fff001fefb0 = v6319;

    // 0x140a405e0: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t587;
    *(uint8_t*)0x7fff001fefde = t588;
    *(uint8_t*)0x7fff001fefdd = t589;
    *(uint8_t*)0x7fff001fefdc = t590;
    *(uint8_t*)0x7fff001fefdb = t591;
    *(uint8_t*)0x7fff001fefda = t592;
    *(uint8_t*)0x7fff001fefd9 = t593;
    *(uint64_t*)0x7fff001fefd8 = v6434;

    // 0x1404904f4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1404904f9;

    // 0x140490501: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x140490505;

    // 0x14010e5bc: push rsi
    *(uint8_t*)0x7fff001feff7 = t594;
    *(uint8_t*)0x7fff001feff6 = t595;
    *(uint8_t*)0x7fff001feff5 = t596;
    *(uint8_t*)0x7fff001feff4 = t597;
    *(uint8_t*)0x7fff001feff3 = t598;
    *(uint8_t*)0x7fff001feff2 = t599;
    *(uint8_t*)0x7fff001feff1 = t600;
    *(uint64_t*)0x7fff001feff0 = v6705;

    // 0x14010e5bd: push rbx
    *(uint8_t*)0x7fff001fefef = t601;
    *(uint8_t*)0x7fff001fefee = t602;
    *(uint8_t*)0x7fff001fefed = t603;
    *(uint8_t*)0x7fff001fefec = t604;
    *(uint8_t*)0x7fff001fefeb = t605;
    *(uint8_t*)0x7fff001fefea = t606;
    *(uint8_t*)0x7fff001fefe9 = t607;
    *(uint64_t*)0x7fff001fefe8 = v6735;

    // 0x14010e633: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x10;
    *(uint8_t*)0x7fff001fefb9 = 0xe6;
    *(uint64_t*)0x7fff001fefb8 = 0x14010e635;

    // 0x214a8921632f1974: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t608;
    *(uint8_t*)0xabbaffa6d1946a3e = t608;

    // 0x214a8921632f1976: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t609;
    *(uint8_t*)0xabbaffa6d1946a3e = t609;

    // 0x214a8921632f1978: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t610;
    *(uint8_t*)0xabbaffa6d1946a3e = t610;

    // 0x214a8921632f197a: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t611;
    *(uint8_t*)0xabbaffa6d1946a3e = t611;

    // 0x214a8921632f197c: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t612;
    *(uint8_t*)0xabbaffa6d1946a3e = t612;

    // 0x214a8921632f197e: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t613;
    *(uint8_t*)0xabbaffa6d1946a3e = t613;

    // 0x214a8921632f1980: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t614;
    *(uint8_t*)0xabbaffa6d1946a3e = t614;

    // 0x214a8921632f1982: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t615;
    *(uint8_t*)0xabbaffa6d1946a3e = t615;

    // 0x214a8921632f1984: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t616;
    *(uint8_t*)0xabbaffa6d1946a3e = t616;

    // 0x214a8921632f1986: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t617;
    *(uint8_t*)0xabbaffa6d1946a3e = t617;

    // 0x214a8921632f1988: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t618;
    *(uint8_t*)0xabbaffa6d1946a3e = t618;

    // 0x214a8921632f198a: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t619;
    *(uint8_t*)0xabbaffa6d1946a3e = t619;

    // 0x214a8921632f198c: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t620;
    *(uint8_t*)0xabbaffa6d1946a3e = t620;

    // 0x214a8921632f198e: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t621;
    *(uint8_t*)0xabbaffa6d1946a3e = t621;

    // 0x214a8921632f1990: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t622;
    *(uint8_t*)0xabbaffa6d1946a3e = t622;

    // 0x214a8921632f1992: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t623;
    *(uint8_t*)0xabbaffa6d1946a3e = t623;

    // 0x214a8921632f1994: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t624;
    *(uint8_t*)0xabbaffa6d1946a3e = t624;

    // 0x214a8921632f1996: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t625;
    *(uint8_t*)0xabbaffa6d1946a3e = t625;

    // 0x214a8921632f1998: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t626;
    *(uint8_t*)0xabbaffa6d1946a3e = t626;

    // 0x214a8921632f199a: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t627;
    *(uint8_t*)0xabbaffa6d1946a3e = t627;

    // 0x214a8921632f199c: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t628;
    *(uint8_t*)0xabbaffa6d1946a3e = t628;

    // 0x214a8921632f199e: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t629;
    *(uint8_t*)0xabbaffa6d1946a3e = t629;

    // 0x214a8921632f19a0: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t630;
    *(uint8_t*)0xabbaffa6d1946a3e = t630;

    // 0x214a8921632f19a2: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t631;
    *(uint8_t*)0xabbaffa6d1946a3e = t631;

    // 0x214a8921632f19a4: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t632;
    *(uint8_t*)0xabbaffa6d1946a3e = t632;

    // 0x214a8921632f19a6: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t633;
    *(uint8_t*)0xabbaffa6d1946a3e = t633;

    // 0x214a8921632f19a8: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t634;
    *(uint8_t*)0xabbaffa6d1946a3e = t634;

    // 0x214a8921632f19aa: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t635;
    *(uint8_t*)0xabbaffa6d1946a3e = t635;

    // 0x214a8921632f19ac: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t636;
    *(uint8_t*)0xabbaffa6d1946a3e = t636;

    // 0x214a8921632f19ae: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t637;
    *(uint8_t*)0xabbaffa6d1946a3e = t637;

    // 0x214a8921632f19b0: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t638;
    *(uint8_t*)0xabbaffa6d1946a3e = t638;

    // 0x214a8921632f19b2: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t639;
    *(uint8_t*)0xabbaffa6d1946a3e = t639;

    // 0x214a8921632f19b4: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t640;
    *(uint8_t*)0xabbaffa6d1946a3e = t640;

    // 0x214a8921632f19b6: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t641;
    *(uint8_t*)0xabbaffa6d1946a3e = t641;

    // 0x214a8921632f19b8: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t642;
    *(uint8_t*)0xabbaffa6d1946a3e = t642;

    // 0x214a8921632f19ba: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t643;
    *(uint8_t*)0xabbaffa6d1946a3e = t643;

    // 0x214a8921632f19bc: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t644;
    *(uint8_t*)0xabbaffa6d1946a3e = t644;

    // 0x214a8921632f19be: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t645;
    *(uint8_t*)0xabbaffa6d1946a3e = t645;

    // 0x214a8921632f19c0: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t646;
    *(uint8_t*)0xabbaffa6d1946a3e = t646;

    // 0x214a8921632f19c2: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t647;
    *(uint8_t*)0xabbaffa6d1946a3e = t647;

    // 0x214a8921632f19c4: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t648;
    *(uint8_t*)0xabbaffa6d1946a3e = t648;

    // 0x214a8921632f19c6: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t649;
    *(uint8_t*)0xabbaffa6d1946a3e = t649;

    // 0x214a8921632f19c8: add byte ptr [rax], al
    *(uint8_t*)0xabbaffa6d1946a3e = t650;
    *(uint8_t*)0xabbaffa6d1946a3e = t650;
```
