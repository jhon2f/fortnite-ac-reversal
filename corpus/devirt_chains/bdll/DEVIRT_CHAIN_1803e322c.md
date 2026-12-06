# Devirtualized pseudocode — chain bdll_1803e322c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e322c` |
| seed | `0x6e6c5b11a5916f6f` |
| insns_emulated | `3742` |
| expected_insns | `1007` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efab263` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 6576 |
| stmts after lifting | 2460 |
| constant-only writes before fold | 1307 |
| constant-only writes after fold  | 1307 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x600000000400
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efab265
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = (v3197 + v3233)
    t3 = zext<?>(v3335)
    t4 = concat(extract<63:8>(v3336), 0x1)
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
   t17 = (v3741 - v3649)
   t18 = (v3614 + v3623)
   t19 = (v3757 + v3649)
   t20 = (v3765 + v3773)
   t21 = (v3233 + v3121)
   t22 = (v4282 - v4278)
   t23 = (v4298 - v4278)
   t24 = (v4300 - v4316)
   t25 = (v4308 + v4316)
   t26 = (v4336 + v4328)
   t27 = (v4338 + v4346)
   t28 = (v4373 ^ v4369)
   t29 = (v4375 * v4369)
   t30 = (v4386 >> 0x3c)
   t31 = (v4395 >> 0x20)
   t32 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t33 = (v4404 ^ v4382)
   t34 = (v4422 ^ v4420)
   t35 = (v4424 * v4420)
   t36 = (v4435 >> 0x3c)
   t37 = (v4444 >> 0x20)
   t38 = (v4446 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
   t39 = (v4418 * v4369)
   t40 = (v4453 ^ v4431)
   t41 = (v4464 * v4420)
   t42 = (v4477 ^ v4475)
   t43 = (v4479 * v4475)
   t44 = (v4490 >> 0x3c)
   t45 = (v4499 >> 0x20)
   t46 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t47 = (v4508 ^ v4486)
   t48 = (v4515 * v4475)
   t49 = (v4522 ^ v4471)
   t50 = (v4533 ^ v4526)
   t51 = (v4544 ^ v4542)
   t52 = (v4546 * v4542)
   t53 = (v4557 >> 0x3c)
   t54 = (v4566 >> 0x20)
   t55 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t56 = (v4575 ^ v4553)
   t57 = (v4582 * v4542)
   t58 = (v4589 ^ v4471)
   t59 = (v4600 ^ v4593)
   t60 = (v4669 ^ v4471)
   t61 = (v4689 + v4671)
   t62 = (v4602 | v4535)
   t63 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t64 = (v4717 ^ v4715)
   t65 = (v4719 * v4715)
   t66 = (v4730 >> 0x3c)
   t67 = (v4739 >> 0x20)
   t68 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t69 = (v4748 ^ v4726)
   t70 = (v4755 * v4715)
   t71 = (v4762 ^ v4471)
   t72 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4804)
   t74 = (v4691 * v4805)
   t75 = (v4953 - v4929)
   t76 = (v4963 + v4929)
   t77 = (v5345 - v5337)
   t78 = (v5355 + v5347)
   t79 = (v5514 - v5431)
   t80 = concat(extract<63:8>(v4929), 0x0)
   t81 = zext<?>(v5735)
   t82 = concat(extract<63:8>(v5736), 0x0)
   t83 = (v5854 - v5431)
   t84 = (v5856 - v5537)
   t85 = (v5872 + v5864)
   t86 = (v5886 ^ v5882)
   t87 = (v5888 * v5882)
   t88 = (v5899 >> 0x3c)
   t89 = (v5908 >> 0x20)
   t90 = (v5910 >> (zext<64>(extract<7:0>(v5901)) & 0x3f))
   t91 = (v5926 ^ v5924)
   t92 = (v5928 * v5924)
   t93 = (v5939 >> 0x3c)
   t94 = (v5948 >> 0x20)
   t95 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
   t96 = (v5917 ^ v5895)
   t97 = (v5964 * v5882)
   t98 = (v5957 ^ v5935)
   t99 = (v5975 * v5924)
  t100 = (v5982 ^ v5971)
  t101 = (v5993 ^ v5986)
  t102 = (v6004 ^ v6002)
  t103 = (v6006 * v6002)
  t104 = (v6017 >> 0x3c)
  t105 = (v6026 >> 0x20)
  t106 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
  t107 = (v6035 ^ v6013)
  t108 = (v6042 * v6002)
  t109 = (v6049 ^ v5971)
  t110 = (v6060 ^ v6053)
  t111 = (v6071 ^ v6069)
  t112 = (v6073 * v6069)
  t113 = (v6084 >> 0x3c)
  t114 = (v6093 >> 0x20)
  t115 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
  t116 = (v6062 | v5995)
  t117 = (v6102 ^ v6080)
  t118 = (v6116 * v6069)
  t119 = (v6123 ^ v5971)
  t120 = (v6134 ^ v6127)
  t121 = (v6180 + v5431)
  t122 = (v6190 - v6182)
  t123 = (v6136 | v6109)
  t124 = concat(0x0, ((v6229 == 1) ? 0x1 : 0x0))
  t125 = (v6237 ^ v6233)
  t126 = (v6239 * v6233)
  t127 = (v6250 >> 0x3c)
  t128 = (v6259 >> 0x20)
  t129 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t130 = (v6268 ^ v6246)
  t131 = (v6275 * v6233)
  t132 = (v6282 ^ v5971)
  t133 = (v6286 - v5431)
  t134 = (v6293 - v5537)
  t135 = (v6309 - v6213)
  t136 = (v6325 + v6317)
  t137 = (v6182 + v2792)
  t138 = (v6335 + v6213)
  t139 = (v6351 + v6343)
  t140 = zext<?>(v6361)
  t141 = (v6327 * v6362)
  t142 = (v6353 + v6369)
  t143 = (v6405 - v6409)
  t144 = (v6428 + v6409)
  t145 = (v6409 & 0xffffffffffffff00)
  t146 = (v6466 | v6459)
  t147 = (v6475 * v6468)
  t148 = (v6468 - v6451)
  t149 = (v6477 - v6451)
  t150 = (v6495 - v6491)
  t151 = (v6513 - v6451)
  t152 = (v6515 - v6491)
  t153 = (v6491 + v6451)
  t154 = (v6561 | v6200)
  t155 = (v6545 * v6563)
  t156 = (v6553 + v6570)
  t157 = -(v6582)
  t158 = (v6582 + v6596)
  t159 = (v6602 - v6609)
  t160 = (v6625 + v6617)
  t161 = (v6609 + v6635)
  t162 = (v6635 + v6596)
  t163 = (v6586 - v6647)
  t164 = (v6663 - v6639)
  t165 = (v6677 * v6563)
  t166 = (v6685 + v6693)
  t167 = (v6707 - v6705)
  t168 = (v6717 + v6705)
  t169 = (v6731 - v6721)
  t170 = (v6747 * v6729)
  t171 = (v6749 - v6741)
  t172 = (v6753 - v6743)
  t173 = (v6769 - v6741)
  t174 = (v6771 - v6743)
  t175 = (v6743 + v6741)
  t176 = (v6801 * v6563)
  t177 = (v6809 + v6817)
  t178 = (v6729 - v6829)
  t179 = (v6839 + v6829)
  t180 = (v6858 - v6843)
  t181 = (v6872 - v6843)
  t182 = (v6874 - v6868)
  t183 = (v6868 + v6843)
  t184 = (v6882 * v6563)
  t185 = (v6890 + v6898)
  t186 = (v6910 - v6912)
  t187 = (v6922 + v6914)
  t188 = concat(extract<63:8>(v6574), 0x1)
  t189 = concat(extract<63:8>(v6574), 0x0)
  t190 = (v6851 | v6563)
  t191 = (v7047 * v6924)
  t192 = (v7060 + v7054)
  t193 = (v7107 * v7125)
  t194 = (v7121 - v7127)
  t195 = (v7139 + v7131)
  t196 = (v7163 + v7131)
  t197 = (v7165 - v7159)
  t198 = (v7183 + v7173)
  t199 = (v7197 + v7131)
  t200 = (v7201 - v7181)
  t201 = (v7215 - v7211)
  t202 = (v7231 + v7223)
  t203 = (v7241 - v7181)
  t204 = (v7255 - v7211)
  t205 = (v7271 * v6563)
  t206 = (v7127 + v7117)
  t207 = (v7283 + v7181)
  t208 = (v7291 + v7211)
  t209 = (v7315 + v7307)
  t210 = (v7317 + v7279)
  t211 = zext<?>(v7469)
  t212 = (v7491 * v7368)
  t213 = extract<127:64>((zext<?>(v7491) * 0xcf94c8c1327fc324))
  t214 = (v7376 * v7484)
  t215 = (v7494 + v7498)
  t216 = (v7493 + v2960)
  t217 = (v7502 + zext<?>(v7512))
  t218 = (v7548 + v4671)
  t219 = (v7550 * v7125)
  t220 = (v7562 - v7558)
  t221 = (v7558 + v7572)
  t222 = (v7582 - v7574)
  t223 = (v7608 + v7606)
  t224 = (v7626 + v7618)
  t225 = (v7688 * v7125)
  t226 = (v7694 * v7125)
  t227 = (v7700 + v7696)
  t228 = (v7696 - v7710)
  t229 = (v7722 + v7714)
  t230 = (v7744 + v7736)
  t231 = (v7736 - v7754)
  t232 = (v7766 + v7758)
  t233 = (v7788 + v7780)
  t234 = (v7780 - v7798)
  t235 = (v7810 + v7802)
  t236 = (v7812 * v7467)
  t237 = (v7690 + v7195)
  t238 = (v7824 + v7710)
  t239 = (v7840 + v7754)
  t240 = (v7856 + v7798)
  t241 = (v7864 + v7820)
  t242 = (v7880 + v7872)
  t243 = (v7882 + v6386)
  t244 = zext<?>(v7984)
  t245 = (v8117 * v8115)
  t246 = (v8123 >> 0x20)
  t247 = (v8132 >> 0x3c)
  t248 = (v8125 >> (zext<64>(extract<7:0>(v8134)) & 0x3f))
  t249 = (v8119 ^ v8141)
  t250 = (v8181 * v8115)
  t251 = (v8188 ^ v7954)
  t252 = (v8243 * v8192)
  t253 = (v8260 ^ v8245)
  t254 = zext<?>(v8271)
  t255 = (v8281 * v8192)
  t256 = (v8287 ^ v8283)
  t257 = (((v8315 | v8319) == 1) ? v8233 : v8305)
  t258 = (((~(v8336) & ~(v8340)) == 1) ? v8289 : v8332)
  t259 = (v8344 * v8192)
  t260 = (v8350 ^ v7954)
  t261 = (v8363 ^ v8346)
  t262 = (v8377 * v8192)
  t263 = (v8383 - v8379)
  t264 = extract<63:56>(v2059)
  t265 = extract<55:48>(v2059)
  t266 = extract<47:40>(v2059)
  t267 = extract<39:32>(v2059)
  t268 = extract<31:24>(v2059)
  t269 = extract<23:16>(v2059)
  t270 = extract<15:8>(v2059)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2247)
  t321 = extract<55:48>(v2247)
  t322 = extract<47:40>(v2247)
  t323 = extract<39:32>(v2247)
  t324 = extract<31:24>(v2247)
  t325 = extract<23:16>(v2247)
  t326 = extract<15:8>(v2247)
  t327 = extract<63:56>(v2058)
  t328 = extract<55:48>(v2058)
  t329 = extract<47:40>(v2058)
  t330 = extract<39:32>(v2058)
  t331 = extract<31:24>(v2058)
  t332 = extract<23:16>(v2058)
  t333 = extract<15:8>(v2058)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v3004)
  t349 = extract<55:48>(v3004)
  t350 = extract<47:40>(v3004)
  t351 = extract<39:32>(v3004)
  t352 = extract<31:24>(v3004)
  t353 = extract<23:16>(v3004)
  t354 = extract<15:8>(v3004)
  t355 = extract<63:56>(v3017)
  t356 = extract<55:48>(v3017)
  t357 = extract<47:40>(v3017)
  t358 = extract<39:32>(v3017)
  t359 = extract<31:24>(v3017)
  t360 = extract<23:16>(v3017)
  t361 = extract<15:8>(v3017)
  t362 = extract<63:56>(v3043)
  t363 = extract<55:48>(v3043)
  t364 = extract<47:40>(v3043)
  t365 = extract<39:32>(v3043)
  t366 = extract<31:24>(v3043)
  t367 = extract<23:16>(v3043)
  t368 = extract<15:8>(v3043)
  t369 = extract<63:56>(v3056)
  t370 = extract<55:48>(v3056)
  t371 = extract<47:40>(v3056)
  t372 = extract<39:32>(v3056)
  t373 = extract<31:24>(v3056)
  t374 = extract<23:16>(v3056)
  t375 = extract<15:8>(v3056)
  t376 = extract<63:56>(v3069)
  t377 = extract<55:48>(v3069)
  t378 = extract<47:40>(v3069)
  t379 = extract<39:32>(v3069)
  t380 = extract<31:24>(v3069)
  t381 = extract<23:16>(v3069)
  t382 = extract<15:8>(v3069)
  t383 = extract<63:56>(v3082)
  t384 = extract<55:48>(v3082)
  t385 = extract<47:40>(v3082)
  t386 = extract<39:32>(v3082)
  t387 = extract<31:24>(v3082)
  t388 = extract<23:16>(v3082)
  t389 = extract<15:8>(v3082)
  t390 = extract<63:56>(v3095)
  t391 = extract<55:48>(v3095)
  t392 = extract<47:40>(v3095)
  t393 = extract<39:32>(v3095)
  t394 = extract<31:24>(v3095)
  t395 = extract<23:16>(v3095)
  t396 = extract<15:8>(v3095)
  t397 = extract<63:56>(v3121)
  t398 = extract<55:48>(v3121)
  t399 = extract<47:40>(v3121)
  t400 = extract<39:32>(v3121)
  t401 = extract<31:24>(v3121)
  t402 = extract<23:16>(v3121)
  t403 = extract<15:8>(v3121)
  t404 = extract<63:56>(v3134)
  t405 = extract<55:48>(v3134)
  t406 = extract<47:40>(v3134)
  t407 = extract<39:32>(v3134)
  t408 = extract<31:24>(v3134)
  t409 = extract<23:16>(v3134)
  t410 = extract<15:8>(v3134)
  t411 = extract<63:56>(v3241)
  t412 = extract<55:48>(v3241)
  t413 = extract<47:40>(v3241)
  t414 = extract<39:32>(v3241)
  t415 = extract<31:24>(v3241)
  t416 = extract<23:16>(v3241)
  t417 = extract<15:8>(v3241)
  t418 = extract<31:0>(v2841)
  t419 = (v3685 - v3676)
  t420 = (extract<31:0>(v3694) + zext<?>(v3703))
  t421 = extract<63:56>(v4350)
  t422 = extract<55:48>(v4350)
  t423 = extract<47:40>(v4350)
  t424 = extract<39:32>(v4350)
  t425 = extract<31:24>(v4350)
  t426 = extract<23:16>(v4350)
  t427 = extract<15:8>(v4350)
  t428 = extract<63:56>(v4671)
  t429 = extract<55:48>(v4671)
  t430 = extract<47:40>(v4671)
  t431 = extract<39:32>(v4671)
  t432 = extract<31:24>(v4671)
  t433 = extract<23:16>(v4671)
  t434 = extract<15:8>(v4671)
  t435 = (v4766 - v4773)
  t436 = (extract<31:0>(v4802) & extract<31:0>(v4713))
  t437 = extract<63:56>(v4805)
  t438 = extract<55:48>(v4805)
  t439 = extract<47:40>(v4805)
  t440 = extract<39:32>(v4805)
  t441 = extract<31:24>(v4804)
  t442 = extract<23:16>(v4804)
  t443 = extract<15:8>(v4804)
  t444 = extract<63:56>(v5293)
  t445 = extract<55:48>(v5293)
  t446 = extract<47:40>(v5293)
  t447 = extract<39:32>(v5293)
  t448 = extract<31:24>(v5293)
  t449 = extract<23:16>(v5293)
  t450 = extract<15:8>(v5293)
  t451 = extract<63:56>(v5711)
  t452 = extract<55:48>(v5711)
  t453 = extract<47:40>(v5711)
  t454 = extract<39:32>(v5711)
  t455 = extract<31:24>(v5711)
  t456 = extract<23:16>(v5711)
  t457 = extract<15:8>(v5711)
  t458 = extract<31:0>(v5558)
  t459 = (extract<31:0>(v6231) & 0x1)
  t460 = extract<63:56>(v6362)
  t461 = extract<55:48>(v6362)
  t462 = extract<47:40>(v6362)
  t463 = extract<39:32>(v6362)
  t464 = extract<31:24>(v6361)
  t465 = extract<23:16>(v6361)
  t466 = extract<15:8>(v6361)
  t467 = extract<63:56>(v6386)
  t468 = extract<55:48>(v6386)
  t469 = extract<47:40>(v6386)
  t470 = extract<39:32>(v6386)
  t471 = extract<31:24>(v6386)
  t472 = extract<23:16>(v6386)
  t473 = extract<15:8>(v6386)
  t474 = extract<63:56>(v6965)
  t475 = extract<55:48>(v6965)
  t476 = extract<47:40>(v6965)
  t477 = extract<39:32>(v6965)
  t478 = extract<31:24>(v6965)
  t479 = extract<23:16>(v6965)
  t480 = extract<15:8>(v6965)
  t481 = extract<63:56>(v6574)
  t482 = extract<55:48>(v6574)
  t483 = extract<47:40>(v6574)
  t484 = extract<39:32>(v6574)
  t485 = extract<31:24>(v6574)
  t486 = extract<23:16>(v6574)
  t487 = extract<15:8>(v6574)
  t488 = extract<63:56>(v6697)
  t489 = extract<55:48>(v6697)
  t490 = extract<47:40>(v6697)
  t491 = extract<39:32>(v6697)
  t492 = extract<31:24>(v6697)
  t493 = extract<23:16>(v6697)
  t494 = extract<15:8>(v6697)
  t495 = extract<63:56>(v6821)
  t496 = extract<55:48>(v6821)
  t497 = extract<47:40>(v6821)
  t498 = extract<39:32>(v6821)
  t499 = extract<31:24>(v6821)
  t500 = extract<23:16>(v6821)
  t501 = extract<15:8>(v6821)
  t502 = extract<63:56>(v6902)
  t503 = extract<55:48>(v6902)
  t504 = extract<47:40>(v6902)
  t505 = extract<39:32>(v6902)
  t506 = extract<31:24>(v6902)
  t507 = extract<23:16>(v6902)
  t508 = extract<15:8>(v6902)
  t509 = extract<63:56>(v7068)
  t510 = extract<55:48>(v7068)
  t511 = extract<47:40>(v7068)
  t512 = extract<39:32>(v7068)
  t513 = extract<31:24>(v7068)
  t514 = extract<23:16>(v7068)
  t515 = extract<15:8>(v7068)
  t516 = extract<63:56>(v7325)
  t517 = extract<55:48>(v7325)
  t518 = extract<47:40>(v7325)
  t519 = extract<39:32>(v7325)
  t520 = extract<31:24>(v7325)
  t521 = extract<23:16>(v7325)
  t522 = extract<15:8>(v7325)
  t523 = (0x1 | v6361)
  t524 = extract<63:56>(v7510)
  t525 = extract<55:48>(v7510)
  t526 = extract<47:40>(v7510)
  t527 = extract<39:32>(v7510)
  t528 = extract<31:24>(v7510)
  t529 = extract<23:16>(v7510)
  t530 = extract<15:8>(v7510)
  t531 = extract<63:56>(v7518)
  t532 = extract<55:48>(v7518)
  t533 = extract<47:40>(v7518)
  t534 = extract<39:32>(v7518)
  t535 = extract<31:24>(v7518)
  t536 = extract<23:16>(v7518)
  t537 = extract<15:8>(v7518)
  t538 = extract<63:56>(v7640)
  t539 = extract<55:48>(v7640)
  t540 = extract<47:40>(v7640)
  t541 = extract<39:32>(v7640)
  t542 = extract<31:24>(v7640)
  t543 = extract<23:16>(v7640)
  t544 = extract<15:8>(v7640)
  t545 = concat(v7538, v7539, v7540, v7541, v7542, v7543, v7544, v7545, v7527, v7528, v7529, v7530, v7531, v7532, v7533, v7534)
  t546 = extract<63:56>(v7948)
  t547 = extract<55:48>(v7948)
  t548 = extract<47:40>(v7948)
  t549 = extract<39:32>(v7948)
  t550 = extract<31:24>(v7948)
  t551 = extract<23:16>(v7948)
  t552 = extract<15:8>(v7948)
  t553 = extract<63:56>(v7952)
  t554 = extract<55:48>(v7952)
  t555 = extract<47:40>(v7952)
  t556 = extract<39:32>(v7952)
  t557 = extract<31:24>(v7952)
  t558 = extract<23:16>(v7952)
  t559 = extract<15:8>(v7952)
  t560 = extract<63:56>(v7972)
  t561 = extract<55:48>(v7972)
  t562 = extract<47:40>(v7972)
  t563 = extract<39:32>(v7972)
  t564 = extract<31:24>(v7972)
  t565 = extract<23:16>(v7972)
  t566 = extract<15:8>(v7972)
  t567 = extract<63:56>(v7968)
  t568 = extract<55:48>(v7968)
  t569 = extract<47:40>(v7968)
  t570 = extract<39:32>(v7968)
  t571 = extract<31:24>(v7968)
  t572 = extract<23:16>(v7968)
  t573 = extract<15:8>(v7968)
  t574 = extract<63:56>(v7926)
  t575 = extract<55:48>(v7926)
  t576 = extract<47:40>(v7926)
  t577 = extract<39:32>(v7926)
  t578 = extract<31:24>(v7926)
  t579 = extract<23:16>(v7926)
  t580 = extract<15:8>(v7926)
  t581 = extract<63:56>(v7982)
  t582 = extract<55:48>(v7982)
  t583 = extract<47:40>(v7982)
  t584 = extract<39:32>(v7982)
  t585 = extract<31:24>(v7982)
  t586 = extract<23:16>(v7982)
  t587 = extract<15:8>(v7982)
  t588 = extract<63:56>(v7960)
  t589 = extract<55:48>(v7960)
  t590 = extract<47:40>(v7960)
  t591 = extract<39:32>(v7960)
  t592 = extract<31:24>(v7960)
  t593 = extract<23:16>(v7960)
  t594 = extract<15:8>(v7960)
  t595 = extract<63:56>(v8111)
  t596 = extract<55:48>(v8111)
  t597 = extract<47:40>(v8111)
  t598 = extract<39:32>(v8111)
  t599 = extract<31:24>(v8111)
  t600 = extract<23:16>(v8111)
  t601 = extract<15:8>(v8111)
  t602 = extract<63:56>(v8156)
  t603 = extract<55:48>(v8156)
  t604 = extract<47:40>(v8156)
  t605 = extract<39:32>(v8156)
  t606 = extract<31:24>(v8156)
  t607 = extract<23:16>(v8156)
  t608 = extract<15:8>(v8156)
  t609 = extract<31:0>(v8262)
  t610 = -(v8233)
  t611 = extract<63:56>(v8233)
  t612 = extract<55:48>(v8233)
  t613 = extract<47:40>(v8233)
  t614 = extract<39:32>(v8233)
  t615 = extract<31:24>(v8233)
  t616 = extract<23:16>(v8233)
  t617 = extract<15:8>(v8233)
  t618 = -(v8298)
  t619 = extract<63:56>(v7954)
  t620 = extract<55:48>(v7954)
  t621 = extract<47:40>(v7954)
  t622 = extract<39:32>(v7954)
  t623 = extract<31:24>(v7954)
  t624 = extract<23:16>(v7954)
  t625 = extract<15:8>(v7954)
  t626 = extract<7:0>(v8379)
  t627 = (0x2 * extract<7:0>(v8379))
  t628 = (0x3 * extract<7:0>(v8379))
  t629 = (0x4 * extract<7:0>(v8379))
  t630 = (0x5 * extract<7:0>(v8379))
  t631 = (0x6 * extract<7:0>(v8379))
  t632 = (0x7 * extract<7:0>(v8379))
  t633 = (0x8 * extract<7:0>(v8379))
  t634 = (0x9 * extract<7:0>(v8379))
  t635 = (0xa * extract<7:0>(v8379))
  t636 = (0xb * extract<7:0>(v8379))
  t637 = (0xc * extract<7:0>(v8379))
  t638 = (0xd * extract<7:0>(v8379))
  t639 = (0xe * extract<7:0>(v8379))
  t640 = (0xf * extract<7:0>(v8379))
  t641 = (0x10 * extract<7:0>(v8379))
  t642 = (0x11 * extract<7:0>(v8379))
  t643 = (0x12 * extract<7:0>(v8379))
  t644 = (0x13 * extract<7:0>(v8379))
  t645 = (0x14 * extract<7:0>(v8379))
  t646 = (0x15 * extract<7:0>(v8379))
  t647 = (0x16 * extract<7:0>(v8379))
  t648 = (0x17 * extract<7:0>(v8379))
  t649 = (0x18 * extract<7:0>(v8379))
  t650 = (0x19 * extract<7:0>(v8379))
  t651 = (0x1a * extract<7:0>(v8379))
  t652 = (0x1b * extract<7:0>(v8379))
  t653 = (0x1c * extract<7:0>(v8379))
  t654 = (0x1d * extract<7:0>(v8379))
  t655 = (0x1e * extract<7:0>(v8379))
  t656 = (0x1f * extract<7:0>(v8379))
  t657 = (0x20 * extract<7:0>(v8379))
  t658 = (0x21 * extract<7:0>(v8379))
  t659 = (0x22 * extract<7:0>(v8379))
  t660 = (0x23 * extract<7:0>(v8379))
  t661 = (0x24 * extract<7:0>(v8379))
  t662 = (0x25 * extract<7:0>(v8379))
  t663 = (0x26 * extract<7:0>(v8379))
  t664 = (0x27 * extract<7:0>(v8379))
  t665 = (0x28 * extract<7:0>(v8379))
  t666 = (0x29 * extract<7:0>(v8379))
  t667 = (0x2a * extract<7:0>(v8379))
  t668 = (0x2b * extract<7:0>(v8379))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809df200: mov rax, qword ptr [r12]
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

    // 0x1816d1b46: imul r11, r9
    r11 = v3327;

    // 0x1816d1b6b: mov r11, rdi
    r11 = v2883;

    // 0x1816d1b7e: imul r14, r9
    r14 = v3392;

    // 0x1816d1ba3: mov r14, rdi
    r14 = v2883;

    // 0x1816d1bcd: imul r15, r9
    r15 = v3445;

    // 0x1816d1c2b: mov r15, qword ptr [rbp - 0x68]
    r15 = v3069;

    // 0x1816d1c2f: sub r11, r15
    r11 = t5;

    // 0x1816d1c32: add rsi, r11
    rsi = t6;

    // 0x1816d1c35: sub rsi, r8
    rsi = t7;

    // 0x1816d1c38: imul rsi, r9
    rsi = v3641;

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
    r9 = t17;

    // 0x1816d1c83: add r8, r15
    r8 = t18;

    // 0x1816d1c86: add r8, rsi
    r8 = t19;

    // 0x1816d1c89: imul r9, rbx
    r9 = v3749;

    // 0x1816d1c8d: add r8, r9
    r8 = t20;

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

    // 0x1816d1dd0: imul rdi, r10
    rdi = v4152;

    // 0x1816d1dfe: imul r11, rbx
    r11 = v4193;

    // 0x1816d1e29: imul rdi, r12
    rdi = v4270;

    // 0x1816d1e2d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t21;

    // 0x1816d1e34: sub rcx, rdi
    rcx = t22;

    // 0x1816d1e37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3241;

    // 0x1816d1e3b: sub rsi, rdi
    rsi = t23;

    // 0x1816d1e41: imul rcx, r10
    rcx = v4290;

    // 0x1816d1e45: sub rsi, rcx
    rsi = t24;

    // 0x1816d1e48: add rdi, rcx
    rdi = t25;

    // 0x1816d1e55: add rcx, rdi
    rcx = t26;

    // 0x1816d1e58: imul rsi, rbx
    rsi = v4320;

    // 0x1816d1e5c: add rcx, rsi
    rcx = t27;

    // 0x1816d1e6d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3004;

    // 0x1816d1e71: mov rdx, r9
    rdx = v4371;

    // 0x1816d1e74: xor rdx, rax
    rdx = t28;

    // 0x1816d1e77: imul rdx, rax
    rdx = t29;

    // 0x1816d1e7b: mov rcx, rdx
    rcx = v4382;

    // 0x1816d1e7e: shr rcx, 0x3c
    rcx = t30;

    // 0x1816d1e82: mov rsi, rdx
    rsi = v4382;

    // 0x1816d1e85: shr rsi, 0x20
    rsi = t31;

    // 0x1816d1e89: shr rsi, cl
    rsi = t32;

    // 0x1816d1e8c: xor rsi, rdx
    rsi = t33;

    // 0x1816d1e8f: mov r10, rsi
    r10 = v4411;

    // 0x1816d1e9c: mov rdi, r9
    rdi = v4371;

    // 0x1816d1e9f: xor rdi, rsi
    rdi = t34;

    // 0x1816d1ea2: imul rdi, rsi
    rdi = t35;

    // 0x1816d1ea6: mov rcx, rdi
    rcx = v4431;

    // 0x1816d1ea9: shr rcx, 0x3c
    rcx = t36;

    // 0x1816d1ead: mov rdx, rdi
    rdx = v4431;

    // 0x1816d1eb0: shr rdx, 0x20
    rdx = t37;

    // 0x1816d1eb4: shr rdx, cl
    rdx = t38;

    // 0x1816d1eb7: imul r10, rax
    r10 = t39;

    // 0x1816d1ebb: xor rdx, rdi
    rdx = t40;

    // 0x1816d1ebe: imul rdx, rsi
    rdx = t41;

    // 0x1816d1ecc: mov rsi, r9
    rsi = v4371;

    // 0x1816d1ecf: xor rsi, rax
    rsi = t42;

    // 0x1816d1ed2: imul rsi, rax
    rsi = t43;

    // 0x1816d1ed6: mov rcx, rsi
    rcx = v4486;

    // 0x1816d1ed9: shr rcx, 0x3c
    rcx = t44;

    // 0x1816d1edd: mov rdi, rsi
    rdi = v4486;

    // 0x1816d1ee0: shr rdi, 0x20
    rdi = t45;

    // 0x1816d1ee4: shr rdi, cl
    rdi = t46;

    // 0x1816d1ee7: xor rdi, rsi
    rdi = t47;

    // 0x1816d1eea: imul rdi, rax
    rdi = t48;

    // 0x1816d1eee: xor rdi, rdx
    rdi = t49;

    // 0x1816d1efb: xor rax, rdi
    rax = t50;

    // 0x1816d1f08: mov rdi, r9
    rdi = v4371;

    // 0x1816d1f0b: xor rdi, rsi
    rdi = t51;

    // 0x1816d1f0e: imul rdi, rsi
    rdi = t52;

    // 0x1816d1f12: mov rcx, rdi
    rcx = v4553;

    // 0x1816d1f15: shr rcx, 0x3c
    rcx = t53;

    // 0x1816d1f19: mov r11, rdi
    r11 = v4553;

    // 0x1816d1f1c: shr r11, 0x20
    r11 = t54;

    // 0x1816d1f20: shr r11, cl
    r11 = t55;

    // 0x1816d1f23: xor r11, rdi
    r11 = t56;

    // 0x1816d1f26: imul r11, rsi
    r11 = t57;

    // 0x1816d1f2a: xor r11, rdx
    r11 = t58;

    // 0x1816d1f37: xor rcx, r11
    rcx = t59;

    // 0x1816d1f6a: mov rsi, r10
    rsi = v4460;

    // 0x1816d1f6d: xor rsi, rdx
    rsi = t60;

    // 0x1816d1f81: add rbx, rsi
    rbx = t61;

    // 0x1816d1f86: or rcx, rax
    rcx = t62;

    // 0x1816d1f89: sete sil
    rsi = t63;

    // 0x1816d1f97: mov rax, r9
    rax = v4371;

    // 0x1816d1f9a: xor rax, rdi
    rax = t64;

    // 0x1816d1f9d: imul rax, rdi
    rax = t65;

    // 0x1816d1fa1: mov rcx, rax
    rcx = v4726;

    // 0x1816d1fa4: shr rcx, 0x3c
    rcx = t66;

    // 0x1816d1fa8: mov r11, rax
    r11 = v4726;

    // 0x1816d1fab: shr r11, 0x20
    r11 = t67;

    // 0x1816d1faf: shr r11, cl
    r11 = t68;

    // 0x1816d1fb2: xor r11, rax
    r11 = t69;

    // 0x1816d1fb5: imul r11, rdi
    r11 = t70;

    // 0x1816d1fb9: xor r11, rdx
    r11 = t71;

    // 0x1816d1fc9: mov rax, qword ptr [rbp - 0xa8]
    rax = v3594;

    // 0x1816d1fd0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3463;

    // 0x1816d1fd7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3482;

    // 0x1816d1ff2: sete r9b
    r9 = t72;

    // 0x1816d1ff6: and r9d, esi
    r9 = t73;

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
    rbx = t74;

    // 0x1816d2076: sub rdi, rbx
    rdi = t75;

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
    rdi = t76;

    // 0x1816d21bc: mov rax, r9
    rax = v5319;

    // 0x1816d21bf: sub rax, rdi
    rax = t77;

    // 0x1816d21cc: add r13, rax
    r13 = t78;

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
    r12 = t79;

    // 0x1816d2262: imul r12, rcx
    r12 = v5516;

    // 0x1816d2276: sete bl
    rbx = t80;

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
    r14 = t81;

    // 0x1816d231d: and r14b, r10b
    r14 = t82;

    // 0x1816d2320: and r14b, r9b
    r14 = t82;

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
    rax = t83;

    // 0x1816d2377: sub rax, r12
    rax = t84;

    // 0x1816d2384: add r11, rax
    r11 = t85;

    // 0x1816d2391: mov r10, qword ptr [rbp - 0x68]
    r10 = v3069;

    // 0x1816d2395: mov rsi, r10
    rsi = v5884;

    // 0x1816d2398: xor rsi, rax
    rsi = t86;

    // 0x1816d239b: imul rsi, rax
    rsi = t87;

    // 0x1816d239f: mov rcx, rsi
    rcx = v5895;

    // 0x1816d23a2: shr rcx, 0x3c
    rcx = t88;

    // 0x1816d23a6: mov rdx, rsi
    rdx = v5895;

    // 0x1816d23a9: shr rdx, 0x20
    rdx = t89;

    // 0x1816d23ad: shr rdx, cl
    rdx = t90;

    // 0x1816d23ba: mov rbx, r10
    rbx = v5884;

    // 0x1816d23bd: xor rbx, r9
    rbx = t91;

    // 0x1816d23c0: imul rbx, r9
    rbx = t92;

    // 0x1816d23c4: mov rcx, rbx
    rcx = v5935;

    // 0x1816d23c7: shr rcx, 0x3c
    rcx = t93;

    // 0x1816d23cb: mov r15, rbx
    r15 = v5935;

    // 0x1816d23ce: shr r15, 0x20
    r15 = t94;

    // 0x1816d23d2: shr r15, cl
    r15 = t95;

    // 0x1816d23d5: xor rdx, rsi
    rdx = t96;

    // 0x1816d23d8: imul rdx, rax
    rdx = t97;

    // 0x1816d23dc: xor r15, rbx
    r15 = t98;

    // 0x1816d23df: imul r15, r9
    r15 = t99;

    // 0x1816d23e3: xor r15, rdx
    r15 = t100;

    // 0x1816d23f0: xor rax, r15
    rax = t101;

    // 0x1816d23fd: mov r9, r10
    r9 = v5884;

    // 0x1816d2400: xor r9, rsi
    r9 = t102;

    // 0x1816d2403: imul r9, rsi
    r9 = t103;

    // 0x1816d2407: mov rcx, r9
    rcx = v6013;

    // 0x1816d240a: shr rcx, 0x3c
    rcx = t104;

    // 0x1816d240e: mov rbx, r9
    rbx = v6013;

    // 0x1816d2411: shr rbx, 0x20
    rbx = t105;

    // 0x1816d2415: shr rbx, cl
    rbx = t106;

    // 0x1816d2418: xor rbx, r9
    rbx = t107;

    // 0x1816d241b: imul rbx, rsi
    rbx = t108;

    // 0x1816d241f: xor rbx, rdx
    rbx = t109;

    // 0x1816d242c: xor rsi, rbx
    rsi = t110;

    // 0x1816d2439: mov rbx, r10
    rbx = v5884;

    // 0x1816d243c: xor rbx, r9
    rbx = t111;

    // 0x1816d243f: imul rbx, r9
    rbx = t112;

    // 0x1816d2443: mov rcx, rbx
    rcx = v6080;

    // 0x1816d2446: shr rcx, 0x3c
    rcx = t113;

    // 0x1816d244a: mov r15, rbx
    r15 = v6080;

    // 0x1816d244d: shr r15, 0x20
    r15 = t114;

    // 0x1816d2451: shr r15, cl
    r15 = t115;

    // 0x1816d2454: or rsi, rax
    rsi = t116;

    // 0x1816d2457: xor r15, rbx
    r15 = t117;

    // 0x1816d245a: imul r15, r9
    r15 = t118;

    // 0x1816d245e: xor r15, rdx
    r15 = t119;

    // 0x1816d246b: xor rcx, r15
    rcx = t120;

    // 0x1816d247d: mov r14, qword ptr [rbp - 0x48]
    r14 = v3856;

    // 0x1816d2484: mov r10, qword ptr [rbp - 0x78]
    r10 = v3670;

    // 0x1816d248b: lea r15, [r12 + r11]
    r15 = v5537;

    // 0x1816d248f: add r15, r13
    r15 = t121;

    // 0x1816d249c: sub rax, r15
    rax = t122;

    // 0x1816d24a6: imul rax, rdi
    rax = v6192;

    // 0x1816d24ac: or rcx, rsi
    rcx = t123;

    // 0x1816d24af: sete dil
    rdi = t124;

    // 0x1816d24bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3069;

    // 0x1816d24c1: mov r9, rsi
    r9 = v6235;

    // 0x1816d24c4: xor r9, r8
    r9 = t125;

    // 0x1816d24c7: imul r9, r8
    r9 = t126;

    // 0x1816d24cb: mov rcx, r9
    rcx = v6246;

    // 0x1816d24ce: shr rcx, 0x3c
    rcx = t127;

    // 0x1816d24d2: mov rbx, r9
    rbx = v6246;

    // 0x1816d24d5: shr rbx, 0x20
    rbx = t128;

    // 0x1816d24d9: shr rbx, cl
    rbx = t129;

    // 0x1816d24dc: xor rbx, r9
    rbx = t130;

    // 0x1816d24df: imul rbx, r8
    rbx = t131;

    // 0x1816d24e3: xor rbx, rdx
    rbx = t132;

    // 0x1816d24e6: sub rbx, r13
    rbx = t133;

    // 0x1816d24e9: sub rbx, r12
    rbx = t134;

    // 0x1816d24ec: sub rbx, r11
    rbx = v6301;

    // 0x1816d24ef: sub rbx, rax
    rbx = t135;

    // 0x1816d24fc: add rcx, rbx
    rcx = t136;

    // 0x1816d24ff: add r15, qword ptr [rbp - 0xa0]
    r15 = t137;

    // 0x1816d2506: add r15, rax
    r15 = t138;

    // 0x1816d2513: add rax, r15
    rax = t139;

    // 0x1816d2516: and edi, r10d
    rdi = t140;

    // 0x1816d2519: imul rcx, rdi
    rcx = t141;

    // 0x1816d251d: mov r8, rdi
    r8 = v6362;

    // 0x1816d2527: add rax, rcx
    rax = t142;

    // 0x1816d252e: mov rdx, rsi
    rdx = v6235;

    // 0x1816d2531: mov r15, rsi
    r15 = v6235;

    // 0x1816d2534: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3017;

    // 0x1816d253b: sub rdx, rsi
    rdx = t143;

    // 0x1816d253e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5367;

    // 0x1816d2542: or r10, qword ptr [rbp - 0x40]
    r10 = v4935;

    // 0x1816d2546: imul rdx, r10
    rdx = v6411;

    // 0x1816d254a: mov r11, r14
    r11 = v6167;

    // 0x1816d2554: add rdx, rsi
    rdx = t144;

    // 0x1816d2557: and rsi, 0xffffffffffffff00
    rsi = t145;

    // 0x1816d2561: or rax, rsi
    rax = t146;

    // 0x1816d256e: imul rsi, rax
    rsi = t147;

    // 0x1816d2572: sub rax, rdx
    rax = t148;

    // 0x1816d2575: mov r13, qword ptr [rbp - 0x20]
    r13 = v5524;

    // 0x1816d2579: imul rax, r13
    rax = v6481;

    // 0x1816d257d: sub rsi, rdx
    rsi = t149;

    // 0x1816d2580: sub rsi, rax
    rsi = t150;

    // 0x1816d2583: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3108;

    // 0x1816d258a: mov rdi, rbx
    rdi = v6511;

    // 0x1816d258d: sub rdi, rdx
    rdi = t151;

    // 0x1816d2590: sub rdi, rax
    rdi = t152;

    // 0x1816d2593: add rax, rdx
    rax = t153;

    // 0x1816d2596: mov r12, qword ptr [rbp - 0x18]
    r12 = v6145;

    // 0x1816d259e: sub rdi, rsi
    rdi = v6523;

    // 0x1816d25a1: add rax, rsi
    rax = v6531;

    // 0x1816d25a4: mov r14, r8
    r14 = v6373;

    // 0x1816d25a7: or r14, qword ptr [rbp - 0x10]
    r14 = t154;

    // 0x1816d25ab: imul rdi, r14
    rdi = t155;

    // 0x1816d25af: add rax, rdi
    rax = t156;

    // 0x1816d25b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3043;

    // 0x1816d25b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4869;

    // 0x1816d25c0: sub rdx, rcx
    rdx = t157;

    // 0x1816d25c3: mov rsi, r10
    rsi = v6421;

    // 0x1816d25c6: imul rsi, rdx
    rsi = v6586;

    // 0x1816d25d7: add rcx, rsi
    rcx = t158;

    // 0x1816d25da: sub rdi, rcx
    rdi = t159;

    // 0x1816d25e7: add r8, rdi
    r8 = t160;

    // 0x1816d25ea: imul r8, r13
    r8 = v6627;

    // 0x1816d25ee: add rcx, r8
    rcx = t161;

    // 0x1816d25f1: add r8, rsi
    r8 = t162;

    // 0x1816d25f4: sub rdx, r8
    rdx = t163;

    // 0x1816d2601: sub rsi, rcx
    rsi = t164;

    // 0x1816d2608: sub rdx, rsi
    rdx = v6655;

    // 0x1816d260b: add rsi, rcx
    rsi = v6639;

    // 0x1816d260e: imul rdx, r14
    rdx = t165;

    // 0x1816d2612: add rsi, rdx
    rsi = t166;

    // 0x1816d2615: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3056;

    // 0x1816d261c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3463;

    // 0x1816d2623: sub rdi, rcx
    rdi = t167;

    // 0x1816d2626: imul rdi, r10
    rdi = v6709;

    // 0x1816d262a: add rdi, rcx
    rdi = t168;

    // 0x1816d262d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3004;

    // 0x1816d2631: mov r9, rcx
    r9 = v6729;

    // 0x1816d2634: sub r9, rdi
    r9 = t169;

    // 0x1816d2637: mov r11, rdi
    r11 = v6721;

    // 0x1816d263a: imul r9, r13
    r9 = v6733;

    // 0x1816d2648: imul rdi, rcx
    rdi = t170;

    // 0x1816d264c: sub rdi, r11
    rdi = t171;

    // 0x1816d264f: sub rdi, r9
    rdi = t172;

    // 0x1816d2652: mov r8, r15
    r8 = v6407;

    // 0x1816d2655: sub r8, r11
    r8 = t173;

    // 0x1816d2658: sub r8, r9
    r8 = t174;

    // 0x1816d265b: add r9, r11
    r9 = t175;

    // 0x1816d265e: mov r11, r12
    r11 = v6539;

    // 0x1816d2665: sub r8, rdi
    r8 = v6779;

    // 0x1816d2668: add r9, rdi
    r9 = v6787;

    // 0x1816d266b: imul r8, r14
    r8 = t176;

    // 0x1816d266f: add r9, r8
    r9 = t177;

    // 0x1816d2672: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3082;

    // 0x1816d2679: sub rcx, rdi
    rcx = t178;

    // 0x1816d267c: imul rcx, r10
    rcx = v6831;

    // 0x1816d2680: add rcx, rdi
    rcx = t179;

    // 0x1816d2683: or r11, r13
    r11 = v6489;

    // 0x1816d2686: mov rdx, rbx
    rdx = v6511;

    // 0x1816d2689: sub rdx, rcx
    rdx = t180;

    // 0x1816d268c: imul rdx, r11
    rdx = v6860;

    // 0x1816d2690: mov r8, qword ptr [rbp - 0x140]
    r8 = v3134;

    // 0x1816d2697: sub r8, rcx
    r8 = t181;

    // 0x1816d269a: sub r8, rdx
    r8 = t182;

    // 0x1816d269d: add rdx, rcx
    rdx = t183;

    // 0x1816d26a0: imul r8, r14
    r8 = t184;

    // 0x1816d26a4: add rdx, r8
    rdx = t185;

    // 0x1816d26a7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3121;

    // 0x1816d26ae: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4242;

    // 0x1816d26b5: sub r8, rcx
    r8 = t186;

    // 0x1816d26c2: add rdi, r8
    rdi = t187;

    // 0x1816d26c5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5222;

    // 0x1816d26d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3856;

    // 0x1816d26ea: mov r15, qword ptr [rbp - 0x148]
    r15 = v2673;

    // 0x1816d26f1: mov r13, qword ptr [rbp - 0x28]
    r13 = v6386;

    // 0x1816d270e: setne al
    rax = t188;

    // 0x1816d2711: or al, r8b
    rax = t188;

    // 0x1816d2714: and al, bl
    rax = t189;

    // 0x1816d2716: or r11, r14
    r11 = t190;

    // 0x1816d271c: or r11, rax
    r11 = v7038;

    // 0x1816d271f: imul r11, rdi
    r11 = t191;

    // 0x1816d2730: add rax, r11
    rax = t192;

    // 0x1816d2759: mov r8, qword ptr [rbp - 0x108]
    r8 = v2805;

    // 0x1816d2779: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4805;

    // 0x1816d2780: imul rax, rbx
    rax = t193;

    // 0x1816d2784: sub r8, rax
    r8 = t194;

    // 0x1816d2791: add rsi, r8
    rsi = t195;

    // 0x1816d2794: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3594;

    // 0x1816d279b: add rcx, rsi
    rcx = v7141;

    // 0x1816d279e: imul rcx, r10
    rcx = v7151;

    // 0x1816d27a2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4629;

    // 0x1816d27a9: add rdx, r8
    rdx = t196;

    // 0x1816d27ac: sub rdx, rcx
    rdx = t197;

    // 0x1816d27af: mov r10, rcx
    r10 = v7159;

    // 0x1816d27bc: add rcx, rdx
    rcx = t198;

    // 0x1816d27c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3030;

    // 0x1816d27d4: add rdi, r8
    rdi = t199;

    // 0x1816d27d7: mov r13, qword ptr [rbp - 0x20]
    r13 = v5524;

    // 0x1816d27db: imul rcx, r13
    rcx = v7185;

    // 0x1816d27df: sub rdi, r10
    rdi = t200;

    // 0x1816d27e2: sub rdi, rcx
    rdi = t201;

    // 0x1816d27ef: add r8, rdi
    r8 = t202;

    // 0x1816d27f2: add rsi, qword ptr [rbp - 0x88]
    rsi = v7141;

    // 0x1816d27f9: mov r11, qword ptr [rbp - 0x18]
    r11 = v6145;

    // 0x1816d2801: sub rsi, r10
    rsi = t203;

    // 0x1816d2804: sub rsi, rcx
    rsi = t204;

    // 0x1816d2807: sub rsi, r8
    rsi = v7263;

    // 0x1816d280a: imul rsi, r14
    rsi = t205;

    // 0x1816d280e: add rax, r9
    rax = t206;

    // 0x1816d2811: add rax, r10
    rax = t207;

    // 0x1816d2814: add rax, rcx
    rax = t208;

    // 0x1816d2817: add rax, r8
    rax = v7299;

    // 0x1816d2824: add rcx, rax
    rcx = t209;

    // 0x1816d2827: add rcx, rsi
    rcx = t210;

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
    r14 = v6362;

    // 0x1816d28ab: or ecx, r14d
    rcx = t211;

    // 0x1816d28ae: or ecx, edi
    rcx = t211;

    // 0x1816d28b0: or ecx, r8d
    rcx = t211;

    // 0x1816d28b3: mov rax, rcx
    rax = v7484;

    // 0x1816d28b6: mul rdx
    rax = t212;
    rdx = t213;

    // 0x1816d28b9: imul rsi, rcx
    rsi = t214;

    // 0x1816d28bd: add rdx, rsi
    rdx = t215;

    // 0x1816d28c0: add rax, qword ptr [rbp - 0x170]
    rax = t216;

    // 0x1816d28c7: adc rdx, qword ptr [rbp - 0x178]
    rdx = t217;

    // 0x1816d28e6: add rax, qword ptr [rbp - 0x110]
    rax = t218;

    // 0x1816d28ed: imul rax, rbx
    rax = t219;

    // 0x1816d28f1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5836;

    // 0x1816d28f8: sub rdx, rax
    rdx = t220;

    // 0x1816d28fb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x1816d2902: add rax, rsi
    rax = t221;

    // 0x1816d290f: sub rcx, rax
    rcx = t222;

    // 0x1816d2912: mov r8, qword ptr [rbp - 0x38]
    r8 = v5367;

    // 0x1816d291a: sub rdx, rcx
    rdx = v7564;

    // 0x1816d291d: mov r9, rdx
    r9 = v7598;

    // 0x1816d292a: add rdx, r9
    rdx = t223;

    // 0x1816d292d: add rcx, rax
    rcx = v7574;

    // 0x1816d293a: add rax, rcx
    rax = t224;

    // 0x1816d2941: add rax, rdx
    rax = v7628;

    // 0x1816d296d: imul rax, rbx
    rax = t225;

    // 0x1816d297b: imul rdx, rbx
    rdx = t226;

    // 0x1816d2989: add rcx, rdx
    rcx = t227;

    // 0x1816d298c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7702;

    // 0x1816d2991: sub rdx, rcx
    rdx = t228;

    // 0x1816d299e: add rsi, rdx
    rsi = t229;

    // 0x1816d29a5: sub rdx, rsi
    rdx = v7714;

    // 0x1816d29b2: add rdi, rdx
    rdi = t230;

    // 0x1816d29b5: imul rdi, r13
    rdi = v7746;

    // 0x1816d29b9: sub rdx, rdi
    rdx = t231;

    // 0x1816d29c6: add r8, rdx
    r8 = t232;

    // 0x1816d29cd: sub rdx, r8
    rdx = v7758;

    // 0x1816d29da: add r9, rdx
    r9 = t233;

    // 0x1816d29dd: imul r9, qword ptr [rbp - 0x10]
    r9 = v7790;

    // 0x1816d29e2: sub rdx, r9
    rdx = t234;

    // 0x1816d29ef: add r10, rdx
    r10 = t235;

    // 0x1816d29f2: imul r10, r14
    r10 = t236;

    // 0x1816d29f6: add rax, r12
    rax = t237;

    // 0x1816d29f9: add rax, rcx
    rax = t238;

    // 0x1816d29fc: add rax, rsi
    rax = v7832;

    // 0x1816d29ff: add rax, rdi
    rax = t239;

    // 0x1816d2a02: add rax, r8
    rax = v7848;

    // 0x1816d2a05: add rax, r9
    rax = t240;

    // 0x1816d2a08: add rax, r10
    rax = t241;

    // 0x1816d2a15: add rcx, rax
    rcx = t242;

    // 0x1816d2a18: add rcx, qword ptr [rbp - 0x28]
    rcx = t243;

    // 0x1816d2a1c: mov r12, r15
    r12 = v6963;

    // 0x1816d2a26: pop rbp
    rbp = v2057;

    // 0x1803f8496: mov rsp, r12
    rsp = v7898;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6574;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6697;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6821;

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
    r9 = v6902;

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
    rsi = v7068;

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
    rax = v7325;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t244;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v7932;

    // 0x18006d4e7: mov r12, rdx
    r12 = v7942;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v7940;

    // 0x18006d4f7: mov rdi, r9
    rdi = v7954;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t245;

    // 0x18006d4fe: mov r8, rdi
    r8 = v8119;

    // 0x18006d501: shr r8, 0x20
    r8 = t246;

    // 0x18006d505: mov rcx, rdi
    rcx = v8119;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t247;

    // 0x18006d50c: shr r8, cl
    r8 = t248;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v5711;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v8160;

    // 0x18006d52d: sub rcx, r15
    rcx = v8162;

    // 0x18006d539: xor rdi, r8
    rdi = t249;

    // 0x18006d53c: imul rdi, rdx
    rdi = t250;

    // 0x18006d540: xor rdi, r9
    rdi = t251;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v8158;

    // 0x18006d54f: sub rcx, r12
    rcx = v8212;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v8109;

    // 0x18006d55b: sub rax, r12
    rax = v8160;

    // 0x18006d568: imul rcx, rdi
    rcx = t252;

    // 0x18006d57b: xor r13, rcx
    r13 = t253;

    // 0x18006d57e: mov rbp, rax
    rbp = v8235;

    // 0x18006d581: mov ecx, r13d
    rcx = t254;

    // 0x18006d591: imul rcx, rdi
    rcx = t255;

    // 0x18006d59f: xor rdx, rcx
    rdx = t256;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v8289;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v8296;

    // 0x18006d5a8: add rbp, rax
    rbp = v8235;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t257;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t258;

    // 0x18006d5c8: imul rax, rdi
    rax = t259;

    // 0x18006d5db: xor rcx, r9
    rcx = t260;

    // 0x18006d5de: xor rcx, rax
    rcx = t261;

    // 0x18006d5eb: imul rax, rdi
    rax = t262;

    // 0x18006d5f6: sub r8, rax
    r8 = t263;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v8342;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee7f = t271;
    *(uint8_t*)0x7fff001fee7e = t272;
    *(uint8_t*)0x7fff001fee7d = t273;
    *(uint8_t*)0x7fff001fee7c = t274;
    *(uint8_t*)0x7fff001fee7b = t275;
    *(uint8_t*)0x7fff001fee7a = t276;
    *(uint8_t*)0x7fff001fee79 = t277;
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
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001feebf = t285;
    *(uint8_t*)0x7fff001feebe = t286;
    *(uint8_t*)0x7fff001feebd = t287;
    *(uint8_t*)0x7fff001feebc = t288;
    *(uint8_t*)0x7fff001feebb = t289;
    *(uint8_t*)0x7fff001feeba = t290;
    *(uint8_t*)0x7fff001feeb9 = t291;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t292;
    *(uint8_t*)0x7fff001feec6 = t293;
    *(uint8_t*)0x7fff001feec5 = t294;
    *(uint8_t*)0x7fff001feec4 = t295;
    *(uint8_t*)0x7fff001feec3 = t296;
    *(uint8_t*)0x7fff001feec2 = t297;
    *(uint8_t*)0x7fff001feec1 = t298;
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
    *(uint8_t*)0x7fff001feee7 = t299;
    *(uint8_t*)0x7fff001feee6 = t300;
    *(uint8_t*)0x7fff001feee5 = t301;
    *(uint8_t*)0x7fff001feee4 = t302;
    *(uint8_t*)0x7fff001feee3 = t303;
    *(uint8_t*)0x7fff001feee2 = t304;
    *(uint8_t*)0x7fff001feee1 = t305;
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
    *(uint8_t*)0x7fff001feeff = t306;
    *(uint8_t*)0x7fff001feefe = t307;
    *(uint8_t*)0x7fff001feefd = t308;
    *(uint8_t*)0x7fff001feefc = t309;
    *(uint8_t*)0x7fff001feefb = t310;
    *(uint8_t*)0x7fff001feefa = t311;
    *(uint8_t*)0x7fff001feef9 = t312;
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
    *(uint8_t*)0x7fff001fef0f = t313;
    *(uint8_t*)0x7fff001fef0e = t314;
    *(uint8_t*)0x7fff001fef0d = t315;
    *(uint8_t*)0x7fff001fef0c = t316;
    *(uint8_t*)0x7fff001fef0b = t317;
    *(uint8_t*)0x7fff001fef0a = t318;
    *(uint8_t*)0x7fff001fef09 = t319;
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
    *(uint8_t*)0x7fff001fef37 = t320;
    *(uint8_t*)0x7fff001fef36 = t321;
    *(uint8_t*)0x7fff001fef35 = t322;
    *(uint8_t*)0x7fff001fef34 = t323;
    *(uint8_t*)0x7fff001fef33 = t324;
    *(uint8_t*)0x7fff001fef32 = t325;
    *(uint8_t*)0x7fff001fef31 = t326;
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
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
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
    *(uint8_t*)0x7fff001fef7f = t334;
    *(uint8_t*)0x7fff001fef7e = t335;
    *(uint8_t*)0x7fff001fef7d = t336;
    *(uint8_t*)0x7fff001fef7c = t337;
    *(uint8_t*)0x7fff001fef7b = t338;
    *(uint8_t*)0x7fff001fef7a = t339;
    *(uint8_t*)0x7fff001fef79 = t340;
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
    *(uint8_t*)0x7fff001fefbf = t341;
    *(uint8_t*)0x7fff001fefbe = t342;
    *(uint8_t*)0x7fff001fefbd = t343;
    *(uint8_t*)0x7fff001fefbc = t344;
    *(uint8_t*)0x7fff001fefbb = t345;
    *(uint8_t*)0x7fff001fefba = t346;
    *(uint8_t*)0x7fff001fefb9 = t347;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e3243: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809df211: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809df222: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816d1913: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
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
    *(uint8_t*)0x7fff001fece7 = 0x91;
    *(uint8_t*)0x7fff001fece6 = 0x95;
    *(uint8_t*)0x7fff001fece5 = 0xfb;
    *(uint8_t*)0x7fff001fece4 = 0x2d;
    *(uint8_t*)0x7fff001fece3 = 0xac;
    *(uint8_t*)0x7fff001fece2 = 0xa2;
    *(uint8_t*)0x7fff001fece1 = 0x13;
    *(uint64_t*)0x7fff001fece0 = v2811;

    // 0x1816d195a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8d4a6ddd035ebb6f;

    // 0x1816d1961: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1816d1971: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8d4a6ddd035ebb70;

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
    *(uint8_t*)0x7fff001feccf = 0x87;
    *(uint8_t*)0x7fff001fecce = 0x2f;
    *(uint8_t*)0x7fff001feccd = 0x5c;
    *(uint8_t*)0x7fff001feccc = 0xa3;
    *(uint8_t*)0x7fff001feccb = 0xfc;
    *(uint8_t*)0x7fff001fecca = 0x93;
    *(uint8_t*)0x7fff001fecc9 = 0x6f;
    *(uint64_t*)0x7fff001fecc8 = v2933;

    // 0x1816d19ce: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x30;
    *(uint8_t*)0x7fff001fecc6 = 0x6b;
    *(uint8_t*)0x7fff001fecc5 = 0x37;
    *(uint8_t*)0x7fff001fecc4 = 0x3e;
    *(uint8_t*)0x7fff001fecc3 = 0xcd;
    *(uint8_t*)0x7fff001fecc2 = 0x80;
    *(uint8_t*)0x7fff001fecc1 = 0x3c;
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
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v3004;

    // 0x1816d19fc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t355;
    *(uint8_t*)0x7fff001fed1e = t356;
    *(uint8_t*)0x7fff001fed1d = t357;
    *(uint8_t*)0x7fff001fed1c = t358;
    *(uint8_t*)0x7fff001fed1b = t359;
    *(uint8_t*)0x7fff001fed1a = t360;
    *(uint8_t*)0x7fff001fed19 = t361;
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
    *(uint8_t*)0x7fff001fed0f = t362;
    *(uint8_t*)0x7fff001fed0e = t363;
    *(uint8_t*)0x7fff001fed0d = t364;
    *(uint8_t*)0x7fff001fed0c = t365;
    *(uint8_t*)0x7fff001fed0b = t366;
    *(uint8_t*)0x7fff001fed0a = t367;
    *(uint8_t*)0x7fff001fed09 = t368;
    *(uint64_t*)0x7fff001fed08 = v3043;

    // 0x1816d1a23: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t369;
    *(uint8_t*)0x7fff001fed06 = t370;
    *(uint8_t*)0x7fff001fed05 = t371;
    *(uint8_t*)0x7fff001fed04 = t372;
    *(uint8_t*)0x7fff001fed03 = t373;
    *(uint8_t*)0x7fff001fed02 = t374;
    *(uint8_t*)0x7fff001fed01 = t375;
    *(uint64_t*)0x7fff001fed00 = v3056;

    // 0x1816d1a32: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v3069;

    // 0x1816d1a3e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t383;
    *(uint8_t*)0x7fff001fecfe = t384;
    *(uint8_t*)0x7fff001fecfd = t385;
    *(uint8_t*)0x7fff001fecfc = t386;
    *(uint8_t*)0x7fff001fecfb = t387;
    *(uint8_t*)0x7fff001fecfa = t388;
    *(uint8_t*)0x7fff001fecf9 = t389;
    *(uint64_t*)0x7fff001fecf8 = v3082;

    // 0x1816d1a4d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t390;
    *(uint8_t*)0x7fff001fedfe = t391;
    *(uint8_t*)0x7fff001fedfd = t392;
    *(uint8_t*)0x7fff001fedfc = t393;
    *(uint8_t*)0x7fff001fedfb = t394;
    *(uint8_t*)0x7fff001fedfa = t395;
    *(uint8_t*)0x7fff001fedf9 = t396;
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
    *(uint8_t*)0x7fff001fed87 = t397;
    *(uint8_t*)0x7fff001fed86 = t398;
    *(uint8_t*)0x7fff001fed85 = t399;
    *(uint8_t*)0x7fff001fed84 = t400;
    *(uint8_t*)0x7fff001fed83 = t401;
    *(uint8_t*)0x7fff001fed82 = t402;
    *(uint8_t*)0x7fff001fed81 = t403;
    *(uint64_t*)0x7fff001fed80 = v3121;

    // 0x1816d1a77: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t404;
    *(uint8_t*)0x7fff001fecf6 = t405;
    *(uint8_t*)0x7fff001fecf5 = t406;
    *(uint8_t*)0x7fff001fecf4 = t407;
    *(uint8_t*)0x7fff001fecf3 = t408;
    *(uint8_t*)0x7fff001fecf2 = t409;
    *(uint8_t*)0x7fff001fecf1 = t410;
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
    *(uint128_t*)0x7fff001feca0 = 0x306b373ecd803cdc;

    // 0x1816d1ae9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v3241;

    // 0x1816d1b04: cmp r10, r9
    *(bytes<0>*)<sym> = 0x5c1dc0ae13534ae3;

    // 0x1816d1b18: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x5c1dc0ae13534ae4;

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
    *(bytes<0>*)<sym> = t418;

    // 0x1816d1bc6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x20;
    *(uint8_t*)0x7fff001fed9e = 0xd2;
    *(uint8_t*)0x7fff001fed9d = 0x2e;
    *(uint8_t*)0x7fff001fed9c = 0xa4;
    *(uint8_t*)0x7fff001fed9b = 0xfe;
    *(uint8_t*)0x7fff001fed9a = 0xec;
    *(uint8_t*)0x7fff001fed99 = 0x8a;
    *(uint64_t*)0x7fff001fed98 = v3463;

    // 0x1816d1bd1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3482;

    // 0x1816d1bf1: cmp r11d, 1
    *(bytes<0>*)<sym> = 0x7c323;

    // 0x1816d1bfd: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0xfff83cdc;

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
    *(bytes<0>*)<sym> = 0x1f3fd84132e56400;

    // 0x1816d1c6c: cmp r9, rax
    *(bytes<0>*)<sym> = t419;

    // 0x1816d1c6f: adc r14d, 0
    *(bytes<0>*)<sym> = t420;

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
    *(uint8_t*)0x7fff001fed37 = 0x36;
    *(uint8_t*)0x7fff001fed36 = 0x33;
    *(uint8_t*)0x7fff001fed35 = 0xc8;
    *(uint8_t*)0x7fff001fed34 = 0xa9;
    *(uint8_t*)0x7fff001fed33 = 0x14;
    *(uint8_t*)0x7fff001fed32 = 0xa5;
    *(uint8_t*)0x7fff001fed31 = 0x40;
    *(uint64_t*)0x7fff001fed30 = v4242;

    // 0x1816d1e5f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v4350;

    // 0x1816d1f47: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xea;
    *(uint8_t*)0x7fff001fedee = 0x16;
    *(uint8_t*)0x7fff001feded = 0x75;
    *(uint8_t*)0x7fff001fedec = 0xf2;
    *(uint8_t*)0x7fff001fedeb = 0xab;
    *(uint8_t*)0x7fff001fedea = 0x95;
    *(uint8_t*)0x7fff001fede9 = 0x91;
    *(uint64_t*)0x7fff001fede8 = v3856;

    // 0x1816d1f52: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xa7;
    *(uint8_t*)0x7fff001fed3e = 0x47;
    *(uint8_t*)0x7fff001fed3d = 0x3e;
    *(uint8_t*)0x7fff001fed3c = 0x32;
    *(uint8_t*)0x7fff001fed3b = 0xf;
    *(uint8_t*)0x7fff001fed3a = 0xe2;
    *(uint8_t*)0x7fff001fed39 = 0x38;
    *(uint64_t*)0x7fff001fed38 = v4629;

    // 0x1816d1f66: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xb8;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0x62;
    *(uint8_t*)0x7fff001fede4 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v4650;

    // 0x1816d1f70: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t428;
    *(uint8_t*)0x7fff001fed26 = t429;
    *(uint8_t*)0x7fff001fed25 = t430;
    *(uint8_t*)0x7fff001fed24 = t431;
    *(uint8_t*)0x7fff001fed23 = t432;
    *(uint8_t*)0x7fff001fed22 = t433;
    *(uint8_t*)0x7fff001fed21 = t434;
    *(uint64_t*)0x7fff001fed20 = v4671;

    // 0x1816d1fc6: cmp r11, rax
    *(bytes<0>*)<sym> = t435;

    // 0x1816d1fdb: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1816d1ff6: and r9d, esi
    *(bytes<0>*)<sym> = t436;

    // 0x1816d1ff9: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t437;
    *(uint8_t*)0x7fff001fed46 = t438;
    *(uint8_t*)0x7fff001fed45 = t439;
    *(uint8_t*)0x7fff001fed44 = t440;
    *(uint8_t*)0x7fff001fed43 = t441;
    *(uint8_t*)0x7fff001fed42 = t442;
    *(uint8_t*)0x7fff001fed41 = t443;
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
    *(uint8_t*)0x7fff001feca7 = t444;
    *(uint8_t*)0x7fff001feca6 = t445;
    *(uint8_t*)0x7fff001feca5 = t446;
    *(uint8_t*)0x7fff001feca4 = t447;
    *(uint8_t*)0x7fff001feca3 = t448;
    *(uint8_t*)0x7fff001feca2 = t449;
    *(uint8_t*)0x7fff001feca1 = t450;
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
    *(uint8_t*)0x7fff001feca7 = 0xb8;
    *(uint8_t*)0x7fff001feca6 = 0xb4;
    *(uint8_t*)0x7fff001feca5 = 0x62;
    *(uint8_t*)0x7fff001feca4 = 0x4;
    *(uint8_t*)0x7fff001feca3 = 0x41;
    *(uint8_t*)0x7fff001feca2 = 0x94;
    *(uint8_t*)0x7fff001feca1 = 0x9f;
    *(uint64_t*)0x7fff001feca0 = v5610;

    // 0x1816d22d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5d54e8358c88b65;

    // 0x1816d22d9: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1816d230f: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff027 = t451;
    *(uint8_t*)0x7fff001ff026 = t452;
    *(uint8_t*)0x7fff001ff025 = t453;
    *(uint8_t*)0x7fff001ff024 = t454;
    *(uint8_t*)0x7fff001ff023 = t455;
    *(uint8_t*)0x7fff001ff022 = t456;
    *(uint8_t*)0x7fff001ff021 = t457;
    *(uint64_t*)0x7fff001ff020 = v5711;

    // 0x1816d231a: mov r14d, ebx
    *(bytes<0>*)<sym> = t458;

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

    // 0x1816d2516: and edi, r10d
    *(bytes<0>*)<sym> = t459;

    // 0x1816d2520: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t460;
    *(uint8_t*)0x7fff001fed6e = t461;
    *(uint8_t*)0x7fff001fed6d = t462;
    *(uint8_t*)0x7fff001fed6c = t463;
    *(uint8_t*)0x7fff001fed6b = t464;
    *(uint8_t*)0x7fff001fed6a = t465;
    *(uint8_t*)0x7fff001fed69 = t466;
    *(uint64_t*)0x7fff001fed68 = v6362;

    // 0x1816d252a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t467;
    *(uint8_t*)0x7fff001fee0e = t468;
    *(uint8_t*)0x7fff001fee0d = t469;
    *(uint8_t*)0x7fff001fee0c = t470;
    *(uint8_t*)0x7fff001fee0b = t471;
    *(uint8_t*)0x7fff001fee0a = t472;
    *(uint8_t*)0x7fff001fee09 = t473;
    *(uint64_t*)0x7fff001fee08 = v6386;

    // 0x1816d26f5: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t474;
    *(uint8_t*)0x7fff001fee46 = t475;
    *(uint8_t*)0x7fff001fee45 = t476;
    *(uint8_t*)0x7fff001fee44 = t477;
    *(uint8_t*)0x7fff001fee43 = t478;
    *(uint8_t*)0x7fff001fee42 = t479;
    *(uint8_t*)0x7fff001fee41 = t480;
    *(uint64_t*)0x7fff001fee40 = v6965;

    // 0x1816d26f8: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t481;
    *(uint8_t*)0x7fff001fee7e = t482;
    *(uint8_t*)0x7fff001fee7d = t483;
    *(uint8_t*)0x7fff001fee7c = t484;
    *(uint8_t*)0x7fff001fee7b = t485;
    *(uint8_t*)0x7fff001fee7a = t486;
    *(uint8_t*)0x7fff001fee79 = t487;
    *(uint64_t*)0x7fff001fee78 = v6574;

    // 0x1816d26fc: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v6697;

    // 0x1816d2700: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t495;
    *(uint8_t*)0x7fff001feec6 = t496;
    *(uint8_t*)0x7fff001feec5 = t497;
    *(uint8_t*)0x7fff001feec4 = t498;
    *(uint8_t*)0x7fff001feec3 = t499;
    *(uint8_t*)0x7fff001feec2 = t500;
    *(uint8_t*)0x7fff001feec1 = t501;
    *(uint64_t*)0x7fff001feec0 = v6821;

    // 0x1816d2707: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t502;
    *(uint8_t*)0x7fff001fef0e = t503;
    *(uint8_t*)0x7fff001fef0d = t504;
    *(uint8_t*)0x7fff001fef0c = t505;
    *(uint8_t*)0x7fff001fef0b = t506;
    *(uint8_t*)0x7fff001fef0a = t507;
    *(uint8_t*)0x7fff001fef09 = t508;
    *(uint64_t*)0x7fff001fef08 = v6902;

    // 0x1816d2733: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
    *(uint64_t*)0x7fff001fef60 = v7068;

    // 0x1816d282a: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
    *(uint64_t*)0x7fff001fefb0 = v7325;

    // 0x1816d28ab: or ecx, r14d
    *(bytes<0>*)<sym> = t523;

    // 0x1816d28ce: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t524;
    *(uint8_t*)0x7fff001fefc6 = t525;
    *(uint8_t*)0x7fff001fefc5 = t526;
    *(uint8_t*)0x7fff001fefc4 = t527;
    *(uint8_t*)0x7fff001fefc3 = t528;
    *(uint8_t*)0x7fff001fefc2 = t529;
    *(uint8_t*)0x7fff001fefc1 = t530;
    *(uint64_t*)0x7fff001fefc0 = v7510;

    // 0x1816d28d5: mov qword ptr [r15 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t531;
    *(uint8_t*)0x7fff001fefce = t532;
    *(uint8_t*)0x7fff001fefcd = t533;
    *(uint8_t*)0x7fff001fefcc = t534;
    *(uint8_t*)0x7fff001fefcb = t535;
    *(uint8_t*)0x7fff001fefca = t536;
    *(uint8_t*)0x7fff001fefc9 = t537;
    *(uint64_t*)0x7fff001fefc8 = v7518;

    // 0x1816d2944: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v7640;

    // 0x1816d295c: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7669;

    // 0x1803f8499: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1803f849e;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t545;

    // 0x1803f84a6: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1803f84ab;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t546;
    *(uint8_t*)0x7fff001feff6 = t547;
    *(uint8_t*)0x7fff001feff5 = t548;
    *(uint8_t*)0x7fff001feff4 = t549;
    *(uint8_t*)0x7fff001feff3 = t550;
    *(uint8_t*)0x7fff001feff2 = t551;
    *(uint8_t*)0x7fff001feff1 = t552;
    *(uint64_t*)0x7fff001feff0 = v7948;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t553;
    *(uint8_t*)0x7fff001fefee = t554;
    *(uint8_t*)0x7fff001fefed = t555;
    *(uint8_t*)0x7fff001fefec = t556;
    *(uint8_t*)0x7fff001fefeb = t557;
    *(uint8_t*)0x7fff001fefea = t558;
    *(uint8_t*)0x7fff001fefe9 = t559;
    *(uint64_t*)0x7fff001fefe8 = v7952;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t560;
    *(uint8_t*)0x7fff001fefe6 = t561;
    *(uint8_t*)0x7fff001fefe5 = t562;
    *(uint8_t*)0x7fff001fefe4 = t563;
    *(uint8_t*)0x7fff001fefe3 = t564;
    *(uint8_t*)0x7fff001fefe2 = t565;
    *(uint8_t*)0x7fff001fefe1 = t566;
    *(uint64_t*)0x7fff001fefe0 = v7972;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7962;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t567;
    *(uint8_t*)0x7fff001fefd6 = t568;
    *(uint8_t*)0x7fff001fefd5 = t569;
    *(uint8_t*)0x7fff001fefd4 = t570;
    *(uint8_t*)0x7fff001fefd3 = t571;
    *(uint8_t*)0x7fff001fefd2 = t572;
    *(uint8_t*)0x7fff001fefd1 = t573;
    *(uint64_t*)0x7fff001fefd0 = v7968;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t574;
    *(uint8_t*)0x7fff001fefce = t575;
    *(uint8_t*)0x7fff001fefcd = t576;
    *(uint8_t*)0x7fff001fefcc = t577;
    *(uint8_t*)0x7fff001fefcb = t578;
    *(uint8_t*)0x7fff001fefca = t579;
    *(uint8_t*)0x7fff001fefc9 = t580;
    *(uint64_t*)0x7fff001fefc8 = v7926;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t581;
    *(uint8_t*)0x7fff001fefc6 = t582;
    *(uint8_t*)0x7fff001fefc5 = t583;
    *(uint8_t*)0x7fff001fefc4 = t584;
    *(uint8_t*)0x7fff001fefc3 = t585;
    *(uint8_t*)0x7fff001fefc2 = t586;
    *(uint8_t*)0x7fff001fefc1 = t587;
    *(uint64_t*)0x7fff001fefc0 = v7982;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t588;
    *(uint8_t*)0x7fff001fefbe = t589;
    *(uint8_t*)0x7fff001fefbd = t590;
    *(uint8_t*)0x7fff001fefbc = t591;
    *(uint8_t*)0x7fff001fefbb = t592;
    *(uint8_t*)0x7fff001fefba = t593;
    *(uint8_t*)0x7fff001fefb9 = t594;
    *(uint64_t*)0x7fff001fefb8 = v7960;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v8109;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v8109;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t595;
    *(uint8_t*)0x7fff001fefb6 = t596;
    *(uint8_t*)0x7fff001fefb5 = t597;
    *(uint8_t*)0x7fff001fefb4 = t598;
    *(uint8_t*)0x7fff001fefb3 = t599;
    *(uint8_t*)0x7fff001fefb2 = t600;
    *(uint8_t*)0x7fff001fefb1 = t601;
    *(uint64_t*)0x7fff001fefb0 = v8111;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8214;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = t602;
    *(uint8_t*)0x7fff001fef86 = t603;
    *(uint8_t*)0x7fff001fef85 = t604;
    *(uint8_t*)0x7fff001fef84 = t605;
    *(uint8_t*)0x7fff001fef83 = t606;
    *(uint8_t*)0x7fff001fef82 = t607;
    *(uint8_t*)0x7fff001fef81 = t608;
    *(uint64_t*)0x7fff001fef80 = v8156;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t609;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t610;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t611;
    *(uint8_t*)0x7fff001fefae = t612;
    *(uint8_t*)0x7fff001fefad = t613;
    *(uint8_t*)0x7fff001fefac = t614;
    *(uint8_t*)0x7fff001fefab = t615;
    *(uint8_t*)0x7fff001fefaa = t616;
    *(uint8_t*)0x7fff001fefa9 = t617;
    *(uint64_t*)0x7fff001fefa8 = v8233;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t618;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t619;
    *(uint8_t*)0x7fff001fefa6 = t620;
    *(uint8_t*)0x7fff001fefa5 = t621;
    *(uint8_t*)0x7fff001fefa4 = t622;
    *(uint8_t*)0x7fff001fefa3 = t623;
    *(uint8_t*)0x7fff001fefa2 = t624;
    *(uint8_t*)0x7fff001fefa1 = t625;
    *(uint64_t*)0x7fff001fefa0 = v7954;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x57523b773efa9e61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x57523b773efa9e63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;
```
