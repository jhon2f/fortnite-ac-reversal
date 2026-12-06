# Devirtualized pseudocode — chain bdll_18040677a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040677a` |
| seed | `0x4479cc497d6c1340` |
| insns_emulated | `3759` |
| expected_insns | `1007` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b51` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 6607 |
| stmts after lifting | 2457 |
| constant-only writes before fold | 1403 |
| constant-only writes after fold  | 1403 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 724 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b53
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = (v3197 + v3233)
    t3 = zext<?>(v3335)
    t4 = concat(extract<63:8>(v3336), 0x0)
    t5 = (v3621 - v3623)
    t6 = (v2879 + v3625)
    t7 = (v3633 - v3614)
    t8 = (v3674 & v3672)
    t9 = (0x8 + v3623)
   t10 = (v3683 & v3672)
   t11 = (v3692 >> 0x27)
   t12 = zext<?>(v3709)
   t13 = (v3685 + v3625)
   t14 = (v3710 << 0x27)
   t15 = (v3718 + v3726)
   t16 = (v3733 - v3614)
   t17 = (v3614 + v3623)
   t18 = (v3233 + v3121)
   t19 = (v4282 - v4278)
   t20 = (v4298 - v4278)
   t21 = (v4373 ^ v4369)
   t22 = (v4375 * v4369)
   t23 = (v4386 >> 0x3c)
   t24 = (v4395 >> 0x20)
   t25 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t26 = (v4404 ^ v4382)
   t27 = (v4422 ^ v4420)
   t28 = (v4424 * v4420)
   t29 = (v4435 >> 0x3c)
   t30 = (v4444 >> 0x20)
   t31 = (v4446 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
   t32 = (v4418 * v4369)
   t33 = (v4453 ^ v4431)
   t34 = (v4464 * v4420)
   t35 = (v4477 ^ v4475)
   t36 = (v4479 * v4475)
   t37 = (v4490 >> 0x3c)
   t38 = (v4499 >> 0x20)
   t39 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t40 = (v4508 ^ v4486)
   t41 = (v4515 * v4475)
   t42 = (v4522 ^ v4471)
   t43 = (v4533 ^ v4526)
   t44 = (v4544 ^ v4542)
   t45 = (v4546 * v4542)
   t46 = (v4557 >> 0x3c)
   t47 = (v4566 >> 0x20)
   t48 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t49 = (v4575 ^ v4553)
   t50 = (v4582 * v4542)
   t51 = (v4589 ^ v4471)
   t52 = (v4600 ^ v4593)
   t53 = (v4669 ^ v4471)
   t54 = (v4689 + v4671)
   t55 = (v4602 | v4535)
   t56 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t57 = (v4717 ^ v4715)
   t58 = (v4719 * v4715)
   t59 = (v4730 >> 0x3c)
   t60 = (v4739 >> 0x20)
   t61 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t62 = (v4748 ^ v4726)
   t63 = (v4755 * v4715)
   t64 = (v4762 ^ v4471)
   t65 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4804)
   t67 = (v4691 * v4805)
   t68 = (v4953 - v4929)
   t69 = (v4963 + v4929)
   t70 = (v5345 - v5337)
   t71 = (v5355 + v5347)
   t72 = (v5514 - v5431)
   t73 = concat(extract<63:8>(v4929), 0x0)
   t74 = zext<?>(v5735)
   t75 = concat(extract<63:8>(v5736), 0x0)
   t76 = (v5854 - v5431)
   t77 = (v5872 + v5864)
   t78 = (v5886 ^ v5882)
   t79 = (v5888 * v5882)
   t80 = (v5899 >> 0x3c)
   t81 = (v5908 >> 0x20)
   t82 = (v5910 >> (zext<64>(extract<7:0>(v5901)) & 0x3f))
   t83 = (v5926 ^ v5924)
   t84 = (v5928 * v5924)
   t85 = (v5939 >> 0x3c)
   t86 = (v5948 >> 0x20)
   t87 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
   t88 = (v5917 ^ v5895)
   t89 = (v5964 * v5882)
   t90 = (v5957 ^ v5935)
   t91 = (v5975 * v5924)
   t92 = (v5982 ^ v5971)
   t93 = (v5993 ^ v5986)
   t94 = (v6004 ^ v6002)
   t95 = (v6006 * v6002)
   t96 = (v6017 >> 0x3c)
   t97 = (v6026 >> 0x20)
   t98 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
   t99 = (v6035 ^ v6013)
  t100 = (v6042 * v6002)
  t101 = (v6049 ^ v5971)
  t102 = (v6060 ^ v6053)
  t103 = (v6071 ^ v6069)
  t104 = (v6073 * v6069)
  t105 = (v6084 >> 0x3c)
  t106 = (v6093 >> 0x20)
  t107 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
  t108 = (v6062 | v5995)
  t109 = (v6102 ^ v6080)
  t110 = (v6116 * v6069)
  t111 = (v6123 ^ v5971)
  t112 = (v6134 ^ v6127)
  t113 = (v6190 - v6182)
  t114 = (v6136 | v6109)
  t115 = concat(0x0, ((v6229 == 1) ? 0x1 : 0x0))
  t116 = (v6237 ^ v6233)
  t117 = (v6239 * v6233)
  t118 = (v6250 >> 0x3c)
  t119 = (v6259 >> 0x20)
  t120 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t121 = (v6268 ^ v6246)
  t122 = (v6275 * v6233)
  t123 = (v6282 ^ v5971)
  t124 = (v6286 - v5431)
  t125 = (v6325 + v6317)
  t126 = (v6182 + v2792)
  t127 = (v6351 + v6343)
  t128 = (v6404 - v6408)
  t129 = (v6427 + v6408)
  t130 = (v6408 & 0xffffffffffffff00)
  t131 = (v6465 | v6458)
  t132 = (v6474 * v6467)
  t133 = (v6467 - v6450)
  t134 = (v6476 - v6450)
  t135 = (v6512 - v6450)
  t136 = -(v6581)
  t137 = (v6581 + v6595)
  t138 = (v6601 - v6608)
  t139 = (v6624 + v6616)
  t140 = (v6585 - v6646)
  t141 = (v6662 - v6638)
  t142 = (v6706 - v6704)
  t143 = (v6716 + v6704)
  t144 = (v6730 - v6720)
  t145 = (v6746 * v6728)
  t146 = (v6748 - v6740)
  t147 = (v6768 - v6740)
  t148 = (v6728 - v6828)
  t149 = (v6838 + v6828)
  t150 = (v6857 - v6842)
  t151 = (v6871 - v6842)
  t152 = (v6909 - v6911)
  t153 = (v6921 + v6913)
  t154 = concat(extract<63:8>(v6573), 0x1)
  t155 = concat(extract<63:8>(v6573), 0x0)
  t156 = (v7106 * v7124)
  t157 = (v7120 - v7126)
  t158 = (v7138 + v7130)
  t159 = (v7162 + v7130)
  t160 = (v7164 - v7158)
  t161 = (v7182 + v7172)
  t162 = (v7196 + v7130)
  t163 = (v7200 - v7180)
  t164 = (v7230 + v7222)
  t165 = (v7240 - v7180)
  t166 = (v7126 + v7116)
  t167 = (v7282 + v7180)
  t168 = (v7314 + v7306)
  t169 = (v7546 + v4671)
  t170 = (v7548 * v7124)
  t171 = (v7560 - v7556)
  t172 = (v7556 + v7570)
  t173 = (v7580 - v7572)
  t174 = (v7606 + v7604)
  t175 = (v7624 + v7616)
  t176 = (v7686 * v7124)
  t177 = (v7692 * v7124)
  t178 = (v7698 + v7694)
  t179 = (v7694 - v7708)
  t180 = (v7720 + v7712)
  t181 = (v7742 + v7734)
  t182 = (v7764 + v7756)
  t183 = (v7786 + v7778)
  t184 = (v7808 + v7800)
  t185 = (v7688 + v7194)
  t186 = (v7822 + v7708)
  t187 = (v7878 + v7870)
  t188 = (v7880 + v6385)
  t189 = (v8116 * v8114)
  t190 = (v8122 >> 0x20)
  t191 = (v8131 >> 0x3c)
  t192 = (v8124 >> (zext<64>(extract<7:0>(v8133)) & 0x3f))
  t193 = (v8118 ^ v8140)
  t194 = (v8178 * v8114)
  t195 = (v8185 ^ v7952)
  t196 = (v8240 * v8189)
  t197 = (v8246 ^ v8242)
  t198 = zext<?>(v8268)
  t199 = (v8278 * v8189)
  t200 = (v8284 ^ v8280)
  t201 = (((~(v8333) & ~(v8337)) == 1) ? v8286 : v8329)
  t202 = (v8341 * v8189)
  t203 = (v8347 ^ v7952)
  t204 = (v8360 ^ v8343)
  t205 = (v8374 * v8189)
  t206 = (v8380 - v8376)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2050)
  t215 = extract<55:48>(v2050)
  t216 = extract<47:40>(v2050)
  t217 = extract<39:32>(v2050)
  t218 = extract<31:24>(v2050)
  t219 = extract<23:16>(v2050)
  t220 = extract<15:8>(v2050)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2048)
  t229 = extract<55:48>(v2048)
  t230 = extract<47:40>(v2048)
  t231 = extract<39:32>(v2048)
  t232 = extract<31:24>(v2048)
  t233 = extract<23:16>(v2048)
  t234 = extract<15:8>(v2048)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2247)
  t264 = extract<55:48>(v2247)
  t265 = extract<47:40>(v2247)
  t266 = extract<39:32>(v2247)
  t267 = extract<31:24>(v2247)
  t268 = extract<23:16>(v2247)
  t269 = extract<15:8>(v2247)
  t270 = extract<63:56>(v2058)
  t271 = extract<55:48>(v2058)
  t272 = extract<47:40>(v2058)
  t273 = extract<39:32>(v2058)
  t274 = extract<31:24>(v2058)
  t275 = extract<23:16>(v2058)
  t276 = extract<15:8>(v2058)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v3004)
  t292 = extract<55:48>(v3004)
  t293 = extract<47:40>(v3004)
  t294 = extract<39:32>(v3004)
  t295 = extract<31:24>(v3004)
  t296 = extract<23:16>(v3004)
  t297 = extract<15:8>(v3004)
  t298 = extract<63:56>(v3017)
  t299 = extract<55:48>(v3017)
  t300 = extract<47:40>(v3017)
  t301 = extract<39:32>(v3017)
  t302 = extract<31:24>(v3017)
  t303 = extract<23:16>(v3017)
  t304 = extract<15:8>(v3017)
  t305 = extract<63:56>(v3043)
  t306 = extract<55:48>(v3043)
  t307 = extract<47:40>(v3043)
  t308 = extract<39:32>(v3043)
  t309 = extract<31:24>(v3043)
  t310 = extract<23:16>(v3043)
  t311 = extract<15:8>(v3043)
  t312 = extract<63:56>(v3056)
  t313 = extract<55:48>(v3056)
  t314 = extract<47:40>(v3056)
  t315 = extract<39:32>(v3056)
  t316 = extract<31:24>(v3056)
  t317 = extract<23:16>(v3056)
  t318 = extract<15:8>(v3056)
  t319 = extract<63:56>(v3069)
  t320 = extract<55:48>(v3069)
  t321 = extract<47:40>(v3069)
  t322 = extract<39:32>(v3069)
  t323 = extract<31:24>(v3069)
  t324 = extract<23:16>(v3069)
  t325 = extract<15:8>(v3069)
  t326 = extract<63:56>(v3082)
  t327 = extract<55:48>(v3082)
  t328 = extract<47:40>(v3082)
  t329 = extract<39:32>(v3082)
  t330 = extract<31:24>(v3082)
  t331 = extract<23:16>(v3082)
  t332 = extract<15:8>(v3082)
  t333 = extract<63:56>(v3095)
  t334 = extract<55:48>(v3095)
  t335 = extract<47:40>(v3095)
  t336 = extract<39:32>(v3095)
  t337 = extract<31:24>(v3095)
  t338 = extract<23:16>(v3095)
  t339 = extract<15:8>(v3095)
  t340 = extract<63:56>(v3121)
  t341 = extract<55:48>(v3121)
  t342 = extract<47:40>(v3121)
  t343 = extract<39:32>(v3121)
  t344 = extract<31:24>(v3121)
  t345 = extract<23:16>(v3121)
  t346 = extract<15:8>(v3121)
  t347 = extract<63:56>(v3134)
  t348 = extract<55:48>(v3134)
  t349 = extract<47:40>(v3134)
  t350 = extract<39:32>(v3134)
  t351 = extract<31:24>(v3134)
  t352 = extract<23:16>(v3134)
  t353 = extract<15:8>(v3134)
  t354 = extract<63:56>(v3241)
  t355 = extract<55:48>(v3241)
  t356 = extract<47:40>(v3241)
  t357 = extract<39:32>(v3241)
  t358 = extract<31:24>(v3241)
  t359 = extract<23:16>(v3241)
  t360 = extract<15:8>(v3241)
  t361 = extract<31:0>(v2841)
  t362 = (v3685 - v3676)
  t363 = (extract<31:0>(v3694) + zext<?>(v3703))
  t364 = extract<63:56>(v4671)
  t365 = extract<55:48>(v4671)
  t366 = extract<47:40>(v4671)
  t367 = extract<39:32>(v4671)
  t368 = extract<31:24>(v4671)
  t369 = extract<23:16>(v4671)
  t370 = extract<15:8>(v4671)
  t371 = (v4766 - v4773)
  t372 = (extract<31:0>(v4802) & extract<31:0>(v4713))
  t373 = extract<63:56>(v4805)
  t374 = extract<55:48>(v4805)
  t375 = extract<47:40>(v4805)
  t376 = extract<39:32>(v4805)
  t377 = extract<31:24>(v4804)
  t378 = extract<23:16>(v4804)
  t379 = extract<15:8>(v4804)
  t380 = extract<63:56>(v5293)
  t381 = extract<55:48>(v5293)
  t382 = extract<47:40>(v5293)
  t383 = extract<39:32>(v5293)
  t384 = extract<31:24>(v5293)
  t385 = extract<23:16>(v5293)
  t386 = extract<15:8>(v5293)
  t387 = extract<31:0>(v5558)
  t388 = extract<63:56>(v6385)
  t389 = extract<55:48>(v6385)
  t390 = extract<47:40>(v6385)
  t391 = extract<39:32>(v6385)
  t392 = extract<31:24>(v6385)
  t393 = extract<23:16>(v6385)
  t394 = extract<15:8>(v6385)
  t395 = extract<63:56>(v6964)
  t396 = extract<55:48>(v6964)
  t397 = extract<47:40>(v6964)
  t398 = extract<39:32>(v6964)
  t399 = extract<31:24>(v6964)
  t400 = extract<23:16>(v6964)
  t401 = extract<15:8>(v6964)
  t402 = extract<63:56>(v6573)
  t403 = extract<55:48>(v6573)
  t404 = extract<47:40>(v6573)
  t405 = extract<39:32>(v6573)
  t406 = extract<31:24>(v6573)
  t407 = extract<23:16>(v6573)
  t408 = extract<15:8>(v6573)
  t409 = extract<63:56>(v6696)
  t410 = extract<55:48>(v6696)
  t411 = extract<47:40>(v6696)
  t412 = extract<39:32>(v6696)
  t413 = extract<31:24>(v6696)
  t414 = extract<23:16>(v6696)
  t415 = extract<15:8>(v6696)
  t416 = extract<63:56>(v6820)
  t417 = extract<55:48>(v6820)
  t418 = extract<47:40>(v6820)
  t419 = extract<39:32>(v6820)
  t420 = extract<31:24>(v6820)
  t421 = extract<23:16>(v6820)
  t422 = extract<15:8>(v6820)
  t423 = extract<63:56>(v6901)
  t424 = extract<55:48>(v6901)
  t425 = extract<47:40>(v6901)
  t426 = extract<39:32>(v6901)
  t427 = extract<31:24>(v6901)
  t428 = extract<23:16>(v6901)
  t429 = extract<15:8>(v6901)
  t430 = extract<63:56>(v7324)
  t431 = extract<55:48>(v7324)
  t432 = extract<47:40>(v7324)
  t433 = extract<39:32>(v7324)
  t434 = extract<31:24>(v7324)
  t435 = extract<23:16>(v7324)
  t436 = extract<15:8>(v7324)
  t437 = extract<63:56>(v7638)
  t438 = extract<55:48>(v7638)
  t439 = extract<47:40>(v7638)
  t440 = extract<39:32>(v7638)
  t441 = extract<31:24>(v7638)
  t442 = extract<23:16>(v7638)
  t443 = extract<15:8>(v7638)
  t444 = extract<63:56>(v7946)
  t445 = extract<55:48>(v7946)
  t446 = extract<47:40>(v7946)
  t447 = extract<39:32>(v7946)
  t448 = extract<31:24>(v7946)
  t449 = extract<23:16>(v7946)
  t450 = extract<15:8>(v7946)
  t451 = extract<63:56>(v7950)
  t452 = extract<55:48>(v7950)
  t453 = extract<47:40>(v7950)
  t454 = extract<39:32>(v7950)
  t455 = extract<31:24>(v7950)
  t456 = extract<23:16>(v7950)
  t457 = extract<15:8>(v7950)
  t458 = extract<63:56>(v7970)
  t459 = extract<55:48>(v7970)
  t460 = extract<47:40>(v7970)
  t461 = extract<39:32>(v7970)
  t462 = extract<31:24>(v7970)
  t463 = extract<23:16>(v7970)
  t464 = extract<15:8>(v7970)
  t465 = extract<63:56>(v7924)
  t466 = extract<55:48>(v7924)
  t467 = extract<47:40>(v7924)
  t468 = extract<39:32>(v7924)
  t469 = extract<31:24>(v7924)
  t470 = extract<23:16>(v7924)
  t471 = extract<15:8>(v7924)
  t472 = extract<63:56>(v7980)
  t473 = extract<55:48>(v7980)
  t474 = extract<47:40>(v7980)
  t475 = extract<39:32>(v7980)
  t476 = extract<31:24>(v7980)
  t477 = extract<23:16>(v7980)
  t478 = extract<15:8>(v7980)
  t479 = extract<63:56>(v7958)
  t480 = extract<55:48>(v7958)
  t481 = extract<47:40>(v7958)
  t482 = extract<39:32>(v7958)
  t483 = extract<31:24>(v7958)
  t484 = extract<23:16>(v7958)
  t485 = extract<15:8>(v7958)
  t486 = extract<63:56>(v8106)
  t487 = extract<55:48>(v8106)
  t488 = extract<47:40>(v8106)
  t489 = extract<39:32>(v8106)
  t490 = extract<31:24>(v8106)
  t491 = extract<23:16>(v8106)
  t492 = extract<15:8>(v8106)
  t493 = extract<63:56>(v8108)
  t494 = extract<55:48>(v8108)
  t495 = extract<47:40>(v8108)
  t496 = extract<39:32>(v8108)
  t497 = extract<31:24>(v8108)
  t498 = extract<23:16>(v8108)
  t499 = extract<15:8>(v8108)
  t500 = extract<31:0>(v8248)
  t501 = -(v8295)
  t502 = extract<63:56>(v7952)
  t503 = extract<55:48>(v7952)
  t504 = extract<47:40>(v7952)
  t505 = extract<39:32>(v7952)
  t506 = extract<31:24>(v7952)
  t507 = extract<23:16>(v7952)
  t508 = extract<15:8>(v7952)
  t509 = extract<7:0>(v8376)
  t510 = (0x2 * extract<7:0>(v8376))
  t511 = (0x3 * extract<7:0>(v8376))
  t512 = (0x4 * extract<7:0>(v8376))
  t513 = (0x5 * extract<7:0>(v8376))
  t514 = (0x6 * extract<7:0>(v8376))
  t515 = (0x7 * extract<7:0>(v8376))
  t516 = (0x8 * extract<7:0>(v8376))
  t517 = (0x9 * extract<7:0>(v8376))
  t518 = (0xa * extract<7:0>(v8376))
  t519 = (0xb * extract<7:0>(v8376))
  t520 = (0xc * extract<7:0>(v8376))
  t521 = (0xd * extract<7:0>(v8376))
  t522 = (0xe * extract<7:0>(v8376))
  t523 = (0xf * extract<7:0>(v8376))
  t524 = (0x10 * extract<7:0>(v8376))
  t525 = (0x11 * extract<7:0>(v8376))
  t526 = (0x12 * extract<7:0>(v8376))
  t527 = (0x13 * extract<7:0>(v8376))
  t528 = (0x14 * extract<7:0>(v8376))
  t529 = (0x15 * extract<7:0>(v8376))
  t530 = (0x16 * extract<7:0>(v8376))
  t531 = (0x17 * extract<7:0>(v8376))
  t532 = (0x18 * extract<7:0>(v8376))
  t533 = (0x19 * extract<7:0>(v8376))
  t534 = (0x1a * extract<7:0>(v8376))
  t535 = (0x1b * extract<7:0>(v8376))
  t536 = (0x1c * extract<7:0>(v8376))
  t537 = (0x1d * extract<7:0>(v8376))
  t538 = (0x1e * extract<7:0>(v8376))
  t539 = (0x1f * extract<7:0>(v8376))
  t540 = (0x20 * extract<7:0>(v8376))
  t541 = (0x21 * extract<7:0>(v8376))
  t542 = (0x22 * extract<7:0>(v8376))
  t543 = (0x23 * extract<7:0>(v8376))
  t544 = (0x24 * extract<7:0>(v8376))
  t545 = (0x25 * extract<7:0>(v8376))
  t546 = (0x26 * extract<7:0>(v8376))
  t547 = (0x27 * extract<7:0>(v8376))
  t548 = (0x28 * extract<7:0>(v8376))
  t549 = (0x29 * extract<7:0>(v8376))
  t550 = (0x2a * extract<7:0>(v8376))
  t551 = (0x2b * extract<7:0>(v8376))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f4e1d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816d1914: mov rbp, rsp
    rbp = v2770;

    // 0x1816d191e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816d1929: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1816d1931: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1816d1946: mov r9, rax
    r9 = v2811;

    // 0x1816d195d: setb r14b
    r14 = t1;

    // 0x1816d1977: mov r8, rcx
    r8 = v2864;

    // 0x1816d1988: mov rdi, rsi
    rdi = v2879;

    // 0x1816d198e: mov rcx, rdi
    rcx = v2883;

    // 0x1816d19a1: imul rax, r8
    rax = v2903;

    // 0x1816d19ee: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1816d19f7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1816d1a03: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1816d1a0f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1816d1a1b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816d1a2a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816d1a36: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816d1a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1816d1a60: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816d1a6f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1816d1a7e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816d1ab2: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1816d1ad3: mov rbx, r10
    rbx = v2807;

    // 0x1816d1ae6: add r8, rcx
    r8 = t2;

    // 0x1816d1b1b: mov r12, rbx
    r12 = v3222;

    // 0x1816d1b22: mov rax, r11
    rax = v3300;

    // 0x1816d1b29: mov r9, rdi
    r9 = v2883;

    // 0x1816d1b3c: mov r9d, r14d
    r9 = t3;

    // 0x1816d1b3f: or r9b, al
    r9 = t4;

    // 0x1816d1b4d: add r8, r11
    r8 = v3351;

    // 0x1816d1b6b: mov r11, rdi
    r11 = v2883;

    // 0x1816d1b85: add r8, r14
    r8 = v3404;

    // 0x1816d1ba3: mov r14, rdi
    r14 = v2883;

    // 0x1816d1c2b: mov r15, qword ptr [rbp - 0x68]
    r15 = v3069;

    // 0x1816d1c2f: sub r11, r15
    r11 = t5;

    // 0x1816d1c32: add rsi, r11
    rsi = t6;

    // 0x1816d1c35: sub rsi, r8
    rsi = t7;

    // 0x1816d1c58: mov rax, r15
    rax = v3623;

    // 0x1816d1c5b: and rax, r14
    rax = t8;

    // 0x1816d1c5e: lea r9, [r15 + 8]
    r9 = t9;

    // 0x1816d1c62: and r9, r14
    r9 = t10;

    // 0x1816d1c65: mov r14, r15
    r14 = v3623;

    // 0x1816d1c68: shr r14, 0x27
    r14 = t11;

    // 0x1816d1c6f: adc r14d, 0
    r14 = t12;

    // 0x1816d1c73: add r9, r11
    r9 = t13;

    // 0x1816d1c76: shl r14, 0x27
    r14 = t14;

    // 0x1816d1c7a: add r9, r14
    r9 = t15;

    // 0x1816d1c7d: sub r9, r8
    r9 = t16;

    // 0x1816d1c80: sub r9, rsi
    r9 = v3741;

    // 0x1816d1c83: add r8, r15
    r8 = t17;

    // 0x1816d1c86: add r8, rsi
    r8 = v3757;

    // 0x1816d1c8d: add r8, r9
    r8 = v3765;

    // 0x1816d1c9d: mov rsi, rdi
    rsi = v2883;

    // 0x1816d1cb7: imul r11, r9
    r11 = v3806;

    // 0x1816d1ccf: mov r15, r12
    r15 = v3298;

    // 0x1816d1cf6: mov rsi, rdi
    rsi = v2883;

    // 0x1816d1d09: imul r11, r9
    r11 = v3915;

    // 0x1816d1d24: mov rsi, rdi
    rsi = v2883;

    // 0x1816d1d37: imul r11, r9
    r11 = v3975;

    // 0x1816d1d62: imul rsi, r9
    rsi = v4033;

    // 0x1816d1da1: mov r12, qword ptr [rbp - 0x90]
    r12 = v2864;

    // 0x1816d1da8: imul r14, r12
    r14 = v4111;

    // 0x1816d1dcc: mov r10, qword ptr [rbp - 0x60]
    r10 = v3300;

    // 0x1816d1de4: sub rsi, rdi
    rsi = v4175;

    // 0x1816d1df7: add r14, rdi
    r14 = v4201;

    // 0x1816d1e02: add r14, r11
    r14 = v4209;

    // 0x1816d1e29: imul rdi, r12
    rdi = v4270;

    // 0x1816d1e2d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t18;

    // 0x1816d1e34: sub rcx, rdi
    rcx = t19;

    // 0x1816d1e37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3241;

    // 0x1816d1e3b: sub rsi, rdi
    rsi = t20;

    // 0x1816d1e45: sub rsi, rcx
    rsi = v4300;

    // 0x1816d1e48: add rdi, rcx
    rdi = v4308;

    // 0x1816d1e5c: add rcx, rsi
    rcx = v4338;

    // 0x1816d1e6d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3004;

    // 0x1816d1e71: mov rdx, r9
    rdx = v4371;

    // 0x1816d1e74: xor rdx, rax
    rdx = t21;

    // 0x1816d1e77: imul rdx, rax
    rdx = t22;

    // 0x1816d1e7b: mov rcx, rdx
    rcx = v4382;

    // 0x1816d1e7e: shr rcx, 0x3c
    rcx = t23;

    // 0x1816d1e82: mov rsi, rdx
    rsi = v4382;

    // 0x1816d1e85: shr rsi, 0x20
    rsi = t24;

    // 0x1816d1e89: shr rsi, cl
    rsi = t25;

    // 0x1816d1e8c: xor rsi, rdx
    rsi = t26;

    // 0x1816d1e8f: mov r10, rsi
    r10 = v4411;

    // 0x1816d1e9c: mov rdi, r9
    rdi = v4371;

    // 0x1816d1e9f: xor rdi, rsi
    rdi = t27;

    // 0x1816d1ea2: imul rdi, rsi
    rdi = t28;

    // 0x1816d1ea6: mov rcx, rdi
    rcx = v4431;

    // 0x1816d1ea9: shr rcx, 0x3c
    rcx = t29;

    // 0x1816d1ead: mov rdx, rdi
    rdx = v4431;

    // 0x1816d1eb0: shr rdx, 0x20
    rdx = t30;

    // 0x1816d1eb4: shr rdx, cl
    rdx = t31;

    // 0x1816d1eb7: imul r10, rax
    r10 = t32;

    // 0x1816d1ebb: xor rdx, rdi
    rdx = t33;

    // 0x1816d1ebe: imul rdx, rsi
    rdx = t34;

    // 0x1816d1ecc: mov rsi, r9
    rsi = v4371;

    // 0x1816d1ecf: xor rsi, rax
    rsi = t35;

    // 0x1816d1ed2: imul rsi, rax
    rsi = t36;

    // 0x1816d1ed6: mov rcx, rsi
    rcx = v4486;

    // 0x1816d1ed9: shr rcx, 0x3c
    rcx = t37;

    // 0x1816d1edd: mov rdi, rsi
    rdi = v4486;

    // 0x1816d1ee0: shr rdi, 0x20
    rdi = t38;

    // 0x1816d1ee4: shr rdi, cl
    rdi = t39;

    // 0x1816d1ee7: xor rdi, rsi
    rdi = t40;

    // 0x1816d1eea: imul rdi, rax
    rdi = t41;

    // 0x1816d1eee: xor rdi, rdx
    rdi = t42;

    // 0x1816d1efb: xor rax, rdi
    rax = t43;

    // 0x1816d1f08: mov rdi, r9
    rdi = v4371;

    // 0x1816d1f0b: xor rdi, rsi
    rdi = t44;

    // 0x1816d1f0e: imul rdi, rsi
    rdi = t45;

    // 0x1816d1f12: mov rcx, rdi
    rcx = v4553;

    // 0x1816d1f15: shr rcx, 0x3c
    rcx = t46;

    // 0x1816d1f19: mov r11, rdi
    r11 = v4553;

    // 0x1816d1f1c: shr r11, 0x20
    r11 = t47;

    // 0x1816d1f20: shr r11, cl
    r11 = t48;

    // 0x1816d1f23: xor r11, rdi
    r11 = t49;

    // 0x1816d1f26: imul r11, rsi
    r11 = t50;

    // 0x1816d1f2a: xor r11, rdx
    r11 = t51;

    // 0x1816d1f37: xor rcx, r11
    rcx = t52;

    // 0x1816d1f6a: mov rsi, r10
    rsi = v4460;

    // 0x1816d1f6d: xor rsi, rdx
    rsi = t53;

    // 0x1816d1f81: add rbx, rsi
    rbx = t54;

    // 0x1816d1f86: or rcx, rax
    rcx = t55;

    // 0x1816d1f89: sete sil
    rsi = t56;

    // 0x1816d1f97: mov rax, r9
    rax = v4371;

    // 0x1816d1f9a: xor rax, rdi
    rax = t57;

    // 0x1816d1f9d: imul rax, rdi
    rax = t58;

    // 0x1816d1fa1: mov rcx, rax
    rcx = v4726;

    // 0x1816d1fa4: shr rcx, 0x3c
    rcx = t59;

    // 0x1816d1fa8: mov r11, rax
    r11 = v4726;

    // 0x1816d1fab: shr r11, 0x20
    r11 = t60;

    // 0x1816d1faf: shr r11, cl
    r11 = t61;

    // 0x1816d1fb2: xor r11, rax
    r11 = t62;

    // 0x1816d1fb5: imul r11, rdi
    r11 = t63;

    // 0x1816d1fb9: xor r11, rdx
    r11 = t64;

    // 0x1816d1fc9: mov rax, qword ptr [rbp - 0xa8]
    rax = v3594;

    // 0x1816d1fd0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3463;

    // 0x1816d1fd7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3482;

    // 0x1816d1ff2: sete r9b
    r9 = t65;

    // 0x1816d1ff6: and r9d, esi
    r9 = t66;

    // 0x1816d200a: mov rsi, rcx
    rsi = v4798;

    // 0x1816d200d: mov rdx, rcx
    rdx = v4798;

    // 0x1816d2010: xor rsi, r10
    rsi = v4823;

    // 0x1816d2017: mov rcx, rsi
    rcx = v4836;

    // 0x1816d201e: mov rax, rsi
    rax = v4836;

    // 0x1816d2032: mov r8, rdx
    r8 = v4827;

    // 0x1816d2035: mov r11, rdx
    r11 = v4827;

    // 0x1816d2038: xor r8, rdi
    r8 = v4865;

    // 0x1816d203f: mov rcx, r8
    rcx = v4878;

    // 0x1816d2046: mov rdx, r8
    rdx = v4878;

    // 0x1816d205e: imul rbx, r9
    rbx = t67;

    // 0x1816d2076: sub rdi, rbx
    rdi = t68;

    // 0x1816d2079: imul rdi, rcx
    rdi = v4955;

    // 0x1816d20a9: mov rsi, r11
    rsi = v4869;

    // 0x1816d20ac: xor rsi, rax
    rsi = v5012;

    // 0x1816d20b3: mov rcx, rsi
    rcx = v5023;

    // 0x1816d20ba: mov r8, rsi
    r8 = v5023;

    // 0x1816d20ce: mov r15, qword ptr [rbp - 0x58]
    r15 = v3875;

    // 0x1816d20d2: mov r10, qword ptr [rbp - 0x18]
    r10 = v3835;

    // 0x1816d210a: mov rsi, r11
    rsi = v4869;

    // 0x1816d2114: xor rsi, rax
    rsi = v5113;

    // 0x1816d211b: mov rcx, rsi
    rcx = v5135;

    // 0x1816d2122: mov r8, rsi
    r8 = v5135;

    // 0x1816d2136: mov r13, qword ptr [rbp - 0x28]
    r13 = v3935;

    // 0x1816d217a: mov r8, r11
    r8 = v4869;

    // 0x1816d217d: xor r8, rax
    r8 = v5251;

    // 0x1816d2184: mov rcx, r8
    rcx = v5262;

    // 0x1816d218b: mov r9, r8
    r9 = v5262;

    // 0x1816d219f: mov r15, qword ptr [rbp - 0x38]
    r15 = v3095;

    // 0x1816d21a3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3995;

    // 0x1816d21b9: add rdi, rbx
    rdi = t69;

    // 0x1816d21bc: mov rax, r9
    rax = v5319;

    // 0x1816d21bf: sub rax, rdi
    rax = t70;

    // 0x1816d21cc: add r13, rax
    r13 = t71;

    // 0x1816d21e8: mov r9, qword ptr [rbp - 0x88]
    r9 = v3147;

    // 0x1816d21ef: mov rsi, r9
    rsi = v5391;

    // 0x1816d21f2: xor rsi, rdx
    rsi = v5389;

    // 0x1816d21f9: mov rcx, rsi
    rcx = v5402;

    // 0x1816d2200: mov rax, rsi
    rax = v5402;

    // 0x1816d220a: add r13, rdi
    r13 = v5337;

    // 0x1816d221e: mov rsi, r9
    rsi = v5391;

    // 0x1816d2221: mov r10, r9
    r10 = v5391;

    // 0x1816d2224: xor rsi, rdx
    rsi = v5450;

    // 0x1816d222b: mov rcx, rsi
    rcx = v5463;

    // 0x1816d2232: mov rdi, rsi
    rdi = v5463;

    // 0x1816d2243: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3856;

    // 0x1816d2247: mov r9, qword ptr [rbp - 0x60]
    r9 = v3300;

    // 0x1816d2258: sub r12, r13
    r12 = t72;

    // 0x1816d2276: sete bl
    rbx = t73;

    // 0x1816d2286: mov rsi, r10
    rsi = v5454;

    // 0x1816d2289: mov r15, r10
    r15 = v5454;

    // 0x1816d228c: xor rsi, rdx
    rsi = v5564;

    // 0x1816d2293: mov rcx, rsi
    rcx = v5577;

    // 0x1816d229a: mov rdi, rsi
    rdi = v5577;

    // 0x1816d22ae: mov r8, qword ptr [rbp - 0x30]
    r8 = v4064;

    // 0x1816d22b2: mov r10, qword ptr [rbp - 0x50]
    r10 = v4650;

    // 0x1816d22e6: mov rsi, r15
    rsi = v5568;

    // 0x1816d22e9: xor rsi, rdx
    rsi = v5669;

    // 0x1816d22f0: mov rcx, rsi
    rcx = v5680;

    // 0x1816d22f7: mov rdi, rsi
    rdi = v5680;

    // 0x1816d230b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4350;

    // 0x1816d231a: mov r14d, ebx
    r14 = t74;

    // 0x1816d231d: and r14b, r10b
    r14 = t75;

    // 0x1816d2320: and r14b, r9b
    r14 = t75;

    // 0x1816d2345: mov rsi, r15
    rsi = v5568;

    // 0x1816d2348: xor rsi, rdx
    rsi = v5785;

    // 0x1816d234f: mov rcx, rsi
    rcx = v5796;

    // 0x1816d2356: mov rdi, rsi
    rdi = v5796;

    // 0x1816d2371: mov rax, rdi
    rax = v5836;

    // 0x1816d2374: sub rax, r13
    rax = t76;

    // 0x1816d2377: sub rax, r12
    rax = v5856;

    // 0x1816d2384: add r11, rax
    r11 = t77;

    // 0x1816d2391: mov r10, qword ptr [rbp - 0x68]
    r10 = v3069;

    // 0x1816d2395: mov rsi, r10
    rsi = v5884;

    // 0x1816d2398: xor rsi, rax
    rsi = t78;

    // 0x1816d239b: imul rsi, rax
    rsi = t79;

    // 0x1816d239f: mov rcx, rsi
    rcx = v5895;

    // 0x1816d23a2: shr rcx, 0x3c
    rcx = t80;

    // 0x1816d23a6: mov rdx, rsi
    rdx = v5895;

    // 0x1816d23a9: shr rdx, 0x20
    rdx = t81;

    // 0x1816d23ad: shr rdx, cl
    rdx = t82;

    // 0x1816d23ba: mov rbx, r10
    rbx = v5884;

    // 0x1816d23bd: xor rbx, r9
    rbx = t83;

    // 0x1816d23c0: imul rbx, r9
    rbx = t84;

    // 0x1816d23c4: mov rcx, rbx
    rcx = v5935;

    // 0x1816d23c7: shr rcx, 0x3c
    rcx = t85;

    // 0x1816d23cb: mov r15, rbx
    r15 = v5935;

    // 0x1816d23ce: shr r15, 0x20
    r15 = t86;

    // 0x1816d23d2: shr r15, cl
    r15 = t87;

    // 0x1816d23d5: xor rdx, rsi
    rdx = t88;

    // 0x1816d23d8: imul rdx, rax
    rdx = t89;

    // 0x1816d23dc: xor r15, rbx
    r15 = t90;

    // 0x1816d23df: imul r15, r9
    r15 = t91;

    // 0x1816d23e3: xor r15, rdx
    r15 = t92;

    // 0x1816d23f0: xor rax, r15
    rax = t93;

    // 0x1816d23fd: mov r9, r10
    r9 = v5884;

    // 0x1816d2400: xor r9, rsi
    r9 = t94;

    // 0x1816d2403: imul r9, rsi
    r9 = t95;

    // 0x1816d2407: mov rcx, r9
    rcx = v6013;

    // 0x1816d240a: shr rcx, 0x3c
    rcx = t96;

    // 0x1816d240e: mov rbx, r9
    rbx = v6013;

    // 0x1816d2411: shr rbx, 0x20
    rbx = t97;

    // 0x1816d2415: shr rbx, cl
    rbx = t98;

    // 0x1816d2418: xor rbx, r9
    rbx = t99;

    // 0x1816d241b: imul rbx, rsi
    rbx = t100;

    // 0x1816d241f: xor rbx, rdx
    rbx = t101;

    // 0x1816d242c: xor rsi, rbx
    rsi = t102;

    // 0x1816d2439: mov rbx, r10
    rbx = v5884;

    // 0x1816d243c: xor rbx, r9
    rbx = t103;

    // 0x1816d243f: imul rbx, r9
    rbx = t104;

    // 0x1816d2443: mov rcx, rbx
    rcx = v6080;

    // 0x1816d2446: shr rcx, 0x3c
    rcx = t105;

    // 0x1816d244a: mov r15, rbx
    r15 = v6080;

    // 0x1816d244d: shr r15, 0x20
    r15 = t106;

    // 0x1816d2451: shr r15, cl
    r15 = t107;

    // 0x1816d2454: or rsi, rax
    rsi = t108;

    // 0x1816d2457: xor r15, rbx
    r15 = t109;

    // 0x1816d245a: imul r15, r9
    r15 = t110;

    // 0x1816d245e: xor r15, rdx
    r15 = t111;

    // 0x1816d246b: xor rcx, r15
    rcx = t112;

    // 0x1816d247d: mov r14, qword ptr [rbp - 0x48]
    r14 = v3856;

    // 0x1816d2484: mov r10, qword ptr [rbp - 0x78]
    r10 = v3670;

    // 0x1816d248f: add r15, r13
    r15 = v5431;

    // 0x1816d249c: sub rax, r15
    rax = t113;

    // 0x1816d24ac: or rcx, rsi
    rcx = t114;

    // 0x1816d24af: sete dil
    rdi = t115;

    // 0x1816d24bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3069;

    // 0x1816d24c1: mov r9, rsi
    r9 = v6235;

    // 0x1816d24c4: xor r9, r8
    r9 = t116;

    // 0x1816d24c7: imul r9, r8
    r9 = t117;

    // 0x1816d24cb: mov rcx, r9
    rcx = v6246;

    // 0x1816d24ce: shr rcx, 0x3c
    rcx = t118;

    // 0x1816d24d2: mov rbx, r9
    rbx = v6246;

    // 0x1816d24d5: shr rbx, 0x20
    rbx = t119;

    // 0x1816d24d9: shr rbx, cl
    rbx = t120;

    // 0x1816d24dc: xor rbx, r9
    rbx = t121;

    // 0x1816d24df: imul rbx, r8
    rbx = t122;

    // 0x1816d24e3: xor rbx, rdx
    rbx = t123;

    // 0x1816d24e6: sub rbx, r13
    rbx = t124;

    // 0x1816d24e9: sub rbx, r12
    rbx = v6293;

    // 0x1816d24ec: sub rbx, r11
    rbx = v6301;

    // 0x1816d24ef: sub rbx, rax
    rbx = v6309;

    // 0x1816d24fc: add rcx, rbx
    rcx = t125;

    // 0x1816d24ff: add r15, qword ptr [rbp - 0xa0]
    r15 = t126;

    // 0x1816d2506: add r15, rax
    r15 = v6335;

    // 0x1816d2513: add rax, r15
    rax = t127;

    // 0x1816d251d: mov r8, rdi
    r8 = v6361;

    // 0x1816d2527: add rax, rcx
    rax = v6353;

    // 0x1816d252e: mov rdx, rsi
    rdx = v6235;

    // 0x1816d2531: mov r15, rsi
    r15 = v6235;

    // 0x1816d2534: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3017;

    // 0x1816d253b: sub rdx, rsi
    rdx = t128;

    // 0x1816d253e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5367;

    // 0x1816d2542: or r10, qword ptr [rbp - 0x40]
    r10 = v4935;

    // 0x1816d2546: imul rdx, r10
    rdx = v6410;

    // 0x1816d254a: mov r11, r14
    r11 = v6167;

    // 0x1816d2554: add rdx, rsi
    rdx = t129;

    // 0x1816d2557: and rsi, 0xffffffffffffff00
    rsi = t130;

    // 0x1816d2561: or rax, rsi
    rax = t131;

    // 0x1816d256e: imul rsi, rax
    rsi = t132;

    // 0x1816d2572: sub rax, rdx
    rax = t133;

    // 0x1816d2575: mov r13, qword ptr [rbp - 0x20]
    r13 = v5524;

    // 0x1816d257d: sub rsi, rdx
    rsi = t134;

    // 0x1816d2580: sub rsi, rax
    rsi = v6494;

    // 0x1816d2583: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3108;

    // 0x1816d258a: mov rdi, rbx
    rdi = v6510;

    // 0x1816d258d: sub rdi, rdx
    rdi = t135;

    // 0x1816d2590: sub rdi, rax
    rdi = v6514;

    // 0x1816d2593: add rax, rdx
    rax = v6450;

    // 0x1816d2596: mov r12, qword ptr [rbp - 0x18]
    r12 = v6145;

    // 0x1816d259e: sub rdi, rsi
    rdi = v6522;

    // 0x1816d25a1: add rax, rsi
    rax = v6530;

    // 0x1816d25a4: mov r14, r8
    r14 = v6372;

    // 0x1816d25a7: or r14, qword ptr [rbp - 0x10]
    r14 = v6200;

    // 0x1816d25af: add rax, rdi
    rax = v6552;

    // 0x1816d25b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3043;

    // 0x1816d25b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4869;

    // 0x1816d25c0: sub rdx, rcx
    rdx = t136;

    // 0x1816d25c3: mov rsi, r10
    rsi = v6420;

    // 0x1816d25c6: imul rsi, rdx
    rsi = v6585;

    // 0x1816d25d7: add rcx, rsi
    rcx = t137;

    // 0x1816d25da: sub rdi, rcx
    rdi = t138;

    // 0x1816d25e7: add r8, rdi
    r8 = t139;

    // 0x1816d25ee: add rcx, r8
    rcx = v6608;

    // 0x1816d25f1: add r8, rsi
    r8 = v6595;

    // 0x1816d25f4: sub rdx, r8
    rdx = t140;

    // 0x1816d2601: sub rsi, rcx
    rsi = t141;

    // 0x1816d2608: sub rdx, rsi
    rdx = v6654;

    // 0x1816d260b: add rsi, rcx
    rsi = v6638;

    // 0x1816d2612: add rsi, rdx
    rsi = v6684;

    // 0x1816d2615: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3056;

    // 0x1816d261c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3463;

    // 0x1816d2623: sub rdi, rcx
    rdi = t142;

    // 0x1816d2626: imul rdi, r10
    rdi = v6708;

    // 0x1816d262a: add rdi, rcx
    rdi = t143;

    // 0x1816d262d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3004;

    // 0x1816d2631: mov r9, rcx
    r9 = v6728;

    // 0x1816d2634: sub r9, rdi
    r9 = t144;

    // 0x1816d2637: mov r11, rdi
    r11 = v6720;

    // 0x1816d2648: imul rdi, rcx
    rdi = t145;

    // 0x1816d264c: sub rdi, r11
    rdi = t146;

    // 0x1816d264f: sub rdi, r9
    rdi = v6752;

    // 0x1816d2652: mov r8, r15
    r8 = v6406;

    // 0x1816d2655: sub r8, r11
    r8 = t147;

    // 0x1816d2658: sub r8, r9
    r8 = v6770;

    // 0x1816d265b: add r9, r11
    r9 = v6740;

    // 0x1816d265e: mov r11, r12
    r11 = v6538;

    // 0x1816d2665: sub r8, rdi
    r8 = v6778;

    // 0x1816d2668: add r9, rdi
    r9 = v6786;

    // 0x1816d266f: add r9, r8
    r9 = v6808;

    // 0x1816d2672: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3082;

    // 0x1816d2679: sub rcx, rdi
    rcx = t148;

    // 0x1816d267c: imul rcx, r10
    rcx = v6830;

    // 0x1816d2680: add rcx, rdi
    rcx = t149;

    // 0x1816d2683: or r11, r13
    r11 = v6488;

    // 0x1816d2686: mov rdx, rbx
    rdx = v6510;

    // 0x1816d2689: sub rdx, rcx
    rdx = t150;

    // 0x1816d2690: mov r8, qword ptr [rbp - 0x140]
    r8 = v3134;

    // 0x1816d2697: sub r8, rcx
    r8 = t151;

    // 0x1816d269a: sub r8, rdx
    r8 = v6873;

    // 0x1816d269d: add rdx, rcx
    rdx = v6842;

    // 0x1816d26a4: add rdx, r8
    rdx = v6889;

    // 0x1816d26a7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3121;

    // 0x1816d26ae: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4242;

    // 0x1816d26b5: sub r8, rcx
    r8 = t152;

    // 0x1816d26c2: add rdi, r8
    rdi = t153;

    // 0x1816d26c5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5222;

    // 0x1816d26d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3856;

    // 0x1816d26ea: mov r15, qword ptr [rbp - 0x148]
    r15 = v2673;

    // 0x1816d26f1: mov r13, qword ptr [rbp - 0x28]
    r13 = v6385;

    // 0x1816d270e: setne al
    rax = t154;

    // 0x1816d2711: or al, r8b
    rax = t154;

    // 0x1816d2714: and al, bl
    rax = t155;

    // 0x1816d2716: or r11, r14
    r11 = v6562;

    // 0x1816d271c: or r11, rax
    r11 = v7044;

    // 0x1816d2730: add rax, r11
    rax = v7059;

    // 0x1816d2759: mov r8, qword ptr [rbp - 0x108]
    r8 = v2805;

    // 0x1816d2779: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4805;

    // 0x1816d2780: imul rax, rbx
    rax = t156;

    // 0x1816d2784: sub r8, rax
    r8 = t157;

    // 0x1816d2791: add rsi, r8
    rsi = t158;

    // 0x1816d2794: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3594;

    // 0x1816d279b: add rcx, rsi
    rcx = v7140;

    // 0x1816d279e: imul rcx, r10
    rcx = v7150;

    // 0x1816d27a2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4629;

    // 0x1816d27a9: add rdx, r8
    rdx = t159;

    // 0x1816d27ac: sub rdx, rcx
    rdx = t160;

    // 0x1816d27af: mov r10, rcx
    r10 = v7158;

    // 0x1816d27bc: add rcx, rdx
    rcx = t161;

    // 0x1816d27c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3030;

    // 0x1816d27d4: add rdi, r8
    rdi = t162;

    // 0x1816d27d7: mov r13, qword ptr [rbp - 0x20]
    r13 = v5524;

    // 0x1816d27df: sub rdi, r10
    rdi = t163;

    // 0x1816d27e2: sub rdi, rcx
    rdi = v7214;

    // 0x1816d27ef: add r8, rdi
    r8 = t164;

    // 0x1816d27f2: add rsi, qword ptr [rbp - 0x88]
    rsi = v7140;

    // 0x1816d27f9: mov r11, qword ptr [rbp - 0x18]
    r11 = v6145;

    // 0x1816d2801: sub rsi, r10
    rsi = t165;

    // 0x1816d2804: sub rsi, rcx
    rsi = v7254;

    // 0x1816d2807: sub rsi, r8
    rsi = v7262;

    // 0x1816d280e: add rax, r9
    rax = t166;

    // 0x1816d2811: add rax, r10
    rax = t167;

    // 0x1816d2814: add rax, rcx
    rax = v7290;

    // 0x1816d2817: add rax, r8
    rax = v7298;

    // 0x1816d2824: add rcx, rax
    rcx = t168;

    // 0x1816d2827: add rcx, rsi
    rcx = v7316;

    // 0x1816d2831: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3173;

    // 0x1816d2849: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3160;

    // 0x1816d2863: mov rax, qword ptr [rbp - 0x90]
    rax = v2864;

    // 0x1816d286a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3670;

    // 0x1816d2870: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3300;

    // 0x1816d28a4: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6361;

    // 0x1816d28b3: mov rax, rcx
    rax = v7482;

    // 0x1816d28b6: mul rdx
    rax = v7367;

    // 0x1816d28b9: imul rsi, rcx
    rsi = v7375;

    // 0x1816d28bd: add rdx, rsi
    rdx = v7496;

    // 0x1816d28e6: add rax, qword ptr [rbp - 0x110]
    rax = t169;

    // 0x1816d28ed: imul rax, rbx
    rax = t170;

    // 0x1816d28f1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5836;

    // 0x1816d28f8: sub rdx, rax
    rdx = t171;

    // 0x1816d28fb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x1816d2902: add rax, rsi
    rax = t172;

    // 0x1816d290f: sub rcx, rax
    rcx = t173;

    // 0x1816d2912: mov r8, qword ptr [rbp - 0x38]
    r8 = v5367;

    // 0x1816d291a: sub rdx, rcx
    rdx = v7562;

    // 0x1816d291d: mov r9, rdx
    r9 = v7596;

    // 0x1816d292a: add rdx, r9
    rdx = t174;

    // 0x1816d292d: add rcx, rax
    rcx = v7572;

    // 0x1816d293a: add rax, rcx
    rax = t175;

    // 0x1816d2941: add rax, rdx
    rax = v7626;

    // 0x1816d296d: imul rax, rbx
    rax = t176;

    // 0x1816d297b: imul rdx, rbx
    rdx = t177;

    // 0x1816d2989: add rcx, rdx
    rcx = t178;

    // 0x1816d298c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7700;

    // 0x1816d2991: sub rdx, rcx
    rdx = t179;

    // 0x1816d299e: add rsi, rdx
    rsi = t180;

    // 0x1816d29a5: sub rdx, rsi
    rdx = v7712;

    // 0x1816d29b2: add rdi, rdx
    rdi = t181;

    // 0x1816d29b9: sub rdx, rdi
    rdx = v7734;

    // 0x1816d29c6: add r8, rdx
    r8 = t182;

    // 0x1816d29cd: sub rdx, r8
    rdx = v7756;

    // 0x1816d29da: add r9, rdx
    r9 = t183;

    // 0x1816d29e2: sub rdx, r9
    rdx = v7778;

    // 0x1816d29ef: add r10, rdx
    r10 = t184;

    // 0x1816d29f6: add rax, r12
    rax = t185;

    // 0x1816d29f9: add rax, rcx
    rax = t186;

    // 0x1816d29fc: add rax, rsi
    rax = v7830;

    // 0x1816d29ff: add rax, rdi
    rax = v7838;

    // 0x1816d2a02: add rax, r8
    rax = v7846;

    // 0x1816d2a05: add rax, r9
    rax = v7854;

    // 0x1816d2a08: add rax, r10
    rax = v7862;

    // 0x1816d2a15: add rcx, rax
    rcx = t187;

    // 0x1816d2a18: add rcx, qword ptr [rbp - 0x28]
    rcx = t188;

    // 0x1816d2a1c: mov r12, r15
    r12 = v6962;

    // 0x1816d2a26: pop rbp
    rbp = v2057;

    // 0x180403f04: mov rsp, r12
    rsp = v7896;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6573;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6696;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6820;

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
    r9 = v6901;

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
    rsi = v7067;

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
    rax = v7324;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7930;

    // 0x180019c53: mov rbp, rdx
    rbp = v7940;

    // 0x180019c56: mov rsi, rcx
    rsi = v7938;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5711;

    // 0x180019c6b: mov rdi, r9
    rdi = v7952;

    // 0x180019c6e: imul rdi, rdx
    rdi = t189;

    // 0x180019c72: mov r8, rdi
    r8 = v8118;

    // 0x180019c75: shr r8, 0x20
    r8 = t190;

    // 0x180019c79: mov rcx, rdi
    rcx = v8118;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t191;

    // 0x180019c80: shr r8, cl
    r8 = t192;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8157;

    // 0x180019c97: sub rcx, r12
    rcx = v8159;

    // 0x180019ca3: xor rdi, r8
    rdi = t193;

    // 0x180019ca6: imul rdi, rdx
    rdi = t194;

    // 0x180019caa: xor rdi, r9
    rdi = t195;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8155;

    // 0x180019cb8: sub rcx, r13
    rcx = v8209;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8112;

    // 0x180019cc4: sub rax, r13
    rax = v8157;

    // 0x180019cd1: imul rcx, rdi
    rcx = t196;

    // 0x180019cdf: xor r15, rcx
    r15 = t197;

    // 0x180019ce7: mov rbp, rax
    rbp = v8232;

    // 0x180019cea: mov ecx, r15d
    rcx = t198;

    // 0x180019cfa: imul rcx, rdi
    rcx = t199;

    // 0x180019d08: xor rdx, rcx
    rdx = t200;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8286;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8293;

    // 0x180019d11: add rbp, rax
    rbp = v8232;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8230;

    // 0x180019d23: cmova rbp, rdx
    rbp = t201;

    // 0x180019d31: imul rax, rdi
    rax = t202;

    // 0x180019d44: xor rcx, r9
    rcx = t203;

    // 0x180019d47: xor rcx, rax
    rcx = t204;

    // 0x180019d54: imul rax, rdi
    rax = t205;

    // 0x180019d5f: sub r8, rax
    r8 = t206;

    // 0x180019d62: mov rdx, rbp
    rdx = v8339;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t207;
    *(uint8_t*)0x7fff001fee4e = t208;
    *(uint8_t*)0x7fff001fee4d = t209;
    *(uint8_t*)0x7fff001fee4c = t210;
    *(uint8_t*)0x7fff001fee4b = t211;
    *(uint8_t*)0x7fff001fee4a = t212;
    *(uint8_t*)0x7fff001fee49 = t213;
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
    *(uint8_t*)0x7fff001fee7f = t214;
    *(uint8_t*)0x7fff001fee7e = t215;
    *(uint8_t*)0x7fff001fee7d = t216;
    *(uint8_t*)0x7fff001fee7c = t217;
    *(uint8_t*)0x7fff001fee7b = t218;
    *(uint8_t*)0x7fff001fee7a = t219;
    *(uint8_t*)0x7fff001fee79 = t220;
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
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001feebf = t228;
    *(uint8_t*)0x7fff001feebe = t229;
    *(uint8_t*)0x7fff001feebd = t230;
    *(uint8_t*)0x7fff001feebc = t231;
    *(uint8_t*)0x7fff001feebb = t232;
    *(uint8_t*)0x7fff001feeba = t233;
    *(uint8_t*)0x7fff001feeb9 = t234;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t235;
    *(uint8_t*)0x7fff001feec6 = t236;
    *(uint8_t*)0x7fff001feec5 = t237;
    *(uint8_t*)0x7fff001feec4 = t238;
    *(uint8_t*)0x7fff001feec3 = t239;
    *(uint8_t*)0x7fff001feec2 = t240;
    *(uint8_t*)0x7fff001feec1 = t241;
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
    *(uint8_t*)0x7fff001feee7 = t242;
    *(uint8_t*)0x7fff001feee6 = t243;
    *(uint8_t*)0x7fff001feee5 = t244;
    *(uint8_t*)0x7fff001feee4 = t245;
    *(uint8_t*)0x7fff001feee3 = t246;
    *(uint8_t*)0x7fff001feee2 = t247;
    *(uint8_t*)0x7fff001feee1 = t248;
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
    *(uint8_t*)0x7fff001feeff = t249;
    *(uint8_t*)0x7fff001feefe = t250;
    *(uint8_t*)0x7fff001feefd = t251;
    *(uint8_t*)0x7fff001feefc = t252;
    *(uint8_t*)0x7fff001feefb = t253;
    *(uint8_t*)0x7fff001feefa = t254;
    *(uint8_t*)0x7fff001feef9 = t255;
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
    *(uint8_t*)0x7fff001fef0f = t256;
    *(uint8_t*)0x7fff001fef0e = t257;
    *(uint8_t*)0x7fff001fef0d = t258;
    *(uint8_t*)0x7fff001fef0c = t259;
    *(uint8_t*)0x7fff001fef0b = t260;
    *(uint8_t*)0x7fff001fef0a = t261;
    *(uint8_t*)0x7fff001fef09 = t262;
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
    *(uint8_t*)0x7fff001fef37 = t263;
    *(uint8_t*)0x7fff001fef36 = t264;
    *(uint8_t*)0x7fff001fef35 = t265;
    *(uint8_t*)0x7fff001fef34 = t266;
    *(uint8_t*)0x7fff001fef33 = t267;
    *(uint8_t*)0x7fff001fef32 = t268;
    *(uint8_t*)0x7fff001fef31 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef7f = t277;
    *(uint8_t*)0x7fff001fef7e = t278;
    *(uint8_t*)0x7fff001fef7d = t279;
    *(uint8_t*)0x7fff001fef7c = t280;
    *(uint8_t*)0x7fff001fef7b = t281;
    *(uint8_t*)0x7fff001fef7a = t282;
    *(uint8_t*)0x7fff001fef79 = t283;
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
    *(uint8_t*)0x7fff001fefbf = t284;
    *(uint8_t*)0x7fff001fefbe = t285;
    *(uint8_t*)0x7fff001fefbd = t286;
    *(uint8_t*)0x7fff001fefbc = t287;
    *(uint8_t*)0x7fff001fefbb = t288;
    *(uint8_t*)0x7fff001fefba = t289;
    *(uint8_t*)0x7fff001fefb9 = t290;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180406791: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f4e1e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f4e1f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816d1913: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816d1922: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x2b;
    *(uint8_t*)0x7fff001fed96 = 0x84;
    *(uint8_t*)0x7fff001fed95 = 0x51;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0xbd;
    *(uint8_t*)0x7fff001fed91 = 0x87;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1816d1949: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf0;
    *(uint8_t*)0x7fff001fece6 = 0xe4;
    *(uint8_t*)0x7fff001fece5 = 0x48;
    *(uint8_t*)0x7fff001fece4 = 0x8b;
    *(uint8_t*)0x7fff001fece3 = 0xad;
    *(uint8_t*)0x7fff001fece2 = 0xdf;
    *(uint8_t*)0x7fff001fece1 = 0x79;
    *(uint64_t*)0x7fff001fece0 = v2811;

    // 0x1816d195a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e9bbe3f02b22513;

    // 0x1816d1961: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1816d1971: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e9bbe3f02b22514;

    // 0x1816d197a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2864;

    // 0x1816d19b8: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xe6;
    *(uint8_t*)0x7fff001fecce = 0x5e;
    *(uint8_t*)0x7fff001feccd = 0xef;
    *(uint8_t*)0x7fff001feccc = 0x5;
    *(uint8_t*)0x7fff001feccb = 0xfd;
    *(uint8_t*)0x7fff001fecca = 0xee;
    *(uint8_t*)0x7fff001fecc9 = 0x5;
    *(uint64_t*)0x7fff001fecc8 = v2933;

    // 0x1816d19ce: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x8f;
    *(uint8_t*)0x7fff001fecc6 = 0x9a;
    *(uint8_t*)0x7fff001fecc5 = 0xc9;
    *(uint8_t*)0x7fff001fecc4 = 0xa0;
    *(uint8_t*)0x7fff001fecc3 = 0xce;
    *(uint8_t*)0x7fff001fecc2 = 0xda;
    *(uint8_t*)0x7fff001fecc1 = 0xd3;
    *(uint64_t*)0x7fff001fecc0 = v2960;

    // 0x1816d19d9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2979;

    // 0x1816d19f3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t291;
    *(uint8_t*)0x7fff001fedb6 = t292;
    *(uint8_t*)0x7fff001fedb5 = t293;
    *(uint8_t*)0x7fff001fedb4 = t294;
    *(uint8_t*)0x7fff001fedb3 = t295;
    *(uint8_t*)0x7fff001fedb2 = t296;
    *(uint8_t*)0x7fff001fedb1 = t297;
    *(uint64_t*)0x7fff001fedb0 = v3004;

    // 0x1816d19fc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t298;
    *(uint8_t*)0x7fff001fed1e = t299;
    *(uint8_t*)0x7fff001fed1d = t300;
    *(uint8_t*)0x7fff001fed1c = t301;
    *(uint8_t*)0x7fff001fed1b = t302;
    *(uint8_t*)0x7fff001fed1a = t303;
    *(uint8_t*)0x7fff001fed19 = t304;
    *(uint64_t*)0x7fff001fed18 = v3017;

    // 0x1816d1a08: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3030;

    // 0x1816d1a14: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t305;
    *(uint8_t*)0x7fff001fed0e = t306;
    *(uint8_t*)0x7fff001fed0d = t307;
    *(uint8_t*)0x7fff001fed0c = t308;
    *(uint8_t*)0x7fff001fed0b = t309;
    *(uint8_t*)0x7fff001fed0a = t310;
    *(uint8_t*)0x7fff001fed09 = t311;
    *(uint64_t*)0x7fff001fed08 = v3043;

    // 0x1816d1a23: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t312;
    *(uint8_t*)0x7fff001fed06 = t313;
    *(uint8_t*)0x7fff001fed05 = t314;
    *(uint8_t*)0x7fff001fed04 = t315;
    *(uint8_t*)0x7fff001fed03 = t316;
    *(uint8_t*)0x7fff001fed02 = t317;
    *(uint8_t*)0x7fff001fed01 = t318;
    *(uint64_t*)0x7fff001fed00 = v3056;

    // 0x1816d1a32: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t319;
    *(uint8_t*)0x7fff001fedce = t320;
    *(uint8_t*)0x7fff001fedcd = t321;
    *(uint8_t*)0x7fff001fedcc = t322;
    *(uint8_t*)0x7fff001fedcb = t323;
    *(uint8_t*)0x7fff001fedca = t324;
    *(uint8_t*)0x7fff001fedc9 = t325;
    *(uint64_t*)0x7fff001fedc8 = v3069;

    // 0x1816d1a3e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t326;
    *(uint8_t*)0x7fff001fecfe = t327;
    *(uint8_t*)0x7fff001fecfd = t328;
    *(uint8_t*)0x7fff001fecfc = t329;
    *(uint8_t*)0x7fff001fecfb = t330;
    *(uint8_t*)0x7fff001fecfa = t331;
    *(uint8_t*)0x7fff001fecf9 = t332;
    *(uint64_t*)0x7fff001fecf8 = v3082;

    // 0x1816d1a4d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t333;
    *(uint8_t*)0x7fff001fedfe = t334;
    *(uint8_t*)0x7fff001fedfd = t335;
    *(uint8_t*)0x7fff001fedfc = t336;
    *(uint8_t*)0x7fff001fedfb = t337;
    *(uint8_t*)0x7fff001fedfa = t338;
    *(uint8_t*)0x7fff001fedf9 = t339;
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x1816d1a59: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3108;

    // 0x1816d1a68: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t340;
    *(uint8_t*)0x7fff001fed86 = t341;
    *(uint8_t*)0x7fff001fed85 = t342;
    *(uint8_t*)0x7fff001fed84 = t343;
    *(uint8_t*)0x7fff001fed83 = t344;
    *(uint8_t*)0x7fff001fed82 = t345;
    *(uint8_t*)0x7fff001fed81 = t346;
    *(uint64_t*)0x7fff001fed80 = v3121;

    // 0x1816d1a77: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t347;
    *(uint8_t*)0x7fff001fecf6 = t348;
    *(uint8_t*)0x7fff001fecf5 = t349;
    *(uint8_t*)0x7fff001fecf4 = t350;
    *(uint8_t*)0x7fff001fecf3 = t351;
    *(uint8_t*)0x7fff001fecf2 = t352;
    *(uint8_t*)0x7fff001fecf1 = t353;
    *(uint64_t*)0x7fff001fecf0 = v3134;

    // 0x1816d1a86: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3147;

    // 0x1816d1a95: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3160;

    // 0x1816d1aa4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3173;

    // 0x1816d1aab: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1816d1ac4: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x8f9ac9a0cedad300;

    // 0x1816d1ae9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v3241;

    // 0x1816d1b04: cmp r10, r9
    *(bytes<0>*)<sym> = 0xfd6f111012a6b487;

    // 0x1816d1b18: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xfd6f111012a6b488;

    // 0x1816d1b25: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3300;

    // 0x1816d1b3c: mov r9d, r14d
    *(bytes<0>*)<sym> = t361;

    // 0x1816d1bc6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf1;
    *(uint64_t*)0x7fff001fed98 = v3463;

    // 0x1816d1bd1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3482;

    // 0x1816d1bf1: cmp r11d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1816d1bfd: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d1c0d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3594;

    // 0x1816d1c48: cmp r12, r9
    *(bytes<0>*)<sym> = 0xc09128a33238cda4;

    // 0x1816d1c6c: cmp r9, rax
    *(bytes<0>*)<sym> = t362;

    // 0x1816d1c6f: adc r14d, 0
    *(bytes<0>*)<sym> = t363;

    // 0x1816d1cc1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3835;

    // 0x1816d1ce5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3875;

    // 0x1816d1d13: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3935;

    // 0x1816d1d41: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3995;

    // 0x1816d1d69: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1816d1d73: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xa2;
    *(uint8_t*)0x7fff001fee06 = 0x9b;
    *(uint8_t*)0x7fff001fee05 = 0x2;
    *(uint8_t*)0x7fff001fee04 = 0xe2;
    *(uint64_t*)0x7fff001fee00 = v4064;

    // 0x1816d1dfa: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3670;

    // 0x1816d1e12: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x57;
    *(uint8_t*)0x7fff001fed36 = 0x42;
    *(uint8_t*)0x7fff001fed35 = 0x7b;
    *(uint8_t*)0x7fff001fed34 = 0xf;
    *(uint8_t*)0x7fff001fed33 = 0x15;
    *(uint8_t*)0x7fff001fed32 = 0xd8;
    *(uint8_t*)0x7fff001fed31 = 0x2a;
    *(uint64_t*)0x7fff001fed30 = v4242;

    // 0x1816d1e5f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4350;

    // 0x1816d1f47: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x8b;
    *(uint8_t*)0x7fff001fedee = 0x67;
    *(uint8_t*)0x7fff001feded = 0xc6;
    *(uint8_t*)0x7fff001fedec = 0x54;
    *(uint8_t*)0x7fff001fedeb = 0xaa;
    *(uint8_t*)0x7fff001fedea = 0xe8;
    *(uint8_t*)0x7fff001fede9 = 0xfb;
    *(uint64_t*)0x7fff001fede8 = v3856;

    // 0x1816d1f52: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xc6;
    *(uint8_t*)0x7fff001fed3e = 0x36;
    *(uint8_t*)0x7fff001fed3d = 0x8d;
    *(uint8_t*)0x7fff001fed3c = 0x98;
    *(uint8_t*)0x7fff001fed3b = 0xe;
    *(uint8_t*)0x7fff001fed3a = 0x9f;
    *(uint8_t*)0x7fff001fed39 = 0x9e;
    *(uint64_t*)0x7fff001fed38 = v4629;

    // 0x1816d1f66: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xd7;
    *(uint8_t*)0x7fff001fede6 = 0xa3;
    *(uint8_t*)0x7fff001fede5 = 0xb1;
    *(uint8_t*)0x7fff001fede4 = 0x6a;
    *(uint64_t*)0x7fff001fede0 = v4650;

    // 0x1816d1f70: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t364;
    *(uint8_t*)0x7fff001fed26 = t365;
    *(uint8_t*)0x7fff001fed25 = t366;
    *(uint8_t*)0x7fff001fed24 = t367;
    *(uint8_t*)0x7fff001fed23 = t368;
    *(uint8_t*)0x7fff001fed22 = t369;
    *(uint8_t*)0x7fff001fed21 = t370;
    *(uint64_t*)0x7fff001fed20 = v4671;

    // 0x1816d1fc6: cmp r11, rax
    *(bytes<0>*)<sym> = t371;

    // 0x1816d1fdb: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint32_t*)0x7fff001ff120 = 0x0;

    // 0x1816d1ff6: and r9d, esi
    *(bytes<0>*)<sym> = t372;

    // 0x1816d1ff9: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t373;
    *(uint8_t*)0x7fff001fed46 = t374;
    *(uint8_t*)0x7fff001fed45 = t375;
    *(uint8_t*)0x7fff001fed44 = t376;
    *(uint8_t*)0x7fff001fed43 = t377;
    *(uint8_t*)0x7fff001fed42 = t378;
    *(uint8_t*)0x7fff001fed41 = t379;
    *(uint64_t*)0x7fff001fed40 = v4805;

    // 0x1816d2068: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4935;

    // 0x1816d208f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x36;
    *(uint8_t*)0x7fff001fed4e = 0x45;
    *(uint8_t*)0x7fff001fed4d = 0xce;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0x4a;
    *(uint8_t*)0x7fff001fed4a = 0x7b;
    *(uint8_t*)0x7fff001fed49 = 0x49;
    *(uint64_t*)0x7fff001fed48 = v4983;

    // 0x1816d209c: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1816d20d6: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001feca0 = v5054;

    // 0x1816d20f1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xee;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0xab;
    *(uint8_t*)0x7fff001fed54 = 0x3d;
    *(uint8_t*)0x7fff001fed53 = 0xf5;
    *(uint8_t*)0x7fff001fed52 = 0xa0;
    *(uint8_t*)0x7fff001fed51 = 0xb4;
    *(uint64_t*)0x7fff001fed50 = v5089;

    // 0x1816d20fc: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1816d210d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4869;

    // 0x1816d213a: mov qword ptr [rcx + r13], r15
    *(uint64_t*)0x7fff001feca0 = v5054;

    // 0x1816d2160: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe2;
    *(uint8_t*)0x7fff001fed5e = 0x80;
    *(uint8_t*)0x7fff001fed5d = 0xde;
    *(uint8_t*)0x7fff001fed5c = 0x99;
    *(uint8_t*)0x7fff001fed5b = 0x8c;
    *(uint8_t*)0x7fff001fed5a = 0x9f;
    *(uint8_t*)0x7fff001fed59 = 0x8a;
    *(uint64_t*)0x7fff001fed58 = v5222;

    // 0x1816d216d: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1816d21a7: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001feca7 = t380;
    *(uint8_t*)0x7fff001feca6 = t381;
    *(uint8_t*)0x7fff001feca5 = t382;
    *(uint8_t*)0x7fff001feca4 = t383;
    *(uint8_t*)0x7fff001feca3 = t384;
    *(uint8_t*)0x7fff001feca2 = t385;
    *(uint8_t*)0x7fff001feca1 = t386;
    *(uint64_t*)0x7fff001feca0 = v5293;

    // 0x1816d21b5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0xdb;
    *(uint8_t*)0x7fff001feddd = 0x46;
    *(uint8_t*)0x7fff001feddc = 0x3c;
    *(uint8_t*)0x7fff001feddb = 0xa8;
    *(uint8_t*)0x7fff001fedda = 0x67;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v5319;

    // 0x1816d21d6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5367;

    // 0x1816d225e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5524;

    // 0x1816d2273: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb3094204dd903164;

    // 0x1816d2279: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816d22b6: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001feca7 = 0xd7;
    *(uint8_t*)0x7fff001feca6 = 0xa3;
    *(uint8_t*)0x7fff001feca5 = 0xb1;
    *(uint8_t*)0x7fff001feca4 = 0x6a;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x52;
    *(uint8_t*)0x7fff001feca1 = 0x5;
    *(uint64_t*)0x7fff001feca0 = v5610;

    // 0x1816d22d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5d54e8358c88b65;

    // 0x1816d22d9: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1816d230f: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5711;

    // 0x1816d231a: mov r14d, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x1816d2332: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2ec873d9f76f6772;

    // 0x1816d2338: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1816d236a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x61;
    *(uint8_t*)0x7fff001fed76 = 0xf2;
    *(uint8_t*)0x7fff001fed75 = 0xa3;
    *(uint8_t*)0x7fff001fed74 = 0xe1;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v5836;

    // 0x1816d2475: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6145;

    // 0x1816d24a2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6200;

    // 0x1816d2520: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6361;

    // 0x1816d252a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t388;
    *(uint8_t*)0x7fff001fee0e = t389;
    *(uint8_t*)0x7fff001fee0d = t390;
    *(uint8_t*)0x7fff001fee0c = t391;
    *(uint8_t*)0x7fff001fee0b = t392;
    *(uint8_t*)0x7fff001fee0a = t393;
    *(uint8_t*)0x7fff001fee09 = t394;
    *(uint64_t*)0x7fff001fee08 = v6385;

    // 0x1816d26f5: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t395;
    *(uint8_t*)0x7fff001fee46 = t396;
    *(uint8_t*)0x7fff001fee45 = t397;
    *(uint8_t*)0x7fff001fee44 = t398;
    *(uint8_t*)0x7fff001fee43 = t399;
    *(uint8_t*)0x7fff001fee42 = t400;
    *(uint8_t*)0x7fff001fee41 = t401;
    *(uint64_t*)0x7fff001fee40 = v6964;

    // 0x1816d26f8: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t402;
    *(uint8_t*)0x7fff001fee7e = t403;
    *(uint8_t*)0x7fff001fee7d = t404;
    *(uint8_t*)0x7fff001fee7c = t405;
    *(uint8_t*)0x7fff001fee7b = t406;
    *(uint8_t*)0x7fff001fee7a = t407;
    *(uint8_t*)0x7fff001fee79 = t408;
    *(uint64_t*)0x7fff001fee78 = v6573;

    // 0x1816d26fc: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t409;
    *(uint8_t*)0x7fff001feebe = t410;
    *(uint8_t*)0x7fff001feebd = t411;
    *(uint8_t*)0x7fff001feebc = t412;
    *(uint8_t*)0x7fff001feebb = t413;
    *(uint8_t*)0x7fff001feeba = t414;
    *(uint8_t*)0x7fff001feeb9 = t415;
    *(uint64_t*)0x7fff001feeb8 = v6696;

    // 0x1816d2700: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t416;
    *(uint8_t*)0x7fff001feec6 = t417;
    *(uint8_t*)0x7fff001feec5 = t418;
    *(uint8_t*)0x7fff001feec4 = t419;
    *(uint8_t*)0x7fff001feec3 = t420;
    *(uint8_t*)0x7fff001feec2 = t421;
    *(uint8_t*)0x7fff001feec1 = t422;
    *(uint64_t*)0x7fff001feec0 = v6820;

    // 0x1816d2707: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t423;
    *(uint8_t*)0x7fff001fef0e = t424;
    *(uint8_t*)0x7fff001fef0d = t425;
    *(uint8_t*)0x7fff001fef0c = t426;
    *(uint8_t*)0x7fff001fef0b = t427;
    *(uint8_t*)0x7fff001fef0a = t428;
    *(uint8_t*)0x7fff001fef09 = t429;
    *(uint64_t*)0x7fff001fef08 = v6901;

    // 0x1816d2733: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7067;

    // 0x1816d282a: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t430;
    *(uint8_t*)0x7fff001fefb6 = t431;
    *(uint8_t*)0x7fff001fefb5 = t432;
    *(uint8_t*)0x7fff001fefb4 = t433;
    *(uint8_t*)0x7fff001fefb3 = t434;
    *(uint8_t*)0x7fff001fefb2 = t435;
    *(uint8_t*)0x7fff001fefb1 = t436;
    *(uint64_t*)0x7fff001fefb0 = v7324;

    // 0x1816d28ce: mov qword ptr [r15 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7508;

    // 0x1816d28d5: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7516;

    // 0x1816d2944: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t437;
    *(uint8_t*)0x7fff001fefde = t438;
    *(uint8_t*)0x7fff001fefdd = t439;
    *(uint8_t*)0x7fff001fefdc = t440;
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint64_t*)0x7fff001fefd8 = v7638;

    // 0x1816d295c: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7667;

    // 0x180403f07: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x180403f0c;

    // 0x180403f14: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x180403f19;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t444;
    *(uint8_t*)0x7fff001feff6 = t445;
    *(uint8_t*)0x7fff001feff5 = t446;
    *(uint8_t*)0x7fff001feff4 = t447;
    *(uint8_t*)0x7fff001feff3 = t448;
    *(uint8_t*)0x7fff001feff2 = t449;
    *(uint8_t*)0x7fff001feff1 = t450;
    *(uint64_t*)0x7fff001feff0 = v7946;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t451;
    *(uint8_t*)0x7fff001fefee = t452;
    *(uint8_t*)0x7fff001fefed = t453;
    *(uint8_t*)0x7fff001fefec = t454;
    *(uint8_t*)0x7fff001fefeb = t455;
    *(uint8_t*)0x7fff001fefea = t456;
    *(uint8_t*)0x7fff001fefe9 = t457;
    *(uint64_t*)0x7fff001fefe8 = v7950;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t458;
    *(uint8_t*)0x7fff001fefe6 = t459;
    *(uint8_t*)0x7fff001fefe5 = t460;
    *(uint8_t*)0x7fff001fefe4 = t461;
    *(uint8_t*)0x7fff001fefe3 = t462;
    *(uint8_t*)0x7fff001fefe2 = t463;
    *(uint8_t*)0x7fff001fefe1 = t464;
    *(uint64_t*)0x7fff001fefe0 = v7970;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7960;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7966;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t465;
    *(uint8_t*)0x7fff001fefce = t466;
    *(uint8_t*)0x7fff001fefcd = t467;
    *(uint8_t*)0x7fff001fefcc = t468;
    *(uint8_t*)0x7fff001fefcb = t469;
    *(uint8_t*)0x7fff001fefca = t470;
    *(uint8_t*)0x7fff001fefc9 = t471;
    *(uint64_t*)0x7fff001fefc8 = v7924;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t472;
    *(uint8_t*)0x7fff001fefc6 = t473;
    *(uint8_t*)0x7fff001fefc5 = t474;
    *(uint8_t*)0x7fff001fefc4 = t475;
    *(uint8_t*)0x7fff001fefc3 = t476;
    *(uint8_t*)0x7fff001fefc2 = t477;
    *(uint8_t*)0x7fff001fefc1 = t478;
    *(uint64_t*)0x7fff001fefc0 = v7980;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t479;
    *(uint8_t*)0x7fff001fefbe = t480;
    *(uint8_t*)0x7fff001fefbd = t481;
    *(uint8_t*)0x7fff001fefbc = t482;
    *(uint8_t*)0x7fff001fefbb = t483;
    *(uint8_t*)0x7fff001fefba = t484;
    *(uint8_t*)0x7fff001fefb9 = t485;
    *(uint64_t*)0x7fff001fefb8 = v7958;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8112;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8112;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v8106;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8211;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t493;
    *(uint8_t*)0x7fff001fef86 = t494;
    *(uint8_t*)0x7fff001fef85 = t495;
    *(uint8_t*)0x7fff001fef84 = t496;
    *(uint8_t*)0x7fff001fef83 = t497;
    *(uint8_t*)0x7fff001fef82 = t498;
    *(uint8_t*)0x7fff001fef81 = t499;
    *(uint64_t*)0x7fff001fef80 = v8108;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t500;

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
    *(uint64_t*)0x7fff001fefa8 = v8230;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t502;
    *(uint8_t*)0x7fff001fefa6 = t503;
    *(uint8_t*)0x7fff001fefa5 = t504;
    *(uint8_t*)0x7fff001fefa4 = t505;
    *(uint8_t*)0x7fff001fefa3 = t506;
    *(uint8_t*)0x7fff001fefa2 = t507;
    *(uint8_t*)0x7fff001fefa1 = t508;
    *(uint64_t*)0x7fff001fefa0 = v7952;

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
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;
```
